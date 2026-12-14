#!/usr/bin/env python3
"""Check for content/prairielearn/1-electrostatics/nonuniform-slab.md (seed 1869).

Runs generate() as tools/render_question.py does.  Own route, all numerical:
  (a) rho_s^tot = integral of rho over -a..a (scipy quad);
  (b) E_x(x) from the differential form, dE_x/dx = rho/eps0 with E_x(0) = 0 (odd symmetry), integrated with
      solve_ivp, and independently from the pillbox, E_x = (1/2eps0) * integral of rho over -x..x;
  (c) V(b) = -integral_0^b E_x dx, done numerically on the solve_ivp solution.
Also checks the closed forms written on the page.  Tolerance relabs, rtol 0.01.
"""
import importlib.util
import math
import random
import sys

import numpy as np
from scipy.integrate import quad, solve_ivp

NAME, SEED = "nonuniform-slab", 1869
QDIR = f"/home/claude/akakrabz/pl-ece329/questions/electrostatics/{NAME}"

spec = importlib.util.spec_from_file_location("server", f"{QDIR}/server.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
random.seed(SEED)
np.random.seed(SEED % (2**32 - 1))
data = {"params": {}, "correct_answers": {}, "variant_seed": SEED, "options": {}}
mod.generate(data)
p, ca = data["params"], data["correct_answers"]

fails = 0


def check(label, mine, pl, rtol=0.01, atol=1e-6):
    global fails
    ok = abs(mine - pl) <= max(atol, rtol * abs(pl))
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {label}: mine = {mine:.6g}, PrairieLearn = {pl:.6g}")


EPS0 = 8.854e-12                     # the value the statement gives
k = p["k"]
rho0 = p["rho0_nC"] * 1e-9
a = p["a_mm"] * 1e-3
b = p["b_over_a"] * a
xin = a * p["xin_num"] / p["xin_den"]
print(f"params: k = {k}, rho0 = {p['rho0_nC']} nC/m^3, a = {p['a_mm']} mm, b = {p['b_over_a']}a, x_in = {p['xin_num']}/{p['xin_den']} a")


def rho(x):
    return rho0 * abs(x / a) ** k if abs(x) < a else 0.0


# (a)
sig, _ = quad(rho, -a, a, points=[0])
check("(a) rho_s_tot [nC/m^2]", sig * 1e9, ca["sigma"])

# (b) pillbox
E_pill = lambda x: quad(rho, -min(x, a), min(x, a), points=[0])[0] / (2 * EPS0)   # rho = 0 beyond |x| = a
# (b) differential form
sol = solve_ivp(lambda x, E: [rho(x) / EPS0], (0, b), [0.0], dense_output=True, rtol=1e-11, atol=1e-14,
                max_step=a / 200)
E_ode = lambda x: float(sol.sol(x)[0])
print(f"E at x_in: pillbox {E_pill(xin):.6g} V/m, ODE {E_ode(xin):.6g} V/m; E outside: pillbox {E_pill(2*a):.6g}, ODE {E_ode(1.5*a):.6g}")
check("(b) |E(x_in)| [V/m] (pillbox)", E_pill(xin), ca["E_in"])
check("(b) |E(x_in)| [V/m] (dE/dx = rho/eps0)", E_ode(xin), ca["E_in"])
check("(b) |E(x>a)| [V/m] (pillbox)", E_pill(2 * a), ca["E_out"])
check("(b) |E(x>a)| [V/m] (dE/dx = rho/eps0)", E_ode(1.5 * a), ca["E_out"])

# (c)
Va = -quad(E_ode, 0, a, limit=200)[0]
Vb = Va - quad(E_ode, a, b, limit=200)[0]
print(f"V(a) = {Va:.6g} V, V(b) - V(a) = {Vb - Va:.6g} V")
check("(c) V(b) [V]", Vb, ca["V_b"])

# closed forms as written on the page (k = 1)
check("page: rho0 a = 0.1 nC/m^2", rho0 * a * 1e9, ca["sigma"])
check("page: rho0 x^2/(2 eps0 a) at a/4", rho0 * xin**2 / (2 * EPS0 * a), ca["E_in"])
check("page: rho0 a/(2 eps0)", rho0 * a / (2 * EPS0), ca["E_out"])
check("page: V(a) = -rho0 a^2/(6 eps0)", -rho0 * a**2 / (6 * EPS0), Va)
check("page: V(b) = rho0 a^2/(3 eps0) - rho0 a b/(2 eps0)", rho0 * a**2 / (3 * EPS0) - rho0 * a * b / (2 * EPS0), ca["V_b"])
print(f"page numbers: rho0 a^2/eps0 = {rho0*a**2/EPS0:.6g} V, rho0 a b/(2 eps0) = {rho0*a*b/(2*EPS0):.6g} V, "
      f"rho0 a/(2 eps0) = {rho0*a/(2*EPS0):.6g} V/m, (b-a) E_out = {(b-a)*rho0*a/(2*EPS0):.6g} V")

print(f"{fails} failures")
sys.exit(1 if fails else 0)
