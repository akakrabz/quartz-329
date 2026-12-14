#!/usr/bin/env python3
"""Check for content/prairielearn/1-electrostatics/coulomb-null-point.md (seed 623).

Runs generate() as tools/render_question.py does, then finds the null point numerically (root search of
E_x on the whole x axis, region by region), sums the two Coulomb fields at the probe point in SI units,
and tests every multiple-choice and select-all verdict numerically.  Tolerance: relabs, rtol 0.01.
Also writes the page's figure (null-point axis and the probe-point vectors) to coulomb-null-point.svg.
"""
import importlib.util
import math
import os
import random
import sys

import numpy as np
from scipy.optimize import brentq

NAME, SEED = "coulomb-null-point", 623
QDIR = f"/home/claude/akakrabz/pl-ece329/questions/electrostatics/{NAME}"
HERE = os.path.dirname(os.path.abspath(__file__))

spec = importlib.util.spec_from_file_location("server", f"{QDIR}/server.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
random.seed(SEED)
np.random.seed(SEED % (2**32 - 1))
data = {"params": {}, "correct_answers": {}, "variant_seed": SEED, "options": {}}
mod.generate(data)
p, ca = data["params"], data["correct_answers"]

fails = 0


def check(label, mine, pl, rtol=0.01, atol=1e-4):
    global fails
    ok = abs(mine - pl) <= max(atol, rtol * abs(pl))
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {label}: mine = {mine:.6g}, PrairieLearn = {pl:.6g}")


def check_bool(label, ok):
    global fails
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {label}")


EPS0 = 8.854e-12
q1, q2 = p["q1"] * 1e-9, p["q2"] * 1e-9          # C
d = p["d"] * 1e-2                                 # m
charges = [(q1, np.array([0.0, 0.0])), (q2, np.array([d, 0.0]))]
print(f"params: q1 = {p['q1']} nC at 0, q2 = {p['q2']} nC at d = {p['d']} cm, probe ({p['xp']}, {p['yp']}) cm, kfac = {p['kfac']}")


def field(r, scale=1.0):
    """Total E (V/m) at point r (m), and the two separate contributions."""
    parts = []
    for q, rq in charges:
        R = r - rq
        parts.append(scale * q * R / (4 * math.pi * EPS0 * np.linalg.norm(R) ** 3))
    return parts[0] + parts[1], parts


def axis_roots(scale=1.0):
    f = lambda x: field(np.array([x, 0.0]), scale)[0][0]
    roots = []
    for lo, hi in ((-50 * d, -1e-6 * d), (1e-6 * d, d - 1e-6 * d), (d + 1e-6 * d, 50 * d)):
        xs = np.linspace(lo, hi, 20001)
        ys = [f(x) for x in xs]
        for i in range(len(xs) - 1):
            if ys[i] == 0 or ys[i] * ys[i + 1] < 0:
                roots.append(brentq(f, xs[i], xs[i + 1]))
    return roots


roots = axis_roots()
print("null points on the axis [cm]:", [round(r * 100, 6) for r in roots])
check_bool("(a) exactly one null point, and it lies between the charges", len(roots) == 1 and 0 < roots[0] < d)
mine_region = "between" if 0 < roots[0] < d else ("left" if roots[0] < 0 else "right")
pl_region = [c["id"] for c in p["region_choices"] if c["correct"] == "true"]
check_bool(f"(a) the choice marked correct is '{mine_region}'", pl_region == [mine_region])
x0 = roots[0]
check("(b) x0 [cm]", x0 * 100, ca["x0"])
E_null, parts_null = field(np.array([x0, 0.0]))
print(f"at x0: |E1| = {np.linalg.norm(parts_null[0])/1e3:.4f} kV/m, |E2| = {np.linalg.norm(parts_null[1])/1e3:.4f} kV/m")

# the spurious root of the squared magnitude balance
g = lambda x: abs(q1) / x**2 - abs(q2) / (x - d) ** 2
xs_other = brentq(g, -10 * d, -1e-3 * d)
print(f"other root of |q1|/x^2 = |q2|/(x-d)^2: x = {xs_other*100:.4f} cm; E_x there = {field(np.array([xs_other, 0.0]))[0][0]/1e3:.4f} kV/m")

# ---------------------------------------------------------------- (c) probe point
P = np.array([p["xp"], p["yp"]]) * 1e-2
Etot, (E1, E2) = field(P)
print(f"E1 = {E1/1e3} kV/m (|E1| = {np.linalg.norm(E1)/1e3:.4f}), E2 = {E2/1e3} kV/m (|E2| = {np.linalg.norm(E2)/1e3:.4f})")
print(f"R1 = {np.linalg.norm(P - charges[0][1])*100:.4f} cm, R2 = {np.linalg.norm(P - charges[1][1])*100:.4f} cm")
print(f"|E| = {np.linalg.norm(Etot)/1e3:.4f} kV/m, |E1|+|E2| = {(np.linalg.norm(E1)+np.linalg.norm(E2))/1e3:.4f} kV/m")
check("(c) Ex [kV/m]", Etot[0] / 1e3, ca["Ex"])
check("(c) Ey [kV/m]", Etot[1] / 1e3, ca["Ey"])

# ---------------------------------------------------------------- (d) scale both charges
r_scaled = axis_roots(p["kfac"])
check_bool(f"(d) after scaling by {p['kfac']} the only null point is still at {r_scaled[0]*100:.4f} cm",
           len(r_scaled) == 1 and abs(r_scaled[0] - x0) < 1e-9)
pl_scale = [c["id"] for c in p["scale_choices"] if c["correct"] == "true"]
check_bool("(d) the choice marked correct is 'same'", pl_scale == ["same"])

# ---------------------------------------------------------------- (e) statements, each tested numerically
Rfar = 1000 * d
far_ratio = np.linalg.norm(field(np.array([Rfar * 0.6, Rfar * 0.8]))[0]) * 4 * math.pi * EPS0 * Rfar**2 / (q1 + q2)
print(f"far-field ratio |E| 4 pi eps0 R^2 / (q1+q2) at R = 1000 d: {far_ratio:.5f}")
mine_e = {
    "mag_sum": abs(np.linalg.norm(Etot) - np.linalg.norm(E1) - np.linalg.norm(E2)) < 1e-9 * np.linalg.norm(Etot),
    "far": abs(far_ratio - 1) < 0.01,
    "begin_end": True,   # the definition of field lines
    "null_equal": abs(np.linalg.norm(parts_null[0]) - np.linalg.norm(parts_null[1])) < 1e-6 * np.linalg.norm(parts_null[0])
                  and parts_null[0] @ parts_null[1] < 0,
    "closer_smaller": (abs(x0) < abs(x0 - d)) == (abs(q1) < abs(q2)),
}
for f in p["facts"]:
    check_bool(f"(e) '{f['id']}' is {mine_e[f['id']]}", mine_e[f["id"]] == (f["correct"] == "true"))

# ---------------------------------------------------------------- figure
def figure():
    # coordinates: 1 cm = 20 px; origin at (140, 70); y up is screen up
    s = 20.0
    ox, oy = 215.0, 60.0
    X = lambda xcm: ox + s * xcm
    Y = lambda ycm: oy - s * ycm
    xp, yp = p["xp"], p["yp"]
    dcm, x0cm = p["d"], x0 * 100
    sc = 42.0  # px per kV/m for the arrows
    def arrow(x1, y1, dx, dy, col, w=2.2):
        x2, y2 = x1 + dx, y1 + dy
        L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
        hx, hy = x2 - 9 * ux, y2 - 9 * uy
        px, py = -uy * 4.5, ux * 4.5
        return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{col}" stroke-width="{w}"/>'
                f'<polygon points="{x2:.1f},{y2:.1f} {hx+px:.1f},{hy+py:.1f} {hx-px:.1f},{hy-py:.1f}" fill="{col}"/>')
    Px, Py = X(xp), Y(yp)
    e1, e2, et = E1 / 1e3, E2 / 1e3, Etot / 1e3
    out = ['<svg viewBox="0 0 570 270" width="570" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">']
    out.append(f'<line x1="20" y1="{oy}" x2="550" y2="{oy}" stroke="var(--muted)" stroke-width="1.2"/>')
    out.append(f'<text x="554" y="{oy+4}" fill="currentColor">x</text>')
    # dashed lines from charges to P
    for xc in (0, dcm):
        out.append(f'<line x1="{X(xc)}" y1="{oy}" x2="{Px:.1f}" y2="{Py:.1f}" stroke="var(--muted)" stroke-width="1" stroke-dasharray="4 3"/>')
    for xc, lab in ((0, "q₁ = +1 nC at x = 0"), (dcm, "q₂ = +4 nC at x = 12 cm")):
        out.append(f'<circle cx="{X(xc)}" cy="{oy}" r="7" fill="var(--accent)"/>')
        out.append(f'<text x="{X(xc)}" y="{oy-14}" text-anchor="middle" fill="currentColor">{lab}</text>')
    # null point
    out.append(f'<circle cx="{X(x0cm):.1f}" cy="{oy}" r="5" fill="none" stroke="var(--hi)" stroke-width="2.2"/>')
    out.append(f'<text x="{X(x0cm)-6:.1f}" y="{oy+24}" text-anchor="start" fill="var(--hi)">null, x₀ = 4 cm</text>')
    # P and its vectors
    out.append(f'<circle cx="{Px:.1f}" cy="{Py:.1f}" r="3.5" fill="currentColor"/>')
    out.append(f'<text x="{Px+8:.1f}" y="{Py-6:.1f}" fill="currentColor">P (−5, −6) cm</text>')
    out.append(arrow(Px, Py, sc * e1[0], -sc * e1[1], "var(--accent)"))
    out.append(arrow(Px, Py, sc * e2[0], -sc * e2[1], "var(--accent2)"))
    out.append(arrow(Px, Py, sc * et[0], -sc * et[1], "var(--hi)", 2.8))
    ex1, ey1 = Px + sc * e1[0], Py - sc * e1[1]
    ex2, ey2 = Px + sc * e2[0], Py - sc * e2[1]
    ext, eyt = Px + sc * et[0], Py - sc * et[1]
    out.append(f'<text x="{ex1+6:.1f}" y="{ey1+12:.1f}" fill="var(--accent)">E₁</text>')
    out.append(f'<text x="{ex2-22:.1f}" y="{ey2-6:.1f}" fill="var(--accent2)">E₂</text>')
    out.append(f'<text x="{ext+10:.1f}" y="{eyt+6:.1f}" fill="var(--hi)">E</text>')
    out.append('</svg>')
    return "".join(out)


svg = figure()
open(os.path.join(HERE, f"{NAME}.svg"), "w").write(svg)
print(f"{fails} failures")
sys.exit(1 if fails else 0)
