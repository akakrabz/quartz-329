---
title: "Conservative field: curl, potential, charge density, line integral"
description: "Worked variant (seed 1185) of the PrairieLearn question `conservative-field-analysis`: the curl of a polynomial field, its potential with V(0,0,0) = 0, the charge density that produces it, and a line integral from the potential."
tags: [prairielearn, worked-variant, electrostatics, potential]
aliases: ["conservative-field-analysis"]
---

This is the PrairieLearn question `electrostatics/conservative-field-analysis`, the "Curl, potential, charge density, line integral" zone of **Practice 2 · Electrostatics problems (Lectures 1–10)**. It is also in the "Lectures 1–10" zones of **Practice 9 · Final review** and of **Practice Exam 3 · Final practice exam**, where it is one of five questions the Lectures 1–10 slot draws from. It draws on [[1-electrostatics/04-divergence-and-curl|Lecture 4]] (curl, $\nabla\cdot\mathbf{D} = \rho$) and [[1-electrostatics/05-curl-free-fields-and-the-electrostatic-potential|Lecture 5]] (the potential and path independence); the site's long version of the same problem is [[problems/curl-potential-and-charge-from-a-field|Worked problem — Curl, potential, and charge from a given field]]. This page solves one variant (seed 1185). The variants on [pl.vops.ch](https://pl.vops.ch) have other coefficients and powers, and another end point $B$.

## The variant (seed 1185)

An electric field in free space is

$$
\mathbf{E} = E_0\left( -2xy\,\hat{x} - x^{2}\,\hat{y} - 6z^{2}\,\hat{z} \right)\ \left[\tfrac{\mathrm{V}}{\mathrm{m}}\right],
$$

where $E_0$ is a positive constant (with units such that $\mathbf{E}$ is in V/m when the coordinates are in metres).

**(a)** The $\hat{z}$-component of $\nabla\times\mathbf{E}$ is:

- $0$ (the field is curl-free)
- $-4x\,E_0$
- $4x\,E_0$
- $-2y\,E_0$

**(b)** Find the electrostatic potential $V(x,y,z)$ with the reference $V(0,0,0)=0$. Use the symbols `x`, `y`, `z` and `E0`; write products explicitly (e.g. `2*x**2*y`).

**(c)** Find the volume charge density $\rho(x,y,z)$ that produces this field. Use `epsilon` for $\epsilon_0$.

**(d)** Evaluate $\displaystyle\int_A^B \mathbf{E}\cdot d\mathbf{l}$ from $A=(0,0,0)$ to $B=(2,\,1,\,1)$ (coordinates in metres). Give the numerical coefficient of $E_0$ (i.e. your answer in units of $E_0\cdot\mathrm{m}^{3}$): $\int_A^B\mathbf{E}\cdot d\mathbf{l} =$ ___ $\times E_0$.

Try it on paper before reading on.

## The plan

> [!recipe] Route
> 1. Curl first, by inspection: note which variables each component depends on. Zero curl means a potential exists.
> 2. Build $V$ from $dV = -\mathbf{E}\cdot d\mathbf{l}$: spot the exact differential, or integrate along the staircase $(0,0,0)\to(x,0,0)\to(x,y,0)\to(x,y,z)$. Fix the constant with $V(0,0,0) = 0$.
> 3. Check: $-\nabla V$ must give back all three components.
> 4. $\rho = \epsilon_0\nabla\cdot\mathbf{E}$ (free space, so $\mathbf{D} = \epsilon_0\mathbf{E}$).
> 5. Line integral without a path: $\int_A^B\mathbf{E}\cdot d\mathbf{l} = V(A) - V(B)$.

## Solution

### (a) The curl

Before expanding the determinant, look at what each component depends on. $E_x = -2xy\,E_0$ and $E_y = -x^2E_0$ do not contain $z$, and $E_z = -6z^2E_0$ contains only $z$. So $\partial E_z/\partial x$, $\partial E_z/\partial y$, $\partial E_x/\partial z$ and $\partial E_y/\partial z$ are all zero, and the $x$ and $y$ components of the curl vanish. The $z$ component is the one that needs work:

$$
(\nabla\times\mathbf{E})_z = \frac{\partial E_y}{\partial x} - \frac{\partial E_x}{\partial y} = E_0\left[(-2x) - (-2x)\right] = 0.
$$

The field is curl-free, so it is conservative and a potential exists.

The wrong choices: $-4x\,E_0$ *adds* the two cross derivatives instead of subtracting them; $4x\,E_0$ is the same mistake with the sign flipped; $-2y\,E_0$ is $\partial E_x/\partial x$, a divergence term, not a curl term.

**$(\nabla\times\mathbf{E})_z = 0$ (the field is curl-free).**

### (b) The potential

The potential is defined by $dV = -\mathbf{E}\cdot d\mathbf{l}$. Write it out:

$$
dV = -\mathbf{E}\cdot d\mathbf{l} = E_0\left(2xy\,dx + x^2\,dy + 6z^2\,dz\right).
$$

Spot the exact differentials: $2xy\,dx + x^2\,dy = d(x^2y)$ and $6z^2\,dz = d(2z^3)$. So $V = E_0(x^2y + 2z^3) + C$, and $V(0,0,0) = 0$ gives $C = 0$.

The same result by the staircase, if you do not spot the differentials. Integrate $\mathbf{E}\cdot d\mathbf{l}$ from the origin to $(x, y, z)$ one axis at a time, using on each leg the coordinates you have already reached:

- $(0,0,0)\to(x,0,0)$: $E_x = -2x\cdot0\cdot E_0 = 0$, so this leg gives $0$.
- $(x,0,0)\to(x,y,0)$: $E_y = -x^2E_0$ is constant along the leg, giving $-x^2y\,E_0$.
- $(x,y,0)\to(x,y,z)$: $\int_0^z(-6z'^2)E_0\,dz' = -2z^3E_0$.

So $\int_0^P\mathbf{E}\cdot d\mathbf{l} = -E_0(x^2y + 2z^3)$, and $V(P) = V(0) - \int_0^P\mathbf{E}\cdot d\mathbf{l} = E_0(x^2y + 2z^3)$.

Check with $-\nabla V$: $-\partial V/\partial x = -2xy\,E_0$, $-\partial V/\partial y = -x^2E_0$, $-\partial V/\partial z = -6z^2E_0$. All three components come back.

**$V = E_0\left(x^2y + 2z^3\right)$**, typed as `E0*(x**2*y + 2*z**3)`.

### (c) The charge density

In free space $\mathbf{D} = \epsilon_0\mathbf{E}$, and Gauss's law in point form gives $\rho = \nabla\cdot\mathbf{D} = \epsilon_0\nabla\cdot\mathbf{E}$:

$$
\nabla\cdot\mathbf{E} = E_0\left[\frac{\partial(-2xy)}{\partial x} + \frac{\partial(-x^2)}{\partial y} + \frac{\partial(-6z^2)}{\partial z}\right] = E_0\left(-2y + 0 - 12z\right).
$$

Curl-free does not mean charge-free: the curl and the divergence answer different questions.

**$\rho = -\epsilon_0E_0\left(2y + 12z\right)$**, typed as `-epsilon*E0*(2*y + 12*z)`.

### (d) The line integral, without a path

Because the field is conservative, the integral depends only on the end points. From $dV = -\mathbf{E}\cdot d\mathbf{l}$:

$$
\int_A^B\mathbf{E}\cdot d\mathbf{l} = V(A) - V(B).
$$

With $V(A) = V(0,0,0) = 0$ and $V(B) = E_0\left(2^2\cdot1 + 2\cdot1^3\right) = 6E_0$:

$$
\int_A^B\mathbf{E}\cdot d\mathbf{l} = 0 - 6E_0 = -6E_0.
$$

The sign makes sense: $V$ rises from $A$ to $B$, so the path goes against the field on balance, and $\int\mathbf{E}\cdot d\mathbf{l}$ is negative.

**$\int_A^B\mathbf{E}\cdot d\mathbf{l} = -6\,E_0$**, so the box takes $-6$.

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $(\nabla\times\mathbf{E})_z$ | $0$ (the field is curl-free) |
| (b) | $V(x,y,z)$ | $E_0(x^2y + 2z^3)$ V |
| (c) | $\rho(x,y,z)$ | $-\epsilon_0E_0(2y + 12z)$ C/m³ |
| (d) | $\int_A^B\mathbf{E}\cdot d\mathbf{l}$ | $-6\,E_0$ (enter $-6$) |

## Traps

> [!trap] What this question is built to catch
> - **Adding instead of subtracting the cross derivatives** in the curl (the $\mp4x\,E_0$ choices), or taking a divergence term for a curl term (the $-2y\,E_0$ choice).
> - **Antidifferentiating each component on its own and adding the results.** That counts $x^2y$ twice. Use the exact differential or the staircase.
> - **Losing the minus sign in $V$.** $\mathbf{E} = -\nabla V$, so $V = -\int\mathbf{E}\cdot d\mathbf{l}$. Differentiate your $V$ at the end and compare with $\mathbf{E}$.
> - **"Curl-free, so charge-free."** The curl says whether a potential exists; the divergence gives $\rho$.
> - **Order of the end points.** $\int_A^B\mathbf{E}\cdot d\mathbf{l} = V(A) - V(B)$, not $V(B) - V(A)$.

## How the variants differ

Every variant's field is built as $\mathbf{E} = -\nabla V$ from $V = -E_0(\alpha x^my^n + \beta z^{m+n})$, so it is always curl-free and the answer to (a) is always $0$. What changes:

- **Coefficients and powers.** $\alpha \in \{\pm1, \pm2, \pm3\}$, $\beta \in \{\pm1, \pm2\}$, $(m, n)$ one of $(1,1)$, $(2,1)$, $(1,2)$, $(2,2)$. Here $\alpha = -1$, $\beta = -2$, $(m,n) = (2,1)$. The method is the same; with $(1,1)$ the $x$–$y$ part of $\rho$ vanishes and only the $z$ term is left, which is then a constant.
- **The distractors in (a)** are the same three mistakes rebuilt from that variant's terms (sum of the cross derivatives, its negative, a divergence term, or one partial alone).
- **The end point $B$** in (d) is one of $(1,1,0)$, $(1,2,0)$, $(2,1,0)$, $(1,1,1)$, $(2,1,1)$, $(1,2,1)$. With $B$ in the plane $z = 0$ the $z$ term of $V$ drops out.

## Related

- [[1-electrostatics/04-divergence-and-curl#3-curl-circulation-per-unit-area|Lecture 4 §3: curl]] · [[1-electrostatics/04-divergence-and-curl#2-divergence-flux-per-unit-volume|Lecture 4 §2: divergence and ρ]]
- [[1-electrostatics/05-curl-free-fields-and-the-electrostatic-potential#3-why-v-exists-at-all-exact-differentials|Lecture 5 §3: exact differentials]] · [[1-electrostatics/05-curl-free-fields-and-the-electrostatic-potential#4-path-independence|Lecture 5 §4: path independence]] · [[1-electrostatics/05-curl-free-fields-and-the-electrostatic-potential#5-from-e-to-v-two-recipes|Lecture 5 §5: from E to V]]
- [[problems/curl-potential-and-charge-from-a-field|Worked problem — Curl, potential, and charge from a given field]]
- [[concepts/curl|Curl]] · [[concepts/conservative-field|Conservative fields]] · [[concepts/electrostatic-potential|Electrostatic potential]] · [[concepts/divergence|Divergence]]
- Practice: [[practice/05-electrostatic-potential#54-field-from-a-potential|5.4 Field from a potential]], [[practice/05-electrostatic-potential#56-two-fields-three-paths|5.6 Two fields, three paths]], [[practice/04-divergence-and-curl#42-curl-free-but-not-charge-free|4.2 Curl-free but not charge-free]], [[practice/04-divergence-and-curl#49-electrostatic-or-not|4.9 Electrostatic or not]]
- [[exams/exam-1#problem-types-and-traps|Exam 1: problem types and traps]] · [[exams/final#where-to-practise|Final exam: where to practise]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
