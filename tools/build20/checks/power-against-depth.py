"""Check for content/prairielearn/6-midterm-3/power-against-depth.md (seed 2307).

Runs the question's generate() as tools/render_question.py does, then recomputes by its own route: the frequency
found numerically (brentq) from Re sqrt(j omega mu0 sigma) = alpha, eta = j omega mu / gamma, <S> = 1/2 Re(E x H*)
with numpy vectors, the 30 dB depth by root finding, the heat as the integral of sigma |E|^2 / 2 (scipy quad), and
the new skin depth from the new conductivity. Also prints sigma/(omega eps) to confirm the good-conductor regime.
"""
import cmath
import importlib.util
import math
import random
import sys

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

SEED = 2307
Q = "/home/claude/akakrabz/pl-ece329/questions/midterm3/power-against-depth"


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


def chk(name, mine, pl, rtol=0.01, atol=1e-9):
    global fails
    ok = abs(mine - pl) <= max(rtol * abs(pl), atol)
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {name:10s} mine = {mine:.6g}   PL = {pl:.6g}")


def chk_key(name, mine, pl):
    global fails
    ok = mine == pl
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {name:10s} mine = {mine}   PL = {pl}")


d = load(SEED)
p, ca = d["params"], d["correct_answers"]
MU0 = 4e-7 * math.pi
EPS0 = 8.854e-12
print("medium:", p["name"], " field:", p["field_tex"], " d =", p["d"], " X dB =", p["XdB"], " change:", p["change"])
a, sigma, E0, Sfac = p["a"], p["sigma"], p["E0"], p["Sfac"]
IDX = {"x": 0, "y": 1, "z": 2}

# (a) regime key
regime = [c["key"] for c in p["regime"] if c["correct"] == "true"][0]
chk_key("regime", "good", regime)

# (b) frequency from the good-conductor gamma, found numerically
def gam(f, s=sigma):
    return cmath.sqrt(1j * 2 * math.pi * f * MU0 * s)

f = brentq(lambda f: gam(f).real - a, 1.0, 1e12, xtol=1e-9, rtol=1e-14)
g = gam(f)
chk("delta", 1 / g.real, ca["delta"])
chk("lam", 2 * math.pi / g.imag, ca["lam"])
chk("f", f / 1e3, ca["f"])
eta = 1j * 2 * math.pi * f * MU0 / g
chk("eta_mag", abs(eta), ca["eta_mag"], atol=1e-12)
print(f"      angle eta = {math.degrees(cmath.phase(eta)):.4g} deg; sigma/(omega eps) = {sigma/(2*math.pi*f*p['epsr']*EPS0):.4g}")
ge = cmath.sqrt(1j * 2 * math.pi * f * MU0 * (sigma + 1j * 2 * math.pi * f * p["epsr"] * EPS0))
print(f"      exact gamma with eps_r included: {ge.real:.5f} + j{ge.imag:.5f} (the question gives 0.05 + j0.05)")

# (c) <S> from the vector fields
ea = np.zeros(3); ea[IDX[p["ax"]]] = 1
u = np.array([0, 0, 1.0])


def S_at(z):
    E = ea * E0 * cmath.exp(-g * z)
    H = np.cross(u, E) / eta
    return 0.5 * np.real(np.cross(E, np.conj(H)))[2]

chk("S0", S_at(0) * Sfac, ca["S0"])
chk("Sd", S_at(p["d"]) * Sfac, ca["Sd"])

# (d) dB rate and the X dB depth by root finding
rate = 10 * math.log10(S_at(0) / S_at(1.0))
chk("dBm", rate, ca["dBm"])
zX = brentq(lambda z: 10 * math.log10(S_at(0) / S_at(z)) - p["XdB"], 0, 50 / a)
chk("zX", zX, ca["zX"])

# (e) heat in the layer: integral of 1/2 sigma |E|^2
Q_, _ = quad(lambda z: 0.5 * sigma * abs(E0 * cmath.exp(-g * z)) ** 2, 0, p["d"])
chk("Qd", Q_ * Sfac, ca["Qd"])

# (f) new skin depth
what, m = p["what"], p["mfac"]
f2 = f * m * m if what == "f_up" else f / m / m if what == "f_down" else f
s2 = sigma * m * m if what == "sigma_up" else sigma
ratio = (1 / gam(f2, s2).real) / (1 / g.real)
ratio_pl = [c["key"] for c in p["scal"] if c["correct"] == "true"][0]
chk("scaling", ratio, ratio_pl, rtol=1e-6)
print(f"      offered ratios: {[c['key'] for c in p['scal']]}")
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
sys.exit(1 if fails else 0)
