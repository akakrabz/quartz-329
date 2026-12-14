#!/usr/bin/env python3
"""Figures for five worked-variant pages (build 20, Midterm 3 line questions).

    python3 tools/build20/mt3_lines_figs.py [outdir]

Writes one <figure class="ece-fig"> block per figure into outdir (default $TMPDIR/mt3figs) as <name>.html, with no
blank lines, strokes and text in currentColor or the site's CSS variables, and a PNG preview of each (CSS variables
replaced by real colours in a temporary copy) for checking by eye.

Every number drawn here is recomputed from the circuit values of the variant (generate() of the question's server.py
run with the page's seed, as tools/render_question.py does); nothing is copied from the server's solving code.
"""
import importlib.util
import math
import os
import random
import re
import subprocess
import sys
from fractions import Fraction as Fr

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
PL = "/home/claude/akakrabz/pl-ece329"
sys.path.insert(0, TOOLS)
_argv, sys.argv = sys.argv, sys.argv[:1]          # figs.py reads sys.argv[1] as its own output folder
from figs import svg_open, svg_close, line, arrow, text, circle, path, rect, _sub  # noqa: E402
sys.argv = _argv

FONT = "font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif"


def load(name, seed):
    """generate() of questions/midterm3/<name>/server.py, seeded exactly as tools/render_question.py does."""
    spec = importlib.util.spec_from_file_location("server_" + name.replace("-", "_"),
                                                  os.path.join(PL, "questions", "midterm3", name, "server.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(seed)
    np.random.seed(seed % (2**32 - 1))
    d = {"params": {}, "correct_answers": {}, "variant_seed": seed, "options": {}}
    mod.generate(d)
    return d


def g4(x):
    """4 significant figures, trailing zeros dropped, real minus sign."""
    x = float(x)
    if abs(x) < 1e-12:
        return "0"
    s = f"{x:.4g}"
    if "e" in s:
        s = f"{x:.6f}".rstrip("0").rstrip(".")
    return s.replace("-", "&#8722;")


def lab(x, y, s, fill="currentColor", size=12, anchor="middle", weight=None):
    """text with a soft halo in the page background colour so labels stay readable over lines"""
    st = f"font-size:{size}px;" + (f"font-weight:{weight};" if weight else "")
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{fill}" style="{st}paint-order:stroke;'
            f'stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">{s}</text>')


def seg_label(x1, y1, x2, y2, s, fill, frac=0.5, off=12, size=12):
    """label beside the middle of a slanted segment, on its upper side"""
    xm, ym = x1 + frac * (x2 - x1), y1 + frac * (y2 - y1)
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    if ny > 0:
        nx, ny = -nx, -ny
    if off < 0:
        nx, ny, off = -nx, -ny, -off
    anchor = "start" if nx > 0.15 else ("end" if nx < -0.15 else "middle")
    return lab(xm + nx * off, ym + ny * off + 2, s, fill=fill, size=size, anchor=anchor)


def axes_zt(o, X0, X1, Y0, Y1, zlabels, tticks, Yt, tunit, ends=None):
    """z across (generator left), t downward; vertical dashed lines at every boundary in zlabels."""
    o.append(arrow(X0, Y0, X1 + 26, Y0, stroke="currentColor", w=1.2))
    o.append(text(X1 + 32, Y0 + 4, "z", 13, anchor="start", math=True))
    o.append(arrow(X0, Y0, X0, Y1 + 18, stroke="currentColor", w=1.2))
    o.append(text(X0, Y1 + 32, f"t ({tunit})", 12))
    for x, s in zlabels:
        if x != X0:
            o.append(line(x, Y0, x, Y1, w=1.0, dash="3 3", opacity=0.6))
        o.append(text(x, Y0 - 8, s, 12))
    for t, s in tticks:
        y = Yt(t)
        o.append(line(X0 - 4, y, X0 + 4, y, w=1.1))
        o.append(text(X0 - 8, y + 4, s, 11.5, anchor="end", fill="var(--muted)"))


def sb(base, n):
    return f'{base}<tspan baseline-shift="sub" style="font-size:9px">{n}</tspan>'


def fr_s(q):
    """a Fraction as 1/3, -2/3 (real minus sign)"""
    q = Fr(q)
    s = str(q.numerator) if q.denominator == 1 else f"{abs(q.numerator)}/{q.denominator}"
    return ("&#8722;" if q < 0 and q.denominator != 1 else "") + s.replace("-", "&#8722;")


def wn(base, n, sg):
    """wave name like V_1^+ as SVG tspans"""
    return (f'{base}<tspan baseline-shift="sub" style="font-size:9px">{n}</tspan>'
            f'<tspan baseline-shift="super" style="font-size:9px">{sg}</tspan>')


def fig_html(svg, caption):
    html = f'<figure class="ece-fig">\n{svg}\n<figcaption>{caption}</figcaption>\n</figure>'
    return "\n".join(l for l in html.splitlines() if l.strip())


# ------------------------------------------------------------------ bounce-diagram-both-ends
def fig_bounce_both_ends(seed=6616):
    d = load("bounce-diagram-both-ends", seed)
    p = d["params"]
    Z0, Rg, RL, V0, T = p["Z0"], p["Rg"], p["RL"], p["V0"], p["T"]
    tg, GL, Gg = Fr(Z0, Rg + Z0), Fr(RL - Z0, RL + Z0), Fr(Rg - Z0, Rg + Z0)
    w = [tg * V0]
    for k in range(1, 5):
        w.append(w[-1] * (GL if k % 2 == 1 else Gg))          # V1+, V1-, V2+, V2-, V3+
    names = [wn("V", n, sg) for n, sg in ((1, "+"), (1, "−"), (2, "+"), (2, "−"), (3, "+"))]
    inames = [wn("I", n, sg) for n, sg in ((1, "+"), (1, "−"), (2, "+"), (2, "−"), (3, "+"))]
    Wd, Ht = 700, 400
    o = [svg_open(Wd, Ht)]
    Y0, MY = 64, 58                                           # MY px per T
    Yt = lambda t: Y0 + MY * t / T
    tt = [(k * T, g4(k * T)) for k in range(6)]
    panels = [(78, 288, "voltage (V)", lambda v: g4(v), 1), (430, 640, "current (mA)", lambda v: g4(v), 0)]
    for pi_, (X0, X1, title, fmt, isV) in enumerate(panels):
        o.append(text((X0 + X1) / 2, 18, ("Voltage diagram (V)" if isV else "Current diagram (mA)"), 13, weight=600))
        axes_zt(o, X0, X1, Y0, Yt(5 * T), [(X0, "0"), (X1, "ℓ")], tt, Yt, "μs")
        o.append(text(X0 + 2, 38, "Γ<tspan baseline-shift=\"sub\" style=\"font-size:9px\">g</tspan> = " + fr_s(Gg) if isV else
                      "×(−Γ<tspan baseline-shift=\"sub\" style=\"font-size:9px\">g</tspan>)", 11, anchor="start", fill="var(--muted)"))
        o.append(text(X1 - 2, 38, "Γ<tspan baseline-shift=\"sub\" style=\"font-size:9px\">L</tspan> = " + fr_s(GL) if isV else
                      "×(−Γ<tspan baseline-shift=\"sub\" style=\"font-size:9px\">L</tspan>)", 11, anchor="end", fill="var(--muted)"))
        for k in range(5):
            fwd = k % 2 == 0
            xa, xb = (X0, X1) if fwd else (X1, X0)
            ya, yb = Yt(k * T), Yt((k + 1) * T)
            col = "var(--accent)" if fwd else "var(--accent2)"
            o.append(line(xa, ya, xb, yb, stroke=col, w=2.3, arrow=True, small=True))
            val = w[k] if isV else (w[k] if fwd else -w[k]) * 1000 / Z0
            o.append(seg_label(xa, ya, xb, yb, f"{names[k] if isV else inames[k]} = {fmt(val)}", col, size=11.5))
    # end levels on the voltage panel
    X0, X1 = 78, 288
    src = [(0, 2, w[0]), (2, 4, w[0] + w[1] + w[2]), (4, 5, w[0] + w[1] + w[2] + w[3] + w[4])]
    lod = [(1, 3, w[0] + w[1]), (3, 5, w[0] + w[1] + w[2] + w[3])]
    for a, b, v in src:
        o.append(line(X0 - 46, Yt(a * T) + 3, X0 - 46, Yt(b * T) - 3, stroke="var(--hi)", w=2.4))
        o.append(text(X0 - 50, (Yt(a * T) + Yt(b * T)) / 2 + 4, g4(v), 11.5, anchor="end", fill="var(--hi)"))
    for a, b, v in lod:
        o.append(line(X1 + 14, Yt(a * T) + 3, X1 + 14, Yt(b * T) - 3, stroke="var(--hi)", w=2.4))
        o.append(text(X1 + 19, (Yt(a * T) + Yt(b * T)) / 2 + 4, g4(v), 11.5, anchor="start", fill="var(--hi)"))
    o.append(text(X0 - 50, Yt(5 * T) + 30, "V(0, t)", 11.5, anchor="middle", fill="var(--hi)"))
    o.append(text(X1 + 30, Yt(5 * T) + 30, "V(ℓ, t)", 11.5, anchor="middle", fill="var(--hi)"))
    o.append(svg_close())
    cap = (f"<strong>Bounce diagrams for seed {seed}.</strong> Left, voltage weights: ×Γ<sub>L</sub> = {fr_s(GL)} at the load, "
           f"×Γ<sub>g</sub> = {fr_s(Gg)} at the generator. Right, the same waves as currents: forward waves carry V/Z<sub>0</sub>, "
           f"backward waves −V/Z<sub>0</sub>. The red bars are the end voltages: at each end the arriving wave and its "
           f"reflection appear together, so the level changes only at 0, 2T, 4T (source) and T, 3T (load). T = {g4(T)} μs.")
    return "bounce-both-ends", fig_html("".join(o), cap)


# ------------------------------------------------------------------ matched-source-pulse-echo
def fig_matched_pulse(seed=8880):
    d = load("matched-source-pulse-echo", seed)
    p = d["params"]
    Z0, V0, T, m, short = p["Z0"], p["V0"], p["T"], p["m"], p["short"]
    tp = m * T
    G = -1 if short else 1
    h = V0 / 2
    tmax = tp + 2 * T + 2
    Wd, Ht = 640, 380
    X0, X1, Y0 = 70, 300, 50
    MY = (Ht - 90) / tmax
    Yt = lambda t: Y0 + MY * t
    o = [svg_open(Wd, Ht)]
    ticks = [(t, g4(t)) for t in np.arange(0, tmax + 1e-9, 2)]
    axes_zt(o, X0, X1, Y0, Yt(tmax), [(X0, "0"), (X1, "ℓ")], ticks, Yt, "μs")
    # incident band and echo band
    inc = f"M{X0},{Yt(0):.1f} L{X1},{Yt(T):.1f} L{X1},{Yt(T + tp):.1f} L{X0},{Yt(tp):.1f} Z"
    ech = f"M{X1},{Yt(T):.1f} L{X0},{Yt(2 * T):.1f} L{X0},{Yt(2 * T + tp):.1f} L{X1},{Yt(T + tp):.1f} Z"
    o.append(path(inc, fill="var(--accent)", stroke="var(--accent)", w=1.4, opacity=0.35))
    o.append(path(ech, fill="var(--accent2)", stroke="var(--accent2)", w=1.4, opacity=0.35))
    o.append(lab(X1 + 8, Yt(0.45 * T) + 4, f"&#8592; incident: {g4(h)} V, {g4(h / Z0)} A", "var(--accent)", 11.5, anchor="start"))
    o.append(lab((X0 + X1) / 2, (Yt(T + tp) + Yt(2 * T + tp)) / 2 + 22, f"echo: {g4(G * h)} V, {g4(-G * h / Z0)} A", "var(--accent2)", 11.5))
    if tp > 2 * T:
        o.append(lab((X0 + X1) / 2, Yt((2 * T + tp) / 2 + T / 2), f"overlap: {g4(h * (1 + G))} V, {g4(h * (1 - G) / Z0)} A", "currentColor", 11.5))
    # probe times at z = 0
    for nm, t in zip("abc", p["times"]):
        y = Yt(t)
        o.append(line(X0 - 8, y, X1 + 160, y, stroke="var(--hi)", w=1.0, dash="2 3"))
        o.append(circle(X0, y, 4, fill="var(--hi)", stroke="none"))
    rows = []
    for nm, t in zip("abc", p["times"]):
        on_i = 0 <= t < tp
        on_e = 2 * T <= t < 2 * T + tp
        Vv = (h if on_i else 0) + (G * h if on_e else 0)
        Ii = (h / Z0 if on_i else 0) - (G * h / Z0 if on_e else 0)
        who = "incident + echo" if on_i and on_e else ("incident only" if on_i else ("echo only" if on_e else "nothing"))
        rows.append((t, nm, who, Vv, Ii))
    for t, nm, who, Vv, Ii in rows:
        y = Yt(t)
        o.append(lab(X1 + 168, y - 3, f"t<tspan baseline-shift=\"sub\" style=\"font-size:9px\">{nm}</tspan> = {g4(t)} μs: {who}", "var(--hi)", 11.5, anchor="start"))
        o.append(lab(X1 + 168, y + 13, f"V = {g4(Vv)} V,  I = {g4(Ii)} A", "currentColor", 11.5, anchor="start"))
    o.append(text(X0 + 2, 30, "matched: Γ<tspan baseline-shift=\"sub\" style=\"font-size:9px\">g</tspan> = 0", 11, anchor="start", fill="var(--muted)"))
    o.append(text(X1 - 2, 30, ("short" if short else "open") + f": Γ<tspan baseline-shift=\"sub\" style=\"font-size:9px\">L</tspan> = {G:+d}", 11, anchor="end", fill="var(--muted)"))
    o.append(svg_close())
    cap = (f"<strong>The pulse and its echo in the z–t plane (seed {seed}).</strong> The incident pulse (first band) leaves z = 0 "
           f"during 0 &lt; t &lt; {g4(tp)} μs and reaches the far end T = {g4(T)} μs later. The echo (second band) is the same "
           f"pulse times Γ<sub>L</sub>, and is absorbed when it gets back to the matched generator, during "
           f"{g4(2 * T)} &lt; t &lt; {g4(2 * T + tp)} μs. Read z = 0 at the three times asked: where the bands overlap, add them.")
    return "matched-pulse-echo", fig_html("".join(o), cap)


# ------------------------------------------------------------------ three-line-sections
def fig_three_sections(seed=5734):
    d = load("three-line-sections", seed)
    p = d["params"]
    (Z1, Z2, Z3), (T1, T2, T3), Rg, RL, V0 = p["Z"], p["T"], p["Rg"], p["RL"], p["V0"]
    V1 = Fr(Z1, Rg + Z1) * V0
    G = lambda a, b: Fr(b - a, b + a)
    Gg, GL = G(Z1, Rg), G(Z3, RL)
    G12, G21, G23 = G(Z1, Z2), G(Z2, Z1), G(Z2, Z3)
    t12, t21, t23 = 1 + G12, 1 + G21, 1 + G23
    tmax = 8.0
    V1p = wn("V", 1, "+")
    Wd, Ht = 660, 420
    xs = [70, 230, 390, 550]
    Y0 = 60
    MY = (Ht - 100) / tmax
    Yt = lambda t: Y0 + MY * t
    o = [svg_open(Wd, Ht)]
    ticks = [(t, g4(t)) for t in np.arange(0, tmax + 1e-9, 1)]
    axes_zt(o, xs[0], xs[3], Y0, Yt(tmax), [(xs[0], "gen."), (xs[1], "junction 1"), (xs[2], "junction 2"), (xs[3], "load")],
            ticks, Yt, "μs")
    for i, (Zi, Ti) in enumerate(zip((Z1, Z2, Z3), (T1, T2, T3))):
        o.append(text((xs[i] + xs[i + 1]) / 2, Y0 - 26, f"{sb('Z', i + 1)} = {Zi} Ω, {sb('T', i + 1)} = {g4(Ti)} μs", 11, fill="var(--muted)"))
    A = "var(--accent)"
    B = "var(--accent2)"
    M = "var(--muted)"
    a, b, c, e = 0.0, T1, T1 + T2, T1 + T2 + T3
    segs = [  # (x_from, t_from, x_to, t_to, label, colour, dashed, frac)
        (0, 0, 1, b, f"{V1p} = {g4(V1)}", A, False, 0.5),
        (1, b, 0, 2 * b, f"{sb('Γ', '12')}{V1p} = {g4(G12 * V1)}", B, False, 0.5),
        (0, 2 * b, 1, 3 * b, f"{g4(Gg * G12 * V1)}", M, True, 0.75),
        (1, b, 2, c, f"{sb('τ', '12')}{V1p} = {g4(t12 * V1)}", A, False, 0.45),
        (2, c, 1, c + T2, f"{sb('Γ', '23')}{sb('τ', '12')}{V1p} = {g4(G23 * t12 * V1)}", B, False, 0.5),
        (1, c + T2, 0, c + T2 + T1, f"echo = {g4(t21 * G23 * t12 * V1)}", "var(--hi)", False, 0.5),
        (1, c + T2, 2, min(tmax, c + 2 * T2), f"{g4(G21 * G23 * t12 * V1)}", M, True, 0.6),
        (2, c, 3, e, f"{sb('τ', '23')}{sb('τ', '12')}{V1p} = {g4(t23 * t12 * V1)}", A, False, 0.5),
        (3, e, 2, min(tmax, e + T3), f"{g4(GL * t23 * t12 * V1)}", M, True, 0.55),
    ]
    for (i0, ta, i1, tb, s, col, dsh, fr) in segs:
        xa, xb = xs[i0], xs[i1]
        if tb > tmax + 1e-9:
            continue
        o.append(line(xa, Yt(ta), xb, Yt(tb), stroke=col, w=2.2 if not dsh else 1.5, dash="5 4" if dsh else None, arrow=True, small=True))
        o.append(seg_label(xa, Yt(ta), xb, Yt(tb), s, col if col != M else M, frac=fr, size=11))
    # end readings
    o.append(circle(xs[0], Yt(2 * b), 4.5, fill="var(--hi)", stroke="none"))
    o.append(lab(xs[0] - 8, Yt(2 * b) + 4, f"V(0) = {g4(G12 * V1 * (1 + Gg))}", "var(--hi)", 11, anchor="end"))
    o.append(circle(xs[0], Yt(c + T2 + T1), 4.5, fill="var(--hi)", stroke="none"))
    o.append(lab(xs[0] - 8, Yt(c + T2 + T1) + 4, f"t = {g4(2 * (T1 + T2))}", "var(--hi)", 11, anchor="end"))
    o.append(circle(xs[3], Yt(e), 4.5, fill="var(--hi)", stroke="none"))
    o.append(lab(xs[3] + 8, Yt(e) - 6, f"V(load) = {g4(t23 * t12 * V1 * (1 + GL))}", "var(--hi)", 11, anchor="start"))
    o.append(lab(xs[3] + 8, Yt(e) + 10, f"at t = {g4(e)}", "var(--hi)", 11, anchor="start"))
    o.append(svg_close())
    cap = (f"<strong>The paths the question asks about (seed {seed}), voltages in V.</strong> Every section is drawn the same width, "
           f"so its segments slope according to its own delay. A wave reaching a junction splits: ×Γ back, ×τ on. The red segment is "
           f"the echo of junction 2 in part (c); the red dots are the readings of parts (c)–(e). Dashed grey segments are the next "
           f"offspring (re-reflections), which none of the parts needs; the rest of the lattice is left out.")
    return "three-sections", fig_html("".join(o), cap)


# ------------------------------------------------------------------ two-pulses-at-a-probe
def fig_two_pulses(seed=8800):
    d = load("two-pulses-at-a-probe", seed)
    p = d["params"]
    Z0, ell, V0, Rg2 = p["Z0"], p["ell"], p["V0"], p["Rg2"]
    fr = Fr(*p["frac"])
    zp = fr * ell
    t1 = p["t1v"]
    v = float(zp) / t1
    T = ell / v
    GL = Fr(p["rho"]).limit_denominator(100)
    Wd, Ht = 660, 360
    Y0 = 56
    tmax = 3.2 * T
    MY = (Ht - 100) / tmax
    Yt = lambda t: Y0 + MY * t
    o = [svg_open(Wd, Ht)]
    cases = [(80, 280, Z0, "R<tspan baseline-shift=\"sub\" style=\"font-size:9px\">g</tspan> = " + f"{Z0} Ω (matched)"),
             (410, 610, Rg2, "R<tspan baseline-shift=\"sub\" style=\"font-size:9px\">g</tspan>′ = " + f"{Rg2} Ω")]
    for X0, X1, Rg, title in cases:
        o.append(text((X0 + X1) / 2, 16, title, 12.5, weight=600))
        ticks = [(k * T, g4(k * T)) for k in range(4)]
        axes_zt(o, X0, X1, Y0, Yt(tmax), [(X0, "0"), (X1, "ℓ")], ticks, Yt, "μs")
        Gg = Fr(Rg - Z0, Rg + Z0)
        w = Fr(V0) * Fr(Z0, Rg + Z0)
        xp = X0 + (X1 - X0) * float(fr)
        o.append(line(xp, Y0, xp, Yt(tmax), stroke="var(--hi)", w=1.4, dash="5 4"))
        o.append(text(xp, Y0 - 24, f"probe, z = {g4(zp)} m", 11, fill="var(--hi)"))
        k = 0
        while True:
            fwd = k % 2 == 0
            ta, tb = k * T, (k + 1) * T
            if tb > tmax + 1e-9 or w == 0:
                break
            xa, xb = (X0, X1) if fwd else (X1, X0)
            col = "var(--accent)" if fwd else "var(--accent2)"
            o.append(line(xa, Yt(ta), xb, Yt(tb), stroke=col, w=2.2, arrow=True, small=True))
            o.append(seg_label(xa, Yt(ta), xb, Yt(tb), g4(w) + " V", col, frac=0.78 if fwd else 0.25, size=11.5))
            tc = ta + (float(fr) if fwd else 1 - float(fr)) * T
            o.append(circle(xp, Yt(tc), 4.2, fill="var(--hi)", stroke="none"))
            o.append(lab(xp - 8 if fwd else xp + 8, Yt(tc) + 15, f"{g4(tc)} μs", "var(--hi)", 10.5, anchor="end" if fwd else "start"))
            w = w * (GL if fwd else Gg)
            k += 1
        if Gg == 0:
            o.append(lab((X0 + X1) / 2, Yt(2 * T) + 26, "absorbed at z = 0: nothing more", "var(--muted)", 11))
    o.append(svg_close())
    cap = (f"<strong>Bounce diagrams for seed {seed}, with the probe line.</strong> Left: the generator of part (c), matched, so the "
           f"load's echo dies at z = 0 and the probe sees two pulses. Right: part (e), R<sub>g</sub>′ = {Rg2} Ω re-launches the echo "
           f"with Γ<sub>g</sub>′ = {fr_s(Fr(Rg2 - Z0, Rg2 + Z0))}, so a third pulse crosses the probe. Each red dot is one pulse in the "
           f"probe record; the paths are z<sub>p</sub>, 2ℓ − z<sub>p</sub> and 2ℓ + z<sub>p</sub>.")
    return "two-pulses", fig_html("".join(o), cap)


# ------------------------------------------------------------------ parallel-plate-line-fields
def odot(cx, cy, r, col):
    return circle(cx, cy, r, stroke=col, w=1.4) + circle(cx, cy, 1.8, fill=col, stroke="none")


def otimes(cx, cy, r, col):
    k = r * 0.7
    return (circle(cx, cy, r, stroke=col, w=1.4) + line(cx - k, cy - k, cx + k, cy + k, stroke=col, w=1.4)
            + line(cx - k, cy + k, cx + k, cy - k, stroke=col, w=1.4))


def fig_parallel_plate(seed=4295):
    d = load("parallel-plate-line-fields", seed)
    p, ca = d["params"], d["correct_answers"]
    W, dd, epsr, s, isg, I1 = p["W"], p["d"], p["epsr"], p["s"], p["isg"], p["I1"]
    eta = 120 * math.pi / math.sqrt(epsr)
    plate = p["plate"]
    Itop = isg * I1 if plate == "top" else -isg * I1
    Hy = -Itop / W                       # top plate: J_s = (-x) x (y Hy) = -z Hy
    Ex = s * eta * Hy                    # E x H = Ex Hy z must point along s z
    Wd, Ht = 640, 270
    o = [svg_open(Wd, Ht)]
    xl, xr, yt, yb = 150, 450, 70, 190
    o.append(rect(xl, yt - 10, xr - xl, 10, fill="currentColor", stroke="currentColor", sw=1, opacity=0.35))
    o.append(rect(xl, yb, xr - xl, 10, fill="currentColor", stroke="currentColor", sw=1, opacity=0.35))
    o.append(text(xr + 10, yt - 1, "top plate, x = d", 12, anchor="start"))
    o.append(text(xr + 10, yb + 9, "bottom plate, x = 0", 12, anchor="start"))
    # plate currents: + z is into the page
    top_into = Itop > 0
    for xc in (190, 300, 410):
        o.append((otimes if top_into else odot)(xc, yt - 25, 7, "var(--hi)"))
        o.append((odot if top_into else otimes)(xc, yb + 25, 7, "var(--hi)"))
    o.append(text(xl - 10, yt - 21, f"I = {g4(abs(Itop))} A along {'+' if top_into else '−'}z", 11.5, anchor="end", fill="var(--hi)"))
    o.append(text(xl - 10, yb + 29, f"return, {'−' if top_into else '+'}z", 11.5, anchor="end", fill="var(--hi)"))
    # charges on the inner faces: rho_top = -eps Ex
    top_sign = "−" if Ex > 0 else "+"
    bot_sign = "+" if Ex > 0 else "−"
    for xc in range(170, 440, 30):
        o.append(text(xc, yt + 15, top_sign, 16, fill="currentColor", weight=600))
        o.append(text(xc, yb - 4, bot_sign, 16, fill="currentColor", weight=600))
    # E arrows (x up on screen)
    for xc in (205, 395):
        if Ex > 0:
            o.append(arrow(xc, yb - 18, xc, yt + 22, stroke="var(--accent)", w=2.2))
        else:
            o.append(arrow(xc, yt + 22, xc, yb - 18, stroke="var(--accent)", w=2.2))
    o.append(lab(218, (yt + yb) / 2 + 4, f"E<tspan baseline-shift=\"sub\" style=\"font-size:9px\">x</tspan> = {g4(Ex)} V/m", "var(--accent)", 12, anchor="start"))
    # H arrow (y to the right on screen)
    yH = (yt + yb) / 2 + 26
    if Hy < 0:
        o.append(arrow(345, yH, 255, yH, stroke="var(--accent2)", w=2.2))
    else:
        o.append(arrow(255, yH, 345, yH, stroke="var(--accent2)", w=2.2))
    o.append(lab(300, yH + 16, f"H<tspan baseline-shift=\"sub\" style=\"font-size:9px\">y</tspan> = {g4(Hy)} A/m", "var(--accent2)", 12))
    # travel
    o.append((odot if s < 0 else otimes)(560, 130, 9, "currentColor"))
    o.append(text(560, 158, f"travel {'−' if s < 0 else '+'}z", 12))
    o.append(text(560, 174, f"({'out of' if s < 0 else 'into'} page)", 11, fill="var(--muted)"))
    # axes
    o.append(arrow(40, 240, 40, 196, stroke="currentColor", w=1.2))
    o.append(arrow(40, 240, 84, 240, stroke="currentColor", w=1.2))
    o.append(text(40, 190, "x", 13, math=True))
    o.append(text(92, 244, "y", 13, anchor="start", math=True))
    o.append(otimes(40, 240, 5, "currentColor"))
    o.append(text(52, 258, "z into page", 10.5, anchor="start", fill="var(--muted)"))
    o.append(text(300, 252, f"V = V(top) − V(bottom) = −E<tspan baseline-shift=\"sub\" style=\"font-size:9px\">x</tspan>d = {g4(-Ex * dd)} V", 12))
    o.append(svg_close())
    cap = (f"<strong>The pulse of part (b) at one cross-section (seed {seed}).</strong> The top plate's current (⊗, into the page = +z) "
           f"fixes H<sub>y</sub> through J<sub>s</sub> = n̂ × H with n̂ = −x̂ (the currents flow on the inner faces; their symbols are drawn outside the plates for room); travel toward −z (out of the page) then fixes "
           f"E<sub>x</sub>, since E × H must point that way. E<sub>x</sub> &gt; 0 points from the bottom plate to the top plate, so "
           f"the top plate carries the negative charge and sits at the lower potential.")
    return "parallel-plate", fig_html("".join(o), cap)


# ------------------------------------------------------------------ figures taken from the questions themselves
def _inner(svg):
    m = re.match(r'\s*<svg[^>]*viewBox="0 0 ([\d.]+) ([\d.]+)"[^>]*>(.*)</svg>\s*$', svg, re.S)
    return float(m.group(1)), float(m.group(2)), m.group(3)


def grid_of_plots(svgs, cols=2, gap=24, label_h=20):
    """the question's MC plots (their own SVG code) side by side, labelled (a), (b), ... in the order rendered"""
    parts = [_inner(s_) for s_ in svgs]
    w, h = max(p_[0] for p_ in parts), max(p_[1] for p_ in parts)
    rows = (len(parts) + cols - 1) // cols
    Wt, Ht = cols * w + (cols - 1) * gap, rows * (h + label_h) + (rows - 1) * gap / 2
    o = [f'<svg viewBox="0 0 {Wt:.0f} {Ht:.0f}" width="{Wt:.0f}" style="max-width:100%;{FONT}" role="img" aria-label="the four answer plots">']
    for i, (_, _, inner) in enumerate(parts):
        r_, c_ = divmod(i, cols)
        x0, y0 = c_ * (w + gap), r_ * (h + label_h + gap / 2)
        o.append(f'<text x="{x0 + 4:.0f}" y="{y0 + 14:.0f}" fill="currentColor" style="font-size:14px;font-weight:600">({"abcdefgh"[i]})</text>')
        o.append(f'<g transform="translate({x0:.0f} {y0 + label_h:.0f})">{inner}</g>')
    o.append("</svg>")
    return "".join(o)


def statement_svg(svg):
    """a question's own statement SVG, made one block (no blank lines, no indentation that Markdown could misread)"""
    return "".join(l.strip() for l in svg.splitlines() if l.strip())


def fig_statement_bounce(seed=6616):
    p = load("bounce-diagram-both-ends", seed)["params"]
    return "stmt-bounce", fig_html(statement_svg(p["circuit"]), "The circuit as the question draws it: generator (V<sub>g</sub>, R<sub>g</sub>) at z = 0, line (Z<sub>0</sub>, v) of length ℓ, load R<sub>L</sub> at z = ℓ.")


def fig_plots_bounce(seed=6616):
    p = load("bounce-diagram-both-ends", seed)["params"]
    return "plots-bounce", fig_html(grid_of_plots([c_["text"] for c_ in p["plots"]]),
                                    "The four plots of part (d), in the order of this variant's render. The dashed line is the level V<sub>1</sub><sup>+</sup>; "
                                    "the time axis is in μs. PrairieLearn may show them in another order.")


def fig_plots_matched(seed=8880):
    p = load("matched-source-pulse-echo", seed)["params"]
    return "plots-matched", fig_html(grid_of_plots([c_["text"] for c_ in p["plots"]]),
                                     "The four plots of part (d), in the order of this variant's render; time in μs, levels marked in units of V<sub>0</sub>. "
                                     "PrairieLearn may show them in another order.")


def fig_statement_three(seed=5734):
    p = load("three-line-sections", seed)["params"]
    return "stmt-three", fig_html(statement_svg(p["svg"]), "The cascade as the question draws it: generator, sections 1–3 with their impedances and one-way delays, load.")


def fig_statement_two(seed=8800):
    p = load("two-pulses-at-a-probe", seed)["params"]
    return "stmt-two", fig_html(statement_svg(p["svg"]), "The probe record as the question draws it: a pulse of height A at 0.15 μs and one of −A/2 at 0.45 μs, then nothing.")


def fig_statement_plate(seed=4295):
    p = load("parallel-plate-line-fields", seed)["params"]
    return "stmt-plate", fig_html(statement_svg(p["svg"]), "The cross-section as the question draws it: x up, y across, z into the page.")


ALL = [fig_bounce_both_ends, fig_matched_pulse, fig_three_sections, fig_two_pulses, fig_parallel_plate,
       fig_statement_bounce, fig_plots_bounce, fig_plots_matched, fig_statement_three, fig_statement_two, fig_statement_plate]

COLOURS = {"var(--accent)": "#284b63", "var(--accent2)": "#b5651d", "var(--hi)": "#c0392b", "var(--muted)": "#777777",
           "var(--paper)": "#ffffff", "currentColor": "#222222", "context-stroke": "#222222"}


def preview(name, html, outdir):
    svg = re.search(r"<svg.*?</svg>", html, re.S).group(0)
    for k, v in COLOURS.items():
        svg = svg.replace(k, v)
    svg = svg.replace('fill="context-stroke"', 'fill="#222222"')
    fn = os.path.join(outdir, name + ".svg")
    open(fn, "w").write(svg)
    subprocess.run(["rsvg-convert", "-z", "1.5", "-b", "white", "-o", os.path.join(outdir, name + ".png"), fn], check=True)


def assemble(draft_dir, figs_dir):
    """replace each line @@FIG:name@@ of the drafts with the figure block and write the pages into the site"""
    dest = os.path.join(os.path.dirname(TOOLS), "content", "prairielearn", "6-midterm-3")
    for fn in sorted(os.listdir(draft_dir)):
        if not fn.endswith(".md"):
            continue
        txt = open(os.path.join(draft_dir, fn)).read()
        txt = re.sub(r"^@@FIG:([\w-]+)@@$", lambda m: open(os.path.join(figs_dir, m.group(1) + ".html")).read().rstrip("\n"),
                     txt, flags=re.M)
        assert "@@FIG" not in txt
        open(os.path.join(dest, fn), "w").write(txt)
        print("page", os.path.join(dest, fn))


if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[1] == "--pages":
    assemble(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.environ.get("TMPDIR", "/tmp"), "mt3figs"))
    sys.exit(0)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.environ.get("TMPDIR", "/tmp"), "mt3figs")
    os.makedirs(out, exist_ok=True)
    for f in ALL:
        name, html = f()
        assert "\n\n" not in html
        open(os.path.join(out, name + ".html"), "w").write(html + "\n")
        preview(name, html, out)
        print("wrote", name)
