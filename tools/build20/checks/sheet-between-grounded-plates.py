#!/usr/bin/env python3
"""Check for content/prairielearn/1-electrostatics/sheet-between-grounded-plates.md (seed 6667).

Loads the PrairieLearn generator exactly as tools/render_question.py does, then recomputes by its own route:
a 1-D finite-volume solve of d/dz(eps dV/dz) = -rho on a grid with V = 0 at both plates and the sheet's charge
deposited on the node at z = d (the scheme is exact for piecewise-linear V), then
  (a) V0 = V(d) read off the grid;  (b) E_z = -dV/dz in each region from the grid;
  (c) the plate charges from rho_s = n . D with n pointing out of each conductor into the gap;
  (d) their sum compared with -rho_s, and the MC option marked correct.
All charges are carried as coefficients of eps0 (eps0 = 1 in the solve).
Prints PASS/FAIL per quantity; exits 1 on any FAIL.  `--fig FILE` writes the page's figure block to FILE.
"""
import importlib.util, random, sys
import numpy as np

SEED = 6667
QDIR = "/home/claude/akakrabz/pl-ece329/questions/electrostatics/sheet-between-grounded-plates"


def load(seed):
    spec = importlib.util.spec_from_file_location("server", QDIR + "/server.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(seed)
    np.random.seed(seed % (2**32 - 1))
    data = {"params": {}, "correct_answers": {}, "variant_seed": seed, "options": {}}
    mod.generate(data)
    return data


fails = 0


def report(name, mine, pl, rtol=0.01, atol=1e-6):
    global fails
    ok = abs(mine - pl) <= atol + rtol * abs(pl)
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'} {name}: mine={mine:.6g} PL={pl:.6g}")


def report_bool(name, ok, detail=""):
    global fails
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'} {name}{': ' + detail if detail else ''}")


data = load(SEED)
p, ca = data["params"], data["correct_answers"]
d, z0, er1, er2, s = p["d"], p["z0"], p["er1"], p["er2"], p["s"]
print(f"seed {SEED}: plates at z=0 and z0={z0} m, sheet {s} eps0 C/m^2 at d={d} m, eps_r1={er1} below, eps_r2={er2} above")

# finite-volume solve: N cells per metre, sheet on a node
N = 400
z = np.linspace(0, z0, N * z0 + 1)
h = z[1] - z[0]
k = int(round(d / h))
assert abs(z[k] - d) < 1e-12
eps_cell = np.where(0.5 * (z[1:] + z[:-1]) < d, er1, er2)          # permittivity of each cell (eps0 = 1)
n = len(z)
A = np.zeros((n, n)); b = np.zeros(n)
A[0, 0] = A[-1, -1] = 1.0                                           # V = 0 on both plates
for i in range(1, n - 1):
    wl, wr = eps_cell[i - 1] / h, eps_cell[i] / h
    A[i, i - 1], A[i, i], A[i, i + 1] = -wl, wl + wr, -wr           # flux balance: D_in - D_out = free charge
b[k] = s
V = np.linalg.solve(A, b)
V0 = V[k]
Ez = -np.diff(V) / h
E1, E2 = Ez[k - 1], Ez[k]
report_bool("E uniform in each region", np.ptp(Ez[:k]) < 1e-9 and np.ptp(Ez[k:]) < 1e-9)
report("V0 [V]", V0, ca["V0"])
report("E1z [V/m]", E1, ca["E1z"])
report("E2z [V/m]", E2, ca["E2z"])
rho_bot = (+1) * er1 * Ez[0]          # n = +z out of the bottom plate
rho_top = (-1) * er2 * Ez[-1]         # n = -z out of the top plate
report("rho_s(0)/eps0", rho_bot, ca["rho_0"])
report("rho_s(z0)/eps0", rho_top, ca["rho_z0"])
print(f"  D jump at the sheet: {er2*E2 - er1*E1:.6g} (should be {s});  sum of plate charges {rho_bot + rho_top:.6g} (should be {-s})")
print(f"  shares: bottom eps_r1/d = {er1/d:.5g}, top eps_r2/(z0-d) = {er2/(z0-d):.5g}; bottom fraction "
      f"{rho_bot/(-s):.4g}, top fraction {rho_top/(-s):.4g}")
report("sum of plate charges /eps0 (= -rho_s)", rho_bot + rho_top, -s)
import re
html = open(QDIR + "/question.html").read()
mc = re.search(r'<pl-multiple-choice answers-name="total".*?</pl-multiple-choice>', html, re.S).group(0)
marked = re.findall(r'<pl-answer correct="true">(.*?)</pl-answer>', mc, re.S)
# my answer: the sum is -rho_s (computed above); the option text must start with $-\rho_s$
report_bool("(d) MC: option marked correct is '-rho_s'", abs((rho_bot + rho_top) + s) < 1e-9 and len(marked) == 1
            and marked[0].strip().startswith("$-\\rho_s$"), marked[0][:40] if marked else "none")
print(f"{'ALL PASS' if fails == 0 else str(fails) + ' FAIL'}")


def figure_html():
    W, H = 640, 300
    FONT = "font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif"
    xa, xb = 90, 560
    X = lambda zz: xa + zz / z0 * (xb - xa)
    yb, sc = 210, 130 / abs(V0)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" style="{FONT};font-size:13px">',
         '<defs><marker id="sgah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
         '<path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>']
    o.append(f'<rect x="{X(0)}" y="40" width="{X(d)-X(0):.1f}" height="200" fill="var(--accent)" fill-opacity="0.08"/>')
    o.append(f'<rect x="{X(d):.1f}" y="40" width="{X(z0)-X(d):.1f}" height="200" fill="var(--accent2)" fill-opacity="0.10"/>')
    o.append(f'<text x="{(X(0)+X(d))/2:.1f}" y="58" text-anchor="middle" fill="currentColor">ε₁ = {er1}ε₀</text>')
    o.append(f'<text x="{(X(d)+X(z0))/2:.1f}" y="58" text-anchor="middle" fill="currentColor">ε₂ = {er2}ε₀</text>')
    for zz in (0, z0):
        o.append(f'<line x1="{X(zz):.1f}" y1="30" x2="{X(zz):.1f}" y2="250" stroke="currentColor" stroke-width="5"/>')
    o.append(f'<line x1="{X(d):.1f}" y1="30" x2="{X(d):.1f}" y2="250" stroke="var(--hi)" stroke-width="2" stroke-dasharray="5 4"/>')
    o.append(f'<text x="{X(d):.1f}" y="22" text-anchor="middle" fill="var(--hi)">sheet ρ_s = {s}ε₀ C/m² at z = {d} m</text>')
    o.append(f'<line x1="40" y1="{yb}" x2="{W-25}" y2="{yb}" stroke="currentColor" stroke-width="1.2" marker-end="url(#sgah)"/>')
    o.append(f'<text x="{W-20}" y="{yb+4}" fill="currentColor" font-style="italic">z</text>')
    o.append(f'<path d="M{X(0):.1f},{yb} L{X(d):.1f},{yb - V0*sc:.1f} L{X(z0):.1f},{yb}" fill="none" stroke="var(--accent)" stroke-width="2.6" stroke-linejoin="round"/>')
    o.append(f'<circle cx="{X(d):.1f}" cy="{yb - V0*sc:.1f}" r="4" fill="var(--accent)"/>')
    o.append(f'<text x="{X(d)+8:.1f}" y="{yb - V0*sc - 6:.1f}" fill="var(--accent)">V₀ = {V0:.4g} V</text>')
    # E arrows
    ya = yb + 22
    def arr(z1, z2, lab):
        o.append(f'<line x1="{X(z1):.1f}" y1="{ya}" x2="{X(z2):.1f}" y2="{ya}" stroke="var(--accent2)" stroke-width="2" marker-end="url(#sgah)"/>')
        o.append(f'<text x="{(X(z1)+X(z2))/2:.1f}" y="{ya+18}" text-anchor="middle" fill="currentColor">{lab}</text>')
    m = lambda v: (f"{v:.4g}" if v >= 0 else f"−{-v:.4g}")
    if E1 < 0:
        arr(d * 0.8, d * 0.2, f"E = {m(E1)} ẑ V/m")
    else:
        arr(d * 0.2, d * 0.8, f"E = {m(E1)} ẑ V/m")
    if E2 > 0:
        arr(d + (z0 - d) * 0.3, d + (z0 - d) * 0.7, f"E = +{m(E2)} ẑ V/m")
    else:
        arr(d + (z0 - d) * 0.7, d + (z0 - d) * 0.3, f"E = {m(E2)} ẑ V/m")
    o.append(f'<text x="{X(0)-6:.1f}" y="{yb-60}" text-anchor="end" fill="currentColor">V = 0</text>')
    o.append(f'<text x="{X(0)-6:.1f}" y="{yb-42}" text-anchor="end" fill="currentColor">{m(rho_bot)}ε₀</text>')
    o.append(f'<text x="{X(z0)+6:.1f}" y="{yb-60}" text-anchor="start" fill="currentColor">V = 0</text>')
    o.append(f'<text x="{X(z0)+6:.1f}" y="{yb-42}" text-anchor="start" fill="currentColor">{m(rho_top)}ε₀</text>')
    o.append(f'<text x="{X(0):.1f}" y="{H-14}" text-anchor="middle" fill="currentColor">z = 0</text>')
    o.append(f'<text x="{X(z0):.1f}" y="{H-14}" text-anchor="middle" fill="currentColor">z = {z0} m</text>')
    o.append("</svg>")
    cap = ("<strong>This variant's \"tent\".</strong> V(z) is a straight line in each charge-free layer, zero at both grounded "
           f"plates and V₀ = {V0:.4g} V at the sheet. E points away from the positive sheet in both layers. The numbers beside the "
           "plates are their induced surface charges (C/m², coefficients of ε₀); they add up to −ρ_s.")
    return '<figure class="ece-fig">\n' + "".join(o) + f"\n<figcaption>{cap}</figcaption>\n</figure>"


if "--fig" in sys.argv:
    open(sys.argv[sys.argv.index("--fig") + 1], "w").write(figure_html() + "\n")
    print("figure written")
sys.exit(1 if fails else 0)
