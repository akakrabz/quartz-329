---
title: "Working back from a transmitted wave"
description: "Worked variant (seed 949) of the PrairieLearn question `transmitted-wave-work-back`: from the measured transmitted phasor alone, find ε_r and η of the dielectric, Γ and τ, the incident and reflected waves, the reflected H, and the power split."
tags: [prairielearn, worked-variant, waves]
aliases: ["transmitted-wave-work-back"]
---

This is the PrairieLearn question `waves/transmitted-wave-work-back`. It appears in **Practice 8 · Exam-style problems, Lectures 21–30** and **Practice 9 · Final review**, in the "Polarization and reflection" pool of **Practice Exam 2 · Practice exam, Lectures 21–30** and in the "Lectures 21–30" pool of **Practice Exam 3 · Final practice exam**. It draws on [[3-maxwell-and-waves/25-wave-reflection-and-transmission|Lecture 25]] (reflection and transmission at normal incidence), with phasors and the partner field from [[3-maxwell-and-waves/21-monochromatic-waves-and-phasor-notation|Lecture 21]]. This page solves one variant, seed 949. The variants on [pl.vops.ch](https://pl.vops.ch) have different numbers, a different refractive index of the dielectric, a different axis for the travel and for $\mathbf{E}$, and the free space can be on either side of the interface (so the incident wave can travel toward $+$ or $-$).

## The variant (seed 949)

Free space fills the region $z > 0$. A perfect dielectric with $\mu = \mu_0$ and unknown permittivity fills $z < 0$. A uniform plane wave arrives from the free-space side at normal incidence on the plane $z = 0$; part of it is reflected and part is transmitted. Only the transmitted wave has been measured:

$$
\tilde{\mathbf{E}}_t = \hat{y}\,40\,e^{+j10z}\ \ \mathrm{V/m},\qquad \omega = 1.5\times10^{9}\ \mathrm{rad/s},
$$

with $z$ in metres. Phasors follow $\mathbf{E} = \mathrm{Re}\{\tilde{\mathbf{E}}\,e^{j\omega t}\}$. Use $c = 3\times10^{8}\ \mathrm{m/s}$, $\eta_0 = 120\pi\ \Omega$ and $\mu_0 = 4\pi\times10^{-7}\ \mathrm{H/m}$. Given: $\eta\gamma = j\omega\mu$.

<figure class="ece-fig">
<svg viewBox="0 0 640 250" width="640" height="250" xmlns="http://www.w3.org/2000/svg" role="img" style="font-family:system-ui,sans-serif;font-size:14px"><defs><marker id="twah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><rect x="40" y="30" width="280" height="170" fill="var(--accent2)" fill-opacity="0.12" stroke="none"/><line x1="320" y1="24" x2="320" y2="206" stroke="currentColor" stroke-width="2"/><text x="320" y="18" text-anchor="middle" fill="currentColor">z = 0</text><line x1="40" y1="225" x2="600" y2="225" stroke="var(--muted)" stroke-width="1.2" marker-end="url(#twah)"/><text x="606" y="229" fill="currentColor" font-style="italic">z</text><text x="180" y="50" text-anchor="middle" fill="currentColor">dielectric, z &lt; 0</text><text x="180" y="68" text-anchor="middle" fill="var(--muted)" style="font-size:12px">μ = μ₀, ε unknown</text><text x="470" y="50" text-anchor="middle" fill="currentColor">free space, z &gt; 0</text><text x="470" y="68" text-anchor="middle" fill="var(--muted)" style="font-size:12px">η₀ = 120π Ω</text><line x1="560" y1="110" x2="332" y2="110" stroke="var(--hi)" stroke-width="2.4" marker-end="url(#twah)"/><text x="470" y="102" text-anchor="middle" fill="var(--hi)">incident, toward −z</text><line x1="332" y1="160" x2="560" y2="160" stroke="var(--accent)" stroke-width="2.4" marker-end="url(#twah)"/><text x="470" y="185" text-anchor="middle" fill="var(--accent)">reflected, toward +z</text><line x1="308" y1="135" x2="70" y2="135" stroke="var(--accent2)" stroke-width="2.4" marker-end="url(#twah)"/><text x="180" y="127" text-anchor="middle" fill="var(--accent2)">transmitted (measured)</text><text x="180" y="160" text-anchor="middle" fill="var(--accent2)" style="font-size:12px">ŷ 40 e<tspan dy="-6" style="font-size:10px">+j10z</tspan><tspan dy="6"> V/m</tspan></text></svg>
<figcaption><strong>The geometry of this variant (seed 949).</strong> The wave arrives from the free-space side (right) and travels toward −z. Only the transmitted wave on the left is given; the incident and reflected waves on the right are what the question asks you to rebuild.</figcaption>
</figure>

**(a)** Find the phase constant in free space $\beta_1$ (rad/m), and the relative permittivity $\epsilon_r$ and the intrinsic impedance $\eta_t$ ($\Omega$) of the dielectric.

**(b)** Find the reflection and transmission coefficients for the electric field at the interface, $\Gamma$ and $\tau$.

**(c)** Write the incident and reflected phasors as $\tilde{\mathbf{E}}_i = \hat y\,E_{i0}\,e^{(\cdots)}$ and $\tilde{\mathbf{E}}_r = \hat y\,E_{r0}\,e^{(\cdots)}$. Find the two amplitudes $E_{i0}$ and $E_{r0}$ (signed, V/m).

**(d)** Which is the reflected phasor $\tilde{\mathbf{E}}_r$ (in V/m)?
- $\hat{y}\,(-20)\,e^{-j5z}$
- $\hat{y}\,(-20)\,e^{+j5z}$
- $\hat{y}\,20\,e^{-j5z}$
- $\hat{y}\,(-20)\,e^{-j10z}$

**(e)** The reflected magnetic-field phasor on the interface has a single component, along $\hat x$. Find it (signed): $\tilde H_{r,x}(z = 0)$ in mA/m.

**(f)** What percentage of the incident time-average power enters the dielectric? Find also the $z$ component of the transmitted wave's time-average Poynting vector, $\langle S_{t,z}\rangle$ (signed, $\mathrm{W/m^2}$).

PrairieLearn may shuffle the options in (d). Try the variant yourself before reading on.

## The plan

> [!recipe] Work backwards from the transmitted wave
> 1. Read the direction and $\beta_t$ off the transmitted phasor. $\beta_1 = \omega/c$, and $\sqrt{\epsilon_r} = \beta_t/\beta_1$.
> 2. $\eta_t = \omega\mu_0/\beta_t = \eta_0/\sqrt{\epsilon_r}$.
> 3. $\Gamma = (\eta_t-\eta_0)/(\eta_t+\eta_0)$, $\tau = 1+\Gamma$.
> 4. $E_{i0} = E_{t0}/\tau$, $E_{r0} = \Gamma E_{i0}$; check $E_{i0}+E_{r0} = E_{t0}$.
> 5. The reflected wave lives in free space and travels back: free-space $\beta_1$ and $\eta_0$, reversed exponent, $\tilde{\mathbf{H}}_r = (-\hat u)\times\tilde{\mathbf{E}}_r/\eta_0$.
> 6. Power: the transmitted fraction is $1-\Gamma^2$ (not $\tau^2$), and $\langle\mathbf{S}_t\rangle = \hat u\,E_{t0}^2/(2\eta_t)$.

## Solution

The geometry is the mirror image of the lecture's: here the incident wave comes from $z > 0$ and travels toward $-\hat z$. The formulas for $\Gamma$ and $\tau$ do not care which way the axis points, because they only use "region of the incident wave" and "region beyond". Note that in this question, as in Lecture 25, $\tau$ is the transmission coefficient, not the angle of $\eta$.

### (a) β₁, ε_r and η_t

The transmitted phasor $e^{+j10z}$ has its phase *growing* with $z$, so it travels toward $-\hat z$, into the dielectric, as it should. Its phase constant is the one inside the dielectric: $\beta_t = 10\ \mathrm{rad/m}$. In free space

$$
\beta_1 = \frac{\omega}{c} = \frac{1.5\times10^{9}}{3\times10^{8}} = 5\ \mathrm{rad/m}.
$$

In a non-magnetic dielectric $\beta = \omega\sqrt{\mu_0\epsilon_r\epsilon_0} = \sqrt{\epsilon_r}\,\beta_1$, so $\sqrt{\epsilon_r} = \beta_t/\beta_1 = 10/5 = 2$ and $\epsilon_r = 4$. For the impedance use the given $\eta\gamma = j\omega\mu$ with $\gamma = j\beta_t$ (no loss):

$$
\eta_t = \frac{\omega\mu_0}{\beta_t} = \frac{(1.5\times10^{9})(4\pi\times10^{-7})}{10} = 60\pi = 188.5\ \Omega,
$$

which is $\eta_0/\sqrt{\epsilon_r} = 120\pi/2$, as expected. Answers: $\boldsymbol{\beta_1 = 5\ \mathrm{rad/m}}$, $\boldsymbol{\epsilon_r = 4}$, $\boldsymbol{\eta_t = 188.5\ \Omega}$.

### (b) Γ and τ

$$
\Gamma = \frac{\eta_t-\eta_0}{\eta_t+\eta_0} = \frac{60\pi-120\pi}{60\pi+120\pi} = -\frac13 = -0.3333,
\qquad \tau = 1+\Gamma = \frac23 = 0.6667 .
$$

$\Gamma$ is negative because the wave goes into the medium with the smaller impedance. Answers: $\boldsymbol{\Gamma = -0.3333}$, $\boldsymbol{\tau = 0.6667}$.

### (c) The incident and reflected amplitudes

$\tau$ is defined as $E_{t0}/E_{i0}$ at the interface, so work it backwards:

$$
E_{i0} = \frac{E_{t0}}{\tau} = \frac{40}{2/3} = 60\ \mathrm{V/m},\qquad E_{r0} = \Gamma E_{i0} = -\tfrac13(60) = -20\ \mathrm{V/m}.
$$

Check with the boundary condition (tangential $\mathbf{E}$ is continuous at $z = 0$): $E_{i0}+E_{r0} = 60-20 = 40 = E_{t0}$. Answers: $\boldsymbol{E_{i0} = 60\ \mathrm{V/m}}$, $\boldsymbol{E_{r0} = -20\ \mathrm{V/m}}$.

### (d) The reflected phasor

The incident wave is in free space and travels toward $-\hat z$, like the transmitted one: $\tilde{\mathbf{E}}_i = \hat y\,60\,e^{+j5z}$. The reflected wave is in free space too (so $\beta_1 = 5$) but travels back toward $+\hat z$, so its exponent flips: $\tilde{\mathbf{E}}_r = \hat y\,(-20)\,e^{-j5z}$.

The other options each make one slip: $e^{+j5z}$ travels the same way as the incident wave; $+20$ has the wrong sign ($\Gamma < 0$ here); $e^{-j10z}$ uses the dielectric's phase constant for a wave that never enters the dielectric. Answer: $\boldsymbol{\hat y\,(-20)\,e^{-j5z}}$.

### (e) The reflected magnetic field at the interface

The partner field of a wave travelling along $\hat u_r$ is $\hat u_r\times\tilde{\mathbf{E}}/\eta$. Here $\hat u_r = +\hat z$ (the reflected direction) and $\eta = \eta_0$:

$$
\tilde{\mathbf{H}}_r(0) = \frac{(+\hat z)\times\hat y\,(-20)}{120\pi} = \frac{(-\hat x)(-20)}{377.0} = +\hat x\,0.05305\ \mathrm{A/m}.
$$

Answer: $\boldsymbol{\tilde H_{r,x}(0) = +53.05\ \mathrm{mA/m}}$. Two minus signs cancel: the cross product gives $-\hat x$ and $E_{r0}$ is negative.

### (f) The power split

The reflected fraction of the incident power is $\Gamma^2 = 1/9 = 0.1111$, so the fraction that enters the dielectric is

$$
1-\Gamma^2 = \frac89 = 88.89\,\% .
$$

The transmitted wave's Poynting vector points along its travel, $-\hat z$:

$$
\langle\mathbf{S}_t\rangle = \hat u\,\frac{E_{t0}^2}{2\eta_t} = -\hat z\,\frac{40^2}{2(188.5)} = -\hat z\,4.244\ \mathrm{W/m^2}.
$$

Check the balance: the incident wave carries $60^2/(2\times377.0) = 4.775\ \mathrm{W/m^2}$, the reflected one $20^2/(2\times377.0) = 0.531\ \mathrm{W/m^2}$, and $4.775-0.531 = 4.244$. Answers: **88.89 %** and $\boldsymbol{\langle S_{t,z}\rangle = -4.244\ \mathrm{W/m^2}}$.

Note that $\tau^2 = 4/9$ is *not* the transmitted power fraction: the transmitted wave sits in a medium with a different impedance, and power goes as $E^2/\eta$.

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\beta_1$ | $5\ \mathrm{rad/m}$ |
| (a) | $\epsilon_r$ | $4$ |
| (a) | $\eta_t$ | $188.5\ \Omega$ |
| (b) | $\Gamma$ | $-0.3333$ |
| (b) | $\tau$ | $0.6667$ |
| (c) | $E_{i0}$ | $60\ \mathrm{V/m}$ |
| (c) | $E_{r0}$ | $-20\ \mathrm{V/m}$ |
| (d) | $\tilde{\mathbf{E}}_r$ | $\hat y\,(-20)\,e^{-j5z}\ \mathrm{V/m}$ |
| (e) | $\tilde H_{r,x}(0)$ | $53.05\ \mathrm{mA/m}$ |
| (f) | transmitted power | $88.89\,\%$ |
| (f) | $\langle S_{t,z}\rangle$ | $-4.244\ \mathrm{W/m^2}$ |

## Traps

> [!trap] What this question is built to catch
> - **Using the transmitted exponent as $\beta_1$.** The 10 in $e^{+j10z}$ is the dielectric's $\beta_t$; free space has $\beta_1 = \omega/c$.
> - **The reflected wave in the wrong medium or direction.** It stays in free space ($\beta_1$, $\eta_0$) and travels back: flip the sign of the exponent.
> - **Losing the sign of $\Gamma$.** Into a lower impedance, $\Gamma < 0$ and the reflected $\mathbf{E}$ is opposite to the incident one at the interface.
> - **The direction of $\tilde{\mathbf{H}}_r$.** Use the reflected travel direction in $\hat u\times\tilde{\mathbf{E}}$, then carry the sign of $E_{r0}$.
> - **$\tau^2$ as the power fraction.** The transmitted fraction is $1-\Gamma^2$; $\tau^2$ ignores the change of impedance.
> - **The sign of $\langle S_{t,z}\rangle$.** The transmitted wave travels toward $-\hat z$ here, so the component is negative.

## How the variants differ

`server.py` picks the refractive index $n = \sqrt{\epsilon_r} \in \{1.2, 1.5, 2, 3, 4\}$ and amplitudes that make $E_{t0}$, $E_{i0}$ and $E_{r0}$ all integers (for example $n = 3$ gives $E_{t0}:E_{i0}:E_{r0} = 1:2:-1$), scaled by a small factor. Then $\Gamma = (1-n)/(1+n)$ and $\tau = 2/(1+n)$ are always negative and between 0 and 1 respectively. Also drawn:

- $\omega$ from $1.5$, $3$ or $6\times10^{9}$, or $3$, $6$ or $9\times10^{8}\ \mathrm{rad/s}$, which sets $\beta_1 = \omega/c$.
- The travel axis and the axis of $\mathbf{E}$ (any two different axes), and which side of the interface is free space. When free space is on the negative side, the incident wave travels toward $+$, the transmitted phasor reads $e^{-j\beta_t w}$, the reflected one $e^{+j\beta_1 w}$, and the sign of $\langle S_{t,w}\rangle$ is positive.
- The axis of $\tilde{\mathbf{H}}_r$ follows from $(-\hat u)\times\hat a$; its sign comes from that cross product times the sign of $E_{r0}$.

The method does not change between variants.

## Related

- [[3-maxwell-and-waves/25-wave-reflection-and-transmission#2-matching-tangential-e-and-h-γ-and-τ|Lecture 25 §2 Matching tangential E and H]] and [[3-maxwell-and-waves/25-wave-reflection-and-transmission#4-power-balance|§4 Power balance]]
- [[3-maxwell-and-waves/21-monochromatic-waves-and-phasor-notation#4-plane-wave-phasors-and-the-direction-of-travel-trap|Lecture 21 §4 The direction-of-travel trap]]
- Concepts: [[concepts/reflection-and-transmission|Reflection and transmission coefficients]] · [[concepts/boundary-conditions|Boundary conditions]] · [[concepts/intrinsic-impedance|Intrinsic impedance]] · [[concepts/time-average-power|Time-average power]]
- Worked problem: [[problems/working-back-from-a-transmitted-wave|Working back from a transmitted wave]]
- Practice: [[practice/25-reflection-and-transmission#252-signs-at-the-interface|25.2 Signs at the interface]], [[practice/25-reflection-and-transmission#255-permittivity-from-a-reflection|25.5 Permittivity from a reflection]] and the rest of [[practice/25-reflection-and-transmission|Practice 25]]
- Past paper: [[exams/e3-sp18#2-working-back-from-a-transmitted-wave-20-points|SP18 Exam 3 #2]]
- [[0-toolkit/09-lectures-21-30-summary#6-reflection-standing-waves-radiation-pressure-lectures-2526|Lectures 21–30 summary §6 Reflection]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
