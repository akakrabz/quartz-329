"""Check for content/prairielearn/2-magnetostatics/ampere-symmetry-toroid.md (seed 1808).

Own route:
  * H_phi in the core by Biot-Savart summed over the N discrete rectangular turns (each side cut into short
    chords), compared with the PrairieLearn key; the same sum at the point P above the core must be ~0.
  * Psi through one turn by a 2-D numerical integral of B_phi over the rectangle (scipy dblquad of the
    Ampere-law field), compared with the key.
  * MC / matching / checkbox: the options this page calls correct must be the ones marked correct.
"""
import importlib.util
import math
import random
import sys

import numpy as np
from scipy import integrate

SEED = 1808
QDIR = "/home/claude/akakrabz/pl-ece329/questions/magnetostatics/ampere-symmetry-toroid"
MU0 = 4e-7 * math.pi
fails = 0


def report(name, ok, detail):
    global fails
    print(("PASS" if ok else "FAIL"), name, detail)
    if not ok:
        fails += 1


spec = importlib.util.spec_from_file_location("server", QDIR + "/server.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
random.seed(SEED)
np.random.seed(SEED % (2**32 - 1))
data = {"params": {}, "correct_answers": {}, "variant_seed": SEED, "options": {}}
mod.generate(data)
p, ca = data["params"], data["correct_answers"]

N, I = int(p["N"]), float(p["I"])
a, b, h, r0 = (float(p[k]) * 1e-2 for k in ("a_cm", "b_cm", "h_cm", "r0_cm"))
s = p["s"]  # +1: inner-wall current along +z; -1: along -z
print(f"variant: N={N} I={I} a={a} b={b} h={h} r0={r0} s={s} region={p['region']} rP={p['rP_cm']} zP={p['zP_cm']}")


# ---------- Biot-Savart over the discrete winding
def winding_points(nper=60):
    """Polyline chords of all N rectangular turns; current along s*z on the inner wall."""
    starts, dls = [], []
    for k in range(N):
        ph = 2 * math.pi * (k + 0.5) / N
        er = np.array([math.cos(ph), math.sin(ph), 0.0])
        ez = np.array([0.0, 0.0, 1.0])
        # corners, traversed so that the inner wall carries current along s*z
        if s > 0:   # inner wall up, top face outward, outer wall down, bottom face inward
            corners = [a * er - h / 2 * ez, a * er + h / 2 * ez, b * er + h / 2 * ez, b * er - h / 2 * ez]
        else:       # inner wall down, bottom face outward, outer wall up, top face inward
            corners = [a * er + h / 2 * ez, a * er - h / 2 * ez, b * er - h / 2 * ez, b * er + h / 2 * ez]
        for i in range(4):
            P0, P1 = corners[i], corners[(i + 1) % 4]
            t = np.linspace(0, 1, nper + 1)[:, None]
            pts = P0 * (1 - t) + P1 * t
            starts.append(0.5 * (pts[1:] + pts[:-1]))
            dls.append(np.diff(pts, axis=0))
    return np.vstack(starts), np.vstack(dls)


mid, dl = winding_points()


def H_at(x, y, z):
    R = np.array([x, y, z])[None, :] - mid
    Rn = np.linalg.norm(R, axis=1)[:, None]
    return I / (4 * math.pi) * np.sum(np.cross(dl, R) / Rn ** 3, axis=0)


# field point in the core at phi between two turns' planes (phi = 0 lies midway between turns k=N-1 and k=0)
Hc = H_at(r0, 0.0, 0.0)          # at phi = 0, phi-hat = +y
Hphi_bs = Hc[1]
report("(b) H_phi [A/m]", abs(Hphi_bs - ca["H"]) <= 0.01 * abs(ca["H"]),
       f"Biot-Savart over {N} turns: {Hphi_bs:.6g}   PL key: {ca['H']:.6g}   closed form -NI/(2 pi r) = "
       f"{s * N * I / (2 * math.pi * r0):.6g}")

# ---------- flux by numerical integration of mu0*H_phi(r) over the rectangle (normal +phi)
Psi_num, _ = integrate.dblquad(lambda z, r: MU0 * s * N * I / (2 * math.pi * r), a, b, -h / 2, h / 2)
report("(b) Psi [uWb]", abs(Psi_num * 1e6 - ca["Psi"]) <= 0.01 * abs(ca["Psi"]),
       f"dblquad: {Psi_num * 1e6:.6g}   PL key: {ca['Psi']:.6g}")
# and the flux through one turn straight from the Biot-Savart field (coarse grid, midpoint rule)
rr = np.linspace(a, b, 9)[:-1] + (b - a) / 16
zz = np.linspace(-h / 2, h / 2, 7)[:-1] + h / 12
Psi_bs = sum(MU0 * H_at(r, 0, z)[1] * (b - a) / 8 * h / 6 for r in rr for z in zz)
report("(b) Psi from Biot-Savart grid [uWb]", abs(Psi_bs * 1e6 - ca["Psi"]) <= 0.01 * abs(ca["Psi"]),
       f"midpoint sum of Biot-Savart B_phi: {Psi_bs * 1e6:.6g}")

# ---------- (c) the point P: H ~ 0 compared with the core value
rP, zP = p["rP_cm"] * 1e-2, p["zP_cm"] * 1e-2
HP = H_at(rP, 0.0, zP)
Hfull = N * I / (2 * math.pi * rP)
report("(c) |H| at P small", np.linalg.norm(HP) < 0.01 * Hfull,
       f"|H(P)| by Biot-Savart = {np.linalg.norm(HP):.3g} A/m vs NI/(2 pi rP) = {Hfull:.6g} A/m")
key_c = {ch["key"]: ch["correct"] for ch in p["out_choices"]}
report("(c) correct option = 'H = 0, no wire pierces the disk'",
       key_c["zero_right"] == "true" and p["region"] == "above" and
       [c for c in p["out_choices"] if c["key"] == "zero_right"][0]["reason"] == "none"
       and sum(v == "true" for v in key_c.values()) == 1, str(key_c))

# ---------- (a) matching: my answers
mine = {
    "loop_far": "inv_r3", "tor_in": "inv_r", "coax_out": "zero", "two_in": "uniform", "two_out": "zero",
}
got = {m["id"]: m["key"] for m in p["match"]}
report("(a) matching", got == mine, f"PL: {got}")

# ---------- (d) direction of A
report("(d) A along the current, -x",
       p["wire_axis"] == "x" and p["wire_sgn"] == -1 and
       [c["correct"] for c in p["A_choices"] if c["key"] == "parallel"] == ["true"] and
       sum(c["correct"] == "true" for c in p["A_choices"]) == 1, f"axis={p['wire_axis']} sgn={p['wire_sgn']}")

# ---------- (e) checkbox: my verdicts
mine_e = {"toroid_uniform": False, "poisson": True, "units": True, "a_zero": False, "ampere_alone": False}
got_e = {f["key"]: f["truth"] for f in p["facts"]}
report("(e) select-all verdicts", got_e == mine_e, f"PL: {got_e}")
# numerical support for the toroid_uniform verdict: H at the inner and outer walls
Ha, Hb = H_at(a + 1e-3, 0, 0)[1], H_at(b - 1e-3, 0, 0)[1]
report("(e) H not uniform over the core", abs(Ha / Hb) > 1.05,
       f"H_phi just inside r=a: {Ha:.5g}, just inside r=b: {Hb:.5g}, ratio {Ha / Hb:.4g}")

print(f"\nnumbers for the page: H = {ca['H']:.4g} A/m, Psi = {ca['Psi']:.4g} uWb, "
      f"NI/(2 pi rP) = {Hfull:.4g} A/m, b/a = {b / a:.4g}, ln(b/a) = {math.log(b / a):.5g}")
sys.exit(1 if fails else 0)
