#!/usr/bin/env python3
"""Check for content/prairielearn/1-electrostatics/potential-work-superposition.md (seed 8480).

Own route: charges and points typed in from the rendered statement.
  (a) V = k sum q_i / R_i, and also -integral of E.dl from far away (numerical, Coulomb field) as a second route;
  (b) W_ext = q3 (V_B - V_A), and also -q3 * integral of E.dl along a curved path from A to B;
  (b') the page's hand route (distances to 4 s.f., terms to 4 s.f.) stays inside the 2 % tolerance;
  (c) the option PL marks correct is the one the signs give;
  (d) every statement in the pool gets my verdict; a few are confirmed numerically.
"""
import importlib.util
import math
import random
import sys

import numpy as np
from numpy.polynomial.legendre import leggauss

NAME, SEED = "potential-work-superposition", 8480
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


def check(label, mine, pl, rtol=0.02, atol=0.0):
    global fails
    ok = abs(mine - pl) <= max(atol, rtol * abs(pl))
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {label}: mine = {mine:.6g}, PL = {pl:.6g}")


def check_bool(label, ok):
    global fails
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {label}")


# statement, seed 8480: positions in cm, charges in nC
q = [3e-9, -7e-9]
pos = [np.array([-1, 3]) * 1e-2, np.array([1, -2]) * 1e-2]
A, B = np.array([6, -3]) * 1e-2, np.array([6, 7]) * 1e-2
q3 = -4e-9
check_bool("statement matches server params",
           (P["q1"], P["q2"], P["q3"], P["x1"], P["y1"], P["x2"], P["y2"], P["xA"], P["yA"], P["xB"], P["yB"])
           == (3, -7, -4, -1, 3, 1, -2, 6, -3, 6, 7))
k = 8.988e9


def V(r):
    return sum(k * qi / np.linalg.norm(r - pi) for qi, pi in zip(q, pos))


def E(r):
    return sum(k * qi * (r - pi) / np.linalg.norm(r - pi) ** 3 for qi, pi in zip(q, pos))


GX, GW = leggauss(40)


def line_int(path, nseg=40):
    tot = 0.0
    for s in range(nseg):
        t0, t1 = s / nseg, (s + 1) / nseg
        for x, w in zip(GX, GW):
            t = t0 + (x + 1) / 2 * (t1 - t0)
            h = 1e-7
            tot += E(path(t)) @ ((path(t + h) - path(t - h)) / (2 * h)) * w * (t1 - t0) / 2
    return tot


def V_from_infinity(r):
    # come in along a straight line from a point about 6 km away (t = 0) to r (t = 1)
    d = (r - np.mean(pos, axis=0))
    d = d / np.linalg.norm(d)
    path = lambda t: r + d * np.tan((1 - t) * math.pi / 2 * 0.9999)
    # integral of E.dl from far point (t=0) to r (t=1); V(r) = V(far) - integral, V(far) ~ k*sum(q)/R_far
    far = path(0.0)
    return V(far) - line_int(path, nseg=200)


VA, VB = V(A), V(B)
check("(a) V_A [V] (Coulomb sum)", VA, CA["VA"])
check("(a) V_B [V] (Coulomb sum)", VB, CA["VB"])
check("(a) V_A [V] (line integral from far away)", V_from_infinity(A), CA["VA"], rtol=1e-3)
check("(a) V_B [V] (line integral from far away)", V_from_infinity(B), CA["VB"], rtol=1e-3)

W = q3 * (VB - VA) * 1e6
check("(b) W_ext [uJ]", W, CA["W"])
# second route: W_ext = -W_field = -q3 * int_A^B E.dl along a curved path
curved = lambda t: A + t * (B - A) + np.array([0.05 * math.sin(math.pi * t), 0.0])
check("(b) W_ext [uJ] from -q3 int E.dl on a bowed path", -q3 * line_int(curved) * 1e6, CA["W"], rtol=1e-4)

# hand route as printed on the page (exact distances sqrt(85), sqrt(26), sqrt(65), sqrt(106) cm; terms to 0.01 V)
rA1, rA2, rB1, rB2 = math.sqrt(85) / 100, math.sqrt(26) / 100, math.sqrt(65) / 100, math.sqrt(106) / 100
tA1, tA2 = 8.988e9 * 3e-9 / rA1, 8.988e9 * -7e-9 / rA2
tB1, tB2 = 8.988e9 * 3e-9 / rB1, 8.988e9 * -7e-9 / rB2
print(f"      hand terms: tA1 = {tA1:.2f}, tA2 = {tA2:.2f}, tB1 = {tB1:.2f}, tB2 = {tB2:.2f} V")
print(f"      distances: rA1 = {math.hypot(7, 6):.4f} cm, rA2 = {math.hypot(5, 1):.4f} cm, "
      f"rB1 = {math.hypot(7, 4):.4f} cm, rB2 = {math.hypot(5, 9):.4f} cm")
VA_h, VB_h = round(tA1, 2) + round(tA2, 2), round(tB1, 2) + round(tB2, 2)
print(f"      hand V_A = {VA_h:.2f}, V_B = {VB_h:.2f}, V_B - V_A = {VB_h - VA_h:.2f} V, W = {-4e-9 * (VB_h - VA_h) * 1e6:.3f} uJ")
check("(a) page value V_A = -941.4 V", -941.4, CA["VA"], rtol=5e-4)
check("(a) page value V_B = -276.6 V", -276.6, CA["VB"], rtol=5e-4)
check("(b) page value W = -2.659 uJ", -2.659, CA["W"], rtol=1e-3)
check("(a) hand-rounded V_A inside tolerance", VA_h, CA["VA"])
check("(a) hand-rounded V_B inside tolerance", VB_h, CA["VB"])
check("(b) hand-rounded W inside tolerance", -4e-9 * (VB_h - VA_h) * 1e6, CA["W"])

# (c) signs: W_ext < 0 -> U decreases; field work = -W_ext > 0
U_up = W > 0
want = (f"$U$ {'increases' if U_up else 'decreases'}, and the electric field does "
        f"{'positive' if not U_up else 'negative'} work on $q_3$.")
right = [m["text"] for m in P["mc"] if m["correct"] == "true"]
check_bool(f"(c) PL's correct option is '{want}'", right == [want])
print("      (c) options in order:", [m["key"] for m in P["mc"]])

# (d) verdicts
# numerical support for a few
r_mid = np.array([0.0, 0.0])
two_pos = lambda r: sum(k * 1e-9 * (r - p) / np.linalg.norm(r - p) ** 3 for p in (np.array([-1.0, 0]), np.array([1.0, 0])))
check_bool("(d) 'midpoint': E = 0 between equal charges", np.linalg.norm(two_pos(r_mid)) < 1e-12)
loop = lambda t: A + 0.03 * np.array([math.cos(2 * math.pi * t) - 1, math.sin(2 * math.pi * t)]) * 3
check("(d) 'loop': circulation around a loop [V] (vs 0)", line_int(loop), 0.0, atol=1e-6)
mine = {"perp": True, "path": True, "electron": True, "midpoint": True, "equip": True, "double": True,
        "V0E0": False, "proton": False, "loop": False, "vector": False, "fieldwork": False, "ev": False,
        "AB": VA > VB}
for c in P["cb"]:
    check_bool(f"(d) '{c['key']}' marked {c['tf']}; mine {mine[c['key']]}", (c["correct"] == "true") == mine[c["key"]])
print("      (d) pool in order:", [c["key"] for c in P["cb"]])

print("FAILS:", fails)
sys.exit(1 if fails else 0)
