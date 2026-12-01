#!/usr/bin/env python3
"""Build 15: every formula, example and inked result taken from the slide decks of Lectures 31-34
(Lect31-Short_Open_Stub, Lect32-Microwave Resonator, Lect33-Half_Quarter Wave Transformers,
Lect34-Line termination) and used on the four lecture pages, recomputed.

numpy only.  Independent routes used beside the closed forms:
  - finite differences of the phasor telegrapher's equations,
  - eigenfrequencies of a discretized (lumped LC ladder) line for the resonance conditions,
  - tlsim.py (time-domain line simulator of build 14: Kirchhoff at the nodes, no Gamma, no phasors),
  - a small time-stepping of the series R-C-stub circuit of Lecture 32, Example 2,
  - ABCD (chain) matrices for the transformer examples.
Lines marked SLIP document a slip on a slide or in its ink: the slide's value is shown to disagree
with the recomputed one (the page gives the recomputed value; the slip is on the errata page).
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "build14", "checks")))
from tlsim import simulate

pi = np.pi; c = 3e8; n = dict(p=0, f=0, s=0)


def chk(label, mine, want, tol=1e-6, atol=1e-9):
    ok = np.allclose(np.asarray(mine, complex), np.asarray(want, complex), rtol=tol, atol=atol)
    n["p" if ok else "f"] += 1
    a = np.asarray(mine); a = a.astype(complex) if np.iscomplexobj(a) else a.astype(float)
    print(("PASS " if ok else "FAIL ") + f"{label}: {np.round(a, 4)}")


def slip(label, slide, correct, tol=1e-3):
    """a documented slip: the slide's value must differ from the recomputed one"""
    differs = not np.allclose(np.asarray(slide, complex), np.asarray(correct, complex), rtol=tol, atol=1e-9)
    n["s" if differs else "f"] += 1
    print(("SLIP " if differs else "FAIL ") + f"{label}: slide {np.round(np.asarray(slide, complex), 4)} vs recomputed {np.round(np.asarray(correct, complex), 4)}")


def phasor(t, y, w, periods=3):
    T = 2 * pi / w; m = t > t[-1] - periods * T; dt = t[1] - t[0]
    return 2 * np.sum(y[m] * np.exp(-1j * w * t[m])) * dt / (periods * T)


def gam(z): return (z - 1) / (z + 1)
def zof(g): return (1 + g) / (1 - g)
def zline(ZL, Z0, bl): return Z0 * (ZL + 1j * Z0 * np.tan(bl)) / (Z0 + 1j * ZL * np.tan(bl))
def abcd(Z0, bl): return np.array([[np.cos(bl), 1j * Z0 * np.sin(bl)], [1j * np.sin(bl) / Z0, np.cos(bl)]])


# =====================================================================================================
print("== Lecture 31, slides 2-3: phasors on the line, measured from the load")
Z0, v = 50.0, 2e8; L_, C_ = Z0 / v, 1 / (Z0 * v); w = 2 * pi * 100e6; beta = w / v
chk("beta = w sqrt(LC) = w/v [rad/m]; Z0 = sqrt(L/C) [ohm]", [w * np.sqrt(L_ * C_), np.sqrt(L_ / C_)], [beta, Z0])
Vp, Vm = 0.7 + 0.2j, -0.3 + 0.5j
V = lambda d: Vp * np.exp(1j * beta * d) + Vm * np.exp(-1j * beta * d)
I = lambda d: (Vp * np.exp(1j * beta * d) - Vm * np.exp(-1j * beta * d)) / Z0
h = 1e-6; d0 = 0.37                      # z = -d, so d/dz = -d/dd
chk("dV/dz = -L (jw I) and dI/dz = -C (jw V) for V(d), I(d) of slide 3 (ratio lhs/rhs)",
    [-(V(d0 + h) - V(d0 - h)) / (2 * h) / (-L_ * 1j * w * I(d0)), -(I(d0 + h) - I(d0 - h)) / (2 * h) / (-C_ * 1j * w * V(d0))], [1, 1], tol=1e-6)

print("== Lecture 31, slides 4-6: short-circuited line")
Vp = 1.3 * np.exp(1j * 0.4); th = 0.4; Y0 = 1 / Z0
for d in (0.11, 0.6, 1.7):
    Vs = Vp * (np.exp(1j * beta * d) - np.exp(-1j * beta * d)); Is = Vp / Z0 * (np.exp(1j * beta * d) + np.exp(-1j * beta * d))
    chk(f" d = {d}: V = 2j V+ sin(bd), I = 2 Y0 V+ cos(bd), Z(d) = j Z0 tan(bd)", [Vs, Is, Vs / Is], [2j * Vp * np.sin(beta * d), 2 * Y0 * Vp * np.cos(beta * d), 1j * Z0 * np.tan(beta * d)])
t = np.linspace(0, 2e-8, 7); d = 0.6
Vt = np.real(2j * Vp * np.sin(beta * d) * np.exp(1j * w * t)); It = np.real(2 * Y0 * Vp * np.cos(beta * d) * np.exp(1j * w * t))
chk(" V(d,t) = -2|V+| sin(bd) sin(wt+th)", Vt, -2 * abs(Vp) * np.sin(beta * d) * np.sin(w * t + th))
chk(" I(d,t) = 2 Y0 |V+| cos(bd) cos(wt+th)", It, 2 * Y0 * abs(Vp) * np.cos(beta * d) * np.cos(w * t + th))
chk(" P(d,t) = V I = -Y0 |V+|^2 sin(2bd) sin(2(wt+th))", Vt * It, -Y0 * abs(Vp) ** 2 * np.sin(2 * beta * d) * np.sin(2 * (w * t + th)))
tt = np.linspace(0, 2 * pi / w, 2001)[:-1]
chk(" time average of P over a period = 0; V(0,t) = 0 for all t",
    [np.mean(np.real(2j * Vp * np.sin(beta * d) * np.exp(1j * w * tt)) * np.real(2 * Y0 * Vp * np.cos(beta * d) * np.exp(1j * w * tt))), np.abs(np.real(2j * Vp * np.sin(0) * np.exp(1j * w * tt))).max()], [0, 0], atol=1e-9)

print("== Lecture 31, slides 7-8: open-circuited line")
for d in (0.11, 0.6, 1.7):
    Vo = Vp * (np.exp(1j * beta * d) + np.exp(-1j * beta * d)); Io = Vp / Z0 * (np.exp(1j * beta * d) - np.exp(-1j * beta * d))
    chk(f" d = {d}: V = 2 V+ cos(bd), I = 2j Y0 V+ sin(bd), Y(d) = j Y0 tan(bd)", [Vo, Io, Io / Vo], [2 * Vp * np.cos(beta * d), 2j * Y0 * Vp * np.sin(beta * d), 1j * Y0 * np.tan(beta * d)])
d = 0.6
Vt = np.real(2 * Vp * np.cos(beta * d) * np.exp(1j * w * t)); It = np.real(2j * Y0 * Vp * np.sin(beta * d) * np.exp(1j * w * t))
chk(" V(d,t) = 2|V+| cos(bd) cos(wt+th)", Vt, 2 * abs(Vp) * np.cos(beta * d) * np.cos(w * t + th))
chk(" I(d,t) = -2 Y0 |V+| sin(bd) sin(wt+th)   (minus sign)", It, -2 * Y0 * abs(Vp) * np.sin(beta * d) * np.sin(w * t + th))
slip(" slide 8 prints I(d,t) = +2 Y0 |V+| sin(bd) sin(wt+th)", 2 * Y0 * abs(Vp) * np.sin(beta * d) * np.sin(w * t + th), It)
slip(" slide 7 prints V = V+(e^{jbd} + e^{jbd}) (both exponents +): that is 2 V+ e^{jbd}, not 2 V+ cos(bd)", 2 * Vp * np.exp(1j * beta * d), 2 * Vp * np.cos(beta * d))
lam = 2 * pi / beta
chk(" a quarter wave further (slide 16): Z of the shorted line at d + lam/4 = Z of the open line at d (= 1/Y)", 1j * Z0 * np.tan(beta * (d + lam / 4)), 1 / (1j * Y0 * np.tan(beta * d)))

print("== Lecture 31, slides 11-14: resonance conditions; eigenfrequencies of a discretized line")
def ladder_freqs(left, right, N=1500, l=3.0, v=2e8, Z0=50.0):
    """lowest eigenfrequencies of an N-cell staggered LC ladder (voltages at nodes, currents on branches).
    left/right: 'open' (I = 0 there) or 'short' (V = 0 there)."""
    dz = l / N; Lc, Cc = (Z0 / v) * dz, dz / (Z0 * v)
    # unknown node voltages; an open end keeps its node with a half-cell capacitor, a short end removes it
    idx = list(range(N + 1))
    if left == "short": idx = idx[1:]
    if right == "short": idx = idx[:-1]
    m = len(idx); pos = {k: i for i, k in enumerate(idx)}
    Cn = np.full(N + 1, Cc); Cn[0] = Cn[-1] = Cc / 2
    A = np.zeros((m, m))
    for b in range(N):                       # branch b joins nodes b and b+1 with inductance Lc
        for p, q in ((b, b + 1), (b + 1, b)):
            if p in pos:
                A[pos[p], pos[p]] += 1 / (Lc * Cn[p])
                if q in pos: A[pos[p], pos[q]] -= 1 / (Lc * Cn[p])
    ev = np.sort(np.real(np.linalg.eigvals(A)))          # eigenvalues are omega^2 (one zero for open-open: DC)
    f = np.sqrt(np.clip(ev, 0, None)) / (2 * pi)
    return f[f > 1e3][:3]
l, vv = 3.0, 2e8
chk(" open-short: (2n+1) v/4l, n = 0,1,2 [MHz] (ladder eigenfrequencies)", ladder_freqs("open", "short", N=400) / 1e6, [(2 * k + 1) * vv / (4 * l) / 1e6 for k in range(3)], tol=2e-4)
chk(" open-open: n v/2l, n = 1,2,3 [MHz]", ladder_freqs("open", "open", N=400) / 1e6, [k * vv / (2 * l) / 1e6 for k in (1, 2, 3)], tol=2e-4)
chk(" short-short: n v/2l, n = 1,2,3 [MHz]", ladder_freqs("short", "short", N=400) / 1e6, [k * vv / (2 * l) / 1e6 for k in (1, 2, 3)], tol=2e-4)
chk(" open-short from slides 4 and 7: short at d = 0 gives I ~ cos(bd); I(l) = 0 at l = lam/4, 3lam/4, 5lam/4", np.cos(2 * pi * np.array([0.25, 0.75, 1.25])), [0, 0, 0], atol=1e-12)
chk(" open-open: open at d = 0 gives I ~ sin(bd); I(l) = 0 at l = lam/2, lam, 3lam/2; short-short: V ~ sin(bd) likewise", np.sin(2 * pi * np.array([0.5, 1.0, 1.5])), [0, 0, 0], atol=1e-12)

print("== Lecture 31, slide 12 (example, ink): lambda_n = 4l/(2n+1), f_n = (2n+1) vp/4l")
l, vp = 0.75, 2e8                              # this site's numbers for the three patterns
lams = [4 * l / (2 * k + 1) for k in range(3)]
chk(" (a) l = lam/4, (b) l = 3 lam/4, (c) l = 5 lam/4: lam = 4l, 4l/3, 4l/5 [m] for l = 0.75 m", lams, [3.0, 1.0, 0.6])
chk(" f = vp/lam = vp/4l, 3vp/4l, 5vp/4l [MHz] for vp = 2e8 m/s", [vp / x / 1e6 for x in lams], [200 / 3, 200, 1000 / 3])
chk(" pattern check: quarter cycles of |V| ~ |sin(bd)| on the line = 1, 3, 5", [2 * l / (x / 2) for x in lams], [1, 3, 5])

# =====================================================================================================
print("== Lecture 32, slides 2-4: input impedance of a shorted stub")
Z0 = 50.0
chk(" sign of X = Z0 tan(bl): inductive at bl = 1.0 (< pi/2), capacitive at bl = 2.0", [np.tan(1.0) > 0, np.tan(2.0) < 0], [1, 1])
chk(" Zin = 0 at bl = n pi (l = even lam/4); 1/Zin = 0 at bl = (n + 1/2) pi (l = odd lam/4)",
    [abs(1j * Z0 * np.tan(pi)), abs(1j * Z0 * np.tan(2 * pi)), abs(1 / (1j * Z0 * np.tan(pi / 2))), abs(1 / (1j * Z0 * np.tan(3 * pi / 2)))], [0, 0, 0, 0], atol=1e-12)
chk(" ink: bl = (2 pi/lam)(lam/4) = pi/2", 2 * pi / 1.0 * 0.25, pi / 2)

print("== Lecture 32, slide 5 (example): locating a short with a tunable generator and an ammeter")
v, f1 = 2e8, 2.5e6                              # this site's numbers
l = v / (4 * f1)
chk(" first current null at f1 = 2.5 MHz, v = 2e8 m/s: l = lam/4 = v/4f1 [m]; next nulls [MHz]; spacing v/2l [MHz]",
    [l, 3 * v / (4 * l) / 1e6, 5 * v / (4 * l) / 1e6, v / (2 * l) / 1e6], [20, 7.5, 12.5, 5])
Iin = lambda f, Vs=1.0, Rs=5.0: Vs / (Rs + 1j * 50 * np.tan(2 * pi * f * l / v))
chk(" |I_in| at f1, 3 f1 (-> 0) and at 2 f1 (= Vs/Rs, the short seen again)", [abs(Iin(f1 * (1 + 1e-10))), abs(Iin(3 * f1 * (1 + 1e-10))), abs(Iin(2 * f1))], [0, 0, 0.2], atol=1e-6)
T = l / v; dt = T / 50                          # independent: tlsim, 1 V source behind 5 ohm into the shorted 50 ohm line
for fq, want in ((f1, 0.0), (2 * f1, 0.2)):
    r = simulate([(50.0, T)], 5.0, 0.0, lambda t: np.cos(2 * pi * fq * t), 100 / fq, dt)
    chk(f"  tlsim at {fq/1e6:.1f} MHz: |I_in| [A]", abs(phasor(r["t"], r["Inode"][0], 2 * pi * fq)), want, tol=2e-2, atol=3e-3)
chk(" time-domain reflectometry on the same fault: echo delay 2l/v [us]", 2 * l / v * 1e6, 0.2)

print("== Lecture 32, slide 6 (three inked copies): reading the Smith chart")
for z, G in ((0.5 + 0.5j, None), (1 + 0.5j, None), (1 + 1j, None), (0.5 - 1j, None)):
    g = gam(z)
    chk(f" z = {z}: on circle r (centre r/(1+r), radius 1/(1+r)) and on arc x (centre 1 + j/x, radius 1/|x|)",
        [abs(g - z.real / (1 + z.real)), abs(g - (1 + 1j / z.imag))], [1 / (1 + z.real), 1 / abs(z.imag)])
g = gam(1.6 + 1.2j)
chk(" z = 1.6 + j1.2: |Gamma|, angle [deg]", [abs(g), np.degrees(np.angle(g))], [0.4685, 38.66], tol=1e-3)
chk(" ink reads |Gamma| = 0.46 and 40 deg: within chart-reading accuracy (0.02, 2 deg)", [abs(abs(g) - 0.46) < 0.02, abs(np.degrees(np.angle(g)) - 40) < 2], [1, 1])
gL = -1 + 0j                                    # shorted line
turn = lambda g, frac: g * np.exp(-1j * 4 * pi * frac)
chk(" shorted line: Gamma(lam/8), Gamma(lam/4), Gamma(3lam/8), Gamma(lam/2)", [turn(gL, 0.125), turn(gL, 0.25), turn(gL, 0.375), turn(gL, 0.5)], [1j, 1, -1j, -1])
chk(" z(lam/8) = +j1, 1/z(lam/4) = 0 (open), z(3lam/8) = -j1, z(lam/2) = 0", [zof(turn(gL, 0.125)), 1 / zof(turn(gL, 0.25) * (1 - 1e-12)), zof(turn(gL, 0.375)), zof(turn(gL, 0.5))], [1j, 0, -1j, 0], atol=1e-9)
chk(" rotation: lam/2 is a full turn (360 deg), lam/4 half a turn, d = 0.2 lam is 144 deg", [np.degrees(4 * pi * 0.5), np.degrees(4 * pi * 0.25), np.degrees(4 * pi * 0.2)], [360, 180, 144])
chk(" toward the generator the angle of Gamma decreases (clockwise): d(angle)/dd = -2 beta", (np.angle(turn(0.5 * np.exp(0.3j), 0.01)) - 0.3) / 0.01, -4 * pi)

print("== Lecture 32, slides 7-9: open stub")
for bl in (0.4, 1.2, 2.3):
    chk(f" bl = {bl}: Yin = j Y0 tan(bl) equals 1/Z(l) from the general line formula with ZL -> infinity", 1j / Z0 * np.tan(bl), 1 / zline(1e15, Z0, bl), tol=1e-6)
chk(" sign of B = Y0 tan(bl): capacitive (B > 0) below pi/2, inductive (B < 0) above", [np.tan(1.0) > 0, np.tan(2.0) < 0], [1, 1])

print("== Lecture 32, slide 10: y(d) = z(d +- lam/4)")
gL = gam((37 - 64j) / 50)
for dfr in (0.07, 0.31):
    chk(f" d = {dfr} lam: z(d + lam/4), z(d - lam/4) and 1/z(d)", [zof(turn(gL, dfr + 0.25)), zof(turn(gL, dfr - 0.25))], [1 / zof(turn(gL, dfr))] * 2)
print("== Lecture 32, slide 11 (exercise, ink): z(d) = 7 - j0.5")
z = 7 - 0.5j; y = 1 / z
chk(" y(d) = 1/z(d); |Gamma| of the circle", [y, abs(gam(z))], [0.14213 + 0.01015j, 0.75113], tol=1e-4)
slip(" ink reads y(d) = 0.17 + j0.05 off the chart", 0.17 + 0.05j, y, tol=5e-2)
chk("  that inked point is not on the circle of z: its |Gamma| is 0.710, the circle's 0.751", [abs(gam(0.17 + 0.05j))], [0.7100], tol=1e-3)

print("== Lecture 32, slides 12-16: LC review and the four simple cases")
Lx, Cx = 2e-6, 5e-12; w0 = 1 / np.sqrt(Lx * Cx)
chk(" series LC: Zs = j(wL - 1/wC) = 0 at w0; parallel LC: Yp = j(wC - 1/wL) = 0 at w0", [w0 * Lx - 1 / (w0 * Cx), w0 * Cx - 1 / (w0 * Lx)], [0, 0], atol=1e-6)
big = 1e15
chk(" shorted load: Y_in at L = lam/4, 3lam/4 (parallel resonance, 0); Z_in at L = lam/2, lam (series, 0)",
    [1 / zline(0, Z0, pi / 2), 1 / zline(0, Z0, 3 * pi / 2), zline(0, Z0, pi), zline(0, Z0, 2 * pi)], [0, 0, 0, 0], atol=1e-9)
chk(" open load: Z_in at L = lam/4, 3lam/4 (series, 0); Y_in at L = lam/2, lam (parallel, 0)",
    [zline(big, Z0, pi / 2), zline(big, Z0, 3 * pi / 2), 1 / zline(big, Z0, pi), 1 / zline(big, Z0, 2 * pi)], [0, 0, 0, 0], atol=1e-9)

print("== Lecture 32, slide 17 (Examples 1, ink)")
chk(" (a) shorted load, v = c, l = 3 m, parallel resonances f = c(2n+1)/4l [MHz]", [c * (2 * k + 1) / (4 * 3.0) / 1e6 for k in range(3)], [25, 75, 125])
chk(" (b) open at both ends, l = 10 m, v = 2c/3: f = n c/3l [MHz], n = 1,2,3", [k * (2 * c / 3) / (2 * 10.0) / 1e6 for k in (1, 2, 3)], [10, 20, 30])
chk("     same from the ink's last form n c/(3 l)", [k * c / (3 * 10.0) / 1e6 for k in (1, 2, 3)], [10, 20, 30])

print("== Lecture 32, slides 18-19 (Example 2): shorted stub in series with C and R_L")
l, Z0, C, RL = 3.0, 50.0, 10e-12, 50.0
H = lambda f: RL / (RL + 1 / (1j * 2 * pi * f * C) + 1j * Z0 * np.tan(2 * pi * f * l / c))
g_ = lambda f: Z0 * np.tan(2 * pi * f * l / c) - 1 / (2 * pi * f * C)
roots = []
for k in range(6):
    a, b = k * 50e6 + 1e3, (k * 50 + 25) * 1e6 - 1e3
    for _ in range(200):
        m = (a + b) / 2
        if g_(a) * g_(m) <= 0: b = m
        else: a = m
    roots.append(m)
chk(" unit peaks where Z0 tan(bl) = 1/(wC) [MHz]", np.array(roots) / 1e6, [23.81, 71.48, 119.29, 167.30, 215.53, 263.98], tol=1e-4)
chk(" |H| at the peaks", [abs(H(r_)) for r_ in roots], [1] * 6)
chk(" zeros at (2n+1) c/4l = 25, 75, ..., 275 MHz and at DC", [abs(H(fz * 1e6 * (1 + 1e-10))) for fz in (25, 75, 125, 175, 225, 275)] + [abs(H(1.0))], [0] * 7, atol=1e-5)
chk(" |H| at 100, 200, 300 MHz (the plot ends near 0.69)", [abs(H(100e6)), abs(H(200e6)), abs(H(300e6))], [0.2997, 0.5320, 0.6859], tol=1e-3)
chk(" capacitor reactance 1/(wC) at 25 and 300 MHz [ohm]", [1 / (2 * pi * 25e6 * C), 1 / (2 * pi * 300e6 * C)], [636.62, 53.05], tol=1e-4)
def series_sim(f0, periods=160, N=200):
    """time stepping: source cos(wt) -> C -> stub input -> R_L.  Stub by characteristics (short reflects -1)."""
    T = l / c; dt = T / N; steps = int(periods / f0 / dt)
    a_hist = np.zeros(2 * N); vC = 0.0; out = np.zeros(steps); tt = np.arange(steps) * dt
    for k in range(steps):
        b_in = -a_hist[k % (2 * N)]              # wave launched 2T ago, returned by the short with a sign flip
        F = np.cos(2 * pi * f0 * tt[k])
        # implicit (trapezoid) in vC:  i = (F - vC_new_avg - 2 b_in)/(RL + Z0),  vC_new = vC + i dt/C
        i = (F - vC - 2 * b_in) / (RL + Z0 + dt / (2 * C))
        vC += i * dt / C
        a_hist[k % (2 * N)] = Z0 * i + b_in      # launched wave a = v_stub - b_in, v_stub = Z0 i + 2 b_in
        out[k] = RL * i
    return tt, out
for f0 in (40e6, 100e6, 150e6):
    tt, out = series_sim(f0)
    chk(f"  time stepping at {f0/1e6:.0f} MHz: |V_L/F|", abs(phasor(tt, out, 2 * pi * f0)), abs(H(f0)), tol=1e-2)

print("== Lecture 32, slide 20 (Example 3): open stub in parallel with C, that pair in series with R_L")
Ypar = lambda f: 1j * 2 * pi * f * C + 1j / Z0 * np.tan(2 * pi * f * l / c)
Ztot = lambda f: RL + 1 / Ypar(f)
f0 = 60e6
chk(" Y_par = jwC + jY0 tan(bl), Z_tot = R_L + 1/Y_par at 60 MHz, against a direct combination", Ztot(f0), RL + 1 / (1 / (1 / (1j * 2 * pi * f0 * C)) + 1 / zline(1e15, Z0, 2 * pi * f0 * l / c)), tol=1e-6)
q = lambda f: 2 * pi * f * C * Z0 + np.tan(2 * pi * f * l / c)
pr = []
for k in range(2):
    a, b = (k * 50 + 25) * 1e6 + 1e3, (k + 1) * 50e6 - 1e3
    for _ in range(200):
        m = (a + b) / 2
        if q(a) * q(m) <= 0: b = m
        else: a = m
    pr.append(m)
chk(" with the Example 2 numbers: parallel resonances (Y_par = 0, Z_tot infinite) [MHz]", np.array(pr) / 1e6, [47.636, 95.367], tol=1e-4)
chk("  |Y_par| there; Z_tot = R_L where the stub is a short (25, 75 MHz)", [abs(Ypar(pr[0])), abs(Ypar(pr[1])), abs(Ztot(25e6 * (1 + 1e-10)) - RL), abs(Ztot(75e6 * (1 + 1e-10)) - RL)], [0, 0, 0, 0], atol=1e-6)

print("== Lecture 32, slides 21-22 (Example 4, ink): open line across a 50 ohm resistor and a 2 A source")
vp, Z0, wq = 1e8, 50.0, pi * 1e8
f = wq / (2 * pi); lam = vp / f
chk(" f = w/2pi [MHz], lambda = vp/f [m]", [f / 1e6, lam], [50, 2])
IR = lambda l_: 2 * (1 / 50) / (1 / 50 + 1j / Z0 * np.tan(2 * pi * l_ / lam))      # current divider with Y_in = j Y0 tan(bl)
chk(" (c) I_R = 2 A needs Y_in = 0: smallest l = lam/2 = 1 m; I_R there", [lam / 2, IR(lam / 2)], [1, 2])
Vl = 50 * 2.0; l_ = lam / 2; Vplus = Vl / (2 * np.cos(2 * pi * l_ / lam))            # V(l) = 2 V+ cos(bl) = 100 V
chk("     V+ [V], V(l/2) = 2 V+ cos(b l/2) [V], I(l/2) = 2j Y0 V+ sin(b l/2) [A] (not zero)", [Vplus, 2 * Vplus * np.cos(pi * l_ / lam), 2j / Z0 * Vplus * np.sin(pi * l_ / lam)], [-50, 0, -2j], atol=1e-9)
chk(" (d) I_R = 0 needs Z_in = 0: smallest l = lam/4 = 0.5 m; I_R there", [lam / 4, abs(IR(lam / 4 * (1 + 1e-12)))], [0.5, 0], atol=1e-6)
chk(" (e) I(l/2) = 0 needs sin(b l/2) = 0: smallest l = lam = 2 m (and then I_R = 2 A)", [np.sin(pi * lam / lam), lam, IR(lam)], [0, 2, 2], atol=1e-9)
chk(" (a),(b): open end, I(0) = 2j Y0 V+ sin(0) = 0 and |Gamma_L| = 1 for every l", [2j / Z0 * Vplus * np.sin(0.0), abs((1e15 - Z0) / (1e15 + Z0))], [0, 1], atol=1e-9)

# =====================================================================================================
print("== Lecture 33, slides 2-8: the two transformers from the phasor waves (random load)")
Z0 = 50.0; ZL = 37 - 64j; Vp = 0.8 + 0.3j; Vm = (ZL - Z0) / (ZL + Z0) * Vp
Vd = lambda bd: Vp * np.exp(1j * bd) + Vm * np.exp(-1j * bd); Id = lambda bd: (Vp * np.exp(1j * bd) - Vm * np.exp(-1j * bd)) / Z0
chk(" half wave: V_in/V_L, I_in/I_L, Z_in/Z_L", [Vd(pi) / Vd(0), Id(pi) / Id(0), Vd(pi) / Id(pi) / ZL], [-1, -1, 1])
chk(" quarter wave: I_L/(-j V_in/Z0), V_L/(-j I_in Z0), Z_in Z_L/Z0^2, z_in z_L", [Id(0) / (-1j * Vd(pi / 2) / Z0), Vd(0) / (-1j * Id(pi / 2) * Z0), Vd(pi / 2) / Id(pi / 2) * ZL / Z0 ** 2, (Vd(pi / 2) / Id(pi / 2) / Z0) * (ZL / Z0)], [1, 1, 1, 1])
Vmid, Imid = Vd(pi / 2), Id(pi / 2)                       # slide 8: half wave = two quarter waves, seen from d = lam/2
chk(" slide 8: at the mid-point V = -j I_in Z0, I = -j V_in/Z0; at the load V = -V_in, I = -I_in",
    [Vmid / (-1j * Id(pi) * Z0), Imid / (-1j * Vd(pi) / Z0), Vd(0) / Vd(pi), Id(0) / Id(pi)], [1, 1, -1, -1])
print("== Lecture 33, slides 9 and 11 (Example 1)")
ZL, Zg, Vg = 50 + 50j, 25j, 100.0
Zin = Z0 ** 2 / ZL
chk(" ink: Z_in = 50^2/(50(1+j)) = 25(1 - j) [ohm]", Zin, 25 - 25j)
Vin = Vg * Zin / (Zin + Zg); IL = -1j * Vin / Z0; VL = IL * ZL; PL = 0.5 * np.real(VL * np.conj(IL)); Iin = Vg / (Zg + Zin)
chk(" V_in = Vg Z_in/(Z_in + Zg) [V]; |V_in|, angle [deg]", [Vin, abs(Vin), np.degrees(np.angle(Vin))], [100 - 100j, 141.42, -45], tol=1e-4)
chk(" I_L = -j V_in/Z0 [A]; |I_L|, angle [deg]; V_L = I_L Z_L [V]", [IL, abs(IL), np.degrees(np.angle(IL)), VL], [-2 - 2j, 2.8284, -135, -200j], tol=1e-4)
chk(" <P_L> = 1/2 Re{V_L I_L*} [W]; also 1/2 |I_L|^2 R_L; input 1/2 |I_in|^2 Re Z_in with I_in = 4 A", [PL, 0.5 * abs(IL) ** 2 * 50, 0.5 * abs(Iin) ** 2 * Zin.real, Iin], [200, 200, 200, 4])
M = abcd(Z0, pi / 2)                                       # independent: chain matrix, solve the whole circuit
Zin2 = (M[0, 0] * ZL + M[0, 1]) / (M[1, 0] * ZL + M[1, 1]); Iin2 = Vg / (Zg + Zin2); Vin2 = Iin2 * Zin2
VL2, IL2 = np.linalg.solve(M, [Vin2, Iin2])
chk("  chain matrix: Z_in, V_in, V_L, I_L", [Zin2, Vin2, VL2, IL2], [25 - 25j, 100 - 100j, -200j, -2 - 2j])
chk("  V_L also = -j I_in Z0", -1j * Iin * Z0, -200j)
chk("  Smith chart (slide 10 is a blank chart): z_L = 1 + j1 and z_in = 0.5 - j0.5 are opposite points, |Gamma| = 0.447", [gam(ZL / Z0) + gam(Zin / Z0), abs(gam(ZL / Z0))], [0, 0.4472], tol=1e-4, atol=1e-9)
print("== Lecture 33, slide 12 (Example 2, ink)")
chk(" Z(0.5 lam) = Z_L = 100; Z(0.75 lam) = Z0^2/Z(0.5 lam) = 25 [ohm]; general formula at bl = 3pi/2", [zline(100, 50, pi), 50 ** 2 / 100, zline(100, 50, 1.5 * pi)], [100, 25, 25])
print("== Lecture 33, slide 14 (Example 3, ink): a lam/2 line to 50 ohm and a lam/4 line to 100 ohm from one input, V_in = j10 V")
Vin = 10j
VL1 = -Vin; IL1 = VL1 / 50; P1 = 0.5 * np.real(VL1 * np.conj(IL1))
IL2 = -1j * Vin / 50; VL2 = IL2 * 100; P2 = 0.5 * np.real(VL2 * np.conj(IL2))
Zin1, Zin2 = 50.0, 50 ** 2 / 100; Zin = Zin1 * Zin2 / (Zin1 + Zin2)
chk(" V_L1 [V], I_L1 [A], <P_L1> [W]", [VL1, IL1, P1], [-10j, -0.2j, 1])
chk(" I_L2 [A], V_L2 [V], <P_L2> [W]", [IL2, VL2, P2], [0.2, 20, 2])
chk(" Z_in1, Z_in2, Z_in = 50 || 25 [ohm]; total power 1/2 |V_in|^2/Z_in = P1 + P2 [W]", [Zin1, Zin2, Zin, 0.5 * abs(Vin) ** 2 / Zin], [50, 25, 50 / 3, 3])
f0 = 100e6                                                  # independent: tlsim, ideal source j10 = 10 cos(wt + 90 deg)
for name, T, RLx, want in (("lam/2 line, 50 ohm", 0.5 / f0, 50.0, -10j), ("lam/4 line, 100 ohm", 0.25 / f0, 100.0, 20.0)):
    r = simulate([(50.0, T)], 0.0, RLx, lambda t: 10 * np.cos(2 * pi * f0 * t + pi / 2), 30 / f0, T / 100)
    chk(f"  tlsim, {name}: V_L phasor [V]", phasor(r["t"], r["Vnode"][1], 2 * pi * f0), want, tol=5e-3, atol=5e-2)

# =====================================================================================================
print("== Lecture 34, slides 2-6: line impedance, generalized reflection coefficient, normalized z and y")
Z0 = 60.0; ZL = 23 + 71j; GL = (ZL - Z0) / (ZL + Z0); Vp = 0.9 - 0.2j; beta = 2 * pi
for d in (0.0, 0.07, 0.31, 0.5):
    Vt_ = Vp * np.exp(1j * beta * d) + GL * Vp * np.exp(-1j * beta * d); It_ = (Vp * np.exp(1j * beta * d) - GL * Vp * np.exp(-1j * beta * d)) / Z0
    Gd = GL * np.exp(-2j * beta * d)
    chk(f" d = {d} lam: V = V+ e^(jbd)(1 + Gamma(d)), I = (V+/Z0) e^(jbd)(1 - Gamma(d)), Z(d) = Z0(1+Gamma)/(1-Gamma) = tan-form",
        [Vt_, It_, Vt_ / It_, Vt_ / It_], [Vp * np.exp(1j * beta * d) * (1 + Gd), Vp / Z0 * np.exp(1j * beta * d) * (1 - Gd), Z0 * (1 + Gd) / (1 - Gd), zline(ZL, Z0, beta * d)])
chk(" Z(0) = Z_L; Gamma(d) = V-(d)/V+(d); |Gamma(d)| = |Gamma_L|; period lam/2", [Z0 * (1 + GL) / (1 - GL), (GL * Vp * np.exp(-1j * beta * 0.2)) / (Vp * np.exp(1j * beta * 0.2)), abs(GL * np.exp(-2j * beta * 0.2)), GL * np.exp(-2j * beta * 0.5)], [ZL, GL * np.exp(-2j * beta * 0.2), abs(GL), GL])
Gd = GL * np.exp(-2j * beta * 0.13); z = zof(Gd)
chk(" z = (1+Gamma)/(1-Gamma), y = 1/z = (1-Gamma)/(1+Gamma), Gamma = (z-1)/(z+1)", [(1 - Gd) / (1 + Gd), gam(z)], [1 / z, Gd])
Zg, F, l = 40.0, 5.0, 0.13                                  # slide 3: the divider at d = l gives V+
Zl = Z0 * (1 + GL * np.exp(-2j * beta * l)) / (1 - GL * np.exp(-2j * beta * l)); Vl = F * Zl / (Zl + Zg)
Vplus = Vl / (np.exp(1j * beta * l) + GL * np.exp(-1j * beta * l))
Il = Vplus / Z0 * (np.exp(1j * beta * l) - GL * np.exp(-1j * beta * l))
chk(" V(l) = F Z(l)/(Z(l)+Zg) = V+(e^(jbl) + Gamma_L e^(-jbl)): the V+ so found satisfies KVL at the source, F = V(l) + Zg I(l)", Vl + Zg * Il, F)

print("== Lecture 34, slide 7 (example, no ink): Gamma_L of a series RLC load on a 60 ohm line")
R, Lr, Cr, Z0 = 30.0, 1e-6, 100e-12, 60.0
ZLa = R + 1j * 1e8 * Lr + 1 / (1j * 1e8 * Cr); ZLb = R + 1j * 2e8 * Lr + 1 / (1j * 2e8 * Cr)
Ga, Gb = (ZLa - Z0) / (ZLa + Z0), (ZLb - Z0) / (ZLb + Z0)
chk(" (a) w = 1e8: wL, 1/wC [ohm]; Z_L [ohm]; Gamma_L; resonance 1/sqrt(LC) [rad/s]", [1e8 * Lr, 1 / (1e8 * Cr), ZLa, Ga, 1 / np.sqrt(Lr * Cr)], [100, 100, 30, -1 / 3, 1e8])
chk(" (b) w = 2e8: wL, 1/wC [ohm]; Z_L [ohm]; z_L", [2e8 * Lr, 1 / (2e8 * Cr), ZLb, ZLb / Z0], [200, 50, 30 + 150j, 0.5 + 2.5j])
chk("     Gamma_L = (-30 + j150)/(90 + j150) = (19800 + j18000)/30600; rectangular, magnitude, angle [deg]", [Gb, (19800 + 18000j) / 30600, abs(Gb), np.degrees(np.angle(Gb))], [0.64706 + 0.58824j, 0.64706 + 0.58824j, 0.87447, 42.274], tol=1e-4)
print("== Lecture 34, slides 9-10: the chart as a bilinear map, and the five steps on case (b)")
rng = np.random.default_rng(3)
zs = rng.uniform(0, 8, 400) + 1j * rng.uniform(-8, 8, 400)
chk(" r >= 0 maps into |Gamma| <= 1 (400 random z): max |Gamma| <= 1; r = 0 maps onto the rim", [np.abs(gam(zs)).max() <= 1, abs(gam(0 + 2.7j))], [1, 1])
r_, x_ = 0.7, -1.9; g = gam(r_ + 1j * x_)
chk(" circle equations: (Gr - r/(r+1))^2 + Gi^2 = 1/(r+1)^2 and (Gr - 1)^2 + (Gi - 1/x)^2 = 1/x^2", [(g.real - r_ / (r_ + 1)) ** 2 + g.imag ** 2, (g.real - 1) ** 2 + (g.imag - 1 / x_) ** 2], [1 / (r_ + 1) ** 2, 1 / x_ ** 2])
gd = Gb * np.exp(-1j * pi / 2)                               # d = lam/8: 2 beta d = pi/2, a quarter turn clockwise
chk(" case (b) moved lam/8 toward the generator: |Gamma|, angle [deg], z(lam/8); tan-form", [abs(gd), np.degrees(np.angle(gd)), zof(gd), zline(ZLb, Z0, pi / 4) / Z0], [0.87447, -47.726, 0.4 - 2.2j, 0.4 - 2.2j], tol=1e-4)
chk(" admittances at the opposite points: y(0) = 1/z(0), y(lam/8) = 1/z(lam/8)", [zof(-Gb), zof(-gd)], [1 / (0.5 + 2.5j), 1 / (0.4 - 2.2j)])
chk("  values: y(0), y(lam/8); Z(lam/8) [ohm]", [1 / (0.5 + 2.5j), 1 / (0.4 - 2.2j), 60 * (0.4 - 2.2j)], [0.07692 - 0.38462j, 0.08 + 0.44j, 24 - 132j], tol=1e-4)

print("== Lecture 34, beyond the slides: the course notes' example and this site's driven line")
zL = 1 + 2j; g0 = gam(zL)
chk(" notes: z(0) = 1 + j2 -> |Gamma|, angle [deg]; z(lam/8) = 1 - j2; y(lam/8) = 0.2 + j0.4; Z_in = 50 - j100 ohm", [abs(g0), np.degrees(np.angle(g0)), zof(g0 * np.exp(-1j * pi / 2)), 1 / zof(g0 * np.exp(-1j * pi / 2)), 50 * zof(g0 * np.exp(-1j * pi / 2))], [0.70711, 45, 1 - 2j, 0.2 + 0.4j, 50 - 100j], tol=1e-4)
rho = abs(g0)
chk(" figure line-zd: r max = (1+|G|)/(1-|G|) at d = lam/16, r min = 1/r max at d = 5 lam/16", [zof(g0 * np.exp(-1j * 4 * pi / 16)), zof(g0 * np.exp(-1j * 4 * pi * 5 / 16)), (1 + rho) / (1 - rho)], [5.8284, 0.17157, 5.8284], tol=1e-4, atol=1e-9)
chk(" |Gamma| <= 1 for R >= 0: |Z - Z0| <= |Z + Z0| (random checks)", [np.all(np.abs(60 * zs - 60) <= np.abs(60 * zs + 60))], [1])
Z0, ZL, Zg, F = 50.0, 100.0, 50.0, 10.0                        # this site's worked circuit: l = lam/8
GL = (ZL - Z0) / (ZL + Z0); bl = pi / 4
Zl = Z0 * (1 + GL * np.exp(-2j * bl)) / (1 - GL * np.exp(-2j * bl)); Vl = F * Zl / (Zl + Zg)
Vplus = Vl / (np.exp(1j * bl) + GL * np.exp(-1j * bl)); VL = Vplus * (1 + GL); IL = VL / ZL
chk(" Gamma_L, Gamma(l), Z(l) [ohm], V(l) [V]", [GL, GL * np.exp(-2j * bl), Zl, Vl], [1 / 3, -1j / 3, 40 - 30j, 5 - 5j / 3])
chk(" V+ = 5 e^(-j45deg) [V]: |V+|, angle; V_L = V+(1 + Gamma_L): |V_L|, angle; <P_L> = |V_L|^2/2R_L [W]; input power [W]",
    [abs(Vplus), np.degrees(np.angle(Vplus)), abs(VL), np.degrees(np.angle(VL)), abs(VL) ** 2 / (2 * ZL), 0.5 * np.real(Vl * np.conj(Vl / Zl))], [5, -45, 20 / 3, -45, 2 / 9, 2 / 9])
chk(" time form at the load: V(0,t) = 6.667 cos(wt - 45 deg): value at wt = 45 deg", np.real(VL * np.exp(1j * pi / 4)), 20 / 3)
f0 = 100e6; T = 0.125 / f0                                   # independent: tlsim
r = simulate([(50.0, T)], 50.0, 100.0, lambda t: 10 * np.cos(2 * pi * f0 * t), 12 / f0, T / 50)
chk("  tlsim: V_L phasor [V], V(l) phasor [V]", [phasor(r["t"], r["Vnode"][1], 2 * pi * f0), phasor(r["t"], r["Vnode"][0], 2 * pi * f0)], [VL, Vl], tol=5e-3, atol=1e-2)

print(f"\nSUMMARY: {n['p']} PASS, {n['s']} SLIP (documented slide slips), {n['f']} FAIL")
sys.exit(1 if n["f"] else 0)
