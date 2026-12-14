#!/usr/bin/env python3
"""Check for content/prairielearn/5-midterm-2/pulse-on-the-move.md (seed 5510).

Own route: world lines.  Instead of evaluating F at a shifted argument, I move the snapshot's four corners along
their world lines z_k(t) = z_k(t0) + u v (t - t0) (u = +1 toward +z, -1 toward -z) and interpolate the moved
profile at the event's position.  The direction of H comes from an explicit numpy cross product, and the choices
for (b) are tested by evaluating each candidate expression at t0 and at a later time.
Also prints the server's SVG for the page (python3 pulse-on-the-move.py --svg).
"""
import importlib.util
import math
import os
import random
import sys

import numpy as np

SEED = 5510
PL = "/home/claude/akakrabz/pl-ece329/questions/midterm2/pulse-on-the-move"
spec = importlib.util.spec_from_file_location("server", os.path.join(PL, "server.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
random.seed(SEED)
np.random.seed(SEED % (2**32 - 1))
data = {"params": {}, "correct_answers": {}, "variant_seed": SEED, "options": {}}
mod.generate(data)
p, ca = data["params"], data["correct_answers"]
if "--svg" in sys.argv:
    print(p["svg"])
    sys.exit(0)


def svg_snapshots():
    """Three snapshots (t = 1, 9, 11 ns) of the moving pulse with the asked event marked; the t0 snapshot dashed."""
    zA, zB, zC, zD = p["corners"]
    E0, v, t0, s = p["E0_val"], p["v_val"], p["t0_val"], p["s_dir"]
    zmin, zmax = -1.3, 3.0
    X = lambda z: round(80 + (z - zmin) / (zmax - zmin) * 420, 1)
    rows = sorted([(t, z, k) for k, (z, t) in enumerate(p["events"], start=1)])
    out = ['<svg viewBox="0 0 520 330" width="520" style="max-width:100%;height:auto" role="img" '
           'aria-label="Snapshots of the pulse at the three event times, with each event marked">']
    for r, (t, z, k) in enumerate(rows):
        base = 40 + r * 100
        sc = 22                                 # px per V/m
        Y = lambda e: round(base - e * sc, 1)
        sh = s * v * (t - t0)
        pts0 = [(zmin, 0), (zA, 0), (zB, E0), (zC, E0), (zD, 0), (zmax, 0)]
        pts1 = [(zmin, 0), (zA + sh, 0), (zB + sh, E0), (zC + sh, E0), (zD + sh, 0), (zmax, 0)]
        d0 = "M" + "L".join(f"{X(a)} {Y(b)}" for a, b in pts0[1:5])
        d1 = "M" + "L".join(f"{X(max(zmin, min(zmax, a)))} {Y(b)}" for a, b in pts1)
        zz = [zA + sh, zB + sh, zC + sh, zD + sh]
        if z <= zz[0] or z >= zz[3]:
            e = 0.0
        else:
            e = float(np.interp(z, zz, [0, E0, E0, 0]))
        out.append(f'<path d="M70 {base}H505M499 {base - 4}L505 {base}L499 {base + 4}" fill="none" stroke="currentColor" stroke-width="1"/>')
        out.append(f'<path d="{d0}" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="4 3"/>')
        out.append(f'<path d="{d1}" fill="none" stroke="var(--accent)" stroke-width="2.4"/>')
        out.append(f'<path d="M{X(z)} {base - 8}V{base + 52}" fill="none" stroke="var(--hi)" stroke-width="1" stroke-dasharray="2 2"/>')
        out.append(f'<circle cx="{X(z)}" cy="{Y(e)}" r="4" fill="var(--hi)"/>')
        out.append(f'<g fill="currentColor" font-family="sans-serif" font-size="12">'
                   f'<text x="8" y="{base + 4}">t = {t:g} ns</text>'
                   f'<text x="{X(z) + 6}" y="{base - 10}" fill="var(--hi)">event {k}: z = {z:g} m, E = {e:g} V/m</text>'
                   f'<text x="8" y="{base + 20}" fill="var(--muted)" font-size="11">shift {sh:+.2f} m</text></g>')
    out.append('<g fill="currentColor" font-family="sans-serif" font-size="11" text-anchor="middle">')
    for z in (-1, 0, 1, 2, 3):
        out.append(f'<text x="{X(z)}" y="322">{z}</text>')
    out.append('<text x="505" y="308" text-anchor="end">z (m)</text></g></svg>')
    return "".join(out)


if "--svg2" in sys.argv:
    print(svg_snapshots())
    sys.exit(0)

fails = 0


def check(name, mine, pl, rtol=0.01, atol=1e-6):
    global fails
    ok = abs(mine - pl) <= max(atol, rtol * abs(pl))
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'} {name}: mine = {mine:.6g}, PrairieLearn = {pl:.6g}")


def flag(name, ok):
    global fails
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'} {name}")


# the variant as stated
u = -1                      # travels toward -z
v = 0.18                    # m/ns
t0 = 3.0                    # ns
E0 = -2.0                   # V/m
corners = [0.4, 1.0, 1.6, 2.4]
levels = [0.0, E0, E0, 0.0]
events = [(-0.59, 11.0), (0.92, 9.0), (0.36, 1.0)]
assert p["s_dir"] == u and p["v_val"] == v and p["t0_val"] == t0 and p["E0_val"] == E0
assert [round(c, 6) for c in p["corners"]] == corners and [tuple(e) for e in p["events"]] == events
assert p["pol"] == "y"


def profile_at(t, z):
    zc = [c + u * v * (t - t0) for c in corners]          # corners moved along their world lines
    if z <= zc[0] or z >= zc[-1]:
        return 0.0
    return float(np.interp(z, zc, levels))


mine = [profile_at(t, z) for z, t in events]
for k, (val, key) in enumerate(zip(mine, ["E1", "E2", "E3"]), start=1):
    check(f"(a) E_y at event {k} [V/m]", val, ca[key], atol=0.005)
for (z, t), val in zip(events, mine):
    zc = [c + u * v * (t - t0) for c in corners]
    print(f"     t = {t:g} ns: corners at {[round(c, 4) for c in zc]} m; z = {z} m -> E_y = {val:.4g} V/m")

# (b) which expression: evaluate each choice text's form on a grid against the moving profile
def make(sign, kind):
    # kind: 'tt0' -> z + sign v (t - t0); 't' -> z + sign v t; 'tp' -> z + sign v (t + t0); 'div' -> z + sign (t - t0)/v
    def F(z):
        return profile_at(t0, z)
    def E(z, t):
        arg = {"tt0": z + sign * v * (t - t0), "t": z + sign * v * t, "tp": z + sign * v * (t + t0),
               "div": z + sign * (t - t0) / v}[kind]
        return F(arg)
    return E


grid = [(z, t) for z in np.linspace(-3, 4, 71) for t in (0.0, 1.0, 3.0, 7.5, 11.0)]
truth = {g: profile_at(g[1], g[0]) for g in grid}
results = {}
for text_key, (sign, kind) in {"z + 0.18\\,(t - 3)": (1, "tt0"), "z - 0.18\\,(t - 3)": (-1, "tt0"),
                               "z + 0.18\\,t\\big": (1, "t"), "z + 0.18\\,(t + 3)": (1, "tp"),
                               "z + (t - 3)/0.18": (1, "div")}.items():
    E = make(sign, kind)
    results[text_key] = all(abs(E(z, t) - truth[(z, t)]) < 1e-9 for z, t in grid)
good = [k for k, ok in results.items() if ok]
choice = [c for c in p["expr_choices"] if c["correct"] == "true"]
flag(f"(b) only the expression with argument {good} reproduces the moving pulse, and it is the marked choice",
     good == ["z + 0.18\\,(t - 3)"] and len(choice) == 1 and "z + 0.18\\,(t - 3)" in choice[0]["text"])

# (c) eps_r from the speed, mu_r = 1, c from mu0 and eps0 as the statement gives them
mu0, eps0 = 4e-7 * math.pi, 8.854e-12
c = 1 / math.sqrt(mu0 * eps0)
eps_r = (c / (v * 1e9)) ** 2
check("(c) eps_r", eps_r, ca["epsr"])

# (d) eta = sqrt(mu0 / (eps_r eps0)); |H| = |E1| / eta; direction k x E
eta = math.sqrt(mu0 / (eps_r * eps0))
H1 = abs(mine[0]) / eta * 1e3
check("(d) |H| at event 1 [mA/m]", H1, ca["H1"])
print(f"     eta = {eta:.5g} ohm (eta0/sqrt(eps_r) = {math.sqrt(mu0/eps0)/math.sqrt(eps_r):.5g})")
k = np.array([0, 0, u])
Evec = np.array([0, mine[0], 0])
Hvec = np.cross(k, Evec)
Hhat = Hvec / np.linalg.norm(Hvec)
flag(f"(d) H direction = {Hhat} = -x", np.allclose(Hhat, [-1, 0, 0]))
flag("(d) E x H along the travel (-z)", np.allclose(np.cross(Evec, Hvec) / np.linalg.norm(np.cross(Evec, Hvec)), [0, 0, -1]))
right = [ch for ch in p["hdir_choices"] if ch["correct"] == "true"]
flag("(d) the marked direction choice is -x-hat", len(right) == 1 and right[0]["text"] == "$-\\hat{x}$")

# (e) lossless: the marked choice is the one that starts with "No."
import re
html = open(os.path.join(PL, "question.html")).read()
blk = re.search(r'answers-name="lossless".*?</pl-multiple-choice>', html, re.S).group(0)
ans = re.findall(r'<pl-answer correct="(true|false)"[^>]*>(.*?)</pl-answer>', blk, re.S)
flag("(e) the only correct choice is 'No: a conductor would attenuate and distort the pulse'",
     [t[:3] for c, t in ans if c == "true"] == ["No."])

print("ALL PASS" if not fails else f"{fails} FAIL")
sys.exit(1 if fails else 0)
