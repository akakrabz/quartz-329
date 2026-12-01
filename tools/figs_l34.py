#!/usr/bin/env python3
"""Lecture 34 figures (smith-*, line-zd) for the ECE 329 notes: the Smith chart as the Gamma plane,
reading z and Gamma off it, the walk of a shorted or open line, the Lecture 34 slide example, and the line
impedance along a line. smith-reading and smith-stub are used on the Lecture 32 page (slides 6 and 16 of that
deck), smith-grid on the Lecture 31 page (slide 15) and on concepts/smith-chart.

Same helpers and conventions as figs.py (plot helpers from figs_l18.py). Running this module writes
tools/figs/<name>.html. Everything drawn is computed with numpy from Gamma = (z - 1)/(z + 1),
Gamma(d) = Gamma_L exp(-j 2 beta d) and z = (1 + Gamma)/(1 - Gamma); the same numbers are printed and checked in
tools/build15/checks/slides31_34.py. The Gamma plane is drawn with Re(Gamma) to the right and Im(Gamma) up, so a
move toward the generator (d increasing) is a clockwise rotation on the page.
"""
from figs import *
from figs import _sub
from figs_l18 import lin, poly

PI = np.pi
CA, CH, C2, MU = "var(--accent)", "var(--hi)", "var(--accent2)", "var(--muted)"


def gam(z):
    return (z - 1) / (z + 1)


def zof(g):
    return (1 + g) / (1 - g)


def _fmt(v):
    return f"{v:g}".replace("-", "−")


def _zstr(z, nd=2):
    r = round(float(np.real(z)), nd); x = round(float(np.imag(z)), nd)
    if abs(x) < 10 ** (-nd):
        return _fmt(r)
    sign = "+" if x > 0 else "−"
    return f"{_fmt(r)} {sign} j{_fmt(abs(x))}"


class Chart:
    """A Smith chart of radius R centred at (cx, cy): maps Gamma to the page."""

    def __init__(self, cx, cy, R):
        self.cx, self.cy, self.R = cx, cy, R
        self.MX = lambda u: cx + R * u
        self.MY = lambda v: cy - R * v

    def pt(self, g):
        return self.cx + self.R * np.real(g), self.cy - self.R * np.imag(g)

    def curve(self, gs, **kw):
        return poly(np.real(gs), np.imag(gs), self.MX, self.MY, tol=0.15, **kw)

    def r_circle(self, r, **kw):
        t = np.linspace(0, 2 * PI, 241)
        return self.curve(r / (1 + r) + np.exp(1j * t) / (1 + r), **kw)

    def x_arc(self, x, **kw):
        r = np.concatenate(([0.0], np.logspace(-3, 3, 200)))
        return self.curve(gam(r + 1j * x), **kw)

    def gamma_circle(self, rho, **kw):
        t = np.linspace(0, 2 * PI, 241)
        return self.curve(rho * np.exp(1j * t), **kw)

    def arc(self, rho, a0, a1, **kw):
        """arc of radius rho from angle a0 to a1 (radians, a1 < a0 means clockwise on the page)"""
        t = np.linspace(a0, a1, 121)
        return self.curve(rho * np.exp(1j * t), **kw)

    def grid(self, rs=(0.2, 0.5, 1, 2, 5), xs=(0.2, 0.5, 1, 2, 5), labels=True, size=9.5, strong=()):
        o = []
        for r in rs:
            hot = ("r", r) in strong
            o.append(self.r_circle(r, stroke=CA if hot else "currentColor", w=1.9 if hot else 0.8, opacity=None if hot else 0.45))
        for x in xs:
            for s in (1, -1):
                hot = ("x", s * x) in strong
                o.append(self.x_arc(s * x, stroke=C2 if hot else "currentColor", w=1.9 if hot else 0.8, opacity=None if hot else 0.45))
        o.append(line(self.cx - self.R, self.cy, self.cx + self.R, self.cy, w=0.9, opacity=0.6))
        o.append(self.gamma_circle(1.0, w=1.6))
        if labels:
            for r in (0,) + tuple(rs):
                X, Y = self.pt(gam(r))
                o.append(text(X + 2, Y + 11, _fmt(r), size=size, anchor="start", fill=MU))
            for x in xs:
                for s in (1, -1):
                    g = gam(1j * s * x)
                    X, Y = self.pt(1.085 * g)
                    o.append(text(X, Y + 3.5, ("+" if s > 0 else "−") + "j" + _fmt(x), size=size, fill=MU))
        return "".join(o)

    def dot(self, g, color=CH, r=4.2):
        X, Y = self.pt(g)
        return circle(X, Y, r, fill=color, stroke="none")


def _rot_arrow(ch, rho, a0, a1, color, w=1.6):
    """arc with an arrow head at its end (a1); uses a short final straight segment for the marker"""
    t = np.linspace(a0, a1, 81)
    gs = rho * np.exp(1j * t)
    pts = [ch.pt(g) for g in gs]
    d = "M" + " L".join(f"{X:.1f},{Y:.1f}" for X, Y in pts)
    return path(d, stroke=color, w=w, arrow=True)


def fig_grid():
    W, H = 660, 388
    o = [svg_open(W, H)]
    ch = Chart(196, 196, 158)
    o.append(ch.grid(strong=(("r", 1), ("x", 1), ("x", -1))))
    # special points
    for g, lab, dx, dy, anc in ((-1, "short: z = 0, Γ = −1", -6, -10, "start"), (1, "open: z = ∞, Γ = +1", 6, -10, "end"), (0, "match: z = 1, Γ = 0", 6, -8, "start")):
        o.append(ch.dot(g, color=CH))
    X, Y = ch.pt(0)
    o.append(text(X + 6, Y - 7, "z = 1", size=11, anchor="start", weight=600))
    # rotation arrows outside the rim
    o.append(_rot_arrow(ch, 1.2, np.radians(150), np.radians(112), CH))
    o.append(_rot_arrow(ch, 1.2, np.radians(-150), np.radians(-112), CA))
    Xg, Yg = ch.pt(1.2 * np.exp(1j * np.radians(131)))
    o.append(text(Xg - 6, Yg - 6, "toward generator", size=10.5, anchor="middle", fill=CH))
    Xl, Yl = ch.pt(1.2 * np.exp(1j * np.radians(-131)))
    o.append(text(Xl - 14, Yl + 22, "toward load", size=10.5, anchor="middle", fill=CA))
    # legend on the right
    x0 = 408
    rows = [("The chart is the Γ plane, |Γ| ≤ 1", None, 600),
            ("left end of the axis: short, z = 0, Γ = −1", None, None),
            ("centre: match, z = 1, Γ = 0", None, None),
            ("right end: open, z = ∞, Γ = +1", None, None),
            ("rim: r = 0, pure reactance, |Γ| = 1", None, None),
            ("upper half: x &gt; 0 (inductive)", None, None),
            ("lower half: x &lt; 0 (capacitive)", None, None)]
    y = 40
    for s, _, wt in rows:
        o.append(text(x0, y, s, size=11.5, anchor="start", weight=wt)); y += 19
    y += 6
    o.append(line(x0, y - 4, x0 + 28, y - 4, stroke=CA, w=1.9)); o.append(text(x0 + 34, y, "circle r = 1  (z = 1 + jx)", size=11.5, anchor="start")); y += 19
    o.append(line(x0, y - 4, x0 + 28, y - 4, stroke=C2, w=1.9)); o.append(text(x0 + 34, y, "arcs x = ±1  (z = r ± j1)", size=11.5, anchor="start")); y += 25
    for s in ("numbers on the axis: r of each circle",
              "numbers on the rim: jx of each arc",
              "clockwise = toward the generator",
              "a full turn is λ/2; half a turn is λ/4"):
        o.append(text(x0, y, s, size=11.5, anchor="start", fill=MU if s.startswith("numbers") else "currentColor")); y += 19
    o.append(svg_close())
    figure("smith-grid", "".join(o),
           "The Smith chart is the unit disk of the complex Γ plane, ruled with the curves of constant r (circles through the right-hand end) and constant x (arcs ending there), "
           "where z = r + jx = (1 + Γ)/(1 − Γ). The circles and arcs drawn are r = 0.2, 0.5, 1, 2, 5 and x = ±0.2, ±0.5, ±1, ±2, ±5. "
           "Moving along the line toward the generator turns Γ clockwise at fixed |Γ|; half a wavelength is one full turn.")


def fig_reading():
    W, H = 660, 420
    o = [svg_open(W, H)]
    ch = Chart(196, 190, 158)
    o.append(ch.grid(strong=(("r", 0.5), ("r", 1), ("x", 1), ("x", -1))))
    pts = [(0.5 + 0.5j, -8, -8, "end"), (1 + 0.5j, -7, 16, "end"), (1 + 1j, 4, -10, "start"), (0.5 - 1j, -8, 14, "end")]
    for z, dx, dy, anc in pts:
        g = gam(z); X, Y = ch.pt(g)
        o.append(ch.dot(g, color=CH, r=3.8))
        o.append(text(X + dx, Y + dy, _zstr(z, 1), size=11, anchor=anc, weight=600))
    # the Gamma reading: z = 1.6 + j1.2
    z = 1.6 + 1.2j; g = gam(z); rho, th = abs(g), np.angle(g)
    X, Y = ch.pt(g); Xr, Yr = ch.pt(1.0 * np.exp(1j * th)); X0, Y0 = ch.pt(0)
    o.append(line(X0, Y0, Xr, Yr, stroke=CH, w=1.3, dash="5 3"))
    o.append(line(X0, Y0, X, Y, stroke=CH, w=2.4))
    o.append(ch.dot(g, color=CH, r=4.4))
    o.append(text(X + 8, Y + 15, "1.6 + j1.2", size=11, anchor="start", weight=600, fill=CH))
    o.append(ch.arc(0.33, 0, th, stroke=CH, w=1.2))
    Xa, Ya = ch.pt(0.42 * np.exp(1j * th / 2))
    o.append(text(Xa + 2, Ya + 4, "θ", size=12, anchor="start", fill=CH, math=True))
    Xt, Yt = ch.pt(1.13 * np.exp(1j * th))
    o.append(text(Xt + 2, Yt, f"{np.degrees(th):.1f}°", size=11, anchor="start", fill=CH))
    # |Gamma| ruler under the chart, same scale as the chart radius
    yr = 384
    o.append(line(X0, yr, X0 + ch.R, yr, w=1.3))
    for k in range(11):
        xx = X0 + ch.R * k / 10
        o.append(line(xx, yr - (5 if k % 5 == 0 else 3), xx, yr + (5 if k % 5 == 0 else 3), w=1.0))
    for k, lab in ((0, "0"), (5, "0.5"), (10, "1")):
        o.append(text(X0 + ch.R * k / 10, yr + 17, lab, size=10.5, fill=MU))
    o.append(line(X0, yr - 9, X0 + ch.R * rho, yr - 9, stroke=CH, w=2.4))
    o.append(text(X0 - 8, yr + 4, "|Γ|", size=11.5, anchor="end"))
    o.append(text(X0 + ch.R * rho + 6, yr - 6, f"{rho:.2f}", size=11, anchor="start", fill=CH))
    # right-hand notes
    x0 = 408; y = 40
    rows = [("Reading z = r + jx", 600, None),
            ("r: which circle the point is on; its", None, None),
            ("value is printed where the circle", None, None),
            ("crosses the horizontal axis", None, None),
            ("x: which arc; its value is printed", None, None),
            ("where the arc meets the rim", None, None),
            ("", None, None),
            ("Reading Γ = |Γ| ∠ θ", 600, None),
            ("|Γ|: distance from the centre, as a", None, None),
            ("fraction of the chart's radius", None, None),
            ("θ: angle of the radius, read on the", None, None),
            ("rim scale (0° at the open end)", None, None),
            ("", None, None),
            (f"1.6 + j1.2:  Γ = {rho:.3f} ∠ {np.degrees(th):.1f}°", None, CH)]
    for s, wt, col in rows:
        if s:
            o.append(text(x0, y, s, size=11.5, anchor="start", weight=wt, fill=col or "currentColor"))
        y += 18 if s else 8
    y += 8
    o.append(line(x0, y - 4, x0 + 28, y - 4, stroke=CA, w=1.9)); o.append(text(x0 + 34, y, "circles r = 0.5 and r = 1", size=11.5, anchor="start")); y += 19
    o.append(line(x0, y - 4, x0 + 28, y - 4, stroke=C2, w=1.9)); o.append(text(x0 + 34, y, "arcs x = +1 and x = −1", size=11.5, anchor="start"))
    o.append(svg_close())
    figure("smith-reading", "".join(o),
           "The points marked in ink on slide 6 of the Lecture 32 deck, computed: 0.5 + j0.5, 1 + j0.5 and 1 + j1 in the upper (inductive) half, 0.5 − j1 in the lower half, "
           "each at the crossing of its r circle and its x arc. For 1.6 + j1.2 the distance from the centre gives |Γ| = 0.469 and the radius points at 38.7° on the rim scale; "
           "the ink reads 0.46 and 40° off the printed chart.")


def _mid_arrow(ch, rho, a0, a1, color, w=2.4):
    """clockwise arc from a0 to a1 with two small arrow heads along it"""
    out = ch.arc(rho, a0, a1, stroke=color, w=w)
    for f in (0.27, 0.77):
        am = a0 + f * (a1 - a0)
        out += _rot_arrow(ch, rho, am + np.radians(6), am, color, w=1.3)
    return out


def _walk_panel(o, cx, cy, R, start, title, labels):
    ch = Chart(cx, cy, R)
    o.append(ch.grid(rs=(0.5, 1, 2), xs=(0.5, 1, 2), labels=False))
    o.append(text(cx, cy - R - 34, title, size=12.5, weight=600))
    a0 = np.angle(start)
    o.append(_mid_arrow(ch, 1.0, a0, a0 - PI, CH))            # first quarter wave: half a turn clockwise
    o.append(_mid_arrow(ch, 1.0, a0 - PI, a0 - 2 * PI, CA))   # second quarter wave
    for frac, l1, l2 in labels:
        g = start * np.exp(-1j * 4 * PI * frac)
        X, Y = ch.pt(g)
        o.append(circle(X, Y, 4.4, fill="currentColor", stroke="none"))
        if abs(np.imag(g)) < 1e-9:                             # on the axis: two lines beside the point
            anc, dx = ("end", -9) if np.real(g) < 0 else ("start", 9)
            o.append(text(X + dx, Y - 3, l1, size=11, anchor=anc)); o.append(text(X + dx, Y + 12, l2, size=11, anchor=anc))
        else:                                                  # top or bottom: one line
            dy = -10 if np.imag(g) > 0 else 19
            o.append(text(X, Y + dy, l1 + ":  " + l2, size=11))
    o.append(text(cx - 0.33 * R, cy - 0.42 * R, "x &gt; 0", size=10.5, fill=MU))
    o.append(text(cx - 0.33 * R, cy + 0.50 * R, "x &lt; 0", size=10.5, fill=MU))
    return ch


def fig_stub():
    W, H = 712, 300
    o = [svg_open(W, H)]
    R = 88
    _walk_panel(o, 180, 156, R, -1 + 0j, "shorted load",
                [(0, "ℓ = 0, λ/2", "z = 0 (short)"), (0.125, "ℓ = λ/8", "z = +j1"),
                 (0.25, "ℓ = λ/4", "z = ∞ (open)"), (0.375, "ℓ = 3λ/8", "z = −j1")])
    _walk_panel(o, 532, 156, R, 1 + 0j, "open load",
                [(0, "ℓ = 0, λ/2", "z = ∞ (open)"), (0.125, "ℓ = λ/8", "z = −j1"),
                 (0.25, "ℓ = λ/4", "z = 0 (short)"), (0.375, "ℓ = 3λ/8", "z = +j1")])
    o.append(line(214, 286, 244, 286, stroke=CH, w=2.4)); o.append(text(250, 290, "first quarter wave", size=11.5, anchor="start"))
    o.append(line(398, 286, 428, 286, stroke=CA, w=2.4)); o.append(text(434, 290, "second quarter wave", size=11.5, anchor="start"))
    o.append(svg_close())
    figure("smith-stub", "".join(o),
           "A shorted or open line on the Smith chart. Its load point is on the rim (|Γ| = 1), so the input point stays on the rim: the input impedance is a pure reactance. "
           "Going from the load toward the input the point moves clockwise, half a turn per quarter wavelength. A shorted line reaches the open-circuit point at ℓ = λ/4 (parallel resonance) "
           "and is back at the short at λ/2 (series resonance); an open line does the same half a turn ahead.")


def fig_example():
    W, H = 660, 400
    o = [svg_open(W, H)]
    ch = Chart(196, 198, 158)
    o.append(ch.grid())
    Z0 = 60.0
    za = (30 + 1j * (1e8 * 1e-6 - 1 / (1e8 * 100e-12))) / Z0
    zb = (30 + 1j * (2e8 * 1e-6 - 1 / (2e8 * 100e-12))) / Z0
    ga, gb = gam(za), gam(zb)
    X0, Y0 = ch.pt(0)
    # (a)
    o.append(ch.gamma_circle(abs(ga), stroke=CA, w=1.3, dash="4 3"))
    Xa, Ya = ch.pt(ga)
    o.append(line(X0, Y0, Xa, Ya, stroke=CA, w=2.2))
    o.append(ch.dot(ga, color=CA, r=4.6))
    o.append(text(Xa - 4, Ya - 9, "(a)", size=12, anchor="middle", weight=600, fill=CA))
    # (b)
    rho, th = abs(gb), np.angle(gb)
    o.append(ch.gamma_circle(rho, stroke=CH, w=1.3, dash="4 3"))
    Xb, Yb = ch.pt(gb)
    o.append(line(X0, Y0, Xb, Yb, stroke=CH, w=2.2))
    o.append(ch.dot(gb, color=CH, r=4.6))
    o.append(text(Xb + 13, Yb - 12, "(b)", size=12, anchor="start", weight=600, fill=CH))
    o.append(ch.arc(0.3, 0, th, stroke=CH, w=1.2))
    Xt, Yt = ch.pt(0.4 * np.exp(1j * th / 2)); o.append(text(Xt + 1, Yt + 4, f"{np.degrees(th):.1f}°", size=10.5, anchor="start", fill=CH))
    # rotate (b) toward the generator by lambda/8 (a quarter turn clockwise)
    gd = gb * np.exp(-1j * PI / 2)
    o.append(ch.arc(rho, th, th - PI / 2, stroke=CH, w=2.4))
    o.append(_rot_arrow(ch, rho, th - np.radians(40), th - np.radians(47), CH, w=1.3))
    Xd, Yd = ch.pt(gd)
    o.append(circle(Xd, Yd, 4.6, fill="none", stroke=CH, w=2.0))
    o.append(text(Xd + 9, Yd + 13, "z(λ/8)", size=11.5, anchor="start", fill=CH))
    # admittance point of (b): opposite
    gy = -gb; Xy, Yy = ch.pt(gy)
    o.append(line(X0, Y0, Xy, Yy, stroke=CH, w=1.0, dash="2 3"))
    o.append(rect(Xy - 4, Yy - 4, 8, 8, fill=CH, stroke="none"))
    o.append(text(Xy - 8, Yy + 15, "y(0)", size=11.5, anchor="end", fill=CH))
    x0 = 408; y = 38
    zd = zof(gd); yb = 1 / zb
    rows = [("Z₀ = 60 Ω; series load R = 30 Ω,", 600, None),
            ("L = 1 μH, C = 100 pF", 600, None),
            ("", None, None),
            ("(a)  ω = 10⁸ rad/s", 600, CA),
            (f"z(0) = {_zstr(za)}", None, None),
            (f"Γ(0) = {_fmt(round(float(np.real(ga)), 3))}   (|Γ| = {abs(ga):.3f}, angle 180°)", None, None),
            ("", None, None),
            ("(b)  ω = 2 × 10⁸ rad/s", 600, CH),
            (f"z(0) = {_zstr(zb)}", None, None),
            (f"Γ(0) = {np.real(gb):.3f} + j{np.imag(gb):.3f}", None, None),
            (f"       = {rho:.3f} ∠ {np.degrees(th):.1f}°", None, None),
            (f"y(0) = {_zstr(yb, 3)}   (opposite point)", None, None),
            ("", None, None),
            ("a quarter turn clockwise, d = λ/8:", None, None),
            (f"Γ(λ/8) = {rho:.3f} ∠ {_fmt(round(float(np.degrees(np.angle(gd))), 1))}°", None, None),
            (f"z(λ/8) = {_zstr(zd, 3)}", None, None)]
    for s, wt, col in rows:
        if s:
            o.append(text(x0, y, s, size=11.2, anchor="start", weight=wt, fill=col or "currentColor"))
        y += 18 if s else 9
    y += 10
    o.append(line(x0, y - 4, x0 + 28, y - 4, stroke=CH, w=1.3, dash="4 3")); o.append(text(x0 + 34, y, "circles of constant |Γ|", size=11.2, anchor="start"))
    o.append(svg_close())
    figure("smith-example", "".join(o),
           "The Lecture 34 slide example on the Smith chart (slide 8 of the deck is a blank chart for it). At ω = 10⁸ rad/s the series RLC load is at resonance, purely resistive, "
           "and sits on the horizontal axis at z = 0.5, Γ = −1/3. At 2 × 10⁸ rad/s it is strongly inductive, z = 0.5 + j2.5, near the rim in the upper half. "
           "The rest follows the deck's five steps for case (b): the |Γ| circle, a clockwise quarter turn for d = λ/8, and the admittance at the diametrically opposite point.")


def fig_zd():
    W, H = 650, 300
    o = [svg_open(W, H)]
    X0, X1, Yt, Yb = 58, 556, 34, 232
    zL = 1 + 2j; gL = gam(zL)
    dmax = 0.75
    MX = lin(0, dmax, X1, X0)                     # d = 0 (the load) on the right, as on the slides
    MY = lin(-3.5, 6.5, Yb, Yt)
    y0 = MY(0)
    o.append(line(X1, y0, X0 - 16, y0, w=1.3, arrow=True)); o.append(text(X0 - 22, y0 + 4, "d", size=13, anchor="end", math=True))
    o.append(line(X1, Yb, X1, Yt - 12, w=1.3, arrow=True))
    o.append(text(X1 + 6, Yt - 10, "r, x", size=12, anchor="start"))
    for tv, tl in ((0, "0 (load)"), (0.125, "λ/8"), (0.25, "λ/4"), (0.375, "3λ/8"), (0.5, "λ/2"), (0.625, "5λ/8"), (0.75, "3λ/4")):
        o.append(line(MX(tv), y0 - 3, MX(tv), y0 + 3, w=1.1))
        o.append(text(MX(tv), Yb + 16, tl, size=10.5, fill=MU))
    for yv in (-2, 2, 4, 6):
        o.append(line(X1 - 3, MY(yv), X1 + 3, MY(yv), w=1.0)); o.append(text(X1 + 8, MY(yv) + 4, _fmt(yv), size=10, anchor="start", fill=MU))
    o.append(line(X0, MY(1), X1, MY(1), stroke=MU, w=0.7, dash="2 4"))
    o.append(text(X0 - 4, MY(1) + 4, "1", size=10, anchor="end", fill=MU))
    d = np.linspace(0, dmax, 1501)
    z = zof(gL * np.exp(-1j * 4 * PI * d))
    o.append(poly(d, np.real(z), MX, MY, stroke=CA, w=2.2))
    o.append(poly(d, np.imag(z), MX, MY, stroke=CH, w=2.0, dash="6 4"))
    # marked points
    rho, th = abs(gL), np.angle(gL)
    dM = th / (4 * PI)                             # Gamma(d) real and positive: r is largest
    dm = dM + 0.25
    for dv, lab, dy in ((dM, f"r max = {(1 + rho) / (1 - rho):.2f}", -8), (dm, f"r min = {(1 - rho) / (1 + rho):.2f}", 16)):
        zz = zof(gL * np.exp(-1j * 4 * PI * dv))
        o.append(circle(MX(dv), MY(np.real(zz)), 3.6, fill=CA, stroke="none"))
        o.append(text(MX(dv) - 7, MY(np.real(zz)) + dy, lab, size=10.5, anchor="end", fill=CA))
    for dv, lab in ((0.0, "z(0) = 1 + j2"), (0.125, "z(λ/8) = 1 − j2")):
        zz = zof(gL * np.exp(-1j * 4 * PI * dv))
        o.append(circle(MX(dv), MY(np.imag(zz)), 3.6, fill=CH, stroke="none"))
        o.append(circle(MX(dv), MY(np.real(zz)), 3.6, fill=CA, stroke="none"))
    o.append(text(X1 + 24, MY(2) + 4, "x(0) = 2", size=10.5, anchor="start", fill=CH))
    o.append(text(X1 + 24, MY(1) + 4, "r(0) = 1", size=10.5, anchor="start", fill=CA))
    o.append(text(MX(0.125) - 6, MY(1) - 8, "r(λ/8) = 1", size=10.5, anchor="end", fill=CA))
    o.append(text(MX(0.125) - 8, MY(-2) + 15, "x(λ/8) = −2", size=10.5, anchor="end", fill=CH))
    o.append(line(120, 284, 150, 284, stroke=CA, w=2.2)); o.append(text(156, 288, "r(d) = Re z(d)", size=11.5, anchor="start"))
    o.append(line(330, 284, 360, 284, stroke=CH, w=2.0, dash="6 4")); o.append(text(366, 288, "x(d) = Im z(d)", size=11.5, anchor="start"))
    o.append(svg_close())
    figure("line-zd", "".join(o),
           "Normalized line impedance z(d) = r + jx along a line whose load is z(0) = 1 + j2 (the course notes' Lecture 34 example, |Γ| = 0.707), from z(d) = (1 + Γ(d))/(1 − Γ(d)) with Γ(d) = Γ(0)e<sup>−j2βd</sup>. "
           "The load is on the right and d grows to the left, as on the slides. The pattern repeats every λ/2. Where Γ(d) is real the line impedance is purely resistive: "
           "largest, (1 + |Γ|)/(1 − |Γ|) = 5.83, at d = λ/16, and smallest, 0.17, a quarter wavelength further.")


if __name__ == "__main__":
    fig_grid(); fig_reading(); fig_stub(); fig_example(); fig_zd()
