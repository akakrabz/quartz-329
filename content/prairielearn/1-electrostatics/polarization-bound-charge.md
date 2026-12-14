---
title: "Bound charge in an electret slab"
description: "Worked variant (seed 545) of the PrairieLearn question `polarization-bound-charge`: bound volume and surface charge of a slab with a frozen-in, linearly varying polarization, why the total is zero, and why E = −P/ε₀ inside when D = 0."
tags: [prairielearn, worked-variant, electrostatics, polarization]
aliases: ["polarization-bound-charge"]
---

This is the PrairieLearn question `electrostatics/polarization-bound-charge` ("Bound charge in an electret slab: what the divergence of P tells us"), the Lectures 8–9 zone of **Practice 4 · Concept checks, Lectures 1–11**. It draws on [[1-electrostatics/08-conductors-dielectrics-and-polarization#3-dielectrics-bound-charge-and-polarization|Lecture 8 §3]] (bound charge from $\mathbf{P}$), [[1-electrostatics/08-conductors-dielectrics-and-polarization#4-the-displacement-field-d-and-gausss-law-in-matter|Lecture 8 §4]] ($\mathbf{D}$ and Gauss's law for free charge) and [[1-electrostatics/09-static-fields-in-dielectric-media#1-the-rules|Lecture 9 §1]] (the planar chain). This page solves one variant, seed 545. The variants on [pl.vops.ch](https://pl.vops.ch) have different numbers and one of three polarization profiles (linear, as here, or one of two quadratics); with a quadratic profile the bound volume charge varies across the slab and one face is uncharged.

## The variant (seed 545)

An **electret** is a dielectric whose polarization has been frozen in: its $\mathbf{P}$ stays the same whatever field acts on it. A slab of electret fills $0 \lt x \lt d$ and is unbounded in $y$ and $z$, with $d = 2\ \mathrm{mm}$. Its polarization is

$$
\mathbf{P}(x) = P_0\left(1 + \alpha\,\frac{x}{d}\right)\hat{x}\qquad (0 \lt x \lt d),
$$

with $P_0 = 2.5\ \mu\mathrm{C/m^2}$ and $\alpha = -0.5$, and $\mathbf{P} = 0$ outside the slab. There is **no free charge anywhere**, and no field is applied: far from the slab, on either side, $\mathbf{E} = 0$. Use $\epsilon_0 = 8.854\times10^{-12}\ \mathrm{F/m}$.

Give charge densities with their signs. On each face of the slab the normal $\hat{n}$ points **out of** the slab. $E_x$ is the $x$-component of $\mathbf{E}$ (positive along $+\hat{x}$).

**(a)** The bound volume charge density at $x_1 = 1\ \mathrm{mm}$: $\rho_b(x_1) =$ ___ mC/m³.

**(b)** The bound surface charge density on each face of the slab: face $x = 0$: $\rho_{sb} =$ ___ µC/m²; face $x = d$: $\rho_{sb} =$ ___ µC/m².

**(c)** The total bound charge of the slab per unit area of its faces (volume charge plus both face charges) is

- Zero, whatever the profile $P(x)$: the bound volume charge exactly cancels the net bound charge on the two faces.
- Equal to the bound volume charge $\int_0^d\rho_b\,dx$ alone: the charges on the two faces are always equal and opposite.
- Equal to the net bound charge on the two faces, $\rho_{sb}(0) + \rho_{sb}(d)$: bound charge sits only on the faces of a polarized body.
- It cannot be found without the permittivity $\epsilon$ of the electret.

**(d)** The electric field inside the slab at $x_1 = 1\ \mathrm{mm}$: $E_x(x_1) =$ ___ kV/m.

**(e)** Select **all** true statements about this slab and about bound charge. PrairieLearn shows **five** of the fourteen statements below (at least one and at most four of them true), picked and ordered when the variant is made; all fourteen are judged in the solution, in the order the generator lists them.

1. With no free charge, $dD_x/dx = 0$, so $D_x$ has one and the same value inside and outside the slab.
2. $\nabla\cdot(\epsilon_0\mathbf{E}) = \rho_f + \rho_b$: bound charge is a source of $\mathbf{E}$ just as free charge is.
3. A uniform $\mathbf{P}$ has $\rho_b = 0$: all of its bound charge sits on the surfaces of the body.
4. For any polarization of the form $\mathbf{P} = P_x(x)\hat{x}$, the bound volume charge density is negative wherever $P_x$ increases with $x$.
5. $\mathbf{D} = \epsilon_0\mathbf{E} + \mathbf{P}$ holds whether or not $\mathbf{P}$ is proportional to $\mathbf{E}$.
6. A pillbox across the face $x = d$ gives $\epsilon_0\,[E_x(d^+) - E_x(d^-)] = \rho_{sb}(d)$.
7. Because there is no free charge anywhere, $\mathbf{E} = 0$ inside the slab.
8. Inside the electret $\mathbf{D} = \epsilon\mathbf{E}$ for some constant permittivity $\epsilon \gt 0$.
9. A material cannot be polarized where $\mathbf{D} = 0$: wherever $\mathbf{D} = 0$, $\mathbf{P} = 0$ as well.
10. With no free charge, Gauss's law forces $E_x$, not just $D_x$, to have the same value everywhere.
11. Outside the slab $\mathbf{E} \neq 0$, because the faces carry bound charge.
12. The bound charges on the two faces of this slab add up to zero.
13. The bound volume charge density has the same value at every point inside this slab.
14. The face $x = 0$ of this slab carries no bound surface charge.

Try it yourself before reading on.

## The plan

> [!recipe] Route
> 1. **Volume:** $\rho_b = -\nabla\cdot\mathbf{P} = -dP_x/dx$. Keep the units: $(\mu\mathrm{C/m^2})/\mathrm{mm} = \mathrm{mC/m^3}$.
> 2. **Faces:** $\rho_{sb} = \mathbf{P}\cdot\hat n$ with $\hat n$ **out of the slab**: $-P_x(0)$ on the left face, $+P_x(d)$ on the right.
> 3. **Total:** add $\int_0^d\rho_b\,dx$ and both face charges; it is zero for any profile.
> 4. **$\mathbf{D}$ first:** no free charge and 1-D symmetry give $D_x$ = constant = 0 (its value far away). Then $\epsilon_0\mathbf{E} = \mathbf{D} - \mathbf{P} = -\mathbf{P}$.
> 5. **Statements:** sort definitions ($\mathbf{D} = \epsilon_0\mathbf{E}+\mathbf{P}$, always) from linear-medium assumptions ($\mathbf{D} = \epsilon\mathbf{E}$, not here).

## Solution

<figure class="ece-fig">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 380" width="640" height="380" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:13px"><defs><marker id="pbah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><rect x="150" y="30" width="300" height="310" fill="var(--accent2)" fill-opacity="0.10"/><text x="300.0" y="22" text-anchor="middle" fill="currentColor">electret slab, ρ_b = +0.625 mC/m³ throughout</text><line x1="150" y1="30" x2="150" y2="340" stroke="var(--accent)" stroke-width="3"/><line x1="450" y1="30" x2="450" y2="340" stroke="var(--hi)" stroke-width="3"/><text x="142" y="368" text-anchor="end" fill="var(--accent)">ρ_sb(0) = −2.5 µC/m²</text><text x="458" y="368" text-anchor="start" fill="var(--hi)">ρ_sb(d) = +1.25 µC/m²</text><line x1="40" y1="150" x2="610" y2="150" stroke="currentColor" stroke-width="1.2" marker-end="url(#pbah)"/><text x="616" y="154" fill="currentColor" font-style="italic">x</text><path d="M40,150 L150,150 L150,55.0 L450,102.5 L450,150 L600,150" fill="none" stroke="var(--accent2)" stroke-width="2.4" stroke-linejoin="round"/><text x="156" y="47.0" fill="var(--accent2)">Pₓ: 2.5 → 1.25 µC/m²</text><text x="45" y="142" fill="var(--muted)">P = 0</text><text x="595" y="142" text-anchor="end" fill="var(--muted)">P = 0</text><line x1="40" y1="235" x2="610" y2="235" stroke="currentColor" stroke-width="1.2" marker-end="url(#pbah)"/><text x="616" y="239" fill="currentColor" font-style="italic">x</text><path d="M40,235 L150,235 L150,305.0 L450,270.0 L450,235 L600,235" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"/><circle cx="300.0" cy="287.5" r="4" fill="var(--hi)"/><text x="300.0" y="329.0" text-anchor="middle" fill="currentColor">Eₓ(x₁) = −P(x₁)/ε₀ = −211.8 kV/m (at the dot)</text><text x="45" y="227" fill="var(--muted)">E = 0</text><text x="595" y="227" text-anchor="end" fill="var(--muted)">E = 0</text><text x="144" y="166" text-anchor="end" fill="currentColor">0</text><text x="456" y="166" text-anchor="start" fill="currentColor">d = 2 mm</text></svg>
<figcaption><strong>This variant's slab.</strong> Top: Pₓ falls linearly across the slab, so ρ_b = −dPₓ/dx is positive and uniform. The faces carry P·n̂ with the outward normal: negative on the left, positive on the right. Bottom: D = 0 everywhere, so inside E = −P/ε₀ (a mirror image of P) and outside E = 0.</figcaption>
</figure>

### (a) Bound volume charge

$P_x$ depends on $x$ only, so the divergence is one derivative:

$$
\rho_b = -\frac{dP_x}{dx} = -\frac{P_0\alpha}{d} = -\frac{(2.5\ \mu\mathrm{C/m^2})(-0.5)}{2\ \mathrm{mm}} = +0.625\ \frac{\mu\mathrm{C/m^2}}{\mathrm{mm}} = +0.625\ \mathrm{mC/m^3}.
$$

$P_x$ is linear, so $\rho_b$ is the same at every point of the slab, $x_1$ included. It is positive because $P_x$ *decreases* with $x$ (the dipoles get weaker to the right, so their positive ends are not fully cancelled).

**$\rho_b(x_1) = 0.625\ \mathrm{mC/m^3}$.**

### (b) Bound surface charge on each face

First the polarization at the faces: $P_x(0) = P_0 = 2.5\ \mu\mathrm{C/m^2}$ and $P_x(d) = P_0(1+\alpha) = 2.5\times0.5 = 1.25\ \mu\mathrm{C/m^2}$.

On the face $x = 0$ the outward normal is $\hat n = -\hat x$:

$$
\rho_{sb}(0) = \mathbf{P}\cdot\hat n = -P_x(0) = -2.5\ \mu\mathrm{C/m^2}.
$$

On the face $x = d$ the outward normal is $\hat n = +\hat x$:

$$
\rho_{sb}(d) = +P_x(d) = +1.25\ \mu\mathrm{C/m^2}.
$$

$\mathbf{P}$ points along $+\hat x$, so the negative ends of the dipoles pile up on the left face and the positive ends on the right face.

**$\rho_{sb}(0) = -2.5\ \mu\mathrm{C/m^2}$, $\rho_{sb}(d) = +1.25\ \mu\mathrm{C/m^2}$.**

### (c) Total bound charge

Per unit area of the faces:

- faces: $-2.5 + 1.25 = -1.25\ \mu\mathrm{C/m^2}$;
- volume: $\int_0^d\rho_b\,dx = \rho_b\,d = (0.625\ \mathrm{mC/m^3})(2\ \mathrm{mm}) = +1.25\ \mu\mathrm{C/m^2}$;
- total: $0$.

This is not luck. For any profile, $\int_0^d(-dP_x/dx)\,dx = -[P_x(d) - P_x(0)]$, exactly minus the face total $-P_x(0) + P_x(d)$. Polarization only displaces charge that was already in the neutral material, so the body stays neutral.

The other options: the faces alone give $-1.25$, and the volume alone $+1.25\ \mu\mathrm{C/m^2}$; neither is the total. The face charges here are not equal and opposite ($-2.5$ vs $+1.25$), because $P_x(0) \neq P_x(d)$. No permittivity is needed: bound charge comes from $\mathbf{P}$ alone, and an electret has no $\epsilon$ anyway.

**Zero, whatever the profile.**

### (d) The field inside

Gauss's law for $\mathbf{D}$ counts free charge only, and there is none. Nothing depends on $y$ or $z$, so

$$
\nabla\cdot\mathbf{D} = \frac{dD_x}{dx} = 0\quad\Longrightarrow\quad D_x = \text{one constant everywhere}.
$$

Far from the slab $\mathbf{E} = 0$ and $\mathbf{P} = 0$, so $D_x = \epsilon_0E_x + P_x = 0$ there, and hence everywhere, inside the slab too. Then $\epsilon_0\mathbf{E} = \mathbf{D} - \mathbf{P} = -\mathbf{P}$:

$$
E_x(x_1) = -\frac{P_x(x_1)}{\epsilon_0}, \qquad P_x(x_1) = 2.5\left(1 - 0.5\times\frac{1}{2}\right) = 1.875\ \mu\mathrm{C/m^2},
$$

$$
E_x(x_1) = -\frac{1.875\times10^{-6}\ \mathrm{C/m^2}}{8.854\times10^{-12}\ \mathrm{F/m}} = -2.118\times10^{5}\ \mathrm{V/m} = -211.8\ \mathrm{kV/m}.
$$

Check with Gauss's law for $\epsilon_0\mathbf{E}$, which counts *all* charge. Start in the field-free region on the left and integrate: $\epsilon_0E_x(x_1) = \rho_{sb}(0) + \rho_b\,x_1 = -2.5 + 0.625\times1 = -1.875\ \mu\mathrm{C/m^2}$. Same answer.

$\mathbf{E}$ points opposite to $\mathbf{P}$, and it is not zero even though $\mathbf{D}$ is.

**$E_x(x_1) = -211.8\ \mathrm{kV/m}$.**

### (e) The statements

True (7 of 14):

- **1. $D_x$ is one constant.** $\nabla\cdot\mathbf{D} = \rho_f = 0$ with $\mathbf{D}$ depending on $x$ only; the constant is 0, as in (d).
- **2. Bound charge sources $\mathbf{E}$.** $\mathbf{E}$ counts all charge; $\mathbf{D}$ counts free charge only.
- **3. Uniform $\mathbf{P}$ has $\rho_b = 0$.** $\nabla\cdot\mathbf{P} = 0$ for constant $\mathbf{P}$; only $\mathbf{P}\cdot\hat n$ on the surfaces remains.
- **4. $\rho_b \lt 0$ where $P_x$ increases.** $\rho_b = -dP_x/dx$. (Here $P_x$ decreases, so $\rho_b \gt 0$, consistent.)
- **5. $\mathbf{D} = \epsilon_0\mathbf{E} + \mathbf{P}$ always.** It is the definition of $\mathbf{D}$; $\mathbf{D} = \epsilon\mathbf{E}$ is the extra, linear-medium assumption.
- **6. The pillbox at $x = d$.** $\epsilon_0[E_x(d^+) - E_x(d^-)] = \epsilon_0[0 - (-P_x(d)/\epsilon_0)] = P_x(d) = \rho_{sb}(d)$.
- **13. $\rho_b$ the same everywhere in this slab.** $P_x$ is linear, so its slope is constant. (Variant-dependent: false for the quadratic profiles.)

False (7 of 14):

- **7. $\mathbf{E} = 0$ inside.** Bound charge makes a real field: $\mathbf{E} = -\mathbf{P}/\epsilon_0$.
- **8. $\mathbf{D} = \epsilon\mathbf{E}$ inside.** Here $\mathbf{D} = 0$ while $\mathbf{E} \neq 0$; no positive $\epsilon$ does that. An electret is not a linear medium.
- **9. $\mathbf{D} = 0$ forces $\mathbf{P} = 0$.** $\mathbf{D} = 0$ only means $\epsilon_0\mathbf{E} = -\mathbf{P}$; this slab has $\mathbf{D} = 0$ and $\mathbf{P} \neq 0$.
- **10. $E_x$ constant everywhere.** $\epsilon_0\,dE_x/dx = \rho_b \neq 0$ inside, and $E_x$ jumps at the charged faces.
- **11. $\mathbf{E} \neq 0$ outside.** $\mathbf{D} = 0$ and $\mathbf{P} = 0$ outside give $\mathbf{E} = 0$: the neutral slab's charge layers cancel there.
- **12. Face charges add to zero.** $-2.5 + 1.25 = -1.25\ \mu\mathrm{C/m^2} \neq 0$; the volume charge supplies the opposite amount.
- **14. Face $x = 0$ uncharged.** $\rho_{sb}(0) = -P_x(0) = -2.5\ \mu\mathrm{C/m^2}$. (Variant-dependent: true for the profile $P_0(x/d)^2$.)

**Select 1, 2, 3, 4, 5, 6, 13** (of whichever five are shown, tick exactly those).

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\rho_b(x_1)$ | $0.625\ \mathrm{mC/m^3}$ |
| (b) | $\rho_{sb}$ at $x = 0$ | $-2.5\ \mu\mathrm{C/m^2}$ |
| (b) | $\rho_{sb}$ at $x = d$ | $1.25\ \mu\mathrm{C/m^2}$ |
| (c) | total bound charge | zero, whatever the profile |
| (d) | $E_x(x_1)$ | $-211.8\ \mathrm{kV/m}$ |
| (e) | true statements | 1, 2, 3, 4, 5, 6, 13 |

## Traps

> [!trap] What this question is built to catch
> - **$+P_x$ on both faces.** The sign comes from the *outward* normal, not from the $x$ axis: the face $x = 0$ gets $-P_x(0)$.
> - **Forgetting the minus in $\rho_b = -\nabla\cdot\mathbf{P}$.** A decreasing $P_x$ leaves *positive* volume charge.
> - **Counting only the faces (or only the volume)** for the total. Both together give zero.
> - **"No free charge, so $\mathbf{E} = 0$."** No free charge makes $\mathbf{D} = 0$ here; $\mathbf{E} = -\mathbf{P}/\epsilon_0$ is not zero.
> - **Reaching for $\epsilon$.** An electret's $\mathbf{P}$ is frozen in; $\mathbf{D} = \epsilon\mathbf{E}$ does not apply. Use the definition $\mathbf{D} = \epsilon_0\mathbf{E} + \mathbf{P}$.
> - **Units.** $(\mu\mathrm{C/m^2})/\mathrm{mm} = \mathrm{mC/m^3}$; convert $P$ to $\mathrm{C/m^2}$ before dividing by $\epsilon_0$.

## How the variants differ

`server.py` draws one of three profiles, with $P_0 \in \pm\{0.5, 0.8, 1.2, 1.5, 2, 2.5, 3\}\ \mu\mathrm{C/m^2}$, $d \in \{1, 2, 2.5, 4, 5\}$ mm and $x_1 = fd$ with $f \in \{0.2, 0.25, 0.4, 0.5, 0.6, 0.75, 0.8\}$:

- **Linear** (this variant): $P_x = P_0(1 + \alpha x/d)$ with $\alpha \in \{-0.5, 0.5, 1, 1.5, 2\}$. $\rho_b = -P_0\alpha/d$, uniform. Faces $-P_0$ and $+P_0(1+\alpha)$.
- **Quadratic, growing:** $P_x = P_0(x/d)^2$. $\rho_b = -2P_0x_1/d^2$, varies with $x$. Face $x = 0$ carries **nothing** ($P_x(0) = 0$); face $x = d$ carries $+P_0$.
- **Quadratic, falling:** $P_x = P_0[1 - (x/d)^2]$. $\rho_b = +2P_0x_1/d^2$. Face $x = 0$ carries $-P_0$; face $x = d$ carries **nothing**.

In every case the total is zero and $E_x(x_1) = -P_x(x_1)/\epsilon_0$. Statements 13 (uniform $\rho_b$) and 14 (face $x = 0$ uncharged) change truth with the profile; the rest never do. The order of the options in (c) is shuffled.

## Related

- [[1-electrostatics/08-conductors-dielectrics-and-polarization#3-dielectrics-bound-charge-and-polarization|Lecture 8 §3: bound charge and polarization]]
- [[1-electrostatics/08-conductors-dielectrics-and-polarization#4-the-displacement-field-d-and-gausss-law-in-matter|Lecture 8 §4: the displacement field D]]
- [[1-electrostatics/09-static-fields-in-dielectric-media#1-the-rules|Lecture 9 §1: the rules for dielectric problems]]
- [[concepts/polarization|Polarization P and bound charge]] · [[concepts/electric-flux-density|Electric flux density D]] · [[concepts/permittivity|Permittivity]]
- [[practice/08-conductors-dielectrics-and-polarization|Practice set 8]], especially [[practice/08-conductors-dielectrics-and-polarization#811-electret-rod-in-a-grounded-tube|8.11 Electret rod in a grounded tube]] and [[practice/08-conductors-dielectrics-and-polarization#87-a-radially-polarized-ball|8.7 A radially polarized ball]]
- [[exams/midterm-1#problem-types-and-traps|Midterm 1: problem types and traps]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
