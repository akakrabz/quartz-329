#!/usr/bin/env python3
"""Check for content/prairielearn/7-final/smith-chart-reading.md (PrairieLearn final/smith-chart-reading, seed 1013).

My route: read the chart the question draws. Point positions and the dashed circle come out of the question's own
SVG (pixel -> Gamma), the grid crossing at A is the nearest grid value, the move along the line uses the tangent
formula z(d) = (z_L + j tan bd)/(1 + j z_L tan bd), and the first voltage maximum is found by scanning
|1 + Gamma(d)| numerically. Then the solution figure is built and put into (or checked against) the page.

    python3 smith-chart-reading.py [--write-figs]
"""
import cmath
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from _final_smith_common import load_variant, tolerances, Checker, put_figures, SITE  # noqa: E402
import _final_smith_moves as F  # noqa: E402

TOPIC, NAME, SEED = "final", "smith-chart-reading", 1013
PAGE = os.path.join(SITE, "content/prairielearn/7-final", NAME + ".md")

p, ca = load_variant(TOPIC, NAME, SEED)
chk = Checker(NAME, SEED, ca, tolerances(TOPIC, NAME, p))

# ---- read the question's SVG: centre (280, 280), radius 200 px
svg = p["chart"]
pts = {}
for cx, cy, lab in re.findall(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="4.2"[^>]*/><text[^>]*>([A-E])</text>', svg):
    pts[lab] = complex((float(cx) - 280) / 200, (280 - float(cy)) / 200)
rho_px = float(re.search(r'r="([\d.]+)" stroke-width="1.3" stroke-dasharray="6 4"', svg).group(1)) / 200
chk.ok(sorted(pts) == list("ABCDE"), f"chart shows points {sorted(pts)}")

Z0 = p["Z0"]
gA = pts["A"]
zA_raw = (1 + gA) / (1 - gA)
grid = [0.2, 0.4, 0.6, 0.8, 1, 1.5, 2]
r = min(grid, key=lambda v: abs(v - zA_raw.real))
x = math.copysign(min(grid, key=lambda v: abs(v - abs(zA_raw.imag))), zA_raw.imag)
zA = complex(r, x)
print(f"  A on the chart: Gamma = {gA:.4f}, z = {zA_raw:.4f} -> grid crossing {zA}")

# (a)
chk.num("zr", r); chk.num("zx", x)
chk.num("RL", Z0 * r); chk.num("XL", Z0 * x)
# (b) VSWR from the dashed circle's radius, and from the grid value of A
S_px = (1 + rho_px) / (1 - rho_px)
g = (zA - 1) / (zA + 1)
rho = abs(g)
chk.num("S", S_px, "(dashed circle radius in the SVG)")
chk.num("rho", rho_px, "(dashed circle radius in the SVG)")
chk.num("S", (1 + rho) / (1 - rho), "(from z_L)")
# (c) the radius through A: angle of Gamma, and the WTG ring (0 at the left end, clockwise, 0.5 per turn)
ang = math.degrees(cmath.phase(g))
wtg = ((180 - ang) / 360 / 2) % 0.5
chk.num("ang", ang); chk.num("wtg", wtg)
# (d) admittance: y = 1/z; its Gamma, and which drawn point is there
gy = (1 / zA - 1) / (1 / zA + 1)
lab_y = min(pts, key=lambda k: abs(pts[k] - gy))
chk.ok(abs(pts[lab_y] - gy) < 0.01, f"y_L = {1 / zA:.4f} is drawn at point {lab_y}")
chk.mc("adm", p["adm_choices"], "opp")
chk.ok([c["text"] for c in p["adm_choices"] if c["correct"] == "true"] == [f"point {lab_y}"], f"PL's admittance answer is point {lab_y}")
# (e), (f) the line impedance at d = lambda/6 by the tangent formula
bd = 2 * math.pi * p["frac"]
t = math.tan(bd)
zd = (zA + 1j * t) / (1 + 1j * zA * t)
gd = (zd - 1) / (zd + 1)
lab_d = min(pts, key=lambda k: abs(pts[k] - gd))
chk.ok(abs(pts[lab_d] - gd) < 0.01, f"z(lambda/6) = {zd:.4f} is drawn at point {lab_d}")
chk.ok([c["text"] for c in p["move_choices"] if c["correct"] == "true"] == [f"point {lab_d}"], f"PL's move answer is point {lab_d}")
chk.num("zinr", zd.real); chk.num("zinx", zd.imag)
# the distractors are where the page says they are
turns = {k: round(math.degrees(cmath.phase(pts[k] / gA))) for k in pts if k != "A"}
print("  turn from A to each point (deg, + = counter-clockwise):", turns)
chk.ok(turns == {"B": 120, "C": -120, "D": 180, "E": -60}, "B +120 (ccw), C -120 (cw), D 180, E -60 (cw)")
# (g) first voltage maximum: scan |1 + Gamma_L e^{-j 4 pi d}| on [0, 0.5)
N = 200000
dbest = max((k / N * 0.5 for k in range(N)), key=lambda d: abs(1 + g * cmath.exp(-4j * math.pi * d)))
chk.num("dmax", dbest, "(numerical scan)")

# ---- the figures: the question's chart, and the solution chart
html_q = F.wrap_server_svg(svg, "The chart as PrairieLearn draws it for seed 1013: the load at A (filled), four more points on the dashed circle of constant |Γ|, "
                                "the inner ring in wavelengths toward the generator and the outer ring in degrees.")
html_s, nums = F.fig_reading()
chk.ok(abs(nums["zC"] - zd) < 1e-9 and abs(nums["dmax"] - ca["dmax"]) < 1e-9 and abs(nums["wtg"] - ca["wtg"]) < 1e-9,
       "solution figure: C, the WTG reading and d_max are the checked values")
put_figures(chk, PAGE, {"question": html_q, "solution": html_s})
if "--png" in sys.argv:
    F.render_png(html_q, "/tmp/b20figs/reading_q.png"); F.render_png(html_s, "/tmp/b20figs/reading.png")
chk.finish()
