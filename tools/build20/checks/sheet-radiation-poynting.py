#!/usr/bin/env python3
"""Check for content/prairielearn/3-waves/sheet-radiation-poynting.md (seed 3755).

Runs generate() with the seed as tools/render_question.py does. Recomputes independently: the parameters from
c, eps_r and f; E and H at the point by evaluating the source at the delayed time t - d/v_p and using the sheet
formulas with explicit vector cross products; S = E x H; the mirror point; and the pool verdicts on the page.
"""
import importlib.util
import math
import random
import sys

import numpy as np

NAME, SEED = "sheet-radiation-poynting", 3755
QDIR = "/home/claude/akakrabz/pl-ece329/questions/waves/" + NAME


def run_generate():
    spec = importlib.util.spec_from_file_location("server", QDIR + "/server.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(SEED)
    np.random.seed(SEED % (2**32 - 1))
    data = {"params": {}, "correct_answers": {}, "variant_seed": SEED, "options": {}}
    mod.generate(data)
    return data


data = run_generate()
p, ca = data["params"], data["correct_answers"]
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


assert p["w"] == "y" and p["a"] == "z" and p["sJ"] == 1 and p["J0"] == 0.6 and p["f_MHz"] == 50 and p["eps_r"] == 4.0
assert p["w1_str"] == "-4.875" and p["t1_str"] == "35"
c, eta0 = 3e8, 120 * math.pi
er, f, J0 = 4.0, 50e6, 0.6
vp = c / math.sqrt(er)
eta = eta0 / math.sqrt(er)
lam = vp / f
beta = 2 * math.pi * f / vp
check("(a) v_p [1e8 m/s]", vp / 1e8, ca["vp8"])
check("(a) beta [rad/m]", beta, ca["beta"])
check("(a) lambda [m]", lam, ca["lam"])

X, Y, Z = np.eye(3)
Js = lambda t: J0 * math.cos(2 * math.pi * f * t) * Z


def fields(y, t):
    d = abs(y)
    n = Y if y > 0 else -Y
    J = Js(t - d / vp)                                   # delayed source
    E = -(eta / 2) * J
    H = 0.5 * np.cross(J, n)
    return E, H


y1, t1 = -4.875, 35e-9
E, H = fields(y1, t1)
check("(b) E_z [V/m]", E[2], ca["Ea"])
check("(b) H_x [A/m]", H[0], ca["Hb"])
check_bool("(b) E has only z and H only x components", abs(E[0]) + abs(E[1]) < 1e-12 and abs(H[1]) + abs(H[2]) < 1e-12)
S = np.cross(E, H)
check("(c) S_y [W/m^2]", S[1], ca["Sw"])
print(f"      delay = {abs(y1)/vp*1e9:.2f} ns, delayed current = {Js(t1-abs(y1)/vp)[2]:.4f} A/m, eta = {eta:.2f}")

E2, H2 = fields(-y1, t1)
S2 = np.cross(E2, H2)
my_d = "away" if S2[1] > 0 else "same"
pl_d = [x["id"] for x in p["s_choices"] if x["correct"] == "true"]
check_bool(f"(d) S at mirror point along {'+' if S2[1] > 0 else '-'}y -> '{my_d}' (letter A); PL marks {pl_d}",
           pl_d == [my_d] and p["s_choices"][0]["id"] == "away")
parity = "Eeven" if np.allclose(E, E2) and np.allclose(H, -H2) else "?"
pl_p = [x["id"] for x in p["parity"] if x["correct"] == "true"]
check_bool(f"(d) parity: {parity} (letter A); PL marks {pl_p}", pl_p == [parity] and p["parity"][0]["id"] == "Eeven")

# (e) verdicts; the delay statement is checked against the computed travel time
delay_ns = abs(y1) / vp * 1e9
mine_e = {"lambda_omega": False, "S_toward": False, "amp_full": False, "short_lambda": True,
          "delay": abs(delay_ns - 16.25) < 0.01, "E_cont": True, "H_jump": True, "S_double": True,
          "E_flips": False, "plus_arg": False, "H_indep": True, "E_opposes": True, "spread": False}
ids = [x["id"] for x in p["facts"]]
check_bool("(e) pool order on the page matches the rendered order", ids == list(mine_e.keys()))
for x in p["facts"]:
    check_bool(f"(e) '{x['id']}' is {mine_e[x['id']]}", (x["correct"] == "true") == mine_e[x["id"]])

print("ALL PASS" if fails == 0 else f"{fails} FAIL(S)")
sys.exit(1 if fails else 0)
