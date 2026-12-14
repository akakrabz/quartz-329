#!/usr/bin/env python3
"""Check for content/prairielearn/4-transmission-lines/bounce-step-response.md (seed 5561).

Runs generate() as tools/render_question.py does, then recomputes every answer by two routes of my own:
1. the bounce series written out from the coefficient formulas (my own enumeration of the segments);
2. an exact time-stepping of the line (_tl4_helpers.moc_cascade: method of characteristics, circuit laws at the two
   ends, no coefficient used), cross-checked against the course's tools/checks/_tlsim.py.
The what-if MC (short at z = l) is checked by simulating the shorted line and testing each claim.
Also writes the page's two figures (circuit, bounce diagram with the probe readings) to figs/.
"""
import math
import sys
from fractions import Fraction as Fr

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from _tl4_helpers import (check, check_bool, circle, figure, finish, line, load, moc_cascade, poly, shown, sub,  # noqa: E402
                          svg_open, text)

NAME, SEED = "transmission-lines/bounce-step-response", 5561
p, ca = load(NAME, SEED)
Z0, Rg, Vg, T, ell = p["Z0"], p["Rg"], p["Vg"], p["T"], p["ell"]
RL = None if p["RL"] < 0 else p["RL"]
zp, zq = p["xp"] * ell, p["xq"] * ell
tb, tq = p["tb"], p["tq"]
print(f"params: Vg = {Vg} V, Rg = {Rg}, Z0 = {Z0}, RL = {RL}, eps_r = {p['er']}, l = {ell} m, T = {T} us, "
      f"z_p = {zp} m at t = {tb} us, z_q = {zq} m at t = {tq} us, (e) scenario = {p['scen']}")

# ---------------------------------------------------------------- route 1: coefficients and the bounce series
v = 300.0 / math.sqrt(p["er"])          # m/us
check_bool("T = l/v", abs(ell / v - T) < 1e-12)
tg = Fr(Z0) / (Fr(Rg) + Z0)
Gg = (Fr(Rg) - Z0) / (Fr(Rg) + Z0)
GL = Fr(1) if RL is None else (Fr(RL) - Z0) / (Fr(RL) + Z0)
print(f"tau_g = {tg}, Gamma_g = {Gg}, Gamma_L = {GL}, Gamma_L Gamma_g = {GL*Gg}")
segs = []                                   # (k, weight in V, direction, start time in units of T)
w = tg * Vg
for k in range(40):
    segs.append((k, w, +1 if k % 2 == 0 else -1, k))
    w *= GL if k % 2 == 0 else Gg
for k, w, d, t0 in segs[:7]:
    print(f"  segment {k+1}: {'forward ' if d > 0 else 'backward'} {t0*T}-{(t0+1)*T} us, w = {float(w):+.4f} V, "
          f"I = {float(d*w/Z0*1000):+.2f} mA")


def cross_time(seg, z):
    k, w, d, t0 = seg
    return (t0 + (z / ell if d > 0 else 1 - z / ell)) * T


def V_series(z, t):
    return float(sum(w for s in segs for (k, w, d, t0) in [s] if cross_time(s, z) < t))


def I_series(z, t):
    return float(sum(d * w for s in segs for (k, w, d, t0) in [s] if cross_time(s, z) < t)) / Z0


# ---------------------------------------------------------------- route 2: time-stepping (no coefficients)
N = 24                                      # cells per T: z_p and z_q are nodes
dt = T / N
nsteps = 20 * N
hV, hI = moc_cascade([Z0], [N], Rg, RL, lambda n: Vg, nsteps)


def V_sim(z, t):
    return hV[int(round(t / dt)), 0, int(round(z / ell * N))]


def I_sim(z, t):
    return hI[int(round(t / dt)), 0, int(round(z / ell * N))]


# course tool as a third opinion
sys.path.insert(0, "/home/claude/akakrabz/pl-ece329/tools/checks")
from _tlsim import Cascade  # noqa: E402
cas = Cascade([Z0], [N], Rg, RL, np.full(nsteps + 1, float(Vg)))

# (a) coefficients: read the injection and the reflections off the simulation as wave ratios
Vplus_sim = V_sim(1e-9, 0.5 * T)                       # just after launch, before any echo returns
check("(a) V+ [V]", Vplus_sim, ca["Vplus"], atol=float(p["atolV"]))
GL_sim = (V_sim(ell * 0.5, 1.75 * T) - V_sim(ell * 0.5, 0.75 * T)) / Vplus_sim     # echo / incident at mid-line
check("(a) Gamma_L", GL_sim, ca["GL"], atol=1e-4)
echo1 = GL_sim * Vplus_sim
Gg_sim = (V_sim(ell * 0.5, 2.75 * T) - V_sim(ell * 0.5, 1.75 * T)) / echo1
check("(a) Gamma_g", Gg_sim, ca["Gg"], atol=1e-4)
check_bool("(a) series coefficients agree with the simulation",
           abs(float(tg * Vg) - Vplus_sim) < 1e-9 and abs(float(GL) - GL_sim) < 1e-9 and abs(float(Gg) - Gg_sim) < 1e-9)

# (b) V(z_p, t_i)
for i, t in enumerate(tb):
    vs, vser = V_sim(zp, t), V_series(zp, t)
    vc = cas.V(0, int(round(zp / ell * N)), int(round(t / dt)))
    print(f"  V({zp:g} m, {t:g} us): simulation {vs:.6g}, series {vser:.6g}, course _tlsim {vc:.6g}")
    check(f"(b) V(z_p, t{i+1} = {t:g} us) [V]", vs, ca[f"V{i+1}"], atol=float(p[f"atolV{i+1}"]))
    check_bool(f"(b) t{i+1}: series and _tlsim agree", abs(vs - vser) < 1e-9 and abs(vs - vc) < 1e-9)

# (c) I(z_q, t_q)
Is, Iser = I_sim(zq, tq) * 1000, I_series(zq, tq) * 1000
print(f"  I({zq:g} m, {tq:g} us): simulation {Is:.6g} mA, series {Iser:.6g} mA")
check("(c) I(z_q, t_q) [mA]", Is, ca["Iq"], atol=float(p["atolIq"]))
check_bool("(c) series agrees", abs(Is - Iser) < 1e-9)

# (d) DC: long-time simulation and the lumped divider
Vinf, Iinf = hV[-1, 0, N // 3], hI[-1, 0, N // 3] * 1000
hV2, hI2 = moc_cascade([Z0], [N], Rg, RL, lambda n: Vg, 200 * N)
print(f"  t = {nsteps*dt:g} us: V = {Vinf:.6g} V, I = {Iinf:.6g} mA; t = {200*T} us: V = {hV2[-1,0,5]:.8g}, I = {hI2[-1,0,5]*1000:.6g} mA")
V_div = Vg if RL is None else Vg * RL / (Rg + RL)
I_div = 0.0 if RL is None else Vg / (Rg + RL) * 1000
check("(d) V(z, inf) [V]", hV2[-1, 0, 5], ca["Vdc"], atol=float(p["atolV"]))
check("(d) I(z, inf) [mA]", hI2[-1, 0, 5] * 1000, ca["Idc"], atol=float(p["atolI"]))
check_bool("(d) lumped divider agrees", abs(V_div - hV2[-1, 0, 5]) < 1e-6 and abs(I_div - hI2[-1, 0, 5] * 1000) < 1e-6)

# (e) the shorted line: simulate it and test every claim
assert p["scen"] == "short"
sV, sI = moc_cascade([Z0], [N], Rg, 0, lambda n: Vg, 400 * N)
arr_I = Vg / (Rg + Z0)                                  # current of the arriving first wave, from the simulation:
arr_I_sim = sI[N // 2, 0, N // 2]
VL_zero = np.max(np.abs(sV[:, 0, N])) < 1e-12
IL_before, IL_after = sI[N - 1, 0, N], sI[N + 1, 0, N]
doubles = abs(IL_before) < 1e-12 and abs(IL_after - 2 * arr_I_sim) < 1e-12
Idc = sI[-1, 0, N]
print(f"  short: max|V(l)| = {np.max(np.abs(sV[:,0,N])):.2e}; I(l) before/after T = {IL_before:.4g}/{IL_after*1000:.6g} mA "
      f"(arriving {arr_I_sim*1000:.6g} mA); I(l, 400T) = {Idc*1000:.6g} mA; Vg/Rg = {Vg/Rg*1000:.6g} mA, "
      f"Vg/(Rg+Z0) = {Vg/(Rg+Z0)*1000:.6g} mA")
claims = {
    "ok": VL_zero and doubles and abs(Idc - Vg / Rg) < 1e-6,
    "Vdouble": not VL_zero,
    "sign": (sV[3 * N // 2 + 3, 0, N // 2] - sV[3 * N // 2 - 3, 0, N // 2]) * sV[N // 2 + 3, 0, N // 2] > 0,  # echo polarity at mid-line
    "dc": VL_zero and doubles and abs(Idc - Vg / (Rg + Z0)) < 1e-6,
    "noI": np.max(np.abs(sI[:, 0, N])) < 1e-12,
}
for c in p["e_choices"]:
    check_bool(f"(e) '{c['id']}' -> {claims[c['id']]}", claims[c["id"]] == (c["correct"] == "true"))
sh = shown(NAME, SEED)
if sh:
    for key, corr, txt in sh["whatif"]:
        print(f"   shown ({key}) {'*' if corr else ' '} {txt}")

# ---------------------------------------------------------------- figures
# 1. circuit (the question's own SVG, as drawn in question.html)
circ = ('<svg viewBox="0 0 420 92" width="420" style="max-width:100%;height:auto" role="img" '
        'aria-label="Generator at z = 0, line of length l, load at z = l">'
        '<g fill="none" stroke="currentColor" stroke-width="1.5">'
        '<circle cx="30" cy="50" r="13"/><path d="M30 37V18h12l4-6 8 12 8-12 8 12 4-6h16M30 63v19h60M90 18h240M90 82h240M330 18v20M330 62v20"/>'
        '<rect x="322" y="38" width="16" height="24"/></g>'
        '<g fill="currentColor" font-size="12">'
        '<text x="24" y="54">+</text><text x="44" y="10">Rg</text><text x="0" y="54">fi</text>'
        '<text x="190" y="12">upper conductor, I along +z</text><text x="196" y="52">Z0, v</text><text x="345" y="54">RL</text>'
        '<text x="84" y="92">z = 0</text><text x="316" y="92">z = l</text></g></svg>')
figure("bounce-step-response-circuit", circ,
       "The question's circuit. In this variant f<sub>i</sub> = 16u(t) V, R<sub>g</sub> = 25 Ω, Z<sub>0</sub> = 50 Ω, "
       "ℓ = 300 m of air line (T = 1 μs), and R<sub>L</sub> → ∞: the drawing shows a load box in every variant, "
       "here the end is open.")

# 2. bounce diagram + the two probe records
W, H = 660, 430
o = [svg_open(W, H, "Bounce diagram of the variant with the probe readings")]
X0, X1, Y0, dY = 62, 292, 58, 48
MX = lambda z: X0 + (X1 - X0) * z / ell
MY = lambda t: Y0 + dY * t / T
o.append(text(20, 18, "Bounce diagram, weights in V", 12.5, anchor="start", weight=600))
o.append(line(X0, Y0, X1 + 26, Y0, arrow=True))
o.append(text(X1 + 30, Y0 + 4, "z", 12.5, anchor="start", math=True))
o.append(line(X0, Y0, X0, MY(7.2), arrow=True))
o.append(text(X0, MY(7.2) + 15, "t", 12.5, math=True))
o.append(line(X1, Y0, X1, MY(6.9), dash="3 3", opacity=0.6))
o.append(text(X0, Y0 - 8, "0", 11)); o.append(text(X1, Y0 - 8, "300 m", 11))
o.append(text(X0 - 4, Y0 - 26, sub("Γ", "g") + " = −1/3", 11, anchor="start", fill="var(--muted)"))
o.append(text(X1 + 6, Y0 - 26, sub("Γ", "L") + " = +1 (open)", 11, anchor="end", fill="var(--muted)"))
for k in range(1, 8):
    o.append(text(X0 - 8, MY(k) + 4, f"{k} μs", 10.5, anchor="end", fill="var(--muted)"))
    o.append(line(X0 - 3, MY(k), X0, MY(k), w=1))
for k, w, d, t0 in segs[:7]:
    za, zb = (0, ell) if d > 0 else (ell, 0)
    ta, tb_ = t0 * T, (t0 + 1) * T
    frac = 1.0 if k < 6 else 0.6
    col = "var(--accent)" if d > 0 else "var(--accent2)"
    o.append(line(MX(za), MY(ta), MX(za + (zb - za) * frac), MY(ta + (tb_ - ta) * frac), stroke=col, w=2.2,
                  arrow=k < 6))
    fx = 0.3 if d > 0 else 0.25                       # label below the segment, on its higher side
    lx, ly = MX(za + (zb - za) * fx), MY(ta + (tb_ - ta) * fx)
    lab = f"{float(w):+.4g}".replace("-", "−")
    o.append(text(lx, ly + 15, lab, 11.5, anchor="end" if d > 0 else "start", fill=col, weight=600))
# probe lines
o.append(line(MX(zp), Y0, MX(zp), MY(6.9), stroke="var(--hi)", dash="5 4", w=1.3))
o.append(text(MX(zp), Y0 - 8, sub("z", "p"), 11.5, fill="var(--hi)"))
o.append(line(MX(zq), Y0, MX(zq), MY(6.9), stroke="var(--muted)", dash="2 3", w=1.3))
o.append(text(MX(zq) + 2, Y0 - 8, sub("z", "q"), 11.5, fill="var(--muted)"))
for i, t in enumerate(tb):
    o.append(circle(MX(zp), MY(t), 4.2))
    o.append(text(MX(zp) - 7, MY(t) + 4, sub("t", i + 1), 11, anchor="end", fill="var(--hi)"))
o.append(circle(MX(zq), MY(tq), 4.2, fill="var(--muted)"))
o.append(text(MX(zq) + 7, MY(tq) + 14, sub("t", "q"), 11, anchor="start", fill="var(--muted)"))
# right: V(z_p,t) and I(z_q,t) from the simulation
tt = np.arange(0, 7.0 * N + 1) * dt
PX = lambda t: 400 + 210 * t / 7.0
Vy = lambda V: 205 - 130 * V / 22.0
Iy = lambda I: 345 - 60 * I / 250.0
o.append(text(400, 30, "V(" + sub("z", "p") + ", t), " + sub("z", "p") + " = 150 m", 12, anchor="start", weight=600))
o.append(line(PX(0), Vy(0), PX(7) + 10, Vy(0), arrow=True))
o.append(line(PX(0), Vy(0), PX(0), Vy(22) - 8, arrow=True))
for vv in (0, 10.67, 16, 21.33):
    o.append(line(PX(0) - 3, Vy(vv), PX(0), Vy(vv), w=1))
    o.append(text(PX(0) - 6, Vy(vv) + 4, f"{vv:g}", 10, anchor="end", fill="var(--muted)"))
o.append(line(PX(0), Vy(16), PX(7), Vy(16), stroke="var(--muted)", dash="5 4", w=1.1))
o.append(text(PX(4.1), Vy(16) - 5, "DC: 16 V", 10, anchor="middle", fill="var(--muted)"))
Vrec = [hV[n, 0, N // 2] for n in range(len(tt))]
o.append(poly([PX(t) for t in tt], [Vy(x) for x in Vrec], stroke="var(--accent)", w=2.2))
for i, t in enumerate(tb):
    o.append(circle(PX(t), Vy(V_sim(zp, t)), 4))
    o.append(text(PX(t), Vy(V_sim(zp, t)) - 8, sub("t", i + 1), 10.5, fill="var(--hi)"))
for tv in range(0, 8):
    o.append(line(PX(tv), Vy(0), PX(tv), Vy(0) + 3, w=1))
    o.append(text(PX(tv), Vy(0) + 14, str(tv), 10, fill="var(--muted)"))
o.append(text(PX(7) + 12, Vy(0) + 14, "t (μs)", 10, anchor="start", fill="var(--muted)"))
o.append(text(400, 258, "I(" + sub("z", "q") + ", t), " + sub("z", "q") + " = 200 m", 12, anchor="start", weight=600))
o.append(line(PX(0), Iy(0), PX(7) + 10, Iy(0), arrow=True))
o.append(line(PX(0), Iy(-100), PX(0), Iy(250) - 8, arrow=True))
for iv in (-71.1, 0, 213.3):
    o.append(line(PX(0) - 3, Iy(iv), PX(0), Iy(iv), w=1))
    o.append(text(PX(0) - 6, Iy(iv) + 4, f"{iv:g}", 10, anchor="end", fill="var(--muted)"))
Irec = [hI[n, 0, 2 * N // 3] * 1000 for n in range(len(tt))]
o.append(poly([PX(t) for t in tt], [Iy(x) for x in Irec], stroke="var(--accent2)", w=2.2))
o.append(circle(PX(tq), Iy(I_sim(zq, tq) * 1000), 4, fill="var(--muted)"))
o.append(text(PX(tq), Iy(0) - 8, sub("t", "q"), 10.5, fill="var(--muted)"))
for tv in range(0, 8):
    o.append(line(PX(tv), Iy(0), PX(tv), Iy(0) + 3, w=1))
o.append(text(PX(7) + 12, Iy(0) + 14, "t (μs)", 10, anchor="start", fill="var(--muted)"))
o.append(text(PX(0) - 6, Iy(250) - 12, "mA", 10, anchor="end", fill="var(--muted)"))
o.append("</svg>")
figure("bounce-step-response-diagram", "".join(o),
       "<strong>The variant's bounce diagram (left) and the two probe records (right).</strong> Forward segments "
       "(toward the open end) and backward segments carry their voltage weights in V. The dashed line at "
       "z<sub>p</sub> = 150 m meets them at 0.5, 1.5, 2.5, … μs; the dotted line at z<sub>q</sub> = 200 m at 0.667, "
       "1.333, 2.667, 3.333 μs. The records come from a time-stepping simulation of the circuit.")
finish()
