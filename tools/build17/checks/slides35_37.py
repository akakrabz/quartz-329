#!/usr/bin/env python3
"""Build 17: every formula, example and inked result taken from the slide decks of Lectures 35-37
(Lect35-Smith Chart, Lect36-VSWR, Lect37-QuarterWave_Matching) and from the course notes 329lect36/37,
as used on the three lecture pages and the new topic pages, recomputed.

numpy only.  Each result is computed with the closed forms of Lecture 34 (Gamma = (z - 1)/(z + 1),
Gamma(d) = Gamma_L exp(-j 2 beta d), z = (1 + Gamma)/(1 - Gamma)) and checked by a second route that uses
neither: the tangent form of the line impedance, or ABCD (chain) matrices of the line sections, or the
voltage pattern sampled from V(d) = V+ e^{j beta d} + V- e^{-j beta d} and searched numerically.
Lines marked INK compare a value read off the Smith chart in the annotated deck with the computed one, to
chart-reading accuracy (0.06). Lines marked SLIP document a slip on a slide or in the notes: the source's
value is shown to disagree with the recomputed one (the page gives the recomputed value; the slip is on the
errata page).
"""
import numpy as np

pi = np.pi; n = dict(p=0, f=0, s=0, i=0)


def chk(label, mine, want, tol=1e-6, atol=1e-9):
    ok = np.allclose(np.asarray(mine, complex), np.asarray(want, complex), rtol=tol, atol=atol)
    n["p" if ok else "f"] += 1
    a = np.asarray(mine); a = a.astype(complex) if np.iscomplexobj(a) else a.astype(float)
    print(("PASS " if ok else "FAIL ") + f"{label}: {np.round(a, 4)}")


def ink(label, mine, inked, atol=0.06):
    ok = np.allclose(np.asarray(mine, complex), np.asarray(inked, complex), rtol=0, atol=atol)
    n["i" if ok else "f"] += 1
    print(("INK  " if ok else "FAIL ") + f"{label}: computed {np.round(np.asarray(mine, complex), 4)} vs ink {np.asarray(inked, complex)}")


def slip(label, source, correct, tol=1e-3):
    differs = not np.allclose(np.asarray(source, complex), np.asarray(correct, complex), rtol=tol, atol=1e-9)
    n["s" if differs else "f"] += 1
    print(("SLIP " if differs else "FAIL ") + f"{label}: source {np.round(np.asarray(source, complex), 4)} vs recomputed {np.round(np.asarray(correct, complex), 4)}")


gam = lambda z: (z - 1) / (z + 1)
zof = lambda g: (1 + g) / (1 - g)
turn = lambda g, frac: g * np.exp(-1j * 4 * pi * frac)            # frac = d/lambda, toward the generator
pol = lambda g: (abs(g), np.degrees(np.angle(g)))
wtg = lambda g: ((pi - np.angle(g)) / (4 * pi)) % 0.5            # "wavelengths toward generator" scale reading


def ztan(z, frac):
    """normalized input impedance by the tangent form (second route)"""
    t = np.tan(2 * pi * frac)
    return (z + 1j * t) / (1 + 1j * z * t)


def abcd(Z0, frac):
    th = 2 * pi * frac
    return np.array([[np.cos(th), 1j * Z0 * np.sin(th)], [1j * np.sin(th) / Z0, np.cos(th)]])


def zin_chain(ZL, sections):
    """input impedance of a cascade of line sections [(Z0, frac), ...] listed from the input to the load"""
    M = np.eye(2, dtype=complex)
    for Z0, frac in sections:
        M = M @ abcd(Z0, frac)
    V, I = M @ np.array([ZL, 1.0])
    return V / I


print("== Lecture 35, slides 2-4: the Gamma plane, rotation, admittance by a half turn")
zt = 0.7 + 0.4j
chk("lambda/2 is a full turn: z(d + lambda/2) = z(d)", ztan(zt, 0.5), zt)
chk("a half turn (lambda/4) gives the reciprocal: z(d + lambda/4) = 1/z(d); and y(d + lambda/4) = z(d)", [ztan(zt, 0.25), 1 / ztan(zt, 0.25)], [1 / zt, zt])
chk("y = (1 - Gamma)/(1 + Gamma) = z evaluated at -Gamma", zof(-gam(zt)), 1 / zt)
chk("landmarks: short Gamma = -1, match Gamma = 0, open Gamma = 1", [gam(0), gam(1), gam(1e12)], [-1, 0, 1])
chk("clockwise toward the generator: angle of Gamma(0.01 lam) - angle of Gamma(0) [deg]", np.degrees(np.angle(turn(0.5 * np.exp(0.3j), 0.01))) - np.degrees(0.3), -7.2)

print("== Lecture 35, Example 1: Z_L = 100 + j50, Z0 = 50, l = 0.4 lam, shunt 100 ohm at the input")
zL = 2 + 1j; gL = gam(zL)
chk("z_L; Gamma_L; |Gamma_L|, angle [deg]", [zL, gL, *pol(gL)], [2 + 1j, 0.4 + 0.2j, 0.44721, 26.565], tol=1e-4)
chk("WTG scale: start 0.2131 lam, end (0.2131 + 0.4) mod 0.5 = 0.1131 lam", [wtg(gL), wtg(turn(gL, 0.4))], [0.21310, 0.11310], tol=1e-4)
zi = zof(turn(gL, 0.4)); yi = 1 / zi; ytot = yi + 0.5; ztot = 1 / ytot
chk("z_in,TL by rotation = by the tangent form = by an ABCD matrix", [zi, ztan(zL, 0.4), zin_chain(100 + 50j, [(50, 0.4)]) / 50], [0.60006 + 0.66340j] * 3, tol=1e-4)
chk("y_in,TL; y_in = y_in,TL + 0.5; z_in = 1/y_in", [yi, ytot, ztot], [0.74991 - 0.82908j, 1.24991 - 0.82908j, 0.55560 + 0.36854j], tol=1e-4)
chk("Z_in [ohm] = parallel combination of 100 ohm and Z_in,TL; Y_in [mS]", [50 * ztot, 1 / (1 / 100 + 1 / (50 * zi)), 1000 * ytot / 50], [27.780 + 18.427j, 27.780 + 18.427j, 24.998 - 16.582j], tol=1e-4)
ink("z_in,TL (ink 0.6 + j0.65)", zi, 0.6 + 0.65j)
ink("y_in,TL (ink 0.75 - j0.82)", yi, 0.75 - 0.82j)
ink("y_in (ink 1.25 - j0.82)", ytot, 1.25 - 0.82j)
ink("z_in,tot (ink 0.55 + j0.35)", ztot, 0.55 + 0.35j)

print("== Lecture 35, Example 2: Z_in = 50 + j50 on a 0.3 lam, 50 ohm line; find the load")
gi = gam(1 + 1j); gL2 = turn(gi, -0.3); zL2 = zof(gL2)
chk("Gamma_in; |Gamma|, angle [deg]; WTL reading of z_in 0.3381 lam; end (0.3381 + 0.3) mod 0.5", [gi, *pol(gi), 0.5 - wtg(gi), (0.5 - wtg(gi) + 0.3) % 0.5], [0.2 + 0.4j, 0.44721, 63.435, 0.33810, 0.13810], tol=1e-4)
chk("Gamma_L: |Gamma|, angle [deg]", pol(gL2), [0.44721, -80.565], tol=1e-4)
chk("z_L, and the check: z_L carried 0.3 lam toward the generator gives back 1 + j1 (tangent form)", [zL2, ztan(zL2, 0.3)], [0.75946 - 0.83762j, 1 + 1j], tol=1e-4)
chk("Z_L [ohm]; y_L; Y_L [mS]", [50 * zL2, 1 / zL2, 1000 / (50 * zL2)], [37.973 - 41.881j, 0.59408 + 0.65522j, 11.882 + 13.104j], tol=1e-4)
ink("z_L (ink 0.75 - j0.85)", zL2, 0.75 - 0.85j)
ink("y_L (ink 0.6 + j0.65)", 1 / zL2, 0.6 + 0.65j)
ink("|Gamma_L| (ink 0.46), angle in units of 100 deg (ink -80 deg)", [abs(gL2), np.degrees(np.angle(gL2)) / 100], [0.46, -0.80])

print("== Lecture 35, Example 3: R_g = 10, L_g = 100 nH, V_g = 100 V, w = 1e8, Z0 = 50, v_p = 1e8, l = 1.5 pi m, R_L = 30 || series C_L = 1 nF")
w = 1e8; ZL3 = 30 + 1 / (1j * w * 1e-9); lam = 2 * pi * 1e8 / w; frac = 1.5 * pi / lam
chk("Z_L = 30 - j10 [ohm]; z_L; lambda = 2 pi [m]; l/lambda", [ZL3, ZL3 / 50, lam, frac], [30 - 10j, 0.6 - 0.2j, 2 * pi, 0.75])
g3 = gam(ZL3 / 50)
chk("(b) Gamma(0) = -0.2308 - j0.1538; |Gamma|, angle [deg]", [g3, *pol(g3)], [-0.23077 - 0.15385j, 0.27735, -146.31], tol=1e-4)
gin3 = turn(g3, frac); zin3 = zof(gin3)
chk("(c) Gamma(l) = -Gamma(0): |Gamma|, angle [deg]; WTG 0.4532 -> 0.2032 lam", [*pol(gin3), wtg(g3), wtg(gin3)], [0.27735, 33.690, 0.45321, 0.20321], tol=1e-4)
chk("(d) z_in = 1/z_L = 1.5 + j0.5 (three quarter waves), by the tangent form and by ABCD; Z_in [ohm]", [zin3, ztan(0.6 - 0.2j, 0.75), zin_chain(ZL3, [(50, 0.75)]) / 50, 50 * zin3], [1.5 + 0.5j, 1.5 + 0.5j, 1.5 + 0.5j, 75 + 25j], tol=1e-6, atol=1e-6)
Zg = 10 + 1j * w * 100e-9; Zin3 = 50 * zin3
Vin = 100 * Zin3 / (Zin3 + Zg); Iin = 100 / (Zin3 + Zg); P = 0.5 * np.real(Vin * np.conj(Iin))
chk("Z_g = 10 + j10 [ohm]; (e) V(l) [V]; |V(l)|, angle [deg]", [Zg, Vin, *pol(Vin)], [10 + 10j, 85.799 - 5.9172j, 86.003, -3.945], tol=1e-4)
chk("(f) I(l) = 100/(85 + j35) [A]; |I(l)|, angle [deg]", [Iin, *pol(Iin)], [1.00592 - 0.41420j, 1.08785, -22.380], tol=1e-4)
chk("(g) <P> = (1/2)|I|^2 R_in = (1/2)(100^2)(75)/(85^2 + 35^2) [W]", [P, 0.5 * 100 ** 2 * 75 / (85 ** 2 + 35 ** 2)], [44.379, 44.379], tol=1e-4)
slip("slide 11 ink: <P> = (1/2)(75 x 100)/(85^2 + 35^2) W (one factor of 100 missing)", 0.5 * 75 * 100 / (85 ** 2 + 35 ** 2), P)
# the load gets the same power: V(0), I(0) through the line's chain matrix (no Gamma)
M = abcd(50, 0.75); VL, IL = np.linalg.solve(M, np.array([Vin, Iin]))
chk("load power from V(0), I(0) obtained by inverting the line's ABCD matrix [W]; V(0)/I(0) [ohm]", [0.5 * np.real(VL * np.conj(IL)), VL / IL], [44.379, 30 - 10j], tol=1e-4)
ink("(a) z_L (ink 0.6 - j0.2); (b) |Gamma_L| (ink 0.28); (c) angle Gamma_in /100 deg (ink 35 deg); (d) z_in (ink 1.5 + j0.5)", [ZL3 / 50, abs(g3), np.degrees(np.angle(gin3)) / 100, zin3], [0.6 - 0.2j, 0.28, 0.35, 1.5 + 0.5j])

print("== Lecture 35, Example 4: Gamma_L = 0.5, l = 0.5 lam, branch at d = 0.2 lam: 0.3 lam line with Gamma_Ls = -0.5")
g1 = turn(0.5, 0.2); g2 = turn(-0.5, 0.3)
zi1, zi2 = zof(g1), zof(g2); yi1, yi2 = 1 / zi1, 1 / zi2; y11 = yi1 + yi2
chk("z_L1 = 3, z_L2 = 1/3 (slide 17: Z_Ls = 50/3 = 16.67 ohm)", [zof(0.5), zof(-0.5), 50 * zof(-0.5)], [3, 1 / 3, 16.6667], tol=1e-4)
chk("step 1: Gamma_in1 at -144 deg; z_in1; y_in1", [np.degrees(np.angle(g1)), zi1, yi1], [-144, 0.36425 - 0.28547j, 1.70075 + 1.33290j], tol=1e-4)
chk("step 2: Gamma_in2 at -36 deg; z_in2; y_in2", [np.degrees(np.angle(g2)), zi2, yi2], [-36, 1.70075 - 1.33290j, 0.36425 + 0.28547j], tol=1e-4)
chk("both branches by the tangent form", [ztan(3, 0.2), ztan(1 / 3, 0.3)], [zi1, zi2])
chk("step 3: y11 = y_in1 + y_in2; WTG of y11 0.2100 lam", [y11, wtg(gam(y11))], [2.06500 + 1.61837j, 0.20998], tol=1e-4)
yin4 = zof(turn(gam(y11), 0.3)); zin4 = 1 / yin4
chk("step 4: y_in after 0.3 lam (admittance rotates like impedance); z_in; Z_in [ohm]", [yin4, zin4, 50 * zin4], [0.28394 + 0.05772j, 3.38216 - 0.68754j, 169.108 - 34.377j], tol=1e-4)
Z11 = 1 / (1 / (50 * zi1) + 1 / (50 * zi2))
chk("Z_in from Z11 = Z_in1 || Z_in2 through a 0.3 lam ABCD section [ohm]", zin_chain(Z11, [(50, 0.3)]), 169.108 - 34.377j, tol=1e-4)
ink("y_in1 (ink 1.7 + j1.4), y_in2 (ink 0.35 + j0.28), y11 (ink 2.05 + j1.68)", [yi1, yi2, y11], [1.7 + 1.4j, 0.35 + 0.28j, 2.05 + 1.68j], atol=0.07)
ink("WTG start of y11 (ink 0.209 lam); end (0.509 mod 0.5) = 0.009 lam", [wtg(gam(y11)), (wtg(gam(y11)) + 0.3) % 0.5], [0.209, 0.009], atol=0.003)
ink("z_in (ink 3.5 - j0.6): chart reading near the rim, read to 0.15", zin4, 3.5 - 0.6j, atol=0.15)
chk("when the branch lines differ in Z0 (ink note): Y_in1 = y_in1/Z01, Y_in2 = y_in2/Z02 add in siemens (example: Z02 = 75 ohm)",
    1 / (1 / (50 * zi1) + 1 / (75 * zi2)), 1 / (yi1 / 50 + yi2 / 75))

print("== Lecture 36, slides 2-5, 8, 10: standing-wave pattern and VSWR")
for G, S_want, dm_want in ((0.75 * np.exp(1j * pi / 4), 7, 1 / 16), (0.5 * np.exp(1j * pi / 4), 3, 1 / 16)):
    d = np.linspace(0, 1, 200001)
    V = np.abs(np.exp(1j * 2 * pi * d) + G * np.exp(-1j * 2 * pi * d))     # |V(d)| with V+ = 1, sampled
    I = np.abs(np.exp(1j * 2 * pi * d) - G * np.exp(-1j * 2 * pi * d))     # Z0 |I(d)|
    k = np.argmax(V[d < 0.5]); kmin = np.argmin(V[d < 0.5]); ki = np.argmax(I[d < 0.5])
    chk(f"Gamma = {abs(G)} e^(j pi/4): Vmax, Vmin; VSWR = Vmax/Vmin = (1+|G|)/(1-|G|)", [V.max(), V.min(), V.max() / V.min(), (1 + abs(G)) / (1 - abs(G))], [1 + abs(G), 1 - abs(G), S_want, S_want], tol=1e-5)
    chk("   first Vmax at d = lam theta/(4 pi) = lam/16, first Vmin a quarter wave later; current maximum at the voltage minimum", [d[k], d[kmin], d[ki]], [dm_want, dm_want + 0.25, dm_want + 0.25], tol=1e-3, atol=1e-4)
chk("slide 5 ink: Vmax = 1.75|V+|, Vmin = 0.25|V+| for |Gamma| = 0.75; |V(0)|, Z0|I(0)| on slide 4's plots", [1.75, 0.25, abs(1 + 0.75 * np.exp(1j * pi / 4)), abs(1 - 0.75 * np.exp(1j * pi / 4))], [1.75, 0.25, 1.6196, 0.7084], tol=1e-4)
chk("slide 6: |Gamma| = 1 (z = jx) gives VSWR infinite; slide 7: Gamma = 0 gives VSWR = 1", [abs(gam(0.7j)), (1 + 0) / (1 - 0)], [1, 1])
S = 2.62; zmax = zof(gam(S))
chk("z(d_max) = VSWR and y(d_min) = VSWR: z at Gamma = +|Gamma|, 1/z at Gamma = -|Gamma|", [zof(abs(gam(S))), 1 / zof(-abs(gam(S)))], [S, S])
chk("challenge (slide 9): Z_L = Z0 gives VSWR = 1 whatever Z_g", (1 + abs(gam(1))) / (1 - abs(gam(1))), 1)

print("== Lecture 36, example (slides 11-12): Z0 = 50, Z_L = 100 + j40, l = 0.125 lam")
zL6 = 2 + 0.8j; g6 = gam(zL6); S6 = (1 + abs(g6)) / (1 - abs(g6))
chk("z_L; Gamma_L; |Gamma|, angle [deg]; VSWR", [zL6, g6, *pol(g6), S6], [2 + 0.8j, 0.37759 + 0.16598j, 0.41246, 23.728, 2.40403], tol=1e-4)
chk("VSWR = z(d_max), the real crossing of the |Gamma| circle", zof(turn(g6, np.angle(g6) / (4 * pi))), S6)
zi6 = zof(turn(g6, 0.125))
chk("z_in by rotation = by the tangent form; Z_in [ohm]; WTG 0.2170 + 0.125 = 0.3420 lam", [zi6, ztan(zL6, 0.125), 50 * zi6, wtg(g6), wtg(g6) + 0.125], [0.99010 - 0.90099j, 0.99010 - 0.90099j, 49.505 - 45.050j, 0.21704, 0.34204], tol=1e-4)
ink("Gamma_L (ink 0.42 at 24 deg, angle /100), VSWR (ink 2.4)", [abs(g6), np.degrees(np.angle(g6)) / 100, S6], [0.42, 0.24, 2.4])
ink("z_in real part (ink 1)", zi6.real, 1.0)
slip("slide 12 ink: z_in = 1 - j0.85 read off the chart (formula: 0.990 - j0.901)", 1 - 0.85j, zi6, tol=0.03)

print("== Notes 329lect36, Examples 1-4: VSWR = 4, d_min = 0.125 lam, V(d_min) = 20 V, Z0 = 50, Zg = 50, l = 0.625 lam")
S = 4; rho = (S - 1) / (S + 1); gLn = -rho * np.exp(1j * 4 * pi * 0.125); zLn = zof(gLn)
chk("|Gamma_L| = 0.6; z(d_min) = 1/4; z_L = 0.4706 - j0.8824; Z_L [ohm]", [rho, 1 / S, zLn, 50 * zLn], [0.6, 0.25, 0.47059 - 0.88235j, 23.529 - 44.118j], tol=1e-4)
chk("z_L carried back to d_min by the tangent form is 0.25 (real, a minimum)", ztan(zLn, 0.125), 0.25)
chk("Ex. 1(b): P_L = (1/2) 20^2 / 12.5 = 16 W", 0.5 * 20 ** 2 / 12.5, 16)
chk("Ex. 2: Vin = -V(d_min) (half wave), Vg = Vin (Zg + Zin)/Zin = -100 V", -20 * (50 + 12.5) / 12.5, -100)
Vp = 20 / (np.exp(1j * pi / 4) * (1 - rho)); Vm = gLn * Vp
chk("Ex. 3: V+ = 50 e^(-j pi/4), V- = Gamma_L V+ = -30 e^(j pi/4)", [Vp, Vm], [50 * np.exp(-1j * pi / 4), -30 * np.exp(1j * pi / 4)])
VLn, ILn = Vp + Vm, (Vp - Vm) / 50
chk("Ex. 4: V_L = V+ + V-, I_L = (V+ - V-)/Z0; V_L/I_L = Z_L; (1/2)Re{V_L I_L*} = 16 W", [VLn, ILn, VLn / ILn, 0.5 * np.real(VLn * np.conj(ILn))], [14.1421 - 56.5685j, 1.13137 - 0.28284j, 23.529 - 44.118j, 16], tol=1e-4)
slip("notes p. 8: V(d) = V+ e^(j beta d) - V- e^(-j beta d) would give V(0) = V+ - V- (not the notes' own V_L)", Vp - Vm, VLn)

print("== Lecture 37, slide 2: average power on a lossless line")
Vp, GL, Z0 = 10.0, 0.5 * np.exp(0.7j), 50.0
d = 0.137; V = Vp * np.exp(1j * 2 * pi * d) * (1 + turn(GL, d)); I = Vp / Z0 * np.exp(1j * 2 * pi * d) * (1 - turn(GL, d))
chk("<P(d)> = (1/2)Re{V I*} = |V+|^2/2Z0 - |V-|^2/2Z0 = |V+|^2 (1 - |Gamma_L|^2)/2Z0, the same at every d", [0.5 * np.real(V * np.conj(I)), Vp ** 2 / (2 * Z0) * (1 - abs(GL) ** 2)], [0.75, 0.75])
chk("hint Re[z - z*] = 0: the cross terms are imaginary", np.real(GL * np.exp(-0.3j) - np.conj(GL * np.exp(-0.3j))), 0, atol=1e-12)

print("== Lecture 37, slides 6-9 and 15-16: the quarter-wave matching transformer")
for ZL in (25.0, 100.0, 30 + 60j, 50 + 50j):
    g = gam(ZL / 50); th = np.angle(g) % (2 * pi); S = (1 + abs(g)) / (1 - abs(g))
    dmax = th / (4 * pi) % 0.5; dmin = (dmax + 0.25) % 0.5
    for dq, Z2 in ((dmax, 50 * S), (dmin, 50 / S)):
        Zq = np.sqrt(50 * Z2)
        Z2c = zin_chain(ZL, [(50, dq)])
        chk(f"Z_L = {ZL}: at d = {dq:.4f} lam, Z2 is real = {Z2:.3f}; Zq = sqrt(Z0 Z2) = {Zq:.3f}; matched input = 50", [Z2c, zin_chain(ZL, [(Zq, 0.25), (50, dq)])], [Z2, 50], tol=1e-6, atol=1e-6)
chk("resistive load: d_q = 0 (Z_L > Z0, a maximum at the load), Zq = sqrt(Z_L Z0); notes Ex. 1: Zq = sqrt(25 x 50) = 35.36 ohm", [np.sqrt(25 * 50), zin_chain(25.0, [(np.sqrt(1250), 0.25)])], [35.3553, 50], tol=1e-5)
zq = 0.6 + 1.2j; gq = gam(zq); Sq = (1 + abs(gq)) / (1 - abs(gq)); dM = np.angle(gq) / (4 * pi)
chk("slide 10 design: Gamma_L = 0.2 + j0.6; |Gamma|, angle [deg]; VSWR", [gq, *pol(gq), Sq], [0.2 + 0.6j, 0.63246, 71.565, 4.44152], tol=1e-4)
chk("   d_max = 0.0994 lam, z = 4.4415, Zq = 105.37 ohm; d_min = 0.3494 lam, z = 0.22515, Zq = 23.72 ohm",
    [dM, zof(turn(gq, dM)), 50 * np.sqrt(Sq), dM + 0.25, zof(turn(gq, dM + 0.25)), 50 / np.sqrt(Sq)], [0.099396, 4.44152, 105.375, 0.349396, 0.225148, 23.7249], tol=1e-4)
chk("   slide 8's d_q from theta: d_max = lam theta/4pi; d_min = lam theta/4pi + lam/4 (mod lam/2)", [np.angle(gq) / (4 * pi), (np.angle(gq) / (4 * pi) + 0.25) % 0.5], [0.099396, 0.349396], tol=1e-4)
chk("notes Ex. 2: Z_L = 50 + j50: VSWR 2.618, d1 = 0.25 - 0.162 = 0.0881 lam, Z(d1) = 130.9 ohm, Zq = 80.9 ohm",
    [(1 + abs(gam(1 + 1j))) / (1 - abs(gam(1 + 1j))), np.angle(gam(1 + 1j)) / (4 * pi), zin_chain(50 + 50j, [(50, np.angle(gam(1 + 1j)) / (4 * pi))]), 50 * np.sqrt(2.618034)], [2.618034, 0.088104, 130.902, 80.902], tol=1e-4)

print("== Lecture 37, slides 12-14: z_L = 4 matched at the nearest voltage minimum")
g4 = gam(4.0)
chk("Gamma_L = 0.6 (real, positive: a voltage maximum at the load); nearest minimum at d_q = lam/4; z2 = 0.25", [g4, (np.angle(g4) / (4 * pi) + 0.25) % 0.5, zof(turn(g4, 0.25))], [0.6, 0.25, 0.25])
chk("segment 2: Zq = Z0 sqrt(z2) = 0.5 Z0; load normalized to Zq = 0.5; input normalized to Zq = 2; Z_in,2 = 2 Zq = Z0", [np.sqrt(0.25), 0.25 / 0.5, ztan(0.5, 0.25), 2 * 0.5], [0.5, 0.5, 2, 1])
chk("VSWR in segments 3, 2, 1 = 4, 2, 1", [(1 + 0.6) / (1 - 0.6), (1 + abs(gam(0.5))) / (1 - abs(gam(0.5))), 1.0], [4, 2, 1])
chk("the whole cascade by ABCD: Z_in = 50 ohm", zin_chain(200.0, [(25.0, 0.25), (50.0, 0.25)]), 50)
chk("challenge (slide 12): Gamma in segment 3 has |Gamma| = 0.6, not 1 (so (d) is the false statement); d_q + lam/2 still matches",
    [abs(turn(g4, 0.1)), zin_chain(200.0, [(25.0, 0.25), (50.0, 0.75)])], [0.6, 50])

print("== Lecture 37, slide 11: anti-reflection coating (air n = 1, glass n = 1.8, MgF2 n = 1.38)")
chk("ideal coating index sqrt(1 x 1.8); bare-glass power reflectance; with a quarter-wave MgF2 layer", [np.sqrt(1.8), ((1.8 - 1) / (1.8 + 1)) ** 2, ((1.8 - 1.38 ** 2) / (1.8 + 1.38 ** 2)) ** 2], [1.34164, 0.081633, 0.000794], tol=1e-3)

print(f"\nSUMMARY: {n['p']} PASS, {n['i']} INK (chart readings within reading accuracy), {n['s']} SLIP (documented slips), {n['f']} FAIL")
