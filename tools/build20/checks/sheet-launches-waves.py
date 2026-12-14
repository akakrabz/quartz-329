#!/usr/bin/env python3
"""Check for content/prairielearn/5-midterm-2/sheet-launches-waves.md (seed 2840).

Own route: boundary conditions instead of the sheet formulas.  On each side the field is a plane wave leaving the
sheet, so H = (u x E)/eta with u = +n on the + side and -n on the - side.  At the sheet, tangential E is continuous
and n x (H+ - H-) = J_s(t').  For each retarded time t' I solve this 3x3 linear problem with numpy for the common
tangential E (a vector), then build H on each side.  Times and snapshot extents come from world lines |n| = v (t - t').
Options --svg (the server's waveform figure) and --svg2 (my snapshot figure for part (e)) print SVG for the page.
"""
import importlib.util
import math
import os
import random
import sys

import numpy as np

SEED = 2840
PL = "/home/claude/akakrabz/pl-ece329/questions/midterm2/sheet-launches-waves"
spec = importlib.util.spec_from_file_location("server", os.path.join(PL, "server.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
random.seed(SEED)
np.random.seed(SEED % (2**32 - 1))
data = {"params": {}, "correct_answers": {}, "variant_seed": SEED, "options": {}}
mod.generate(data)
p, ca = data["params"], data["correct_answers"]
if "--svg" in sys.argv:
    print(p["svg"])
    sys.exit(0)

# ---- the variant as stated
eps_r = 9.0
c = 0.3                                   # m/ns (c = 3.00e8 m/s as stated)
eta0 = 120 * math.pi
v = c / math.sqrt(eps_r)                  # m/ns
eta = eta0 / math.sqrt(eps_r)
J0 = 0.120                                # A/m
tr, th, tf = 3.0, 2.0, 1.0                # rise to 1 at 3 ns, flat to 5 ns, fall to 0 at 6 ns
T = tr + th + tf
nhat = np.array([0.0, 0.0, 1.0])          # sheet z = 0
ahat = np.array([1.0, 0.0, 0.0])          # current along +x
assert (p["n"], p["a"], p["h"], p["sigma"], p["eps_val"], p["wave"], p["J0_val"]) == ("z", "x", "y", 1, 9.0, [3, 2, 1], 120)
pts = [(-0.375, 9.0), (0.825, 9.0)]
assert [tuple(round(x, 6) for x in q) for q in p["pts"]] == pts and p["probe"] == 1.2


def g(t):
    return float(np.interp(t, [0, tr, tr + th, T], [0, 1, 1, 0], left=0.0, right=0.0))


def fields_bc(Js):
    """Solve for tangential E (same both sides) from n x (H+ - H-) = Js with H+- = (+-n x E)/eta."""
    # H+ - H- = (2/eta) n x E ;  n x (H+ - H-) = (2/eta) n x (n x E) = -(2/eta) E_t
    # write it as a linear system M E = Js over the two tangential components
    M = np.zeros((3, 3))
    for k in range(3):
        e = np.zeros(3)
        e[k] = 1.0
        M[:, k] = np.cross(nhat, (np.cross(nhat, e) - np.cross(-nhat, e)) / eta)
    M += np.outer(nhat, nhat)             # pin the normal component of E to 0
    E = np.linalg.solve(M, Js)
    Hp = np.cross(nhat, E) / eta
    Hm = np.cross(-nhat, E) / eta
    return E, Hp, Hm


T1 = 9.0


def svg_snapshot():
    """E_x(z, 9 ns) and H_y(z, 9 ns) against z, both sides of the sheet."""
    W, x0, x1 = 520, 60, 500
    zmin, zmax = -1.0, 1.0
    X = lambda z: round(x0 + (z - zmin) / (zmax - zmin) * (x1 - x0), 1)
    Emax = eta / 2 * J0
    Hmax = J0 / 2 * 1e3
    out = [f'<svg viewBox="0 0 {W} 290" width="{W}" style="max-width:100%;height:auto" role="img" '
           'aria-label="Snapshot of E_x and H_y against z at t = 9 ns">']
    for row, (lab, unit, fn, top, col) in enumerate([
            ("Ex", "V/m", lambda z: -eta / 2 * J0 * g(T1 - abs(z) / v), Emax, "var(--accent)"),
            ("Hy", "mA/m", lambda z: (1 if z < 0 else -1) * 0.5 * J0 * g(T1 - abs(z) / v) * 1e3, Hmax, "var(--accent2)")]):
        base = 70 + row * 130
        sc = 45 / top
        Y = lambda val: round(base - val * sc, 1)
        zz = sorted(set([zmin, zmax, 0.0] + [s * d for s in (1, -1) for d in (0.3, 0.4, 0.6, 0.9)]))
        d = "M" + "L".join(f"{X(z)} {Y(fn(z))}" for z in zz)
        out.append(f'<path d="M{x0 - 10} {base}H{x1 + 8}M{x1 + 2} {base - 4}L{x1 + 8} {base}L{x1 + 2} {base + 4}" fill="none" stroke="currentColor" stroke-width="1"/>')
        out.append(f'<path d="M{X(0)} {base - 55}V{base + 55}" fill="none" stroke="var(--hi)" stroke-width="3"/>')
        out.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.4"/>')
        for zp in (-0.375, 0.825):
            out.append(f'<circle cx="{X(zp)}" cy="{Y(fn(zp))}" r="4" fill="var(--hi)"/>')
        out.append('<g fill="currentColor" font-family="sans-serif" font-size="12">')
        out.append(f'<text x="8" y="{base - 40}">{lab}</text><text x="8" y="{base - 26}" font-size="11" fill="var(--muted)">({unit})</text>')
        peak = fn(0.5) if True else 0
        out.append(f'<text x="{X(0.5)}" y="{Y(peak) + (14 if peak < 0 else -6)}" text-anchor="middle">{peak:.4g}</text>')
        out.append(f'<text x="{X(-0.5)}" y="{Y(fn(-0.5)) + (14 if fn(-0.5) < 0 else -6)}" text-anchor="middle">{fn(-0.5):.4g}</text>')
        out.append('</g>')
    out.append('<g fill="currentColor" font-family="sans-serif" font-size="11" text-anchor="middle">')
    for z in (-0.9, -0.6, -0.4, -0.3, 0.3, 0.4, 0.6, 0.9):
        out.append(f'<text x="{X(z)}" y="{268 if abs(z) == 0.4 else 284}">{z:g}</text>')
    out.append(f'<text x="{X(0)}" y="282" fill="var(--hi)">sheet</text>')
    out.append(f'<text x="{x1 + 8}" y="252" text-anchor="end">z (m)</text></g></svg>')
    return "".join(out)


if "--svg2" in sys.argv:
    print(svg_snapshot())
    sys.exit(0)

fails = 0


def check(name, mine, pl, rtol=0.01, atol=1e-6):
    global fails
    ok = abs(mine - pl) <= max(atol, rtol * abs(pl))
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'} {name}: mine = {mine:.6g}, PrairieLearn = {pl:.6g}")


def flag(name, ok):
    global fails
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'} {name}")


print(f"medium: v = {v:.4g} m/ns, eta = {eta:.5g} ohm, eta/2 = {eta/2:.5g} ohm")

# (a) directions while g > 0 (take any g > 0, say 1)
E, Hp, Hm = fields_bc(J0 * ahat)
dirs = (np.sign(Hp[1]), np.sign(E[0]), np.sign(Hm[1]), np.sign(E[0]))
print(f"     (a) z>0: H along {'+' if dirs[0] > 0 else '-'}y, E along {'+' if dirs[1] > 0 else '-'}x; "
      f"z<0: H along {'+' if dirs[2] > 0 else '-'}y, E along {'+' if dirs[3] > 0 else '-'}x")
right = [ch for ch in p["dir_choices"] if ch["correct"] == "true"]
flag("(a) marked choice has the directions found from the boundary conditions",
     len(right) == 1 and tuple(right[0]["dirs"]) == tuple(int(d) for d in dirs))
flag("(a) E x H points away from the sheet on both sides",
     np.cross(E, Hp)[2] > 0 and np.cross(E, Hm)[2] < 0)

# (b), (c) the two points
vals = []
for (z, t), (kE, kH) in zip(pts, [("E1", "H1"), ("E2", "H2")]):
    tp = t - abs(z) / v
    E, Hp, Hm = fields_bc(J0 * g(tp) * ahat)
    H = Hp if z > 0 else Hm
    print(f"     z = {z} m, t = {t} ns: retarded time {tp:.4g} ns, g = {g(tp):.4g}")
    check(f"E_x at z = {z} m [V/m]", E[0], ca[kE])
    check(f"H_y at z = {z} m [mA/m]", H[1] * 1e3, ca[kH])

# (d) probe at z = 1.2 m: first and last world lines through it
zq = 1.2
check("(d) t_on [ns]", zq / v + 0.0, ca["t_on"])
check("(d) t_off [ns]", zq / v + T, ca["t_off"])
# numerical confirmation: scan the record
ts = np.linspace(0, 30, 30001)
rec = np.array([g(t - zq / v) for t in ts])
nz = ts[rec > 1e-9]
flag(f"(d) scanned record nonzero from {nz[0]:.3f} to {nz[-1]:.3f} ns", abs(nz[0] - 12) < 0.01 and abs(nz[-1] - 18) < 0.01)

# (e) snapshot at t1 = 9 ns
t1 = 9.0
zs = np.linspace(-2, 2, 40001)
snap = np.array([g(t1 - abs(z) / v) for z in zs])
pos = zs[(snap > 1e-9) & (zs > 0)]
neg = zs[(snap > 1e-9) & (zs < 0)]
flat = zs[(snap > 1 - 1e-9) & (zs > 0)]
print(f"     (e) z>0 nonzero on {pos[0]:.3f}..{pos[-1]:.3f} m, flat on {flat[0]:.3f}..{flat[-1]:.3f} m; "
      f"z<0 nonzero on {neg[0]:.3f}..{neg[-1]:.3f} m")
geom = [ch for ch in p["sketch_choices"] if ch["correct"] == "true"][0]["geom"]
flag("(e) marked choice: 0.3 < |z| < 0.9 m on both sides, strongest on 0.4 < |z| < 0.6 m",
     abs(geom["lo"] - pos[0]) < 1e-3 and abs(geom["hi"] - pos[-1]) < 1e-3 and abs(geom["pk_lo"] - flat[0]) < 1e-3
     and abs(geom["pk_hi"] - flat[-1]) < 1e-3 and geom["both"] and abs(neg[-1] + pos[0]) < 1e-3)


print("ALL PASS" if not fails else f"{fails} FAIL")
sys.exit(1 if fails else 0)
