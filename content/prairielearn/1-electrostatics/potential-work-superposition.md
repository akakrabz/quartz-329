---
title: "Potential by superposition, work and potential energy"
description: "Worked variant (seed 8480) of the PrairieLearn question `potential-work-superposition`: the potential of two point charges at two points, the work of an external agent carrying a third charge slowly between them, and the sign bookkeeping of potential energy."
tags: [prairielearn, worked-variant, electrostatics, potential]
aliases: ["potential-work-superposition"]
---

This is the PrairieLearn question `electrostatics/potential-work-superposition`, the Lecture 5 zone of **Practice 4 · Concept checks, Lectures 1–11**. It draws on [[1-electrostatics/05-curl-free-fields-and-the-electrostatic-potential|Lecture 5]] (potential as work per unit charge, the point-charge potential, scalar superposition, path independence) and on [[1-electrostatics/02-coulombs-law-superposition-and-gauss|Lecture 2]] for superposition itself. This page solves one variant (seed 8480). The variants on [pl.vops.ch](https://pl.vops.ch) have other charges, positions and points, a moving charge of either sign, so the work can come out positive or negative, and a different set of five statements in (d).

## The variant (seed 8480)

Two point charges are held fixed in free space, both in the plane $z = 0$ (coordinates $(x,\ y)$ in centimetres):

$$
q_1 = +3\ \mathrm{nC}\ \text{ at } (-1,\ 3)\ \mathrm{cm},\qquad q_2 = -7\ \mathrm{nC}\ \text{ at } (1,\ -2)\ \mathrm{cm}.
$$

The points $A = (6,\ -3)\ \mathrm{cm}$ and $B = (6,\ 7)\ \mathrm{cm}$ lie in the same plane. Take $V(\infty) = 0$ and $\epsilon_0 = 8.854\times10^{-12}\ \mathrm{F/m}$, so that $1/(4\pi\epsilon_0) = 8.988\times10^{9}\ \mathrm{m/F}$.

A third point charge $q_3 = -4\ \mathrm{nC}$ is then carried by an external agent from $A$ to $B$ **slowly**: it starts and ends at rest, and $q_1$, $q_2$ do not move. $U = q_3V$ denotes the electric potential energy of $q_3$ in the field of $q_1$ and $q_2$.

**(a)** The potentials produced by $q_1$ and $q_2$ at the two points: $V_A$ and $V_B$, in V.

**(b)** The work done *by the external agent* in carrying $q_3$ from $A$ to $B$ (positive if the agent does positive work on $q_3$): $W_{\text{ext}} =$ ___ $\mu\mathrm{J}$.

**(c)** Which statement about the move from $A$ to $B$ is correct?

- $U$ increases, and the electric field does negative work on $q_3$.
- $U$ does not change: $q_3$ starts and ends at rest, so no net work is done on it.
- The change in $U$ depends on the path from $A$ to $B$, so it cannot be found from $V_A$ and $V_B$ alone.
- $U$ decreases, and the electric field does negative work on $q_3$.
- $U$ decreases, and the electric field does positive work on $q_3$.

**(d)** Select **all** the true statements. All fields are electrostatic. PrairieLearn shows **five** statements, picked at random from the pool of thirteen below (between one and four of the five are true), in random order:

1. An electron released from rest at a point where $\mathbf{E}\neq0$ starts to move toward higher potential.
2. If every source charge is doubled, $V$ doubles at every point (with $V(\infty) = 0$).
3. An electron that moves from a point at $0\ \mathrm{V}$ to a point at $+10\ \mathrm{V}$ gains $10\ \mathrm{eV}$ of potential energy.
4. Midway between two equal positive point charges, $\mathbf{E} = 0$ but $V \neq 0$ (with $V(\infty) = 0$).
5. If $V = 0$ at a point, then $\mathbf{E} = 0$ at that point.
6. The electrostatic field does nonzero net work on a charge carried once around a closed loop that encircles a positive point charge.
7. The work an external agent does to carry a charge slowly between two given points is the same for every path joining them.
8. Carrying a charge slowly along an equipotential surface takes no work.
9. Point $A$ is at a higher potential than point $B$.
10. A proton released from rest at a point where $\mathbf{E}\neq0$ starts to move toward higher potential.
11. The work done by the electric field on a charge $q$ that moves from $A$ to $B$ is $q\,[V(B) - V(A)]$.
12. Wherever $\mathbf{E}\neq0$, it is perpendicular to the equipotential surface through that point and points toward lower potential.
13. The potentials of several point charges must be added as vectors, component by component.

Try it on paper before reading on.

## The plan

> [!recipe] Route
> 1. Four distances: each charge to each point. Convert cm to m and nC to C.
> 2. $V = \dfrac{1}{4\pi\epsilon_0}\displaystyle\sum_i\frac{q_i}{R_i}$ at each point: signed numbers, no components.
> 3. Slow move ⇒ no change in kinetic energy ⇒ $W_{\text{ext}} = \Delta U = q_3\,(V_B - V_A)$, with the sign of $q_3$. No path needed.
> 4. The field does the opposite work: $W_{\text{field}} = -W_{\text{ext}}$. Read (c) off the signs.
> 5. For (d), test each statement against $\mathbf{E} = -\nabla V$, $U = qV$ and $\oint\mathbf{E}\cdot d\mathbf{l} = 0$.

## Solution

### (a) The potentials, by scalar superposition

The potential of a point charge is $q/(4\pi\epsilon_0R)$ with $V(\infty) = 0$. Potentials are scalars, so the two charges' contributions simply add, signs included. First the distances, from the coordinate differences in cm:

$$
R_{1A} = \sqrt{7^2 + 6^2} = \sqrt{85} = 9.220\ \mathrm{cm},\qquad R_{2A} = \sqrt{5^2 + 1^2} = \sqrt{26} = 5.099\ \mathrm{cm},
$$

$$
R_{1B} = \sqrt{7^2 + 4^2} = \sqrt{65} = 8.062\ \mathrm{cm},\qquad R_{2B} = \sqrt{5^2 + 9^2} = \sqrt{106} = 10.296\ \mathrm{cm}.
$$

The products $q_i/(4\pi\epsilon_0)$ are $8.988\times10^9\times3\times10^{-9} = 26.964\ \mathrm{V\,m}$ for $q_1$ and $-62.916\ \mathrm{V\,m}$ for $q_2$. Divide by the distances in metres (keep the square roots unrounded in the calculator):

$$
V_A = \frac{26.964}{0.09220} + \frac{-62.916}{0.05099} = 292.47 - 1233.88 = -941.41\ \mathrm{V},
$$

$$
V_B = \frac{26.964}{0.08062} + \frac{-62.916}{0.10296} = 334.45 - 611.09 = -276.64\ \mathrm{V}.
$$

Both are negative because the $-7$ nC charge is the bigger one, and $A$ sits close to it.

**$V_A = -941.4\ \mathrm{V}$, $V_B = -276.6\ \mathrm{V}$.**

### (b) The work of the external agent

The agent carries $q_3$ slowly, so $q_3$ has no kinetic energy at either end. The work–energy theorem then says the agent's work and the field's work add to zero, and the agent's work goes entirely into potential energy:

$$
W_{\text{ext}} = \Delta U = q_3\,(V_B - V_A).
$$

No path is needed: a static $\mathbf{E}$ is curl-free, so every route from $A$ to $B$ gives the same answer. Substitute, keeping the sign of $q_3$:

$$
W_{\text{ext}} = (-4\times10^{-9}\ \mathrm{C})\,\left[(-276.64) - (-941.41)\right]\ \mathrm{V} = (-4\times10^{-9})(664.77)\ \mathrm{J} = -2.659\times10^{-6}\ \mathrm{J}.
$$

$B$ is at the higher potential, but $q_3$ is negative, so its potential energy *drops* on the way. The field pulls $q_3$ along, and the agent only holds it back: negative work.

**$W_{\text{ext}} = -2.659\ \mu\mathrm{J}$.**

### (c) The energy bookkeeping

$\Delta U = W_{\text{ext}} = -2.659\ \mu\mathrm{J}$, so $U$ **decreases**. The field does $W_{\text{field}} = -W_{\text{ext}} = +2.659\ \mu\mathrm{J}$: **positive** work. The correct option is the last one, "$U$ decreases, and the electric field does positive work on $q_3$."

The others:

- "$U$ increases, field negative": the sign of $\Delta U$ is reversed. $\Delta U = q_3\,(V_B - V_A)$ includes the sign of $q_3$.
- "$U$ does not change": starting and ending at rest fixes the kinetic energy, not $U$. The two works cancel each other; $U$ still changes by $W_{\text{ext}}$.
- "Depends on the path": a static field is conservative, so it does not.
- "$U$ decreases, field negative": the field and the agent always do opposite work in a slow move, so their signs must differ.

### (d) The statements

The verdicts below hold for every variant except statement 9, which depends on this variant's numbers.

1. **Electron moves toward higher potential — true.** Its force $-e\mathbf{E}$ points against $\mathbf{E}$, up the potential hill. Its potential energy $U = -eV$ still falls.
2. **Double the charges, double $V$ — true.** $V = \sum_iq_i/(4\pi\epsilon_0R_i)$ is linear in the charges.
3. **Electron from 0 V to +10 V gains 10 eV — false.** $\Delta U = q\,\Delta V = (-e)(+10\ \mathrm{V}) = -10\ \mathrm{eV}$: it *loses* 10 eV.
4. **Midway between equal positive charges, $\mathbf{E} = 0$ but $V \ne 0$ — true.** The two fields cancel; the two potentials are both positive and add.
5. **$V = 0$ implies $\mathbf{E} = 0$ — false.** $\mathbf{E}$ depends on how $V$ changes, not on its value. Midway between $+q$ and $-q$, $V = 0$ but $\mathbf{E}$ points from $+q$ to $-q$.
6. **Nonzero work around a loop that encircles a charge — false.** $\oint\mathbf{E}\cdot d\mathbf{l} = 0$ for every closed loop in electrostatics.
7. **Agent's work is the same for every path — true.** A static $\mathbf{E}$ is curl-free, and $W_{\text{ext}} = q\,\Delta V$.
8. **No work along an equipotential — true.** $W_{\text{ext}} = q\,\Delta V$ and $\Delta V = 0$.
9. **$A$ is at a higher potential than $B$ — false here.** $V_A = -941.4$ V is lower than $V_B = -276.6$ V.
10. **Proton moves toward higher potential — false.** Its force $+e\mathbf{E}$ points along $\mathbf{E}$, toward lower $V$.
11. **Field's work is $q\,[V(B) - V(A)]$ — false.** That is the agent's work, $\Delta U$. The field does $q\,[V(A) - V(B)]$.
12. **$\mathbf{E}$ is perpendicular to equipotentials and points downhill — true.** $dV = -\mathbf{E}\cdot d\mathbf{l}$ is zero for every step within an equipotential, and $\mathbf{E} = -\nabla V$ points toward lower $V$.
13. **Potentials add as vectors — false.** Potential is a scalar: add the signed numbers.

**True: 1, 2, 4, 7, 8, 12. False: 3, 5, 6, 9, 10, 11, 13.** Tick the true ones among the five you are shown.

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $V_A$ | $-941.4\ \mathrm{V}$ |
| (a) | $V_B$ | $-276.6\ \mathrm{V}$ |
| (b) | $W_{\text{ext}}$ | $-2.659\ \mu\mathrm{J}$ |
| (c) | statement | $U$ decreases, and the field does positive work on $q_3$ |
| (d) | true statements in the pool | 1, 2, 4, 7, 8, 12 |

## Traps

> [!trap] What this question is built to catch
> - **Adding potentials as vectors.** $V$ is a scalar: each charge gives a signed number, and the numbers add.
> - **Unit slips.** cm to m and nC to C before dividing; the answer to (b) is asked in $\mu\mathrm{J}$.
> - **Dropping the sign of $q_3$.** $\Delta U = q_3\,\Delta V$: a negative charge moving to higher $V$ *loses* potential energy.
> - **Agent's work versus field's work.** $W_{\text{ext}} = q\,(V_B - V_A) = \Delta U$; $W_{\text{field}} = -W_{\text{ext}}$. "Starts and ends at rest" makes them cancel; it does not make $\Delta U$ zero.
> - **"The work depends on the path."** Not for a static field.
> - **$V = 0$ versus $\mathbf{E} = 0$**, and which way electrons and protons move: positive charges go downhill in $V$, negative charges uphill, and both lose potential energy.

## How the variants differ

- **Charges and positions.** $q_1$, $q_2$ are any nonzero whole number of nC from $-9$ to $9$, at whole-cm points with coordinates from $-5$ to $5$, at least 4 cm apart. $A$ and $B$ are whole-cm points from $-7$ to $7$, at least 2 cm from each charge and 3 cm from each other. The generator redraws until neither $V_A$, $V_B$ nor $V_B - V_A$ is a small difference of large terms, so careful hand arithmetic stays inside the 2% tolerance. The method never changes.
- **The moving charge.** $q_3$ is $\pm1$ to $\pm5$ nC. Its sign and the sign of $V_B - V_A$ together decide whether $U$ rises (agent does positive work, field negative) or falls (as here), and so which option in (c) is right.
- **The statements in (d).** Five drawn from the same thirteen. Only "point $A$ is at a higher potential than point $B$" changes its verdict from variant to variant; compare your $V_A$ and $V_B$.

## Related

- [[1-electrostatics/05-curl-free-fields-and-the-electrostatic-potential#1-why-a-potential-energy-per-unit-charge|Lecture 5 §1: energy per unit charge]] · [[1-electrostatics/05-curl-free-fields-and-the-electrostatic-potential#4-path-independence|Lecture 5 §4: path independence]] · [[1-electrostatics/05-curl-free-fields-and-the-electrostatic-potential#6-from-charge-to-v-the-point-charge-and-superposition|Lecture 5 §6: point charge and superposition]]
- [[1-electrostatics/02-coulombs-law-superposition-and-gauss#3-superposition|Lecture 2 §3: superposition]]
- [[concepts/electrostatic-potential|Electrostatic potential]] · [[concepts/superposition|Superposition]] · [[concepts/conservative-field|Conservative fields]] · [[concepts/electrostatic-energy|Electrostatic energy]]
- Practice: [[practice/05-electrostatic-potential#52-three-charges-one-point|5.2 Three charges, one point]], [[practice/05-electrostatic-potential#53-true-or-false-on-potential|5.3 True or false on potential]], [[practice/05-electrostatic-potential#512-square-of-charges-zero-energy|5.12 Square of charges, zero energy]] · [[practice/topics#potential-work-and-the-energy-of-charges|Topic list: potential, work and the energy of charges]]
- [[exams/midterm-1#problem-types-and-traps|Midterm 1: problem types and traps]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
