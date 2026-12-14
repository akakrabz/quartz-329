#!/usr/bin/env python3
"""Check for content/prairielearn/1-electrostatics/conductor-shell-relaxation.md (seed 5606).

Loads the PrairieLearn generator exactly as tools/render_question.py does, then recomputes by its own route:
  (a) surface totals from Gauss's law on a sphere in the metal (enclosed charge zero) and conservation of Q_s;
  (b) E_r outside by numerically integrating the flux of the enclosed charge: E_r = Q_enc / (eps0 * area), with the
      area of the Gaussian sphere computed by quadrature over theta (not 4 pi r^2 typed in);
  (d) tau and t_f by integrating d(rho)/dt = -(sigma/eps) rho numerically (RK4) and locating the 1/e and the
      fraction crossing, compared with eps/sigma and tau ln(1/f);
  MC (b), (c) and the checkbox (e): the options called correct here are compared with the ones marked correct.
Prints PASS/FAIL per quantity; exits 1 on any FAIL.  `--fig FILE` writes the page's figure block to FILE.
"""
import importlib.util, math, random, sys
import numpy as np

SEED = 5606
QDIR = "/home/claude/akakrabz/pl-ece329/questions/electrostatics/conductor-shell-relaxation"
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
a, b, q, Qs, r_out = p["a"], p["b"], p["q"], p["Qs"], p["r_out"]
print(f"seed {SEED}: a={a} cm, b={b} cm, q={q} nC, Q_s={Qs} nC, r={r_out} cm, material: {p['mat']}, "
      f"sigma={p['sigma']} S/m, eps_r={p['er']}, fraction {p['f_txt']}")

# (a) Gauss in the metal: q + Q_inner = 0;  charge conservation: Q_inner + Q_outer = Q_s
Q_inner = 0 - q
Q_outer = Qs - Q_inner
report("Q_in [nC]", Q_inner, ca["Q_in"])
report("Q_out [nC]", Q_outer, ca["Q_out"])

# (b) E outside: flux = Q_enc/eps0 over a sphere whose area is found by quadrature
R = r_out * 1e-2
th = np.linspace(0, math.pi, 20001)
area = 2 * math.pi * R**2 * np.trapezoid(np.sin(th), th)
Q_enc = (q + Q_inner + Q_outer) * 1e-9
E_r = Q_enc / (EPS0 * area)
print(f"  Q_enc(r > b) = {Q_enc*1e9:.4g} nC, sphere area = {area:.6g} m^2, E_r = {E_r:.6g} V/m")
report("E_out [kV/m]", E_r / 1e3, ca["E_out"])
# also the surface densities (for the figure / page)
sig_in = Q_inner * 1e-9 / (4 * math.pi * (a * 1e-2) ** 2)
sig_out = Q_outer * 1e-9 / (4 * math.pi * (b * 1e-2) ** 2)
print(f"  rho_s(inner) = {sig_in*1e9:.5g} nC/m^2, rho_s(outer) = {sig_out*1e9:.5g} nC/m^2")
# shell potential, V(infinity) = 0 (used on the page as a side remark)
V_shell = Q_outer * 1e-9 / (4 * math.pi * EPS0 * b * 1e-2)
print(f"  potential of the shell = {V_shell:.5g} V")

# (d) relaxation by RK4 on d rho / dt = -(sigma/eps) rho, rho(0) = 1
eps = p["er"] * EPS0
k = p["sigma"] / eps
tau_guess = 1 / k
h = tau_guess / 2000
t, y, ts, ys = 0.0, 1.0, [0.0], [1.0]
while y > p["f"] * 0.5:
    f1 = -k * y; f2 = -k * (y + h * f1 / 2); f3 = -k * (y + h * f2 / 2); f4 = -k * (y + h * f3)
    y += h * (f1 + 2 * f2 + 2 * f3 + f4) / 6
    t += h
    ts.append(t); ys.append(y)
ts, ys = np.array(ts), np.array(ys)
lny = np.log(ys)
tau_num = float(np.interp(-1.0, lny[::-1], ts[::-1]))
tf_num = float(np.interp(math.log(p["f"]), lny[::-1], ts[::-1]))
u = p["unit_s"]
print(f"  tau (RK4 1/e crossing) = {tau_num:.6g} s, eps/sigma = {eps/p['sigma']:.6g} s;  t_f = {tf_num:.6g} s, "
      f"ln(1/f) = {math.log(1/p['f']):.5g}")
report("tau [display unit]", tau_num / u, ca["tau"])
report("t_f [display unit]", tf_num / u, ca["t_f"])

# MC (b): field in the metal
metal_pl = [o["key"] for o in p["metal"] if o["correct"] == "true"]
report_bool("(b) field inside the metal", metal_pl == ["zero"], f"mine=zero PL={metal_pl}")
# MC (c): q moved off centre
move_pl = [o["key"] for o in p["move"] if o["correct"] == "true"]
report_bool("(c) what changes", move_pl == ["inner_only"], f"mine=inner_only PL={move_pl}")
# (e) checkbox
mine = {"Ezero": True, "equi": True, "normal": True, "surface": True, "inner_any": True, "tau_e": True, "fast": True,
        "neutral_inner": False, "field_q": False, "Vzero": False, "neutralized": False, "tangent": False, "wire": False,
        "outer_sign": (Q_outer * q > 0)}
for o in p["cb"]:
    report_bool(f"(e) {o['key']}", (o["correct"] == "true") == mine[o["key"]], f"mine={mine[o['key']]} PL={o['correct']}")
print("pool order as generated:", [o["key"] for o in p["cb"]])
print(f"{'ALL PASS' if fails == 0 else str(fails) + ' FAIL'}")


def figure_html():
    m = lambda v: (f"{v:.4g}" if v >= 0 else f"−{-v:.4g}")
    W, H = 700, 370
    cx, cy, s = 200, 185, 16.0               # px per cm
    ra, rb = a * s, b * s
    FONT = "font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif"
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" style="{FONT};font-size:13px">',
         '<defs><marker id="cshah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
         '<path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>']
    # metal ring (filled annulus via even-odd path)
    o.append(f'<path d="M{cx-rb},{cy} a{rb},{rb} 0 1,0 {2*rb},0 a{rb},{rb} 0 1,0 {-2*rb},0 Z M{cx-ra},{cy} a{ra},{ra} 0 1,0 {2*ra},0 '
             f'a{ra},{ra} 0 1,0 {-2*ra},0 Z" fill="var(--muted)" fill-opacity="0.25" fill-rule="evenodd" stroke="currentColor" stroke-width="1.5"/>')
    # charges on the surfaces
    for i in range(12):
        ang = 2 * math.pi * i / 12 + 0.26
        xi, yi = cx + (ra - 7) * math.cos(ang), cy + (ra - 7) * math.sin(ang)
        o.append(f'<text x="{xi:.1f}" y="{yi+4:.1f}" text-anchor="middle" fill="var(--hi)" font-size="13" font-weight="bold">+</text>')
    for i in range(20):
        ang = 2 * math.pi * i / 20
        xo, yo = cx + (rb + 8) * math.cos(ang), cy + (rb + 8) * math.sin(ang)
        o.append(f'<text x="{xo:.1f}" y="{yo+4:.1f}" text-anchor="middle" fill="var(--accent)" font-size="14" font-weight="bold">−</text>')
    # point charge
    o.append(f'<circle cx="{cx}" cy="{cy}" r="9" fill="var(--accent)"/>')
    o.append(f'<line x1="{cx-4.5}" y1="{cy}" x2="{cx+4.5}" y2="{cy}" stroke="var(--light)" stroke-width="2"/>')
    o.append(f'<text x="{cx}" y="{cy+26}" text-anchor="middle" fill="currentColor">q = {m(q)} nC</text>')
    # radii
    o.append(f'<line x1="{cx}" y1="{cy}" x2="{cx+ra*math.cos(-1.0):.1f}" y2="{cy+ra*math.sin(-1.0):.1f}" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>')
    o.append(f'<text x="{cx+0.55*ra*math.cos(-1.0)+10:.1f}" y="{cy+0.55*ra*math.sin(-1.0):.1f}" fill="currentColor">a</text>')
    o.append(f'<line x1="{cx}" y1="{cy}" x2="{cx+rb*math.cos(-2.4):.1f}" y2="{cy+rb*math.sin(-2.4):.1f}" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>')
    o.append(f'<text x="{cx+0.75*rb*math.cos(-2.4)-6:.1f}" y="{cy+0.75*rb*math.sin(-2.4)-4:.1f}" fill="currentColor">b</text>')
    # field arrows outside: inward (E_r < 0)
    for ang in (0.0, math.pi / 2, math.pi, 3 * math.pi / 2):
        r1, r2 = rb + 38, rb + 18
        if E_r > 0:
            r1, r2 = r2, r1
        o.append(f'<line x1="{cx+r1*math.cos(ang):.1f}" y1="{cy+r1*math.sin(ang):.1f}" x2="{cx+r2*math.cos(ang):.1f}" y2="{cy+r2*math.sin(ang):.1f}" '
                 f'stroke="var(--accent2)" stroke-width="2" marker-end="url(#cshah)"/>')
    # legend
    lx = 400
    rows = [("currentColor", f"Shell: a = {a} cm, b = {b} cm, net Q_s = {m(Qs)} nC"),
            ("var(--hi)", f"Inner surface r = a:  Q_inner = −q = +{Q_inner} nC"),
            ("var(--accent)", f"Outer surface r = b:  Q_outer = Q_s + q = {m(Q_outer)} nC"),
            ("currentColor", "In the metal (a &lt; r &lt; b):  E = 0"),
            ("var(--accent2)", f"Outside, r = {r_out} cm:  E_r = {m(E_r/1e3)} kV/m (inward)")]
    for i, (c, t) in enumerate(rows):
        o.append(f'<text x="{lx-15}" y="{90+i*42}" text-anchor="start" fill="{c}">{t}</text>')
    o.append("</svg>")
    cap = ("<strong>This variant's shell.</strong> A Gaussian sphere inside the metal sees E = 0, so the inner surface must carry "
           f"−q = +{Q_inner} nC; the rest of the shell's charge, Q_s + q = {m(Q_outer)} nC, sits uniformly on the outer surface. Outside, the "
           "shell looks like a point charge q + Q_s at the centre, so the field points inward.")
    return '<figure class="ece-fig">\n' + "".join(o) + f"\n<figcaption>{cap}</figcaption>\n</figure>"


if "--fig" in sys.argv:
    open(sys.argv[sys.argv.index("--fig") + 1], "w").write(figure_html() + "\n")
    print("figure written")
sys.exit(1 if fails else 0)
