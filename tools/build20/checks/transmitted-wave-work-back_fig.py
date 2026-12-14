"""Figure for content/prairielearn/6-midterm-3/transmitted-wave-work-back.md: the interface and the three waves.
Prints the <figure> block (no blank lines) and writes a PNG preview with real colours to /tmp."""
import subprocess

W, H = 640, 250
x0 = 320
parts = []
A = parts.append
A(f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg" role="img" style="font-family:system-ui,sans-serif;font-size:14px">')
A('<defs><marker id="twah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>')
A(f'<rect x="40" y="30" width="{x0-40}" height="170" fill="var(--accent2)" fill-opacity="0.12" stroke="none"/>')
A(f'<line x1="{x0}" y1="24" x2="{x0}" y2="206" stroke="currentColor" stroke-width="2"/>')
A(f'<text x="{x0}" y="18" text-anchor="middle" fill="currentColor">z = 0</text>')
A(f'<line x1="40" y1="225" x2="600" y2="225" stroke="var(--muted)" stroke-width="1.2" marker-end="url(#twah)"/>')
A('<text x="606" y="229" fill="currentColor" font-style="italic">z</text>')
A('<text x="180" y="50" text-anchor="middle" fill="currentColor">dielectric, z &lt; 0</text>')
A('<text x="180" y="68" text-anchor="middle" fill="var(--muted)" style="font-size:12px">μ = μ₀, ε unknown</text>')
A('<text x="470" y="50" text-anchor="middle" fill="currentColor">free space, z &gt; 0</text>')
A('<text x="470" y="68" text-anchor="middle" fill="var(--muted)" style="font-size:12px">η₀ = 120π Ω</text>')
# incident: from the right going left
A(f'<line x1="560" y1="110" x2="{x0+12}" y2="110" stroke="var(--hi)" stroke-width="2.4" marker-end="url(#twah)"/>')
A('<text x="470" y="102" text-anchor="middle" fill="var(--hi)">incident, toward −z</text>')
A(f'<line x1="{x0+12}" y1="160" x2="560" y2="160" stroke="var(--accent)" stroke-width="2.4" marker-end="url(#twah)"/>')
A('<text x="470" y="185" text-anchor="middle" fill="var(--accent)">reflected, toward +z</text>')
A(f'<line x1="{x0-12}" y1="135" x2="70" y2="135" stroke="var(--accent2)" stroke-width="2.4" marker-end="url(#twah)"/>')
A('<text x="180" y="127" text-anchor="middle" fill="var(--accent2)">transmitted (measured)</text>')
A('<text x="180" y="160" text-anchor="middle" fill="var(--accent2)" style="font-size:12px">ŷ 40 e<tspan dy="-6" style="font-size:10px">+j10z</tspan><tspan dy="6"> V/m</tspan></text>')
A('</svg>')
svg = "".join(parts)
cap = ("<figcaption><strong>The geometry of this variant (seed 949).</strong> The wave arrives from the free-space side (right) "
       "and travels toward −z. Only the transmitted wave on the left is given; the incident and reflected waves on the right "
       "are what the question asks you to rebuild.</figcaption>")
block = '<figure class="ece-fig">\n' + svg + "\n" + cap + "\n</figure>"
print(block)
real = svg.replace("var(--accent2)", "#2a7").replace("var(--accent)", "#c50").replace("var(--hi)", "#15c").replace("var(--muted)", "#888").replace("currentColor", "#222")
open("/tmp/tw_fig.svg", "w").write(real)
subprocess.run(["rsvg-convert", "-b", "white", "-o", "/tmp/tw_fig.png", "/tmp/tw_fig.svg"], check=True)
