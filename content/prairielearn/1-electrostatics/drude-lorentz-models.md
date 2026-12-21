---
title: "Drude and Lorentz models: conductivity, mobility, AC response and susceptibility"
description: "Worked variant (seed 4905) of the PrairieLearn question `drude-lorentz-models`: DC conductivity, mobility and drift speed of copper from the Drude model, its AC conductivity at 15 THz, and a Lorentz-model susceptibility above resonance."
tags: [prairielearn, worked-variant, electrostatics]
aliases: ["drude-lorentz-models"]
---

This is the PrairieLearn question `electrostatics/drude-lorentz-models`. It appears in **Practice 1 · Concept checks, Lectures 1–11**, as the Lecture 11 question; Lecture 11 opens the Lectures 11–20 block, so the [[0-toolkit/06-prairielearn-guide#3-the-assessments|PrairieLearn guide]] points to the Exam 2 review for it. It draws on [[1-electrostatics/11-lorentz-drude-models-for-conductivity-and-susceptibility|Lecture 11]]: the Drude model (§2), AC conductivity (§3), the Lorentz oscillator (§4) and the polarization current (§5). This page solves one variant, seed 4905: copper, driven by a given field. The variants on [pl.vops.ch](https://pl.vops.ch) use one of six metals, and in some of them the wire carries a given **current** instead of a given field, which changes how you find the drift speed. The Lorentz part can sit **below** resonance instead of above it.

## The variant (seed 4905)

A long copper wire lies along the $x$ axis. Model its conduction electrons with the Drude model: density $N = 8.47\times10^{28}\ \mathrm{m^{-3}}$, mean collision time $\tau = 25\ \mathrm{fs}$, charge $q = -e$ and the free-electron mass $m_e$. Use $e = 1.602\times10^{-19}\ \mathrm{C}$, $m_e = 9.109\times10^{-31}\ \mathrm{kg}$, $\epsilon_0 = 8.854\times10^{-12}\ \mathrm{F/m}$.

For sinusoidal fields, phasors are defined by $\mathbf{E}(t) = \mathrm{Re}\{\tilde{\mathbf{E}}e^{j\omega t}\}$, and $\tilde{\mathbf{J}} = \sigma(\omega)\tilde{\mathbf{E}}$.

**(a)** The DC conductivity of the wire predicted by the model: $\sigma_{\text{DC}}$ in $\mathrm{MS/m}$.

**(b)** The electron mobility $\lvert q\rvert\tau/m_e$, in $\mathrm{cm^2/(V\,s)}$, and the electrons' drift speed $\lvert\mathbf{v}\rvert$, in $\mathrm{mm/s}$, when a uniform field $\mathbf{E} = 0.15\,\hat{x}\ \mathrm{V/m}$ is applied along the wire ($1\ \mathrm{cm^2/(V\,s)} = 10^{-4}\ \mathrm{m^2/(V\,s)}$).

**(c)** Now the field oscillates at the infrared frequency $f = 15\ \mathrm{THz}$. Find the magnitude of the AC conductivity relative to its DC value, $\lvert\sigma(\omega)\rvert/\sigma_{\text{DC}}$, and the phase angle $\angle\sigma(\omega)$ in degrees (negative if $\mathbf{J}$ lags $\mathbf{E}$).

**(d)** A dielectric is described by the Lorentz model: its bound electrons have the natural frequency $\omega_0 = 1.6\times10^{16}\ \mathrm{rad/s}$, and its static susceptibility is $\chi_e(0) = 1.5$. Neglect damping ($\alpha = 0$). It is driven by a field of angular frequency $\omega = 3.2\times10^{16}\ \mathrm{rad/s}$. Which statement about its susceptibility $\chi_e$ at this frequency is correct?

- $\chi_e = -4.5$: negative, because the electrons lag the field by more than a quarter period.
- $\chi_e = 0.5$: positive, so $\mathbf{P}$ oscillates in phase with $\mathbf{E}$.
- $\chi_e = -0.5$: negative, so $\mathbf{P}$ points opposite to $\mathbf{E}$ at every instant.
- $\chi_e = 1.5$, the static value: a susceptibility is a material constant, the same at every frequency.

**(e)** Select **all** true statements about the Drude and Lorentz models. PrairieLearn shows five statements drawn from the pool of fourteen below, with one to four of them true; the whole pool is listed here.

1. In the Drude model $\tau$ is the mean time between collisions of a carrier with the lattice; the collision rate is $\nu = 1/\tau$.
2. $\sigma\propto\tau$ because a carrier that collides less often accelerates for longer, reaching a larger drift speed in the same field.
3. Conduction electrons drift opposite to $\mathbf{E}$, yet their current density $\mathbf{J} = Nq\mathbf{v}$ points along $\mathbf{E}$.
4. Carriers of either sign, with the same $N$, $\lvert q\rvert$, $m$ and $\tau$, give the same conductivity.
5. A perfect dielectric ($\sigma = 0$, $\chi_e > 0$) in a sinusoidal field carries a nonzero current density $\partial\mathbf{P}/\partial t$.
6. For $\omega \ll \omega_0$, the polarization current density in a sinusoidal field leads $\mathbf{E}$ by $90^\circ$.
7. For this metal at $f = 1\ \mathrm{GHz}$, $\lvert\sigma(\omega) - \sigma_{\text{DC}}\rvert$ is less than $0.1\%$ of $\sigma_{\text{DC}}$.
8. In the Lorentz model, for the same density $N_d$, bound electrons with a lower natural frequency $\omega_0$ give a larger static $\chi_e$.
9. The Drude collision time $\tau$ and the charge-relaxation time $\epsilon/\sigma$ of Lecture 8 are the same quantity.
10. Doubling the applied field doubles the conductivity.
11. If $\mathbf{E}$ is switched off, the current in a uniform conductor persists, because no force acts on the carriers any more.
12. In the Lorentz model the induced dipole moment $\mathbf{p}$ points opposite to a static $\mathbf{E}$, because the electron is pulled against $\mathbf{E}$.
13. A perfect dielectric can carry a steady (DC) polarization current.
14. The drift speed found in part (b) is at least $1\%$ of the electrons' typical thermal speed, about $10^5\ \mathrm{m/s}$.

The number boxes accept answers within 1%. Try it yourself before reading on.

## The plan

> [!recipe] Newton's law for one carrier, then count carriers
> 1. Drude in steady state: $m\,d\mathbf{v}/dt = q\mathbf{E} - m\mathbf{v}/\tau = 0$ gives $\mathbf{v} = (q\tau/m)\mathbf{E}$. Then $\mathbf{J} = Nq\mathbf{v}$, so $\sigma = Nq^2\tau/m$.
> 2. Mobility $= \lvert q\rvert\tau/m$; drift speed $=$ mobility $\times E$. (If the current is given instead: $v = J/(N\lvert q\rvert)$.)
> 3. AC: phasors turn $d/dt$ into $j\omega$, so $\sigma(\omega) = \sigma_{\text{DC}}/(1 + j\omega\tau)$. Compute $\omega\tau$ first; it gives both the size and the phase.
> 4. Lorentz, no damping: $\chi_e(\omega) = \chi_e(0)/(1 - \omega^2/\omega_0^2)$. Ask first whether $\omega$ is below or above $\omega_0$: that fixes the sign.

## Solution

### (a) DC conductivity

In a steady field the carriers stop accelerating: the push $q\mathbf{E}$ balances the collision drag $m\mathbf{v}/\tau$. So $\mathbf{v} = (q\tau/m)\mathbf{E}$. $N$ carriers per unit volume moving at $\mathbf{v}$ give $\mathbf{J} = Nq\mathbf{v} = (Nq^2\tau/m)\mathbf{E}$, so

$$
\sigma_{\text{DC}} = \frac{Ne^2\tau}{m_e} = \frac{(8.47\times10^{28})(1.602\times10^{-19})^2(25\times10^{-15})}{9.109\times10^{-31}}\ \mathrm{S/m}
= \frac{5.434\times10^{-23}}{9.109\times10^{-31}}\ \mathrm{S/m} = 5.966\times10^{7}\ \mathrm{S/m}.
$$

The charge enters squared, so the minus sign of the electron does not matter. The answer is close to copper's measured room-temperature value, about $59.6\ \mathrm{MS/m}$ (the question's $\tau$ was chosen to match it).

**(a) $\sigma_{\text{DC}} = 59.66\ \mathrm{MS/m}$.**

### (b) Mobility and drift speed

The mobility is the drift speed per unit field:

$$
\text{mobility} = \frac{e\tau}{m_e} = \frac{(1.602\times10^{-19})(25\times10^{-15})}{9.109\times10^{-31}}\ \mathrm{m^2/(V\,s)} = 4.397\times10^{-3}\ \mathrm{m^2/(V\,s)} = 43.97\ \mathrm{cm^2/(V\,s)}.
$$

Then, in the field $E = 0.15\ \mathrm{V/m}$:

$$
\lvert\mathbf{v}\rvert = (4.397\times10^{-3}\ \mathrm{m^2/(V\,s)})(0.15\ \mathrm{V/m}) = 6.595\times10^{-4}\ \mathrm{m/s}.
$$

The electrons drift along $-\hat{x}$, against $\mathbf{E}$, because $q = -e$. The current density $\sigma\mathbf{E} = 8.95\,\hat{x}\ \mathrm{MA/m^2}$ still points along $+\hat{x}$. Less than a millimetre per second: the drift is tiny next to the random thermal motion ($\sim10^5\ \mathrm{m/s}$), which averages to zero and carries no current.

**(b) mobility $= 43.97\ \mathrm{cm^2/(V\,s)}$, $\lvert\mathbf{v}\rvert = 0.6595\ \mathrm{mm/s}$.**

### (c) AC conductivity at 15 THz

With $\mathbf{E}(t) = \mathrm{Re}\{\tilde{\mathbf{E}}e^{j\omega t}\}$, the time derivative becomes $j\omega$. The equation of motion turns into $j\omega m\tilde{\mathbf{v}} = q\tilde{\mathbf{E}} - m\tilde{\mathbf{v}}/\tau$, so $\tilde{\mathbf{v}} = \dfrac{q\tau/m}{1 + j\omega\tau}\tilde{\mathbf{E}}$ and

$$
\sigma(\omega) = \frac{\sigma_{\text{DC}}}{1 + j\omega\tau}.
$$

Everything depends on one number:

$$
\omega\tau = 2\pi f\tau = 2\pi(15\times10^{12})(25\times10^{-15}) = 2.356.
$$

Then

$$
\frac{\lvert\sigma(\omega)\rvert}{\sigma_{\text{DC}}} = \frac{1}{\sqrt{1 + (\omega\tau)^2}} = \frac{1}{\sqrt{1 + 5.551}} = 0.3907,
\qquad
\angle\sigma(\omega) = -\arctan(\omega\tau) = -\arctan 2.356 = -67.00^\circ.
$$

The phase is negative: $\mathbf{J}$ lags $\mathbf{E}$. The field reverses within a few collision times, and the electrons' inertia keeps them from following it.

**(c) $\lvert\sigma(\omega)\rvert/\sigma_{\text{DC}} = 0.3907$, $\angle\sigma(\omega) = -67.0^\circ$.**

### (d) Lorentz susceptibility above resonance

Without damping the bound electron obeys $m\ddot{\mathbf{r}} = -e\mathbf{E} - m\omega_0^2\mathbf{r}$. The steady sinusoidal response gives

$$
\chi_e(\omega) = \frac{N_de^2/(m\epsilon_0)}{\omega_0^2 - \omega^2} = \frac{\chi_e(0)}{1 - (\omega/\omega_0)^2}.
$$

Here $\omega/\omega_0 = 3.2/1.6 = 2 > 1$, above resonance:

$$
\chi_e(\omega) = \frac{1.5}{1 - 4} = -0.5.
$$

Negative: above resonance inertia wins over the spring. The electron moves opposite to the force $-e\mathbf{E}$, that is along $\mathbf{E}$, so $\mathbf{p} = -e\mathbf{r}$, and $\mathbf{P}$, point against $\mathbf{E}$ at every instant.

- *$\chi_e = -4.5$.* **Wrong.** The sign is right but it multiplies $\chi_e(0)$ by $1 - \omega^2/\omega_0^2$ instead of dividing.
- *$\chi_e = 0.5$, positive.* **Wrong.** Above resonance $\omega_0^2 - \omega^2 < 0$, so the lossless $\chi_e$ is negative.
- *$\chi_e = -0.5$, $\mathbf{P}$ opposite to $\mathbf{E}$.* **Correct.**
- *$\chi_e = 1.5$, a material constant.* **Wrong.** The static value holds only for $\omega \ll \omega_0$; $\chi_e$ depends on frequency and changes sign at $\omega_0$.

**(d) The third statement, $\chi_e = -0.5$.**

### (e) Select all

1. $\tau$ is the mean time between collisions, $\nu = 1/\tau$: **true**. The drag term $-m\mathbf{v}/\tau$ models collisions at rate $\nu$.
2. $\sigma\propto\tau$: **true**. The steady drift $(q\tau/m)E$ grows with $\tau$, and $J = Nqv$.
3. Electrons drift against $\mathbf{E}$ but $\mathbf{J}$ is along $\mathbf{E}$: **true**. $\mathbf{v} = -(e\tau/m)\mathbf{E}$, and $Nq\mathbf{v} = (Ne^2\tau/m)\mathbf{E}$.
4. Either sign gives the same $\sigma$: **true**. $q$ enters squared.
5. A perfect dielectric carries $\partial\mathbf{P}/\partial t$ in a sinusoidal field: **true**. The bound electrons move as $\mathbf{E}$ changes; that motion is a current.
6. For $\omega \ll \omega_0$ the polarization current leads $\mathbf{E}$ by $90^\circ$: **true**. $\mathbf{P}$ is in phase with $\mathbf{E}$, and $\partial/\partial t$ of a cosine leads it by a quarter period.
7. At 1 GHz the change in $\sigma$ is below 0.1%: **true**. $\omega\tau = 2\pi(10^9)(25\times10^{-15}) = 1.6\times10^{-4}$, so the change is about $0.016\%$.
8. Lower $\omega_0$ gives larger static $\chi_e$: **true**. $\chi_e(0) = N_de^2/(m\epsilon_0\omega_0^2)$: a softer spring stretches more.
9. $\tau$ equals $\epsilon/\sigma$: **false**. For copper $\tau\sim10^{-14}$ s while $\epsilon/\sigma\sim10^{-19}$ s. One says how fast a carrier responds, the other how fast excess charge spreads out.
10. Doubling $E$ doubles $\sigma$: **false**. $v$ and $J$ double; $\sigma = J/E$ does not change.
11. The current persists with $\mathbf{E}$ off: **false**. The collision drag still acts: $\mathbf{v}(t) = \mathbf{v}(0)e^{-t/\tau}$.
12. $\mathbf{p}$ points against a static $\mathbf{E}$: **false**. The electron is displaced against $\mathbf{E}$, so $\mathbf{p} = -e\mathbf{r}$ points along $\mathbf{E}$.
13. A steady polarization current: **false**. In a constant field $\mathbf{P}$ is constant and $\partial\mathbf{P}/\partial t = 0$.
14. Drift speed at least 1% of $10^5\ \mathrm{m/s}$: **false**. $0.66\ \mathrm{mm/s}$ is about $10^8$ times smaller.

**(e) True: 1–8. False: 9–14. Tick the true ones among your five.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\sigma_{\text{DC}}$ | $59.66\ \mathrm{MS/m}$ |
| (b) | mobility | $43.97\ \mathrm{cm^2/(V\,s)}$ |
| (b) | $\lvert\mathbf{v}\rvert$ | $0.6595\ \mathrm{mm/s}$ |
| (c) | $\lvert\sigma(\omega)\rvert/\sigma_{\text{DC}}$ | $0.3907$ |
| (c) | $\angle\sigma(\omega)$ | $-67.0^\circ$ |
| (d) | $\chi_e$ at $\omega = 2\omega_0$ | $-0.5$ (third option) |
| (e) | true statements in the pool | 1–8 |

## Traps

> [!trap] What this question is built to catch
> - **Mobility in the wrong units.** $e\tau/m_e$ comes out in $\mathrm{m^2/(V\,s)}$; the box wants $\mathrm{cm^2/(V\,s)}$, so multiply by $10^4$.
> - **A positive phase for $\sigma(\omega)$.** With $e^{j\omega t}$ phasors, $1/(1 + j\omega\tau)$ has a negative angle: $\mathbf{J}$ lags $\mathbf{E}$.
> - **Using $f$ instead of $\omega$** in $\omega\tau$. Forgetting the $2\pi$ gives $f\tau = 0.375$ and a ratio near 0.94.
> - **Multiplying by $1 - \omega^2/\omega_0^2$ instead of dividing,** or keeping $\chi_e$ positive above resonance.
> - **Confusing the collision time $\tau$ with the relaxation time $\epsilon/\sigma$.** They differ by about five orders of magnitude.

## How the variants differ

`server.py` draws:

- **the metal**, one of copper, silver, gold, aluminum, zinc and magnesium, each with its free-electron $N$ and a $\tau$ fitted to its measured conductivity;
- **the drive**: either a given field $E \in \{0.02, 0.05, 0.1, 0.15, 0.2\}$ V/m (this page: drift speed $=$ mobility $\times E$), or a given current $I$ in a wire of cross-section $A$ with $1 \le I/A \le 10\ \mathrm{A/mm^2}$. In the current case use $J = I/A$ and $v = J/(Ne)$; that route does not need $\tau$;
- **the frequency** in (c), from 0.5 to 60 THz, always with $0.2 \le \omega\tau \le 4$, so $\sigma(\omega)$ is noticeably complex;
- **the Lorentz part**: $\omega_0 \in \{1.0, 1.2, 1.6, 2.0\}\times10^{16}$ rad/s, $\omega/\omega_0 \in \{0.25, 0.4, 0.5, 0.75, 1.25, 1.5, 2, 2.5, 3\}$ and $\chi_e(0) \in \{0.5, 0.8, 1.0, 1.25, 1.5\}$. Below resonance the right answer is positive and *larger* than $\chi_e(0)$, with $\mathbf{P}$ in phase with $\mathbf{E}$; above resonance it is negative. The options in (d) are shuffled.

In the pool for (e), statements 1–8 are always true and 9–13 always false. Statement 7 (1 GHz) is true for every metal in the list, and statement 14 (drift speed) is false in every variant: drift speeds are below a few mm/s.

## Related

- [[1-electrostatics/11-lorentz-drude-models-for-conductivity-and-susceptibility#2-free-carriers-the-drude-model-and-ohms-law|Lecture 11 §2: the Drude model and Ohm's law]]
- [[1-electrostatics/11-lorentz-drude-models-for-conductivity-and-susceptibility#3-ac-conductivity-when-the-carriers-cannot-keep-up|Lecture 11 §3: AC conductivity]]
- [[1-electrostatics/11-lorentz-drude-models-for-conductivity-and-susceptibility#4-bound-electrons-the-lorentz-oscillator-and-χe|Lecture 11 §4: the Lorentz oscillator]] and [[1-electrostatics/11-lorentz-drude-models-for-conductivity-and-susceptibility#5-polarization-current-bound-charges-that-carry-an-ac-current|§5: polarization current]]
- [[concepts/conductivity-and-susceptibility-models|Lorentz–Drude models of σ and χe]]
- [[practice/11-lorentz-drude-models#111-drift-speed-in-a-house-wire|Practice 11.1: drift speed in a house wire]], [[practice/11-lorentz-drude-models#116-a-conductor-as-a-low-pass-filter|11.6: a conductor as a low-pass filter]], [[practice/11-lorentz-drude-models#118-relaxation-time-versus-collision-time|11.8: relaxation time versus collision time]]
- [[0-toolkit/05-lectures-11-20-summary#2-where-σ-and-χe-come-from-lecture-11|Lectures 11–20 summary §2: where σ and χe come from]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
