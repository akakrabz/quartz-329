#!/usr/bin/env python3
"""R36 -- independent re-solution of practice/36-vswr.md.
No Gamma(d), no VSWR formula: lines are lumped LC ladders (ABCD products, 4000 sections per lambda/2 sampled
along the line), the voltage amplitude |V(d)| is computed node by node and its maxima and minima are found by
search; loads found from measurements are recovered by inverting the ladder. Page values compared to 0.3%."""
import numpy as np
pi = np.pi; NF = [0, 0]
def chk(name, got, want, tol=3e-3, atol=3e-3):
    ok = np.allclose(np.asarray(got, complex), np.asarray(want, complex), rtol=tol, atol=atol); NF[0 if ok else 1] += 1
    g = np.asarray(got); g = g.astype(complex) if np.iscomplexobj(g) else g.astype(float)
    print(("PASS " if ok else "FAIL ") + f"{name}: computed {np.round(g, 4)}, page {want}")
NS = 8000                                                    # sections per wavelength
def sec(Z0):
    th = 2 * pi / NS; Z = 1j * Z0 * th; Y = 1j * th / Z0
    return np.array([[1 + Z * Y / 2, Z * (1 + Z * Y / 4)], [Y, 1 + Z * Y / 2]], complex)
def profile(Z0, ZL, frac, IL=1.0):
    """V and I at every node from the load (d = 0) to d = frac lambda"""
    M = sec(Z0); n = int(round(frac * NS)); out = np.empty((n + 1, 2), complex)
    v = np.array([ZL * IL, IL], complex) if not np.isinf(ZL) else np.array([1.0, 0.0], complex)
    out[0] = v
    for k in range(n): v = M @ v; out[k + 1] = v
    return np.arange(n + 1) / NS, out
def extremes(Z0, ZL, frac=0.5):
    d, VI = profile(Z0, ZL, frac); V = np.abs(VI[:, 0]); I = np.abs(VI[:, 1])
    return d[np.argmax(V)], d[np.argmin(V)], V.max() / V.min(), d[np.argmax(I)]

print("== 36.1")
res = [extremes(50, Z) for Z in (100, 25, 50 + 50j)]
chk("VSWR for 100, 25, 50+j50 ohm", [r[2] for r in res], [2, 2, 2.62])
chk("first maximum for 100, 25, 50+j50 ohm [lam]", [res[0][0], res[1][0], res[2][0]], [0, 0.25, 0.088], atol=2e-3)
d, VI = profile(50, 50j, 0.5); V = np.abs(VI[:, 0])
chk("j50: max at lam/8, a null at 3 lam/8 (min/max ratio about 0)", [d[np.argmax(V)], d[np.argmin(V)], V.min() / V.max()], [0.125, 0.375, 0], atol=2e-3)
print("== 36.2")
zL = (1 - 0.4j) / (1 + 0.4j)                                  # a load with Gamma_L = 0.4 at -90 deg, found from the ladder below
dM, dm, S, dI = extremes(50, 50 * zL)
chk("d_max, d_min, VSWR, current maximum position", [dM, dm, S, dI], [0.375, 0.125, 7 / 3, 0.125], atol=2e-3)
d, VI = profile(50, 50 * zL, 0.5); V = np.abs(VI[:, 0]); scale = 5 / ((V.max() + V.min()) / 2)   # |V+| = (Vmax + Vmin)/2
chk("with |V+| = 5 V: V_max, V_min [V]; I_max, I_min [A]", [V.max() * scale, V.min() * scale, np.abs(VI[:, 1]).max() * scale, np.abs(VI[:, 1]).min() * scale], [7, 3, 0.14, 0.06])
print("== 36.4"); dM, dm, S, dI = extremes(1, 0.4 - 0.8j)
chk("VSWR; d_min (first); d_max", [S, dm, dM], [4.27, 0.115, 0.365], atol=2e-3)
print("== 36.5")
# invert: from z(d_min) = 1/3 real, go 0.1 lam toward the load with the inverse ladder
Minv = np.linalg.inv(np.linalg.matrix_power(sec(50), int(0.1 * NS)))
VL, IL = Minv @ np.array([50 / 3, 1.0]); ZL = VL / IL
chk("Z_L [ohm]", ZL, 24.1 - 30.5j, atol=0.06)
dM, dm, S, dI = extremes(50, ZL)
chk("check: VSWR 3, first minimum 0.1 lam", [S, dm], [3, 0.1], atol=2e-3)
d, VI = profile(50, ZL, 0.5); V = np.abs(VI[:, 0]); k = 6 / V.min(); I = VI[:, 1] * k
P = 0.5 * np.real(VI[0, 0] * np.conj(VI[0, 1])) * k ** 2
chk("P_L [W]; V_max [V]; |V+| = (Vmax+Vmin)/2 [V]", [P, V.max() * k, (V.max() + V.min()) / 2 * k], [1.08, 18, 12])
print("== 36.6"); dM, dm, S, dI = extremes(50, 30 + 40j)
d, VI = profile(50, 30 + 40j, 0.3)
chk("VSWR; d_max; d_min; Z_in at 0.3 lam [ohm]", [S, dM, dm, VI[-1, 0] / VI[-1, 1]], [3, 0.125, 0.375, 20.4 - 22.0j], atol=0.06)
print("== 36.7")
d, VI = profile(50, 100 - 100j, 0.5); Vin, Iin = VI[-1]; k = 10 / (Vin + 50 * Iin)   # source: V_g = V_in + Z_g I_in
V = np.abs(VI[:, 0]) * abs(k)
chk("V(l) [V]; |V_L| [V]; V_max, V_min [V]; d_max, d_min [lam]", [Vin * k, V[0], V.max(), V.min(), d[np.argmax(V)], d[np.argmin(V)]], [7.69 - 1.54j, 7.84, 8.10, 1.90, 0.459, 0.209], atol=5e-3)
chk("|V+| = (Vmax + Vmin)/2 [V]; P_L [W]", [(V.max() + V.min()) / 2, 0.5 * np.real(VI[0, 0] * np.conj(VI[0, 1])) * abs(k) ** 2], [5, 0.154])
print("== 36.8")
Minv = np.linalg.inv(np.linalg.matrix_power(sec(75), int(0.05 * NS)))
VL, IL = Minv @ np.array([12.0, 12.0 / 150]); ZL = VL / IL     # at d_max: V = 12 V, Z = 75 x 2 = 150 ohm (a maximum: real, largest)
chk("Z_L [ohm]; V_L [V]; I_L [A]; P_L [W]", [ZL, VL, IL, 0.5 * np.real(VL * np.conj(IL))], [116.6 + 51.4j, 11.41 - 1.85j, 0.0761 - 0.0494j, 0.48], atol=0.01)
d, VI = profile(75, ZL, 0.55, IL); Vin, Iin = VI[-1]
chk("V_in [V]; V_g = V_in + 75 I_in [V]; first maximum [lam]", [Vin, Vin + 75 * Iin, d[np.argmax(np.abs(VI[:, 0]))]], [-12, -18, 0.05], atol=0.01)
print(f"\nSUMMARY: {NF[0]} PASS, {NF[1]} FAIL")
