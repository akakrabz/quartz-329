---
title: "Displacement current in a charging capacitor; fields at a perfect conductor"
description: "Worked variant (seed 124) of the PrairieLearn question `displacement-current-pec`: the displacement current and H in an AC-driven capacitor, the two-surface paradox, and the surface current on a perfect conductor."
tags: [prairielearn, worked-variant, waves, displacement-current]
aliases: ["displacement-current-pec"]
---

This page works through the PrairieLearn question `waves/displacement-current-pec`, which is the Lecture 16 question of **Practice 4 · Concept checks, Lectures 12–19**. It draws on [[3-maxwell-and-waves/16-charge-conservation-displacement-current-and-maxwells-equations#2-the-asymmetry-and-maxwells-displacement-current|Lecture 16 §2]] (displacement current) and [[3-maxwell-and-waves/16-charge-conservation-displacement-current-and-maxwells-equations#4-boundary-conditions--same-for-dynamics|Lecture 16 §4]] (boundary conditions at a perfect conductor), with Ampère's law from [[2-magnetostatics/12-magnetic-force-biot-savart-and-amperes-law|Lecture 12]]. It solves one variant (seed 124). The variants on [pl.vops.ch](https://pl.vops.ch) have other numbers. Some are driven by a constant charging current instead of an AC voltage, the conductor may fill a different half-space, and the true/false statements in part (e) are drawn from a pool.

## The variant (seed 124)

A parallel-plate capacitor has two circular plates of radius $a = 4\ \mathrm{cm}$, centred on the $z$ axis, in the planes $z = 0$ (bottom plate) and $z = d = 1\ \mathrm{mm}$ (top plate). The gap is filled with fused quartz ($\epsilon_r = 3.8$, a perfect dielectric, $\mu = \mu_0$). Thin straight leads run along the $z$ axis: one from far below up to the bottom plate, one from the top plate up to far above. Ignore fringing: between the plates $\mathbf{E}$ is uniform and along $\hat z$, and outside the gap $\mathbf{E} = 0$. A generator holds the potential of the top plate relative to the bottom plate at $v(t) = V_0\cos\omega t$ with $V_0 = 20\ \mathrm{V}$ and $f = \omega/2\pi = 500\ \mathrm{kHz}$ (the capacitor is tiny compared with the wavelength, so the uniform-field picture holds). Evaluate the fields at $t_1 = 1.1\ \mu\mathrm{s}$.

Sign conventions: $\partial D_z/\partial t$ is positive along $+\hat z$. $H_\phi$ is positive along $+\hat\phi$, i.e. counterclockwise as seen from $+z$. $i$ is the current in the lower lead, counted positive along $+\hat z$. Use $\epsilon_0 = 8.854\times10^{-12}\ \mathrm{F/m}$.

**(a)** The displacement current density $\partial D_z/\partial t$ in the gap at $t = t_1$, in $\mathrm{A/m^2}$.

**(b)** $H_\phi$ in the mid-plane $z = d/2$, at $r_1 = 1.6\ \mathrm{cm}$ (between the plates) and at $r_2 = 5\ \mathrm{cm}$ (beyond their edge), at the same instant, in $\mathrm{mA/m}$.

**(c)** Let $C$ be the circle of radius $8\ \mathrm{cm}$ centred on the axis in the plane $z = -20\ \mathrm{mm}$ (around the lower lead, below the bottom plate), traversed counterclockwise as seen from $+z$. $S_1$ is the flat disk bounded by $C$. $S_2$ is a cup-shaped surface bounded by $C$ whose bottom lies inside the gap, so that $S_1$ and $S_2$ together enclose the bottom plate; $S_2$ touches neither the plates nor the leads. Which statement is correct? (The letters follow the order rendered for this seed; PrairieLearn may shuffle it.)

- **A.** $S_1$ carries the conduction current $i$ of the lead and no displacement current; no charge crosses $S_2$, but the displacement current through it, $\int_{S_2}\partial\mathbf{D}/\partial t\cdot d\mathbf{S}$, equals $i$. Both give $\oint_C\mathbf{H}\cdot d\mathbf{l} = i$.
- **B.** $S_1$ gives $\oint_C\mathbf{H}\cdot d\mathbf{l} = i$ and $S_2$ gives 0: the result depends on the surface, so Ampère's law cannot be used for a charging capacitor.
- **C.** Both give 0: no current gets through a capacitor, so there is no magnetic field around its leads.
- **D.** Both give $i$, because charge leaks through the dielectric and crosses $S_2$ as a conduction current.
- **E.** $S_1$ gives $i$ but $S_2$ gives only $\epsilon_0\pi a^2\,\partial E_z/\partial t = i/\epsilon_r$, so the two surfaces disagree unless the gap is empty.

**(d)** A separate situation, with fields that vary in time: a perfect conductor fills the half-space $z \gt 0$, with free space in $z \lt 0$. At one instant, at a point on its surface, the magnetic field just outside is $\mathbf{H}_1 = 2\,\hat x + 5\,\hat y\ \mathrm{A/m}$. Find the surface current density $\mathbf{J}_s$ at that point: $J_{s,x}$, $J_{s,y}$, $J_{s,z}$ in $\mathrm{A/m}$. (Medium 1 is the free space, medium 2 the conductor; $\hat n$ points from medium 2 into medium 1, i.e. out of the conductor.)

**(e)** Select all the true statements.

1. Filling the gap with a dielectric of larger $\epsilon_r$, with the same applied voltage $v(t)$, would increase the displacement current density in the gap.
2. Inside a perfect conductor, where $\mathbf{E} = 0$, Faraday's law rules out any time-varying $\mathbf{B}$.
3. In the capacitor's gap, $\lvert H_\phi\rvert$ is largest on the axis, $r = 0$.
4. For time-varying fields, $\mathbf{E}$ just outside a perfect conductor may have a tangential component, because the static argument based on $\oint\mathbf{E}\cdot d\mathbf{l} = 0$ no longer applies.
5. The displacement current in the capacitor's gap is carried by charges that cross from one plate to the other.

Try it on paper before reading on.

## The plan

> [!recipe] Route
> 1. Get $E_z$ in the gap from the plate voltage, minding which plate is at the higher potential. Then $D_z = \epsilon_0\epsilon_rE_z$, and differentiate in time.
> 2. Apply Ampère–Maxwell to a circle in the mid-plane, using the flat disk it bounds. Only the part of the disk inside the plates carries displacement current.
> 3. For the two surfaces on one loop, ask what crosses each one: conduction current through $S_1$, displacement current through $S_2$. Gauss's law shows the two are equal.
> 4. At the perfect conductor, draw $\hat n$ out of the metal first. Then $\mathbf{J}_s = \hat n\times\mathbf{H}_1$, written out in components.
> 5. Judge each statement against steps 1–4.

## Solution

### (a) The displacement current density

The field points from high to low potential. With $v = V_{\text{top}} - V_{\text{bottom}}$ and a uniform field across the gap,

$$
E_z = -\frac{V_{\text{top}} - V_{\text{bottom}}}{d} = -\frac{V_0\cos\omega t}{d}.
$$

The gap holds a dielectric, so the flux density is $D_z = \epsilon_0\epsilon_rE_z$. The displacement current density is its time derivative:

$$
\frac{\partial D_z}{\partial t} = \frac{\epsilon_0\epsilon_rV_0\,\omega}{d}\,\sin\omega t.
$$

The numbers: $\omega = 2\pi(5\times10^{5}) = 3.142\times10^{6}\ \mathrm{rad/s}$. The period is $T = 2\ \mu\mathrm{s}$, so $t_1 = 1.1\ \mu\mathrm{s} = 0.55\,T$ and $\omega t_1 = 1.1\pi = 3.456\ \mathrm{rad}$, with $\sin(1.1\pi) = -0.3090$. The amplitude is

$$
\frac{\epsilon_0\epsilon_rV_0\,\omega}{d} = \frac{(8.854\times10^{-12})(3.8)(20)(3.142\times10^{6})}{1\times10^{-3}} = 2.114\ \mathrm{A/m^2},
$$

so

$$
\frac{\partial D_z}{\partial t}\Big|_{t_1} = (2.114)(-0.3090) = -0.6533\ \mathrm{A/m^2}.
$$

$\epsilon_r$ matters here because the voltage is prescribed: $E$ is fixed by $v/d$, so $D = \epsilon E$ and its rate of change grow with $\epsilon_r$.

**$\partial D_z/\partial t = -0.6533\ \mathrm{A/m^2}$.**

### (b) $H_\phi$ inside and beyond the plates

Take a circle of radius $r$ in the mid-plane, centred on the axis and traversed counterclockwise from $+z$. Use the flat disk it bounds, with normal $+\hat z$ by the right-hand rule. No conduction current crosses that disk. The displacement current through it is $\partial D_z/\partial t$ times the part of the disk that lies between the plates, $\pi\min(r, a)^2$. By symmetry $H_\phi$ is the same all round the circle, so

$$
2\pi r\,H_\phi = \pi\min(r,a)^2\,\frac{\partial D_z}{\partial t}.
$$

Inside ($r_1 = 1.6\ \mathrm{cm} \lt a$):

$$
H_\phi(r_1) = \frac{r_1}{2}\,\frac{\partial D_z}{\partial t} = \frac{0.016\ \mathrm{m}}{2}\,(-0.6533\ \mathrm{A/m^2}) = -5.226\times10^{-3}\ \mathrm{A/m}.
$$

Beyond the edge ($r_2 = 5\ \mathrm{cm} \gt a$), only the area $\pi a^2$ counts:

$$
H_\phi(r_2) = \frac{a^2}{2r_2}\,\frac{\partial D_z}{\partial t} = \frac{(0.04)^2}{2(0.05)}\,(-0.6533) = -10.45\times10^{-3}\ \mathrm{A/m}.
$$

Check: the total displacement current is $i = \pi a^2\,\partial D_z/\partial t = -3.284\ \mathrm{mA}$, and $i/(2\pi r_2) = -10.45\ \mathrm{mA/m}$. Outside the plates the field is the same as around the lead itself. The minus signs mean $\mathbf{H}$ circulates clockwise seen from $+z$ at this instant.

**$H_\phi(r_1) = -5.226\ \mathrm{mA/m}$, $H_\phi(r_2) = -10.45\ \mathrm{mA/m}$.**

### (c) Two surfaces on one loop

- $S_1$, the flat disk, is pierced by the lead, so the conduction current $i$ crosses it. It lies outside the gap, where $\mathbf{E} = 0$, so no displacement current crosses it. Ampère–Maxwell gives $\oint_C\mathbf{H}\cdot d\mathbf{l} = i$.
- $S_2$, the cup, is pierced by nothing, so no conduction current crosses it. Its bottom lies in the gap, where $\partial\mathbf{D}/\partial t \ne 0$. $S_1$ and $S_2$ together close around the bottom plate, so by Gauss's law the $\mathbf{D}$-flux through $S_2$ equals the plate's charge $Q_b$. Its rate of change, $dQ_b/dt$, is the lead current $i$. So $S_2$ also gives $i$.

**A** is correct.

- **B** is the paradox of the static law $\oint\mathbf{H}\cdot d\mathbf{l} = I_{\text{enc}}$. Maxwell's term removes it: the right side is the flux of $\mathbf{J} + \partial\mathbf{D}/\partial t$, which is the same for every surface on $C$.
- **C** is wrong because the lead carries a real current through $S_1$.
- **D** is wrong because the dielectric is perfect, so no charge crosses the gap. What crosses $S_2$ is displacement current.
- **E** uses $\epsilon_0\,\partial\mathbf{E}/\partial t$ instead of $\partial\mathbf{D}/\partial t$. The polarization current $\partial\mathbf{P}/\partial t$ carries the remaining $1 - 1/\epsilon_r$, so the total through $S_2$ is still $i$.

**Answer: A.**

### (d) Surface current on a perfect conductor

Draw the normal first. The conductor fills $z \gt 0$ and $\hat n$ points out of it, into the free space: $\hat n = -\hat z$. Inside a perfect conductor the time-varying $\mathbf{H}$ is zero, so $\hat n\times(\mathbf{H}_1 - \mathbf{H}_2) = \mathbf{J}_s$ becomes

$$
\mathbf{J}_s = \hat n\times\mathbf{H}_1 = (-\hat z)\times(2\,\hat x + 5\,\hat y) = -2\,(\hat z\times\hat x) - 5\,(\hat z\times\hat y) = -2\,\hat y + 5\,\hat x.
$$

So $\mathbf{J}_s = 5\,\hat x - 2\,\hat y\ \mathrm{A/m}$. Check: it lies in the surface (no $z$ part), it is perpendicular to $\mathbf{H}_1$ ($5\cdot2 - 2\cdot5 = 0$), and $\mathbf{J}_s\times\hat n = 2\,\hat x + 5\,\hat y = \mathbf{H}_1$.

**$J_{s,x} = 5\ \mathrm{A/m}$, $J_{s,y} = -2\ \mathrm{A/m}$, $J_{s,z} = 0$.**

### (e) True or false

1. **True.** With the voltage fixed, $E_z = -v/d$ does not change. $\partial D_z/\partial t = \epsilon_0\epsilon_r\,\partial E_z/\partial t$ then grows with $\epsilon_r$, and so does the lead current. (In the constant-current variants this statement reads "same charging current $I$" and is false: then $\partial D_z/\partial t = I/\pi a^2$ whatever fills the gap.)
2. **True.** Faraday: $\partial\mathbf{B}/\partial t = -\nabla\times\mathbf{E} = 0$ where $\mathbf{E} = 0$.
3. **False.** $H_\phi = (r/2)\,\partial D_z/\partial t$ is zero on the axis and largest at the plate edge $r = a$ (part (b)).
4. **False.** Faraday's law on a thin loop straddling the surface encloses a flux that vanishes as the loop gets thinner. So tangential $\mathbf{E}$ is still continuous, and it is zero inside the metal.
5. **False.** No charge crosses a perfect dielectric. The displacement current is the rate of change of the electric flux, including the bound charges' polarization current.

**Select 1 and 2.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\partial D_z/\partial t$ | $-0.6533\ \mathrm{A/m^2}$ |
| (b) | $H_\phi(r_1)$ | $-5.226\ \mathrm{mA/m}$ |
| (b) | $H_\phi(r_2)$ | $-10.45\ \mathrm{mA/m}$ |
| (c) | two surfaces | A: both give $i$ (conduction through $S_1$, displacement through $S_2$) |
| (d) | $J_{s,x}$, $J_{s,y}$, $J_{s,z}$ | $5$, $-2$, $0\ \mathrm{A/m}$ |
| (e) | true statements | 1 (larger $\epsilon_r$ at fixed voltage), 2 (no time-varying $\mathbf{B}$ in a PEC) |

## Traps

> [!trap] What this question is built to catch
> - Using $\epsilon_0\,\partial E/\partial t$ instead of $\partial D/\partial t$. That drops $\epsilon_r$, and it is wrong option E in part (c).
> - The sign of $E_z$: the field points from the higher-potential plate to the lower one. Here the top plate is driven, so $E_z = -v/d$.
> - Using $r_2/2$ instead of $a^2/2r_2$ outside the plates. Beyond $r = a$ there is no more displacement current to enclose, so $H_\phi$ falls as $1/r$.
> - The static Ampère paradox ($i$ through one surface, $0$ through the other). Maxwell's term makes every surface on the loop give the same answer.
> - Using $\hat n$ into the conductor, which flips $\mathbf{J}_s$. The course's $\hat n$ points from medium 2 (the metal) into medium 1.
> - Thinking time variation allows a tangential $\mathbf{E}$ or a normal $\mathbf{H}$ at a perfect conductor. It does not: $\mathbf{E}$ is normal and $\mathbf{H}$ tangential.

## How the variants differ

- **Drive.** Either an AC voltage, as here, or a **constant charging current** $I$ along $\pm\hat z$. With a constant current, Gauss's law at the bottom plate gives $\partial D_z/\partial t = i/\pi a^2$ directly, and $\epsilon_r$ drops out. With a voltage, $\epsilon_r$ enters as in part (a). The AC case also randomizes which plate is driven (the sign of $E_z$), $V_0$, $f$ and $t_1 = jT/20$.
- **Geometry and filling.** The plate radius $a$, the gap $d$, the filling (air, PTFE, polyethylene, polystyrene or fused quartz), and the two radii $r_1 = (0.25\text{–}0.75)a$ and $r_2 = (1.25\text{–}3)a$. The generator avoids $r_1r_2 = a^2$, where the inside and outside formulas would give the same number.
- **Part (c).** The circle's radius and depth change. The fifth option is the "$i/\epsilon_r$" slip when the gap holds a dielectric, or an "$i/2$" option for an air gap.
- **Part (d).** The conductor fills $x$, $y$ or $z$ greater or less than zero, so $\hat n$ is any of $\pm\hat x$, $\pm\hat y$, $\pm\hat z$. $\mathbf{H}_1$ has two random tangential components. The method is always $\mathbf{J}_s = \hat n\times\mathbf{H}_1$ with $\hat n$ out of the metal.
- **Part (e).** Two statements come from a pool of seven about the perfect conductor: whether a given $\mathbf{E}_1$ or $\mathbf{H}_1$ is possible (only a normal $\mathbf{E}$ and a tangential $\mathbf{H}$ are), the sign of $\rho_s = \hat n\cdot\mathbf{D}_1$, $\mathbf{J}_s\perp\mathbf{H}_1$, no time-varying $\mathbf{B}$ inside, continuous tangential $\mathbf{E}$, zero normal $\mathbf{B}$. Three come from a pool of six about the capacitor: continuity from the divergence of Ampère–Maxwell, no charge crossing the gap, $\nabla\cdot\mathbf{B} = 0$ needing "no monopoles" as well as Faraday, $H_\phi$ largest at the edge, the effect of $\epsilon_r$ (true only for a voltage drive), and equal $H_\phi$ around the lead and in the mid-plane. Between one and four of the five are true.

## Related

- [[3-maxwell-and-waves/16-charge-conservation-displacement-current-and-maxwells-equations#2-the-asymmetry-and-maxwells-displacement-current|Lecture 16 §2: displacement current]] · [[3-maxwell-and-waves/16-charge-conservation-displacement-current-and-maxwells-equations#4-boundary-conditions--same-for-dynamics|Lecture 16 §4: boundary conditions for dynamics]]
- [[concepts/displacement-current|Displacement current]] · [[concepts/continuity-equation|Continuity equation]] · [[concepts/boundary-conditions|Boundary conditions]] · [[concepts/conductors|Conductors]] · [[concepts/amperes-law|Ampère's law]]
- [[practice/16-charge-conservation-and-displacement-current|Practice: charge conservation and displacement current]]
- [[0-toolkit/05-lectures-11-20-summary#6-displacement-current-and-boundary-conditions-lecture-16|Lectures 11–20 summary §6]] · [[exams/exam-2|Exam 2]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
