#!/usr/bin/env python3
"""Check for content/prairielearn/1-electrostatics/div-curl-classification.md (seed 1334).

Own route: the field is typed in from the rendered statement and evaluated numerically.
div and curl by central differences, the circulation by a trapezoid rule around the stated circle,
the (d) verdicts from numerical experiments (line integrals along two paths, flux out of a box, the
potential from a staircase integral), (e) from -div J.
"""
import importlib.util
import math
import random
import sys

import numpy as np

NAME, SEED = "div-curl-classification", 1334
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


# The field as printed in the statement (seed 1334), F in V/m with x, y, z in m
def F(r):
    x, y, z = r
    return np.array([-2 * x - 3 * y + 3 * z, -4 * x + 5 * y + 2 * z, -2 * x + y + 4 * z], float)


check_bool("statement field matches server's F_tex",
           P["F_tex"] == r"\left(-2x - 3y + 3z\right)\hat{x} + \left(-4x + 5y + 2z\right)\hat{y} + \left(-2x + y + 4z\right)\hat{z}")


def jac(r, h=1e-4):
    J = np.zeros((3, 3))
    for j in range(3):
        e = np.zeros(3)
        e[j] = h
        J[:, j] = (F(r + e) - F(r - e)) / (2 * h)
    return J


rng = np.random.default_rng(1)
divs, curls = [], []
for _ in range(5):
    J = jac(rng.uniform(-3, 3, 3))
    divs.append(np.trace(J))
    curls.append([J[2, 1] - J[1, 2], J[0, 2] - J[2, 0], J[1, 0] - J[0, 1]])
div = float(np.mean(divs))
curl = np.mean(curls, axis=0)
check_bool("div and curl are the same at 5 random points", np.ptp(divs) < 1e-6 and np.ptp(curls, axis=0).max() < 1e-6)

# (a), (b)
check("(a) div F [V/m^2]", div, CA["div"])
check("(b) (curl F)_x [V/m^2]", curl[0], CA["curlx"])
check("(b) (curl F)_y [V/m^2]", curl[1], CA["curly"])
check("(b) (curl F)_z [V/m^2]", curl[2], CA["curlz"])

# (c) circle R = 3 m in the plane y = 0, counterclockwise seen from +y.
#     Seen from +y with the right-hand rule, positive sense goes z -> x (z cross x = +y).
R, k = 3, 1
check_bool("(c) server's loop is R = 3 in the plane y = 0", P["R"] == R and P["k_ax"] == "y")
N = 4000
t = np.linspace(0, 2 * math.pi, N, endpoint=False)
circ = 0.0
for ti in t:
    r = np.array([R * math.sin(ti), 0.0, R * math.cos(ti)])        # (x, y, z): z = R cos t, x = R sin t
    dr = np.array([R * math.cos(ti), 0.0, -R * math.sin(ti)])
    circ += F(r) @ dr * (2 * math.pi / N)
# confirm orientation: at t = 0 the point is on +z and moves toward +x, i.e. z -> x
correct_c = [c for c in P["circ_choices"] if c["correct"] == "true"]
check_bool("(c) exactly one correct choice", len(correct_c) == 1)
check("(c) circulation [V] vs correct choice", circ, correct_c[0]["value"] * math.pi)
check("(c) circulation / pi", circ / math.pi, 45.0)
print("      (c) choices in order:", [c["value"] for c in P["circ_choices"]], "(multiples of pi V)")


# (d) verdicts from experiments
def line_int(pts, n=200):
    tot = 0.0
    for a, b in zip(pts[:-1], pts[1:]):
        a, b = np.array(a, float), np.array(b, float)
        s = (np.arange(n) + 0.5) / n
        tot += sum(F(a + si * (b - a)) @ (b - a) for si in s) / n
    return tot


I_straight = line_int([(0, 0, 0), (1, 1, 1)])
I_stair = line_int([(0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1)])
I_stair2 = line_int([(0, 0, 0), (0, 0, 1), (0, 1, 1), (1, 1, 1)])
path_dep = abs(I_stair - I_stair2) > 1e-6
print(f"      line integrals 0 -> (1,1,1): straight {I_straight:.4f}, xyz staircase {I_stair:.4f}, zyx staircase {I_stair2:.4f} V")


def box_flux(c, h=1.0, n=40):
    tot = 0.0
    g = (np.arange(n) + 0.5) / n * h - h / 2
    for ax in range(3):
        o = [a for a in range(3) if a != ax]
        for sgn in (1, -1):
            for u in g:
                for v in g:
                    r = np.array(c, float)
                    r[ax] += sgn * h / 2
                    r[o[0]] += u
                    r[o[1]] += v
                    tot += sgn * F(r)[ax] * (h / n) ** 2
    return tot


flux = box_flux((0.3, -0.7, 1.1), 1.0)
print(f"      outward flux through a unit cube = {flux:.4f} V m (div x volume = {div:.4f})")
check("(d) flux through unit cube equals div x volume", flux, div)
curl0 = np.allclose(curl, 0)
div0 = abs(div) < 1e-9
mine = {
    "static_E": curl0, "potential": curl0, "circ_zero": curl0, "path_indep": not path_dep,
    "changing_B": not curl0,
    "could_be_B": div0, "flux_zero": abs(flux) < 1e-6, "rho_uniform": not div0, "charge_free": div0,
    "uniform_field": bool(np.allclose(F(np.array([1.0, 0, 0])), F(np.zeros(3)))),
    "derivs_const": True, "curlfree_divfree": False, "divfree_curlfree": False, "add_const": False,
}
for f in P["facts"]:
    check_bool(f"(d) '{f['id']}' marked {f['verdict']}; mine {mine[f['id']]}", (f["correct"] == "true") == mine[f["id"]])
print("      (d) statements in order:", [f["id"] for f in P["facts"]])

# (e) d(rho)/dt = -div J
check("(e) d rho/dt [C/(m^3 s)]", -div, CA["drho"])

print("FAILS:", fails)
sys.exit(1 if fails else 0)
