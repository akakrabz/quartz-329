"""Check for content/prairielearn/6-midterm-3/transmitted-wave-work-back.md (seed 949).

Runs the question's generate() as tools/render_question.py does, then recomputes by its own route: the travel
direction read from the sign in the printed exponent, the two boundary conditions (tangential E and H) solved as a
2x2 linear system for E_i0 and E_r0, the reflected H from a numpy cross product, and the transmitted power fraction
as the ratio of the transmitted to the incident Poynting vectors.
"""
import importlib.util
import math
import random
import re
import sys

import numpy as np

SEED = 949
Q = "/home/claude/akakrabz/pl-ece329/questions/midterm3/transmitted-wave-work-back"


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


def chk(name, mine, pl, rtol=0.01, atol=1e-4):
    global fails
    ok = abs(mine - pl) <= max(rtol * abs(pl), atol)
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {name:10s} mine = {mine:.6g}   PL = {pl:.6g}")


d = load(SEED)
p, ca = d["params"], d["correct_answers"]
C0, ETA0, MU0 = 3e8, 120 * math.pi, 4e-7 * math.pi
IDX = {"x": 0, "y": 1, "z": 2}
print("field:", p["field_tex"], " omega =", p["omega"], " region 1:", p["side1"], " region 2:", p["side2"])

# read the transmitted phasor: e^{(sign) j beta_t w}
m = re.search(r"e\^\{([+-])j([0-9.]+)([xyz])\}", p["field_tex"])
sgn, bt, w = m.group(1), float(m.group(2)), m.group(3)
Et = float(re.search(r"\\,([0-9.]+)\\,e", p["field_tex"]).group(1))
s = -1 if sgn == "+" else 1                # e^{+j beta w} travels toward -w
omega = p["omega"]

b1 = omega / C0
chk("beta1", b1, ca["beta1"], atol=1e-6)
epsr = (bt / b1) ** 2
chk("epsr", epsr, ca["epsr"], atol=1e-6)
eta_t = ETA0 / math.sqrt(epsr)
chk("eta_t", eta_t, ca["eta_t"], atol=1e-6)
print(f"      cross-check eta_t = omega mu0 / beta_t = {omega*MU0/bt:.6g}")

# boundary conditions at w = 0: Ei + Er = Et ; (Ei - Er)/eta0 = Et/eta_t
A = np.array([[1.0, 1.0], [1 / ETA0, -1 / ETA0]])
Ei, Er = np.linalg.solve(A, [Et, Et / eta_t])
chk("Gam", Er / Ei, ca["Gam"])
chk("tau", Et / Ei, ca["tau"])
chk("Ei", Ei, ca["Ei"])
chk("Er", Er, ca["Er"])

# (d) reflected phasor: travels opposite to the incident wave, in region 1 (beta1)
k_mine = -s * b1                          # (travel sign) * beta of the reflected wave
pick = [c for c in p["refl"] if abs(c["amp"] - Er) < 1e-9 and abs(c["k"] - k_mine) < 1e-9]
corr = [c for c in p["refl"] if c["correct"] == "true"]
ok = len(pick) == 1 and pick[0] is corr[0]
fails += not ok
print(f"{'PASS' if ok else 'FAIL'}  reflected  mine = {pick[0]['text'] if pick else None}   PL = {corr[0]['text']}")

# (e) reflected H at the interface
ur = np.zeros(3); ur[IDX[w]] = -s
ea = np.zeros(3); ea[IDX[p["a"]]] = 1
Hr = np.cross(ur, ea * Er) / ETA0
chk("Hr", Hr[IDX[p["hax"]]] * 1e3, ca["Hr"])

# (f) power: transmitted over incident Poynting magnitudes; and the signed transmitted S
ui = np.zeros(3); ui[IDX[w]] = s
Si = 0.5 * np.cross(ea * Ei, np.cross(ui, ea * Ei) / ETA0)
St = 0.5 * np.cross(ea * Et, np.cross(ui, ea * Et) / eta_t)
Sr = 0.5 * np.cross(ea * Er, np.cross(ur, ea * Er) / ETA0)
chk("pct", 100 * np.linalg.norm(St) / np.linalg.norm(Si), ca["pct"], atol=0.05)
chk("St", St[IDX[w]], ca["St"], atol=1e-6)
print(f"      |S_i| = {np.linalg.norm(Si):.5g}, |S_r| = {np.linalg.norm(Sr):.5g}, |S_t| = {np.linalg.norm(St):.5g} W/m^2; "
      f"balance {np.linalg.norm(Si) - np.linalg.norm(Sr) - np.linalg.norm(St):.2e}; tau^2 = {(Et/Ei)**2:.4f}")
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
sys.exit(1 if fails else 0)
