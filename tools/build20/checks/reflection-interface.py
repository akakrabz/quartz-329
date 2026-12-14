#!/usr/bin/env python3
"""Check for content/prairielearn/3-waves/reflection-interface.md (seed 6546).

Loads the PrairieLearn generator exactly as tools/render_question.py does. Then solves the interface by its
own route: the two unknown phasor amplitudes (reflected and transmitted E at y = 0) come from a 2x2 linear
solve of the boundary conditions (tangential E and tangential H continuous, each H built as u x E / eta with
numpy vectors), not from the Gamma formula. Powers from 1/2 Re{E x H*}; the mirror case from the same solve
with region 2's field forced to zero, then J_s = n x H. Every statement of the pool gets its own test.
Prints PASS/FAIL per quantity.
"""
import importlib.util
import math
import random
import sys

import numpy as np

sys.dont_write_bytecode = True
SEED = 6546
QDIR = "/home/claude/akakrabz/pl-ece329/questions/waves/reflection-interface"
fails = 0


def load(seed):
    spec = importlib.util.spec_from_file_location("server", QDIR + "/server.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(seed)
    np.random.seed(seed % (2**32 - 1))
    data = {"params": {}, "correct_answers": {}, "variant_seed": seed, "options": {}}
    mod.generate(data)
    return data


def report(label, ok, detail=""):
    global fails
    print(("PASS" if ok else "FAIL"), label, detail)
    if not ok:
        fails += 1


def num_check(key, mine, unit=""):
    pl = ca[key]
    ok = abs(mine - pl) <= max(0.01 * abs(pl), 1e-4)
    report(f"{key:5s}", ok, f"mine = {mine:.6g} {unit}   PL = {pl:.6g}")


def mc_check(label, choices, my_correct_ids):
    marked = sorted(c["id"] for c in choices if c["correct"] == "true")
    report(label, marked == sorted(my_correct_ids), f"mine = {sorted(my_correct_ids)}   PL = {marked}")


data = load(SEED)
p, ca = data["params"], data["correct_answers"]
X, Y, Z = np.eye(3)
ETA0 = 120 * math.pi

report("statement", (p["w"], p["a"], p["s1"], p["sig"], p["E0"], p["er1"], p["mr1"], p["er2"], p["mr2"]) == ("y", "x", 1, 1, 12, 9, 1, 6.25, 1),
       "region 1 y > 0 (eps_r 9), region 2 y < 0 (eps_r 6.25), E_i = 12 cos(wt + beta1 y) x V/m")
eta1 = ETA0 * math.sqrt(1 / 9)
eta2 = ETA0 * math.sqrt(1 / 6.25)
E0 = 12.0
ui, ur = -Y, +Y                       # incident toward -y (cos(wt + beta y)), reflected toward +y, transmitted toward -y


def solve(eta2_val):
    """Unknowns r, t (x components at y = 0). Tangential E: 12 + r = t.  Tangential H (z comp): Hi + Hr = Ht."""
    hi = np.cross(ui, X)[2] / eta1
    hr = np.cross(ur, X)[2] / eta1
    if eta2_val == 0:                 # perfect conductor: no field in region 2, E_tan = 0 at the wall
        return -E0, 0.0
    ht = np.cross(ui, X)[2] / eta2_val
    M = np.array([[1.0, -1.0], [hr, -ht]])
    rhs = np.array([-E0, -hi * E0])
    r, t = np.linalg.solve(M, rhs)
    return r, t


r, t = solve(eta2)
num_check("Gam", r / E0)
num_check("tau", t / E0)
num_check("Er", r, "V/m")
num_check("Et", t, "V/m")
Hr = np.cross(ur, r * X) / eta1
num_check("Hr", Hr[2] * 1e3, "mA/m")
Hi = np.cross(ui, E0 * X) / eta1
Ht = np.cross(ui, t * X) / eta2
print(f"      eta1 = {eta1:.3f}, eta2 = {eta2:.3f} ohm; H_i,z = {Hi[2] * 1e3:.3f}, H_r,z = {Hr[2] * 1e3:.3f}, H_t,z = {Ht[2] * 1e3:.3f} mA/m;"
      f" H_i + H_r = {(Hi + Hr)[2] * 1e3:.3f}")


def Savg(Evec, Hvec):
    return 0.5 * np.real(np.cross(Evec, np.conj(Hvec)))


Si = Savg(E0 * X, Hi)
Sr = Savg(r * X, Hr)
St = Savg(t * X, Ht)
num_check("frac", St[1] / Si[1] * 100, "%")
num_check("St", St[1] * 1e3, "mW/m^2")
report("power", abs(abs(Si[1]) - abs(Sr[1]) - abs(St[1])) < 1e-12, f"|S_i| = {abs(Si[1]) * 1e3:.3f} = |S_r| {abs(Sr[1]) * 1e3:.3f} + |S_t| {abs(St[1]) * 1e3:.3f} mW/m^2")

# (d) reflected E relative to incident at the interface
mc_check("(d) MC", p["refl"], ["same"] if r / E0 > 0 else (["opp"] if r < 0 else ["none"]))

# (e) mirror
rm, tm = solve(0.0)
Hrm = np.cross(ur, rm * X) / eta1
Htot = Hi + Hrm
n = +Y                                 # out of the conductor (y < 0) into region 1
Js = np.cross(n, Htot)                 # phasor; E_i is a cosine so the phasor is the t = 0 value
num_check("Js", np.linalg.norm(Js) * 1e3, "mA/m")
jdir = {(1, 0, 0): "alongE", (-1, 0, 0): "antiE", (0, 0, 1): "bplus", (0, 0, -1): "bminus", (0, 1, 0): "normal"}[tuple(int(round(x)) for x in Js / np.linalg.norm(Js))]
mc_check("(e) MC", p["js"], [jdir])

# (f) pool
G = r / E0
tau_c = t / E0
v = {}
# reverse direction by the same physics: redo the 2x2 solve with the media swapped
eta1_s, eta2_s = eta2, eta1
hi_s, hr_s, ht_s = np.cross(ui, X)[2] / eta1_s, np.cross(ur, X)[2] / eta1_s, np.cross(ui, X)[2] / eta2_s
r_s, t_s = np.linalg.solve(np.array([[1.0, -1.0], [hr_s, -ht_s]]), np.array([-1.0, -hi_s]))
v["swap"] = abs(r_s + G) < 1e-12
eta_33 = ETA0 * math.sqrt(3 / 3)
v["match"] = abs(eta_33 - ETA0) < 1e-12 and abs(1 / math.sqrt(3 * 3) - 1 / 3) < 1e-12
v["H_cont"] = abs((Hi + Hr)[2] - Ht[2]) < 1e-12
v["inv_hi"] = (eta2 > eta1) and (G < 0)
v["frac_tau2"] = abs(St[1] / Si[1] - tau_c ** 2) < 1e-9
v["pec_both"] = abs(np.linalg.norm(Htot)) < 1e-12
e_a, e_b = ETA0 * math.sqrt(4 / 1), ETA0 * math.sqrt(1 / 4)               # same speed c/2, different eta
v["speed"] = abs((e_b - e_a) / (e_b + e_a)) < 1e-12
v["E_cont"] = abs((E0 + r) - t) < 1e-12
v["amp"] = abs(t) > E0
v["H_ratio"] = abs(Hr[2] / Hi[2] + G) < 1e-12
v["tau_gt1"] = tau_c > 1 and St[1] / Si[1] <= 1
v["tau_le1"] = False if tau_c > 1 else True                              # this very interface is a counterexample
v["tau_1mg"] = abs(tau_c - (1 - G)) < 1e-12
print(f"      Gamma reversed = {r_s:.5f}; transmitted fraction = {St[1] / Si[1]:.5f} vs tau^2 = {tau_c ** 2:.5f}; Gamma(same speed) = {(e_b - e_a) / (e_b + e_a):+.2f}")
mc_check("(f) pool", p["facts"], [k for k, t_ in v.items() if t_])

# ---------------------------------------------------------------- figure for the page: python3 reflection-interface.py --fig out.html
def fig_html():
    FONT = "font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif"
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 340" width="640" height="340" role="img" style="{FONT};font-size:14px">'
         '<defs><marker id="ri-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         '<path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>']

    def ln(x1, y1, x2, y2, col="currentColor", w=1.5, arrow=False, dash=None):
        a = ' marker-end="url(#ri-ah)"' if arrow else ""
        d = f' stroke-dasharray="{dash}"' if dash else ""
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}"{a}{d} stroke-linecap="round"/>')

    def tx(x, y, s, anchor="middle", col="currentColor", size=14, italic=False):
        st = f"font-size:{size}px;" + ("font-style:italic;" if italic else "")
        o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{col}" style="{st}">{s}</text>')

    def dot(x, y, out=True, col="var(--accent2)"):
        o.append(f'<circle cx="{x}" cy="{y}" r="8" fill="none" stroke="{col}" stroke-width="1.8"/>')
        if out:
            o.append(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{col}"/>')
        else:
            ln(x - 5, y - 5, x + 5, y + 5, col, 1.8)
            ln(x - 5, y + 5, x + 5, y - 5, col, 1.8)

    yi = 175                                                   # interface y = 0
    o.append(f'<rect x="20" y="{yi}" width="600" height="160" fill="var(--accent2)" opacity="0.08"/>')
    ln(20, yi, 620, yi, w=2)
    tx(30, 22, "region 1 (y &gt; 0): ε<tspan dy=\"4\" font-size=\"11\">r</tspan><tspan dy=\"-4\">&#160;= 9,&#160; η</tspan><tspan dy=\"4\" font-size=\"11\">1</tspan><tspan dy=\"-4\">&#160;= 125.7 Ω</tspan>", anchor="start")
    tx(30, 328, "region 2 (y &lt; 0): ε<tspan dy=\"4\" font-size=\"11\">r</tspan><tspan dy=\"-4\">&#160;= 6.25,&#160; η</tspan><tspan dy=\"4\" font-size=\"11\">2</tspan><tspan dy=\"-4\">&#160;= 150.8 Ω</tspan>", anchor="start")
    tx(612, yi - 8, "interface y = 0", anchor="end", col="var(--muted)", size=12)
    # incident: travels -y
    xi = 150
    ln(xi, 60, xi, 165, "var(--muted)", 2, arrow=True)
    tx(xi, 52, "incident, toward −y", size=13)
    ln(xi + 14, 110, xi + 74, 110, "var(--accent)", 2.4, arrow=True)
    tx(xi + 44, 100, "E = 12 V/m", col="var(--accent)", size=13)
    dot(xi + 30, 135, out=True)
    tx(xi + 44, 140, "H<tspan dy=\"4\" font-size=\"11\">z</tspan><tspan dy=\"-4\">&#160;= 95.5 mA/m</tspan>", anchor="start", col="var(--accent2)", size=13)
    # reflected: travels +y
    xr = 340
    ln(xr, 165, xr, 60, "var(--muted)", 2, arrow=True)
    tx(xr, 52, "reflected, toward +y", size=13)
    ln(xr + 14, 110, xr + 38, 110, "var(--accent)", 2.4, arrow=True)
    tx(xr + 46, 114, "E = ΓE₀ = 1.09 V/m", anchor="start", col="var(--accent)", size=13)
    dot(xr + 22, 140, out=False)
    tx(xr + 36, 145, "H<tspan dy=\"4\" font-size=\"11\">z</tspan><tspan dy=\"-4\">&#160;= −8.68 mA/m</tspan>", anchor="start", col="var(--accent2)", size=13)
    # transmitted: travels -y in region 2
    xt = 250
    ln(xt, 185, xt, 300, "var(--muted)", 2, arrow=True)
    tx(xt + 14, 298, "transmitted, toward −y", anchor="start", size=13)
    ln(xt + 14, 215, xt + 80, 215, "var(--accent)", 2.4, arrow=True)
    tx(xt + 88, 220, "E = τE₀ = 13.09 V/m", anchor="start", col="var(--accent)", size=13)
    dot(xt + 30, 245, out=True)
    tx(xt + 44, 250, "H<tspan dy=\"4\" font-size=\"11\">z</tspan><tspan dy=\"-4\">&#160;= 86.8 mA/m</tspan>", anchor="start", col="var(--accent2)", size=13)
    # axes key
    ax, ay = 572, 100
    ln(ax, ay, ax + 40, ay, arrow=True)
    tx(ax + 48, ay + 5, "x", anchor="start", italic=True)
    ln(ax, ay, ax, ay - 40, arrow=True)
    tx(ax, ay - 46, "y", italic=True)
    dot(ax, ay, out=True, col="currentColor")
    tx(ax, ay + 24, "z out of page", anchor="middle", size=11, col="var(--muted)")
    o.append("</svg>")
    cap = ("<strong>The three waves of this variant at the interface, at <i>t</i> = 0.</strong> All three <b>E</b> point along +<i>x</i> "
           "(Γ &gt; 0). Each <b>H</b> = <b>û</b> × <b>E</b>/η follows its own travel direction: +<i>z</i> (dot, out of the page) "
           "for the two waves going down, −<i>z</i> (cross) for the reflected wave going up.")
    return f'<figure class="ece-fig">{"".join(o)}<figcaption>{cap}</figcaption></figure>'


if "--fig" in sys.argv:
    with open(sys.argv[sys.argv.index("--fig") + 1], "w") as fh:
        fh.write(fig_html() + "\n")


print("ALL PASS" if fails == 0 else f"{fails} FAIL")
sys.exit(1 if fails else 0)
