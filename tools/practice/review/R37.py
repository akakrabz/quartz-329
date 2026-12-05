#!/usr/bin/env python3
"""R37 -- independent re-solution of practice/37-quarter-wave-matching.md.
Neither the quarter-wave formula nor the d_max formula is used to check the designs: each section is a lumped LC
ladder (ABCD product of 20000 sections), the matching positions are found by scanning the line for the points where
the line impedance is real, and powers come from V and I at the load. Page values are compared to 0.3%."""
import numpy as np
pi = np.pi; NF = [0, 0]
def chk(name, got, want, tol=3e-3, atol=3e-3):
    ok = np.allclose(np.asarray(got, complex), np.asarray(want, complex), rtol=tol, atol=atol); NF[0 if ok else 1] += 1
    g = np.asarray(got); g = g.astype(complex) if np.iscomplexobj(g) else g.astype(float)
    print(("PASS " if ok else "FAIL ") + f"{name}: computed {np.round(g, 4)}, page {want}")
def ladder(Z0, frac, N=20000):
    if frac == 0: return np.eye(2, dtype=complex)
    th = 2 * pi * frac / N; Z = 1j * Z0 * th; Y = 1j * th / Z0
    return np.linalg.matrix_power(np.array([[1 + Z * Y / 2, Z * (1 + Z * Y / 4)], [Y, 1 + Z * Y / 2]], complex), N)
def zin(M, ZL):
    V, I = M @ np.array([ZL, 1.0]); return V / I
def real_points(Z0, ZL, n=4000):
    """positions in [0, lam/2) where the line impedance is real, by scanning the sign of Im Z"""
    M = ladder(Z0, 0.5 / n, N=50); v = np.array([ZL, 1.0], complex); pts = []; prev = None
    for k in range(n + 1):
        Z = v[0] / v[1]
        if prev is not None and np.sign(Z.imag) != np.sign(prev[1].imag) and abs(Z) < 1e6:
            pts.append(((k - 0.5) / n * 0.5, (Z.real + prev[1].real) / 2))
        prev = (k, Z); v = M @ v
    return pts

print("== 37.1")
for S, want in ((1.5, 0.04), (2, 1 / 9), (3, 0.25), (3 + 2 * np.sqrt(2), 0.5)):
    ZL = 50 * S                                               # a resistive load with that VSWR
    VL, IL = ZL, 1.0; Pl = 0.5 * VL * IL
    # forward power from V+ = (V + Z0 I)/2 at the load
    Vp = (VL + 50 * IL) / 2; Pf = abs(Vp) ** 2 / 100
    chk(f"VSWR {S:.3g}: fraction reflected (Pf - PL)/Pf", (Pf - Pl) / Pf, want)
print("== 37.2")
chk("inputs with Z_q = 100, 25, 61.24 ohm", [zin(ladder(Zq, 0.25), ZL) for Zq, ZL in ((100, 200), (25, 12.5), (61.237, 75))], [50, 50, 50], atol=0.01)
print("== 37.3")
ZL = 50 + 50j; pts = real_points(50, ZL)
dM, Z2 = max(pts, key=lambda p: p[1]); Zq = np.sqrt(50 * Z2)
chk("(e) section moved lam/4 farther: Z_in [ohm]", zin(ladder(Zq, 0.25) @ ladder(50, dM + 0.25), ZL), 342.7, atol=0.5)
chk("(e) moved lam/2 farther: still 50 ohm", zin(ladder(Zq, 0.25) @ ladder(50, dM + 0.5), ZL), 50, atol=0.05)
print("== 37.4")
VL, IL = 15.0, 0.1; Vp = (VL + 50 * IL) / 2; Vm = (VL - 50 * IL) / 2
chk("|V+| = 10 V; P_forward, P_reflected, P_L [W]", [abs(Vp), abs(Vp) ** 2 / 100, abs(Vm) ** 2 / 100, 0.5 * VL * IL], [10, 1, 0.25, 0.75])
print("== 37.5")
pts = real_points(50, 25 - 25j)
chk("real points: (d, Z) = (0.088, 19.1) and (0.338, 130.9)", [pts[0][0], pts[0][1], pts[1][0], pts[1][1]], [0.088, 19.1, 0.338, 130.9], atol=0.01)
chk("both designs give 50 ohm", [zin(ladder(30.90, 0.25) @ ladder(50, 0.0881), 25 - 25j), zin(ladder(80.90, 0.25) @ ladder(50, 0.3381), 25 - 25j)], [50, 50], atol=0.1)
print("== 37.6")
chk("Z at lam/4 from 12.5 ohm [ohm]; 100 ohm section there; 25 ohm section at the load", [zin(ladder(50, 0.25), 12.5), zin(ladder(100, 0.25) @ ladder(50, 0.25), 12.5), zin(ladder(25, 0.25), 12.5)], [200, 50, 50], atol=0.01)
print("== 37.7")
for f, want in ((1.2, 52.5 + 10.9j), (0.8, 52.5 - 10.9j)):
    Z = zin(ladder(np.sqrt(5000), 0.25 * f), 100); G = abs((Z - 50) / (Z + 50))
    chk(f"{f} GHz: Z_in [ohm]; |Gamma|; fraction reflected", [Z, G, G ** 2], [want, 0.109, 0.0118], atol=0.06)
print("== 37.8")
M = ladder(50, 0.37)                                         # unmatched, an arbitrary length
A, B, C, D = M.ravel(); ZL = 30 + 60j; IL = 10 / ((A * ZL + B) + 50 * (C * ZL + D))
chk("unmatched: P_L [W] (any length)", 0.5 * np.real(ZL) * abs(IL) ** 2, 0.15)
pts = real_points(50, ZL); dM, Z2 = max(pts, key=lambda p: p[1]); Zq = np.sqrt(50 * Z2)
chk("design: d_max [lam]; Z_q [ohm]", [dM, Zq], [0.099, 105.4], atol=0.01)
Mt = ladder(50, 0.2) @ ladder(Zq, 0.25) @ ladder(50, dM)
A, B, C, D = Mt.ravel(); IL = 10 / ((A * ZL + B) + 50 * (C * ZL + D))
chk("matched: P_L [W]", 0.5 * np.real(ZL) * abs(IL) ** 2, 0.25)
# voltages along segment 3 and the section
Vs = []
v = np.array([ZL * IL, IL]); m3 = ladder(50, dM / 2000, N=20)
for k in range(2000): Vs.append(abs(v[0])); v = m3 @ v
Vs.append(abs(v[0]))
chk("segment 3: largest (at the section), smallest (at the load) [V]", [max(Vs), min(Vs), Vs[0]], [10.54, 8.66, 8.66], atol=0.02)
Vq = []; mq = ladder(Zq, 0.25 / 2000, N=20)
for k in range(2000): Vq.append(abs(v[0])); v = mq @ v
Vq.append(abs(v[0]))
chk("section: V_max (load end), V_min (input end) [V]", [Vq[0], Vq[-1], max(Vq), min(Vq)], [10.54, 5.0, 10.54, 5.0], atol=0.02)
print(f"\nSUMMARY: {NF[0]} PASS, {NF[1]} FAIL")
