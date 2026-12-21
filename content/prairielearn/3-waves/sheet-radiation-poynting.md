---
title: "A cosine current sheet: wave parameters, E and H, and the instantaneous Poynting vector"
description: "Worked variant (seed 3755) of the PrairieLearn question `sheet-radiation-poynting`: v_p, β and λ of the waves a cosine current sheet radiates into a dielectric, E and H at a point by the delayed source, and S = E × H."
tags: [prairielearn, worked-variant, waves, radiation]
aliases: ["sheet-radiation-poynting"]
---

This page works through the PrairieLearn question `waves/sheet-radiation-poynting`, which is the Lecture 19 question of **Practice 4 · Concept checks, Lectures 12–19**. It draws on [[3-maxwell-and-waves/19-dalembert-solutions-and-radiation-from-current-sheets|Lecture 19]]: the sheet's fields (§3–5) and the sinusoidal sheet with its $\beta$, $\lambda$ and Poynting vector (§7). The Poynting vector itself is from [[3-maxwell-and-waves/20-poynting-theorem-and-monochromatic-waves|Lecture 20]]. It solves one variant (seed 3755). The variants on [pl.vops.ch](https://pl.vops.ch) have other numbers. The sheet can lie in any coordinate plane, the current can point either way along either in-plane axis, the medium can be vacuum or one of four dielectrics, and the field point can be on either side. PrairieLearn shows six statements in (e), drawn from a pool of thirteen.

## The variant (seed 3755)

An infinite sheet in the plane $y = 0$ carries the surface current

$$
\mathbf{J}_s(t) = 0.6\cos(\omega t)\,\hat z\ \ \mathrm{A/m},\qquad f = \frac{\omega}{2\pi} = 50\ \mathrm{MHz},
$$

and all space is filled with a lossless, non-magnetic dielectric with $\epsilon_r = 4$ ($\mu_r = 1$). The current has been flowing for a long time, so the sheet radiates steady sinusoidal plane waves into both half-spaces. Use $c = 3\times10^{8}\ \mathrm{m/s}$ and $\eta_0 = 120\pi\ \Omega$. All fields are real functions of time (no phasors).

**(a)** Find the phase velocity $v_p$ (in units of $10^{8}\ \mathrm{m/s}$), the phase constant $\beta$ (rad/m) and the wavelength $\lambda$ (m) of the radiated waves.

**(b)** At the point $y = -4.875\ \mathrm{m}$ (any position in the other two coordinates) and the instant $t = 35\ \mathrm{ns}$, the electric field has only a $z$ component and the magnetic field only an $x$ component. Find both, signed: $E_z$ in V/m and $H_x$ in A/m.

**(c)** Find the instantaneous Poynting vector $\mathbf{S} = \mathbf{E}\times\mathbf{H}$ at that point and instant. Give its $y$ component (its only one), signed, in $\mathrm{W/m^2}$.

**(d)** At the mirror point $y = 4.875\ \mathrm{m}$ on the other side of the sheet, at the same instant, $\mathbf{S}$ points

- **A.** along $+\hat y$
- **B.** along $+\hat z$, parallel to the current
- **C.** nowhere: $\mathbf{S} = \mathbf{0}$ there, because the waves from the two faces cancel
- **D.** along $-\hat y$

Comparing the fields at the two mirror points $y = \pm4.875\ \mathrm{m}$ at the same instant:

- **A.** $\mathbf{E}$ is the same on both sides; $\mathbf{H}$ has the same magnitude but the opposite direction.
- **B.** Both $\mathbf{E}$ and $\mathbf{H}$ have opposite directions on the two sides.
- **C.** Both $\mathbf{E}$ and $\mathbf{H}$ are the same on both sides.
- **D.** $\mathbf{E}$ has the opposite direction on the two sides; $\mathbf{H}$ is the same on both sides.

**(e)** Select every true statement about this sheet and its waves. PrairieLearn shows six statements from this pool of thirteen (between one and four of the six are true):

1. The wavelength is $\lambda = v_p/\omega$.
2. At some instants, $\mathbf{S}$ on the side $y \gt 0$ points toward the sheet.
3. The amplitude of $\mathbf{E}$ on each side is $\eta J_0$.
4. At the same frequency, a medium with a larger $\epsilon_r$ has a shorter wavelength.
5. The wave takes $16.25\ \mathrm{ns}$ to travel from the sheet to the point of part (b).
6. At every instant, $\mathbf{E}$ is the same just on either side of the sheet.
7. The tangential $\mathbf{H}$ just on the two sides of the sheet differ by exactly the sheet current: $\hat n\times(\mathbf{H}_1-\mathbf{H}_2) = \mathbf{J}_s$, with $\hat n$ pointing from side 2 into side 1.
8. At a fixed point, the instantaneous $\lvert\mathbf{S}\rvert$ goes through two maxima in every period of the source current.
9. $\mathbf{E}$ reverses direction across the sheet, just as $\mathbf{H}$ does.
10. On the side $y \gt 0$, the fields depend on $t$ and $y$ through $t + y/v_p$.
11. For a given sheet current, the amplitude of $\mathbf{H}$ does not depend on $\epsilon_r$, but the amplitude of $\mathbf{E}$ does.
12. At the sheet, $\mathbf{E}$ points opposite to $\mathbf{J}_s$ whenever $\mathbf{J}_s\neq\mathbf{0}$, so $\mathbf{J}_s\cdot\mathbf{E}\le 0$: the current gives energy to the fields.
13. The amplitude of the waves decreases with distance from the sheet, because their energy spreads out.

The letters label the choices in the order rendered for this seed; PrairieLearn may display them in another order. Try it on paper before reading on.

## The plan

> [!recipe] Route
> 1. Medium first: $v_p = c/\sqrt{\epsilon_r}$, $\eta = \eta_0/\sqrt{\epsilon_r}$, $\lambda = v_p/f$, $\beta = \omega/v_p$.
> 2. At distance $d$ from the sheet, the source that matters is the current at the **delayed** time $t - d/v_p$. Evaluate it as a vector with its sign.
> 3. $\mathbf{E} = -\tfrac{\eta}{2}\,\mathbf{J}_s(t - d/v_p)$ and $\mathbf{H} = \tfrac12\,\mathbf{J}_s(t - d/v_p)\times\hat n$, with $\hat n$ pointing from the sheet toward the field point.
> 4. $\mathbf{S} = \mathbf{E}\times\mathbf{H}$. Check that it points away from the sheet.
> 5. For the mirror point, only $\hat n$ changes: $\mathbf{E}$ is even across the sheet, $\mathbf{H}$ is odd.

## Solution

### (a) Wave parameters

The medium sets the speed and the impedance. With $\sqrt{\epsilon_r} = 2$:

$$
v_p = \frac{c}{\sqrt{\epsilon_r}} = \frac{3\times10^{8}}{2} = 1.5\times10^{8}\ \mathrm{m/s},\qquad \eta = \frac{\eta_0}{\sqrt{\epsilon_r}} = \frac{120\pi}{2} = 60\pi = 188.5\ \Omega.
$$

Then

$$
\lambda = \frac{v_p}{f} = \frac{1.5\times10^{8}}{50\times10^{6}} = 3\ \mathrm{m},\qquad \beta = \frac{2\pi}{\lambda} = \frac{2\pi}{3} = 2.094\ \mathrm{rad/m}.
$$

**$v_p = 1.5\times10^{8}\ \mathrm{m/s}$ (enter 1.5), $\beta = 2.094\ \mathrm{rad/m}$, $\lambda = 3\ \mathrm{m}$.**

### (b) E and H at the point

The point is on the side $y \lt 0$, at distance $d = 4.875\ \mathrm{m}$, so $\hat n = -\hat y$ (from the sheet toward the point).

**Delayed time.** The wave needs $d/v_p = 4.875/(1.5\times10^{8}) = 32.5\ \mathrm{ns}$ to arrive. So the field at $t = 35\ \mathrm{ns}$ was launched at $t - d/v_p = 2.5\ \mathrm{ns}$. The period is $T = 20\ \mathrm{ns}$, so that is $T/8$, a phase of $\pi/4$. In the usual form, $\omega t - \beta d = 3.5\pi - 3.25\pi = \pi/4$ (11.00 rad minus 10.21 rad). The delayed current is

$$
\mathbf{J}_s(t - d/v_p) = 0.6\cos(\pi/4)\,\hat z = 0.4243\,\hat z\ \ \mathrm{A/m}.
$$

**Electric field.** It opposes the delayed current:

$$
\mathbf{E} = -\frac{\eta}{2}\,(0.4243\,\hat z) = -(94.25)(0.4243)\,\hat z = -39.99\,\hat z\ \ \mathrm{V/m}.
$$

**Magnetic field.** With this side's normal:

$$
\mathbf{H} = \tfrac12\,(0.4243\,\hat z)\times(-\hat y) = 0.2121\,(\hat z\times(-\hat y)) = 0.2121\,\hat x\ \ \mathrm{A/m},
$$

since $\hat z\times\hat y = -\hat x$. Check: $\lvert\mathbf{E}\rvert/\lvert\mathbf{H}\rvert = 39.99/0.2121 = 188.5\ \Omega = \eta$.

**$E_z = -39.99\ \mathrm{V/m}$, $H_x = 0.2121\ \mathrm{A/m}$.**

### (c) The Poynting vector

$$
\mathbf{S} = \mathbf{E}\times\mathbf{H} = (-39.99\,\hat z)\times(0.2121\,\hat x) = -8.482\,(\hat z\times\hat x) = -8.482\,\hat y\ \ \mathrm{W/m^2}.
$$

It points along $-\hat y$, away from the sheet on this side, as an outgoing wave must. The same number comes from the general result $\mathbf{S} = \tfrac{\eta}{4}J_0^2\cos^2(\omega t - \beta d)\,\hat n = (47.12)(0.36)(0.5)\,\hat n = 8.482\,\hat n$.

**$S_y = -8.482\ \mathrm{W/m^2}$.**

### (d) The mirror point

At $y = +4.875\ \mathrm{m}$ the distance, and so the delayed current, is the same. $\mathbf{E} = -\tfrac\eta2\mathbf{J}_s$ has no $\hat n$ in it, so it is identical. $\mathbf{H} = \tfrac12\mathbf{J}_s\times\hat n$ uses $\hat n = +\hat y$ there, so it is reversed. Then $\mathbf{S}$ has the same magnitude and is reversed: it points along $+\hat y$, again away from the sheet.

First question: **A** ($+\hat y$).

- D would point toward the sheet.
- B is impossible because $\mathbf{S}\perp\mathbf{E}$ and $\mathbf{E}\parallel\mathbf{J}_s$.
- C is wrong because each face launches its own wave into its own half-space. Nothing cancels.

Second question: **A** ($\mathbf{E}$ even, $\mathbf{H}$ odd). This is the boundary condition at work: tangential $\mathbf{E}$ is continuous across the sheet, and tangential $\mathbf{H}$ jumps by $\mathbf{J}_s$, half on each side.

- B and D would make $\mathbf{E}$ jump, which would need a magnetic current.
- C would leave $\mathbf{H}$ continuous, with nothing to account for the sheet current.

**$\mathbf{S}$ along $+\hat y$ (A); $\mathbf{E}$ the same, $\mathbf{H}$ reversed (A).**

### (e) The statement pool

1. **False.** $\lambda = 2\pi/\beta = 2\pi v_p/\omega = v_p/f$.
2. **False.** $\mathbf{E}$ and $\mathbf{H}$ change sign together, so $\mathbf{S}\propto\cos^2(\cdot)\,\hat n$ never points against $\hat n$.
3. **False.** Each side gets half: the amplitude is $\tfrac\eta2J_0$ (here $56.55\ \mathrm{V/m}$).
4. **True.** $\lambda = c/(f\sqrt{\epsilon_r})$.
5. **False.** The travel time is $4.875/(1.5\times10^{8}) = 32.5\ \mathrm{ns}$. The quoted 16.25 ns uses $c$ instead of $v_p$. (In other variants this statement quotes the right time and is true.)
6. **True.** Tangential $\mathbf{E}$ is continuous. On both faces $\mathbf{E} = -\tfrac\eta2\mathbf{J}_s(t)$.
7. **True.** Each side carries $\tfrac12\mathbf{J}_s\times\hat n$ with its own $\hat n$, so the jump is $\mathbf{J}_s$.
8. **True.** $\cos^2$ has two maxima per period.
9. **False.** Only $\mathbf{H}$ flips. $\mathbf{E}$ is the same on both sides.
10. **False.** The waves are outgoing. On $y \gt 0$ the argument is $t - y/v_p$.
11. **True.** $\lvert\mathbf{H}\rvert = \tfrac12J_0$ is fixed by the jump condition. $\lvert\mathbf{E}\rvert = \tfrac\eta2J_0$ depends on $\epsilon_r$ through $\eta$.
12. **True.** $\mathbf{J}_s\cdot\mathbf{E} = -\tfrac\eta2\lvert\mathbf{J}_s\rvert^2 \le 0$. The sheet is the source of the energy the two waves carry away.
13. **False.** An infinite sheet launches uniform plane waves, which do not spread. In a lossless medium the amplitude is the same at every distance.

**True: 4, 6, 7, 8, 11, 12. False: 1, 2, 3, 5, 9, 10, 13.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $v_p$ | $1.5\times10^{8}\ \mathrm{m/s}$ (enter 1.5) |
| (a) | $\beta$ | $2.094\ \mathrm{rad/m}$ |
| (a) | $\lambda$ | $3\ \mathrm{m}$ |
| (b) | $E_z$ | $-39.99\ \mathrm{V/m}$ |
| (b) | $H_x$ | $0.2121\ \mathrm{A/m}$ |
| (c) | $S_y$ | $-8.482\ \mathrm{W/m^2}$ |
| (d) | $\mathbf{S}$ at the mirror point | A: along $+\hat y$ |
| (d) | the two sides | A: $\mathbf{E}$ the same, $\mathbf{H}$ reversed |
| (e) | true in the pool | 4, 6, 7, 8, 11, 12 |

## Traps

> [!trap] What this question is built to catch
> - Using $c$ instead of $v_p$, or $\eta_0$ instead of $\eta$, inside the dielectric. Both appear in the pool.
> - Forgetting the delay: the field at $(y, t)$ is set by the current at $t - \lvert y\rvert/v_p$, not at $t$.
> - Dropping the minus sign in $\mathbf{E} = -\tfrac\eta2\mathbf{J}_s$. $\mathbf{E}$ opposes the current, which is how the sheet hands energy to the field.
> - Using one $\hat n$ for both sides. $\hat n$ points from the sheet toward the field point, so $\mathbf{H}$ flips across the sheet while $\mathbf{E}$ does not.
> - The full $\eta J_0$ for the amplitude. Each side gets half.
> - Check that $\mathbf{S} = \mathbf{E}\times\mathbf{H}$ points away from the sheet. If it does not, a sign is wrong.

## How the variants differ

- **Geometry.** The sheet lies in the plane $w = 0$, with $w$ any of $x, y, z$. The current is along $\pm$ one of the two in-plane axes. $\mathbf{E}$ is always along the current's axis, and $\mathbf{H}$ along the third axis, with its sign fixed by $\mathbf{J}_s\times\hat n$.
- **Numbers.** $J_0$ from 0.2 to 2 A/m, $f$ from 25 to 250 MHz, and $\sqrt{\epsilon_r}$ = 1 (vacuum), 1.5, 2, 2.5 or 3, so every parameter comes out exact.
- **The point and the instant.** $\lvert w_1\rvert = k\lambda/8$ and $t_1 = mT/8$, chosen so the phase $\omega t_1 - \beta\lvert w_1\rvert$ is a multiple of $\pi/4$ that gives $\lvert\cos\rvert = 1$ or $1/\sqrt2$, never zero. The point is on either side, so the signs of $\hat n$, $H$ and $S$ change. The method does not.
- **Pool.** Thirteen statements. The travel-time statement quotes either the right time (true) or the time with $c$ in place of $v_p$ (false); in vacuum it is always true. PrairieLearn shows six.

## Related

- [[3-maxwell-and-waves/19-dalembert-solutions-and-radiation-from-current-sheets#4-the-same-result-from-boundary-conditions-slides|Lecture 19 §4: the sheet's fields from boundary conditions]] · [[3-maxwell-and-waves/19-dalembert-solutions-and-radiation-from-current-sheets#5-reading-the-result|§5: reading the result]] · [[3-maxwell-and-waves/19-dalembert-solutions-and-radiation-from-current-sheets#7-a-sinusoidal-sheet-current-β-λ-and-the-poynting-vector-slides|§7: a sinusoidal sheet current]]
- [[3-maxwell-and-waves/20-poynting-theorem-and-monochromatic-waves#6-the-notes-example-monochromatic-waves-from-a-cosine-sheet|Lecture 20 §6: monochromatic waves from a cosine sheet]]
- [[concepts/current-sheet-radiation|Radiation from a current sheet]] · [[concepts/poynting-vector|Poynting vector]] · [[concepts/plane-waves|Plane waves]] · [[concepts/boundary-conditions|Boundary conditions]]
- [[practice/19-radiation-from-current-sheets|Practice: radiation from current sheets]]
- [[0-toolkit/05-lectures-11-20-summary#8-plane-waves-and-current-sheets-lectures-1819|Lectures 11–20 summary §8]] · [[exams/exam-2|Exam 2]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
