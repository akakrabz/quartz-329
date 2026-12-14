"""Check for content/prairielearn/2-magnetostatics/biot-savart-arcs.md (seed 5146).

Own route: the loop is rebuilt as a polyline following the current, and B at O is summed element by element
(dB = mu0 I dl x R / (4 pi |R|^3), R from the element to O), piece by piece. The MC keys and the select-all
verdicts this page states are compared with the ones PrairieLearn marks correct; several verdicts are also
tested numerically (scaling, halving theta, reversing I, swapping the cross product).
"""
import importlib.util
import math
import random
import sys

import numpy as np

SEED = 5146
QDIR = "/home/claude/akakrabz/pl-ece329/questions/magnetostatics/biot-savart-arcs"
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
print(f"variant: shape={p['shape']} theta={p['theta_deg']} I={p['I']} R={p['R']} cm ccw={p['ccw']}")


def poly_line(P, Q, n=4000):
    t = np.linspace(0, 1, n + 1)[:, None]
    return np.asarray(P, float) * (1 - t) + np.asarray(Q, float) * t


def poly_arc(a, ph0, ph1, n=20000):
    ph = np.linspace(ph0, ph1, n + 1)
    return np.stack([a * np.cos(ph), a * np.sin(ph), 0 * ph], axis=1)


def B_O(pts, I, swap=False):
    dl = np.diff(pts, axis=0)
    mid = 0.5 * (pts[1:] + pts[:-1])
    R = -mid                                   # from element to O
    Rn = np.linalg.norm(R, axis=1)[:, None]
    c = np.cross(R, dl) if swap else np.cross(dl, R)
    return MU0 * I / (4 * math.pi) * (c / Rn ** 3).sum(axis=0)


def sector_pieces(R, th, ccw):
    e = np.array([math.cos(th), math.sin(th), 0.0])
    pcs = [("segment on x axis", poly_line([1e-9, 0, 0], [R, 0, 0])),
           ("arc", poly_arc(R, 0.0, th)),
           ("segment on ray theta", poly_line(R * e, 1e-9 * e))]
    if not ccw:
        pcs = [(n, q[::-1]) for n, q in reversed(pcs)]
    return pcs


def total(R, th, I, ccw, swap=False):
    return sum(B_O(q, I, swap) for _, q in sector_pieces(R, th, ccw))


R, th, I, ccw = p["R"] * 1e-2, math.radians(p["theta_deg"]), float(p["I"]), p["ccw"]
pieces = {n: B_O(q, I) for n, q in sector_pieces(R, th, ccw)}
for n, v in pieces.items():
    print(f"   piece {n:22s}: B = ({v[0]:.3e}, {v[1]:.3e}, {v[2]:.6e}) T")
Bt = sum(pieces.values())
report("(a) B_z(O) [uT]", abs(Bt[2] * 1e6 - ca["Bz"]) <= 0.01 * abs(ca["Bz"]),
       f"numerical Biot-Savart: {Bt[2] * 1e6:.6g}   PL key: {ca['Bz']:.6g}   "
       f"closed form mu0 I theta/(4 pi R) = {MU0 * I * th / (4 * math.pi * R) * 1e6:.6g}")
report("(a) in-plane components zero", abs(Bt[0]) < 1e-12 and abs(Bt[1]) < 1e-12, f"Bx={Bt[0]:.2e} By={Bt[1]:.2e}")

# (b) segments contribute nothing
seg_zero = all(np.linalg.norm(pieces[n]) < 1e-15 for n in pieces if n.startswith("segment"))
key_b = [c for c in p["seg_choices"] if c["correct"] == "true"]
report("(b) segments give zero; the 'Nothing: each straight segment lies on a line through O' option is the key",
       seg_zero and len(key_b) == 1 and key_b[0]["text"].startswith("Nothing: each straight segment"),
       f"|B_seg| = {[float(np.linalg.norm(pieces[n])) for n in pieces if n.startswith('segment')]}")

# (c) direction +z
key_c = [c for c in p["dir_choices"] if c["correct"] == "true"]
report("(c) direction +z", Bt[2] > 0 and len(key_c) == 1 and key_c[0]["text"].startswith(r"$+\hat{z}$"),
       f"B_z sign {np.sign(Bt[2]):+.0f}; key: {key_c[0]['text']}")

# (d) all 14 pool verdicts as stated on the page
mine = {"perp": True, "Rhat": True, "reverse": True, "arc": True, "online": True, "superpose": True,
        "scale": True, "halftheta": True, "order": False, "ampere": False, "longer": False, "inverseR": False,
        "work": False, "planeseg": False}
got = {s["id"]: s["correct"] == "true" for s in p["pool"]}
report("(d) pool verdicts (14 statements)", got == mine, f"PL: {got}")
# numerical support
B1 = total(R, th, I, ccw)[2]
report("(d) 'scale' numerically", abs(total(2 * R, th, I, ccw)[2] / B1 - 0.5) < 1e-3, "B(2R)/B(R) = %.5f" % (total(2 * R, th, I, ccw)[2] / B1))
report("(d) 'halftheta' numerically", abs(total(R, th / 2, I, ccw)[2] / B1 - 0.5) < 1e-3, "B(theta/2)/B(theta) = %.5f" % (total(R, th / 2, I, ccw)[2] / B1))
report("(d) 'reverse' numerically", abs(total(R, th, I, not ccw)[2] / B1 + 1) < 1e-3, "B(reversed)/B = %.5f" % (total(R, th, I, not ccw)[2] / B1))
report("(d) 'order' numerically false", abs(total(R, th, I, ccw, swap=True)[2] / B1 + 1) < 1e-3, "B(R x dl)/B(dl x R) = %.5f" % (total(R, th, I, ccw, swap=True)[2] / B1))
full = B_O(poly_arc(R, 0, 2 * math.pi), I)[2]
report("(d) 'arc' full loop = mu0 I/(2a)", abs(full / (MU0 * I / (2 * R)) - 1) < 1e-4, f"{full:.6e} vs {MU0 * I / (2 * R):.6e}")

print(f"\nnumbers for the page: theta = {th:.5f} rad, B_z = {ca['Bz']:.4g} uT, "
      f"full-loop value mu0 I/(2R) = {MU0 * I / (2 * R) * 1e6:.4g} uT")
sys.exit(1 if fails else 0)
