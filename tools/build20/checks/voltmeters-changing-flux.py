#!/usr/bin/env python3
"""Check for content/prairielearn/5-midterm-2/voltmeters-changing-flux.md (seed 8336).

Own route: nodal circuit analysis with Faraday loops written per mesh.  The square is cut by the diagonal X-Y
into two triangles; each meter is an ideal branch (no current).  I solve for the loop current from the total emf,
then integrate E.dl along each meter's own route by walking the circuit branch that closes it with zero area and
adding the emf of any enclosed area (-dBz/dt x signed area, computed with the shoelace formula).
Part (f) is recomputed by moving the whole d(flux)/dt into one triangle and redoing the same bookkeeping.
Also prints the server's SVG for the page (python3 voltmeters-changing-flux.py --svg).
"""
import importlib.util
import os
import random
import re
import sys

import numpy as np

SEED = 8336
PL = "/home/claude/akakrabz/pl-ece329/questions/midterm2/voltmeters-changing-flux"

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

fails = 0


def check(name, mine, pl, rtol=0.01, atol=1e-6):
    global fails
    ok = abs(mine - pl) <= max(atol, rtol * abs(pl))
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'} {name}: mine = {mine:.6g}, PrairieLearn = {pl:.6g}")


# ---- the variant, read from the rendered statement values (geometry from the params)
R = p["R_sides"]                     # resistance on sides AB, BC, CD, DA
s = p["s"]                           # m
beta = p["beta"]                     # dBz/dt, T/s
B0, t1 = p["B0_val"], p["t1_val"]
X = p["Xi"]
print(f"variant: s = {s} m, R(AB,BC,CD,DA) = {R}, Bz = {B0} + ({beta}) t T, t1 = {t1} s, + lead on {'ABCD'[X]}, "
      f"- lead on {'ABCD'[(X + 2) % 4]}, solenoid half = {p['sol_half']}")
assert (s, R, beta, B0, t1, X) == (0.30, [6, 0, 5, 12], -5, 0.6, 0.1, 1), "unexpected variant"

corner = {0: (0.0, 0.0), 1: (s, 0.0), 2: (s, s), 3: (0.0, s)}


def signed_area(pts):
    a = 0.0
    for i in range(len(pts)):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % len(pts)]
        a += x0 * y1 - x1 * y0
    return a / 2


def branch_drop(path, I):
    """Integral of E.dl along the circuit from path[0] through path[-1] (corner indices, adjacent steps).
    A step k -> k+1 follows the reference direction (current I); k -> k-1 goes against it."""
    tot = 0.0
    for a, b in zip(path[:-1], path[1:]):
        if b == (a + 1) % 4:
            tot += I * R[a]          # side a joins a and a+1
        elif a == (b + 1) % 4:
            tot -= I * R[b]
        else:
            raise ValueError
    return tot


# (a) flux at t1
Psi = (B0 + beta * t1) * s * s
check("(a) Psi [mWb]", Psi * 1e3, ca["Psi"])

# (b) emf in the reference direction: closed integral of E.dl = -(dBz/dt) x signed area of the square
emf = -beta * signed_area([corner[k] for k in range(4)])
check("(b) emf [mV]", emf * 1e3, ca["emf"])

# (c) current: emf = sum of IR drops around the loop
I = emf / sum(R)
check("(c) I [mA]", I * 1e3, ca["I"])

# (d) readings.  Meter loop = meter route X -> Y, then back along a circuit branch Y -> X.
#     closed integral = reading + drop(Y -> X along branch) = emf of the enclosed area.
Y, W1, W2 = (X + 2) % 4, (X + 1) % 4, (X + 3) % 4


def reading(route_pts, branch_back, flux_rate_density):
    """route_pts: polygon corners of the meter route X..Y; branch_back: corner indices Y..X along the circuit.
    flux_rate_density(poly) gives d(flux)/dt through the polygon traced (route then branch)."""
    poly = route_pts + [corner[k] for k in branch_back[1:-1]]
    emf_loop = -flux_rate_density(poly)
    return emf_loop - branch_drop(branch_back, I)


uniform = lambda poly: beta * signed_area(poly)
# V1 hugs X-W1-Y: close it with the same sides walked back (zero area)
V1 = reading([corner[X], corner[W1], corner[Y]], [Y, W1, X], uniform)
# V2 hugs X-W2-Y
V2 = reading([corner[X], corner[W2], corner[Y]], [Y, W2, X], uniform)
# V3 straight along the diagonal X -> Y: close with Y -> W1 -> X (triangle) ...
V3a = reading([corner[X], corner[Y]], [Y, W1, X], uniform)
# ... and, as a cross-check, with Y -> W2 -> X
V3b = reading([corner[X], corner[Y]], [Y, W2, X], uniform)
check("(d) V1 [mV]", V1 * 1e3, ca["V1"])
check("(d) V2 [mV]", V2 * 1e3, ca["V2"])
check("(d) V3 [mV] (closed through W1)", V3a * 1e3, ca["V3"], atol=3.5)
check("(d) V3 [mV] (closed through W2)", V3b * 1e3, ca["V3"], atol=3.5)
check("(d) V1 - V2 = emf [mV]", (V1 - V2) * 1e3, emf * 1e3)
print(f"     page values: V1 = {V1*1e3:.4g} mV, V2 = {V2*1e3:.4g} mV, V3 = {V3a*1e3:.4g} mV, emf/2 = {emf*1e3/2:.4g} mV")

# (e) the correct statement is the one about the closed loop of the two meters' leads
html = open(os.path.join(PL, "question.html")).read()
why = re.search(r'answers-name="why".*?</pl-multiple-choice>', html, re.S).group(0)
answers = re.findall(r'<pl-answer correct="(true|false)"[^>]*>(.*?)</pl-answer>', why, re.S)
mine_e = [c for c, t in answers if t.startswith("Together, the two meters' leads form a closed loop")]
ok = mine_e == ["true"] and sum(c == "true" for c, _ in answers) == 1
fails += not ok
print(f"{'PASS' if ok else 'FAIL'} (e) correct choice = 'the two meters' leads form a closed loop around the changing flux'")

# (f) solenoid in the triangle named by sol_half; recompute V3 with all of d(flux)/dt inside that triangle
sol_tri = [X, W1, Y] if p["sol_half"] == 1 else [X, W2, Y]
centroid = tuple(np.mean([corner[k] for k in sol_tri], axis=0))
total_rate = beta * s * s                       # same d(flux)/dt as before


def point_in_poly(pt, poly):
    x, y = pt
    inside = False
    for i in range(len(poly)):
        (x0, y0), (x1, y1) = poly[i], poly[(i + 1) % len(poly)]
        if (y0 > y) != (y1 > y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0):
            inside = not inside
    return inside


def solenoid(poly):
    if abs(signed_area(poly)) < 1e-15:
        return 0.0
    sgn = 1 if signed_area(poly) > 0 else -1
    return sgn * total_rate if point_in_poly(centroid, poly) else 0.0


V1f = reading([corner[X], corner[W1], corner[Y]], [Y, W1, X], solenoid)
V2f = reading([corner[X], corner[W2], corner[Y]], [Y, W2, X], solenoid)
V3f = reading([corner[X], corner[Y]], [Y, W1, X], solenoid)
V3f_b = reading([corner[X], corner[Y]], [Y, W2, X], solenoid)
ok = abs(V3f - V3f_b) < 1e-12
fails += not ok
print(f"{'PASS' if ok else 'FAIL'} (f) V3 is the same whichever branch closes it: {V3f*1e3:.4g} mV")
choices = p["f_choices"]
right = [c for c in choices if c["correct"] == "true"]
target = "V_3 = V_1" if abs(V3f - V1f) < 1e-12 else ("V_3 = V_2" if abs(V3f - V2f) < 1e-12 else "?")
ok = len(right) == 1 and right[0]["text"].startswith("$" + target) and abs(V1f - V1) < 1e-12 and abs(V2f - V2) < 1e-12
fails += not ok
print(f"{'PASS' if ok else 'FAIL'} (f) correct choice: {target} = {V3f*1e3:.4g} mV  (V1, V2 unchanged: {V1f*1e3:.4g}, {V2f*1e3:.4g} mV)")

print("ALL PASS" if not fails else f"{fails} FAIL")
sys.exit(1 if fails else 0)
