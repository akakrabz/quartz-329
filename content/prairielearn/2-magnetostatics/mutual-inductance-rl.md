---
title: "Mutual inductance of a pick-up coil, and switching on an RL circuit"
description: "Worked variant (seed 3041) of the PrairieLearn question `mutual-inductance-rl`: M of a pick-up coil inside a long solenoid, the induced emf, reciprocity, and the switch-on of the solenoid in an RL circuit (time constant, current, stored energy)."
tags: [prairielearn, worked-variant, magnetostatics, inductance]
aliases: ["mutual-inductance-rl"]
---

This is the PrairieLearn question `magnetostatics/mutual-inductance-rl`. It is the Lecture 15 item of **Practice 4 · Concept checks, Lectures 12–19**, and one of the two problems the Inductance pool of **Practice Exam 1 · Practice exam, Lectures 11–19** can draw (the other is the magnetically filled parallel-plate line). It draws on the solenoid field of [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential#3-the-solenoid|Lecture 13 §3]], Faraday's law from [[2-magnetostatics/14-faradays-law-and-induced-emf#1-the-law-and-the-flux-it-is-about|Lecture 14 §1]], and inductance, the RL circuit and magnetic energy from [[2-magnetostatics/15-inductance-magnetic-energy-and-the-potentials|Lecture 15]]. This page solves one variant, seed 3041. The variants on [pl.vops.ch](https://pl.vops.ch) have different coil sizes, turns, rates, battery and resistor, and part (d) asks about either the moment just after the switch closes or (as here) long after.

## The variant (seed 3041)

A long solenoid of radius $a_1 = 2\ \mathrm{cm}$ and length $\ell = 30\ \mathrm{cm}$ is wound with $n_1 = 1200$ turns per metre. Treat it as ideal: uniform field inside, zero field outside, end effects negligible. Its self-inductance is $L_1 = \mu_0n_1^2\pi a_1^2\ell = 0.6822\ \mathrm{mH}$. A short pick-up coil of $N_2 = 40$ turns and radius $a_2 = 0.8\ \mathrm{cm}$ sits inside the solenoid, coaxial with it and far from its ends. Everything is in free space ($\mu_0 = 4\pi\times10^{-7}\ \mathrm{H/m}$).

The mutual inductance $M$ is the flux linked by all $N_2$ turns of the pick-up coil per ampere of solenoid current: $M = N_2\Psi_{21}/I_1$, where $\Psi_{21}$ is the flux through one turn of the coil due to the solenoid current $I_1$.

**(a)** Find $M$, in $\mu\mathrm{H}$. Then, with the pick-up coil open-circuited, the solenoid current is increasing at the constant rate $\lvert dI_1/dt\rvert = 500\ \mathrm{A/s}$: find the magnitude of the emf across the coil's terminals, $\lvert\mathcal{E}_2\rvert$, in $\mathrm{mV}$.

**(b)** Now the roles are swapped: the solenoid is left open-circuited and a current $I_2$ is driven through the pick-up coil. The flux linked by all the turns of the solenoid, per ampere of $I_2$, is

- $M$, the same value as in (a)
- $M(a_1/a_2)^2$: each solenoid turn encloses the larger area $\pi a_1^2$, so it catches more of the coil's field
- $MN_1/N_2$, with $N_1 = n_1\ell = 360$: the coil's flux now links the solenoid's $N_1$ turns instead of the coil's $N_2$ turns
- zero: the short coil's field stays inside the coil, so none of it threads the solenoid's turns
- it cannot be found without working out the short coil's complicated field, including the flux that returns outside it

**(c)** The pick-up coil stays open-circuited (it carries no current). At $t = 0$ the solenoid, in series with a total resistance $R = 1.5\ \Omega$ (winding included), is switched onto a battery $V_0 = 3\ \mathrm{V}$; before that $I_1 = 0$. Find the time constant $\tau$ (in $\mathrm{ms}$), the solenoid current at $t_1 = 1.4\ \mathrm{ms}$ (in $\mathrm{A}$), and the magnetic energy stored in the solenoid once the current has settled (in $\mathrm{mJ}$).

**(d)** Which statement correctly describes the circuit of part (c) long after the switch closes ($t \gg \tau$)?

- $I_1 = 0$; the whole battery voltage appears across the solenoid's inductance, $L_1\,dI_1/dt = V_0$; and the pick-up coil's emf has its largest magnitude, $MV_0/L_1$
- $I_1 = V_0/R = 2\ \mathrm{A}$; there is no voltage across the solenoid's inductance; and the pick-up coil's emf is zero even though the flux through it is at its largest
- $I_1 = V_0/R = 2\ \mathrm{A}$ and the voltage across the solenoid's inductance is $V_0$
- $I_1 = 0$ and $dI_1/dt = 0$, so the pick-up coil's emf is zero: no flux links it yet
- $I_1 = V_0/R = 2\ \mathrm{A}$, and the pick-up coil's emf is at its largest, because the flux through the coil is at its largest

**(e)** Select all the true statements about this solenoid, pick-up coil and circuit.

1. The final stored energy $\tfrac12L_1I_\infty^2$ equals $\tfrac12\mu_0H^2$ times the volume inside the solenoid.
2. Doubling $n_1$ (same $a_1$ and $\ell$) multiplies $L_1$ by 4 but $M$ only by 2.
3. At $t = \tau$ the solenoid current has reached $1 - 1/e \approx 63\%$ of its final value.
4. $M$ does not depend on the current $I_1$.
5. A larger series resistance $R$ would make the current approach its final value more slowly.

Try it yourself before reading on.

## The plan

> [!recipe] Route
> 1. The Ampère chain for the solenoid: $I_1\to H = n_1I_1\to B = \mu_0n_1I_1$, uniform inside.
> 2. Flux through **one pick-up turn**: $B$ times that turn's own area $\pi a_2^2$. Multiply by $N_2$ and divide by $I_1$ for $M$.
> 3. Faraday on the open coil: $\lvert\mathcal{E}_2\rvert = M\lvert dI_1/dt\rvert$.
> 4. Swapped roles: use reciprocity, $M_{12} = M_{21}$. No field calculation.
> 5. RL switch-on: KVL, $V_0 = RI_1 + L_1\,dI_1/dt$, gives $I_1 = (V_0/R)(1 - e^{-t/\tau})$ with $\tau = L_1/R$. Energy $\tfrac12L_1I_\infty^2$.

## Solution

### (a) $M$ and the pick-up emf

**Field inside the solenoid.** An ideal solenoid has $H = n_1I_1$ inside, along the axis and uniform over the cross-section ([[concepts/solenoids-and-toroids|Solenoids and toroids]]). So $B = \mu_0n_1I_1$.

**Flux through one pick-up turn.** The coil's turn encloses only its own disk of radius $a_2$. The field is uniform there, so

$$
\Psi_{21} = \mu_0n_1I_1\,\pi a_2^2.
$$

Use $a_2$, not $a_1$: the solenoid's field between $r = a_2$ and $r = a_1$ never passes through the coil.

**Mutual inductance.** All $N_2$ turns link the same flux:

$$
M = \frac{N_2\Psi_{21}}{I_1} = \mu_0n_1N_2\pi a_2^2 = (4\pi\times10^{-7})(1200)(40)\,\pi\,(0.008\ \mathrm{m})^2 = 1.213\times10^{-5}\ \mathrm{H}.
$$

**$M = 12.13\ \mu\mathrm{H}$.**

**The emf.** Faraday's law on the coil's $N_2$ turns: $\mathcal{E}_2 = -N_2\,d\Psi_{21}/dt = -M\,dI_1/dt$. With the coil open, no current flows in it, so this emf is the terminal voltage.

$$
\lvert\mathcal{E}_2\rvert = M\left\lvert\frac{dI_1}{dt}\right\rvert = (12.13\times10^{-6}\ \mathrm{H})(500\ \mathrm{A/s}) = 6.064\times10^{-3}\ \mathrm{V}.
$$

It is constant, because the rate is constant.

**$\lvert\mathcal{E}_2\rvert = 6.064\ \mathrm{mV}$.**

### (b) Swapping the roles

Mutual inductance is **reciprocal**: the flux linked by circuit 1 per ampere in circuit 2 equals the flux linked by circuit 2 per ampere in circuit 1. The double-integral (Neumann) formula for $M$ is symmetric in the two circuits. So the answer is $M = 12.13\ \mu\mathrm{H}$, with no field calculation.

A direct calculation would be hard. The short coil's field spreads out beyond its ends and returns outside its turns. Each of the 360 solenoid turns catches a different part of it, and only the sum comes out to $M$. (The check script does that sum with the Neumann formula for the real 30 cm solenoid and gets $12.02\ \mu\mathrm{H}$, within 1 % of the ideal value; the small difference is the finite length.)

- *$M(a_1/a_2)^2$:* wrong. A bigger loop does not catch more net flux, because the coil's return flux comes back down inside radius $a_1$.
- *$MN_1/N_2$:* wrong. Counting $N_1$ turns is right, but each one links only part of the coil's flux.
- *Zero:* wrong. A short coil is not an ideal solenoid; its field threads the solenoid's turns.
- *Cannot be found:* wrong. Reciprocity gives it at once.

**(b): $M$, the same value as in (a).**

### (c) Switching on the RL circuit

**Circuit equation.** KVL around the loop: battery rise $V_0$ = resistor drop $RI_1$ + inductor drop $L_1\,dI_1/dt$. The pick-up coil carries no current, so it puts no emf back into the solenoid.

$$
V_0 = RI_1 + L_1\frac{dI_1}{dt},\qquad I_1(0) = 0.
$$

The current through an inductance cannot jump, so it starts at zero and rises exponentially toward $V_0/R$:

$$
I_1(t) = \frac{V_0}{R}\left(1 - e^{-t/\tau}\right),\qquad \tau = \frac{L_1}{R}.
$$

**Time constant.**

$$
\tau = \frac{L_1}{R} = \frac{0.6822\times10^{-3}\ \mathrm{H}}{1.5\ \Omega} = 4.548\times10^{-4}\ \mathrm{s}.
$$

**$\tau = 0.4548\ \mathrm{ms}$.**

**Current at $t_1 = 1.4\ \mathrm{ms}$.** The final current is $I_\infty = V_0/R = 3/1.5 = 2\ \mathrm{A}$. Then $t_1/\tau = 1.4/0.4548 = 3.078$ and $e^{-3.078} = 0.0460$:

$$
I_1(t_1) = 2\ \mathrm{A}\times(1 - 0.0460) = 1.908\ \mathrm{A}.
$$

**$I_1(t_1) = 1.908\ \mathrm{A}$.**

**Stored energy.** Once the current has settled at $I_\infty = 2\ \mathrm{A}$:

$$
W = \tfrac12L_1I_\infty^2 = \tfrac12(0.6822\times10^{-3}\ \mathrm{H})(2\ \mathrm{A})^2 = 1.364\times10^{-3}\ \mathrm{J}.
$$

**$W = 1.364\ \mathrm{mJ}$.**

### (d) Long after the switch closes

For $t \gg \tau$ the current has stopped changing, so $dI_1/dt \to 0$. Then KVL leaves no voltage for the inductance ($L_1\,dI_1/dt = 0$), the current is $V_0/R = 2\ \mathrm{A}$, and the pick-up emf $-M\,dI_1/dt$ is zero. The flux through the coil is at its largest, but it is no longer changing, and the emf measures the change.

- *$I_1 = 0$, all of $V_0$ on the inductance, emf largest ($MV_0/L_1$):* that is $t = 0^+$, not $t \gg \tau$.
- *$I_1 = V_0/R$, no voltage on the inductance, emf zero although the flux is largest:* **correct.**
- *$I_1 = V_0/R$ and $V_0$ across the inductance:* impossible together, since KVL then gives $V_0 = V_0 + V_0$.
- *$I_1 = 0$ and $dI_1/dt = 0$:* wrong at both times; long after, $I_1 = 2\ \mathrm{A}$.
- *Emf largest because the flux is largest:* wrong. The emf follows $dI_1/dt$, not $I_1$.

**(d): $I_1 = 2\ \mathrm{A}$, no voltage across the inductance, pick-up emf zero.**

### (e) Select all

1. *Energy equals $\tfrac12\mu_0H^2$ times the volume.* **True.** $\tfrac12\mu_0(n_1I)^2\,\pi a_1^2\ell = \tfrac12(\mu_0n_1^2\pi a_1^2\ell)I^2 = \tfrac12L_1I^2$. The energy lives in the field.
2. *Doubling $n_1$: $L_1\times4$, $M\times2$.* **True.** $L_1 = \mu_0n_1^2\pi a_1^2\ell$ (both the field and the number of linking turns double). $M = \mu_0n_1N_2\pi a_2^2$ (only the field doubles).
3. *63 % at $t = \tau$.* **True.** $1 - e^{-1} = 0.632$.
4. *$M$ independent of $I_1$.* **True.** The linked flux is proportional to $I_1$, so the ratio depends only on geometry.
5. *Larger $R$, slower approach.* **False.** $\tau = L_1/R$: a larger $R$ gives a **shorter** time constant (and a smaller final current).

**(e): statements 1–4 are true.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $M$ | $12.13\ \mu\mathrm{H}$ |
| (a) | $\lvert\mathcal{E}_2\rvert$ | $6.064\ \mathrm{mV}$ |
| (b) | linkage per ampere, roles swapped | $M$ (reciprocity) |
| (c) | $\tau$ | $0.4548\ \mathrm{ms}$ |
| (c) | $I_1(t_1 = 1.4\ \mathrm{ms})$ | $1.908\ \mathrm{A}$ |
| (c) | $W$ (settled) | $1.364\ \mathrm{mJ}$ |
| (d) | state for $t \gg \tau$ | $I_1 = 2\ \mathrm{A}$, no voltage on $L_1$, emf $= 0$ |
| (e) | true statements | 1, 2, 3, 4 |

## Traps

> [!trap] What this question is built to catch
> - **The solenoid's area in $M$.** Only the flux through the coil's own turns counts: $\pi a_2^2$, not $\pi a_1^2$.
> - **Forgetting $N_2$.** $M$ is the linkage of all $N_2$ turns.
> - **Reciprocity distractors.** Neither the area ratio nor the turn ratio enters; $M_{12} = M_{21}$.
> - **Emf from flux instead of its rate.** The pick-up emf is largest at $t = 0^+$, when the flux is still zero, and zero once the current has settled.
> - **$\tau = RL$ or $R/L$.** It is $L/R$, so a larger resistance makes the circuit faster.
> - **Unit prefixes.** $M$ in $\mu\mathrm{H}$, emf in $\mathrm{mV}$, $\tau$ in $\mathrm{ms}$, $W$ in $\mathrm{mJ}$.

## How the variants differ

`server.py` randomizes:

- **Numbers.** $n_1$, $a_1$, $\ell$ (always $\ell \ge 10a_1$), $N_2$, $a_2$ (at most $0.75a_1$), the rate $\lvert dI_1/dt\rvert$, $V_0$, $R$, and $t_1$ (between $0.5\tau$ and $3\tau$). The current may be "increasing" or "decreasing"; only the magnitude of the emf is asked, so this changes nothing.
- **Part (d).** Either **just after the switch closes** ($t = 0^+$): $I_1 = 0$, all of $V_0$ across the inductance, $dI_1/dt = V_0/L_1$, and the pick-up emf at its largest, $MV_0/L_1$ (it would be $53.33\ \mathrm{mV}$ in this variant). Or **long after** (this variant): the settled state above.
- **Part (e).** Five statements from a pool of 13, with one to four true. The other true ones: $M\propto N_2$; shifting the coil sideways inside the solenoid leaves $M$ unchanged (uniform field); the open coil's emf is zero whenever $I_1$ is steady. The other false ones: $M\propto\pi a_1^2$; the emf is largest when the flux is largest; doubling $V_0$ doubles $\tau$; at $t = \tau$ the energy is already more than half its final value (it is $(1 - 1/e)^2 \approx 0.40$); the stored energy is zero once the current stops changing.

## Related

- [[2-magnetostatics/15-inductance-magnetic-energy-and-the-potentials#1-self-inductance|Lecture 15 §1, self- and mutual inductance]] · [[2-magnetostatics/15-inductance-magnetic-energy-and-the-potentials#3-computing-l-the-ampère-chain|§3, the Ampère chain]] · [[2-magnetostatics/15-inductance-magnetic-energy-and-the-potentials#4-energy-½li²-and-½μh²-per-cubic-metre|§4, energy]]
- [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential#3-the-solenoid|Lecture 13 §3, the solenoid]] · [[2-magnetostatics/14-faradays-law-and-induced-emf#1-the-law-and-the-flux-it-is-about|Lecture 14 §1, Faraday's law]]
- [[concepts/inductance|Inductance]] · [[concepts/magnetic-energy|Magnetic energy]] · [[concepts/solenoids-and-toroids|Solenoids and toroids]] · [[concepts/faradays-law|Faraday's law]]
- Practice: [[practice/15-inductance-and-magnetic-energy#156-switching-on-an-rl-circuit|15.6 Switching on an RL circuit]] · [[practice/15-inductance-and-magnetic-energy#158-two-coaxial-solenoids|15.8 Two coaxial solenoids]] · [[practice/15-inductance-and-magnetic-energy#151-a-long-solenoid-by-the-numbers|15.1 A long solenoid by the numbers]]
- [[0-toolkit/05-lectures-11-20-summary#5-inductance-energy-potentials-lecture-15|Lectures 11–20 summary §5]] · [[exams/exam-2|Exam 2]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
