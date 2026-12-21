---
title: "Ampère's law by symmetry: field shapes, a toroid, and the vector potential"
description: "Worked variant (seed 1808) of the PrairieLearn question `ampere-symmetry-toroid`: field shapes from Ampère's law, the signed field and flux of a rectangular-section toroid, the field above its core, and the direction of A near a wire."
tags: [prairielearn, worked-variant, magnetostatics, amperes-law]
aliases: ["ampere-symmetry-toroid"]
---

This is the PrairieLearn question `magnetostatics/ampere-symmetry-toroid`. It is the Lecture 13 item of **Practice 4 · Concept checks, Lectures 12–19**. It draws on Ampère's law from [[2-magnetostatics/12-magnetic-force-biot-savart-and-amperes-law#4-ampères-law-the-circulation-of-b|Lecture 12 §4]], the symmetric set pieces and the vector potential of [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential|Lecture 13]], and the toroid on [[concepts/solenoids-and-toroids|Solenoids and toroids]]. This page solves one variant, seed 1808. The variants on [pl.vops.ch](https://pl.vops.ch) have different numbers, a different winding sense (which flips the signs in (b)), a different location for the point in (c) (in the central hole, beyond the outer wall, or above the core), a different wire direction in (d), and different statements in (a) and (e).

## The variant (seed 1808)

Ampère's law reads $\oint_C\mathbf{H}\cdot d\mathbf{l} = I_{\text{enc}}$, with $I_{\text{enc}}$ counted by the right-hand rule from the sense of $C$. All currents are steady, and everything is in free space ($\mu_0 = 4\pi\times10^{-7}\ \mathrm{H/m}$).

**The toroid (parts b, c and e).** An ideal toroid is centred on the $z$ axis. Its core (free space) has a rectangular cross-section: inner radius $a = 6\ \mathrm{cm}$, outer radius $b = 7\ \mathrm{cm}$ and height $h = 3\ \mathrm{cm}$, so it occupies $a < r < b$, $-h/2 < z < h/2$. It is wound with $N = 800$ closely spaced turns carrying $I = 1\ \mathrm{A}$; each turn is a rectangle lying in a plane through the $z$ axis. The current flows along $-\hat z$ on the inner wall ($r = a$) and along $+\hat z$ on the outer wall ($r = b$), radially outward across the bottom face ($z = -h/2$) and inward across the top face. Cylindrical coordinates $(r, \phi, z)$; $+\hat\phi$ is counterclockwise as seen from $+z$.

**(a)** For each current distribution, choose how $\lvert\mathbf{H}\rvert$ depends on the distance named, within the region named ($r$ stands for that distance; an option may be used more than once or not at all).

1. On the axis of a small circular loop of steady current, far from the loop ($\lvert z\rvert$ much larger than the loop's radius), as a function of $\lvert z\rvert$.
2. Inside the core of an ideal toroid, as a function of the distance $r$ from the toroid's symmetry axis.
3. Outside a long coaxial cable whose inner conductor carries $I$ and whose outer conductor carries the return current $-I$.
4. Between two infinite parallel sheets carrying equal and opposite surface currents, $\mathbf{J}_s$ and $-\mathbf{J}_s$, as a function of the distance from either sheet.
5. Outside two infinite parallel sheets carrying equal and opposite surface currents.

Options: (A) $\lvert\mathbf{H}\rvert\propto r$; (B) nonzero and independent of the distance; (C) $\propto 1/r$; (D) $\propto 1/r^2$; (E) $\propto 1/r^3$; (F) $\mathbf{H} = 0$ throughout the region named.

**(b)** For the toroid, find the signed component $H_\phi$ at $r = 6.75\ \mathrm{cm}$, $z = 0$ (inside the core; positive along $+\hat\phi$), in $\mathrm{A/m}$, and the magnetic flux $\Psi$ through one turn (the rectangle $a < r < b$, $\lvert z\rvert < h/2$ at fixed $\phi$, normal along $+\hat\phi$), in $\mu\mathrm{Wb}$.

**(c)** P is the point above the core at $r = 6.5\ \mathrm{cm}$ (between $a$ and $b$), $z = 3\ \mathrm{cm}$. Which statement about $\mathbf{H}$ at P is correct?

- $\mathbf{H} = 0$. Take the circle through P centred on the $z$ axis: the flat disk it bounds is pierced by no wire of the winding, so $I_{\text{enc}} = 0$; by symmetry $H_\phi$ has the same value all around that circle, so $2\pi r\,H_\phi = 0$.
- $\mathbf{H} = 0$. Take the circle through P centred on the $z$ axis: the flat disk it bounds is pierced by the $N$ inner-wall wires and by the $N$ outer-wall wires, which carry opposite currents, so $I_{\text{enc}} = NI - NI = 0$; by symmetry $H_\phi$ has the same value all around that circle, so $2\pi r\,H_\phi = 0$.
- $\lvert\mathbf{H}\rvert \approx 1959\ \mathrm{A/m}$, the value the inside-the-core result gives at this radius: the circle through P still goes around the toroid's winding, just as a circle inside the core does.
- $\mathbf{H} \ne 0$: $\oint\mathbf{H}\cdot d\mathbf{l} = 0$ only means that $H_\phi$ is positive on part of the circle and negative on the rest.
- $\mathbf{H}$ is small but not zero: seen from P, the toroid acts like a magnetic dipole whose field falls off as $1/r^3$.

**(d)** In the Coulomb gauge, $\mathbf{A}(\mathbf{r}) = \displaystyle\int\frac{\mu_0\mathbf{J}(\mathbf{r}')}{4\pi\lvert\mathbf{r}-\mathbf{r}'\rvert}\,dV'$. A long straight wire lies along the $x$ axis and carries a steady current $I$ in the $-\hat x$ direction; the rest of its circuit is far away. At a point P close to the wire, $\mathbf{A}$ points

- along $-\hat x$, parallel to the current;
- along $+\hat x$, opposite to the current: that is the sense that makes $\nabla\times\mathbf{A}$ circle the wire by the right-hand rule;
- around the wire, in the same sense as $\mathbf{B}$ (right-hand rule about the current);
- radially away from the wire, perpendicular to both the current and $\mathbf{B}$;
- nowhere: $\mathbf{A} = 0$ near the wire, because the Coulomb gauge requires $\nabla\cdot\mathbf{A} = 0$.

**(e)** Select all the true statements ("this toroid" is the one of part (b)).

1. Inside this toroid's core, $\lvert\mathbf{H}\rvert$ is the same at every point of the cross-section.
2. In the Coulomb gauge ($\nabla\cdot\mathbf{A} = 0$), each Cartesian component of $\mathbf{A}$ obeys Poisson's equation: $\nabla^2A_x = -\mu_0J_x$, and likewise for $y$ and $z$.
3. The SI unit of $\mathbf{A}$ is the weber per metre (equivalently, tesla-metre).
4. Wherever $\mathbf{B} = 0$ throughout a region, $\mathbf{A} = 0$ in that region too.
5. Ampère's law, applied to one well-chosen closed path, gives $\mathbf{H}$ for any steady current distribution, even one with no symmetry.

<figure class="ece-fig">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 312" width="560" height="312" role="img" aria-label="Cross-section of the toroid in the half-plane phi = 0 with the winding currents, the core field, and the edge-on disks of two Amperian circles" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:13px;max-width:100%"><defs><marker id="aht" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><line x1="60.0" y1="300.0" x2="60.0" y2="18.0" stroke="var(--muted)" stroke-width="1.2" marker-end="url(#aht)" stroke-linecap="round"/><text x="72.0" y="22.0" text-anchor="middle" fill="currentColor" style="font-style:italic;">z</text><line x1="60.0" y1="300.0" x2="404.0" y2="300.0" stroke="var(--muted)" stroke-width="1.2" marker-end="url(#aht)" stroke-linecap="round"/><text x="408.0" y="304.0" text-anchor="start" fill="currentColor" style="font-style:italic;">r</text><text x="54.0" y="194.0" text-anchor="end" fill="var(--muted)" style="font-size:11px;">z = 0</text><rect x="300.0" y="130.0" width="40.0" height="120.0" fill="var(--accent)" fill-opacity="0.10" stroke="currentColor" stroke-width="1.6"/><line x1="288.0" y1="146.0" x2="288.0" y2="234.0" stroke="var(--hi)" stroke-width="2" marker-end="url(#aht)" stroke-linecap="round"/><line x1="352.0" y1="234.0" x2="352.0" y2="146.0" stroke="var(--hi)" stroke-width="2" marker-end="url(#aht)" stroke-linecap="round"/><line x1="306.0" y1="262.0" x2="334.0" y2="262.0" stroke="var(--hi)" stroke-width="2" marker-end="url(#aht)" stroke-linecap="round"/><line x1="334.0" y1="118.0" x2="306.0" y2="118.0" stroke="var(--hi)" stroke-width="2" marker-end="url(#aht)" stroke-linecap="round"/><text x="280.0" y="154.0" text-anchor="end" fill="var(--hi)" style="font-size:12px;">I along −ẑ</text><text x="360.0" y="154.0" text-anchor="start" fill="var(--hi)" style="font-size:12px;">I along +ẑ</text><circle cx="320.0" cy="160.0" r="6" fill="none" stroke="var(--accent)" stroke-width="1.4"/><circle cx="320.0" cy="160.0" r="1.8" fill="var(--accent)" stroke="none"/><circle cx="320.0" cy="220.0" r="6" fill="none" stroke="var(--accent)" stroke-width="1.4"/><circle cx="320.0" cy="220.0" r="1.8" fill="var(--accent)" stroke="none"/><text x="358.0" y="238.0" text-anchor="start" fill="var(--accent)" style="font-size:12px;">H out of page</text><text x="358.0" y="253.0" text-anchor="start" fill="var(--accent)" style="font-size:12px;">(−φ̂ here)</text><circle cx="330.0" cy="190.0" r="3" fill="var(--accent2)"/><line x1="60.0" y1="70.0" x2="320.0" y2="70.0" stroke="var(--accent2)" stroke-width="1.6" stroke-dasharray="5 4" stroke-linecap="round"/><circle cx="320.0" cy="70.0" r="3.5" fill="var(--accent2)"/><text x="328.0" y="64.0" text-anchor="start" fill="var(--accent2)" style="font-size:12px;">P (r = 6.5 cm, z = 3 cm)</text><text x="188.0" y="62.0" text-anchor="middle" fill="var(--accent2)" style="font-size:11.5px;">disk of the circle through P: no wire crosses it</text><line x1="60.0" y1="190.0" x2="330.0" y2="190.0" stroke="var(--accent2)" stroke-width="1.2" stroke-dasharray="5 4" stroke-linecap="round"/><text x="68.0" y="184.0" text-anchor="start" fill="var(--accent2)" style="font-size:11px;">disk of a core circle: N wires cross it</text><text x="294.0" y="280.0" text-anchor="end" fill="currentColor" style="font-size:12px;">a = 6 cm</text><text x="346.0" y="280.0" text-anchor="start" fill="currentColor" style="font-size:12px;">b = 7 cm</text><text x="380.0" y="134.0" text-anchor="start" fill="currentColor" style="font-size:12px;">h = 3 cm</text></svg>
<figcaption>The toroid cut by the half-plane φ = 0 (drawn for this page, not part of the question). One turn carries I down the inner wall, outward along the bottom, up the outer wall and inward along the top. Inside the core <strong>H</strong> points out of the page, which is −φ̂ here. The dashed lines are the flat disks of two Amperian circles seen edge-on: the one at core height is crossed by the N inner-wall wires; the one through P passes above the winding and is crossed by none.</figcaption>
</figure>

Try it yourself before reading on.

## The plan

> [!recipe] Route
> 1. For each distribution in (a), let symmetry fix the direction of $\mathbf{H}$, pick the path along which $\lvert\mathbf{H}\rvert$ is constant, and see how $I_{\text{enc}}$ grows with the path size.
> 2. Toroid: a circle of radius $r$ inside the core, traversed along $+\hat\phi$. Count the wires through its flat disk with signs (right-hand rule: $+\hat z$ counts positive). Then $2\pi r\,H_\phi = I_{\text{enc}}$.
> 3. Flux: integrate $B_\phi = \mu_0H_\phi$ over the rectangle. The $1/r$ profile gives a logarithm.
> 4. Point P: the same circle-and-disk count, now at a height where the disk misses the core.
> 5. $\mathbf{A}$: read the Coulomb integral. Each current element adds a vector along itself with a positive weight.

## Solution

### (a) Field shapes

Each item is a symmetry argument plus a count of enclosed current.

1. **Small loop, far on its axis: $\propto 1/r^3$ (E).** The on-axis result of [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential#6-the-current-loop-and-the-magnetic-dipole|Lecture 13 §6]] is $H_z = Ia^2/[2(a^2+z^2)^{3/2}]$. For $\lvert z\rvert \gg a$ this is $Ia^2/(2\lvert z\rvert^3)$: a dipole.
2. **Toroid core: $\propto 1/r$ (C).** A circle inside the core encloses the $N$ inner-wall wires, so $2\pi r\,\lvert H_\phi\rvert = NI$ and $\lvert H_\phi\rvert = NI/(2\pi r)$.
3. **Outside a coax: zero (F).** A circle outside both conductors encloses $I - I = 0$, and symmetry makes $H_\phi$ constant on it, so $H_\phi = 0$.
4. **Between opposite sheets: uniform (B).** Each sheet gives $J_s/2$ on both sides, independent of distance ([[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential#1-the-current-sheet|Lecture 13 §1]]). Between the sheets the two contributions point the same way and add to $J_s$.
5. **Outside opposite sheets: zero (F).** Outside, the two $J_s/2$ contributions point opposite ways and cancel.

No item in this variant gives $1/r^2$. That is the point-charge law; there is no magnetic charge to produce it.

**(a): E, C, F, B, F.**

### (b) $H_\phi$ inside the core, and the flux through one turn

**Why a circle works.** The winding looks the same after any rotation about the $z$ axis, and its currents have no $\hat\phi$ part. So $\mathbf{H} = H_\phi(r, z)\hat\phi$, and $H_\phi$ is the same at every point of a circle centred on the $z$ axis. Take such a circle of radius $r$ at $z = 0$, inside the core, and go around it along $+\hat\phi$. Then $\oint\mathbf{H}\cdot d\mathbf{l} = 2\pi r\,H_\phi$.

**Count the enclosed current.** The circle is counterclockwise seen from $+z$, so by the right-hand rule current along $+\hat z$ through its flat disk counts positive. The disk (radius $r$, with $a < r < b$) is crossed by the $N$ inner-wall wires only. Each carries $I$ along $-\hat z$. So $I_{\text{enc}} = -NI$.

$$
H_\phi = \frac{I_{\text{enc}}}{2\pi r} = \frac{-NI}{2\pi r} = \frac{-(800)(1\ \mathrm{A})}{2\pi(0.0675\ \mathrm{m})} = -1886\ \mathrm{A/m}.
$$

The minus sign means $\mathbf{H}$ circles clockwise seen from $+z$. Check it with the right hand on one turn: on the outer wall the current goes up ($+\hat z$), across the top inward, down the inner wall. In the half-plane $\phi = 0$ this loop runs counterclockwise as drawn in the figure, so its field inside points out of the page, which is $-\hat\phi$ there.

**$H_\phi = -1886\ \mathrm{A/m}$.**

**The flux.** $B_\phi = \mu_0H_\phi$ is not uniform over the cross-section: it falls as $1/r$. So integrate over the rectangle, with $d\mathbf{S} = \hat\phi\,dr\,dz$:

$$
\Psi = \int_{-h/2}^{h/2}\!\int_a^b \frac{-\mu_0NI}{2\pi r}\,dr\,dz = -\frac{\mu_0NIh}{2\pi}\ln\frac{b}{a}.
$$

With $\mu_0/(2\pi) = 2\times10^{-7}\ \mathrm{H/m}$ and $\ln(7/6) = 0.1542$:

$$
\Psi = -(2\times10^{-7})(800)(1)(0.03)(0.1542)\ \mathrm{Wb} = -7.399\times10^{-7}\ \mathrm{Wb} = -0.7399\ \mu\mathrm{Wb}.
$$

Here $b/a = 1.17$, so $B$ times the area at the mid-radius would be close (within about 0.2 %), but the log form is the exact one. The sign is negative because $\mathbf{B}$ points along $-\hat\phi$ and the normal along $+\hat\phi$.

**$\Psi = -0.7399\ \mu\mathrm{Wb}$.**

### (c) The field at P, above the core

Take the circle through P: radius $r = 6.5\ \mathrm{cm}$, centred on the $z$ axis, at height $z = 3\ \mathrm{cm}$. The core only reaches $z = h/2 = 1.5\ \mathrm{cm}$. So the flat disk bounded by this circle passes above the whole winding, and no wire crosses it: $I_{\text{enc}} = 0$. The same rotational symmetry as in (b) makes $H_\phi$ constant on the circle, so $2\pi r\,H_\phi = 0$ and $\mathbf{H} = 0$.

Each option:

- *"$\mathbf{H} = 0$, no wire pierces the disk."* **Correct.** This is the count above.
- *"$\mathbf{H} = 0$, $N$ inner and $N$ outer wires cancel."* Wrong reasoning, right value. That count belongs to a circle beyond the outer wall at core height ($r > b$, $\lvert z\rvert < h/2$). At $z = 3\ \mathrm{cm}$ the disk crosses no wire at all.
- *"$\lvert\mathbf{H}\rvert \approx 1959\ \mathrm{A/m}$."* Wrong. That is $NI/(2\pi r)$ at $r = 6.5\ \mathrm{cm}$, valid only inside the core, where the disk is crossed by the inner-wall wires.
- *"$\mathbf{H} \ne 0$, positive on part of the circle and negative on the rest."* Wrong. Symmetry forbids $H_\phi$ from varying around the circle.
- *"Small but not zero, a dipole field."* Wrong. Each rectangular turn's moment points along $\pm\hat\phi$, and around the ring they add to zero. For the ideal toroid the field outside the core is exactly zero.

A Biot–Savart sum over the 800 discrete turns (in the check script) gives $\lvert\mathbf{H}\rvert \approx 0.02\ \mathrm{A/m}$ at P against $1886\ \mathrm{A/m}$ in the core.

**(c): $\mathbf{H} = 0$, because no wire pierces the disk.**

### (d) Direction of $\mathbf{A}$ near the wire

Read the integral. Each current element $I\,d\mathbf{l}'$ adds $\mu_0I\,d\mathbf{l}'/(4\pi R)$: a vector **along the element itself**, with a positive weight $1/R$. Near the wire its own elements dominate, and they all point along $-\hat x$. So $\mathbf{A}$ points along $-\hat x$, parallel to the current.

- *Along $+\hat x$:* wrong. The weight is positive, so there is no reversal. $\lvert\mathbf{A}\rvert$ falls off away from the wire, and that fall-off is what gives a curl circling the wire in the right-hand sense.
- *Around the wire:* wrong. That is $\mathbf{B} = \nabla\times\mathbf{A}$, not $\mathbf{A}$.
- *Radial:* wrong. No current flows radially, and $\mathbf{A}$ only collects vectors parallel to the current.
- *Zero:* wrong. $\mathbf{A} = A_x(\rho)\hat x$ has zero divergence already, since it does not change along $x$. The Coulomb gauge does not force it to vanish.

**(d): along $-\hat x$, parallel to the current.**

### (e) Select all

1. *$\lvert\mathbf{H}\rvert$ uniform over the cross-section.* **False.** $\lvert H_\phi\rvert = NI/(2\pi r)$ is $b/a = 1.17$ times larger at the inner wall than at the outer wall.
2. *Each Cartesian component obeys Poisson's equation in the Coulomb gauge.* **True.** $\nabla\times\nabla\times\mathbf{A} = \nabla(\nabla\cdot\mathbf{A}) - \nabla^2\mathbf{A} = \mu_0\mathbf{J}$, and the first term is zero in this gauge, leaving $\nabla^2\mathbf{A} = -\mu_0\mathbf{J}$ ([[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential#5-the-vector-potential|Lecture 13 §5]]).
3. *Unit Wb/m.* **True.** $\mathbf{B} = \nabla\times\mathbf{A}$ has the units of $\mathbf{A}$ per metre, and $1\ \mathrm{T} = 1\ \mathrm{Wb/m^2}$.
4. *$\mathbf{B} = 0$ in a region implies $\mathbf{A} = 0$ there.* **False.** Any gradient $\nabla\lambda$ has zero curl. Outside an ideal solenoid $\mathbf{B} = 0$, yet $\oint\mathbf{A}\cdot d\mathbf{l}$ around it equals the flux inside, so $\mathbf{A} \ne 0$.
5. *Ampère's law alone gives $\mathbf{H}$ for any distribution.* **False.** One circulation is one number. It gives $\mathbf{H}$ only when symmetry fixes the direction and makes $\lvert\mathbf{H}\rvert$ constant along the path.

**(e): statements 2 and 3 are true.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | field shapes, items 1–5 | $1/r^3$; $1/r$; zero; uniform; zero |
| (b) | $H_\phi$ at $r = 6.75\ \mathrm{cm}$ | $-1886\ \mathrm{A/m}$ |
| (b) | $\Psi$ through one turn | $-0.7399\ \mu\mathrm{Wb}$ |
| (c) | $\mathbf{H}$ at P | $0$: no wire pierces the disk |
| (d) | direction of $\mathbf{A}$ | $-\hat x$, parallel to the current |
| (e) | true statements | 2 (Poisson) and 3 (Wb/m) |

## Traps

> [!trap] What this question is built to catch
> - **Dropping the sign.** $I_{\text{enc}}$ is signed by the right-hand rule. Here the inner-wall current is along $-\hat z$, so $H_\phi$ and $\Psi$ are negative.
> - **$B\times$ area for the flux.** $B$ varies as $1/r$ across the core. The exact flux has $\ln(b/a)$.
> - **Using $NI/(2\pi r)$ outside the core.** It holds only for $a < r < b$ and $\lvert z\rvert < h/2$. Above the core, in the hole, or beyond the outer wall, $\mathbf{H} = 0$.
> - **Right answer, wrong count.** Above the core and in the hole, no wire crosses the disk. Only beyond the outer wall do $N$ wires each way cancel.
> - **Confusing $\mathbf{A}$ with $\mathbf{B}$.** Near a wire $\mathbf{A}$ is along the current; $\mathbf{B}$ circles it.
> - **Thinking $\mathbf{B} = 0$ means $\mathbf{A} = 0$.** $\mathbf{A}$ is fixed only up to a gradient.

## How the variants differ

`server.py` randomizes:

- **(a)** five statements drawn from a pool of 14 symmetric distributions (straight wire inside and outside, sheet, slab inside and outside, solenoid inside and outside, toroid core and outside, coax gap and outside, far loop axis, two opposite sheets between and outside), with at least four different answers. The method is the same: symmetry, path, enclosed current. The $1/r^2$ option is never correct.
- **(b)** $N$, $I$, $a$, $b$, $h$, the field radius (a quarter, half or three quarters of the way across the core), and the winding sense. With the inner-wall current along $+\hat z$ both $H_\phi$ and $\Psi$ come out positive; with $-\hat z$ (as here) both are negative.
- **(c)** where P sits. **Central hole** ($r < a$): no wire crosses the disk. **Beyond the outer wall** ($r > b$, $z = 0$): $N$ wires each way, net zero, so the "cancel" option is the correct one there. **Above the core** (this variant): no wire crosses the disk. The $1959$-type distractor is always $NI/(2\pi r_P)$.
- **(d)** the wire's axis ($x$, $y$ or $z$) and direction. The answer is always "parallel to the current".
- **(e)** five statements drawn from a pool of 13 (on $\nabla\cdot\nabla\times\mathbf{A} = 0$, gauge freedom, Poisson's equation, units, Stokes for $\mathbf{A}$, the toroid's $h$ dependence and its inner/outer field ratio, and the false ones listed here), with one to four true.

## Related

- [[2-magnetostatics/12-magnetic-force-biot-savart-and-amperes-law#4-ampères-law-the-circulation-of-b|Lecture 12 §4, Ampère's law]] and [[2-magnetostatics/12-magnetic-force-biot-savart-and-amperes-law#6-ampère-at-work-the-coaxial-cable|§6, the coax]]
- [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential#3-the-solenoid|Lecture 13 §3, the solenoid]] and [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential#5-the-vector-potential|§5, the vector potential]]
- [[concepts/solenoids-and-toroids|Solenoids and toroids]] · [[concepts/amperes-law|Ampère's law]] · [[concepts/vector-potential|Vector potential]] · [[concepts/current-sheets-and-slabs|Current sheets and slabs]]
- Practice: [[practice/13-current-sheets-solenoids-and-vector-potential#134-toroid-with-rectangular-cross-section|13.4 Toroid with rectangular cross-section]] · [[practice/15-inductance-and-magnetic-energy#159-toroid-with-a-two-layer-core|15.9 Toroid with a two-layer core]]
- [[0-toolkit/05-lectures-11-20-summary#3-magnetostatics-lectures-1213|Lectures 11–20 summary §3]] · [[exams/exam-2|Exam 2]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
