---
title: "Good conductors: loss tangent, skin depth, attenuation and the 45° lag"
description: "Worked variant (seed 8353) of the PrairieLearn question `good-conductor-skin-depth`: classify media by their loss tangent, then find the skin depth, |η|, the attenuation in dB and the H lag for a 15 kHz wave in seawater."
tags: [prairielearn, worked-variant, waves, lossy-media]
aliases: ["good-conductor-skin-depth"]
---

This is the PrairieLearn question `waves/good-conductor-skin-depth`, the Lecture 23 item of **Practice 7 · Concept checks, Lectures 20–30**. It draws on [[3-maxwell-and-waves/23-imperfect-dielectrics-and-good-conductors|Lecture 23]] (loss tangent, skin depth, good conductors), built on the damped waves of [[3-maxwell-and-waves/22-phasor-maxwell-equations-and-damped-waves|Lecture 22]]. This page solves one variant (seed 8353). The variants on [pl.vops.ch](https://pl.vops.ch) draw other media and frequencies for part (a), and for parts (b)–(e) a different good conductor (copper, aluminium, stainless steel or seawater), frequency and distance.

## The variant (seed 8353)

Throughout, every medium is non-magnetic ($\mu = \mu_0$), its $\sigma$ and $\epsilon = \epsilon_r\epsilon_0$ are the handbook values given and are treated as independent of frequency, and $\omega = 2\pi f$. Use $\mu_0 = 4\pi\times10^{-7}\ \mathrm{H/m}$ and $\epsilon_0 = 8.854\times10^{-12}\ \mathrm{F/m}$. At a given frequency a medium counts as a **good conductor** if $\sigma/\omega\epsilon \gt 10$ and as an **imperfect dielectric** if $\sigma/\omega\epsilon \lt 0.1$.

**(a)** Classify each medium at the stated frequency as *good conductor*, *imperfect dielectric* or *neither (in between)*. The pool for this variant has the eight media below; PrairieLearn shows five of them.
1. seawater ($\sigma = 4\ \mathrm{S/m}$, $\epsilon_r = 81$) at $f = 60\ \mathrm{Hz}$
2. Bakelite ($\sigma = 10^{-9}\ \mathrm{S/m}$, $\epsilon_r = 4.9$) at $f = 2\ \mathrm{MHz}$
3. seawater ($\sigma = 4\ \mathrm{S/m}$, $\epsilon_r = 81$) at $f = 500\ \mathrm{MHz}$
4. Bakelite ($\sigma = 10^{-9}\ \mathrm{S/m}$, $\epsilon_r = 4.9$) at $f = 250\ \mathrm{kHz}$
5. mica ($\sigma = 10^{-11}\ \mathrm{S/m}$, $\epsilon_r = 6$) at $f = 1\ \mathrm{MHz}$
6. dry earth ($\sigma = 10^{-5}\ \mathrm{S/m}$, $\epsilon_r = 5$) at $f = 5\ \mathrm{MHz}$
7. moist loam soil ($\sigma = 10^{-2}\ \mathrm{S/m}$, $\epsilon_r = 10$) at $f = 50\ \mathrm{MHz}$
8. copper ($\sigma = 5.8\times10^{7}\ \mathrm{S/m}$, $\epsilon_r = 1$) at $f = 100\ \mathrm{kHz}$

**Parts (b)–(e).** A uniform plane wave of frequency $f = 15\ \mathrm{kHz}$ travels down into the seawater ($\sigma = 4\ \mathrm{S/m}$, $\epsilon_r = 81$).

**(b)** Find the loss tangent $\sigma/\omega\epsilon$ (to confirm the regime), and then, with the good-conductor approximations, the skin depth $\delta$ (m) and the magnitude of the intrinsic impedance $\lvert\eta\rvert$ (m$\Omega$).

**(c)** Ignore any reflection at the surface. Between a point just inside the surface and a point a distance $\ell = 10\ \mathrm{m}$ further along the travel, by how many decibels does the time-average power density fall, and what percentage of it is left (%)?

**(d)** At a fixed point inside the seawater, the magnetic field $\mathbf{H}$ of this wave
- leads $\mathbf{E}$ by $45^\circ$: the magnitude of $\mathbf{H}$ peaks $T/8 = 8.33\ \mu\mathrm{s}$ before that of $\mathbf{E}$
- is in phase with $\mathbf{E}$, as in a lossless medium
- lags $\mathbf{E}$ by $90^\circ$: the magnitude of $\mathbf{H}$ peaks $T/4 = 16.7\ \mu\mathrm{s}$ after that of $\mathbf{E}$
- lags $\mathbf{E}$ by $45^\circ$: the magnitude of $\mathbf{H}$ peaks $T/8 = 8.33\ \mu\mathrm{s}$ after that of $\mathbf{E}$

**(e)** Which statement about the wavelength inside the seawater is correct?
- $\lambda = 2\pi\delta = 12.9\ \mathrm{m}$, and over one wavelength the field falls to $e^{-2\pi}\approx0.19\ \%$ of its value
- $\lambda = 2\pi\delta = 12.9\ \mathrm{m}$, and over one wavelength the field falls only by a factor $e$, to $37\ \%$
- $\lambda = c/(f\sqrt{\epsilon_r}) = 2.22\ \mathrm{km}$, as in the same water without its conductivity
- $\lambda = \delta = 2.05\ \mathrm{m}$, because $\alpha = \beta$

Try it on paper before reading on.

## The plan

> [!recipe] Route
> 1. For each medium, compute the loss tangent $\sigma/\omega\epsilon$ with $\omega = 2\pi f$ and the medium's own $\epsilon = \epsilon_r\epsilon_0$. Above 10: good conductor; below 0.1: imperfect dielectric; else neither.
> 2. For the seawater at 15 kHz, confirm $\sigma/\omega\epsilon \gg 10$ before using the good-conductor formulas.
> 3. $\delta = 1/\sqrt{\pi f\mu\sigma}$, $\alpha = \beta = 1/\delta$, $\lvert\eta\rvert = \sqrt{\omega\mu/\sigma}$, $\angle\eta = 45^\circ$.
> 4. Power falls as $e^{-2\ell/\delta}$: that is $8.686\,\ell/\delta$ dB; the fraction left is $e^{-2\ell/\delta}$.
> 5. Lag: $\tilde{\mathbf{H}} = \hat u\times\tilde{\mathbf{E}}/\eta$ subtracts $45^\circ$. Wavelength: $\lambda = 2\pi/\beta = 2\pi\delta$.

## Solution

### (a) Classify by the loss tangent

The loss tangent compares conduction current $\sigma E$ with displacement current $\omega\epsilon E$. Compute it with the medium's own $\epsilon$ and with $\omega = 2\pi f$, not $f$. An equivalent check is the crossover frequency $f_c = \sigma/2\pi\epsilon$: a medium is a good conductor more than ten times below $f_c$ and an imperfect dielectric more than ten times above it.

| medium | $f$ | $\sigma/\omega\epsilon$ | verdict |
|---|---|---|---|
| 1. seawater | 60 Hz | $\dfrac{4}{2\pi(60)(81)(8.854\times10^{-12})} = 1.48\times10^{7}$ | good conductor |
| 2. Bakelite | 2 MHz | $1.83\times10^{-6}$ | imperfect dielectric |
| 3. seawater | 500 MHz | $1.78$ | neither |
| 4. Bakelite | 250 kHz | $1.47\times10^{-5}$ | imperfect dielectric |
| 5. mica | 1 MHz | $3.0\times10^{-8}$ | imperfect dielectric |
| 6. dry earth | 5 MHz | $7.19\times10^{-3}$ | imperfect dielectric |
| 7. moist loam soil | 50 MHz | $0.36$ | neither |
| 8. copper | 100 kHz | $1.04\times10^{13}$ | good conductor |

Seawater appears twice on purpose: a good conductor at 60 Hz, in between at 500 MHz. The verdict belongs to a material *at a frequency*. Row 3 is also the $\epsilon_0$ trap: with $\epsilon_0$ in place of $81\epsilon_0$ you would get $144$ and call it a good conductor. The same slip turns row 7 into $3.6$, still "neither", but only by luck.

**Answers: 1 good conductor, 2 imperfect dielectric, 3 neither, 4 imperfect dielectric, 5 imperfect dielectric, 6 imperfect dielectric, 7 neither, 8 good conductor.**

### (b) Loss tangent, skin depth and |η|

First the regime. $\omega = 2\pi(15\times10^3) = 9.425\times10^{4}\ \mathrm{rad/s}$ and

$$
\omega\epsilon = 9.425\times10^{4}\times81\times8.854\times10^{-12} = 6.759\times10^{-5}\ \mathrm{S/m},\qquad
\frac{\sigma}{\omega\epsilon} = \frac{4}{6.759\times10^{-5}} = 5.92\times10^{4}.
$$

That is far above 10, so the good-conductor approximations hold (the exact $\alpha$ and $\beta$ differ from $1/\delta$ by less than 0.002 %).

Skin depth, with $\pi f\mu_0\sigma = \pi(15\times10^3)(4\pi\times10^{-7})(4) = 0.2369\ \mathrm{m^{-2}}$:

$$
\delta = \frac{1}{\sqrt{\pi f\mu_0\sigma}} = \frac{1}{\sqrt{0.2369}} = 2.055\ \mathrm{m}.
$$

Impedance magnitude:

$$
\lvert\eta\rvert = \sqrt{\frac{\omega\mu_0}{\sigma}} = \sqrt{\frac{9.425\times10^{4}\times4\pi\times10^{-7}}{4}} = \sqrt{0.02961} = 0.1721\ \Omega = 172.1\ \mathrm{m}\Omega.
$$

Check with the other form, $\eta = (1+j)/(\sigma\delta) = (1+j)/(4\times2.055) = 121.7(1+j)\ \mathrm{m}\Omega$: magnitude $121.7\sqrt2 = 172.1\ \mathrm{m}\Omega$, angle $45^\circ$. The lossless formula $\sqrt{\mu/\epsilon} = 41.9\ \Omega$ would be wrong by a factor of 240: conduction, not $\epsilon$, sets $\eta$ here.

**Answers: $\sigma/\omega\epsilon = 5.92\times10^{4}$, $\delta = 2.055\ \mathrm{m}$, $\lvert\eta\rvert = 172.1\ \mathrm{m}\Omega$.**

### (c) Attenuation over 10 m

The field falls as $e^{-\alpha\ell}$ with $\alpha = 1/\delta$; the power density goes as the field squared, so it falls as $e^{-2\ell/\delta}$. Here

$$
\frac{\ell}{\delta} = \frac{10}{2.055} = 4.867,\qquad e^{-2\ell/\delta} = e^{-9.734} = 5.924\times10^{-5}.
$$

In decibels:

$$
10\log_{10}e^{2\ell/\delta} = 8.686\,\frac{\ell}{\delta} = 8.686\times4.867 = 42.27\ \mathrm{dB}.
$$

The rate is $8.686/\delta = 4.227\ \mathrm{dB/m}$. The percentage left is $100\times5.924\times10^{-5} = 0.005924\ \%$. (The field amplitude falls by the same 42.27 dB, because field decibels use $20\log_{10}$.) PrairieLearn accepts the percentage within 7.4 %, since a small rounding in $\delta$ moves it a lot.

**Answers: $42.27\ \mathrm{dB}$, $0.005924\ \%$ left.**

### (d) The lag of H

$\tilde{\mathbf{H}} = \hat u\times\tilde{\mathbf{E}}/\eta$, and $\angle\eta = 45^\circ$. Dividing by $\eta$ subtracts $45^\circ$ from the phase, so $\mathbf{H}$ lags $\mathbf{E}$ by $45^\circ$, one eighth of a period. With $T = 1/f = 66.7\ \mu\mathrm{s}$, $T/8 = 8.33\ \mu\mathrm{s}$: the magnitude of $\mathbf{H}$ peaks $8.33\ \mu\mathrm{s}$ after that of $\mathbf{E}$.

The other options: "leads" has the sign backwards; it would need $\sigma \lt 0$. "In phase" needs a real $\eta$, i.e. a lossless medium. A $90^\circ$ lag is impossible: $\angle\eta = \tfrac12\tan^{-1}(\sigma/\omega\epsilon)$ approaches $45^\circ$ but never passes it, and a $90^\circ$ lag would mean no average power flow.

**Answer: lags $\mathbf{E}$ by $45^\circ$, peaks $T/8 = 8.33\ \mu\mathrm{s}$ after.**

### (e) The wavelength

In a good conductor $\beta = \alpha = 1/\delta$, so

$$
\lambda = \frac{2\pi}{\beta} = 2\pi\delta = 2\pi\times2.055 = 12.9\ \mathrm{m}.
$$

Over one wavelength the field falls by $e^{-\alpha\lambda} = e^{-2\pi} = 1/535 \approx 0.19\ \%$: the wave is essentially gone within one wavelength.

The other options: "falls only by a factor $e$" confuses $\lambda$ with $\delta = \lambda/2\pi$. The $2.22\ \mathrm{km}$ is the lossless wavelength $c/(f\sqrt{81})$, which ignores conduction. "$\lambda = \delta$" drops the $2\pi$.

**Answer: $\lambda = 2\pi\delta = 12.9\ \mathrm{m}$, and the field falls to $e^{-2\pi}\approx0.19\ \%$ over one wavelength.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | the eight media | good, imperfect, neither, imperfect, imperfect, imperfect, neither, good (in the order listed) |
| (b) | $\sigma/\omega\epsilon$ | $5.92\times10^{4}$ |
| (b) | $\delta$ | $2.055\ \mathrm{m}$ |
| (b) | $\lvert\eta\rvert$ | $172.1\ \mathrm{m}\Omega$ |
| (c) | attenuation of the power density | $42.27\ \mathrm{dB}$ |
| (c) | power density left | $0.005924\ \%$ |
| (d) | $\mathbf{H}$ against $\mathbf{E}$ | lags by $45^\circ$, peaks $8.33\ \mu\mathrm{s}$ after |
| (e) | wavelength | $\lambda = 2\pi\delta = 12.9\ \mathrm{m}$, field down to $0.19\ \%$ per wavelength |

## Traps

> [!trap] What this question is built to catch
> - **$\epsilon_0$ instead of the medium's $\epsilon$.** Seawater at 500 MHz gives $1.78$ with $81\epsilon_0$ but $144$ with $\epsilon_0$: the wrong regime.
> - **$f$ instead of $\omega = 2\pi f$** in the loss tangent: a factor of 6.3 that can cross a threshold.
> - **Field ratio used for power.** Over $\ell$ the power falls as $e^{-2\ell/\delta}$, not $e^{-\ell/\delta}$; $0.770\ \%$ is the field ratio here, not the power.
> - **H leads, or lags by $90^\circ$.** In a good conductor $\mathbf{H}$ lags by $45^\circ$, an eighth of a period.
> - **The lossless wavelength.** Inside a good conductor $\lambda = 2\pi\delta$, far shorter than $c/(f\sqrt{\epsilon_r})$.
> - **$\lambda = \delta$.** $\alpha = \beta$ means $\beta = 1/\delta$, so $\lambda = 2\pi\delta$.

## How the variants differ

`server.py` draws:

- **Part (a):** eight (medium, frequency) pairs from copper, aluminium, seawater, moist loam soil, fresh water, dry earth, Bakelite and mica at frequencies from 50 Hz to 10 GHz (wet media go no higher than 500 MHz). Each kind of verdict appears at least twice, at most one metal is used, and no medium appears more than twice. Every pair sits clearly inside its regime (loss tangent above 20, below 0.05, or between 0.2 and 5), so there are no borderline cases. The method never changes.
- **Parts (b)–(e):** a metal in two variants out of three (copper, aluminium or type-304 stainless steel, from 50 Hz to 5.8 GHz) or seawater (40 Hz to 500 kHz), and a distance $\ell$ of about 0.8 to 6 skin depths. For metals the units shrink to mm or $\mu$m and m$\Omega$ or $\mu\Omega$; read the box's unit. For a metal the distractor in (e) is the free-space wavelength $c/f$ instead of $c/(f\sqrt{\epsilon_r})$.
- The percentage box in (c) gets a looser tolerance when $\ell/\delta$ is large (here 7.4 %).

## Related

- [[3-maxwell-and-waves/23-imperfect-dielectrics-and-good-conductors#1-when-does-a-medium-count-as-a-conductor|Lecture 23 §1 When does a medium count as a conductor?]]
- [[3-maxwell-and-waves/23-imperfect-dielectrics-and-good-conductors#4-good-conductors-skin-depth-eta--1jsigmadelta-and-the-45-lag|Lecture 23 §4 Good conductors, skin depth and the 45° lag]] and [[3-maxwell-and-waves/23-imperfect-dielectrics-and-good-conductors#5-why-submarines-are-called-at-very-low-frequencies|§5 Why submarines are called at very low frequencies]]
- [[3-maxwell-and-waves/23-imperfect-dielectrics-and-good-conductors#7-reading-a-lossy-medium-problem|Lecture 23 §7 Reading a lossy-medium problem]]
- [[concepts/loss-tangent|Loss tangent]] · [[concepts/skin-depth|Skin depth]] · [[concepts/intrinsic-impedance|Intrinsic impedance]]
- Worked problem: [[problems/a-radio-wave-into-moist-ground|A radio wave into moist ground]]
- Practice: [[practice/23-imperfect-dielectrics-and-good-conductors#231-six-media-at-one-frequency|23.1 Six media at one frequency]], [[practice/23-imperfect-dielectrics-and-good-conductors#235-power-against-depth-in-seawater|23.5 Power against depth in seawater]], [[practice/23-imperfect-dielectrics-and-good-conductors#2310-calling-a-submarine|23.10 Calling a submarine]]
- [[0-toolkit/09-lectures-21-30-summary#4-the-two-regimes-and-skin-depth-lecture-23|Lectures 21–30 summary §4 The two regimes and skin depth]] · [[exams/exam-3|Exam 3]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
