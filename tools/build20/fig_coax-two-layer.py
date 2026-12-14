#!/usr/bin/env python3
"""Figure for content/prairielearn/1-electrostatics/coax-two-layer.md (seed 4993 numbers).
Writes the <figure> block (no blank lines) to stdout and a PNG preview to $TMPDIR/coax-two-layer.png."""
import math, os, subprocess, sys

a, c, b = 2.0, 5.0, 15.0          # mm
er1, er2 = 2, 4
lam = 2e-9
eps0 = 8.854e-12
k = lam / (2 * math.pi * eps0)    # V, so E = k/(er r)

o = []
def T(x, y, s, size=13, anchor="middle", fill="currentColor", extra=""):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{fill}" style="font-size:{size}px;{extra}">{s}</text>')
def L(x1, y1, x2, y2, stroke="currentColor", w=1.3, dash=None, arrow=False, op=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = ' marker-end="url(#ahc)"' if arrow else ""
    q = f' opacity="{op}"' if op else ""
    o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{w}"{d}{m}{q} stroke-linecap="round"/>')

W, H = 640, 300
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         'style="font-family:\'Source Sans 3\',\'Source Sans Pro\',system-ui,sans-serif;font-size:13px">'
         '<defs><marker id="ahc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
         '<path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>')
# ---- cross-section
cx, cy, s = 150, 160, 8.0          # px per mm
o.append(f'<circle cx="{cx}" cy="{cy}" r="{(b+1.2)*s:.1f}" fill="var(--muted)" fill-opacity="0.55" stroke="currentColor" stroke-width="1.2"/>')
o.append(f'<circle cx="{cx}" cy="{cy}" r="{b*s:.1f}" fill="var(--accent2)" fill-opacity="0.18" stroke="currentColor" stroke-width="1.2"/>')
o.append(f'<circle cx="{cx}" cy="{cy}" r="{c*s:.1f}" fill="var(--accent)" fill-opacity="0.30" stroke="currentColor" stroke-width="1.2" stroke-dasharray="4 3"/>')
o.append(f'<circle cx="{cx}" cy="{cy}" r="{a*s:.1f}" fill="var(--muted)" stroke="currentColor" stroke-width="1.2"/>')
T(cx, cy + 4.5, "+λ", 12, extra="font-weight:600;")
# radii: one horizontal ray with ticks at a, c, b
L(cx + a * s, cy, cx + b * s, cy, w=1.1)
for r, lab in ((a, "a"), (c, "c"), (b, "b")):
    L(cx + r * s, cy - 5, cx + r * s, cy + 5, w=1.4)
    T(cx + r * s + (6 if lab != "b" else -7), cy - 8, lab, 13, extra="font-style:italic;font-weight:600;")
T(cx + 40, cy + 70, "ε₂ = 4ε₀", 12, fill="var(--accent2)", extra="font-weight:600;")
T(cx, cy + 30, "ε₁ = 2ε₀", 11, fill="var(--accent)", extra="font-weight:600;")
T(cx, 22, "cross-section (to scale)", 12, extra="font-weight:600;")
T(cx, H - 6, "−λ on the inner face of the outer conductor", 11)
# ---- E(r) plot
x0, y0, xs, ys = 360, 250, 15.0, 200 / 9000.0
X = lambda r: x0 + r * xs
Y = lambda e: y0 - e * ys
L(x0, y0, X(16.5), y0, arrow=True); T(X(16.5) + 8, y0 + 4, "r", 13, anchor="start", extra="font-style:italic;")
L(x0, y0 + 6, x0, 32, arrow=True); T(x0 + 6, 30, "|E| (V/m)", 12, anchor="start")
for rv, lab in ((a, "a = 2"), (c, "c = 5"), (b, "b = 15")):
    L(X(rv), y0, X(rv), 50, dash="3 3", op=0.6, w=1)
    T(X(rv), y0 + 16, lab, 11)
T(X(16.2), y0 + 30, "mm", 11, anchor="end")
for ev in (2000, 4000, 6000, 8000):
    L(x0 - 4, Y(ev), x0, Y(ev)); T(x0 - 7, Y(ev) + 4, f"{ev}", 10, anchor="end")
def curve(r_lo, r_hi, er):
    pts = [(X(r), Y(k / (er * r * 1e-3))) for r in [r_lo + (r_hi - r_lo) * i / 60 for i in range(61)]]
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
o.append(f'<path d="{curve(a, c, er1)}" fill="none" stroke="var(--accent)" stroke-width="2.4" stroke-linejoin="round"/>')
o.append(f'<path d="{curve(c, b, er2)}" fill="none" stroke="var(--accent2)" stroke-width="2.4" stroke-linejoin="round"/>')
L(X(c), Y(k / (er1 * c * 1e-3)), X(c), Y(k / (er2 * c * 1e-3)), stroke="var(--hi)", w=1.6, dash="2 3")
T(X(c) + 8, Y(k / (er1 * c * 1e-3)) + 2, "E halves at r = c:", 11, anchor="start", fill="var(--hi)")
T(X(c) + 8, Y(k / (er1 * c * 1e-3)) + 16, "ε doubles, D is continuous", 11, anchor="start", fill="var(--hi)")
for r, er, lab, dx in ((3.5, er1, "5136 V/m at r = 3.5 mm", 9), (10.0, er2, "898.8 V/m at r = 10 mm: part (b)", 0)):
    e = k / (er * r * 1e-3)
    o.append(f'<circle cx="{X(r):.1f}" cy="{Y(e):.1f}" r="3.5" fill="var(--hi)" stroke="none"/>')
    if dx:
        T(X(r) + dx, Y(e) + 4, lab, 11, anchor="start")
    else:
        L(X(r), Y(e) - 5, X(r) + 6, Y(e) - 18, w=0.9)
        T(X(11.6), Y(e) - 22, lab, 11)
o.append("</svg>")
svg = "".join(o)
cap = ("<strong>The seed-4993 cable.</strong> Left: the two layers drawn to scale. Right: |E| = λ/(2πεr) "
       "falls as 1/r in each layer and halves at the interface, because D = λ/(2πr) is continuous there while ε doubles. "
       "The voltage V(a) − V(b) is the area under this curve from a to b.")
block = f'<figure class="ece-fig">\n{svg}\n<figcaption>{cap}</figcaption>\n</figure>'
print(block)
# preview
prev = svg
for var, col in (("var(--accent)", "#1f6feb"), ("var(--accent2)", "#d9480f"), ("var(--hi)", "#2b8a3e"), ("var(--muted)", "#888888")):
    prev = prev.replace(var, col)
prev = prev.replace("currentColor", "#111111").replace("context-stroke", "#111111")
tmp = os.environ.get("TMPDIR", "/tmp")
open(f"{tmp}/coax-two-layer.svg", "w").write(prev)
subprocess.run(["rsvg-convert", "-b", "white", "-o", f"{tmp}/coax-two-layer.png", f"{tmp}/coax-two-layer.svg"], check=True)
print(f"preview: {tmp}/coax-two-layer.png", file=sys.stderr)
