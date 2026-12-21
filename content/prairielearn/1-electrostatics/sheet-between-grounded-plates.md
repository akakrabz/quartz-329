---
title: "Charge sheet between two grounded plates"
description: "Worked variant (seed 6667) of the PrairieLearn question `sheet-between-grounded-plates`: the potential of a free charge sheet between two grounded plates with different dielectrics on each side, the field in each layer, and the charge induced on each plate."
tags: [prairielearn, worked-variant, electrostatics, dielectrics]
aliases: ["sheet-between-grounded-plates"]
---

This is the PrairieLearn question `electrostatics/sheet-between-grounded-plates`. It appears in **Practice 3 · Dielectrics and lossy capacitors (Lectures 8–10)** (zone "Layered dielectrics between plates") and in **Practice Exam 3 · Final practice exam**, where it is one of the five problems the "Lectures 1–10" zone can draw. It draws on [[1-electrostatics/07-poisson-and-laplace#2-solving-laplaces-equation-in-one-dimension|Lecture 7 §2]] (Laplace's equation in one dimension), [[1-electrostatics/06-circulation-and-boundary-conditions#3-the-boundary-conditions-from-the-integral-laws|Lecture 6 §3]] (the jump in normal $\mathbf{D}$ at a charged sheet) and [[1-electrostatics/09-static-fields-in-dielectric-media#3-laplaces-equation-layer-by-layer|Lecture 9 §3]] (layered dielectrics; HW4 #2 is this problem). This page solves one variant, seed 6667. The variants on [pl.vops.ch](https://pl.vops.ch) have different plate spacings, sheet positions, permittivities and sheet charges; a negative sheet charge flips every sign.

## The variant (seed 6667)

Two perfectly conducting plates at $z = 0$ and $z = z_0 = 4\ \mathrm{m}$ are both grounded ($V = 0$). On the plane $z = d = 1\ \mathrm{m}$ between them sits a uniform, static free surface charge

$$
\rho_s = 4\,\epsilon_0\ \mathrm{C/m^2}.
$$

The permittivity is $\epsilon_1 = 2\,\epsilon_0$ below the sheet ($0 \lt z \lt d$) and $\epsilon_2 = 4\,\epsilon_0$ above it ($d \lt z \lt z_0$). Let $V_0$ denote the potential of the charged plane. Enter charge densities as coefficients of $\epsilon_0$.

**(a)** The potential $V_0$ of the sheet at $z = d$: $V_0 =$ ___ V.

**(b)** The electric field below and above the sheet: $E_z\,(0 \lt z \lt d) =$ ___ V/m, $E_z\,(d \lt z \lt z_0) =$ ___ V/m.

**(c)** The induced surface charge densities on the two plates: $\rho_s(z{=}0)/\epsilon_0 =$ ___, $\rho_s(z{=}z_0)/\epsilon_0 =$ ___.

**(d)** Without redoing the calculation: the *sum* of the induced charge densities on the two plates is (PrairieLearn shuffles these four)

- $-\rho_s$, because the field vanishes inside both conductors, so a Gaussian pillbox spanning the whole structure encloses zero net charge.
- $+\rho_s$, because induced charge always has the same sign as the charge that induces it.
- $0$, because the two grounded plates are at the same potential.
- $-\rho_s/2$ on each plate, regardless of $d$ and the permittivities.

Try it yourself before reading on.

## The plan

> [!recipe] Route
> 1. **Name the unknown** $V_0 = V(d)$. Each layer is charge-free with constant $\epsilon$, so Laplace's equation makes $V$ a straight line there: $V = V_0z/d$ below, $V = V_0(z_0 - z)/(z_0 - d)$ above.
> 2. **Fields** from $E_z = -dV/dz$ in each layer, in terms of $V_0$.
> 3. **Fix $V_0$** with the jump condition at the sheet: $D_z(d^+) - D_z(d^-) = \rho_s$.
> 4. **Plate charges** from $\rho_s = \hat n\cdot\mathbf{D}$, with $\hat n$ pointing out of each conductor into the gap.
> 5. **Check:** the two plate charges add to $-\rho_s$.

## Solution

<figure class="ece-fig">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300" width="640" height="300" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:13px"><defs><marker id="sgah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><rect x="90.0" y="40" width="117.5" height="200" fill="var(--accent)" fill-opacity="0.08"/><rect x="207.5" y="40" width="352.5" height="200" fill="var(--accent2)" fill-opacity="0.10"/><text x="148.8" y="58" text-anchor="middle" fill="currentColor">ε₁ = 2ε₀</text><text x="383.8" y="58" text-anchor="middle" fill="currentColor">ε₂ = 4ε₀</text><line x1="90.0" y1="30" x2="90.0" y2="250" stroke="currentColor" stroke-width="5"/><line x1="560.0" y1="30" x2="560.0" y2="250" stroke="currentColor" stroke-width="5"/><line x1="207.5" y1="30" x2="207.5" y2="250" stroke="var(--hi)" stroke-width="2" stroke-dasharray="5 4"/><text x="207.5" y="22" text-anchor="middle" fill="var(--hi)">sheet ρ_s = 4ε₀ C/m² at z = 1 m</text><line x1="40" y1="210" x2="615" y2="210" stroke="currentColor" stroke-width="1.2" marker-end="url(#sgah)"/><text x="620" y="214" fill="currentColor" font-style="italic">z</text><path d="M90.0,210 L207.5,80.0 L560.0,210" fill="none" stroke="var(--accent)" stroke-width="2.6" stroke-linejoin="round"/><circle cx="207.5" cy="80.0" r="4" fill="var(--accent)"/><text x="215.5" y="74.0" fill="var(--accent)">V₀ = 1.2 V</text><line x1="184.0" y1="232" x2="113.5" y2="232" stroke="var(--accent2)" stroke-width="2" marker-end="url(#sgah)"/><text x="148.8" y="250" text-anchor="middle" fill="currentColor">E = −1.2 ẑ V/m</text><line x1="313.2" y1="232" x2="454.2" y2="232" stroke="var(--accent2)" stroke-width="2" marker-end="url(#sgah)"/><text x="383.8" y="250" text-anchor="middle" fill="currentColor">E = +0.4 ẑ V/m</text><text x="84.0" y="150" text-anchor="end" fill="currentColor">V = 0</text><text x="84.0" y="168" text-anchor="end" fill="currentColor">−2.4ε₀</text><text x="566.0" y="150" text-anchor="start" fill="currentColor">V = 0</text><text x="566.0" y="168" text-anchor="start" fill="currentColor">−1.6ε₀</text><text x="90.0" y="286" text-anchor="middle" fill="currentColor">z = 0</text><text x="560.0" y="286" text-anchor="middle" fill="currentColor">z = 4 m</text></svg>
<figcaption><strong>This variant's "tent".</strong> V(z) is a straight line in each charge-free layer, zero at both grounded plates and V₀ = 1.2 V at the sheet. E points away from the positive sheet in both layers. The numbers beside the plates are their induced surface charges (C/m², coefficients of ε₀); they add up to −ρ_s.</figcaption>
</figure>

### (a) The potential of the sheet

Work with the unknown $V_0$ first. There is no volume charge in either layer and $\epsilon$ is constant in each, so Laplace's equation holds layer by layer and $V(z)$ is linear in each. Pin the lines to $V = 0$ at both plates and $V_0$ at the sheet:

$$
V(z) = V_0\,\frac{z}{d}\quad(0 \lt z \lt d),\qquad V(z) = V_0\,\frac{z_0 - z}{z_0 - d}\quad(d \lt z \lt z_0).
$$

Continuity of $V$ at the sheet is built in. The fields are minus the slopes:

$$
E_{1z} = -\frac{V_0}{d} = -\frac{V_0}{1\ \mathrm{m}},\qquad E_{2z} = +\frac{V_0}{z_0 - d} = +\frac{V_0}{3\ \mathrm{m}}.
$$

For a positive sheet both fields point *away* from it: down ($-\hat z$) below, up ($+\hat z$) above.

Now the sheet itself. It carries free charge, so normal $\mathbf{D}$ jumps across it. With $\hat n = \hat z$ pointing from the lower medium into the upper one:

$$
\rho_s = D_z(d^+) - D_z(d^-) = \epsilon_2E_{2z} - \epsilon_1E_{1z} = 4\epsilon_0\,\frac{V_0}{3} + 2\epsilon_0\,\frac{V_0}{1} = \frac{10}{3}\,\epsilon_0V_0 .
$$

Set this equal to $4\epsilon_0$:

$$
V_0 = \frac{4}{10/3} = 1.2\ \mathrm{V}.
$$

In general $V_0 = \rho_s\big/\big(\epsilon_1/d + \epsilon_2/(z_0-d)\big)$. Read it as a circuit: the sheet is one electrode of two capacitors in parallel, one to each grounded plate, with capacitances per unit area $\epsilon_1/d = 2\epsilon_0\ \mathrm{m^{-1}}$ and $\epsilon_2/(z_0-d) = \tfrac43\epsilon_0\ \mathrm{m^{-1}}$. The sheet's charge divided by their sum is its voltage.

**$V_0 = 1.2\ \mathrm{V}$.**

### (b) The fields below and above the sheet

Put $V_0$ back into the two slopes:

$$
E_{1z} = -\frac{1.2\ \mathrm{V}}{1\ \mathrm{m}} = -1.2\ \mathrm{V/m},\qquad E_{2z} = +\frac{1.2\ \mathrm{V}}{3\ \mathrm{m}} = +0.4\ \mathrm{V/m}.
$$

Check the jump: $4(0.4) - 2(-1.2) = 1.6 + 2.4 = 4$. ✓

**$E_z = -1.2\ \mathrm{V/m}$ below the sheet, $E_z = 0.4\ \mathrm{V/m}$ above it.**

### (c) The induced plate charges

At a conductor, $\rho_s = \hat n\cdot\mathbf{D}$ with $\hat n$ pointing out of the metal into the gap.

Bottom plate, $\hat n = +\hat z$:

$$
\rho_s(0) = +D_{1z} = \epsilon_1E_{1z} = 2\epsilon_0(-1.2) = -2.4\,\epsilon_0 .
$$

Top plate, $\hat n = -\hat z$:

$$
\rho_s(z_0) = -D_{2z} = -\epsilon_2E_{2z} = -4\epsilon_0(0.4) = -1.6\,\epsilon_0 .
$$

Both are negative: the field lines leave the positive sheet and end on both plates. The bottom plate takes the larger share (60%) because its capacitance to the sheet is larger: $\epsilon_1/d = 2\epsilon_0\ \mathrm{m^{-1}}$ against $\epsilon_2/(z_0-d) = \tfrac43\epsilon_0\ \mathrm{m^{-1}}$. The shares go as $\epsilon_i/d_i$, not as $1/d_i$ alone.

**$\rho_s(0)/\epsilon_0 = -2.4$, $\rho_s(z_0)/\epsilon_0 = -1.6$.**

### (d) The sum of the plate charges

Take a pillbox whose two faces sit inside the two plates, where $\mathbf{E} = 0$ (and outside the plates the field is zero anyway). Its flux is zero, so the total charge it encloses is zero: $\rho_s(0) + \rho_s + \rho_s(z_0) = 0$, so the plates carry $-\rho_s$ between them. Check: $-2.4 - 1.6 = -4 = -\rho_s/\epsilon_0$. ✓

- **$-\rho_s$:** correct, for the reason just given.
- *$+\rho_s$, same sign:* induced charge has the *opposite* sign; it is where the field lines from the sheet end.
- *$0$, same potential:* equal potentials do not make the charges cancel; the sheet's field lines must end somewhere.
- *$-\rho_s/2$ each:* only when the two capacitances are equal ($\epsilon_1/d = \epsilon_2/(z_0-d)$). Here the split is 60/40.

**$-\rho_s$.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $V_0$ | $1.2\ \mathrm{V}$ |
| (b) | $E_z$, $0 \lt z \lt d$ | $-1.2\ \mathrm{V/m}$ |
| (b) | $E_z$, $d \lt z \lt z_0$ | $0.4\ \mathrm{V/m}$ |
| (c) | $\rho_s(0)/\epsilon_0$ | $-2.4$ |
| (c) | $\rho_s(z_0)/\epsilon_0$ | $-1.6$ |
| (d) | sum of the plate charges | $-\rho_s$ |

## Traps

> [!trap] What this question is built to catch
> - **Jump condition with the wrong sign or wrong $\epsilon$.** It is $\epsilon_2E_{2z} - \epsilon_1E_{1z} = \rho_s$ (upper minus lower, each with its own $\epsilon$). With $E_{1z} \lt 0$ the two terms *add*.
> - **Sign of the field below the sheet.** $V$ rises from 0 to $V_0$ going up, so $E_{1z} = -V_0/d$ is negative for a positive sheet.
> - **The normal at a plate.** $\hat n$ points out of the conductor into the gap: $+\hat z$ at the bottom plate, $-\hat z$ at the top. Forgetting the flip on the top plate gives $+1.6$ instead of $-1.6$.
> - **Equal shares.** The plate charges split as $\epsilon_1/d : \epsilon_2/(z_0-d)$, not half and half and not by distance alone.
> - **Units in the boxes.** Charges are entered as coefficients of $\epsilon_0$ ($-2.4$, not $-2.4\times8.854\times10^{-12}$).

## How the variants differ

`server.py` draws $d \in \{1, 2, 3\}$ m, an upper-layer thickness $z_0 - d \in \{1, 2, 3, 4\}$ m, two different relative permittivities from $\{1, 2, 3, 4, 6\}$, and $\rho_s/\epsilon_0 \in \{\pm3, \pm4, \pm6, \pm8, \pm12\}$. The method is the same for all of them:

$$
V_0 = \frac{\rho_s/\epsilon_0}{\epsilon_{r1}/d + \epsilon_{r2}/(z_0-d)},\quad E_{1z} = -\frac{V_0}{d},\quad E_{2z} = \frac{V_0}{z_0-d},\quad \frac{\rho_s(0)}{\epsilon_0} = \epsilon_{r1}E_{1z},\quad \frac{\rho_s(z_0)}{\epsilon_0} = -\epsilon_{r2}E_{2z}.
$$

With a negative sheet charge $V_0 \lt 0$, both fields point toward the sheet, and both plate charges are positive. The answer to (d) is always $-\rho_s$.

## Related

- [[1-electrostatics/09-static-fields-in-dielectric-media#3-laplaces-equation-layer-by-layer|Lecture 9 §3: Laplace's equation, layer by layer]]
- [[1-electrostatics/07-poisson-and-laplace#2-solving-laplaces-equation-in-one-dimension|Lecture 7 §2: Laplace's equation in one dimension]]
- [[1-electrostatics/06-circulation-and-boundary-conditions#4-the-normal-vector-is-half-the-problem|Lecture 6 §4: the normal vector is half the problem]]
- [[concepts/static-fields-in-dielectrics|Static fields in dielectrics]] (example: a charged sheet between grounded plates) · [[concepts/boundary-conditions|Boundary conditions]] · [[concepts/poissons-equation|Poisson's and Laplace's equations]]
- [[practice/07-poisson-and-laplace#78-plates-and-a-charged-sheet|7.8 Plates and a charged sheet]] · [[practice/09-static-fields-in-dielectric-media#97-charged-sheet-on-a-dielectric-interface|9.7 Charged sheet on a dielectric interface]]
- [[exams/exam-1#problem-types-and-traps|Exam 1: problem types and traps]] (type 6, plates with a charged sheet between them)
- [[exams/final|Final exam]] (Practice Exam 3 draws its Lectures 1–10 problem from this pool)
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
