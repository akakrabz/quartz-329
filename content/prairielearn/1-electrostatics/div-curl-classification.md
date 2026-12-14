---
title: "Divergence and curl of a linear field: what they allow"
description: "Worked variant (seed 1334) of the PrairieLearn question `div-curl-classification`: divergence and curl of a linear field F = Mr, a circulation by Stokes' theorem, what the field could be, and the continuity equation."
tags: [prairielearn, worked-variant, electrostatics, divergence-curl]
aliases: ["div-curl-classification"]
---

This is the PrairieLearn question `electrostatics/div-curl-classification`, the Lecture 4 zone of **Practice 4 · Concept checks, Lectures 1–11**. It draws on [[1-electrostatics/04-divergence-and-curl|Lecture 4]] (divergence, curl, Stokes' theorem, conservative fields, continuity) and uses one idea each from [[1-electrostatics/05-curl-free-fields-and-the-electrostatic-potential|Lecture 5]] (a curl-free field has a potential) and [[2-magnetostatics/14-faradays-law-and-induced-emf|Lecture 14]] (a field with curl needs a changing $\mathbf{B}$). This page solves one variant (seed 1334). The variants on [pl.vops.ch](https://pl.vops.ch) have a different matrix, a different loop and a different set of statements in (d), and the field can fall in any of four cases: curl-free or not, divergence-free or not.

## The variant (seed 1334)

A vector field that does not change in time is given by

$$
\mathbf{F} = \left(-2x - 3y + 3z\right)\hat{x} + \left(-4x + 5y + 2z\right)\hat{y} + \left(-2x + y + 4z\right)\hat{z}\ \ \mathrm{V/m},
$$

with $x$, $y$, $z$ in metres. Equivalently, $\mathbf{F} = M\mathbf{r}$ with $\mathbf{r} = (x, y, z)$ and the constant matrix

$$
M = \begin{pmatrix} -2 & -3 & 3 \\ -4 & 5 & 2 \\ -2 & 1 & 4 \end{pmatrix}\ \mathrm{V/m^2}.
$$

**(a)** The divergence of $\mathbf{F}$: $\nabla\cdot\mathbf{F} =$ ___ $\mathrm{V/m^2}$.

**(b)** The curl of $\mathbf{F}$, component by component: $(\nabla\times\mathbf{F})_x$, $(\nabla\times\mathbf{F})_y$, $(\nabla\times\mathbf{F})_z$, each in $\mathrm{V/m^2}$.

**(c)** $C$ is the circle of radius $R = 3\ \mathrm{m}$ centred on the origin in the plane $y = 0$, traversed counterclockwise as seen from the $+y$ side. The circulation $\Gamma = \oint_C\mathbf{F}\cdot d\mathbf{l}$ is

- $45\pi\ \mathrm{V} \approx 141.4\ \mathrm{V}$
- $-45\pi\ \mathrm{V} \approx -141.4\ \mathrm{V}$
- $9\pi\ \mathrm{V} \approx 28.3\ \mathrm{V}$
- $63\pi\ \mathrm{V} \approx 197.9\ \mathrm{V}$
- $0$

**(d)** Select **all** the statements that are true for this $\mathbf{F}$ (all statements refer to the whole of space). PrairieLearn shuffles their order on screen.

1. If its units were tesla instead of V/m, $\mathbf{F}$ could be a magnetic flux density $\mathbf{B}$.
2. Neither $\nabla\cdot\mathbf{F}$ nor $\nabla\times\mathbf{F}$ depends on position.
3. If $\mathbf{F}$ were an electric field, the charge density in the region would be uniform and nonzero.
4. $\mathbf{F}$ could be the electric field in a region where $\mathbf{B}$ is changing with time.
5. $\mathbf{F}$ could be an electrostatic field, that is, an electric field in a situation where nothing changes with time.

**(e)** Suppose instead that the same expression describes a current density $\mathbf{J} = M\mathbf{r}$ in $\mathrm{A/m^2}$ (so $M$ is now in $\mathrm{A/m^3}$). At what rate is the charge density changing at any point? $\partial\rho/\partial t =$ ___ $\mathrm{C/(m^3\,s)}$.

Try it on paper before reading on.

## The plan

> [!recipe] Route
> 1. Read the derivatives off the matrix: for $\mathbf{F} = M\mathbf{r}$, $\partial F_i/\partial x_j = M_{ij}$, a constant (row $i$ = component, column $j$ = variable).
> 2. Divergence = sum of the diagonal (the trace). Curl = differences of mirror-image off-diagonal entries.
> 3. The curl is uniform, so Stokes' theorem turns the circulation into (area) × (curl component along the loop's normal). Get the normal from the right-hand rule.
> 4. Classify: curl-free ⇔ could be electrostatic ⇔ potential exists ⇔ zero circulation. Divergence-free ⇔ could be $\mathbf{B}$ ⇔ zero net flux ⇔ no charge if it were $\mathbf{E}$.
> 5. Continuity: $\partial\rho/\partial t = -\nabla\cdot\mathbf{J}$.

## Solution

### (a) The divergence

Each component is linear, so each partial derivative is just a coefficient. The divergence takes each component's derivative along its own direction:

$$
\nabla\cdot\mathbf{F} = \frac{\partial F_x}{\partial x} + \frac{\partial F_y}{\partial y} + \frac{\partial F_z}{\partial z} = (-2) + (5) + (4) = 7\ \mathrm{V/m^2}.
$$

These are the three diagonal entries of $M$. The answer is the same at every point.

**$\nabla\cdot\mathbf{F} = 7\ \mathrm{V/m^2}$.**

### (b) The curl

Each curl component is the difference of two *cross* derivatives. Write the three in the cyclic order $x \to y \to z \to x$ so the signs come out right:

$$
(\nabla\times\mathbf{F})_x = \frac{\partial F_z}{\partial y} - \frac{\partial F_y}{\partial z} = (1) - (2) = -1\ \mathrm{V/m^2},
$$

$$
(\nabla\times\mathbf{F})_y = \frac{\partial F_x}{\partial z} - \frac{\partial F_z}{\partial x} = (3) - (-2) = 5\ \mathrm{V/m^2},
$$

$$
(\nabla\times\mathbf{F})_z = \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y} = (-4) - (-3) = -1\ \mathrm{V/m^2}.
$$

In matrix terms: $(\nabla\times\mathbf{F})_x = M_{32} - M_{23}$ and so on. The curl of a linear field is zero exactly when $M$ is symmetric. This $M$ is not symmetric, and its trace is not zero, so the field is **neither curl-free nor divergence-free**.

**$\nabla\times\mathbf{F} = (-1,\ 5,\ -1)\ \mathrm{V/m^2}$.**

### (c) The circulation by Stokes' theorem

Do not parametrize the circle. Stokes' theorem says the circulation equals the flux of the curl through any surface bounded by $C$:

$$
\Gamma = \oint_C\mathbf{F}\cdot d\mathbf{l} = \int_S(\nabla\times\mathbf{F})\cdot d\mathbf{S}.
$$

Take $S$ to be the flat disc inside the circle. Which way does $d\mathbf{S}$ point? The circle runs counterclockwise as seen from $+y$. Curl the fingers of your right hand that way and the thumb points to $+y$, so $d\mathbf{S} = \hat{y}\,dS$. The curl is the same everywhere, so it comes out of the integral, and only its $y$ component counts:

$$
\Gamma = (\nabla\times\mathbf{F})_y\,\pi R^2 = (5\ \mathrm{V/m^2})\,\pi(3\ \mathrm{m})^2 = 45\pi\ \mathrm{V} \approx 141.4\ \mathrm{V}.
$$

Why the other choices are wrong:

- $-45\pi$ V: right size, wrong normal. Counterclockwise seen from $+y$ goes with $+\hat{y}$.
- $9\pi$ V: that uses the *sum* of the cross derivatives, $\pi R^2(3 + (-2))$. The curl is their difference.
- $63\pi$ V: that is $\pi R^2$ times the divergence. Flux out of a closed surface goes with the divergence; circulation goes with the curl.
- $0$: the circulation vanishes for every loop only when the curl is zero. Here the curl component normal to this loop is $5\ \mathrm{V/m^2}$.

**$\Gamma = 45\pi\ \mathrm{V} \approx 141.4\ \mathrm{V}$.**

### (d) What the field could be

Two facts decide everything: $\nabla\times\mathbf{F} \ne 0$ and $\nabla\cdot\mathbf{F} = 7 \ne 0$.

1. **Could be $\mathbf{B}$ — false.** Every magnetic field has $\nabla\cdot\mathbf{B} = 0$; here the divergence is $7$.
2. **Divergence and curl do not depend on position — true.** Both are built from first derivatives of a linear field, and those are the constant entries of $M$.
3. **As an $\mathbf{E}$, uniform nonzero charge density — true.** Gauss's law in point form gives $\rho = \epsilon_0\nabla\cdot\mathbf{E} = 7\epsilon_0\ \mathrm{C/m^3}$, the same at every point.
4. **Could be $\mathbf{E}$ where $\mathbf{B}$ is changing — true.** Faraday's law, $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$, only asks that $\mathbf{B}$ change at the rate $-\nabla\times\mathbf{F} = (1,\ -5,\ 1)\ \mathrm{T/s}$ (with $\mathbf{F}$ read in V/m). A field with curl is allowed, just not in statics.
5. **Could be electrostatic — false.** Every electrostatic field is curl-free, and this one has curl $(-1,\ 5,\ -1)\ \mathrm{V/m^2}$.

You can see the curl directly: the line integral from the origin to $(1,1,1)$ is $-1.5$ V along the staircase $x$, then $y$, then $z$, but $5.5$ V along the staircase $z$, then $y$, then $x$. The two answers differ, so no potential can exist.

**True: statements 2, 3, 4. False: 1, 5.**

### (e) The continuity equation

If the same expression is a current density, charge conservation in point form is

$$
\nabla\cdot\mathbf{J} = -\frac{\partial\rho}{\partial t}\quad\Longrightarrow\quad \frac{\partial\rho}{\partial t} = -\nabla\cdot\mathbf{J} = -7\ \mathrm{C/(m^3\,s)}.
$$

Positive divergence means current flows out of every point, so the charge there drains away.

**$\partial\rho/\partial t = -7\ \mathrm{C/(m^3\,s)}$.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\nabla\cdot\mathbf{F}$ | $7\ \mathrm{V/m^2}$ |
| (b) | $(\nabla\times\mathbf{F})_x$ | $-1\ \mathrm{V/m^2}$ |
| (b) | $(\nabla\times\mathbf{F})_y$ | $5\ \mathrm{V/m^2}$ |
| (b) | $(\nabla\times\mathbf{F})_z$ | $-1\ \mathrm{V/m^2}$ |
| (c) | $\Gamma$ | $45\pi\ \mathrm{V} \approx 141.4\ \mathrm{V}$ |
| (d) | true statements | 2, 3, 4 (constant div and curl; uniform $\rho$; changing $\mathbf{B}$) |
| (e) | $\partial\rho/\partial t$ | $-7\ \mathrm{C/(m^3\,s)}$ |

## Traps

> [!trap] What this question is built to catch
> - **Row and column mixed up.** $M_{ij} = \partial F_i/\partial x_j$: row = which component, column = which variable. Swapping them flips the sign of every curl component.
> - **Curl sign order.** $(\nabla\times\mathbf{F})_y = \partial F_x/\partial z - \partial F_z/\partial x$, not the reverse. Keep the cyclic order $x\to y\to z\to x$.
> - **Adding the cross derivatives** instead of subtracting them (the $9\pi$ choice), or using the divergence for a circulation (the $63\pi$ choice).
> - **Wrong normal in Stokes.** Counterclockwise seen from $+k$ goes with $+\hat{k}$. Also: Stokes multiplies by the area $\pi R^2$, not the circumference $2\pi R$.
> - **"Curl-free implies divergence-free" or the reverse.** The two are independent: $x\,\hat{x}$ has zero curl and divergence 1; $y\,\hat{x}$ has zero divergence and curl $-\hat{z}$.
> - **Continuity sign.** $\partial\rho/\partial t = -\nabla\cdot\mathbf{J}$: a source of current loses charge.

## How the variants differ

- **The matrix.** Integer entries, drawn in one of four equally likely cases: symmetric and traceless (curl-free and divergence-free), symmetric with nonzero trace (curl-free only), not symmetric but traceless (divergence-free only), or neither, as here. The method in (a), (b), (e) never changes.
- **The loop in (c).** The plane $x = 0$, $y = 0$ or $z = 0$ and $R = 1$, $2$ or $3$ m. Usually the plane is one whose normal curl component is nonzero; sometimes it is not, and then the answer is $0$ even though the field has curl. In a curl-free case the answer is always $0$.
- **The statements in (d).** Five are drawn each time: two about the curl (could be electrostatic or has a potential; zero circulation or path independence; could live where $\mathbf{B}$ changes), two about the divergence (could be $\mathbf{B}$; zero net flux; uniform charge or no charge), and one general one (constant derivatives; "uniform field"; curl-free ⇒ divergence-free; divergence-free ⇒ curl-free; adding a constant vector). Between one and four are true. In a curl-free case a potential exists: $V = -\tfrac12\,\mathbf{r}\cdot M\mathbf{r}$, which you can check with $-\nabla V = M\mathbf{r}$ for symmetric $M$.

## Related

- [[1-electrostatics/04-divergence-and-curl#2-divergence-flux-per-unit-volume|Lecture 4 §2: divergence]] · [[1-electrostatics/04-divergence-and-curl#3-curl-circulation-per-unit-area|Lecture 4 §3: curl]] · [[1-electrostatics/04-divergence-and-curl#5-conservative-fields|Lecture 4 §5: conservative fields]] · [[1-electrostatics/04-divergence-and-curl#a-free-consequence-charge-is-conserved|Lecture 4 §7: continuity]]
- [[1-electrostatics/05-curl-free-fields-and-the-electrostatic-potential#4-path-independence|Lecture 5 §4: path independence]]
- [[concepts/divergence|Divergence]] · [[concepts/curl|Curl]] · [[concepts/stokes-theorem|Stokes' theorem]] · [[concepts/conservative-field|Conservative fields]] · [[concepts/continuity-equation|Continuity equation]] · [[concepts/faradays-law|Faraday's law]]
- Practice: [[practice/04-divergence-and-curl|Practice set 4 (divergence and curl)]], especially [[practice/04-divergence-and-curl#41-faucet-or-whirlpool|4.1 Faucet or whirlpool]], [[practice/04-divergence-and-curl#48-circulation-from-a-given-curl|4.8 Circulation from a given curl]] and [[practice/04-divergence-and-curl#49-electrostatic-or-not|4.9 Electrostatic or not]]
- [[0-toolkit/02-vector-calculus-cheatsheet|Vector calculus cheat sheet]] · [[exams/midterm-1#problem-types-and-traps|Midterm 1: problem types and traps]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
