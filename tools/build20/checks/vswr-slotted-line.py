#!/usr/bin/env python3
"""Check for content/prairielearn/7-final/vswr-slotted-line.md (PrairieLearn final/vswr-slotted-line, seed 3265).

My route: lambda from the spacing of the two measured minima; |Gamma_L| from the VSWR; the angle of Gamma_L found
numerically, as the theta for which |1 + |G| e^{j(theta - 2 beta d)}| has its minimum at the first measured d_min
(a scan over theta, then a scan over d to confirm); z_L from Gamma_L; d_max by scanning |V(d)| for its largest
value in [0, lambda/2); |V+| and <P> from the two probe readings through V(d) = V+ (1 + Gamma(d)) and
<P> = Re{V I*}/2 evaluated at a voltage maximum. Statement verdicts are mine, compared with PL's.

    python3 vswr-slotted-line.py [--write-figs] [--png]
"""
import cmath
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from _final_smith_common import load_variant, tolerances, Checker, put_figures, SITE  # noqa: E402
import _final_smith_moves as F  # noqa: E402

TOPIC, NAME, SEED = "final", "vswr-slotted-line", 3265
PAGE = os.path.join(SITE, "content/prairielearn/7-final", NAME + ".md")

p, ca = load_variant(TOPIC, NAME, SEED)
chk = Checker(NAME, SEED, ca, tolerances(TOPIC, NAME, p))
Z0 = p["Z0"]
Vmax, Vmin = float(p["Vmax"]), float(p["Vmin"])
d1, d2 = float(p["d1"]), float(p["d2"])            # cm
chk.ok((Z0, Vmax, Vmin, d1, d2) == (100, 12.0, 4.0, 0.6, 3.6), f"given: Z0 {Z0}, Vmax {Vmax}, Vmin {Vmin}, minima {d1}, {d2} cm")

# (a)
lam = 2 * (d2 - d1)                                 # cm
chk.num("lam", lam)
chk.num("f", 3e8 / (lam / 100) / 1e9)
# (b)
S = Vmax / Vmin
rho = (S - 1) / (S + 1)
chk.num("S", S); chk.num("Gmag", rho)
# (d) the angle: scan theta so that the first minimum of |V(d)| on [0, lambda/2) falls at d1
def vabs(theta, d):
    return abs(1 + rho * cmath.exp(1j * (theta - 4 * math.pi * d / lam)))


def first_min(theta):
    """position of the first minimum of |V(d)| in [0, lambda/2): coarse grid, then golden-section refinement"""
    n = 2000
    k = min(range(n), key=lambda k: vabs(theta, k / n * lam / 2))
    a, b = (k - 1) / n * lam / 2, (k + 1) / n * lam / 2
    r = (math.sqrt(5) - 1) / 2
    for _ in range(80):
        c, d = b - r * (b - a), a + r * (b - a)
        if vabs(theta, c) < vabs(theta, d):
            b = d
        else:
            a = c
    return ((a + b) / 2) % (lam / 2)


# coarse scan of theta, then bisection on first_min(theta) = d1 (first_min grows with theta between wraps)
grid = [math.radians(-180 + k) for k in range(360)]
k0 = min(range(360), key=lambda k: abs(first_min(grid[k]) - d1))
lo, hi = grid[k0] - math.radians(1), grid[k0] + math.radians(1)
for _ in range(60):
    mid = (lo + hi) / 2
    if first_min(mid) < d1:
        lo = mid
    else:
        hi = mid
theta = (lo + hi) / 2
gL = rho * cmath.exp(1j * theta)
chk.num("Gang", math.degrees(theta), "(theta that puts the first |V| minimum at 0.6 cm)")
zL = (1 + gL) / (1 - gL)
chk.num("RL", Z0 * zL.real); chk.num("XL", Z0 * zL.imag)
# (c) capacitive: Im Z_L < 0
chk.mc("kind", p["kind_choices"], "cap" if zL.imag < 0 else "ind")
# (e) nearest maximum: scan |V(d)|
n = 60000
dmax = max((k / n * lam / 2 for k in range(n)), key=lambda d: abs(1 + gL * cmath.exp(-4j * math.pi * d / lam)))
chk.num("dmax", dmax, "(scan of |1 + Gamma(d)|)")
# (f) power
chk.num("refl", 100 * rho ** 2)
Vp = Vmax / (1 + rho)                               # |V+| from the maximum reading
chk.num("Vplus", Vp)
chk.ok(abs(Vp * (1 - rho) - Vmin) < 1e-12, "the same |V+| reproduces V_min")
# <P> = Re{V I*}/2 at the maximum, where V = Vmax and I = Vmax/(Z0 S) in phase
P = 0.5 * Vmax * (Vmax / (Z0 * S)) * 1000
chk.num("P", P, "(at the voltage maximum: |V|^2 / (2 Z0 S))")
P_load = 0.5 * (abs(Vp * (1 + gL)) ** 2) * (1 / (Z0 * zL)).real * 1000
chk.num("P", P_load, "(at the load: |V_L|^2 Re(Y_L)/2)")
# (g) my verdicts on the whole pool
mine = {"spacing_max": True, "max_to_min": False, "zmin": True, "zmax": False, "imin": True, "gamma_const": False,
        "power_const": True, "short": True, "vswr_matched": False, "vswr_open": True, "real_load": True,
        "same_s_same_load": False}
chk.truth("facts", p["facts"], mine)
# numbers quoted on the page
chk.page("z_L real", zL.real, 0.481, 5e-4)
chk.page("z_L imag", zL.imag, -0.610, 5e-4)
chk.page("Gamma_L real", gL.real, -0.155, 5e-4)
chk.page("Gamma_L imag", gL.imag, -0.476, 5e-4)

html, nums = F.fig_vswr()
chk.ok(abs(nums["zL"] - zL) < 1e-6, "solution figure: z_L is the checked value")
put_figures(chk, PAGE, {"solution": html})
if "--png" in sys.argv:
    F.render_png(html, "/tmp/b20figs/vswr.png")
chk.finish()
