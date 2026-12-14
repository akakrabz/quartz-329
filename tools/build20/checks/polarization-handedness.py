#!/usr/bin/env python3
"""Check for content/prairielearn/3-waves/polarization-handedness.md (seed 9673).

Loads the PrairieLearn generator exactly as tools/render_question.py does. Each field of the variant is
typed in again by hand (as read off the page) and classified by its own route: the real field E(t) is
sampled over one period on the plane where the exponent is 1, the swept area u . (E x dE/dt) gives the hand,
and the ratio of the smallest to the largest |E| gives the shape (0 linear, 1 circular). Powers come from
1/2 Re{E x H*} with H = u x E / eta, the plasma speeds from a numerical derivative of the dispersion relation.
Prints PASS/FAIL per quantity.
"""
import importlib.util
import math
import random
import sys

import numpy as np

sys.dont_write_bytecode = True
SEED = 9673
QDIR = "/home/claude/akakrabz/pl-ece329/questions/waves/polarization-handedness"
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


def num_check(key, mine, rtol, unit=""):
    pl = ca[key]
    ok = abs(mine - pl) <= max(rtol * abs(pl), 1e-9)
    report(f"{key:6s}", ok, f"mine = {mine:.6g} {unit}   PL = {pl:.6g}")


def mc_check(label, choices, my_correct_ids):
    marked = sorted(c["id"] for c in choices if c["correct"] == "true")
    report(label, marked == sorted(my_correct_ids), f"mine = {sorted(my_correct_ids)}   PL = {marked}")


X, Y, Z = np.eye(3)
TT = np.linspace(0, 2 * math.pi, 4001)       # omega t over one period


def trace(vec):
    """Real E(t) = Re{vec e^{j w t}} on the plane where the exponent is 1; shape (len(TT), 3)."""
    vec = np.asarray(vec, dtype=complex)
    return np.real(np.outer(np.exp(1j * TT), vec))


def classify(vec, u):
    E = trace(vec)
    dE = np.gradient(E, TT, axis=0)
    area = np.mean(np.cross(E, dE) @ np.asarray(u, float))
    mags = np.linalg.norm(E, axis=1)
    ratio = mags.min() / mags.max()
    if abs(area) < 1e-9 * mags.max() ** 2:
        return "lin"
    hand = "r" if area > 0 else "l"
    return hand + ("c" if ratio > 1 - 1e-6 else "e")


data = load(SEED)
p, ca = data["params"], data["correct_answers"]

# ---------------------------------------------------------------- (a) the five fields, as read off the page
j = 1j
fields = [
    ("(-8 z + 2j x) e^{-j beta y}", [2 * j, 0, -8], Y),
    ("-j(-8j x + 8 y) e^{+j beta z}", list(-j * np.array([-8 * j, 8, 0])), -Z),
    ("-5 sin(wt + beta y) z - 4 sin(wt + beta y) x", [4 * j, 0, 5 * j], -Y),   # a sine is -j: -4 sin -> +4j
    ("-4 sin(wt - beta x) z - 3 cos(wt - beta x) y", [0, -3, 4 * j], X),
    ("-2 cos(wt - beta y) x - 2 sin(wt - beta y) z", [-2, 0, 2 * j], Y),
]
for (txt, vec, u), item in zip(fields, p["match_items"]):
    mine = classify(vec, u)
    report(f"(a) {txt:46s}", mine == item["key"], f"mine = {mine}   PL = {item['key']}")

# ---------------------------------------------------------------- (b) circular wave in vacuum
ETA0 = 120 * math.pi
Eb = np.array([-2, 0, -2 * j])           # 2 sin(wt + beta y) z - 2 cos(wt + beta y) x
ub = -Y
report("(b) wave", (p["ub"], p["sb"], p["E0"], p["eps_r"]) == ("y", -1, 2, 1.0), "travels toward -y, E0 = 2 V/m, vacuum")
Hb = np.cross(ub, Eb) / ETA0
S = 0.5 * np.real(np.cross(Eb, np.conj(Hb)))
num_check("S_avg", S[1] * 1e3, 0.01, "mW/m^2")
Ht = trace(Hb)
Et = trace(Eb)
Hmag = np.linalg.norm(Ht, axis=1)
num_check("H_mag", Hmag.mean() * 1e3, 0.01, "mA/m")
Sinst = np.cross(Et, Ht)
report("(b) |H| const", Hmag.std() < 1e-9, f"|H| from {Hmag.min() * 1e3:.4f} to {Hmag.max() * 1e3:.4f} mA/m")
const = np.allclose(Sinst, S, atol=1e-12)
report("(b) S(t) const", const, f"S_y(t) from {Sinst[:, 1].min() * 1e3:.4f} to {Sinst[:, 1].max() * 1e3:.4f} mW/m^2")
mc_check("(b) MC  ", p["s_inst"], ["const"] if const else ["?"])
print(f"      hand of the (b) wave: {classify(Eb, ub)};  one component alone: {0.5 * 4 / ETA0 * 1e3:.4f} mW/m^2")

# ---------------------------------------------------------------- (c) plasma
QE, ME, EPS0, C = 1.602e-19, 9.109e-31, 8.854e-12, 3e8
N, f, L = 3e11, 7.5e6, 250e3
report("(c) data", (p["N"], p["f_MHz"], p["L_km"]) == (N, 7.5, 250), "N = 3e11 m^-3, f = 7.5 MHz, L = 250 km")
wp = math.sqrt(N * QE ** 2 / (ME * EPS0))
num_check("fp", wp / (2 * math.pi) / 1e6, 0.01, "MHz")
w = 2 * math.pi * f


def beta_of(om):                          # plasma dispersion relation: c^2 beta^2 = w^2 - wp^2
    return math.sqrt(om ** 2 - wp ** 2) / C


h = w * 1e-6
vg = 2 * h / (beta_of(w + h) - beta_of(w - h))   # d omega / d beta, numerically
vp = w / beta_of(w)
num_check("vp8", vp / 1e8, 0.02, "x1e8 m/s")
num_check("vg8", vg / 1e8, 0.02, "x1e8 m/s")
num_check("delay", L / vg * 1e3, 0.02, "ms")
print(f"      wp = {wp:.4e} rad/s; fp/f = {wp / w:.4f}; sqrt(1 - fp^2/f^2) = {math.sqrt(1 - (wp / w) ** 2):.4f}; vp vg / c^2 = {vp * vg / C ** 2:.6f};"
      f" crest time {L / vp * 1e3:.4f} ms; vacuum {L / C * 1e3:.4f} ms")
mc_check("(c) MC  ", p["sig"], ["vg"])

# ---------------------------------------------------------------- (d) the pool, each by a numerical test
v = {}
v["reverse"] = classify([1, -j, 0], Z) == classify([1, -j, 0], -Z)        # same phasor, travel flipped
v["rc_form"] = classify([0, 1, -j], X) == "rc"                            # (y - j z) e^{-j beta x}
v["unequal_lin"] = classify(1.0 * np.array([1, -j, 0]) + 0.5 * np.array([1, j, 0]), Z) == "lin"
ang = np.unwrap(np.arctan2(trace([1, -j, 0])[:, 1], trace([1, -j, 0])[:, 0]))
turns = (ang[-1] - ang[0]) / (2 * math.pi)
v["half_period"] = abs(abs(turns) - 2) < 1e-6                              # "one full turn every half period" = 2 turns
Jph = np.array([-j, 0, 1])                                                 # J0[cos wt z + sin wt x]: z comp 1, x comp -j
v["sheet_same"] = classify(-Jph, Y) == classify(-Jph, -Y)                  # E = -(eta/2) J_s(t -+ y/v) on each side
S_circ = 0.5 * np.real(np.cross([1, -j, 0], np.conj(np.cross(Z, [1, -j, 0]))))[2]
S_one = 0.5 * np.real(np.cross([1, 0, 0], np.conj(np.cross(Z, [1, 0, 0]))))[2]
v["twice"] = abs(S_circ / S_one - 2) < 1e-12
v["quarter_any"] = classify([3, -2 * j, 0], Z) in ("rc", "lc")
Hc = np.cross(Z, [1, -j, 0])
v["H_same"] = classify(Hc, Z) == classify([1, -j, 0], Z)
Er = trace([1, -j, 0])                                                     # right-circular toward +z
right_cs, up_cs = Er[:, 0], -Er[:, 1]                                      # viewer looking along +z: x right, y down
area_view = np.mean(right_cs * np.gradient(up_cs, TT) - up_cs * np.gradient(right_cs, TT))
v["clockwise"] = classify([1, -j, 0], Z) == "rc" and area_view < 0
v["same_fn"] = classify([3, 5, 0], Z) == "lin" and classify([2, -7, 0], Z) == "lin"
ok_factor = all(classify(np.exp(j * math.pi / 3) * np.array(vec), u) == classify(vec, u) for _, vec, u in fields)
v["factor"] = ok_factor
v["lin_sum"] = classify(0.5 * np.array([1, -j, 0]) + 0.5 * np.array([1, j, 0]), Z) == "lin"
print(f"      pool tests: turns per period = {turns:.3f}; S_circ/S_one = {S_circ / S_one:.3f}; viewer area = {area_view:+.3f} (negative = clockwise)")
mc_check("(d) pool", p["facts"], [k for k, t in v.items() if t])

print("ALL PASS" if fails == 0 else f"{fails} FAIL")
sys.exit(1 if fails else 0)
