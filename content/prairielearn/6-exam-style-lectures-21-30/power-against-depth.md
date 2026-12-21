---
title: "Power against depth in a good conductor"
description: "Worked variant (seed 2307) of the PrairieLearn question `power-against-depth`: a wave going down into moist ground with α = β; find δ, λ, f and |η|, the power at two depths, the dB rate, the heat in a layer, and how δ scales."
tags: [prairielearn, worked-variant, waves]
aliases: ["power-against-depth"]
---

This is the PrairieLearn question `waves/power-against-depth`. It appears in **Practice 8 · Exam-style problems, Lectures 21–30** and in the "Waves in lossy media" pool of **Practice Exam 2 · Practice exam, Lectures 21–30**. It draws on [[3-maxwell-and-waves/22-phasor-maxwell-equations-and-damped-waves|Lecture 22]] (damped waves, $\gamma$ and $\eta$), [[3-maxwell-and-waves/23-imperfect-dielectrics-and-good-conductors|Lecture 23]] (good conductors and skin depth) and, for the heat, Poynting's theorem from [[3-maxwell-and-waves/20-poynting-theorem-and-monochromatic-waves|Lecture 20]]. This page solves one variant, seed 2307. The variants on [pl.vops.ch](https://pl.vops.ch) have different numbers; they change the medium (seawater, moist ground or brine), the depths, the decibel level, and what changes in part (f) (the frequency up or down, or the conductivity).

## The variant (seed 2307)

A uniform plane wave travels straight down into moist ground (moist ground: $\sigma = 0.01\ \mathrm{S/m}$, $\epsilon_r = 15$, $\mu = \mu_0$). With $z$ measured downward from the surface, in metres, its electric-field phasor below the surface is

$$
\tilde{\mathbf{E}} = \hat{y}\,20\,e^{-0.05z}\,e^{-j0.05z}\ \ \mathrm{V/m}.
$$

Phasors follow $\mathbf{E} = \mathrm{Re}\{\tilde{\mathbf{E}}\,e^{j\omega t}\}$. Use $\mu_0 = 4\pi\times10^{-7}\ \mathrm{H/m}$.

**(a)** The attenuation constant and the phase constant of this wave are equal. What does that tell you?
- The medium is an imperfect dielectric with a small loss tangent.
- The medium is a good conductor at this frequency: conduction current dominates ($\sigma/\omega\epsilon \gg 1$), and $\angle\eta = 45^\circ$.
- The medium is a perfect dielectric: $\alpha = \beta$ holds in every lossless medium.
- Nothing: $\alpha = \beta$ in every conducting medium, whatever the frequency.

**(b)** Find the skin depth $\delta$ (m), the wavelength $\lambda$ in the moist ground (m), the frequency $f$ of the wave (kHz), and the magnitude of the intrinsic impedance $\lvert\eta\rvert$ ($\Omega$).

**(c)** Find the time-average power density $\langle S_z\rangle$ just below the surface ($z = 0$) and at the depth $z = 40\ \mathrm{m}$, both in $\mathrm{W/m^2}$.

**(d)** Find the attenuation rate of the *power* in dB/m, and the depth (m) at which the power density is 30 dB below its value at $z = 0$.

**(e)** How much power is turned into heat, per square metre of surface, in the layer $0 < z < 40\ \mathrm{m}$ (time average), in $\mathrm{W/m^2}$?

**(f)** Suppose the wave enters a different material whose conductivity is 4 times larger (same frequency), and the medium is still a good conductor. The skin depth, $\delta$ before the change, becomes: $2\delta$ / $\delta$ (unchanged) / $\tfrac14\delta$ / $\tfrac12\delta$.

PrairieLearn may shuffle the options in (a) and (f). Try the variant yourself before reading on.

## The plan

> [!recipe] Good conductor, power against depth
> 1. Read $\alpha$ and $\beta$ off the phasor. $\alpha = \beta$ means a good conductor: $\gamma = (1+j)\sqrt{\pi f\mu\sigma}$ and $\angle\eta = 45^\circ$.
> 2. $\delta = 1/\alpha$, $\lambda = 2\pi/\beta$, $f = \alpha^2/(\pi\mu_0\sigma)$, $\lvert\eta\rvert = \sqrt2\,\alpha/\sigma$.
> 3. $\langle S_z\rangle(z) = \dfrac{E_0^2}{2\lvert\eta\rvert}\cos45^\circ\,e^{-2\alpha z}$: the power decays twice as fast as the field.
> 4. In decibels the power falls by $8.686\,\alpha$ dB per metre.
> 5. Heat in a layer = power in at the top minus power out at the bottom.
> 6. $\delta = 1/\sqrt{\pi f\mu\sigma}$ for any scaling question.

## Solution

### (a) What α = β means

Compare the phasor with $e^{-\alpha z}e^{-j\beta z}$: $\alpha = \beta = 0.05\ \mathrm{m^{-1}}$. In general $\gamma = \sqrt{j\omega\mu(\sigma + j\omega\epsilon)}$ has $\alpha < \beta$. When conduction current dominates ($\sigma \gg \omega\epsilon$) the bracket is almost real, $\gamma \approx \sqrt{j\omega\mu\sigma} = (1+j)\sqrt{\pi f\mu\sigma}$, and the real and imaginary parts become equal. Then $\eta = j\omega\mu/\gamma$ has the angle $90^\circ - 45^\circ = 45^\circ$.

The other options fail: a perfect dielectric has $\alpha = 0$, not $\alpha = \beta$; a low-loss dielectric has $\alpha \ll \beta$; and $\alpha = \beta$ is not true in every conducting medium, only in the limit $\sigma/\omega\epsilon \gg 1$.

Answer: **a good conductor at this frequency, with $\angle\eta = 45^\circ$.** (Once you know $f$ from (b) you can confirm it: $\sigma/\omega\epsilon = 0.01/(2\pi\times63.33\times10^{3}\times15\epsilon_0) \approx 190$.)

### (b) Skin depth, wavelength, frequency, impedance

The skin depth and the wavelength come straight from the exponents:

$$
\delta = \frac1\alpha = \frac{1}{0.05} = 20\ \mathrm{m},\qquad
\lambda = \frac{2\pi}{\beta} = 2\pi\delta = 125.7\ \mathrm{m}.
$$

For the frequency, use the good-conductor formula $\alpha = \sqrt{\pi f\mu_0\sigma}$ and solve for $f$:

$$
f = \frac{\alpha^2}{\pi\mu_0\sigma} = \frac{(0.05)^2}{\pi(4\pi\times10^{-7})(0.01)} = \frac{2.5\times10^{-3}}{3.948\times10^{-8}} = 6.333\times10^{4}\ \mathrm{Hz} = 63.33\ \mathrm{kHz}.
$$

For the impedance, $\gamma/\eta \approx \sigma$ in a good conductor, so $\eta = \gamma/\sigma = (1+j)\,\alpha/\sigma$:

$$
\lvert\eta\rvert = \frac{\sqrt2\,\alpha}{\sigma} = \frac{\sqrt2\,(0.05)}{0.01} = 7.071\ \Omega .
$$

Answers: $\boldsymbol{\delta = 20\ \mathrm{m}}$, $\boldsymbol{\lambda = 125.7\ \mathrm{m}}$, $\boldsymbol{f = 63.33\ \mathrm{kHz}}$, $\boldsymbol{\lvert\eta\rvert = 7.071\ \Omega}$. Seven ohms, against $377\ \Omega$ in air: a good conductor has a tiny impedance.

### (c) Power just below the surface and at 40 m

$\tilde{\mathbf{H}} = \hat z\times\tilde{\mathbf{E}}/\eta$, and for one component

$$
\langle S_z\rangle(z) = \frac{\lvert\tilde E(z)\rvert^2}{2\lvert\eta\rvert}\cos\angle\eta = \frac{E_0^2}{2\lvert\eta\rvert}\cos45^\circ\,e^{-2\alpha z}.
$$

With $\lvert\eta\rvert = \sqrt2\,\alpha/\sigma$ and $\cos45^\circ = 1/\sqrt2$ this tidies up to $\sigma E_0^2/(4\alpha)\,e^{-2\alpha z}$. At the surface:

$$
\langle S_z\rangle(0) = \frac{(0.01)(20)^2}{4(0.05)} = \frac{4}{0.2} = 20\ \mathrm{W/m^2}.
$$

At $z = 40\ \mathrm{m}$, $2\alpha z = 2(0.05)(40) = 4$, so $\langle S_z\rangle(40\ \mathrm{m}) = 20\,e^{-4} = 20\times0.01832 = 0.3663\ \mathrm{W/m^2}$.

Answers: $\boldsymbol{20\ \mathrm{W/m^2}}$ and $\boldsymbol{0.3663\ \mathrm{W/m^2}}$. Two skin depths down, only 1.8 % of the power is left (the field is still at $e^{-2} = 13.5\,\%$).

### (d) Decibels per metre, and the 30 dB depth

The power ratio over a depth $z$ is $e^{2\alpha z}$. In decibels:

$$
10\log_{10}e^{2\alpha z} = (20\log_{10}e)\,\alpha z = 8.686\,\alpha z\ \ \mathrm{dB},
\qquad 8.686\times0.05 = 0.4343\ \mathrm{dB/m}.
$$

Thirty decibels down needs $z = 30/0.4343 = 69.08\ \mathrm{m}$. Answers: $\boldsymbol{0.4343\ \mathrm{dB/m}}$ and $\boldsymbol{69.08\ \mathrm{m}}$.

The factor is 8.686 because the *power* goes as $e^{-2\alpha z}$. Using $4.343\,\alpha$ ($10\log_{10}e$ per metre) treats the field ratio as a power ratio and gives half the rate.

### (e) Heat in the top 40 m

Poynting's theorem for a slab of unit area: what flows in through the top face minus what flows out through the bottom face is what is turned into heat inside (in the time average the stored energy does not change).

$$
\frac{\langle P\rangle}{\text{area}} = \langle S_z\rangle(0) - \langle S_z\rangle(40\ \mathrm{m}) = 20 - 0.3663 = 19.63\ \mathrm{W/m^2}.
$$

The same number comes from adding up the Joule heating, $\int_0^{40}\tfrac12\sigma\lvert\tilde E\rvert^2\,dz = \tfrac12\sigma E_0^2\,\dfrac{1-e^{-4}}{2\alpha} = 19.63\ \mathrm{W/m^2}$. Answer: $\boldsymbol{19.63\ \mathrm{W/m^2}}$.

### (f) Four times the conductivity

$\delta = 1/\sqrt{\pi f\mu\sigma}$. With $\sigma$ four times larger, $\delta$ is divided by $\sqrt4 = 2$. Answer: $\boldsymbol{\tfrac12\delta}$. The $2\delta$ option goes the wrong way (more conductivity, thinner skin); $\tfrac14\delta$ forgets the square root; "unchanged" forgets that $\delta$ depends on $\sigma$.

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | what $\alpha = \beta$ means | good conductor, $\angle\eta = 45^\circ$ |
| (b) | $\delta$ | $20\ \mathrm{m}$ |
| (b) | $\lambda$ | $125.7\ \mathrm{m}$ |
| (b) | $f$ | $63.33\ \mathrm{kHz}$ |
| (b) | $\lvert\eta\rvert$ | $7.071\ \Omega$ |
| (c) | $\langle S_z\rangle(0)$ | $20\ \mathrm{W/m^2}$ |
| (c) | $\langle S_z\rangle(40\ \mathrm{m})$ | $0.3663\ \mathrm{W/m^2}$ |
| (d) | power attenuation rate | $0.4343\ \mathrm{dB/m}$ |
| (d) | depth for $-30\ \mathrm{dB}$ | $69.08\ \mathrm{m}$ |
| (e) | heat in $0 < z < 40\ \mathrm{m}$ | $19.63\ \mathrm{W/m^2}$ |
| (f) | new skin depth | $\tfrac12\delta$ |

## Traps

> [!trap] What this question is built to catch
> - **Field decay used for power.** $\lvert\tilde E\rvert$ falls as $e^{-\alpha z}$, the power as $e^{-2\alpha z}$. At $z = 40\ \mathrm{m}$ that is $e^{-4}$, not $e^{-2}$.
> - **Forgetting $\cos\angle\eta$.** In a good conductor $\angle\eta = 45^\circ$, so $\langle S\rangle = E_0^2\cos45^\circ/(2\lvert\eta\rvert)$, not $E_0^2/(2\lvert\eta\rvert)$.
> - **The dB factor.** The power rate is $8.686\,\alpha$ dB/m ($20\log_{10}e$ per neper of field).
> - **Thinking $\alpha = \beta$ is a property of any lossy medium.** It is the signature of a good conductor only.
> - **Square-root scaling.** $\delta\propto1/\sqrt{f\sigma}$: four times $\sigma$ halves $\delta$; it does not quarter it.

## How the variants differ

`server.py` picks one of three media, each with its own list of attenuation constants and amplitudes:

- seawater ($\sigma = 4\ \mathrm{S/m}$, $\epsilon_r = 81$), $\alpha \in \{0.1, 0.2, 0.4, 0.5, 1, 2\}\ \mathrm{m^{-1}}$, $E_0 \in \{1, 2, 5\}\ \mathrm{V/m}$;
- moist ground ($\sigma = 0.01\ \mathrm{S/m}$, $\epsilon_r = 15$), $\alpha \in \{0.01, 0.02, 0.04, 0.05\}\ \mathrm{m^{-1}}$, $E_0 \in \{5, 10, 20\}\ \mathrm{V/m}$;
- brine ($\sigma = 1\ \mathrm{S/m}$, $\epsilon_r = 80$), $\alpha \in \{0.5, 1, 2\}\ \mathrm{m^{-1}}$, $E_0 \in \{1, 2, 5\}\ \mathrm{V/m}$.

The field points along $\hat x$ or $\hat y$ (it does not change anything). The second depth is chosen so that $2\alpha d$ is 1, 2, 3 or 4, so the power there is $e^{-1}$ to $e^{-4}$ of the surface value. The decibel level in (d) is 10, 20, 30 or 40 dB. If the surface power is below $0.5\ \mathrm{W/m^2}$ the boxes in (c) and (e) switch to $\mathrm{mW/m^2}$. In (f) one thing changes: the frequency is raised or lowered by 4 or 9, or the conductivity becomes 4 or 9 times larger, always keeping the material a good conductor. Raising $f$ or $\sigma$ by 4 (or 9) divides $\delta$ by 2 (or 3); lowering $f$ multiplies it.

## Related

- [[3-maxwell-and-waves/23-imperfect-dielectrics-and-good-conductors#1-when-does-a-medium-count-as-a-conductor|Lecture 23 §1 When does a medium count as a conductor?]] and [[3-maxwell-and-waves/23-imperfect-dielectrics-and-good-conductors#7-reading-a-lossy-medium-problem|§7 Reading a lossy-medium problem]]
- [[3-maxwell-and-waves/22-phasor-maxwell-equations-and-damped-waves#6-four-regimes-at-a-glance|Lecture 22 §6 Four regimes at a glance]]
- [[3-maxwell-and-waves/20-poynting-theorem-and-monochromatic-waves#4-the-integral-form-a-ledger-for-any-volume|Lecture 20 §4 The integral form of Poynting's theorem]]
- Concepts: [[concepts/skin-depth|Skin depth]] · [[concepts/loss-tangent|Loss tangent]] · [[concepts/intrinsic-impedance|Intrinsic impedance]] · [[concepts/poynting-theorem|Poynting's theorem]] · [[concepts/time-average-power|Time-average power]]
- Worked problem: [[problems/a-radio-wave-into-moist-ground|A radio wave into moist ground]]
- Practice: [[practice/23-imperfect-dielectrics-and-good-conductors#235-power-against-depth-in-seawater|23.5 Power against depth in seawater]] and the rest of [[practice/23-imperfect-dielectrics-and-good-conductors|Practice 23]]
- Past paper: [[exams/e3-fa23#6-power-against-depth-in-water-10-points|FA23 Exam 3 #6]]
- [[0-toolkit/09-lectures-21-30-summary#4-the-two-regimes-and-skin-depth-lecture-23|Lectures 21–30 summary §4 The two regimes and skin depth]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
