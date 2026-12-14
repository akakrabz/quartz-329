"""Check for content/prairielearn/6-midterm-3/quickfire-mc-3.md (seed 5895).

Runs the question's generate() as tools/render_question.py does. For each of the six drawn items the truth is
recomputed by this script's own route and every offered choice is judged against it (each choice carries a
machine-readable val or key):
  gammai   KVL/Ohm at the load solved for the reflected voltage, then currents I = +V/Z0 (incident), -V/Z0 (reflected)
  inject   generator node solved with the line replaced by Z0
  losstan  exact gamma = sqrt(j w mu (sigma + j w eps)); loss tangent = 2 alpha beta / (beta^2 - alpha^2)
  polname  tip of E traced at a fixed point over one period
  steady   the bounce series summed term by term (200 round trips)
  gamma    tangential E and H continuity solved as a 2x2 system
Generators not drawn for this seed have no branch here.
"""
import cmath
import importlib.util
import math
import random
import re
import sys

import numpy as np

SEED = 5895
Q = "/home/claude/akakrabz/pl-ece329/questions/midterm3/quickfire-mc-3"


def load(seed):
    spec = importlib.util.spec_from_file_location("server", Q + "/server.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(seed)
    np.random.seed(seed % (2**32 - 1))
    data = {"params": {}, "correct_answers": {}, "variant_seed": seed, "options": {}}
    mod.generate(data)
    return data


fails = 0
d = load(SEED)
items = d["params"]["items"]
IDX = {"x": 0, "y": 1, "z": 2}
MU0, EPS0 = 4e-7 * math.pi, 1e-9 / (36 * math.pi)


def judge(it, truth, by="val"):
    """Mark the choice(s) equal to truth and compare with the key; print one PASS/FAIL line."""
    global fails
    if by == "val":
        mine = [i for i, c in enumerate(it["choices"]) if abs(c["val"] - truth) <= 1e-6 * max(1, abs(truth))]
    else:
        mine = [i for i, c in enumerate(it["choices"]) if c["key"] == truth]
    pl = [i for i, c in enumerate(it["choices"]) if c["correct"] == "true"]
    ok = mine == pl and len(pl) == 1
    fails += not ok
    txt = it["choices"][pl[0]]["text"]
    print(f"{'PASS' if ok else 'FAIL'}  ({it['num']}) {it['gen']:8s} truth = {truth if by != 'val' else round(truth, 6)}   PL key = {txt}")


def tip_kind(Ea, Eb, a, b, w, s):
    """E = E0 (a_hat Ea + b_hat Eb) e^{-/+ j beta w}; classify by tracing at w = 0."""
    u = np.zeros(3); u[IDX[w]] = s
    def f(t):
        v = np.zeros(3); v[IDX[a]] = (Ea * cmath.exp(1j * t)).real; v[IDX[b]] = (Eb * cmath.exp(1j * t)).real; return v
    tt = np.linspace(0, 2 * math.pi, 721)
    mags = [np.linalg.norm(f(t)) for t in tt]
    turn = [np.dot(u, np.cross(f(t), f(t + 1e-5) - f(t))) for t in tt]
    if max(abs(x) for x in turn) < 1e-12:
        return "lin"
    if np.ptp(mags) > 1e-9:
        return "ell"
    return "rc" if np.mean(turn) > 0 else "lc"


for it in items:
    g, dd = it["gen"], it["data"]
    print(f"      ({it['num']}) {g}: data {dd}")
    if g == "gammai":
        Z0, RL = dd["Z0"], dd["RL"]
        Vi = 1.0
        # unknowns Vr, VL:  VL = Vi + Vr (voltages add) ;  VL = RL (Vi - Vr)/Z0 (Ohm's law with the line currents)
        M = np.array([[-1.0, 1.0], [RL / Z0, 1.0]])
        Vr, VL = np.linalg.solve(M, [Vi, RL * Vi / Z0])
        Ii, Ir = Vi / Z0, -Vr / Z0
        judge(it, Ir / Ii)
        print(f"            Gamma_L(voltage) = {Vr:.6g}, current ratio = {Ir/Ii:.6g}")
    elif g == "inject":
        V0, Rg, Z0 = dd["V0"], dd["Rg"], dd["Z0"]
        # node: (V0 - V)/Rg = V/Z0
        V = np.linalg.solve([[1 / Rg + 1 / Z0]], [V0 / Rg])[0]
        judge(it, V)
        print(f"            V+ = {V:.6g} V; DC value would be {V0*dd['RL']/(Rg+dd['RL']):.6g} V")
    elif g == "losstan":
        sigma, er, f = dd["sigma"], dd["er"], dd["f"]
        om = 2 * math.pi * f
        gam = cmath.sqrt(1j * om * MU0 * (sigma + 1j * om * er * EPS0))
        al, be = gam.real, gam.imag
        tl = 2 * al * be / (be ** 2 - al ** 2)
        key = "good" if tl > 10 else "diel" if tl < 0.1 else "mid"
        judge(it, key, by="key")
        print(f"            loss tangent = {tl:.4g}")
    elif g == "polname":
        coef = dd["coef"]
        c = {"+j": 1j, "-j": -1j, "+": 1, "-": -1, "+2j": 2j, "-2j": -2j}[coef]
        judge(it, tip_kind(1.0, c, dd["a"], dd["b"], dd["w"], dd["s"]), by="key")
    elif g == "steady":
        V0, Rg, Z0, RL = dd["V0"], dd["Rg"], dd["Z0"], dd["RL"]
        GL, Gg = (RL - Z0) / (RL + Z0), (Rg - Z0) / (Rg + Z0)
        Vp = V0 * Z0 / (Rg + Z0)
        VL = sum(Vp * (GL * Gg) ** k * (1 + GL) for k in range(200))
        judge(it, VL)
        print(f"            Gamma_L = {GL:.4g}, Gamma_g = {Gg:.4g}, V+ = {Vp:.4g}, first load voltage = {Vp*(1+GL):.4g}, sum = {VL:.6g}")
    elif g == "gamma":
        n = dd["n"]
        eta_d = 120 * math.pi / n
        e1, e2 = (120 * math.pi, eta_d) if dd["into"] else (eta_d, 120 * math.pi)
        # Ei = 1:  1 + Gam = tau ;  (1 - Gam)/e1 = tau/e2
        Gam, tau = np.linalg.solve([[1.0, -1.0], [-1 / e1, -1 / e2]], [-1.0, -1 / e1])
        judge(it, Gam)
        print(f"            Gamma = {Gam:.6g}, tau = {tau:.6g}")
    else:
        print(f"FAIL  ({it['num']}) {g}: no branch in this script")
        fails += 1
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
sys.exit(1 if fails else 0)
