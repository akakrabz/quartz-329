#!/usr/bin/env python3
"""Check for content/prairielearn/1-electrostatics/flux-through-plane.md (seed 9087).

Runs generate() as tools/render_question.py does.  Own route: integrate D . n over the whole z = 0 plane
numerically (rings of radius rho, 0 to infinity) for each charge, in units of Q with h = 1, and compare
with the choice PrairieLearn marks correct.  Also identifies the slip behind every distractor.
Writes the page's figure to flux-through-plane.svg.
"""
import importlib.util
import math
import os
import random
import re
import sys
from fractions import Fraction

import numpy as np
from scipy.integrate import quad

NAME, SEED = "flux-through-plane", 9087
QDIR = f"/home/claude/akakrabz/pl-ece329/questions/electrostatics/{NAME}"
HERE = os.path.dirname(os.path.abspath(__file__))

spec = importlib.util.spec_from_file_location("server", f"{QDIR}/server.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
random.seed(SEED)
np.random.seed(SEED % (2**32 - 1))
data = {"params": {}, "correct_answers": {}, "variant_seed": SEED, "options": {}}
mod.generate(data)
p = data["params"]

fails = 0


def check_bool(label, ok):
    global fails
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {label}")


qa, qb = p["q_above"], p["q_below"]           # multiples of Q, at z = +h and z = -h
nz = 1 if p["normal_tex"] == "+\\hat{z}" else -1
print(f"params: {qa:+d}Q at z=+h, {qb:+d}Q at z=-h, n = {nz:+d} z-hat")


def plane_flux(q, z0):
    """Flux of D through z = 0 with normal +z for a point charge q at (0,0,z0); D_z = q(0-z0)/(4 pi R^3)."""
    integrand = lambda r: q * (-z0) / (4 * math.pi * (r * r + z0 * z0) ** 1.5) * 2 * math.pi * r
    val, _ = quad(integrand, 0, np.inf)
    return val


fa = nz * plane_flux(qa, 1.0)
fb = nz * plane_flux(qb, -1.0)
total = fa + fb
print(f"numerical contributions (units of Q): above {fa:+.6f}, below {fb:+.6f}, total {total:+.6f}")


def parse(tex):
    """'$-\\dfrac{3Q}{2}$' -> Fraction(-3, 2); '$Q$' -> 1; '$0$' -> 0."""
    t = tex.strip("$").replace(" ", "")
    if t == "0":
        return Fraction(0)
    sign = -1 if t.startswith("-") else 1
    t = t.lstrip("+-")
    m = re.fullmatch(r"\\dfrac\{(\d*)Q\}\{(\d+)\}", t)
    if m:
        return sign * Fraction(int(m.group(1) or 1), int(m.group(2)))
    m = re.fullmatch(r"(\d*)Q", t)
    return sign * Fraction(int(m.group(1) or 1))


choices = [(parse(c["text"]), c["correct"] == "true", c["text"]) for c in p["choices"]]
correct = [v for v, ok, _ in choices if ok]
mine = Fraction(round(total * 2), 2)
check_bool(f"numerical total {total:+.6f} Q is a half-integer multiple of Q ({mine})", abs(total - float(mine)) < 1e-6)
check_bool(f"the choice marked correct is {mine} Q", correct == [mine])
check_bool("exactly one choice is marked correct, and the five values are distinct",
           len(correct) == 1 and len({v for v, _, _ in choices}) == 5)

# the slip behind each distractor
slips = {
    Fraction(qa + qb, 2): "both charges counted as +q/2 (sign from the charge alone)",
    -Fraction(qa + qb, 2): "both charges as +q/2, then the sign flipped",
    Fraction(qa + qb): "closed-surface answer: the enclosed charge",
    -mine: "the normal reversed",
    Fraction(qa - qb, 2): "the above/below signs swapped",
}
for v, ok, tex in choices:
    print(f"   choice {tex:<20} = {str(v):>5} Q  {'CORRECT' if ok else 'slip: ' + slips.get(v, '?')}")
    if not ok:
        check_bool(f"distractor {v} is explained by a known slip", v in slips)


# ---------------------------------------------------------------- figure
def figure():
    """Two panels: each charge on its own, with the lines that cross the plane solid and the rest dashed."""
    out = ['<svg viewBox="0 0 560 250" width="560" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13">']
    py, h = 125, 60

    def ray(x0, y0, ang, L, col, inward, solid):
        xa, ya = x0 + 11 * math.cos(ang), y0 + 11 * math.sin(ang)
        xb, yb = x0 + L * math.cos(ang), y0 + L * math.sin(ang)
        xs, ys, xe, ye = (xb, yb, xa, ya) if inward else (xa, ya, xb, yb)
        ux, uy = (xe - xs) / math.hypot(xe - xs, ye - ys), (ye - ys) / math.hypot(xe - xs, ye - ys)
        mx, my = xs + 0.55 * (xe - xs), ys + 0.55 * (ye - ys)
        hx, hy = mx - 7 * ux, my - 7 * uy
        px, py_ = -uy * 3.5, ux * 3.5
        da = '' if solid else ' stroke-dasharray="4 3" opacity="0.6"'
        return (f'<line x1="{xs:.1f}" y1="{ys:.1f}" x2="{xe:.1f}" y2="{ye:.1f}" stroke="{col}" stroke-width="1.5"{da}/>'
                f'<polygon points="{mx:.1f},{my:.1f} {hx+px:.1f},{hy+py_:.1f} {hx-px:.1f},{hy-py_:.1f}"{da} fill="{col}"/>')

    panels = [(140, -1, "var(--accent)", False, "+2Q at z = +h, alone", "crosses downward: along n̂"),
              (420, +1, "var(--accent2)", True, "−Q at z = −h, alone", "crosses downward: along n̂")]
    for cx, side, col, inward, lab, note in panels:
        out.append(f'<line x1="{cx-125}" y1="{py}" x2="{cx+125}" y2="{py}" stroke="var(--muted)" stroke-width="3"/>')
        cy = py + side * h
        for k in [1, 2, 3, 4, 5, 7, 8, 9, 10, 11]:
            ang = k * math.pi / 6                          # 30, 60, ..., 330 degrees, horizontal ones left out
            toward_plane = (math.sin(ang) > 0) if side < 0 else (math.sin(ang) < 0)
            if toward_plane:
                L = h / abs(math.sin(ang)) + 22
            else:
                L = 34
            out.append(ray(cx, cy, ang, L, col, inward, toward_plane))
        out.append(f'<circle cx="{cx}" cy="{cy}" r="10" fill="{col}"/>')
        ty = 18 if side < 0 else 244
        out.append(f'<text x="{cx}" y="{ty}" text-anchor="middle" fill="{col}">{lab}</text>')
        zx, za = (cx + 100, "end") if side < 0 else (cx - 125, "start")
        out.append(f'<text x="{zx}" y="{py+18}" text-anchor="{za}" font-size="12" fill="var(--muted)">z = 0</text>')
        # normal arrow
        nx = cx + 108
        out.append(f'<line x1="{nx}" y1="{py+4}" x2="{nx}" y2="{py+34}" stroke="var(--hi)" stroke-width="2.4"/>')
        out.append(f'<polygon points="{nx},{py+42} {nx-5},{py+32} {nx+5},{py+32}" fill="var(--hi)"/>')
        out.append(f'<text x="{nx-8}" y="{py+40}" text-anchor="end" fill="var(--hi)">n̂</text>')
    out.append('</svg>')
    return "".join(out)


open(os.path.join(HERE, f"{NAME}.svg"), "w").write(figure())
print(f"{fails} failures")
sys.exit(1 if fails else 0)
