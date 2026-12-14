"""Check for content/prairielearn/6-midterm-3/two-component-wave.md (seed 3381).

Runs the question's generate() as tools/render_question.py does, then recomputes by its own route, in the time
domain: every offered phasor is turned back into a time function and compared with the printed field on a grid of
(t, w); H at the origin from u x E / eta with the instantaneous E; <S_w> as the numerical average of E x H over one
period; the polarization of every option in (d) and every row in (e) from the traced tip of E at a fixed point
(constant |E| -> circular, zero cross product -> linear, sign of u . (E x dE/dt) -> hand).
"""
import importlib.util
import math
import random
import re
import sys

import numpy as np

SEED = 3381
Q = "/home/claude/akakrabz/pl-ece329/questions/midterm3/two-component-wave"


def load(seed):
    spec = importlib.util.spec_from_file_location("server", Q + "/server.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(seed)
    np.random.seed(seed % (2**32 - 1))
    data = {"params": {}, "correct_answers": {}, "variant_seed": seed, "options": {}}
    mod.generate(data)
    return data


fails = 0


def chk(name, mine, pl, rtol=0.01, atol=1e-4):
    global fails
    ok = abs(mine - pl) <= max(rtol * abs(pl), atol)
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {name:10s} mine = {mine:.6g}   PL = {pl:.6g}")


def chk_key(name, mine, pl):
    global fails
    ok = mine == pl
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {name:10s} mine = {mine}   PL = {pl}")


d = load(SEED)
p, ca = d["params"], d["correct_answers"]
IDX = {"x": 0, "y": 1, "z": 2}
print("field:", p["field_tex"], " medium:", p["medium"])

# parse the printed field: E = a kA pi cos(wt -/+ beta w) + b kB pi sin(wt -/+ beta w +/- phi)
m = re.search(r"\\hat\{(\w)\}\\,(\d+)\\pi\\cos\(\\omega t ([+-]) \\beta (\w)\) \+ \\hat\{(\w)\}\\,(\d+)\\pi\\sin\(\\omega t [+-] \\beta \w ([+-])(\d+)\^\\circ\)", p["field_tex"])
a, kA, sg, w, b, kB, psg, ph = m.groups()
A, B = int(kA) * math.pi, int(kB) * math.pi
phi = math.radians(int(ph) * (1 if psg == "+" else -1))
s = 1 if sg == "-" else -1                  # wt - beta w travels toward +w
n = 1.0 if p["medium"] == "free space" else math.sqrt(float(re.search(r"epsilon_r = ([0-9.]+)", p["medium"]).group(1)))
eta = 120 * math.pi / n
beta = 1.0                                  # any positive value; only the sign pattern matters


def E_time(t, xw):                          # omega = 1
    th = t - s * beta * xw
    v = np.zeros(3)
    v[IDX[a]] = A * math.cos(th)
    v[IDX[b]] = B * math.sin(th + phi)
    return v


# (a) every offered phasor back to the time domain
grid = [(t, xw) for t in np.linspace(0, 6, 13) for xw in np.linspace(-3, 3, 7)]
good = []
for c in p["ph_choices"]:
    cb = complex(*c["cb"]); ks = c["ksign"]
    err = 0
    for t, xw in grid:
        sp = np.exp(-1j * ks * beta * xw) * np.exp(1j * t)
        ea = (A * sp).real; eb = (cb * sp).real
        e = E_time(t, xw)
        err = max(err, abs(ea - e[IDX[a]]), abs(eb - e[IDX[b]]))
    good.append(err < 1e-9)
mine = [i for i, g in enumerate(good) if g]
pl = [i for i, c in enumerate(p["ph_choices"]) if c["correct"] == "true"]
chk_key("phasor", mine, pl)

# (b) H at the origin at t = 0
u = np.zeros(3); u[IDX[w]] = s
H = np.cross(u, E_time(0, 0)) / eta
chk("Ha", H[IDX[a]], ca["Ha"])
chk("Hb", H[IDX[b]], ca["Hb"])
print(f"      E(0,0) = {E_time(0,0)}  H(0,0) = {H}")

# (c) <S_w> averaged over one period numerically
ts = np.linspace(0, 2 * math.pi, 4001)[:-1]
Sw = np.mean([np.cross(E_time(t, 0.3), np.cross(u, E_time(t, 0.3)) / eta)[IDX[w]] for t in ts])
chk("Sw", Sw, ca["Sw"])


def classify(field, uvec):
    """field(t) -> 3-vector at a fixed point; returns lin / rc / lc / re / le."""
    tt = np.linspace(0, 2 * math.pi, 721)
    vs = np.array([field(t) for t in tt])
    mags = np.linalg.norm(vs, axis=1)
    dt = 1e-5
    turn = np.array([np.dot(uvec, np.cross(field(t), (field(t + dt) - field(t)) / dt)) for t in tt])
    if np.max(np.abs(turn)) < 1e-9 * max(1, np.max(mags) ** 2):
        return "lin"
    hand = "r" if np.mean(turn) > 0 else "l"
    circ = np.ptp(mags) < 1e-9 * np.max(mags)
    return hand + ("c" if circ else "e")


# (d) each option: B = ratio * A, phi2
target = p["target"]
mine, pl = [], []
for i, c in enumerate(p["circ_choices"]):
    def fld(t, c=c):
        v = np.zeros(3); v[IDX[a]] = A * math.cos(t); v[IDX[b]] = c["ratio"] * A * math.sin(t + math.radians(c["phi2"])); return v
    k = classify(fld, u)
    print(f"      (d) option B = {c['ratio']}A, phi = {c['phi2']}: {k}")
    if k == target:
        mine.append(i)
    if c["correct"] == "true":
        pl.append(i)
chk_key("circular", mine, pl)

# (e) waves given through H, travelling along s3 z; E = eta H x u
u3 = np.array([0, 0, float(p["s3"])])
names = {"lin": "lin", "rc": "rc", "lc": "lc", "re": "ell", "le": "ell"}
for it in p["match_items"]:
    def Ef(t, it=it):
        Hv = np.array([it["A"] * math.cos(t), it["B"] * math.cos(t + math.radians(it["phi"])), 0.0])
        return np.cross(Hv, u3)
    k = names[classify(Ef, u3)]
    chk_key(f"pol A={it['A']},B={it['B']},phi={it['phi']}", k, it["key"])
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
sys.exit(1 if fails else 0)
