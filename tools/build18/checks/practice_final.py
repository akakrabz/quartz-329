#!/usr/bin/env python3
"""Build 18 check: every number of the practice final (content/exams/final-practice.md), computed by the
formula route the pages teach (Gamma rotation, VSWR relations, quarter-wave rules, Gauss's law, Faraday's law,
bounce coefficients) and compared with the value printed on the page.

Run:  python3 -B tools/build18/checks/practice_final.py   (numpy only)
The independent second route is review_practice_final.py in the same folder.
"""
import cmath
import math
import sys

import numpy as np

PI = math.pi
npass = nfail = 0


def check(label, computed, page, tol):
    """computed and page may be real or complex; tol is absolute"""
    global npass, nfail
    ok = abs(complex(computed) - complex(page)) <= tol
    npass += ok
    nfail += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {label}: computed {computed:.6g}, page {page}" if not isinstance(computed, complex)
          else f"{'PASS' if ok else 'FAIL'}  {label}: computed {computed.real:.6g}{computed.imag:+.6g}j, page {page}")


def gam(z):
    return (z - 1) / (z + 1)


def zof(g):
    return (1 + g) / (1 - g)


def turn(g, frac):
    """Gamma moved frac wavelengths toward the generator"""
    return g * cmath.exp(-1j * 4 * PI * frac)


def deg(c):
    return math.degrees(cmath.phase(c))


def vswr(g):
    return (1 + abs(g)) / (1 - abs(g))


def dmax(g):
    return (cmath.phase(g) % (2 * PI)) / (4 * PI)


def wtg(g):
    """reading of a point on the wavelengths-toward-generator scale (0 at the left end of the real axis)"""
    return (0.25 - cmath.phase(g) / (4 * PI)) % 0.5


# ---------------------------------------------------------------- Problem 1
print("Problem 1: load to input, Z0 = 50, ZL = 25 + j50, 0.2 lambda")
zL = (25 + 50j) / 50
gL = gam(zL)
check("z_L", zL, 0.5 + 1j, 1e-12)
check("Gamma_L", gL, 0.077 + 0.615j, 6e-4)
check("|Gamma_L|", abs(gL), 0.620, 6e-4)
check("angle Gamma_L [deg]", deg(gL), 82.9, 0.06)
check("VSWR", vswr(gL), 4.27, 6e-3)
check("WTG reading of z_L [lambda]", wtg(gL), 0.135, 6e-4)
check("WTG reading at the input [lambda]", wtg(turn(gL, 0.2)), 0.335, 6e-4)
zin = zof(turn(gL, 0.2))
check("z_in", zin, 0.783 - 1.382j, 6e-4)
check("Z_in [ohm]", 50 * zin, 39.2 - 69.1j, 0.06)
check("y_in", 1 / zin, 0.310 + 0.548j, 6e-4)
check("Y_in [mS]", 1000 / (50 * zin), 6.20 + 10.95j, 6e-3)
check("d_max [lambda]", dmax(gL), 0.115, 6e-4)
check("d_min [lambda]", dmax(gL) + 0.25, 0.365, 6e-4)
check("z at d_max equals VSWR", zof(turn(gL, dmax(gL))), vswr(gL), 1e-9)

# ---------------------------------------------------------------- Problem 2
print("Problem 2: input to load, Z0 = 75, Zin = 30 - j45, 0.35 lambda")
zi = (30 - 45j) / 75
gi = gam(zi)
check("z_in", zi, 0.4 - 0.6j, 1e-12)
check("|Gamma_in|", abs(gi), 0.557, 6e-4)
check("angle Gamma_in [deg]", deg(gi), -111.8, 0.06)
check("WTL reading of z_in [lambda]", 0.5 - wtg(gi), 0.095, 6e-4)
check("WTL reading after 0.35 lambda [lambda]", (0.5 - wtg(gi) + 0.35) % 0.5, 0.445, 6e-4)
g2 = turn(gi, -0.35)
check("angle Gamma_L [deg]", deg(g2), 140.2, 0.06)
z2 = zof(g2)
check("z_L", z2, 0.318 + 0.329j, 6e-4)
check("Z_L [ohm]", 75 * z2, 23.9 + 24.7j, 0.06)
check("y_L", 1 / z2, 1.52 - 1.57j, 6e-3)
check("Y_L [mS]", 1000 / (75 * z2), 20.2 - 20.9j, 0.06)

# ---------------------------------------------------------------- Problem 3
print("Problem 3: VSWR 2.5, minima 20 cm apart, first minimum 6 cm from the load, |V+| = 4 V")
lam = 2 * 20.0
check("lambda [cm]", lam, 40, 1e-12)
rho = (2.5 - 1) / (2.5 + 1)
check("|Gamma_L|", rho, 3 / 7, 1e-12)
check("|Gamma_L| decimal", rho, 0.429, 6e-4)
dmn = 6 / lam
dmx = dmn + 0.25
check("d_max [cm]", dmx * lam, 16, 1e-9)
th = 4 * PI * dmx
check("theta [deg]", math.degrees(th), 288, 1e-9)
g3 = rho * cmath.exp(1j * th)
check("Gamma_L", g3, 0.132 - 0.408j, 6e-4)
check("Gamma_L from d_min: theta = 4 pi d_min/lambda - pi", rho * cmath.exp(1j * (4 * PI * dmn - PI)), g3, 1e-12)
z3 = zof(g3)
check("z_L", z3, 0.888 - 0.887j, 6e-4)
check("Z_L [ohm]", 50 * z3, 44.4 - 44.4j, 0.06)
check("z at d_min = 1/VSWR", zof(turn(g3, dmn)), 0.4, 1e-12)
check("V_max [V]", 4 * (1 + rho), 5.71, 6e-3)
check("V_min [V]", 4 * (1 - rho), 2.29, 6e-3)
check("|V_L| [V]", 4 * abs(1 + g3), 4.81, 6e-3)
check("|I_L| [mA]", 1000 * 4 * abs(1 - g3) / 50, 76.7, 0.06)

# ---------------------------------------------------------------- Problem 4
print("Problem 4: quarter-wave match of ZL = 20 + j30 on 50 ohm")
g4 = gam((20 + 30j) / 50)
check("Gamma_L", g4, -0.207 + 0.517j, 6e-4)
check("Gamma_L exact (-6 + j15)/29", g4, (-6 + 15j) / 29, 1e-12)
check("|Gamma_L|", abs(g4), 0.557, 6e-4)
check("angle Gamma_L [deg]", deg(g4), 111.8, 0.06)
S4 = vswr(g4)
check("VSWR", S4, 3.52, 6e-3)
d1 = dmax(g4)
check("d_max [lambda]", d1, 0.155, 6e-4)
check("d_min [lambda]", d1 + 0.25, 0.405, 6e-4)
check("Z(d_max) [ohm]", 50 * zof(turn(g4, d1)), 175.8, 0.06)
check("Z_q at d_max [ohm]", math.sqrt(50 * 50 * S4), 93.7, 0.06)
check("Z(d_min) [ohm]", 50 * zof(turn(g4, d1 + 0.25)), 14.2, 0.06)
check("Z_q at d_min [ohm]", math.sqrt(50 * 50 / S4), 26.7, 0.06)
check("the two Z_q multiply to Z0^2", math.sqrt(50 * 50 * S4) * math.sqrt(50 * 50 / S4), 2500, 1e-9)
check("fraction of power reflected unmatched", abs(g4) ** 2, 0.310, 6e-4)
check("fraction delivered unmatched", 1 - abs(g4) ** 2, 0.690, 6e-4)
check("fraction reflected exact 9/29", abs(g4) ** 2, 9 / 29, 1e-12)

# ---------------------------------------------------------------- Problem 5
print("Problem 5: a line and a shorted stub in parallel")
t = math.tan(PI / 4)
z1 = (2 + 1j * t) / (1 + 2j * t)
check("z of the loaded branch at the junction", z1, 0.8 - 0.6j, 1e-12)
check("y of the loaded branch", 1 / z1, 0.8 + 0.6j, 1e-12)
ystub = 1 / (1j * math.tan(PI / 4))
check("y of the lambda/8 shorted stub", ystub, -1j, 1e-12)
yt = 1 / z1 + ystub
check("y total", yt, 0.8 - 0.4j, 1e-12)
check("z total", 1 / yt, 1 + 0.5j, 1e-12)
check("Z total [ohm]", 50 / yt, 50 + 25j, 1e-9)
bl = math.atan(1 / 0.6)
check("stub beta l [deg]", math.degrees(bl), 59.0, 0.06)
check("stub length [lambda]", bl / (2 * PI), 0.164, 6e-4)
check("stub admittance at that length", 1 / (1j * math.tan(bl)), -0.6j, 1e-12)
check("Z at the junction then [ohm]", 50 / 0.8, 62.5, 1e-9)
check("Z_q to match 62.5 ohm [ohm]", math.sqrt(50 * 62.5), 55.9, 0.06)

# ---------------------------------------------------------------- Problem 6
print("Problem 6: driven line, Vg = 10, Rg = 50, Z0 = 50, ZL = 50 - j50, 0.3 lambda")
g6 = gam((50 - 50j) / 50)
check("Gamma_L", g6, 0.2 - 0.4j, 1e-12)
check("|Gamma_L|", abs(g6), 0.447, 6e-4)
check("angle Gamma_L [deg]", deg(g6), -63.4, 0.06)
check("|Gamma_L|^2", abs(g6) ** 2, 0.2, 1e-12)
check("VSWR", vswr(g6), 2.62, 6e-3)
gin6 = turn(g6, 0.3)
Zin6 = 50 * zof(gin6)
check("Z_in [ohm]", Zin6, 37.97 + 41.88j, 6e-3)
Iin = 10 / (50 + Zin6)
Vin = 10 * Zin6 / (50 + Zin6)
check("|V_in| [V]", abs(Vin), 5.80, 6e-3)
check("angle V_in [deg]", deg(Vin), 22.3, 0.06)
check("|I_in| [A]", abs(Iin), 0.103, 6e-4)
check("angle I_in [deg]", deg(Iin), -25.5, 0.06)
P = 0.5 * (Vin * Iin.conjugate()).real
check("power into the line [W]", P, 0.200, 6e-4)
Vp = 10 * 50 / (50 + 50)
check("forward wave amplitude, matched source [V]", Vp, 5, 1e-12)
check("forward power [W]", Vp ** 2 / (2 * 50), 0.25, 1e-12)
check("power by |V+|^2 (1 - |Gamma|^2)/2Z0 [W]", Vp ** 2 / 100 * (1 - abs(g6) ** 2), 0.200, 1e-12)
check("|V_L| [V]", Vp * abs(1 + g6), 6.32, 6e-3)
check("|V_L| exact 2 sqrt 10", Vp * abs(1 + g6), 2 * math.sqrt(10), 1e-12)
check("|I_L| [mA]", 1000 * Vp * abs(1 - g6) / 50, 89.4, 0.06)
check("load power from |I_L|^2 R_L/2 [W]", 0.5 * (Vp * abs(1 - g6) / 50) ** 2 * 50, 0.200, 1e-12)
check("V_max [V]", Vp * (1 + abs(g6)), 7.24, 6e-3)
check("V_min [V]", Vp * (1 - abs(g6)), 2.76, 6e-3)

# ---------------------------------------------------------------- Problem 7
print("Problem 7: spherical composite, Q = 2 C")
Q = 2.0
D = lambda r: Q / (4 * PI * r * r)
check("D coefficient 1/(2 pi) [C]", Q / (4 * PI), 1 / (2 * PI), 1e-15)
check("P coefficient in the dielectric (1 - 1/3) D r^2", (1 - 1 / 3) * Q / (4 * PI), 1 / (3 * PI), 1e-15)
check("free rho_s at r = 1 [C/m^2]", D(1), 0.159, 6e-4)
check("free rho_s at r = 2 [C/m^2]", -D(2), -0.0398, 6e-5)
check("free rho_s at r = 3 [C/m^2]", D(3), 0.0177, 6e-5)
check("bound rho_s at r = 1 [C/m^2]", -(2 / 3) * D(1), -0.106, 6e-4)
check("bound rho_s at r = 2 [C/m^2]", (2 / 3) * D(2), 0.0265, 6e-5)
check("bound charge totals zero", -(2 / 3) * D(1) * 4 * PI + (2 / 3) * D(2) * 16 * PI, 0, 1e-12)
check("free charge on the shell totals zero", -D(2) * 16 * PI + D(3) * 36 * PI, 0, 1e-12)
check("E in the dielectric at r = 1.5 m [V/m]", D(1.5) / (3 * 1e-9 / (36 * PI)), 2.67e9, 0.006e9)

# ---------------------------------------------------------------- Problem 8
print("Problem 8: loop of 0.5 m^2, B = (2 - 4t) z T, R1 = 1 ohm, R2 = 3 ohm")
dPsi = 0.5 * (-4)
emf = -dPsi
check("emf counter-clockwise from +z [V]", emf, 2, 1e-12)
I = emf / (1 + 3)
check("current [A]", I, 0.5, 1e-12)
check("M1 reading, + on A [V]", I * 1, 0.5, 1e-12)
check("M2 reading, + on A [V]", -I * 3, -1.5, 1e-12)
check("M1 - M2 = emf [V]", I * 1 - (-I * 3), 2, 1e-12)

# ---------------------------------------------------------------- Problem 9
print("Problem 9: two lines in cascade, 10u(t) V behind 50 ohm, 50 then 100 ohm, 300 ohm load")
Rg, Z1, Z2, RL, Vs = 50.0, 50.0, 100.0, 300.0, 10.0
tg = Z1 / (Rg + Z1)
G12 = (Z2 - Z1) / (Z2 + Z1)
G21 = -G12
GL = (RL - Z2) / (RL + Z2)
Gg = (Rg - Z1) / (Rg + Z1)
check("tau_g", tg, 0.5, 1e-12)
check("Gamma_12", G12, 1 / 3, 1e-12)
check("tau_12", 1 + G12, 4 / 3, 1e-12)
check("Gamma_21", G21, -1 / 3, 1e-12)
check("tau_21", 1 + G21, 2 / 3, 1e-12)
check("Gamma_L", GL, 0.5, 1e-12)
check("Gamma_g", Gg, 0, 1e-12)
inc = Vs * tg
vj = inc * (1 + G12)
junction = [vj]
w = inc * (1 + G12)
for _ in range(3):
    back = w * GL
    vj += back * (1 + G21)
    junction.append(vj)
    w = back * G21
for (t0, val, page) in zip((1, 3, 5, 7), junction, (20 / 3, 80 / 9, 230 / 27, None)):
    if page is not None:
        check(f"junction voltage after {t0} us [V]", val, page, 1e-12)
check("junction voltage 1-3 us decimal", junction[0], 6.67, 6e-3)
check("junction voltage 3-5 us decimal", junction[1], 8.89, 6e-3)
check("junction voltage 5-7 us decimal", junction[2], 8.52, 6e-3)
vl = inc * (1 + G12) * (1 + GL)
check("load voltage after 2 us [V]", vl, 10, 1e-12)
vl2 = vl + inc * (1 + G12) * GL * G21 * (1 + GL)
check("load voltage after 4 us [V]", vl2, 25 / 3, 1e-12)
check("steady-state V_L [V]", Vs * RL / (Rg + RL), 60 / 7, 1e-12)
check("steady-state V_L decimal", Vs * RL / (Rg + RL), 8.57, 6e-3)
check("steady-state I_L [mA]", 1000 * Vs / (Rg + RL), 28.6, 0.06)

print(f"\nSUMMARY: {npass} PASS, {nfail} FAIL")
sys.exit(1 if nfail else 0)
