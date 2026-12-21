---
title: "From a vector potential to B, the current, and E"
description: "Worked variant (seed 3282) of the PrairieLearn question `vector-potential-sheet`: for A = k y² z-hat, the divergence, B = curl A at two points, the volume current from curl H, its direction, and E = -∂A/∂t when the potential ramps in time."
tags: [prairielearn, worked-variant, magnetostatics, exam-2]
aliases: ["vector-potential-sheet"]
---

This is the PrairieLearn question `magnetostatics/vector-potential-sheet`. It appears in **Practice 6 · Exam-style problems, Lectures 11–19** and in the "Ampère's law and the vector potential" pool of **Practice Exam 1 · Practice exam, Lectures 11–19**. It draws on [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential#5-the-vector-potential|Lecture 13 §5]] (the vector potential, $\nabla^2\mathbf{A} = -\mu_0\mathbf{J}$) and [[2-magnetostatics/15-inductance-magnetic-energy-and-the-potentials#6-the-potentials-when-fields-vary-in-time|Lecture 15 §6]] ($\mathbf{E} = -\nabla\Phi - \partial\mathbf{A}/\partial t$). This page solves one variant, seed 3282. The variants on [pl.vops.ch](https://pl.vops.ch) have different numbers and orientations, and half of them are a different case: $\mathbf{A} = k\,\lvert u\rvert\,\hat a$ instead of $k\,u^2\,\hat a$. That case is a current *sheet* on the plane $u = 0$ (hence the question's name), and part (c) then asks for a surface current from the jump in $\mathbf{H}$. This variant is the $u^2$ case: a uniform volume current.

## The variant (seed 3282)

In a region of free space ($\mu_0 = 4\pi\times10^{-7}\ \mathrm{H/m}$) the magnetic vector potential is

$$
\mathbf{A} = -6\,y^2\,\hat{z}\ \ \mathrm{mWb/m}\qquad(\text{coordinates in metres}),
$$

that is, $\mathbf{A} = k\,y^2\,\hat{z}$ with $k = -6\ \mathrm{mT/m}$. It is static except in part (e). Two field points: $P_1 = (0.2,\ 0.2,\ 0.6)\ \mathrm{m}$ and $P_2 = (1,\ -0.3,\ -0.5)\ \mathrm{m}$.

**(a)** What is $\nabla\cdot\mathbf{A}$?

1. $\nabla\cdot\mathbf{A} = -12\,y$ mT (with $y$ in m)
2. It cannot be zero, because $\lvert\mathbf{A}\rvert$ grows without bound with distance from the plane $y = 0$.
3. $\nabla\cdot\mathbf{A} = -12$ mT/m
4. $\nabla\cdot\mathbf{A} = 0$ everywhere: this $\mathbf{A}$ is in the Coulomb gauge.

**(b)** Find $\mathbf{B} = \nabla\times\mathbf{A}$ at $P_1$ and at $P_2$, component by component, in mT. Six boxes: $B_x$, $B_y$, $B_z$ at $P_1$, then at $P_2$.

**(c)** This $\mathbf{B}$ is produced by a volume current density $\mathbf{J}$. Use $\nabla\times\mathbf{H} = \mathbf{J}$ (with $\mathbf{H} = \mathbf{B}/\mu_0$) to find its magnitude $\lvert\mathbf{J}\rvert$, in kA/m².

**(d)** In which direction does that current flow?

1. $\pm\hat{x}$: along the field lines of $\mathbf{B}$
2. $-\hat{z}$: parallel to $\mathbf{A}$
3. $+\hat{z}$ for $y > 0$ and $-\hat{z}$ for $y < 0$: it reverses where $\mathbf{B}$ does
4. $+\hat{z}$: antiparallel to $\mathbf{A}$
5. $\pm\hat{y}$: straight across the planes $y = $ const

**(e)** Now let the strength of the potential ramp steadily in time, $\mathbf{A}(t) = (-6 + 20\,t)\,y^2\,\hat{z}$ mWb/m ($t$ in seconds), that is $dk/dt = 20\ \mathrm{mT/(m\,s)}$, with scalar potential $\Phi = 0$. Find the component of $\mathbf{E}$ along $\hat{z}$ at $P_1$, in mV/m.

Try it yourself before reading on.

## The plan

> [!recipe] One component, one variable
> 1. **Read the structure.** $\mathbf{A}$ has one component, $A_z$, and it depends only on $y$. Every derivative below is either zero or $d/dy$.
> 2. **Divergence**: $\nabla\cdot\mathbf{A} = \partial A_z/\partial z$.
> 3. **Curl**: write out the components of $\nabla\times\mathbf{A}$; only the one along the third axis, $x$, survives: $B_x = \partial A_z/\partial y$. Evaluate it at each point (only $y$ matters).
> 4. **Current**: $\mathbf{H} = \mathbf{B}/\mu_0$, then $J_z = (\nabla\times\mathbf{H})_z = -dH_x/dy$. Cross-check with $\nabla^2\mathbf{A} = -\mu_0\mathbf{J}$ (mind the minus sign).
> 5. **Time-varying part**: $\mathbf{E} = -\nabla\Phi - \partial\mathbf{A}/\partial t$ with $\Phi = 0$.

## Solution

**Units.** $k$ is in mT/m and coordinates are in m, so $A$ is in mT·m = mWb/m. A derivative with respect to a coordinate in metres then gives mT, and a time derivative gives mWb/(m·s) = mV/m.

### (a) The divergence

$$
\nabla\cdot\mathbf{A} = \frac{\partial A_x}{\partial x} + \frac{\partial A_y}{\partial y} + \frac{\partial A_z}{\partial z} = 0 + 0 + \frac{\partial}{\partial z}\left(-6\,y^2\right) = 0 .
$$

$A_z$ does not depend on $z$, so the divergence is zero at every point. This $\mathbf{A}$ is in the Coulomb gauge.

1. Wrong. $-12\,y$ is $\partial A_z/\partial y$. That derivative belongs in the curl (it is $B_x$), not in the divergence.
2. Wrong. $\mathbf{A}$ grows along $\hat y$, but it points along $\hat z$ and does not change along $\hat z$. Growth in size says nothing about the divergence.
3. Wrong. $-12$ mT/m is $\partial^2A_z/\partial y^2 = \nabla^2A_z$, the quantity that gives the current in (c).
4. **Right.**

Answer: **option 4**.

### (b) $\mathbf{B} = \nabla\times\mathbf{A}$ at the two points

Write out the three components:

$$
\begin{aligned}
B_x &= \frac{\partial A_z}{\partial y} - \frac{\partial A_y}{\partial z} = \frac{d}{dy}\left(-6\,y^2\right) - 0 = -12\,y\ \mathrm{mT},\\
B_y &= \frac{\partial A_x}{\partial z} - \frac{\partial A_z}{\partial x} = 0 - 0 = 0,\\
B_z &= \frac{\partial A_y}{\partial x} - \frac{\partial A_x}{\partial y} = 0 - 0 = 0 .
\end{aligned}
$$

$B_y$ vanishes because $A_z$ does not depend on $x$. $B_z$ vanishes because $\mathbf{A}$ has no $x$- or $y$-component. So $\mathbf{B} = -12\,y\,\hat x$ mT: it points along $\pm\hat x$, depends only on $y$, and reverses across the plane $y = 0$. Only the $y$-coordinate of each point matters:

- $P_1$, $y = 0.2$ m: $B_x = -12(0.2) = -2.4$ mT, $B_y = B_z = 0$.
- $P_2$, $y = -0.3$ m: $B_x = -12(-0.3) = +3.6$ mT, $B_y = B_z = 0$.

At $P_1$: $B_x = $ **−2.4 mT**, $B_y = $ **0**, $B_z = $ **0**. At $P_2$: $B_x = $ **3.6 mT**, $B_y = $ **0**, $B_z = $ **0**.

### (c) The current density

Divide by $\mu_0$:

$$
H_x = \frac{B_x}{\mu_0} = \frac{-12\times10^{-3}\ \mathrm{T/m}}{4\pi\times10^{-7}\ \mathrm{H/m}}\;y = -9549\,y\ \mathrm{A/m}\qquad(y\ \text{in m}).
$$

$\mathbf{H}$ has only an $x$-component that depends only on $y$. Of the three components of $\nabla\times\mathbf{H}$, only the $z$-component contains $\partial H_x/\partial y$:

$$
J_z = (\nabla\times\mathbf{H})_z = \frac{\partial H_y}{\partial x} - \frac{\partial H_x}{\partial y} = 0 - (-9549) = 9549\ \mathrm{A/m^2}.
$$

The other two components are zero. The current density is the same at every point: a uniform volume current filling all space. In general, $\lvert\mathbf{J}\rvert = 2\lvert k\rvert/\mu_0$.

**Cross-check** with the vector Poisson equation: $\nabla^2A_z = d^2A_z/dy^2 = 2k = -12$ mT/m, and $\nabla^2\mathbf{A} = -\mu_0\mathbf{J}$ gives $J_z = -(-12\times10^{-3})/\mu_0 = +9549$ A/m². Same.

$\lvert\mathbf{J}\rvert = $ **9.549 kA/m²**.

### (d) The direction of the current

From (c), $J_z > 0$: the current flows along $+\hat z$. $\mathbf{A} = -6\,y^2\,\hat z$ points along $-\hat z$ wherever it is nonzero, so $\mathbf{J}$ is antiparallel to $\mathbf{A}$. This is the sign of $\nabla^2\mathbf{A} = -\mu_0\mathbf{J}$: just as $\nabla^2V = -\rho/\epsilon_0$ makes $V$ peak where $\rho > 0$, $A_z$ curves downward (here a parabola opening downward) where $J_z > 0$.

1. Wrong. The current is perpendicular to $\mathbf{B}$ here: $\mathbf{J} = \nabla\times\mathbf{H}$, and $\mathbf{H}$ has only an $x$-component.
2. Wrong. This misses the minus sign in $\nabla^2\mathbf{A} = -\mu_0\mathbf{J}$.
3. Wrong. $\mathbf{J}$ depends on the slope $dH_x/dy$, which is the same on both sides of $y = 0$. It does not depend on the sign of $H_x$.
4. **Right.**
5. Wrong. $\mathbf{H}$ depends only on $y$, so $\nabla\times\mathbf{H}$ has no $y$-component.

Answer: **option 4**.

### (e) $E_z$ at $P_1$ when the potential ramps

With $\Phi = 0$, only the time derivative of $\mathbf{A}$ is left:

$$
\mathbf{E} = -\nabla\Phi - \frac{\partial\mathbf{A}}{\partial t} = -\frac{dk}{dt}\,y^2\,\hat z = -20\,y^2\,\hat z\ \mathrm{mV/m}.
$$

At $P_1$, $y = 0.2$ m: $E_z = -20\,(0.2)^2 = -20(0.04) = -0.8$ mV/m. It is constant in time, because $k$ ramps at a steady rate. This $\mathbf{E}$ and the changing $\mathbf{B}$ satisfy Faraday's law automatically: $\nabla\times\mathbf{E} = -\partial(\nabla\times\mathbf{A})/\partial t = -\partial\mathbf{B}/\partial t$.

$E_z(P_1) = $ **−0.8 mV/m**.

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\nabla\cdot\mathbf{A}$ | option 4: $0$ everywhere (Coulomb gauge) |
| (b) | $B_x$, $B_y$, $B_z$ at $P_1$ | $-2.4$ mT, $0$, $0$ |
| (b) | $B_x$, $B_y$, $B_z$ at $P_2$ | $3.6$ mT, $0$, $0$ |
| (c) | $\lvert\mathbf{J}\rvert$ | $9.549$ kA/m² |
| (d) | direction of $\mathbf{J}$ | option 4: $+\hat z$, antiparallel to $\mathbf{A}$ |
| (e) | $E_z(P_1)$ | $-0.8$ mV/m |

## Traps

> [!trap] What this question is built to catch
> - **Mixing up the three derivatives.** $\partial A_z/\partial z$ is the divergence (zero here); $\partial A_z/\partial y$ is $B_x$; $\partial^2A_z/\partial y^2$ is $\nabla^2A_z$ and gives the current. Options in (a) are built from the wrong two.
> - **The sign of the curl component.** $B_x = +\partial A_z/\partial y$, but $J_z = -\partial H_x/\partial y$. Write the component out each time instead of guessing.
> - **The minus sign in $\nabla^2\mathbf{A} = -\mu_0\mathbf{J}$.** The current is antiparallel to $\mathbf{A}$ here, not parallel.
> - **Thinking $\mathbf{J}$ follows $\mathbf{B}$.** $\mathbf{J}$ is perpendicular to $\mathbf{B}$ and depends on its slope, so it does not reverse where $\mathbf{B}$ does.
> - **Dividing by $\mu_0$.** $\mathbf{J} = \nabla\times\mathbf{H}$, not $\nabla\times\mathbf{B}$. Forgetting $1/\mu_0$ gives $12\times10^{-3}$ instead of $9549$ A/m².
> - **(e) is a time derivative, not a curl.** $\mathbf{E} = -\partial\mathbf{A}/\partial t$ points along $\mathbf{A}$'s axis ($\hat z$) and uses $dk/dt$, not $k$.

## How the variants differ

`server.py` randomizes:

- **The orientation.** $\mathbf{A}$ points along $\hat a$ and depends on the coordinate $u$, with $(a, u)$ one of $(x, y)$, $(y, x)$, $(z, x)$, $(z, y)$; this variant is $(z, y)$. $\mathbf{B}$ then lies along the third axis $c$, with $B_c = \pm dA_a/du$; the sign is that of $(\hat u\times\hat a)\cdot\hat c$. Here $\hat y\times\hat z = +\hat x$, so $B_x = +dA_z/dy$.
- **The case.**
  - $\mathbf{A} = k\,u^2\,\hat a$ (this variant): $\mathbf{B}$ grows linearly with $u$, and the current is a uniform volume current, $\lvert\mathbf{J}\rvert = 2\lvert k\rvert/\mu_0$ in kA/m², antiparallel to $\mathbf{A}$.
  - $\mathbf{A} = k\,\lvert u\rvert\,\hat a$: $\mathbf{B} = \pm k\,\mathrm{sgn}(u)$ is uniform on each side of the plane $u = 0$ and reverses across it. There is no volume current ($\nabla\times\mathbf{H} = 0$ on each side). The current is a sheet on $u = 0$, found from the jump in tangential $\mathbf{H}$, $\mathbf{J}_s = \hat n\times(\mathbf{H}_1 - \mathbf{H}_2)$ with $\hat n$ from side 2 into side 1: $\lvert\mathbf{J}_s\rvert = 2\lvert k\rvert/\mu_0$ in kA/m, again antiparallel to $\mathbf{A}$. Part (a) then adds the option "undefined at the kink", which is wrong: the kink is along $u$, and the divergence differentiates only along $a$.
- **The numbers**: $k$ of either sign (1 to 6 mT for $\lvert u\rvert$, 2 to 10 mT/m for $u^2$), the ramp rate $dk/dt$ of either sign, and the two points ($P_1$ always on the $+u$ side, $P_2$ on the $-u$ side).
- **The order of the options** in (a) and (d) is shuffled.

## Related

- [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential#5-the-vector-potential|Lecture 13 §5, the vector potential]]
- [[2-magnetostatics/15-inductance-magnetic-energy-and-the-potentials#6-the-potentials-when-fields-vary-in-time|Lecture 15 §6, the potentials when fields vary in time]]
- [[concepts/vector-potential|Vector potential]] · [[concepts/curl|Curl]] · [[concepts/divergence|Divergence]] · [[concepts/amperes-law|Ampère's law]] · [[concepts/boundary-conditions|Boundary conditions]] (the sheet case)
- Practice: [[practice/15-inductance-and-magnetic-energy#153-fields-from-given-potentials|15.3 Fields from given potentials]] · [[practice/13-current-sheets-solenoids-and-vector-potential#1310-vector-potentials-of-wire-and-solenoid|13.10 Vector potentials of wire and solenoid]] · [[practice/13-current-sheets-solenoids-and-vector-potential#137-a-slab-with-graded-current|13.7 A slab with graded current]]
- [[0-toolkit/05-lectures-11-20-summary#3-magnetostatics-lectures-1213|Lectures 11–20 summary §3]] (vector potential) · [[0-toolkit/05-lectures-11-20-summary#5-inductance-energy-potentials-lecture-15|§5, potentials]]
- [[0-toolkit/02-vector-calculus-cheatsheet|Vector calculus cheat sheet]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
