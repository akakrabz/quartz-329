"""Build-20 check: worked variant of midterm2/nested-solenoids-lenz, seed 3403.

Own route: H(r) built region by region from the ideal-solenoid rule (n I inside the winding, 0 outside),
the loop's flux by numerical integration of B(r) 2 pi r dr over its disk at two instants, and the emf by a
finite difference in time. Lenz: the sign of -dPsi/dt for a single inner turn with I1 increasing.
Run with --fig to print the figure block (and write a PNG preview to /tmp).
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from m2_ampere_faraday_util import Checker, figure_block, load, preview_png, question_svgs  # noqa: E402

NAME, SEED, TOPIC = "nested-solenoids-lenz", 3403, "midterm2"
data = load(TOPIC, NAME, SEED)
p, ca = data["params"], data["correct_answers"]
MU0 = 4e-7 * math.pi

n1, n2 = p["n1"], p["n2"]
a1, a2 = p["a1"] * 1e-2, p["a2"] * 1e-2            # m
s1 = p["s1"]                                       # +1: I1 ccw seen from +axis, so H along +axis


def Haxis(r, I1, I2):
    """signed axis component of H (A/m) at radius r (m); currents counted in I1's sense."""
    return s1 * (n1 * I1 * (r < a1) + n2 * I2 * (r < a2))


def flux(r0, I1, I2, N=20000):
    """flux through the disk r < r0, dS along s1 * axis (the loop traversed in I1's sense)."""
    dr = r0 / N
    return sum(MU0 * s1 * Haxis((k + 0.5) * dr, I1, I2) * 2 * math.pi * (k + 0.5) * dr * dr for k in range(N))


chk = Checker(NAME, SEED)
assert (p["axis"], s1, p["region"], p["change"]) == ("x", 1, "annulus", "increases")
I1 = p["I1"]
chk.num("(a) H_x in the core with I2 = 1 A [kA/m]", Haxis(0.5 * a2, I1, p["I2"]) / 1e3, ca["Ha"], 0.01, 1e-6)

# (b) solve Haxis(core) = 0 for I2 by bisection
lo, hi = -100.0, 100.0
for _ in range(200):
    mid = 0.5 * (lo + hi)
    if Haxis(0.5 * a2, I1, lo) * Haxis(0.5 * a2, I1, mid) <= 0:
        hi = mid
    else:
        lo = mid
I2c = 0.5 * (lo + hi)
chk.num("(b) I2 that cancels the core field [A]", I2c, ca["I2c"], 0.01, 1e-6)
chk.num("(c) H_x between the windings with that I2 [kA/m]", Haxis(0.5 * (a1 + a2), I1, I2c) / 1e3, ca["Hc"], 0.01, 1e-6)
chk.true("(c) H = 0 outside both windings", Haxis(1.5 * a1, I1, I2c) == 0)

# (d) inner coil shorted, I1 increasing: emf around one inner turn, in I1's sense
dt = 1e-3
emf_turn = -(flux(a2 * 0.999999, I1 + dt, 0) - flux(a2 * 0.999999, I1, 0)) / dt
mine_d = [ch["text"] for ch in p["lenz_choices"]
          if (emf_turn < 0 and ch["text"].startswith("It circulates opposite"))
          or (emf_turn > 0 and ch["text"].startswith("It circulates in the same sense"))]
chk.mc("(d) induced current in the shorted inner coil", mine_d,
       [ch["text"] for ch in p["lenz_choices"] if ch["correct"] == "true"])

# (e) emf of the coaxial loop while both currents ramp
r0 = p["r0"] * 1e-2
al1, al2 = p["al1"], p["al2"]
tau = 1e-3
emf = -(flux(r0, I1 + al1 * tau, p["I2"] + al2 * tau) - flux(r0, I1, p["I2"])) / tau
chk.num("(e) emf around the loop, in I1's sense [uV]", emf * 1e6, ca["emf"], 0.02, 1e-6)
print(f"     parts of the flux rate: outer coil {MU0 * math.pi * n1 * al1 * r0**2 * 1e6:.4f} uWb/s, "
      f"inner coil {MU0 * math.pi * n2 * al2 * a2**2 * 1e6:.4f} uWb/s")

if "--fig" in sys.argv:
    q = question_svgs(TOPIC, NAME, data)[0]
    preview_png(q, "/tmp/sol_q.png", width=440)
    print(figure_block(q, "The variant's figure: end view from the $+x$ side. Outer winding of radius $a_1$ with the "
                          "arrow showing $I_1$ counterclockwise, inner winding of radius $a_2$, and the dashed loop of "
                          "radius $r_0$ used in part (e). The symbol in the centre is $+\\hat x$, toward you."))

chk.done()
