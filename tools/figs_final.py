#!/usr/bin/env python3
"""Figures for the practice final (build 18): the chart solutions of problems 1 and 4 of
content/exams/final-practice.md (pf-p1, pf-p4).

Same helpers and conventions as figs_l35_37.py (the chart class of figs_l34.py). Running this module writes
tools/figs/<name>.html; every point is computed from Gamma = (z - 1)/(z + 1) and Gamma(d) = Gamma_L exp(-j 2 beta d),
and the same numbers are checked in tools/build18/checks/practice_final.py. Re(Gamma) is to the right and Im(Gamma)
up, so a move toward the generator is clockwise on the page.
"""
from figs import *
from figs_l34 import Chart, gam, zof, _zstr, _rot_arrow
from figs_l35_37 import text, turn, _panel, _pt_label, _walk, _opposite, CA, CH, C2, MU, PI


def fig_p1():
    W, H = 680, 400
    o = [svg_open(W, H)]
    ch = Chart(196, 200, 160)
    o.append(ch.grid())
    zL = 0.5 + 1j; gL = gam(zL); rho = abs(gL)
    gi = turn(gL, 0.2); zi = zof(gi)
    S = (1 + rho) / (1 - rho)
    dmax = (np.angle(gL) % (2 * PI)) / (4 * PI)
    o.append(ch.gamma_circle(rho, stroke=CA, w=1.2, dash="4 3"))
    o.append(ch.dot(gL, color=CA, r=4.6)); _pt_label(o, ch, gL, "z_L", 8, -8, CA)
    _walk(o, ch, gL, 0.2, CH)
    o.append(ch.dot(gi, color=CH, r=4.6)); _pt_label(o, ch, gi, "z_in", 9, 14, CH)
    _opposite(o, ch, gi, CH)
    _pt_label(o, ch, -gi, "y_in", -9, -8, CH, anchor="end")
    o.append(ch.dot(rho, color=C2, r=4.2)); _pt_label(o, ch, rho, f"VSWR = {S:.2f}", -8, -9, C2, anchor="end")
    rows = [("Z₀ = 50 Ω, Z_L = 25 + j50 Ω, ℓ = 0.2λ", 600, None), ("", None, None),
            ("z_L = 0.5 + j1", None, CA),
            (f"Γ_L = {rho:.3f} ∠ {np.degrees(np.angle(gL)):.1f}°", None, CA),
            ("WTG scale: 0.135λ", None, None), ("", None, None),
            ("0.135λ + 0.2λ = 0.335λ, clockwise", None, CH),
            (f"z_in = {_zstr(zi, 3)}", None, CH),
            (f"Z_in = {_zstr(50 * zi, 1)} Ω", 600, CH),
            (f"y_in = {_zstr(1 / zi, 3)}  (opposite point)", None, CH),
            (f"Y_in = {_zstr(1000 / (50 * zi), 2)} mS", 600, CH), ("", None, None),
            (f"V_max at d = {dmax:.3f}λ (positive real axis)", None, C2),
            (f"V_min at d = {dmax + 0.25:.3f}λ", None, C2)]
    _panel(o, 408, 40, rows)
    o.append(svg_close())
    figure("pf-p1", "".join(o),
           "Practice final, problem 1, on the chart (computed). The load z<sub>L</sub> = 0.5 + j1 sits on the |Γ| = 0.620 circle. Turning 0.2λ clockwise "
           "(toward the generator) along that circle reaches z<sub>in</sub> = 0.783 − j1.382, and the point across the centre is y<sub>in</sub>. "
           "The circle crosses the positive real axis at the VSWR, 4.27.")


def fig_p4():
    W, H = 680, 400
    o = [svg_open(W, H)]
    ch = Chart(196, 200, 160)
    o.append(ch.grid())
    zL = 0.4 + 0.6j; gL = gam(zL); rho = abs(gL); th = np.angle(gL)
    S = (1 + rho) / (1 - rho)
    dmax = th / (4 * PI); dmin = dmax + 0.25
    o.append(ch.gamma_circle(rho, stroke=CA, w=1.2, dash="4 3"))
    o.append(ch.dot(gL, color=CA, r=4.6)); _pt_label(o, ch, gL, "z_L = 0.4 + j0.6", -8, -10, CA, anchor="end")
    o.append(ch.arc(rho, th, 0, stroke=CH, w=2.6))
    o.append(_rot_arrow(ch, rho, 0.12, 0.0, CH, w=1.3))
    o.append(ch.dot(rho, color=CH, r=5)); _pt_label(o, ch, rho, f"{S:.2f}", 8, -9, CH)
    o.append(ch.arc(rho * 0.86, th, -PI, stroke=C2, w=2.2))
    o.append(_rot_arrow(ch, rho * 0.86, -PI + 0.12, -PI, C2, w=1.3))
    o.append(ch.dot(-rho, color=C2, r=5)); _pt_label(o, ch, -rho, f"{1 / S:.3f}", 0, 24, C2, anchor="middle")
    rows = [("Z₀ = 50 Ω, Z_L = 20 + j30 Ω", 600, None), ("", None, None),
            (f"Γ_L = {rho:.3f} ∠ {np.degrees(th):.1f}°,  VSWR = {S:.2f}", None, CA), ("", None, None),
            ("at the voltage maximum:", 600, CH),
            (f"d_max = λθ/4π = {dmax:.3f}λ", None, None),
            (f"Z(d_max) = 50 × {S:.3f} = {50 * S:.1f} Ω", None, None),
            (f"Z_q = √(50 × {50 * S:.1f}) = {np.sqrt(2500 * S):.1f} Ω", 600, CH), ("", None, None),
            ("at the voltage minimum:", 600, C2),
            (f"d_min = d_max + λ/4 = {dmin:.3f}λ", None, None),
            (f"Z(d_min) = 50/{S:.3f} = {50 / S:.1f} Ω", None, None),
            (f"Z_q = √(50 × {50 / S:.1f}) = {np.sqrt(2500 / S):.1f} Ω", 600, C2)]
    _panel(o, 408, 40, rows)
    o.append(svg_close())
    figure("pf-p4", "".join(o),
           "Practice final, problem 4, on the chart (computed). From z<sub>L</sub> = 0.4 + j0.6, the clockwise turn first meets the real axis at the voltage maximum, "
           "z = VSWR = 3.52, after 0.155λ, and a quarter wavelength later at the voltage minimum, z = 1/3.52. A quarter-wave section at either point matches the load: "
           "93.7 Ω at the maximum, 26.7 Ω at the minimum.")


if __name__ == "__main__":
    fig_p1(); fig_p4()
