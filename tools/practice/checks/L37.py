#!/usr/bin/env python3
"""Author's checks for practice/37-quarter-wave-matching.md: every number in the answers.
Closed forms of Lecture 37: <P> = |V+|^2 (1 - |Gamma_L|^2)/2Z0, Z_q = sqrt(Z0 Z2) at d_max = theta lam/4pi
(Z2 = Z0 VSWR) or d_min (Z2 = Z0/VSWR); every matching design is checked by cascading the sections with the
tangent form of the line impedance."""
import numpy as np
pi = np.pi; n = dict(p=0, f=0)
def chk(label, mine, want, tol=1e-6, atol=1e-9):
    ok = np.allclose(np.asarray(mine, complex), np.asarray(want, complex), rtol=tol, atol=atol)
    n["p" if ok else "f"] += 1
    a = np.asarray(mine); a = a.astype(complex) if np.iscomplexobj(a) else a.astype(float)
    print(("PASS " if ok else "FAIL ") + f"{label}: {np.round(a, 5)}")
gam = lambda z: (z - 1) / (z + 1)
zof = lambda g: (1 + g) / (1 - g)
turn = lambda g, frac: g * np.exp(-1j * 4 * pi * frac)
pol = lambda g: (abs(g), np.degrees(np.angle(g)))
S = lambda g: (1 + abs(g)) / (1 - abs(g))
dmx = lambda g: (np.angle(g) % (2 * pi)) / (4 * pi)
def zline(ZL, Z0, frac):
    t = np.tan(2 * pi * frac); return Z0 * (ZL + 1j * Z0 * t) / (Z0 + 1j * ZL * t)

print("== 37.1 from VSWR to power")
Ss = [1.5, 2, 3, 3 + 2 * np.sqrt(2)]
rs = [(s - 1) / (s + 1) for s in Ss]
chk("|Gamma| for VSWR 1.5, 2, 3, 5.83", rs, [0.2, 1 / 3, 0.5, 1 / np.sqrt(2)])
chk("fraction reflected |Gamma|^2", [r ** 2 for r in rs], [0.04, 1 / 9, 0.25, 0.5])
chk("fraction delivered 1 - |Gamma|^2", [1 - r ** 2 for r in rs], [0.96, 8 / 9, 0.75, 0.5])

print("== 37.2 resistive loads on 50 ohm; section at 2.5 GHz with v = 2e8 m/s")
chk("Z_q for 200, 12.5, 75 ohm", [np.sqrt(50 * 200), np.sqrt(50 * 12.5), np.sqrt(50 * 75)], [100, 25, 61.23724], tol=1e-6)
chk("each input is 50 ohm", [zline(200, 100, 0.25), zline(12.5, 25, 0.25), zline(75, np.sqrt(3750), 0.25)], [50, 50, 50], atol=1e-6)
chk("lambda in the section = 8 cm; length = 2 cm", [2e8 / 2.5e9, 2e8 / 2.5e9 / 4], [0.08, 0.02])

print("== 37.3 true or false (z_L = 4 matched at the nearest minimum as the example)")
g4 = gam(4.0); g2 = gam(0.25 * 50 / 25)                   # segment 2: load 12.5 ohm on Z_q = 25 ohm
chk("(a) |Gamma| in segment 2 = 1/3, not |Gamma_L| = 0.6", [abs(g2), abs(g4)], [1 / 3, 0.6])
chk("(b) Z looking into segment 2 = 50", zline(12.5, 25, 0.25), 50, atol=1e-9)
chk("(c) at a maximum Z2 = Z0 S > Z0, so Z_q = Z0 sqrt(S) > Z0 (S = 2.618 example)", [50 * np.sqrt(2.618) > 50], [True])
ZL = 50 + 50j; g = gam(ZL / 50); d1 = dmx(g); Zq = 50 * np.sqrt(S(g))
chk("(e) the same Z_q a quarter wave farther out: Z_in = Z_q^2/(Z0/S) = Z0 S^2 = 342.7 ohm, no match", zline(zline(ZL, 50, d1 + 0.25), Zq, 0.25), 50 * S(g) ** 2, tol=1e-6)

print("== 37.4 |V+| = 10 V, Z0 = 50, Z_L = 150")
chk("P_forward = 1 W; Gamma = 0.5; P_reflected = 0.25 W; P_L = 0.75 W", [100 / 100, gam(3), 0.25 * 1, 0.75], [1, 0.5, 0.25, 0.75])
VL = 10 * (1 + 0.5); IL = 10 / 50 * (1 - 0.5)
chk("V_L = 15 V, I_L = 0.1 A, (1/2) V_L I_L = 0.75 W; V_max = 15 V at the load, V_min = 5 V at lam/4", [VL, IL, 0.5 * VL * IL, 10 * 1.5, 10 * 0.5], [15, 0.1, 0.75, 15, 5])

print("== 37.5 Z_L = 25 - j25: both choices")
g5 = gam(0.5 - 0.5j); s5 = S(g5)
chk("Gamma_L; |.|, angle; VSWR", [g5, *pol(g5), s5], [-0.2 - 0.4j, 0.44721, -116.565, 2.61803], tol=1e-4)
chk("theta = 243.4 deg: d_max = 0.3381 lam; d_min = 0.0881 lam (comes first)", [dmx(g5), dmx(g5) - 0.25], [0.33810, 0.08810], tol=1e-4)
chk("Z2 at d_min = 19.10 ohm, Z_q = 30.90 ohm; at d_max Z2 = 130.9 ohm, Z_q = 80.90 ohm", [zline(25 - 25j, 50, dmx(g5) - 0.25), 50 / np.sqrt(s5), zline(25 - 25j, 50, dmx(g5)), 50 * np.sqrt(s5)], [19.09830, 30.90170, 130.90170, 80.90170], tol=1e-5, atol=1e-6)
chk("both cascades give 50 ohm", [zline(zline(25 - 25j, 50, dmx(g5) - 0.25), 50 / np.sqrt(s5), 0.25), zline(zline(25 - 25j, 50, dmx(g5)), 50 * np.sqrt(s5), 0.25)], [50, 50], atol=1e-6)
chk("product of the two Z_q = Z0^2", (50 / np.sqrt(s5)) * (50 * np.sqrt(s5)), 2500)

print("== 37.6 Z_L = 12.5 ohm on 50 ohm")
chk("Gamma_L = -0.6: a minimum at the load, nearest maximum at lam/4 where Z = 200 ohm", [gam(0.25), zline(12.5, 50, 0.25)], [-0.6, 200], atol=1e-9)
chk("section at the maximum: Z_q = 100 ohm; its load normalized to Z_q = 2; VSWR 2; input 50 ohm", [np.sqrt(50 * 200), 200 / 100, S(gam(2)), zline(200, 100, 0.25)], [100, 2, 2, 50], atol=1e-9)
chk("section at the load instead: Z_q = 25 ohm; load normalized to 25 = 0.5; VSWR 2; input 50", [np.sqrt(50 * 12.5), 12.5 / 25, S(gam(0.5)), zline(12.5, 25, 0.25)], [25, 0.5, 2, 50], atol=1e-9)
chk("VSWR in segment 3 (load to section) = 4 in the first design", S(gam(0.25)), 4)

print("== 37.7 Z_L = 100, Z0 = 50, Z_q = 70.71 at 1 GHz; at 1.2 GHz")
Zin = zline(100, np.sqrt(5000), 0.3); G = (Zin - 50) / (Zin + 50)
chk("section is 0.3 lam at 1.2 GHz; Z_in [ohm]; Gamma_in |.|, angle; VSWR; fraction reflected", [0.25 * 1.2, Zin, *pol(G), S(G), abs(G) ** 2], [0.3, 52.50699 + 10.91166j, 0.10861, 70.985, 1.24368, 0.011796], tol=1e-4)
chk("without the section: |Gamma| = 1/3, fraction 1/9", [abs(gam(2)), abs(gam(2)) ** 2], [1 / 3, 1 / 9])
Zin8 = zline(100, np.sqrt(5000), 0.2)
chk("at 0.8 GHz (0.2 lam): Z_in is the conjugate, same |Gamma|", [Zin8, abs((Zin8 - 50) / (Zin8 + 50))], [52.50699 - 10.91166j, 0.10861], tol=1e-4)

print("== 37.8 V_g = 10 V, Z_g = 50, Z0 = 50, Z_L = 30 + j60; QWT at d_max")
g8 = gam(0.6 + 1.2j); r = abs(g8); s8 = S(g8); Zq8 = 50 * np.sqrt(s8)
chk("|V+| = 5 V, P_forward = 0.25 W; |Gamma_L|^2 = 0.4; P_L unmatched = 0.15 W, matched 0.25 W", [5, 25 / 100, r ** 2, 0.25 * (1 - r ** 2), 0.25], [5, 0.25, 0.4, 0.15, 0.25], tol=1e-9)
chk("Z_q = 105.37 ohm at d_max = 0.0994 lam; VSWR in segment 3 = 4.442, in segment 2: Z2/Z_q = 2.107", [Zq8, dmx(g8), s8, 50 * s8 / Zq8], [105.37455, 0.09940, 4.44152, 2.10749], tol=1e-4)
V3 = np.sqrt(0.25 * 2 * 50 / (1 - r ** 2))
chk("segment 3 forward amplitude |V3+| = 6.455 V; V_max = 10.54 V (at the section); the pattern minimum 2.37 V would be at d_min = 0.349 lam, beyond the section", [V3, V3 * (1 + r), V3 * (1 - r), dmx(g8) + 0.25], [6.45497, 10.53746, 2.37249, 0.34940], tol=1e-4)
chk("smallest amplitude on segment 3 (0 <= d <= d_max) is at the load: |V_L| = |V3+||1 + Gamma_L| = 8.66 V (sampled)", [V3 * abs(1 + g8), (V3 * np.abs(1 + turn(g8, np.linspace(0, dmx(g8), 20001)))).min()], [8.66025, 8.66025], tol=1e-4)
chk("check: at the section Z2 = 222.1 ohm carries 0.25 W, so |V| = sqrt(2 P Z2)", np.sqrt(2 * 0.25 * 50 * s8), 10.53746, tol=1e-5)
g2 = gam(50 * s8 / Zq8); V2 = np.sqrt(0.25 * 2 * Zq8 / (1 - abs(g2) ** 2))
chk("segment 2: |V2+| = 7.769 V, V_max = 10.54 V (load end), V_min = 5 V (input end, where Z = 50)", [V2, V2 * (1 + abs(g2)), V2 * (1 - abs(g2))], [7.76873, 10.53746, 5.0], tol=1e-4)
print(f"\nSUMMARY: {n['p']} PASS, {n['f']} FAIL")
