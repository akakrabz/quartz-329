---
title: "Magnetic boundary conditions at current sheets"
description: "Worked variant (seed 1928) of the PrairieLearn question `magnetic-boundary-conditions`: H on the far side of a current sheet, the surface current from the fields on both sides, which boundary conditions are true, and which integral law gives which condition."
tags: [prairielearn, worked-variant, boundary-conditions, magnetostatics]
aliases: ["magnetic-boundary-conditions"]
---

This is the PrairieLearn question `electrostatics/magnetic-boundary-conditions`, the Lecture 6 zone of **Practice 1 · Concept checks, Lectures 1–11**. It draws on [[1-electrostatics/06-circulation-and-boundary-conditions|Lecture 6]] (the four boundary conditions and the $\hat n$ convention) and on [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential|Lecture 13]] for the field of a current sheet, which gives a second way to see part (a). This page solves one variant (seed 1928). The variants on [pl.vops.ch](https://pl.vops.ch) have other currents and fields; in (a) the known field is sometimes the one above the sheet and sometimes the one below, in (b) the plane is $x = 0$ or $y = 0$, and (c) shows a different five of its twelve statements.

## The variant (seed 1928)

All fields in this question are static. At an interface, the two sides are called medium 1 and medium 2, and the unit normal $\hat n$ points **from medium 2 into medium 1**. In parts (a) and (b) both sides of each interface are free space ($\mu = \mu_0$, so $\mathbf{B} = \mu_0\mathbf{H}$), and the surface current densities $\mathbf{J}_s$, in $\mathrm{A/m}$, flow in the plane of their interface.

**(a)** The plane $z = 0$ carries the surface current $\mathbf{J}_s = 2\,\hat{x} + 4\,\hat{y}\ \mathrm{A/m}$. Medium 1 is $z > 0$ and medium 2 is $z < 0$, so $\hat n = \hat z$. Just below the plane ($z = 0^-$, medium 2) the field is $\mathbf{H}_2 = -5\,\hat{x} - 8\,\hat{z}\ \mathrm{A/m}$. Find $\mathbf{H}_1$ just above the plane ($z = 0^+$): $H_{1x}$, $H_{1y}$, $H_{1z}$ in $\mathrm{A/m}$.

**(b)** A different interface: the plane $x = 0$ separates two free-space regions and carries an unknown surface current $\mathbf{J}_s$. Just on either side of it

$$
\mathbf{H}(x = 0^-) = -2\,\hat{x} + \hat{y} + 3\,\hat{z},\qquad \mathbf{H}(x = 0^+) = -2\,\hat{x} + \hat{y} + 8\,\hat{z}\quad\mathrm{A/m}.
$$

Find the two in-plane components of $\mathbf{J}_s$ (signed, along the positive coordinate axes): $J_{s,y}$ and $J_{s,z}$ in $\mathrm{A/m}$.

**(c)** The statements below are about the static boundary conditions in general, at an interface between any two media ($\hat n$ from medium 2 into medium 1). Select **all** the true ones. PrairieLearn shows **five** statements, picked at random from this pool of twelve (between one and four of the five are true), in random order:

1. Tangential $\mathbf{H}$ jumps by the surface current: $\hat n\times(\mathbf{H}_1-\mathbf{H}_2) = \mathbf{J}_s$.
2. At a current sheet, the tangential component of $\mathbf{H}$ parallel to $\mathbf{J}_s$ has the same value on both sides.
3. Tangential $\mathbf{B}$ is continuous across a current sheet in free space.
4. Normal $\mathbf{D}$ jumps by the free surface charge density: $\hat n\cdot(\mathbf{D}_1-\mathbf{D}_2) = \rho_s$.
5. The jump in tangential $\mathbf{H}$ is $\mathbf{H}_{1t}-\mathbf{H}_{2t} = \hat n\times\mathbf{J}_s$.
6. Normal $\mathbf{B}$ is continuous across every interface, including one that carries a surface current.
7. If you call the other side medium 1 but keep the same $\hat n$, the expression $\hat n\cdot(\mathbf{D}_1-\mathbf{D}_2)$ comes out as $-\rho_s$.
8. A surface current density $\mathbf{J}_s$ is measured in $\mathrm{A/m^2}$, like a volume current density.
9. Tangential $\mathbf{E}$ is continuous across every interface, charged or not.
10. Normal $\mathbf{E}$ is continuous across a sheet of free surface charge in vacuum.
11. Normal $\mathbf{H}$ jumps by $\lvert\mathbf{J}_s\rvert$ at a current sheet in free space.
12. Tangential $\mathbf{D}$ is continuous across every interface.

**(d)** At an interface between any two media, each integral law below is applied to the shape named, which is then shrunk onto the interface. Match each law to the boundary condition it produces. (Some conditions in the list are not produced by any of the four.) PrairieLearn may list the four laws in another order.

Laws:

- L1. $\oint\mathbf{B}\cdot d\mathbf{S} = 0$, applied to a flat pillbox straddling the interface
- L2. Ampère's law $\oint\mathbf{H}\cdot d\mathbf{l} = I_{\text{enc}}$, applied to a thin rectangular loop straddling the interface
- L3. Gauss's law $\oint\mathbf{D}\cdot d\mathbf{S} = Q_{\text{enc}}$, applied to a flat pillbox straddling the interface
- L4. $\oint\mathbf{E}\cdot d\mathbf{l} = 0$, applied to a thin rectangular loop straddling the interface

Conditions:

- (A) $\hat n\cdot(\mathbf{E}_1-\mathbf{E}_2) = 0$ (normal $\mathbf{E}$ is continuous)
- (B) $\hat n\times(\mathbf{D}_1-\mathbf{D}_2) = 0$ (tangential $\mathbf{D}$ is continuous)
- (C) $\hat n\times(\mathbf{E}_1-\mathbf{E}_2) = 0$ (tangential $\mathbf{E}$ is continuous)
- (D) $\hat n\cdot(\mathbf{B}_1-\mathbf{B}_2) = 0$ (normal $\mathbf{B}$ is continuous)
- (E) $\hat n\cdot(\mathbf{H}_1-\mathbf{H}_2) = \lvert\mathbf{J}_s\rvert$ (normal $\mathbf{H}$ jumps by the surface current)
- (F) $\hat n\times(\mathbf{H}_1-\mathbf{H}_2) = \mathbf{J}_s$ (tangential $\mathbf{H}$ jumps by the surface current)
- (G) $\hat n\cdot(\mathbf{D}_1-\mathbf{D}_2) = \rho_s$ (normal $\mathbf{D}$ jumps by the free surface charge)

Try it on paper before reading on.

## The plan

> [!recipe] Route
> 1. Draw the plane and $\hat n$, pointing into the side called medium 1. Split every field into its normal component and its in-plane part.
> 2. Normal part: $\hat n\cdot(\mathbf{B}_1-\mathbf{B}_2) = 0$ with $\mathbf{B} = \mu_0\mathbf{H}$ on both sides, so normal $\mathbf{H}$ is simply copied across.
> 3. In-plane part: cross $\hat n\times(\mathbf{H}_1-\mathbf{H}_2) = \mathbf{J}_s$ with $\hat n$ to get $\mathbf{H}_{1t}-\mathbf{H}_{2t} = \mathbf{J}_s\times\hat n$. Write the cross product out in components.
> 4. Going backwards (fields known, $\mathbf{J}_s$ asked): $\mathbf{J}_s = \hat n\times(\mathbf{H}_1-\mathbf{H}_2)$ directly.
> 5. For (c) and (d): flux laws on a pillbox give *normal* conditions; circulation laws on a thin loop give *tangential* ones.

## Solution

### (a) The field above the sheet

**Normal part.** The normal here is $\hat z$. Normal $\mathbf{B}$ is continuous, and both sides are free space, so $B_z = \mu_0H_z$ on both sides and $H_z$ is the same above and below:

$$
H_{1z} = H_{2z} = -8\ \mathrm{A/m}.
$$

**In-plane part.** Start from $\hat n\times(\mathbf{H}_1-\mathbf{H}_2) = \mathbf{J}_s$ and cross both sides with $\hat n$ from the right. For an in-plane vector $\mathbf{v}$, $(\hat n\times\mathbf{v})\times\hat n = \mathbf{v}$, so

$$
\mathbf{H}_{1t}-\mathbf{H}_{2t} = \mathbf{J}_s\times\hat n = (2\,\hat x + 4\,\hat y)\times\hat z.
$$

Work it out term by term with $\hat x\times\hat z = -\hat y$ and $\hat y\times\hat z = \hat x$:

$$
\mathbf{J}_s\times\hat z = 2(-\hat y) + 4\,\hat x = 4\,\hat x - 2\,\hat y\ \mathrm{A/m}.
$$

Medium 1 is the unknown side, so add the jump to the known field below:

$$
\mathbf{H}_{1t} = \mathbf{H}_{2t} + (4\,\hat x - 2\,\hat y) = (-5\,\hat x) + (4\,\hat x - 2\,\hat y) = -\hat x - 2\,\hat y\ \mathrm{A/m}.
$$

Altogether $\mathbf{H}_1 = -\hat x - 2\,\hat y - 8\,\hat z$ A/m.

**Check.** $\hat z\times(\mathbf{H}_1-\mathbf{H}_2) = \hat z\times(4\,\hat x - 2\,\hat y) = 4\,\hat y + 2\,\hat x = \mathbf{J}_s$. Also, the jump $4\,\hat x - 2\,\hat y$ is perpendicular to $\mathbf{J}_s = 2\,\hat x + 4\,\hat y$ (their dot product is $8 - 8 = 0$): only the in-plane component *across* the current jumps, by $\lvert\mathbf{J}_s\rvert = \sqrt{20}$ A/m.

**A second way to see it (Lecture 13).** The sheet on its own makes $\mathbf{H} = \tfrac12\mathbf{J}_s\times\hat n$ on each side, with $\hat n$ pointing from the sheet toward the field point: $2\,\hat x - \hat y$ above and $-2\,\hat x + \hat y$ below. Everything else (the other sources) is smooth and the same on both sides. The difference across the sheet is therefore $4\,\hat x - 2\,\hat y$, as above.

**$H_{1x} = -1\ \mathrm{A/m}$, $H_{1y} = -2\ \mathrm{A/m}$, $H_{1z} = -8\ \mathrm{A/m}$.**

### (b) The surface current from the fields

The plane is $x = 0$, so the normal component is $H_x$, and it is $-2$ A/m on both sides, as normal-$\mathbf{B}$ continuity requires. That is a good sign the data are consistent.

Call $x > 0$ medium 1. Then $\hat n = \hat x$ (from medium 2 into medium 1), and

$$
\mathbf{H}_1 - \mathbf{H}_2 = (-2\,\hat x + \hat y + 8\,\hat z) - (-2\,\hat x + \hat y + 3\,\hat z) = 5\,\hat z\ \mathrm{A/m}.
$$

Run the tangential condition directly:

$$
\mathbf{J}_s = \hat n\times(\mathbf{H}_1-\mathbf{H}_2) = \hat x\times5\,\hat z = -5\,\hat y\ \mathrm{A/m},
$$

using $\hat x\times\hat z = -\hat y$. If you call $x < 0$ medium 1 instead, both $\hat n$ and $\mathbf{H}_1-\mathbf{H}_2$ flip, and $\mathbf{J}_s$ comes out the same. The $\hat y$ component of $\mathbf{H}$ did not change across the plane, which is why $J_{s,z} = 0$: the component of $\mathbf{H}$ along $\hat z$ jumped, so the current flows along $\hat y$, across it.

**$J_{s,y} = -5\ \mathrm{A/m}$, $J_{s,z} = 0\ \mathrm{A/m}$.**

### (c) Which statements are true

1. **Tangential $\mathbf{H}$ jumps by $\mathbf{J}_s$ — true.** Ampère's law on a thin loop: the long edges give the jump in $H_t$, and the current threading the loop is $J_s$ times its length.
2. **The component of $\mathbf{H}$ along $\mathbf{J}_s$ is the same on both sides — true.** The jump $\mathbf{J}_s\times\hat n$ is perpendicular to $\mathbf{J}_s$. Part (a) shows it.
3. **Tangential $\mathbf{B}$ continuous at a current sheet in free space — false.** $\mathbf{B}_t = \mu_0\mathbf{H}_t$, and $\mathbf{H}_t$ jumps.
4. **Normal $\mathbf{D}$ jumps by $\rho_s$ — true.** Gauss's law on a flat pillbox: only the caps carry flux, and the enclosed charge is $\rho_s$ times the cap area.
5. **$\mathbf{H}_{1t}-\mathbf{H}_{2t} = \hat n\times\mathbf{J}_s$ — false.** Crossing with $\hat n$ gives $\mathbf{J}_s\times\hat n$; the reversed order flips the sign.
6. **Normal $\mathbf{B}$ continuous everywhere, even with a surface current — true.** $\oint\mathbf{B}\cdot d\mathbf{S} = 0$ on a pillbox; a surface current changes nothing.
7. **Relabelling the sides but keeping $\hat n$ gives $-\rho_s$ — true.** Swapping the labels reverses $\mathbf{D}_1-\mathbf{D}_2$. Only swapping labels and $\hat n$ together leaves the result unchanged.
8. **$\mathbf{J}_s$ in $\mathrm{A/m^2}$ — false.** Surface current is current per unit width, $\mathrm{A/m}$, the same units as $\mathbf{H}$.
9. **Tangential $\mathbf{E}$ continuous across every interface — true.** A thin loop straddling the interface has zero circulation, and only its long edges contribute.
10. **Normal $\mathbf{E}$ continuous across a charged sheet in vacuum — false.** It jumps by $\rho_s/\epsilon_0$; a lone charged sheet's field points away from it on both sides.
11. **Normal $\mathbf{H}$ jumps by $\lvert\mathbf{J}_s\rvert$ — false.** Normal $\mathbf{B}$ is continuous and $\mathbf{B} = \mu_0\mathbf{H}$ on both sides, so normal $\mathbf{H}$ is continuous.
12. **Tangential $\mathbf{D}$ continuous everywhere — false.** Tangential $\mathbf{E}$ is; $\mathbf{D}_t = \epsilon\mathbf{E}_t$ jumps wherever $\epsilon$ does.

**True: 1, 2, 4, 6, 7, 9. False: 3, 5, 8, 10, 11, 12.** Tick the true ones among the five you are shown.

### (d) Which law gives which condition

A pillbox shrunk flat keeps only the flux through its two caps, so a flux law constrains a **normal** component. A thin loop shrunk flat keeps only its two long edges, so a circulation law constrains a **tangential** component.

- L1, $\oint\mathbf{B}\cdot d\mathbf{S} = 0$ on a pillbox → **(D)** normal $\mathbf{B}$ continuous.
- L2, Ampère on a thin loop → **(F)** $\hat n\times(\mathbf{H}_1-\mathbf{H}_2) = \mathbf{J}_s$.
- L3, Gauss on a pillbox → **(G)** $\hat n\cdot(\mathbf{D}_1-\mathbf{D}_2) = \rho_s$.
- L4, $\oint\mathbf{E}\cdot d\mathbf{l} = 0$ on a thin loop → **(C)** tangential $\mathbf{E}$ continuous.

The other three are not boundary conditions: normal $\mathbf{E}$ (A) jumps at a charged sheet, tangential $\mathbf{D}$ (B) jumps where $\epsilon$ changes, and normal $\mathbf{H}$ (E) does not jump at a current sheet in free space.

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $H_{1x}$ | $-1\ \mathrm{A/m}$ |
| (a) | $H_{1y}$ | $-2\ \mathrm{A/m}$ |
| (a) | $H_{1z}$ | $-8\ \mathrm{A/m}$ |
| (b) | $J_{s,y}$ | $-5\ \mathrm{A/m}$ |
| (b) | $J_{s,z}$ | $0\ \mathrm{A/m}$ |
| (c) | true statements in the pool | 1, 2, 4, 6, 7, 9 |
| (d) | matching | Gauss for $\mathbf{D}$ → normal $\mathbf{D}$ jumps by $\rho_s$; $\oint\mathbf{B}\cdot d\mathbf{S}$ → normal $\mathbf{B}$ continuous; $\oint\mathbf{E}\cdot d\mathbf{l}$ → tangential $\mathbf{E}$ continuous; Ampère → tangential $\mathbf{H}$ jumps by $\mathbf{J}_s$ |

## Traps

> [!trap] What this question is built to catch
> - **$\hat n\times\mathbf{J}_s$ instead of $\mathbf{J}_s\times\hat n$** for the jump. The order matters: the wrong one flips the sign of the whole in-plane jump.
> - **Adding the jump on the wrong side.** $\mathbf{H}_{1t} = \mathbf{H}_{2t} + \mathbf{J}_s\times\hat n$; if the field above is given, subtract instead.
> - **Letting the normal component jump.** With $\mu_0$ on both sides, $H_n$ is copied straight across.
> - **Cross products done in your head.** Write $\hat x\times\hat z = -\hat y$ and the rest out every time.
> - **$\hat n$ pointing the wrong way in (b).** $\hat n$ points into whichever side you call medium 1; either choice works if $\hat n$ and $\mathbf{H}_1-\mathbf{H}_2$ are chosen together.
> - **Mixing up which law gives which condition:** pillbox → normal, loop → tangential.

## How the variants differ

- **(a)** The plane is always $z = 0$ with $\hat n = \hat z$. $\mathbf{J}_s$ has whole-number components from $-6$ to $6$ (both in-plane components nonzero 70% of the time, otherwise one of them zero). The known field is given above or below the sheet with equal chance: if $\mathbf{H}_1$ is given, the answer is $\mathbf{H}_{2t} = \mathbf{H}_{1t} - \mathbf{J}_s\times\hat z$. The normal component is never zero and is always copied across.
- **(b)** The plane is $x = 0$ or $y = 0$, with the two fields listed in either order. The method is the same: $\mathbf{J}_s = \hat n\times(\mathbf{H}_1-\mathbf{H}_2)$. For $y = 0$, $\hat n = \hat y$ and the in-plane axes are $x$ and $z$; use $\hat y\times\hat x = -\hat z$ and $\hat y\times\hat z = \hat x$. One of the two answers is $0$ about 30% of the time, as here.
- **(c)** Five statements from the same twelve; the verdicts above never change.
- **(d)** The same four laws and seven conditions every time, shuffled.

## Related

- [[1-electrostatics/06-circulation-and-boundary-conditions#3-the-boundary-conditions-from-the-integral-laws|Lecture 6 §3: the boundary conditions from the integral laws]] · [[1-electrostatics/06-circulation-and-boundary-conditions#4-the-normal-vector-is-half-the-problem|Lecture 6 §4: the normal vector]]
- [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential#1-the-current-sheet|Lecture 13 §1: the current sheet]] · [[3-maxwell-and-waves/16-charge-conservation-displacement-current-and-maxwells-equations#4-boundary-conditions--same-for-dynamics|Lecture 16 §4: boundary conditions in dynamics]]
- [[concepts/boundary-conditions|Boundary conditions]] · [[concepts/current-sheets-and-slabs|Current sheets and slabs]] · [[problems/fields-across-a-magnetic-interface|Worked problem — Fields across a magnetic interface]]
- Practice: [[practice/06-circulation-and-boundary-conditions#61-what-is-always-continuous|6.1 What is always continuous]], [[practice/06-circulation-and-boundary-conditions#64-crossing-a-current-sheet|6.4 Crossing a current sheet]], [[practice/06-circulation-and-boundary-conditions#65-the-flipped-normal|6.5 The flipped normal]], [[practice/06-circulation-and-boundary-conditions#612-a-tilted-current-sheet|6.12 A tilted current sheet]] · [[practice/topics#boundary-conditions-and-refraction|Topic list: boundary conditions]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
