"""Build-20 check: worked variant of midterm2/parallel-plate-line-inductance, seed 9986.

Own route: the two plates as sheets with H = 1/2 Js x n_hat (vector cross products, n_hat toward the field
point) evaluated in the gap and outside; B = mu_r mu0 H; the flux by a numerical integral of B over the d x l
rectangle the current path bounds; L = Psi/I; the energy by a numerical integral of 1/2 B.H over the gap
volume, cross-checked with 1/2 L I^2; M = (mu_r - 1) H and J_sM = M x n_out. Part (f) by recomputing the
whole chain for the rebuilt line. Run with --fig to print the figure block.
"""
import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from m2_ampere_faraday_util import Checker, figure_block, load, preview_png, question_svgs  # noqa: E402

NAME, SEED, TOPIC = "parallel-plate-line-inductance", 9986, "midterm2"
data = load(TOPIC, NAME, SEED)
p, ca = data["params"], data["correct_answers"]
MU0 = 4e-7 * math.pi
AX = "xyz"
assert (p["u"], p["out_plate"], p["mur"]) == ("x", "d", 10)


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def e(ax, s=1.0):
    return [s if a == ax else 0.0 for a in AX]


def chain(w, d, ell, I, mur):
    """returns Js(d), Js(0) (z-components), H vector in the gap, H outside, B, Psi, L, wm, W, JsM_z."""
    iu = AX.index(p["u"])
    Jd = [0, 0, I / w]            # outgoing plate at u = d carries +z current
    J0 = [0, 0, -I / w]

    def H_at(uu):
        Hd = cross(Jd, e(p["u"], 1.0 if uu > d else -1.0))
        H0 = cross(J0, e(p["u"], 1.0 if uu > 0 else -1.0))
        return [0.5 * (a + b) for a, b in zip(Hd, H0)]

    Hg = H_at(0.5 * d)
    Hout = max(abs(c) for c in H_at(3 * d) + H_at(-2 * d))
    mu = mur * MU0
    Bg = [mu * c for c in Hg]
    Bmag = math.sqrt(sum(c * c for c in Bg))
    # flux through the d x l rectangle in the (z, u) plane: midpoint sums over a grid (field uniform, but integrate anyway)
    N = 200
    normal = cross(e("z"), e(p["u"]))                      # normal to the (z, u) plane
    Psi = abs(sum(sum(b * n for b, n in zip(Bg, normal)) * (d / N) * (ell / N) for _ in range(N) for _ in range(N)))
    L = Psi / I
    wm = 0.5 * sum(b * h for b, h in zip(Bg, Hg))
    W = sum(wm * (w * d * ell) / N for _ in range(N))
    M = [(mur - 1) * c for c in Hg]
    JsM = cross(M, e(p["u"], 1.0))                          # face u = d of the filling, outward normal +u
    return Jd[2], J0[2], Hg, Hout, Bmag, Psi, L, wm, W, JsM, iu


w, d, ell, I = float(p["w_m"]), float(p["d_m"]), float(p["ell"]), float(p["I"])
Jd, J0, Hg, Hout, B, Psi, L, wm, W, JsM, iu = chain(w, d, ell, I, p["mur"])
chk = Checker(NAME, SEED)
chk.num("(a) J_s,z on the plate at x = d [A/m]", Jd, ca["Js_d"], 0.01, 1e-6)
chk.num("(a) J_s,z on the plate at x = 0 [A/m]", J0, ca["Js_0"], 0.01, 1e-6)
Hmag = math.sqrt(sum(c * c for c in Hg))
dirs = [i for i in range(3) if abs(Hg[i]) > 1e-9]
assert len(dirs) == 1
sgn = "+" if Hg[dirs[0]] > 0 else "-"
mine_b = [ch["text"] for ch in p["dir_choices"] if ch["text"] == f"${sgn}\\hat{{{AX[dirs[0]]}}}$"]
chk.mc(f"(b) direction of B in the gap (mine {sgn}{AX[dirs[0]]})", mine_b,
       [ch["text"] for ch in p["dir_choices"] if ch["correct"] == "true"])
chk.true(f"(b) H = 0 outside the plates (largest {Hout:.1e} A/m)", Hout < 1e-9)
chk.num("(b) |H| in the gap [A/m]", Hmag, ca["H"], 0.01, 1e-6)
chk.num("(b) |B| in the gap [mT]", B * 1e3, ca["B"], 0.01, 1e-6)
chk.num("(c) Psi [uWb]", Psi * 1e6, ca["Psi"], 0.01, 1e-6)
chk.num("(c) L [uH]", L * 1e6, ca["L"], 0.01, 1e-6)
chk.num("(d) w_m [J/m^3]", wm, ca["wm"], 0.01, 1e-6)
chk.num("(d) W [uJ]", W * 1e6, ca["W"], 0.01, 1e-6)
chk.num("(d) W = 1/2 L I^2 [uJ]", 0.5 * L * I * I * 1e6, W * 1e6, 1e-6, 1e-9, ref="field integral")
chk.num("(e) J_sM,z on the filling's face x = d [kA/m]", JsM[2] / 1e3, ca["JsM"], 0.01, 1e-6)
chk.true("(e) J_sM has only a z-component", abs(JsM[0]) < 1e-9 and abs(JsM[1]) < 1e-9)

kd, kI = Fraction(p["kd"]), Fraction(p["kI"])
_, _, _, _, B2, Psi2, L2, *_ = chain(w, d * float(kd), ell, I * float(kI), p["mur"])
ratios = [B2 / B, Psi2 / Psi, L2 / L]
fr = [Fraction(r).limit_denominator(12) for r in ratios]
print(f"     (f) rebuilt line: gap x {kd}, current x {kI}; ratios B {ratios[0]:.6f}, Psi {ratios[1]:.6f}, L {ratios[2]:.6f}")


def ftex(f):
    return str(f.numerator) if f.denominator == 1 else r"\tfrac{" + f"{f.numerator}" + "}{" + f"{f.denominator}" + "}"


want = f"$B\\times {ftex(fr[0])}$, $\\ \\Psi\\times {ftex(fr[1])}$, $\\ L\\times {ftex(fr[2])}$"
mine_f = [ch["text"] for ch in p["scale_choices"] if ch["text"] == want]
chk.mc("(f) scale factors", mine_f, [ch["text"] for ch in p["scale_choices"] if ch["correct"] == "true"])

if "--fig" in sys.argv:
    q = question_svgs(TOPIC, NAME, data)[0]
    preview_png(q, "/tmp/ppl_q.png", width=630)
    print(figure_block(q, "The variant's figure: side view in the $(z, x)$ plane. The source at $z = 0$ drives $I$ "
                          "along the top plate ($x = d$) to the short at $z = \\ell$; it returns along the bottom plate "
                          "($x = 0$). The shaded gap is the magnetic filling; the width $w$ runs along $y$, out of the page."))

chk.done()
