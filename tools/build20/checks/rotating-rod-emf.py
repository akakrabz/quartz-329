"""Check for content/prairielearn/2-magnetostatics/rotating-rod-emf.md (seed 4811).

Own route: the rod is placed at several angles in its plane, cut into elements, and
    emf (pivot -> tip) = sum (v x B) . dl,   v = omega x r      (vectors with np.cross)
is summed numerically; its sign gives the higher-potential end (open circuit: V_tip - V_pivot = emf pivot->tip).
I = |emf|/R. The mechanical power is computed from the braking torque, sum r x (I dl x B), times omega,
and compared with I^2 R. Flux-rule cross-check: B times the area swept per second.
MC / checkbox keys as stated on the page.
"""
import importlib.util
import math
import random
import sys

import numpy as np

SEED = 4811
QDIR = "/home/claude/akakrabz/pl-ece329/questions/magnetostatics/rotating-rod-emf"
fails = 0


def report(name, ok, detail):
    global fails
    print(("PASS" if ok else "FAIL"), name, detail)
    if not ok:
        fails += 1


spec = importlib.util.spec_from_file_location("server", QDIR + "/server.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
random.seed(SEED)
np.random.seed(SEED % (2**32 - 1))
data = {"params": {}, "correct_answers": {}, "variant_seed": SEED, "options": {}}
mod.generate(data)
p, ca = data["params"], data["correct_answers"]

E = {"x": np.array([1.0, 0, 0]), "y": np.array([0, 1.0, 0]), "z": np.array([0, 0, 1.0])}
ax = p["axis"]
e = E[ax]
u1, u2 = {"x": ("y", "z"), "y": ("z", "x"), "z": ("x", "y")}[ax]   # u1 x u2 = e
L, B0, omega, R = p["L_cm"] * 1e-2, p["B_mT"] * 1e-3, float(p["omega"]), float(p["R"])
w = p["sw"] * omega * e
B = p["sb"] * B0 * e
print(f"variant: axis={ax} plane={p['plane']} L={L} m  omega={w}  B={B} T  R={R} ohm")

NE = 20000


def emf_at(angle, Bvec=B, wvec=w):
    d = math.cos(angle) * E[u1] + math.sin(angle) * E[u2]          # unit vector along the rod
    s = (np.arange(NE) + 0.5) * L / NE
    r = s[:, None] * d[None, :]
    v = np.cross(wvec[None, :], r)
    dl = d * L / NE
    return float(np.sum(np.cross(v, Bvec[None, :]) @ dl))


emfs = [emf_at(a) for a in np.linspace(0, 2 * math.pi, 7)[:-1]]
emf = emfs[0]
report("(a) |emf| [mV]", abs(abs(emf) * 1e3 - ca["emf"]) <= 0.01 * ca["emf"],
       f"sum (v x B).dl pivot->tip: {emf * 1e3:.6g} mV   PL key: {ca['emf']:.6g}")
report("(a) emf independent of angle", max(emfs) - min(emfs) < 1e-9, f"six angles: {[round(x * 1e3, 6) for x in emfs]}")
swept = B0 * 0.5 * L ** 2 * omega
report("(a) flux rule: B x swept area per second", abs(swept * 1e3 - ca["emf"]) <= 0.01 * ca["emf"], f"{swept * 1e3:.6g} mV")

# (b) polarity: V_tip - V_pivot = emf(pivot -> tip)
hi = "tip" if emf > 0 else "pivot"
key_b = [c["key"] for c in p["choices"] if c["correct"] == "true"]
report("(b) higher-potential end = pivot", hi == "pivot" and key_b == ["pivot"], f"V_tip - V_pivot = {emf * 1e3:.4g} mV; key {key_b}")

# (c) current and power
I = abs(emf) / R
report("(c) I [mA]", abs(I * 1e3 - ca["I"]) <= 0.01 * ca["I"], f"{I * 1e3:.6g}   PL key: {ca['I']:.6g}")
# current inside the rod flows toward the + end (pivot): direction -d along the rod
d = E[u1]
s = (np.arange(NE) + 0.5) * L / NE
r = s[:, None] * d[None, :]
Idl = (np.sign(emf) * I) * d * L / NE        # emf>0 -> current pivot->tip inside the rod; here emf<0 -> tip->pivot
F = np.cross(Idl[None, :], B[None, :])
torque = np.sum(np.cross(r, F), axis=0)
P_mech = -float(torque @ w)                  # agent supplies the negative of the magnetic torque's power
report("(c) P [mW] from braking torque", abs(P_mech * 1e3 - ca["P"]) <= 0.01 * ca["P"],
       f"torque = {torque} N m (along omega? {np.sign(torque @ w):+.0f}), P = {P_mech * 1e3:.6g} mW, "
       f"I^2 R = {I ** 2 * R * 1e3:.6g} mW   PL key: {ca['P']:.6g}")

# (d) select-all
mine = {"swept": True, "more_R": False, "angle": False, "rod_dir": False, "axial_only": True}
got = {f["key"]: f["correct"] == "true" for f in p["facts"]}
report("(d) select-all verdicts", got == mine, f"PL: {got}")
Bplane = B + 0.3 * E[u1] + 0.2 * E[u2]
report("(d) in-plane field component adds nothing", abs(emf_at(0.7, Bplane) - emf_at(0.7)) < 1e-12,
       f"{emf_at(0.7, Bplane) * 1e3:.6g} vs {emf_at(0.7) * 1e3:.6g} mV")
report("(d) larger R needs less power", (emf ** 2 / (2 * R)) < emf ** 2 / R, f"P(2R) = {emf ** 2 / (2 * R) * 1e3:.4g} mW")
print(f"\nnumbers for the page: w.B = {float(w @ B):.4g} T/s, |torque| = {np.linalg.norm(torque) * 1e3:.4g} mN m, "
      f"tip speed = {omega * L:g} m/s, P exact = {I ** 2 * R * 1e3:.6g} mW")
sys.exit(1 if fails else 0)
