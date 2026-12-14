#!/usr/bin/env python3
"""Check for content/prairielearn/4-transmission-lines/line-parameters-waves.md (seed 2856).

Runs generate() as tools/render_question.py does, then recomputes every answer by its own route:
- (a) C' from Gauss's law (E of a line charge) and a numerical integral of E for V; L' from the flux linkage, a numerical
  integral of mu I/(2 pi r) across the gap; v = 1/sqrt(L'C'), Z0 = sqrt(L'/C').
- (c) the direction by tracking the pulse peak numerically; I(z1, t1) by integrating the telegrapher equation
  -dI/dz = C' dV/dt from a point the pulse has not reached; (d) p = V I.
- (e) the rebuilt line's L', C' by the same integrals.
- (b) every statement in the pool re-decided, several by a computation; the six shown ones listed from PrairieLearn's
  element code (plsim emulation).
"""
import math
import re
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from _tl4_helpers import check, check_bool, finish, load, shown  # noqa: E402

NAME, SEED = "transmission-lines/line-parameters-waves", 2856
p, ca = load(NAME, SEED)
MU0 = 4e-7 * math.pi
EPS0 = 1e-9 / (36 * math.pi)
print("params:", {k: p[k] for k in ("geom", "dim1_mm", "dim2_mm", "eps_r", "fill", "V0", "z1_str", "t1_str", "mod")})
assert p["geom"] == "coax"


def coax_LC(a, b, eps):
    r = np.geomspace(a, b, 200001)
    E = 1.0 / (2 * math.pi * eps * r)           # field of 1 C/m on the inner conductor
    V = np.trapezoid(E, r)
    flux = np.trapezoid(MU0 * 1.0 / (2 * math.pi * r), r)   # flux per metre for 1 A
    return flux / 1.0, 1.0 / V


a, b, er = p["dim1_mm"] * 1e-3, p["dim2_mm"] * 1e-3, p["eps_r"]
Lp, Cp = coax_LC(a, b, er * EPS0)
v = 1 / math.sqrt(Lp * Cp)
Z0 = math.sqrt(Lp / Cp)
print(f"L' = {Lp*1e9:.5g} nH/m, C' = {Cp*1e12:.5g} pF/m, L'C' = {Lp*Cp:.5g}, mu eps = {MU0*er*EPS0:.5g}")
print(f"v = {v:.6g} m/s, Z0 = {Z0:.6g} ohm, eta = {math.sqrt(MU0/(er*EPS0)):.6g} ohm, GF = {2*math.pi/math.log(b/a):.5g}")
check("(a) L' [nH/m]", Lp * 1e9, ca["Lp"])
check("(a) C' [pF/m]", Cp * 1e12, ca["Cp"])
check("(a) v [1e8 m/s]", v / 1e8, ca["v"])
check("(a) Z0 [ohm]", Z0, ca["Z0"])

# ---------------------------------------------------------------- (c), (d): the pulse, parsed from its LaTeX
m = re.fullmatch(r"(-?\d+)\\,\\exp\\!\\left\[-\\left\(\\frac\{t ([+-]) z/v - (\d+)\\ \\mathrm\{ns\}\}\{(\d+)\\ \\mathrm\{ns\}\}"
                 r"\\right\)\^\{2\}\\right\]\\ \\mathrm\{V\}", p["V_tex"])
assert m, p["V_tex"]
V0, sg, t0, tau = int(m.group(1)), m.group(2), float(m.group(3)) * 1e-9, float(m.group(4)) * 1e-9
s_arg = 1 if sg == "+" else -1


def Vf(z, t):
    return V0 * np.exp(-((t + s_arg * z / v - t0) / tau) ** 2)


z1, t1 = float(p["z1_str"]), float(p["t1_str"]) * 1e-9
# direction: where is the peak at two times?
zz = np.linspace(-20, 20, 400001)
pk = [zz[np.argmax(Vf(zz, tt))] for tt in (t1, t1 + 10e-9)]
direction = np.sign(pk[1] - pk[0])
print(f"peak at t1: z = {pk[0]:.4f} m; 10 ns later: z = {pk[1]:.4f} m -> travels toward {'+z' if direction > 0 else '-z'}")
V1 = float(Vf(z1, t1))
# I from -dI/dz = C' dV/dt, integrated from a point ahead of the pulse (I = 0 there)
z_far = z1 + direction * 30.0          # ahead of the pulse, in its travel direction: not reached yet
zs = np.linspace(z_far, z1, 300001)
dt = 1e-13
dVdt = (Vf(zs, t1 + dt) - Vf(zs, t1 - dt)) / (2 * dt)
I1 = 0.0 - np.trapezoid(Cp * dVdt, zs)
print(f"V(z1,t1) = {V1:.6g} V, I(z1,t1) = {I1*1e3:.6g} mA (V/I = {V1/I1:.5g} ohm)")
check("(c) V [V]", V1, ca["V1"])
check("(c) I [mA]", I1 * 1e3, ca["I1"])
dirs = {c["id"]: c["correct"] == "true" for c in p["dirs_list"]}
check_bool("(c) direction: '-z' marked correct, all others not",
           dirs == {"+z": direction > 0, "-z": direction < 0, "stand": False, "sign": False})
p1 = V1 * I1
check("(d) p = VI [W]", p1, ca["p1"])

# ---------------------------------------------------------------- (e) the rebuilt line
m2 = re.search(r"\$\\epsilon_r = ([\d.]+)\$", p["mod_txt"])
er2 = float(m2.group(1))
Lp2, Cp2 = coax_LC(a, b, er2 * EPS0)
fv, fz = (1 / math.sqrt(Lp2 * Cp2)) / v, math.sqrt(Lp2 / Cp2) / Z0
print(f"rebuilt with eps_r = {er2}: v' = {1/math.sqrt(Lp2*Cp2):.5g} m/s, Z0' = {math.sqrt(Lp2/Cp2):.5g} ohm; "
      f"factors v x{fv:.5g}, Z0 x{fz:.5g}")
for c in p["scl_list"]:
    mine = abs(c["fv"] - fv) < 1e-6 and abs(c["fz"] - fz) < 1e-6
    check_bool(f"(e) option '{c['text']}' -> {'correct' if mine else 'wrong'}", mine == (c["correct"] == "true"))

# ---------------------------------------------------------------- (b) the statement pool: my verdicts
LC = Lp * Cp
mine = {
    "LC_mue": abs(LC - MU0 * er * EPS0) < 1e-6 * LC,
    "VI_speed": True,
    "I_sign": True,
    "geom_med": True,
    "ladder": True,
    "equipart": abs(0.5 * Lp * (1 / Z0) ** 2 - 0.5 * Cp) < 1e-9 * Cp,      # V = 1 V, I = V/Z0
    "sum_ratio": True,
    "Z0_length": False,
    "Z0_resist": False,
    "double_W": False,              # Z0 = eta d/W: doubling W halves it (checked below)
    "coax_speed": abs(1 / math.sqrt(np.prod(coax_LC(a, 3 * b, er * EPS0))) - v) > 1e-6 * v,
    "back_Ipos": I1 > 0,            # this variant's backward pulse: V > 0, I < 0
    "shrink_C": abs(coax_LC(a / 2, b / 2, er * EPS0)[1] - Cp / 2) < 1e-6 * Cp,
    "Z0_eta": abs(Z0 - math.sqrt(MU0 / (er * EPS0))) < 1e-6,
    "power_cross": False,
}
W_, d_ = 10e-3, 1e-3
check_bool("(b) plates: doubling W halves Z0", abs(math.sqrt(MU0 * d_ / (2 * W_) / (er * EPS0 * 2 * W_ / d_)) /
                                                   math.sqrt(MU0 * d_ / W_ / (er * EPS0 * W_ / d_)) - 0.5) < 1e-12)
fg = np.random.default_rng(1).normal(size=(2, 5))
check_bool("(b) (f+g)(f-g) = f^2 - g^2 (no cross term)", np.allclose((fg[0] + fg[1]) * (fg[0] - fg[1]), fg[0]**2 - fg[1]**2))
for f in p["facts_list"]:
    check_bool(f"(b) pool '{f['id']}' is {mine[f['id']]}", mine[f["id"]] == (f["correct"] == "true"))
sh = shown(NAME, SEED)
if sh:
    for key, corr, txt in sh["facts"]:
        print(f"   shown ({key}) {'TRUE ' if corr else 'false'}  {txt}")
    fid = {f["text"]: f["id"] for f in p["facts_list"]}
    check_bool("(b) shown options: my verdicts agree", all(mine[fid[t]] == c for _, c, t in sh["facts"]))
    for nm in ("dir", "scale"):
        for key, corr, txt in sh[nm]:
            print(f"   shown {nm} ({key}) {'*' if corr else ' '} {txt}")
finish()
