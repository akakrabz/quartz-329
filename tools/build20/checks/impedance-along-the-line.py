#!/usr/bin/env python3
"""Check for content/prairielearn/7-final/impedance-along-the-line.md (PrairieLearn final/impedance-along-the-line, seed 2790).

My route: the tangent form of the line equation, z_in = (z_L + j tan bl)/(1 + j z_L tan bl), for the input
impedance (no rotation of Gamma); Gamma at each end from (z - 1)/(z + 1); Y = 1/Z in mS; the VSWR from |Gamma|
and, independently, from the largest and smallest |V| found by scanning |1 + Gamma(d)| along half a wavelength.

    python3 impedance-along-the-line.py [--write-figs] [--png]
"""
import cmath
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from _final_smith_common import load_variant, tolerances, Checker, put_figures, SITE  # noqa: E402
import _final_smith_moves as F  # noqa: E402

TOPIC, NAME, SEED = "final", "impedance-along-the-line", 2790
PAGE = os.path.join(SITE, "content/prairielearn/7-final", NAME + ".md")

p, ca = load_variant(TOPIC, NAME, SEED)
chk = Checker(NAME, SEED, ca, tolerances(TOPIC, NAME, p))
chk.ok(p["mode"] == "to_input" and not p["freq_mode"], f"case: mode {p['mode']}, length given in wavelengths ({p['frac']} lambda)")

Z0 = p["Z0"]
ZL = complex(p["Zk_re"], p["Zk_im"])
ell = p["frac"]                                  # in wavelengths
bl = 2 * math.pi * ell
chk.num("betal", math.degrees(bl))
zL = ZL / Z0
chk.num("zr", zL.real); chk.num("zx", zL.imag)
gL = (zL - 1) / (zL + 1)
chk.num("Gmag", abs(gL)); chk.num("Gang", math.degrees(cmath.phase(gL)))
# (d) the expected move: toward the generator (clockwise), by 2*beta*l
chk.mc("dir", p["dir_choices"], ["clockwise", 720 * ell])
# (e), (f) input impedance by the tangent formula, then its Gamma
t = math.tan(bl)
zin = (zL + 1j * t) / (1 + 1j * zL * t)
gin = (zin - 1) / (zin + 1)
chk.num("Gang2", math.degrees(cmath.phase(gin)), "(angle of Gamma of the tangent-formula z_in)")
chk.ok(abs(abs(gin) - abs(gL)) < 1e-12, f"|Gamma_in| = |Gamma_L| = {abs(gL):.4f}")
Zin = Z0 * zin
chk.num("R2", Zin.real); chk.num("X2", Zin.imag)
Yin = 1000 / Zin
chk.num("G2", Yin.real); chk.num("B2", Yin.imag)
# (h) VSWR two ways
chk.num("S", (1 + abs(gL)) / (1 - abs(gL)), "(from |Gamma_L|)")
N = 100000
v = [abs(1 + gL * cmath.exp(-4j * math.pi * k / N / 2)) for k in range(N)]
chk.num("S", max(v) / min(v), "(V_max/V_min from a scan of |1 + Gamma(d)|)")
# numbers quoted on the page
chk.page("y_in = 1/z_in, real part", (1 / zin).real, 0.544, 5e-4)
chk.page("y_in = 1/z_in, imag part", (1 / zin).imag, -1.073, 5e-4)
chk.page("WTG of z_L", ((180 - math.degrees(cmath.phase(gL))) / 720) % 0.5, 0.209, 5e-4)
chk.page("tan(beta l)", t, -0.7265, 5e-5)

html, nums = F.fig_along()
chk.ok(abs(nums["zi"] - zin) < 1e-9 and abs(nums["S"] - ca["S"]) < 1e-9, "solution figure: z_in and the VSWR are the checked values")
put_figures(chk, PAGE, {"solution": html})
if "--png" in sys.argv:
    F.render_png(html, "/tmp/b20figs/along.png")
chk.finish()
