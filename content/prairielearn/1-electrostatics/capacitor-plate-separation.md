---
title: "Pulling capacitor plates apart: energy, work and force"
description: "Worked variant (seed 1508) of the PrairieLearn question `capacitor-plate-separation`: capacitance, stored energy, the agent's work and the force when the plates of a battery-connected air capacitor are pulled apart, plus the energy bookkeeping."
tags: [prairielearn, worked-variant, electrostatics, exam-1]
aliases: ["capacitor-plate-separation"]
---

This is the PrairieLearn question `electrostatics/capacitor-plate-separation`. It appears in **Practice 1 · Concept checks, Lectures 1–11**, as the Lecture 10 question. It uses the parallel-plate capacitance and the stored energy ([[1-electrostatics/10-capacitance-and-conductance#2-parallel-plates-both-ways|Lecture 10 §2]] and [[1-electrostatics/10-capacitance-and-conductance#5-energy-stored-in-a-capacitor-and-in-the-field|§5]]) and the field of a charged sheet ([[1-electrostatics/03-gauss-law-at-work#3b-infinite-sheet-planar|Lecture 3 §3b]]) for the force. This page solves one variant, seed 1508, in which **the battery stays connected** while the plates move. The variants on [pl.vops.ch](https://pl.vops.ch) change the area, the gaps and the voltage, and half of them **disconnect the battery** first, which changes (b)–(f). That case is summarized under "How the variants differ".

## The variant (seed 1508)

Two parallel metal plates, each of area $A = 250\ \mathrm{cm^2}$, face each other across an air gap $d_1 = 1.5\ \mathrm{mm}$. A battery charges them to a voltage $V_0 = 150\ \mathrm{V}$. **The battery stays connected** throughout, holding the voltage between the plates at $V_0$, while an external agent (you) slowly pulls the plates apart, from $d_1$ to $d_2$. The final gap is $d_2 = 3\ \mathrm{mm}$; the plates stay parallel and nothing acquires kinetic energy.

Treat air as vacuum ($\epsilon_0 = 8.854\times10^{-12}\ \mathrm{F/m}$) and ignore fringing. "Work done by you" is the work of the external pulling force; the force asked for in (d) is the magnitude of the electric attraction between the plates.

**(a)** The capacitance before and after the separation: $C_1$ and $C_2$ in $\mathrm{pF}$.

**(b)** The electrostatic energy stored in the capacitor before and after: $W_1$ and $W_2$ in $\mu\mathrm{J}$.

**(c)** The work done by you in moving the plates from $d_1$ to $d_2$ (signed: positive if you supply energy): $W_{\text{you}}$ in $\mu\mathrm{J}$.

**(d)** The attractive force between the plates when the gap is $d_1$, and when it is $d_2$: $F(d_1)$ and $F(d_2)$ in $\mathrm{mN}$.

**(e)** Which statement describes the energy bookkeeping of this separation correctly?

- Your work is negative: the stored energy falls, so the plates push apart by themselves and you only hold them back.
- The battery does no work because its voltage stays constant, so your work is just the change in stored energy, $W_2 - W_1$.
- The stored energy falls while charge flows back into the battery, which absorbs twice that drop: one half comes from the field, the other half is your work.
- The battery supplies energy to hold the voltage at $V_0$; that energy, plus your work, ends up stored in the field.

**(f)** Select **all** statements that are true for this capacitor, with the battery connected or disconnected as described above. PrairieLearn shows five statements drawn from the pool of thirteen below, with one to four of them true; the pool is listed in full so you can practise on all of it.

1. The field $E$ in the gap is the same at $d_2$ as at $d_1$.
2. The charge on each plate is the same at $d_2$ as at $d_1$.
3. The voltage between the plates is the same at $d_2$ as at $d_1$.
4. The stored energy is larger at $d_2$ than at $d_1$.
5. The energy density in the gap is the same at $d_2$ as at $d_1$.
6. Charge flows from the plates back into the battery during the separation.
7. You must do positive work to pull the plates apart.
8. Pulling the plates apart lowers the capacitance.
9. At the initial gap $d_1$, the force between the plates is the same whether or not the battery is connected.
10. The force on one plate equals its charge times the full field in the gap, $QE$.
11. The attractive force grows as the plates move apart.
12. Charging to $2V_0$ instead (same plates) would double the force at $d_1$.
13. The work you do equals the change in stored energy, $W_2 - W_1$.

The number boxes accept answers within 1%. Try it yourself before reading on.

## The plan

> [!recipe] Fixed voltage: follow $V_0$, and let the battery into the energy balance
> 1. $C = \epsilon_0A/x$ at each gap. It depends only on geometry, so (a) is the same with or without the battery.
> 2. With $V_0$ fixed: $W = \tfrac12CV_0^2$ at each gap, and $Q = CV_0$ at each gap.
> 3. Energy conservation: $W_{\text{you}} + W_{\text{battery}} = \Delta W$, with $W_{\text{battery}} = V_0\,\Delta Q$.
> 4. Force: one plate's charge times the *other* plate's field, $F = Q^2/(2\epsilon_0A)$, with the $Q$ of that gap.
> 5. Check the work as $\int F\,dx$, then go through the statements with "what is fixed?" in mind.

## Solution

### (a) $C_1$ and $C_2$

The parallel-plate formula, with $A = 250\ \mathrm{cm^2} = 0.025\ \mathrm{m^2}$:

$$
C_1 = \frac{\epsilon_0A}{d_1} = \frac{(8.854\times10^{-12})(0.025)}{1.5\times10^{-3}}\ \mathrm{F} = 147.6\ \mathrm{pF},\qquad
C_2 = \frac{\epsilon_0A}{d_2} = \frac{C_1}{2} = 73.78\ \mathrm{pF}.
$$

**(a) $C_1 = 147.6\ \mathrm{pF}$, $C_2 = 73.78\ \mathrm{pF}$.**

### (b) $W_1$ and $W_2$

The battery holds the voltage at $V_0$, so use the form of the energy that has $V$ in it:

$$
W_1 = \tfrac12C_1V_0^2 = \tfrac12(147.6\times10^{-12})(150)^2\ \mathrm{J} = 1.660\ \mu\mathrm{J},\qquad
W_2 = \tfrac12C_2V_0^2 = 0.8301\ \mu\mathrm{J}.
$$

The stored energy *falls*, by the factor $d_1/d_2 = 1/2$. Check from the field: $E = V_0/x$ goes from $100\ \mathrm{kV/m}$ to $50\ \mathrm{kV/m}$. The energy density $\tfrac12\epsilon_0E^2$ drops by 4 while the volume doubles, a net factor of $1/2$.

**(b) $W_1 = 1.660\ \mu\mathrm{J}$, $W_2 = 0.8301\ \mu\mathrm{J}$.**

### (c) Your work

The plate charge follows $C$: $Q_1 = C_1V_0 = 22.13\ \mathrm{nC}$ and $Q_2 = C_2V_0 = 11.07\ \mathrm{nC}$. So $\Delta Q = -11.07\ \mathrm{nC}$ flows back into the battery. A source at fixed voltage does work $V_0\,\Delta Q$ when charge passes through it:

$$
W_{\text{battery}} = V_0\,\Delta Q = (150)(-11.07\times10^{-9})\ \mathrm{J} = -1.660\ \mu\mathrm{J}.
$$

It is negative: the battery is being charged and absorbs $1.660\ \mu\mathrm{J}$. Energy conservation (no kinetic energy, no losses):

$$
W_{\text{you}} + W_{\text{battery}} = W_2 - W_1
\quad\Longrightarrow\quad
W_{\text{you}} = (0.8301 - 1.660) - (-1.660)\ \mu\mathrm{J} = +0.8301\ \mu\mathrm{J}.
$$

In symbols, $V_0\,\Delta Q = V_0^2\,\Delta C = 2\,\Delta W$, so $W_{\text{you}} = -\Delta W = \tfrac12V_0^2(C_1 - C_2)$. Check by integrating the force from (d): $\int_{d_1}^{d_2}\epsilon_0AV_0^2/(2x^2)\,dx = \tfrac12V_0^2(C_1 - C_2) = 0.8301\ \mu\mathrm{J}$.

**(c) $W_{\text{you}} = 0.8301\ \mu\mathrm{J}$.**

### (d) The force at $d_1$ and at $d_2$

Each plate is a sheet of charge $\rho_s = Q/A$. A plate is pushed only by the field of the *other* plate, which is $\rho_s/(2\epsilon_0)$ (Lecture 3 §3b), not by the full gap field $\rho_s/\epsilon_0$. So

$$
F = Q\cdot\frac{Q/A}{2\epsilon_0} = \frac{Q^2}{2\epsilon_0A}.
$$

At $d_1$, $Q_1 = 22.13\ \mathrm{nC}$:

$$
F(d_1) = \frac{(22.13\times10^{-9})^2}{2(8.854\times10^{-12})(0.025)}\ \mathrm{N} = 1.107\ \mathrm{mN}.
$$

At $d_2$ the charge has halved, so the force drops by 4: $F(d_2) = 0.2767\ \mathrm{mN}$. In terms of $V_0$: $F(x) = \epsilon_0AV_0^2/(2x^2)$, so $F(d_2) = F(d_1)(d_1/d_2)^2$.

**(d) $F(d_1) = 1.107\ \mathrm{mN}$, $F(d_2) = 0.2767\ \mathrm{mN}$.**

### (e) Energy bookkeeping

From (b) and (c): the field gave up $0.8301\ \mu\mathrm{J}$, you put in $0.8301\ \mu\mathrm{J}$, and the battery absorbed the sum, $1.660\ \mu\mathrm{J}$, twice the drop in stored energy.

- *"Your work is negative … the plates push apart by themselves."* **Wrong.** The plates carry opposite charges and always attract; your pull is along the motion, so your work is positive.
- *"The battery does no work because its voltage stays constant."* **Wrong.** Charge $\Delta Q = V_0\,\Delta C$ passes through it, so it does work $V_0\,\Delta Q \ne 0$. Leaving it out would give $W_{\text{you}} = W_2 - W_1 < 0$, which contradicts the attraction.
- *"The stored energy falls while charge flows back into the battery, which absorbs twice that drop: one half from the field, the other half your work."* **Correct.**
- *"The battery supplies energy … that energy, plus your work, ends up stored in the field."* **Wrong.** $Q = CV_0$ falls, so charge flows *into* the battery; and the stored energy falls, it does not grow.

**(e) The third statement.**

### (f) Select all

Here $V_0$ is fixed, so $E = V_0/x$, $Q = CV_0$ and $W = \tfrac12CV_0^2$ all fall as the gap grows.

1. Same $E$: **false**. $E = V_0/x$ halves.
2. Same charge: **false**. $Q = CV_0$ halves; the difference goes back into the battery.
3. Same voltage: **true**. The battery holds it at $V_0$.
4. Stored energy larger at $d_2$: **false**. It halves, (b).
5. Same energy density: **false**. $\tfrac12\epsilon_0E^2$ falls by 4.
6. Charge flows back into the battery: **true**. $11.07\ \mathrm{nC}$ of it, (c).
7. You do positive work: **true**. The plates attract, so you pull along the motion.
8. Capacitance falls: **true**. $C = \epsilon_0A/x$.
9. Same force at $d_1$ either way: **true**. At $d_1$ both setups have the same $Q$ and $E$, and the force depends only on them.
10. Force $= QE$: **false**. It is $\tfrac12QE$: a plate does not push itself. $QE$ would give $2.21\ \mathrm{mN}$, twice the answer to (d).
11. Force grows with the gap: **false**. Here it falls as $1/x^2$; at fixed $Q$ it would stay constant. It never grows.
12. $2V_0$ doubles the force: **false**. $F\propto V_0^2$, so it would be four times as large.
13. Your work $= W_2 - W_1$: **false** here. $W_2 - W_1 = -0.8301\ \mu\mathrm{J}$ while your work is $+0.8301\ \mu\mathrm{J}$; the battery's term is missing.

**(f) True: 3, 6, 7, 8, 9. Tick whichever of these appear among your five.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $C_1$ | $147.6\ \mathrm{pF}$ |
| (a) | $C_2$ | $73.78\ \mathrm{pF}$ |
| (b) | $W_1$ | $1.660\ \mu\mathrm{J}$ |
| (b) | $W_2$ | $0.8301\ \mu\mathrm{J}$ |
| (c) | $W_{\text{you}}$ | $0.8301\ \mu\mathrm{J}$ |
| (d) | $F(d_1)$ | $1.107\ \mathrm{mN}$ |
| (d) | $F(d_2)$ | $0.2767\ \mathrm{mN}$ |
| (e) | bookkeeping | the battery absorbs twice the drop in stored energy (third option) |
| (f) | true statements in the pool | 3, 6, 7, 8, 9 |

## Traps

> [!trap] What this question is built to catch
> - **Not deciding what is fixed.** Battery connected: $V$ fixed, $W = \tfrac12CV_0^2$ falls. Battery disconnected: $Q$ fixed, $W = Q^2/2C$ grows. Using the wrong form flips the sign of $\Delta W$.
> - **Leaving the battery out of the energy balance.** With $V_0$ fixed, $W_{\text{you}} = \Delta W - V_0\,\Delta Q$, not $\Delta W$.
> - **Concluding from a falling $W$ that the plates repel.** Opposite charges always attract; the battery's share explains the falling $W$.
> - **$F = QE$ with the full gap field.** A plate feels only the other plate's field, $E/2$: $F = \tfrac12QE = Q^2/(2\epsilon_0A)$.
> - **Using $Q_1$ for the force at $d_2$.** At fixed $V_0$ the charge has dropped to $Q_2$, so $F(d_2) = F(d_1)/4$ here.

## How the variants differ

`server.py` draws the case (battery connected or disconnected, 50/50), $A \in \{100, 120, 150, 200, 250, 300\}\ \mathrm{cm^2}$, $d_1 \in \{0.5, 0.8, 1.0, 1.2, 1.5\}$ mm, $d_2 = k\,d_1$ with $k \in \{1.5, 2, 2.5, 3, 4\}$, and $V_0 \in \{100, 150, 200, 250, 300, 400, 500\}$ V. The order of the options in (e) is shuffled.

- **(a)** and **$W_1$, $F(d_1)$** are the same in both cases.
- **Battery connected** (this page): $W_2 = W_1/k$, $W_{\text{you}} = W_1 - W_2$, $F(d_2) = F(d_1)/k^2$. True in the pool: 3, 6, 7, 8, 9.
- **Battery disconnected**: $Q = C_1V_0$ is fixed, so $E$ and the energy density are unchanged, $V$ rises to $kV_0$, $W_2 = kW_1$, and $W_{\text{you}} = W_2 - W_1$ (no battery term). The force is constant, $F(d_2) = F(d_1)$, and $F\,(d_2 - d_1)$ equals your work. In (e) the right statement is "all of your work is stored". True in the pool: 1, 2, 4, 5, 7, 8, 9, 13.

## Related

- [[1-electrostatics/10-capacitance-and-conductance#2-parallel-plates-both-ways|Lecture 10 §2: parallel plates]] and [[1-electrostatics/10-capacitance-and-conductance#5-energy-stored-in-a-capacitor-and-in-the-field|§5: energy stored in a capacitor]]
- [[1-electrostatics/03-gauss-law-at-work#3b-infinite-sheet-planar|Lecture 3 §3b: the field of one sheet]] (why the force uses $E/2$)
- [[concepts/electrostatic-energy|Electrostatic energy]], [[concepts/capacitance|Capacitance]]
- [[practice/10-capacitance-and-conductance#1010-pulling-capacitor-plates-apart|Practice 10.10: pulling capacitor plates apart]] (both cases, worked)
- [[practice/topics#capacitance-stored-energy-and-force|Practice by topic: capacitance, stored energy and force]]
- [[prairielearn/1-electrostatics/dielectric-insertion|Worked variant: filling a capacitor with a dielectric]] (the same "what is fixed?" question)
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
