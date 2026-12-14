#!/usr/bin/env python3
"""Check for content/prairielearn/3-waves/damped-wave-decoding.md (seed 3007).

Loads the PrairieLearn generator exactly as tools/render_question.py does. Then, starting from the numbers
printed in the statement (amplitude, alpha, beta, omega, phase, mu = mu0), recomputes every answer by its own
route: eta from the complex square root sqrt(j w mu / (sigma + j w eps)) after solving for sigma and eps by a
numerical root-find on gamma (not the server's closed forms), H from u x E / eta with numpy vectors, and every
statement of the select-all pool from its own numerical test. Prints PASS/FAIL per quantity.
"""
import cmath
import importlib.util
import math
import random
import sys

import numpy as np

sys.dont_write_bytecode = True
SEED = 3007
QDIR = "/home/claude/akakrabz/pl-ece329/questions/waves/damped-wave-decoding"
RTOL = 0.01
fails = 0


def load(seed):
    spec = importlib.util.spec_from_file_location("server", QDIR + "/server.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(seed)
    np.random.seed(seed % (2**32 - 1))
    data = {"params": {}, "correct_answers": {}, "variant_seed": seed, "options": {}}
    mod.generate(data)
    return data


def report(label, ok, detail=""):
    global fails
    print(("PASS" if ok else "FAIL"), label, detail)
    if not ok:
        fails += 1


def num_check(key, mine, unit=""):
    pl = ca[key]
    ok = abs(mine - pl) <= max(RTOL * abs(pl), 1e-6)
    report(f"{key:8s}", ok, f"mine = {mine:.6g} {unit}   PL = {pl:.6g}")


def mc_check(label, choices, my_correct_ids):
    marked = sorted(c["id"] for c in choices if c["correct"] == "true")
    report(label, marked == sorted(my_correct_ids), f"mine = {sorted(my_correct_ids)}   PL = {marked}")


data = load(SEED)
p, ca = data["params"], data["correct_answers"]

# ---------------------------------------------------------------- the statement's numbers (as printed on the page)
A, alpha, beta, om, phi0, D = 5.0, 3.0, 4.0, 3e8, -60.0, 0.1
MU0 = 4e-7 * math.pi
EPS0 = 1e-9 / (36 * math.pi)
mu = MU0
report("statement", (p["field"], p["form"], p["u"], p["e"], p["sF"], p["A"], p["phi0"], p["d"], p["mur"], p["D_str"])
       == ("E", "time", "x", "y", -1, 5, -60, 1, 1, "0.1") and float(p["alpha_str"]) == alpha and float(p["beta_str"]) == beta
       and p["wm"] * 10 ** p["wn"] == om, "E = -y 5 e^{-3x} cos(3e8 t - 4x - 60deg) V/m, mu = mu0, plane x = 0.1 m")

# ---------------------------------------------------------------- (a) direction: follow a zero crossing of the phase
# phase psi = om t - beta x + phi0 ; constant psi -> dx/dt = om/beta > 0
dxdt = om / beta
travel = np.array([1.0, 0, 0]) if dxdt > 0 else np.array([-1.0, 0, 0])
mc_check("(a) dir ", p["dir_choices"], ["plus" if travel[0] > 0 else "minus"])
# and the amplitude e^{-3x} must decay along +x
report("(a) decay", math.exp(-alpha * 1) < 1 and travel[0] > 0, "e^{-3x} decays toward +x")

# ---------------------------------------------------------------- (b)
lam, delta = 2 * math.pi / beta, 1 / alpha
num_check("alpha", alpha, "Np/m")
num_check("beta", beta, "rad/m")
num_check("lam", lam, "m")
num_check("delta", delta, "m")

# ---------------------------------------------------------------- (e) first, by root-finding: find sigma, eps so that
# sqrt(j w mu (sigma + j w eps)) = alpha + j beta  (Newton on the two real unknowns)
def gamma_of(s, e):
    g = cmath.sqrt(1j * om * mu * (s + 1j * om * e))
    return g if g.real >= 0 else -g


s, e = 0.01, 5 * EPS0
for _ in range(60):
    g = gamma_of(s, e)
    F = np.array([g.real - alpha, g.imag - beta])
    hs, he = 1e-9, 1e-18
    J = np.array([[(gamma_of(s + hs, e).real - g.real) / hs, (gamma_of(s, e + he).real - g.real) / he],
                  [(gamma_of(s + hs, e).imag - g.imag) / hs, (gamma_of(s, e + he).imag - g.imag) / he]])
    ds, de = np.linalg.solve(J, -F)
    s, e = s + ds, e + de
sigma, eps = s, e
eta = cmath.sqrt(1j * om * mu / (sigma + 1j * om * eps))
num_check("eta_mag", abs(eta), "ohm")
num_check("tau_deg", math.degrees(cmath.phase(eta)), "deg")
num_check("sigma", sigma * 1e3, "mS/m")
num_check("epsr", eps / EPS0)
# product check: gamma * eta = j w mu
report("g*eta", abs(gamma_of(sigma, eps) * eta - 1j * om * mu) < 1e-6 * om * mu, "gamma*eta = j w mu")

# ---------------------------------------------------------------- (d) H direction and amplitude at x = 0.1 m
E_hat_ref = np.array([0, -1.0, 0])                   # E along -y at the instant asked
Hdir = np.cross(travel, E_hat_ref)                   # H~ = u x E~ / eta : same direction at the E peak (tau < 90)
mc_check("(d) Hdir", p["odir_choices"], ["ok"] if list(Hdir) == [0, 0, -1] else ["?"])
report("(d) -z", list(Hdir) == [0, 0, -1.0], f"u x (-y) = {Hdir}")
# H(t) at x = 0.1 by sampling the real field over a period
Et = A * math.exp(-alpha * D)                        # E amplitude at the plane
t = np.linspace(0, 2 * math.pi / om, 20001)
Hz_t = -(Et / abs(eta)) * np.cos(om * t - beta * D + math.radians(phi0) - cmath.phase(eta))
num_check("Oamp", np.max(np.abs(Hz_t)) * 1e3, "mA/m")
H0amp = A / abs(eta) * 1e3
print(f"      H amplitude at x = 0: {H0amp:.4f} mA/m, phase {phi0 - math.degrees(cmath.phase(eta)):.2f} deg;"
      f" e^(-0.3) = {math.exp(-alpha * D):.4f}; cos(tau) = {math.cos(cmath.phase(eta)):.4f}")
print(f"      eta = {eta.real:.3f} + j{eta.imag:.3f} ohm; w mu = {om * mu:.4f}; gamma^2 = {(alpha + 1j * beta) ** 2}")
print(f"      w eps = {om * eps:.5f} S/m; eps = {eps:.4e} F/m; loss tangent = {sigma / (om * eps):.4f}")

# ---------------------------------------------------------------- (f) every statement of the pool, by its own test
tau = cmath.phase(eta)
pl = sigma / (om * eps)
verdict = {}
verdict["power"] = abs(math.exp(-2) - 0.135) < 0.001                      # power ~ |E|^2 ~ e^{-2 alpha d}
verdict["power_delta"] = abs(math.exp(-2 * alpha * delta) - 1 / math.e) < 0.01
lag_ns = tau / om * 1e9
verdict["lag"] = (tau > 0 and "after" in next(f["text"] for f in p["facts"] if f["id"] == "lag")) and abs(lag_ns - 2.15) < 0.01
per_lam = math.exp(-alpha * lam) * 100
verdict["per_lambda"] = abs(per_lam - 0.187) < 0.001                      # statement says 0.187 %
verdict["loss_tan"] = abs(pl - 3.43) < 0.005                              # statement says 3.43
s2, e2 = sigma / 2, eps / 2                                               # same alpha, beta, w with 2 mu: sigma, eps halve
verdict["mu_cancel"] = abs(s2 / (om * e2) - pl) < 1e-9 and abs(cmath.sqrt(1j * om * 2 * mu * (s2 + 1j * om * e2)) - (alpha + 1j * beta)) < 1e-6
verdict["vp_slower"] = om / beta < 1 / math.sqrt(mu * eps)
beta2 = gamma_of(sigma, eps).imag
g2w = cmath.sqrt(1j * 2 * om * mu * (sigma + 1j * 2 * om * eps))
verdict["double_f"] = abs(g2w.imag - 2 * beta2) < 1e-9
verdict["alpha_gt_beta"] = False   # alpha/beta = tan(tau), tau = atan(p)/2 < 45 deg for every p > 0: scan to confirm
scan = [cmath.sqrt(1j * (1 + 1j / q)) for q in np.geomspace(1e-6, 1e6, 2001)]   # gamma for sigma/(w eps) = 1/q ... any p
report("(f) a<b scan", all(g.real < g.imag for g in scan), "alpha < beta for loss tangents 1e-6 .. 1e6")
verdict["steady"] = True           # amplitude at fixed x is A e^{-alpha x}, independent of t (by construction of the field)
verdict["eta_real"] = abs(abs(eta) - math.sqrt(mu / eps)) < 1e-9 * abs(eta)
verdict["grows"] = math.exp(-alpha * 1.0) > 1
Evec = np.array([0, -A, 0], dtype=complex) * cmath.exp(1j * math.radians(phi0))
Hvec = np.cross(travel, Evec) / eta
Savg = 0.5 * np.real(np.cross(Evec, np.conj(Hvec)))
verdict["Sdir"] = Savg[0] > 0 and abs(Savg[1]) < 1e-12 and abs(Savg[2]) < 1e-12
print(f"      e^(-alpha lam) = {per_lam:.4f} %; tau/omega = {lag_ns:.4f} ns; vp = {om / beta:.4e} vs 1/sqrt(mu eps) = {1 / math.sqrt(mu * eps):.4e};"
      f" beta(2w) = {g2w.imag:.4f} vs 2 beta = {2 * beta:.4f}; |eta| = {abs(eta):.3f} vs sqrt(mu/eps) = {math.sqrt(mu / eps):.3f}")
mc_check("(f) pool", p["facts"], [k for k, v in verdict.items() if v])

print("ALL PASS" if fails == 0 else f"{fails} FAIL")
sys.exit(1 if fails else 0)
