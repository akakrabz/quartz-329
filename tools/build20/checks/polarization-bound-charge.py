#!/usr/bin/env python3
"""Check for content/prairielearn/1-electrostatics/polarization-bound-charge.md (seed 545).

Loads the PrairieLearn generator exactly as tools/render_question.py does, then recomputes by its own route:
  P(x) is rebuilt from the printed profile and constants (family, P0, alpha, d);
  (a) rho_b = -dP/dx by a central finite difference at x1;
  (b) rho_sb = P . n_out on each face (n = -x at x = 0, +x at x = d);
  (c) the total bound charge per unit area: face charges + numerical integral of rho_b (should be 0);
  (d) E_x(x1) by Gauss's law for eps0 E, integrated from the field-free region left of the slab:
      eps0 E_x(x1) = rho_sb(0) + int_0^x1 rho_b dx   (numerical quadrature of the finite-difference rho_b);
  (e) every statement judged here (static ones by the physics, variant ones from the numbers).
Prints PASS/FAIL per quantity; exits 1 on any FAIL.  `--fig FILE` writes the page's figure block to FILE.
"""
import importlib.util, math, random, sys
import numpy as np

SEED = 545
QDIR = "/home/claude/akakrabz/pl-ece329/questions/electrostatics/polarization-bound-charge"
EPS0 = 8.854e-12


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
fam, P0, al, d, x1 = p["family"], p["P0"], p["alpha"], p["d"] * 1e-3, p["x1"] * 1e-3      # SI lengths
P0 *= 1e-6                                                                                 # C/m^2
print(f"seed {SEED}: family={fam}, P0={p['P0']} uC/m^2, alpha={al}, d={p['d']} mm, x1={p['x1']} mm")
if fam == "lin":
    P = lambda x: P0 * (1 + al * x / d)
elif fam == "quad":
    P = lambda x: P0 * (x / d) ** 2
else:
    P = lambda x: P0 * (1 - (x / d) ** 2)

h = d * 1e-5
rho_b = lambda x: -(P(x + h) - P(x - h)) / (2 * h)                  # C/m^3
rb1 = rho_b(x1)
report("rho_b(x1) [mC/m^3]", rb1 * 1e3, ca["rho_b"])
rs0, rsd = P(0.0) * (-1), P(d) * (+1)
report("rho_sb(0) [uC/m^2]", rs0 * 1e6, ca["rho_s0"], atol=1e-4)
report("rho_sb(d) [uC/m^2]", rsd * 1e6, ca["rho_sd"], atol=1e-4)
print(f"  P(0) = {P(0)*1e6:.4g}, P(x1) = {P(x1)*1e6:.4g}, P(d) = {P(d)*1e6:.4g} uC/m^2")

xs = np.linspace(h, d - h, 20001)
vol = float(np.trapezoid(rho_b(xs), xs)) + rho_b(h) * h + rho_b(d - h) * h
total = rs0 + rsd + vol
print(f"  faces {(rs0+rsd)*1e6:.5g} uC/m^2, volume {vol*1e6:.5g} uC/m^2, total {total*1e6:.3g} uC/m^2")
tot_pl = [c["text"][:4] for c in p["tot_choices"] if c["correct"] == "true"]
report_bool("(c) total bound charge is zero", abs(total) < 1e-6 * abs(P0) and tot_pl == ["Zero"], f"PL marks {tot_pl}")

xg = np.linspace(h, x1, 20001)
eps0E = rs0 + float(np.trapezoid(rho_b(xg), xg)) + rho_b(h) * h
Ex = eps0E / EPS0
report("E_x(x1) [kV/m]", Ex / 1e3, ca["Ex"])
# E just outside on the right should be zero: eps0 E(d+) = eps0 E(d-) + rho_sb(d)
eps0E_dminus = rs0 + vol
print(f"  eps0 E(d+) = {(eps0E_dminus + rsd)*1e6:.3g} uC/m^2 (zero: no field outside on the right)")

# (e)
grid = np.linspace(0.05 * d, 0.95 * d, 7)
rb_vals = rho_b(grid)
mine = {"divD": True, "gaussE": True, "uniformP": True, "increasing": True, "Ddef": True, "pillbox": True,
        "Ezero": False, "linear": False, "Pzero": False, "Econst": False, "outside": False,
        "facescancel": abs(rs0 + rsd) < 1e-12,
        "uniformrho": bool(np.ptp(rb_vals) < 1e-6 * np.max(np.abs(rb_vals))),
        "face0": abs(rs0) < 1e-12}
for o in p["pool"]:
    report_bool(f"(e) {o['id']}", (o["correct"] == "true") == mine[o["id"]], f"mine={mine[o['id']]} PL={o['correct']}")
print(f"{'ALL PASS' if fails == 0 else str(fails) + ' FAIL'}")


def figure_html():
    W, H = 640, 380
    FONT = "font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif"
    x0, x1p = 150, 450                                # slab from x=0 to x=d in px
    X = lambda x: x0 + x / d * (x1p - x0)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" style="{FONT};font-size:13px">',
         '<defs><marker id="pbah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
         '<path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>']
    o.append(f'<rect x="{x0}" y="30" width="{x1p-x0}" height="{H-70}" fill="var(--accent2)" fill-opacity="0.10"/>')
    o.append(f'<text x="{(x0+x1p)/2}" y="22" text-anchor="middle" fill="currentColor">electret slab, ρ_b = +{rb1*1e3:.4g} mC/m³ throughout</text>')
    # face charges
    o.append(f'<line x1="{x0}" y1="30" x2="{x0}" y2="{H-40}" stroke="var(--accent)" stroke-width="3"/>')
    o.append(f'<line x1="{x1p}" y1="30" x2="{x1p}" y2="{H-40}" stroke="var(--hi)" stroke-width="3"/>')
    o.append(f'<text x="{x0-8}" y="{H-12}" text-anchor="end" fill="var(--accent)">ρ_sb(0) = −{-rs0*1e6:.4g} µC/m²</text>')
    o.append(f'<text x="{x1p+8}" y="{H-12}" text-anchor="start" fill="var(--hi)">ρ_sb(d) = +{rsd*1e6:.4g} µC/m²</text>')
    # panel P_x
    y0, sc = 150, 95 / max(abs(P(0)), abs(P(d)))
    o.append(f'<line x1="40" y1="{y0}" x2="{W-30}" y2="{y0}" stroke="currentColor" stroke-width="1.2" marker-end="url(#pbah)"/>')
    o.append(f'<text x="{W-24}" y="{y0+4}" fill="currentColor" font-style="italic">x</text>')
    o.append(f'<path d="M40,{y0} L{x0},{y0} L{x0},{y0-P(0)*sc:.1f} L{x1p},{y0-P(d)*sc:.1f} L{x1p},{y0} L{W-40},{y0}" fill="none" stroke="var(--accent2)" stroke-width="2.4" stroke-linejoin="round"/>')
    o.append(f'<text x="{x0+6}" y="{y0-P(0)*sc-8:.1f}" fill="var(--accent2)">Pₓ: {P(0)*1e6:.4g} → {P(d)*1e6:.4g} µC/m²</text>')
    o.append(f'<text x="45" y="{y0-8}" fill="var(--muted)">P = 0</text>')
    o.append(f'<text x="{W-45}" y="{y0-8}" text-anchor="end" fill="var(--muted)">P = 0</text>')
    # panel E_x = -P/eps0 inside, 0 outside
    y1, se = 235, 70 / max(abs(P(0)), abs(P(d)))
    o.append(f'<line x1="40" y1="{y1}" x2="{W-30}" y2="{y1}" stroke="currentColor" stroke-width="1.2" marker-end="url(#pbah)"/>')
    o.append(f'<text x="{W-24}" y="{y1+4}" fill="currentColor" font-style="italic">x</text>')
    o.append(f'<path d="M40,{y1} L{x0},{y1} L{x0},{y1+P(0)*se:.1f} L{x1p},{y1+P(d)*se:.1f} L{x1p},{y1} L{W-40},{y1}" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"/>')
    o.append(f'<circle cx="{X(x1):.1f}" cy="{y1+P(x1)*se:.1f}" r="4" fill="var(--hi)"/>')
    o.append(f'<text x="{X(x1):.1f}" y="{y1+max(P(0),P(d))*se+24:.1f}" text-anchor="middle" fill="currentColor">Eₓ(x₁) = −P(x₁)/ε₀ = −{-Ex/1e3:.4g} kV/m (at the dot)</text>')
    o.append(f'<text x="45" y="{y1-8}" fill="var(--muted)">E = 0</text>')
    o.append(f'<text x="{W-45}" y="{y1-8}" text-anchor="end" fill="var(--muted)">E = 0</text>')
    o.append(f'<text x="{x0-6}" y="{y0+16}" text-anchor="end" fill="currentColor">0</text>')
    o.append(f'<text x="{x1p+6}" y="{y0+16}" text-anchor="start" fill="currentColor">d = {d*1e3:g} mm</text>')
    o.append("</svg>")
    cap = ("<strong>This variant's slab.</strong> Top: Pₓ falls linearly across the slab, so ρ_b = −dPₓ/dx is positive and uniform. "
           "The faces carry P·n̂ with the outward normal: negative on the left, positive on the right. Bottom: D = 0 everywhere, so "
           "inside E = −P/ε₀ (a mirror image of P) and outside E = 0.")
    return '<figure class="ece-fig">\n' + "".join(o) + f"\n<figcaption>{cap}</figcaption>\n</figure>"


if "--fig" in sys.argv:
    open(sys.argv[sys.argv.index("--fig") + 1], "w").write(figure_html() + "\n")
    print("figure written")
sys.exit(1 if fails else 0)
