#!/usr/bin/env python3
"""R34 -- independent re-solution of practice/34-line-impedance-and-reflection-coefficient.md.
Neither Gamma(d) = Gamma_L exp(-j 2 beta d) nor z = (1 + Gamma)/(1 - Gamma) is used. Lines are
(1) lumped LC ladders of 20000 symmetric sections (ABCD product); the reflection coefficient at a point is
    obtained from the total V and I there as (V - Z0 I)/(V + Z0 I), the backward over the forward wave;
(2) for resistive loads the time-domain simulator tools/build14/checks/tlsim.py, read out as phasors;
(3) for the driven line of 34.7 the two wave amplitudes are also found from the two boundary equations
    (Ohm's law at the load, Kirchhoff at the source) as a 2x2 linear system."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "build14", "checks"))
from tlsim import simulate
pi = np.pi; NF = [0, 0]
def chk(name, got, want, tol=2e-3, atol=1e-6):
    ok = np.allclose(np.asarray(got, complex), np.asarray(want, complex), rtol=tol, atol=atol); NF[0 if ok else 1] += 1
    g = np.asarray(got); g = g.astype(complex) if np.iscomplexobj(g) else g.astype(float)
    print(("PASS " if ok else "FAIL ") + f"{name}: computed {np.round(g, 4)}, page {want}")
def abcd(Z0, frac, N=20000):                             # line of length frac wavelengths
    if frac == 0: return np.eye(2, dtype=complex)
    th = 2 * pi * frac / N; Z = 1j * Z0 * th; Y = 1j * th / Z0
    return np.linalg.matrix_power(np.array([[1 + Z * Y / 2, Z * (1 + Z * Y / 4)], [Y, 1 + Z * Y / 2]], complex), N)
def at(Z0, frac, ZL):
    """total V and I a distance frac*lambda from the load (load current 1 A; an open load: load voltage 1 V)"""
    M = abcd(Z0, frac)
    VL, IL = (1.0, 0.0) if np.isinf(ZL) else (ZL, 1.0)
    return M @ np.array([VL, IL], complex)
def refl(Z0, frac, ZL):                                  # backward over forward wave, from V and I
    V, I = at(Z0, frac, ZL); return (V - Z0 * I) / (V + Z0 * I)
def zline(Z0, frac, ZL):
    V, I = at(Z0, frac, ZL); return V / I
def phasor(t, y, w, periods=3):
    T = 2 * pi / w; m = t > t[-1] - periods * T; dt = t[1] - t[0]
    return 2 * np.sum(y[m] * np.exp(-1j * w * t[m])) * dt / (periods * T)
def tl_input(Z0, frac, RL, f0=100e6):
    """time-domain: matched source into the line; returns the phasors V, I at the input"""
    T = frac / f0; dt = T / 250 if frac <= 0.5 else T / 500
    r = simulate([(Z0, T)], Z0, RL, lambda t: np.cos(2 * pi * f0 * t), 24 / f0, dt)
    return phasor(r["t"], r["Vnode"][0], 2 * pi * f0), phasor(r["t"], r["Inode"][0], 2 * pi * f0)

print("== 34.1")
chk("Gamma_L of 150, short, open, j50, 50-j50 on 50 ohm (from V, I at the load)", [refl(50, 0, 150), refl(50, 0, 0), refl(50, 0, np.inf), refl(50, 0, 50j), refl(50, 0, 50 - 50j)], [0.5, -1, 1, 1j, 0.2 - 0.4j])
g = refl(50, 0, 50 - 50j); chk("(e) magnitude and angle [deg]", [abs(g), np.degrees(np.angle(g))], [0.447, -63.4], tol=2e-3)
print("== 34.2")
chk("(a) |Gamma| along the 75 ohm line with 25 ohm: at 0.05, 0.2, 0.4 lambda", [abs(refl(75, f, 25)) for f in (0.05, 0.2, 0.4)], [0.5, 0.5, 0.5])
chk("(b), (c), (e): Gamma at lam/4, lam/2, lam/8", [refl(75, 0.25, 25), refl(75, 0.5, 25), refl(75, 0.125, 25)], [0.5, -0.5, 0.5j])
chk("(d) angle of Gamma at 0.02 lam minus angle at 0.01 lam [deg] (negative: clockwise)", np.degrees(np.angle(refl(75, 0.02, 30 + 20j) / refl(75, 0.01, 30 + 20j))), -7.2)
chk("(f) Z(0), Z(lam/4) [ohm]", [zline(75, 0, 25), zline(75, 0.25, 25)], [25, 225])
V, I = tl_input(75.0, 0.25, 25.0)
chk("    time domain (tlsim): Z at lam/4 [ohm] and Gamma there", [V / I, (V - 75 * I) / (V + 75 * I)], [225, 0.5], tol=5e-3)
print("== 34.3")
chk("correct: Gamma(lam/8), Z(lam/8) [ohm] for 50+j50 on 50 ohm", [refl(50, 0.125, 50 + 50j), zline(50, 0.125, 50 + 50j)], [0.4 - 0.2j, 100 - 50j])
chk("the student's 20+j10 ohm is 50/z(lam/8) (the admittance point) and Z(3lam/8)", [50 * 50 / zline(50, 0.125, 50 + 50j), zline(50, 0.375, 50 + 50j)], [20 + 10j, 20 + 10j])
g = refl(50, 0, 50 + 50j); chk("Gamma_L: rectangular, magnitude, angle [deg]", [g, abs(g), np.degrees(np.angle(g))], [0.2 + 0.4j, 0.447, 63.4], tol=2e-3)
print("== 34.4")
chk("(a) the centre (Gamma = 0) is the matched load: Gamma of Z0 on Z0", refl(50, 0, 50), 0)
chk("(b) resistive loads have real Gamma; a reactive load has |Gamma| = 1", [refl(50, 0, 20).imag, refl(50, 0, 170).imag, abs(refl(50, 0, -35j))], [0, 0, 1])
chk("(c) capacitive loads have Im Gamma < 0 (three samples)", [refl(50, 0, 10 - 60j).imag < 0, refl(50, 0, 200 - 5j).imag < 0, refl(50, 0, 50 - 50j).imag < 0], [1, 1, 1])
chk("(e) after lam/2 the same Gamma; after lam/4 the opposite one", [refl(50, 0.5, 80 + 30j) / refl(50, 0, 80 + 30j), refl(50, 0.25, 80 + 30j) / refl(50, 0, 80 + 30j)], [1, -1])
print("== 34.5")
ZL = 45 - 60j
chk("(a) Gamma_L", refl(75, 0, ZL), -0.5j)
chk("(b) Gamma at lam/8, lam/4, 3lam/8", [refl(75, f, ZL) for f in (0.125, 0.25, 0.375)], [-0.5, 0.5j, 0.5])
chk("    Z at lam/8, lam/4, 3lam/8 [ohm]", [zline(75, f, ZL) for f in (0.125, 0.25, 0.375)], [25, 45 + 60j, 225])
chk("(c) y(lam/4) = Z0/Z(lam/4); Y [mS]", [75 / zline(75, 0.25, ZL), 1e3 / zline(75, 0.25, ZL)], [0.6 - 0.8j, 8 - 10.67j])
fr = np.linspace(0.001, 0.2, 400); im = np.array([zline(75, f, ZL, ).imag for f in fr[::8]])
k = np.where(np.sign(im[:-1]) != np.sign(im[1:]))[0][0]
chk("(d) first distance at which Z is purely resistive [lambda] (scan, sign change of Im Z)", fr[::8][k], 0.125, tol=4e-2)
print("== 34.6")
chk("the answer checked forward: 50 ohm behind 5/8 lambda of 100 ohm line gives Z_in [ohm]", zline(100, 0.625, 50), 80 + 60j)
V, I = tl_input(100.0, 0.625, 50.0)
chk("    time domain (tlsim): Z_in [ohm], Gamma_in", [V / I, (V - 100 * I) / (V + 100 * I)], [80 + 60j, 1j / 3], tol=5e-3)
chk("(a) Gamma_in from V and I at the input", refl(100, 0.625, 50), 1j / 3)
chk("(c) Gamma_L of the 50 ohm load; (d) y_L = Z0/Z_L, Y_L [mS]", [refl(100, 0, 50), 100 / 50, 1e3 / 50], [-1 / 3, 2, 20])
chk("(f) l = 3 lam/4: Z_in [ohm]", zline(100, 0.75, 50), 200)
print("== 34.7")
Z0, ZL, Zg, Vg, frac = 50.0, 25.0, 10 + 30j, 20.0, 0.75 / (2e8 / 100e6)
A, B, C, D = abcd(Z0, frac).ravel()
IL = Vg / (A * ZL + B + Zg * (C * ZL + D)); VL = ZL * IL; Vin = A * VL + B * IL; Iin = C * VL + D * IL
chk("(a) l/lambda", frac, 0.375)
chk("(b) Gamma(l) from V, I at the input", (Vin - Z0 * Iin) / (Vin + Z0 * Iin), -1j / 3)
chk("(c) Z(l) = V(l)/I(l) [ohm]", Vin / Iin, 40 - 30j)
chk("(d) I(l) [A], V(l) [V], |V(l)|, angle [deg]", [Iin, Vin, abs(Vin), np.degrees(np.angle(Vin))], [0.4, 16 - 12j, 20, -36.87])
Vp = (VL + Z0 * IL) / 2                                   # forward-wave amplitude at the load
chk("(e) V+ [V]: rectangular, magnitude, angle [deg]", [Vp, abs(Vp), np.degrees(np.angle(Vp))], [-16.97 - 8.49j, 18.97, -153.4], tol=2e-3)
chk("(f) V_L [V], |V_L|, angle [deg], |I_L| [A]", [VL, abs(VL), np.degrees(np.angle(VL)), abs(IL)], [-11.31 - 5.66j, 12.65, -153.4, 0.506], tol=2e-3)
chk("(g) P_L, P_in [W]; available power [W]", [0.5 * abs(IL) ** 2 * ZL, 0.5 * np.real(Vin * np.conj(Iin)), Vg ** 2 / (8 * Zg.real)], [3.2, 3.2, 5])
bl = 2 * pi * frac                                        # route (3): two boundary equations for V+ and V-
M = np.array([[1 - ZL / Z0, 1 + ZL / Z0],                 # load:   (V+ + V-) - ZL (V+ - V-)/Z0 = 0
              [np.exp(1j * bl) * (1 + Zg / Z0), np.exp(-1j * bl) * (1 - Zg / Z0)]], complex)   # source: V(l) + Zg I(l) = Vg
Vp2, Vm2 = np.linalg.solve(M, [0, Vg])
chk("    2x2 system: V+, V-/V+, V_L = V+ + V-", [Vp2, Vm2 / Vp2, Vp2 + Vm2], [-16.97 - 8.49j, -1 / 3, -11.31 - 5.66j], tol=2e-3)
print("== 34.8")
Z0 = 50.0; Zs = [50 + 1j * w * 0.5e-6 + 1 / (1j * w * 50e-12) for w in (1e8, 2e8, 4e8)]
chk("(a) Z_load at 1e8, 2e8, 4e8 rad/s [ohm]", Zs, [50 - 150j, 50, 50 + 150j])
G = [refl(Z0, 0, Z) for Z in Zs]
chk("    Gamma_L", G, [0.692 - 0.462j, 0, 0.692 + 0.462j], tol=2e-3, atol=1e-3)
chk("    |Gamma|, angle [deg] at 1e8 and 4e8", [abs(G[0]), np.degrees(np.angle(G[0])), abs(G[2]), np.degrees(np.angle(G[2]))], [0.832, -33.7, 0.832, 33.7], tol=2e-3)
chk("(b) reflected power fraction, by power bookkeeping 1 - P_load/P_forward", [1 - (Z.real / abs(Z + Z0) ** 2) * 4 * Z0 for Z in Zs], [0.692, 0, 0.692], tol=2e-3, atol=1e-6)
chk("(c) at 4e8: Z(lam/8) [ohm], y(lam/8), Gamma(lam/8)", [zline(Z0, 0.125, Zs[2]), Z0 / zline(Z0, 0.125, Zs[2]), refl(Z0, 0.125, Zs[2])], [20 - 90j, 0.1176 + 0.5294j, 0.4615 - 0.6923j], tol=2e-3)
g8 = refl(Z0, 0.125, Zs[2]); chk("    its magnitude and angle [deg]", [abs(g8), np.degrees(np.angle(g8))], [0.832, -56.3], tol=2e-3)
chk("(d) lambda = v/f [m], lam/8 [m]", [2e8 / (4e8 / (2 * pi)), 2e8 / (4e8 / (2 * pi)) / 8], [3.142, 0.393], tol=2e-3)
fr = np.linspace(0.02, 0.08, 121); im = np.array([zline(Z0, f, Zs[2]).imag for f in fr])
k = np.where(np.sign(im[:-1]) != np.sign(im[1:]))[0][0]; f0 = fr[k] + (fr[k + 1] - fr[k]) * im[k] / (im[k] - im[k + 1])
chk("(e) first purely resistive point [lambda], [m], and Z there [ohm]", [f0, f0 * 3.14159, zline(Z0, f0, Zs[2]).real], [0.0468, 0.147, 545], tol=5e-3)
print(f"\nSUMMARY: {NF[0]} PASS, {NF[1]} FAIL")
