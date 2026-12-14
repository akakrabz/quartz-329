#!/usr/bin/env python3
"""Check for content/prairielearn/6-midterm-3/two-pulses-at-a-probe.md (seed 8800).

Route 1: this page's reading of the record (path lengths z_p and 2l - z_p give v; eps_r = (c/v)^2; the height ratio is
Gamma_L; silence means Gamma_g = 0; launched height by the divider at t = 0; load voltage A(1 + Gamma_L); the third
path 2l + z_p). Route 2: a time-domain simulation of the line (the PL course's tools/checks/_tlsim.py: characteristics
with only the circuit laws at the two ends) for the values found, which must reproduce the stated probe record
exactly, show a third pulse for any other R_g, and give the load voltage and the part (e) record.
"""
import importlib.util
import os
import random
import sys
from fractions import Fraction as Fr

import numpy as np

PL = "/home/claude/akakrabz/pl-ece329"
NAME, SEED = "two-pulses-at-a-probe", 8800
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
Z0, ell, V0, Rg2 = p["Z0"], p["ell"], p["V0"], p["Rg2"]
zp, t1, t2 = float(p["zp"]), float(p["t1"]), float(p["t2"])
rho = Fr(p["rho"]).limit_denominator(100)          # height ratio of the two recorded pulses
print(f"variant: Z0 = {Z0} ohm, l = {ell} m, V0 = {V0} V, probe z_p = {zp} m, pulses at {t1} and {t2} us, "
      f"ratio {rho}, Rg' = {Rg2} ohm")
assert (Z0, ell, V0, zp, t1, t2, rho, Rg2) == (150, 60, 20, 30, 0.15, 0.45, Fr(-1, 2), 50)

# ---- route 1
c = 300.0
v = zp / t1
report(abs((2 * ell - zp) / v - t2) < 1e-12, "the second time agrees with the path 2l - z_p")
epsr = (c / v) ** 2
GL = rho
RL = Z0 * (1 + GL) / (1 - GL)
Rg = Z0                                   # Gamma_g = 0
A = Fr(V0) * Fr(Z0, Rg + Z0)
Vload = A * (1 + GL)
A2 = Fr(V0) * Fr(Z0, Rg2 + Z0)
Gg2 = Fr(Rg2 - Z0, Rg2 + Z0)
t3 = (2 * ell + zp) / v
C = A2 * GL * Gg2
mine = {"v": v, "epsr": epsr, "GL": GL, "RL": RL, "Rg": Rg, "A": A, "Vload": Vload, "A2": A2, "t3": t3, "C": C}
atol = {"GL": 1e-4, "t3": 1e-4}
for k, val in mine.items():
    report(within(float(val), ca[k], 0.01, atol.get(k, 1e-3)), f"{k}: mine {float(val):.6g} vs PL {ca[k]:.6g}")
marked = {c_["key"]: c_["correct"] for c_ in p["why"]}
report(marked == {"matched": "true", "loadabs": "false", "cancel": "false", "lossy": "false"}, f"(c) MC marked {marked}")
print("(c) options as rendered:", [c_["key"] for c_ in p["why"]])

# ---- route 2: simulate; dt = 0.05 us -> line of N steps, probe at k = z_p / (v dt)
dt = 0.05
N = int(round(ell / v / dt))
kp = int(round(zp / v / dt))


def probe_record(Rg_try, RL_try, nst=60):
    Vs = np.zeros(nst)
    Vs[0] = V0
    s = Cascade([Z0], [N], Rg_try, RL_try, Vs)
    rec = [(n * dt, s.V(0, kp, n)) for n in range(nst)]
    load_ = [(n * dt, s.V(0, N, n)) for n in range(nst)]
    return [(round(t, 6), x) for t, x in rec if abs(x) > 1e-12], [(round(t, 6), x) for t, x in load_ if abs(x) > 1e-12]


rec, rload = probe_record(float(Rg), float(RL))
print("simulated probe record (t, V):", [(t, round(x, 6)) for t, x in rec])
report(len(rec) == 2 and rec[0][0] == t1 and rec[1][0] == t2 and abs(rec[0][1] - float(A)) < 1e-12
       and abs(rec[1][1] / rec[0][1] - float(rho)) < 1e-12, "simulation reproduces the two-pulse record and nothing more")
report(len(rload) == 1 and abs(rload[0][1] - float(Vload)) < 1e-12, f"simulated load pulse {rload[0][1]:.6g} V at {rload[0][0]} us")
others = [Rx for Rx in (50, 75, 100, 125, 175, 200, 300) if len(probe_record(float(Rx), float(RL))[0]) > 2]
report(len(others) == 7, "every other Rg tried gives a third pulse")
rec2, _ = probe_record(float(Rg2), float(RL))
print("simulated probe record with Rg' (t, V):", [(t, round(x, 6)) for t, x in rec2[:4]])
report(abs(rec2[0][1] - float(A2)) < 1e-12 and rec2[2][0] == t3 and abs(rec2[2][1] - float(C)) < 1e-12,
       "simulation with Rg' gives the first and third pulses")

# ---- page values
page = {"v": 200, "epsr": 2.25, "GL": -0.5, "RL": 50, "Rg": 150, "A": 10, "Vload": 5, "A2": 15, "t3": 0.75, "C": 3.75}
for k, val in page.items():
    report(within(val, ca[k], 0.01, atol.get(k, 1e-3)), f"page value {k} = {val} within tolerance of PL {ca[k]:.6g}")
report(abs(float(Gg2) + 0.5) < 1e-12 and abs(rec2[1][1] + 7.5) < 1e-12, "page values: Gamma_g' = -1/2, second pulse with Rg' = -7.5 V")

I_load = (float(A) - float(GL * A)) / Z0
report(abs(I_load - 0.1) < 1e-12 and abs(float(Vload) / I_load - RL) < 1e-9 and rec2[3][0] == 1.05,
       f"page values: load current {I_load:.4g} A gives V/I = R_L; fourth pulse with Rg' at {rec2[3][0]} us")
print(f"{'ALL PASS' if fails == 0 else str(fails) + ' FAIL'}")
sys.exit(1 if fails else 0)
