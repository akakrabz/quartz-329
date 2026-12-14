#!/usr/bin/env python3
"""Build-20 check for content/prairielearn/7-final/driven-line-power.md (seed 1082).

Loads questions/final/driven-line-power/server.py, runs generate() with the seed exactly as tools/render_question.py
does, and recomputes every answer by a route of its own:
  Z_in from the line-impedance formula Z0 (ZL + j Z0 tan bl)/(Z0 + j ZL tan bl)  (the server turns Gamma instead)
  the series circuit at the source, the power as 1/2 Re{V I*} at the input and again at the load,
  |V+| from the input end, |V+| = |V_in| / |1 + Gamma(l)|  (the server uses the power formula),
  V_L and I_L from V+ (1 + Gamma_L) and V+ (1 - Gamma_L)/Z0  (the server uses |V_L|/|Z_L|),
  the available power by a numerical search over resistive loads.
The checkbox statements are decided on recomputed circuits. Every number printed on the page is listed in PAGE and
must lie within the box tolerance of the PrairieLearn answer. Prints PASS/FAIL per quantity; exits 1 on any FAIL.
"""
import cmath
import importlib.util
import math
import random
import sys

import numpy as np

NAME, SEED = "driven-line-power", 1082
SERVER = f"/home/claude/akakrabz/pl-ece329/questions/final/{NAME}/server.py"


def generate(seed):
    spec = importlib.util.spec_from_file_location("server", SERVER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(seed)
    np.random.seed(seed % (2**32 - 1))
    data = {"params": {}, "correct_answers": {}, "variant_seed": seed, "options": {}}
    mod.generate(data)
    return data


fails = 0


def report(ok, label, detail=""):
    global fails
    fails += not ok
    print(("PASS" if ok else "FAIL"), label, detail)


def within(x, ref, rtol, atol):
    """PrairieLearn relabs: |x - ref| <= atol + rtol |ref|"""
    return abs(x - ref) <= atol + rtol * abs(ref)


d = generate(SEED)
p, ca = d["params"], d["correct_answers"]

# the circuit, as stated
Vg, Rg, Z0, frac = 2.0, 25.0, 50.0, 0.3
ZL = 100 - 20j
report((p["V0"], p["Rg"], p["Z0"], p["frac"], p["ZL_tex"]) == (2, 25, 50, "0.3", "100 - j20"), "statement parameters",
       str((p["V0"], p["Rg"], p["Z0"], p["frac"], p["ZL_tex"])))

bl = 2 * math.pi * frac


def zin_of(ZL, bl):
    if ZL is None:                                       # open load
        return -1j * Z0 / math.tan(bl)
    t = math.tan(bl)
    return Z0 * (ZL + 1j * Z0 * t) / (Z0 + 1j * ZL * t)


Zin = zin_of(ZL, bl)
Iin = Vg / (Rg + Zin)
Vin = Iin * Zin
Pin = 0.5 * (Vin * Iin.conjugate()).real
GL = (ZL - Z0) / (ZL + Z0)
Gin = GL * cmath.exp(-2j * bl)
Vp = abs(Vin) / abs(1 + Gin)
VL = Vp * (1 + GL)                                       # magnitude only matters
IL = Vp * (1 - GL) / Z0
PL = 0.5 * (VL * IL.conjugate()).real
Pav = max(0.5 * (Vg / (Rg + r)) ** 2 * r for r in np.linspace(1, 200, 199001))
pct = 100 * Pin / Pav

mine = {"Rin": Zin.real, "Xin": Zin.imag, "Vin": abs(Vin), "Vph": math.degrees(cmath.phase(Vin)), "Iin": abs(Iin) * 1000,
        "P": Pin * 1000, "pct": pct, "Vplus": Vp, "VL": abs(VL), "IL": abs(IL) * 1000}
tol = {"Rin": (0.03, 1), "Xin": (0.03, 1), "Vin": (0.03, 0.002), "Vph": (0, 2.5), "Iin": (0.03, 0.04), "P": (0.04, 0.02),
       "pct": (0.04, 0.3), "Vplus": (0.03, 0.002), "VL": (0.03, 0.002), "IL": (0.03, 0.04)}
for k, v in mine.items():
    report(abs(v - ca[k]) <= 1e-6 * max(1, abs(ca[k])), f"own route {k}", f"mine {v:.6g}  PL {ca[k]:.6g}")

# numbers printed on the page (answers table and the bold answers)
PAGE = {"Rin": 27.6, "Xin": 17.3, "Vin": 1.176, "Vph": 13.9, "Iin": 36.12, "P": 18.01, "pct": 90.0, "Vplus": 1.436,
        "VL": 1.935, "IL": 18.98}
for k, v in PAGE.items():
    r, a = tol[k]
    report(within(v, ca[k], r, a), f"page value {k} = {v}", f"PL {ca[k]:.6g} (rtol {r}, atol {a})")

# intermediate numbers quoted in the walkthrough
inter = {"|Gamma_L|": (abs(GL), 0.356, 5e-4), "angle Gamma_L": (math.degrees(cmath.phase(GL)), -14.2, 0.05),
         "angle Gamma_in": (math.degrees(cmath.phase(Gin)), 129.8, 0.05), "Re z_in": ((Zin / Z0).real, 0.552, 5e-4),
         "Im z_in": ((Zin / Z0).imag, 0.346, 5e-4), "WTG start": (((math.pi - cmath.phase(GL)) / (4 * math.pi)) % 0.5, 0.270, 5e-4),
         "WTG end": ((((math.pi - cmath.phase(GL)) / (4 * math.pi)) + frac) % 0.5, 0.070, 5e-4),
         "|R_g + Z_in|": (abs(Rg + Zin), 55.37, 5e-3), "angle(R_g + Z_in)": (math.degrees(cmath.phase(Rg + Zin)), 18.2, 0.05),
         "angle I_in": (math.degrees(cmath.phase(Iin)), -18.2, 0.05), "|Z_in|": (abs(Zin), 32.56, 5e-3),
         "angle Z_in": (math.degrees(cmath.phase(Zin)), 32.1, 0.05), "P_av mW": (Pav * 1000, 20.0, 1e-3),
         "|1+Gamma_L|": (abs(1 + GL), 1.348, 5e-4), "|1+Gamma_in|": (abs(1 + Gin), 0.819, 5e-4),
         "|Z_L|": (abs(ZL), 101.98, 5e-3), "1-|Gamma_L|^2": (1 - abs(GL) ** 2, 0.873, 5e-4),
         "P at load mW": (PL * 1000, 18.01, 5e-3), "1/2 |I_L|^2 R_L mW": (0.5 * abs(IL) ** 2 * ZL.real * 1000, 18.01, 5e-3),
         "incident power mW": (Vp ** 2 / (2 * Z0) * 1000, 20.62, 5e-3), "1/2|V||I| mW": (0.5 * abs(Vin) * abs(Iin) * 1000, 21.25, 5e-3),
         "launched V": (Vg * Z0 / (Rg + Z0), 1.333, 5e-4),
         "|V+| via Gamma_g": (Vg * Z0 / (Rg + Z0) / abs(1 - (Rg - Z0) / (Rg + Z0) * Gin), 1.436, 5e-4),
         "Z_in + lambda/4 Re": (zin_of(ZL, bl + math.pi / 2).real, 65.1, 0.05), "Z_in + lambda/4 Im": (zin_of(ZL, bl + math.pi / 2).imag, -40.7, 0.05)}
for k, (v, shown, t) in inter.items():
    report(abs(v - shown) <= t, f"walkthrough {k} = {shown}", f"computed {v:.6g}")

# checkbox statements, decided on recomputed circuits
def solve(Vg_, ZL_, bl_):
    Zi = zin_of(ZL_, bl_)
    I = Vg_ / (Rg + Zi)
    return Zi, I * Zi, I


Zh, _, _ = solve(Vg, ZL, bl + math.pi)
Zq, _, _ = solve(Vg, ZL, bl + math.pi / 2)
Zo, Vo, Io = solve(Vg, None, bl)
Z2, V2, I2 = solve(2 * Vg, ZL, bl)
truth = {
    "lossless": abs(Pin - PL) < 1e-12,
    "gamma_same": abs(abs(Gin) - abs(GL)) < 1e-12,
    "double": abs(0.5 * (V2 * I2.conjugate()).real - 4 * Pin) < 1e-12,
    "half_wave": abs(Zh - Zin) < 1e-9,
    "i2r": abs(0.5 * abs(Iin) ** 2 * Zin.real - Pin) < 1e-12,
    "vplus_only": abs(Vp ** 2 / (2 * Z0) - Pin) < 1e-6,
    "quarter_wave": abs(Zq - Zin) < 1e-9,
    "vi_product": abs(0.5 * abs(Vin) * abs(Iin) - Pin) < 1e-6,
    "open_load": 0.5 * (Vo * Io.conjugate()).real > 1e-9,
}
for f in p["facts"]:
    want = "true" if truth[f["id"]] else "false"
    report(f["correct"] == want, f"statement {f['id']}", f"PL {f['correct']}, recomputed {want}")
PAGE_TRUE = {"lossless", "gamma_same", "double", "half_wave", "i2r"}
report({k for k, v in truth.items() if v} == PAGE_TRUE, "page marks the five true statements", str(sorted(PAGE_TRUE)))

print(f"{NAME} seed {SEED}: {'ALL PASS' if not fails else str(fails) + ' FAIL'}")
sys.exit(1 if fails else 0)
