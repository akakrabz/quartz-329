---
title: "Two parallel current sheets: superposition and force"
description: "Worked variant (seed 7423) of the PrairieLearn question `current-sheets-superposition`: the field of two parallel current sheets in each of the three regions, the force per unit area on the second sheet, and the direction of one sheet's field."
tags: [prairielearn, worked-variant, magnetostatics, current-sheets]
aliases: ["current-sheets-superposition"]
---

This is the PrairieLearn question `magnetostatics/current-sheets-superposition`. It is the second question of **Practice 5 · Magnetostatics — Ampère, Faraday and inductance (Lectures 12–15)** (zone "Ampère's law"). It draws on [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential#1-the-current-sheet|Lecture 13 §1]] (the field of a current sheet) and [[2-magnetostatics/12-magnetic-force-biot-savart-and-amperes-law#1-the-observation-and-the-definition-of-b|Lecture 12 §1]] (the force $d\mathbf{F} = I\,d\mathbf{l}\times\mathbf{B}$, and parallel currents attract). This page solves one variant (seed 7423). The variants on [pl.vops.ch](https://pl.vops.ch) have other sheet currents, and either sheet can carry current along $-\hat z$. That flips the signs, and with opposite signs the sheets repel instead of attract.

## The variant (seed 7423)

Two infinite plane current sheets are parallel to the $yz$ plane in free space:

$$
\mathbf{J}_{s1} = 4\,\hat z\ \mathrm{A/m}\ \text{ on } x = 0,\qquad \mathbf{J}_{s2} = 8\,\hat z\ \mathrm{A/m}\ \text{ on } x = d = 1\ \mathrm{m}.
$$

Give the signed $y$-component of the total field $\mathbf{H}$ in each region (it has no other components).

- **(a)** To the left of both sheets, $x < 0$: $H_y =$ ___ A/m
- **(b)** Between the sheets, $0 < x < d$: $H_y =$ ___ A/m
- **(c)** To the right of both sheets, $x > d$: $H_y =$ ___ A/m
- **(d)** The magnetic force per unit area on sheet 2 (signed $x$-component; use $\mu_0 = 4\pi\times10^{-7}\ \mathrm{H/m}$): $f_x =$ ___ $\mu\mathrm{N/m^2}$
- **(e)** Consider sheet 1 alone. On the side $x > 0$ its field points along
  - $+\hat y$
  - $-\hat y$
  - $+\hat x$ (away from the sheet)
  - $\hat z$ (parallel to the current)

  (PrairieLearn may show these four options in a different order.)

Each number box accepts answers within 1 % of the correct value.

<figure class="ece-fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300" width="640" height="300" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:14px"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><rect x="237.0" y="50.0" width="6.0" height="180.0" rx="0" fill="var(--hi)" stroke="none" stroke-width="1.5" opacity="0.35"/><rect x="397.0" y="50.0" width="6.0" height="180.0" rx="0" fill="var(--hi)" stroke="none" stroke-width="1.5" opacity="0.35"/><circle cx="240.0" cy="70.0" r="6.0" fill="none" stroke="currentColor" stroke-width="1.4"/><circle cx="240.0" cy="70.0" r="1.8" fill="currentColor" stroke="none" stroke-width="1.5"/><circle cx="400.0" cy="70.0" r="6.0" fill="none" stroke="currentColor" stroke-width="1.4"/><circle cx="400.0" cy="70.0" r="1.8" fill="currentColor" stroke="none" stroke-width="1.5"/><circle cx="240.0" cy="110.0" r="6.0" fill="none" stroke="currentColor" stroke-width="1.4"/><circle cx="240.0" cy="110.0" r="1.8" fill="currentColor" stroke="none" stroke-width="1.5"/><circle cx="400.0" cy="110.0" r="6.0" fill="none" stroke="currentColor" stroke-width="1.4"/><circle cx="400.0" cy="110.0" r="1.8" fill="currentColor" stroke="none" stroke-width="1.5"/><circle cx="240.0" cy="150.0" r="6.0" fill="none" stroke="currentColor" stroke-width="1.4"/><circle cx="240.0" cy="150.0" r="1.8" fill="currentColor" stroke="none" stroke-width="1.5"/><circle cx="400.0" cy="150.0" r="6.0" fill="none" stroke="currentColor" stroke-width="1.4"/><circle cx="400.0" cy="150.0" r="1.8" fill="currentColor" stroke="none" stroke-width="1.5"/><circle cx="240.0" cy="190.0" r="6.0" fill="none" stroke="currentColor" stroke-width="1.4"/><circle cx="240.0" cy="190.0" r="1.8" fill="currentColor" stroke="none" stroke-width="1.5"/><circle cx="400.0" cy="190.0" r="6.0" fill="none" stroke="currentColor" stroke-width="1.4"/><circle cx="400.0" cy="190.0" r="1.8" fill="currentColor" stroke="none" stroke-width="1.5"/><text x="240.0" y="28.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">J<tspan baseline-shift="sub" style="font-size:9px">s1</tspan> = 4 ẑ A/m</text><text x="240.0" y="42.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">x = 0</text><text x="400.0" y="28.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">J<tspan baseline-shift="sub" style="font-size:9px">s2</tspan> = 8 ẑ A/m</text><text x="400.0" y="42.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">x = d = 1 m</text><line x1="94.0" y1="150.0" x2="94.0" y2="168.0" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><line x1="112.0" y1="150.0" x2="112.0" y2="186.0" stroke="var(--accent2)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><line x1="138.0" y1="150.0" x2="138.0" y2="204.0" stroke="currentColor" stroke-width="3.2" marker-end="url(#ah)" stroke-linecap="round"/><text x="146.0" y="181.0" text-anchor="start" fill="currentColor" style="font-size:13px;font-weight:700;">-6</text><line x1="294.0" y1="150.0" x2="294.0" y2="132.0" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><line x1="312.0" y1="150.0" x2="312.0" y2="186.0" stroke="var(--accent2)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><line x1="338.0" y1="150.0" x2="338.0" y2="168.0" stroke="currentColor" stroke-width="3.2" marker-end="url(#ah)" stroke-linecap="round"/><text x="346.0" y="163.0" text-anchor="start" fill="currentColor" style="font-size:13px;font-weight:700;">-2</text><line x1="504.0" y1="150.0" x2="504.0" y2="132.0" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><line x1="522.0" y1="150.0" x2="522.0" y2="114.0" stroke="var(--accent2)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><line x1="548.0" y1="150.0" x2="548.0" y2="96.0" stroke="currentColor" stroke-width="3.2" marker-end="url(#ah)" stroke-linecap="round"/><text x="556.0" y="127.0" text-anchor="start" fill="currentColor" style="font-size:13px;font-weight:700;">+6</text><text x="120.0" y="254.0" text-anchor="middle" fill="currentColor" style="font-size:12px;font-weight:600;">x &lt; 0</text><text x="320.0" y="254.0" text-anchor="middle" fill="currentColor" style="font-size:12px;font-weight:600;">0 &lt; x &lt; d</text><text x="530.0" y="254.0" text-anchor="middle" fill="currentColor" style="font-size:12px;font-weight:600;">x &gt; d</text><line x1="406.0" y1="54.0" x2="360.0" y2="54.0" stroke="var(--hi)" stroke-width="2.6" marker-end="url(#ah)" stroke-linecap="round"/><text x="356.0" y="58.0" text-anchor="end" fill="var(--hi)" style="font-size:11px;">f on sheet 2</text><line x1="60.0" y1="278.0" x2="80.0" y2="278.0" stroke="var(--accent)" stroke-width="2.2" stroke-linecap="round"/><text x="84.0" y="282.0" text-anchor="start" fill="currentColor" style="font-size:11px;">sheet 1: ±2</text><line x1="180.0" y1="278.0" x2="200.0" y2="278.0" stroke="var(--accent2)" stroke-width="2.2" stroke-linecap="round"/><text x="204.0" y="282.0" text-anchor="start" fill="currentColor" style="font-size:11px;">sheet 2: ±4</text><line x1="300.0" y1="278.0" x2="320.0" y2="278.0" stroke="currentColor" stroke-width="3.2" stroke-linecap="round"/><text x="324.0" y="282.0" text-anchor="start" fill="currentColor" style="font-size:11px;">total H<tspan baseline-shift="sub" style="font-size:8px">y</tspan> (A/m)</text><line x1="40.0" y1="80.0" x2="80.0" y2="80.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="84.0" y="84.0" text-anchor="start" fill="currentColor" style="font-size:12px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">x</text><line x1="40.0" y1="80.0" x2="40.0" y2="42.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="40.0" y="36.0" text-anchor="middle" fill="currentColor" style="font-size:12px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">y</text><circle cx="40.0" cy="80.0" r="4.0" fill="none" stroke="currentColor" stroke-width="1.4"/><circle cx="40.0" cy="80.0" r="1.8" fill="currentColor" stroke="none" stroke-width="1.5"/><text x="30.0" y="96.0" text-anchor="middle" fill="currentColor" style="font-size:12px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">z</text></svg><figcaption><strong>Seed 7423, region by region.</strong> Both sheets carry current out of the page (+ẑ). In each region the thin arrows are the two half-fields, ½J<sub>s</sub> on either side of each sheet, pointing +ŷ on the +x side of a +ẑ sheet and −ŷ on its −x side. The thick arrow is their sum, H<sub>y</sub> = −6, −2, +6 A/m. The red arrow is the force on sheet 2, toward sheet 1: parallel currents attract.</figcaption></figure>

Try it yourself before reading on.

## The plan

> [!recipe] Route
> 1. One sheet: $\mathbf{H} = \tfrac12\mathbf{J}_s\times\hat n$, with $\hat n$ the unit normal from the sheet **toward the field point**. For $J_s\hat z$ on a plane $x = x_0$ this is $H_y = \tfrac12J_s\,\mathrm{sgn}(x - x_0)$.
> 2. Write each sheet's contribution on both of its sides.
> 3. Add the two contributions region by region.
> 4. Force on sheet 2: use only sheet 1's field, $\mathbf{f} = \mathbf{J}_{s2}\times\mathbf{B}_1$ with $\mathbf{B}_1 = \mu_0\mathbf{H}_1$ at $x = d$.
> 5. Check: parallel currents should attract.

## Solution

### The field of one sheet

Ampère's law on a rectangle that straddles a sheet $J_s\hat z$ gives a uniform field of size $J_s/2$ on each side. The field is tangential, along $\pm\hat y$, and it reverses across the sheet ([[concepts/current-sheets-and-slabs|Current sheets and slabs]]). The compact form is

$$
\mathbf{H} = \tfrac12\,\mathbf{J}_s\times\hat n .
$$

Here $\hat n$ points from the sheet toward the point where you want the field, so it flips from $+\hat x$ to $-\hat x$ as you cross the sheet. Evaluate it once on each side:

- right of a sheet ($\hat n = +\hat x$): $\tfrac12J_s\,\hat z\times\hat x = +\tfrac12J_s\,\hat y$;
- left of a sheet ($\hat n = -\hat x$): $\tfrac12J_s\,\hat z\times(-\hat x) = -\tfrac12J_s\,\hat y$.

For this variant that means:

| | left of the sheet | right of the sheet |
|---|---|---|
| sheet 1 ($J_{s1} = 4$ A/m, at $x = 0$) | $-2$ A/m | $+2$ A/m |
| sheet 2 ($J_{s2} = 8$ A/m, at $x = 1$ m) | $-4$ A/m | $+4$ A/m |

Neither contribution depends on the distance from the sheet. An infinite sheet has no length scale for the field to fall off over, so $d$ does not enter any field value.

### (a) Left of both sheets, x < 0

The point is on the left side of both sheets:

$$
H_y = -\tfrac12(4) - \tfrac12(8) = -2 - 4 = -6\ \mathrm{A/m}.
$$

**$H_y = -6\ \mathrm{A/m}$**

### (b) Between the sheets, 0 < x < d

Now the point is on the right side of sheet 1 and the left side of sheet 2:

$$
H_y = +\tfrac12(4) - \tfrac12(8) = 2 - 4 = -2\ \mathrm{A/m}.
$$

**$H_y = -2\ \mathrm{A/m}$**

### (c) Right of both sheets, x > d

On the right side of both sheets:

$$
H_y = +\tfrac12(4) + \tfrac12(8) = +6\ \mathrm{A/m}.
$$

**$H_y = +6\ \mathrm{A/m}$**

Check with the boundary condition: crossing sheet 1 from left to right, $H_y$ jumps from $-6$ to $-2$, a jump of $+4 = J_{s1}$. Crossing sheet 2, it jumps from $-2$ to $+6$, a jump of $+8 = J_{s2}$. Tangential $\mathbf{H}$ must jump by exactly the sheet current ([[concepts/boundary-conditions|Boundary conditions]]), so both crossings agree.

### (d) Force per unit area on sheet 2

A sheet does not push on itself. Its own field is $+4$ on one side and $-4$ on the other, so it averages to zero at the sheet. The force on sheet 2 therefore comes only from sheet 1's field at $x = d$. Sheet 2 is on the right side of sheet 1, so

$$
\mathbf{B}_1(x = d) = \mu_0\,\mathbf{H}_1 = \mu_0\left(\tfrac12\cdot4\right)\hat y = 2\mu_0\,\hat y\ \mathrm{T}.
$$

The force on a current element is $I\,d\mathbf{l}\times\mathbf{B}$. For a sheet, the current per unit width $\mathbf{J}_s$ replaces $I\,d\mathbf{l}$ per unit area, so the force per unit area is

$$
\mathbf{f} = \mathbf{J}_{s2}\times\mathbf{B}_1 = (8\,\hat z)\times(2\mu_0\,\hat y) = 16\mu_0\,(\hat z\times\hat y) = -16\mu_0\,\hat x .
$$

With numbers: $16\times4\pi\times10^{-7} = 2.0106\times10^{-5}\ \mathrm{N/m^2} = 20.11\ \mu\mathrm{N/m^2}$. In general, $f_x = -\tfrac12\mu_0J_{s1}J_{s2}$.

The force points along $-\hat x$, toward sheet 1. Both currents flow along $+\hat z$, and parallel currents attract, which is the sign we expect.

**$f_x = -20.11\ \mu\mathrm{N/m^2}$**

### (e) Direction of sheet 1's field for x > 0

From the one-sheet rule, $\tfrac12(4\hat z)\times\hat x = 2\,\hat y$ on the side $x > 0$.

- *$+\hat y$*: **correct**. $\hat z\times\hat x = \hat y$. As a check, the right-hand rule on any one filament of the sheet gives $+\hat y$ on its $+x$ side.
- *$-\hat y$*: wrong. That is the field on the $x < 0$ side, or what you get by using $\hat x\times\hat z$.
- *$+\hat x$ (away from the sheet)*: wrong. That would be the picture for $\mathbf{E}$ of a charged sheet. The magnetic field of a sheet is tangential to it.
- *$\hat z$ (parallel to the current)*: wrong. $\mathbf{H}$ is perpendicular to the current that makes it.

**$+\hat y$**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $H_y$, $x < 0$ | $-6\ \mathrm{A/m}$ |
| (b) | $H_y$, $0 < x < d$ | $-2\ \mathrm{A/m}$ |
| (c) | $H_y$, $x > d$ | $6\ \mathrm{A/m}$ |
| (d) | $f_x$ on sheet 2 | $-20.11\ \mu\mathrm{N/m^2}$ |
| (e) | direction of sheet 1's field at $x > 0$ | $+\hat y$ |

## Traps

> [!trap] What this question is built to catch
> - **$\hat n$ the wrong way.** $\hat n$ points from the sheet *to the field point*, so it flips across the sheet. Evaluate $\mathbf{J}_s\times\hat n$ explicitly on each side instead of recalling a picture.
> - **Using the total field at sheet 2 for the force.** The total field jumps at sheet 2, from $-2$ to $+6$ A/m. Using the left-side value gives $f_x = +20.11$, the wrong sign. Using the right-side value gives $-60.32$. Only sheet 1's field, $+2$ A/m, is correct. It is also the average of the two sides.
> - **Forgetting $\mu_0$ or the unit.** The force uses $\mathbf{B} = \mu_0\mathbf{H}$, not $\mathbf{H}$. The box wants $\mu\mathrm{N/m^2}$, so type $-20.11$, not $-2.011\times10^{-5}$.
> - **Cross-product order.** $\hat z\times\hat y = -\hat x$. Swapping the order flips the sign and makes parallel currents repel.
> - **Expecting the distance to matter.** No field value and no force here depends on $d$. Infinite sheets make fields that do not decay.

## How the variants differ

`server.py` draws $J_{s1} \in \{-8, -6, -4, -3, 3, 4, 6, 8, 10\}$ A/m, $J_{s2} \in \{-8, -6, -4, -3, -2, 2, 3, 4, 6, 8\}$ A/m and $d \in \{1, 2, 3\}$ m. The method never changes. The general results are

$$
H_y = -\tfrac12(J_{s1} + J_{s2}),\quad \tfrac12(J_{s1} - J_{s2}),\quad \tfrac12(J_{s1} + J_{s2}),\qquad f_x = -\tfrac12\mu_0J_{s1}J_{s2}.
$$

Signed values carry the cases:

- **Same signs**: $f_x < 0$, toward sheet 1 (attraction).
- **Opposite signs**: $f_x > 0$, away from sheet 1 (repulsion). If $J_{s2} = -J_{s1}$, the field outside is zero and it is confined between the sheets (the parallel-plate geometry of [[2-magnetostatics/15-inductance-magnetic-energy-and-the-potentials#5-transmission-line-geometries-𝓛-𝓒-and-their-product|Lecture 15 §5]]).
- **$J_{s1} = J_{s2}$**: zero field between the sheets. Zero is accepted (absolute tolerance $10^{-6}$).
- **(e)**: the correct option is $+\hat y$ when $J_{s1} > 0$ and $-\hat y$ when $J_{s1} < 0$.
- **$d$**: changes only the statement.

## Related

- [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential#1-the-current-sheet|Lecture 13 §1: the current sheet]]
- [[2-magnetostatics/12-magnetic-force-biot-savart-and-amperes-law#1-the-observation-and-the-definition-of-b|Lecture 12 §1: the force on a current]]
- [[concepts/current-sheets-and-slabs|Current sheets and slabs]] · [[concepts/superposition|Superposition]] · [[concepts/lorentz-force|Lorentz force]] · [[concepts/boundary-conditions|Boundary conditions]]
- [[practice/13-current-sheets-solenoids-and-vector-potential#131-one-current-sheet-two-points|Practice 13.1: one current sheet, two points]], [[practice/13-current-sheets-solenoids-and-vector-potential#138-three-sheets-in-three-directions|13.8: three sheets in three directions]]
- [[problems/current-slab-and-sheet-by-amperes-law|Worked problem: a current slab and a current sheet, by Ampère's law]]
- [[0-toolkit/05-lectures-11-20-summary#3-magnetostatics-lectures-1213|Lectures 11–20 summary §3: magnetostatics]] and [[0-toolkit/05-lectures-11-20-summary#11-the-traps-that-cost-the-most-points|§11: the traps]]
- [[exams/exam-2#problem-types-and-traps|Exam 2: problem types and traps]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
