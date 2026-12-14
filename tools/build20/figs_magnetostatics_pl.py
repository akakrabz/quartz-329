"""Figures for the worked-variant pages ampere-symmetry-toroid (seed 1808), biot-savart-arcs (seed 5146)
and rotating-rod-emf (seed 4811).  python3 figs_magnetostatics_pl.py  ->  writes <name>.svg and <name>.png
in $TMPDIR (PNG with real colours substituted, for checking by eye); paste the .svg text into the page.
"""
import math
import os
import re
import subprocess

OUT = os.environ.get("TMPDIR", "/tmp")
FONT = "font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:13px"


def defs(mid):
    return (f'<defs><marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
            f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>')


def line(x1, y1, x2, y2, col="currentColor", w=1.6, arrow=None, dash=None):
    s = f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"'
    if dash:
        s += f' stroke-dasharray="{dash}"'
    if arrow:
        s += f' marker-end="url(#{arrow})"'
    return s + ' stroke-linecap="round"/>'


def text(x, y, t, col="currentColor", anchor="middle", size=None, italic=False):
    st = ""
    if size:
        st += f"font-size:{size}px;"
    if italic:
        st += "font-style:italic;"
    sty = f' style="{st}"' if st else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{col}"{sty}>{t}</text>'


def dot_out(x, y, col, r=6):
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="none" stroke="{col}" stroke-width="1.4"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.8" fill="{col}" stroke="none"/>')


def cross_in(x, y, col, r=6):
    d = r * 0.62
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="none" stroke="{col}" stroke-width="1.4"/>'
            + line(x - d, y - d, x + d, y + d, col, 1.4) + line(x - d, y + d, x + d, y - d, col, 1.4))


def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-label="{label}" style="{FONT};max-width:100%">' + body + "</svg>")


# --------------------------------------------------------------------------- toroid cross-section
def toroid():
    # half-plane phi = 0: r to the right, z up.  scale: 1 cm = 40 px; axis at x = 60
    sx = lambda r_cm: 60 + 40 * r_cm
    sy = lambda z_cm: 190 - 40 * z_cm
    a, b, h = 6, 7, 3
    m = "aht"
    body = defs(m)
    # z axis
    body += line(sx(0), sy(-2.75), sx(0), sy(4.3), "var(--muted)", 1.2, arrow=m)
    body += text(sx(0) + 12, sy(4.2), "z", italic=True)
    body += line(sx(0), sy(-2.75), sx(8.6), sy(-2.75), "var(--muted)", 1.2, arrow=m)
    body += text(sx(8.6) + 4, sy(-2.75) + 4, "r", anchor="start", italic=True)
    body += text(sx(0) - 6, sy(0) + 4, "z = 0", "var(--muted)", "end", 11)
    # core rectangle
    body += (f'<rect x="{sx(a):.1f}" y="{sy(h / 2):.1f}" width="{40 * (b - a):.1f}" height="{40 * h:.1f}" '
             f'fill="var(--accent)" fill-opacity="0.10" stroke="currentColor" stroke-width="1.6"/>')
    # current arrows on the walls: inner wall -z (down), outer +z (up), bottom outward, top inward
    body += line(sx(a) - 12, sy(1.1), sx(a) - 12, sy(-1.1), "var(--hi)", 2, arrow=m)
    body += line(sx(b) + 12, sy(-1.1), sx(b) + 12, sy(1.1), "var(--hi)", 2, arrow=m)
    body += line(sx(6.15), sy(-1.5) + 12, sx(6.85), sy(-1.5) + 12, "var(--hi)", 2, arrow=m)
    body += line(sx(6.85), sy(1.5) - 12, sx(6.15), sy(1.5) - 12, "var(--hi)", 2, arrow=m)
    body += text(sx(a) - 20, sy(0.9), "I along −ẑ", "var(--hi)", "end", 12)
    body += text(sx(b) + 20, sy(0.9), "I along +ẑ", "var(--hi)", "start", 12)
    # H in the core: out of the page (-phi-hat at phi = 0, where phi-hat points into the page)
    body += dot_out(sx(6.5), sy(0.75), "var(--accent)")
    body += dot_out(sx(6.5), sy(-0.75), "var(--accent)")
    body += text(sx(b) + 18, sy(-1.2), "H out of page", "var(--accent)", "start", 12)
    body += text(sx(b) + 18, sy(-1.2) + 15, "(−φ̂ here)", "var(--accent)", "start", 12)
    # field point inside the core, r0 = 6.75, z = 0
    body += f'<circle cx="{sx(6.75):.1f}" cy="{sy(0):.1f}" r="3" fill="var(--accent2)"/>'
    # point P above the core and the edge-on disk of its Amperian circle
    body += line(sx(0), sy(3), sx(6.5), sy(3), "var(--accent2)", 1.6, dash="5 4")
    body += f'<circle cx="{sx(6.5):.1f}" cy="{sy(3):.1f}" r="3.5" fill="var(--accent2)"/>'
    body += text(sx(6.5) + 8, sy(3) - 6, "P (r = 6.5 cm, z = 3 cm)", "var(--accent2)", "start", 12)
    body += text(sx(3.2), sy(3) - 8, "disk of the circle through P: no wire crosses it", "var(--accent2)", "middle", 11.5)
    body += line(sx(0), sy(0), sx(6.75), sy(0), "var(--accent2)", 1.2, dash="5 4")
    body += text(sx(0) + 8, sy(0) - 6, "disk of a core circle: N wires cross it", "var(--accent2)", "start", 11)
    # dimension labels
    body += text(sx(a) - 6, sy(-1.5) + 30, "a = 6 cm", "currentColor", "end", 12)
    body += text(sx(b) + 6, sy(-1.5) + 30, "b = 7 cm", "currentColor", "start", 12)
    body += text(sx(b) + 40, sy(1.5) + 4, "h = 3 cm", "currentColor", "start", 12)
    return svg(560, 312, body, "Cross-section of the toroid in the half-plane phi = 0 with the winding currents, "
                               "the core field, and the edge-on disks of two Amperian circles")


# --------------------------------------------------------------------------- sector loop, theta = 210 deg
def sector():
    cx, cy, Rp = 170, 150, 110
    th = math.radians(210)
    m = "ahb"
    body = defs(m)
    # faint axes
    body += line(cx - 150, cy, cx + 150, cy, "var(--muted)", 1, dash="3 3")
    body += text(cx + 156, cy + 4, "x", anchor="start", italic=True)
    ex, ey = cx + Rp * math.cos(th), cy - Rp * math.sin(th)
    # loop: O -> (R,0) -> arc ccw to 210 deg -> back to O.  SVG y is down, so ccw on screen = sweep-flag 0
    body += (f'<path d="M{cx} {cy} L{cx + Rp} {cy} A{Rp} {Rp} 0 1 0 {ex:.1f} {ey:.1f} Z" fill="var(--accent)" '
             f'fill-opacity="0.08" stroke="currentColor" stroke-width="2"/>')
    # current arrows: along +x on the x-axis segment, ccw on the arc, inward on the 210-deg ray
    body += line(cx + 40, cy, cx + 70, cy, "var(--hi)", 2.4, arrow=m)
    for ang in (60, 150):
        t0, t1 = math.radians(ang - 8), math.radians(ang + 8)
        body += line(cx + Rp * math.cos(t0), cy - Rp * math.sin(t0), cx + Rp * math.cos(t1), cy - Rp * math.sin(t1),
                     "var(--hi)", 2.4, arrow=m)
    body += line(cx + 0.75 * Rp * math.cos(th), cy - 0.75 * Rp * math.sin(th),
                 cx + 0.45 * Rp * math.cos(th), cy - 0.45 * Rp * math.sin(th), "var(--hi)", 2.4, arrow=m)
    body += text(cx + 55, cy - 14, "I", "var(--hi)", "middle", 13, True)
    # angle mark theta
    r = 24
    body += (f'<path d="M{cx + r} {cy} A{r} {r} 0 1 0 {cx + r * math.cos(th):.1f} {cy - r * math.sin(th):.1f}" '
             f'fill="none" stroke="var(--muted)" stroke-width="1.2"/>')
    body += text(cx + 36, cy - 34, "θ = 210°", "var(--muted)", "start", 12)
    # radius label
    body += text(cx + 0.55 * Rp * math.cos(math.radians(100)) - 6, cy - 0.55 * Rp * math.sin(math.radians(100)),
                 "R = 3 cm", "currentColor", "end", 12)
    body += line(cx, cy, cx + Rp * math.cos(math.radians(100)), cy - Rp * math.sin(math.radians(100)),
                 "var(--muted)", 1, dash="2 3")
    # O and B out of page
    body += f'<circle cx="{cx}" cy="{cy}" r="3" fill="currentColor"/>'
    body += text(cx + 4, cy + 18, "O", "currentColor", "start", 13)
    body += dot_out(cx + 150, cy - 110, "var(--accent)", 8)
    body += text(cx + 165, cy - 106, "B at O: +ẑ", "var(--accent)", "start", 12.5)
    body += text(cx + 165, cy - 90, "(out of page)", "var(--accent)", "start", 12)
    # sample element at (R,0): dl = +y, R-hat = -x
    body += line(cx + Rp + 14, cy - 2, cx + Rp + 14, cy - 34, "var(--accent2)", 1.6, arrow=m)
    body += text(cx + Rp + 20, cy - 26, "dl", "var(--accent2)", "start", 12, True)
    body += line(cx + Rp - 6, cy + 14, cx + Rp - 46, cy + 14, "var(--accent2)", 1.6, arrow=m)
    body += text(cx + Rp - 26, cy + 30, "R̂ (to O)", "var(--accent2)", "middle", 12)
    return svg(400, 225, body, "Sector loop of radius R and angle 210 degrees with its vertex at O, current "
                               "counterclockwise; the field at O points out of the page")


# --------------------------------------------------------------------------- rotating rod seen from +y
def rod():
    # view from +y: z to the right, x up (z cross x = y, toward the viewer)
    cx, cy, Lp = 170, 170, 120
    m = "ahr"
    body = defs(m)
    body += line(cx - 145, cy, cx + 150, cy, "var(--muted)", 1, arrow=m)
    body += text(cx + 156, cy + 4, "z", anchor="start", italic=True)
    body += line(cx, cy + 135, cx, cy - 150, "var(--muted)", 1, arrow=m)
    body += text(cx + 8, cy - 146, "x", anchor="start", italic=True)
    body += text(cx - 10, cy + 16, "y ⊙", "var(--muted)", "end", 12)
    # rail
    body += f'<circle cx="{cx}" cy="{cy}" r="{Lp}" fill="none" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="6 4"/>'
    # rod at 50 deg from +z toward +x
    ang = math.radians(50)
    tx, ty = cx + Lp * math.cos(ang), cy - Lp * math.sin(ang)
    body += line(cx, cy, tx, ty, "currentColor", 4)
    body += f'<circle cx="{cx}" cy="{cy}" r="4.5" fill="currentColor"/>'
    body += text(tx + 8, ty - 4, "tip", "currentColor", "start", 12.5)
    body += text(cx + 10, cy + 30, "pivot (+)", "currentColor", "start", 12.5)
    # omega: ccw arc
    r = 42
    a0, a1 = math.radians(70), math.radians(130)
    body += (f'<path d="M{cx + r * math.cos(a0):.1f} {cy - r * math.sin(a0):.1f} A{r} {r} 0 0 0 '
             f'{cx + r * math.cos(a1):.1f} {cy - r * math.sin(a1):.1f}" fill="none" stroke="var(--accent2)" '
             f'stroke-width="1.8" marker-end="url(#{m})"/>')
    body += text(cx - 40, cy - 48, "ω = +80 ŷ", "var(--accent2)", "end", 12.5)
    # v at a point of the rod: perpendicular, ccw
    s = 0.8
    px, py = cx + s * Lp * math.cos(ang), cy - s * Lp * math.sin(ang)
    vx, vy = -math.sin(ang), -math.cos(ang)
    body += line(px, py, px + 40 * vx, py + 40 * vy, "var(--accent2)", 1.8, arrow=m)
    body += text(px + 40 * vx - 4, py + 40 * vy - 6, "v", "var(--accent2)", "end", 12.5, True)
    # v x B: inward along the rod
    q = 0.55
    qx, qy = cx + q * Lp * math.cos(ang), cy - q * Lp * math.sin(ang)
    ux, uy = math.cos(ang), -math.sin(ang)
    body += line(qx + 14 * uy * -1 + 0, qy + 14 * ux, qx - 38 * ux + 14 * uy * -1, qy - 38 * uy + 14 * ux,
                 "var(--hi)", 2, arrow=m)
    body += text(qx + 30, qy + 26, "v × B (toward pivot)", "var(--hi)", "start", 12.5)
    # B into page (-y): crosses
    for (bx, by) in ((cx - 100, cy - 100), (cx - 100, cy + 95), (cx + 115, cy + 95)):
        body += cross_in(bx, by, "var(--accent)")
    body += text(cx - 100, cy - 116, "B = −150 ŷ mT", "var(--accent)", "middle", 12)
    body += text(cx - 100, cy + 122, "(into page)", "var(--accent)", "middle", 12)
    return svg(400, 320, body, "Rod rotating counterclockwise about the y axis seen from +y, field into the page, "
                               "v cross B pointing toward the pivot")


COLOURS = {"var(--accent)": "#1f6fb2", "var(--accent2)": "#c0582b", "var(--hi)": "#7a3db8",
           "var(--muted)": "#888888", "currentColor": "#111111"}


def render(name, s):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(s)
    tmp = s
    for k, v in COLOURS.items():
        tmp = tmp.replace(k, v)
    tmp = tmp.replace('fill="context-stroke"', 'fill="#555555"')
    tp = os.path.join(OUT, name + "-colour.svg")
    with open(tp, "w") as f:
        f.write(tmp)
    subprocess.run(["rsvg-convert", "-z", "2", "-b", "white", tp, "-o", os.path.join(OUT, name + ".png")], check=True)
    assert "\n\n" not in s


if __name__ == "__main__":
    for n, fn in (("fig-toroid", toroid), ("fig-sector", sector), ("fig-rod", rod)):
        render(n, fn())
        print("wrote", os.path.join(OUT, n + ".svg"))
