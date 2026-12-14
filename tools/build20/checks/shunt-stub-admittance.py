#!/usr/bin/env python3
"""Check for content/prairielearn/7-final/shunt-stub-admittance.md (PrairieLearn final/shunt-stub-admittance, seed 8561).

My route: the input impedance of line 1 by the tangent formula (in ohms, not normalized), Y1 = 1/Z_in1; the open
stub's input impedance Z = -j Z0 cot(beta l2) (the tangent formula with an infinite load) and its admittance
1/Z; Y = Y1 + Ys, Z_in = 1/Y; everything normalized only at the end (y = Y Z0). For part (e) the shortest open
stub that makes Im Y = 0 is found by a fine scan of the stub length with bisection on the sign change.

    python3 shunt-stub-admittance.py [--write-figs] [--png]
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from _final_smith_common import load_variant, tolerances, Checker, put_figures, SITE  # noqa: E402
import _final_smith_moves as F  # noqa: E402

TOPIC, NAME, SEED = "final", "shunt-stub-admittance", 8561
PAGE = os.path.join(SITE, "content/prairielearn/7-final", NAME + ".md")

p, ca = load_variant(TOPIC, NAME, SEED)
chk = Checker(NAME, SEED, ca, tolerances(TOPIC, NAME, p))
Z0 = p["Z0"]
ZL = complex(p["ZL_re"], p["ZL_im"])
l1, l2 = float(p["f1"]), float(p["f2"])           # wavelengths
chk.ok((Z0, ZL, l1, l2, p["short"]) == (50, 40 - 100j, 0.15, 0.1, False), f"given: Z0 {Z0}, ZL {ZL}, l1 {l1}, l2 {l2}, short {p['short']}")


def zin_ohms(Zload, l):
    t = math.tan(2 * math.pi * l)
    return Z0 * (Zload + 1j * Z0 * t) / (Z0 + 1j * Zload * t)


def open_stub_Y(l):
    return 1 / (-1j * Z0 / math.tan(2 * math.pi * l))


# (a)
Zin1 = zin_ohms(ZL, l1)
y1 = Z0 / Zin1
chk.num("g1", y1.real); chk.num("b1", y1.imag)
# (b), (c)
ys = open_stub_Y(l2) * Z0
chk.ok(abs(ys.real) < 1e-12, "the stub has no conductance")
chk.num("bs", ys.imag)
chk.mc("kind", p["kind_choices"], "cap" if ys.imag > 0 else "ind")
# (d)
Y = 1 / Zin1 + open_stub_Y(l2)
chk.num("gt", (Y * Z0).real); chk.num("bt", (Y * Z0).imag)
Zin = 1 / Y
chk.num("Rin", Zin.real); chk.num("Xin", Zin.imag)
# (e) shortest open stub with Im(Y1 + Ys) = 0: scan l in (0, 0.5), bisect the first sign change that is not a pole
f = lambda l: (1 / Zin1 + open_stub_Y(l)).imag
N = 50000
grid = [(k + 0.5) / N * 0.5 for k in range(N)]
root = None
for a, b in zip(grid, grid[1:]):
    fa, fb = f(a), f(b)
    if fa * fb < 0 and abs(fa) < 1 and abs(fb) < 1:          # a real zero crossing, not the jump at the pole
        for _ in range(80):
            m = (a + b) / 2
            if f(a) * f(m) <= 0:
                b = m
            else:
                a = m
        root = (a + b) / 2
        break
chk.num("ls", root, "(scan + bisection)")
Y2 = 1 / Zin1 + open_stub_Y(root)
chk.ok(abs(Y2.imag) < 1e-9, f"with l2 = {root:.5f} lambda the input admittance is real: {Y2 * 1000:.4f} mS")
chk.num("R2", (1 / Y2).real)
# numbers on the page
zL = ZL / Z0
gL = (zL - 1) / (zL + 1)
import cmath  # noqa: E402
chk.page("|Gamma_L|", abs(gL), 0.747, 5e-4)
chk.page("angle Gamma_L", math.degrees(cmath.phase(gL)), -47.7, 0.05)
gin = (Zin1 / Z0 - 1) / (Zin1 / Z0 + 1)
chk.page("angle Gamma_in,1", math.degrees(cmath.phase(gin)), -155.7, 0.05)
chk.page("z_in,1 real", (Zin1 / Z0).real, 0.151, 5e-4)
chk.page("z_in,1 imag", (Zin1 / Z0).imag, -0.211, 5e-4)
chk.page("z_in real", (Zin / Z0).real, 0.113, 5e-4)
chk.page("z_in imag", (Zin / Z0).imag, -0.193, 5e-4)
chk.page("beta l for (e), deg", 360 * root, 107.7, 0.05)
chk.page("WTG of z_L", ((180 - math.degrees(cmath.phase(gL))) / 720) % 0.5, 0.316, 5e-4)

html_q = F.wrap_server_svg(p["circuit"], "The circuit as PrairieLearn draws it: line 1 (Z<sub>0</sub>, length ℓ<sub>1</sub>) ends in Z<sub>L</sub>; the stub "
                                         "(Z<sub>0</sub>, length ℓ<sub>2</sub>, open-circuited end) is joined to it in parallel at the input terminals.")
html_s, nums = F.fig_stub()
chk.ok(abs(nums["y1"] - y1) < 1e-9 and abs(nums["zt"] - Zin / Z0) < 1e-9, "solution figure: y_1 and z_in are the checked values")
put_figures(chk, PAGE, {"question": html_q, "solution": html_s})
if "--png" in sys.argv:
    F.render_png(html_s, "/tmp/b20figs/stub.png")
chk.finish()
