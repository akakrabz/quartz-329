#!/usr/bin/env python3
"""Check for content/prairielearn/1-electrostatics/lossy-capacitor-relaxation.md (seed 412).

Loads the generator as tools/render_question.py does. Recomputes by my own route, for whichever geometry
the seed drew: C from Gauss -> E -> V by numerical integration (C = Q/V); G by summing the resistances of
thin shells, R = sum dr/(sigma * area(r)); tau = C/G; Q(t) by integrating dQ/dt = -G Q/C with small Euler
steps; I(0+) = G V0 = G Q0/C.
"""
import importlib.util, math, random, sys
import numpy as np

SEED = 412
QDIR = "/home/claude/akakrabz/pl-ece329/questions/electrostatics/lossy-capacitor-relaxation"
RTOL = 0.01
EPS0 = 8.854e-12


def load(seed):
    spec = importlib.util.spec_from_file_location("server", QDIR + "/server.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(seed)
    np.random.seed(seed % (2**32 - 1))
    data = {"params": {}, "correct_answers": {}, "variant_seed": seed, "options": {}}
    mod.generate(data)
    return data


data = load(SEED)
p, ca = data["params"], data["correct_answers"]
g, er, sigma, Q0, t1 = p["geometry"], p["er"], p["sigma"], p["Q0"] * 1e-9, p["t1"] * 1e-6
eps = er * EPS0
print(f"seed {SEED}: geometry={g}, eps_r={er}, sigma={sigma:g} S/m, Q0={p['Q0']} nC, t={p['t1']} us")

# area(r) of the surface the flux/current crosses, and the integration limits
if g == "plates":
    A, d = p["A_cm2"] * 1e-4, p["d_mm"] * 1e-3
    area, lo, hi = (lambda r: A + 0 * r), 0.0, d
    print(f"  A={p['A_cm2']} cm^2, d={p['d_mm']} mm")
elif g == "coax":
    a, b, L = p["a_mm"] * 1e-3, p["b_mm"] * 1e-3, p["L_m"]
    area, lo, hi = (lambda r: 2 * math.pi * r * L), a, b
    print(f"  a={p['a_mm']} mm, b={p['b_mm']} mm, length={L} m, ln(b/a)={math.log(b/a):.5f}")
else:
    a, b = p["a_cm"] * 1e-2, p["b_cm"] * 1e-2
    area, lo, hi = (lambda r: 4 * math.pi * r * r), a, b
    print(f"  a={p['a_cm']} cm, b={p['b_cm']} cm")

N = 400000
edges = np.geomspace(lo, hi, N + 1) if lo > 0 else np.linspace(lo, hi, N + 1)
mids = 0.5 * (edges[1:] + edges[:-1])
dr = np.diff(edges)
Qt_test = 1.0                                   # any charge: Gauss gives D = Q/area, E = D/eps
V = float(np.sum(Qt_test / (eps * area(mids)) * dr))
C = Qt_test / V
R = float(np.sum(dr / (sigma * area(mids))))
G = 1 / R
tau = C / G
# Euler integration of dQ/dt = -(G/C) Q up to t1
steps = 200000
h = t1 / steps
Q = Q0
for _ in range(steps):
    Q -= h * (G / C) * Q
I0 = G * Q0 / C
print(f"  V0 = Q0/C = {Q0/C:.4g} V;  t/tau = {t1/tau:.4f};  eps/sigma = {eps/sigma*1e6:.6g} us")
mine = {"C": C * 1e12, "G": G * 1e9, "tau": tau * 1e6, "Qt": Q * 1e9, "I0": I0 * 1e6}
fails = 0
for k, v in mine.items():
    ref = ca[k]
    ok = abs(v - ref) <= RTOL * abs(ref) + 1e-9
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'} {k}: mine={v:.6g} PL={ref:.6g}")
sys.exit(1 if fails else 0)
