#!/usr/bin/env python3
"""Check for content/prairielearn/4-transmission-lines/two-line-junction.md (seed 1485).

Runs generate() as tools/render_question.py does, then recomputes every answer by routes of my own:
1. junction coefficients from the circuit laws at the junction (continuity of V, KCL), solved as a 2x2 system for an
   incident wave of 1 V; my own event list of the bounce lattice for the junction voltage;
2. an exact time-stepping of the two-line cascade (_tl4_helpers.moc_cascade: circuit laws at the ends and at the
   junction, no coefficient used), cross-checked with the course's tools/checks/_tlsim.py; the coefficients are also
   read off the simulation as wave ratios.
The matching-resistor MC is decided by solving the junction with each resistor in place; the statement pool is
re-decided by computations. Writes the page's figures to figs/.
"""
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from _tl4_helpers import (check, check_bool, circle, figure, finish, line, load, moc_cascade, poly, shown, sub,  # noqa: E402
                          svg_open, text)

NAME, SEED = "transmission-lines/two-line-junction", 1485
p, ca = load(NAME, SEED)
Z1, Z2, Rg, V0 = p["Z1"], p["Z2"], p["Rg"], p["V0"]
RL = None if p["RL"] < 0 else p["RL"]
assert not p["shunt"]
T1, T2 = p["ell1"] / p["v1"], p["ell2"] / p["v2"]
tc = float(p["tc_s"])
print(f"params: V0 = {V0} V, Rg = {Rg}, line 1: Z1 = {Z1}, l1 = {p['ell1']} m, v1 = {p['v1']} m/us (T1 = {T1} us); "
      f"line 2: Z2 = {Z2}, l2 = {p['ell2']} m, v2 = {p['v2']} m/us (T2 = {T2} us); RL = {RL}; t_c = {tc} us")


def junction(Za, Zb, shunt=None, series=None):
    """Incident 1 V on line a. Unknowns: reflected x (line a), transmitted y (line b).
    Line a side: V = 1 + x, I = (1 - x)/Za. Line b side: V = y, I = y/Zb.
    Plain junction: V and I continuous. Shunt R: V continuous, I_a = V/R + I_b. Series R: I continuous, V_a = R I + V_b."""
    if series is not None:
        A = np.array([[1.0, -1.0 - series / Zb], [-1.0 / Za, -1.0 / Zb]])
        rhs = np.array([-1.0, -1.0 / Za])
    else:
        g = 0.0 if shunt is None else 1.0 / shunt
        A = np.array([[1.0, -1.0], [-1.0 / Za, -(1.0 / Zb + g)]])
        rhs = np.array([-1.0, -1.0 / Za])
    x, y = np.linalg.solve(A, rhs)
    return x, y


G12, t12 = junction(Z1, Z2)
G21, t21 = junction(Z2, Z1)
print(f"junction from circuit laws: G12 = {G12:.6g}, t12 = {t12:.6g}, G21 = {G21:.6g}, t21 = {t21:.6g}")

# ---------------------------------------------------------------- time-stepping of the cascade
k = 20                                         # cells per microsecond (both lines have v = 150 m/us here)
N1, N2 = int(round(T1 * k)), int(round(T2 * k))
dt = 1.0 / k
nsteps = 40 * k
hV, hI = moc_cascade([Z1, Z2], [N1, N2], Rg, RL, lambda n: float(V0), nsteps)
sys.path.insert(0, "/home/claude/akakrabz/pl-ece329/tools/checks")
from _tlsim import Cascade  # noqa: E402
cas = Cascade([Z1, Z2], [N1, N2], Rg, RL, np.full(nsteps + 1, float(V0)))
st = lambda t: int(round(t / dt))
mid1, mid2 = N1 // 2, N2 // 2                  # z = 75 m on line 1, z = 150 + 225 m on line 2
Vplus = hV[st(0.4 * T1), 0, mid1 // 2]
inc = Vplus
refl = hV[st(T1 + T1 / 2 + 0.25), 0, mid1] - inc
trans = hV[st(T1 + T2 / 2 + 0.25), 1, mid2]
G12s, t12s = refl / inc, trans / inc
ret = hV[st(T1 + 2 * T2 - T2 / 2 + 0.25), 1, mid2] - hV[st(T1 + 2 * T2 - T2 / 2 - 0.25), 1, mid2]   # wave back from the load
r2 = hV[st(T1 + 2 * T2 + T2 / 2 + 0.25), 1, mid2] - hV[st(T1 + 2 * T2 + T2 / 2 - 0.25), 1, mid2]
tr2 = hV[st(T1 + 2 * T2 + T1 / 2 + 0.25), 0, mid1] - hV[st(T1 + 2 * T2 + T1 / 2 - 0.25), 0, mid1]
G21s, t21s = r2 / ret, tr2 / ret
print(f"read off the simulation: V+ = {Vplus:.6g} V; G12 = {G12s:.6g}, t12 = {t12s:.6g}; wave back from the load "
      f"{ret:.6g} V -> G21 = {G21s:.6g}, t21 = {t21s:.6g}")
check("(a) Gamma_12", G12s, ca["G12"], atol=1e-4)
check("(a) tau_12", t12s, ca["t12"], atol=1e-4)
check("(a) Gamma_21", G21s, ca["G21"], atol=1e-4)
check("(a) tau_21", t21s, ca["t21"], atol=1e-4)
check_bool("(a) circuit-law coefficients agree with the simulation",
           max(abs(G12 - G12s), abs(t12 - t12s), abs(G21 - G21s), abs(t21 - t21s)) < 1e-9)

# (b)
check("(b) transmitted [V]", trans, ca["V2f"], atol=float(p["atolV"]))
check("(b) reflected [V]", refl, ca["V1r"], atol=float(p["atolV"]))

# (c) junction voltage at t_c: simulation, _tlsim, and my own event list
VJ = hV[st(tc), 1, 0]
VJc = cas.V(1, 0, st(tc))
tg, Gg = Z1 / (Rg + Z1), (Rg - Z1) / (Rg + Z1)
GL = 1.0 if RL is None else (RL - Z2) / (RL + Z2)
events = [(0.0, "1f", tg * V0)]            # (launch time, kind, volts): my own lattice walk
jump_log, i = [], 0
while i < len(events):
    t, kind, wv = events[i]
    i += 1
    if abs(wv) < 1e-12 or t > 30:
        continue
    if kind == "1f":
        ta = t + T1; jump_log.append((ta, "line 1", wv, t12 * wv))
        events += [(ta, "1b", G12 * wv), (ta, "2f", t12 * wv)]
    elif kind == "2b":
        ta = t + T2; jump_log.append((ta, "line 2", wv, t21 * wv))
        events += [(ta, "2f", G21 * wv), (ta, "1b", t21 * wv)]
    elif kind == "1b":
        events.append((t + T1, "1f", Gg * wv))
    else:
        events.append((t + T2, "2b", GL * wv))
jump_log.sort()
VJ_ev = sum(j for ta, _, _, j in jump_log if ta < tc)
for ta, side, wv, j in jump_log[:4]:
    print(f"  junction arrival at {ta:g} us from {side}: {wv:.4g} V -> step {j:.4g} V")
print(f"(c) V(l1, {tc:g} us): simulation {VJ:.6g} V, _tlsim {VJc:.6g} V, event list {VJ_ev:.6g} V")
check("(c) V(l1, t_c) [V]", VJ, ca["VJ"], atol=float(p["atolJ"]))
check_bool("(c) _tlsim and event list agree", abs(VJ - VJc) < 1e-9 and abs(VJ - VJ_ev) < 1e-9)

# (d) DC
hVl, _ = moc_cascade([Z1, Z2], [N1, N2], Rg, RL, lambda n: float(V0), 400 * k)
VL = hVl[-1, 1, N2]
print(f"(d) V_L after 400 us: {VL:.8g} V; junction {hVl[-1,1,0]:.8g} V")
check("(d) V_L(inf) [V]", VL, ca["VL"], atol=float(p["atolV"]))

# (e) matching resistor: solve the junction with each candidate in place
for c in p["e_choices"]:
    if c["conn"] == "shunt":
        g, _ = junction(Z1, Z2, shunt=c["R"])
    elif c["conn"] == "series":
        g, _ = junction(Z1, Z2, series=c["R"])
    else:
        g = None
    ok = g is not None and abs(g) < 1e-12
    print(f"  (e) {c['conn']} {c['R']:g} ohm: Gamma_12 = {g if g is None else round(g, 6)}")
    check_bool(f"(e) '{c['id']}' -> {ok}", ok == (c["correct"] == "true"))

# (f) statement pool
Gx, tx = junction(Z1, 3 * Z1)
Ginc_I = (-refl / Z1) / (inc / Z1)                     # reflected over incident current
Itr = (trans / Z2) / (inc / Z1)
hVs, _ = moc_cascade([Z1, Z1], [N1, 2 * N2], Rg, RL, lambda n: float(V0), 10 * k)   # equal Z, other speed
noref = abs(hVs[st(T1 + T1 / 2 + 0.25), 0, mid1] - Vplus) < 1e-12
hVv, _ = moc_cascade([Z1, Z2], [N1, 2 * N2], Rg, RL, lambda n: float(V0), 10 * k)   # slower line 2
G12_slow = (hVv[st(T1 + T1 / 2 + 0.25), 0, mid1] - Vplus) / Vplus
mine = {
    "inv": abs(G21s + G12s) < 1e-9,
    "tau1pG": abs(t12s - (1 + G12s)) < 1e-9,
    "tau_gt1": tx > 1 and Gx**2 + tx**2 * Z1 / (3 * Z1) <= 1 + 1e-12,
    "power": abs(G12s**2 + t12s**2 * Z1 / Z2 - 1) < 1e-9,
    "tautau": abs(t12s * t21s - 1) < 1e-9 and abs(tx * junction(3 * Z1, Z1)[1] - 1) < 1e-9,
    "speeds": abs(G12_slow - G12s) > 1e-9,
    "equalZ": noref,
    "gen_Z1": abs(Vplus - V0 * Z1 / (Rg + Z1)) < 1e-9,
    "back_tau12": abs(t21s - t12s) < 1e-9,
    "Itrans": abs(Itr - t12s) < 1e-9,
    "dc_equal": abs(hVl[-1, 1, 0] - hVl[-1, 1, N2]) < 1e-6,
    "Irefl": abs(Ginc_I + G12s) < 1e-9,
}
print(f"  (f) tau12 tau21 = {t12s*t21s:.4g}; Z2 = 3 Z1: tau = {tx:.4g}, power in = {Gx**2 + tx**2/3:.4g}; "
      f"transmitted/incident current = {Itr:.4g}; reflected/incident current = {Ginc_I:.4g}; "
      f"G12 with line 2 twice as slow = {G12_slow:.4g}; equal Z, different speed: no echo = {noref}")
for f in p["facts"]:
    check_bool(f"(f) pool '{f['id']}' is {mine[f['id']]}", mine[f["id"]] == (f["correct"] == "true"))
sh = shown(NAME, SEED)
if sh:
    fid = {f["text"]: f["id"] for f in p["facts"]}
    for key, corr, txt in sh["facts_ans"]:
        print(f"   shown (f)({key}) {'TRUE ' if corr else 'false'} {txt}")
    check_bool("(f) shown options: my verdicts agree", all(mine[fid[t]] == c for _, c, t in sh["facts_ans"]))
    for key, corr, txt in sh["match_ans"]:
        print(f"   shown (e)({key}) {'*' if corr else ' '} {txt}")

# ---------------------------------------------------------------- figures
circ = ('<svg viewBox="0 0 440 92" width="440" style="max-width:100%;height:auto" role="img" '
        'aria-label="Generator, line 1, junction, line 2, load">'
        '<g fill="none" stroke="currentColor" stroke-width="1.5">'
        '<circle cx="26" cy="50" r="12"/><path d="M26 38V18h10l4-6 8 12 8-12 8 12 4-6h12M26 62v20h54M80 18h300M80 82h300M380 18v20M380 62v20M230 6v8M230 86v6"/>'
        '<rect x="372" y="38" width="16" height="24"/></g>'
        '<g fill="currentColor" font-size="12">'
        '<text x="38" y="10">Rg</text><text x="120" y="54">line 1: Z1, v1</text><text x="282" y="54">line 2: Z2, v2</text>'
        '<text x="394" y="54">RL</text><text x="74" y="92">z = 0</text><text x="214" y="92">z = l1</text></g></svg>')
figure("two-line-junction-circuit", circ,
       "The question's circuit. In this variant V<sub>0</sub> = 20 V, R<sub>g</sub> = 60 Ω, line 1: 60 Ω, 150 m "
       "(T<sub>1</sub> = 1 μs); line 2: 40 Ω, 450 m (T<sub>2</sub> = 3 μs); the drawing shows a load box in every "
       "variant, here the end is open.")

W, H = 660, 420
o = [svg_open(W, H, "Bounce diagram across the two lines, and the junction voltage")]
ltot = p["ell1"] + p["ell2"]
X0, X1 = 60, 390
MX = lambda z: X0 + (X1 - X0) * z / ltot
MY = lambda t: 58 + 32 * t
XJ = MX(p["ell1"])
o.append(text(20, 18, "Bounce diagram across both lines, voltages in V", 12.5, anchor="start", weight=600))
o.append(line(X0, MY(0), X1 + 24, MY(0), arrow=True)); o.append(text(X1 + 28, MY(0) + 4, "z", 12.5, anchor="start", math=True))
o.append(line(X0, MY(0), X0, MY(10.6), arrow=True)); o.append(text(X0, MY(10.6) + 15, "t", 12.5, math=True))
o.append(line(XJ, MY(0), XJ, MY(10.3), stroke="var(--muted)", w=1.2))
o.append(line(X1, MY(0), X1, MY(10.3), dash="3 3", opacity=0.6))
o.append(text(X0, MY(0) - 8, "0", 11)); o.append(text(XJ, MY(0) - 8, "150 m", 11)); o.append(text(X1, MY(0) - 8, "600 m", 11))
o.append(text(X0 - 4, MY(0) - 26, sub("Γ", "g") + " = 0", 11, anchor="start", fill="var(--muted)"))
o.append(text(X1 + 8, MY(0) - 26, sub("Γ", "L") + " = +1", 11, anchor="end", fill="var(--muted)"))
for tk in (1, 2, 4, 7, 8, 10):
    o.append(line(X0 - 3, MY(tk), X0, MY(tk), w=1))
    o.append(text(X0 - 7, MY(tk) + 4, f"{tk} μs", 10.5, anchor="end", fill="var(--muted)"))
segs = [((0, 0), (p["ell1"], T1), 10, "var(--accent)", 0.3, "end", 14),
        ((p["ell1"], T1), (0, 2 * T1), -2, "var(--accent2)", 0.5, "start", 15),
        ((p["ell1"], T1), (ltot, T1 + T2), 8, "var(--accent)", 0.45, "end", 15),
        ((ltot, T1 + T2), (p["ell1"], T1 + 2 * T2), 8, "var(--accent2)", 0.3, "start", 15),
        ((p["ell1"], T1 + 2 * T2), (0, 2 * T1 + 2 * T2), 9.6, "var(--accent2)", 0.45, "end", -7),
        ((p["ell1"], T1 + 2 * T2), (ltot, T1 + 3 * T2), 1.6, "var(--accent)", 0.55, "end", 15)]
for (za, ta), (zb, tb), wv, col, fx, anc, dy in segs:
    if tb > 10.3:                    # clip the last segment at the bottom of the plot
        frac = (10.3 - ta) / (tb - ta)
        zb, tb = za + (zb - za) * frac, 10.3
        o.append(line(MX(za), MY(ta), MX(zb), MY(tb), stroke=col, w=2.2))
    else:
        o.append(line(MX(za), MY(ta), MX(zb), MY(tb), stroke=col, w=2.2, arrow=True))
    lx, ly = MX(za + (zb - za) * fx), MY(ta + (tb - ta) * fx)
    o.append(text(lx, ly + dy, f"{wv:+g}".replace("-", "−"), 11.5, anchor=anc, fill=col, weight=600))
o.append(text(MX(40), MY(2) + 16, "absorbed", 10.5, anchor="start", fill="var(--muted)"))
o.append(circle(XJ, MY(tc), 4.2))
o.append(text(XJ - 6, MY(tc) + 18, "(c): t = 8 μs", 11, anchor="end", fill="var(--hi)"))
# right: junction voltage
tt = np.arange(nsteps + 1) * dt
PX = lambda t: 450 + 180 * t / 12
PY = lambda V: 330 - 230 * V / 22
o.append(text(450, 70, "V(" + sub("ℓ", "1") + ", t) at the junction", 12, anchor="start", weight=600))
o.append(line(PX(0), PY(0), PX(12) + 10, PY(0), arrow=True))
o.append(line(PX(0), PY(0), PX(0), PY(22) - 6, arrow=True))
for vv in (0, 8, 17.6, 20):
    o.append(line(PX(0) - 3, PY(vv), PX(0), PY(vv), w=1))
    o.append(text(PX(0) - 6, PY(vv) + 4, f"{vv:g}", 10, anchor="end", fill="var(--muted)"))
o.append(line(PX(0), PY(20), PX(12), PY(20), stroke="var(--muted)", dash="5 4", w=1.1))
o.append(text(PX(1), PY(20) - 6, "DC: 20 V", 10, anchor="start", fill="var(--muted)"))
o.append(poly([PX(t) for t in tt if t <= 12], [PY(hV[n, 1, 0]) for n, t in enumerate(tt) if t <= 12],
              stroke="var(--accent)", w=2.2))
o.append(circle(PX(tc), PY(VJ), 4))
o.append(text(PX(tc) + 2, PY(VJ) + 18, "17.6 V", 10.5, anchor="middle", fill="var(--hi)"))
for tv in range(0, 13, 2):
    o.append(line(PX(tv), PY(0), PX(tv), PY(0) + 3, w=1))
    o.append(text(PX(tv), PY(0) + 14, str(tv), 10, fill="var(--muted)"))
o.append(text(PX(12) + 4, PY(0) + 28, "t (μs)", 10, anchor="end", fill="var(--muted)"))
o.append(text(450, 372, "junction, from line 1: " + sub("Γ", "12") + " = −0.2, " + sub("τ", "12") + " = 0.8", 11, anchor="start", fill="var(--muted)"))
o.append(text(450, 390, "junction, from line 2: " + sub("Γ", "21") + " = +0.2, " + sub("τ", "21") + " = 1.2", 11, anchor="start", fill="var(--muted)"))
o.append("</svg>")
figure("two-line-junction-diagram", "".join(o),
       "<strong>The variant's bounce diagram across both lines (left) and the junction voltage (right).</strong> "
       "Line 1 (0–150 m) takes 1 μs, line 2 (150–600 m) takes 3 μs. The matched generator absorbs the waves that "
       "return to z = 0. The junction steps to 8 V at 1 μs and to 17.6 V at 7 μs; the next change comes at 13 μs. "
       "The record on the right comes from a time-stepping simulation of the circuit.")
finish()
