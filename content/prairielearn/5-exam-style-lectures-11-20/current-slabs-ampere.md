---
title: "Two current slabs and a sheet: H everywhere by Ampère's law"
description: "Worked variant (seed 4980) of the PrairieLearn question `current-slabs-ampere`: H from two current slabs and a current sheet by superposition, the field's symmetry, its shape across a slab, and the effect of removing the sheet."
tags: [prairielearn, worked-variant, magnetostatics, exam-2]
aliases: ["current-slabs-ampere"]
---

This is the PrairieLearn question `magnetostatics/current-slabs-ampere`. It appears in **Practice 6 · Exam-style problems, Lectures 11–19** and **Practice 9 · Final review**. It is also in the "Ampère's law and the vector potential" pool of **Practice Exam 1 · Practice exam, Lectures 11–19** and in the "Lectures 11–20" pool of **Practice Exam 3 · Final practice exam**. It draws on [[2-magnetostatics/12-magnetic-force-biot-savart-and-amperes-law#4-ampères-law-the-circulation-of-b|Lecture 12 §4]] (Ampère's law) and on [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential#1-the-current-sheet|Lecture 13 §1]] and [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential#2-the-current-slab|§2]] (the sheet and the slab). This page solves one variant, seed 4980. The variants on [pl.vops.ch](https://pl.vops.ch) have different numbers, and the geometry can turn: the current may run along $x$, $y$ or $z$ with the slabs stacked along another axis, so $\mathbf{H}$ lies along the third axis with a sign you must work out again. Part (c) may ask about the other slab. Part (d) may reverse the sheet instead of removing it, at any of the five points.

## The variant (seed 4980)

Two infinite slabs in free space carry steady, uniform volume currents along the $z$ axis. Both slabs are unbounded in $z$ and $x$. Their thicknesses lie along $y$ (positions in millimetres):

$$
\mathbf{J} = \begin{cases} J_1\,\hat{z}, & -6 \lt y \lt -2\ \mathrm{mm},\\ J_2\,\hat{z}, & 2 \lt y \lt 4\ \mathrm{mm},\\ \mathbf{0}, & \text{elsewhere},\end{cases}\qquad J_1 = -4\ \mathrm{kA/m^2},\quad J_2 = -2\ \mathrm{kA/m^2}.
$$

In addition, the plane $y = 0$, midway between the slabs, carries the surface current $\mathbf{J}_s = -4\,\hat{z}\ \mathrm{A/m}$.

Five field points lie on the $y$ axis: $P_1$: $y = -8$ mm, $P_2$: $y = -5$ mm, $P_3$: $y = -1$ mm, $P_4$: $y = 2.5$ mm, $P_5$: $y = 5$ mm. Give every field value as the signed $x$-component of $\mathbf{H}$ in A/m: positive means along $+\hat{x}$.

<figure class="ece-fig">
<svg viewBox="0 0 400 96" width="400" style="max-width:100%;height:auto" role="img" aria-label="To-scale layout of the two slabs, the sheet and the five points along the y axis"> <rect x="84.0" y="16" width="85.3" height="40" fill="currentColor" fill-opacity="0.15" stroke="currentColor"/> <rect x="254.7" y="16" width="42.7" height="40" fill="currentColor" fill-opacity="0.15" stroke="currentColor"/> <line x1="212.0" y1="6" x2="212.0" y2="56" stroke="currentColor" stroke-width="2" stroke-dasharray="4 3"/> <line x1="12" y1="56" x2="350" y2="56" stroke="currentColor"/> <polygon points="358,56 348,52 348,60" fill="currentColor"/> <text fill="currentColor" x="362" y="60" font-size="13" font-style="italic">y</text> <text fill="currentColor" x="372" y="74" font-size="10">(mm)</text> <text fill="currentColor" x="126.7" y="41" font-size="12" text-anchor="middle">J<tspan baseline-shift="sub" font-size="9">1</tspan></text> <text fill="currentColor" x="276.0" y="41" font-size="12" text-anchor="middle">J<tspan baseline-shift="sub" font-size="9">2</tspan></text> <text fill="currentColor" x="212.0" y="11" dx="4" font-size="11">J<tspan baseline-shift="sub" font-size="8">s</tspan></text> <text fill="currentColor" x="84.0" y="70" font-size="10" text-anchor="middle">-6</text> <text fill="currentColor" x="169.3" y="70" font-size="10" text-anchor="middle">-2</text> <text fill="currentColor" x="212.0" y="70" font-size="10" text-anchor="middle">0</text> <text fill="currentColor" x="254.7" y="70" font-size="10" text-anchor="middle">2</text> <text fill="currentColor" x="297.3" y="70" font-size="10" text-anchor="middle">4</text> <circle cx="41.3" cy="56" r="2.5" fill="currentColor"/><text fill="currentColor" x="41.3" y="88" font-size="10" text-anchor="middle">P<tspan baseline-shift="sub" font-size="8">1</tspan></text><circle cx="105.3" cy="56" r="2.5" fill="currentColor"/><text fill="currentColor" x="105.3" y="88" font-size="10" text-anchor="middle">P<tspan baseline-shift="sub" font-size="8">2</tspan></text><circle cx="190.7" cy="56" r="2.5" fill="currentColor"/><text fill="currentColor" x="190.7" y="88" font-size="10" text-anchor="middle">P<tspan baseline-shift="sub" font-size="8">3</tspan></text><circle cx="265.3" cy="56" r="2.5" fill="currentColor"/><text fill="currentColor" x="265.3" y="88" font-size="10" text-anchor="middle">P<tspan baseline-shift="sub" font-size="8">4</tspan></text><circle cx="318.7" cy="56" r="2.5" fill="currentColor"/><text fill="currentColor" x="318.7" y="88" font-size="10" text-anchor="middle">P<tspan baseline-shift="sub" font-size="8">5</tspan></text> </svg>
<figcaption>The variant's layout as PrairieLearn draws it (to scale along $y$): slab 1, slab 2, the sheet $J_s$ on $y = 0$ (dashed) and the five field points.</figcaption>
</figure>

**(a)** Find $H_x$ at each of the five points, with the sheet present. Five boxes: $H_x(P_1)$, …, $H_x(P_5)$, in A/m.

**(b)** Which components of $\mathbf{H}$ vanish everywhere, and why?

1. Only $H_y = 0$; $H_z$ and $H_x$ are both nonzero inside the slabs.
2. $H_y = H_x = 0$: inside the slabs the field runs along the current, $H_z \ne 0$.
3. $H_z = 0$, but $H_y \ne 0$: on each side the field points away from the slabs, the way $\mathbf{D}$ points away from a charged slab.
4. $H_z = H_y = 0$ everywhere, so only $H_x$ survives: every current filament's field circles that filament (nothing along $\hat{z}$), and two filaments placed symmetrically in $x$ about the field point cancel each other's $y$-components.

**(c)** Follow $H_x$ across slab 1 in the $+\hat{y}$ direction, from $y = -6$ mm to $y = -2$ mm. Which description is correct?

1. It varies linearly inside the slab and jumps by $8$ A/m at each face.
2. It varies linearly in $y$ with slope $dH_x/dy = 4$ A/m per mm, and it is continuous at both faces.
3. It is constant inside the slab and jumps by $16$ A/m at each face.
4. It varies linearly in $y$ with slope $dH_x/dy = -4$ A/m per mm, and it is continuous at both faces.
5. It falls off as one over the distance from the slab's centre plane.

**(d)** The slabs are left unchanged, but the sheet current is removed. Find the new $H_x$ at $P_5$ ($y = 5$ mm), in A/m.

Try it yourself before reading on.

## The plan

> [!recipe] Superpose three sources, one sign rule
> 1. **Symmetry first.** Every current points along $\hat z$ and depends only on $y$, so $\mathbf{H} = H_x(y)\,\hat x$. That is part (b), and it tells you which component to compute.
> 2. **Fix the sign once.** $\hat z\times\hat y = -\hat x$: a current along $+\hat z$ makes $H_x < 0$ on its $+y$ side and $H_x > 0$ on its $-y$ side. Every current here is along $-\hat z$, so each one makes $H_x > 0$ above it and $H_x < 0$ below it.
> 3. **Write each source alone.** Sheet: $\mathbf{H} = \tfrac12\mathbf{J}_s\times\hat n$. Slab: outside, it acts like one sheet carrying $Jw$; inside, a ramp that passes through zero on its centre plane.
> 4. **Make a table**: one column per source, one row per point. Add across each row.
> 5. **Check with a sketch** of $H_x(y)$: ramps inside the slabs, flat elsewhere, one jump of $\lvert J_s\rvert$ at the sheet, and $\pm\tfrac12$ of the total current per metre far away. For (d), only the sheet's column changes.

## Solution

### (a) $H_x$ at the five points

**Units first.** The slab currents are in kA/m² and the positions in mm. Their product is in A/m, because $10^3\ \mathrm{A/m^2}\times10^{-3}\ \mathrm{m} = 1\ \mathrm{A/m}$. So you can keep millimetres throughout and get $H$ in A/m directly.

**The sheet** ($\mathbf{J}_s = -4\,\hat z$ A/m on $y = 0$). The normal $\hat n$ points from the sheet toward the field point. For $y > 0$, $\hat n = +\hat y$:

$$
\mathbf{H} = \tfrac12(-4\,\hat z)\times\hat y = \tfrac12(-4)(-\hat x) = +2\,\hat x\ \mathrm{A/m}.
$$

For $y < 0$, $\hat n = -\hat y$ and the sign flips: $H_x = -2$ A/m. The sheet's field does not depend on the distance from the sheet.

**Slab 1** ($-6 < y < -2$ mm, so $w_1 = 4$ mm and the centre plane is $y = -4$ mm). Think of the slab as a stack of thin sheets, each carrying $J_1\,dy'$.

- *Outside*, the whole stack acts like one sheet carrying $J_1w_1 = (-4)(4) = -16$ A/m. So $H_x = +8$ A/m above the slab ($y > -2$ mm) and $H_x = -8$ A/m below it ($y < -6$ mm).
- *Inside*, at height $y$, the layers below the point push $H_x$ one way and the layers above push it the other way. Only the difference counts. The layers below carry $J_1(y + 6)$ per metre and give $-\tfrac12J_1(y + 6)$. The layers above carry $J_1(-2 - y)$ and give $+\tfrac12J_1(-2 - y)$. Adding:

$$
H_x = -J_1\,(y + 4) = 4\,(y + 4)\ \mathrm{A/m}\qquad(y\ \text{in mm}).
$$

This is zero on the centre plane, and it equals $-8$ and $+8$ at the two faces, so it joins the outside values with no jump.

**Slab 2** ($2 < y < 4$ mm, $w_2 = 2$ mm, centre plane $y = 3$ mm, $J_2w_2 = (-2)(2) = -4$ A/m). The same reasoning gives $H_x = -2$ A/m below it, $+2$ A/m above it, and inside

$$
H_x = -J_2\,(y - 3) = 2\,(y - 3)\ \mathrm{A/m}.
$$

**The table.** Only a slab that contains the point gives a position-dependent term. Every other entry is a plateau value.

| point | $y$ (mm) | slab 1 | slab 2 | sheet | $H_x$ (A/m) |
|---|---|---|---|---|---|
| $P_1$ | $-8$ | $-8$ (below) | $-2$ (below) | $-2$ | $\mathbf{-12}$ |
| $P_2$ | $-5$ | $4(-5 + 4) = -4$ | $-2$ | $-2$ | $\mathbf{-8}$ |
| $P_3$ | $-1$ | $+8$ (above) | $-2$ | $-2$ | $\mathbf{4}$ |
| $P_4$ | $2.5$ | $+8$ | $2(2.5 - 3) = -1$ | $+2$ | $\mathbf{9}$ |
| $P_5$ | $5$ | $+8$ | $+2$ (above) | $+2$ | $\mathbf{12}$ |

<figure class="ece-fig">
<svg viewBox="0 0 500 264" width="500" style="max-width:100%;height:auto" role="img" aria-label="Plot of H_x against y for seed 4980: plateau -12, ramp to 4 across slab 1, step of 4 at the sheet, ramp from 8 to 12 across slab 2"><rect x="154.1" y="25" width="94.1" height="230" fill="currentColor" fill-opacity="0.10" stroke="none"/><rect x="342.4" y="25" width="47.1" height="230" fill="currentColor" fill-opacity="0.10" stroke="none"/><line x1="295.3" y1="25" x2="295.3" y2="255" stroke="var(--muted)" stroke-dasharray="4 3"/><line x1="56" y1="234.3" x2="460" y2="234.3" stroke="var(--muted)" stroke-opacity="0.35"/><text x="50" y="238.3" font-size="11" text-anchor="end" fill="currentColor">-12</text><line x1="56" y1="202.9" x2="460" y2="202.9" stroke="var(--muted)" stroke-opacity="0.35"/><text x="50" y="206.9" font-size="11" text-anchor="end" fill="currentColor">-8</text><line x1="56" y1="171.4" x2="460" y2="171.4" stroke="var(--muted)" stroke-opacity="0.35"/><text x="50" y="175.4" font-size="11" text-anchor="end" fill="currentColor">-4</text><line x1="56" y1="108.6" x2="460" y2="108.6" stroke="var(--muted)" stroke-opacity="0.35"/><text x="50" y="112.6" font-size="11" text-anchor="end" fill="currentColor">4</text><line x1="56" y1="77.1" x2="460" y2="77.1" stroke="var(--muted)" stroke-opacity="0.35"/><text x="50" y="81.1" font-size="11" text-anchor="end" fill="currentColor">8</text><line x1="56" y1="45.7" x2="460" y2="45.7" stroke="var(--muted)" stroke-opacity="0.35"/><text x="50" y="49.7" font-size="11" text-anchor="end" fill="currentColor">12</text><line x1="60" y1="140.0" x2="468" y2="140.0" stroke="currentColor"/><polygon points="476,140.0 466,136.0 466,144.0" fill="currentColor"/><text x="476" y="158.0" font-size="12" text-anchor="end" fill="currentColor"><tspan font-style="italic">y</tspan> (mm)</text><line x1="60" y1="255" x2="60" y2="20" stroke="currentColor"/><text x="66" y="16" font-size="12" fill="currentColor">H<tspan baseline-shift="sub" font-size="9">x</tspan> (A/m)</text><text x="107.1" y="155.0" font-size="10" text-anchor="middle" fill="var(--muted)">-8</text><text x="154.1" y="155.0" font-size="10" text-anchor="middle" fill="var(--muted)">-6</text><text x="201.2" y="155.0" font-size="10" text-anchor="middle" fill="var(--muted)">-4</text><text x="248.2" y="155.0" font-size="10" text-anchor="middle" fill="var(--muted)">-2</text><text x="342.4" y="155.0" font-size="10" text-anchor="middle" fill="var(--muted)">2</text><text x="389.4" y="155.0" font-size="10" text-anchor="middle" fill="var(--muted)">4</text><text x="298.3" y="155.0" font-size="10" fill="var(--muted)">0</text><polyline points="60.0,234.3 154.1,234.3 248.2,108.6 295.3,108.6 295.3,77.1 342.4,77.1 389.4,45.7 460.0,45.7" fill="none" stroke="var(--accent)" stroke-width="2.5"/><circle cx="107.1" cy="234.3" r="3.5" fill="var(--hi)"/><text x="107.1" y="250.3" font-size="11" text-anchor="middle" fill="var(--hi)">P1: -12</text><circle cx="177.6" cy="202.9" r="3.5" fill="var(--hi)"/><text x="185.6" y="206.9" font-size="11" text-anchor="start" fill="var(--hi)">P2: -8</text><circle cx="271.8" cy="108.6" r="3.5" fill="var(--hi)"/><text x="271.8" y="100.6" font-size="11" text-anchor="middle" fill="var(--hi)">P3: 4</text><circle cx="354.1" cy="69.3" r="3.5" fill="var(--hi)"/><text x="346.1" y="65.3" font-size="11" text-anchor="end" fill="var(--hi)">P4: 9</text><circle cx="412.9" cy="45.7" r="3.5" fill="var(--hi)"/><text x="412.9" y="37.7" font-size="11" text-anchor="middle" fill="var(--hi)">P5: 12</text><text x="201.2" y="250" font-size="11" text-anchor="middle" fill="currentColor">slab 1</text><text x="365.9" y="250" font-size="11" text-anchor="middle" fill="currentColor">slab 2</text><text x="299.3" y="36" font-size="11" fill="var(--muted)">sheet</text></svg>
<figcaption>$H_x(y)$ for this variant, sheet present: flat outside the slabs, a straight ramp of slope $-J$ (in A/m per mm) inside each slab, continuous at the faces, and one step of $+4$ A/m at the sheet. The red dots are the five answers of part (a).</figcaption>
</figure>

**Check.** The total current per metre of width is $J_1w_1 + J_2w_2 + J_s = -16 - 4 - 4 = -24$ A/m. Far from everything, the arrangement looks like one sheet of $-24$ A/m, so $H_x = \mp12$ A/m below and above. $P_1$ and $P_5$ are outside all three sources and give exactly $-12$ and $+12$. At the sheet the profile steps from $4$ to $8$ A/m, a jump of $\lvert J_s\rvert = 4$ A/m, as the boundary condition $\hat n\times(\mathbf{H}_1 - \mathbf{H}_2) = \mathbf{J}_s$ requires: $\hat y\times(4\,\hat x) = -4\,\hat z$.

$H_x(P_1) = $ **−12 A/m**, $H_x(P_2) = $ **−8 A/m**, $H_x(P_3) = $ **4 A/m**, $H_x(P_4) = $ **9 A/m**, $H_x(P_5) = $ **12 A/m**.

### (b) Which components vanish

Split the slabs and the sheet into straight filaments along $\hat z$. By Biot–Savart, $d\mathbf{B}\propto I\,d\mathbf{l}\times\hat R$, so each filament's field circles it and has no component along $\hat z$. Now take a field point and pair each filament with its mirror image on the other side in $x$, at the same $y$. Their $y$-components cancel and their $x$-components add. So only $H_x(y)$ survives.

1. Wrong. $H_z = 0$ too: no current element makes a field along its own direction.
2. Wrong. A field along the current is exactly what Biot–Savart forbids.
3. Wrong. That is the electric picture. A current sheet's field is tangential to the sheet: $\tfrac12\mathbf{J}_s\times\hat n$ is perpendicular to $\hat n = \pm\hat y$.
4. **Right.** It is the sheet symmetry argument, and it holds for every thin layer of each slab.

Answer: **option 4**.

### (c) The shape of $H_x$ across slab 1

From (a), inside slab 1 $H_x = 4\,(y + 4)$: a straight line with slope $+4$ A/m per mm, running from $-8$ A/m at $y = -6$ mm to $+8$ A/m at $y = -2$ mm. The point form of Ampère's law gives the same slope directly:

$$
(\nabla\times\mathbf{H})_z = \frac{\partial H_y}{\partial x} - \frac{\partial H_x}{\partial y} = -\frac{dH_x}{dy} = J_z \quad\Rightarrow\quad \frac{dH_x}{dy} = -J_1 = +4\ \mathrm{kA/m^2} = 4\ \mathrm{A/m\ per\ mm}.
$$

The faces carry no surface current, so tangential $\mathbf{H}$ is continuous there.

1. Wrong. Tangential $\mathbf{H}$ jumps only where there is a surface current, and the faces carry none.
2. **Right.** The slope is the current density (with the sign from the curl), and nothing jumps.
3. Wrong. This treats the faces as current sheets. The current is spread through the volume, so the change happens gradually across the slab.
4. Wrong. Linear and continuous, but the sign of the slope is reversed. Check it with $\hat z\times\hat y = -\hat x$ or with the curl above.
5. Wrong. A $1/r$ fall-off belongs to a line current. A planar current has no length scale to fall off with.

Answer: **option 2**.

### (d) The sheet removed

Removing the sheet deletes one column of the table and leaves the others alone. At $P_5$ ($y = 5$ mm, above the sheet) the sheet's column was $+2$ A/m, so

$$
H_x(P_5) = 12 - 2 = 10\ \mathrm{A/m}.
$$

The change is $\tfrac12\lvert J_s\rvert = 2$ A/m in size, not $\lvert J_s\rvert$: a single sheet only gives half of its current on each side.

$H_x(P_5) = $ **10 A/m**.

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $H_x(P_1)$, $y = -8$ mm | $-12$ A/m |
| (a) | $H_x(P_2)$, $y = -5$ mm | $-8$ A/m |
| (a) | $H_x(P_3)$, $y = -1$ mm | $4$ A/m |
| (a) | $H_x(P_4)$, $y = 2.5$ mm | $9$ A/m |
| (a) | $H_x(P_5)$, $y = 5$ mm | $12$ A/m |
| (b) | components that vanish | option 4: $H_z = H_y = 0$, only $H_x(y)$ |
| (c) | shape across slab 1 | option 2: linear, slope $4$ A/m per mm, continuous |
| (d) | $H_x(P_5)$ without the sheet | $10$ A/m |

## Traps

> [!trap] What this question is built to catch
> - **The sign of the cross product.** $\hat z\times\hat y = -\hat x$, not $+\hat x$. A wrong sign here flips every column, and in (c) it gives the slope of $-4$ A/m per mm.
> - **Slab faces treated as sheets.** $\mathbf{H}$ is continuous at a slab's faces. It changes gradually inside the slab. The only jump in the whole profile is at the real sheet.
> - **$\hat n$ in the sheet formula points from the sheet to the field point.** So the sheet's term changes sign between $P_3$ and $P_4$. Using the same sign on both sides is the most common slip.
> - **The ramp passes through zero on the slab's centre plane**, not at the slab's lower face. Measure $y$ from the centre plane ($y + 4$ for slab 1, $y - 3$ for slab 2).
> - **Units.** kA/m² times mm is A/m. Converting only one of them gives answers a factor of 1000 off.
> - **(d) changes one column by $\tfrac12\lvert J_s\rvert$.** Removing a sheet changes $H$ by half its current; reversing it (in other variants) changes $H$ by the full $\lvert J_s\rvert$.

## How the variants differ

`server.py` randomizes:

- **The orientation.** The current axis and the thickness axis are one of (current $x$, slabs stacked in $z$), ($y$, $x$), ($y$, $z$) or ($z$, $y$); this variant is the last. The field lies along the third axis. The sign rule changes with the orientation: here $\hat z\times\hat y = -\hat x$; for current along $y$ stacked in $z$, $\hat y\times\hat z = +\hat x$. Work out the one cross product (current direction)$\times$(stacking direction) first and carry it through.
- **The numbers.** The gap is $\pm1$ or $\pm2$ mm; each slab is 2, 3 or 4 mm thick; $J_1, J_2$ are $\pm2$ to $\pm6$ kA/m²; the sheet carries $\pm2$ to $\pm8$ A/m. The five points are always one below slab 1, one inside slab 1, one in the gap (either side of the sheet), one inside slab 2 and one above slab 2.
- **Part (c)** asks about slab 1 or slab 2. The slope is always $\pm J$ of that slab in A/m per mm, with the sign from the curl.
- **Part (d)** removes the sheet or reverses it, and asks at any one of the five points. Removed: subtract the sheet's column. Reversed: flip the sign of the sheet's column, a change of the full $\lvert J_s\rvert$.
- **The order of the options** in (b) and (c) is shuffled.

## Related

- [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential#1-the-current-sheet|Lecture 13 §1, the current sheet]] and [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential#2-the-current-slab|§2, the current slab]]
- [[2-magnetostatics/12-magnetic-force-biot-savart-and-amperes-law#4-ampères-law-the-circulation-of-b|Lecture 12 §4, Ampère's law]]
- [[concepts/current-sheets-and-slabs|Current sheets and slabs]] · [[concepts/amperes-law|Ampère's law]] · [[concepts/boundary-conditions|Boundary conditions]] · [[concepts/superposition|Superposition]]
- [[problems/current-slab-and-sheet-by-amperes-law|Worked problem: a current slab and a sheet by Ampère's law]]
- Practice: [[practice/13-current-sheets-solenoids-and-vector-potential#139-two-opposite-slabs-and-a-sheet|13.9 Two opposite slabs and a sheet]] and [[practice/13-current-sheets-solenoids-and-vector-potential#138-three-sheets-in-three-directions|13.8 Three sheets in three directions]]
- [[0-toolkit/05-lectures-11-20-summary#3-magnetostatics-lectures-1213|Lectures 11–20 summary §3, magnetostatics]] · [[0-toolkit/05-lectures-11-20-summary#11-the-traps-that-cost-the-most-points|§11, the traps]]
- [[exams/exam-2#problem-types-and-traps|Exam 2: problem types and traps]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
