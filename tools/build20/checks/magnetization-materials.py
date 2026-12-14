#!/usr/bin/env python3
"""Check for content/prairielearn/3-waves/magnetization-materials.md (seed 5315).

Runs generate() with the seed as tools/render_question.py does, recomputes each number independently
(explicit cylindrical unit vectors and cross products, B and H boundary conditions solved as a linear system,
B = mu0 (H + M) for M2), and checks every multiple-choice, matching and checkbox verdict on the page.
"""
import importlib.util
import math
import random
import sys

import numpy as np

NAME, SEED = "magnetization-materials", 5315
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


MU0 = 4e-7 * math.pi
# ---- the variant as printed on the page
assert p["u"] == "y" and p["s"] == -1 and p["M0"] == 1000 and p["n_turns"] == 2500 and p["a_mm"] == 4

# (a) J_sM = M x n on the side wall; build r_hat and phi_hat at a sample point (rod along y) and test
#     r x phi = +y, then project M x r onto phi.
yhat = np.array([0, 1.0, 0])
ang = 0.7
r_hat = np.array([math.cos(ang), 0, math.sin(ang)])          # perpendicular to y
phi_hat = np.cross(yhat, r_hat)                               # candidate
assert np.allclose(np.cross(r_hat, phi_hat), yhat)           # matches the statement's definition
M = -1000.0 * yhat                                            # kA/m
JsM = np.cross(M, r_hat)
check("(a) |J_sM| [kA/m]", float(np.linalg.norm(JsM)), ca["JsM"])
check("(a) I = M0/n [A]", 1000e3 / 2500, ca["Ieq"])
along_phi = float(JsM @ phi_hat)
my_dir = "minus" if along_phi < 0 else "plus"
pl_dir = [c["id"] for c in p["jdir_choices"] if c["correct"] == "true"]
check_bool(f"(a) direction: mine {my_dir} (J.phi = {along_phi:.0f}), PL marks {pl_dir}", pl_dir == [my_dir])
order_a = [c["id"] for c in p["jdir_choices"]]
check_bool("(a) choice letters on the page: A ends, B axial, C minus, D none, E plus " + str(order_a),
           order_a == ["ends", "axial", "minus", "none", "plus"])

# (b) B = mu0 M inside the long rod (infinite-solenoid limit, mu0*n*I with nI = M); check end correction small
B_inf = MU0 * (-1000e3) * 1e3                                 # mT
L, a = 0.20, 0.004
B_centre = B_inf * (L / 2) / math.sqrt((L / 2) ** 2 + a ** 2)  # finite solenoid on axis at its centre
check("(b) B_y inside [mT]", B_inf, ca["Bin"])
print(f"      finite-length value at the centre {B_centre:.2f} mT (end correction {abs(B_centre/B_inf-1)*100:.3f} %)")
pl_in = [c["id"] for c in p["inside_choices"] if c["correct"] == "true"]
check_bool("(b) choice A ('ok') is the correct one: PL marks " + str(pl_in), pl_in == ["ok"] and p["inside_choices"][0]["id"] == "ok")

# (c) classify from chi = mu_r - 1
def cls(chi):
    return "dia" if chi < 0 else ("para" if chi < 1 else "ferro")

shown = [(1.000012 - 1), 250 - 1, 2.7e-4, -9.6e-6, 5.0e3]
mine_c = [cls(x) for x in shown]
pl_c = [it["key"] for it in p["cls_items"]]
check_bool(f"(c) classes {mine_c} == PL {pl_c}", mine_c == pl_c)

# (d) solve the interface conditions as equations: B2y = B1y; B2x/mu2 = B1x/mu1; B2z/mu2 = B1z/mu1
mr1, mr2 = 2, 100
assert p["w"] == "y" and p["mr1"] == mr1 and p["mr2"] == mr2 and p["B1"] == {"x": -3, "y": 7, "z": 4}
B1 = np.array([-3.0, 7.0, 4.0])
A = np.array([[1 / mr2, 0, 0], [0, 1, 0], [0, 0, 1 / mr2]])
rhs = np.array([B1[0] / mr1, B1[1], B1[2] / mr1])
B2 = np.linalg.solve(A, rhs)
for k, ax in enumerate("xyz"):
    check(f"(d) B2{ax} [mT]", float(B2[k]), ca["B2" + ax])
H2 = B2 * 1e-3 / (mr2 * MU0)                                  # A/m
M2 = B2 * 1e-3 / MU0 - H2                                      # from B = mu0 (H + M)
check("(d) M2y [kA/m]", float(M2[1] / 1e3), ca["M2n"])
print(f"      H2y = {H2[1]:.2f} A/m, H1y = {B1[1]*1e-3/(mr1*MU0):.0f} A/m")

# (e) the page's verdicts for the pool, by statement id (page numbering = rendered order)
mine_e = {"iron_nonlinear": True, "dia_attracted": False, "ampere_free": True, "divH": False, "divJM": True,
          "Bmu_minus_M": False, "remanence": True, "dia_opposes": True, "Bt_cont": False, "coercivity": True,
          "para_domains": False, "angle": None, "mu0chi": False, "Hdef": True, "remove_H": False}
# angle statement: compute the angles from the normal in the two media
th1 = math.degrees(math.atan2(math.hypot(B1[0], B1[2]), abs(B1[1])))
th2 = math.degrees(math.atan2(math.hypot(B2[0], B2[2]), abs(B2[1])))
mine_e["angle"] = th2 > th1
print(f"      angles from the normal: medium 1 {th1:.1f} deg, medium 2 {th2:.1f} deg")
ids = [f["id"] for f in p["facts"]]
check_bool("(e) pool order on the page matches the rendered order", ids == list(mine_e.keys()))
for f in p["facts"]:
    check_bool(f"(e) '{f['id']}' is {mine_e[f['id']]}", (f["correct"] == "true") == mine_e[f["id"]])

print("ALL PASS" if fails == 0 else f"{fails} FAIL(S)")
sys.exit(1 if fails else 0)
