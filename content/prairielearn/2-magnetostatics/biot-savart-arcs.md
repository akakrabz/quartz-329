---
title: "Biot–Savart for loops made of arcs and radial segments"
description: "Worked variant (seed 5146) of the PrairieLearn question `biot-savart-arcs`: the field at the vertex O of a 210° sector loop, why its straight edges add nothing, which way B points, and a select-all on the Biot–Savart law."
tags: [prairielearn, worked-variant, magnetostatics, biot-savart]
aliases: ["biot-savart-arcs"]
---

This is the PrairieLearn question `magnetostatics/biot-savart-arcs`. It is the Lecture 12 item of **Practice 4 · Concept checks, Lectures 12–19**. It draws on the Biot–Savart law of [[2-magnetostatics/12-magnetic-force-biot-savart-and-amperes-law#3-biotsavart-coulombs-law-for-current-elements|Lecture 12 §3]] and the topic page [[concepts/biot-savart-law|Biot–Savart law]]. This page solves one variant, seed 5146. The variants on [pl.vops.ch](https://pl.vops.ch) have a different current, angle and radius, the current may circulate clockwise instead, and the loop may be an **annular sector** (two arcs) instead of a sector, in which case O is outside the loop and the two arcs fight.

## The variant (seed 5146)

A thin wire loop lies in the plane $z = 0$ of free space and carries a steady current $I = 2\ \mathrm{A}$. It is built from circular arcs centred on the origin O and from straight segments along rays from O; one straight segment lies on the positive $x$ axis and the other on the ray at angle $\phi = \theta$ from it, with $\theta = 210^\circ$ ($\phi$ measured counterclockwise from $+\hat x$ as seen from $+z$).

**Shape (i), a sector:** two straight segments, one from O to $(R, 0, 0)$ on the positive $x$ axis and one from O along the ray $\phi = \theta$, joined by the circular arc of radius $R = 3\ \mathrm{cm}$ centred on O that spans $0 \le \phi \le \theta$. O is the corner where the two segments meet.

On the straight segment that lies on the $x$ axis the current flows along $+\hat x$, so it circulates **counterclockwise** around the loop as seen from $+z$. Use $\mu_0 = 4\pi\times10^{-7}\ \mathrm{H/m}$.

<figure class="ece-fig">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 225" width="400" height="225" role="img" aria-label="Sector loop of radius R and angle 210 degrees with its vertex at O, current counterclockwise; the field at O points out of the page" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:13px;max-width:100%"><defs><marker id="ahb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><line x1="20.0" y1="150.0" x2="320.0" y2="150.0" stroke="var(--muted)" stroke-width="1" stroke-dasharray="3 3" stroke-linecap="round"/><text x="326.0" y="154.0" text-anchor="start" fill="currentColor" style="font-style:italic;">x</text><path d="M170 150 L280 150 A110 110 0 1 0 74.7 205.0 Z" fill="var(--accent)" fill-opacity="0.08" stroke="currentColor" stroke-width="2"/><line x1="210.0" y1="150.0" x2="240.0" y2="150.0" stroke="var(--hi)" stroke-width="2.4" marker-end="url(#ahb)" stroke-linecap="round"/><line x1="237.7" y1="63.3" x2="211.2" y2="48.0" stroke="var(--hi)" stroke-width="2.4" marker-end="url(#ahb)" stroke-linecap="round"/><line x1="83.3" y1="82.3" x2="68.0" y2="108.8" stroke="var(--hi)" stroke-width="2.4" marker-end="url(#ahb)" stroke-linecap="round"/><line x1="98.6" y1="191.2" x2="127.1" y2="174.8" stroke="var(--hi)" stroke-width="2.4" marker-end="url(#ahb)" stroke-linecap="round"/><text x="225.0" y="136.0" text-anchor="middle" fill="var(--hi)" style="font-size:13px;font-style:italic;">I</text><path d="M194 150 A24 24 0 1 0 149.2 162.0" fill="none" stroke="var(--muted)" stroke-width="1.2"/><text x="206.0" y="116.0" text-anchor="start" fill="var(--muted)" style="font-size:12px;">θ = 210°</text><text x="153.5" y="90.4" text-anchor="end" fill="currentColor" style="font-size:12px;">R = 3 cm</text><line x1="170.0" y1="150.0" x2="150.9" y2="41.7" stroke="var(--muted)" stroke-width="1" stroke-dasharray="2 3" stroke-linecap="round"/><circle cx="170" cy="150" r="3" fill="currentColor"/><text x="174.0" y="168.0" text-anchor="start" fill="currentColor" style="font-size:13px;">O</text><circle cx="320.0" cy="40.0" r="8" fill="none" stroke="var(--accent)" stroke-width="1.4"/><circle cx="320.0" cy="40.0" r="1.8" fill="var(--accent)" stroke="none"/><text x="335.0" y="44.0" text-anchor="start" fill="var(--accent)" style="font-size:12.5px;">B at O: +ẑ</text><text x="335.0" y="60.0" text-anchor="start" fill="var(--accent)" style="font-size:12px;">(out of page)</text><line x1="294.0" y1="148.0" x2="294.0" y2="116.0" stroke="var(--accent2)" stroke-width="1.6" marker-end="url(#ahb)" stroke-linecap="round"/><text x="300.0" y="124.0" text-anchor="start" fill="var(--accent2)" style="font-size:12px;font-style:italic;">dl</text><line x1="274.0" y1="164.0" x2="234.0" y2="164.0" stroke="var(--accent2)" stroke-width="1.6" marker-end="url(#ahb)" stroke-linecap="round"/><text x="254.0" y="180.0" text-anchor="middle" fill="var(--accent2)" style="font-size:12px;">R̂ (to O)</text></svg>
<figcaption>This variant's loop, drawn to scale for this page (the question itself shows both shapes at θ = 120°). The current runs out along the x axis, counterclockwise around the 210° arc, and back to O along the second ray. At the element at (R, 0, 0), dl points along +ŷ and R̂ along −x̂, so dl × R̂ is along +ẑ.</figcaption>
</figure>

**(a)** The $z$-component of the magnetic flux density at O (signed: positive along $+\hat z$), in $\mu\mathrm{T}$.

**(b)** What do the two straight segments contribute to $\mathbf{B}$ at O?

- A field in the plane of the loop, along the bisector of the sector, which the arcs' contributions do not cancel.
- Each acts like half of a long straight wire, adding $\mu_0I/(4\pi R)$, so together they add $\mu_0I/(2\pi R)$ along $\hat z$.
- Nothing: each straight segment lies on a line through O, so every element has $d\mathbf{l}$ parallel or antiparallel to $\hat R$ and $d\mathbf{l}\times\hat R = 0$.
- Nothing in total: the two segments carry current in opposite radial directions (one toward O, one away), so their nonzero fields cancel.

**(c)** Which way does $\mathbf{B}$ at O point, and why?

- $-\hat z$, into the page
- $+\hat z$, out of the page
- Nowhere: $\mathbf{B} = 0$ at O, because O lies on the loop itself
- In the plane of the loop, along the bisector of the sector

**(d)** Select **all** true statements about the Biot–Savart law and this loop. PrairieLearn shows five statements, drawn when the page is displayed from the pool of fourteen below, with one to four of them true. All fourteen are listed here so that whichever five you saw are covered.

1. At O, every element of this loop contributes a $d\mathbf{B}$ that is perpendicular to the plane of the loop, or zero.
2. In $d\mathbf{B} = \mu_0I\,d\mathbf{l}\times\hat R/(4\pi R^2)$, the unit vector $\hat R$ points from the current element to the field point.
3. Reversing the current reverses $\mathbf{B}$ at O.
4. An arc of radius $a$ and angle $\theta$ contributes $\mu_0I\theta/(4\pi a)$ at its centre; for $\theta = 2\pi$ this is the full-loop value $\mu_0I/(2a)$.
5. A current element contributes nothing at points on the line through it along $d\mathbf{l}$.
6. The fields of the arcs and of the straight segments add as vectors (superposition).
7. Scaling every length of the loop by 2 (same current, same angle) halves $\lvert\mathbf{B}\rvert$ at O.
8. Halving the angle $\theta$ (same current and radii) halves $\lvert B_z\rvert$ at O.
9. Writing $\hat R\times d\mathbf{l}$ instead of $d\mathbf{l}\times\hat R$ gives the same $\mathbf{B}$.
10. Ampère's law applied to a small circle in the plane $z = 0$ centred on O shows that $\mathbf{B} = 0$ at O, since no current crosses the flat disk inside that circle.
11. For the same angle, an arc of larger radius gives a larger field at its centre, because it is longer.
12. Each current element's field falls off as $1/R$ with distance, like the field of a long straight wire.
13. The magnetic force on a charge moving through O speeds it up or slows it down, depending on the sign of $B_z$.
14. A straight current segment produces zero field at every point in the plane that contains the loop.

Try it yourself before reading on.

## The plan

> [!recipe] Route
> 1. Split the loop into pieces: two radial segments and one arc.
> 2. For each piece, look at $d\mathbf{l}\times\hat R$ before integrating, with $\hat R$ from the element to O. Radial segment: $d\mathbf{l}\parallel\hat R$, so zero. Arc: $d\mathbf{l}\perp\hat R$ and $R$ constant, so the integral is just length over $R^2$.
> 3. Add the arc's $\mu_0I\theta/(4\pi R)$ with the sign of its circulation about O: counterclockwise from $+z$ gives $+\hat z$.
> 4. Put $\theta$ in **radians**.

## Solution

### (a) $B_z$ at O

**Biot–Savart, piece by piece.** The law is

$$
d\mathbf{B} = \frac{\mu_0}{4\pi}\,\frac{I\,d\mathbf{l}\times\hat R}{R^2},
$$

with $\hat R$ pointing from the current element to the field point O. The fields of the pieces add, so take the three pieces one at a time.

**The two straight segments give nothing.** Each lies on a ray through O. At every element, $d\mathbf{l}$ points straight toward O or straight away from it, so $d\mathbf{l}\parallel\hat R$ and $d\mathbf{l}\times\hat R = 0$. Part (b) is about exactly this.

**The arc.** Every element of the arc is at the same distance $R$ from O, and $d\mathbf{l}$ is tangent to the circle, so $d\mathbf{l}\perp\hat R$ and $\lvert d\mathbf{l}\times\hat R\rvert = dl$. The integral is then the arc length $R\theta$ divided by $R^2$:

$$
\lvert B_z\rvert = \frac{\mu_0I}{4\pi R^2}\,(R\theta) = \frac{\mu_0I\theta}{4\pi R}.
$$

With $\theta = 210^\circ = 210\pi/180 = 3.665\ \mathrm{rad}$ and $\mu_0/(4\pi) = 10^{-7}\ \mathrm{H/m}$:

$$
\lvert B_z\rvert = \frac{(10^{-7})(2\ \mathrm{A})(3.665)}{0.03\ \mathrm{m}} = 2.443\times10^{-5}\ \mathrm{T} = 24.43\ \mu\mathrm{T}.
$$

Sanity check: a full circle would give $\mu_0I/(2R) = 41.89\ \mu\mathrm{T}$, and $210/360$ of that is $24.43\ \mu\mathrm{T}$.

**Sign.** The arc runs counterclockwise about O seen from $+z$ (part (c) checks this with the cross product), so $B_z > 0$.

**$B_z(\mathrm{O}) = +24.43\ \mu\mathrm{T}$.**

### (b) What the straight segments contribute

- *In-plane field along the bisector:* wrong. All $d\mathbf{l}$ and $\hat R$ lie in the plane $z = 0$, so any nonzero $d\mathbf{l}\times\hat R$ is along $\pm\hat z$. Here it is zero anyway.
- *Half of a long wire each, $\mu_0I/(4\pi R)$:* wrong. That formula is for a point at perpendicular distance $R$ from a wire's end. O lies on the line of each segment: perpendicular distance zero.
- *Nothing, because $d\mathbf{l}\parallel\hat R$ on every element:* **correct.**
- *Nothing in total, because their fields cancel:* wrong reason. There is nothing to cancel. Each segment gives zero on its own, element by element. (The two segments are not even on one line, since $\theta \ne 180^\circ$.)

**(b): nothing, because $d\mathbf{l}\times\hat R = 0$ on every element of each segment.**

### (c) Direction of $\mathbf{B}$ at O

Test one element with the cross product rather than trusting a picture. At the arc's start, $(R, 0, 0)$, the counterclockwise current flows along $+\hat y$, and $\hat R$ (from the element to O) is $-\hat x$:

$$
d\mathbf{l}\times\hat R \propto \hat y\times(-\hat x) = +\hat z.
$$

Every element of the arc gives the same direction, so $\mathbf{B}$ at O is along $+\hat z$, out of the page. This agrees with the right-hand rule: fingers along the counterclockwise arc, thumb out of the page.

- *$-\hat z$:* wrong; that would need a clockwise arc.
- *Zero because O is on the loop:* wrong. Only the segments, which point at O, give zero. The arc is at distance $R$ and contributes fully.
- *In the plane:* wrong. Every $d\mathbf{B}$ at O is along $\pm\hat z$.

**(c): $+\hat z$, out of the page.**

### (d) Select all

The verdicts for the whole pool:

1. *Every $d\mathbf{B}$ at O is perpendicular to the plane, or zero.* **True.** $d\mathbf{l}$ and $\hat R$ both lie in $z = 0$.
2. *$\hat R$ points from the element to the field point.* **True.** That is the convention; the opposite choice flips every $d\mathbf{B}$.
3. *Reversing the current reverses $\mathbf{B}$.* **True.** $d\mathbf{B}$ is linear in $I\,d\mathbf{l}$.
4. *An arc gives $\mu_0I\theta/(4\pi a)$; full loop $\mu_0I/(2a)$.* **True.** Distance $a$ throughout, $d\mathbf{l}\perp\hat R$: $\frac{\mu_0I}{4\pi a^2}\cdot a\theta$. Put $\theta = 2\pi$ to get $\mu_0I/(2a)$.
5. *Nothing on the element's own line.* **True.** There $d\mathbf{l}\parallel\hat R$.
6. *Superposition.* **True.** Biot–Savart is linear in the current.
7. *Doubling every length halves $\lvert\mathbf{B}\rvert$.* **True.** Each element gives $dl/R^2$, which scales as 1/length.
8. *Halving $\theta$ halves $\lvert B_z\rvert$.* **True.** The arc's term is proportional to $\theta$ and the segments add nothing.
9. *$\hat R\times d\mathbf{l}$ gives the same $\mathbf{B}$.* **False.** The cross product is antisymmetric; swapping reverses every $d\mathbf{B}$.
10. *Ampère's law on a small circle shows $\mathbf{B} = 0$ at O.* **False.** On that circle $\mathbf{B}$ is along $\pm\hat z$, perpendicular to $d\mathbf{l}$, so the circulation is zero whatever $B$ is. Without symmetry Ampère's law gives no $B$.
11. *A larger arc gives a larger field because it is longer.* **False.** The length grows as $a$ but each element's field falls as $1/a^2$; net $1/a$.
12. *An element's field falls off as $1/R$.* **False.** It falls as $1/R^2$. The long wire's $1/r$ comes from integrating over an infinite length.
13. *The magnetic force changes a charge's speed.* **False.** $q\mathbf{v}\times\mathbf{B}$ is perpendicular to $\mathbf{v}$ and does no work.
14. *A straight segment gives zero everywhere in the plane.* **False.** Only on its own line. Elsewhere in the plane its field is along $\pm\hat z$ and nonzero.

**(d): statements 1–8 are true, 9–14 are false; tick the true ones among the five shown.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $B_z$ at O | $+24.43\ \mu\mathrm{T}$ |
| (b) | straight segments | contribute nothing: $d\mathbf{l}\parallel\hat R$ on every element |
| (c) | direction of $\mathbf{B}$ at O | $+\hat z$, out of the page |
| (d) | true statements | those among 1–8 that are shown |

## Traps

> [!trap] What this question is built to catch
> - **Degrees in the formula.** $\mu_0I\theta/(4\pi R)$ needs $\theta$ in radians: $210^\circ = 3.665\ \mathrm{rad}$.
> - **Treating the radial segments as half-infinite wires.** O is on their line, so they give exactly zero, not $\mu_0I/(4\pi R)$ each.
> - **"They cancel."** Each radial segment is zero on its own; nothing cancels.
> - **Reversed cross product.** $\hat R$ runs from the element to O, and the order is $d\mathbf{l}\times\hat R$. Getting either wrong flips the sign.
> - **Longer arc, bigger field.** An arc's field goes as $1/a$, so in the annular-sector variants the inner arc wins.
> - **Ampère's law where there is no symmetry.** A zero circulation does not mean a zero field.

## How the variants differ

`server.py` randomizes:

- **Shape.** *Sector* (this variant): one arc, $B_z = \pm\mu_0I\theta/(4\pi R)$, sign from the sense of circulation. *Annular sector*: arcs of radii $R_1 < R_2$ joined by radial segments; O is outside the loop. The two arcs circulate in opposite senses about O, so $B_z = \pm\frac{\mu_0I\theta}{4\pi}\left(\frac{1}{R_2} - \frac{1}{R_1}\right)$. The inner arc wins, and $\mathbf{B}$ at O is **opposite** to the right-hand normal of the loop's own circulation. Part (c) then asks which arc wins instead of just the direction.
- **Sense.** Counterclockwise or clockwise (current along $+\hat x$ or $-\hat x$ on the $x$-axis segment); clockwise flips every sign.
- **Numbers.** $\theta$ from $45^\circ$ to $300^\circ$, $I$ from 1.5 to 10 A, $R$ (or $R_1$ and the ratio $R_2/R_1$).
- **Options.** The order of the choices in (b) and (c) is shuffled. The select-all pool is the same fourteen statements for every variant; PrairieLearn draws five of them for display.

## Related

- [[2-magnetostatics/12-magnetic-force-biot-savart-and-amperes-law#3-biotsavart-coulombs-law-for-current-elements|Lecture 12 §3, Biot–Savart]] · [[2-magnetostatics/12-magnetic-force-biot-savart-and-amperes-law#4-ampères-law-the-circulation-of-b|§4, Ampère's law]]
- [[concepts/biot-savart-law|Biot–Savart law]] · [[concepts/magnetic-field|Magnetic field: B and H]] · [[concepts/superposition|Superposition]] · [[concepts/lorentz-force|Lorentz force]]
- Practice: [[practice/12-magnetic-force-biot-savart-and-ampere#126-the-centre-of-a-square-loop|12.6 The centre of a square loop]] · [[practice/12-magnetic-force-biot-savart-and-ampere#128-a-hairpin-of-current|12.8 A hairpin of current]]
- [[0-toolkit/05-lectures-11-20-summary#3-magnetostatics-lectures-1213|Lectures 11–20 summary §3]] · [[exams/exam-2|Exam 2]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
