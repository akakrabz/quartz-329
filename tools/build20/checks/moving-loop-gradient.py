"""Build-20 check: worked variant of midterm2/moving-loop-gradient, seed 6198.

Own route: the full field B(x, y, z) (both components) integrated numerically over the square loop
(midpoint grid) wherever the loop is; d S from the vector area of the corners taken in the stated circulation;
the emf both as -dPsi/dt (finite difference) and as the motional integral of (v x B) . dl around the edges.
Part (a): for each of the five listed mountings (normal and velocity written down by hand from the statement),
does the numerically integrated flux change? Run with --fig to print the figure block.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from m2_ampere_faraday_util import Checker, figure_block, load, preview_png, question_svgs  # noqa: E402

NAME, SEED, TOPIC = "moving-loop-gradient", 6198, "midterm2"
data = load(TOPIC, NAME, SEED)
p, ca = data["params"], data["correct_answers"]
assert (p["b"], p["g"], p["sig"], p["s_C"]) == ("y", "z", -1, -1)
B0, L, s, R, v, z0, t1 = p["B0"] * 1e-6, p["L"], p["s"], p["R"], p["v"], p["g0"], p["t1"]


def B(r):
    x, y, z = r
    return [0.0, -B0 * (1 + z / L), -B0 * y / L]


def add(a, b, k=1.0):
    return [ai + k * bi for ai, bi in zip(a, b)]


def dot(a, b):
    return sum(ai * bi for ai, bi in zip(a, b))


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def norm(a):
    m = math.sqrt(dot(a, a))
    return [ai / m for ai in a]


def flux(centre, n, N=60):
    """flux of B through a square of side s centred at `centre` with unit normal n (dS along n)."""
    n = norm(n)
    helper = [1.0, 0.0, 0.0] if abs(n[0]) < 0.9 else [0.0, 0.0, 1.0]
    e1 = norm(cross(n, helper))
    e2 = cross(n, e1)
    h = s / N
    tot = 0.0
    for i in range(N):
        for j in range(N):
            r = add(add(centre, e1, (i + 0.5) * h - s / 2), e2, (j + 0.5) * h - s / 2)
            tot += dot(B(r), n) * h * h
    return tot


chk = Checker(NAME, SEED)

# (a) the five mountings shown in this variant, written down from the statement: (normal, velocity in m/s)
r2 = 1 / math.sqrt(2)
cases = {
    "moving along $\\hat{y}$ instead": ([0, 1, 0], [0, 5, 0]),
    "moving along $\\hat{x}$ instead": ([0, 1, 0], [5, 0, 0]),
    "Normal along $(\\hat{y}+\\hat{x})/\\sqrt{2}$, moving with the given": ([r2, r2, 0], [0, 0, v]),
    "moving along $(\\hat{z}+\\hat{x})/\\sqrt{2}$": ([0, 1, 0], [5 * r2, 0, 5 * r2]),
    "Normal along $\\hat{x}$": ([1, 0, 0], [0, 0, v]),
}
mine_a = []
for ch in p["orient"]:
    key = [k for k in cases if k in ch["text"]]
    assert len(key) == 1, ch["text"]
    n, vel = cases[key[0]]
    c0 = [0.0, 0.0, z0]
    dpsi = flux(add(c0, vel, 0.3), n) - flux(c0, n)
    print(f"     (a) {key[0]!r}: flux change over 0.3 s = {dpsi * 1e6:+.4f} uWb")
    if abs(dpsi) < 1e-12:
        mine_a.append(ch["text"])
chk.mc("(a) mountings with no induced current", mine_a, [ch["text"] for ch in p["orient"] if ch["correct"] == "true"])

# (b)-(e): loop in the plane y = 0, circulation clockwise seen from +y.
# Screen seen from +y: right = +z, up = +x. Clockwise corners: top-left, top-right, bottom-right, bottom-left.
def corners(zc):
    return [[s / 2, 0, zc - s / 2], [s / 2, 0, zc + s / 2], [-s / 2, 0, zc + s / 2], [-s / 2, 0, zc - s / 2]]


Svec = [0.0, 0.0, 0.0]
cs = corners(0.0)
for i in range(4):
    Svec = add(Svec, cross(cs[i], cs[(i + 1) % 4]), 0.5)
chk.true(f"d S of the clockwise circulation (seen from +y) is along -y: vector area {Svec}", Svec[1] < 0 and abs(Svec[0]) + abs(Svec[2]) < 1e-12)
nC = norm(Svec)


def zc(t):
    return z0 + v * t


Psi1 = flux([0, 0, zc(t1)], nC)
chk.num("(b) Psi(t1) [uWb]", Psi1 * 1e6, ca["Psi"], 0.01, 1e-6)
dt = 1e-3
emfs = [-(flux([0, 0, zc(t + dt)], nC) - flux([0, 0, zc(t - dt)], nC)) / (2 * dt) for t in (0.0, t1, 0.5)]
chk.num("(c) emf = -dPsi/dt at t1 [uV]", emfs[1] * 1e6, ca["emf"], 0.01, 1e-6)


def motional(t, M=400):
    """sum over the four edges of (v x B) . dl, traversed along C."""
    cs = corners(zc(t))
    vel = [0, 0, v]
    tot = 0.0
    for i in range(4):
        a, b = cs[i], cs[(i + 1) % 4]
        dl = [(bi - ai) / M for ai, bi in zip(a, b)]
        for k in range(M):
            r = add(a, dl, k + 0.5)
            tot += dot(cross(vel, B(r)), dl)
    return tot


chk.num("(c) emf by the motional integral at t1 [uV]", motional(t1) * 1e6, emfs[1] * 1e6, 1e-6, 1e-9, ref="-dPsi/dt")
sense = "clockwise" if emfs[1] > 0 else "counterclockwise"      # positive emf drives current along C (clockwise)
mine_c = [ch["text"] for ch in p["sense_choices"] if ch["text"] == f"{sense} as seen from $+y$"]
chk.mc("(c) sense of the induced current", mine_c, [ch["text"] for ch in p["sense_choices"] if ch["correct"] == "true"])
const = max(emfs) - min(emfs)
chk.true(f"(d) emf the same at t = 0, t1, 0.5 s (spread {const * 1e6:.1e} uV)", abs(const) < 1e-9 * 1e-3 + 1e-12)
mine_d = [ch["text"] for ch in p["time_choices"] if ch["text"].startswith("It is constant")]
chk.mc("(d) time dependence", mine_d, [ch["text"] for ch in p["time_choices"] if ch["correct"] == "true"])
chk.num("(e) I = emf/R [uA]", emfs[1] / R * 1e6, ca["I"], 0.01, 1e-6)

if "--fig" in sys.argv:
    q = question_svgs(TOPIC, NAME, data)[0]
    preview_png(q, "/tmp/loop_q.png", width=600)
    print(figure_block(q, "The variant's figure: view from $+y$, with $z$ to the right and $x$ up. The crosses mark "
                          "$\\mathbf{B}$ into the page (along $-\\hat y$), growing toward $+z$; the loop moves left "
                          "(toward $-z$); the arrow on its top edge shows the circulation $C$, clockwise."))

chk.done()
