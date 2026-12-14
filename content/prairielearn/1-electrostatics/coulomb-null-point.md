---
title: "Two point charges: the null point and superposition"
description: "Worked variant (seed 623) of the PrairieLearn question `coulomb-null-point`: where two like charges' fields cancel, the field at an off-axis point by vector superposition, what scaling both charges does, and five statements about field lines."
tags: [prairielearn, worked-variant, electrostatics, exam-1]
aliases: ["coulomb-null-point"]
---

This is the PrairieLearn question `electrostatics/coulomb-null-point`, in **Practice 4 · Concept checks, Lectures 1–11** (its Lecture 2 slot). It uses Coulomb's law and superposition from [[1-electrostatics/02-coulombs-law-superposition-and-gauss#2-coulombs-law|Lecture 2 §2]] and [[1-electrostatics/02-coulombs-law-superposition-and-gauss#3-superposition|§3]]. This page solves one variant (seed 623). The variants on [pl.vops.ch](https://pl.vops.ch) have other charges, spacings and probe points, and in about half of them the charges have **opposite signs**: then the null point is not between the charges but outside, beyond the smaller one (see [How the variants differ](#how-the-variants-differ)).

## The variant (seed 623)

Two point charges sit on the $x$ axis in free space:

$$
q_1 = +1\ \text{nC at } x = 0,\qquad q_2 = +4\ \text{nC at } x = d = 12\ \text{cm}.
$$

A *null point* is a point where the total electric field is zero. Use $\epsilon_0 = 8.854\times10^{-12}\ \text{F/m}$.

**(a)** Where on the $x$ axis is $\mathbf{E} = 0$?

- between the charges ($0 \lt x \lt d$)
- to the left of $q_1$ ($x \lt 0$)
- to the right of $q_2$ ($x \gt d$)
- at two points, one between the charges and one outside them
- nowhere at a finite distance

**(b)** The position of the null point on the $x$ axis: $x_0$ in cm.

**(c)** The electric field at the point $P = (-5\ \text{cm},\ -6\ \text{cm})$ in the $xy$ plane: $E_x$ and $E_y$ in kV/m.

**(d)** Suppose instead that both charges are multiplied by $-3$ ($q_1\to -3q_1$, $q_2\to -3q_2$): both change sign and grow 3-fold. What happens to the null point?

- There is no longer a null point at a finite distance.
- It stays exactly where it was.
- Its distance from $q_1$ is multiplied by $\sqrt{3}$.
- It moves to the mirror-image point, reflected through the midpoint $x = d/2$.
- It moves toward the charge of larger magnitude.

**(e)** For the original pair of charges, select **all** the statements that are true. (PrairieLearn may show them in another order.)

1. The magnitude of the total field at any point equals $\lvert\mathbf{E}_1\rvert + \lvert\mathbf{E}_2\rvert$, the sum of the magnitudes of the two charges' fields.
2. Far from both charges (at distances much larger than $d$), the field is approximately that of a single point charge $q_1+q_2$.
3. Field lines begin on positive charges (or come in from infinity) and end on negative charges (or run off to infinity).
4. At the null point, the fields of $q_1$ and $q_2$ have equal magnitudes and opposite directions.
5. The null point is closer to the charge of smaller magnitude than to the other charge.

Try it yourself before reading on.

## The plan

> [!recipe] Route
> 1. Decide the region first: in which part of the axis do the two fields point in *opposite* directions? For like charges that is only between them.
> 2. In that region set the magnitudes equal, $\lvert q_1\rvert/r_1^2 = \lvert q_2\rvert/r_2^2$, and take the square root before solving. Ignore the second root of the squared equation.
> 3. For the off-axis point, write $\mathbf{R}_i$ from each charge to $P$, find each Coulomb field along $\hat{R}_i$, and add components.
> 4. For scaling and the statements, use linearity: $\mathbf{E}$ is proportional to the charges, and only the ratio $\lvert q_2\rvert/\lvert q_1\rvert$ fixes the null point.

## Solution

### (a) Which region

Both charges are positive, so each field points away from its own charge.

- **Between the charges**, $\mathbf{E}_1$ points along $+\hat{x}$ (away from $q_1$) and $\mathbf{E}_2$ along $-\hat{x}$ (away from $q_2$). They oppose. Close to $q_1$ its field is huge; close to $q_2$ its field is huge. So somewhere in between they cancel.
- **Left of $q_1$**, both fields point along $-\hat{x}$. They add, so they cannot cancel.
- **Right of $q_2$**, both point along $+\hat{x}$. They add.

That leaves one null point, between the charges. "Two points" comes from balancing magnitudes without checking directions (the extra root is found in (b)). "Nowhere" happens only for equal and opposite charges.

**Between the charges ($0 \lt x \lt d$).**

### (b) Where exactly

For $0 \lt x_0 \lt d$ the distances are $r_1 = x_0$ and $r_2 = d - x_0$. Equal magnitudes (the factor $4\pi\epsilon_0$ cancels):

$$
\frac{\lvert q_1\rvert}{x_0^2} = \frac{\lvert q_2\rvert}{(d-x_0)^2}
\quad\Longrightarrow\quad
\frac{d-x_0}{x_0} = \sqrt{\frac{\lvert q_2\rvert}{\lvert q_1\rvert}} = \sqrt{4} = 2 .
$$

Taking the root first keeps the equation linear, so there is no stray solution to throw away. Then $d - x_0 = 2x_0$, and

$$
x_0 = \frac{d}{3} = \frac{12\ \text{cm}}{3} = 4\ \text{cm}.
$$

Check with numbers, using $1/(4\pi\epsilon_0) = 8.988\times10^{9}\ \text{m/F}$. At $x_0$, $r_1 = 4$ cm and $r_2 = 8$ cm:

$$
\frac{q_1}{4\pi\epsilon_0 r_1^2} = \frac{(8.988\times10^{9})(10^{-9})}{(0.04)^2} = 5.617\ \text{kV/m},\qquad
\frac{q_2}{4\pi\epsilon_0 r_2^2} = \frac{(8.988\times10^{9})(4\times10^{-9})}{(0.08)^2} = 5.617\ \text{kV/m},
$$

equal in size and opposite in direction. The null point sits closer to the smaller charge, as it must.

If you square instead, you get a quadratic with a second root, $x = -12$ cm. There the magnitudes match ($r_1 = 12$ cm, $r_2 = 24$ cm), but both fields point along $-\hat{x}$ and add. It is not a null point.

**$x_0 = 4\ \text{cm}$.**

### (c) The field at $P$

<figure class="ece-fig">
<svg viewBox="0 0 570 270" width="570" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13"><line x1="20" y1="60.0" x2="550" y2="60.0" stroke="var(--muted)" stroke-width="1.2"/><text x="554" y="64.0" fill="currentColor">x</text><line x1="215.0" y1="60.0" x2="115.0" y2="180.0" stroke="var(--muted)" stroke-width="1" stroke-dasharray="4 3"/><line x1="455.0" y1="60.0" x2="115.0" y2="180.0" stroke="var(--muted)" stroke-width="1" stroke-dasharray="4 3"/><circle cx="215.0" cy="60.0" r="7" fill="var(--accent)"/><text x="215.0" y="46.0" text-anchor="middle" fill="currentColor">q₁ = +1 nC at x = 0</text><circle cx="455.0" cy="60.0" r="7" fill="var(--accent)"/><text x="455.0" y="46.0" text-anchor="middle" fill="currentColor">q₂ = +4 nC at x = 12 cm</text><circle cx="295.0" cy="60.0" r="5" fill="none" stroke="var(--hi)" stroke-width="2.2"/><text x="289.0" y="84.0" text-anchor="start" fill="var(--hi)">null, x₀ = 4 cm</text><circle cx="115.0" cy="180.0" r="3.5" fill="currentColor"/><text x="123.0" y="174.0" fill="currentColor">P (−5, −6) cm</text><line x1="115.0" y1="180.0" x2="81.1" y2="220.6" stroke="var(--accent)" stroke-width="2.2"/><polygon points="75.4,227.5 77.7,217.7 84.6,223.5" fill="var(--accent)"/><line x1="115.0" y1="180.0" x2="79.7" y2="192.5" stroke="var(--accent2)" stroke-width="2.2"/><polygon points="71.2,195.5 78.2,188.2 81.2,196.7" fill="var(--accent2)"/><line x1="115.0" y1="180.0" x2="38.8" y2="237.6" stroke="var(--hi)" stroke-width="2.8"/><polygon points="31.6,243.0 36.0,234.0 41.5,241.2" fill="var(--hi)"/><text x="81.4" y="239.5" fill="var(--accent)">E₁</text><text x="49.2" y="189.5" fill="var(--accent2)">E₂</text><text x="41.6" y="249.0" fill="var(--hi)">E</text></svg>
<figcaption>The variant drawn to scale (1 cm of space = 20 px). The null point is at x₀ = 4 cm. At P the field of each charge points away from that charge, along the dashed line; the total E is their vector sum (arrows at 42 px per kV/m).</figcaption>
</figure>

Superpose the two Coulomb fields. For each charge, $\mathbf{R}$ runs **from the charge to $P$**, and

$$
\mathbf{E}_i = \frac{q_i}{4\pi\epsilon_0 R_i^2}\,\hat{R}_i = \frac{q_i}{4\pi\epsilon_0 R_i^2}\,\frac{\mathbf{R}_i}{R_i}.
$$

**From $q_1$ at the origin.** $\mathbf{R}_1 = (-5,\ -6)$ cm, $R_1 = \sqrt{25+36} = 7.810$ cm.

$$
\frac{q_1}{4\pi\epsilon_0 R_1^2} = \frac{8.988\ \text{V m}}{(0.07810\ \text{m})^2} = 1.473\ \text{kV/m},\qquad
\mathbf{E}_1 = 1.473\times\frac{(-5,\ -6)}{7.810} = (-0.9432,\ -1.1319)\ \text{kV/m}.
$$

**From $q_2$ at $x = 12$ cm.** $\mathbf{R}_2 = (-5-12,\ -6) = (-17,\ -6)$ cm, $R_2 = \sqrt{289+36} = 18.03$ cm.

$$
\frac{q_2}{4\pi\epsilon_0 R_2^2} = \frac{4\times8.988\ \text{V m}}{(0.1803\ \text{m})^2} = 1.106\ \text{kV/m},\qquad
\mathbf{E}_2 = 1.106\times\frac{(-17,\ -6)}{18.03} = (-1.0431,\ -0.3682)\ \text{kV/m}.
$$

**Add component by component:**

$$
E_x = -0.9432 - 1.0431 = -1.986\ \text{kV/m},\qquad E_y = -1.1319 - 0.3682 = -1.500\ \text{kV/m}.
$$

Both components are negative: $P$ is below and to the left of both charges, and both fields point away from them. The magnitude is $2.489$ kV/m.

**$E_x = -1.986\ \text{kV/m}$, $E_y = -1.500\ \text{kV/m}$.**

### (d) Both charges times $-3$

Coulomb's law is linear in the charges. Multiplying both by $-3$ multiplies $\mathbf{E}_1$ and $\mathbf{E}_2$, and so the total field, by $-3$ at every point. Where the old total was zero, the new one is $-3\times0 = 0$. Where the old one was nonzero, the new one is nonzero. So the null point does not move.

- *No null point any more*: wrong. $k\mathbf{E}_1 + k\mathbf{E}_2 = k(\mathbf{E}_1+\mathbf{E}_2) = 0$ where the sum was zero.
- *Stays exactly where it was*: **correct**.
- *Distance multiplied by $\sqrt3$*: wrong. That would follow from $E\propto q/r^2$ for one charge, but both fields grow by the same factor, so the balance point is unchanged.
- *Mirror image through $d/2$*: wrong. Reversing both signs reverses both fields everywhere; nothing singles out the midpoint.
- *Toward the larger charge*: wrong. The ratio $\lvert q_2\rvert/\lvert q_1\rvert = 4$, which fixes $x_0$, is unchanged.

**It stays exactly where it was ($x_0 = 4$ cm).**

### (e) Which statements are true

1. *$\lvert\mathbf{E}\rvert = \lvert\mathbf{E}_1\rvert + \lvert\mathbf{E}_2\rvert$ everywhere.* **False.** Magnitudes add only where the fields point the same way. At $P$: $\lvert\mathbf{E}\rvert = 2.489$ kV/m, but $\lvert\mathbf{E}_1\rvert + \lvert\mathbf{E}_2\rvert = 1.473 + 1.106 = 2.580$ kV/m. Fields add as vectors.
2. *Far away, the field of a single charge $q_1+q_2$.* **True.** Here $q_1+q_2 = 5\ \text{nC}\ne0$; seen from far away, the two charges look like one.
3. *Lines begin on positive charges and end on negative ones (or at infinity).* **True.** That is how field lines are drawn. Here both charges are positive, so all lines leave them and run off to infinity.
4. *At the null point the two fields are equal and opposite.* **True.** Each is $5.617$ kV/m there; they cancel, they are not individually zero.
5. *The null point is closer to the smaller charge.* **True.** $\lvert q_1\rvert/r_1^2 = \lvert q_2\rvert/r_2^2$ with $\lvert q_1\rvert \lt \lvert q_2\rvert$ forces $r_1 \lt r_2$: here 4 cm against 8 cm.

**Select 2, 3, 4 and 5.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | region | between the charges |
| (b) | $x_0$ | $4\ \text{cm}$ |
| (c) | $E_x$ | $-1.986\ \text{kV/m}$ |
| (c) | $E_y$ | $-1.500\ \text{kV/m}$ |
| (d) | null point after $q\to-3q$ | stays where it was |
| (e) | true statements | 2, 3, 4, 5 |

## Traps

> [!trap] What this question is built to catch
> - **Directions before magnitudes.** Squaring $\lvert q_1\rvert/r_1^2 = \lvert q_2\rvert/r_2^2$ gives two roots; only the one where the fields point opposite ways is a null point. Here $x = -12$ cm is the false one.
> - **Pick the region from the signs.** Like charges: between them. Unlike charges: outside, beyond the *smaller* charge, where the weaker charge is also the closer one.
> - **$\hat{R}$ points from the charge to the field point.** For $q_2$ that is $(x_P - d,\ y_P)$, not $(x_P,\ y_P)$.
> - **Add vectors, not magnitudes.** $\lvert\mathbf{E}_1\rvert + \lvert\mathbf{E}_2\rvert$ overestimates the field wherever the two directions differ.
> - **Scaling both charges by the same factor never moves the null point,** whatever the sign of the factor: only the ratio of the charges fixes it.

## How the variants differ

`server.py` randomizes:

- **The charges.** $\lvert q_1\rvert = m^2u$ and $\lvert q_2\rvert = n^2u$ with $(m, n)$ from $(1,2), (2,3), (1,3), (1,4), (3,4)$ in either order and $u = 0.5$, 1 or 2 nC, so $\sqrt{\lvert q_2\rvert/\lvert q_1\rvert} = n/m$ is always a simple fraction. Each sign is random; the spacing $d$ is 6 to 20 cm.
- **The case, which changes the method in (a) and (b).**
  - Like signs (as here): the null point is between the charges, $x_0 = d\,m/(m+n)$.
  - Opposite signs: between the charges both fields point from $+$ to $-$ and add. The null point is outside the pair, beyond the smaller charge. If $\lvert q_1\rvert \lt \lvert q_2\rvert$ it is to the left of $q_1$, with $(d+\lvert x_0\rvert)/\lvert x_0\rvert = n/m$; if $\lvert q_1\rvert \gt \lvert q_2\rvert$ it is to the right of $q_2$, with $x_0/(x_0-d) = m/n$. Then $x_0 = d\,m/(m-n)$ in both cases.
- **The probe point** $P$ in (c), with $x$ between $-d/2$ and $3d/2$ and $y = \pm3$ to $\pm8$ cm. The method is always the same vector sum; mind the sign of each charge (a negative charge's field points toward it).
- **The scale factor** in (d): $2$, $3$, $4$, $-1$, $-2$ or $-3$. The answer is always "it stays where it was"; the distractors change with the factor.
- **The statements** in (e): five from a pool of fourteen, at most one per theme, one to four of them true. Some depend on the case: "field lines leave both charges" is true only if both are positive, and "$E_x$ has one sign everywhere between the charges" is true only for unlike charges.

## Related

- [[1-electrostatics/02-coulombs-law-superposition-and-gauss#2-coulombs-law|Lecture 2 §2 Coulomb's law]] · [[1-electrostatics/02-coulombs-law-superposition-and-gauss#3-superposition|Lecture 2 §3 Superposition]] · [[1-electrostatics/02-coulombs-law-superposition-and-gauss#6-summary|Lecture 2 §6 Summary]]
- [[concepts/coulombs-law|Coulomb's law]] · [[concepts/superposition|Superposition]] · [[concepts/electric-field|Electric field E]] (field lines)
- Practice: [[practice/02-coulombs-law-superposition-and-gauss#22-where-the-field-vanishes|2.2 Where the field vanishes]], [[practice/02-coulombs-law-superposition-and-gauss#212-two-charges-one-given-field|2.12 Two charges, one given field]], and the list [[practice/topics#coulombs-law-and-point-charges|Coulomb's law and point charges]]
- [[exams/midterm-1#problem-types-and-traps|Midterm 1: problem types]] (type 3, point charges)
- [[0-toolkit/06-prairielearn-guide#practice-4--concept-checks-lectures-111|PrairieLearn guide: Practice 4]] · [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
