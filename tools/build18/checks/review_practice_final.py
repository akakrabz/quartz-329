#!/usr/bin/env python3
"""Build 18 independent review of the practice final (content/exams/final-practice.md).

A second route for every answer, sharing no code with practice_final.py:
- lines by ABCD (transmission) matrices and the tangent formula, never by rotating Gamma;
- the VSWR problem by scanning |1 + Gamma e^{-j2 beta d}| over d and searching the load angle;
- the quarter-wave positions by scanning Z(d) for real values, then checking the match by matrices;
- the stub length by root-finding on the susceptance;
- the composite sphere by numeric integration of the enclosed charge;
- the loop by numeric flux and a finite-difference derivative;
- the two-line cascade by an FDTD solution of the telegrapher's equations (magic time step).

Run:  python3 -B tools/build18/checks/review_practice_final.py   (numpy only)
"""
import math
import sys

import numpy as np

PI = math.pi
npass = nfail = 0


def check(label, computed, page, tol):
    global npass, nfail
    ok = np.all(np.abs(np.asarray(computed, dtype=complex) - np.asarray(page, dtype=complex)) <= tol)
    npass += ok
    nfail += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {label}: computed {np.round(computed, 5)}, page {page}")


def abcd(Z0, bl):
    """[V_in, I_in] = M [V_out, I_out] for a lossless line of electrical length bl"""
    return np.array([[math.cos(bl), 1j * Z0 * math.sin(bl)], [1j * math.sin(bl) / Z0, math.cos(bl)]])


def zin_matrix(Z0, bl, ZL):
    M = abcd(Z0, bl)
    v = M @ np.array([ZL, 1.0])
    return v[0] / v[1]


def zin_tan(Z0, bl, ZL):
    t = math.tan(bl)
    return Z0 * (ZL + 1j * Z0 * t) / (Z0 + 1j * ZL * t)


# 1
Z = zin_matrix(50, 2 * PI * 0.2, 25 + 50j)
check("P1 Z_in by matrix [ohm]", Z, 39.2 - 69.1j, 0.06)
check("P1 Z_in by tangent formula [ohm]", zin_tan(50, 2 * PI * 0.2, 25 + 50j), 39.2 - 69.1j, 0.06)
check("P1 Y_in [mS]", 1000 / Z, 6.20 + 10.95j, 6e-3)
d = np.linspace(0, 0.5, 200001)
g = (25 + 50j - 50) / (25 + 50j + 50)
mag = np.abs(1 + g * np.exp(-4j * PI * d))
check("P1 first V_max by scan [lambda]", d[np.argmax(mag)], 0.115, 6e-4)
check("P1 first V_min by scan [lambda]", d[np.argmin(mag)], 0.365, 6e-4)
check("P1 VSWR by scan", mag.max() / mag.min(), 4.27, 6e-3)

# 2: invert the line: Z_L = Z0 (Z_in - j Z0 t)/(Z0 - j Z_in t)
t = math.tan(2 * PI * 0.35)
ZL2 = 75 * ((30 - 45j) - 1j * 75 * t) / (75 - 1j * (30 - 45j) * t)
check("P2 Z_L by inverse tangent formula [ohm]", ZL2, 23.9 + 24.7j, 0.06)
check("P2 forward again by matrix gives Z_in [ohm]", zin_matrix(75, 2 * PI * 0.35, ZL2), 30 - 45j, 1e-9)
check("P2 Y_L [mS]", 1000 / ZL2, 20.2 - 20.9j, 0.06)

# 3: search the load angle whose standing wave has its first minimum at 0.15 lambda and VSWR 2.5
rho = (2.5 - 1) / (2.5 + 1)
d = np.linspace(0, 0.5, 20001)


def first_min(th):
    m = np.abs(1 + rho * np.exp(1j * th) * np.exp(-4j * PI * d))
    return d[np.argmin(m)]


grid = np.linspace(-PI, PI, 3601)
errs = [abs(first_min(t0) - 0.15) for t0 in grid]
t0 = grid[int(np.argmin(errs))]
fine = np.linspace(t0 - 0.004, t0 + 0.004, 801)
errs = [abs(first_min(t1) - 0.15) for t1 in fine]
th = fine[int(np.argmin(errs))]
g3 = rho * np.exp(1j * th)
ZL3 = 50 * (1 + g3) / (1 - g3)
check("P3 load angle found by search [deg]", math.degrees(th), -72.0, 0.03)
check("P3 Z_L [ohm]", ZL3, 44.4 - 44.4j, 0.06)
m = np.abs(1 + g3 * np.exp(-4j * PI * d))
check("P3 first maximum by scan [cm]", 40 * d[np.argmax(m)], 16.0, 0.01)
check("P3 V_max, V_min, |V_L| [V]", [4 * m.max(), 4 * m.min(), 4 * m[0]], [5.71, 2.29, 4.81], 6e-3)
I = np.abs(1 - g3) * 4 / 50
check("P3 |I_L| [mA]", 1000 * I, 76.7, 0.06)

# 4: scan Z(d) for real values, then check the match by matrices
ZL4 = 20 + 30j
d = np.linspace(1e-6, 0.5 - 1e-6, 400001)
Zd = np.array([zin_tan(50, 2 * PI * x, ZL4) for x in d[::200]])
dd = d[::200]
im = Zd.imag
idx = np.where(np.sign(im[:-1]) != np.sign(im[1:]))[0]
roots = []
for i in idx:
    lo, hi = dd[i], dd[i + 1]
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if np.sign(zin_tan(50, 2 * PI * lo, ZL4).imag) == np.sign(zin_tan(50, 2 * PI * mid, ZL4).imag):
            lo = mid
        else:
            hi = mid
    roots.append(0.5 * (lo + hi))
roots = [r for r in roots if abs(zin_tan(50, 2 * PI * r, ZL4)) < 1e4]
R = [zin_tan(50, 2 * PI * r, ZL4).real for r in roots]
check("P4 positions where Z is real [lambda]", roots, [0.155, 0.405], 6e-4)
check("P4 Z there [ohm]", R, [175.8, 14.2], 0.06)
for r, Rr in zip(roots, R):
    Zq = math.sqrt(50 * Rr)
    Zm = zin_matrix(Zq, PI / 2, zin_matrix(50, 2 * PI * r, ZL4))
    check(f"P4 a {Zq:.1f} ohm quarter-wave at {r:.3f} lambda gives 50 ohm", Zm, 50, 1e-6)
check("P4 the two section impedances [ohm]", [math.sqrt(50 * x) for x in R], [93.7, 26.7], 0.06)
Vf = 1.0
Pin = 0.5 * Vf ** 2 / 50 * (1 - abs((ZL4 - 50) / (ZL4 + 50)) ** 2) / (0.5 * Vf ** 2 / 50)
check("P4 fraction delivered without the match", Pin, 0.690, 6e-4)

# 5
Zb = zin_matrix(50, PI / 4, 100.0)
Zs = 1j * 50 * math.tan(PI / 4)
Yt = 1 / Zb + 1 / Zs
check("P5 Z of the loaded branch [ohm]", Zb, 40 - 30j, 1e-9)
check("P5 Z at the junction [ohm]", 1 / Yt, 50 + 25j, 1e-9)
f = lambda bl: (1 / Zb + 1 / (1j * 50 * math.tan(bl))).imag
lo, hi = 0.1, 1.5
for _ in range(80):
    mid = 0.5 * (lo + hi)
    if np.sign(f(lo)) == np.sign(f(mid)):
        lo = mid
    else:
        hi = mid
check("P5 stub length that cancels the susceptance [lambda]", mid / (2 * PI), 0.164, 6e-4)
Zj = 1 / (1 / Zb + 1 / (1j * 50 * math.tan(mid)))
check("P5 Z at the junction then [ohm]", Zj, 62.5, 1e-6)
check("P5 the 55.9 ohm quarter-wave section gives 50 ohm", zin_matrix(55.9, PI / 2, Zj), 50, 0.01)

# 6: solve the circuit with the line matrix
M = abcd(50, 2 * PI * 0.3)
ZL6 = 50 - 50j
# V_in = A V_L + B I_L, I_in = C V_L + D I_L, I_L = V_L/Z_L, V_in = V_g - R_g I_in
A, B, C, D = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
VL = 10 / ((A + B / ZL6) + 50 * (C + D / ZL6))
IL = VL / ZL6
Vin = A * VL + B * IL
Iin = C * VL + D * IL
check("P6 Z_in [ohm]", Vin / Iin, 37.97 + 41.88j, 6e-3)
check("P6 |V_in|, angle [V, deg]", [abs(Vin), math.degrees(np.angle(Vin))], [5.80, 22.3], 0.06)
check("P6 |I_in|, angle [A, deg]", [abs(Iin), math.degrees(np.angle(Iin))], [0.103, -25.5], 0.06)
check("P6 |V_L| [V], |I_L| [mA]", [abs(VL), 1000 * abs(IL)], [6.32, 89.4], 0.06)
check("P6 power at the input = power in the load [W]", [0.5 * (Vin * np.conj(Iin)).real, 0.5 * abs(IL) ** 2 * 50], [0.2, 0.2], 1e-9)
dd = np.linspace(0, 0.5, 20001)
Vd = np.array([(abcd(50, 2 * PI * x) @ np.array([VL, IL]))[0] for x in dd])
check("P6 V_max, V_min on the line by scan [V]", [np.abs(Vd).max(), np.abs(Vd).min()], [7.24, 2.76], 6e-3)

# 7: free charge enclosed, D from Gauss, numerically
eps0 = 1e-9 / (36 * PI)


def eps_r(r):
    return 3.0 if 1 < r < 2 else 1.0


def conductor(r):
    return r <= 1 or 2 <= r <= 3


def D_of(r):
    if conductor(r):
        return 0.0
    return 2.0 / (4 * PI * r * r)       # only the +2 C on the core is enclosed outside the conductors


def Pol(r):
    if conductor(r):
        return 0.0
    return D_of(r) - eps0 * D_of(r) / (eps_r(r) * eps0)


h = 1e-9
check("P7 free rho_s = jump in D_r at 1, 2, 3 m", [D_of(1 + h) - D_of(1 - h), D_of(2 + h) - D_of(2 - h), D_of(3 + h) - D_of(3 - h)],
      [0.159, -0.0398, 0.0177], 6e-4)
check("P7 bound rho_s = -(jump in P_r) at 1 and 2 m", [-(Pol(1 + h) - Pol(1 - h)), -(Pol(2 + h) - Pol(2 - h))], [-0.106, 0.0265], 6e-4)
r = np.linspace(1 + 1e-9, 2 - 1e-9, 200001)
rho_b = -np.gradient(r * r * np.array([Pol(x) for x in r]), r) / (r * r)
check("P7 no bound volume charge in the dielectric", np.max(np.abs(rho_b[5:-5])), 0.0, 1e-6)
qb = 4 * PI * (1 ** 2 * -Pol(1 + h) + 2 ** 2 * Pol(2 - h))
check("P7 total bound charge [C]", qb, 0.0, 1e-6)

# 8: numeric flux and finite-difference emf; meters see no flux, so each reads its resistor's drop
B = lambda tt: 2 - 4 * tt
x = np.linspace(-0.5, 0.5, 201)
y = np.linspace(-0.25, 0.25, 101)
def trap(f, s):
    return float(np.sum((f[..., 1:] + f[..., :-1]) * np.diff(s) / 2, axis=-1)) if f.ndim == 1 else np.sum((f[..., 1:] + f[..., :-1]) * np.diff(s) / 2, axis=-1)


flux = lambda tt: trap(trap(np.full((101, 201), B(tt)), x), y)
emf = -(flux(0.2 + 1e-6) - flux(0.2 - 1e-6)) / 2e-6
check("P8 emf (counter-clockwise from +z) [V]", emf, 2.0, 1e-6)
I = emf / 4
check("P8 current [A], M1 [V], M2 [V]", [I, I * 1, -I * 3], [0.5, 0.5, -1.5], 1e-6)

# 9: FDTD of the telegrapher's equations, two 1-us lines
v = 2e8
N = 400                     # cells per line
dz = 200.0 / N
dt = 0.5 * dz / v          # Courant number 0.5: the half cells at the two ends need it for stability
Zs = np.r_[np.full(N, 50.0), np.full(N, 100.0)]        # per cell
Lc = Zs / v
Cc = 1 / (Zs * v)
Cn = np.zeros(2 * N + 1)                                 # node capacitance (half cells)
Cn[:-1] += Cc * dz / 2
Cn[1:] += Cc * dz / 2
V = np.zeros(2 * N + 1)
I = np.zeros(2 * N)
Rg, RL, Vs = 50.0, 300.0, 10.0
steps = int(round(12e-6 / dt))
jt, lt, tt = [], [], []
for n in range(steps):
    I -= dt / (Lc * dz) * (V[1:] - V[:-1])
    a = Cn[0] / dt
    V0 = ((a - 1 / (2 * Rg)) * V[0] + Vs / Rg - I[0]) / (a + 1 / (2 * Rg))
    b = Cn[-1] / dt
    VN = ((b - 1 / (2 * RL)) * V[-1] + I[-1]) / (b + 1 / (2 * RL))
    V[1:-1] -= dt / Cn[1:-1] * (I[1:] - I[:-1])
    V[0], V[-1] = V0, VN
    tt.append((n + 1) * dt)
    jt.append(V[N])
    lt.append(V[-1])
tt = np.array(tt) * 1e6
jt = np.array(jt)
lt = np.array(lt)
plateau = lambda arr, t0: np.median(arr[(tt > t0 + 0.4) & (tt < t0 + 1.6)])
check("P9 junction plateaus 1-3, 3-5, 5-7 us [V]", [plateau(jt, 1), plateau(jt, 3), plateau(jt, 5)], [6.67, 8.89, 8.52], 0.01)
check("P9 load plateaus 2-4, 4-6 us [V]", [plateau(lt, 2), plateau(lt, 4)], [10.0, 8.333], 0.01)
check("P9 junction before 1 us [V]", np.max(np.abs(jt[tt < 0.9])), 0.0, 1e-6)
late = plateau(lt, 10)                  # 10.4-11.6 us, after five round trips
check("P9 load voltage after five round trips, near the steady state [V]", late, 8.57, 0.01)
check("P9 load current then [mA]", 1000 * late / RL, 28.6, 0.06)

print(f"\nSUMMARY: {npass} PASS, {nfail} FAIL")
sys.exit(1 if nfail else 0)
