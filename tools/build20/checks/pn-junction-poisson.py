#!/usr/bin/env python3
"""Check for content/prairielearn/1-electrostatics/pn-junction-poisson.md (seed 9371).

Loads the PrairieLearn generator exactly as tools/render_question.py does, then recomputes every answer
by its own route:
  (a) the other width from charge per unit area: e Na Wp = e Nd Wn;
  (b) |E|max by integrating rho/eps numerically across the depletion region (midpoint rule, cell by cell);
  (c) V_bi by integrating -E_x numerically a second time, and cross-checked with e(Na Wp^2 + Nd Wn^2)/(2 eps);
  (b, d) the position of the peak and the sign of E_x read off the numerical profile;
  (e) every statement of the checkbox pool judged here (static ones by the physics, the variant one from the widths;
      curvature claims from the numerical V'').
Prints PASS/FAIL per quantity; exits 1 on any FAIL.  `--fig FILE` writes the page's figure block to FILE.
"""
import importlib.util, math, random, sys
import numpy as np

SEED = 9371
QDIR = "/home/claude/akakrabz/pl-ece329/questions/electrostatics/pn-junction-poisson"
RTOL, ATOL = 0.01, 1e-6
EPS0, E_CH = 8.854e-12, 1.602e-19
EPS = 11.7 * EPS0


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


def report(name, mine, pl, rtol=RTOL, atol=ATOL):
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
Na, Nd = p["Na"] * 1e6, p["Nd"] * 1e6                  # m^-3
p_left = p["p_left"]
print(f"seed {SEED}: Na={p['Na']:.3g} cm^-3, Nd={p['Nd']:.3g} cm^-3, p side {'x<0' if p_left else 'x>0'}, "
      f"given W{p['given']} = {p['W_given_nm']} nm")

# (a) charge per unit area balance
if p["given"] == "p":
    Wp = p["W_given_nm"] * 1e-9
    Wn = Na * Wp / Nd
    W_other = Wn
else:
    Wn = p["W_given_nm"] * 1e-9
    Wp = Nd * Wn / Na
    W_other = Wp
print(f"  sigma per side = e Na Wp = {E_CH*Na*Wp:.5g} C/m^2;  Wp = {Wp*1e9:.5g} nm, Wn = {Wn*1e9:.5g} nm, total {(Wp+Wn)*1e9:.5g} nm")
print(f"  rho_p = {-E_CH*Na:.5g} C/m^3, rho_n = {E_CH*Nd:.5g} C/m^3")
report("W_other [nm]", W_other * 1e9, ca["W_other"])

# numerical profile in the variant's orientation
if p_left:            # p on x<0, n on x>0
    xl, xr = -Wp, Wn
    rho = lambda x: np.where(x < 0, -E_CH * Na, E_CH * Nd)
else:                 # n on x<0, p on x>0
    xl, xr = -Wn, Wp
    rho = lambda x: np.where(x < 0, E_CH * Nd, -E_CH * Na)
n = 200000
x = np.concatenate([np.linspace(xl, 0, n + 1), np.linspace(0, xr, n + 1)[1:]])
mid = 0.5 * (x[1:] + x[:-1])                              # the step sits on a node: midpoint rule is exact
Ex = np.concatenate([[0.0], np.cumsum(rho(mid) * np.diff(x))]) / EPS
V = -np.concatenate([[0.0], np.cumsum(0.5 * (Ex[1:] + Ex[:-1]) * np.diff(x))])
report_bool("E_x returns to zero at the far edge", abs(Ex[-1]) < 1e-6 * np.abs(Ex).max(), f"E(end)={Ex[-1]:.3g}")
imax = int(np.argmax(np.abs(Ex)))
Emax = abs(Ex[imax])
report("Emax [MV/m]", Emax / 1e6, ca["Emax"])
Vn_minus_Vp = (V[-1] - V[0]) if p_left else (V[0] - V[-1])
report("Vbi [V] (numerical)", Vn_minus_Vp, ca["Vbi"])
Vbi_formula = E_CH * (Na * Wp**2 + Nd * Wn**2) / (2 * EPS)
report("Vbi [V] (two parabolas)", Vbi_formula, ca["Vbi"])
print(f"  Vbi = {Vbi_formula:.6g} V; p-layer share e Na Wp^2/2eps = {E_CH*Na*Wp**2/(2*EPS):.5g} V, "
      f"n-layer share e Nd Wn^2/2eps = {E_CH*Nd*Wn**2/(2*EPS):.5g} V")

# (b) where: peak at x = 0
where_mine = "junction" if imax == n else "elsewhere"
where_pl = [o["key"] for o in p["loc"] if o["correct"] == "true"]
report_bool("(b) where |E| peaks", where_pl == [where_mine], f"mine={where_mine} PL={where_pl}")

# (d) direction from the sign of E_x (same sign throughout?)
inner = Ex[1:-1]
sgn = np.sign(inner[np.abs(inner) > 1e-9 * Emax])
one_sign = np.all(sgn == sgn[0])
dir_mine = ("plus" if sgn[0] > 0 else "minus") if one_sign else "changes"
dir_pl = [o["key"] for o in p["dirs"] if o["correct"] == "true"]
report_bool("(d) direction of E", dir_pl == [dir_mine], f"mine={dir_mine} PL={dir_pl}")

# (e) checkbox pool
d2V = np.gradient(np.gradient(V, x), x)
n_side = (x < 0) if not p_left else (x > 0)
p_side = ~n_side
mid_n = n_side & (np.abs(x) > 0.1 * min(Wp, Wn)) & (np.abs(x) < 0.9 * (Wn))
mid_p = p_side & (np.abs(x) > 0.1 * min(Wp, Wn)) & (np.abs(x) < 0.9 * (Wp))
# monotonic rise from the p edge to the n edge
V_from_p = V if not p_left else V          # V array runs left -> right
rise = np.diff(V) * (1 if p_left else -1)  # p->n direction is left->right if p_left
mine = {
    "poisson": True,                         # rho != 0 in the layers
    "parab": True,                           # constant rho -> quadratic
    "Econt": True,                           # no surface charge at x = 0
    "neutralE": True,                        # equal and opposite layers
    "concave_n": bool(np.all(d2V[mid_n] < 0)),
    "lighter": True,                         # Na Wp = Nd Wn
    "area": True,                            # V_bi = int |E| dx
    "mono": bool(np.all(rise >= -1e-12)),
    "linear": False,
    "Ejump": False,
    "concave_p": bool(np.all(d2V[mid_p] < 0)),
    "heavier": False,
    "Vequal": abs(Vn_minus_Vp) < 1e-9,
    "nwider": Wn > Wp,
}
for o in p["cb"]:
    report_bool(f"(e) {o['key']}", (o["correct"] == "true") == mine[o["key"]],
                f"mine={mine[o['key']]} PL={o['correct']}")

print("pool order as generated:", [o["key"] for o in p["cb"]])
print(f"{'ALL PASS' if fails == 0 else str(fails) + ' FAIL'}")


# ------------------------------------------------------------------ figure
def figure_html():
    W, H = 640, 410
    x0, x1 = 70, 600                      # plot span in px for x in [-1.25*Wn_left ... ]
    left, right = (-Wn, Wp) if not p_left else (-Wp, Wn)
    span_l, span_r = left * 1.35, right * 1.35
    X = lambda xx: x0 + (xx - span_l) / (span_r - span_l) * (x1 - x0)
    FONT = "font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif"
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
           f'style="{FONT};font-size:13px">',
           '<defs><marker id="pnah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" '
           'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>']
    # shaded layers
    out.append(f'<rect x="{X(left):.1f}" y="30" width="{X(0)-X(left):.1f}" height="{H-60}" fill="var(--accent)" fill-opacity="0.10"/>')
    out.append(f'<rect x="{X(0):.1f}" y="30" width="{X(right)-X(0):.1f}" height="{H-60}" fill="var(--hi)" fill-opacity="0.10"/>')
    out.append(f'<text x="{X(0)-10:.1f}" y="22" text-anchor="end" fill="var(--accent)">n layer: donors, ρ &gt; 0, Wₙ = {Wn*1e9:.4g} nm</text>')
    out.append(f'<text x="{W-5}" y="22" text-anchor="end" fill="var(--hi)">p layer: ρ &lt; 0, Wₚ = {Wp*1e9:.4g} nm</text>')
    out.append(f'<text x="{x0+10}" y="{H-12}" text-anchor="start" fill="var(--muted)">neutral n (E = 0)</text>')
    out.append(f'<text x="{x1-10}" y="{H-12}" text-anchor="end" fill="var(--muted)">neutral p (E = 0)</text>')
    # panel 1: E_x
    yE0, sE = 170, 120 / Emax
    out.append(f'<line x1="{x0}" y1="{yE0}" x2="{x1+15}" y2="{yE0}" stroke="currentColor" stroke-width="1.2" marker-end="url(#pnah)"/>')
    out.append(f'<text x="{x1+20}" y="{yE0+4}" text-anchor="start" fill="currentColor" font-style="italic">x</text>')
    out.append(f'<line x1="{X(0):.1f}" y1="40" x2="{X(0):.1f}" y2="{H-30}" stroke="currentColor" stroke-width="1" opacity="0.5"/>')
    out.append(f'<text x="{X(0)-6:.1f}" y="48" text-anchor="end" fill="currentColor">Eₓ</text>')
    pts = [(span_l, 0), (left, 0), (0, Ex[n]), (right, 0), (span_r, 0)]
    d = " ".join(f"{'M' if i == 0 else 'L'}{X(a):.1f},{yE0 - b*sE:.1f}" for i, (a, b) in enumerate(pts))
    out.append(f'<path d="{d}" fill="none" stroke="var(--accent)" stroke-width="2.4" stroke-linejoin="round"/>')
    out.append(f'<text x="{X(0)+8:.1f}" y="{yE0 - Ex[n]*sE + 4:.1f}" text-anchor="start" fill="currentColor">'
               f'+{Ex[n]/1e6:.4g} MV/m at x = 0</text>')
    out.append(f'<text x="{X(left):.1f}" y="{yE0+16}" text-anchor="middle" fill="currentColor">−{Wn*1e9:.4g}</text>')
    out.append(f'<text x="{X(right):.1f}" y="{yE0+16}" text-anchor="middle" fill="currentColor">+{Wp*1e9:.4g} nm</text>')
    # panel 2: V with V(p edge) = 0
    Vp_edge = V[-1] if not p_left else V[0]
    yV0, sV = 330, 110 / Vn_minus_Vp
    out.append(f'<line x1="{x0}" y1="{yV0}" x2="{x1+15}" y2="{yV0}" stroke="currentColor" stroke-width="1.2" marker-end="url(#pnah)"/>')
    out.append(f'<text x="{x1+20}" y="{yV0+4}" text-anchor="start" fill="currentColor" font-style="italic">x</text>')
    out.append(f'<text x="{X(0)-6:.1f}" y="{yV0-122}" text-anchor="end" fill="currentColor">V</text>')
    idx = np.linspace(0, len(x) - 1, 161).astype(int)
    seg = [(span_l, V[0] - Vp_edge)] + [(x[i], V[i] - Vp_edge) for i in idx] + [(span_r, V[-1] - Vp_edge)]
    d = " ".join(f"{'M' if i == 0 else 'L'}{X(a):.1f},{yV0 - b*sV:.1f}" for i, (a, b) in enumerate(seg))
    out.append(f'<path d="{d}" fill="none" stroke="var(--accent2)" stroke-width="2.4" stroke-linejoin="round"/>')
    out.append(f'<text x="{x0+10}" y="{yV0 - Vn_minus_Vp*sV - 8:.1f}" text-anchor="start" fill="currentColor">'
               f'V = {Vn_minus_Vp:.4g} V: the n side is high</text>')
    out.append(f'<text x="{x1-10}" y="{yV0 + 18}" text-anchor="end" fill="currentColor">V = 0 on the p side (reference)</text>')
    out.append(f'<text x="{X(left)+4:.1f}" y="{yV0 - 0.55*Vn_minus_Vp*sV:.1f}" text-anchor="end" fill="var(--muted)" font-size="12">dome (ρ &gt; 0)</text>')
    out.append(f'<text x="{X(right*0.55):.1f}" y="{yV0 - 0.30*Vn_minus_Vp*sV:.1f}" text-anchor="start" fill="var(--muted)" font-size="12">bowl (ρ &lt; 0)</text>')
    out.append("</svg>")
    cap = ("<strong>This variant's junction, to scale.</strong> Top: Eₓ(x) is a triangle, zero at both outer edges and "
           "largest at the junction, and positive everywhere (along +x̂, from the n side to the p side). Bottom: V(x) with the "
           "p side as reference; a dome in the n layer (ρ &gt; 0), a bowl in the p layer (ρ &lt; 0). The step is the "
           "built-in potential, and most of it sits in the wider, lightly doped n layer.")
    return '<figure class="ece-fig">\n' + "".join(out) + f"\n<figcaption>{cap}</figcaption>\n</figure>"


if "--fig" in sys.argv:
    open(sys.argv[sys.argv.index("--fig") + 1], "w").write(figure_html() + "\n")
    print("figure written")
sys.exit(1 if fails else 0)
