#!/usr/bin/env python3
"""Check for content/prairielearn/6-midterm-3/three-line-sections.md (seed 5734).

Route 1: this page's path products (tau_g from the first section alone; Gamma_jk = (Zk - Zj)/(Zk + Zj) and tau = 1 +
Gamma at each junction; times as sums of one-way delays), in exact fractions. Route 2: a time-domain simulation of the
three sections driven by a one-step pulse (the PL course's tools/checks/_tlsim.py: characteristics with only KVL/KCL at
the generator, the junctions and the load; no coefficient anywhere). Coefficients are read off the simulation as wave
ratios, the echo and the end voltages are read at the stated times, and the first arrivals are found by scanning.
"""
import importlib.util
import os
import random
import sys
from fractions import Fraction as Fr

import numpy as np

PL = "/home/claude/akakrabz/pl-ece329"
NAME, SEED = "three-line-sections", 5734
sys.path.insert(0, os.path.join(PL, "tools", "checks"))
from _tlsim import Cascade  # noqa: E402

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
(Z1, Z2, Z3), (T1, T2, T3), Rg, RL, V0 = p["Z"], p["T"], p["Rg"], p["RL"], p["V0"]
print(f"variant: V0 = {V0} V, Rg = {Rg}, Z = {Z1}, {Z2}, {Z3} ohm, T = {T1}, {T2}, {T3} us, RL = {RL} ohm")
assert (V0, Rg, Z1, Z2, Z3, T1, T2, T3, RL) == (60, 75, 150, 300, 150, 1, 2.5, 2, 75)

# ---- route 1
G = lambda here, ahead: Fr(ahead - here, ahead + here)
tg = Fr(Z1, Rg + Z1)
V1 = tg * V0
G12, G21, G23 = G(Z1, Z2), G(Z2, Z1), G(Z2, Z3)
t12, t21, t23 = 1 + G12, 1 + G21, 1 + G23
GI23 = -G23
Gg, GL = G(Z1, Rg), G(Z3, RL)
techo = 2 * (T1 + T2)
echo = V1 * t12 * G23 * t21
tload = T1 + T2 + T3
Vload = V1 * t12 * t23 * (1 + GL)
Vgen = G12 * V1 * (1 + Gg)
mine = {"tg": tg, "V1": V1, "G12": G12, "t12": t12, "GI23": GI23, "techo": techo, "echo": echo,
        "tload": tload, "Vload": Vload, "Vgen": Vgen}
atol = {"V1": 1e-3, "echo": 1e-3, "Vload": 1e-3, "Vgen": 1e-3}
for k, val in mine.items():
    report(within(float(val), ca[k], 0.01, atol.get(k, 1e-4)), f"{k}: mine {float(val):.6g} vs PL {ca[k]:.6g}")
taui = 1 - G12
marked = [c for c in p["cur"] if c["correct"] == "true"]
report(len(marked) == 1 and abs(marked[0]["val"] - float(taui)) < 1e-12 and abs(float(t12) * Z1 / Z2 - float(taui)) < 1e-12,
       f"(f) current transmission 1 - Gamma12 = {float(taui):.6g} = tau12 Z1/Z2, and it is the option marked correct")
print("(f) options as rendered:", [round(c["val"], 4) for c in p["cur"]])

# ---- route 2: simulation with a one-step pulse; dt = 0.5 us
dt = 0.5
N = [int(round(T / dt)) for T in (T1, T2, T3)]
nst = 40
Vs = np.zeros(nst)
Vs[0] = V0
sim = Cascade([Z1, Z2, Z3], N, Rg, RL, Vs)
f0, g0, f1, g1, f2 = sim.f[0], sim.g[0], sim.f[1], sim.g[1], sim.f[2]
nJ1, nJ2 = N[0], N[0] + N[1]
report(abs(f0[0] / V0 - float(tg)) < 1e-12 and abs(f0[0] - float(V1)) < 1e-12, f"simulated launch {f0[0]:.6g} V")
report(abs(g0[nJ1] / f0[0] - float(G12)) < 1e-12 and abs(f1[nJ1] / f0[0] - float(t12)) < 1e-12,
       f"simulated junction 1: reflected/incident {g0[nJ1] / f0[0]:.6g}, transmitted/incident {f1[nJ1] / f0[0]:.6g}")
inc2, ref2 = f1[nJ1], g1[nJ2]                       # wave arriving at junction 2, and what it sends back
report(abs((-ref2 / Z2) / (inc2 / Z2) - float(GI23)) < 1e-12, f"simulated current reflection at junction 2: {(-ref2 / Z2) / (inc2 / Z2):.6g}")
report(abs((f1[nJ1] / Z2) / (f0[0] / Z1) - float(taui)) < 1e-12, "simulated current transmission at junction 1")
# backward wave arriving at z = 0: G(0, 0, n) = g0[n - N1]
back = [sim.G(0, 0, n) for n in range(nst)]
arrivals = [(n * dt, b) for n, b in enumerate(back) if abs(b) > 1e-12]
print("backward waves reaching z = 0 (t, V):", [(t, round(b, 4)) for t, b in arrivals[:6]])
report(abs(dict(arrivals)[techo] - float(echo)) < 1e-12, f"simulated wave on section 1 arriving at z = 0 at t = {techo}: {dict(arrivals)[techo]:.6g} V")
# (the simulated arrival equals the one-path product, so no other path lands at the same time)
VL = [sim.V(2, N[2], n) for n in range(nst)]
first_load = next(n for n, x in enumerate(VL) if abs(x) > 1e-12)
report(abs(first_load * dt - tload) < 1e-12 and abs(VL[first_load] - float(Vload)) < 1e-12,
       f"simulated first load voltage {VL[first_load]:.6g} V at t = {first_load * dt}")
V0end = [sim.V(0, 0, n) for n in range(nst)]
report(abs(V0end[int(round(2 * T1 / dt))] - float(Vgen)) < 1e-12 and all(abs(V0end[n]) < 1e-12 for n in range(1, int(round(2 * T1 / dt)))),
       f"simulated generator-end voltage at 2T1: {V0end[int(round(2 * T1 / dt))]:.6g} V, nothing before")

# ---- page values (rounded as printed)
page = {"tg": 2 / 3, "V1": 40, "G12": 1 / 3, "t12": 4 / 3, "GI23": 1 / 3, "techo": 7, "echo": -11.85,
        "tload": 5.5, "Vload": 23.70, "Vgen": 8.889}
for k, val in page.items():
    report(within(val, ca[k], 0.01, atol.get(k, 1e-4)), f"page value {k} = {val} within tolerance of PL {ca[k]:.6g}")
extra = {"tau12 V1+": (t12 * V1, 53.33), "Gamma23 tau12 V1+": (G23 * t12 * V1, -17.78), "tau23 tau12 V1+": (t23 * t12 * V1, 35.56),
         "Gamma12 V1+": (G12 * V1, 13.33), "Gamma_g": (Gg, -1 / 3), "Gamma_L": (GL, -1 / 3), "tau21": (t21, 2 / 3),
         "tau23": (t23, 2 / 3), "Gamma23": (G23, -1 / 3)}
for k, (val, shown) in extra.items():
    report(within(shown, float(val), 0.001, 1e-3), f"page value {k} = {shown:.6g} (exact {float(val):.6g})")

report(2 * (T1 + T2 + T3) == 11 and abs(float(Gg * G12 * V1) + 4.444) < 1e-3 and [t for t, _ in arrivals[:3]] == [2.0, 4.0, 6.0],
       "page values: load echo back at 11 us, re-reflected -4.444 V, section-1 echoes at 2, 4, 6 us")
print(f"{'ALL PASS' if fails == 0 else str(fails) + ' FAIL'}")
sys.exit(1 if fails else 0)
