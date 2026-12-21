---
title: "Decoding a damped plane wave: γ, η, the other field and the medium"
description: "Worked variant (seed 3007) of the PrairieLearn question `damped-wave-decoding`: read α, β and the direction off a damped E field, build η, find H and the medium's σ and ε_r, and judge a pool of statements."
tags: [prairielearn, worked-variant, waves, lossy-media]
aliases: ["damped-wave-decoding"]
---

This is the PrairieLearn question `waves/damped-wave-decoding`, the Lecture 22 item of **Practice 7 · Concept checks, Lectures 20–30**. It draws on [[3-maxwell-and-waves/22-phasor-maxwell-equations-and-damped-waves|Lecture 22]] (damped waves, $\gamma$ and $\eta$), with phasors from [[3-maxwell-and-waves/21-monochromatic-waves-and-phasor-notation|Lecture 21]] and the loss tangent from [[3-maxwell-and-waves/23-imperfect-dielectrics-and-good-conductors|Lecture 23]]. This page solves one variant (seed 3007). The variants on [pl.vops.ch](https://pl.vops.ch) have other numbers, and often a different case: the given field can be $\mathbf{H}$ instead of $\mathbf{E}$, it can be written as a phasor instead of a cosine, the wave can travel along another axis or toward $-$, and the medium can be magnetic ($\mu = 2\mu_0$ to $4\mu_0$).

## The variant (seed 3007)

A uniform plane wave travels through a homogeneous, source-free medium with real, positive conductivity $\sigma$ and permittivity $\epsilon$, and permeability $\mu = \mu_0$. Its E field is

$$
\mathbf{E}(x,t) = -\hat{y}\,5\,e^{-3x}\cos(3\times10^{8}\,t - 4x - 60^\circ)\ \ \mathrm{V/m},
$$

with $x$ in metres and $t$ in seconds. The angular frequency is $\omega = 3\times10^{8}\ \mathrm{rad/s}$, and phasors follow $\mathbf{F}(\mathbf{r},t) = \mathrm{Re}\{\tilde{\mathbf{F}}(\mathbf{r})\,e^{j\omega t}\}$. Write $\gamma = \alpha + j\beta$ and $\eta = \lvert\eta\rvert e^{j\tau}$; in this medium $\gamma\eta = j\omega\mu$ and $\gamma/\eta = \sigma + j\omega\epsilon$. Use $\mu_0 = 4\pi\times10^{-7}\ \mathrm{H/m}$ and $\epsilon_0 = 10^{-9}/(36\pi)\ \mathrm{F/m}$.

**(a)** In which direction does the wave travel?
- toward $-\hat{y}$, along $\mathbf{E}$
- nowhere: a decaying field is a standing wave
- toward $-x$
- toward $+x$

**(b)** Find the attenuation constant $\alpha$ (Np/m), the phase constant $\beta$ (rad/m), the wavelength $\lambda$ (m) and the penetration depth $\delta = 1/\alpha$ (m).

**(c)** Find the magnitude $\lvert\eta\rvert$ ($\Omega$) and the angle $\tau = \angle\eta$ (degrees) of the intrinsic impedance.

**(d)** At a point and an instant at which $\mathbf{E}$ has its largest magnitude and points along $-\hat{y}$, the field $\mathbf{H}$ at the same point and instant points along
- $-\hat{z}$
- $-\hat{y}$, parallel to $\mathbf{E}$
- $+\hat{x}$, the direction of travel
- $+\hat{z}$
- nowhere: $\mathbf{H} = \mathbf{0}$ at that instant, because the two fields are out of phase

Then find the amplitude of $\mathbf{H}$ (its largest magnitude over time) on the plane $x = 0.1\ \mathrm{m}$, in mA/m.

**(e)** Find the conductivity $\sigma$ (mS/m) and the relative permittivity $\epsilon_r = \epsilon/\epsilon_0$ of the medium.

**(f)** Select every true statement about this wave and this medium. The pool for this variant has the 13 statements below; PrairieLearn shows six of them, picked at random, with between one and four true ones among them.
1. Followed along its direction of travel, the amplitude of this wave increases.
2. For this wave $\lvert\mathbf{E}\rvert/\lvert\mathbf{H}\rvert$ (ratio of the amplitudes) equals $\sqrt{\mu/\epsilon}$ for this medium's $\mu$ and $\epsilon$.
3. Over one wavelength along its travel, the amplitude of this wave falls to $0.187\ \%$ of its value.
4. If the frequency were doubled (same $\sigma$, $\epsilon$ and $\mu$), $\beta$ would exactly double.
5. The time-average Poynting vector $\tfrac12\mathrm{Re}\{\tilde{\mathbf{E}}\times\tilde{\mathbf{H}}^*\}$ of this wave points along its direction of travel.
6. The phase velocity $\omega/\beta$ of this wave is smaller than $1/\sqrt{\mu\epsilon}$ evaluated with this medium's $\mu$ and $\epsilon$.
7. The time-average power density of this wave falls as $e^{-2\alpha d}$ with the distance $d$ travelled; one penetration depth further on it is about $13.5\ \%$ of its earlier value.
8. In this medium the amplitude of the conduction current density $\sigma\mathbf{E}$ is $3.43$ times that of the displacement current density.
9. One penetration depth $\delta = 1/\alpha$ further on, the time-average power density has fallen to $1/e$ (about $37\ \%$) of its earlier value.
10. At a fixed point, the magnitude of $\mathbf{H}$ peaks $2.15\ \mathrm{ns}$ before the magnitude of $\mathbf{E}$ does.
11. A wave with the same $\omega$, $\alpha$ and $\beta$ in a medium with twice this $\mu$ would imply the same ratio $\sigma/\omega\epsilon$ as here.
12. At a fixed point the field oscillates with an amplitude that does not change in time; the decay is from point to point.
13. A medium with real, positive $\sigma$, $\epsilon$ and $\mu$ can carry a plane wave whose $\alpha$ exceeds its $\beta$.

Try it on paper before reading on.

## The plan

> [!recipe] Route
> 1. Read the wave: $\omega$ multiplies $t$, $\beta$ multiplies $x$ inside the cosine, $\alpha$ multiplies $x$ in the exponential. The relative sign of the $t$ and $x$ terms gives the direction; check that the amplitude decays that way.
> 2. Lengths: $\lambda = 2\pi/\beta$, $\delta = 1/\alpha$.
> 3. Impedance: $\eta = j\omega\mu/\gamma$, so $\lvert\eta\rvert = \omega\mu/\lvert\gamma\rvert$ and $\tau = 90^\circ - \angle\gamma = \tan^{-1}(\alpha/\beta)$.
> 4. Other field: $\tilde{\mathbf{H}} = \hat u\times\tilde{\mathbf{E}}/\eta$: direction from the cross product, amplitude divided by $\lvert\eta\rvert$, phase minus $\tau$, same decay $e^{-\alpha x}$.
> 5. Medium: $\sigma + j\omega\epsilon = \gamma/\eta = \gamma^2/(j\omega\mu)$; split into real and imaginary parts.
> 6. Statements: test each against $\alpha/\beta = \tan\tau$, power $\propto e^{-2\alpha d}$, and the numbers found above.

## Solution

### (a) Direction of travel

Inside the cosine the phase is $3\times10^8\,t - 4x - 60^\circ$. Follow one crest: keep the phase constant, so $4\,dx = 3\times10^8\,dt$ and $dx/dt = +7.5\times10^7\ \mathrm{m/s}$. The crests move toward $+x$. The rule of thumb is the same thing: opposite signs on the $t$ and $x$ terms mean travel toward $+$.

Check: the amplitude $5e^{-3x}$ shrinks as $x$ grows, so the wave decays in the direction it travels, as it must in a passive medium.

The other options: $-\hat y$ is the direction of $\mathbf{E}$, the polarization, and a plane wave travels perpendicular to its fields. Decay does not make a standing wave: the crests still move at $v_p = \omega/\beta$. Toward $-x$ has the sign rule backwards.

**Answer: toward $+x$.**

### (b) α, β, λ and δ

Read the coefficients straight off the field:

- $\alpha = 3\ \mathrm{Np/m}$ (it multiplies $x$ in $e^{-3x}$),
- $\beta = 4\ \mathrm{rad/m}$ (it multiplies $x$ in the cosine).

Then

$$
\lambda = \frac{2\pi}{\beta} = \frac{2\pi}{4} = 1.571\ \mathrm{m},\qquad \delta = \frac{1}{\alpha} = \frac13\ \mathrm{m} = 0.3333\ \mathrm{m}.
$$

Note that $\gamma = 3 + j4\ \mathrm{m^{-1}}$ is a 3-4-5 triangle: $\lvert\gamma\rvert = 5\ \mathrm{m^{-1}}$ and $\angle\gamma = \tan^{-1}(4/3) = 53.13^\circ$. That makes (c) quick.

**Answers: $\alpha = 3\ \mathrm{Np/m}$, $\beta = 4\ \mathrm{rad/m}$, $\lambda = 1.571\ \mathrm{m}$, $\delta = 0.3333\ \mathrm{m}$.**

### (c) The intrinsic impedance

The statement gives $\gamma\eta = j\omega\mu$, so $\eta = j\omega\mu/\gamma$. With $\mu = \mu_0$:

$$
\omega\mu = 3\times10^8\times4\pi\times10^{-7} = 120\pi = 377.0\ \Omega/\mathrm{m}.
$$

Divide magnitudes and subtract angles ($j$ has angle $90^\circ$):

$$
\lvert\eta\rvert = \frac{\omega\mu}{\lvert\gamma\rvert} = \frac{377.0}{5} = 75.40\ \Omega,\qquad
\tau = 90^\circ - 53.13^\circ = 36.87^\circ .
$$

Equivalently $\tau = \tan^{-1}(\alpha/\beta) = \tan^{-1}(3/4)$. In rectangular form $\eta = 60.32 + j45.24\ \Omega$. Check: $0 \le \tau \lt 45^\circ$, as for every medium with real, positive $\sigma$, $\epsilon$, $\mu$.

**Answers: $\lvert\eta\rvert = 75.40\ \Omega$, $\tau = 36.87^\circ$.**

### (d) Direction and amplitude of H

**Direction.** $\tilde{\mathbf{H}} = \hat u\times\tilde{\mathbf{E}}/\eta$ with $\hat u = +\hat x$. When $\mathbf{E}$ points along $-\hat y$, the cross product gives

$$
(+\hat x)\times(-\hat y) = -\hat z .
$$

Dividing by $\eta$ also delays $\mathbf{H}$ by $\tau = 36.87^\circ$. At the instant $\mathbf{E}$ peaks, $\mathbf{H}$ is at $\cos\tau = 0.8$ of its own peak: smaller, but not zero and not reversed, because $\tau \lt 90^\circ$. So $\mathbf{H}$ points along $-\hat z$ then. Check: $\mathbf{E}\times\mathbf{H} = (-\hat y)\times(-\hat z) = +\hat x$, along the travel.

The other options: $+\hat z$ would make $\mathbf{E}\times\mathbf{H}$ point backwards; $-\hat y$ is parallel to $\mathbf{E}$; $+\hat x$ is along the travel, and a uniform plane wave has no field component there; zero would need a $90^\circ$ lag, which no passive medium gives.

**Answer: $-\hat z$.**

**Amplitude at $x = 0.1\ \mathrm{m}$.** Divide the $\mathbf{E}$ amplitude by $\lvert\eta\rvert$, then apply the decay over the distance travelled:

$$
\frac{5}{75.40} = 66.31\ \mathrm{mA/m}\ \text{at } x = 0,\qquad
66.31\,e^{-3\times0.1} = 66.31\times0.7408 = 49.13\ \mathrm{mA/m}.
$$

The full field is $\mathbf{H}(x,t) = -\hat z\,66.31\,e^{-3x}\cos(3\times10^8\,t - 4x - 96.87^\circ)\ \mathrm{mA/m}$: same decay and same $\beta$, phase $-60^\circ - 36.87^\circ$.

**Answer: $49.13\ \mathrm{mA/m}$.**

### (e) σ and ε_r

Use the second relation, $\sigma + j\omega\epsilon = \gamma/\eta$. Since $\eta = j\omega\mu/\gamma$, this is $\gamma^2/(j\omega\mu)$. First square $\gamma$:

$$
\gamma^2 = (3 + j4)^2 = 9 - 16 + j24 = -7 + j24\ \mathrm{m^{-2}}.
$$

Dividing by $j$ turns $a + jb$ into $b - ja$, so

$$
\sigma + j\omega\epsilon = \frac{-7 + j24}{j\,377.0} = \frac{24 + j7}{377.0}\ \mathrm{S/m}.
$$

Read off the two parts:

$$
\sigma = \frac{24}{377.0} = 0.06366\ \mathrm{S/m} = 63.66\ \mathrm{mS/m},\qquad
\omega\epsilon = \frac{7}{377.0} = 0.01857\ \mathrm{S/m}.
$$

So $\epsilon = 0.01857/(3\times10^8) = 6.189\times10^{-11}\ \mathrm{F/m}$ and $\epsilon_r = \epsilon/\epsilon_0 = 6.189\times10^{-11}\times36\pi\times10^{9} = 7.00$.

In general $\sigma = 2\alpha\beta/\omega\mu$ and $\epsilon = (\beta^2-\alpha^2)/\omega^2\mu$. The loss tangent is $\sigma/\omega\epsilon = 24/7 = 3.43$: neither $\ll 1$ nor $\gg 1$, so neither shortcut of [[3-maxwell-and-waves/22-phasor-maxwell-equations-and-damped-waves#6-four-regimes-at-a-glance|Lecture 22 §6]] applies; the exact relations above are the only route.

**Answers: $\sigma = 63.66\ \mathrm{mS/m}$, $\epsilon_r = 7.00$.**

### (f) The statements

Numbers used: $\tau = 36.87^\circ$, $\sigma/\omega\epsilon = 3.43$, $\lambda = 1.571\ \mathrm{m}$, $\delta = 0.3333\ \mathrm{m}$.

1. **False.** A wave in a passive medium decays along its travel; here $e^{-3x}$ falls toward $+x$.
2. **False.** With $\sigma \gt 0$, $\lvert\eta\rvert = \sqrt{\mu/\epsilon}\,/\,[1 + (\sigma/\omega\epsilon)^2]^{1/4}$. Here $\sqrt{\mu/\epsilon} = 142.5\ \Omega$ but $\lvert\eta\rvert = 75.40\ \Omega$.
3. **False.** Over one wavelength the amplitude falls by $e^{-\alpha\lambda} = e^{-2\pi\alpha/\beta} = e^{-4.712} = 0.898\ \%$. The $0.187\ \% = e^{-2\pi}$ belongs to a good conductor, where $\alpha = \beta$.
4. **False.** $\beta$ is not proportional to $\omega$ in a conducting medium, because $\sigma/\omega\epsilon$ changes with $\omega$. At $2\omega$ with the same $\sigma$ and $\epsilon$, $\beta = 6.46\ \mathrm{rad/m}$, not $8$. The medium is dispersive.
5. **True.** $\langle\mathbf{S}\rangle = \hat u\,(\lvert E_0\rvert^2/2\lvert\eta\rvert)\cos\tau\,e^{-2\alpha d}$, and $\cos\tau = 0.8 \gt 0$.
6. **True.** $\beta^2 = \omega^2\mu\epsilon + \alpha^2 \gt \omega^2\mu\epsilon$, so $\omega/\beta \lt 1/\sqrt{\mu\epsilon}$. Numbers: $7.5\times10^7$ against $1.13\times10^8\ \mathrm{m/s}$.
7. **True.** Power goes as $\lvert E\rvert^2\propto e^{-2\alpha d}$, and $e^{-2} = 0.135$.
8. **True.** The ratio of conduction to displacement current is the loss tangent, $\sigma/\omega\epsilon = 2\alpha\beta/(\beta^2-\alpha^2) = 24/7 = 3.43$. (In other variants the number shown is $\alpha/\beta = \tan\tau$, the angle of $\eta$, and then the statement is false.)
9. **False.** The *field* falls to $1/e$ over $\delta$; the *power* falls to $e^{-2} = 13.5\ \%$.
10. **False.** The delay is right, $\tau/\omega = 0.6435/(3\times10^8) = 2.15\ \mathrm{ns}$, but $\mathbf{H}$ peaks *after* $\mathbf{E}$: dividing by $\eta$ subtracts $\tau$, so $\mathbf{H}$ lags.
11. **True.** $\sigma = 2\alpha\beta/\omega\mu$ and $\epsilon = (\beta^2-\alpha^2)/\omega^2\mu$ both scale as $1/\mu$, so their ratio does not depend on $\mu$.
12. **True.** At a fixed $x$ the field is a steady sinusoid of amplitude $5e^{-3x}$; the decay is in space, not in time.
13. **False.** $\alpha/\beta = \tan\tau$ with $\tau = \tfrac12\tan^{-1}(\sigma/\omega\epsilon) \lt 45^\circ$, so $\alpha \lt \beta$ always.

**True statements: 5, 6, 7, 8, 11, 12.** Tick those of them that appear among your six.

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | direction of travel | toward $+x$ |
| (b) | $\alpha$ | $3\ \mathrm{Np/m}$ |
| (b) | $\beta$ | $4\ \mathrm{rad/m}$ |
| (b) | $\lambda$ | $1.571\ \mathrm{m}$ |
| (b) | $\delta$ | $0.3333\ \mathrm{m}$ |
| (c) | $\lvert\eta\rvert$ | $75.40\ \Omega$ |
| (c) | $\tau$ | $36.87^\circ$ |
| (d) | direction of $\mathbf{H}$ | $-\hat z$ |
| (d) | $\mathbf{H}$ amplitude at $x = 0.1\ \mathrm{m}$ | $49.13\ \mathrm{mA/m}$ |
| (e) | $\sigma$ | $63.66\ \mathrm{mS/m}$ |
| (e) | $\epsilon_r$ | $7.00$ |
| (f) | true statements | 5, 6, 7, 8, 11, 12 (of those shown) |

## Traps

> [!trap] What this question is built to catch
> - **Direction from the field vector.** $-\hat y$ is the polarization. The travel comes from the signs of the $t$ and $x$ terms, and the decay must agree with it.
> - **$\tau$ with the wrong sign, or $\mathbf{H}$ leading.** $\tilde{\mathbf{H}} = \hat u\times\tilde{\mathbf{E}}/\eta$ subtracts $\tau$: $\mathbf{H}$ lags $\mathbf{E}$, never leads, and by less than $45^\circ$.
> - **Forgetting the decay in (d).** The amplitude at $x = 0.1\ \mathrm{m}$ carries $e^{-\alpha x} = e^{-0.3}$; $66.31\ \mathrm{mA/m}$ is the value at $x = 0$.
> - **Using $\mu_0$ when the medium is magnetic.** Here $\mu = \mu_0$, but other variants have $\mu = 2\mu_0$ to $4\mu_0$, and $\omega\mu$ must use it.
> - **$1/e$ for power over one $\delta$.** Field: $1/e$. Power: $e^{-2} = 13.5\ \%$.
> - **$\alpha/\beta$ taken for the loss tangent.** $\alpha/\beta = \tan\tau$; the loss tangent is $\tan 2\tau = 2\alpha\beta/(\beta^2-\alpha^2)$.

## How the variants differ

`server.py` draws:

- **The wave:** $\alpha : \beta$ = 1 : 2, 3 : 4 or $1 : \sqrt3$ (so $\gamma$ or $\gamma^2$ sits on a 3-4-5 or 30-60-90 triangle), $\omega$ from $10^7$ to $8\times10^9\ \mathrm{rad/s}$, and $\mu = \mu_0$ (half the time) up to $4\mu_0$; the draw is kept only if $2 \le \epsilon_r \le 60$ and $1\ \mathrm{mS/m} \le \sigma \le 2\ \mathrm{S/m}$.
- **The geometry:** travel along $x$, $y$ or $z$, toward $+$ or $-$; the field along one of the other two axes, with either sign; an initial phase from $-60^\circ$ to $90^\circ$.
- **What is given:** $\mathbf{E}$ (about two variants in three) or $\mathbf{H}$, written as a real cosine or as a phasor $e^{\mp(\alpha + j\beta)u}$. If $\mathbf{H}$ is given, use $\tilde{\mathbf{E}} = \eta\,\tilde{\mathbf{H}}\times\hat u$: multiply by $\lvert\eta\rvert$ and *add* $\tau$. In phasor form, $e^{-\gamma u}$ travels toward $+u$ and $e^{+\gamma u}$ toward $-u$.
- **Part (d):** the instant asked has the given field along $+$ or $-$ its axis, and the plane lies $0.1$ to $3\ \mathrm{m}$ along the travel (always $0.25 \le \alpha d \le 2.5$). For travel toward $-u$ the plane is at a negative coordinate; the decay uses the distance travelled.
- **Part (f):** the pool is the same 13 statements; three of them change truth from variant to variant: the lag statement (says "after", true, or "before", false), the per-wavelength percentage (this medium's $e^{-\alpha\lambda}$, true, or the good-conductor $0.187\ \%$, false) and the current ratio (the loss tangent, true, or $\alpha/\beta$, false).

## Related

- [[3-maxwell-and-waves/22-phasor-maxwell-equations-and-damped-waves#4-the-damped-plane-wave|Lecture 22 §4 The damped plane wave]] and [[3-maxwell-and-waves/22-phasor-maxwell-equations-and-damped-waves#5-the-general-formulas-and-how-to-decode-a-damped-wave|§5 How to decode a damped wave]]
- [[3-maxwell-and-waves/23-imperfect-dielectrics-and-good-conductors#1-when-does-a-medium-count-as-a-conductor|Lecture 23 §1 The loss tangent]]
- [[concepts/propagation-constant|Propagation constant]] · [[concepts/intrinsic-impedance|Intrinsic impedance]] · [[concepts/skin-depth|Skin depth]] · [[concepts/loss-tangent|Loss tangent]] · [[concepts/phasors|Phasors]]
- Worked problem: [[problems/decoding-a-damped-wave|Decoding a damped wave]] (H given, magnetic medium, travel toward $-x$)
- Practice: [[practice/22-damped-waves-in-conducting-media#223-reading-a-damped-wave|22.3 Reading a damped wave]], [[practice/22-damped-waves-in-conducting-media#229-decoding-a-wave-toward-minus-y|22.9 Decoding a wave toward minus y]]
- [[0-toolkit/09-lectures-21-30-summary#3-damped-waves-γ-and-η-lecture-22|Lectures 21–30 summary §3 Damped waves]] · [[exams/exam-3|Exam 3]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
