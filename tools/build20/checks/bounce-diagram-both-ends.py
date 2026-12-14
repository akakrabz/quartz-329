#!/usr/bin/env python3
"""Check for content/prairielearn/6-midterm-3/bounce-diagram-both-ends.md (seed 6616).

Route 1: this page's own closed forms (voltage divider at t = 0, Gamma from each end's resistance, wave-by-wave sums,
DC divider), in exact fractions. Route 2: a time-domain simulation of the line by the method of characteristics with
only the circuit laws at the two ends (the PL course's tools/checks/_tlsim.py, which uses no coefficient). Each
PrairieLearn answer must match route 1 within the box tolerance (rtol 0.01), and route 1 must match route 2. The plot MC
is checked by sampling the simulated V(l, t) against each candidate's drawn record. The rounded values printed on the
page are checked against the PrairieLearn answers too.
"""
import importlib.util
import os
import random
import sys
from fractions import Fraction as Fr

import numpy as np

PL = "/home/claude/akakrabz/pl-ece329"
NAME, SEED = "bounce-diagram-both-ends", 6616
sys.path.insert(0, os.path.join(PL, "tools", "checks"))
from _tlsim import Cascade, step_index  # noqa: E402

fails = 0


def report(ok, what):
    global fails
    print(("PASS " if ok else "FAIL ") + what)
    fails += not ok


def within(a, b, rtol=0.01, atol=1e-4):
    return abs(a - b) <= max(rtol * abs(b), atol)


def load():
    spec = importlib.util.spec_from_file_location("server", os.path.join(PL, "questions", "midterm3", NAME, "server.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(SEED)
    np.random.seed(SEED % (2**32 - 1))
    d = {"params": {}, "correct_answers": {}, "variant_seed": SEED, "options": {}}
    mod.generate(d)
    return d


d = load()
p, ca = d["params"], d["correct_answers"]
Z0, Rg, RL, V0, T = p["Z0"], p["Rg"], p["RL"], p["V0"], p["T"]
print(f"variant: V0 = {V0} V, Rg = {Rg}, Z0 = {Z0}, RL = {RL} ohm, l = {p['ell_s']} {p['ell_u']}, T = {T} us")
assert (V0, Rg, Z0, RL, T) == (180, 200, 100, 20, 0.5)

# ---- route 1: closed forms
tg = Fr(Z0, Rg + Z0)
GL = Fr(RL - Z0, RL + Z0)
Gg = Fr(Rg - Z0, Rg + Z0)
V1p = tg * V0
V1m = GL * V1p
V2p = Gg * V1m
V2m = GL * V2p
V3p = Gg * V2m
I1p = V1p / Z0 * 1000                 # mA, forward wave: I = +V/Z0
I1m = -V1m / Z0 * 1000                # backward wave: I = -V/Z0
Vs1, Vs2 = V1p, V1p + V1m + V2p       # source end on (0, 2T), (2T, 4T)
VL1, VL2 = V1p + V1m, V1p + V1m + V2p + V2m   # load end on (T, 3T), (3T, 5T)
Vinf = Fr(V0 * RL, Rg + RL)
Iinf = Fr(V0, Rg + RL) * 1000
mine = {"tg": tg, "GL": GL, "Gg": Gg, "V1m": V1m, "V2p": V2p, "I1p": I1p, "I1m": I1m,
        "Vs1": Vs1, "Vs2": Vs2, "VL1": VL1, "VL2": VL2, "Vinf": Vinf, "Iinf": Iinf}
atol = {"tg": 1e-4, "GL": 1e-4, "Gg": 1e-4, "I1p": 1e-2, "I1m": 1e-2, "Iinf": 1e-2}
for k, v in mine.items():
    report(within(float(v), ca[k], 0.01, atol.get(k, 1e-3)), f"{k}: mine {float(v):.6g} vs PL {ca[k]:.6g}")

# ---- route 2: simulation, no coefficients
N = 40
dt = T / N
sim = Cascade([Z0], [N], Rg, RL, np.full(60 * N, float(V0)))
f, g = sim.f[0], sim.g[0]
report(abs(f[0] - float(V1p)) < 1e-9 and abs(g[N] - float(V1m)) < 1e-9 and abs((f[2 * N] - f[2 * N - 1]) - float(V2p)) < 1e-9,
       f"simulated waves V1+ {f[0]:.6g}, V1- {g[N]:.6g}, V2+ {f[2 * N] - f[2 * N - 1]:.6g}")
Vsim = lambda k, t: sim.V(0, k, step_index(t, dt))
Isim = lambda k, t: sim.I(0, k, step_index(t, dt))
report(abs(Isim(N // 2, 0.75 * T) * 1e3 - float(I1p)) < 1e-6
       and abs((Isim(N // 2, 1.75 * T) - Isim(N // 2, 0.75 * T)) * 1e3 - float(I1m)) < 1e-6, "simulated wave currents at the midpoint")
report(abs(Vsim(0, 1.0 * T) - float(Vs1)) < 1e-9 and abs(Vsim(0, 3.0 * T) - float(Vs2)) < 1e-9, "simulated source-end levels")
report(Vsim(N, 0.5 * T) == 0 and abs(Vsim(N, 2.0 * T) - float(VL1)) < 1e-9 and abs(Vsim(N, 4.0 * T) - float(VL2)) < 1e-9,
       "simulated load-end levels")
report(abs(sim.V(0, 5, 59 * N) - float(Vinf)) < 1e-6 and abs(sim.I(0, 5, 59 * N) * 1e3 - float(Iinf)) < 1e-4, "simulated late-time V and I")

# ---- (d) plot MC: the one whose record matches the simulated V(l, t) is the one marked correct
grid = [(j + 0.5) * T / 8 for j in range(40)]
for ch in p["plots"]:
    rec = lambda t, s=ch["segs"]: next(v for a, b, v in s if a <= t < b)
    matches = all(abs(Vsim(N, t) - rec(t)) < 1e-9 for t in grid)
    report(matches == (ch["correct"] == "true"), f"plot {ch['key']}: matches simulation = {matches}, marked {ch['correct']}")
order = [ch["key"] for ch in p["plots"]]
print("plot order as rendered:", order)

# ---- the rounded numbers printed on the page
page = {"tg": 1 / 3, "GL": -2 / 3, "Gg": 1 / 3, "V1m": -40, "V2p": -13.33, "I1p": 600, "I1m": 400,
        "Vs1": 60, "Vs2": 6.667, "VL1": 20, "VL2": 15.56, "Vinf": 16.36, "Iinf": 818.2}
for k, v in page.items():
    report(within(v, ca[k], 0.01, atol.get(k, 1e-3)), f"page value {k} = {v} within tolerance of PL {ca[k]:.6g}")
extra = {"V1+": (V1p, 60), "V2-": (V2m, 8.889), "V3+": (V3p, 2.963), "I2+ (mA)": (V2p / Z0 * 1000, -133.3),
         "I2- (mA)": (-V2m / Z0 * 1000, -88.89), "I3+ (mA)": (V3p / Z0 * 1000, 29.63),
         "V(0) on (4T,6T)": (Vs2 + V2m + V3p, 18.52), "V(l) on (5T,7T)": (VL2 + V3p * (1 + GL), 16.54),
         "wrong-sign plot level 1": (V1p * (1 - GL), 100), "wrong-sign plot level 2": (V1p * (1 - GL) + (-GL * V1p * Gg) * (1 - GL), 122.2),
         "I at load on (T,3T) (A)": ((I1p + I1m) / 1000, 1), "R_L check (ohm)": (VL1 / ((I1p + I1m) / 1000), 20),
         "Gamma_L Gamma_g": (GL * Gg, -2 / 9), "T (us)": (Fr(p["ell_s"]) / Fr(2 * 10**8) * 10**6, 0.5)}
for k, (v, shown) in extra.items():
    report(within(shown, float(v), 0.001, 1e-3), f"page value {k} = {shown} (exact {float(v):.6g})")

print(f"{'ALL PASS' if fails == 0 else str(fails) + ' FAIL'}")
sys.exit(1 if fails else 0)
