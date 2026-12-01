#!/usr/bin/env python3
"""Author's checks for practice/34-line-impedance-and-reflection-coefficient.md: every number in the answers.
Closed forms of Lecture 34: Gamma_L = (Z_L - Z0)/(Z_L + Z0), Gamma(d) = Gamma_L exp(-j 2 beta d),
z = (1 + Gamma)/(1 - Gamma); each is cross-checked against the tangent form of the line impedance."""
import numpy as np
pi = np.pi; n = dict(p=0, f=0)
def chk(label, mine, want, tol=1e-6, atol=1e-9):
    ok = np.allclose(np.asarray(mine, complex), np.asarray(want, complex), rtol=tol, atol=atol)
    n["p" if ok else "f"] += 1
    a = np.asarray(mine); a = a.astype(complex) if np.iscomplexobj(a) else a.astype(float)
    print(("PASS " if ok else "FAIL ") + f"{label}: {np.round(a, 5)}")
gam = lambda z: (z - 1) / (z + 1)
zof = lambda g: (1 + g) / (1 - g)
turn = lambda g, frac: g * np.exp(-1j * 4 * pi * frac)              # frac = d/lambda toward the generator
ztan = lambda z, frac: (z + 1j * np.tan(2 * pi * frac)) / (1 + 1j * z * np.tan(2 * pi * frac))
pol = lambda g: (abs(g), np.degrees(np.angle(g)))

print("== 34.1 five loads on 50 ohm")
G = [gam(150 / 50), gam(0), gam(1e15), gam(1j), gam((50 - 50j) / 50)]
chk("Gamma_L (a)-(e)", G, [0.5, -1, 1, 1j, 0.2 - 0.4j])
chk("(d) polar: 1 at 90 deg; (e) polar: |G|, angle [deg]", [*pol(G[3]), *pol(G[4])], [1, 90, 0.44721, -63.435], tol=1e-4)
chk("z_L (a), (d), (e)", [150 / 50, 50j / 50, (50 - 50j) / 50], [3, 1j, 1 - 1j])

print("== 34.2 true or false: 75 ohm line, 25 ohm load")
GL = gam(25 / 75)
chk("Gamma_L; (a) |Gamma| at four points", [GL] + [abs(turn(GL, f)) for f in (0.03, 0.2, 0.33, 0.47)], [-0.5, 0.5, 0.5, 0.5, 0.5])
chk("(b) Gamma(lam/4) = +0.5 (not Gamma_L); (c) Gamma(lam/2) = Gamma_L; (e) Gamma(lam/8) = +j0.5", [turn(GL, 0.25), turn(GL, 0.5), turn(GL, 0.125)], [0.5, -0.5, 0.5j])
chk("(d) angle falls toward the generator: angle at d = 0.01 lam minus angle at 0 [deg] (= -7.2)", np.degrees(np.angle(turn(0.5 * np.exp(1j), 0.01)) - 1.0), -7.2)
chk("(f) Z(0), Z(lam/4) [ohm] differ", [75 * zof(turn(GL, 0)), 75 * zof(turn(GL, 0.25)), 75 ** 2 / 25], [25, 225, 225])

print("== 34.3 find the error: 50 ohm, Z_L = 50 + j50, d = lam/8")
zL = 1 + 1j; GL = gam(zL)
chk("Gamma_L rectangular; |Gamma|, angle [deg]", [GL, *pol(GL)], [0.2 + 0.4j, 0.44721, 63.435], tol=1e-4)
gw = GL * np.exp(+1j * pi / 2); gr = turn(GL, 0.125)
chk("student (counter-clockwise): Gamma, angle [deg], z, Z [ohm]", [gw, np.degrees(np.angle(gw)), zof(gw), 50 * zof(gw)], [-0.4 + 0.2j, 153.435, 0.4 + 0.2j, 20 + 10j], tol=1e-4)
chk("correct (clockwise): Gamma, angle [deg], z, Z [ohm]; tangent form", [gr, np.degrees(np.angle(gr)), zof(gr), 50 * zof(gr), ztan(zL, 0.125)], [0.4 - 0.2j, -26.565, 2 - 1j, 100 - 50j, 2 - 1j], tol=1e-4)
chk("the wrong value is y(lam/8) = 1/z(lam/8), and also z(3 lam/8)", [1 / zof(gr), zof(turn(GL, 0.375))], [0.4 + 0.2j, 0.4 + 0.2j])

print("== 34.4 multiple choice")
chk("(a) centre is z = 1; (b) resistive loads have Im Gamma = 0; (c) capacitive -> Im Gamma < 0; (e) lam/2 is a full turn",
    [zof(0), gam(3.0).imag, gam(0.7 - 1.3j).imag < 0, turn(0.3 + 0.2j, 0.5)], [1, 0, 1, 0.3 + 0.2j])
chk("(e) the opposite point is reached after lam/4", turn(0.3 + 0.2j, 0.25), -(0.3 + 0.2j))

print("== 34.5 a capacitive load at four distances: 75 ohm, Z_L = 45 - j60")
Z0 = 75.0; zL = (45 - 60j) / Z0; GL = gam(zL)
chk("(a) z_L, Gamma_L, |Gamma|, angle [deg]", [zL, GL, *pol(GL)], [0.6 - 0.8j, -0.5j, 0.5, -90])
g8, g4, g38 = turn(GL, 0.125), turn(GL, 0.25), turn(GL, 0.375)
chk("(b) Gamma at lam/8, lam/4, 3lam/8", [g8, g4, g38], [-0.5, 0.5j, 0.5])
chk("    Z there [ohm]; tangent form", [Z0 * zof(g8), Z0 * zof(g4), Z0 * zof(g38), Z0 * ztan(zL, 0.125), Z0 * ztan(zL, 0.25), Z0 * ztan(zL, 0.375)], [25, 45 + 60j, 225, 25, 45 + 60j, 225])
chk("(c) y(lam/4) = z_L; Y(lam/4) [mS]", [1 / zof(g4), 1e3 / (Z0 * zof(g4))], [0.6 - 0.8j, 8 - 10.6667j], tol=1e-5)
chk("(d) purely resistive first at lam/8: 25 ohm = Z0 (1-|G|)/(1+|G|); 225 = Z0 (1+|G|)/(1-|G|); product = Z0^2", [Z0 * (1 - 0.5) / (1 + 0.5), Z0 * (1 + 0.5) / (1 - 0.5), 25 * 225], [25, 225, Z0 ** 2])

print("== 34.6 the load from the input: 100 ohm line, l = 5 lam/8, Z_in = 80 + j60")
Z0 = 100.0; zin = (80 + 60j) / Z0; Gin = gam(zin)
chk("(a) z_in, Gamma_in, |Gamma|, angle [deg]", [zin, Gin, *pol(Gin)], [0.8 + 0.6j, 1j / 3, 1 / 3, 90])
chk("(b) 2 beta l [deg] and what is left after a full turn", [720 * 5 / 8, 720 * 5 / 8 - 360], [450, 90])
GL = Gin * np.exp(+1j * 4 * pi * 5 / 8)                              # toward the load: counter-clockwise
chk("(c) Gamma_L, z_L, Z_L [ohm]", [GL, zof(GL), Z0 * zof(GL)], [-1 / 3, 0.5, 50])
chk("(d) y_L, its Gamma-plane point, Y_L [mS]", [1 / zof(GL), -GL, 1e3 / (Z0 * zof(GL))], [2, 1 / 3, 20])
chk("(e) forward check: Gamma(5 lam/8) from Gamma_L; tangent form of z_in", [turn(GL, 5 / 8), ztan(0.5, 5 / 8)], [1j / 3, 0.8 + 0.6j])
chk("(f) one more lam/8 (l = 3 lam/4): Gamma, Z_in [ohm] = Z0^2/Z_L", [turn(GL, 0.75), Z0 * zof(turn(GL, 0.75)), Z0 ** 2 / 50], [1 / 3, 200, 200])

print("== 34.7 a driven line: 20 V behind 10 + j30 ohm, 50 ohm line, 0.75 m at 100 MHz (v = 2e8), 25 ohm load")
Z0, ZL, Zg, Vg = 50.0, 25.0, 10 + 30j, 20.0; lam = 2e8 / 100e6; l = 0.75; bl = 2 * pi * l / lam
GL = gam(ZL / Z0); Gl = GL * np.exp(-2j * bl); Zl = Z0 * zof(Gl)
chk("(a) lambda [m], l/lambda, beta l [deg], 2 beta l [deg]", [lam, l / lam, np.degrees(bl), np.degrees(2 * bl)], [2, 0.375, 135, 270])
chk("(b) Gamma_L, Gamma(l), |Gamma(l)|, angle [deg]", [GL, Gl, *pol(Gl)], [-1 / 3, -1j / 3, 1 / 3, -90])
chk("(c) z(l), Z(l) [ohm]; tangent form", [zof(Gl), Zl, Z0 * ztan(ZL / Z0, 0.375)], [0.8 - 0.6j, 40 - 30j, 40 - 30j])
Il = Vg / (Zg + Zl); Vl = Il * Zl
chk("(d) I(l) [A], V(l) [V], |V(l)|, angle [deg]", [Il, Vl, *pol(Vl)], [0.4, 16 - 12j, 20, -36.870], tol=1e-5)
Vp = Vl / (np.exp(1j * bl) * (1 + Gl))
chk("(e) V+ [V], |V+|, angle [deg]", [Vp, *pol(Vp)], [-16.9706 - 8.4853j, 18.9737, -153.435], tol=1e-5)
VL = Vp * (1 + GL); IL = Vp * (1 - GL) / Z0
chk("(f) V_L [V], |V_L|, angle [deg]; I_L [A], |I_L|; V_L/I_L [ohm]", [VL, *pol(VL), IL, abs(IL), VL / IL], [-11.3137 - 5.6569j, 12.6491, -153.435, -0.45255 - 0.22627j, 0.50596, 25], tol=1e-4)
chk("    surds: |V+| = 6 sqrt(10), |V_L| = 4 sqrt(10)", [abs(Vp), abs(VL)], [6 * np.sqrt(10), 4 * np.sqrt(10)])
chk("(g) P_L = |V_L|^2/2R_L [W]; P_in = 1/2 |I(l)|^2 Re Z(l) [W]; 1/2 Re{V(l) I(l)*}; available |Vg|^2/8Rg [W]",
    [abs(VL) ** 2 / (2 * ZL), 0.5 * abs(Il) ** 2 * Zl.real, 0.5 * np.real(Vl * np.conj(Il)), Vg ** 2 / (8 * Zg.real)], [3.2, 3.2, 3.2, 5])
chk("    KVL at the source: V(l) + Zg I(l) = Vg", Vl + Zg * Il, 20)
chk("    V_L(t) = 12.65 cos(wt - 153.4 deg): at wt = 153.435 deg it equals |V_L|", np.real(VL * np.exp(1j * np.radians(153.435))), 12.6491, tol=1e-5)

print("== 34.8 a series RLC load at three frequencies: Z0 = 50, R = 50, L = 0.5 uH, C = 50 pF")
Z0, R, L, C = 50.0, 50.0, 0.5e-6, 50e-12
chk("resonance 1/sqrt(LC) [rad/s]", 1 / np.sqrt(L * C), 2e8)
res = []
for w in (1e8, 2e8, 4e8):
    Z = R + 1j * w * L + 1 / (1j * w * C); g = gam(Z / Z0); res.append((w * L, 1 / (w * C), Z, g))
chk("(a) wL, 1/wC [ohm] at 1e8, 2e8, 4e8", [x for r_ in res for x in r_[:2]], [50, 200, 100, 100, 200, 50])
chk("    Z_load [ohm]", [r_[2] for r_ in res], [50 - 150j, 50, 50 + 150j])
chk("    Gamma_L", [r_[3] for r_ in res], [(9 - 6j) / 13, 0, (9 + 6j) / 13])
chk("    decimals and polar: 0.692 -+ j0.462, |G| = 0.832, angle -+33.69 deg", [res[0][3], *pol(res[0][3]), res[2][3], *pol(res[2][3])], [0.69231 - 0.46154j, 0.83205, -33.690, 0.69231 + 0.46154j, 0.83205, 33.690], tol=1e-4)
chk("(b) reflected power fraction |Gamma|^2 at the three frequencies", [abs(r_[3]) ** 2 for r_ in res], [9 / 13, 0, 9 / 13])
chk("    9/13 as a decimal; transmitted fraction", [9 / 13, 4 / 13], [0.69231, 0.30769], tol=1e-4)
gb = res[2][3]; g8 = turn(gb, 0.125)
chk("(c) at 4e8, d = lam/8: Gamma, |G|, angle [deg], z, Z [ohm], y", [g8, *pol(g8), zof(g8), Z0 * zof(g8), 1 / zof(g8)], [(6 - 9j) / 13, 0.83205, -56.310, 0.4 - 1.8j, 20 - 90j, 0.11765 + 0.52941j], tol=1e-4)
chk("    tangent form of z(lam/8) for z_L = 1 + j3", ztan(1 + 3j, 0.125), 0.4 - 1.8j)
lam = 2e8 / (4e8 / (2 * pi))
chk("(d) f [MHz], lambda [m], lam/8 [m] at 4e8 rad/s with v = 2e8 m/s", [4e8 / (2 * pi) / 1e6, lam, lam / 8], [63.662, 3.14159, 0.39270], tol=1e-4)
dfrac = np.angle(gb) / (4 * pi)
chk("(e) first purely resistive point: d/lambda, d [m], z, Z [ohm]", [dfrac, dfrac * lam, zof(turn(gb, dfrac)), Z0 * zof(turn(gb, dfrac))], [0.046792, 0.14700, 10.9083, 545.42], tol=1e-4)
chk("    = (1+|G|)/(1-|G|) with |G| = 3/sqrt(13)", (1 + 3 / np.sqrt(13)) / (1 - 3 / np.sqrt(13)), 10.9083, tol=1e-5)
print(f"\nSUMMARY: {n['p']} PASS, {n['f']} FAIL")
