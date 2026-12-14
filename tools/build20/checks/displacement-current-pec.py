#!/usr/bin/env python3
"""Check for content/prairielearn/3-waves/displacement-current-pec.md (seed 124).

Runs the question's generate() with the seed exactly as tools/render_question.py does, recomputes every number
by an independent route (numerical time derivative, numerical Ampere-Maxwell flux integral, explicit cross
product), and checks the multiple-choice / checkbox verdicts stated on the page.
"""
import importlib.util
import math
import random
import sys

import numpy as np

NAME, SEED = "displacement-current-pec", 124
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


def check(label, mine, pl, rtol=0.01, atol=1e-9):
    global fails
    ok = abs(mine - pl) <= max(atol, rtol * abs(pl))
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {label}: mine = {mine:.6g}, PL = {pl:.6g}")


def check_bool(label, ok):
    global fails
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {label}")


# ---- the variant as printed on the page
assert p["mode"] == "ac" and p["s_v"] == -1, "page assumes the AC drive on the top plate"
eps0, er = 8.854e-12, 3.8
a, d, V0, f, t1 = 0.04, 1e-3, 20.0, 500e3, 1.1e-6
r1, r2 = 0.016, 0.05
assert float(p["er"]) == er and float(p["a_cm"]) == 4 and float(p["d_mm"]) == 1
assert p["V0"] == V0 and p["f_kHz"] == 500 and abs(p["t1_us"] - 1.1) < 1e-12
assert float(p["r1_cm"]) == 1.6 and float(p["r2_cm"]) == 5

# (a) D_z(t) = eps * E_z, E_z = -(V_top - V_bottom)/d; derivative by central difference
w = 2 * math.pi * f
Dz = lambda t: eps0 * er * (-(V0 * math.cos(w * t)) / d)
h = 1e-12
Jd = (Dz(t1 + h) - Dz(t1 - h)) / (2 * h)
check("(a) dDz/dt [A/m^2]", Jd, ca["Jd"])
print(f"      page prints -0.6533; amplitude {eps0*er*V0*w/d:.4f}, sin(wt1) = {math.sin(w*t1):.4f}")

# (b) Ampere-Maxwell: 2 pi r H = flux of Jd over the part of the disk inside the plates (numerical radial integral)
def enclosed(r, n=20000):
    rr = np.linspace(0, r, n + 1)
    inside = np.where(rr <= a, Jd, 0.0)
    return np.trapezoid(inside * 2 * np.pi * rr, rr)

H1 = enclosed(r1) / (2 * math.pi * r1) * 1e3
H2 = enclosed(r2) / (2 * math.pi * r2) * 1e3
check("(b) H_phi(r1) [mA/m]", H1, ca["H1"], atol=1e-6)
check("(b) H_phi(r2) [mA/m]", H2, ca["H2"], atol=1e-6)
i_lead = math.pi * a * a * Jd
print(f"      i = {i_lead*1e3:.4f} mA, i/(2 pi r2) = {i_lead/(2*math.pi*r2)*1e3:.4f} mA/m")

# (c) the correct option is the 'both' one (option A on the page)
correct_c = [x["key"] for x in p["paradox"] if x["correct"] == "true"]
check_bool("(c) correct option is A ('both give i'): PL marks " + str(correct_c), correct_c == ["both"])
check_bool("(c) option E on the page is the vacuum (i/eps_r) slip", any(x["key"] == "vacuum" for x in p["paradox"]))

# (d) J_s = n x H1, n out of the conductor (conductor in z > 0 -> n = -z)
assert p["pec_axis"] == "z" and p["pec_side"] == 1 and p["Hpec"] == [2, 5, 0]
n = np.array([0, 0, -1.0])
Js = np.cross(n, np.array([2.0, 5.0, 0.0]))
check("(d) Jsx [A/m]", Js[0], ca["Jsx"], atol=1e-6)
check("(d) Jsy [A/m]", Js[1], ca["Jsy"], atol=1e-6)
check("(d) Jsz [A/m]", Js[2], ca["Jsz"], atol=1e-6)

# (e) the page's verdicts, statement by statement, in the displayed (fixed) order
mine = {"er_effect": True, "no_dBdt": True, "H_axis": False, "Et_dynamic": False, "charges_cross": False}
order = [x["key"] for x in p["facts"]]
check_bool("(e) statements appear in the page's order " + str(order),
           order == ["er_effect", "no_dBdt", "H_axis", "Et_dynamic", "charges_cross"])
for x in p["facts"]:
    check_bool(f"(e) '{x['key']}' is {mine[x['key']]}", (x["correct"] == "true") == mine[x["key"]])

print("ALL PASS" if fails == 0 else f"{fails} FAIL(S)")
sys.exit(1 if fails else 0)
