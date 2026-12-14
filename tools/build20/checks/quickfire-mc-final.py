#!/usr/bin/env python3
"""Build-20 check for content/prairielearn/7-final/quickfire-mc-final.md (seed 502).

Loads questions/final/quickfire-mc-final/server.py, runs generate() with the seed exactly as tools/render_question.py
does, and judges every choice of the six items drawn for this seed by a route of its own:
  landmark   the reflection coefficient of sample reactive loads z = jx lies on |Gamma| = 1, off the real axis
  half       Z_in from the line-impedance formula with beta l = pi
  move       the angle of Gamma(d)/Gamma_L = exp(-j 2 beta d) followed continuously from d = 0 to 3 lambda/8
  delivered  |Gamma| from the measured VSWR, then 1 - |Gamma|^2, also as the ratio of 1/2 Re{V I*} to the incident power
  power      1/2 Re{V I*} at the load with V = V+(1 + Gamma_L), I = V+(1 - Gamma_L)/Z0
  zmax       Z(d) = V(d)/I(d) at the position of the largest |V(d)| on a sampled line
Every value printed on the page is listed in PAGE. Prints PASS/FAIL per item and choice; exits 1 on any FAIL.
"""
import cmath
import importlib.util
import math
import random
import sys

import numpy as np

NAME, SEED = "quickfire-mc-final", 502
SERVER = f"/home/claude/akakrabz/pl-ece329/questions/final/{NAME}/server.py"


def generate(seed):
    spec = importlib.util.spec_from_file_location("server", SERVER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(seed)
    np.random.seed(seed % (2**32 - 1))
    data = {"params": {}, "correct_answers": {}, "variant_seed": seed, "options": {}}
    mod.generate(data)
    return data, mod


fails = 0


def report(ok, label, detail=""):
    global fails
    fails += not ok
    print(("PASS" if ok else "FAIL"), label, detail)


d, mod = generate(SEED)
items = d["params"]["items"]
report([it["gen"] for it in items] == ["landmark", "half", "move", "delivered", "power", "zmax"], "the six items drawn",
       str([it["gen"] for it in items]))
report(len(mod.GENERATORS) == 16, "pool size 16", str(len(mod.GENERATORS)))


def judge(it, is_right, label):
    """is_right(choice) -> bool; exactly one choice must be right and it must be the one PL marks correct"""
    rights = [c for c in it["choices"] if is_right(c)]
    report(len(rights) == 1, f"({it['num']}) {label}: exactly one choice right by recomputation", str([c["text"] for c in rights]))
    for c in it["choices"]:
        want = "true" if is_right(c) else "false"
        report(c["correct"] == want, f"({it['num']}) choice {c['text']}", f"PL {c['correct']}, recomputed {want}")
    return rights[0]["text"] if rights else None


answers = {}

# (1) landmark: a pure reactance
it = items[0]
report(it["data"]["item"] == "reactive", "(1) asks about a purely reactive load")
gs = [(1j * x - 1) / (1j * x + 1) for x in (-5, -1, -0.3, 0.3, 1, 5)]
on_rim = all(abs(abs(g) - 1) < 1e-12 and abs(g.imag) > 1e-6 for g in gs)
report(on_rim, "(1) every jx lies on |Gamma| = 1, off the axis")
answers[1] = judge(it, lambda c: c["key"] == "rim", "landmark")

# (2) half-wave line
it = items[1]
Z0 = it["data"]["Z0"]; ZL = complex(*it["data"]["ZL"])
report((Z0, ZL) == (100, 20 - 60j), "(2) data", str((Z0, ZL)))
bl = math.pi
t = math.tan(bl)
Zin = Z0 * (ZL + 1j * Z0 * t) / (Z0 + 1j * ZL * t)
answers[2] = judge(it, lambda c: abs(complex(*c["val"]) - Zin) < 1e-6, "half wave")

# (3) move 3 lambda/8 toward the generator
it = items[2]
report(it["data"] == {"turn": 270, "to_gen": True}, "(3) data", str(it["data"]))
ds = np.linspace(0, 3 / 8, 3001)                          # in wavelengths
ph = np.unwrap(np.angle(np.exp(-1j * 4 * np.pi * ds)))
turn = math.degrees(ph[-1] - ph[0])                        # negative = clockwise
sense, size = ("clockwise" if turn < 0 else "counter-clockwise"), abs(turn)
report(abs(size - 270) < 1e-6 and sense == "clockwise", "(3) recomputed turn", f"{sense} {size:.3f} deg")
answers[3] = judge(it, lambda c: c["key"][0] == sense and abs(c["key"][1] - size) < 1e-6, "move")

# (4) absorbed fraction for VSWR 1.5
it = items[3]
S = it["data"]["S"]
rho = (S - 1) / (S + 1)
Vp, Z0x = 1.0, 50.0
g = rho                                                    # any angle; take a real Gamma
P_net = 0.5 * (Vp * (1 + g)) * (Vp * (1 - g) / Z0x)          # 1/2 Re{V I*} at the load, V+ = 1 V
frac = 100 * P_net / (Vp ** 2 / (2 * Z0x))
report(abs(frac - 100 * (1 - rho ** 2)) < 1e-9 and abs(frac - 96) < 1e-9, "(4) absorbed percentage", f"{frac:.6g} %")
answers[4] = judge(it, lambda c: abs(c["val"] - frac) < 1e-6, "delivered")

# (5) power absorbed
it = items[4]
Vp, Z0p, rho5, th = it["data"]["Vp"], it["data"]["Z0"], it["data"]["rho"], it["data"]["th"]
GL = rho5 * cmath.exp(1j * math.radians(th))
V = Vp * (1 + GL); I = Vp * (1 - GL) / Z0p
P5 = 0.5 * (V * I.conjugate()).real * 1000
report(abs(P5 - 102.4) < 1e-9, "(5) power mW", f"{P5:.6g}")
answers[5] = judge(it, lambda c: abs(c["val"] - P5) < 1e-6, "power")

# (6) impedance at a voltage maximum, VSWR 4 on 50 ohm
it = items[5]
Z06, S6, at_max = it["data"]["Z0"], it["data"]["S"], it["data"]["at_max"]
report((Z06, S6, at_max) == (50, 4, True), "(6) data", str((Z06, S6, at_max)))
rho6 = (S6 - 1) / (S6 + 1)
GL6 = rho6 * cmath.exp(1j * 1.234)                         # any load angle
dd = np.linspace(0, 0.5, 200001)
Gd = GL6 * np.exp(-1j * 4 * np.pi * dd)
Vd, Id = 1 + Gd, (1 - Gd) / Z06
k = int(np.argmax(np.abs(Vd)))
Zmax = (Vd[k] / Id[k])
report(abs(Zmax.real - 200) < 1e-2 and abs(Zmax.imag) < 1e-1, "(6) Z at the maximum", f"{Zmax:.6g}")
answers[6] = judge(it, lambda c: abs(c["val"] - Zmax.real) < 0.05, "zmax")

PAGE = {1: "on the outer circle, off the horizontal axis", 2: "$20 - j60\\ \\Omega$", 3: "clockwise by $270^\\circ$",
        4: "$96\\%$", 5: "$102\\ \\mathrm{mW}$", 6: "$200\\ \\Omega$"}
for k_, txt in PAGE.items():
    report(answers[k_] == txt, f"page answer ({k_}) = {txt}", f"recomputed {answers[k_]}")

# distractor values quoted on the page
quoted = {"(2) Z0^2/ZL": (Z0 * Z0 / ZL, 50 + 150j), "(4) reflected %": (100 * rho ** 2, 4.0), "(4) 1-|G| %": (100 * (1 - rho), 80.0),
          "(4) 1/S %": (100 / S, 66.67), "(5) incident mW": (Vp ** 2 / (2 * Z0p) * 1000, 160.0), "(5) no half mW": (2 * P5, 204.8),
          "(5) 1-|G| mW": (Vp ** 2 * (1 - rho5) / (2 * Z0p) * 1000, 64.0), "(6) Z0/S": (Z06 / S6, 12.5), "(6) Z0 S^2": (Z06 * S6 ** 2, 800.0),
          "(6) |Gamma|": (rho6, 0.6), "(4) |Gamma|": (rho, 0.2)}
for k_, (val, shown) in quoted.items():
    report(abs(val - shown) <= 0.005 * max(1, abs(shown)), f"walkthrough {k_} = {shown}", f"computed {val:.6g}")

print(f"{NAME} seed {SEED}: {'ALL PASS' if not fails else str(fails) + ' FAIL'}")
sys.exit(1 if fails else 0)
