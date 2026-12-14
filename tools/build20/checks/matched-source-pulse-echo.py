#!/usr/bin/env python3
"""Check for content/prairielearn/6-midterm-3/matched-source-pulse-echo.md (seed 8880).

Route 1: this page's reasoning (DC circuit for the step; tau_g, Gamma from the end conditions; the pulse as a step minus
a delayed step, so at z = 0 the incident wave is present for 0 < t < tp and the echo for 2T < t < 2T + tp).
Route 2: a time-domain simulation of the line driven by the actual pulse (the PL course's tools/checks/_tlsim.py:
characteristics plus the circuit laws at the two ends, no coefficients), sampled at z = 0 at the three times, and the
energy bookkeeping integrated from the simulated V and I. Each PrairieLearn answer must match within the box
tolerance; the plot and energy MCs must be marked as this page says. The page's rounded values are checked too.
"""
import importlib.util
import os
import random
import sys

import numpy as np

PL = "/home/claude/akakrabz/pl-ece329"
NAME, SEED = "matched-source-pulse-echo", 8880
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
Z0, V0, v, T, short, m = p["Z0"], p["V0"], p["v"], p["T"], p["short"], p["m"]
Rg = Z0                                   # the statement: Rg = Z0
ell = v * T
tp = m * T
ta, tb, tc = (float(x) for x in (p["ta"], p["tb"], p["tc"]))
print(f"variant: Rg = Z0 = {Z0} ohm, v = {v} m/us, l = {ell} m, end {'short' if short else 'open'}, V0 = {V0} V, "
      f"pulse 0..{tp} us, times {ta}, {tb}, {tc} us")
assert (Z0, V0, v, ell, short, tp, ta, tb, tc) == (75, 120, 200, 400, False, 12, 2, 8, 14)

# ---- route 1
# (a) DC: open end, no current, no drop across Rg
Vdc0, Idc = float(V0), 0.0
# (b)
tg = Z0 / (Rg + Z0)
GL = 1.0                                  # open: I = 0 forces g = f at the end
Gg = (Rg - Z0) / (Rg + Z0)


def at_source(t):
    inc = tg * V0 if 0 < t < tp else 0.0
    echo = GL * tg * V0 if 2 * T < t < 2 * T + tp else 0.0
    return inc + echo, (inc - echo) / Z0


mine = {"Vdc0": Vdc0, "Idc": Idc, "tg": tg, "GL": GL, "Gg": Gg}
for nm, t in zip("abc", (ta, tb, tc)):
    mine["V" + nm], mine["I" + nm] = at_source(t)
atol = {"Vdc0": 1e-3, "Va": 1e-3, "Vb": 1e-3, "Vc": 1e-3}
for k, val in mine.items():
    report(within(val, ca[k], 0.01, atol.get(k, 1e-4)), f"{k}: mine {val:.6g} vs PL {ca[k]:.6g}")

# ---- route 2: simulate the pulse; open end is RL = None
N = 50
dt = T / N
nst = int(round((tp + 4 * T) / dt)) + 10
Vs = np.array([V0 if (n * dt < tp) else 0.0 for n in range(nst)])
sim = Cascade([Z0], [N], Rg, None, Vs)
for nm, t in zip("abc", (ta, tb, tc)):
    n = step_index(t, dt)
    report(abs(sim.V(0, 0, n) - mine["V" + nm]) < 1e-9 and abs(sim.I(0, 0, n) - mine["I" + nm]) < 1e-12,
           f"simulated z = 0 at t = {t}: V {sim.V(0, 0, n):.6g}, I {sim.I(0, 0, n):.6g}")
# steady state of a step, simulated
sims = Cascade([Z0], [N], Rg, None, np.full(40 * N, float(V0)))
report(abs(sims.V(0, 0, 39 * N) - Vdc0) < 1e-9 and abs(sims.I(0, N, 39 * N)) < 1e-12, "simulated step steady state")
# simulated V(0, t) record against the plot candidates
grid = [(j + 0.5) * T / 4 for j in range(4 * (m + 3))]
for ch in p["plots"]:
    rec = lambda t, s=ch["segs"]: next(val for a, b, val in s if a <= t < b)
    ok = all(abs(sim.V(0, 0, step_index(t, dt)) - rec(t)) < 1e-9 for t in grid)
    report(ok == (ch["correct"] == "true"), f"plot {ch['key']}: matches simulation = {ok}, marked {ch['correct']}")
print("plot order as rendered:", [ch["key"] for ch in p["plots"]])

# ---- (e) energy: source delivers, Rg heats, far end takes nothing, line ends empty
n_all = nst
Vg0 = np.array([sim.V(0, 0, n) for n in range(n_all)])
Ig0 = np.array([sim.I(0, 0, n) for n in range(n_all)])
VL = np.array([sim.V(0, N, n) for n in range(n_all)])
IL = np.array([sim.I(0, N, n) for n in range(n_all)])
E_src = np.sum(Vs[:n_all] * Ig0) * dt
E_Rg = np.sum(Rg * Ig0**2) * dt
E_load = np.sum(VL * IL) * dt
late = [abs(sim.V(0, k, n_all - 1)) + abs(sim.I(0, k, n_all - 1)) for k in range(N + 1)]
report(E_src > 0 and abs(E_src - E_Rg) < 1e-9 * E_src and abs(E_load) < 1e-12 and max(late) < 1e-12,
       f"energy: source {E_src:.6g} uJ, Rg {E_Rg:.6g}, far end {E_load:.3g}, line empty at the end")
marked = {c["key"]: c["correct"] for c in p["energy"]}
report(marked == {"rg": "true", "load": "false", "stored": "false", "none": "false"}, f"energy MC marked {marked}")
print("energy order as rendered:", [c["key"] for c in p["energy"]])

# ---- page values
page = {"Vdc0": 120, "Idc": 0, "tg": 0.5, "GL": 1, "Gg": 0, "Va": 60, "Ia": 0.8, "Vb": 120, "Ib": 0, "Vc": 60, "Ic": -0.8}
for k, val in page.items():
    report(within(val, ca[k], 0.01, atol.get(k, 1e-4)), f"page value {k} = {val} within tolerance of PL {ca[k]:.6g}")
# the page's energy story: power flows at z = 0 only while I(0) != 0
t_axis = np.arange(n_all) * dt
on = t_axis < tp
E_Rg_on, E_Rg_off = np.sum(Rg * Ig0[on]**2) * dt, np.sum(Rg * Ig0[~on]**2) * dt
P_src0 = V0 * tg * V0 / Z0
report(abs(E_src - 384) < 1e-6 and abs(E_Rg_on - 192) < 1e-6 and abs(E_Rg_off - 192) < 1e-6 and abs(P_src0 - 96) < 1e-12,
       f"page: source {E_src:.6g} uJ (96 W for 2T), Rg {E_Rg_on:.6g} uJ while the source is on + {E_Rg_off:.6g} uJ after")
report(T == 2 and 2 * T == 4 and tp + 2 * T == 16 and abs(Rg * (tg * V0 / Z0) ** 2 - 48) < 1e-9 and abs(tg * V0 / Z0 - 0.8) < 1e-12,
       "page values: T = 2 us, round trip 4 us, record ends at 16 us, 48 W in Rg, 0.8 A")
print(f"{'ALL PASS' if fails == 0 else str(fails) + ' FAIL'}")
sys.exit(1 if fails else 0)
