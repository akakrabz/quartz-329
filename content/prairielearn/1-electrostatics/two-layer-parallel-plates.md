---
title: "Two dielectric layers between parallel plates"
description: "Worked variant (seed 3019) of the PrairieLearn question `two-layer-parallel-plates`: from a measured field in one slab to the field in the other, the potentials, the plate charge and the capacitance per unit area of a two-layer capacitor."
tags: [prairielearn, worked-variant, electrostatics, capacitance]
aliases: ["two-layer-parallel-plates"]
---

This is the PrairieLearn question `electrostatics/two-layer-parallel-plates`, in **Practice 3 · Dielectrics and lossy capacitors (Lectures 8–10)** (zone "Layered dielectrics between plates"). It draws on [[1-electrostatics/06-circulation-and-boundary-conditions#3-the-boundary-conditions-from-the-integral-laws|Lecture 6 §3]] (normal $\mathbf{D}$ across an interface, $\rho_s = \hat n\cdot\mathbf{D}$ at a conductor), [[1-electrostatics/09-static-fields-in-dielectric-media#3-laplaces-equation-layer-by-layer|Lecture 9 §3]] (two layers between plates, HW4 #1 and #3) and [[1-electrostatics/10-capacitance-and-conductance#4-layered-dielectrics-series-and-parallel|Lecture 10 §4]] (layers in series). This page solves one variant, seed 3019. The variants on [pl.vops.ch](https://pl.vops.ch) have different permittivities, slab thicknesses and measured field; the field always points down and the method never changes.

## The variant (seed 3019)

Two infinite, parallel, perfectly conducting plates sit at $z = 0$ (grounded, $V = 0$) and at $z = z_0 = 4\ \mathrm{m}$ (held at $V = V_p$). The gap is filled with two slabs of perfect dielectric:

$$
\epsilon_1 = 3\,\epsilon_0\ \ (0 \lt z \lt d),\qquad \epsilon_2 = 4\,\epsilon_0\ \ (d \lt z \lt z_0),\qquad d = 1\ \mathrm{m}.
$$

The field in the lower slab is measured to be $\mathbf{E}_1 = -4\,\hat{z}\ \mathrm{V/m}$. There is no free charge on the dielectric interface. Where a quantity is marked "$/\epsilon_0$", enter the coefficient of $\epsilon_0$ (e.g. `12` for $12\,\epsilon_0\ \mathrm{C/m^2}$). Use $\epsilon_0 = 8.854\times10^{-12}\ \mathrm{F/m}$ where a physical value is required.

**(a)** The field in the upper slab: $E_{2z} =$ ___ V/m.

**(b)** The potential on the dielectric interface: $V(d) =$ ___ V.

**(c)** The potential of the top plate: $V_p =$ ___ V.

**(d)** The surface charge density on the top plate (at $z = z_0$): $\rho_s(z_0)/\epsilon_0 =$ ___.

**(e)** The capacitance per unit plate area of the structure (fringing neglected): $C/A =$ ___ pF/m².

Try it yourself before reading on.

## The plan

> [!recipe] Route
> 1. **Cross the interface with $\mathbf{D}$.** The field is normal to the interface and there is no free charge on it, so $D_z$ is continuous: $\epsilon_1E_{1z} = \epsilon_2E_{2z}$.
> 2. **Potentials by integration from the grounded plate:** $V(z) = -\int_0^zE_z\,dz'$, piecewise linear, continuous at $z = d$.
> 3. **Plate charge** from $\rho_s = \hat n\cdot\mathbf{D}$ with $\hat n$ out of the conductor into the gap ($-\hat z$ on the top plate).
> 4. **Capacitance** $C/A = \rho_s(z_0)/V_p$; check with the series formula $\epsilon_0/(d/\epsilon_{r1} + (z_0-d)/\epsilon_{r2})$.

## Solution

<figure class="ece-fig">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 290" width="640" height="290" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:13px"><defs><marker id="tlah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><rect x="110.0" y="30" width="107.5" height="215" fill="var(--accent)" fill-opacity="0.08"/><rect x="217.5" y="30" width="322.5" height="215" fill="var(--accent2)" fill-opacity="0.10"/><text x="163.8" y="22" text-anchor="middle" fill="currentColor">ε₁ = 3ε₀</text><text x="378.8" y="22" text-anchor="middle" fill="currentColor">ε₂ = 4ε₀</text><line x1="110.0" y1="30" x2="110.0" y2="250" stroke="currentColor" stroke-width="5"/><line x1="540.0" y1="30" x2="540.0" y2="250" stroke="currentColor" stroke-width="5"/><line x1="217.5" y1="30" x2="217.5" y2="250" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="4 4"/><line x1="50" y1="225" x2="615" y2="225" stroke="currentColor" stroke-width="1.2" marker-end="url(#tlah)"/><text x="620" y="229" fill="currentColor" font-style="italic">z</text><path d="M110.0,225 L217.5,174.2 L540.0,60.0" fill="none" stroke="var(--accent)" stroke-width="2.6" stroke-linejoin="round"/><circle cx="217.5" cy="174.2" r="4" fill="var(--accent)"/><text x="225.5" y="192.2" fill="var(--accent)">V(d) = 4 V</text><text x="532.0" y="52.0" text-anchor="end" fill="var(--accent)">Vₚ = 13 V</text><line x1="190.6" y1="70" x2="136.9" y2="70" stroke="var(--accent2)" stroke-width="2" marker-end="url(#tlah)"/><text x="163.8" y="62" text-anchor="middle" fill="currentColor">E₁ = −4 ẑ</text><line x1="427.1" y1="70" x2="330.4" y2="70" stroke="var(--accent2)" stroke-width="2" marker-end="url(#tlah)"/><text x="378.8" y="62" text-anchor="middle" fill="currentColor">E₂ = −3 ẑ V/m</text><text x="102.0" y="120" text-anchor="end" fill="currentColor">V = 0</text><text x="102.0" y="138" text-anchor="end" fill="currentColor">ρ_s = −12ε₀</text><text x="548.0" y="120" text-anchor="start" fill="currentColor">V = Vₚ</text><text x="548.0" y="138" text-anchor="start" fill="currentColor">ρ_s = 12ε₀</text><text x="110.0" y="276" text-anchor="middle" fill="currentColor">z = 0</text><text x="217.5" y="276" text-anchor="middle" fill="currentColor">d = 1 m</text><text x="540.0" y="276" text-anchor="middle" fill="currentColor">z₀ = 4 m</text></svg>
<figcaption><strong>This variant's two slabs.</strong> D_z is the same in both layers, so the field is weaker in the higher-ε layer and V(z) is steeper in the lower one. Both fields point down (−ẑ), from the high top plate to the grounded bottom plate; the plate charges are equal and opposite (coefficients of ε₀, in C/m²).</figcaption>
</figure>

### (a) The field in the upper slab

Normal $\mathbf{D}$ is continuous across an interface that carries no free charge. Here $\mathbf{E}$ has only a $z$-component, which is normal to the interface, so

$$
D_z = \epsilon_1E_{1z} = 3\epsilon_0(-4\ \mathrm{V/m}) = -12\,\epsilon_0\ \mathrm{C/m^2}\quad\text{in both slabs},
$$

$$
E_{2z} = \frac{D_z}{\epsilon_2} = \frac{\epsilon_1}{\epsilon_2}\,E_{1z} = \frac{3}{4}\times(-4) = -3\ \mathrm{V/m}.
$$

The field is weaker in the slab with the higher permittivity. (Tangential $\mathbf{E}$ is zero on both sides, so that condition holds trivially.)

**$E_{2z} = -3\ \mathrm{V/m}$.**

### (b) The potential of the interface

Start at the grounded plate and integrate up through the lower slab, where $E_z = -4$ V/m is constant:

$$
V(d) = V(0) - \int_0^dE_{1z}\,dz = 0 - (-4\ \mathrm{V/m})(1\ \mathrm{m}) = 4\ \mathrm{V}.
$$

Moving against the field (up, while $\mathbf{E}$ points down), the potential rises.

**$V(d) = 4\ \mathrm{V}$.**

### (c) The potential of the top plate

Continue through the upper slab, $3\ \mathrm{m}$ thick, with $E_z = -3$ V/m:

$$
V_p = V(d) - E_{2z}\,(z_0 - d) = 4 - (-3)(3) = 4 + 9 = 13\ \mathrm{V}.
$$

The field points along $-\hat z$, from the high-potential top plate to the grounded bottom one, as it should.

**$V_p = 13\ \mathrm{V}$.**

### (d) The charge on the top plate

At a conductor, $\rho_s = \hat n\cdot\mathbf{D}$ with $\hat n$ pointing out of the metal into the gap. For the top plate that is $\hat n = -\hat z$:

$$
\rho_s(z_0) = -D_{2z} = -\epsilon_2E_{2z} = -4\epsilon_0(-3) = +12\,\epsilon_0\ \mathrm{C/m^2}.
$$

Positive, as expected for the plate at the higher potential. The bottom plate ($\hat n = +\hat z$) carries $+D_{1z} = -12\,\epsilon_0$: equal and opposite, because $D_z$ is the same in both slabs.

**$\rho_s(z_0)/\epsilon_0 = 12$.**

### (e) Capacitance per unit area

A plate area $A$ holds charge $Q = \rho_s(z_0)A$ at voltage $V_p$, so

$$
\frac{C}{A} = \frac{\rho_s(z_0)}{V_p} = \frac{12\,\epsilon_0}{13\ \mathrm{V}} = \frac{12}{13}\times8.854\times10^{-12}\ \mathrm{F/m^2} = 8.173\times10^{-12}\ \mathrm{F/m^2}.
$$

Check with the series formula. The field crosses the two slabs one after the other, so they share $D$ and act as capacitors in series:

$$
\frac{C}{A} = \frac{\epsilon_0}{d/\epsilon_{r1} + (z_0-d)/\epsilon_{r2}} = \frac{\epsilon_0}{(1/3 + 3/4)\ \mathrm{m}} = \frac{\epsilon_0}{(13/12)\ \mathrm{m}} = \frac{12}{13}\,\epsilon_0\ \mathrm{F/m^2}.
$$

Same result. Note that the capacitance does not depend on the measured field: the field only sets the voltage and the charge, and their ratio is pure geometry.

**$C/A = 8.173\ \mathrm{pF/m^2}$.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $E_{2z}$ | $-3\ \mathrm{V/m}$ |
| (b) | $V(d)$ | $4\ \mathrm{V}$ |
| (c) | $V_p$ | $13\ \mathrm{V}$ |
| (d) | $\rho_s(z_0)/\epsilon_0$ | $12$ |
| (e) | $C/A$ | $8.173\ \mathrm{pF/m^2}$ |

## Traps

> [!trap] What this question is built to catch
> - **Making $E$ continuous instead of $D$.** Across a charge-free interface it is *normal $\mathbf{D}$* that is continuous; the normal $\mathbf{E}$ jumps by $\epsilon_1/\epsilon_2$.
> - **Inverting the ratio.** $E_{2z} = (\epsilon_1/\epsilon_2)E_{1z}$: the field is *smaller* in the higher-$\epsilon$ slab. $(4/3)(-4)$ is the slip.
> - **Sign of the potential.** $V(z) = -\int_0^zE_z\,dz'$; with $E_z \lt 0$ the potential *rises* with $z$. Dropping the minus gives $V(d) = -4$ V.
> - **The normal on the top plate.** $\hat n = -\hat z$ out of the top conductor, so $\rho_s(z_0) = -D_{2z}$. Using $+D_{2z}$ gives $-12$.
> - **Units in (e).** The box is in pF/m²: $8.173$, not $8.173\times10^{-12}$; and use $C/A = \rho_s/V_p$ with the real $\epsilon_0$, not the coefficient 12/13.

## How the variants differ

`server.py` draws two different relative permittivities from $\{1, 2, 3, 4, 5, 6, 8\}$, slab thicknesses $d$ and $z_0 - d$ from $\{1, 2, 3\}$ m, and a measured field $E_{1z} = -k\,\epsilon_{r2}/\gcd(\epsilon_{r1},\epsilon_{r2})$ V/m with $k \in \{1, 2, 3, 5\}$. That choice makes $E_{1z}$ and $E_{2z}$ whole numbers and always negative, so $V_p \gt 0$ and the top plate's charge is always positive. Every variant follows the same four steps:

$$
E_{2z} = \frac{\epsilon_{r1}}{\epsilon_{r2}}E_{1z},\quad V(d) = -E_{1z}d,\quad V_p = V(d) - E_{2z}(z_0-d),\quad \frac{\rho_s(z_0)}{\epsilon_0} = -\epsilon_{r2}E_{2z},\quad \frac{C}{A} = \frac{\epsilon_0}{d/\epsilon_{r1} + (z_0-d)/\epsilon_{r2}}.
$$

## Related

- [[1-electrostatics/09-static-fields-in-dielectric-media#3-laplaces-equation-layer-by-layer|Lecture 9 §3: Laplace's equation, layer by layer]]
- [[1-electrostatics/10-capacitance-and-conductance#4-layered-dielectrics-series-and-parallel|Lecture 10 §4: layered dielectrics, series and parallel]]
- [[1-electrostatics/06-circulation-and-boundary-conditions#3-the-boundary-conditions-from-the-integral-laws|Lecture 6 §3: the boundary conditions]]
- [[concepts/static-fields-in-dielectrics|Static fields in dielectrics]] (example: two layers between charged plates) · [[concepts/capacitance|Capacitance]] · [[concepts/boundary-conditions|Boundary conditions]]
- [[practice/10-capacitance-and-conductance#106-two-layers-between-charged-plates|10.6 Two layers between charged plates]] · [[practice/09-static-fields-in-dielectric-media#91-three-layers-between-charged-plates|9.1 Three layers between charged plates]]
- [[exams/exam-1#problem-types-and-traps|Exam 1: problem types and traps]] (type 5, layered conductors and dielectrics)
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
