#!/usr/bin/env python3
"""Solution Smith charts for five worked-variant pages (build 20, content/prairielearn/7-final/):
smith-chart-reading (seed 1013), impedance-along-the-line (2790), vswr-slotted-line (3265),
quarter-wave-complex-load (1732) and shunt-stub-admittance (8561).

Built with the site's chart helpers (Chart of tools/figs_l34.py, the walk/opposite/panel helpers of
tools/figs_l35_37.py), in the same 680 x 400 layout as tools/figs_final.py: chart on the left, the readings on
the right. Every point is computed here from Gamma = (z - 1)/(z + 1), Gamma(d) = Gamma_L exp(-j 2 beta d) and
z = (1 + Gamma)/(1 - Gamma); the check scripts next to this file assert the same numbers against PrairieLearn.

Each fig_* returns (figure_html, numbers). render_png(html, path) writes a PNG preview with the CSS variables
replaced by real colours (only for looking at the figure; nothing is written into content/).
"""
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, TOOLS)
_argv, sys.argv = sys.argv, sys.argv[:1]          # figs.py reads sys.argv[1] as its output folder: hide our args
from figs import svg_open, svg_close, line, circle, rect, path  # noqa: E402
from figs_l34 import Chart, gam, zof, _zstr, _rot_arrow  # noqa: E402
from figs_l35_37 import text, turn, _panel, _pt_label, _walk, _opposite, CA, CH, C2, MU, PI  # noqa: E402
sys.argv = _argv
import numpy as np  # noqa: E402


def wrap(svg, caption):
    html = f'<figure class="ece-fig">{svg}<figcaption>{caption}</figcaption></figure>'
    return "".join(l.strip() if i else l for i, l in enumerate(html.splitlines()) if l.strip())


def wrap_server_svg(svg, caption):
    """a server-drawn SVG (currentColor only) as one line inside the site's figure block"""
    one = " ".join(l.strip() for l in svg.splitlines() if l.strip())
    return f'<figure class="ece-fig">{one}<figcaption>{caption}</figcaption></figure>'


def render_png(html, out):
    svg = re.search(r"<svg.*</svg>", html, re.S).group(0)
    for k, v in {"var(--accent)": "#2b7bb9", "var(--accent2)": "#2a9d55", "var(--hi)": "#d1495b", "var(--muted)": "#888888"}.items():
        svg = svg.replace(k, v)
    if "xmlns=" not in svg:
        svg = svg.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
    with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False) as f:
        f.write(svg)
    subprocess.run(["rsvg-convert", "-b", "white", "-z", "1.6", "-o", out, f.name], check=True)
    os.unlink(f.name)


def _deg(g):
    return float(np.degrees(np.angle(g)))


def _wtg(g):
    """reading of the wavelengths-toward-generator scale for the radius through Gamma (0 at the left end)"""
    return ((180 - _deg(g)) / 720) % 0.5


def _radius(o, ch, g, col, reach=1.06):
    X0, Y0 = ch.pt(0)
    X1, Y1 = ch.pt(reach * g / abs(g))
    o.append(line(X0, Y0, X1, Y1, stroke=col, w=1.0, dash="5 3"))


def _square(o, ch, g, col):
    X, Y = ch.pt(g)
    o.append(rect(X - 4, Y - 4, 8, 8, fill=col, stroke="none"))


# ------------------------------------------------------------------ smith-chart-reading, seed 1013
def fig_reading():
    Z0, zA, frac = 75, 0.6 + 0.6j, 1 / 6
    gA = gam(zA); rho = abs(gA); S = (1 + rho) / (1 - rho)
    gC = turn(gA, frac); zC = zof(gC); yA = 1 / zA
    wA = _wtg(gA); dmax = (0.25 - wA) % 0.5
    W, H = 680, 400
    o = [svg_open(W, H)]
    ch = Chart(196, 200, 160)
    o.append(ch.grid())
    o.append(ch.gamma_circle(rho, stroke=CA, w=1.2, dash="4 3"))
    _radius(o, ch, gA, MU)
    X, Y = ch.pt(1.07 * gA / rho)
    o.append(text(X - 4, Y - 4, f"{wA:.3f}λ WTG", size=10.5, anchor="end", fill=MU))
    _walk(o, ch, gA, frac, CH, head_at=0.5)
    o.append(ch.dot(rho, color=C2, r=4.2)); _pt_label(o, ch, rho, f"VSWR = {S:.2f}", 9, -9, C2)
    _opposite(o, ch, gA, CA)
    _pt_label(o, ch, -gA, "D = y_L", 8, 14, CA)
    o.append(ch.dot(gA, color=CA, r=4.6)); _pt_label(o, ch, gA, "A = z_L", -8, -9, CA, anchor="end")
    o.append(ch.dot(gC, color=CH, r=4.6)); _pt_label(o, ch, gC, "C", 9, 15, CH)
    rows = [(f"Z₀ = {Z0} Ω, load at A, move d = λ/6", 600, None), ("", None, None),
            (f"A: r = 0.6, x = 0.6 → Z_L = {_zstr(Z0 * zA, 1)} Ω", None, CA),
            (f"dashed circle meets the right axis at {S:.2f} = VSWR", None, C2),
            (f"radius = {rho:.3f} on the ruler = |Γ_L|", None, C2),
            (f"radius through A: {wA:.3f}λ WTG, ∠Γ_L = {_deg(gA):.0f}°", None, MU), ("", None, None),
            (f"D, across the centre: y_L = {_zstr(yA, 3)}", None, CA),
            (f"λ/6 clockwise = 720° × 1/6 = 120°", None, CH),
            (f"{wA:.3f}λ + {frac:.3f}λ = {wA + frac:.3f}λ WTG", None, CH),
            (f"C: z(λ/6) = {_zstr(zC, 2)}", 600, CH), ("", None, None),
            (f"V_max: right axis at 0.25λ WTG", None, C2),
            (f"d_max = 0.25λ − {wA:.3f}λ = {dmax:.3f}λ", 600, C2)]
    _panel(o, 408, 40, rows)
    o.append(svg_close())
    cap = (f"The chart of this variant with the moves drawn (computed). A is z<sub>L</sub> = 0.6 + j0.6 on the |Γ| = {rho:.3f} circle; the radius through A "
           f"meets the inner ring at {wA:.3f}λ. The red arc is d = λ/6 toward the generator, 120° clockwise, ending at C = {_zstr(zC, 2)}; it passes the "
           f"voltage maximum on the right-hand axis (r = VSWR = {S:.2f}) after {dmax:.3f}λ. D, straight across the centre from A, is y<sub>L</sub>.")
    return wrap("".join(o), cap), dict(rho=rho, S=S, wtg=wA, ang=_deg(gA), zC=zC, yA=yA, dmax=dmax, gA=gA, gC=gC)


# ------------------------------------------------------------------ impedance-along-the-line, seed 2790
def fig_along():
    Z0, zL, frac = 50, 2 + 2j, 0.4
    gL = gam(zL); rho = abs(gL); S = (1 + rho) / (1 - rho)
    gi = turn(gL, frac); zi = zof(gi); yi = 1 / zi
    wL = _wtg(gL)
    W, H = 680, 400
    o = [svg_open(W, H)]
    ch = Chart(196, 200, 160)
    o.append(ch.grid())
    o.append(ch.gamma_circle(rho, stroke=CA, w=1.2, dash="4 3"))
    _walk(o, ch, gL, frac, CH, head_at=0.9)
    o.append(ch.dot(rho, color=C2, r=4.2)); _pt_label(o, ch, rho, f"VSWR = {S:.2f}", 8, -14, C2)
    _opposite(o, ch, gi, CH)
    _pt_label(o, ch, -gi, "y_in", 8, 15, CH)
    o.append(ch.dot(gL, color=CA, r=4.6)); _pt_label(o, ch, gL, "z_L", 8, -8, CA)
    o.append(ch.dot(gi, color=CH, r=4.6)); _pt_label(o, ch, gi, "z_in", -9, -8, CH, anchor="end")
    rows = [("Z₀ = 50 Ω, Z_L = 100 + j100 Ω, ℓ = 0.4λ", 600, None), ("", None, None),
            ("z_L = 2 + j2", None, CA),
            (f"Γ_L = {rho:.3f} ∠ {_deg(gL):.1f}°,  WTG {wL:.3f}λ", None, CA),
            (f"VSWR = {S:.2f} (right-hand axis)", None, C2), ("", None, None),
            ("turn 720° × 0.4 = 288° clockwise", None, CH),
            (f"{wL:.3f}λ + 0.4λ = {wL + frac:.3f}λ → {(wL + frac) % 0.5:.3f}λ", None, CH),
            (f"Γ_in = {rho:.3f} ∠ {_deg(gi):.1f}°", None, CH),
            (f"z_in = {_zstr(zi, 3)}", None, CH),
            (f"Z_in = {_zstr(Z0 * zi, 1)} Ω", 600, CH),
            (f"y_in = {_zstr(yi, 3)}  (opposite point)", None, CH),
            (f"Y_in = {_zstr(1000 * yi / Z0, 2)} mS", 600, CH)]
    _panel(o, 408, 40, rows)
    o.append(svg_close())
    cap = (f"This variant on the chart (computed). z<sub>L</sub> = 2 + j2 sits on the |Γ| = {rho:.3f} circle. The line is 0.4λ long, so the point turns "
           f"288° clockwise (toward the generator; the red arc, more than half a turn) to z<sub>in</sub> = {_zstr(zi, 3)}. The square across the centre is "
           f"y<sub>in</sub>, and the circle crosses the right-hand axis at the VSWR, {S:.2f}.")
    return wrap("".join(o), cap), dict(rho=rho, S=S, wtg=wL, zi=zi, yi=yi, gi=gi)


# ------------------------------------------------------------------ vswr-slotted-line, seed 3265
def fig_vswr():
    Z0, S, frac, lam = 100, 3.0, 0.1, 6.0
    rho = (S - 1) / (S + 1)
    gmin = complex(-rho, 0)
    gL = turn(gmin, -frac); zL = zof(gL)
    W, H = 680, 400
    o = [svg_open(W, H)]
    ch = Chart(196, 200, 160)
    o.append(ch.grid())
    o.append(ch.gamma_circle(rho, stroke=CA, w=1.2, dash="4 3"))
    _walk(o, ch, gmin, -frac, CH)
    # from the load clockwise past the minimum on to the maximum: d_max = 0.35 lambda (thin, inside the circle)
    a0 = np.angle(gL); a1 = a0 - 4 * PI * 0.35
    o.append(ch.arc(0.82 * rho, a0, a1, stroke=C2, w=1.3))
    o.append(_rot_arrow(ch, 0.82 * rho, a1 + 0.12, a1, C2, w=1.2))
    o.append(ch.dot(gmin, color=C2, r=4.4)); _pt_label(o, ch, gmin, "V_min: 1/3", -6, -9, C2, anchor="end")
    o.append(ch.dot(rho, color=C2, r=4.4)); _pt_label(o, ch, rho, "V_max: 3", 10, -10, C2)
    o.append(ch.dot(gL, color=CH, r=4.6)); _pt_label(o, ch, gL, "z_L", -9, 15, CH, anchor="end")
    rows = [("Z₀ = 100 Ω; V_max = 12 V, V_min = 4 V", 600, None),
            ("minima at 0.6 cm and 3.6 cm", 600, None), ("", None, None),
            ("λ = 2 × 3.0 cm = 6 cm, f = c/λ = 5 GHz", None, None),
            (f"VSWR = 12/4 = 3,  |Γ_L| = 2/4 = {rho:.1f}", None, C2),
            ("start at z = 1/3 (left axis): the minimum", None, C2), ("", None, None),
            ("d_min = 0.6 cm = 0.1λ toward the load:", None, CH),
            ("counter-clockwise 72°", None, CH),
            (f"Γ_L = {rho:.1f} ∠ {_deg(gL):.0f}°,  z_L = {_zstr(zL, 3)}".replace("-", "−"), None, CH),
            (f"Z_L = {_zstr(Z0 * zL, 1)} Ω  (lower half: capacitive)", 600, CH), ("", None, None),
            ("V_max a quarter turn on: 0.1λ + 0.25λ = 0.35λ", None, C2),
            ("d_max = 0.35 × 6 cm = 2.1 cm", 600, C2)]
    _panel(o, 408, 40, rows)
    o.append(svg_close())
    cap = (f"The measurement read backwards on the chart (computed). The VSWR of 3 fixes the circle, |Γ| = 0.5; a voltage minimum is where it crosses the left-hand axis, "
           f"at z = 1/3. The load is 0.1λ from that minimum toward the load: the red arc turns 72° counter-clockwise to z<sub>L</sub> = {_zstr(zL, 3)}. "
           "The thin green arc goes the other way, from the load toward the generator, past the minimum to the maximum on the right-hand axis, 0.35λ in all.")
    return wrap("".join(o), cap), dict(rho=rho, zL=zL, ang=_deg(gL), gL=gL)


# ------------------------------------------------------------------ quarter-wave-complex-load, seed 1732
def fig_qw():
    Z0, zL, lam = 50, 0.4 - 1j, 50.0
    gL = gam(zL); rho = abs(gL); S = (1 + rho) / (1 - rho)
    th = np.angle(gL) % (2 * PI)
    fmax = th / (4 * PI); fmin = fmax - 0.25 if fmax >= 0.25 else fmax + 0.25
    wL = _wtg(gL)
    W, H = 680, 400
    o = [svg_open(W, H)]
    ch = Chart(196, 200, 160)
    o.append(ch.grid())
    o.append(ch.gamma_circle(rho, stroke=CA, w=1.2, dash="4 3"))
    a0 = np.angle(gL)
    o.append(ch.arc(rho, a0, a0 - 4 * PI * fmin, stroke=CH, w=2.6))
    o.append(_rot_arrow(ch, rho, -PI + 0.42, -PI + 0.28, CH, w=1.3))
    o.append(ch.arc(0.84 * rho, a0, a0 - 4 * PI * fmax, stroke=C2, w=1.6))
    o.append(_rot_arrow(ch, 0.84 * rho, -2 * PI + 0.14, -2 * PI, C2, w=1.2))
    o.append(ch.dot(-rho, color=CH, r=5)); _pt_label(o, ch, -rho, f"1/S = {1 / S:.3f}", 4, -17, CH, anchor="middle")
    o.append(ch.dot(rho, color=C2, r=5)); _pt_label(o, ch, rho, f"S = {S:.2f}", 8, -13, C2)
    o.append(ch.dot(gL, color=CA, r=4.6)); _pt_label(o, ch, gL, "z_L = 0.4 − j1", 8, 16, CA)
    rows = [("Z₀ = 50 Ω, Z_L = 20 − j50 Ω, λ = v/f = 50 cm", 600, None), ("", None, None),
            (f"Γ_L = {rho:.3f} ∠ {np.degrees(np.angle(gL)):.1f}° = {rho:.3f} ∠ {np.degrees(th):.1f}°".replace("-", "−"), None, CA),
            (f"VSWR = {S:.2f},  reflected {100 * rho ** 2:.1f} %", None, CA),
            (f"radius through z_L: {wL:.3f}λ WTG", None, MU), ("", None, None),
            ("at the voltage minimum (left axis, 0.5λ):", 600, CH),
            (f"d_min = 0.5λ − {wL:.3f}λ = {fmin:.3f}λ = {fmin * lam:.2f} cm", None, CH),
            (f"Z = 50/{S:.2f} = {Z0 / S:.2f} Ω → Z_q = {Z0 / np.sqrt(S):.1f} Ω", 600, CH), ("", None, None),
            ("at the voltage maximum (right axis):", 600, C2),
            (f"d_max = d_min + 0.25λ = {fmax:.3f}λ = {fmax * lam:.2f} cm", None, C2),
            (f"Z = 50 × {S:.2f} = {Z0 * S:.1f} Ω → Z_q = {Z0 * np.sqrt(S):.1f} Ω", 600, C2)]
    _panel(o, 408, 40, rows)
    o.append(svg_close())
    cap = (f"Where the line impedance is real (computed). z<sub>L</sub> = 0.4 − j1 is in the lower (capacitive) half, so the clockwise turn toward the generator "
           f"meets the left-hand axis first: a voltage minimum, z = 1/S, after {fmin:.3f}λ (red). Half a turn later (green, {fmax:.3f}λ from the load) it meets "
           f"the right-hand axis, a voltage maximum, z = S = {S:.2f}. A quarter-wave section can go at either crossing.")
    return wrap("".join(o), cap), dict(rho=rho, S=S, fmax=fmax, fmin=fmin, wtg=wL, th=float(np.degrees(th)))


# ------------------------------------------------------------------ shunt-stub-admittance, seed 8561
def fig_stub():
    Z0, zL, f1, f2 = 50, 0.8 - 2j, 0.15, 0.1
    gL = gam(zL); rho = abs(gL)
    gi = turn(gL, f1); zi = zof(gi); y1 = 1 / zi
    bs = float(np.tan(2 * PI * f2)); yt = y1 + 1j * bs; zt = 1 / yt
    g1 = y1.real
    W, H = 680, 400
    o = [svg_open(W, H)]
    ch = Chart(196, 200, 160)
    o.append(ch.grid())
    o.append(ch.gamma_circle(rho, stroke=CA, w=1.2, dash="4 3"))
    o.append(ch.r_circle(g1, stroke=C2, w=0.9, dash="2 3"))
    _walk(o, ch, gL, f1, CA, head_at=0.8)
    _opposite(o, ch, gi, CA, sq=False)
    # part (d): the open stub adds +j0.727 along the constant-g circle
    o.append(ch.curve(gam(g1 + 1j * np.linspace(y1.imag, yt.imag, 40)), stroke=CH, w=2.8))
    _opposite(o, ch, gam(yt), CH, sq=False)
    # part (e): the new stub cancels b1, down the same circle to the axis
    o.append(ch.curve(gam(g1 + 1j * np.linspace(y1.imag, 0, 120)), stroke=C2, w=2.0, dash="6 3"))
    o.append(ch.dot(gam(g1), color=C2, r=4.4)); _pt_label(o, ch, gam(g1), "(e) y = g_1", -7, 17, C2, anchor="end")
    o.append(ch.dot(gL, color=CA, r=4.4)); _pt_label(o, ch, gL, "z_L", 9, 6, CA)
    o.append(ch.dot(gi, color=CA, r=4.4)); _pt_label(o, ch, gi, "z_in,1", 4, -11, CA, anchor="end")
    _square(o, ch, gam(y1), CA); _pt_label(o, ch, gam(y1), "y_1", -7, 16, CA, anchor="end")
    o.append(ch.dot(gam(yt), color=CH, r=4.6)); _pt_label(o, ch, gam(yt), "y", 6, -8, CH)
    o.append(ch.dot(gam(zt), color=CH, r=4.6)); _pt_label(o, ch, gam(zt), "z_in", -7, 17, CH, anchor="end")
    rows = [("Z₀ = 50 Ω, Z_L = 40 − j100 Ω, ℓ₁ = 0.15λ,", 600, None),
            ("open stub ℓ₂ = 0.1λ in parallel", 600, None), ("", None, None),
            (f"z_L = 0.8 − j2,  Γ_L = {rho:.3f} ∠ {_deg(gL):.1f}°".replace("-", "−"), None, CA),
            (f"0.15λ clockwise (108°): z_in,1 = {_zstr(zi, 3)}", None, CA),
            (f"across the centre: y_1 = {_zstr(y1, 2)}", None, CA), ("", None, None),
            (f"stub: y_s = j tan 36° = j{bs:.3f}", None, CH),
            (f"along g = {g1:.3f}: y = {_zstr(yt, 3)}", None, CH),
            (f"across: z_in = {_zstr(zt, 4)}", None, CH),
            (f"Z_in = {_zstr(Z0 * zt, 2)} Ω", 600, CH), ("", None, None),
            (f"(e) stub must give −j{y1.imag:.3f}: y = {g1:.3f}", None, C2),
            (f"Z_in = 50/{g1:.3f} = {Z0 / g1:.2f} Ω", 600, C2)]
    _panel(o, 408, 40, rows)
    o.append(svg_close())
    cap = (f"The parallel connection on the chart (computed). Line 1 turns z<sub>L</sub> 0.15λ clockwise on its |Γ| = {rho:.3f} circle to z<sub>in,1</sub>; "
           f"the point across the centre, read on the same grid as g + jb, is y<sub>1</sub> = {_zstr(y1, 2)}. The open stub adds susceptance only, so the total "
           f"moves along the circle g = {g1:.2f} (dotted): up by 0.727 to y (red), whose opposite point is z<sub>in</sub>. For part (e) the stub must instead remove "
           f"the 3.13, which brings the point down the same circle to the real axis (green, dashed): y = {g1:.2f}, Z<sub>in</sub> = {Z0 / g1:.1f} Ω.")
    return wrap("".join(o), cap), dict(rho=rho, zi=zi, y1=y1, bs=bs, yt=yt, zt=zt)


if __name__ == "__main__":
    os.makedirs("/tmp/b20figs", exist_ok=True)
    for name, fn in [("reading", fig_reading), ("along", fig_along), ("vswr", fig_vswr), ("qw", fig_qw), ("stub", fig_stub)]:
        html, nums = fn()
        render_png(html, f"/tmp/b20figs/{name}.png")
        print(name, len(html), "\n" in html)
