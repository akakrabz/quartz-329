"""Figure for content/prairielearn/6-midterm-3/two-component-wave.md, part (d): the field of
E = z A cos(wt + beta x) + y A sin(wt + beta x) at x = 0, seen with y to the right and z up (x out of the page,
travel -x into the page). Prints the <figure> block and writes a PNG preview with real colours to /tmp."""
import math
import subprocess

W, H = 660, 300
cx, cy, R = 190, 150, 85
P = []
A = P.append
A(f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg" role="img" style="font-family:system-ui,sans-serif;font-size:14px">')
A('<defs><marker id="tcah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>')
A(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="var(--muted)" stroke-dasharray="4 3"/>')
A(f'<line x1="{cx-R-30}" y1="{cy}" x2="{cx+R+30}" y2="{cy}" stroke="var(--muted)" marker-end="url(#tcah)"/>')
A(f'<line x1="{cx}" y1="{cy+R+30}" x2="{cx}" y2="{cy-R-30}" stroke="var(--muted)" marker-end="url(#tcah)"/>')
A(f'<text x="{cx+R+36}" y="{cy+5}" fill="currentColor" font-style="italic">y</text>')
A(f'<text x="{cx+8}" y="{cy-R-26}" fill="currentColor" font-style="italic">z</text>')
# travel -x: into the page
A(f'<circle cx="{cx}" cy="{cy}" r="9" fill="none" stroke="var(--accent2)" stroke-width="1.5"/>')
A(f'<line x1="{cx-6}" y1="{cy-6}" x2="{cx+6}" y2="{cy+6}" stroke="var(--accent2)" stroke-width="1.5"/>')
A(f'<line x1="{cx-6}" y1="{cy+6}" x2="{cx+6}" y2="{cy-6}" stroke="var(--accent2)" stroke-width="1.5"/>')
A(f'<text x="{cx-14}" y="{cy+24}" text-anchor="end" fill="var(--accent2)" style="font-size:12px">travel −x (into page)</text>')
# E at t=0 (z) and t=T/4 (y)
A(f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy-R+4}" stroke="var(--hi)" stroke-width="2.6" marker-end="url(#tcah)"/>')
A(f'<text x="{cx-12}" y="{cy-R+22}" text-anchor="end" fill="var(--hi)" style="font-size:12px">ωt = 0</text>')
A(f'<line x1="{cx}" y1="{cy}" x2="{cx+R-4}" y2="{cy}" stroke="var(--hi)" stroke-width="2.6" stroke-dasharray="6 3" marker-end="url(#tcah)"/>')
A(f'<text x="{cx+R-10}" y="{cy-10}" text-anchor="end" fill="var(--hi)" style="font-size:12px">ωt = 90°</text>')
# rotation arc from about 80 deg to 10 deg (clockwise on the page)
pts = []
for k in range(41):
    th = math.radians(78 - 66 * k / 40)
    pts.append(f"{cx + (R + 14) * math.cos(th):.1f},{cy - (R + 14) * math.sin(th):.1f}")
A(f'<polyline points="{" ".join(pts)}" fill="none" stroke="var(--hi)" stroke-width="2" marker-end="url(#tcah)"/>')
# text panel
tx = 335
lines = [("B = A, φ = 0, at x = 0:", "currentColor"),
         ("E = ẑ A cos ωt + ŷ A sin ωt", "currentColor"),
         ("tip runs ẑ → ŷ: clockwise on the page", "var(--hi)"),
         ("looking along the travel (into the page)", "var(--muted)"),
         ("clockwise = right-circular", "var(--hi)"),
         ("check: ẑ × ŷ = −x̂ = travel direction", "var(--muted)")]
for i, (t, c) in enumerate(lines):
    A(f'<text x="{tx}" y="{95 + 24 * i}" fill="{c}" style="font-size:13px">{t}</text>')
A('</svg>')
svg = "".join(P)
cap = ("<figcaption><strong>Part (d), the right-circular choice.</strong> With B = A and φ = 0 the field at a fixed "
       "point turns from ẑ to ŷ in a quarter period. The wave travels toward −x̂, into the page, and seen "
       "along the travel the tip turns clockwise: right-circular by the notes' rule.</figcaption>")
print('<figure class="ece-fig">\n' + svg + "\n" + cap + "\n</figure>")
real = svg.replace("var(--accent2)", "#2a7").replace("var(--accent)", "#c50").replace("var(--hi)", "#15c").replace("var(--muted)", "#888").replace("currentColor", "#222")
open("/tmp/tc_fig.svg", "w").write(real)
subprocess.run(["rsvg-convert", "-b", "white", "-o", "/tmp/tc_fig.png", "/tmp/tc_fig.svg"], check=True)
