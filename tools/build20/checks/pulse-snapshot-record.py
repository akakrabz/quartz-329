#!/usr/bin/env python3
"""Check for content/prairielearn/4-transmission-lines/pulse-snapshot-record.md (seed 5939).

Runs generate() as tools/render_question.py does, then recomputes every answer by two routes of my own:
1. the closed-form copies tau_g f_i(t - z/v) and tau_g Gamma_L f_i(t + z/v - 2T) with coefficients from the formulas;
2. an exact time-stepping of the circuit with the triangular source (_tl4_helpers.moc_cascade: circuit laws at the
   ends, no coefficient used), sampled on a 25 ns grid on which every asked point and time is a node.
The snapshot MC is decided by measuring the simulated snapshot (support, peak position, peak value); every statement
in the (e) pool is re-decided by a simulation (several modified circuits) where it can be.
Writes the page's figures to figs/.
"""
import sys
from fractions import Fraction as Fr

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from _tl4_helpers import (check, check_bool, circle, figure, finish, line, load, moc_cascade, poly, shown, sub,  # noqa: E402
                          svg_open, text)

NAME, SEED = "transmission-lines/pulse-snapshot-record", 5939
p, ca = load(NAME, SEED)
Z0, v, ell, T, w, A, tp = p["Z0"], p["v"], p["ell"], p["T"], p["w"], p["A"], p["tp"]
Rg = p["Rg"]
RL = None if p["RL"] < 0 else p["RL"]
t0, t1, z1, zp = float(p["t0_s"]), float(p["t1_s"]), float(p["z1_s"]), float(p["zp_s"])
assert not p["rect"] and p["reg"] == "echo" and p["lk"] == "res"
print(f"params: Rg = {Rg}, Z0 = {Z0}, v = {v} m/us, l = {ell} m, RL = {RL}; triangle {A} V peaking at {tp} us, "
      f"width {w} us; t0 = {t0}, (z1, t1) = ({z1}, {t1}), zp = {zp}")


def fi(t):
    t = np.asarray(t, float)
    up = A * t / tp
    down = A * (w - t) / (w - tp)
    return np.where((t > 0) & (t < w), np.where(t <= tp, up, down), 0.0)


# ---------------------------------------------------------------- route 1: closed-form copies
tg = Fr(Z0) / (Fr(Rg) + Z0)
Gg = (Fr(Rg) - Z0) / (Fr(Rg) + Z0)
GL = (Fr(RL) - Z0) / (Fr(RL) + Z0)
Tl = ell / v
print(f"T = {Tl} us, tau_g = {tg}, Gamma_g = {Gg}, Gamma_L = {GL}; launched peak {float(tg)*A:.4g} V, "
      f"echo peak {float(tg*GL)*A:.4g} V, re-launched peak {float(tg*GL*Gg)*A:.4g} V")
check_bool("T = l/v", abs(Tl - T) < 1e-12)


def V_cf(z, t):
    return float(tg) * fi(t - z / v) + float(tg * GL) * fi(t + z / v - 2 * T)


def I_cf(z, t):
    return (float(tg) * fi(t - z / v) - float(tg * GL) * fi(t + z / v - 2 * T)) / Z0


# ---------------------------------------------------------------- route 2: time-stepping, no coefficients
dt = 0.025                                  # us; one cell = v dt = 5 m
N = int(round(T / dt))
nsteps = int(round(16 / dt))
hV, hI = moc_cascade([Z0], [N], Rg, RL, lambda n: float(fi(n * dt)), nsteps)
node = lambda z: int(round(z / (v * dt)))
step = lambda t: int(round(t / dt))
zs = np.arange(N + 1) * v * dt

# (b) and (d)
Vb, Ib = hV[step(t1), 0, node(z1)], hI[step(t1), 0, node(z1)] * 1000
print(f"(b),(d) at z1 = {z1} m, t1 = {t1} us: simulation V = {Vb:.6g} V, I = {Ib:.6g} mA; "
      f"closed form V = {V_cf(z1, t1):.6g}, I = {I_cf(z1, t1)*1000:.6g} mA; "
      f"forward copy {float(tg)*fi(t1 - z1/v):.4g} V, echo {float(tg*GL)*fi(t1 + z1/v - 2*T):.4g} V")
check("(b) V(z1, t1) [V]", Vb, ca["Vov"], atol=float(p["atolV"]))
check("(d) I(z1, t1) [mA]", Ib, ca["Iov"], atol=float(p["atolI"]))
check_bool("(b),(d) closed form agrees with the simulation",
           abs(Vb - V_cf(z1, t1)) < 1e-9 and abs(Ib - I_cf(z1, t1) * 1000) < 1e-9)

# (c) time of the echo's peak at the probe: maximum of the record in the echo's window
rec = hV[:, 0, node(zp)]
win = (np.arange(nsteps + 1) * dt > 2 * T - zp / v - 0.5) & (np.arange(nsteps + 1) * dt < 2 * T - zp / v + w + 0.5)
tpk = np.arange(nsteps + 1)[win][np.argmax(rec[win])] * dt
print(f"(c) record at z_p = {zp} m: echo window max {rec[win].max():.4g} V at t = {tpk:.4g} us "
      f"(closed form 2T - z_p/v + t_peak = {2*T - zp/v + tp:.4g})")
check("(c) t of the echo peak at z_p [us]", tpk, ca["tpk"], atol=1e-3)

# (a) the snapshot at t0, measured
snap = hV[step(t0), 0, :]
nz = np.nonzero(np.abs(snap) > 1e-12)[0]
za, zb = zs[nz[0]] - v * dt, zs[nz[-1]] + v * dt          # open support (the end nodes are zero)
zpk, vpk = zs[np.argmax(np.abs(snap))], snap[np.argmax(np.abs(snap))]
print(f"(a) snapshot at t0 = {t0} us: nonzero on {za:g} < z < {zb:g} m, peak {vpk:.4g} V at z = {zpk:g} m "
      f"(a single pulse: {np.all(np.diff(nz) == 1)})")
for c in p["snap"]:
    match = (c["val"] is not None and abs(c["val"] - vpk) < 1e-9 and abs(c["za"] - za) < 1e-6
             and abs(c["zb"] - zb) < 1e-6 and abs(c["zpk"] - zpk) < 1e-6)
    check_bool(f"(a) option '{c['id']}' (peak {c['val']} V at {c['zpk']} m, {c['za']}-{c['zb']} m) -> {match}",
               match == (c["correct"] == "true"))

# ---------------------------------------------------------------- (e) statement pool, re-decided
def echo_record(z, hv=hV):
    r = hv[:, 0, node(z)]
    tt = np.arange(len(r)) * dt
    m = (tt > 2 * T - z / v - 0.1) & (tt < 2 * T - z / v + w + 0.1)
    return tt[m], r[m]


tt_e, r_e = echo_record(zp)
rise = tt_e[np.argmax(r_e)] - tt_e[np.nonzero(r_e > 1e-12)[0][0] - 1]
fall = tt_e[np.nonzero(r_e > 1e-12)[0][-1] + 1] - tt_e[np.argmax(r_e)]
probe_order = abs(rise - tp) < 1e-9 and abs(fall - (w - tp)) < 1e-9         # same order as f_i
snap3 = hV[step(3.0), 0, :]                                               # forward pulse alone at 3 us
nz3 = np.nonzero(snap3 > 1e-12)[0]
pk3 = zs[np.argmax(snap3)]
snap_fwd_reversed = (zs[nz3[-1]] + v * dt - pk3) < (pk3 - zs[nz3[0]] + v * dt)  # peak nearer the right (front) edge
snap_echo_reversed = (zb - zpk) < (zpk - za)
len_inc = (zs[nz3[-1]] - zs[nz3[0]]) + 2 * v * dt
len_echo = zb - za
Iecho = hI[step(t0), 0, :]
echoI_opposite = np.allclose(Iecho[nz], -snap[nz] / Z0)
load_ohm = np.allclose(hV[:, 0, N], RL * hI[:, 0, N])
ratio_overlap = Vb / (Ib / 1000)
relaunch = np.max(np.abs(hV[step(2 * T + w + 0.5), 0, :]))     # anything left on the line once the echo has reached z = 0?
hVm, _ = moc_cascade([Z0], [N], Rg, Z0, lambda n: float(fi(n * dt)), nsteps)
matched_no_echo = np.max(np.abs(hVm[step(2 * T - 0.5):step(2 * T + 2), 0, :])) < 1e-12
hV2, _ = moc_cascade([Z0], [N], Rg, RL, lambda n: 2 * float(fi(n * dt)), nsteps)
ratio1 = hV[step(t0), 0, node(zpk)] / hV[step(T * 0.5 + tp), 0, node(v * T * 0.5)]
ratio2 = hV2[step(t0), 0, node(zpk)] / hV2[step(T * 0.5 + tp), 0, node(v * T * 0.5)]
t_near_gen = echo_record(300.0)[0][np.argmax(echo_record(300.0)[1])]
print(f"(e) echo record at z_p: rise {rise:.3g} us, fall {fall:.3g} us; forward snapshot at 3 us peaks {pk3:g} m "
      f"on {zs[nz3[0]]-v*dt:g}-{zs[nz3[-1]]+v*dt:g} m; lengths incident {len_inc:g} m, echo {len_echo:g} m; "
      f"V/I in the overlap = {ratio_overlap:.4g} ohm; max |V| at 2T + w + 0.5 us = {relaunch:.4g} V; "
      f"echo/incident peak ratio {ratio1:.4g} (x1 source) vs {ratio2:.4g} (x2 source); "
      f"echo peak reaches 300 m at {t_near_gen:.4g} us vs {zp:g} m at {tpk:.4g} us")
mine = {
    "probe_order": probe_order,
    "probe_rev": not probe_order,
    "snap_fwd": snap_fwd_reversed,
    "snap_echo": snap_echo_reversed,
    "length": abs(len_inc - len_echo) < 1e-9,
    "shrink": abs(len_echo - abs(float(GL)) * len_inc) < 1e-9,
    "overlapZ0": abs(ratio_overlap - Z0) < 1e-6,
    "load_ohm": load_ohm,
    "echoI": echoI_opposite,
    "echoI_same": not echoI_opposite,
    "absorbed": relaunch < 1e-12,
    "matched_load": matched_no_echo,
    "amp_GL": abs(ratio2 - 2 * ratio1) < 1e-9,
    "closer": t_near_gen > tpk,
}
for f in p["facts"]:
    check_bool(f"(e) pool '{f['id']}' is {mine[f['id']]}", mine[f["id"]] == (f["correct"] == "true"))
sh = shown(NAME, SEED)
if sh:
    fid = {f["text"]: f["id"] for f in p["facts"]}
    for key, corr, txt in sh["facts_ans"]:
        print(f"   shown (e)({key}) {'TRUE ' if corr else 'false'} {txt}")
    check_bool("(e) shown options: my verdicts agree", all(mine[fid[t]] == c for _, c, t in sh["facts_ans"]))
    for key, corr, txt in sh["snap_ans"]:
        print(f"   shown (a)({key}) {'*' if corr else ' '} {txt}")

# ---------------------------------------------------------------- figures
# 1. bounce diagram with the pulse drawn as bands
W, H = 640, 400
o = [svg_open(W, H, "Bounce diagram of the pulse with the cuts used in the question")]
X0, X1, Y0 = 70, 420, 50
MX = lambda z: X0 + (X1 - X0) * z / ell
MY = lambda t: Y0 + 23.5 * t
o.append(text(20, 20, "Bounce diagram: each band is one copy of the 1 μs pulse", 12.5, anchor="start", weight=600))
o.append(line(X0, Y0, X1 + 26, Y0, arrow=True)); o.append(text(X1 + 30, Y0 + 4, "z", 12.5, anchor="start", math=True))
o.append(line(X0, Y0, X0, MY(14.6), arrow=True)); o.append(text(X0, MY(14.6) + 15, "t", 12.5, math=True))
o.append(line(X1, Y0, X1, MY(14.2), dash="3 3", opacity=0.6))
o.append(text(X0, Y0 - 8, "0", 11)); o.append(text(X1, Y0 - 8, "1200 m", 11))
for k in (3, 6, 9, 12):
    o.append(line(X0 - 3, MY(k), X0, MY(k), w=1))
    o.append(text(X0 - 7, MY(k) + 4, f"{k} μs", 10.5, anchor="end", fill="var(--muted)"))
bands = [(0, ell, 0, "var(--accent)", f"{float(tg)*A:g} V peak (×τ" + sub("", "g") + ")"),
         (ell, 0, T, "var(--accent2)", f"echo: {float(tg*GL)*A:g} V peak"),
         (0, ell * (14.2 - 2 * T) / T, 2 * T, "var(--accent)", f"{float(tg*GL*Gg)*A:.3g} V peak")]
for za_, zb_, ts, col, lab in bands:
    dur = abs(zb_ - za_) / v
    pts = [(MX(za_), MY(ts)), (MX(zb_), MY(ts + dur)), (MX(zb_), MY(ts + dur + w)), (MX(za_), MY(ts + w))]
    o.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{col}" fill-opacity="0.25" '
             f'stroke="{col}" stroke-width="1.4"/>')
o.append(text(MX(330), MY(1.2) - 4, "launched: 4 V peak", 11, anchor="start", fill="var(--accent)", weight=600))
o.append(text(MX(780), MY(10.5), "echo ×Γ" + sub("", "L") + ": 2 V peak", 11, anchor="start", fill="var(--accent2)", weight=600))
o.append(text(MX(330), MY(13.3), "re-launched ×Γ" + sub("", "g") + ": 0.667 V peak", 11, anchor="start", fill="var(--accent)", weight=600))
o.append(text(X1 + 6, MY(T) - 2, "T = 6 μs", 10.5, anchor="start", fill="var(--muted)"))
o.append(text(X0 - 7, MY(2 * T) + 16, "2T", 10.5, anchor="end", fill="var(--muted)"))
# cuts
o.append(line(X0, MY(t0), X1, MY(t0), stroke="var(--hi)", dash="5 4", w=1.4))
o.append(text(X1 + 6, MY(t0) + 4, sub("t", "0") + " = 9 μs (a)", 11, anchor="start", fill="var(--hi)"))
o.append(line(MX(zp), Y0, MX(zp), MY(14.2), stroke="var(--muted)", dash="2 3", w=1.3))
o.append(text(MX(zp), Y0 - 8, sub("z", "p") + " = 600 m (c)", 11, fill="var(--muted)"))
o.append(circle(MX(z1), MY(t1), 4.2))
o.append(line(MX(z1) + 4, MY(t1) + 3, X1 + 10, MY(7.4), stroke="var(--hi)", w=1))
o.append(text(X1 + 12, MY(7.4) + 4, "(" + sub("z", "1") + ", " + sub("t", "1") + ") (b, d)", 11, anchor="start", fill="var(--hi)"))
o.append(circle(MX(zp), MY(tpk), 4.2, fill="var(--muted)"))
o.append(line(MX(zp) + 3, MY(tpk) + 4, MX(640), MY(10.45), stroke="var(--muted)", w=1))
o.append(text(MX(645), MY(10.6) + 6, "9.25 μs", 10.5, anchor="start", fill="var(--muted)"))
o.append(text(470, 300, "Γ" + sub("", "g") + " = 1/3", 11, anchor="start", fill="var(--muted)"))
o.append(text(470, 316, "Γ" + sub("", "L") + " = 1/2", 11, anchor="start", fill="var(--muted)"))
o.append(text(470, 332, "τ" + sub("", "g") + " = 1/3", 11, anchor="start", fill="var(--muted)"))
o.append("</svg>")
figure("pulse-snapshot-record-bounce", "".join(o),
       "<strong>The variant's bounce diagram with the pulse drawn as bands.</strong> Each band is one copy of the "
       "1 μs pulse, 200 m long on the line. The horizontal cut at t<sub>0</sub> = 9 μs meets only the echo; the "
       "point (z<sub>1</sub>, t<sub>1</sub>) lies where the launched band and the echo band overlap near the load; "
       "the vertical cut at z<sub>p</sub> = 600 m meets the echo between 9 and 10 μs.")

# 2. the three readings: snapshot at t0, snapshot near the load at t1, record at z_p
W, H = 640, 470
o = [svg_open(W, H, "Snapshots and probe record for the variant")]


def axes(X0, X1, Yb, Yt, x0, x1, ymin, ymax, xt, yt, xlab, title):
    MX = lambda x: X0 + (X1 - X0) * (x - x0) / (x1 - x0)
    MY = lambda y: Yb - (Yb - Yt) * (y - ymin) / (ymax - ymin)
    o.append(text(X0, Yt - 12, title, 12, anchor="start", weight=600))
    o.append(line(X0, MY(0), X1 + 10, MY(0), arrow=True))
    o.append(line(X0, Yb, X0, Yt - 4, arrow=True))
    for x in xt:
        o.append(line(MX(x), MY(0), MX(x), MY(0) + 3, w=1))
        o.append(text(MX(x), MY(0) + 14, f"{x:g}", 10, fill="var(--muted)"))
    for y in yt:
        o.append(line(X0 - 3, MY(y), X0, MY(y), w=1))
        o.append(text(X0 - 6, MY(y) + 4, f"{y:g}", 10, anchor="end", fill="var(--muted)"))
    o.append(text(X1 + 14, MY(0) + 4, xlab, 10, anchor="start", fill="var(--muted)"))
    return MX, MY


MX, MY = axes(60, 560, 120, 40, 0, 1200, 0, 4.2, range(0, 1201, 200), (0, 2, 4), "z (m)",
              "V(z, 9 μs): the echo alone")
o.append(poly([MX(z) for z in zs], [MY(x) for x in snap], stroke="var(--accent2)", w=2.2))
o.append(circle(MX(zpk), MY(vpk), 3.6))
o.append(text(MX(zpk), MY(vpk) - 8, "2 V at 650 m", 10.5, fill="var(--hi)"))
o.append(line(MX(780), MY(3.2), MX(700), MY(3.2), stroke="var(--accent2)", w=1.6, arrow=True))
o.append(text(MX(790), MY(3.2) + 4, "travels toward z = 0", 10.5, anchor="start", fill="var(--accent2)"))
MX, MY = axes(60, 560, 270, 175, 900, 1200, -0.2, 4.2, range(900, 1201, 50), (0, 2, 4), "z (m)",
              "V(z, 6.5 μs) near the load: launched copy + echo")
zz = np.linspace(900, 1200, 601)
fc = float(tg) * fi(t1 - zz / v)
ec = float(tg * GL) * fi(t1 + zz / v - 2 * T)
o.append(poly([MX(z) for z in zz], [MY(x) for x in fc], stroke="var(--accent)", w=1.6, opacity=0.8))
o.append(poly([MX(z) for z in zz], [MY(x) for x in ec], stroke="var(--accent2)", w=1.6, opacity=0.8))
sim = hV[step(t1), 0, node(900):]
o.append(poly([MX(z) for z in zs[node(900):]], [MY(x) for x in sim], stroke="currentColor", w=2.4))
o.append(circle(MX(z1), MY(Vb), 3.8))
o.append(text(MX(z1) - 6, MY(Vb) - 7, "3.33 V", 10.5, anchor="end", fill="var(--hi)"))
o.append(line(MX(905), 200, MX(925), 200, stroke="var(--accent)", w=1.6))
o.append(text(MX(930), 204, "launched copy", 10.5, anchor="start"))
o.append(line(MX(905), 216, MX(925), 216, stroke="var(--accent2)", w=1.6))
o.append(text(MX(930), 220, "echo", 10.5, anchor="start"))
o.append(line(MX(905), 232, MX(925), 232, stroke="currentColor", w=2.4))
o.append(text(MX(930), 236, "total V", 10.5, anchor="start"))
MX, MY = axes(60, 560, 420, 330, 0, 16, 0, 4.2, range(0, 17, 2), (0, 2, 4), "t (μs)",
              "V(600 m, t): what a probe records")
tt = np.arange(nsteps + 1) * dt
o.append(poly([MX(t) for t in tt], [MY(x) for x in rec], stroke="var(--accent)", w=2.2))
o.append(circle(MX(tpk), MY(rec[step(tpk)]), 3.8))
o.append(text(MX(tpk) + 6, MY(rec[step(tpk)]) - 6, "echo peak at 9.25 μs", 10.5, anchor="start", fill="var(--hi)"))
o.append(text(MX(3.6) + 6, MY(4) + 2, "launched copy, 3–4 μs", 10.5, anchor="start", fill="var(--accent)"))
o.append(text(MX(15.3), MY(0.67) - 8, "re-launched, from 15 μs", 10.5, anchor="end", fill="var(--accent)"))
o.append("</svg>")
figure("pulse-snapshot-record-plots", "".join(o),
       "<strong>The three cuts, computed by a time-stepping simulation of the circuit.</strong> Top: the snapshot "
       "for (a); the echo's steep side (the part sent first) is on the generator side. Middle: at t<sub>1</sub> = 6.5 μs "
       "the first half of the pulse has reflected; launched copy and echo overlap and add. Bottom: the record at "
       "z<sub>p</sub>; every copy arrives in source order, steep side first.")
finish()
