#!/usr/bin/env python3
"""Check for content/prairielearn/1-electrostatics/capacitor-plate-separation.md (seed 1508).

Loads the generator as tools/render_question.py does. Recomputes by my own route:
C = eps0 A / x; the fixed quantity (V here, or Q); W from (1/2) eps0 E^2 x volume; the agent's work by
numerically integrating the attractive force F(x) = rho_s^2 A/(2 eps0) over the gap (rho_s from the state at x);
forces from the charge times the other plate's field. Then checks (e) and every statement of the (f) pool
against truths decided here from the computed numbers.
"""
import importlib.util, random, sys
import numpy as np

SEED = 1508
QDIR = "/home/claude/akakrabz/pl-ece329/questions/electrostatics/capacitor-plate-separation"
RTOL = 0.01
EPS0 = 8.854e-12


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
mode, A, d1, d2, V0 = p["mode"], p["A_cm2"] * 1e-4, p["d1"] * 1e-3, p["d2"] * 1e-3, p["V0"]
print(f"seed {SEED}: mode={mode} ({'battery connected, V fixed' if mode == 'V' else 'battery disconnected, Q fixed'}), "
      f"A={p['A_cm2']} cm^2, d1={p['d1']} mm, d2={p['d2']} mm, V0={V0} V")

Q1 = EPS0 * A / d1 * V0


def state(x):
    """charge, voltage, field at gap x"""
    if mode == "Q":
        Q = Q1
        E = Q / (EPS0 * A)
        return Q, E * x, E
    E = V0 / x
    return EPS0 * E * A, V0, E


def W(x):                       # field energy: (1/2) eps0 E^2 times the gap volume
    Q, V, E = state(x)
    return 0.5 * EPS0 * E**2 * A * x


def F(x):                       # charge on one plate times the other plate's field rho_s/(2 eps0)
    Q, V, E = state(x)
    return Q * (Q / A) / (2 * EPS0)


xs = np.linspace(d1, d2, 200001)
Fx = np.array([F(x) for x in xs])
W_you = float(np.sum(0.5 * (Fx[1:] + Fx[:-1]) * np.diff(xs)))    # pull along +x against the attraction
Q2 = state(d2)[0]
W_batt = (V0 * (Q2 - Q1)) if mode == "V" else 0.0
print(f"  Q1={Q1*1e9:.4f} nC, Q2={Q2*1e9:.4f} nC, V2={state(d2)[1]:.4g} V, E1={state(d1)[2]:.5g} V/m, E2={state(d2)[2]:.5g} V/m")
print(f"  battery work V0*dQ = {W_batt*1e6:.4f} uJ;  energy balance W_you + W_batt - dW = {(W_you + W_batt - (W(d2)-W(d1)))*1e6:.2e} uJ")
print(f"  force with full gap field Q*E at d1 (the trap) = {Q1*state(d1)[2]*1e3:.4f} mN")

mine = {"C1": EPS0 * A / d1 * 1e12, "C2": EPS0 * A / d2 * 1e12, "W1": W(d1) * 1e6, "W2": W(d2) * 1e6,
        "Wagent": W_you * 1e6, "F1": F(d1) * 1e3, "F2": F(d2) * 1e3}
fails = 0
for k, v in mine.items():
    ref = ca[k]
    ok = abs(v - ref) <= RTOL * abs(ref) + 1e-6
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'} {k}: mine={v:.6g} PL={ref:.6g}")

# (e) energy bookkeeping: identify the correct statement by its content for this mode
for i, ch in enumerate(p["energy_choices"]):
    print(f"  (e) option {i+1} [{'correct' if ch['correct'] == 'true' else '       '}]: {ch['text'][:100]}")
marked = [ch["text"] for ch in p["energy_choices"] if ch["correct"] == "true"]
dW = W(d2) - W(d1)
if mode == "V":
    # stored energy falls, battery absorbs -W_batt = 2|dW|, you supply |dW|
    truth_ok = dW < 0 and abs(-W_batt - 2 * abs(dW)) < 1e-12 and abs(W_you - abs(dW)) / abs(dW) < 1e-6
    ok = truth_ok and len(marked) == 1 and marked[0].startswith("The stored energy falls while charge flows back into the battery")
else:
    truth_ok = dW > 0 and abs(W_you - dW) / dW < 1e-6
    ok = truth_ok and len(marked) == 1 and marked[0].startswith("All of your work is stored")
fails += not ok
print(f"{'PASS' if ok else 'FAIL'} energy (MC)")

# (f) select-all pool: my truth for each statement id
E1, E2 = state(d1)[2], state(d2)[2]
my_truth = {
    "sameE": abs(E1 - E2) < 1e-9 * E1,
    "sameQ": abs(Q1 - Q2) < 1e-9 * Q1,
    "sameV": abs(state(d1)[1] - state(d2)[1]) < 1e-9 * V0,
    "Wup": W(d2) > W(d1),
    "density": abs(E1**2 - E2**2) < 1e-9 * E1**2,
    "backflow": Q2 < Q1 and mode == "V",
    "positive": W_you > 0,
    "Cdown": d2 > d1,
    "sameforce": True,                  # at d1 both setups have Q1 and E1, and F depends only on them
    "fullfield": False,                 # F = Q E/2, not Q E
    "growforce": F(d2) > F(d1) * (1 + 1e-9),
    "doubleV": False,                   # F ~ V0^2: x4
    "workisdW": abs(W_you - dW) < 1e-6 * abs(W(d1)),
}
ncorrect = 0
for s in p["pool"]:
    t = s["correct"] == "true"
    ok = my_truth[s["id"]] == t
    fails += not ok
    ncorrect += t
    print(f"{'PASS' if ok else 'FAIL'} facts[{s['id']}]: mine={my_truth[s['id']]} PL={t}  | {s['text'][:80]}")
print(f"  pool: {len(p['pool'])} statements, {ncorrect} true; PrairieLearn shows 5 of them (1 to 4 true)")
sys.exit(1 if fails else 0)
