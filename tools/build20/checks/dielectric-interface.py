#!/usr/bin/env python3
"""Check for content/prairielearn/1-electrostatics/dielectric-interface.md (seed 2704).

Own route, with the data typed in from the rendered statement (eps1 = 6 eps0 above, eps2 = 8 eps0 below,
E1 = 3x + 5y + 4z V/m, no free charge, n = +z):
  E2 solved from the two conditions as a linear system in (E2x, E2y, E2z);
  D = eps E, P = D - eps0 E on each side;
  rho_sb from the pillbox rule n.(P1 - P2) = -rho_sb, and again from Gauss for eps0 E with only bound charge:
  eps0 (E1z - E2z) = rho_sb (free charge zero).
Everything is in units of eps0 (eps0 = 1 in the arithmetic), as the boxes ask.
"""
import importlib.util
import math
import random
import sys

import numpy as np

NAME, SEED = "dielectric-interface", 2704
SERVER = f"/home/claude/akakrabz/pl-ece329/questions/electrostatics/{NAME}/server.py"


def run_server(seed):
    spec = importlib.util.spec_from_file_location("server", SERVER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(seed)
    np.random.seed(seed % (2**32 - 1))
    data = {"params": {}, "correct_answers": {}, "variant_seed": seed, "options": {}}
    mod.generate(data)
    return data


data = run_server(SEED)
P, CA = data["params"], data["correct_answers"]
fails = 0


def check(label, mine, pl, rtol=0.01, atol=1e-6):
    global fails
    ok = abs(mine - pl) <= max(atol, rtol * abs(pl))
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {label}: mine = {mine:.6g}, PL = {pl:.6g}")


def check_bool(label, ok):
    global fails
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {label}")


er1, er2 = 6.0, 8.0
E1 = np.array([3.0, 5.0, 4.0])
check_bool("statement matches server params",
           (P["er1"], P["er2"], P["E1x"], P["E1y"], P["E1z"]) == (6, 8, 3, 5, 4))
n = np.array([0.0, 0.0, 1.0])

# unknown E2; equations: n x (E1 - E2) = 0 (x and y rows), n.(er1 E1 - er2 E2) = 0
A = np.array([[1.0, 0, 0], [0, 1.0, 0], [0, 0, er2]])
b = np.array([E1[0], E1[1], er1 * E1[2]])
E2 = np.linalg.solve(A, b)
check_bool("tangential E continuous: n x (E1 - E2) = 0", np.allclose(np.cross(n, E1 - E2), 0))
check_bool("normal D continuous: n.(D1 - D2) = 0", abs(n @ (er1 * E1 - er2 * E2)) < 1e-12)
print(f"      E2 = {E2} V/m")
check("(a) E2x [V/m]", E2[0], CA["E2x"])
check("(a) E2z [V/m]", E2[2], CA["E2z"])

D1, D2 = er1 * E1, er2 * E2
print(f"      D1/eps0 = {D1}, D2/eps0 = {D2}")
check("(b) D1z / eps0", D1[2], CA["D1z"])
check("(b) D2x / eps0", D2[0], CA["D2x"])

P1, P2 = D1 - E1, D2 - E2
print(f"      P1/eps0 = {P1}, P2/eps0 = {P2}")
check("(c) P1x / eps0", P1[0], CA["P1x"])
check("(c) P2z / eps0", P2[2], CA["P2z"])
rho_sb = -(n @ (P1 - P2))
check("(c) rho_sb / eps0 (pillbox on P)", rho_sb, CA["rho_sb"])
check("(c) rho_sb / eps0 (jump of eps0 E_z, no free charge)", E1[2] - E2[2], CA["rho_sb"])

# angles from the normal, for the page
th1 = math.degrees(math.atan2(math.hypot(E1[0], E1[1]), E1[2]))
th2 = math.degrees(math.atan2(math.hypot(E2[0], E2[1]), E2[2]))
print(f"      angle from the normal: theta1 = {th1:.2f} deg, theta2 = {th2:.2f} deg; "
      f"tan1/tan2 = {math.tan(math.radians(th1)) / math.tan(math.radians(th2)):.4f} (eps1/eps2 = {er1 / er2:.4f})")

print("FAILS:", fails)
sys.exit(1 if fails else 0)
