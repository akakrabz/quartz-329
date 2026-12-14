---
title: "Lorentz force: components, power, and the velocity selector"
description: "Worked variant (seed 8988) of the PrairieLearn question `lorentz-force-work`: the force q(E + v×B) component by component, the power F·v, which statements about magnetic forces are true, and the direction and speed a velocity selector passes."
tags: [prairielearn, worked-variant, electrostatics, exam-1]
aliases: ["lorentz-force-work"]
---

This is the PrairieLearn question `electrostatics/lorentz-force-work`, in **Practice 4 · Concept checks, Lectures 1–11** (its Lecture 1 slot). It uses the Lorentz force as the definition of $\mathbf{E}$ and $\mathbf{B}$ from [[1-electrostatics/01-fields-forces-and-the-maxwell-roadmap#1-why-fields-at-all|Lecture 1 §1]] and the velocity selector from [[1-electrostatics/02-coulombs-law-superposition-and-gauss#1-force-first-then-field|Lecture 2 §1]]. This page solves one variant (seed 8988). The variants on [pl.vops.ch](https://pl.vops.ch) have other numbers and other signs: the charge can be positive, the power can be negative or zero, the five statements in (c) are drawn from a pool, and the selector's fields point along other axes, so a different direction is selected.

## The variant (seed 8988)

A small particle with charge $q = -5\ \mu\text{C}$ moves through a region of uniform, static fields

$$
\mathbf{E} = \left(6\,\hat{x} - \hat{y} - 2\,\hat{z}\right)\ \text{kV/m},\qquad \mathbf{B} = \left(-\hat{x} - \hat{y} + 3\,\hat{z}\right)\ \text{T}.
$$

At the instant of interest its velocity is

$$
\mathbf{v} = \left(-\hat{x} - 3\,\hat{y} - \hat{z}\right)\ \text{km/s}.
$$

Ignore gravity. Parts (d) and (e) describe a separate experiment.

**(a)** The total electromagnetic force on the particle at this instant, component by component: $F_x$, $F_y$, $F_z$ in mN.

**(b)** The power the fields deliver to the particle at this instant, $P = \mathbf{F}\cdot\mathbf{v}$ (positive when the particle is gaining kinetic energy), in W.

**(c)** Select **all** the statements that are true. (PrairieLearn may show them in another order.)

1. For a negative charge moving in a direction not parallel to $\mathbf{B}$, the magnetic force points along $\mathbf{v}\times\mathbf{B}$.
2. Because the magnetic force does no work, it cannot change the particle's velocity vector.
3. The magnetic force on a moving positive charge points along $\mathbf{B}$.
4. A strong enough static magnetic field, acting alone, can speed up a charged particle.
5. At the instant described above, the particle's speed is increasing.

**(d)** A separate experiment: a velocity selector. In a region of crossed, uniform, static fields

$$
\mathbf{E} = -30\,\hat{y}\ \text{kV/m},\qquad \mathbf{B} = -75\,\hat{z}\ \text{mT},
$$

a beam of lithium ions Li$^+$ is injected along one of the six directions $\pm\hat{x}$, $\pm\hat{y}$, $\pm\hat{z}$. For exactly one of these directions there is a speed at which the particles pass straight through, undeflected. Which direction is it?

- $-\hat{y}$
- $-\hat{x}$
- either $+\hat{x}$ or $-\hat{x}$: once the speed is right, the sense of motion along that axis does not matter
- $+\hat{x}$
- $-\hat{z}$

And what speed must the particles have in that direction? $v$ in km/s.

**(e)** Which statement about the selector of part (d) is correct? (PrairieLearn may show them in another order.)

- The selected velocity is fixed by the two fields alone: particles of any charge, any mass and either sign of charge pass straight through at that velocity.
- The selected speed also depends on the charge-to-mass ratio $q/m$ of the particles.
- Positive particles pass along the direction found in (d); negative particles must be injected in the opposite direction.
- A more highly charged ion (say charge $+2e$ instead of $+e$) must move faster to pass undeflected, because the electric force on it is larger.
- Heavier ions must move faster than lighter ones to balance the electric force.

Try it yourself before reading on.

## The plan

> [!recipe] Route
> 1. Pick units that keep the numbers integer: $(\text{km/s})(\text{T}) = \text{kV/m}$, $(\mu\text{C})(\text{kV/m}) = \text{mN}$, $(\text{mN})(\text{km/s}) = \text{W}$.
> 2. Expand $\mathbf{v}\times\mathbf{B}$ as a determinant, add $\mathbf{E}$, multiply by $q$ with its sign.
> 3. Power: $P = \mathbf{F}\cdot\mathbf{v}$. Check it against $q\,\mathbf{E}\cdot\mathbf{v}$, because the magnetic part does no work.
> 4. Selector: zero force needs $\mathbf{v}\times\mathbf{B} = -\mathbf{E}$. Test the axis directions with the cyclic rule, then balance magnitudes, $v = E_0/B_0$.
> 5. For the statements, use two facts: $q\,\mathbf{v}\times\mathbf{B}$ is perpendicular to both $\mathbf{v}$ and $\mathbf{B}$, and $q$ cancels from a zero-force condition.

## Solution

### (a) The force, component by component

The force on a moving charge is the Lorentz force,

$$
\mathbf{F} = q\left(\mathbf{E} + \mathbf{v}\times\mathbf{B}\right).
$$

First the units. Since $1\ \text{T} = 1\ \text{V s/m}^2$, a velocity in km/s times a field in T gives $10^3\ \text{V/m} = 1\ \text{kV/m}$. So $\mathbf{v}\times\mathbf{B}$ comes out in kV/m, the same unit as $\mathbf{E}$, and the two can be added directly.

Expand the cross product with $\mathbf{v} = (-1, -3, -1)$ and $\mathbf{B} = (-1, -1, 3)$. Keep the minus sign in front of the $\hat{y}$ bracket:

$$
\mathbf{v}\times\mathbf{B} =
\hat{x}\big[(-3)(3) - (-1)(-1)\big]
- \hat{y}\big[(-1)(3) - (-1)(-1)\big]
+ \hat{z}\big[(-1)(-1) - (-3)(-1)\big]
= \left(-10\,\hat{x} + 4\,\hat{y} - 2\,\hat{z}\right)\ \text{kV/m}.
$$

Add $\mathbf{E}$:

$$
\mathbf{E} + \mathbf{v}\times\mathbf{B} = \left(-4\,\hat{x} + 3\,\hat{y} - 4\,\hat{z}\right)\ \text{kV/m}.
$$

Multiply by $q = -5\ \mu\text{C}$. Since $(\mu\text{C})(\text{kV/m}) = 10^{-6}\cdot10^{3}\ \text{N} = \text{mN}$, the result is in mN, and the negative charge flips every component:

$$
\mathbf{F} = (-5)\left(-4\,\hat{x} + 3\,\hat{y} - 4\,\hat{z}\right)\ \text{mN} = \left(20\,\hat{x} - 15\,\hat{y} + 20\,\hat{z}\right)\ \text{mN}.
$$

**$F_x = 20\ \text{mN}$, $F_y = -15\ \text{mN}$, $F_z = 20\ \text{mN}$.**

### (b) The power

The power delivered by a force is $P = \mathbf{F}\cdot\mathbf{v}$, and $(\text{mN})(\text{km/s}) = \text{W}$:

$$
P = (20)(-1) + (-15)(-3) + (20)(-1) = -20 + 45 - 20 = 5\ \text{W}.
$$

Check it another way. The magnetic part of the force is perpendicular to $\mathbf{v}$, so it delivers no power:

$$
(\mathbf{v}\times\mathbf{B})\cdot\mathbf{v} = (-10)(-1) + (4)(-3) + (-2)(-1) = 10 - 12 + 2 = 0 .
$$

So all of the power comes from the electric force. With $\mathbf{E}\cdot\mathbf{v} = (6)(-1) + (-1)(-3) + (-2)(-1) = -1\ \text{(kV/m)(km/s)}$,

$$
P = q\,\mathbf{E}\cdot\mathbf{v} = (-5)(-1) = 5\ \text{W}. 
$$

The two routes agree. $P \gt 0$, so the fields are feeding kinetic energy to the particle at this instant.

**$P = 5\ \text{W}$.**

### (c) Which statements are true

1. *For a negative charge … the magnetic force points along $\mathbf{v}\times\mathbf{B}$.* **False.** The force is $q\,\mathbf{v}\times\mathbf{B}$. With $q \lt 0$ it points along $-\mathbf{v}\times\mathbf{B}$.
2. *Because the magnetic force does no work, it cannot change the velocity vector.* **False.** No work means the *speed* cannot change. The *direction* of $\mathbf{v}$ can, and does: that is why a charge circles in a uniform $\mathbf{B}$.
3. *The magnetic force on a moving positive charge points along $\mathbf{B}$.* **False.** A cross product is perpendicular to both of its factors, so $q\,\mathbf{v}\times\mathbf{B}\perp\mathbf{B}$. "Force along the field" is true of $\mathbf{E}$, not of $\mathbf{B}$.
4. *A strong enough static magnetic field, acting alone, can speed up a charged particle.* **False.** The magnetic force is always perpendicular to $\mathbf{v}$, so it does no work, however large $B$ is.
5. *At the instant described above, the particle's speed is increasing.* **True.** $\dfrac{d}{dt}\left(\tfrac12 mv^2\right) = \mathbf{F}\cdot\mathbf{v} = P = 5\ \text{W} \gt 0$.

**Select only statement 5.**

### (d) The velocity selector: direction and speed

A particle goes straight through only if the net force is zero:

$$
q\left(\mathbf{E} + \mathbf{v}\times\mathbf{B}\right) = 0 \quad\Longleftrightarrow\quad \mathbf{v}\times\mathbf{B} = -\mathbf{E} = +30\,\hat{y}\ \text{kV/m}.
$$

So we need a direction $\hat{u}$ with $\hat{u}\times(-\hat{z})$ along $+\hat{y}$. Test the candidates with the cyclic rule $\hat{x}\times\hat{y} = \hat{z}$, $\hat{y}\times\hat{z} = \hat{x}$, $\hat{z}\times\hat{x} = \hat{y}$:

- $+\hat{x}$: $\hat{x}\times(-\hat{z}) = -(\hat{x}\times\hat{z}) = +\hat{y}$. Exactly the required direction. This is the direction of $\mathbf{E}\times\mathbf{B}$.
- $-\hat{x}$: gives $-\hat{y}$, along $\mathbf{E}$. The magnetic force then adds to $q\mathbf{E}$ instead of cancelling it.
- "either $+\hat{x}$ or $-\hat{x}$": wrong. Reversing $\mathbf{v}$ reverses the magnetic force but not the electric one. One sense gives zero force, the other gives $2q\mathbf{E}$.
- $-\hat{y}$ (along $\mathbf{E}$): $\hat{y}\times\hat{z}$ is along $\hat{x}$, perpendicular to $\mathbf{E}$, so nothing can cancel $q\mathbf{E}$.
- $-\hat{z}$ (along $\mathbf{B}$): $\mathbf{v}\times\mathbf{B} = 0$, so there is no magnetic force at all and $q\mathbf{E}$ is unbalanced.

**The direction is $+\hat{x}$.**

Now balance magnitudes. Along $+\hat{x}$, $\lvert\mathbf{v}\times\mathbf{B}\rvert = vB_0$, so $vB_0 = E_0$:

$$
v = \frac{E_0}{B_0} = \frac{30\times10^{3}\ \text{V/m}}{75\times10^{-3}\ \text{T}} = 4.00\times10^{5}\ \text{m/s}.
$$

**$v = 400\ \text{km/s}$.** Faster ions are bent along the magnetic force, slower ones along the electric force.

### (e) What the selector depends on

The condition $q(\mathbf{E} + \mathbf{v}\times\mathbf{B}) = 0$ is a condition on $\mathbf{v}$ alone. The charge divides out, so its size and its sign do not matter. The mass never enters, because a particle with zero net force does not accelerate.

- *Fixed by the two fields alone; any charge, any mass, either sign passes.* **Correct.**
- *Depends on $q/m$.* Wrong: $q$ cancels and $m$ never appears. Mass matters only after a particle is deflected, as in a mass spectrometer, $R = mv/(\lvert q\rvert B)$.
- *Negative particles must go the opposite way.* Wrong: for a negative charge both $q\mathbf{E}$ and $q\,\mathbf{v}\times\mathbf{B}$ reverse, so they still cancel at the same velocity.
- *A $+2e$ ion must move faster.* Wrong: both forces double, $\lvert q\rvert E_0 = \lvert q\rvert vB_0$ gives the same $v$.
- *Heavier ions must move faster.* Wrong: mass is not in the force balance.

**The correct statement is the first: the selected velocity is fixed by $\mathbf{E}$ and $\mathbf{B}$ alone.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $F_x$ | $20\ \text{mN}$ |
| (a) | $F_y$ | $-15\ \text{mN}$ |
| (a) | $F_z$ | $20\ \text{mN}$ |
| (b) | $P$ | $5\ \text{W}$ |
| (c) | true statements | only 5 (the speed is increasing) |
| (d) | direction | $+\hat{x}$ |
| (d) | $v$ | $400\ \text{km/s}$ |
| (e) | correct statement | the velocity is fixed by the fields alone |

## Traps

> [!trap] What this question is built to catch
> - **The middle bracket of the determinant carries a minus sign.** Dropping it flips $F_y$ here ($+4$ in $\mathbf{v}\times\mathbf{B}$ becomes $-4$).
> - **A negative $q$ flips the whole force,** both the electric and the magnetic part. The magnetic force on a negative charge is along $-\mathbf{v}\times\mathbf{B}$.
> - **No work is not "no effect".** The magnetic force changes the direction of $\mathbf{v}$, never the speed, so only $q\mathbf{E}$ delivers power: $P = q\,\mathbf{E}\cdot\mathbf{v}$.
> - **The magnetic force is perpendicular to $\mathbf{B}$,** not along it.
> - **In a selector the sense of motion matters.** Along $\mathbf{E}\times\mathbf{B}$ the forces cancel; along $\mathbf{B}\times\mathbf{E}$ they add. Moving along $\mathbf{E}$ or $\mathbf{B}$ never works.
> - **Charge and mass drop out of $v = E_0/B_0$.** Keep the selector (zero force) apart from the spectrometer (deflection, where $m$ and $\lvert q\rvert$ matter).

## How the variants differ

`server.py` randomizes:

- **Part (a)–(b) numbers.** $q$ is one of $\pm1,\dots,\pm5\ \mu\text{C}$; the components of $\mathbf{E}$ are integers from $-6$ to $6$ kV/m, of $\mathbf{v}$ from $-5$ to $5$ km/s, of $\mathbf{B}$ from $-3$ to $3$ T, each vector with at least two nonzero components. All answers are integers. The method is the same every time. $P$ can come out positive (speeding up), negative (slowing down) or zero ($\mathbf{E}\perp\mathbf{v}$: the speed is momentarily constant, even though $\mathbf{F}\ne0$).
- **Part (c).** Five statements from a pool of fifteen, at most one per theme, with one to four of them true. The themes: the magnetic force is perpendicular to $\mathbf{v}$ and to $\mathbf{B}$; it does no work and changes direction, not speed; a charge at rest, or moving along $\mathbf{B}$, feels no magnetic force; $\mathbf{E}$ is defined with the test charge at rest; the magnetic force is largest for $\mathbf{v}\perp\mathbf{B}$; the sign of $q$; none of the power in (b) is magnetic; and "the speed is increasing" or "decreasing" at this instant, whose truth follows the sign of $P$.
- **Part (d).** $\mathbf{E}$ and $\mathbf{B}$ lie along two different axes with random signs. The selected direction is always $\hat{E}\times\hat{B}$; find it with the cyclic rule. $E_0$ and $B_0$ are chosen so that $v = E_0/B_0$ is a whole number from 100 to 2000 km/s. With $E_0$ in kV/m and $B_0$ in mT, $v\,[\text{km/s}] = 1000\,E_0/B_0$. The particle (protons, electrons, alpha particles, Cl$^-$ or Li$^+$) changes nothing.
- **Part (e)** is the same in every variant.

## Related

- [[1-electrostatics/01-fields-forces-and-the-maxwell-roadmap#1-why-fields-at-all|Lecture 1 §1]] (the Lorentz force defines $\mathbf{E}$ and $\mathbf{B}$) and [[1-electrostatics/02-coulombs-law-superposition-and-gauss#1-force-first-then-field|Lecture 2 §1]] (velocity and mass selectors)
- [[concepts/lorentz-force|Lorentz force]] · [[concepts/electric-field|Electric field E]] · [[concepts/magnetic-field|Magnetic field: B and H]]
- Practice: [[practice/02-coulombs-law-superposition-and-gauss#24-a-velocity-selector|2.4 A velocity selector]], [[practice/02-coulombs-law-superposition-and-gauss#211-a-boron-mass-spectrometer|2.11 A boron mass spectrometer]], and the list [[practice/topics#magnetic-force-and-charged-particles|Magnetic force and charged particles]]
- [[exams/midterm-1|Midterm 1]]
- [[0-toolkit/06-prairielearn-guide#practice-4--concept-checks-lectures-111|PrairieLearn guide: Practice 4]] · [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
