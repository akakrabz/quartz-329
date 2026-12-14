#!/usr/bin/env python3
"""Check for content/prairielearn/2-magnetostatics/current-sheets-superposition.md (seed 7423).

Runs generate() with the seed as tools/render_question.py does, then recomputes every answer by a different
route from the page's 1/2 Js x n rule: each sheet is cut into line currents dI = Js dy' (width W = 2e6 m), and
the field of each filament, mu0 dI/(2 pi rho) phi_hat, is integrated numerically at a test point in each region.
The force per unit area on sheet 2 is Js2 z_hat x B1 with B1 from the same numerical integral.
"""
import importlib.util, math, random, re, sys
import numpy as np
from scipy.integrate import quad

PL = "/home/claude/akakrabz/pl-ece329/questions/magnetostatics/current-sheets-superposition"
SEED = 7423
MU0 = 4e-7 * math.pi

spec = importlib.util.spec_from_file_location("server", PL + "/server.py")
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
random.seed(SEED); np.random.seed(SEED % (2**32 - 1))
data = {"params": {}, "correct_answers": {}, "variant_seed": SEED, "options": {}}
mod.generate(data)
p, ca = data["params"], data["correct_answers"]
RTOL = 0.01
ATOL = {"Hleft": 1e-6, "Hmid": 1e-6, "Hright": 1e-6, "fx": 1e-9}

Js1, Js2, d = float(p["Js1"]), float(p["Js2"]), float(p["d"])
assert (p["Js1"], p["Js2"], p["d"]) == (4, 8, 1), "page was written for Js1 = 4, Js2 = 8 A/m, d = 1 m"
W = 2e6

def Hvec_sheet(Js, xs, x, y=0.0):
    """H (x,y components) at (x, y) from a sheet Js z_hat on the plane x = xs, |y'| < W/2."""
    def comp(yp, k):
        dx, dy = x - xs, y - yp
        rho2 = dx * dx + dy * dy
        # phi_hat for a +z filament = z_hat x rho_hat = (-dy, dx)/rho
        return Js / (2 * math.pi) * ((-dy) if k == 0 else dx) / rho2
    # integrate in log-spaced pieces on each side of the foot point y' = y (the integrand is a Lorentzian)
    s0 = abs(x - xs)
    edges = [0.0] + [s0 * 10.0**k for k in range(-3, 40) if s0 * 10.0**k < W / 2] + [W / 2]
    out = []
    for k in (0, 1):
        tot = 0.0
        for lo, hi in zip(edges[:-1], edges[1:]):
            tot += quad(comp, y + lo, y + hi, args=(k,), limit=200)[0]
            tot += quad(comp, y - hi, y - lo, args=(k,), limit=200)[0]
        out.append(tot)
    return np.array(out)

def Htot(x):
    return Hvec_sheet(Js1, 0.0, x) + Hvec_sheet(Js2, d, x)

mine = {"Hleft": Htot(-0.7 * d)[1], "Hmid": Htot(0.37 * d)[1], "Hright": Htot(1.8 * d)[1]}
# force on sheet 2: only sheet 1's field acts (a sheet exerts no net force on itself)
B1 = MU0 * Hvec_sheet(Js1, 0.0, d)
f = np.cross(np.array([0, 0, Js2]), np.array([B1[0], B1[1], 0.0]))
mine["fx"] = f[0] * 1e6          # uN/m^2

fails = 0
for k, v in mine.items():
    ref = ca[k]
    ok = abs(v - ref) <= max(RTOL * abs(ref), ATOL[k])
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {k:6s} mine = {v:.6g}   PL = {ref:.6g}")

# H_x must vanish (the field has only a y component)
hx_max = max(abs(Htot(x)[0]) for x in (-0.7 * d, 0.37 * d, 1.8 * d))
ok = hx_max < 1e-6
fails += not ok
print(f"{'PASS' if ok else 'FAIL'}  H_x = 0 in every region (max |H_x| = {hx_max:.2e})")

# (e) sheet 1 alone, x > 0: direction of its field
h = Hvec_sheet(Js1, 0.0, 0.5)
mine_dir = r"$+\hat{y}$" if h[1] > 0 else r"$-\hat{y}$"
html = open(PL + "/question.html").read()
block = re.search(r'answers-name="dir1".*?</pl-multiple-choice>', html, re.S).group(0)
correct_tpl = re.findall(r'<pl-answer correct="true">(.*?)</pl-answer>', block)
assert correct_tpl == ["{{{params.dir_correct}}}"]
ok = p["dir_correct"] == mine_dir
fails += not ok
print(f"{'PASS' if ok else 'FAIL'}  dir1   mine = {mine_dir}   PL = {p['dir_correct']}")

# numbers quoted on the page: one-sheet contributions, jumps, and the wrong-field traps for the force
print(f"INFO  sheet 1 alone: {Hvec_sheet(Js1, 0.0, -0.5)[1]:+.4g} / {Hvec_sheet(Js1, 0.0, 0.5)[1]:+.4g} A/m; "
      f"sheet 2 alone: {Hvec_sheet(Js2, d, d - 0.5)[1]:+.4g} / {Hvec_sheet(Js2, d, d + 0.5)[1]:+.4g} A/m")
print(f"INFO  jumps: at sheet 1 {mine['Hmid'] - mine['Hleft']:.4g} A/m, at sheet 2 {mine['Hright'] - mine['Hmid']:.4g} A/m")
for lab, Hy in (("left-side total", mine["Hmid"]), ("right-side total", mine["Hright"])):
    print(f"INFO  trap: force with the {lab} H_y = {Hy:+.4g} A/m: f_x = {-Js2 * MU0 * Hy * 1e6:+.4g} uN/m^2")
print(f"INFO  f_x in N/m^2 = {mine['fx']*1e-6:.5g}")
print(f"\n{len(mine) + 2 - fails} PASS, {fails} FAIL")
sys.exit(1 if fails else 0)
