"""Build-20 check: worked variant of midterm2/current-slabs-ampere, seed 4980.

Own route: each slab is cut into many thin sheets (midpoint rule) and every sheet, plus the real sheet, is
added with H = 1/2 K (c_hat x n_hat), n_hat from the sheet toward the field point. Slopes come from finite
differences of that numerical profile. Run with --fig to print the figure blocks (and write PNG previews to /tmp).
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from m2_ampere_faraday_util import Checker, figure_block, load, preview_png, question_svgs  # noqa: E402

NAME, SEED, TOPIC = "current-slabs-ampere", 4980, "midterm2"
data = load(TOPIC, NAME, SEED)
p, ca = data["params"], data["correct_answers"]
AX = "xyz"


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def unit(ax, s=1.0):
    return [s if a == ax else 0.0 for a in AX]


c, u, h = p["c"], p["u"], p["h"]
ih = AX.index(h)


def sheet_H(K, at, y):
    """h-component of 1/2 K c_hat x n_hat for a sheet K (A/m) on u = at, field point u = y."""
    if y == at:
        return 0.0
    n = unit(u, 1.0 if y > at else -1.0)
    return 0.5 * K * cross(unit(c), n)[ih]


def slab_H(J, a, b, y, N=4000):
    """J in kA/m^2, positions in mm -> sheets of K = J dy' in A/m."""
    dy = (b - a) / N
    return sum(sheet_H(J * dy, a + (k + 0.5) * dy, y) for k in range(N))


def H(y, K=None):
    K = p["K"] if K is None else K
    return (slab_H(p["J1"], p["a1"], p["b1"], y) + slab_H(p["J2"], p["a2"], p["b2"], y)
            + (sheet_H(K, 0.0, y) if K else 0.0))


chk = Checker(NAME, SEED)
assert (c, u, h) == ("z", "y", "x")
for i, y in enumerate(p["pts"]):
    chk.num(f"(a) H_x(P{i + 1}) at y = {y} mm [A/m]", H(y), ca[f"H{i + 1}"], 0.01, 0.001)
assert p["dmode"] == "removed" and p["kd"] == 4
chk.num("(d) H_x(P5), sheet removed [A/m]", H(p["pts"][4], K=0), ca["Hd"], 0.01, 0.001)

# (b) the components that vanish: the current axis and the thickness axis
correct_b = [ch["text"] for ch in p["comp_choices"] if ch["correct"] == "true"]
mine_b = [ch["text"] for ch in p["comp_choices"] if f"H_{c} = H_{u} = 0" in ch["text"]]
chk.mc("(b) components that vanish", mine_b, correct_b)

# (c) shape across slab 1: linear, slope from finite differences, continuous at the faces
assert p["ks"] == 1
a1, b1 = p["a1"], p["b1"]
slope = (H(a1 + 3.0) - H(a1 + 1.0)) / 2.0
key_slope = float(re.search(r"slope \$dH_x/dy = (-?[\d.]+)\$",
                            [ch["text"] for ch in p["shape_choices"] if ch["correct"] == "true"][0]).group(1))
chk.num("(c) slope dH_x/dy inside slab 1 [A/m per mm]", slope, key_slope, 1e-3, 1e-3, ref="slope in the keyed option")
jump = max(abs(H(a1 + 1e-6) - H(a1 - 1e-6)), abs(H(b1 + 1e-6) - H(b1 - 1e-6)))
chk.true(f"(c) H_x continuous at both faces of slab 1 (largest jump {jump:.2e} A/m)", jump < 1e-3)
sheet_jump = H(1e-9) - H(-1e-9)
chk.num("jump of H_x across the sheet [A/m]", sheet_jump, -p["K"], 1e-6, 1e-6, ref="-K (z x y = -x)")
mine_c = []
for ch in p["shape_choices"]:
    m = re.search(r"slope \$dH_x/dy = (-?[\d.]+)\$", ch["text"])
    if m and "continuous" in ch["text"] and abs(float(m.group(1)) - slope) < 1e-6:
        mine_c.append(ch["text"])
chk.mc("(c) shape across slab 1", mine_c, [ch["text"] for ch in p["shape_choices"] if ch["correct"] == "true"])

# far-field check: +-1/2 of the total current per unit width, -(J1 w1 + J2 w2 + K)/2 above
tot = p["J1"] * p["w1"] + p["J2"] * p["w2"] + p["K"]
chk.num("H_x far above the slabs [A/m]", H(50.0), -tot / 2, 1e-6, 1e-6, ref="-(J1 w1 + J2 w2 + K)/2")

if "--fig" in sys.argv:
    q = question_svgs(TOPIC, NAME, data)[0]
    preview_png(q, "/tmp/slabs_q.png")
    print(figure_block(q, "The variant's layout as PrairieLearn draws it (to scale along $y$): slab 1, slab 2, "
                          "the sheet $J_s$ on $y = 0$ (dashed) and the five field points."))
    # H_x(y) profile
    y0, y1, Hmin, Hmax = -10.0, 7.0, -14.0, 14.0
    X = lambda y: 60 + (y - y0) * 400 / (y1 - y0)
    Y = lambda v: 140 - v * 110 / Hmax
    s = ['<svg viewBox="0 0 500 264" width="500" style="max-width:100%;height:auto" role="img" '
         'aria-label="Plot of H_x against y for seed 4980: plateau -12, ramp to 4 across slab 1, step of 4 at the sheet, ramp from 8 to 12 across slab 2">']
    for a, b in ((p["a1"], p["b1"]), (p["a2"], p["b2"])):
        s.append(f'<rect x="{X(a):.1f}" y="25" width="{X(b) - X(a):.1f}" height="230" fill="currentColor" fill-opacity="0.10" stroke="none"/>')
    s.append(f'<line x1="{X(0):.1f}" y1="25" x2="{X(0):.1f}" y2="255" stroke="var(--muted)" stroke-dasharray="4 3"/>')
    for v in (-12, -8, -4, 4, 8, 12):
        s.append(f'<line x1="56" y1="{Y(v):.1f}" x2="460" y2="{Y(v):.1f}" stroke="var(--muted)" stroke-opacity="0.35"/>')
        s.append(f'<text x="50" y="{Y(v) + 4:.1f}" font-size="11" text-anchor="end" fill="currentColor">{v}</text>')
    s.append(f'<line x1="60" y1="{Y(0):.1f}" x2="468" y2="{Y(0):.1f}" stroke="currentColor"/>')
    s.append(f'<polygon points="476,{Y(0):.1f} 466,{Y(0) - 4:.1f} 466,{Y(0) + 4:.1f}" fill="currentColor"/>')
    s.append(f'<text x="476" y="{Y(0) + 18:.1f}" font-size="12" text-anchor="end" fill="currentColor"><tspan font-style="italic">y</tspan> (mm)</text>')
    s.append('<line x1="60" y1="255" x2="60" y2="20" stroke="currentColor"/>')
    s.append('<text x="66" y="16" font-size="12" fill="currentColor">H<tspan baseline-shift="sub" font-size="9">x</tspan> (A/m)</text>')
    for t in (-8, -6, -4, -2, 2, 4):
        s.append(f'<text x="{X(t):.1f}" y="{Y(0) + 15:.1f}" font-size="10" text-anchor="middle" fill="var(--muted)">{t}</text>')
    s.append(f'<text x="{X(0) + 3:.1f}" y="{Y(0) + 15:.1f}" font-size="10" fill="var(--muted)">0</text>')
    # the profile, as a polyline through its corners (sheet step drawn as a vertical segment)
    corners = [y0, p["a1"], p["b1"], -1e-9, 1e-9, p["a2"], p["b2"], y1]
    pts = " ".join(f"{X(y):.1f},{Y(H(y)):.1f}" for y in corners)
    s.append(f'<polyline points="{pts}" fill="none" stroke="var(--accent)" stroke-width="2.5"/>')
    for i, y in enumerate(p["pts"]):
        v = H(y)
        s.append(f'<circle cx="{X(y):.1f}" cy="{Y(v):.1f}" r="3.5" fill="var(--hi)"/>')
        dx, dy, anc = [(0, 16, "middle"), (8, 4, "start"), (0, -8, "middle"), (-8, -4, "end"), (0, -8, "middle")][i]
        s.append(f'<text x="{X(y) + dx:.1f}" y="{Y(v) + dy:.1f}" font-size="11" text-anchor="{anc}" fill="var(--hi)">P{i + 1}: {v:g}</text>')
    s.append(f'<text x="{(X(p["a1"]) + X(p["b1"])) / 2:.1f}" y="250" font-size="11" text-anchor="middle" fill="currentColor">slab 1</text>')
    s.append(f'<text x="{(X(p["a2"]) + X(p["b2"])) / 2:.1f}" y="250" font-size="11" text-anchor="middle" fill="currentColor">slab 2</text>')
    s.append(f'<text x="{X(0) + 4:.1f}" y="36" font-size="11" fill="var(--muted)">sheet</text>')
    s.append('</svg>')
    prof = "".join(s)
    preview_png(prof, "/tmp/slabs_profile.png")
    print(figure_block(prof, "$H_x(y)$ for this variant, sheet present: flat outside the slabs, a straight ramp "
                             "of slope $-J$ (in A/m per mm) inside each slab, continuous at the faces, and one step of "
                             "$+4$ A/m at the sheet. The red dots are the five answers of part (a)."))

chk.done()
