#!/usr/bin/env python3
"""Build-20 check for content/prairielearn/7-final/quarter-wave-section-source.md (seed 3064).

Loads questions/final/quarter-wave-section-source/server.py, runs generate() with the seed exactly as
tools/render_question.py does, and recomputes every answer by a route of its own: the section is treated as a
two-port, [V_in, I_in] = [[cos bl, j Zq sin bl], [j sin bl / Zq, cos bl]] [V_L, I_L], with beta l computed from the
length and the frequency (no Zq^2/RL shortcut); the source end is closed with Kirchhoff's voltage law; the best Zq is
found by a numerical scan. Every number printed on the page is listed in PAGE and must lie within the box tolerance
of the PrairieLearn answer. Prints PASS/FAIL per quantity; exits 1 on any FAIL.
"""
import cmath
import importlib.util
import math
import random
import sys

import numpy as np

NAME, SEED = "quarter-wave-section-source", 3064
SERVER = f"/home/claude/akakrabz/pl-ece329/questions/final/{NAME}/server.py"


def generate(seed):
    spec = importlib.util.spec_from_file_location("server", SERVER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(seed)
    np.random.seed(seed % (2**32 - 1))
    data = {"params": {}, "correct_answers": {}, "variant_seed": seed, "options": {}}
    mod.generate(data)
    return data


fails = 0


def report(ok, label, detail=""):
    global fails
    fails += not ok
    print(("PASS" if ok else "FAIL"), label, detail)


def within(x, ref, rtol, atol):
    return abs(x - ref) <= atol + rtol * abs(ref)


d = generate(SEED)
p, ca = d["params"], d["correct_answers"]
report((p["V0"], p["Rg"], p["Zq"], p["RL"], p["v8"], p["f0"], p["f2"]) == (12, 50, 75, 50, "3", "750", "1500"),
       "statement parameters", str((p["V0"], p["Rg"], p["Zq"], p["RL"], p["v8"], p["f0"], p["f2"])))

Vg, Rg, Zq, RL, v, f0 = 12.0, 50.0, 75.0, 50.0, 3e8, 750e6
lq = v / f0 / 4                                          # m, a quarter wave at f0


def solve(Zq_, f):
    bl = 2 * math.pi * f * lq / v
    A, B, C, D = math.cos(bl), 1j * Zq_ * math.sin(bl), 1j * math.sin(bl) / Zq_, math.cos(bl)
    # unit load current: V_L = RL, I_L = 1; then scale so that Vg = V_in + Rg I_in
    VL, IL = RL, 1.0
    Vin, Iin = A * VL + B * IL, C * VL + D * IL
    s = Vg / (Vin + Rg * Iin)
    return Vin * s, Iin * s, VL * s, IL * s


Vin, Iin, VL, IL = solve(Zq, f0)
Zin = Vin / Iin
P = 0.5 * (VL * IL.conjugate()).real
Pin = 0.5 * (Vin * Iin.conjugate()).real
scan = np.linspace(10, 300, 290001)
Ps = [0.5 * (lambda r: (r[2] * r[3].conjugate()).real)(solve(z, f0)) for z in scan[::10]]
k = int(np.argmax(Ps))
fine = np.linspace(scan[::10][max(k - 1, 0)], scan[::10][min(k + 1, len(Ps) - 1)], 20001)
Pf = [0.5 * (lambda r: (r[2] * r[3].conjugate()).real)(solve(z, f0)) for z in fine]
Zbest, Pmax = fine[int(np.argmax(Pf))], max(Pf)
Vin2, Iin2, VL2, IL2 = solve(Zq, 2 * f0)
Zin2 = Vin2 / Iin2
P2 = 0.5 * (VL2 * IL2.conjugate()).real

mine = {"lq": lq * 100, "Zin": Zin.real, "Vin": abs(Vin), "Iin": abs(Iin) * 1000, "P": P * 1000, "VL": abs(VL), "IL": abs(IL) * 1000,
        "Zbest": Zbest, "Pmax": Pmax * 1000, "Zin2": Zin2.real, "VL2": abs(VL2), "P2": P2 * 1000}
tol = {"lq": (0.01, 0.01), "Zin": (0.01, 0.05), "Vin": (0.02, 0.002), "Iin": (0.02, 0.02), "P": (0.02, 0.01), "VL": (0.02, 0.002),
       "IL": (0.02, 0.02), "Zbest": (0.02, 0.05), "Pmax": (0.02, 0.01), "Zin2": (0.01, 0.05), "VL2": (0.02, 0.002), "P2": (0.02, 0.01)}
for kk, val in mine.items():
    report(abs(val - ca[kk]) <= 1e-4 * max(1, abs(ca[kk])), f"own route {kk}", f"mine {val:.6g}  PL {ca[kk]:.6g}")
report(abs(Zin.imag) < 1e-9 and abs(Zin2.imag) < 1e-9, "Z_in real at f0 and 2f0")
report(abs(Pin - P) < 1e-12, "power in = power out (lossless)")

PAGE = {"lq": 10, "Zin": 112.5, "Vin": 8.308, "Iin": 73.85, "P": 306.7, "VL": 5.538, "IL": 110.8, "Zbest": 50, "Pmax": 360,
        "Zin2": 50, "VL2": 6, "P2": 360}
for kk, val in PAGE.items():
    r, a = tol[kk]
    report(within(val, ca[kk], r, a), f"page value {kk} = {val}", f"PL {ca[kk]:.6g} (rtol {r}, atol {a})")

inter = {"lambda cm": (v / f0 * 100, 40, 1e-9), "R_g + Z_in": (Rg + Zin.real, 162.5, 1e-9),
         "angle V_L - angle V_in": (math.degrees(cmath.phase(VL / Vin)), -90.0, 1e-6),
         "angle V_L2 - angle V_in2": (abs(math.degrees(cmath.phase(VL2 / Vin2))), 180.0, 1e-6),
         "1/2 |I_L|^2 R_L": (0.5 * abs(IL) ** 2 * RL * 1000, 306.7, 0.05), "P/Pmax %": (100 * P / Pmax, 85.2, 0.05),
         "Gamma_in at f0": ((Zin.real - Rg) / (Zin.real + Rg), 0.385, 5e-4)}
for kk, (val, shown, t) in inter.items():
    report(abs(val - shown) <= t, f"walkthrough {kk} = {shown}", f"computed {val:.6g}")

# (e) the phase relation, decided on the solved phasors
lag = round(math.degrees(cmath.phase(VL / Vin)))
key = {-90: -90, 90: 90, 0: 0, 180: 180, -180: 180}[lag]
for c in p["phase_choices"]:
    want = "true" if c["key"] == key else "false"
    report(c["correct"] == want, f"(e) choice key {c['key']}", f"PL {c['correct']}, recomputed {want}")

print(f"{NAME} seed {SEED}: {'ALL PASS' if not fails else str(fails) + ' FAIL'}")
sys.exit(1 if fails else 0)
