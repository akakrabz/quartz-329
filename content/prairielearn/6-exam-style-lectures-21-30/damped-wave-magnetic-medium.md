---
title: "A damped wave in a magnetic, conducting medium"
description: "Worked variant (seed 2038) of the PrairieLearn question `damped-wave-magnetic-medium`: read α and β off a damped wave in a μ = 2μ₀ medium, then find λ, v_p, δ, η, the H phasor, the power at a depth, and the loss tangent at two frequencies."
tags: [prairielearn, worked-variant, waves]
aliases: ["damped-wave-magnetic-medium"]
---

This is the PrairieLearn question `waves/damped-wave-magnetic-medium`. It appears in **Practice 8 · Exam-style problems, Lectures 21–30** and **Practice 9 · Final review**, in the "Waves in lossy media" pool of **Practice Exam 2 · Practice exam, Lectures 21–30** and in the "Lectures 21–30" pool of **Practice Exam 3 · Final practice exam**. It draws on [[3-maxwell-and-waves/21-monochromatic-waves-and-phasor-notation|Lecture 21]] (phasors, the partner field, time averages), [[3-maxwell-and-waves/22-phasor-maxwell-equations-and-damped-waves|Lecture 22]] (damped waves, $\gamma$ and $\eta$) and [[3-maxwell-and-waves/23-imperfect-dielectrics-and-good-conductors|Lecture 23]] (the loss tangent and the two regimes). This page solves one variant, seed 2038. The variants on [pl.vops.ch](https://pl.vops.ch) have different numbers, and they change the travel axis and its sign, the axis of $\mathbf{E}$, whether the field is printed as a time function or as a phasor, $\mu$, and whether the frequency is raised or lowered in part (f).

## The variant (seed 2038)

A homogeneous, source-free medium has real, positive conductivity $\sigma$ and permittivity $\epsilon$, and permeability $\mu = 2\mu_0$. The electric field of a uniform plane wave is

$$
\mathbf{E} = 2\,e^{-0.2y}\cos\!\big(4\pi\times10^{6}\,t - 0.2\sqrt{3}\,y+120^\circ\big)\,\hat{x}\ \ \mathrm{V/m},
$$

with $y$ in metres and $t$ in seconds. Phasors follow $\mathbf{F}(\mathbf{r},t) = \mathrm{Re}\{\tilde{\mathbf{F}}(\mathbf{r})\,e^{j\omega t}\}$. Write $\gamma = \alpha + j\beta$ and $\eta = \lvert\eta\rvert e^{j\tau}$. Given: $\gamma\eta = j\omega\mu$ and $\gamma/\eta = \sigma + j\omega\epsilon$. Use $\mu_0 = 4\pi\times10^{-7}\ \mathrm{H/m}$.

**(a)** In which direction does the wave travel? Options: $+\hat x$, $-\hat x$, $+\hat y$, $-\hat y$, $+\hat z$, $-\hat z$. Then read off the attenuation constant $\alpha$ (Np/m) and the phase constant $\beta$ (rad/m).

**(b)** Find the wavelength $\lambda$ (m), the phase velocity $v_p$ (box in units of $10^{8}\ \mathrm{m/s}$) and the penetration depth $\delta = 1/\alpha$ (m).

**(c)** Find the intrinsic impedance in polar form, $\eta = \lvert\eta\rvert e^{j\tau}$: $\lvert\eta\rvert$ in $\Omega$ and $\tau$ in degrees.

**(d)** The magnetic-field phasor has the form $\tilde{\mathbf{H}} = \hat{h}\,H_0\,e^{j\phi_H}\,e^{-\gamma y}$ with $H_0 > 0$. Which unit vector is $\hat h$? Options: $-\hat z$, $+\hat x$, $+\hat z$, $-\hat x$. Then find $H_0$ (mA/m) and $\phi_H$ (degrees, between $-180^\circ$ and $180^\circ$).

**(e)** Find the $y$ component of the time-average Poynting vector $\langle\mathbf{S}\rangle$ on the plane $y = 1\ \mathrm{m}$ (signed: positive means along $+\hat y$), in $\mathrm{mW/m^2}$.

**(f)** Find the loss tangent $\sigma/\omega\epsilon$ of the medium at this frequency. The frequency is now **raised by a factor of 1000**, with $\sigma$, $\epsilon$ and $\mu$ unchanged. Find the new loss tangent. Taking a good conductor to mean $\sigma/\omega\epsilon > 10$ and an imperfect dielectric to mean $\sigma/\omega\epsilon < 0.1$, at the new frequency the medium is: a perfect dielectric (lossless) / a good conductor / an imperfect (low-loss) dielectric / neither: in between the two.

PrairieLearn may shuffle the options in (d) and in the last item of (f). Try the variant yourself before reading on.

## The plan

> [!recipe] Decode the wave from its exponent
> 1. Read the travel direction, $\alpha$ and $\beta$ off the exponent: the amplitude decays, and the phase lags, along the travel.
> 2. $\lambda = 2\pi/\beta$, $v_p = \omega/\beta$, $\delta = 1/\alpha$.
> 3. Write $\gamma$ in polar form and use $\gamma\eta = j\omega\mu$: $\lvert\eta\rvert = \omega\mu/\lvert\gamma\rvert$, $\tau = 90^\circ - \angle\gamma$. Remember $\mu = 2\mu_0$.
> 4. $\tilde{\mathbf{H}} = \hat u\times\tilde{\mathbf{E}}/\eta$: direction $\hat u\times\hat x$, size $E_0/\lvert\eta\rvert$, phase $\phi_E - \tau$.
> 5. $\langle S\rangle = \dfrac{E_0^2}{2\lvert\eta\rvert}\cos\tau\,e^{-2\alpha d}$ a distance $d$ along the travel.
> 6. Loss tangent $= 2\alpha\beta/(\beta^2-\alpha^2)$; at fixed $\sigma$ and $\epsilon$ it goes as $1/\omega$.

## Solution

### (a) Direction, α and β

Compare the field with the course's damped wave $\lvert E_0\rvert e^{\mp\alpha y}\cos(\omega t\mp\beta y + \angle E_0)$. Here both signs are minus: the amplitude $e^{-0.2y}$ shrinks as $y$ grows, and the phase $-0.2\sqrt3\,y$ has the opposite sign to $\omega t$. Both say the wave travels toward $+\hat y$. The field points along $\hat x$, and nothing depends on $z$, so the $x$ and $z$ options are out: a plane wave travels at right angles to its field, along the coordinate in the exponent.

The direction is $\mathbf{+\hat y}$, with $\boldsymbol{\alpha = 0.2\ \mathrm{Np/m}}$ and $\boldsymbol{\beta = 0.2\sqrt3 = 0.3464\ \mathrm{rad/m}}$.

### (b) Wavelength, phase velocity, penetration depth

The angular frequency is the coefficient of $t$: $\omega = 4\pi\times10^{6}\ \mathrm{rad/s}$ ($f = 2\ \mathrm{MHz}$).

$$
\lambda = \frac{2\pi}{\beta} = \frac{2\pi}{0.3464} = 18.14\ \mathrm{m},\qquad
v_p = \frac{\omega}{\beta} = \frac{4\pi\times10^{6}}{0.3464} = 3.628\times10^{7}\ \mathrm{m/s},\qquad
\delta = \frac1\alpha = 5\ \mathrm{m}.
$$

The box for $v_p$ is in units of $10^{8}\ \mathrm{m/s}$, so enter 0.3628. Answers: $\boldsymbol{\lambda = 18.14\ \mathrm{m}}$, $\boldsymbol{v_p = 0.3628\times10^{8}\ \mathrm{m/s}}$, $\boldsymbol{\delta = 5\ \mathrm{m}}$.

### (c) Intrinsic impedance

You do not know $\sigma$ or $\epsilon$ yet, and you do not need them: $\gamma\eta = j\omega\mu$ gives $\eta = j\omega\mu/\gamma$ directly. The numbers form a 30-60-90 triangle:

$$
\gamma = 0.2 + j0.2\sqrt3 = 0.4\,e^{j60^\circ}\ \mathrm{m^{-1}},\qquad
\omega\mu = (4\pi\times10^{6})(2\times4\pi\times10^{-7}) = 3.2\pi^2 = 31.58\ \Omega/\mathrm{m}.
$$

Dividing $j\omega\mu = 31.58\,e^{j90^\circ}$ by $\gamma$ divides the sizes and subtracts the angles:

$$
\lvert\eta\rvert = \frac{\omega\mu}{\lvert\gamma\rvert} = \frac{31.58}{0.4} = 78.96\ \Omega,\qquad
\tau = 90^\circ - 60^\circ = 30^\circ.
$$

Answers: $\boldsymbol{\lvert\eta\rvert = 78.96\ \Omega}$, $\boldsymbol{\tau = 30^\circ}$. With $\mu_0$ instead of $2\mu_0$ you would get half the size, which is the trap the hint warns about.

### (d) The magnetic-field phasor

First write the electric-field phasor. The cosine's phase $120^\circ$ becomes $e^{j120^\circ}$, so $\tilde{\mathbf{E}} = \hat x\,2\,e^{j120^\circ}e^{-\gamma y}$. The partner field is

$$
\tilde{\mathbf{H}} = \frac{1}{\eta}\,\hat u\times\tilde{\mathbf{E}} = \frac{(+\hat y)\times\hat x}{78.96\,e^{j30^\circ}}\,2\,e^{j120^\circ}e^{-\gamma y} = -\hat z\,(25.33\times10^{-3})\,e^{j90^\circ}\,e^{-\gamma y}\ \mathrm{A/m}.
$$

Three things happened. The direction is $(+\hat y)\times\hat x = -\hat z$. The size is $2/78.96 = 25.33\ \mathrm{mA/m}$. The phase dropped by $\tau$: $\phi_H = 120^\circ - 30^\circ = 90^\circ$, so $\mathbf{H}$ lags $\mathbf{E}$ by $30^\circ$. Check with the power: $\hat x\times(-\hat z) = +\hat y$, along the travel. The $\pm\hat x$ options are parallel to $\mathbf{E}$, which a plane wave's $\mathbf{H}$ never is; $+\hat z$ points $\mathbf{E}\times\mathbf{H}$ backwards.

Answers: $\boldsymbol{\hat h = -\hat z}$, $\boldsymbol{H_0 = 25.33\ \mathrm{mA/m}}$, $\boldsymbol{\phi_H = 90^\circ}$.

The same phasor can also be written $+\hat z\,H_0\,e^{-j90^\circ}e^{-\gamma y}$, because flipping the unit vector is the same as adding $180^\circ$. The key accepts only the form built as above: $\hat h = \hat u\times\hat x$ and $\phi_H = \phi_E - \tau$.

### (e) Power on the plane y = 1 m

For one component with complex $\eta$, $\tfrac12\mathrm{Re}\{\tilde{\mathbf{E}}\times\tilde{\mathbf{H}}^*\}$ gives

$$
\langle\mathbf{S}\rangle = \hat u\,\frac{\lvert\tilde E\rvert^2}{2\lvert\eta\rvert}\cos\tau .
$$

On $y = 0$: $\dfrac{2^2}{2(78.96)}\cos30^\circ = 0.02533\times0.8660 = 21.94\ \mathrm{mW/m^2}$. The plane $y = 1\ \mathrm{m}$ is $1\ \mathrm{m}$ further along the travel. There $\lvert\tilde E\rvert$ has fallen by $e^{-\alpha d}$, so the power has fallen by $e^{-2\alpha d} = e^{-0.4} = 0.6703$:

$$
\langle S_y\rangle(1\ \mathrm{m}) = 21.94\times0.6703 = 14.70\ \mathrm{mW/m^2}.
$$

It points along $+\hat y$, so the sign is positive. Answer: $\boldsymbol{\langle S_y\rangle = 14.70\ \mathrm{mW/m^2}}$.

### (f) Loss tangent, then 1000 times the frequency

Square $\gamma$: $\gamma^2 = j\omega\mu(\sigma + j\omega\epsilon) = -\omega^2\mu\epsilon + j\omega\mu\sigma$. Compare real and imaginary parts with $\gamma^2 = (\alpha^2-\beta^2) + j2\alpha\beta$:

$$
\beta^2-\alpha^2 = \omega^2\mu\epsilon,\qquad 2\alpha\beta = \omega\mu\sigma
\quad\Longrightarrow\quad
\frac{\sigma}{\omega\epsilon} = \frac{2\alpha\beta}{\beta^2-\alpha^2} = \frac{2(0.2)(0.3464)}{0.12-0.04} = \frac{0.1386}{0.08} = 1.732 .
$$

$\omega$ and $\mu$ cancel, so the factor 2 in $\mu$ does not matter here. A quicker route: $\tau = \tfrac12\tan^{-1}(\sigma/\omega\epsilon)$, so $\sigma/\omega\epsilon = \tan60^\circ = \sqrt3$. For the record, $\sigma = 2\alpha\beta/(\omega\mu) = 4.39\times10^{-3}\ \mathrm{S/m}$ and $\epsilon_r = 22.8$.

The loss tangent is $\sigma/(\omega\epsilon)$ with $\sigma$ and $\epsilon$ fixed, so it goes as $1/\omega$. Raising the frequency 1000 times divides it by 1000: $1.732\times10^{-3}$. That is below 0.1, so the medium is now an imperfect dielectric. It is not a perfect dielectric, because $\sigma \ne 0$ at every frequency; it is not a good conductor (that needs more than 10); and it is not in between (that needs 0.1 to 10).

Answers: $\boldsymbol{\sigma/\omega\epsilon = 1.732}$, new $\boldsymbol{\sigma/\omega\epsilon = 1.732\times10^{-3}}$, **an imperfect (low-loss) dielectric**.

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | direction of travel | $+\hat y$ |
| (a) | $\alpha$ | $0.2\ \mathrm{Np/m}$ |
| (a) | $\beta$ | $0.3464\ \mathrm{rad/m}$ |
| (b) | $\lambda$ | $18.14\ \mathrm{m}$ |
| (b) | $v_p$ | $0.3628\times10^{8}\ \mathrm{m/s}$ |
| (b) | $\delta$ | $5\ \mathrm{m}$ |
| (c) | $\lvert\eta\rvert$ | $78.96\ \Omega$ |
| (c) | $\tau$ | $30^\circ$ |
| (d) | $\hat h$ | $-\hat z$ |
| (d) | $H_0$ | $25.33\ \mathrm{mA/m}$ |
| (d) | $\phi_H$ | $90^\circ$ |
| (e) | $\langle S_y\rangle$ at $y = 1\ \mathrm{m}$ | $14.70\ \mathrm{mW/m^2}$ |
| (f) | $\sigma/\omega\epsilon$ | $1.732$ |
| (f) | new $\sigma/\omega\epsilon$ | $1.732\times10^{-3}$ |
| (f) | regime at the new frequency | imperfect (low-loss) dielectric |

## Traps

> [!trap] What this question is built to catch
> - **Taking the axis of $\mathbf{E}$ for the travel direction.** The wave travels along the coordinate in the exponent, toward the side where the amplitude shrinks.
> - **Dropping the factor in $\mu$.** $\lvert\eta\rvert = \omega\mu/\lvert\gamma\rvert$ with $\mu = 2\mu_0$ here; with $\mu_0$ every impedance, $H_0$ and power comes out wrong by a factor of 2.
> - **Adding $\tau$ instead of subtracting it.** Dividing by $\eta = \lvert\eta\rvert e^{j\tau}$ makes $\mathbf{H}$ lag $\mathbf{E}$: $\phi_H = \phi_E - \tau$.
> - **The wrong sign on $\hat h$.** Use $\hat u\times\hat x$ with $\hat u$ the travel direction, and check that $\mathbf{E}\times\mathbf{H}$ points along the travel.
> - **Field decay for power decay, and no $\cos\tau$.** Power falls as $e^{-2\alpha d}$, not $e^{-\alpha d}$, and $\langle S\rangle$ carries $\cos\tau$ when $\eta$ is complex.
> - **The frequency scaling backwards.** The loss tangent goes as $1/\omega$: a higher frequency makes the same material more dielectric.

## How the variants differ

`server.py` builds $\alpha$ and $\beta$ from one of three right triangles so that every step works by hand: $1:\sqrt3:2$ (as here, $\angle\gamma = 60^\circ$), $3:4:5$ ($\angle\gamma = 53.13^\circ$, printed as a given) or $5:12:13$ ($\angle\gamma = 67.38^\circ$, also printed). The triangle is scaled by 0.1, 0.2, 0.5, 1 or 2. Also drawn:

- $\omega = m\pi\times10^{n}$ with $m \in \{2, 4, 8\}$, $n \in \{6, 7, 8\}$, kept only if $\epsilon_r$ lands between 1 and 90; $\mu = \mu_0$ (half the draws), $2\mu_0$ or $4\mu_0$.
- The amplitude (2 to 50 V/m) and the phase ($0$, $\pm30^\circ$, $\pm45^\circ$, $60^\circ$, $90^\circ$, $120^\circ$).
- The travel axis, its sign and the axis of $\mathbf{E}$. For travel toward $-w$ the exponent reads $e^{+\alpha w}$ and the phase $+\beta w$; $\hat h$ comes from $\hat u\times\hat a$ with the new $\hat u$, and the Poynting component in (e) is negative.
- The field is printed either as a time function (as here) or as a phasor $\tilde{\mathbf{E}} = E_0\,e^{\mp(\alpha + j\beta)w}e^{j\phi}\hat a$ with $\omega$ stated separately. The method is the same.
- The distance $d$ in (e) is chosen so that $\alpha d$ is between 0.2 and 1.6.
- In (f) the frequency is raised or lowered by 4, 10, 100 or 1000, picked so that the new loss tangent lands clearly in one class (good conductor, imperfect dielectric or in between), away from 0.1 and 10. Lowering the frequency multiplies the loss tangent.

## Related

- [[3-maxwell-and-waves/22-phasor-maxwell-equations-and-damped-waves#4-the-damped-plane-wave|Lecture 22 §4 The damped plane wave]] and [[3-maxwell-and-waves/22-phasor-maxwell-equations-and-damped-waves#5-the-general-formulas-and-how-to-decode-a-damped-wave|§5 How to decode a damped wave]]
- [[3-maxwell-and-waves/21-monochromatic-waves-and-phasor-notation#4-plane-wave-phasors-and-the-direction-of-travel-trap|Lecture 21 §4 The direction-of-travel trap]] and [[3-maxwell-and-waves/21-monochromatic-waves-and-phasor-notation#7-time-averages-straight-from-phasors|§7 Time averages from phasors]]
- [[3-maxwell-and-waves/23-imperfect-dielectrics-and-good-conductors#1-when-does-a-medium-count-as-a-conductor|Lecture 23 §1 When does a medium count as a conductor?]]
- Concepts: [[concepts/propagation-constant|Propagation constant]] · [[concepts/intrinsic-impedance|Intrinsic impedance]] · [[concepts/loss-tangent|Loss tangent]] · [[concepts/time-average-power|Time-average power]]
- Worked problem: [[problems/decoding-a-damped-wave|Decoding a damped wave]]
- Practice: [[practice/22-damped-waves-in-conducting-media#2210-two-components-in-a-magnetic-medium|22.10 Two components in a magnetic medium]] and the rest of [[practice/22-damped-waves-in-conducting-media|Practice 22]]
- Past papers: [[exams/e3-sp19#1-decoding-a-damped-wave-in-a-magnetic-medium-25-points|SP19 Exam 3 #1]] · [[exams/e3-sp17#3-decoding-a-damped-wave-27-points|SP17 Exam 3 #3]]
- [[0-toolkit/09-lectures-21-30-summary#3-damped-waves-γ-and-η-lecture-22|Lectures 21–30 summary §3 Damped waves]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
