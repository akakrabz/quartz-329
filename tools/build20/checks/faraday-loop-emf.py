#!/usr/bin/env python3
"""Check for content/prairielearn/2-magnetostatics/faraday-loop-emf.md (seed 3524).

Runs generate() with the seed as tools/render_question.py does, then recomputes by its own route:
  Psi(t1)  by a 2-D numerical integral of B . dS over the a x b rectangle, dS = +z dS;
  emf      two ways: -N dPsi/dt by a central difference, and N * (circulation of the induced E) with
           E = -(1/2) (dB/dt) z_hat x r, integrated numerically counterclockwise (direction C) around the rectangle;
  I        = emf / R;
  (d), (e) the sense from the sign of I, and the induced current's own B_z at the centre from Biot-Savart
           (numerical, the four sides of the rectangle carrying I in the direction C).
"""
import importlib.util, math, random, sys
import numpy as np
from scipy.integrate import dblquad, quad

PL = "/home/claude/akakrabz/pl-ece329/questions/magnetostatics/faraday-loop-emf"
SEED = 3524
MU0 = 4e-7 * math.pi

spec = importlib.util.spec_from_file_location("server", PL + "/server.py")
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
random.seed(SEED); np.random.seed(SEED % (2**32 - 1))
data = {"params": {}, "correct_answers": {}, "variant_seed": SEED, "options": {}}
mod.generate(data)
p, ca = data["params"], data["correct_answers"]
RTOL = 0.01
ATOL = {"Psi": 1e-9, "emf": 1e-9, "I": 1e-9}

N, a, b, R, B0, k, t1 = p["N"], p["a_cm"] * 1e-2, p["b_cm"] * 1e-2, float(p["R"]), float(p["B0"]), float(p["k"]), float(p["t1"])
assert (N, p["a_cm"], p["b_cm"], R, B0, k, t1) == (5, 5, 5, 1, 0.5, 2, 0.1), "page was written for this seed's numbers"

Bz = lambda t: B0 + k * t                                     # T, uniform
Psi = lambda t: dblquad(lambda y, x: Bz(t), 0, a, 0, b)[0]  # per turn, dS = +z dS
h = 1e-3
emf_fd = -N * (Psi(t1 + h) - Psi(t1 - h)) / (2 * h)

# induced E for a uniform dBz/dt (one valid choice; its circulation is gauge-free): E = -(1/2) dB/dt z x r
dBdt = (Bz(t1 + h) - Bz(t1 - h)) / (2 * h)
cx, cy = a / 2, b / 2
def E(x, y):
    rx, ry = x - cx, y - cy
    return np.array([0.5 * dBdt * ry, -0.5 * dBdt * rx])      # -(1/2) dB/dt (z x r) = -(1/2) dB/dt (-ry, rx)
corners = [(0, 0), (a, 0), (a, b), (0, b), (0, 0)]           # counterclockwise seen from +z = direction C
circ = 0.0
for (x0, y0), (x1, y1) in zip(corners[:-1], corners[1:]):
    L = math.hypot(x1 - x0, y1 - y0); tx, ty = (x1 - x0) / L, (y1 - y0) / L
    circ += quad(lambda s: E(x0 + tx * s, y0 + ty * s) @ np.array([tx, ty]), 0, L)[0]
emf_circ = N * circ
I = emf_circ / R

mine = {"Psi": Psi(t1) * 1e3, "emf": emf_fd, "I": I * 1e3}
fails = 0
for key, v in mine.items():
    ref = ca[key]
    ok = abs(v - ref) <= max(RTOL * abs(ref), ATOL[key])
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {key:4s} mine = {v:.6g}   PL = {ref:.6g}")
ok = abs(emf_circ - emf_fd) <= 1e-6 * abs(emf_fd)
fails += not ok
print(f"{'PASS' if ok else 'FAIL'}  emf by circulation of E = {emf_circ:.6g} V equals -N dPsi/dt = {emf_fd:.6g} V")

# (d) sense
mine_sense = "counterclockwise" if I > 0 else "clockwise"
correct = [c["text"] for c in p["sense_choices"] if c["correct"] == "true"]
ok = len(correct) == 1 and correct[0].startswith(mine_sense)
fails += not ok
print(f"{'PASS' if ok else 'FAIL'}  sense mine = {mine_sense}   PL = {correct}")

# (e) induced current's own field at the centre, Biot-Savart around C with current I (signed along C)
def Bz_centre(Icur):
    tot = 0.0
    for (x0, y0), (x1, y1) in zip(corners[:-1], corners[1:]):
        L = math.hypot(x1 - x0, y1 - y0); tx, ty = (x1 - x0) / L, (y1 - y0) / L
        def dBz(s):
            px, py = x0 + tx * s, y0 + ty * s
            Rx, Ry = cx - px, cy - py
            return MU0 * Icur / (4 * math.pi) * (tx * Ry - ty * Rx) / (Rx * Rx + Ry * Ry) ** 1.5
        tot += quad(dBz, 0, L)[0]
    return N * tot
bz_ind = Bz_centre(I)
mine_lenz = r"$+\hat{z}$" if bz_ind > 0 else r"$-\hat{z}$"
correct = [c["text"] for c in p["lenz_choices"] if c["correct"] == "true"]
ok = correct == [mine_lenz]
fails += not ok
print(f"{'PASS' if ok else 'FAIL'}  lenz  mine = {mine_lenz} (B_z,induced at centre = {bz_ind*1e6:.4g} uT)   PL = {correct}")

print(f"INFO  B(t1) = {Bz(t1):g} T, area = {a*b:g} m^2, flux zero at t = {-B0/k:g} s")
print("INFO  option order shown (sense):", [c["text"] for c in p["sense_choices"]])
print("INFO  option order shown (lenz): ", [c["text"] for c in p["lenz_choices"]])
print(f"INFO  trap: without N: emf = {emf_fd/N*1e3:.4g} mV, I = {emf_fd/N/R*1e3:.4g} mA; area in cm^2 = {a*b*1e4:g}")
print(f"INFO  example k<0: B0=0.2, k=-4, t1=0.1 -> B = {0.2 - 4*0.1:g} T, flux zero at t = {0.2/4:g} s")
print(f"\n{len(mine) + 3 - fails} PASS, {fails} FAIL")
sys.exit(1 if fails else 0)
