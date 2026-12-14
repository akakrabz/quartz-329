"""Check for content/prairielearn/2-magnetostatics/mutual-inductance-rl.md (seed 3041).

Own route:
  * M: flux of the ideal-solenoid field through one pick-up turn by a numerical 2-D integral over the disk
    (scipy dblquad in polar coordinates), times N2, per ampere; emf = M |dI1/dt|.
  * Reciprocity cross-check: M from the Neumann double line integral between one solenoid turn and one coil
    turn, summed over a finite solenoid of N1 turns (coil at its centre), both ways round.
  * RL: I1(t) by integrating L1 dI/dt = V0 - R I numerically (solve_ivp), tau from the 1 - 1/e crossing,
    W as (1/2) mu0 H^2 times the solenoid's volume.
  * MC / checkbox keys as stated on the page.
"""
import importlib.util
import math
import random
import sys

import numpy as np
from scipy import integrate, special

SEED = 3041
QDIR = "/home/claude/akakrabz/pl-ece329/questions/magnetostatics/mutual-inductance-rl"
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

n1, N2, rate = p["n1"], p["N2"], p["rate"]
a1, a2, ell = float(p["a1_cm"]) * 1e-2, float(p["a2_cm"]) * 1e-2, p["ell_cm"] * 1e-2
V0, R, t1 = float(p["V0"]), float(p["R"]), float(p["t1_ms"]) * 1e-3
print(f"variant: n1={n1} a1={a1} l={ell} N2={N2} a2={a2} rate={rate} ({p['rate_word']}) V0={V0} R={R} "
      f"t1={t1} moment={p['moment']}")

# ---------- M by integrating B over the coil's disk
I1 = 1.0
Bz = MU0 * n1 * I1
flux, _ = integrate.dblquad(lambda r, ph: Bz * r, 0, 2 * math.pi, 0, a2)
M = N2 * flux / I1
report("(a) M [uH]", abs(M * 1e6 - ca["M"]) <= 0.01 * ca["M"], f"dblquad: {M * 1e6:.6g}   PL key: {ca['M']:.6g}")
emf = M * rate
report("(a) |emf2| [mV]", abs(emf * 1e3 - ca["emf"]) <= 0.01 * ca["emf"], f"{emf * 1e3:.6g}   PL key: {ca['emf']:.6g}")


# ---------- reciprocity: Neumann formula, coaxial circles (closed form with elliptic integrals)
def M_loops(ra, rb, d):
    k2 = 4 * ra * rb / ((ra + rb) ** 2 + d ** 2)
    k = math.sqrt(k2)
    K, E = special.ellipk(k2), special.ellipe(k2)
    return MU0 * math.sqrt(ra * rb) * ((2 / k - k) * K - 2 / k * E)


N1 = round(n1 * ell)
zs = (np.arange(N1) + 0.5) / n1 - ell / 2          # solenoid turns, coil at z = 0
M_neu = N2 * sum(M_loops(a1, a2, z) for z in zs)
M_neu_rev = N2 * sum(M_loops(a2, a1, z) for z in zs)  # same sum with the roles swapped
report("(b) reciprocity: Neumann sum over the finite solenoid's turns",
       abs(M_neu * 1e6 - ca["M"]) <= 0.01 * ca["M"] and abs(M_neu - M_neu_rev) < 1e-12 * M_neu,
       f"Neumann (N1={N1} turns, coil at centre): {M_neu * 1e6:.6g} uH, roles swapped: {M_neu_rev * 1e6:.6g} uH")
key_b = [c["key"] for c in p["rec_choices"] if c["correct"] == "true"]
report("(b) key = 'M, the same value'", key_b == ["same"], str(key_b))

# ---------- RL switch-on, numerically
L1 = MU0 * n1 ** 2 * math.pi * a1 ** 2 * ell
sol = integrate.solve_ivp(lambda t, i: [(V0 - R * i[0]) / L1], (0, 20 * L1 / R), [0.0], rtol=1e-10, atol=1e-13,
                          dense_output=True)
Iinf = V0 / R
ts = np.linspace(0, 20 * L1 / R, 200001)
Is = sol.sol(ts)[0]
tau_num = ts[np.argmax(Is >= (1 - math.exp(-1)) * Iinf)]
report("(c) tau [ms]", abs(tau_num * 1e3 - ca["tau"]) <= 0.01 * ca["tau"],
       f"1-1/e crossing of the ODE solution: {tau_num * 1e3:.6g}   PL key: {ca['tau']:.6g}   (L1 = {L1 * 1e3:.6g} mH)")
I_t1 = sol.sol(t1)[0]
report("(c) I1(t1) [A]", abs(I_t1 - ca["I1"]) <= 0.01 * ca["I1"], f"ODE: {I_t1:.6g}   PL key: {ca['I1']:.6g}")
W = 0.5 * MU0 * (n1 * Iinf) ** 2 * math.pi * a1 ** 2 * ell
report("(c) W [mJ]", abs(W * 1e3 - ca["W"]) <= 0.01 * ca["W"], f"(1/2) mu0 H^2 x volume: {W * 1e3:.6g}   PL key: {ca['W']:.6g}")

# ---------- (d), (e)
key_d = [c["key"] for c in p["state_choices"] if c["correct"] == "true"]
report("(d) key = late state (I = V0/R, no voltage on L, emf 0)", p["moment"] == "late" and key_d == ["late_state"], str(key_d))
mine_e = {"energy_field": True, "scale_n1": True, "tau63": True, "m_I": True, "more_R_slower": False}
got_e = {f["key"]: f["correct"] == "true" for f in p["facts"]}
report("(e) select-all verdicts", got_e == mine_e, f"PL: {got_e}")
# numerical support for "more_R_slower" being false: tau at 2R
sol2 = integrate.solve_ivp(lambda t, i: [(V0 - 2 * R * i[0]) / L1], (0, 10 * L1 / R), [0.0], rtol=1e-10, atol=1e-13,
                           dense_output=True)
ts2 = np.linspace(0, 10 * L1 / R, 100001)
tau2 = ts2[np.argmax(sol2.sol(ts2)[0] >= (1 - math.exp(-1)) * V0 / (2 * R))]
report("(e) larger R -> shorter tau", tau2 < tau_num, f"tau(2R) = {tau2 * 1e3:.4g} ms < tau(R) = {tau_num * 1e3:.4g} ms")

print(f"\nnumbers for the page: L1 = {L1 * 1e3:.4g} mH, B per amp = {Bz * 1e3:.4g} mT/A, "
      f"Psi21 per amp = {flux * 1e9:.4g} nWb/A, N1 = {N1}, t1/tau = {t1 / (L1 / R):.4g}, "
      f"exp(-t1/tau) = {math.exp(-t1 / (L1 / R)):.4g}, Iinf = {Iinf:g} A, M V0/L1 = {M * V0 / L1 * 1e3:.4g} mV")
sys.exit(1 if fails else 0)
