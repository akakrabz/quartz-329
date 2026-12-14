#!/usr/bin/env python3
"""Check for content/prairielearn/3-waves/standing-wave-mirror.md (seed 4945).

Loads the PrairieLearn generator exactly as tools/render_question.py does. Then builds the incident and
reflected real fields on a (y, t) grid, from E_tan = 0 at the mirror and H = u x E / eta0 for each wave,
and reads every answer off the grid numerically: nulls by scanning y for where max_t |E| (or |H|) vanishes,
peak values by maximising over t, J_s = n x H at the surface, the pressure as the time average of
(1/2) mu0 |H(0,t)|^2 and cross-checked with 2 <S_i>/c. Pool statements get their own numerical tests.
Prints PASS/FAIL per quantity.
"""
import importlib.util
import math
import random
import sys

import numpy as np

sys.dont_write_bytecode = True
SEED = 4945
QDIR = "/home/claude/akakrabz/pl-ece329/questions/waves/standing-wave-mirror"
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
    ok = abs(mine - pl) <= max(0.01 * abs(pl), 1e-6)
    report(f"{key:5s}", ok, f"mine = {mine:.6g} {unit}   PL = {pl:.6g}")


def mc_check(label, choices, my_correct_ids):
    marked = sorted(c["id"] for c in choices if c["correct"] == "true")
    report(label, marked == sorted(my_correct_ids), f"mine = {sorted(my_correct_ids)}   PL = {marked}")


data = load(SEED)
p, ca = data["params"], data["correct_answers"]
C, ETA0, MU0 = 3e8, 120 * math.pi, 4e-7 * math.pi
f, E0, D, AREA = 500e6, 40.0, 0.55, 10.0
report("statement", (p["w"], p["a"], p["s1"], p["sig"], p["h"], p["f_Hz"], p["E0"], p["dp_str"], p["A_m2"], p["t1_tex"])
       == ("y", "z", 1, 1, 0, f, 40, "55", 10, "T/2"), "air y > 0, E_i = 40 cos(wt + beta y) z, 500 MHz, D = 55 cm, 10 m^2, t = T/2")
w = 2 * math.pi * f
beta = w / C
X, Y, Z = np.eye(3)


def fields(y, wt):
    """Total real E, H (arrays (..., 3)) at positions y and phases wt = omega t (broadcast)."""
    Ei = E0 * np.cos(wt + beta * y)                       # along +z, travels -y
    Er = -E0 * np.cos(wt - beta * y)                      # Gamma = -1 at y = 0, travels +y
    Ez = Ei + Er
    # H = u x E / eta0: (-y) x z = -x for the incident wave, (+y) x z = +x for the reflected wave
    Hx = -Ei / ETA0 + Er / ETA0
    E = np.stack([0 * Ez, 0 * Ez, Ez], axis=-1)
    H = np.stack([Hx, 0 * Hx, 0 * Hx], axis=-1)
    return E, H


wt = np.linspace(0, 2 * math.pi, 361)
ys = np.linspace(0, 0.75, 7501)                          # mirror to 1.25 wavelengths (lambda = 60 cm)
Y2, W2 = np.meshgrid(ys, wt, indexing="ij")
E, H = fields(Y2, W2)
Eamp = np.abs(E[..., 2]).max(axis=1)
Hamp = np.abs(H[..., 0]).max(axis=1)
# (a) nulls: first nonzero y where Eamp ~ 0; first y where Hamp ~ 0
iE = [i for i in range(1, len(ys) - 1) if Eamp[i] <= Eamp[i - 1] and Eamp[i] <= Eamp[i + 1] and ys[i] > 0.01][0]
iH = [i for i in range(1, len(ys) - 1) if Hamp[i] <= Hamp[i - 1] and Hamp[i] <= Hamp[i + 1]][0]
num_check("dE", ys[iE] * 100, "cm")
num_check("dH", ys[iH] * 100, "cm")
print(f"      lambda = {C / f * 100:.1f} cm; E amplitude at the null {Eamp[iE]:.2e}; H amplitude at its null {Hamp[iH]:.2e}; at the mirror E amp {Eamp[0]:.2e}, H amp {Hamp[0] * 1e3:.2f} mA/m")

# (b) at D = 55 cm
Ed, Hd = fields(np.full_like(wt, D), wt)
num_check("Emax", np.abs(Ed[:, 2]).max(), "V/m")
num_check("Hmax", np.abs(Hd[:, 0]).max() * 1e3, "mA/m")
tE, tH = wt[np.argmax(np.abs(Ed[:, 2]))], wt[np.argmax(np.abs(Hd[:, 0]))]
print(f"      beta D = {math.degrees(beta * D):.1f} deg; |E| peaks at wt = {math.degrees(tE):.0f} deg, |H| at wt = {math.degrees(tH):.0f} deg")

# (c) reflected wave: on the mirror E_r = -E_i at all t, along z
E_on = E0 * np.cos(wt)
Er_on = -E0 * np.cos(wt)
report("(c) Er = -Ei", np.allclose(Er_on, -E_on), "linear along z, inverted on the mirror")
mc_check("(c) MC", p["refl_list"], ["lin-inv"])

# (d) surface current n x H(0, t), n = +y (out of the conductor at y < 0)
E0s, H0s = fields(np.zeros_like(wt), wt)
Js = np.cross(Y, H0s)
num_check("Js", np.linalg.norm(Js, axis=1).max() * 1e3, "mA/m")
k = np.argmin(np.abs(wt - math.pi))                      # t = T/2
jd = Js[k] / np.linalg.norm(Js[k])
hd = H0s[k] / np.linalg.norm(H0s[k])
print(f"      at t = T/2: J_s direction {np.round(jd, 6)}, H direction {np.round(hd, 6)}")
lab = {(0, 0, 1): "-J", (0, 0, -1): "J", (1, 0, 0): "H", (-1, 0, 0): "-H"}   # option ids of this variant: +z, -z, +x, -x
mc_check("(d) MC", p["js_list"], [lab[tuple(int(round(x)) for x in jd)]])

# (e) pressure: time average of (1/2) mu0 |H(0,t)|^2 ; cross-check 2 <S_i>/c
Pt = 0.5 * MU0 * np.sum(H0s ** 2, axis=1)
P_avg = Pt[:-1].mean()
Si = E0 ** 2 / (2 * ETA0)
num_check("P", P_avg * 1e9, "nPa")
num_check("F", P_avg * AREA * 1e9, "nN")
report("(e) 2S/c", abs(P_avg - 2 * Si / C) < 1e-6 * P_avg, f"<S_i> = {Si:.4f} W/m^2, 2<S_i>/c = {2 * Si / C * 1e9:.4f} nPa")

# (f) the pool, each by a test on the grid
v = {}
Sy = (np.cross(E, H))[..., 1]                            # instantaneous Poynting y component on the grid
v["S_inst0"] = np.abs(Sy).max() < 1e-9
v["P_const"] = Pt.max() - Pt.min() < 1e-9 * Pt.max()
v["avgP0"] = abs(P_avg) < 1e-15
iEn = iE
w_node = 0.5 * 8.854e-12 * E[iEn, :, 2] ** 2 + 0.5 * MU0 * H[iEn, :, 0] ** 2
v["w0_Enode"] = w_node.min() < 1e-6 * w_node.max()
# circular wave on a mirror: hand test with the incident (x - j z)-type phasor along -y -> reflected
def hand(vec, u):
    tt = np.linspace(0, 2 * math.pi, 2001)
    Ev = np.real(np.outer(np.exp(1j * tt), vec))
    dE = np.gradient(Ev, tt, axis=0)
    return np.sign(np.mean(np.cross(Ev, dE) @ u))
inc = np.array([0, 0, 1]) + np.array([-1j, 0, 0])        # some circular wave toward -y
v["circ_flip"] = hand(inc, -Y) == -hand(-inc, +Y) and hand(np.conj(inc), -Y) == -hand(-np.conj(inc), +Y)
Savg_y = Sy[:, :-1].mean(axis=1)
v["avgS0"] = np.abs(Savg_y).max() < 1e-9
v["Etan0"] = np.abs(E0s[:, 2]).max() < 1e-12
v["Js_eqH"] = abs(np.linalg.norm(Js, axis=1).max() - E0 / ETA0) < 1e-9
v["Emax_mirror"] = np.argmax(Eamp) == 0
wavg = (0.5 * 8.854e-12 * E[..., 2] ** 2 + 0.5 * MU0 * H[..., 0] ** 2)[:, :-1].mean(axis=1)
v["avgw0"] = wavg[iE] < 1e-6 * wavg.max()
v["Js_alongH"] = abs(np.dot(jd, hd)) > 0.99
v["nodes_same"] = Hamp[iE] < 1e-6 * Hamp.max()
v["Htan0"] = np.abs(H0s[:, 0]).max() < 1e-12
Eg, Hg = fields(np.full_like(wt, 0.07), wt)              # a point with neither node (7 cm)
v["E0_Hmax"] = abs(Eg[np.argmax(np.abs(Hg[:, 0])), 2]) < 1e-2 * np.abs(Eg[:, 2]).max()
iE2 = [i for i in range(iE + 1, len(ys) - 1) if Eamp[i] <= Eamp[i - 1] and Eamp[i] <= Eamp[i + 1]][0]
v["Enull_half"] = abs((ys[iE2] - ys[iE]) - C / f / 2) < 1e-4
# fixed nodes: the null at 30 cm stays null at every instant (already: max over t ~ 0)
v["fixed_nodes"] = Eamp[iE] < 1e-6 * E0
v["absorber_half"] = abs((Si / C) / P_avg - 0.5) < 1e-6
print(f"      max |S_y| on grid = {np.abs(Sy).max():.4f} W/m^2; P(t) from {Pt.min() * 1e9:.3f} to {Pt.max() * 1e9:.3f} nPa;"
      f" <w> range {wavg.min():.4e} .. {wavg.max():.4e} J/m^3; second E null at {ys[iE2] * 100:.2f} cm")
mc_check("(f) pool", p["facts_list"], [kk for kk, t_ in v.items() if t_])

# ---------------------------------------------------------------- figure for the page: python3 standing-wave-mirror.py --fig out.html
def fig_html():
    FONT = "font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif"
    W, Hh = 690, 330
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" width="{W}" height="{Hh}" role="img" style="{FONT};font-size:14px">'
         '<defs><marker id="swm-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         '<path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker>'
         '<pattern id="swm-hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
         '<line x1="0" y1="0" x2="0" y2="8" stroke="var(--muted)" stroke-width="2"/></pattern></defs>']

    def ln(x1, y1, x2, y2, col="currentColor", w=1.5, arrow=False, dash=None):
        a = ' marker-end="url(#swm-ah)"' if arrow else ""
        d = f' stroke-dasharray="{dash}"' if dash else ""
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"{a}{d} stroke-linecap="round"/>')

    def tx(x, y, s, anchor="middle", col="currentColor", size=13, italic=False):
        st = f"font-size:{size}px;" + ("font-style:italic;" if italic else "")
        o.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{col}" style="{st}">{s}</text>')

    def dot(x, y, col, r=4.5):
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}" stroke="none"/>')

    x0, x1, yb, yt = 90.0, 590.0, 270.0, 100.0
    X = lambda d_cm: x0 + (x1 - x0) * d_cm / 60.0
    Yv = lambda frac: yb - (yb - yt) * frac
    o.append(f'<rect x="{x0 - 40}" y="{yt - 20}" width="40" height="{yb - yt + 20}" fill="url(#swm-hatch)" stroke="none"/>')
    ln(x0, yt - 20, x0, yb, w=2.2)
    tx(x0 - 20, yb + 18, "PEC", col="var(--muted)", size=12)
    ln(x0, yb, x1 + 15, yb, arrow=True)
    tx(x1 + 18, yb + 4, "D (cm)", anchor="start", size=12)
    for d_cm in (0, 15, 30, 45, 55, 60):
        ln(X(d_cm), yb, X(d_cm), yb + 5)
        tx(X(d_cm), yb + 20, f"{d_cm}", size=12)
    # envelopes
    ds = np.linspace(0, 60, 601)
    bD = 2 * math.pi * ds / 60.0
    pe = " ".join(f"{'M' if k == 0 else 'L'}{X(d):.1f},{Yv(abs(math.sin(b))):.1f}" for k, (d, b) in enumerate(zip(ds, bD)))
    ph = " ".join(f"{'M' if k == 0 else 'L'}{X(d):.1f},{Yv(abs(math.cos(b))):.1f}" for k, (d, b) in enumerate(zip(ds, bD)))
    o.append(f'<path d="{pe}" fill="none" stroke="var(--accent)" stroke-width="2.4"/>')
    o.append(f'<path d="{ph}" fill="none" stroke="var(--accent2)" stroke-width="2.4" stroke-dasharray="7 4"/>')
    # nulls
    for d_cm in (0, 30, 60):
        dot(X(d_cm), yb, "var(--accent)")
    for d_cm in (15, 45):
        dot(X(d_cm), yb, "var(--accent2)")
    tx(X(30), yb + 36, "E null", col="var(--accent)", size=12)
    tx(X(15), yb + 36, "H null", col="var(--accent2)", size=12)
    tx(X(45), yb + 36, "H null", col="var(--accent2)", size=12)
    # labels for the curves
    ln(60, 22, 90, 22, "var(--accent)", 2.4)
    tx(98, 26, "|E| amplitude (peak 2E₀ = 80 V/m)", anchor="start", col="var(--accent)", size=12)
    o.append('<line x1="60" y1="44" x2="90" y2="44" stroke="var(--accent2)" stroke-width="2.4" stroke-dasharray="7 4"/>')
    tx(98, 48, "|H| amplitude (peak 2E₀/η₀ = 212.2 mA/m)", anchor="start", col="var(--accent2)", size=12)
    # probe at 55 cm
    xp = X(55)
    ln(xp, yt - 10, xp, yb, "var(--hi)", 1.6, dash="4 4")
    dot(xp, Yv(0.5), "var(--accent)", 5)
    dot(xp, Yv(math.cos(2 * math.pi * 55 / 60)), "var(--accent2)", 5)
    ln(xp + 6, Yv(0.5), 600, Yv(0.5), "var(--accent)", 1)
    ln(xp + 6, Yv(0.866), 600, Yv(0.866), "var(--accent2)", 1)
    tx(604, Yv(0.5) + 4, "40 V/m", anchor="start", col="var(--accent)", size=12)
    tx(604, Yv(0.866) + 4, "183.8 mA/m", anchor="start", col="var(--accent2)", size=12)
    tx(xp, yt - 16, "D = 55 cm", col="var(--hi)", size=12)
    # incident arrow
    ln(660, 48, 540, 48, "var(--muted)", 2, arrow=True)
    tx(660, 32, "incident wave, toward the mirror", anchor="end", col="var(--muted)", size=12)
    o.append("</svg>")
    cap = ("<strong>Amplitudes of the total fields in front of the mirror, this variant (λ = 60 cm).</strong> "
           "|<b>E</b>| (solid) is 2<i>E</i><sub>0</sub>|sin β<i>D</i>|: zero on the mirror and every λ/2 = 30 cm. "
           "|<b>H</b>| (dashed) is (2<i>E</i><sub>0</sub>/η<sub>0</sub>)|cos β<i>D</i>|: largest on the mirror, zero at λ/4 = 15 cm and 45 cm. "
           "At <i>D</i> = 55 cm (β<i>D</i> = 330°) they are 0.5 and 0.866 of their peaks.")
    return f'<figure class="ece-fig">{"".join(o)}<figcaption>{cap}</figcaption></figure>'


if "--fig" in sys.argv:
    with open(sys.argv[sys.argv.index("--fig") + 1], "w") as fh:
        fh.write(fig_html() + "\n")

print("ALL PASS" if fails == 0 else f"{fails} FAIL")
sys.exit(1 if fails else 0)
