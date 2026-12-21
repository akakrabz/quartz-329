---
title: "Phasors: converting fields, the partner field and average power, the travel template, a plasma"
description: "Worked variant (seed 5971) of the PrairieLearn question `phasor-conversion-power`: matching fields to phasors, H̃ and ⟨S⟩ from Ẽ, the direction and frequency read from e^{j(ax+bz)}, and a wave in a collisionless plasma."
tags: [prairielearn, worked-variant, waves, phasors]
aliases: ["phasor-conversion-power"]
---

This page works through the PrairieLearn question `waves/phasor-conversion-power`, which is the Lecture 21 question of **Practice 7 · Concept checks, Lectures 20–30**. It draws on [[3-maxwell-and-waves/21-monochromatic-waves-and-phasor-notation|Lecture 21]]: dispersion relations (§2), phasors (§3), plane-wave phasors and the direction-of-travel trap (§4), the partner field (§5) and time averages from phasors (§7). The plasma's dispersion relation comes from the Drude model of [[1-electrostatics/11-lorentz-drude-models-for-conductivity-and-susceptibility|Lecture 11]]. It solves one variant (seed 5971). The variants on [pl.vops.ch](https://pl.vops.ch) have other numbers and other axes. The five fields in (a) mix sines, cosines, minus signs and reversed arguments in different ways. In (d), the second wave is sometimes above the plasma frequency, and then it does travel.

## The variant (seed 5971)

Phasors follow the course's convention: a field $a(t) = \text{Re}\{\tilde A\,e^{j\omega t}\}$, with the cosine as reference and peak (not rms) values. All media are lossless and non-magnetic ($\mu = \mu_0$). Use $c = 3\times10^{8}\ \mathrm{m/s}$ and $\eta_0 = 120\pi\ \Omega$.

**(a)** Match each electric field (in V/m; $\omega$ and $\beta$ are positive constants) to its phasor $\tilde{\mathbf{E}}$. Three of the phasors listed match none of the fields.

Fields (PrairieLearn shuffles their order):

1. $-2\sin(\omega t - \beta z + \pi/2)\,\hat y$
2. $2\sin(\omega t - \beta z - \pi/4)\,\hat y$
3. $2\sin(\beta z - \omega t - \pi/4)\,\hat y$
4. $2\cos(\omega t + \beta z - 5\pi/6)\,\hat y$
5. $2\cos(\omega t + \beta z - 2\pi/3)\,\hat y$

Phasors (in this fixed order; PrairieLearn labels them a–h):

- **a.** $2\,e^{j\pi/4}\,e^{-j\beta z}\,\hat y$
- **b.** $2\,e^{-j\beta z}\,\hat y$
- **c.** $2\,e^{-j2\pi/3}\,e^{+j\beta z}\,\hat y$
- **d.** $2j\,e^{-j\beta z}\,\hat y$
- **e.** $2\,e^{-j3\pi/4}\,e^{-j\beta z}\,\hat y$
- **f.** $2\,e^{j3\pi/4}\,e^{-j\beta z}\,\hat y$
- **g.** $-2\,e^{-j\beta z}\,\hat y$
- **h.** $2\,e^{-j5\pi/6}\,e^{+j\beta z}\,\hat y$

**(b)** In a dielectric with $\epsilon_r = 2.25$, a plane wave at $f = 300\ \mathrm{MHz}$ has the electric-field phasor

$$
\tilde{\mathbf{E}} = \big(-5j\,\hat z - 6\,\hat y\big)\,e^{-j\,3\pi x}\ \ \mathrm{V/m}
$$

($x$ in metres). Its magnetic-field phasor has the form $\tilde{\mathbf{H}} = \big(\tilde H_{0y}\,\hat y + \tilde H_{0z}\,\hat z\big)\,e^{-j\,3\pi x}$ with complex constants $\tilde H_{0y}$ and $\tilde H_{0z}$. Give their real and imaginary parts in $\mathrm{mA/m}$, then the time-averaged Poynting vector's $x$ component (signed: positive means along $+\hat x$), $\langle S_x\rangle$ in $\mathrm{mW/m^2}$.

**(c)** In vacuum, a plane wave has the phasor

$$
\tilde{\mathbf{E}} = 10\,\hat y\,e^{j(4\pi\,x - 7.5\pi\,z)}\ \ \mathrm{V/m},
$$

with the coefficients of $x$ and $z$ in rad/m. In which direction does it travel?

- **A.** $(-8\,\hat x + 15\,\hat z)/17$
- **B.** $(15\,\hat x - 8\,\hat z)/17$
- **C.** $(8\,\hat x + 15\,\hat z)/17$
- **D.** $+\hat y$, the direction of $\tilde{\mathbf{E}}$
- **E.** $(8\,\hat x - 15\,\hat z)/17$

Find its wavelength $\lambda$ (m) and frequency $f$ (GHz).

**(d)** A region of the ionosphere is modelled as a uniform, collisionless plasma with plasma frequency $f_p = 4.5\ \mathrm{MHz}$, whose dispersion relation is $\beta = \tfrac{1}{c}\sqrt{\omega^2-\omega_p^2}$. For a plane wave at $f = 9\ \mathrm{MHz}$ inside it, find the phase constant $\beta$ (rad/m) and the phase velocity $v_p$ (in units of $10^{8}\ \mathrm{m/s}$). A second wave, at $f = 2.7\ \mathrm{MHz}$, is sent into the same plasma. What happens to it?

- **A.** It travels through the plasma, with a phase velocity smaller than $c$.
- **B.** It travels into the plasma but is absorbed, its energy heating the electrons.
- **C.** It cannot travel through the plasma: $\beta^2 \lt 0$, so there is no travelling wave, and the plasma turns the wave back.
- **D.** It travels through the plasma at exactly $c$, because a collisionless plasma has no losses.
- **E.** It travels through the plasma, with a phase velocity greater than $c$.

The letters label the choices in the order rendered for this seed; PrairieLearn may display them in another order. Try it on paper before reading on.

## The plan

> [!recipe] Route
> 1. Rewrite every field as $A\cos(\omega t \mp \beta z + \theta)$ with $A \gt 0$ and the time term first. Then $\tilde{\mathbf{E}} = Ae^{j\theta}e^{\mp j\beta z}$. Use: sine → $-j$ (a quarter-period delay), minus sign → $e^{j\pi}$, $\sin(-x) = -\sin x$.
> 2. Read $\hat u$ from the sign in the exponent ($e^{-j\beta x}$ travels toward $+x$). Then $\tilde{\mathbf{H}} = \hat u\times\tilde{\mathbf{E}}/\eta$, component by component, keeping each $j$.
> 3. $\langle\mathbf{S}\rangle = \tfrac12\text{Re}\{\tilde{\mathbf{E}}\times\tilde{\mathbf{H}}^*\} = \lvert\tilde{\mathbf{E}}_0\rvert^2\hat u/2\eta$.
> 4. Template $e^{j(ax + bz)}$: $(a, b) = -\beta\hat u$, so $\beta = \sqrt{a^2 + b^2}$ and $\hat u = -(a, b)/\beta$. Then $\lambda = 2\pi/\beta$ and $f = c/\lambda$.
> 5. Plasma: compare $f$ with $f_p$ first. Above it, $\beta = \tfrac{\omega}{c}\sqrt{1 - f_p^2/f^2}$. Below it, there is no travelling wave.

## Solution

### (a) Fields to phasors

A field $A\cos(\omega t - \beta z + \theta)$ has the phasor $Ae^{j\theta}e^{-j\beta z}$, and $A\cos(\omega t + \beta z + \theta)$ has $Ae^{j\theta}e^{+j\beta z}$. The job is to reach that form.

1. $\sin(x + \pi/2) = \cos x$, so $-2\sin(\omega t - \beta z + \pi/2) = -2\cos(\omega t - \beta z)$. The phasor is $-2\,e^{-j\beta z}\,\hat y$: **g**.
2. A sine is a cosine delayed by $\pi/2$: $2\sin(\omega t - \beta z - \pi/4) = 2\cos(\omega t - \beta z - 3\pi/4)$. The phasor is $2\,e^{-j3\pi/4}\,e^{-j\beta z}\,\hat y$: **e**.
3. Put the time term first with $\sin(-x) = -\sin x$: $2\sin(\beta z - \omega t - \pi/4) = -2\sin(\omega t - \beta z + \pi/4)$. As a cosine that is $-2\cos(\omega t - \beta z - \pi/4)$, and absorbing the minus sign as $+\pi$ gives $2\cos(\omega t - \beta z + 3\pi/4)$. The phasor is $2\,e^{j3\pi/4}\,e^{-j\beta z}\,\hat y$: **f**.
4. Already in cosine form, with $+\beta z$ (travel toward $-z$): $2\,e^{-j5\pi/6}\,e^{+j\beta z}\,\hat y$: **h**.
5. The same way: $2\,e^{-j2\pi/3}\,e^{+j\beta z}\,\hat y$: **c**.

The three unmatched options are the usual slips:

- **b** ($2e^{-j\beta z}$) is field 1 converted with sine → $+j$: $-2\cdot j\cdot e^{j\pi/2} = 2$.
- **d** ($2je^{-j\beta z}$) is field 1 with its phase $\pi/2$ dropped: $-2\cdot(-j) = 2j$.
- **a** ($2e^{j\pi/4}e^{-j\beta z}$) is field 3 with the sign flipped but the phase of the reversed argument left as $-\pi/4$: $-2\cdot(-j)\cdot e^{-j\pi/4} = 2e^{j\pi/4}$.

**1 → g, 2 → e, 3 → f, 4 → h, 5 → c.**

### (b) The partner field and the average power

**Direction and impedance.** The exponent $e^{-j3\pi x}$ has a minus sign, so $\hat u = +\hat x$. Check: $\beta = 2\pi f\sqrt{\epsilon_r}/c = 2\pi(3\times10^{8})(1.5)/(3\times10^{8}) = 3\pi\ \mathrm{rad/m}$, as given. The impedance is

$$
\eta = \frac{\eta_0}{\sqrt{\epsilon_r}} = \frac{120\pi}{1.5} = 80\pi = 251.3\ \Omega.
$$

**Partner field.** $\tilde{\mathbf{H}} = \tfrac1\eta\,\hat x\times\tilde{\mathbf{E}}$, one component at a time. The complex factors ride along:

$$
\hat x\times(-6\,\hat y) = -6\,\hat z,\qquad \hat x\times(-5j\,\hat z) = -5j\,(\hat x\times\hat z) = -5j\,(-\hat y) = +5j\,\hat y.
$$

$$
\tilde H_{0y} = \frac{5j}{251.3} = 19.89j\ \mathrm{mA/m},\qquad \tilde H_{0z} = \frac{-6}{251.3} = -23.87\ \mathrm{mA/m}.
$$

**Average power.** The common factor $e^{-j3\pi x}$ cancels against its conjugate. Perpendicular components add their powers whatever their phases, with $\lvert\tilde{\mathbf{E}}_0\rvert^2 = (-6)^2 + \lvert-5j\rvert^2 = 61\ \mathrm{V^2/m^2}$:

$$
\langle\mathbf{S}\rangle = \frac{\lvert\tilde{\mathbf{E}}_0\rvert^2}{2\eta}\,\hat x = \frac{61}{2(251.3)}\,\hat x = 0.1214\,\hat x\ \ \mathrm{W/m^2}.
$$

Check with the full formula: $\tfrac12\text{Re}\{\tilde E_y\tilde H_z^* - \tilde E_z\tilde H_y^*\} = \tfrac12\big[(-6)(-23.87) - (-5j)(-19.89j)\big]\times10^{-3} = \tfrac12(143.2 + 99.5)\times10^{-3} = 0.1214\ \mathrm{W/m^2}$. Without the conjugate, the $j\cdot j$ term would come out negative.

**$\text{Re}\,\tilde H_{0y} = 0$, $\text{Im}\,\tilde H_{0y} = 19.89$; $\text{Re}\,\tilde H_{0z} = -23.87$, $\text{Im}\,\tilde H_{0z} = 0$ (mA/m); $\langle S_x\rangle = 121.4\ \mathrm{mW/m^2}$.**

### (c) Direction, wavelength and frequency from the template

Put back the time factor: the phase is $\omega t + 4\pi x - 7.5\pi z$. A crest moves where this phase stays constant, so as $t$ grows, the position must move so that $4\pi x - 7.5\pi z$ decreases. That is the direction of $-(a, b)$, with $(a, b) = (4\pi, -7.5\pi)$. So $(a, b) = -\beta\hat u$:

$$
\beta = \sqrt{(4\pi)^2 + (7.5\pi)^2} = \pi\sqrt{16 + 56.25} = 8.5\pi\ \mathrm{rad/m},\qquad \hat u = -\frac{(4\pi,\ -7.5\pi)}{8.5\pi} = \frac{-8\,\hat x + 15\,\hat z}{17}.
$$

(It is an 8–15–17 right triangle.) $\hat u$ is perpendicular to $\hat y$, as it must be.

$$
\lambda = \frac{2\pi}{\beta} = \frac{2}{8.5} = 0.2353\ \mathrm{m},\qquad f = \frac{c}{\lambda} = \frac{3\times10^{8}}{0.2353} = 1.275\times10^{9}\ \mathrm{Hz}.
$$

Choice **A** is right.

- E is $+(a, b)/\beta$ itself. It forgets that a plus sign in $e^{+j(\cdot)}$ means travel against $(a, b)$.
- C flips only one component.
- B swaps the components.
- D is the polarization, not the direction of travel.

**A; $\lambda = 0.2353\ \mathrm{m}$, $f = 1.275\ \mathrm{GHz}$.**

### (d) The plasma

**At 9 MHz.** $f = 9\ \mathrm{MHz}$ is above $f_p = 4.5\ \mathrm{MHz}$, so $\beta$ is real. Factor out $\omega/c$:

$$
\beta = \frac{\omega}{c}\sqrt{1 - \frac{f_p^2}{f^2}} = \frac{2\pi(9\times10^{6})}{3\times10^{8}}\sqrt{1 - \tfrac14} = (0.1885)(0.8660) = 0.1632\ \mathrm{rad/m}.
$$

$$
v_p = \frac{\omega}{\beta} = \frac{c}{\sqrt{1 - f_p^2/f^2}} = \frac{3\times10^{8}}{0.8660} = 3.464\times10^{8}\ \mathrm{m/s}.
$$

That is faster than $c$, which is allowed for a phase velocity. Information travels at the group velocity, $c\sqrt{1 - f_p^2/f^2} = 2.598\times10^{8}\ \mathrm{m/s}$, which is below $c$.

**At 2.7 MHz.** This is below $f_p$, so $\beta^2 = (\omega^2 - \omega_p^2)/c^2 \lt 0$. There is no real $\beta$ and no travelling wave. The electrons respond fast enough to cancel the field, and the plasma turns the wave back.

Choice **C** is right.

- A is wrong because whenever $\beta$ is real here it is below $\omega/c$, so $v_p$ is never below $c$.
- B is wrong because with no collisions the electron current is $90^\circ$ out of phase with $\mathbf{E}$, so $\langle\mathbf{J}\cdot\mathbf{E}\rangle = 0$. Nothing is absorbed.
- D is wrong because lossless does not mean non-dispersive.
- E would be right only above $f_p$.

**$\beta = 0.1632\ \mathrm{rad/m}$, $v_p = 3.464\times10^{8}\ \mathrm{m/s}$ (enter 3.464); the 2.7 MHz wave: C.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | matching | 1 → g, 2 → e, 3 → f, 4 → h, 5 → c |
| (b) | $\text{Re}\,\tilde H_{0y}$, $\text{Im}\,\tilde H_{0y}$ | $0$, $19.89\ \mathrm{mA/m}$ |
| (b) | $\text{Re}\,\tilde H_{0z}$, $\text{Im}\,\tilde H_{0z}$ | $-23.87$, $0\ \mathrm{mA/m}$ |
| (b) | $\langle S_x\rangle$ | $121.4\ \mathrm{mW/m^2}$ |
| (c) | direction | A: $(-8\,\hat x + 15\,\hat z)/17$ |
| (c) | $\lambda$ | $0.2353\ \mathrm{m}$ |
| (c) | $f$ | $1.275\ \mathrm{GHz}$ |
| (d) | $\beta$ at 9 MHz | $0.1632\ \mathrm{rad/m}$ |
| (d) | $v_p$ at 9 MHz | $3.464\times10^{8}\ \mathrm{m/s}$ |
| (d) | 2.7 MHz wave | C: no travelling wave, turned back |

## Traps

> [!trap] What this question is built to catch
> - Sine → $+j$. A sine is a cosine delayed by a quarter period, so sine → $-j$.
> - Reversed arguments, $\sin(\beta z - \omega t + \phi)$: flip the sign **and** the phase, $\sin(-x) = -\sin x$, before converting.
> - Reading the direction from the exponent's sign the wrong way. $e^{-j\beta u}$ travels toward $+u$. In the template $e^{j(ax + bz)}$, $(a, b) = -\beta\hat u$.
> - Dropping a $j$ in $\hat u\times\tilde{\mathbf{E}}$, or forgetting the conjugate in $\langle\mathbf{S}\rangle$. Perpendicular components always add their powers.
> - Using $\eta_0$ in a dielectric. Here $\eta = \eta_0/1.5$.
> - For the plasma: computing $\beta$ before comparing $f$ with $f_p$. Also thinking $v_p \gt c$ is forbidden, or that a collisionless plasma absorbs.

## How the variants differ

- **(a) Conversion.** The axes, the amplitude (2–12 V/m) and the five fields change. Each field is a sine with a sign, a negative cosine or sine, a backward wave ($+\beta u$), a reversed argument ($\beta u - \omega t$), or a plain cosine, with phases in multiples of $\pi/6$ and $\pi/4$. The three spare phasors are always slips of the kinds listed above, never equal to a correct answer.
- **(b) Partner field.** The travel axis and direction, which transverse component is real and which imaginary, the two amplitudes, $\sqrt{\epsilon_r}$ (1.5–4) and $\beta$ change. The method is always $\hat u\times\tilde{\mathbf{E}}/\eta$ component by component, then $\langle S\rangle = (a^2 + b^2)/2\eta$ with the sign of the travel direction.
- **(c) Template.** The plane (the $xy$, $yz$ or $xz$ plane), a 3–4–5, 5–12–13 or 8–15–17 triangle with a scale and signs, and the amplitude change.
- **(d) Plasma.** $f_p$ changes, and the first frequency is chosen so that $\sqrt{1 - f_p^2/f^2}$ is a simple ratio. In about 70 % of variants the second wave is below $f_p$ (no travelling wave). Otherwise it is above $f_p$, and then the right answer is "travels, with $v_p \gt c$".

## Related

- [[3-maxwell-and-waves/21-monochromatic-waves-and-phasor-notation#3-phasors-a-rotating-arrow-and-its-shadow|Lecture 21 §3: phasors]] · [[3-maxwell-and-waves/21-monochromatic-waves-and-phasor-notation#4-plane-wave-phasors-and-the-direction-of-travel-trap|§4: the direction-of-travel trap]] · [[3-maxwell-and-waves/21-monochromatic-waves-and-phasor-notation#5-the-partner-field-divide-by-η-and-rotate|§5: the partner field]] · [[3-maxwell-and-waves/21-monochromatic-waves-and-phasor-notation#7-time-averages-straight-from-phasors|§7: time averages from phasors]] · [[3-maxwell-and-waves/21-monochromatic-waves-and-phasor-notation#2-dispersion-relations-and-phase-velocity|§2: dispersion relations]]
- [[concepts/phasors|Phasors]] · [[concepts/time-average-power|Time averages and average power]] · [[concepts/dispersion-relation|Dispersion relation]] · [[concepts/intrinsic-impedance|Intrinsic impedance]] · [[concepts/group-velocity|Group velocity]]
- [[practice/21-phasors-and-monochromatic-waves|Practice: phasors and monochromatic waves]]
- [[0-toolkit/09-lectures-21-30-summary#2-monochromatic-waves-and-phasors-lecture-21|Lectures 21–30 summary §2]] · [[exams/exam-3|Exam 3]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
