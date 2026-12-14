"""Check for content/prairielearn/6-midterm-3/damped-wave-magnetic-medium.md (seed 2038).

Runs the question's generate() exactly as tools/render_question.py does, then recomputes every answer by its own
route: complex gamma and eta = j omega mu / gamma, the H phasor from a numpy cross product, <S> = 1/2 Re(E x H*)
evaluated at the plane, and the loss tangent from sigma = Re(gamma/eta), eps = Im(gamma/eta)/omega.
"""
import cmath
import importlib.util
import math
import random
import sys

import numpy as np

SEED = 2038
Q = "/home/claude/akakrabz/pl-ece329/questions/midterm3/damped-wave-magnetic-medium"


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


def chk(name, mine, pl, rtol=0.01, atol=1e-6):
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
EPS0 = 1e-9 / (36 * math.pi)
IDX = {"x": 0, "y": 1, "z": 2}
print("field:", p["field_tex"], "  mu:", p["mu_tex"])

# read the wave the way a student does: decaying exponent coefficient and phase coefficient
alpha, beta, omega, mu = p["alpha"], p["beta"], p["omega"], p["mur"] * MU0
gamma = complex(alpha, beta)
w, a, s = p["w"], p["a"], p["s"]

# (a) travel direction: the side on which the amplitude decays
dir_mine = ("+" if s > 0 else "-") + w
dir_pl = [c["key"] for c in p["dir_choices"] if c["correct"] == "true"][0]
chk_key("dir", dir_mine, dir_pl)
chk("alpha", alpha, ca["alpha"])
chk("beta", beta, ca["beta"])

# (b)
chk("lam", 2 * math.pi / beta, ca["lam"])
chk("vp", omega / beta / 1e8, ca["vp"])
chk("delta", 1 / alpha, ca["delta"])

# (c) eta from gamma*eta = j omega mu
eta = 1j * omega * mu / gamma
chk("eta_mag", abs(eta), ca["eta_mag"])
chk("tau", math.degrees(cmath.phase(eta)), ca["tau"], atol=0.3)

# (d) H = u x E / eta with numpy vectors
u = np.zeros(3); u[IDX[w]] = s
ea = np.zeros(3); ea[IDX[a]] = 1
E0 = p["E0"] * cmath.exp(1j * math.radians(p["phiE"]))
Hvec = np.cross(u, ea) * E0 / eta              # complex vector at w = 0
k = int(np.argmax(np.abs(Hvec)))
comp = Hvec[k]
# write comp = sign * H0 e^{j phi} with H0 > 0 and phi in (-180, 180]; direction sign absorbs nothing (H0>0 and any phi)
h_axis = "xyz"[k]
h_mine = "+" + h_axis
# the question's convention: hat h is the direction for which E x H points along travel; check with Poynting
Svec0 = 0.5 * np.real(np.cross(ea * E0, np.conj(Hvec)))
assert np.dot(Svec0, u) > 0
# choose hat h so that the unit vector times H0 e^{j phi} equals the H phasor with phi = phiE - tau in range
phi_cand = math.degrees(cmath.phase(comp))
# represent with sign: comp = (+1) |comp| e^{j phase}; equivalently (-1)|comp| e^{j(phase-180)}
# the course form has H lag E by tau: pick the sign whose phase equals phiE - tau (mod 360)
target = p["phiE"] - math.degrees(cmath.phase(eta))
if abs(((phi_cand - target + 180) % 360) - 180) < 1e-6:
    h_mine, phi_mine = "+" + h_axis, phi_cand
else:
    h_mine, phi_mine = "-" + h_axis, math.degrees(cmath.phase(-comp))
chk_key("hdir", h_mine, p["h_key"])
chk("H0", abs(comp) * 1e3, ca["H0"])
chk("phiH", phi_mine, ca["phiH"], atol=0.3)
print(f"      H phasor component along {h_axis}: {comp:.5g} A/m")

# (e) <S> at w = w1: evaluate the fields there
w1 = p["w1"]
decay = cmath.exp(-gamma * s * w1)            # e^{-gamma (s w)}: s*w1 = d > 0 along travel
E_at = ea * E0 * decay
H_at = Hvec * decay
S_at = 0.5 * np.real(np.cross(E_at, np.conj(H_at)))
chk("Sw", S_at[IDX[w]] * 1e3, ca["Sw"])
S_at0 = 0.5 * np.real(np.cross(ea * E0, np.conj(Hvec)))
print(f"      <S> at {w} = 0: {S_at0[IDX[w]]*1e3:.5g} mW/m^2;  at {w} = {w1}: {S_at[IDX[w]]*1e3:.5g} mW/m^2")

# (f) sigma and eps from gamma/eta
ratio = gamma / eta
sigma, eps = ratio.real, ratio.imag / omega
tanl = sigma / (omega * eps)
chk("tanl", tanl, ca["tanl"])
tanl2 = sigma / (omega * p["K"] * eps)
chk("tanl2", tanl2, ca["tanl2"], atol=1e-9)
cls = "good" if tanl2 > 10 else "diel" if tanl2 < 0.1 else "mid"
cls_pl = [c["key"] for c in p["cls_choices"] if c["correct"] == "true"][0]
chk_key("medium", cls, cls_pl)
print(f"      sigma = {sigma:.4g} S/m, eps_r = {eps/EPS0:.4g}, omega mu = {omega*mu:.5g}, |gamma| = {abs(gamma):.4g}, "
      f"angle gamma = {math.degrees(cmath.phase(gamma)):.4g} deg, K = {p['K']}, f = {omega/2/math.pi:.4g} Hz")
print(f"      e^-0.4 = {math.exp(-2*alpha*abs(w1)):.5f}")

print("ALL PASS" if fails == 0 else f"{fails} FAIL")
sys.exit(1 if fails else 0)
