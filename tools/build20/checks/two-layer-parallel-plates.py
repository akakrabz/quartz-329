#!/usr/bin/env python3
"""Check for content/prairielearn/1-electrostatics/two-layer-parallel-plates.md (seed 3019).

Loads the PrairieLearn generator exactly as tools/render_question.py does, then recomputes by its own route:
  (a) E2 from continuity of D_z across the charge-free interface;
  (b, c) V(z) = -int_0^z E_z dz' by numerical quadrature of the piecewise field;
  (d) rho_s(top) = n . D with n = -z (out of the top conductor);
  (e) C/A = Q/V from (c) and (d), cross-checked by a finite-volume Laplace solve of d/dz(eps dV/dz) = 0 with
      V(0) = 0, V(z0) = Vp, whose plate charge per volt is the capacitance per area;
and confirms that the Laplace solve reproduces the measured field E1.
Prints PASS/FAIL per quantity; exits 1 on any FAIL.  `--fig FILE` writes the page's figure block to FILE.
"""
import importlib.util, random, sys
import numpy as np

SEED = 3019
QDIR = "/home/claude/akakrabz/pl-ece329/questions/electrostatics/two-layer-parallel-plates"
EPS0 = 8.854e-12                      # the value the statement gives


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


data = load(SEED)
p, ca = data["params"], data["correct_answers"]
er1, er2, d, z0, E1 = p["er1"], p["er2"], p["d"], p["z0"], p["E1z"]
print(f"seed {SEED}: eps_r1={er1} (0<z<{d} m), eps_r2={er2} ({d}<z<{z0} m), E1 = {E1} z-hat V/m")

D = er1 * E1                          # D_z / eps0, the same in both slabs
E2 = D / er2
report("E2z [V/m]", E2, ca["E2z"])
Ez = lambda z: np.where(z < d, E1, E2)
zz = np.linspace(0, d, 100001)
Vd = -np.trapezoid(Ez(zz - 1e-15), zz)
zz2 = np.linspace(d, z0, 100001)
Vp = Vd - np.trapezoid(Ez(zz2 + 1e-15), zz2)
report("V(d) [V]", Vd, ca["Vd"])
report("Vp [V]", Vp, ca["Vp"])
rho_top = -1 * er2 * E2               # n = -z
rho_bot = +1 * er1 * E1
report("rho_s(z0)/eps0", rho_top, ca["rho_top"])
print(f"  D_z = {D} eps0 C/m^2 in both slabs; bottom plate {rho_bot} eps0, top plate {rho_top} eps0")
CA = rho_top * EPS0 / Vp
report("C/A [pF/m^2] (Q/V)", CA * 1e12, ca["C_per_A"])

# finite-volume Laplace solve with the computed Vp: does it give back E1, and its charge per volt?
N = 400
z = np.linspace(0, z0, N * z0 + 1)
h = z[1] - z[0]
eps_cell = np.where(0.5 * (z[1:] + z[:-1]) < d, er1, er2)
n = len(z)
A = np.zeros((n, n)); b = np.zeros(n)
A[0, 0] = A[-1, -1] = 1.0
b[-1] = Vp
for i in range(1, n - 1):
    wl, wr = eps_cell[i - 1] / h, eps_cell[i] / h
    A[i, i - 1], A[i, i], A[i, i + 1] = -wl, wl + wr, -wr
V = np.linalg.solve(A, b)
Ez_fv = -np.diff(V) / h
report("E1z reproduced by the Laplace solve [V/m]", Ez_fv[0], E1)
CA_fv = (-er2 * Ez_fv[-1]) * EPS0 / Vp
report("C/A [pF/m^2] (Laplace solve)", CA_fv * 1e12, ca["C_per_A"])
CA_series = EPS0 / (d / er1 + (z0 - d) / er2)
print(f"  series formula eps0/(d/er1 + (z0-d)/er2) = {CA_series*1e12:.6g} pF/m^2;  denominator = {d/er1 + (z0-d)/er2:.6g} m")
print(f"  (the generator uses eps0 = 8.8541878128e-12; the statement gives 8.854e-12: difference {abs(8.8541878128e-12/EPS0-1)*100:.4f}%)")
print(f"{'ALL PASS' if fails == 0 else str(fails) + ' FAIL'}")


def figure_html():
    W, H = 640, 290
    FONT = "font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif"
    xa, xb = 110, 540
    X = lambda q: xa + q / z0 * (xb - xa)
    yb, sc = 225, 165 / Vp
    m = lambda v: (f"{v:.4g}" if v >= 0 else f"−{-v:.4g}")
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" style="{FONT};font-size:13px">',
         '<defs><marker id="tlah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
         '<path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>']
    o.append(f'<rect x="{X(0)}" y="30" width="{X(d)-X(0):.1f}" height="215" fill="var(--accent)" fill-opacity="0.08"/>')
    o.append(f'<rect x="{X(d):.1f}" y="30" width="{X(z0)-X(d):.1f}" height="215" fill="var(--accent2)" fill-opacity="0.10"/>')
    o.append(f'<text x="{(X(0)+X(d))/2:.1f}" y="22" text-anchor="middle" fill="currentColor">ε₁ = {er1}ε₀</text>')
    o.append(f'<text x="{(X(d)+X(z0))/2:.1f}" y="22" text-anchor="middle" fill="currentColor">ε₂ = {er2}ε₀</text>')
    for q in (0, z0):
        o.append(f'<line x1="{X(q):.1f}" y1="30" x2="{X(q):.1f}" y2="250" stroke="currentColor" stroke-width="5"/>')
    o.append(f'<line x1="{X(d):.1f}" y1="30" x2="{X(d):.1f}" y2="250" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="4 4"/>')
    o.append(f'<line x1="50" y1="{yb}" x2="{W-25}" y2="{yb}" stroke="currentColor" stroke-width="1.2" marker-end="url(#tlah)"/>')
    o.append(f'<text x="{W-20}" y="{yb+4}" fill="currentColor" font-style="italic">z</text>')
    o.append(f'<path d="M{X(0):.1f},{yb} L{X(d):.1f},{yb - Vd*sc:.1f} L{X(z0):.1f},{yb - Vp*sc:.1f}" fill="none" stroke="var(--accent)" stroke-width="2.6" stroke-linejoin="round"/>')
    o.append(f'<circle cx="{X(d):.1f}" cy="{yb - Vd*sc:.1f}" r="4" fill="var(--accent)"/>')
    o.append(f'<text x="{X(d)+8:.1f}" y="{yb - Vd*sc + 18:.1f}" fill="var(--accent)">V(d) = {m(Vd)} V</text>')
    o.append(f'<text x="{X(z0)-8:.1f}" y="{yb - Vp*sc - 8:.1f}" text-anchor="end" fill="var(--accent)">Vₚ = {m(Vp)} V</text>')
    # E arrows (pointing -z)
    ya = 70
    for (z1, z2, lab) in ((d * 0.75, d * 0.25, f"E₁ = {m(E1)} ẑ"), (d + (z0 - d) * 0.65, d + (z0 - d) * 0.35, f"E₂ = {m(E2)} ẑ V/m")):
        if E1 > 0:
            z1, z2 = z2, z1
        o.append(f'<line x1="{X(z1):.1f}" y1="{ya}" x2="{X(z2):.1f}" y2="{ya}" stroke="var(--accent2)" stroke-width="2" marker-end="url(#tlah)"/>')
        o.append(f'<text x="{(X(z1)+X(z2))/2:.1f}" y="{ya-8}" text-anchor="middle" fill="currentColor">{lab}</text>')
    o.append(f'<text x="{X(0)-8:.1f}" y="120" text-anchor="end" fill="currentColor">V = 0</text>')
    o.append(f'<text x="{X(0)-8:.1f}" y="138" text-anchor="end" fill="currentColor">ρ_s = {m(rho_bot)}ε₀</text>')
    o.append(f'<text x="{X(z0)+8:.1f}" y="120" text-anchor="start" fill="currentColor">V = Vₚ</text>')
    o.append(f'<text x="{X(z0)+8:.1f}" y="138" text-anchor="start" fill="currentColor">ρ_s = {m(rho_top)}ε₀</text>')
    o.append(f'<text x="{X(0):.1f}" y="{H-14}" text-anchor="middle" fill="currentColor">z = 0</text>')
    o.append(f'<text x="{X(d):.1f}" y="{H-14}" text-anchor="middle" fill="currentColor">d = {d} m</text>')
    o.append(f'<text x="{X(z0):.1f}" y="{H-14}" text-anchor="middle" fill="currentColor">z₀ = {z0} m</text>')
    o.append("</svg>")
    cap = ("<strong>This variant's two slabs.</strong> D_z is the same in both layers, so the field is weaker in the "
           "higher-ε layer and V(z) is steeper in the lower one. Both fields point down (−ẑ), from the high top plate to the "
           "grounded bottom plate; the plate charges are equal and opposite (coefficients of ε₀, in C/m²).")
    return '<figure class="ece-fig">\n' + "".join(o) + f"\n<figcaption>{cap}</figcaption>\n</figure>"


if "--fig" in sys.argv:
    open(sys.argv[sys.argv.index("--fig") + 1], "w").write(figure_html() + "\n")
    print("figure written")
sys.exit(1 if fails else 0)
