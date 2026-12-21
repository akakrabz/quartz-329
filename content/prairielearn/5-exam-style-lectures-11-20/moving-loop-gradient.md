---
title: "A loop moving through a graded magnetic field"
description: "Worked variant (seed 6198) of the PrairieLearn question `moving-loop-gradient`: which mountings of a moving loop change its flux, then the flux, emf, current direction and current of a square loop moving through a static field with a linear gradient."
tags: [prairielearn, worked-variant, magnetostatics, exam-2]
aliases: ["moving-loop-gradient"]
---

This is the PrairieLearn question `magnetostatics/moving-loop-gradient` ("A loop moving through a graded magnetic field: orientation, flux, emf and current"). It appears in **Practice 6 · Exam-style problems, Lectures 11–19**, in the "Faraday's law" pool of **Practice Exam 1 · Practice exam, Lectures 11–19** and in the "Lectures 11–20" pool of **Practice Exam 3 · Final practice exam**. It draws on [[2-magnetostatics/14-faradays-law-and-induced-emf#1-the-law-and-the-flux-it-is-about|Lecture 14 §1]] (the flux), [[2-magnetostatics/14-faradays-law-and-induced-emf#2-moving-loops-the-emf-and-lenz|§2]] (moving loops, the emf and Lenz) and [[2-magnetostatics/14-faradays-law-and-induced-emf#4-motional-emf-the-sliding-bar|§4]] (motional emf). This page solves one variant, seed 6198. The variants on [pl.vops.ch](https://pl.vops.ch) have different numbers and can turn the geometry: the main field, its gradient and the motion lie along other axes, the field and the velocity can have either sign, the circulation $C$ can be counterclockwise, and part (a) draws five mountings from a pool of nine.

## The variant (seed 6198)

A static magnetic field fills the region around the $z$ axis (coordinates in metres):

$$
\mathbf{B} = -B_0\left[\left(1 + \frac{z}{L}\right)\hat{y} + \frac{y}{L}\,\hat{z}\right],\qquad B_0 = 60\ \mu\mathrm{T},\quad L = 5\ \mathrm{m}.
$$

This field has zero divergence and zero curl (the $\hat{z}$ term is what makes the curl vanish), so it can exist in empty space with no currents; on the plane $y = 0$ that term is zero and $\mathbf{B} = -B_0\left(1 + \frac{z}{L}\right)\hat{y}$.

A rigid square wire loop of side $s = 1\ \mathrm{m}$ and total resistance $R = 0.5\ \Omega$ moves with constant velocity $\mathbf{v} = -5\,\hat{z}\ \mathrm{m/s}$ (the "given $\mathbf{v}$"). Its centre starts on the $z$ axis, at $z = -0.5\ \mathrm{m}$ at $t = 0$. The loop stays well inside the region where this formula for $\mathbf{B}$ holds, and its self-inductance is negligible.

<figure class="ece-fig">
<svg viewBox="0 0 300 200" width="300" style="max-width:100%;height:auto" role="img" aria-label="View from +y: the square loop in the plane y = 0 with its circulation C, its velocity, and field markers growing toward +z"> <circle cx="40" cy="28" r="3.0" fill="none" stroke="currentColor"/><path d="M37.9,25.9 L42.1,30.1 M37.9,30.1 L42.1,25.9" stroke="currentColor"/><circle cx="40" cy="172" r="3.0" fill="none" stroke="currentColor"/><path d="M37.9,169.9 L42.1,174.1 M37.9,174.1 L42.1,169.9" stroke="currentColor"/><circle cx="95" cy="28" r="4.1" fill="none" stroke="currentColor"/><path d="M92.1,25.1 L97.9,30.9 M92.1,30.9 L97.9,25.1" stroke="currentColor"/><circle cx="95" cy="172" r="4.1" fill="none" stroke="currentColor"/><path d="M92.1,169.1 L97.9,174.9 M92.1,174.9 L97.9,169.1" stroke="currentColor"/><circle cx="150" cy="28" r="5.2" fill="none" stroke="currentColor"/><path d="M146.3,24.3 L153.7,31.7 M146.3,31.7 L153.7,24.3" stroke="currentColor"/><circle cx="150" cy="172" r="5.2" fill="none" stroke="currentColor"/><path d="M146.3,168.3 L153.7,175.7 M146.3,175.7 L153.7,168.3" stroke="currentColor"/><circle cx="205" cy="28" r="6.3" fill="none" stroke="currentColor"/><path d="M200.5,23.5 L209.5,32.5 M200.5,32.5 L209.5,23.5" stroke="currentColor"/><circle cx="205" cy="172" r="6.3" fill="none" stroke="currentColor"/><path d="M200.5,167.5 L209.5,176.5 M200.5,176.5 L209.5,167.5" stroke="currentColor"/><circle cx="260" cy="28" r="7.4" fill="none" stroke="currentColor"/><path d="M254.8,22.8 L265.2,33.2 M254.8,33.2 L265.2,22.8" stroke="currentColor"/><circle cx="260" cy="172" r="7.4" fill="none" stroke="currentColor"/><path d="M254.8,166.8 L265.2,177.2 M254.8,177.2 L265.2,166.8" stroke="currentColor"/> <line x1="12" y1="100" x2="278" y2="100" stroke="currentColor" stroke-dasharray="6 3 1 3"/> <polygon points="288,100 278,96 278,104" fill="currentColor"/> <text fill="currentColor" x="284" y="92" font-size="12" font-style="italic">z</text> <rect x="110" y="60" width="80" height="80" fill="none" stroke="currentColor" stroke-width="2.5"/> <polygon points="156,60 144,55 144,65" fill="currentColor"/> <text fill="currentColor" x="172" y="54" font-size="12" font-style="italic">C</text> <line x1="100" y1="80" x2="68" y2="80" stroke="currentColor" stroke-width="1.5"/> <polygon points="58,80 68,75 68,85" fill="currentColor"/> <text fill="currentColor" x="74" y="73" font-size="12" font-weight="bold">v</text> <line x1="20" y1="150" x2="20" y2="122" stroke="currentColor"/> <polygon points="20,112 16,122 24,122" fill="currentColor"/> <text fill="currentColor" x="27" y="117" font-size="12" font-style="italic">x</text> <text fill="currentColor" x="150" y="196" font-size="10" text-anchor="middle">view from +y: B points into the page, stronger toward +z</text> </svg>
<figcaption>The variant's figure: view from $+y$, with $z$ to the right and $x$ up. The crosses mark $\mathbf{B}$ into the page (along $-\hat y$), growing toward $+z$; the loop moves left (toward $-z$); the arrow on its top edge shows the circulation $C$, clockwise.</figcaption>
</figure>

**(a)** First consider several ways of mounting and moving the loop (in every case its centre starts on the $z$ axis, at $z = -0.5$ m). Select **every** case in which **no** current is induced.

1. Normal along $\hat{y}$, but moving along $\hat{y}$ instead (same speed), so the loop rises off the plane $y = 0$.
2. Normal along $\hat{y}$, but moving along $\hat{x}$ instead (same speed).
3. Normal along $(\hat{y}+\hat{x})/\sqrt{2}$, moving with the given $\mathbf{v}$.
4. Normal along $\hat{y}$, moving along $(\hat{z}+\hat{x})/\sqrt{2}$ (same speed).
5. Normal along $\hat{x}$ (both $\mathbf{B}$ and $\mathbf{v}$ lie in the loop's plane), moving with the given $\mathbf{v}$.

**(b)** From now on the loop lies in the plane $y = 0$ (normal along $\hat{y}$), with its edges parallel to $\hat{z}$ and $\hat{x}$, and moves with the given $\mathbf{v}$, as in the figure. Its circulation $C$ is **clockwise** as seen from $+y$, so $d\mathbf{S} = -\hat{y}\,dS$. Find the flux through the loop at $t_1 = 0.2\ \mathrm{s}$, in μWb.

**(c)** Find the emf around $C$ (signed: a positive emf drives current along $C$), in μV, and the direction in which the induced current circulates:

1. counterclockwise as seen from $+y$
2. it reverses direction when the loop's centre passes $z = 0$
3. it does not circulate: a static magnetic field cannot induce a current
4. clockwise as seen from $+y$

**(d)** While the loop moves through this field, how does the emf depend on time?

1. It changes in proportion to the field at the loop's centre, $B_0(1 + z_c/L)$, as the loop moves.
2. It reverses sign when the loop's centre passes $z = 0$.
3. It is zero at all times, because $\mathbf{B}$ does not change in time.
4. It is constant: $\Psi$ changes linearly in time, because $\mathbf{B}$ is linear in $z$ and $\mathbf{v}$ is constant.

**(e)** Find the current in the loop, counted positive along $C$, in μA.

Try it yourself before reading on.

## The plan

> [!recipe] Flux at the centre, then differentiate
> 1. **Use the shortcut.** $\mathbf{B}$ is linear in position, so its average over any flat loop is its value at the loop's centre: $\Psi = A\,\hat n\cdot\mathbf{B}(\text{centre})$, exactly.
> 2. **(a): does $\hat n\cdot\mathbf{B}(\text{centre})$ change as the centre moves?** On the $z$ axis $\mathbf{B} = -B_0(1 + z/L)\,\hat y$. A current needs $\hat n$ to have a $y$-component *and* the centre to move along $z$.
> 3. **(b): signs first.** Decide the sign of $\mathbf{B}\cdot d\mathbf{S}$ from $d\mathbf{S} = -\hat y\,dS$, then $\Psi = B_0(1 + z_c/L)\,s^2$ with $z_c$ at $t_1$.
> 4. **(c)–(e):** $\mathcal{E} = -d\Psi/dt$ with $dz_c/dt = v_z$; it is constant. $I = \mathcal{E}/R$. Check the direction with Lenz and with $\oint(\mathbf{v}\times\mathbf{B})\cdot d\mathbf{l}$.

## Solution

**Why the centre value is enough.** Write $\hat n\cdot\mathbf{B}$ near the centre $\mathbf{r}_c$ as a constant plus a term linear in the offset $\mathbf{r} - \mathbf{r}_c$. A square is symmetric about its centre, so the linear term averages to zero over it. The flux is the area times the value at the centre, with no approximation. Units: $B_0$ in μT and areas in m² give flux in μWb.

### (a) Which mountings induce no current

On the $z$ axis, where every centre starts, $\mathbf{B} = -B_0(1 + z/L)\,\hat y$: it has only a $y$-component, and that component changes only with $z$. So for each case ask two things: does $\hat n$ have a $y$-component, and does the centre move along $z$?

1. **No current.** $\hat n = \hat y$, but the centre moves along $y$. $B_y = -B_0(1 + z/L)$ does not depend on $y$, so the flux is constant. Off the plane the field gains a $z$-component, $-B_0y/L$, but that lies in the loop's plane and threads nothing.
2. **No current.** $\hat n = \hat y$, but the centre moves along $x$, and $B_y$ does not depend on $x$.
3. Current flows. $\hat n\cdot\mathbf{B}(\text{centre}) = B_y/\sqrt2$, and the centre moves along $z$, so the flux changes (at $1/\sqrt2$ of the full rate).
4. Current flows. The centre still moves along $z$ (at $5/\sqrt2$ m/s), so $B_y$ at the centre, and the flux, change.
5. **No current.** $\hat n = \hat x$, and $\mathbf{B}$ has no $x$-component anywhere, so the flux is zero at all times.

Answer: **options 1, 2 and 5** (PrairieLearn gives partial credit for each box).

### (b) The flux at $t_1 = 0.2$ s

The centre moves at $-5$ m/s along $z$:

$$
z_c(t_1) = -0.5 + (-5)(0.2) = -1.5\ \mathrm{m}.
$$

On the plane $y = 0$, $\mathbf{B} = -B_0(1 + z/L)\,\hat y$, and $d\mathbf{S} = -\hat y\,dS$. The two minus signs cancel:

$$
\mathbf{B}\cdot d\mathbf{S} = -B_0\left(1 + \frac zL\right)\hat y\cdot\left(-\hat y\,dS\right) = +B_0\left(1 + \frac zL\right)dS.
$$

This is linear in $z$, so the integral over the square is its value at the centre times the area:

$$
\Psi(t_1) = B_0\left(1 + \frac{z_c(t_1)}{L}\right)s^2 = (60)\left(1 - \frac{1.5}{5}\right)(1)^2 = (60)(0.7) = 42\ \mu\mathrm{Wb}.
$$

$\Psi(t_1) = $ **42 μWb**.

### (c) The emf and the direction of the current

In general $\Psi(t) = B_0\,(1 + z_c(t)/L)\,s^2$ with $dz_c/dt = v_z = -5$ m/s. So

$$
\mathcal{E} = -\frac{d\Psi}{dt} = -\frac{B_0\,v_z\,s^2}{L} = -\frac{(60)(-5)(1)^2}{5} = +60\ \mu\mathrm{V}.
$$

The emf is positive, so it drives current along $C$: **clockwise as seen from $+y$**.

**Lenz check.** $\mathbf{B}$ points along $-\hat y$ (into the page in the figure). The loop moves toward smaller $z$, where the field is weaker, so the flux along $-\hat y$ shrinks. The induced current must make its own field along $-\hat y$ inside the loop to make up the loss. With the thumb along $-\hat y$ the fingers curl clockwise as seen from $+y$. Same answer.

**Motional check.** On the plane $y = 0$,

$$
\mathbf{v}\times\mathbf{B} = (-5\,\hat z)\times\left[-B_0\left(1 + \frac zL\right)\hat y\right] = 5B_0\left(1 + \frac zL\right)(\hat z\times\hat y) = -5B_0\left(1 + \frac zL\right)\hat x .
$$

It is parallel to $\hat x$, so only the two edges parallel to $\hat x$ contribute. They sit 1 m apart in $z$, where $B_0(1 + z/L)$ differs by $B_0s/L = 12$ μT. The two edges act like opposing batteries, and the stronger one (the trailing edge, at larger $z$) wins: $\lvert\mathcal{E}\rvert = \lvert v\rvert\,s\,(B_0s/L) = (5)(1)(12) = 60$ μV. Going clockwise, the trailing edge is traversed along $-\hat x$, the direction of $\mathbf{v}\times\mathbf{B}$, so the emf along $C$ is positive.

The options:

1. Wrong. This is the opposite sense: check the sign of the emf against the stated circulation.
2. Wrong. Nothing happens at $z = 0$: the field keeps its sign there, and the flux keeps changing at the same rate.
3. Wrong. A static but nonuniform field still gives a changing flux through a moving loop: motional emf.
4. **Right.**

$\mathcal{E} = $ **60 μV**; the current circulates **clockwise as seen from $+y$** (option 4).

### (d) How the emf depends on time

$\Psi(t) = B_0\,(1 + z_c(t)/L)\,s^2$ is a linear function of $t$, because the field is linear in $z$ and the centre moves at constant speed. Its slope is the same at every instant, so the emf is constant. It depends on the gradient $B_0/L$, not on the field at the loop.

1. Wrong. The *flux* follows the field at the centre. The emf is its rate of change, which depends only on the gradient.
2. Wrong. The field does not change sign at $z = 0$; only its size changes, at a steady rate.
3. Wrong. $\mathbf{B}$ at each fixed point is constant, but the loop moves through a nonuniform field, so the flux it links changes.
4. **Right.**

Answer: **option 4**.

### (e) The current

The self-inductance is negligible, so

$$
I = \frac{\mathcal{E}}{R} = \frac{60\ \mu\mathrm{V}}{0.5\ \Omega} = 120\ \mu\mathrm{A},
$$

positive, so along $C$ (clockwise as seen from $+y$).

$I = $ **120 μA**.

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | mountings with no current | options 1, 2 and 5 |
| (b) | $\Psi(t_1)$ | $42$ μWb |
| (c) | $\mathcal{E}$ along $C$ | $60$ μV |
| (c) | sense of the current | option 4: clockwise as seen from $+y$ |
| (d) | time dependence | option 4: constant |
| (e) | $I$ along $C$ | $120$ μA |

## Traps

> [!trap] What this question is built to catch
> - **"Static field, so no emf."** A loop moving through a nonuniform field links a changing flux. The emf is motional.
> - **The sign of $\Psi$.** Both $\mathbf{B}$ and $d\mathbf{S}$ point along $-\hat y$ here, so $\Psi > 0$. Decide $d\mathbf{S}$ from the stated circulation before computing.
> - **Moving is not enough.** In (a), motion along $x$ or $y$ changes nothing, because $B_y$ varies only along $z$. A tilted normal still sees a changing flux, only less of it.
> - **The emf follows the gradient, not the field.** It is constant in time and does not reverse anywhere along the path.
> - **Lenz opposes the change.** The loop moves into weaker field, so the induced field *supports* $\mathbf{B}$ (along $-\hat y$), which here means clockwise seen from $+y$.

## How the variants differ

`server.py` randomizes:

- **The axes.** The main field is along $\hat b$ and grows along $\hat g$, the axis of motion; $(b, g)$ is one of $(x, y)$, $(x, z)$, $(y, z)$, $(z, y)$. This variant is $(y, z)$, with the third axis $x$. The field is $\pm B_0[(1 + g/L)\hat b + (b/L)\hat g]$; here the sign is $-$.
- **The numbers**: $B_0$ from 20 to 80 μT, $L$ from 2 to 8 m, $s$ from 0.5 to 1.2 m, $R$ from 0.1 to 0.5 Ω, $v = \pm2$ to $\pm6$ m/s, the start position and $t_1$.
- **The circulation** $C$: counterclockwise or clockwise as seen from $+b$. In general $\Psi = \pm B_0(1 + g_c/L)s^2$ and $\mathcal{E} = \mp B_0v\,s^2/L$, with the upper sign when $\mathbf{B}$ (on the plane $b = 0$) and $d\mathbf{S}$ point the same way. The sense of the induced current is fixed by Lenz alone and does not depend on which $C$ is stated. Only the signs of $\mathcal{E}$ and $I$ do.
- **Part (a)** shows five mountings drawn from a pool of nine, with two or three correct:
  - normal along $\hat g$, given $\mathbf{v}$: **no current** ($B_g\propto b$ is positive on half the loop and negative on the other half; $\Psi = 0$);
  - normal along the third axis, given $\mathbf{v}$: **no current** ($\mathbf{B}$ has no component along it);
  - normal along $(\hat g + \hat t)/\sqrt2$, given $\mathbf{v}$: **no current** (no $b$-component in the normal);
  - normal along $\hat b$, moving along the third axis: **no current**;
  - normal along $\hat b$, moving along $\hat b$: **no current**;
  - normal along $\hat b$, given $\mathbf{v}$: current (the largest);
  - normal along $(\hat b + \hat g)/\sqrt2$ or $(\hat b + \hat t)/\sqrt2$, given $\mathbf{v}$: current ($1/\sqrt2$ of it);
  - normal along $\hat b$, moving along $(\hat g + \hat t)/\sqrt2$: current.
- **The order of the options** in (a), (c) and (d) is shuffled.

## Related

- [[2-magnetostatics/14-faradays-law-and-induced-emf#1-the-law-and-the-flux-it-is-about|Lecture 14 §1, the flux]] · [[2-magnetostatics/14-faradays-law-and-induced-emf#2-moving-loops-the-emf-and-lenz|§2, moving loops and Lenz]] · [[2-magnetostatics/14-faradays-law-and-induced-emf#4-motional-emf-the-sliding-bar|§4, motional emf]]
- [[concepts/faradays-law|Faraday's law]] · [[concepts/motional-emf|Motional emf]] · [[concepts/electromotive-force|Electromotive force]] · [[concepts/magnetic-flux|Magnetic flux]]
- [[problems/emf-of-a-loop-moving-near-a-line-current|Worked problem: emf of a loop moving near a line current]]
- Practice: [[practice/14-faradays-law-and-induced-emf#148-square-loop-in-a-graded-field|14.8 Square loop in a graded field]] · [[practice/14-faradays-law-and-induced-emf#149-loop-crossing-a-field-strip|14.9 Loop crossing a field strip]] · [[practice/14-faradays-law-and-induced-emf#141-flux-through-a-tilted-loop|14.1 Flux through a tilted loop]]
- [[0-toolkit/05-lectures-11-20-summary#4-faradays-law-and-emf-lecture-14|Lectures 11–20 summary §4, Faraday's law]] · [[0-toolkit/05-lectures-11-20-summary#11-the-traps-that-cost-the-most-points|§11, the traps]]
- [[exams/exam-2#problem-types-and-traps|Exam 2: problem types and traps]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
