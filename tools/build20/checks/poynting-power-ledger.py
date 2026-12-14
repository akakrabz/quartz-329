#!/usr/bin/env python3
"""Check for content/prairielearn/3-waves/poynting-power-ledger.md (seed 4289).

Runs generate() with the seed as tools/render_question.py does. Recomputes independently: E and H vectors at
points on the wire's surface (Biot-Savart direction from I dl x r), S = E x H, its flux summed numerically over
the side surface, I^2 R; the plane wave's E from Faraday's law applied numerically to the given H, the period
average of S by sampling, and the window power. Checks the pool verdicts and the direction choice.
"""
import importlib.util
import math
import random
import sys

import numpy as np

NAME, SEED = "poynting-power-ledger", 4289
QDIR = "/home/claude/akakrabz/pl-ece329/questions/waves/" + NAME


def run_generate():
    spec = importlib.util.spec_from_file_location("server", QDIR + "/server.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(SEED)
    np.random.seed(SEED % (2**32 - 1))
    data = {"params": {}, "correct_answers": {}, "variant_seed": SEED, "options": {}}
    mod.generate(data)
    return data


data = run_generate()
p, ca = data["params"], data["correct_answers"]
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


assert p["w"] == "z" and p["sI"] == -1 and p["sigma"] == 1.03e7 and p["a_mm"] == 1.5 and p["I"] == 15 and p["ell"] == 2
assert p["p_ax"] == "y" and p["sp"] == -1
sigma, a, I, ell = 1.03e7, 1.5e-3, 15.0, 2.0
idir = np.array([0, 0, -1.0])                       # current direction
E_in = I / (math.pi * a * a) / sigma * idir          # Ohm's law, uniform


def H_at(r):
    """H of a long straight current along idir through the origin: magnitude I/(2 pi rho), direction idir x rho_hat."""
    rho = r - (r @ idir) * idir
    rr = np.linalg.norm(rho)
    return I / (2 * math.pi * rr) * np.cross(idir, rho / rr)


# (b) sum S . dA over the side surface numerically (outward normal), take the inflow
N = 3600
phis = np.linspace(0, 2 * math.pi, N, endpoint=False)
dA = a * (2 * math.pi / N) * ell
inflow = 0.0
for ph in phis:
    r = np.array([a * math.cos(ph), a * math.sin(ph), 0.0])
    S = np.cross(E_in, H_at(r))
    inflow -= S @ (r / a) * dA
Smag = np.linalg.norm(np.cross(E_in, H_at(np.array([a, 0, 0]))))
check("(b) |S| at rho = a- [kW/m^2]", Smag / 1e3, ca["S_surf"])
check("(b) P_side [W] (numerical surface sum)", inflow, ca["P_in"])
R = ell / (sigma * math.pi * a * a)
check("(b) P_side vs I^2 R [W]", I * I * R, ca["P_in"])
print(f"      E = {np.linalg.norm(E_in):.4f} V/m, H = {I/(2*math.pi*a):.1f} A/m, R = {R:.5f} ohm")

# (c) direction at P = (0, -a, 0)
P = np.array([0, -a, 0.0])
Sp = np.cross(E_in, H_at(P))
unit = {(0, 1): "+y", (0, -1): "-y", (1, 0): "+x"}
my = "in" if np.allclose(Sp / np.linalg.norm(Sp), [0, 1, 0]) else "?"
pl = [c["id"] for c in p["sdir_list"] if c["correct"] == "true"]
check_bool(f"(c) S at P along {np.round(Sp/np.linalg.norm(Sp),6)} -> 'in' (+y, letter A); PL marks {pl}",
           pl == [my] and p["sdir_list"][0]["id"] == "in" and p["sdir_list"][0]["text"] == r"$+\hat{y}$")
print(f"      H at P along {np.round(H_at(P)/np.linalg.norm(H_at(P)),6)}")

# (d) H = -0.120 cos(w t - b y) z  [A/m];  Faraday/Ampere: curl H = eps dE/dt -> dEx/dt = (1/eps) dHz/dy
eps0, er = 8.854187817e-12, 6.25
w, b = 6 * math.pi * 1e8, 5 * math.pi
Hz = lambda y, t: -0.120 * np.cos(w * t - b * y)
T = 2 * math.pi / w
ts = np.linspace(0, T, 20001)
y0, dy = 0.37, 1e-7
dHzdy = (Hz(y0 + dy, ts) - Hz(y0 - dy, ts)) / (2 * dy)
dEx = dHzdy / (eps0 * er)                             # (curl H)_x = dHz/dy
dt = ts[1] - ts[0]
Ex = np.cumsum(dEx) * dt
Ex -= Ex.mean()                                       # remove the integration constant (no DC field)
Sy = -Ex * Hz(y0, ts)                                 # (E x H)_y with E = Ex x, H = Hz z: x cross z = -y
Savg = Sy[:-1].mean()
eta0 = 120 * math.pi
check("(d) <S_y> [W/m^2] (numerical E from Ampere-Maxwell, eps0 exact)", Savg, ca["S_avg"])
check("(d) <S_y> = eta H0^2/2 with eta0 = 120 pi [W/m^2]", 0.5 * eta0 / 2.5 * 0.12 ** 2, ca["S_avg"])
A = 50e-4
assert p["theta"] == 0 and p["A_cm2"] == 50
check("(d) <P> through the window [mW]", Savg * A * math.cos(0) * 1e3, ca["P_win"])
print(f"      E amplitude {np.abs(Ex).max():.3f} V/m, peak S {Sy.max():.3f} W/m^2")

mine_a = {"inner": None, "source": True, "S_alongE": False, "S_over_w": False, "standing": True, "instant": True,
          "S_reverses": False, "magnetic_work": False, "dwdt_zero": False, "lti": True, "closed_avg": True,
          "units": True, "ends": False, "div_out": True}
# inner statement: power across radius a/3 as a fraction of I^2 R, computed by Ampere + Ohm
rho = a / 3
frac = (np.linalg.norm(E_in) * I * rho / (2 * math.pi * a * a) * 2 * math.pi * rho * ell) / (I * I * R)
mine_a["inner"] = abs(frac - 1 / 9) < 1e-9
print(f"      inflow across a/3 = {frac:.6f} of I^2 R; page shows 1/9; k_in = {p['k_in']}")
ids = [x["id"] for x in p["facts_list"]]
check_bool("(a) pool order on the page matches the rendered order", ids == list(mine_a.keys()))
for x in p["facts_list"]:
    check_bool(f"(a) '{x['id']}' is {mine_a[x['id']]}", (x["correct"] == "true") == mine_a[x["id"]])

print("ALL PASS" if fails == 0 else f"{fails} FAIL(S)")
sys.exit(1 if fails else 0)
