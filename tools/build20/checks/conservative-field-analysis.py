#!/usr/bin/env python3
"""Check for content/prairielearn/1-electrostatics/conservative-field-analysis.md (seed 1185).

Own route: the field is typed in from the rendered statement (E/E0 = -2xy x - x^2 y - 6z^2 z).
  (a) curl by central differences;
  (b) V(P) = -integral of E.dl along the staircase (0,0,0)->(x,0,0)->(x,y,0)->(x,y,z), by Gauss-Legendre,
      compared with PrairieLearn's symbolic answer evaluated at random points (and with the page's V);
  (c) rho = eps0 div E by central differences, compared with PL's symbolic answer at random points;
  (d) the line integral along a straight path and along a curved path.
"""
import importlib.util
import random
import sys

import numpy as np
from numpy.polynomial.legendre import leggauss

NAME, SEED = "conservative-field-analysis", 1185
SERVER = f"/home/claude/akakrabz/pl-ece329/questions/electrostatics/{NAME}/server.py"


def run_server(seed):
    spec = importlib.util.spec_from_file_location("server", SERVER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(seed)
    np.random.seed(seed % (2**32 - 1))
    data = {"params": {}, "correct_answers": {}, "variant_seed": seed, "options": {}}
    mod.generate(data)
    return data


data = run_server(SEED)
P, CA = data["params"], data["correct_answers"]
fails = 0


def check(label, mine, pl, rtol=0.01, atol=1e-6):
    global fails
    ok = abs(mine - pl) <= max(atol, rtol * abs(pl))
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {label}: mine = {mine:.6g}, PL = {pl:.6g}")


def check_bool(label, ok):
    global fails
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {label}")


check_bool("statement field matches server's field_tex",
           P["field_tex"] == r"-2xy\,\hat{x} - x^{2}\,\hat{y} - 6z^{2}\,\hat{z}")
check_bool("statement end point B = (2, 1, 1)", P["B_tex"] == r"(2,\,1,\,1)")


def E(r, E0=1.0):
    x, y, z = r
    return E0 * np.array([-2 * x * y, -x**2, -6 * z**2])


def jac(r, h=1e-4):
    J = np.zeros((3, 3))
    for j in range(3):
        e = np.zeros(3)
        e[j] = h
        J[:, j] = (E(r + e) - E(r - e)) / (2 * h)
    return J


rng = np.random.default_rng(7)
pts = rng.uniform(-2, 2, (6, 3))

# (a) curl z at random points
cz = [jac(p)[1, 0] - jac(p)[0, 1] for p in pts]
check("(a) max |(curl E)_z| over 6 random points", max(abs(c) for c in cz), 0.0)
cfull = [np.array([jac(p)[2, 1] - jac(p)[1, 2], jac(p)[0, 2] - jac(p)[2, 0]]) for p in pts]
check("(a) max |(curl E)_x|, |(curl E)_y|", max(np.abs(c).max() for c in cfull), 0.0)
right = [c["text"] for c in P["curl_choices"] if c["correct"] == "true"]
check_bool("(a) the choice PL marks correct is '0 (the field is curl-free)'", right == ["$0$ (the field is curl-free)"])
print("      (a) choices in order:", [c["text"] for c in P["curl_choices"]])

GX, GW = leggauss(20)


def line_int(path, n_seg=1, E0=1.0):
    """path(t), t in [0, 1]; integral of E.dl by Gauss-Legendre with a numerical derivative."""
    tot = 0.0
    for a in range(n_seg):
        t0, t1 = a / n_seg, (a + 1) / n_seg
        for x, w in zip(GX, GW):
            t = t0 + (x + 1) / 2 * (t1 - t0)
            h = 1e-6
            dr = (path(t + h) - path(t - h)) / (2 * h)
            tot += E(path(t), E0) @ dr * w * (t1 - t0) / 2
    return tot


def stair(p):
    x, y, z = p
    legs = [np.array([0, 0, 0.0]), np.array([x, 0, 0.0]), np.array([x, y, 0.0]), np.array([x, y, z])]
    return sum(line_int(lambda t, a=a, b=b: a + t * (b - a)) for a, b in zip(legs[:-1], legs[1:]))


def V_page(p, E0=1.0):          # the potential written on the page
    x, y, z = p
    return E0 * (x**2 * y + 2 * z**3)


for E0 in (1.0, 2.5):
    for i, p in enumerate(pts[:4]):
        V_mine = -stair(p) * E0
        V_pl = eval(CA["V"], {"x": p[0], "y": p[1], "z": p[2], "E0": E0})
        check(f"(b) V at random point {i} (E0 = {E0})", V_mine, V_pl, atol=1e-9)
        check(f"(b) page's V = E0(x^2 y + 2z^3) at point {i} (E0 = {E0})", V_page(p, E0), V_mine, atol=1e-9)

# (c) rho = eps0 div E
for i, p in enumerate(pts[:4]):
    eps, E0 = 1.7, 2.0
    rho_mine = eps * E0 * np.trace(jac(p))
    rho_pl = eval(CA["rho"], {"x": p[0], "y": p[1], "z": p[2], "E0": E0, "epsilon": eps})
    rho_page = eps * E0 * (-2 * p[1] - 12 * p[2])
    check(f"(c) rho at random point {i}", rho_mine, rho_pl, atol=1e-9)
    check(f"(c) page's rho = -eps0 E0 (2y + 12z) at point {i}", rho_page, rho_mine, atol=1e-9)

# (d) line integral A = (0,0,0) -> B = (2,1,1)
B = np.array([2.0, 1.0, 1.0])
I_straight = line_int(lambda t: t * B)
I_curved = line_int(lambda t: np.array([2 * t**2, np.sin(np.pi * t / 2), t**3]), n_seg=8)
check("(d) line integral, straight path [x E0]", I_straight, CA["lineint"])
check("(d) line integral, curved path [x E0]", I_curved, CA["lineint"])
check("(d) V(A) - V(B) from the page's V", V_page(np.zeros(3)) - V_page(B), CA["lineint"])

print("FAILS:", fails)
sys.exit(1 if fails else 0)
