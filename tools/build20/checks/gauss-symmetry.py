#!/usr/bin/env python3
"""Check for content/prairielearn/1-electrostatics/gauss-symmetry.md (seed 1000).

Runs generate() as tools/render_question.py does.  Own route:
  (a) for each of the five drawn distributions, my own Gauss-law field E(s) (written here), and the
      log-log slope between two distances -> 1/s^2, 1/s, constant, s, or zero; compared with the matching key.
  (b) the option marked correct must be the one non-symmetric distribution (the ring).
  (c) Q_enc(r) by numerical integration of the ball's uniform density (scipy quad) plus the shell when
      enclosed; E_r = Q_enc / (4 pi eps0 r^2).  Tolerance relabs, rtol 0.01.
  (d) each statement tested numerically on the same model.
"""
import importlib.util
import math
import random
import sys

import numpy as np
from scipy.integrate import quad

NAME, SEED = "gauss-symmetry", 1000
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


def check(label, mine, pl, rtol=0.01, atol=1e-3):
    global fails
    ok = abs(mine - pl) <= max(atol, rtol * abs(pl))
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {label}: mine = {mine:.6g}, PrairieLearn = {pl:.6g}")


def check_bool(label, ok):
    global fails
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {label}")


EPS0 = 8.854e-12

# ---------------------------------------------------------------- (a) my Gauss fields, unit charges, a = 1, s in its region
mine_field = {
    "coax_out": lambda s: (1.0 - 1.0) / (2 * math.pi * EPS0 * s),      # cylinder encloses +rho_l L - rho_l L
    "line": lambda s: 1.0 / (2 * math.pi * EPS0 * s),                  # E 2 pi s L = rho_l L / eps0
    "sheet": lambda s: 1.0 / (2 * EPS0),                               # 2 E A = rho_s A / eps0
    "coax_mid": lambda s: 1.0 / (2 * math.pi * EPS0 * s),              # encloses +rho_l L only
    "ball_out": lambda s: 1.0 / (4 * math.pi * EPS0 * s * s),          # sphere encloses all of Q
}
region = {"coax_out": (3.0, 6.0), "line": (0.5, 2.0), "sheet": (0.5, 2.0), "coax_mid": (1.2, 1.8), "ball_out": (1.5, 4.0)}


def classify(f, s1, s2):
    e1, e2 = abs(f(s1)), abs(f(s2))
    if e1 == 0 and e2 == 0:
        return "zero"
    slope = math.log(e2 / e1) / math.log(s2 / s1)
    return {-2: "inv2", -1: "inv1", 0: "const", 1: "lin"}[round(slope)]


for st in p["match_st"]:
    mine = classify(mine_field[st["id"]], *region[st["id"]])
    check_bool(f"(a) '{st['id']}' -> {mine} (key {st['key']})", mine == st["key"])

# ---------------------------------------------------------------- (b)
corr = [g["id"] for g in p["gauss_choices"] if g["correct"] == "true"]
check_bool("(b) the option marked correct is the ring (the only distribution without the symmetry)", corr == ["ring"])
check_bool("(b) the other three listed distributions are symmetric ones",
           sorted(g["id"] for g in p["gauss_choices"] if g["correct"] == "false") == sorted(["shell", "cyl", "inf_sheet", "none"]))

# ---------------------------------------------------------------- (c)
a, b = p["a"] * 1e-2, p["b"] * 1e-2
Qb, Qs = p["Qb"] * 1e-9, p["Qs"] * 1e-9
r1, r2, r3 = float(p["r1"]) * 1e-2, float(p["r2"]) * 1e-2, p["r3"] * 1e-2
print(f"params: a = {p['a']} cm, b = {p['b']} cm, Qb = {p['Qb']} nC, Qs = {p['Qs']} nC, r = {p['r1']}, {p['r2']}, {p['r3']} cm")
rho = Qb / (4 / 3 * math.pi * a**3)


def Qenc(r, Qs_=Qs):
    ball, _ = quad(lambda rr: rho * 4 * math.pi * rr * rr, 0, min(r, a))
    return ball + (Qs_ if r > b else 0.0)


def Er(r, Qs_=Qs):
    return Qenc(r, Qs_) / (4 * math.pi * EPS0 * r * r)


for lab, r, key in (("E_r(r1)", r1, "E1"), ("E_r(r2)", r2, "E2"), ("E_r(r3)", r3, "E3")):
    print(f"   Q_enc({r*100:g} cm) = {Qenc(r)*1e9:.6g} nC")
    check(f"(c) {lab} [kV/m]", Er(r) / 1e3, ca[key])

# ---------------------------------------------------------------- (d)
E_bin, E_bout = Er(b * (1 - 1e-9)), Er(b * (1 + 1e-9))
E_r1_point = Qb / (4 * math.pi * EPS0 * r1 * r1)
print(f"just inside b: {E_bin/1e3:.4f} kV/m, just outside b: {E_bout/1e3:.4f} kV/m, jump {(E_bout-E_bin)/1e3:+.4f} kV/m")
print(f"at r1: E_r = {Er(r1)/1e3:.4f} kV/m vs point-charge value {E_r1_point/1e3:.4f} kV/m (ratio {Er(r1)/E_r1_point:.4f})")
mine_d = {
    "louder": abs(E_bout) > abs(E_bin),
    "point_r1": abs(Er(r1) - E_r1_point) < 1e-6 * abs(E_r1_point),
    "qs_r3": abs(Er(r3, Qs * 2) - Er(r3)) > 1e-6 * abs(Er(r3)),
    "flip": Er(r2) * Er(r3) < 0,
    "cont_b": abs(E_bout - E_bin) < 1e-6 * max(abs(E_bin), abs(E_bout)),
}
for f in p["facts"]:
    check_bool(f"(d) '{f['id']}' is {mine_d[f['id']]}", mine_d[f["id"]] == (f["correct"] == "true"))

print(f"{fails} failures")
sys.exit(1 if fails else 0)
