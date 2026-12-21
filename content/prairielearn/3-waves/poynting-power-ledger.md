---
title: "Poynting's theorem as an energy ledger: a resistive wire and a plane wave"
description: "Worked variant (seed 4289) of the PrairieLearn question `poynting-power-ledger`: reading Poynting's theorem term by term, the power that enters a resistive wire through its side, and the average power a plane wave carries through a window."
tags: [prairielearn, worked-variant, waves, poynting]
aliases: ["poynting-power-ledger"]
---

This page works through the PrairieLearn question `waves/poynting-power-ledger`, which is the Lecture 20 question of **Practice 7 · Concept checks, Lectures 20–30**. The guide's table assigns this one question to Exam 2. It draws on [[3-maxwell-and-waves/20-poynting-theorem-and-monochromatic-waves|Lecture 20]]: the three terms of the theorem (§3–4), the wire heated through its surface (§5) and time averages (§7). The plane-wave relations are from [[3-maxwell-and-waves/18-the-wave-equation-and-plane-tem-waves|Lecture 18]]. It solves one variant (seed 4289). The variants on [pl.vops.ch](https://pl.vops.ch) have other numbers. The wire's metal, size, current and orientation change, the wave may be given through $\mathbf{E}$ or $\mathbf{H}$, and the window may be tilted. PrairieLearn shows six statements in (a), drawn from a pool of fourteen.

## The variant (seed 4289)

Poynting's theorem, $\dfrac{\partial w}{\partial t} + \nabla\cdot\mathbf{S} + \mathbf{J}\cdot\mathbf{E} = 0$ with $w = \tfrac12\epsilon E^2 + \tfrac12\mu H^2$ and $\mathbf{S} = \mathbf{E}\times\mathbf{H}$, is an energy ledger kept at every point. This question reads it in general, for a resistive wire and for a plane wave. All fields are real functions of time (no phasors); $\langle\cdot\rangle$ is the average over one period.

**The wire (parts (b) and (c)).** A straight wire of iron, conductivity $\sigma = 1.03\times10^{7}\ \mathrm{S/m}$, radius $a = 1.5\ \mathrm{mm}$ and length $\ell = 2\ \mathrm{m}$, lies along the $z$ axis. It carries a steady current $I = 15\ \mathrm{A}$ in the $-\hat z$ direction, spread uniformly over its cross-section. Ignore the ends of the wire (treat it as a piece of a very long one).

**The wave (part (d)).** A lossless, non-magnetic dielectric ($\mu_r = 1$) with $\epsilon_r = 6.25$ carries the plane wave

$$
\mathbf{H} = -120\cos\big(6\pi\times10^{8}\,t - 5\pi\,y\big)\,\hat z\ \ \mathrm{mA/m},
$$

with $t$ in seconds and $y$ in metres. Use $\eta_0 = 120\pi\ \Omega$.

**(a)** Select every true statement about Poynting's theorem and the energy it tracks. PrairieLearn shows six statements from this pool of fourteen (between one and four of the six are true):

1. In a straight wire of radius $a$ carrying a steady current spread uniformly over its cross-section, the power flowing inward across a coaxial cylinder of radius $a/3$ is $\tfrac19$ of the $I^2R$ dissipated in the whole wire.
2. Where $\mathbf{J}\cdot\mathbf{E} \lt 0$, energy is passing from the charges to the field: that region acts as a source, like a battery or a radiating current sheet.
3. $\mathbf{S}$ points along $\mathbf{E}$, the direction in which the field pushes positive charges.
4. For a single plane wave in a lossless dielectric, $\langle S\rangle = \langle w\rangle/v$, with $v$ the wave speed.
5. For two plane waves of the same frequency, polarization and amplitude travelling in opposite directions through a lossless medium, $\langle\mathbf{S}\rangle = \mathbf{0}$ at every point, yet the time-averaged energy density $\langle w\rangle$ is not zero.
6. The point form $\partial w/\partial t + \nabla\cdot\mathbf{S} + \mathbf{J}\cdot\mathbf{E} = 0$ holds at every instant, not only on average over a period.
7. The instantaneous Poynting vector of a single plane wave in a lossless medium reverses its direction twice in every period.
8. Poynting's theorem misses the work that the magnetic force does on moving charges, because $\mathbf{J}\cdot\mathbf{E}$ contains only the electric field.
9. In sinusoidal steady state, $\partial w/\partial t = 0$ at every point and at every instant.
10. Turning $\mathbf{E}\cdot\partial\mathbf{D}/\partial t$ into $\partial(\tfrac12\epsilon E^2)/\partial t$ in the derivation requires a linear medium ($\mathbf{D} = \epsilon\mathbf{E}$) whose $\epsilon$ does not change with time.
11. In a lossless region with no currents, in sinusoidal steady state, the time-averaged power flowing out through any closed surface drawn inside that region is zero.
12. $\mathbf{S} = \mathbf{E}\times\mathbf{H}$ has the unit $(\mathrm{V/m})(\mathrm{A/m}) = \mathrm{W/m^2}$: a power per unit area of a surface perpendicular to $\mathbf{S}$.
13. In a resistive wire carrying a steady current, the energy that becomes heat enters through the wire's end faces, carried along the wire with the current.
14. At an instant when $\nabla\cdot\mathbf{S} \gt 0$ at a point where $\mathbf{J} = \mathbf{0}$, the energy density $w$ at that point is decreasing.

**(b)** For the wire: find the magnitude of the Poynting vector just inside its side surface ($\rho = a^-$, where $\mathbf{E}$ is purely axial), $\lvert\mathbf{S}\rvert$ in $\mathrm{kW/m^2}$, and the total power that crosses its side surface (its magnitude), $P_{\text{side}}$ in W.

**(c)** At the point $P = (0, -a, 0)$ on the surface of the wire (just inside the metal), the Poynting vector points along

- **A.** $+\hat y$
- **B.** $-\hat x$
- **C.** $-\hat z$
- **D.** $-\hat y$
- **E.** $+\hat z$

**(d)** For the wave: find the time-averaged Poynting vector (its $y$ component, its only one, signed: positive means along $+\hat y$), $\langle S_y\rangle$ in $\mathrm{W/m^2}$. Then find the average power $\langle P\rangle$ (in mW) that crosses a flat window of area $A = 50\ \mathrm{cm^2}$ placed in the wave, facing the wave squarely (its normal is along the direction of travel).

The letters label the choices in the order rendered for this seed; PrairieLearn may display them in another order. Try it on paper before reading on.

## The plan

> [!recipe] Route
> 1. For each statement, ask which of the three terms it is about: storage $\partial w/\partial t$, flow $\nabla\cdot\mathbf{S}$, or transfer to charges $\mathbf{J}\cdot\mathbf{E}$. Then check the sign.
> 2. Wire: $J = I/\pi a^2$, then $E = J/\sigma$ (axial, along the current). Ampère gives $H_\phi = I/2\pi a$ at the surface.
> 3. $\lvert\mathbf{S}\rvert = EH_\phi$, and the power through the side is $\lvert\mathbf{S}\rvert\cdot2\pi a\ell$. Check it against $I^2R$.
> 4. Direction at a point: write $\mathbf{E}$ and $\mathbf{H}$ as unit vectors there and cross them. It must point into the wire.
> 5. Wave: read the direction of travel from the argument. $\eta = \eta_0/\sqrt{\epsilon_r}$, $\langle S\rangle = \tfrac12\eta H_0^2$, then $\langle P\rangle = \langle S\rangle A\cos\theta$.

## Solution

### (a) Reading the ledger

1. **True.** Inside the wire $E$ is uniform and $H_\phi = I\rho/(2\pi a^2)$ (Ampère encloses the fraction $\rho^2/a^2$ of $I$). The inflow across radius $\rho$ is $EH_\phi\cdot2\pi\rho\ell = I^2R\,(\rho/a)^2$, the heat made inside that cylinder. At $\rho = a/3$ that is $\tfrac19$.
2. **True.** $\mathbf{J}\cdot\mathbf{E}$ is the power per unit volume that the field gives to the charges. A negative value means the transfer goes the other way. A radiating sheet has $\mathbf{E} = -\tfrac\eta2\mathbf{J}_s$, so it is such a source.
3. **False.** $\mathbf{S} = \mathbf{E}\times\mathbf{H}$ is perpendicular to $\mathbf{E}$.
4. **False.** The energy moves with the wave: $\langle S\rangle = v\langle w\rangle$. Units check: $(\mathrm{J/m^3})(\mathrm{m/s}) = \mathrm{W/m^2}$.
5. **True.** The two waves carry equal average powers in opposite directions, which cancel. Their stored energies add.
6. **True.** The theorem is Faraday's law dotted with $\mathbf{H}$ minus Ampère–Maxwell dotted with $\mathbf{E}$, at each point and instant. Averaging is an extra step.
7. **False.** $\mathbf{E}$ and $\mathbf{H}$ change sign together, so $\mathbf{S}\propto\cos^2(\omega t - \beta u)\,\hat u$ pulses between $0$ and $2\langle S\rangle$ and never reverses.
8. **False.** The magnetic force is perpendicular to the velocity and does no work. $\mathbf{J}\cdot\mathbf{E}$ is the whole power delivered.
9. **False.** Only the time average of $\partial w/\partial t$ is zero. For a plane wave $w\propto\cos^2$, which swings at $2\omega$.
10. **True.** $\partial(\tfrac12\epsilon E^2)/\partial t = \epsilon\mathbf{E}\cdot\partial\mathbf{E}/\partial t + \tfrac12E^2\,\partial\epsilon/\partial t$. The last term must vanish, and $\mathbf{D} = \epsilon\mathbf{E}$ must hold.
11. **True.** Averaging the integral form removes $dW/dt$ (the stored energy is periodic), leaving $\oint\langle\mathbf{S}\rangle\cdot d\mathbf{A} = -\int\langle\mathbf{J}\cdot\mathbf{E}\rangle\,dV = 0$.
12. **True.** $\mathrm{V\cdot A = W}$. $\mathbf{S}$ is an energy flux density, as $\mathbf{J}$ is a charge flux density.
13. **False.** Inside the wire $\mathbf{E}$ is axial and $\mathbf{H}$ azimuthal, so $\mathbf{S}$ is radial. The energy enters through the side (part (b)).
14. **True.** With $\mathbf{J} = \mathbf{0}$ the theorem reads $\partial w/\partial t = -\nabla\cdot\mathbf{S} \lt 0$: a net outflow drains the stored energy.

**True: 1, 2, 5, 6, 10, 11, 12, 14. False: 3, 4, 7, 8, 9, 13.**

### (b) Power into the wire through its side

**Current density and E.** The current is uniform over the cross-section:

$$
J = \frac{I}{\pi a^2} = \frac{15}{\pi(1.5\times10^{-3})^2} = 2.122\times10^{6}\ \mathrm{A/m^2},\qquad E = \frac{J}{\sigma} = \frac{2.122\times10^{6}}{1.03\times10^{7}} = 0.2060\ \mathrm{V/m},
$$

with $\mathbf{E}$ along the current, $-\hat z$.

**H at the surface.** Ampère's law around a circle of radius $a$ encloses all of $I$:

$$
H_\phi = \frac{I}{2\pi a} = \frac{15}{2\pi(1.5\times10^{-3})} = 1592\ \mathrm{A/m}.
$$

**S and the power.** $\mathbf{E}$ and $\mathbf{H}$ are perpendicular, so

$$
\lvert\mathbf{S}\rvert = EH_\phi = (0.2060)(1592) = 327.9\ \mathrm{W/m^2} = 0.3279\ \mathrm{kW/m^2}.
$$

It is the same all over the side surface, whose area is $2\pi a\ell = 2\pi(1.5\times10^{-3})(2) = 0.01885\ \mathrm{m^2}$:

$$
P_{\text{side}} = (327.9)(0.01885) = 6.181\ \mathrm{W}.
$$

**Check against the heat.** $R = \ell/(\sigma\pi a^2) = 2/\big((1.03\times10^{7})(7.069\times10^{-6})\big) = 0.02747\ \Omega$, so $I^2R = (225)(0.02747) = 6.181\ \mathrm{W}$. In steady state $\partial w/\partial t = 0$, so all the heat must flow in through the side.

**$\lvert\mathbf{S}\rvert = 0.3279\ \mathrm{kW/m^2}$, $P_{\text{side}} = 6.181\ \mathrm{W}$.**

### (c) Direction of S at P

At $P = (0, -a, 0)$ the outward radial direction is $-\hat y$.

- $\mathbf{E}$ is along the current: $-\hat z$.
- $\mathbf{H}$ circles the current by the right-hand rule. For a current along $-\hat z$, $\mathbf{H}$ is along $-\hat\phi$. At $P$, $\hat\phi = \hat z\times\hat r = \hat z\times(-\hat y) = +\hat x$, so $\mathbf{H}$ is along $-\hat x$.

$$
\mathbf{S}\ \propto\ (-\hat z)\times(-\hat x) = \hat z\times\hat x = +\hat y.
$$

That is radially **inward**, as it must be for a load.

Choice **A** is right.

- B is the direction of $\mathbf{H}$, not of $\mathbf{S}$.
- C and E are along the wire, impossible because $\mathbf{S}\perp\mathbf{E}$ and $\mathbf{E}$ is axial.
- D is outward, which would make the wire a source.

**Along $+\hat y$ (A).**

### (d) The plane wave and the window

**Direction.** In $6\pi\times10^{8}\,t - 5\pi\,y$ the $t$ and $y$ terms have opposite signs, so the wave travels toward $+\hat y$. Check: $\beta = \omega\sqrt{\epsilon_r}/c = (6\pi\times10^{8})(2.5)/(3\times10^{8}) = 5\pi\ \mathrm{rad/m}$, consistent.

**Impedance and partner field.** $\eta = \eta_0/\sqrt{\epsilon_r} = 120\pi/2.5 = 48\pi = 150.8\ \Omega$. The partner field is $\mathbf{E} = \eta\,\mathbf{H}\times\hat u$. Its amplitude is $\eta H_0 = (150.8)(0.12) = 18.10\ \mathrm{V/m}$. Its direction is $(-\hat z)\times(+\hat y) = +\hat x$. So $\mathbf{S} = \mathbf{E}\times\mathbf{H}\propto\hat x\times(-\hat z) = +\hat y$, along the travel. Good.

**Average.** $\mathbf{S} = \eta H_0^2\cos^2(\cdot)\,\hat y$ swings between 0 and $2.171\ \mathrm{W/m^2}$. With $\langle\cos^2\rangle = \tfrac12$:

$$
\langle S_y\rangle = \tfrac12\eta H_0^2 = \tfrac12(150.8)(0.12)^2 = 1.086\ \mathrm{W/m^2}.
$$

**Window.** Its normal is along the travel ($\theta = 0$), so all of $\langle\mathbf{S}\rangle$ crosses it:

$$
\langle P\rangle = \langle S\rangle A\cos\theta = (1.086)(50\times10^{-4})(1) = 5.429\times10^{-3}\ \mathrm{W}.
$$

**$\langle S_y\rangle = 1.086\ \mathrm{W/m^2}$, $\langle P\rangle = 5.429\ \mathrm{mW}$.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | true in the pool | 1, 2, 5, 6, 10, 11, 12, 14 |
| (b) | $\lvert\mathbf{S}\rvert$ at $\rho = a^-$ | $0.3279\ \mathrm{kW/m^2}$ |
| (b) | $P_{\text{side}}$ | $6.181\ \mathrm{W}$ |
| (c) | direction of $\mathbf{S}$ at $P$ | A: $+\hat y$ (inward) |
| (d) | $\langle S_y\rangle$ | $1.086\ \mathrm{W/m^2}$ |
| (d) | $\langle P\rangle$ through the window | $5.429\ \mathrm{mW}$ |

## Traps

> [!trap] What this question is built to catch
> - Thinking the heat travels along the wire with the current. $\mathbf{S}$ is radial and points **in**: the energy enters through the side.
> - Giving the direction of $\mathbf{H}$, or the direction along the wire, for $\mathbf{S}$. $\mathbf{S}$ is perpendicular to both $\mathbf{E}$ and $\mathbf{H}$.
> - $\langle S\rangle = \eta H_0^2$ or $E_0^2/\eta$ without the $\tfrac12$. That is the peak, not the average.
> - Using $\eta_0$ instead of $\eta = \eta_0/\sqrt{\epsilon_r}$ inside the dielectric.
> - Forgetting $\cos\theta$ for a tilted window (other variants), or using $\sin\theta$.
> - Treating the theorem as an average-only statement, or thinking $\partial w/\partial t = 0$ at every instant in sinusoidal steady state.

## How the variants differ

- **The wire.** The axis ($x$, $y$ or $z$), the sign of the current, and the surface point $P$ (on either side, along either transverse axis) change. The metal is copper, aluminium, tungsten, iron, constantan, stainless steel or Kanthal. $a$, $I$ and $\ell$ change. The method is the same: $\mathbf{S}$ always points radially inward, and $P_{\text{side}} = I^2R$.
- **The wave.** Travel along $\pm$ any axis, $\epsilon_r$ = 2.25, 4, 6.25 or 9, and $f$ from 50 to 300 MHz. Half the variants give $\mathbf{E}$ instead of $\mathbf{H}$; then $\langle S\rangle = E_0^2/2\eta$. The sign of $\langle S\rangle$ follows the travel direction, not the sign of the given field.
- **The window.** Area 20–200 cm², and tilt $\theta$ = 0°, 30°, 45° or 60° between its normal and the travel. Multiply by $\cos\theta$.
- **Pool.** Fourteen statements. Only statement 1 depends on the variant: the inner radius is $a/k$ with $k$ = 2, 3 or 4, and the fraction shown is either $1/k^2$ (true) or $1/k$ (false). PrairieLearn shows six.

## Related

- [[3-maxwell-and-waves/20-poynting-theorem-and-monochromatic-waves#3-reading-the-three-terms|Lecture 20 §3: reading the three terms]] · [[3-maxwell-and-waves/20-poynting-theorem-and-monochromatic-waves#4-the-integral-form-a-ledger-for-any-volume|§4: the integral form]] · [[3-maxwell-and-waves/20-poynting-theorem-and-monochromatic-waves#5-joule-heating-at-work-a-wire-is-heated-through-its-surface|§5: a wire heated through its surface]] · [[3-maxwell-and-waves/20-poynting-theorem-and-monochromatic-waves#7-time-averages|§7: time averages]]
- [[concepts/poynting-theorem|Poynting's theorem]] · [[concepts/poynting-vector|Poynting vector]] · [[concepts/time-average-power|Time averages and average power]] · [[concepts/intrinsic-impedance|Intrinsic impedance]]
- [[practice/20-poynting-theorem-and-power|Practice: Poynting's theorem and power]]
- [[0-toolkit/05-lectures-11-20-summary#9-energy-and-power-poyntings-theorem-lecture-20|Lectures 11–20 summary §9]] · [[exams/exam-2|Exam 2]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
