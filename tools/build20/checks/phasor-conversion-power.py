#!/usr/bin/env python3
"""Check for content/prairielearn/3-waves/phasor-conversion-power.md (seed 5971).

Runs generate() with the seed as tools/render_question.py does. Recomputes independently:
(a) each field sampled in time at a few positions and fitted to Re{A e^{jwt}} by least squares, compared with
    every option's phasor (and the three slips derived on the page);
(b) H~ from u x E~/eta with complex numpy vectors, <S> = 1/2 Re{E x H*};
(c) the travel direction by following a crest numerically; lambda, f;
(d) the plasma beta, v_p, and the sign of beta^2 for the second wave.
"""
import importlib.util
import math
import random
import sys

import numpy as np

NAME, SEED = "phasor-conversion-power", 5971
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


pi = math.pi
# ---------------- (a) numerical phasor extraction; w = beta = 1 (any positive constants)
fields = {
    1: lambda t, z: -2 * np.sin(t - z + pi / 2),
    2: lambda t, z: 2 * np.sin(t - z - pi / 4),
    3: lambda t, z: 2 * np.sin(z - t - pi / 4),
    4: lambda t, z: 2 * np.cos(t + z - 5 * pi / 6),
    5: lambda t, z: 2 * np.cos(t + z - 2 * pi / 3),
}
opts = {  # phasor as a function of z
    "a": lambda z: 2 * np.exp(1j * pi / 4) * np.exp(-1j * z),
    "b": lambda z: 2 * np.exp(-1j * z),
    "c": lambda z: 2 * np.exp(-2j * pi / 3) * np.exp(1j * z),
    "d": lambda z: 2j * np.exp(-1j * z),
    "e": lambda z: 2 * np.exp(-3j * pi / 4) * np.exp(-1j * z),
    "f": lambda z: 2 * np.exp(3j * pi / 4) * np.exp(-1j * z),
    "g": lambda z: -2 * np.exp(-1j * z),
    "h": lambda z: 2 * np.exp(-5j * pi / 6) * np.exp(1j * z),
}
name_of = dict(zip("abcdefgh", ["p1", "p2", "p3", "p4", "p5", "p6", "p7", "p8"]))
check_bool("(a) option list on the page matches PL's fixed order p1..p8",
           [o["name"] for o in p["conv_opts"]] == list(name_of.values()))
ts = np.linspace(0, 2 * pi, 64, endpoint=False)
zs = [0.0, 0.7, 1.9]


def extract(fn, z):
    # a(t) = Re{A e^{jt}} = Ar cos t - Ai sin t  -> least squares for (Ar, Ai)
    M = np.column_stack([np.cos(ts), -np.sin(ts)])
    sol, *_ = np.linalg.lstsq(M, fn(ts, z), rcond=None)
    return sol[0] + 1j * sol[1]


mine_match = {}
for k, fn in fields.items():
    hits = [o for o, ph in opts.items() if all(abs(extract(fn, z) - ph(z)) < 1e-9 for z in zs)]
    mine_match[k] = hits
pl_match = {i + 1: it["key"] for i, it in enumerate(p["conv_items"])}
page = {1: "g", 2: "e", 3: "f", 4: "h", 5: "c"}
for k in fields:
    check_bool(f"(a) field {k}: numerical match {mine_match[k]}, page {page[k]}, PL {pl_match[k]}",
               mine_match[k] == [page[k]] and name_of[page[k]] == pl_match[k])
# the three slips named on the page
slip_b = -2 * 1j * np.exp(1j * pi / 2)          # field 1, sine -> +j
slip_d = -2 * (-1j)                             # field 1, phase dropped
slip_a = -2 * (-1j) * np.exp(-1j * pi / 4)      # field 3, sign flipped, phase left
check_bool("(a) slips: field-1 '+j' -> b, field-1 'phase dropped' -> d, field-3 'phase unflipped' -> a",
           abs(slip_b - opts["b"](0)) < 1e-12 and abs(slip_d - opts["d"](0)) < 1e-12 and abs(slip_a - opts["a"](0)) < 1e-12)

# ---------------- (b)
c, eta0 = 3e8, 120 * pi
er, f = 2.25, 300e6
beta_b = 2 * pi * f * math.sqrt(er) / c
check_bool(f"(b) beta = {beta_b/pi:.4f} pi rad/m matches the given 3 pi", abs(beta_b - 3 * pi) < 1e-9)
eta = eta0 / math.sqrt(er)
E0 = np.array([0, -6, -5j])                      # (x, y, z) components
u = np.array([1.0, 0, 0])
H0 = np.cross(u, E0) / eta
check("(b) Re H0y [mA/m]", H0[1].real * 1e3, ca["H1re"], atol=0.01)
check("(b) Im H0y [mA/m]", H0[1].imag * 1e3, ca["H1im"], atol=0.01)
check("(b) Re H0z [mA/m]", H0[2].real * 1e3, ca["H2re"], atol=0.01)
check("(b) Im H0z [mA/m]", H0[2].imag * 1e3, ca["H2im"], atol=0.01)
S = 0.5 * np.real(np.cross(E0, np.conj(H0)))
check("(b) <S_x> [mW/m^2]", S[0] * 1e3, ca["Sb"])
check_bool("(b) <S> has no y or z part", abs(S[1]) + abs(S[2]) < 1e-15)

# ---------------- (c) follow the crest of Re{10 e^{j(4 pi x - 7.5 pi z)} e^{jwt}} : phase = wt + a x + b z
a_c, b_c = 4 * pi, -7.5 * pi
beta_c = math.hypot(a_c, b_c)
# find the direction d (unit vector in the xz plane) along which the crest moves fastest: phase constant
angles = np.linspace(0, 2 * pi, 360001)
dirs = np.column_stack([np.cos(angles), np.sin(angles)])          # (dx, dz)
rate = dirs @ np.array([a_c, b_c])                                  # d(phase)/ds along each direction
best = dirs[np.argmin(rate)]                                       # crest moves where spatial phase drops fastest
u_page = np.array([-8, 15]) / 17
check_bool(f"(c) crest direction {np.round(best,5)} == page (-8 x + 15 z)/17 (letter A); PL marks "
           + str([x['id'] for x in p['dir_list'] if x['correct'] == 'true']),
           np.allclose(best, u_page, atol=1e-4) and p["dir_list"][0]["id"] == "ok" and p["dir_list"][0]["correct"] == "true")
check("(c) lambda [m]", 2 * pi / beta_c, ca["lam_c"])
check("(c) f [GHz]", c * beta_c / (2 * pi) / 1e9, ca["f_c"])

# ---------------- (d)
fp, f1, f2 = 4.5e6, 9e6, 2.7e6
b2 = lambda f_: ((2 * pi * f_) ** 2 - (2 * pi * fp) ** 2) / c ** 2
beta_p = math.sqrt(b2(f1))
check("(d) beta [rad/m]", beta_p, ca["beta_p"])
check("(d) v_p [1e8 m/s]", 2 * pi * f1 / beta_p / 1e8, ca["vp8"])
pl_pl = [x["id"] for x in p["plasma_list"] if x["correct"] == "true"]
check_bool(f"(d) second wave: beta^2 = {b2(f2):.4g} < 0 -> 'none' (letter C); PL marks {pl_pl}",
           b2(f2) < 0 and pl_pl == ["none"] and p["plasma_list"][2]["id"] == "none")
print(f"      group velocity c*sqrt(1-fp^2/f^2) = {c*math.sqrt(1-(fp/f1)**2)/1e8:.4f} x1e8 m/s")

print("ALL PASS" if fails == 0 else f"{fails} FAIL(S)")
sys.exit(1 if fails else 0)
