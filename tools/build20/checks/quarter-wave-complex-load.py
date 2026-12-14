#!/usr/bin/env python3
"""Check for content/prairielearn/7-final/quarter-wave-complex-load.md (PrairieLearn final/quarter-wave-complex-load, seed 1732).

My route: lambda = v/f; d_max and d_min by scanning |1 + Gamma(d)| for its largest and smallest value in
[0, lambda/2); the line impedance there by the tangent formula (and a check that it is real); Z_q as the geometric
mean, verified by chaining load -> d of Z0 line -> lambda/4 of Z_q line and getting Z_in = Z0; the VSWR inside the
section from the reflection coefficient of its load measured against Z_q. Statement verdicts are mine.

    python3 quarter-wave-complex-load.py [--write-figs] [--png]
"""
import cmath
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from _final_smith_common import load_variant, tolerances, Checker, put_figures, SITE  # noqa: E402
import _final_smith_moves as F  # noqa: E402

TOPIC, NAME, SEED = "final", "quarter-wave-complex-load", 1732
PAGE = os.path.join(SITE, "content/prairielearn/7-final", NAME + ".md")

p, ca = load_variant(TOPIC, NAME, SEED)
chk = Checker(NAME, SEED, ca, tolerances(TOPIC, NAME, p))
Z0 = p["Z0"]
ZL = complex(p["ZL_re"], p["ZL_im"])
v, f = float(p["v8"]) * 1e8, float(p["fM"]) * 1e6
chk.ok((Z0, ZL, v, f) == (50, 20 - 50j, 2.5e8, 5e8), f"given: Z0 {Z0}, ZL {ZL}, v {v:g}, f {f:g}")
lam = v / f * 100                                    # cm


def zline(Zload, Zc, d_cm):
    """impedance looking into d_cm of line Zc ending in Zload (tangent formula)"""
    t = math.tan(2 * math.pi * d_cm / lam)
    return Zc * (Zload + 1j * Zc * t) / (Zc + 1j * Zload * t)


# (a)
g = (ZL - Z0) / (ZL + Z0)
rho = abs(g)
S = (1 + rho) / (1 - rho)
chk.num("Gmag", rho); chk.num("S", S); chk.num("refl", 100 * rho ** 2)
# (b) scan |V(d)| / |V+| = |1 + g e^{-j 4 pi d / lam}|
N = 200000
ds = [k / N * lam / 2 for k in range(N)]
V = lambda d: abs(1 + g * cmath.exp(-4j * math.pi * d / lam))
dmax = max(ds, key=V); dmin = min(ds, key=V)
chk.num("dmax", dmax, "(scan)"); chk.num("dmin", dmin, "(scan)")
# (c) line impedance at the two extremes
Zmax, Zmin = zline(ZL, Z0, dmax), zline(ZL, Z0, dmin)
chk.ok(abs(Zmax.imag) < 0.05 and abs(Zmin.imag) < 0.01, f"Z(d_max) = {Zmax:.4f}, Z(d_min) = {Zmin:.4f}: both real")
chk.num("Zmax", Zmax.real); chk.num("Zmin", Zmin.real)
# (d) the first crossing met going toward the generator is a minimum (low impedance)
chk.mc("first", p["first_choices"], "min_lo" if dmin < dmax else "max_hi")
# (e) the sections, and proof that each matches
Zq1, Zq2 = math.sqrt(Z0 * Zmax.real), math.sqrt(Z0 * Zmin.real)
chk.num("Zq1", Zq1); chk.num("Zq2", Zq2)
chk.num("lq", lam / 4)
for Zq, d in ((Zq1, dmax), (Zq2, dmin)):
    Zin = zline(zline(ZL, Z0, d), Zq, lam / 4)
    chk.ok(abs(Zin - Z0) < 0.05, f"section Zq = {Zq:.3f} at d = {d:.3f} cm: Z_in = {Zin:.4f}")
# (f) VSWR inside the section, both designs
for Zq, Zend in ((Zq1, Zmax.real), (Zq2, Zmin.real)):
    gq = abs((Zend - Zq) / (Zend + Zq))
    chk.num("Sq", (1 + gq) / (1 - gq), f"(section Zq = {Zq:.2f} ending in {Zend:.2f})")
# (g) my verdicts on the pool
mine = {"main_flat": True, "load_side": True, "at_load": False, "all_freq": False, "all_power": True,
        "section_flat": False, "half_wave": True, "anywhere": False, "half_farther": True, "same_zq": False}
chk.truth("facts", p["facts"], mine)
# the "at_load" statement: Zq^2/ZL with Zq = sqrt(Z0 |ZL|) is complex, so no match
Zq_bad = math.sqrt(Z0 * abs(ZL))
chk.ok(abs((Zq_bad ** 2 / ZL) - Z0) > 10, f"a section at the load: Zq = {Zq_bad:.2f}, Z_in = {Zq_bad ** 2 / ZL:.2f} (not 50)")
# numbers on the page
chk.page("d_max / lambda", dmax / lam, 0.381, 5e-4)
chk.page("d_min / lambda", dmin / lam, 0.131, 5e-4)
chk.page("angle of Gamma_L", math.degrees(cmath.phase(g)), -85.4, 0.05)
chk.page("WTG of z_L", ((180 - math.degrees(cmath.phase(g))) / 720) % 0.5, 0.369, 5e-4)
chk.page("bad Zq", Zq_bad, 51.9, 0.05)
chk.page("bad Z_in real", (Zq_bad ** 2 / ZL).real, 18.6, 0.05)
chk.page("bad Z_in imag", (Zq_bad ** 2 / ZL).imag, 46.4, 0.05)

html, nums = F.fig_qw()
chk.ok(abs(nums["fmax"] * lam - ca["dmax"]) < 1e-9 and abs(nums["fmin"] * lam - ca["dmin"]) < 1e-9, "solution figure: d_max and d_min are the checked values")
put_figures(chk, PAGE, {"solution": html})
if "--png" in sys.argv:
    F.render_png(html, "/tmp/b20figs/qw.png")
chk.finish()
