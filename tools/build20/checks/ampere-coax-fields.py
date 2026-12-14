#!/usr/bin/env python3
"""Check for content/prairielearn/2-magnetostatics/ampere-coax-fields.md (seed 9308).

Runs the question's generate() with the seed exactly as tools/render_question.py does, then recomputes every
answer independently: I_enc(r) by numerically integrating the uniform current densities over the disc of radius r
(not the closed-form area fractions), then H_phi = I_enc / (2 pi r).
"""
import importlib.util, math, random, sys
import numpy as np
from scipy.integrate import quad

PL = "/home/claude/akakrabz/pl-ece329/questions/magnetostatics/ampere-coax-fields"
SEED = 9308

spec = importlib.util.spec_from_file_location("server", PL + "/server.py")
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
random.seed(SEED); np.random.seed(SEED % (2**32 - 1))
data = {"params": {}, "correct_answers": {}, "variant_seed": SEED, "options": {}}
mod.generate(data)
p, ca = data["params"], data["correct_answers"]
RTOL, ATOL = 0.01, 1e-6

a, b, c, I = p["a_mm"] * 1e-3, p["b_mm"] * 1e-3, p["c_mm"] * 1e-3, float(p["I"])
assert (p["a_mm"], p["b_mm"], p["c_mm"], p["I"]) == (1, 3, 5, 5), "page was written for a=1, b=3, c=5 mm, I=5 A"
r_pts = [float(p[k]) * 1e-3 for k in ("r1_mm", "r2_mm", "r3_mm", "r4_mm")]
assert [round(r * 1e3, 6) for r in r_pts] == [0.5, 2.0, 4.0, 10.0]

def Jz(rr, shell_sign):
    if rr < a:
        return I / (math.pi * a * a)
    if b < rr < c:
        return shell_sign * I / (math.pi * (c * c - b * b))
    return 0.0

def Ienc(r, shell_sign=-1):
    pts = [x for x in (a, b, c) if x < r]
    val, _ = quad(lambda rr: Jz(rr, shell_sign) * 2 * math.pi * rr, 0, r, points=pts or None, limit=200)
    return val

def H(r, shell_sign=-1):
    return Ienc(r, shell_sign) / (2 * math.pi * r)

mine = {
    "H1": H(r_pts[0]), "H2": H(r_pts[1]), "H3": H(r_pts[2]), "H4": H(r_pts[3]),
    "H4same": H(r_pts[3], +1),
}
extra = {"Ienc3 (A)": (Ienc(r_pts[2]), float(p["Ienc3_str"]))}

fails = 0
for k, v in mine.items():
    ref = ca[k]
    ok = abs(v - ref) <= max(RTOL * abs(ref), ATOL)
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {k:7s} mine = {v:.6g}   PL = {ref:.6g}")
for k, (v, ref) in extra.items():
    ok = abs(v - ref) <= 0.001 * abs(ref)
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {k:7s} mine = {v:.6g}   PL = {ref:.6g}")

# (f) multiple choice: right-hand rule. B from a +z line current at (r, 0, 0) is along z x r_hat = +y,
# i.e. counterclockwise seen from +z.  Check the sign numerically with Biot-Savart for a long +z wire.
zz = np.linspace(-200, 200, 400001); dz = zz[1] - zz[0]
R = np.stack([np.full_like(zz, 1.0), np.zeros_like(zz), -zz], axis=1)
dl = np.array([0, 0, 1.0])
Bvec = (np.cross(dl, R) / (np.linalg.norm(R, axis=1)[:, None] ** 3)).sum(axis=0) * dz
ccw = Bvec[1] > 0
import re
html = open(PL + "/question.html").read()
block = re.search(r'answers-name="sense".*?</pl-multiple-choice>', html, re.S).group(0)
correct = re.findall(r'<pl-answer correct="true">(.*?)</pl-answer>', block)
ok = ccw and len(correct) == 1 and correct[0].startswith("counterclockwise")
fails += not ok
print(f"{'PASS' if ok else 'FAIL'}  sense   mine = counterclockwise   PL = {correct}")

# numbers quoted in the page's Traps section (wrong routes)
print(f"INFO  trap: whole I inside the core at r1: {I/(2*math.pi*r_pts[0]):.6g} A/m")
lin = I - I * (r_pts[2] - b) / (c - b)
print(f"INFO  trap: linear shell fraction at r3: I_enc = {lin:.6g} A, H = {lin/(2*math.pi*r_pts[2]):.6g} A/m")
print(f"INFO  example b=2a, c=3a, r=2.5a: I_enc/I = {(9-6.25)/(9-4):.4g}")
print(f"\n{len(mine) + len(extra) + 1 - fails} PASS, {fails} FAIL")
sys.exit(1 if fails else 0)
