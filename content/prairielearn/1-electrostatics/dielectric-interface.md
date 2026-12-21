---
title: "Boundary conditions at a dielectric interface"
description: "Worked variant (seed 2704) of the PrairieLearn question `dielectric-interface`: given E just above a charge-free interface between two dielectrics, find E just below, D and P on both sides, and the bound surface charge."
tags: [prairielearn, worked-variant, boundary-conditions, dielectrics]
aliases: ["dielectric-interface"]
---

This is the PrairieLearn question `electrostatics/dielectric-interface`, the "Dielectric interface" zone of **Practice 2 · Electrostatics problems (Lectures 1–10)**. It is also in the "Lectures 1–10" zones of **Practice 9 · Final review** and of **Practice Exam 3 · Final practice exam**, where it is one of five questions the Lectures 1–10 slot draws from. It draws on [[1-electrostatics/06-circulation-and-boundary-conditions|Lecture 6]] (boundary conditions), [[1-electrostatics/08-conductors-dielectrics-and-polarization|Lecture 8]] ($\mathbf{D}$, $\mathbf{P}$ and bound charge) and [[1-electrostatics/09-static-fields-in-dielectric-media|Lecture 9]] (fields at a dielectric interface); the site's long version of the same problem is [[problems/fields-across-a-dielectric-interface|Worked problem — Fields across a dielectric interface]]. This page solves one variant (seed 2704). The variants on [pl.vops.ch](https://pl.vops.ch) have other permittivities and another measured field, including its sign along $\hat z$; the seven boxes are always the same.

## The variant (seed 2704)

Two perfect dielectrics meet at the plane $z = 0$, with no free charge on the interface:

$$
\epsilon_1 = 6\,\epsilon_0\ \ (z > 0),\qquad \epsilon_2 = 8\,\epsilon_0\ \ (z < 0).
$$

Immediately above the interface the field is measured to be

$$
\mathbf{E}_1 = 3\,\hat{x} + 5\,\hat{y} + 4\,\hat{z}\ \left[\tfrac{\mathrm{V}}{\mathrm{m}}\right].
$$

Give all answers as plain numbers; quantities marked "$/\epsilon_0$" are to be given as the coefficient of $\epsilon_0$ (e.g. enter `-20` for $-20\,\epsilon_0\ \mathrm{C/m^2}$).

**(a)** The field $\mathbf{E}_2$ immediately below the interface: $E_{2x}$ and $E_{2z}$, in V/m.

**(b)** The electric flux density on each side: $D_{1z}/\epsilon_0$ and $D_{2x}/\epsilon_0$.

**(c)** The polarization on each side, and the bound surface charge on the interface (take the interface normal $\hat{n} = +\hat{z}$, pointing from medium 2 into medium 1): $P_{1x}/\epsilon_0$, $P_{2z}/\epsilon_0$ and $\rho_{sb}/\epsilon_0$.

Try it on paper before reading on.

## The plan

> [!recipe] Route
> 1. The interface is $z = 0$: normal = $z$ component, tangential = $x$ and $y$ components. Medium 1 is on top, so $\hat n = +\hat z$.
> 2. Tangential $\mathbf{E}$ is continuous: copy $E_x$ and $E_y$ across.
> 3. No free surface charge, so normal $\mathbf{D}$ is continuous: $\epsilon_1E_{1z} = \epsilon_2E_{2z}$.
> 4. $\mathbf{D} = \epsilon\mathbf{E}$ and $\mathbf{P} = \mathbf{D} - \epsilon_0\mathbf{E} = (\epsilon_r - 1)\epsilon_0\mathbf{E}$, each side with its own $\epsilon_r$.
> 5. Bound charge from the pillbox on $\mathbf{P}$: $\hat n\cdot(\mathbf{P}_1 - \mathbf{P}_2) = -\rho_{sb}$, so $\rho_{sb} = P_{2z} - P_{1z}$. Check: it must equal $\epsilon_0(E_{1z} - E_{2z})$.

## Solution

### (a) The field below

Split the given field at the plane $z = 0$:

$$
\mathbf{E}_{1t} = 3\,\hat x + 5\,\hat y,\qquad E_{1z} = 4\ \mathrm{V/m}.
$$

**Tangential part.** $\hat n\times(\mathbf{E}_1 - \mathbf{E}_2) = 0$ says the tangential components match, so they are copied with no arithmetic: $E_{2x} = 3$ V/m (and $E_{2y} = 5$ V/m, which is not asked).

**Normal part.** The interface carries no free charge, so $\hat n\cdot(\mathbf{D}_1 - \mathbf{D}_2) = 0$: normal $\mathbf{D}$ is continuous. With $D_z = \epsilon E_z$ on each side,

$$
\epsilon_1E_{1z} = \epsilon_2E_{2z}\quad\Longrightarrow\quad E_{2z} = \frac{\epsilon_1}{\epsilon_2}E_{1z} = \frac{6}{8}\times4 = 3\ \mathrm{V/m}.
$$

Going into the medium with the larger permittivity, the normal component shrinks. The field line tilts toward the surface: about $55.6^\circ$ from the normal above, $62.8^\circ$ below.

**$E_{2x} = 3\ \mathrm{V/m}$, $E_{2z} = 3\ \mathrm{V/m}$.** (They are equal in this variant by coincidence.)

### (b) The flux densities

$\mathbf{D} = \epsilon\mathbf{E}$, each side with its own permittivity.

$$
D_{1z} = \epsilon_1E_{1z} = 6\epsilon_0\times4 = 24\,\epsilon_0,\qquad D_{2z} = 8\epsilon_0\times3 = 24\,\epsilon_0.
$$

$D_{2z} = D_{1z}$, as it must be: that was the condition used in (a). For the tangential part,

$$
D_{2x} = \epsilon_2E_{2x} = 8\epsilon_0\times3 = 24\,\epsilon_0,
$$

which differs from $D_{1x} = 6\epsilon_0\times3 = 18\,\epsilon_0$: tangential $\mathbf{D}$ jumps wherever $\epsilon$ does.

**$D_{1z}/\epsilon_0 = 24$, $D_{2x}/\epsilon_0 = 24$** (both in C/m² once multiplied by $\epsilon_0$).

### (c) The polarization and the bound charge

The polarization is whatever part of $\mathbf{D}$ is not $\epsilon_0\mathbf{E}$:

$$
\mathbf{P} = \mathbf{D} - \epsilon_0\mathbf{E} = (\epsilon_r - 1)\,\epsilon_0\mathbf{E}.
$$

Above, $\epsilon_{r1} - 1 = 5$; below, $\epsilon_{r2} - 1 = 7$:

$$
P_{1x} = 5\epsilon_0\times3 = 15\,\epsilon_0,\qquad P_{2z} = 7\epsilon_0\times3 = 21\,\epsilon_0.
$$

For the bound charge you also need $P_{1z} = 5\epsilon_0\times4 = 20\,\epsilon_0$. The pillbox applied to $\mathbf{P}$ gives $\hat n\cdot(\mathbf{P}_1 - \mathbf{P}_2) = -\rho_{sb}$, with the opposite sign to the rule for $\mathbf{D}$. With $\hat n = +\hat z$:

$$
\rho_{sb} = P_{2z} - P_{1z} = 21\,\epsilon_0 - 20\,\epsilon_0 = 1\,\epsilon_0\ \mathrm{C/m^2}.
$$

**Check.** There is no free charge on the interface, so the only charge that can make $\epsilon_0E_z$ jump is the bound charge: $\rho_{sb} = \epsilon_0(E_{1z} - E_{2z}) = \epsilon_0(4 - 3) = 1\,\epsilon_0$. It agrees. The positive sign makes sense: $E_z$ is larger above the sheet than below, as for a positive sheet with field pointing away on top.

**$P_{1x}/\epsilon_0 = 15$, $P_{2z}/\epsilon_0 = 21$, $\rho_{sb}/\epsilon_0 = 1$.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $E_{2x}$ | $3\ \mathrm{V/m}$ |
| (a) | $E_{2z}$ | $3\ \mathrm{V/m}$ |
| (b) | $D_{1z}/\epsilon_0$ | $24$ (i.e. $24\,\epsilon_0\ \mathrm{C/m^2}$) |
| (b) | $D_{2x}/\epsilon_0$ | $24$ |
| (c) | $P_{1x}/\epsilon_0$ | $15$ |
| (c) | $P_{2z}/\epsilon_0$ | $21$ |
| (c) | $\rho_{sb}/\epsilon_0$ | $1$ |

## Traps

> [!trap] What this question is built to catch
> - **Swapping the two conditions.** Tangential $\mathbf{E}$ and normal $\mathbf{D}$ are continuous, not normal $\mathbf{E}$ and tangential $\mathbf{D}$.
> - **Inverted ratio.** $E_{2z} = (\epsilon_1/\epsilon_2)E_{1z}$. Sanity check: the normal component is smaller on the side with the larger $\epsilon$.
> - **Wrong permittivity for a side.** $D_{2x}$ uses $\epsilon_2$; $P_{1x}$ uses $\epsilon_{r1} - 1$, not $\epsilon_{r1}$.
> - **$\mathbf{P} = \epsilon\mathbf{E}$.** That is $\mathbf{D}$. The polarization is $\mathbf{D} - \epsilon_0\mathbf{E}$.
> - **Sign of the bound charge.** $\rho_{sb} = P_{2z} - P_{1z}$ with $\hat n$ from 2 into 1, the opposite sign to $D_{1n} - D_{2n} = \rho_s$. The check $\rho_{sb} = \epsilon_0(E_{1z} - E_{2z})$ catches it.

## How the variants differ

- **Permittivities.** $\epsilon_{r1}$ and $\epsilon_{r2}$ are two different values from $\{2, 3, 4, 5, 6, 8\}$, so the upper medium can have the larger or the smaller permittivity. With $\epsilon_1 > \epsilon_2$ the normal component grows going down, and $\rho_{sb}$ comes out with the opposite sign to $E_{1z}$ rather than the same sign.
- **The measured field.** $E_{1x} \in \{\pm2, \pm3, \pm4, \pm6\}$; $E_{1y}$ is $0$, $\pm3$ or $5$ (often $0$); $E_{1z}$ is a whole number of either sign, chosen so that $E_{2z}$ is a whole number too. A negative $E_{1z}$ (field pointing down into medium 2) changes nothing in the method; carry the sign through.
- **The boxes** are always $E_{2x}$, $E_{2z}$, $D_{1z}$, $D_{2x}$, $P_{1x}$, $P_{2z}$, $\rho_{sb}$. $E_{1y}$ never enters an answer; it is copied across like $E_{1x}$.

## Related

- [[1-electrostatics/06-circulation-and-boundary-conditions#3-the-boundary-conditions-from-the-integral-laws|Lecture 6 §3: the boundary conditions]] · [[1-electrostatics/06-circulation-and-boundary-conditions#5-what-the-conditions-do-and-do-not-tell-you|Lecture 6 §5: what they do and do not tell you]]
- [[1-electrostatics/08-conductors-dielectrics-and-polarization#4-the-displacement-field-d-and-gausss-law-in-matter|Lecture 8 §4: D and Gauss's law in matter]] · [[1-electrostatics/08-conductors-dielectrics-and-polarization#5-linear-dielectrics-χe-εr-and-ε|Lecture 8 §5: linear dielectrics]]
- [[1-electrostatics/09-static-fields-in-dielectric-media#2-refraction-of-field-lines-at-an-interface|Lecture 9 §2: refraction of field lines]]
- [[problems/fields-across-a-dielectric-interface|Worked problem — Fields across a dielectric interface]]
- [[concepts/boundary-conditions|Boundary conditions]] · [[concepts/polarization|Polarization and bound charge]] · [[concepts/permittivity|Permittivity]] · [[concepts/static-fields-in-dielectrics|Static fields in dielectrics]]
- Practice: [[practice/06-circulation-and-boundary-conditions#68-refraction-of-field-lines|6.8 Refraction of field lines]], [[practice/09-static-fields-in-dielectric-media#94-which-way-does-the-field-bend|9.4 Which way does the field bend]], [[practice/09-static-fields-in-dielectric-media#99-glass-slab-in-an-oblique-field|9.9 Glass slab in an oblique field]] · [[practice/topics#boundary-conditions-and-refraction|Topic list: boundary conditions]]
- [[exams/exam-1#problem-types-and-traps|Exam 1: problem types and traps]] · [[exams/final#where-to-practise|Final exam: where to practise]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
