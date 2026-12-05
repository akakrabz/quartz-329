#!/usr/bin/env python3
"""R35 -- independent re-solution of practice/35-smith-chart-examples.md.
Neither Gamma(d) = Gamma_L exp(-j 2 beta d) nor the tangent form is used. Every line is a lumped LC ladder of
20000 symmetric sections (ABCD product), shunt elements are 2x2 shunt matrices, and the driven line of 35.6 is
solved from Kirchhoff's law at the source with the ladder's chain matrix. Page values are compared to 0.2%."""
import numpy as np
pi = np.pi; NF = [0, 0]
def chk(name, got, want, tol=2e-3, atol=2e-3):
    ok = np.allclose(np.asarray(got, complex), np.asarray(want, complex), rtol=tol, atol=atol); NF[0 if ok else 1] += 1
    g = np.asarray(got); g = g.astype(complex) if np.iscomplexobj(g) else g.astype(float)
    print(("PASS " if ok else "FAIL ") + f"{name}: computed {np.round(g, 4)}, page {want}")
def ladder(Z0, frac, N=20000):
    if frac == 0: return np.eye(2, dtype=complex)
    th = 2 * pi * frac / N; Z = 1j * Z0 * th; Y = 1j * th / Z0
    return np.linalg.matrix_power(np.array([[1 + Z * Y / 2, Z * (1 + Z * Y / 4)], [Y, 1 + Z * Y / 2]], complex), N)
shunt = lambda Y: np.array([[1, 0], [Y, 1]], complex)
def zin(M, ZL):
    if np.isinf(ZL): V, I = M @ np.array([1.0, 0.0])
    else: V, I = M @ np.array([ZL, 1.0])
    return V / I

print("== 35.1"); chk("y for z = 1+j, 0.5-j0.5, 2, j (Y0 = 1)", [1 / z for z in (1 + 1j, 0.5 - 0.5j, 2, 1j)], [0.5 - 0.5j, 1 + 1j, 0.5, -1j])
chk("a quarter-wave ladder turns z = 1+j into its reciprocal", zin(ladder(1, 0.25), 1 + 1j), 0.5 - 0.5j)
print("== 35.2"); Z = zin(ladder(75, 0.1), 150 + 75j); chk("Z_in [ohm]; y_in", [Z, 75 / Z], [104.8 - 83.5j, 0.44 + 0.35j], atol=0.01)
print("== 35.3"); chk("(a) 0.3 lam backward = 0.2 lam forward: ladder 0.5 lam returns the load", zin(ladder(50, 0.5), 37 - 12j), 37 - 12j)
chk("(d) a reactive load stays reactive after any length", zin(ladder(50, 0.17), 100j).real, 0, atol=1e-6)
print("== 35.4")
M = ladder(50, 0.2); A, B, C, D = M.ravel()
ZL = (B - 25 * (1 - 1j) * D) / (25 * (1 - 1j) * C - A)        # solve (A ZL + B)/(C ZL + D) = Z_in
chk("Z_L [ohm]; y_L", [ZL, 50 / ZL], [98.5 + 50.7j, 0.40 - 0.21j], atol=0.06)
print("== 35.5"); Z = zin(shunt(1 / (-50j)) @ ladder(50, 0.1), 25 + 50j)
chk("Z_in [ohm]; Y_in [mS]", [Z, 1000 / Z], [13.4 - 51.5j, 4.73 + 18.2j], atol=0.06)
print("== 35.6")
M = ladder(50, 1.25)
# source: V_g = V_in + R_g I_in with (V_in, I_in) = M (V_L, I_L) and V_L = Z_L I_L
A, B, C, D = M.ravel(); ZL = 100 + 50j
IL = 20 / ((A * ZL + B) + 50 * (C * ZL + D)); VL = ZL * IL; Vin, Iin = M @ np.array([VL, IL])
chk("Z_in [ohm]; V(l) [V]; I(l) [A]; <P> [W]", [Vin / Iin, Vin, Iin, 0.5 * np.real(Vin * np.conj(Iin))], [20 - 10j, 6 - 2j, 0.28 + 0.04j, 0.80], atol=0.005)
chk("V_L [V]; I_L [A]; load power [W]", [VL, IL, 0.5 * np.real(VL * np.conj(IL))], [2 - 14j, -0.04 - 0.12j, 0.80], atol=0.005)
print("== 35.7")
chk("(a) z at 0.125 lam (Z0 = 50, load 100 ohm)", zin(ladder(50, 0.125), 100) / 50, 0.8 - 0.6j)
ys = 50 / zin(ladder(50, 0.1), np.inf)
chk("(b) open stub 0.1 lam: y_stub", ys, 0.727j)
Z = zin(ladder(50, 0.25) @ shunt(ys / 50) @ ladder(50, 0.125), 100)
chk("(c), (d) y11 = z_in; Z_in [ohm]", [50 / zin(shunt(ys / 50) @ ladder(50, 0.125), 100), Z], [0.8 + 1.327j, 40 + 66.3j], atol=0.06)
chk("(e) without the stub [ohm]", zin(ladder(50, 0.375), 100), 40 + 30j)
print("== 35.8")
ZA = zin(ladder(50, 0.25), 100); ZB = zin(ladder(75, 0.125), 0)
ZJ = 1 / (1 / ZA + 1 / ZB); Z = zin(ladder(50, 0.2), ZJ)
chk("Z_A, Z_B, Z_J [ohm]; Z_in [ohm]", [ZA, ZB, ZJ, Z], [25, 75j, 22.5 + 7.5j, 106.7 + 25.2j], atol=0.06)
ZBw = zin(ladder(50, 0.125), 0); Zw = zin(ladder(50, 0.2), 1 / (1 / ZA + 1 / ZBw))
chk("(d) the wrong normalization (B treated as 50 ohm line) [ohm]", Zw, 125.9 + 23.1j, atol=0.06)
print(f"\nSUMMARY: {NF[0]} PASS, {NF[1]} FAIL")
