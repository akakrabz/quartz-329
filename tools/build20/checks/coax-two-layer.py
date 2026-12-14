#!/usr/bin/env python3
"""Check for content/prairielearn/1-electrostatics/coax-two-layer.md (seed 4993).

Loads the PrairieLearn generator exactly as tools/render_question.py does, then recomputes every answer
by an independent route: D from Gauss's law, E per layer, V(a)-V(b) by numerical integration of E_r
(scipy-free midpoint rule), C' = lambda/V. Prints PASS/FAIL per quantity.
"""
import importlib.util, math, random, sys
import numpy as np

SEED = 4993
QDIR = "/home/claude/akakrabz/pl-ece329/questions/electrostatics/coax-two-layer"
RTOL = 0.01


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
eps0 = 8.854e-12                     # the value the statement gives
a, c, b = p["a_mm"] * 1e-3, p["c_mm"] * 1e-3, p["b_mm"] * 1e-3
e1, e2 = p["er1"] * eps0, p["er2"] * eps0
lam = p["lam_nC"] * 1e-9
r1, r2 = float(p["r1_mm"]) * 1e-3, float(p["r2_mm"]) * 1e-3


def D(r):                            # Gauss: D * 2 pi r L = lam L
    return lam / (2 * math.pi * r)


def E(r):
    return D(r) / (e1 if r < c else e2)


# V(a) - V(b) = int_a^b E_r dr, midpoint rule on a fine log grid
N = 200000
edges = np.geomspace(a, b, N + 1)
mids = 0.5 * (edges[1:] + edges[:-1])
Evals = np.where(mids < c, lam / (2 * math.pi * e1 * mids), lam / (2 * math.pi * e2 * mids))
Vab = float(np.sum(Evals * np.diff(edges)))
# series-capacitor cross-check
C1 = 2 * math.pi * e1 / math.log(c / a)
C2 = 2 * math.pi * e2 / math.log(b / c)
Cser = 1 / (1 / C1 + 1 / C2)

mine = {
    "D_r1": D(r1) * 1e9,             # nC/m^2
    "E_r2": E(r2),                   # V/m
    "q_outer": -lam * 1e9,           # nC/m
    "Vab": Vab,                      # V
    "Cp": lam / Vab * 1e12,          # pF/m
}
print(f"seed {SEED}: a={p['a_mm']} mm, c={p['c_mm']} mm, b={p['b_mm']} mm, er1={p['er1']}, er2={p['er2']}, lambda={p['lam_nC']} nC/m")
print(f"  r1={r1*1e3:g} mm, r2={r2*1e3:g} mm, ln(c/a)={math.log(c/a):.4f}, ln(b/c)={math.log(b/c):.4f}")
print(f"  E just inside layer 1 at r=c-: {lam/(2*math.pi*e1*c):.2f} V/m, just inside layer 2 at r=c+: {lam/(2*math.pi*e2*c):.2f} V/m")
print(f"  V drop across layer 1: {lam/(2*math.pi*e1)*math.log(c/a):.3f} V, across layer 2: {lam/(2*math.pi*e2)*math.log(b/c):.3f} V")
print(f"  layer capacitances: C1'={C1*1e12:.2f} pF/m, C2'={C2*1e12:.2f} pF/m, series={Cser*1e12:.3f} pF/m")
fails = 0
for k, v in mine.items():
    ref = ca[k]
    ok = abs(v - ref) <= RTOL * abs(ref) + 1e-9
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'} {k}: mine={v:.6g} PL={ref:.6g}")
ok = abs(Cser * 1e12 - ca["Cp"]) <= RTOL * ca["Cp"]
fails += not ok
print(f"{'PASS' if ok else 'FAIL'} Cp (series formula): mine={Cser*1e12:.6g} PL={ca['Cp']:.6g}")
sys.exit(1 if fails else 0)
