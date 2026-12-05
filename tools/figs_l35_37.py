#!/usr/bin/env python3
"""Lecture 35-37 figures for the ECE 329 notes (build 17): the four Smith-chart examples of Lecture 35
(smith-ex1 ... smith-ex4), the standing-wave pattern and its reading on the Gamma plane for Lecture 36
(vswr-pattern, vswr-phasor, smith-vswr), and quarter-wave matching for Lecture 37 (qwt-segments, qwt-design).

Same helpers and conventions as figs.py; the chart class is the one of figs_l34.py. Running this module writes
tools/figs/<name>.html. Every point drawn is computed with numpy from Gamma = (z - 1)/(z + 1),
Gamma(d) = Gamma_L exp(-j 2 beta d) and z = (1 + Gamma)/(1 - Gamma); the same numbers are printed and checked in
tools/build17/checks/slides35_37.py. Re(Gamma) is to the right and Im(Gamma) up, so a move toward the
generator (d increasing) is a clockwise rotation on the page.
"""
from figs import *
from figs_l18 import lin, poly
from figs_l34 import Chart, gam, zof, _fmt, _zstr, _rot_arrow

import re
import figs as _figs

_SUB = re.compile(r"_([A-Za-z0-9,]+)")


def text(x, y, s, size=14, **kw):
    """figs.text with a_b written as a subscript (z_L, V_max, z_in,TL)"""
    s = _SUB.sub(lambda m: f'<tspan baseline-shift="sub" style="font-size:{size * 0.72:.1f}px">{m.group(1)}</tspan>', s)
    return _figs.text(x, y, s, size=size, **kw)


PI = np.pi
CA, CH, C2, MU = "var(--accent)", "var(--hi)", "var(--accent2)", "var(--muted)"


def turn(g, frac):
    """Gamma moved frac wavelengths toward the generator (negative frac: toward the load)"""
    return g * np.exp(-1j * 4 * PI * frac)


def _panel(o, x0, y, rows, size=11.2, step=18):
    for s, wt, col in rows:
        if s:
            o.append(text(x0, y, s, size=size, anchor="start", weight=wt, fill=col or "currentColor"))
        y += step if s else 9
    return y


def _pt_label(o, ch, g, s, dx, dy, col, anchor="start", size=11.5):
    X, Y = ch.pt(g)
    o.append(text(X + dx, Y + dy, s, size=size, anchor=anchor, fill=col))


def _walk(o, ch, g0, frac, col, w=2.4, head_at=0.85):
    """the arc from g0 through frac wavelengths (positive: clockwise), with an arrowhead near its end"""
    rho, a0 = abs(g0), np.angle(g0)
    a1 = a0 - 4 * PI * frac
    o.append(ch.arc(rho, a0, a1, stroke=col, w=w))
    am = a0 + head_at * (a1 - a0)
    o.append(_rot_arrow(ch, rho, am + 0.06 * np.sign(a1 - a0) * -1, am, col, w=1.3))


def _opposite(o, ch, g, col, sq=True):
    X0, Y0 = ch.pt(0); X1, Y1 = ch.pt(g); X2, Y2 = ch.pt(-g)
    o.append(line(X1, Y1, X2, Y2, stroke=col, w=1.0, dash="2 3"))
    if sq:
        o.append(rect(X2 - 4, Y2 - 4, 8, 8, fill=col, stroke="none"))


# ---------------------------------------------------------------- Lecture 35
def fig_ex1():
    W, H = 680, 400
    o = [svg_open(W, H)]
    ch = Chart(196, 200, 160)
    o.append(ch.grid())
    zL = 2 + 1j; gL = gam(zL); rho = abs(gL)
    gi = turn(gL, 0.4); zi = zof(gi); yi = 1 / zi
    ytot = yi + 0.5; ztot = 1 / ytot
    o.append(ch.gamma_circle(rho, stroke=CA, w=1.2, dash="4 3"))
    o.append(ch.dot(gL, color=CA, r=4.6)); _pt_label(o, ch, gL, "z_L", 8, -8, CA)
    _walk(o, ch, gL, 0.4, CA)
    o.append(ch.dot(gi, color=CA, r=4.6)); _pt_label(o, ch, gi, "z_in,TL", -8, -9, CA, anchor="end")
    _opposite(o, ch, gi, CA)
    _pt_label(o, ch, -gi, "y_in,TL", 9, 14, CA)
    # add the shunt conductance 0.5: along the constant-susceptance arc b = -0.829
    gs = gam(np.linspace(np.real(yi), np.real(ytot), 60) + 1j * np.imag(yi))
    o.append(ch.curve(gs, stroke=CH, w=2.4))
    o.append(ch.dot(gam(ytot), color=CH, r=4.6)); _pt_label(o, ch, gam(ytot), "y_in", 10, 14, CH)
    _opposite(o, ch, gam(ytot), CH, sq=False)
    o.append(ch.dot(-gam(ytot), color=CH, r=4.6)); _pt_label(o, ch, -gam(ytot), "z_in", -9, -7, CH, anchor="end")
    rows = [("Z₀ = 50 Ω, Z_L = 100 + j50 Ω, ℓ = 0.4λ,", 600, None),
            ("shunt Z_s = 100 Ω at the input", 600, None), ("", None, None),
            (f"z_L = 2 + j1,  Γ_L = {rho:.3f} ∠ {np.degrees(np.angle(gL)):.1f}°", None, CA),
            ("on the WTG scale at 0.213λ", None, None),
            ("0.213λ + 0.4λ = 0.613λ → 0.113λ", None, None),
            (f"z_in,TL = {_zstr(zi)}", None, CA),
            (f"y_in,TL = {_zstr(yi)}  (opposite point)", None, CA), ("", None, None),
            ("y_s = Z₀/Z_s = 0.5, added in parallel:", None, None),
            (f"y_in = {_zstr(ytot)}", None, CH),
            (f"z_in = 1/y_in = {_zstr(ztot)}", None, CH),
            (f"Z_in = {_zstr(50 * ztot, 1)} Ω", 600, CH),
            (f"Y_in = {_zstr(1000 * ytot / 50, 1)} mS", 600, CH)]
    _panel(o, 408, 34, rows)
    o.append(svg_close())
    figure("smith-ex1", "".join(o),
           "Lecture 35, Example 1 on the chart, computed. The load z<sub>L</sub> = 2 + j1 turns 0.4λ clockwise (toward the generator) on its |Γ| = 0.447 circle to z<sub>in,TL</sub>. "
           "Across the centre is y<sub>in,TL</sub>. The shunt resistor adds the conductance 0.5 at constant susceptance (red arc) to give y<sub>in</sub>, and the point across from y<sub>in</sub> is the total input impedance. "
           "The ink reads the same points as 0.6 + j0.65, 0.75 − j0.82, 1.25 − j0.82 and 0.55 + j0.35.")


def fig_ex23():
    W, H = 680, 380
    o = [svg_open(W, H)]
    # Example 2: from the input to the load (counter-clockwise)
    c1 = Chart(170, 196, 140); o.append(c1.grid(labels=False))
    zi = 1 + 1j; gi = gam(zi); gL = turn(gi, -0.3); zL = zof(gL)
    o.append(c1.gamma_circle(abs(gi), stroke=CA, w=1.2, dash="4 3"))
    o.append(c1.dot(gi, color=CA, r=4.4)); _pt_label(o, c1, gi, "z_in = 1 + j1", 8, -8, CA, size=11)
    _walk(o, c1, gi, -0.3, CA)
    o.append(c1.dot(gL, color=CH, r=4.4)); _pt_label(o, c1, gL, f"z_L = {_zstr(zL)}", 8, 14, CH, size=11)
    _opposite(o, c1, gL, CH); _pt_label(o, c1, -gL, "y_L", -8, -6, CH, anchor="end", size=11)
    o.append(text(170, 28, "Example 2: 0.3λ toward the load", size=12, weight=600))
    o.append(text(170, 370, f"Γ_L = {abs(gL):.3f} ∠ {np.degrees(np.angle(gL)):.1f}°,  y_L = {_zstr(1 / zL)}", size=11))
    # Example 3: 0.75 lambda toward the generator
    c2 = Chart(510, 196, 140); o.append(c2.grid(labels=False))
    zL3 = 0.6 - 0.2j; g3 = gam(zL3); gin = turn(g3, 0.75); zin = zof(gin)
    o.append(c2.gamma_circle(abs(g3), stroke=CA, w=2.2))
    o.append(c2.dot(g3, color=CA, r=4.4)); _pt_label(o, c2, g3, "z_L = 0.6 − j0.2", -8, 16, CA, anchor="end", size=11)
    o.append(_rot_arrow(c2, abs(g3), np.angle(g3) - 0.2, np.angle(g3) - 0.75, CA, w=1.3))
    o.append(c2.dot(gin, color=CH, r=4.4)); _pt_label(o, c2, gin, f"z_in = {_zstr(zin)}", 8, -8, CH, size=11)
    o.append(text(510, 28, "Example 3: 0.75λ toward the generator", size=12, weight=600))
    o.append(text(510, 370, f"one and a half turns: Γ_in = −Γ_L = {abs(gin):.3f} ∠ {np.degrees(np.angle(gin)):.1f}°", size=11))
    o.append(svg_close())
    figure("smith-ex23", "".join(o),
           "Lecture 35, Examples 2 and 3, computed. Left: the input impedance 1 + j1 is turned 0.3λ counter-clockwise (toward the load) on its |Γ| = 0.447 circle; the load is where the turn ends, "
           "and its admittance is across the centre. Right: the line of Example 3 is 0.75λ long, one and a half turns, so the input point is diametrically opposite the load: z<sub>in</sub> = 1/z<sub>L</sub> = 1.5 + j0.5.")


def fig_ex4():
    W, H = 680, 402
    o = [svg_open(W, H)]
    c1 = Chart(170, 200, 140); o.append(c1.grid(labels=False))
    g1 = turn(0.5, 0.2); g2 = turn(-0.5, 0.3)
    o.append(c1.gamma_circle(0.5, stroke=MU, w=1.0, dash="4 3"))
    o.append(c1.dot(0.5, color=CA, r=4.2)); _pt_label(o, c1, 0.5, "z_L1 = 3", 6, 15, CA, size=10.5)
    _walk(o, c1, 0.5, 0.2, CA, w=2.0)
    o.append(c1.dot(g1, color=CA, r=4.2)); _pt_label(o, c1, g1, "z_in1", -6, 15, CA, anchor="end", size=10.5)
    _opposite(o, c1, g1, CA); _pt_label(o, c1, -g1, "y_in1", 8, -6, CA, size=10.5)
    o.append(c1.dot(-0.5, color=C2, r=4.2)); _pt_label(o, c1, -0.5, "z_L2 = 1/3", -4, -9, C2, anchor="end", size=10.5)
    _walk(o, c1, -0.5, 0.3, C2, w=2.0)
    o.append(c1.dot(g2, color=C2, r=4.2)); _pt_label(o, c1, g2, "z_in2", 6, 15, C2, size=10.5)
    _opposite(o, c1, g2, C2); _pt_label(o, c1, -g2, "y_in2", -8, -6, C2, anchor="end", size=10.5)
    o.append(text(170, 30, "Steps 1–2: the two branches", size=12, weight=600))
    y11 = 1 / zof(g1) + 1 / zof(g2); gy = gam(y11); gyin = turn(gy, 0.3); yin = zof(gyin); zin = 1 / yin
    c2 = Chart(510, 200, 140); o.append(c2.grid(labels=False))
    o.append(c2.gamma_circle(abs(gy), stroke=CH, w=1.2, dash="4 3"))
    o.append(c2.dot(gy, color=CH, r=4.2)); _pt_label(o, c2, gy, "y₁₁", 8, -6, CH, size=10.5)
    _walk(o, c2, gy, 0.3, CH, w=2.0)
    o.append(c2.dot(gyin, color=CH, r=4.2)); _pt_label(o, c2, gyin, "y_in", -6, -8, CH, anchor="end", size=10.5)
    _opposite(o, c2, gyin, CH, sq=False)
    o.append(c2.dot(-gyin, color=CA, r=4.6)); _pt_label(o, c2, -gyin, "z_in", 4, 18, CA, anchor="middle", size=10.5)
    o.append(text(510, 30, "Steps 3–4: add, then 0.3λ more", size=12, weight=600))
    o.append(text(170, 364, f"y_in1 = {_zstr(1 / zof(g1))},  y_in2 = {_zstr(1 / zof(g2))}", size=11))
    o.append(text(510, 364, f"y₁₁ = {_zstr(y11)},  y_in = {_zstr(yin)},  z_in = {_zstr(zin)}", size=11))
    o.append(text(340, 390, f"Z_in = 50 z_in = {_zstr(50 * zin, 1)} Ω   (the ink reads z_in = 3.5 − j0.6)", size=11.2, weight=600))
    o.append(svg_close())
    figure("smith-ex4", "".join(o),
           "Lecture 35, Example 4, computed. Left: each branch is turned toward the generator on its own |Γ| = 0.5 circle, the main load (z = 3) by 0.2λ and the stub's load (z = 1/3) by 0.3λ; their admittances are across the centre. "
           "Right: admittances in parallel add, y<sub>11</sub> = y<sub>in1</sub> + y<sub>in2</sub>; on an admittance reading of the chart y<sub>11</sub> turns 0.3λ to y<sub>in</sub>, and the input impedance is across from it.")


# ---------------------------------------------------------------- Lecture 36
def fig_pattern():
    W, H = 660, 300
    o = [svg_open(W, H)]
    X0, X1, Yt, Yb = 60, 560, 34, 236
    gL = 0.5 * np.exp(1j * PI / 4)
    dmax = 1.25
    MX = lin(0, dmax, X1, X0)
    MY = lin(0, 1.6, Yb, Yt)
    o.append(line(X1, Yb, X0 - 16, Yb, w=1.3, arrow=True)); o.append(text(X0 - 22, Yb + 4, "d", size=13, anchor="end", math=True))
    o.append(line(X1, Yb, X1, Yt - 12, w=1.3, arrow=True))
    for tv, tl in ((0, "0"), (1 / 16, "λ/16"), (5 / 16, "5λ/16"), (0.5, "λ/2"), (0.75, "3λ/4"), (1.0, "λ")):
        o.append(line(MX(tv), Yb - 3, MX(tv), Yb + 3, w=1.1))
        o.append(text(MX(tv), Yb + 16, tl, size=10, fill=MU))
    for yv in (0.5, 1.0, 1.5):
        o.append(line(X1 - 3, MY(yv), X1 + 3, MY(yv), w=1.0)); o.append(text(X1 + 8, MY(yv) + 4, _fmt(yv), size=10, anchor="start", fill=MU))
    d = np.linspace(0, dmax, 1501)
    G = turn(gL, d)
    o.append(poly(d, np.abs(1 + G), MX, MY, stroke=CA, w=2.3))
    o.append(poly(d, np.abs(1 - G), MX, MY, stroke=CH, w=2.0, dash="6 4"))
    for yv, lab in ((1.5, "|V⁺|(1 + |Γ|) = 1.5"), (0.5, "|V⁺|(1 − |Γ|) = 0.5")):
        o.append(line(X0, MY(yv), X1, MY(yv), stroke=MU, w=0.7, dash="2 4"))
    o.append(text(X0 + 2, MY(1.5) - 6, "V_max = |V⁺|(1 + |Γ|)", size=10.5, anchor="start", fill=CA))
    o.append(text(X0 + 2, MY(0.5) + 15, "V_min = |V⁺|(1 − |Γ|)", size=10.5, anchor="start", fill=CA))
    o.append(circle(MX(1 / 16), MY(1.5), 3.6, fill=CA, stroke="none"))
    o.append(circle(MX(5 / 16), MY(0.5), 3.6, fill=CA, stroke="none"))
    o.append(text(MX(5 / 16), MY(0.5) - 9, "first V_min", size=10.5, fill=CA))
    o.append(text(MX(1 / 16) - 2, MY(1.5) - 7, "V_max", size=10.5, anchor="end", fill=CA))
    o.append(text(X1 + 8, Yt - 8, "|V|, |I|Z₀", size=11, anchor="start"))
    o.append(line(110, 284, 140, 284, stroke=CA, w=2.3)); o.append(text(146, 288, "|V(d)| = |V⁺||1 + Γ(d)|", size=11.5, anchor="start"))
    o.append(line(350, 284, 380, 284, stroke=CH, w=2.0, dash="6 4")); o.append(text(386, 288, "Z₀|I(d)| = |V⁺||1 − Γ(d)|", size=11.5, anchor="start"))
    o.append(svg_close())
    figure("vswr-pattern", "".join(o),
           "The standing-wave pattern of slide 8 of Lecture 36, computed: Γ<sub>L</sub> = 0.5e<sup>jπ/4</sup> and |V⁺| = 1, load on the right, d growing to the left as on the slides. "
           "The voltage peaks where Γ(d) is real and positive, first at d = λ/16, and dips a quarter wavelength further, at 5λ/16. The current does the opposite. "
           "VSWR = 1.5/0.5 = 3; maxima repeat every λ/2.")


def fig_phasor():
    W, H = 640, 330
    o = [svg_open(W, H)]
    R = 120; cx, cy = 300, 165
    MXp = lambda u: cx + R * u; MYp = lambda v: cy - R * v
    o.append(line(MXp(-1.55), cy, MXp(1.35), cy, w=1.2, arrow=True)); o.append(text(MXp(1.35) + 4, cy + 4, "Re Γ", size=11.5, anchor="start"))
    o.append(line(cx, MYp(-1.15), cx, MYp(1.2), w=1.2, arrow=True)); o.append(text(cx + 5, MYp(1.2) + 2, "Im Γ", size=11.5, anchor="start"))
    t = np.linspace(0, 2 * PI, 241); rho = 0.6
    o.append(poly(np.cos(t), np.sin(t), MXp, MYp, stroke="currentColor", w=1.0, opacity=0.5))
    o.append(poly(rho * np.cos(t), rho * np.sin(t), MXp, MYp, stroke=CA, w=1.3, dash="4 3"))
    g = rho * np.exp(1j * np.radians(50))
    # vectors from (-1, 0): 1 + Gamma; to -Gamma: 1 - Gamma
    o.append(line(MXp(-1), cy, MXp(g.real), MYp(g.imag), stroke=C2, w=2.2, arrow=True))
    o.append(text(MXp((-1 + g.real) / 2) - 2, MYp(g.imag / 2) - 12, "1 + Γ", size=12, anchor="middle", fill=C2, weight=600))
    o.append(line(cx, cy, MXp(g.real), MYp(g.imag), stroke=CA, w=1.8, arrow=True))
    o.append(text(MXp(g.real) + 8, MYp(g.imag) - 4, "Γ(d)", size=12, anchor="start", fill=CA))
    o.append(line(MXp(-1), cy, MXp(-g.real), MYp(-g.imag), stroke=CH, w=2.0, arrow=True))
    o.append(text(MXp((-1 - g.real) / 2) - 4, MYp(-g.imag / 2) + 16, "1 − Γ", size=12, anchor="end", fill=CH, weight=600))
    o.append(line(cx, cy, MXp(-g.real), MYp(-g.imag), stroke=CH, w=1.0, dash="3 3"))
    o.append(circle(MXp(-1), cy, 3.5, fill="currentColor", stroke="none")); o.append(text(MXp(-1) - 6, cy - 7, "(−1, 0)", size=11, anchor="end"))
    o.append(circle(MXp(rho), cy, 4.5, fill=CA, stroke="none")); o.append(text(MXp(rho) + 4, cy + 17, "V_max: Γ = +|Γ|", size=10.8, anchor="start", fill=CA))
    o.append(circle(MXp(-rho), cy, 4.5, fill=CA, stroke="none")); o.append(text(MXp(-rho) + 44, cy + 40, "V_min: Γ = −|Γ|", size=10.8, anchor="start", fill=CA))
    o.append(line(MXp(-rho) + 42, cy + 34, MXp(-rho) + 4, cy + 5, stroke=CA, w=0.8))
    o.append(_rot_arrow(Chart(cx, cy, R), rho, np.radians(40), np.radians(14), CA, w=1.3))
    o.append(text(MXp(0.72), MYp(0.45), "d ↑", size=11, anchor="start", fill=CA))
    o.append(text(40, 312, "|V(d)| ∝ |1 + Γ(d)|: longest at Γ = +|Γ|, shortest at Γ = −|Γ|, a half turn (λ/4) apart.", size=11.2, anchor="start"))
    o.append(svg_close())
    figure("vswr-phasor", "".join(o),
           "Slide 3 of Lecture 36 drawn to scale for |Γ| = 0.6. The voltage amplitude is |V⁺| times the length of the vector 1 + Γ(d), drawn from the point (−1, 0) to Γ(d); the current amplitude uses 1 − Γ(d), the vector to −Γ(d). "
           "As d grows, Γ(d) turns clockwise on its circle. 1 + Γ is longest when Γ(d) crosses the positive real axis (a voltage maximum, current minimum) and shortest a half turn later on the negative real axis (a voltage minimum, current maximum).")


def fig_vswr_ex():
    W, H = 660, 400
    o = [svg_open(W, H)]
    ch = Chart(196, 200, 160)
    o.append(ch.grid())
    zL = 2 + 0.8j; gL = gam(zL); rho = abs(gL); S = (1 + rho) / (1 - rho)
    gi = turn(gL, 0.125); zi = zof(gi)
    o.append(ch.gamma_circle(rho, stroke=CA, w=2.0))
    o.append(ch.dot(gL, color=CA, r=4.6)); _pt_label(o, ch, gL, "z_L", 8, -8, CA)
    _walk(o, ch, gL, 0.125, CH)
    o.append(ch.dot(gi, color=CH, r=4.6)); _pt_label(o, ch, gi, "z_in", 9, 12, CH)
    o.append(ch.dot(rho, color=CA, r=5)); _pt_label(o, ch, rho, f"z(d_max) = VSWR = {S:.2f}", 8, 20, CA, size=11)
    o.append(ch.dot(-rho, color=MU, r=4)); _pt_label(o, ch, -rho, f"z(d_min) = {1 / S:.2f}", 6, -9, MU, anchor="start", size=11)
    rows = [("Z₀ = 50 Ω, Z_L = 100 + j40 Ω, ℓ = 0.125λ", 600, None), ("", None, None),
            (f"z_L = 2 + j0.8", None, CA),
            (f"Γ_L = {rho:.3f} ∠ {np.degrees(np.angle(gL)):.1f}°   (ink: 0.42 ∠ 24°)", None, CA),
            (f"VSWR = (1 + |Γ|)/(1 − |Γ|) = {S:.2f}   (ink: 2.4)", None, CA),
            ("read where the circle crosses the", None, None), ("right half of the real axis", None, None), ("", None, None),
            ("λ/8 toward the generator = 90° clockwise:", None, None),
            ("WTG 0.217λ + 0.125λ = 0.342λ", None, None),
            (f"z_in = {_zstr(zi, 3)}   (ink: 1 − j0.85)", None, CH),
            (f"Z_in = {_zstr(50 * zi, 1)} Ω", 600, CH)]
    _panel(o, 408, 40, rows)
    o.append(svg_close())
    figure("smith-vswr", "".join(o),
           "The Lecture 36 example on the chart, computed. The load's constant-|Γ| circle crosses the positive real axis at z = 2.40, which is the VSWR, and the negative side at 1/2.40. "
           "A quarter turn clockwise (λ/8) takes the load to the input impedance. The ink reads 1 − j0.85 there; the formula gives 0.990 − j0.901.")


# ---------------------------------------------------------------- Lecture 37
def fig_segments():
    W, H = 660, 380
    o = [svg_open(W, H)]
    ch = Chart(196, 205, 160)
    o.append(ch.grid())
    g3 = gam(4.0); g2 = gam(2.0)
    o.append(ch.gamma_circle(abs(g3), stroke=CH, w=2.0))
    o.append(ch.gamma_circle(abs(g2), stroke=CA, w=2.0, dash="7 4"))
    o.append(ch.dot(g3, color=CH, r=4.6)); _pt_label(o, ch, g3, "z_L = 4", 6, 19, CH)
    o.append(ch.dot(-g3, color=CH, r=4.6)); _pt_label(o, ch, -g3, "z₂ = 0.25", -2, -10, CH, anchor="middle")
    o.append(_rot_arrow(ch, abs(g3), 0.4, -PI + 0.5, CH, w=1.3))
    o.append(ch.dot(-g2, color=CA, r=4.2)); _pt_label(o, ch, -g2, "0.5", 2, -9, CA, anchor="middle", size=11)
    o.append(ch.dot(g2, color=CA, r=4.2)); _pt_label(o, ch, g2, "2", 2, -9, CA, anchor="middle", size=11)
    o.append(ch.dot(0, color=C2, r=5.5))
    rows = [("z_L = 4, quarter-wave section at the", 600, None), ("nearest voltage minimum, d_q = λ/4", 600, None), ("", None, None),
            ("segment 3 (Z₀, load to d_q):", 600, CH), ("from z_L = 4 half a turn to z₂ = 0.25,", None, None), ("VSWR 4", None, None), ("", None, None),
            ("segment 2 (Z_q = Z₀√z₂ = 0.5 Z₀),", 600, CA), ("normalized to Z_q: from 0.5 to 2,", None, None), ("VSWR 2; Z_in = 2 Z_q = Z₀", None, None), ("", None, None),
            ("segment 1 (Z₀): the centre, z = 1,", 600, C2), ("VSWR 1, no reflection", None, None)]
    _panel(o, 410, 46, rows)
    o.append(svg_close())
    figure("qwt-segments", "".join(o),
           "Slides 13–14 of Lecture 37 drawn to scale. Each segment of the matched line has its own circle, normalized to its own characteristic impedance. "
           "On the load side the circle passes through z<sub>L</sub> = 4 and, half a turn later, through z<sub>2</sub> = 0.25 (VSWR 4). The quarter-wave section, normalized to Z<sub>q</sub> = 0.5Z<sub>0</sub>, "
           "sees 0.5 and turns it into 2 (VSWR 2), which is Z<sub>0</sub>. The first segment sits at the centre.")


def fig_design():
    W, H = 680, 400
    o = [svg_open(W, H)]
    ch = Chart(196, 200, 160)
    o.append(ch.grid())
    zL = 0.6 + 1.2j; gL = gam(zL); rho = abs(gL); th = np.angle(gL); S = (1 + rho) / (1 - rho)
    dmax = th / (4 * PI); dmin = dmax + 0.25
    o.append(ch.gamma_circle(rho, stroke=CA, w=1.2, dash="4 3"))
    o.append(ch.dot(gL, color=CA, r=4.6)); _pt_label(o, ch, gL, "z_L = 0.6 + j1.2", 8, -8, CA)
    o.append(ch.arc(rho * 1.0, th, 0, stroke=CH, w=2.6))
    o.append(_rot_arrow(ch, rho, 0.12, 0.0, CH, w=1.3))
    o.append(ch.dot(rho, color=CH, r=5)); _pt_label(o, ch, rho, f"{S:.2f}", 2, 20, CH, anchor="middle")
    o.append(ch.arc(rho * 0.86, th, -PI, stroke=C2, w=2.2))
    o.append(_rot_arrow(ch, rho * 0.86, -PI + 0.12, -PI, C2, w=1.3))
    o.append(ch.dot(-rho, color=C2, r=5)); _pt_label(o, ch, -rho, f"{1 / S:.3f}", -2, -10, C2, anchor="middle")
    rows = [("Z₀ = 50 Ω, Z_L = 30 + j60 Ω (slide 10)", 600, None), ("", None, None),
            (f"Γ_L = 0.2 + j0.6 = {rho:.3f} ∠ {np.degrees(th):.1f}°", None, CA),
            (f"VSWR = {S:.2f}", None, CA), ("", None, None),
            (f"choice 1, at the voltage maximum:", 600, CH),
            (f"d_max = λθ/4π = {dmax:.4f}λ", None, None),
            (f"z(d_max) = {S:.3f},  Z₂ = {50 * S:.1f} Ω", None, None),
            (f"Z_q = 50√{S:.3f} = {50 * np.sqrt(S):.1f} Ω", 600, CH), ("", None, None),
            (f"choice 2, at the voltage minimum:", 600, C2),
            (f"d_min = d_max + λ/4 = {dmin:.4f}λ", None, None),
            (f"z(d_min) = {1 / S:.4f},  Z₂ = {50 / S:.2f} Ω", None, None),
            (f"Z_q = 50/√{S:.3f} = {50 / np.sqrt(S):.1f} Ω", 600, C2)]
    _panel(o, 408, 40, rows)
    o.append(svg_close())
    figure("qwt-design", "".join(o),
           "Slide 10 of Lecture 37 (\"Design a QWT, 2 choices\") worked on the chart; the deck leaves the chart blank. From z<sub>L</sub> = 0.6 + j1.2, turning clockwise reaches the real axis first at the voltage maximum, "
           "z = VSWR = 4.44, after 0.099λ, and a quarter wavelength later at the voltage minimum, z = 1/4.44. A quarter-wave section at either point matches the load: 105.4 Ω at the maximum, 23.7 Ω at the minimum.")


if __name__ == "__main__":
    fig_ex1(); fig_ex23(); fig_ex4(); fig_pattern(); fig_phasor(); fig_vswr_ex(); fig_segments(); fig_design()
