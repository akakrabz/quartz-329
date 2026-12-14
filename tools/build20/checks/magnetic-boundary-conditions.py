#!/usr/bin/env python3
"""Check for content/prairielearn/1-electrostatics/magnetic-boundary-conditions.md (seed 1928).

Own route, with the data typed in from the rendered statement:
  (a) H1 solved from the boundary conditions as a linear system (n x (H1 - H2) = Js and n.(H1 - H2) = 0,
      least squares), and again by superposition: the given field = the sheet's own field (1/2 Js x n_toward)
      + a smooth background that is the same on both sides;
  (b) Js = n x (H1 - H2) with each side in turn called medium 1 (both must agree), and normal-H continuity;
  (c) every statement in the pool gets my verdict (key -> True/False);
  (d) the matching: each law's key -> the condition it produces.
"""
import importlib.util
import random
import sys

import numpy as np

NAME, SEED = "magnetic-boundary-conditions", 1928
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


def check(label, mine, pl, rtol=0.01, atol=0.01):
    global fails
    ok = abs(mine - pl) <= max(atol, rtol * abs(pl))
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {label}: mine = {mine:.6g}, PL = {pl:.6g}")


def check_bool(label, ok):
    global fails
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {label}")


# ---- (a) statement: plane z = 0, Js = 2 x + 4 y A/m, n = +z, H2 (below) = -5 x - 8 z A/m, find H1
Js = np.array([2.0, 4.0, 0.0])
n = np.array([0.0, 0.0, 1.0])
H2 = np.array([-5.0, 0.0, -8.0])
check_bool("(a) statement matches server params",
           P["Js_a_tex"] == r"2\,\hat{x} + 4\,\hat{y}" and P["H2_tex"] == r"-5\,\hat{x} - 8\,\hat{z}" and not P["given_above"])


def cross_matrix(v):
    return np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])


# unknown d = H1 - H2:  [n]_x d = Js  (rank 2) and n . d = 0
Amat = np.vstack([cross_matrix(n), n])
rhs = np.concatenate([Js, [0.0]])
d, *_ = np.linalg.lstsq(Amat, rhs, rcond=None)
H1 = H2 + d
check_bool("(a) linear system is consistent (residual 0)", np.allclose(Amat @ d, rhs))
for i, ax in enumerate("xyz"):
    check(f"(a) H1{ax} [A/m] (boundary-condition solve)", H1[i], CA[f"Ha{ax}"])
# superposition route: sheet field is +1/2 Js x z above, +1/2 Js x (-z) below
sheet_above = 0.5 * np.cross(Js, n)
sheet_below = 0.5 * np.cross(Js, -n)
background = H2 - sheet_below
H1_sup = background + sheet_above
for i, ax in enumerate("xyz"):
    check(f"(a) H1{ax} [A/m] (sheet + background)", H1_sup[i], CA[f"Ha{ax}"])
print(f"      (a) jump H1t - H2t = {d}; sheet field above {sheet_above}, below {sheet_below}")

# ---- (b) statement: plane x = 0, H(x=0-) = -2x + y + 3z, H(x=0+) = -2x + y + 8z
Hneg = np.array([-2.0, 1.0, 3.0])
Hpos = np.array([-2.0, 1.0, 8.0])
check_bool("(b) statement matches server params", P["u"] == "x" and P["Hneg"] == [-2, 1, 3] and P["Hpos"] == [-2, 1, 8])
xh = np.array([1.0, 0, 0])
Js_b1 = np.cross(xh, Hpos - Hneg)          # medium 1 = x > 0, n = +x
Js_b2 = np.cross(-xh, Hneg - Hpos)         # medium 1 = x < 0, n = -x
check_bool("(b) both labelings give the same Js", np.allclose(Js_b1, Js_b2))
check_bool("(b) normal H continuous (H_x equal)", Hpos[0] == Hneg[0])
check("(b) Js_y [A/m]", Js_b1[1], CA["Jb1"])
check("(b) Js_z [A/m]", Js_b1[2], CA["Jb2"])
check_bool("(b) Js lies in the plane (Js_x = 0)", abs(Js_b1[0]) < 1e-12)

# ---- (c) verdicts
mine_c = {"Et": True, "Dn": True, "Bn": True, "Ht": True, "par": True, "swap": True,
          "En": False, "Dt": False, "Bt": False, "Hn": False, "order": False, "units": False}
# numerical support: component of the jump along Js is zero; n x Js is minus Js x n
check_bool("(c) 'par': jump is perpendicular to Js", abs(np.dot(np.cross(Js, n), Js)) < 1e-12)
check_bool("(c) 'order': n x Js = -(Js x n), so the reversed order flips the jump",
           np.allclose(np.cross(n, Js), -np.cross(Js, n)) and not np.allclose(np.cross(n, Js), d))
for c in P["cb"]:
    check_bool(f"(c) '{c['key']}' marked {c['tf']}; mine {mine_c[c['key']]}", (c["correct"] == "true") == mine_c[c["key"]])
print("      (c) pool in order:", [c["key"] for c in P["cb"]])

# ---- (d) matching
mine_d = {"gaussD": "Dn", "gaussB": "Bn", "circE": "Et", "ampere": "Ht"}
for s in P["statements"]:
    check_bool(f"(d) '{s['key']}' -> {s['match']}; mine {mine_d[s['key']]}", s["match"] == mine_d[s["key"]])
print("      (d) statements in order:", [s["key"] for s in P["statements"]])
print("      (d) options in order:", [o["name"] for o in P["options"]])

print("FAILS:", fails)
sys.exit(1 if fails else 0)
