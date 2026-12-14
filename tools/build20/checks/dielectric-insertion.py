#!/usr/bin/env python3
"""Check for content/prairielearn/1-electrostatics/dielectric-insertion.md (seed 3909).

Loads the generator as tools/render_question.py does and recomputes, by my own route:
pillbox on the z=0 plate -> rho_s = D_z = eps0 E0; then the fixed quantity (D if battery removed, E if
connected), D = eps E, P = D - eps0 E, W ratio = (D E)_after / (D E)_before over the same volume.
Also checks that the multiple-choice option marked correct is the one for this mode.
"""
import importlib.util, random, sys
import numpy as np

SEED = 3909
QDIR = "/home/claude/akakrabz/pl-ece329/questions/electrostatics/dielectric-insertion"
RTOL = 0.01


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
mode, E0, er, sigma = p["mode"], p["E0"], p["er"], p["sigma"]
print(f"seed {SEED}: mode={mode} ({'battery disconnected, Q fixed' if mode == 'Q' else 'battery connected, V fixed'}), "
      f"E0={E0} V/m, eps_r={er}, sigma={sigma} S/m")

# all D, P, rho in units of eps0
rho0 = E0                      # pillbox on z=0 plate, n = +z, field zero in copper: rho_s = D_z(gap)
D0, Ebefore = rho0, E0
if mode == "Q":
    D = D0                     # free charge on the plates fixed -> D fixed
    E = D / er
else:
    E = Ebefore                # V fixed, same gap -> E fixed
    D = er * E
P = D - E                      # P = D - eps0 E, in units of eps0
Wr = (D * E) / (D0 * Ebefore)
mine = {"rho0": rho0, "D": D, "E": E, "P": P, "Wratio": Wr}
fails = 0
for k, v in mine.items():
    ref = ca[k]
    ok = abs(v - ref) <= RTOL * abs(ref) + 1e-6
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'} {k}: mine={v:.6g} PL={ref:.6g}")

# (d): steady state with a conducting fluid. Isolated plates: J = sigma E drains the charge, nothing replaces it
# -> E = D = P = 0. Battery connected: E pinned at V/W, so E, D, P unchanged and a steady J flows.
want = "E = D = P = 0" if mode == "Q" else "unchanged; a steady current"
for i, ch in enumerate(p["choices"]):
    print(f"  option {i+1} [{'correct' if ch['correct'] == 'true' else '       '}]: {ch['text'][:90]}")
marked = [ch["text"] for ch in p["choices"] if ch["correct"] == "true"]
if mode == "Q":
    ok = len(marked) == 1 and marked[0].startswith(r"$\mathbf{E} = \mathbf{D} = \mathbf{P} = 0$")
else:
    ok = len(marked) == 1 and "are unchanged; a steady current" in marked[0]
fails += not ok
print(f"{'PASS' if ok else 'FAIL'} steady (MC): expected '{want}'")
tau = er * 8.854e-12 / sigma
print(f"  relaxation time of the salted fluid tau = eps/sigma = {tau:.4g} s")
sys.exit(1 if fails else 0)
