#!/usr/bin/env python3
"""Check for content/prairielearn/1-electrostatics/lorentz-force-work.md (seed 8988).

Runs the question's generate() exactly as tools/render_question.py does, then recomputes every answer
in SI units with numpy (own route: no server code reused) and compares within the boxes' tolerance
(relabs, rtol 0.01).
"""
import importlib.util
import random
import re
import sys

import numpy as np

NAME, SEED = "lorentz-force-work", 8988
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


def check_bool(label, ok):
    global fails
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {label}")


# ---------------------------------------------------------------- (a), (b) in SI units
q = p["q"] * 1e-6                                   # C
E = np.array(p["E_list"], float) * 1e3              # V/m
v = np.array(p["v_list"], float) * 1e3              # m/s
B = np.array(p["B_list"], float)                    # T
vxB = np.cross(v, B)
F = q * (E + vxB)                                   # N
print("params: q =", p["q"], "uC, E =", p["E_list"], "kV/m, B =", p["B_list"], "T, v =", p["v_list"], "km/s")
print("v x B [kV/m] =", vxB / 1e3, "; E + v x B [kV/m] =", (E + vxB) / 1e3, "; F [mN] =", F * 1e3)
for i, c in enumerate("xyz"):
    check(f"(a) F{c} [mN]", F[i] * 1e3, ca[f"F{c}"])
P = float(F @ v)
print("magnetic power q(v x B).v [W] =", q * (vxB @ v), "; electric power qE.v [W] =", q * (E @ v))
check("(b) P [W]", P, ca["P"])
check_bool("(b) magnetic part delivers zero power", abs(q * (vxB @ v)) < 1e-12)

# ---------------------------------------------------------------- (c) statements: my verdicts
mine_c = {"neg_along": False,      # q<0: force along -(v x B)
          "no_change_v": False,    # direction changes
          "along_B": False,        # perpendicular to B
          "speeds_up": False,      # no work
          "speeding_up": P > 0,    # sign of F.v
          "slowing_down": P < 0}
for f in p["facts"]:
    check_bool(f"(c) '{f['id']}' is {mine_c[f['id']]}", mine_c[f["id"]] == (f["correct"] == "true"))

# ---------------------------------------------------------------- (d) velocity selector: try all six directions
E0 = p["E0"] * 1e3                                  # V/m
B0 = p["B0"] * 1e-3                                 # T
Esel = np.zeros(3); Esel["xyz".index(p["axE"])] = p["sE"] * E0
Bsel = np.zeros(3); Bsel["xyz".index(p["axB"])] = p["sB"] * B0
passing = []
for ax in range(3):
    for s in (1, -1):
        u = np.zeros(3); u[ax] = s
        # E + v (u x B) = 0: least-squares v, then test whether the residual vanishes and v > 0
        w = np.cross(u, Bsel)
        if np.allclose(w, 0):
            continue
        vbest = -(Esel @ w) / (w @ w)
        if vbest > 0 and np.allclose(Esel + vbest * w, 0, atol=1e-9 * E0):
            passing.append(((s, ax), vbest))
check_bool(f"(d) exactly one of the six directions passes ({len(passing)} found)", len(passing) == 1)
(s, ax), vsel = passing[0]
mydir = ("+" if s > 0 else "-") + "\\hat{" + "xyz"[ax] + "}"
right = [c["text"] for c in p["dir_choices"] if c["correct"] == "true"]
print("selector: E =", Esel, "V/m, B =", Bsel, "T; passing direction", mydir, "at", vsel, "m/s")
check_bool(f"(d) the choice marked correct is ${mydir}$", right == [f"${mydir}$"])
check("(d) v [km/s]", vsel / 1e3, ca["vsel"])

# ---------------------------------------------------------------- (e) static multiple choice
html = open(f"{QDIR}/question.html").read()
block = re.search(r'answers-name="selwhy">(.*?)</pl-multiple-choice>', html, re.S).group(1)
corr = re.findall(r'correct="true"[^>]*>(.*?)</pl-answer>', block, re.S)
check_bool("(e) the correct option is 'fixed by the two fields alone'",
           len(corr) == 1 and corr[0].startswith("The selected velocity is fixed by the two fields alone"))

print(f"{fails} failures")
sys.exit(1 if fails else 0)
