"""Build-20 check: worked variant of midterm2/vector-potential-sheet, seed 3282 (the y^2 case: a volume current).

Own route: A(x, y, z) as a Python function; div A, B = curl A, J = curl(B/mu0) and E = -dA/dt all by central
finite differences, evaluated at the two field points. The multiple-choice keys are matched against the signs
those numbers give.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from m2_ampere_faraday_util import Checker, load  # noqa: E402

NAME, SEED, TOPIC = "vector-potential-sheet", 3282, "midterm2"
data = load(TOPIC, NAME, SEED)
p, ca = data["params"], data["correct_answers"]
MU0 = 4e-7 * math.pi
AX = "xyz"
assert (p["a"], p["u"], p["mode"]) == ("z", "y", "sq")
k, beta = p["k"] * 1e-3, p["beta"] * 1e-3           # T/m and T/(m s)


def A(r, t=0.0):
    """vector potential in Wb/m at r = (x, y, z) in m."""
    return [0.0, 0.0, (k + beta * t) * r[1] ** 2]


def d(F, r, i, comp, h=1e-4):
    rp, rm = list(r), list(r)
    rp[i] += h
    rm[i] -= h
    return (F(rp)[comp] - F(rm)[comp]) / (2 * h)


def curl(F, r):
    return [d(F, r, 1, 2) - d(F, r, 2, 1), d(F, r, 2, 0) - d(F, r, 0, 2), d(F, r, 0, 1) - d(F, r, 1, 0)]


def div(F, r):
    return sum(d(F, r, i, i) for i in range(3))


P1 = [p["P1"][a] for a in AX]
P2 = [p["P2"][a] for a in AX]
chk = Checker(NAME, SEED)

divs = [div(A, P1), div(A, P2), div(A, [0.3, -1.1, 0.7])]
chk.true(f"(a) div A = 0 at three points (largest {max(map(abs, divs)):.1e} T)", max(map(abs, divs)) < 1e-9)
mine_a = [ch["text"] for ch in p["div_choices"] if "= 0$ everywhere" in ch["text"]]
chk.mc("(a) divergence option", mine_a, [ch["text"] for ch in p["div_choices"] if ch["correct"] == "true"])

for lab, P in (("1", P1), ("2", P2)):
    B = curl(A, P)
    for i, a in enumerate(AX):
        chk.num(f"(b) B_{a}(P{lab}) [mT]", B[i] * 1e3, ca[f"B{lab}{a}"], 0.01, 1e-4)


def Hfield(r):
    return [b / MU0 for b in curl(A, r)]


J1 = [curl(Hfield, P1)[i] for i in range(3)]       # nested finite differences
J2 = [curl(Hfield, P2)[i] for i in range(3)]
Jmag = math.sqrt(sum(j * j for j in J1)) / 1e3
chk.num("(c) |J| at P1 [kA/m^2]", Jmag, ca["Jmag"], 0.01, 1e-6)
chk.num("(c) |J| at P2 [kA/m^2] (uniform)", math.sqrt(sum(j * j for j in J2)) / 1e3, ca["Jmag"], 0.01, 1e-6)
chk.true(f"(c) J has only a z-component (J1 = {[round(j, 3) for j in J1]} A/m^2)", abs(J1[0]) < 1e-3 * abs(J1[2]) and abs(J1[1]) < 1e-3 * abs(J1[2]))
lapA = (A([0, 1e-3, 0])[2] - 2 * A([0, 0, 0])[2] + A([0, -1e-3, 0])[2]) / 1e-6
chk.num("(c) cross-check -lap(A_z)/mu0 [kA/m^2]", -lapA / MU0 / 1e3, J1[2] / 1e3, 1e-4, 1e-6, ref="J_z from curl H")

sJ = "+" if J1[2] > 0 else "-"
mine_d = [ch["text"] for ch in p["dir_choices"] if ch["text"].startswith(f"${sJ}\\hat{{z}}$:")]
chk.mc("(d) direction of J", mine_d, [ch["text"] for ch in p["dir_choices"] if ch["correct"] == "true"])

tau = 1e-3
E1 = [-(A(P1, 1.0 + tau)[i] - A(P1, 1.0 - tau)[i]) / (2 * tau) for i in range(3)]
chk.num("(e) E_z(P1) [mV/m]", E1[2] * 1e3, ca["E1"], 0.01, 1e-6)

chk.done()
