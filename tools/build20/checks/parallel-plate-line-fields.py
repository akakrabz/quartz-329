#!/usr/bin/env python3
"""Check for content/prairielearn/6-midterm-3/parallel-plate-line-fields.md (seed 4295).

Route: this page's own steps, done with vectors. Z0 and v from the per-unit-length L = mu d/W and C = eps W/d (statics,
Lecture 27 §2), not from eta d/W. For the pulse: H = y Hy with Hy solved from the top plate's current through
J_s = n x H (numpy cross products, n into the gap); the sign of E_x chosen so that E x H points along the travel
direction and |E| = eta |H|; V = -integral of E . dl from the bottom plate to the top plate (numerical quadrature);
rho_s = n . D. The sinusoid's power is integrated from the Poynting vector over the cross-section and compared with
|V|^2 / 2 Z0. Each PrairieLearn answer must match within the box tolerance (rtol 0.01); the V/I option marked correct
must be -Z0; the page's rounded values are checked too.
"""
import importlib.util
import math
import os
import random
import sys

import numpy as np

PL = "/home/claude/akakrabz/pl-ece329"
NAME, SEED = "parallel-plate-line-fields", 4295

fails = 0


def report(ok, what):
    global fails
    print(("PASS " if ok else "FAIL ") + what)
    fails += not ok


def within(a, b, rtol=0.01, atol=1e-6):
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
W, dd, epsr = p["W"], p["d"], p["epsr"]
travel = -1 if p["zdir"] == "-z" else 1
given_plate, given_dir, I_given = p["plate"], (1 if p["idir"] == "+z" else -1), float(p["I1_s"])
E0 = float(p["E0_tex"].replace("\\pi", "")) * math.pi
print(f"variant: W = {W} m, d = {dd} m, eps_r = {epsr}, travel {p['zdir']}, {I_given} A along {p['idir']} in the "
      f"{given_plate} plate, E0 = {p['E0_tex']} V/m")
assert (W, dd, epsr, travel, given_plate, given_dir, I_given) == (0.05, 0.001, 16, -1, "top", 1, 1.0)

eps0 = 1e-9 / (36 * math.pi)
mu0 = 4 * math.pi * 1e-7
eps = epsr * eps0
c = 3e8
# ---- (a) from per-unit-length L and C
Lp, Cp = mu0 * dd / W, eps * W / dd
Z0 = math.sqrt(Lp / Cp)
v = 1 / math.sqrt(Lp * Cp)
v_c = c / math.sqrt(epsr)
report(within(Z0, ca["Z0"]), f"Z0: sqrt(L/C) = {Z0:.6g} ohm vs PL {ca['Z0']:.6g}")
report(within(v / 1e8, ca["v"]) and within(v_c / 1e8, ca["v"]), f"v: 1/sqrt(LC) = {v / 1e8:.6g}e8, c/sqrt(eps_r) = {v_c / 1e8:.6g}e8 vs PL {ca['v']:.6g}e8")
eta = 120 * math.pi / math.sqrt(epsr)

# ---- (b) vectors
x, y, z = np.eye(3)
n_top, n_bot = -x, x
I_top = I_given * given_dir if given_plate == "top" else -I_given * given_dir
# J_s(top) . z = (n_top x y Hy) . z = I_top / W  -> solve for Hy
Hy = (I_top / W) / np.dot(np.cross(n_top, y), z)
H = Hy * y
Js_top, Js_bot = np.cross(n_top, H), np.cross(n_bot, H)
report(abs(Js_top @ z * W - I_top) < 1e-12 and abs(Js_bot @ z * W + I_top) < 1e-12, f"plate currents {Js_top @ z * W:+.3g} A (top), {Js_bot @ z * W:+.3g} A (bottom)")
Ex = None
for sgn in (1, -1):
    E_try = sgn * eta * abs(Hy) * x
    if np.dot(np.cross(E_try, H), z) * travel > 0:
        Ex = sgn * eta * abs(Hy)
E = Ex * x
xs = np.linspace(0, dd, 2001)
V = -np.trapezoid([E @ x for _ in xs], xs)           # -int_bottom^top E . dl, dl = x dx
rho_top = n_top @ (eps * E)
report(within(Hy, ca["Hy"]), f"Hy = {Hy:.6g} A/m vs PL {ca['Hy']:.6g}")
report(within(Ex, ca["Ex"]), f"Ex = {Ex:.6g} V/m vs PL {ca['Ex']:.6g}")
report(within(V, ca["V"]), f"V = {V:.6g} V vs PL {ca['V']:.6g}")
report(within(rho_top * 1e9, ca["rho"]), f"rho_s(top) = {rho_top * 1e9:.6g} nC/m^2 vs PL {ca['rho']:.6g}")
# (c)
ratio = V / I_top
report(abs(ratio + Z0) < 1e-9, f"V/I = {ratio:.6g} ohm = -Z0")
marked = [c_ for c_ in p["ratio"] if c_["correct"] == "true"]
report(len(marked) == 1 and marked[0]["key"] == -1.0, "(c) the option marked correct is -Z0")
print("(c) options as rendered:", [c_["text"] for c_ in p["ratio"]])

# ---- (d)
V0 = E0 * dd
S_avg = E0**2 / (2 * eta)                       # W/m^2, uniform over the gap
P = S_avg * W * dd
report(within(V0, ca["V0"]), f"|V| = {V0:.6g} V vs PL {ca['V0']:.6g}")
report(within(P, ca["P"]) and abs(P - V0**2 / (2 * Z0)) < 1e-12, f"<P> = {P:.6g} W = |V|^2/2Z0 = {V0**2 / (2 * Z0):.6g} vs PL {ca['P']:.6g}")

# ---- page values (as printed)
page = {"Z0": 1.885, "v": 0.75, "Hy": -20, "Ex": 1885, "V": -1.885, "rho": -266.7, "V0": 0.1885, "P": 0.009425}
for k, val in page.items():
    report(within(val, ca[k]), f"page value {k} = {val} within tolerance of PL {ca[k]:.6g}")
report(abs(eta - 94.25) < 0.01 and abs(Lp * 1e9 - 25.13) < 0.01 and abs(Cp * 1e9 - 7.074) < 0.001 and abs(S_avg - 188.5) < 0.05
       and abs(I_top * V - (-1.885)) < 0.001,
       f"page values: eta = {eta:.4g}, L = {Lp * 1e9:.4g} nH/m, C = {Cp * 1e9:.4g} nF/m, <S> = {S_avg:.4g} W/m^2, p = VI = {V * I_top:.4g} W")

report(abs(W * dd - 5e-5) < 1e-15 and abs(I_top / W - 20) < 1e-12 and abs(eta - 30 * math.pi) < 1e-12,
       "page values: Wd = 5e-5 m^2, J_s = 20 A/m, eta = 30 pi")
print(f"{'ALL PASS' if fails == 0 else str(fails) + ' FAIL'}")
sys.exit(1 if fails else 0)
