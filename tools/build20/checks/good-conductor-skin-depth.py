#!/usr/bin/env python3
"""Check for content/prairielearn/3-waves/good-conductor-skin-depth.md (seed 8353).

Loads the PrairieLearn generator exactly as tools/render_question.py does. Then:
(a) reads sigma, eps_r and f back out of each printed statement text and classifies it by its own loss tangent;
(b)-(c) recomputes the loss tangent, the good-conductor skin depth and |eta|, and the attenuation, and
compares them with the exact lossy-medium gamma = sqrt(j w mu (sigma + j w eps)) to confirm the approximation;
(d)-(e) decides the multiple-choice items from eta's angle and from lambda = 2 pi / beta.
Prints PASS/FAIL per quantity.
"""
import cmath
import importlib.util
import math
import random
import re
import sys

import numpy as np

sys.dont_write_bytecode = True
SEED = 8353
QDIR = "/home/claude/akakrabz/pl-ece329/questions/waves/good-conductor-skin-depth"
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
    report(f"{key:6s}", ok, f"mine = {mine:.6g} {unit}   PL = {pl:.6g}   (rtol {rtol})")


def mc_check(label, choices, my_correct_ids):
    marked = sorted(c["id"] for c in choices if c["correct"] == "true")
    report(label, marked == sorted(my_correct_ids), f"mine = {sorted(my_correct_ids)}   PL = {marked}")


data = load(SEED)
p, ca = data["params"], data["correct_answers"]
MU0 = 4e-7 * math.pi
EPS0 = 8.854e-12


def tex_number(s):
    s = s.strip()
    m = re.fullmatch(r"([\d.]+)\\times10\^\{(-?\d+)\}", s)
    if m:
        return float(m.group(1)) * 10 ** int(m.group(2))
    m = re.fullmatch(r"10\^\{(-?\d+)\}", s)
    if m:
        return 10.0 ** int(m.group(1))
    return float(s)


UNIT = {"Hz": 1, "kHz": 1e3, "MHz": 1e6, "GHz": 1e9}

# ---------------------------------------------------------------- (a) classification of the whole pool
print("(a) pool of eight media (PrairieLearn shows five of them):")
for it in p["cls_items"]:
    t = it["text"]
    name = t.split(" ($")[0]
    sig = tex_number(re.search(r"\\sigma = (.*?)\\ \\mathrm\{S/m\}", t).group(1))
    er = float(re.search(r"\\epsilon_r = ([\d.]+)", t).group(1))
    fm = re.search(r"f = ([\d.]+)\\ \\mathrm\{(\w+)\}", t)
    f = float(fm.group(1)) * UNIT[fm.group(2)]
    pt = sig / (2 * math.pi * f * er * EPS0)
    mine = "good" if pt > 10 else ("imperfect" if pt < 0.1 else "neither")
    report(f"  {name:16s} f = {f:9.3g} Hz", mine == it["key"], f"sigma/(w eps) = {pt:.3g} -> {mine}   PL = {it['key']}"
           f"   (with eps0 alone: {pt * er:.3g})")

# ---------------------------------------------------------------- (b)
report("statement", (p["mat"], p["f_hz"], p["er"], p["sig_tex"], p["ell_str"], p["ell_u"]) == ("seawater", 15000.0, "81", "4", "10", r"\mathrm{m}"),
       "seawater sigma = 4 S/m, eps_r = 81, f = 15 kHz, l = 10 m")
sig, er, f, ell = 4.0, 81.0, 15e3, 10.0
om = 2 * math.pi * f
lt = sig / (om * er * EPS0)
num_check("lt", lt, 0.01)
delta = 1 / math.sqrt(math.pi * f * MU0 * sig)
num_check("delta", delta, 0.01, "m")
eta_gc = (1 + 1j) / (sig * delta)
num_check("eta", abs(eta_gc) * 1e3, 0.01, "mOhm")
# exact lossy-medium values, to show the approximation is safe here
g_ex = cmath.sqrt(1j * om * MU0 * (sig + 1j * om * er * EPS0))
eta_ex = cmath.sqrt(1j * om * MU0 / (sig + 1j * om * er * EPS0))
print(f"      exact: alpha = {g_ex.real:.6f}, beta = {g_ex.imag:.6f} (1/delta = {1 / delta:.6f}); |eta| = {abs(eta_ex) * 1e3:.4f} mOhm,"
      f" angle = {math.degrees(cmath.phase(eta_ex)):.4f} deg; Re eta = {eta_gc.real * 1e3:.4f} mOhm; w = {om:.4e}; w eps = {om * er * EPS0:.4e};"
      f" pi f mu sigma = {math.pi * f * MU0 * sig:.4f}")

# ---------------------------------------------------------------- (c) attenuation of the power density over l
alpha = 1 / delta
ratio = math.exp(-2 * alpha * ell)                 # S(l)/S(0)
num_check("dB", -10 * math.log10(ratio), 0.01, "dB")
num_check("pct", 100 * ratio, float(p["pct_rtol"]), "%")
print(f"      l/delta = {ell / delta:.4f}; dB/m = {8.686 / delta:.4f}; field ratio e^(-l/delta) = {math.exp(-ell / delta):.5f}")

# ---------------------------------------------------------------- (d) lag of H behind E
ang = math.degrees(cmath.phase(eta_ex))            # H = u x E / eta -> phase of H = phase of E - ang
T = 1 / f
lag_t = ang / 360 * T
report("(d) lag", abs(ang - 45) < 0.1 and abs(lag_t - 8.33e-6) < 0.01e-6, f"angle(eta) = {ang:.3f} deg, T/8 = {lag_t * 1e6:.3f} us")
mc_check("(d) MC  ", p["lag_choices"], ["ok"])

# ---------------------------------------------------------------- (e) wavelength
lam = 2 * math.pi / g_ex.imag
lam_lossless = 1 / (f * math.sqrt(MU0 * er * EPS0))
print(f"      lambda = {lam:.4f} m (2 pi delta = {2 * math.pi * delta:.4f}); e^(-alpha lambda) = {math.exp(-alpha * 2 * math.pi * delta) * 100:.4f} %;"
      f" lossless lambda = {lam_lossless / 1e3:.3f} km; v_p = w delta = {om * delta:.4e} m/s")
ok_text = next(c["text"] for c in p["lam_choices"] if c["id"] == "ok")
report("(e) text", "12.9" in ok_text and abs(lam - 12.9) < 0.05, "the 12.9 m, e^{-2 pi} option")
mc_check("(e) MC  ", p["lam_choices"], ["ok"])

print("ALL PASS" if fails == 0 else f"{fails} FAIL")
sys.exit(1 if fails else 0)
