#!/usr/bin/env python3
"""Build-20 check for content/prairielearn/7-final/stub-resonances.md (seed 3539).

Loads questions/final/stub-resonances/server.py, runs generate() with the seed exactly as tools/render_question.py
does, and recomputes every answer by a route of its own: the stub's input impedance from its reflection coefficient
(Gamma_L = +1 for the open end, turned by exp(-j 2 beta l)), the special frequencies and the largest loop current by
scanning frequency, and the resonances from the round-trip condition Gamma_1 Gamma_2 exp(-j 2 beta l) = 1 found by a
scan. Every number printed on the page is listed in PAGE and must lie within the box tolerance of the PrairieLearn
answer. Prints PASS/FAIL per quantity; exits 1 on any FAIL.
"""
import cmath
import importlib.util
import math
import random
import sys

import numpy as np

NAME, SEED = "stub-resonances", 3539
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
report((p["short"], p["Z0"], p["ell"], p["v8"], p["f1"], p["R"], p["V0"], p["ends_txt"]) ==
       (False, 50, "20", "2", "125", 25, 1, "both ends left open"), "statement parameters",
       str((p["short"], p["Z0"], p["ell"], p["v8"], p["f1"], p["R"], p["V0"], p["ends_txt"])))

Z0, ell, v, f1, R, V0 = 50.0, 0.20, 2e8, 125e6, 25.0, 1.0
GAMMA_END = +1.0                                        # open far end


def zin(f):
    bl = 2 * math.pi * f * ell / v
    g = GAMMA_END * cmath.exp(-2j * bl)
    return Z0 * (1 + g) / (1 - g) if abs(1 - g) > 1e-15 else complex(math.inf)


lam = v / f1 * 100                                      # cm
bl = 360 * ell * 100 / lam                              # degrees
X = zin(f1).imag
elem = 1 / (2 * math.pi * f1 * abs(X)) * 1e12            # pF (X < 0)
# scan for the first zero of X (a short) and the first zero of B = Im(1/Z_in) (an open) above f = 0
def first_root(fun, lo=1e6, hi=3000e6, step=0.5e6):
    f = lo
    while f < hi:
        a_, b_ = fun(f), fun(f + step)
        if a_ == 0:
            return f
        if a_ * b_ < 0 and abs(a_) < 10 * Z0 and abs(b_) < 10 * Z0:       # a true crossing, not a jump through infinity
            x0, x1 = f, f + step
            for _ in range(80):
                xm = 0.5 * (x0 + x1)
                if fun(x0) * fun(xm) <= 0:
                    x1 = xm
                else:
                    x0 = xm
            return 0.5 * (x0 + x1)
        f += step
    raise RuntimeError("no root")


fshort = first_root(lambda f: zin(f).imag) / 1e6
fopen = first_root(lambda f: (1 / zin(f)).imag * Z0 * Z0) / 1e6
I1 = V0 / abs(R + 1j * X) * 1000
Imax = max(V0 / abs(R + 1j * zin(f).imag) for f in np.arange(1e6, 2000e6, 0.25e6)) * 1000
# resonator with both ends open: Gamma_1 Gamma_2 exp(-j 2 beta l) = 1
fr = np.arange(1e6, 1200e6, 0.01e6)
mis = np.abs(1.0 * 1.0 * np.exp(-2j * 2 * np.pi * fr * ell / v) - 1)
res = [fr[i] / 1e6 for i in range(1, len(fr) - 1) if mis[i] < mis[i - 1] and mis[i] <= mis[i + 1] and mis[i] < 1e-3]
r1, r2 = res[0], res[1]

mine = {"lam": lam, "bl": bl, "X": X, "elem": elem, "fopen": fopen, "fshort": fshort, "I1": I1, "Imax": Imax, "r1": r1, "r2": r2}
tol = {"lam": (0.01, 0.01), "bl": (0.005, 0.2), "X": (0.02, 0.25), "elem": (0.02, 0.001), "fopen": (0.01, 0.01),
       "fshort": (0.01, 0.01), "I1": (0.02, 0.01), "Imax": (0.01, 0.01), "r1": (0.01, 0.01), "r2": (0.01, 0.01)}
for k, val in mine.items():
    report(abs(val - ca[k]) <= 1e-3 * max(1, abs(ca[k])), f"own route {k}", f"mine {val:.6g}  PL {ca[k]:.6g}")

PAGE = {"lam": 160, "bl": 45, "X": -50, "elem": 25.46, "fopen": 500, "fshort": 250, "I1": 17.89, "Imax": 40.0, "r1": 500, "r2": 1000}
for k, val in PAGE.items():
    r, a = tol[k]
    report(within(val, ca[k], r, a), f"page value {k} = {val}", f"PL {ca[k]:.6g} (rtol {r}, atol {a})")

inter = {"f0 = v/4l MHz": (v / (4 * ell) / 1e6, 250, 1e-9), "omega 1e8": (2 * math.pi * f1 / 1e8, 7.854, 5e-4),
         "|R + jX|": (abs(R + 1j * X), 55.90, 5e-3), "beta 1/m": (2 * math.pi / (lam / 100), 3.927, 5e-4)}
for k, (val, shown, t) in inter.items():
    report(abs(val - shown) <= t, f"walkthrough {k} = {shown}", f"computed {val:.6g}")

# (c) multiple choice
kind = "ind" if X > 0 else "cap"
for c in p["kind_choices"]:
    want = "true" if c["key"] == kind else "false"
    report(c["correct"] == want, f"(c) choice {c['key']}", f"PL {c['correct']}, recomputed {want}")
report(kind == "cap", "page says capacitor")

# (f) select-all: the current is zero where |Z_in| is infinite
blocked_page = {500, 1000, 1500}
for fr_ in p["freqs"]:
    z = zin(fr_["f"] * 1e6)
    blocked = (not math.isfinite(abs(z))) or abs(z) > 1e9
    want = "true" if blocked else "false"
    report(fr_["correct"] == want and ((fr_["f"] in blocked_page) == blocked), f"(f) {fr_['f']} MHz", f"PL {fr_['correct']}, recomputed {want}")

print(f"{NAME} seed {SEED}: {'ALL PASS' if not fails else str(fails) + ' FAIL'}")
sys.exit(1 if fails else 0)
