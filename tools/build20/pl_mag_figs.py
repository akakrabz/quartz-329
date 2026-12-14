#!/usr/bin/env python3
"""Figures for the worked-variant pages of the magnetostatics PrairieLearn questions (build 20).

    python3 tools/build20/pl_mag_figs.py OUTDIR

writes OUTDIR/<name>.html (one <figure class="ece-fig"> block, no blank lines) and OUTDIR/<name>.png
(a preview with the CSS variables replaced by real colours) for:
    ampere-coax-fields      seed 9308  (a = 1, b = 3, c = 5 mm, I = 5 A)
    current-sheets-superposition seed 7423 (Js1 = 4, Js2 = 8 A/m, d = 1 m)
    faraday-loop-emf        seed 3524  (dBz/dt = +2 T/s, induced current clockwise from above)
The numbers drawn are taken from the seeds' params (checked by the check scripts next to this file).
"""
import math
import os
import sys

TOOLS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/pl_mag_figs"
os.makedirs(OUT, exist_ok=True)
sys.argv = [sys.argv[0], OUT]          # tools/figs.py reads argv[1] as its own output dir on import
sys.path.insert(0, TOOLS)
from figs import svg_open, svg_close, line, arrow, text, circle, path, rect, _odot, _otimes, _sub  # noqa: E402


def write(name, svg, caption):
    html = f'<figure class="ece-fig">{svg}<figcaption>{caption}</figcaption></figure>'
    html = "\n".join(l for l in html.splitlines() if l.strip())
    with open(os.path.join(OUT, name + ".html"), "w") as f:
        f.write(html + "\n")
    preview = (svg.replace("var(--accent2)", "#2a9d8f").replace("var(--accent)", "#3366cc")
               .replace("var(--hi)", "#d62828").replace("var(--muted)", "#888888")
               .replace("var(--paper)", "#ffffff").replace("currentColor", "#222222"))
    import subprocess
    tmp = os.path.join(OUT, name + ".preview.svg")
    with open(tmp, "w") as f:
        f.write(preview)
    subprocess.run(["rsvg-convert", "-w", "1280", "-b", "white", "-o", os.path.join(OUT, name + ".png"), tmp], check=True)
    print("wrote", name)


# ------------------------------------------------------------------ coax, seed 9308
def fig_coax():
    a, b, c, I = 1.0, 3.0, 5.0, 5.0
    radii = [0.5, 2.0, 4.0, 10.0]

    def H(r):
        r_m, a_m, b_m, c_m = r * 1e-3, a * 1e-3, b * 1e-3, c * 1e-3
        if r < a:
            Ienc = I * r**2 / a**2
        elif r < b:
            Ienc = I
        elif r < c:
            Ienc = I * (c**2 - r**2) / (c**2 - b**2)
        else:
            Ienc = 0.0
        return Ienc / (2 * math.pi * r_m)

    W, Hh = 660, 330
    o = [svg_open(W, Hh)]
    cx, cy, s = 150, 160, 13.0      # px per mm
    o.append(circle(cx, cy, c * s, fill="currentColor", stroke="none", opacity=0.16))
    o.append(circle(cx, cy, b * s, fill="var(--paper)", stroke="none"))
    o.append(circle(cx, cy, a * s, fill="var(--hi)", stroke="none", opacity=0.35))
    for r in (a, b, c):
        o.append(circle(cx, cy, r * s, w=1.1))
    o.append(circle(cx, cy, 1.6, fill="currentColor", stroke="none"))
    for k in range(8):
        ang = k * 2 * math.pi / 8 + 0.3
        X, Y = cx + 4.0 * s * math.cos(ang), cy + 4.0 * s * math.sin(ang)
        o.append(line(X - 2.2, Y - 2.2, X + 2.2, Y + 2.2, w=1.0)); o.append(line(X - 2.2, Y + 2.2, X + 2.2, Y - 2.2, w=1.0))
    cols = ["var(--accent)", "var(--accent2)", "var(--hi)", "var(--muted)"]
    labs = ["(a)", "(b)", "(c)", "(d)"]
    angs = [-2.2, -0.75, 0.55, -0.35]
    for r, col, lab, ang in zip(radii, cols, labs, angs):
        o.append(circle(cx, cy, r * s, stroke=col, w=1.6, dash="4 3"))
        X, Y = cx + r * s * math.cos(ang), cy + r * s * math.sin(ang)
        if r > 1:
            # counterclockwise on screen = +phi (z out of the page)
            o.append(arrow(X, Y, X + 9 * math.sin(ang), Y - 9 * math.cos(ang), stroke=col, w=1.6, small=True))
    o.append(text(cx - 8, cy - 0.5 * s - 6, "(a)", size=10.5, fill="var(--accent)", anchor="end"))
    o.append(text(cx + 2.0 * s * math.cos(-0.75) + 6, cy + 2.0 * s * math.sin(-0.75) - 4, "(b)", size=11, fill="var(--accent2)", anchor="start"))
    o.append(text(cx + 4.0 * s * math.cos(0.55) + 6, cy + 4.0 * s * math.sin(0.55) + 10, "(c)", size=11, fill="var(--hi)", anchor="start"))
    o.append(text(cx + 10 * s * math.cos(-0.35) + 4, cy + 10 * s * math.sin(-0.35) - 6, "(d), (e)", size=11, fill="var(--muted)", anchor="start"))
    o.append(text(cx, cy + 10 * s + 22, "core: 5 A out of the page;  shell (3–5 mm): 5 A into the page", size=11))
    # H_phi(r) plot
    gx, gy, gw, gh = 390, 40, 220, 230
    rmax, hmax = 11.0, 850.0
    X = lambda r: gx + gw * r / rmax
    Y = lambda h: gy + gh - gh * h / hmax
    o.append(line(gx, gy + gh, gx + gw + 12, gy + gh, w=1.4, arrow=True))
    o.append(line(gx, gy + gh, gx, gy - 8, w=1.4, arrow=True))
    o.append(text(gx + gw + 4, gy + gh + 30, "r (mm)", size=12, anchor="end"))
    o.append(text(gx + 8, gy - 2, _sub("H", "φ") + " (A/m)", size=12, anchor="start"))
    pts = [(X(r), Y(H(r))) for r in [i * 0.02 for i in range(1, 551)]]
    o.append(path("M" + " L".join(f"{p:.1f},{q:.1f}" for p, q in pts), stroke="currentColor", w=2.2))
    for r in (a, b, c):
        o.append(line(X(r), gy + gh, X(r), gy + 6, stroke="var(--muted)", w=0.8, dash="2 3"))
        o.append(text(X(r), gy + gh + 16, f"{r:g}", size=11))
    o.append(text(X(10), gy + gh + 16, "10", size=11))
    for hv in (200, 400, 600, 800):
        o.append(line(gx - 4, Y(hv), gx, Y(hv), w=1)); o.append(text(gx - 7, Y(hv) + 4, str(hv), size=10, anchor="end"))
    for r, col in zip(radii, cols):
        o.append(circle(X(r), Y(H(r)), 4.2, fill=col, stroke="none"))
    o.append(text(X(0.5) - 6, Y(H(0.5)) - 6, "397.9", size=10.5, fill="var(--accent)", anchor="end"))
    o.append(text(X(2.0) + 7, Y(H(2.0)) - 2, "397.9", size=10.5, fill="var(--accent2)", anchor="start"))
    o.append(text(X(4.0) + 8, Y(H(4.0)) - 6, "111.9", size=10.5, fill="var(--hi)", anchor="start"))
    o.append(text(X(10), Y(0) - 10, "0", size=10.5, fill="var(--muted)"))
    o.append(circle(X(10), Y(H(10) + 159.15), 4.2, fill="none", stroke="var(--muted)", w=1.6))
    o.append(text(X(10) - 6, Y(159.15) - 9, "(e) 159.2", size=10.5, fill="var(--muted)", anchor="end"))
    o.append(svg_close())
    write("ampere-coax-fields", "".join(o),
          "<strong>Seed 9308: the cable and the four Amperian circles.</strong> Left: the cross-section to scale "
          "(core 1 mm, shell 3–5 mm), with a dashed circle at each radius asked for; arrows show the +φ sense "
          "(counterclockwise with the current coming out of the page). Right: H<sub>φ</sub>(r) for this cable. It rises "
          "linearly in the core, falls as 1/r in the gap, drops to zero across the shell and stays zero outside. Points "
          "(a) and (b) land at the same height. That is a coincidence of this seed, not a mistake (see part (b)). The open "
          "circle is part (e): the field outside if the shell carried +I instead.")


# ------------------------------------------------------------------ two sheets, seed 7423
def fig_sheets():
    W, Hh = 640, 300
    o = [svg_open(W, Hh)]
    x1, x2 = 240, 400           # sheets at x = 0 and x = d
    top, bot = 50, 230
    o.append(rect(x1 - 3, top, 6, bot - top, fill="var(--hi)", stroke="none", opacity=0.35))
    o.append(rect(x2 - 3, top, 6, bot - top, fill="var(--hi)", stroke="none", opacity=0.35))
    for yy in range(top + 20, bot, 40):
        o.append(_odot(x1, yy, r=6)); o.append(_odot(x2, yy, r=6))
    o.append(text(x1, top - 22, _sub("J", "s1") + " = 4 ẑ A/m", size=12))
    o.append(text(x1, top - 8, "x = 0", size=11, fill="var(--muted)"))
    o.append(text(x2, top - 22, _sub("J", "s2") + " = 8 ẑ A/m", size=12))
    o.append(text(x2, top - 8, "x = d = 1 m", size=11, fill="var(--muted)"))

    # contributions: sheet 1 -> +-2, sheet 2 -> +-4 ; total -6, -2, +6.  1 A/m = 9 px
    k = 9.0
    def col(xc, h1, h2, tot):
        ymid = (top + bot) / 2 + 10
        o.append(arrow(xc - 26, ymid, xc - 26, ymid - h1 * k, stroke="var(--accent)", w=2.2, small=True))
        o.append(arrow(xc - 8, ymid, xc - 8, ymid - h2 * k, stroke="var(--accent2)", w=2.2, small=True))
        o.append(arrow(xc + 18, ymid, xc + 18, ymid - tot * k, stroke="currentColor", w=3.2))
        o.append(text(xc + 26, ymid - tot * k / 2 + 4, f"{tot:+g}", size=13, weight=700, anchor="start"))
    col(120, -2, -4, -6)
    col(x1 + (x2 - x1) / 2, +2, -4, -2)
    col(530, +2, +4, +6)
    o.append(text(120, bot + 24, "x &lt; 0", size=12, weight=600))
    o.append(text((x1 + x2) / 2, bot + 24, "0 &lt; x &lt; d", size=12, weight=600))
    o.append(text(530, bot + 24, "x &gt; d", size=12, weight=600))
    # force on sheet 2
    o.append(arrow(x2 + 6, top + 4, x2 - 40, top + 4, stroke="var(--hi)", w=2.6))
    o.append(text(x2 - 44, top + 8, "f on sheet 2", size=11, fill="var(--hi)", anchor="end"))
    # legend
    ly = bot + 48
    o.append(line(60, ly, 80, ly, stroke="var(--accent)", w=2.2)); o.append(text(84, ly + 4, "sheet 1: ±2", size=11, anchor="start"))
    o.append(line(180, ly, 200, ly, stroke="var(--accent2)", w=2.2)); o.append(text(204, ly + 4, "sheet 2: ±4", size=11, anchor="start"))
    o.append(line(300, ly, 320, ly, stroke="currentColor", w=3.2)); o.append(text(324, ly + 4, "total H" + "<tspan baseline-shift=\"sub\" style=\"font-size:8px\">y</tspan>" + " (A/m)", size=11, anchor="start"))
    # axes
    o.append(arrow(40, 80, 80, 80, stroke="currentColor", w=1.2, small=True)); o.append(text(84, 84, "x", size=12, math=True, anchor="start"))
    o.append(arrow(40, 80, 40, 42, stroke="currentColor", w=1.2, small=True)); o.append(text(40, 36, "y", size=12, math=True))
    o.append(_odot(40, 80, r=4)); o.append(text(30, 96, "z", size=12, math=True))
    o.append(svg_close())
    write("current-sheets-superposition", "".join(o),
          "<strong>Seed 7423, region by region.</strong> Both sheets carry current out of the page (+ẑ). In each region the thin arrows are the two "
          "half-fields, ½J<sub>s</sub> on either side of each sheet, pointing +ŷ on the +x side of a +ẑ sheet and −ŷ on its "
          "−x side. The thick arrow is their sum, H<sub>y</sub> = −6, −2, +6 A/m. The red arrow is the force on sheet 2, toward "
          "sheet 1: parallel currents attract.")


# ------------------------------------------------------------------ Faraday coil, seed 3524
def fig_faraday():
    W, Hh = 640, 290
    o = [svg_open(W, Hh)]
    x0, y0, side = 90, 50, 180
    o.append(rect(x0, y0, side, side, fill="var(--accent)", opacity=0.08, stroke="none"))
    o.append(rect(x0, y0, side, side, stroke="currentColor", sw=2.4))
    for i in range(4):
        for j in range(4):
            o.append(_odot(x0 + 22 + i * 45, y0 + 22 + j * 45, r=5, color="var(--accent)"))
    # C: counterclockwise on screen (z out of the page)
    o.append(path(f"M{x0+side+18},{y0+side-20} L{x0+side+18},{y0+30}", stroke="var(--muted)", w=1.6, arrow=True, dash="5 4"))
    o.append(text(x0 + side + 24, y0 + side / 2, "C", size=14, math=True, anchor="start", fill="var(--muted)"))
    # induced current: clockwise on screen, drawn on the bottom and left sides
    o.append(arrow(x0 + side - 30, y0 + side + 14, x0 + 40, y0 + side + 14, stroke="var(--hi)", w=2.6))
    o.append(arrow(x0 - 14, y0 + side - 30, x0 - 14, y0 + 40, stroke="var(--hi)", w=2.6))
    o.append(text(x0 + side / 2, y0 + side + 34, "induced I = 25 mA, clockwise", size=12, fill="var(--hi)", weight=600))
    o.append(_otimes(x0 + side / 2, y0 + side / 2, r=11, color="var(--hi)"))
    o.append(text(x0 + side / 2 + 16, y0 + side / 2 - 12, "own field", size=10.5, fill="var(--hi)", anchor="start"))
    o.append(text(x0 + side / 2, y0 - 12, "5 cm × 5 cm, N = 5, R = 1 Ω", size=12))
    # text panel
    tx = 340
    lines_ = [
        ("seen from +z: ẑ points out of the page", "currentColor", 12, None),
        ("B = (0.5 + 2t) ẑ T: out of the page, growing", "var(--accent)", 12, 600),
        ("C counterclockwise, so dS = ẑ dS", "var(--muted)", 12, None),
        ("emf = −N ab dB/dt = −0.025 V (against C)", "currentColor", 12, 600),
        ("I = emf/R = −25 mA: clockwise", "var(--hi)", 12, 600),
        ("its own field at the centre: −ẑ, into the page", "var(--hi)", 12, None),
        ("Lenz: it opposes the growth of +ẑ flux", "currentColor", 12, None),
    ]
    for i, (s_, colr, sz, wt) in enumerate(lines_):
        o.append(text(tx, 70 + i * 28, s_, size=sz, fill=colr, weight=wt, anchor="start"))
    o.append(svg_close())
    write("faraday-loop-emf", "".join(o),
          "<strong>Seed 3524, seen from above.</strong> The field comes out of the page and grows. The reference "
          "direction C is counterclockwise, which ties d<b>S</b> to +ẑ. The emf comes out negative, so the current runs "
          "against C (clockwise). A clockwise current makes a field into the page at the centre, fighting the growth "
          "of the outward flux.")


if __name__ == "__main__":
    fig_coax()
    fig_sheets()
    fig_faraday()
