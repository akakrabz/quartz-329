#!/usr/bin/env python3
"""Check for content/prairielearn/5-midterm-2/quickfire-mc.md (seed 2846).

The six items of this variant (sheetH, drude, etav, dcond, potentials, loop) are recomputed by my own routes:
  (1) the jump condition solved as a linear system with numpy (n x (H1 - H2) = Js, normal B continuous);
  (2) sigma = N q^2 tau / m with real numbers for conductor A, then the ratio;
  (3) eta = sqrt(mu/eps) and v = 1/sqrt(mu eps) from mu0, eps0 (not from eta0 and c);
  (4) div D by central finite differences at random points and two times;
  (5) E = -grad(Phi) - dA/dt and B = curl A by finite differences, compared with every option;
  (6) flux through the circle from the normal component, I = |dPsi/dt| / R.
For each item I assert that exactly one option matches my result and that it is the option marked correct.
"""
import importlib.util
import math
import os
import random
import re
import sys

import numpy as np

SEED = 2846
PL = "/home/claude/akakrabz/pl-ece329/questions/midterm2/quickfire-mc"
spec = importlib.util.spec_from_file_location("server", os.path.join(PL, "server.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
random.seed(SEED)
np.random.seed(SEED % (2**32 - 1))
data = {"params": {}, "correct_answers": {}, "variant_seed": SEED, "options": {}}
mod.generate(data)
items = data["params"]["items"]
assert [it["gen"] for it in items] == ["sheetH", "drude", "etav", "dcond", "potentials", "loop"], [it["gen"] for it in items]

fails = 0


def flag(name, ok):
    global fails
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'} {name}")


def marked(it):
    r = [c["text"] for c in it["choices"] if c["correct"] == "true"]
    assert len(r) == 1
    return r[0]


def texts(it):
    return [c["text"] for c in it["choices"]]


def vec_from_tex(s):
    """'5\\,\\hat{x} + 4\\,\\hat{y} + 6\\,\\hat{z}' -> np.array"""
    v = np.zeros(3)
    for sign, mag, ax in re.findall(r"([+-]?)\s*([0-9.]+)\\,\\hat\{([xyz])\}", s.replace(" ", "")):
        v["xyz".index(ax)] = float(mag) * (-1 if sign == "-" else 1)
    return v


g3 = lambda x: float(f"{x:.3g}")
MU0, EPS0 = 4e-7 * math.pi, 8.854e-12

# (1) sheetH: plane x = 0, Js = -3 y-hat, below (x < 0) H2 = (5, 4, 3); H1 just above?
it = items[0]
n = np.array([1.0, 0, 0])
Js = np.array([0, -3.0, 0])
H2 = np.array([5.0, 4, 3])
# unknown H1: three equations from n x (H1 - H2) = Js (two independent) plus n.(H1 - H2) = 0 (same mu)
Ncross = np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]])
M = np.vstack([Ncross, n])
rhs = np.concatenate([Js + Ncross @ H2, [n @ H2]])
H1 = np.linalg.lstsq(M, rhs, rcond=None)[0]
print(f"     (1) H just above = {np.round(H1, 6)} A/m")
match = [t for t in texts(it) if np.allclose(vec_from_tex(t), H1)]
flag("(1) exactly one option equals H1 = 5x + 4y + 6z A/m, and it is the marked one", len(match) == 1 and match[0] == marked(it))

# (2) drude: B has 3x N, 2x tau, 2x m
it = items[1]
q, NA, tauA, mA = 1.602e-19, 8.5e28, 2.5e-14, 9.109e-31
sA = NA * q**2 * tauA / mA
sB = 3 * NA * q**2 * (2 * tauA) / (2 * mA)
ratio = sB / sA
print(f"     (2) sigma_A = {sA:.4g} S/m, sigma_B = {sB:.4g} S/m, ratio = {ratio:.6g}")
flag("(2) marked option is the ratio 3", marked(it) == f"${round(ratio):d}$" and abs(ratio - 3) < 1e-12)

# (3) etav: mu_r = 3, eps_r = 12
it = items[2]
mu, eps = 3 * MU0, 12 * EPS0
eta, v = math.sqrt(mu / eps), 1 / math.sqrt(mu * eps)
print(f"     (3) eta = {eta:.5g} ohm, v = {v:.5g} m/s")
want = (g3(eta), g3(v))
got = []
for t in texts(it):
    m = re.match(r"\$\\eta = ([0-9.]+)\\ \\Omega,\\quad v = ([0-9.]+)(?:\\times10\^\{(\d+)\})?", t)
    vv = float(m.group(2)) * (10 ** int(m.group(3)) if m.group(3) else 1)
    got.append(((float(m.group(1)), vv), t))
match = [t for (e, vv), t in got if abs(e - want[0]) <= 0.006 * want[0] and abs(vv - want[1]) <= 0.006 * want[1]]
flag("(3) exactly one option has eta = 188 ohm and v = 5.00e7 m/s, and it is the marked one",
     len(match) == 1 and match[0] == marked(it))

# (4) dcond: which D has a time-independent divergence
it = items[3]
cands = {
    "t\\,z^{2}\\,\\hat{z}": lambda x, y, z, t: np.array([0, 0, t * z**2]),
    "t\\,x\\,\\hat{x} + t\\,y\\,\\hat{y}": lambda x, y, z, t: np.array([t * x, t * y, 0]),
    "3\\,t\\,x\\,\\hat{x}": lambda x, y, z, t: np.array([3 * t * x, 0, 0]),
    "t^{2}\\,z\\,\\hat{y} + y^{2}\\,\\hat{z}": lambda x, y, z, t: np.array([0, t**2 * z, y**2]),
}
assert sorted(cands) == sorted(re.search(r"\\left\((.*)\\right\)", t).group(1) for t in texts(it))


def div(F, x, y, z, t, h=1e-4):
    return ((F(x + h, y, z, t)[0] - F(x - h, y, z, t)[0]) + (F(x, y + h, z, t)[1] - F(x, y - h, z, t)[1])
            + (F(x, y, z + h, t)[2] - F(x, y, z - h, t)[2])) / (2 * h)


rng = np.random.default_rng(1)
ok_keys = []
for key, F in cands.items():
    steady = all(abs(div(F, *r, 0.3) - div(F, *r, 1.7)) < 1e-6 for r in rng.uniform(-2, 2, (20, 3)))
    print(f"     (4) D = D0({key}): div D time-independent? {steady}")
    if steady:
        ok_keys.append(key)
flag("(4) exactly one D has a time-independent divergence, and it is the marked one",
     len(ok_keys) == 1 and ok_keys[0] in marked(it))

# (5) potentials: Phi = -5 z^2, A = 2 t y x-hat
it = items[4]
Phi = lambda x, y, z, t: -5 * z**2
A = lambda x, y, z, t: np.array([2 * t * y, 0, 0])


def fields(x, y, z, t, h=1e-5):
    gradPhi = np.array([Phi(x + h, y, z, t) - Phi(x - h, y, z, t), Phi(x, y + h, z, t) - Phi(x, y - h, z, t),
                        Phi(x, y, z + h, t) - Phi(x, y, z - h, t)]) / (2 * h)
    dAdt = (A(x, y, z, t + h) - A(x, y, z, t - h)) / (2 * h)
    J = np.array([(A(x + h, y, z, t) - A(x - h, y, z, t)), (A(x, y + h, z, t) - A(x, y - h, z, t)),
                  (A(x, y, z + h, t) - A(x, y, z - h, t))]) / (2 * h)     # J[i][j] = d A_j / d x_i
    B = np.array([J[1][2] - J[2][1], J[2][0] - J[0][2], J[0][1] - J[1][0]])
    return -gradPhi - dAdt, B


opts = {   # (E(x,y,z,t), B(x,y,z,t)) for each option, keyed by its text
    "$\\mathbf{E} = 10\\,z\\,\\hat{z}\\ \\mathrm{V/m},\\quad \\mathbf{B} = -2\\,t\\,\\hat{z}\\ \\mathrm{T}$":
        (lambda x, y, z, t: np.array([0, 0, 10 * z]), lambda x, y, z, t: np.array([0, 0, -2 * t])),
    "$\\mathbf{E} = 10\\,z\\,\\hat{z} - 2\\,y\\,\\hat{x}\\ \\mathrm{V/m},\\quad \\mathbf{B} = 2\\,t\\,\\hat{z}\\ \\mathrm{T}$":
        (lambda x, y, z, t: np.array([-2 * y, 0, 10 * z]), lambda x, y, z, t: np.array([0, 0, 2 * t])),
    "$\\mathbf{E} = 10\\,z\\,\\hat{z} + 2\\,y\\,\\hat{x}\\ \\mathrm{V/m},\\quad \\mathbf{B} = -2\\,t\\,\\hat{z}\\ \\mathrm{T}$":
        (lambda x, y, z, t: np.array([2 * y, 0, 10 * z]), lambda x, y, z, t: np.array([0, 0, -2 * t])),
    "$\\mathbf{E} = 10\\,z\\,\\hat{z} - 2\\,y\\,\\hat{x}\\ \\mathrm{V/m},\\quad \\mathbf{B} = -2\\,t\\,\\hat{z}\\ \\mathrm{T}$":
        (lambda x, y, z, t: np.array([-2 * y, 0, 10 * z]), lambda x, y, z, t: np.array([0, 0, -2 * t])),
}
assert sorted(opts) == sorted(texts(it))
good = []
for key, (Ef, Bf) in opts.items():
    if all(np.allclose(fields(*r)[0], Ef(*r), atol=1e-5) and np.allclose(fields(*r)[1], Bf(*r), atol=1e-5)
           for r in rng.uniform(-2, 2, (20, 4))):
        good.append(key)
flag("(5) exactly one option matches E = -grad Phi - dA/dt and B = curl A, and it is the marked one",
     len(good) == 1 and good[0] == marked(it))

# (6) loop: circle r = 5 cm in the xy plane, R = 5 ohm, dB/dt = (0, -1.2, -0.8) T/s
it = items[5]
r, R = 0.05, 5.0
dBdt = np.array([0, -1.2, -0.8])
nrm = np.array([0, 0, 1.0])
# flux rate by integrating over the disc (polar grid), only the normal component counts
rr, pp = np.meshgrid(np.linspace(0, r, 401), np.linspace(0, 2 * math.pi, 401), indexing="ij")
dPsidt = np.trapezoid(np.trapezoid(np.full_like(rr, dBdt @ nrm) * rr, pp[0], axis=1), rr[:, 0])
I = abs(dPsidt) / R * 1e3
print(f"     (6) |dPsi/dt| = {abs(dPsidt)*1e3:.5g} mV, I = {I:.5g} mA")
match = [t for t in texts(it) if abs(float(re.search(r"\$([0-9.]+)", t).group(1)) - g3(I)) < 1e-9]
flag("(6) exactly one option equals I = 1.26 mA, and it is the marked one", len(match) == 1 and match[0] == marked(it))

print("ALL PASS" if not fails else f"{fails} FAIL")
sys.exit(1 if fails else 0)
