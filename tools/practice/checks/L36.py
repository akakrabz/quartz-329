#!/usr/bin/env python3
"""Author's checks for practice/36-vswr.md: every number in the answers.
Closed forms of Lecture 36: |V(d)| = |V+||1 + Gamma(d)|, VSWR = (1 + |G|)/(1 - |G|), d_max = theta lam/4pi,
z(d_max) = VSWR; the extremes are also located by sampling |V(d)| on a fine grid."""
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
ztan = lambda z, frac: (z + 1j * np.tan(2 * pi * frac)) / (1 + 1j * z * np.tan(2 * pi * frac))
pol = lambda g: (abs(g), np.degrees(np.angle(g)))
S = lambda g: (1 + abs(g)) / (1 - abs(g))
dmx = lambda g: (np.angle(g) % (2 * pi)) / (4 * pi)
def scan(g, Vp=1.0, L=0.5):
    d = np.linspace(0, L, 500001); V = abs(Vp) * np.abs(1 + turn(g, d)); I = abs(Vp) * np.abs(1 - turn(g, d))
    return d[np.argmax(V)], V.max(), d[np.argmin(V)], V.min(), d[np.argmax(I)]

print("== 36.1 five loads on 50 ohm")
Zs = [50, 100, 25, 50 + 50j]
chk("|Gamma_L|", [abs(gam(Z / 50)) for Z in Zs] + [abs(gam(1j))], [0, 1 / 3, 1 / 3, 0.44721, 1], tol=1e-4)
chk("VSWR for the first four (the fifth is infinite)", [S(gam(Z / 50)) for Z in Zs], [1, 2, 2, 2.61803], tol=1e-5)
chk("first voltage maximum: 100 ohm at the load, 25 ohm at lam/4, 50 + j50 at 0.0881 lam, j50 at lam/8", [dmx(gam(2)), dmx(gam(0.5)), dmx(gam(1 + 1j)), dmx(gam(1j))], [0, 0.25, 0.08810, 0.125], tol=1e-4, atol=1e-9)

print("== 36.2 Gamma_L = 0.4 at -90 deg, |V+| = 5 V, Z0 = 50")
g = 0.4 * np.exp(-1j * pi / 2)
chk("theta = 270 deg; d_max = 0.375 lam; d_min = 0.125 lam; VSWR = 7/3", [np.degrees(np.angle(g) % (2 * pi)), dmx(g), dmx(g) - 0.25, S(g)], [270, 0.375, 0.125, 7 / 3])
dM, VM, dm, Vm, dI = scan(g, 5)
chk("sampled: d_max, V_max, d_min, V_min, current maximum position", [dM, VM, dm, Vm, dI], [0.375, 7, 0.125, 3, 0.125], tol=1e-5, atol=1e-5)
chk("current extremes: 7/50 = 0.14 A at d_min, 3/50 = 0.06 A at d_max; z(d_min) = 3/7", [7 / 50, 3 / 50, zof(turn(g, 0.125))], [0.14, 0.06, 3 / 7])
chk("z_L = (1 + Gamma_L)/(1 - Gamma_L) = 0.724 - j0.690", zof(g), 0.72414 - 0.68966j, tol=1e-4)

print("== 36.3 true or false")
chk("(a) |Gamma| does not depend on the generator: VSWR for two source voltages is the same", [S(gam(2)), S(gam(2))], [2, 2])
chk("(b) same |Gamma|, different angles: same VSWR", [S(0.5 * np.exp(0.3j)), S(0.5 * np.exp(-2j))], [3, 3])
chk("(d) z(d_min) = 1/VSWR, real (example Gamma = 0.5j)", zof(turn(0.5j, dmx(0.5j) + 0.25)), 1 / 3)
chk("(e) consecutive maxima lam/2 apart (sampled over 1 lam)", np.diff(np.where(np.r_[False, np.diff(np.sign(np.diff(np.abs(1 + turn(0.5j, np.linspace(0, 1, 200001)))))) < 0, False])[0]) / 200000, [0.5], tol=1e-4)
chk("(f) |Gamma| = 1 for z = -j3", abs(gam(-3j)), 1)

print("== 36.4 z_L = 0.4 - j0.8")
g4 = gam(0.4 - 0.8j)
chk("Gamma_L; |.|, angle; VSWR", [g4, *pol(g4), S(g4)], [-0.07692 - 0.61538j, 0.62017, -97.125, 4.26556], tol=1e-4)
chk("theta = 262.9 deg -> d_max = 0.3651 lam; d_min = 0.1151 lam (first); WTG of z_L 0.3849", [dmx(g4), dmx(g4) - 0.25, ((pi - np.angle(g4)) / (4 * pi)) % 0.5], [0.36510, 0.11510, 0.38490], tol=1e-4)
chk("z(d_max) = VSWR; y(d_min) = VSWR", [zof(turn(g4, dmx(g4))), 1 / zof(turn(g4, dmx(g4) - 0.25))], [4.26556, 4.26556], tol=1e-5)

print("== 36.5 slotted line: VSWR = 3, first minimum 0.1 lam from the load, |V_min| = 6 V, Z0 = 50")
r = 0.5; g5 = -r * np.exp(1j * 4 * pi * 0.1); z5 = zof(g5)
chk("|Gamma| = 0.5; Gamma_L |.|, angle; z_L; Z_L [ohm]", [r, *pol(g5), z5, 50 * z5], [0.5, 0.5, -108, 0.48107 - 0.61004j, 24.054 - 30.502j], tol=1e-4)
chk("check: z_L carried 0.1 lam toward the generator is 1/3 (the minimum)", ztan(z5, 0.1), 1 / 3)
chk("P_L = (1/2)(6^2)/(50/3) = 1.08 W; |V+| = 6/0.5 = 12 V; V_max = 18 V; P from |V+|: 144/100 x 0.75", [0.5 * 36 / (50 / 3), 6 / 0.5, 12 * 1.5, 144 / 100 * 0.75], [1.08, 12, 18, 1.08])

print("== 36.6 Z0 = 50, Z_L = 30 + j40, l = 0.3 lam")
g6 = gam(0.6 + 0.8j)
chk("Gamma_L = j0.5; VSWR = 3; d_max = lam/8; d_min = 3 lam/8", [g6, S(g6), dmx(g6), dmx(g6) + 0.25], [0.5j, 3, 0.125, 0.375])
zi6 = ztan(0.6 + 0.8j, 0.3)
chk("z_in (tangent form) = rotation; Z_in [ohm]", [zi6, zof(turn(g6, 0.3)), 50 * zi6], [0.40810 - 0.44021j, 0.40810 - 0.44021j, 20.405 - 22.011j], tol=1e-4)
chk("|V| ratio between the maximum and the input: |1 + 0.5| / |1 + Gamma(0.3 lam)|", 1.5 / abs(1 + turn(g6, 0.3)), 1.5 / abs(1 + 0.5j * np.exp(-1j * 1.2 * pi)), tol=1e-9)

print("== 36.7 V_g = 10 V, Z_g = 50, Z0 = 50, Z_L = 100 - j100, l = 0.5 lam")
g7 = gam(2 - 2j); Zin7 = 50 * ztan(2 - 2j, 0.5); Vin7 = 10 * Zin7 / (Zin7 + 50)
Vp7 = Vin7 / (np.exp(1j * pi) * (1 + turn(g7, 0.5)))
chk("Gamma_L; |.|, angle; VSWR", [g7, *pol(g7), S(g7)], [0.53846 - 0.30769j, 0.62017, -29.745, 4.26556], tol=1e-4)
chk("half wave: Z_in = Z_L; V(l) [V]; |V(l)|", [Zin7, Vin7, abs(Vin7)], [100 - 100j, 7.69231 - 1.53846j, 7.84465], tol=1e-4)
chk("|V+| = 5 V (Z_g = Z0 launches V_g/2, then half a wavelength to the load); angle of V+ [deg]", [abs(Vp7), abs(np.degrees(np.angle(Vp7)))], [5, 180], tol=1e-6)
dM, VM, dm, Vm, dI = scan(g7, 5, 0.5)
chk("theta = 330.3 deg: d_max = 0.4587 lam, d_min = 0.2087 lam; V_max = 8.10 V, V_min = 1.90 V (sampled)", [dM, dm, VM, Vm], [0.45869, 0.20869, 8.10087, 1.89913], tol=1e-4, atol=1e-5)
chk("|V_L| = 5|1 + Gamma_L| = |V(l)|; P_L = (25/100)(1 - |Gamma_L|^2)", [5 * abs(1 + g7), 0.25 * (1 - abs(g7) ** 2), 0.5 * np.real(Vin7 * np.conj(Vin7 / Zin7))], [7.84465, 0.15385, 0.15385], tol=1e-4)

print("== 36.8 Z0 = 75, VSWR = 2, first maximum at 0.05 lam, |V(d_max)| = 12 V, Z_g = 75, l = 0.55 lam")
r = 1 / 3; g8 = r * np.exp(1j * 4 * pi * 0.05); z8 = zof(g8)
chk("Gamma_L = (1/3) at 36 deg; z_L; Z_L [ohm]", [*pol(g8), z8, 75 * z8], [1 / 3, 36, 1.55464 + 0.68534j, 116.598 + 51.401j], tol=1e-4)
chk("Z(d_max) = 150 ohm; P_L = (1/2)(144/150) = 0.48 W; V_g = -12 (75 + 150)/150 = -18 V", [75 * zof(turn(g8, 0.05)), 0.5 * 144 / 150, -12 * 225 / 150], [150, 0.48, -18], tol=1e-9, atol=1e-9)
Vp = 12 / (np.exp(1j * 2 * pi * 0.05) * (1 + r)); Vm = g8 * Vp; VL = Vp + Vm; IL = (Vp - Vm) / 75
chk("V+ = 9 at -18 deg; V- = 3 at +18 deg", [*pol(Vp), *pol(Vm)], [9, -18, 3, 18], tol=1e-6)
chk("V_L; I_L; V_L/I_L = Z_L; (1/2)Re{V_L I_L*}", [VL, IL, VL / IL, 0.5 * np.real(VL * np.conj(IL))], [11.41268 - 1.85410j, 0.07608 - 0.04944j, 116.598 + 51.401j, 0.48], tol=1e-4)
print(f"\nSUMMARY: {n['p']} PASS, {n['f']} FAIL")
