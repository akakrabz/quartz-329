#!/usr/bin/env python3
"""Check for content/prairielearn/3-waves/plane-wave-reading.md (seed 4322).

Runs generate() with the seed as tools/render_question.py does. Recomputes independently: the direction and
speed by tracking the numerically located peak of E(z, t) at two instants, eps_r and eta from v, H from a
numerical Faraday's law (dH_x/dt = (1/mu0) dE_y/dz) integrated in time, and the peak plane at 15 ns.
Then checks every multiple-choice and pool verdict stated on the page.
"""
import importlib.util
import math
import random
import sys

import numpy as np

NAME, SEED = "plane-wave-reading", 4322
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


C, MU0 = 2.998e8, 4e-7 * math.pi
assert p["num_tex"] == r"t + 5\,z + 5" and p["den_str"] == "2" and p["shape"] == "exp" and p["E0"] == 2
assert p["u"] == "z" and p["e"] == "y" and p["sigE"] == 1


def Ey(z, t_ns):
    s = (t_ns + 5 * z + 5) / 2
    return np.where(s >= 0, 2 * np.exp(-np.clip(s, 0, None)), 0.0)


z = np.linspace(-20, 20, 400001)
zpk = lambda t: z[np.argmax(Ey(z, t))]
z0, z1 = zpk(0.0), zpk(10.0)
vel = (z1 - z0) / 10.0                                   # m/ns, signed
my_dir = "minus" if vel < 0 else "plus"
pl_dir = [c["id"] for c in p["dir_choices"] if c["correct"] == "true"]
check_bool(f"(a) direction from the peak's motion (v = {vel:.4f} m/ns): {my_dir}; PL marks {pl_dir}", pl_dir == [my_dir])
check_bool("(a) choice D on the page is 'minus'", p["dir_choices"][3]["id"] == "minus")

v8 = abs(vel) * 1e9 / 1e8
check("(b) v [1e8 m/s]", v8, ca["v8"])
epsr = (C / (abs(vel) * 1e9)) ** 2
check("(b) eps_r", epsr, ca["epsr"])

# (c) Faraday: mu0 dHx/dt = dEy/dz  (curl E = -dB/dt; (curl E)_x = -dEy/dz). Integrate in time at a point.
zp = 1.0
dt = 1e-4                                                 # ns
ts = np.arange(-30.0, -8.0, dt)                           # peak passes z = 1 m at t = -10 ns
dz = 1e-3                                                 # front is smeared over 2*5*dz = 0.01 ns >> dt
dEdz = (Ey(zp + dz, ts) - Ey(zp - dz, ts)) / (2 * dz)     # V/m per m
Hx = np.cumsum(dEdz / MU0 * dt * 1e-9)                    # A/m
k = np.argmin(np.abs(ts - (-9.0)))                        # well behind the front (s = 0.5)
eta_num = float(Ey(zp, ts[k]) / Hx[k])                    # E/H measured from the integrated field
H_at_peak = 2 / eta_num                                   # E0 / eta at the peak (E and H in step)
check("(c) |H| at the peak [mA/m] (numerical Faraday)", abs(H_at_peak) * 1e3, ca["Hpk"], rtol=0.01)
eta = MU0 * abs(vel) * 1e9
check("(c) |H| = E0/eta [mA/m]", 2 / eta * 1e3, ca["Hpk"])
my_h = "ok" if H_at_peak > 0 else "rev"                   # 'ok' is +x on this seed
pl_h = [c["id"] for c in p["hdir_choices"] if c["correct"] == "true"]
check_bool(f"(c) H_x at the peak has sign {np.sign(H_at_peak):+.0f} -> +x ('ok'); PL marks {pl_h}; page letter D",
           pl_h == [my_h] and p["hdir_choices"][3]["id"] == "ok" and p["h_hat"] == r"+\hat{x}")
print(f"      eta = {eta:.2f} ohm")

check("(d) peak plane at t = 15 ns [m]", float(zpk(15.0)), ca["upk"], atol=1e-3)

mine_e = {"amp_speed": False, "order": False, "slowness": False, "longitudinal": False, "eta_up": False,
          "shape": True, "eta0": False, "standing_ratio": False, "superpose": True, "decay": False,
          "B_over_E": True, "perp": True, "quadrature": False, "same_kind": True, "ratio": True, "vacuum_H": True}
ids = [f["id"] for f in p["facts"]]
check_bool("(e) pool order on the page matches the rendered order", ids == list(mine_e.keys()))
for f in p["facts"]:
    check_bool(f"(e) '{f['id']}' is {mine_e[f['id']]}", (f["correct"] == "true") == mine_e[f["id"]])

print("ALL PASS" if fails == 0 else f"{fails} FAIL(S)")
sys.exit(1 if fails else 0)
