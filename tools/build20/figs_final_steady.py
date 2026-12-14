#!/usr/bin/env python3
"""Figures for four build-20 worked-variant pages (final/driven-line-power seed 1082, final/stub-resonances seed 3539,
final/quarter-wave-section-source seed 3064, final/quickfire-mc-final seed 502).

Each function returns one <figure class="ece-fig"> block (no blank lines inside). Points are computed from
Gamma = (z - 1)/(z + 1), Gamma(d) = Gamma_L exp(-j 2 beta d), z = (1 + Gamma)/(1 - Gamma), and the stub formula
X = -Z0 cot(beta l); the same numbers are asserted in tools/build20/checks/<name>.py.

    python3 tools/build20/figs_final_steady.py            # writes tools/build20/figs_out/<name>.html and .png previews
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
_argv, sys.argv = sys.argv, sys.argv[:1]          # figs.py reads sys.argv[1] as an output folder
from figs import svg_open, svg_close, line, circle, path, rect, text as _text, np  # noqa: E402
from figs_l34 import Chart, gam, zof, _zstr, _rot_arrow  # noqa: E402
from figs_l35_37 import text, _panel, _pt_label, _walk, CA, CH, C2, MU, PI  # noqa: E402
sys.argv = _argv


def wrap(svg, caption):
    html = f'<figure class="ece-fig">{svg}<figcaption>{caption}</figcaption></figure>'
    return "\n".join(l.strip() for l in html.splitlines() if l.strip())


def server_circuit(svg):
    """The circuit drawn by the question's server.py, joined onto one line."""
    return " ".join(l.strip() for l in svg.splitlines() if l.strip())


def fig_circuit(vg, rg, line_txt, zl, caption):
    """generator (Vg, Rg) -- a two-wire line -- a load, with the input and load terminals marked"""
    W, H = 680, 170
    o = [svg_open(W, H)]
    yt, yb, xs, xi, xl = 50, 130, 135, 260, 545
    o.append(circle(xs, 90, 16))
    o.append(path(f"M{xs - 8},90 q4,-8 8,0 t8,0"))
    o.append(path(f"M{xs},74 V{yt} H{xs + 30} l5,-8 10,16 10,-16 10,16 10,-16 10,16 5,-8 H{xi}"))
    o.append(path(f"M{xs},106 V{yb} H{xi}"))
    o.append(line(xi, yt, xl, yt, w=2.2)); o.append(line(xi, yb, xl, yb, w=2.2))
    o.append(path(f"M{xl},{yt} V72 M{xl},108 V{yb}"))
    o.append(rect(xl - 10, 72, 20, 36))
    for x in (xi, xl):
        o.append(circle(x, yt, 3.5, fill="currentColor", stroke="none")); o.append(circle(x, yb, 3.5, fill="currentColor", stroke="none"))
    o.append(text(xs - 22, 95, vg, size=13, anchor="end"))
    o.append(text(xs + 65, yt - 16, rg, size=13))
    o.append(text((xi + xl) / 2, 95, line_txt, size=13, fill=CA))
    o.append(text(xl + 18, 95, zl, size=13, anchor="start"))
    o.append(text(xi, yb + 22, "input", size=12, fill=MU)); o.append(text(xl, yb + 22, "load", size=12, fill=MU))
    o.append(text(xi + 8, 95, "Ṽ_in", size=12, anchor="start", fill=CH))
    o.append(line(xi + 4, yt + 8, xi + 4, yb - 8, stroke=CH, w=1.0, dash="2 3"))
    o.append(svg_close())
    return wrap("".join(o), caption)


# ------------------------------------------------------------------ driven-line-power, seed 1082
def fig_dlp_chart(zL, frac, Z0):
    W, H = 680, 400
    o = [svg_open(W, H)]
    ch = Chart(196, 200, 160)
    o.append(ch.grid())
    gL = gam(zL); rho = abs(gL)
    gi = gL * np.exp(-1j * 4 * PI * frac); zi = zof(gi)
    wtg0 = ((PI - np.angle(gL)) / (4 * PI)) % 0.5
    wtg1 = (wtg0 + frac) % 0.5
    o.append(ch.gamma_circle(rho, stroke=CA, w=1.2, dash="4 3"))
    o.append(ch.dot(gL, color=CA, r=4.6)); _pt_label(o, ch, gL, "z_L", 8, 14, CA)
    _walk(o, ch, gL, frac, CH)
    o.append(ch.dot(gi, color=CH, r=4.6)); _pt_label(o, ch, gi, "z_in", -8, -9, CH, anchor="end")
    deg = np.degrees
    rows = [(f"Z₀ = {Z0} Ω, Z_L = {_zstr(Z0 * zL, 1)} Ω, ℓ = {frac:g}λ", 600, None), ("", None, None),
            (f"z_L = {_zstr(zL, 2)}", None, CA),
            (f"Γ_L = {rho:.3f} ∠ {deg(np.angle(gL)):.1f}°".replace("-", "−"), None, CA),
            (f"WTG scale: {wtg0:.3f}λ", None, None), ("", None, None),
            (f"turn clockwise 720° × {frac:g} = {720 * frac:g}°", None, CH),
            (f"WTG: {wtg0:.3f}λ + {frac:g}λ → {wtg1:.3f}λ", None, CH),
            (f"Γ_in = {rho:.3f} ∠ {deg(np.angle(gi)):.1f}°".replace("-", "−"), None, CH),
            (f"z_in = {_zstr(zi, 3)}", None, CH),
            (f"Z_in = {_zstr(Z0 * zi, 1)} Ω", 600, CH)]
    _panel(o, 408, 40, rows)
    o.append(svg_close())
    cap = (f"Part (a) on the chart (computed). The load z<sub>L</sub> = {_zstr(zL)} sits on the |Γ| = {rho:.3f} circle. "
           f"Moving {frac:g}λ toward the generator turns it {720 * frac:g}° clockwise along that circle to z<sub>in</sub> = {_zstr(zi, 3)}, "
           "above the axis: the input is inductive even though the load is capacitive.")
    return wrap("".join(o), cap)


# ------------------------------------------------------------------ stub-resonances, seed 3539
def fig_stub_X(Z0, f0, f1, X1, fmax=1600):
    """input reactance of the open stub against frequency, X = -Z0 cot(90 deg f/f0)"""
    W, H = 680, 330
    o = [svg_open(W, H)]
    x0, x1, yc, sy, lim = 60, 600, 165, 38, 3.2
    MX = lambda f: x0 + (x1 - x0) * f / fmax
    MY = lambda u: yc - sy * u
    # bands where the stub blocks (open) and shorts
    for m in range(1, int(fmax // f0) + 1):
        f = m * f0
        col = CH if m % 2 == 0 else C2
        o.append(line(MX(f), MY(lim), MX(f), MY(-lim), stroke=col, w=1.0, dash="3 3"))
        lab = "open" if m % 2 == 0 else "short"
        o.append(text(MX(f), MY(-lim) + 16, f"{f:g}", size=10.5, fill=MU))
        o.append(text(MX(f), MY(lim) - 6, lab, size=10.5, fill=col))
    o.append(line(x0, yc, x1 + 6, yc, w=1.3, arrow=True))
    o.append(text(x1 + 10, yc + 4, "f (MHz)", size=12, anchor="start"))
    o.append(line(x0, MY(-lim), x0, MY(lim) - 14, w=1.3, arrow=True))
    o.append(text(x0 - 6, MY(lim) - 20, "X / Z₀", size=12, anchor="end"))
    for u in (-2, -1, 1, 2):
        o.append(line(x0 - 3, MY(u), x0 + 3, MY(u), w=1.0))
        o.append(text(x0 - 6, MY(u) + 4, f"{u:+d}".replace("-", "−"), size=10, anchor="end", fill=MU))
    # the curve, one branch per half period
    for k in range(int(fmax // (2 * f0)) + 1):
        fa, fb = 2 * k * f0, min(2 * (k + 1) * f0, fmax)
        fs = np.linspace(fa + 1e-6, fb - 1e-6, 4000)
        u = -1 / np.tan(np.radians(90 * fs / f0))
        keep = np.abs(u) <= lim
        if keep.any():
            pts = [(MX(f), MY(v)) for f, v in zip(fs[keep], u[keep])]
            pts = pts[::8] + [pts[-1]]
            o.append(path("M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts), stroke=CA, w=2.2))
    # the operating point
    o.append(circle(MX(f1), MY(X1 / Z0), 4.6, fill=CH, stroke="none"))
    o.append(text(MX(f1) + 8, MY(X1 / Z0) + 16, f"{f1:g} MHz: X = {X1:g} Ω".replace("-", "−"), size=11.5, anchor="start", fill=CH))
    o.append(text(MX(0.5 * f0) + 6, MY(2.4), "capacitive", size=10.5, anchor="start", fill=MU))
    o.append(text(MX(1.5 * f0), MY(2.4), "inductive", size=10.5, fill=MU))
    o.append(svg_close())
    cap = (f"Input reactance of the open stub against frequency (computed, X = −Z<sub>0</sub> cot βℓ with βℓ = 90° · f/{f0:g} MHz). "
           f"It is capacitive below f<sub>0</sub> = {f0:g} MHz, a short circuit (X = 0) at the odd multiples of f<sub>0</sub>, "
           f"and an open circuit (X infinite) at the even multiples, where it blocks the series loop of part (f). The dot is the operating point of parts (a)–(d).")
    return wrap("".join(o), cap)


# ------------------------------------------------------------------ quickfire-mc-final, seed 502
def fig_qf_chart(S):
    W, H = 680, 400
    o = [svg_open(W, H)]
    ch = Chart(196, 200, 160)
    o.append(ch.grid())
    # item 1: the outer circle, r = 0, holds every pure reactance
    o.append(ch.gamma_circle(1.0, stroke=CH, w=3.0))
    for x in (0.5, 1, -2):
        o.append(ch.dot(gam(1j * x), color=CH, r=4.2))
    _pt_label(o, ch, gam(1j), "z = j1", 9, 18, CH)
    # item 3: a 270 degree clockwise turn (3 lambda/8 toward the generator) from a sample point
    g0 = 0.35 * np.exp(1j * PI / 2)
    o.append(ch.dot(g0, color=CA, r=4.4)); _pt_label(o, ch, g0, "start", 8, -6, CA)
    _walk(o, ch, g0, 3 / 8, CA, w=2.2, head_at=0.9)
    g1 = g0 * np.exp(-1j * 4 * PI * 3 / 8)
    o.append(ch.dot(g1, color=CA, r=4.4)); _pt_label(o, ch, g1, "end", -8, -8, CA, anchor="end")
    # item 6: |Gamma| for VSWR = S; the circle crosses the right axis at z = S (maximum) and the left at 1/S (minimum)
    rho = (S - 1) / (S + 1)
    o.append(ch.gamma_circle(rho, stroke=C2, w=1.4, dash="5 3"))
    o.append(ch.dot(rho, color=C2, r=4.6)); _pt_label(o, ch, rho, f"V_max: z = {S:g}", -40, 46, C2)
    o.append(ch.dot(-rho, color=C2, r=4.6)); _pt_label(o, ch, -rho, f"V_min: z = 1/{S:g}", -34, 46, C2)
    rows = [("Three of this variant's items on one chart", 600, None), ("", None, None),
            ("(1) outer circle |Γ| = 1, r = 0:", None, CH), ("     every pure reactance z = jx", None, CH), ("", None, None),
            ("(3) 3λ/8 toward the generator:", None, CA), ("     720° × 3/8 = 270° clockwise", None, CA),
            ("     (from any start point)", None, CA), ("", None, None),
            (f"(6) VSWR = {S:g}: |Γ| = {rho:.1f}", None, C2), (f"     z = {S:g} at a maximum,", None, C2),
            (f"     z = 1/{S:g} = {1 / S:g} at a minimum", None, C2)]
    _panel(o, 408, 40, rows)
    o.append(svg_close())
    cap = ("Items (1), (3) and (6) on the chart (computed). Pure reactances lie on the rim (red). A move of 3λ/8 toward the generator is a 270° clockwise turn on the |Γ| circle (blue, shown from a sample point). "
           f"The VSWR = {S:g} circle (dashed) cuts the right-hand axis at z = {S:g}, the impedance at a voltage maximum, and the left-hand axis at z = {1 / S:g}, the impedance at a minimum.")
    return wrap("".join(o), cap)


# ------------------------------------------------------------------ preview
COLORS = {"var(--accent)": "#2a6fdb", "var(--accent2)": "#2a9d6f", "var(--hi)": "#d9342b", "var(--muted)": "#777777",
          "currentColor": "#222222", "context-stroke": "#222222"}


def png_preview(html, out):
    import subprocess
    svg = re.search(r"<svg.*?</svg>", html, re.S).group(0)
    if "xmlns=" not in svg:
        svg = svg.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"', 1)
    for k, v in COLORS.items():
        svg = svg.replace(k, v)
    subprocess.run(["rsvg-convert", "-w", "1360", "-b", "white", "-o", out], input=svg.encode(), check=True)


if __name__ == "__main__":
    out = os.path.join(HERE, "figs_out")
    os.makedirs(out, exist_ok=True)
    figs = {"dlp-chart": fig_dlp_chart(2 - 0.4j, 0.3, 50),
            "stub-X": fig_stub_X(50, 250, 125, -50),
            "qf-chart": fig_qf_chart(4),
            "dlp-circuit": fig_circuit("V_g = 2∠0° V", "R_g = 25 Ω", "Z₀ = 50 Ω,  ℓ = 0.3λ", "Z_L = 100 − j20 Ω",
                                       "The circuit of this variant (redrawn from the question's sketch with the numbers filled in). Seen from the generator, the line and its load are one impedance Z<sub>in</sub> across the input terminals."),
            "qwss-circuit": fig_circuit("V_g = 12∠0° V", "R_g = 50 Ω", "Z_q = 75 Ω,  ℓ = λ/4 at 750 MHz", "R_L = 50 Ω",
                                        "The circuit of this variant (redrawn from the question's sketch with the numbers filled in). The section is a quarter wave long at 750 MHz and a half wave long at 1500 MHz.")}
    for name, html in figs.items():
        open(os.path.join(out, name + ".html"), "w").write(html + "\n")
        png_preview(html, os.path.join(out, name + ".png"))
        print("wrote", name)
