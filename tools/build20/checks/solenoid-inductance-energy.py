#!/usr/bin/env python3
"""Check for content/prairielearn/2-magnetostatics/solenoid-inductance-energy.md (seed 883).

Runs generate() with the seed as tools/render_question.py does, then recomputes by its own route:
  H   from the boundary condition across the winding treated as a surface current K = NI/l (H_out = 0, jump = K);
  Psi by integrating B over the cross-section numerically (quad in r);
  L   = N Psi / I, and again as 2W/I^2 with W from a numerical volume integral of mu0 H^2 / 2;
  tau by integrating L dI/dt = -R I numerically (solve_ivp) and finding the 1/e time.
"""
import importlib.util, math, random, sys
import numpy as np
from scipy.integrate import quad, solve_ivp, dblquad
from scipy.optimize import brentq

PL = "/home/claude/akakrabz/pl-ece329/questions/magnetostatics/solenoid-inductance-energy"
SEED = 883
MU0 = 4e-7 * math.pi

spec = importlib.util.spec_from_file_location("server", PL + "/server.py")
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
random.seed(SEED); np.random.seed(SEED % (2**32 - 1))
data = {"params": {}, "correct_answers": {}, "variant_seed": SEED, "options": {}}
mod.generate(data)
p, ca = data["params"], data["correct_answers"]
RTOL = 0.01
ATOL = {"H": 1e-6, "Psi": 1e-9, "Lind": 1e-9, "W": 1e-9, "tau": 1e-9}

N, ell, a, I, R = p["N"], p["L_cm"] * 1e-2, p["a_mm"] * 1e-3, float(p["I"]), float(p["R"])
assert (N, p["L_cm"], p["a_mm"], I, R) == (100, 10, 10, 0.5, 2), "page was written for N=100, l=10 cm, a=10 mm, I=0.5 A, R=2 ohm"

K = N * I / ell                      # A/m, surface current of the winding
H_in = 0.0 + K                       # tangential H jumps by K going inward; H_out = 0
Psi = quad(lambda r: MU0 * H_in * 2 * math.pi * r, 0, a)[0]
Lind = N * Psi / I
W = dblquad(lambda r, z: 0.5 * MU0 * H_in**2 * 2 * math.pi * r, 0, ell, 0, a)[0]
L_from_W = 2 * W / I**2
sol = solve_ivp(lambda t, y: [-R * y[0] / Lind], [0, 10 * Lind / R], [I], dense_output=True, rtol=1e-10, atol=1e-14)
tau = brentq(lambda t: sol.sol(t)[0] - I / math.e, 0, 10 * Lind / R)

mine = {"H": H_in, "Psi": Psi * 1e6, "Lind": Lind * 1e6, "W": W * 1e6, "tau": tau * 1e6}
fails = 0
for k, v in mine.items():
    ref = ca[k]
    ok = abs(v - ref) <= max(RTOL * abs(ref), ATOL[k])
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {k:5s} mine = {v:.6g}   PL = {ref:.6g}")
ok = abs(L_from_W - Lind) <= 1e-6 * Lind
fails += not ok
print(f"{'PASS' if ok else 'FAIL'}  L from 2W/I^2 = {L_from_W*1e6:.6g} uH equals N Psi/I = {Lind*1e6:.6g} uH")

# numbers quoted on the page
B = MU0 * H_in
print(f"INFO  B = {B*1e3:.6g} mT, A = {math.pi*a*a:.6g} m^2, w = {0.5*MU0*H_in**2:.6g} J/m^3, volume = {math.pi*a*a*ell:.6g} m^3")
# how good is the long-solenoid model here? on-axis field of the finite coil at its centre and at an end
Bc = MU0 * N * I / ell * (ell / 2) / math.sqrt((ell / 2)**2 + a**2)
Be = MU0 * N * I / ell * 0.5 * ell / math.sqrt(ell**2 + a**2)
print(f"INFO  finite coil (a/l = {a/ell:g}): on-axis B at centre = {Bc/B:.4f} of mu0 n I, at an end = {Be/B:.4f}")

print(f"INFO  n = {N/ell:g} /m; flux linkage N*Psi = {N*Psi:.6g} Wb")
print(f"INFO  traps: H = N I = {N*I:g} A/m; l in cm: {N*I/(ell*100):g} A/m; L = Psi/I = {Psi/I*1e6:.4g} uH; "
      f"diameter for radius: L = {Lind/4*1e6:.4g} uH; a in mm: factor {(a*1e3)**2/a**2:.3g}")
print(f"INFO  worst draw a/l = 0.2: centre field factor {1/math.sqrt(1+0.4**2):.3f}")
print(f"\n{len(mine) + 1 - fails} PASS, {fails} FAIL")
sys.exit(1 if fails else 0)
