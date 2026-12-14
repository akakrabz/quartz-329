#!/usr/bin/env python3
"""Check for content/prairielearn/1-electrostatics/drude-lorentz-models.md (seed 4905).

Loads the generator as tools/render_question.py does. Recomputes by my own route:
- sigma_DC by integrating the Drude equation m dv/dt = qE - m v/tau numerically to steady state (J = N q v, sigma = J/E);
- mobility = |v|/E from the same run; drift speed from mobility*E (or J/(N e) if the variant gives a current);
- AC: complex sigma from solving the phasor equation j w m v = q E - m v / tau with complex arithmetic;
- Lorentz: chi_e(w) from the lossless oscillator m r'' = -eE - m w0^2 r, steady phasor, scaled so chi_e(0) matches;
- MC and the select-all pool truths decided here.
"""
import cmath, importlib.util, math, random, sys
import numpy as np

SEED = 4905
QDIR = "/home/claude/akakrabz/pl-ece329/questions/electrostatics/drude-lorentz-models"
RTOL = 0.01
E_CH, M_E = 1.602e-19, 9.109e-31


def load(seed):
    spec = importlib.util.spec_from_file_location("server", QDIR + "/server.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(seed)
    np.random.seed(seed % (2**32 - 1))
    data = {"params": {}, "correct_answers": {}, "variant_seed": seed, "options": {}}
    mod.generate(data)
    return data


data = load(SEED)
p, ca = data["params"], data["correct_answers"]
N, tau = p["N28"] * 1e28, p["tau_fs"] * 1e-15
q, m = -E_CH, M_E
print(f"seed {SEED}: metal={p['metal']}, N={p['N28']}e28 m^-3, tau={p['tau_fs']} fs, drive={p['drive']}, "
      f"E={p['Ef']} V/m, I={p['I_w']} A, A={p['A_w']} mm^2, f={p['f_THz']} THz, w0={p['w0']:.3g}, w/w0={p['r']}, chi0={p['chi0']}")

# --- Drude: time-step the equation of motion in a unit field until steady
E1 = 1.0
v, h = 0.0, tau / 2000
for _ in range(40000):                  # 20 tau
    v += h * (q * E1 / m - v / tau)
J = N * q * v
sigma = J / E1
mob = abs(v) / E1
if p["drive"] == "E":
    vd = mob * p["Ef"]
else:
    Jw = p["I_w"] / (p["A_w"] * 1e-6)
    vd = Jw / (N * E_CH)
print(f"  steady v in 1 V/m: {v:.5g} m/s; current density direction along E: {J > 0}")

# --- AC: phasor equation j w m v = q E - m v/tau  ->  v = q E / (m (1/tau + j w))
w = 2 * math.pi * p["f_THz"] * 1e12
v_ac = q * 1.0 / (m * (1 / tau + 1j * w))
sig_ac = N * q * v_ac
ratio = abs(sig_ac) / sigma
phase = math.degrees(cmath.phase(sig_ac))
print(f"  w tau = {w*tau:.4f}; sigma(w) = {sig_ac.real/1e6:.4g} {sig_ac.imag/1e6:+.4g}j MS/m")

fails = 0
mine = {"sigma": sigma / 1e6, "mob": mob * 1e4, "v": vd * 1e3, "ratio": ratio, "phase": phase}
for k, val in mine.items():
    ref = ca[k]
    ok = abs(val - ref) <= RTOL * abs(ref) + 1e-6
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'} {k}: mine={val:.6g} PL={ref:.6g}")

# --- Lorentz (lossless): phasor r = -eE/(m (w0^2 - w^2)); p = -e r; chi ~ N_d p/(eps0 E) ~ 1/(w0^2 - w^2)
w0 = p["w0"]
wl = p["r"] * w0
r_ph = lambda ww: -E_CH * 1.0 / (M_E * (w0**2 - ww**2))
chi = p["chi0"] * (-E_CH * r_ph(wl)) / (-E_CH * r_ph(0.0))
print(f"  Lorentz: w = {wl:.3g} rad/s, chi_e(w) = {chi:.4g}")
marked = [c["text"] for c in p["chi_choices"] if c["correct"] == "true"]
for i, c in enumerate(p["chi_choices"]):
    print(f"  (d) option {i+1} [{'correct' if c['correct'] == 'true' else '       '}]: {c['text'][:95]}")
import re
mv = re.match(r"\$\\chi_e = (-?[0-9.]+)\$", marked[0]) if len(marked) == 1 else None
ok = mv is not None and abs(float(mv.group(1)) - chi) <= 0.01 * abs(chi) and (("negative" in marked[0]) == (chi < 0))
fails += not ok
print(f"{'PASS' if ok else 'FAIL'} chi (MC): marked '{marked[0][:40] if marked else None}' vs mine {chi:.4g}")

# --- select-all pool
x1G = 2 * math.pi * 1e9 * tau
dev1G = abs(1 / (1 + 1j * x1G) - 1)
my_truth = {
    "tau": True, "sigtau": True, "oppdrift": (v < 0) and (J > 0), "signs": True, "polcur": True,
    "lead90": True, "rf": dev1G < 1e-3, "stiff": True, "sametau": False, "Edep": False, "persist": False,
    "pdir": False, "dcpol": False, "thermal": vd >= 0.01 * 1e5,
}
nt = 0
for s in p["pool"]:
    t = s["correct"] == "true"
    nt += t
    ok = my_truth[s["id"]] == t
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'} facts[{s['id']}]: mine={my_truth[s['id']]} PL={t}  | {s['text'][:70]}")
print(f"  pool: {len(p['pool'])} statements, {nt} true; at 1 GHz w tau = {x1G:.3g}, deviation = {100*dev1G:.3g}%;"
      f" drift/thermal = {vd/1e5:.2g}; J = sigma E = {sigma*p['Ef']/1e6:.4g} MA/m^2")
sys.exit(1 if fails else 0)
