#!/usr/bin/env python3
"""Author's checks for practice/35-smith-chart-examples.md: every number in the answers.
Closed forms of Lectures 34-35: Gamma = (z - 1)/(z + 1), Gamma(d) = Gamma_L exp(-j 2 beta d), z = (1 + Gamma)/(1 - Gamma),
y = 1/z (the opposite point), admittances in parallel add; each line impedance is cross-checked with the tangent form."""
import numpy as np
pi = np.pi
ZI2 = 1.39771 - 1.11335j; n = dict(p=0, f=0)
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
wtg = lambda g: ((pi - np.angle(g)) / (4 * pi)) % 0.5

print("== 35.1 opposite points")
zs = [1 + 1j, 0.5 - 0.5j, 2, 1j]
chk("y = 1/z for (a)-(d)", [1 / z for z in zs], [0.5 - 0.5j, 1 + 1j, 0.5, -1j])
chk("Y = y/50 [mS] for (a)-(d)", [1000 / (50 * z) for z in zs], [10 - 10j, 20 + 20j, 10, -20j])
chk("opposite point: Gamma(y) = -Gamma(z); a quarter wave of line gives the same point", [gam(1 / zs[0]), ztan(zs[0], 0.25)], [-gam(zs[0]), 1 / zs[0]])
chk("(e) z = 0 (short) -> Gamma = -1, opposite Gamma = +1: y infinite (an open in admittance terms)", gam(0), -1)

print("== 35.2 75 ohm line, Z_L = 150 + j75, l = 0.1 lam")
zL = (150 + 75j) / 75; gL = gam(zL); gi = turn(gL, 0.1); zi = zof(gi)
chk("z_L; Gamma_L; |Gamma|, angle; WTG start, end", [zL, gL, *pol(gL), wtg(gL), wtg(gi)], [2 + 1j, 0.4 + 0.2j, 0.44721, 26.565, 0.21310, 0.31310], tol=1e-4)
chk("z_in (rotation) = tangent form; Z_in [ohm]; y_in", [zi, ztan(zL, 0.1), 75 * zi, 1 / zi], [ZI2, ZI2, 75 * ZI2, 1 / ZI2], tol=1e-4)
print(f"   z_in = {zi:.4f}, Z_in = {75 * zi:.3f}, y_in = {1 / zi:.4f}, Gamma_in angle = {np.degrees(np.angle(gi)):.2f}")

print("== 35.3 true or false")
g = 0.4 * np.exp(1.1j)
chk("(a) 0.3 lam toward the load = 0.2 lam toward the generator", turn(g, -0.3), turn(g, 0.2))
chk("(b) opposite point = z a quarter wave away, either direction", [ztan(0.5 + 0.5j, 0.25), ztan(0.5 + 0.5j, -0.25)], [1 / (0.5 + 0.5j)] * 2)
chk("(c) 0.45 + 0.2 = 0.65 -> 0.15 on the WTG scale", (0.45 + 0.2) % 0.5, 0.15)
chk("(d) a rim point stays on the rim: |Gamma| after 0.17 lam for z = j2", abs(turn(gam(2j), 0.17)), 1)
chk("(e) parallel: y = y1 + y2 (Z1 = 50, Z2 = -j50 on a 50 ohm system): y; check 1/(1/Z1 + 1/Z2)/50", [1 + 1j, 1 / (1 / 50 + 1 / (-50j)) / 50], [1 + 1j, 1 / (1 + 1j)])
chk("(f) counter-clockwise is toward the load: z at 0.1 lam toward the load differs from toward the generator", [abs(turn(g, -0.1) - turn(g, 0.1)) > 0.1], [True])

print("== 35.4 Z_in = 25 - j25 on 50 ohm, l = 0.2 lam: the load")
zi4 = 0.5 - 0.5j; gi4 = gam(zi4); gL4 = turn(gi4, -0.2); zL4 = zof(gL4)
chk("Gamma_in; |Gamma|, angle; WTL start, end", [gi4, *pol(gi4), (0.5 - wtg(gi4)) % 0.5, ((0.5 - wtg(gi4)) + 0.2) % 0.5], [-0.2 - 0.4j, 0.44721, -116.565, 0.08810, 0.28810], tol=1e-4)
chk("Gamma_L |.|, angle; z_L; Z_L [ohm]; y_L", [*pol(gL4), zL4, 50 * zL4, 1 / zL4], [0.44721, 27.435, 1.96964 + 1.01461j, 98.482 + 50.731j, 0.40124 - 0.20669j], tol=1e-4)
chk("check: z_L carried 0.2 lam toward the generator is 0.5 - j0.5", ztan(zL4, 0.2), 0.5 - 0.5j)

print("== 35.5 Z_L = 25 + j50, l = 0.1 lam, capacitor -j50 ohm across the input")
zL5 = 0.5 + 1j; zi5 = ztan(zL5, 0.1); yi5 = 1 / zi5; ys = 1j; yt = yi5 + ys; zt = 1 / yt
chk("z_in,TL = rotation; Gamma_L |.|, angle; WTG start, end", [zof(turn(gam(zL5), 0.1)), *pol(gam(zL5)), wtg(gam(zL5)), wtg(gam(zL5)) + 0.1], [zi5, 0.62017, 82.875, 0.13490, 0.23490], tol=1e-4)
chk("z_in,TL; y_in,TL; y_s = j1; y_in; z_in", [zi5, yi5, ys, yt, zt], [3.69504 + 1.40511j, 0.23644 - 0.08991j, 1j, 0.23644 + 0.91009j, 0.26742 - 1.02932j], tol=1e-4)
chk("Z_in [ohm]; Y_in [mS]", [50 * zt, 1000 * yt / 50], [13.371 - 51.466j, 4.7288 + 18.2018j], tol=1e-4)
chk("Z_in = (-j50) || Z_in,TL", 1 / (1 / (-50j) + 1 / (50 * zi5)), 50 * zt)

print("== 35.6 driven line: V_g = 20 V, R_g = 50, Z0 = 50, l = 1.25 lam, Z_L = 100 + j50")
zL6 = 2 + 1j; g6 = gam(zL6); zin6 = ztan(zL6, 1.25); Zin6 = 50 * zin6
Vin = 20 * Zin6 / (Zin6 + 50); Iin = 20 / (Zin6 + 50); P6 = 0.5 * np.real(Vin * np.conj(Iin))
chk("Gamma_L; Gamma_in = -Gamma_L (two and a half turns); z_in = 1/z_L; Z_in [ohm]", [g6, turn(g6, 1.25), zin6, 1 / zL6, Zin6], [0.4 + 0.2j, -0.4 - 0.2j, 0.4 - 0.2j, 0.4 - 0.2j, 20 - 10j], tol=1e-6)
chk("V(l) [V]; |V(l)|, angle; I(l) [A]; |I(l)|, angle", [Vin, *pol(Vin), Iin, *pol(Iin)], [6 - 2j, 6.32456, -18.435, 0.28 + 0.04j, 0.28284, 8.130], tol=1e-4)
chk("<P> = (1/2)|I|^2 R_in = 0.8 W; = (|V_g|^2/8Z0)(1 - |Gamma_L|^2) because Z_g = Z0", [P6, 0.5 * abs(Iin) ** 2 * 20, 400 / 400 * (1 - abs(g6) ** 2)], [0.8, 0.8, 0.8], tol=1e-6)
th = 2 * pi * 1.25; M = np.array([[np.cos(th), 1j * 50 * np.sin(th)], [1j * np.sin(th) / 50, np.cos(th)]])
VL, IL = np.linalg.solve(M, [Vin, Iin])
chk("V_L, I_L from the line's chain matrix; V_L/I_L = Z_L; load power", [VL, IL, VL / IL, 0.5 * np.real(VL * np.conj(IL))], [2 - 14j, -0.04 - 0.12j, 100 + 50j, 0.8], tol=1e-6)

print("== 35.7 main line z_L = 2, total 0.375 lam; open stub 0.1 lam across at d = 0.125 lam")
z1 = ztan(2, 0.125); y1 = 1 / z1; ystub = 1j * np.tan(2 * pi * 0.1); y11 = y1 + ystub
zin7 = ztan(1 / y11, 0.25)
chk("z(0.125 lam) = rotation; y there", [zof(turn(gam(2), 0.125)), z1, y1], [z1, 0.8 - 0.6j, 0.8 + 0.6j], tol=1e-6)
chk("open stub 0.1 lam: y_stub = j tan(36 deg)", ystub, 0.72654j, tol=1e-4)
chk("y11; then a quarter wave more: z_in = 1/z11 = y11; Z_in [ohm]", [y11, zin7, 50 * zin7], [0.8 + 1.32654j, 0.8 + 1.32654j, 40 + 66.327j], tol=1e-4)
chk("Gamma at the input |.|, angle; VSWR on the first 0.25 lam", [*pol(gam(zin7)), (1 + abs(gam(zin7))) / (1 - abs(gam(zin7)))], [0.59997, 62.185, 3.9996], tol=1e-4)
chk("without the stub the input would be z = 1/(0.8 - j0.6) = 0.8 + j0.6", ztan(2, 0.375), 0.8 + 0.6j, tol=1e-6)

print("== 35.8 two branches of different Z0, fed by 0.2 lam of 50 ohm")
ZA = 50 ** 2 / 100; ZB = 1j * 75 * np.tan(pi / 4); YJ = 1 / ZA + 1 / ZB; ZJ = 1 / YJ
chk("Z_A = 25 ohm; Z_B = j75 ohm; Y_J [S]; Z_J [ohm]", [ZA, ZB, YJ, ZJ], [25, 75j, 0.04 - 0.013333j, 22.5 + 7.5j], tol=1e-4)
zJ = ZJ / 50; zin8 = ztan(zJ, 0.2)
chk("z_J; Gamma_J |.|, angle; z_in; Z_in [ohm]", [zJ, *pol(gam(zJ)), zin8, 50 * zin8], [0.45 + 0.15j, 0.39108, 158.839, 2.13434 + 0.50472j, 106.717 + 25.236j], tol=1e-4)
yA, yBw = 50 / ZA, 50 / (1j * 50 * np.tan(pi / 4))
zw = 1 / (yA + yBw); zinw = ztan(zw, 0.2)
chk("the wrong way (stub B normalized as if it were 50 ohm): z_J, Z_in [ohm]", [zw, 50 * zinw], [0.4 + 0.2j, 50 * ztan(0.4 + 0.2j, 0.2)], tol=1e-6)
chk("   its value [ohm] (about 18% off in resistance)", 50 * zinw, 125.916 + 23.078j, tol=1e-4)

print(f"\nSUMMARY: {n['p']} PASS, {n['f']} FAIL")
