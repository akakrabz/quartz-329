---
title: "Quick-fire, Lectures 21–30: six short multiple-choice items"
description: "Worked variant (seed 5895) of the PrairieLearn question `quickfire-lectures-21-30`: six one-relation items (current reflection coefficient, launched voltage, loss tangent, naming a polarization, the DC limit of a line, Γ at a dielectric), plus the whole pool of fourteen generators."
tags: [prairielearn, worked-variant, waves, transmission-lines]
aliases: ["quickfire-mc-3"]
---

This is the PrairieLearn question `review/quickfire-lectures-21-30`. It appears in **Practice 8 · Exam-style problems, Lectures 21–30** and **Practice Exam 2 · Practice exam, Lectures 21–30**, where it is the quick-fire set every instance starts with. It covers Lectures 21–30; the six items of this variant draw on [[3-maxwell-and-waves/23-imperfect-dielectrics-and-good-conductors|Lecture 23]] (the loss tangent), [[3-maxwell-and-waves/24-signal-transmission-and-circular-polarization|Lecture 24]] (polarization), [[3-maxwell-and-waves/25-wave-reflection-and-transmission|Lecture 25]] (reflection) and [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams|Lecture 28]] (reflection coefficients, the launched wave, the DC limit). This page solves one variant, seed 5895. Each variant on [pl.vops.ch](https://pl.vops.ch) draws six of fourteen item generators at random, so another variant will usually ask different items, all with new numbers; the whole pool is listed at the end.

## The variant (seed 5895)

Six independent quick-fire items covering Lectures 21–30. Each has exactly one correct choice. Use $c = 3\times10^{8}\ \mathrm{m/s}$, $\eta_0 = 120\pi\ \Omega$, $\mu_0 = 4\pi\times10^{-7}\ \mathrm{H/m}$ and $\epsilon_0 = 10^{-9}/36\pi\ \mathrm{F/m}$. On transmission lines, $+z$ points from the generator toward the load, and $I$ is positive along $+z$ in the upper conductor.

**(1)** A lossless line with $Z_0 = 50\ \Omega$ ends in a resistor of $25\ \Omega$. For a wave arriving at the load, the reflection coefficient for the *current* (reflected current over incident current, both counted along $+z$) is: $\tfrac43$ / $-\tfrac13$ / $\tfrac13$ / $\tfrac23$.

**(2)** A source $12\,u(t)\ \mathrm{V}$ with internal resistance $50\ \Omega$ is connected at $t = 0$ to a lossless line with $Z_0 = 100\ \Omega$ that ends in $300\ \Omega$. The voltage of the wave launched onto the line at $t = 0^+$ is: $4\ \mathrm{V}$ / $12\ \mathrm{V}$ / $10.29\ \mathrm{V}$ / $8\ \mathrm{V}$.

**(3)** At $f = 100\ \mathrm{kHz}$, dry sand has $\sigma = 1\times10^{-5}\ \mathrm{S/m}$ and $\epsilon_r = 4$ (non-magnetic). Taking a good conductor to mean $\sigma/\omega\epsilon > 10$ and an imperfect dielectric $\sigma/\omega\epsilon < 0.1$, at this frequency it is: an imperfect (low-loss) dielectric / a good conductor / neither: in between / a perfect dielectric.

**(4)** The plane wave $\tilde{\mathbf{E}} = E_0\,(\hat{z} - j\,\hat{x})\,e^{+j\beta y}$ (with $E_0$ real, convention $e^{j\omega t}$) is: linearly polarized / left-hand circularly polarized / elliptically polarized / right-hand circularly polarized.

**(5)** A source $30\,u(t)\ \mathrm{V}$ with internal resistance $225\ \Omega$ drives a lossless line with $Z_0 = 75\ \Omega$ that ends in $375\ \Omega$. A long time after $t = 0$, the voltage across the load is: $18.75\ \mathrm{V}$ / $7.5\ \mathrm{V}$ / $30\ \mathrm{V}$ / $12.5\ \mathrm{V}$.

**(6)** A plane wave travelling in air meets, at normal incidence, the flat surface of a lossless, non-magnetic dielectric with $\epsilon_r = 25$. The reflection coefficient for the electric field is: $-\tfrac{12}{13}$ / $\tfrac23$ / $\tfrac13$ / $-\tfrac23$.

The options are shown in the order PrairieLearn generated for this seed; it may shuffle them again. Try the six items yourself before reading on.

## The plan

> [!recipe] One relation per item
> 1. Before looking at the choices, name the one relation the item needs and write it down.
> 2. Decide every sign from a direction: which way the reflected wave travels, which way the field turns, which medium has the larger impedance.
> 3. Compute, then match. Each distractor is a specific slip (the voltage coefficient for the current one, the DC value for the first wave, permittivity for impedance); if your number matches one, ask which slip it is.

## Solution

### (1) Current reflection coefficient: 1/3

The voltage reflection coefficient of the load is

$$
\Gamma_L = \frac{R_L - Z_0}{R_L + Z_0} = \frac{25-50}{25+50} = -\frac13 .
$$

The reflected wave travels toward $-z$, and on a line a wave toward $-z$ carries $I = -V/Z_0$. So the reflected current over the incident current is $(-V^-/Z_0)/(V^+/Z_0) = -\Gamma_L = +\tfrac13$.

The distractors: $-\tfrac13$ is the voltage coefficient; $\tfrac23 = 1+\Gamma_L$ is the load voltage over the incident voltage; $\tfrac43 = 1-\Gamma_L$ is the total load current over the incident current. Answer: $\boldsymbol{\tfrac13}$.

### (2) The launched voltage: 8 V

At $t = 0^+$ the wave has not reached the load, so the generator sees only the line's characteristic impedance, a resistor of $Z_0$. Voltage divider:

$$
V^+ = V_0\,\frac{Z_0}{R_g + Z_0} = 12\times\frac{100}{150} = 8\ \mathrm{V}.
$$

The load does not enter. The distractors: $4\ \mathrm{V}$ is the drop across $R_g$; $12\ \mathrm{V}$ ignores $R_g$; $10.29\ \mathrm{V} = 12\times300/350$ is the final DC value. Answer: $\boldsymbol{8\ \mathrm{V}}$.

### (3) Dry sand at 100 kHz: neither

$$
\frac{\sigma}{\omega\epsilon} = \frac{\sigma}{2\pi f\,\epsilon_r\epsilon_0} = \frac{10^{-5}}{(2\pi\times10^{5})(4)(10^{-9}/36\pi)} = \frac{10^{-5}}{2.222\times10^{-5}} = 0.45 .
$$

That is between 0.1 and 10: conduction and displacement currents are of the same order, so neither approximation holds. It is not a perfect dielectric, because $\sigma \ne 0$. Answer: **neither: in between**.

### (4) Naming the polarization: left-hand circular

The exponent $e^{+j\beta y}$ means travel toward $-\hat y$. The two components have equal amplitudes and a quarter-cycle phase difference (the $-j$), so the wave is circular. For the hand, follow the field at $y = 0$:

$$
\mathbf{E}(t) = \mathrm{Re}\{E_0(\hat z - j\hat x)e^{j\omega t}\} = E_0\big(\hat z\cos\omega t + \hat x\sin\omega t\big).
$$

At $\omega t = 0$ it points along $\hat z$, a quarter period later along $+\hat x$: the tip turns $\hat z\to\hat x$. The leading component is $\hat z$, the lagging one $\hat x$, and $\hat z\times\hat x = +\hat y$. The travel is $-\hat y$, the opposite way, so by the notes' rule the wave is left-handed. Not linear (the ratio of the components is $-j$, not real) and not elliptical (equal amplitudes, exactly $90^\circ$). Answer: **left-hand circularly polarized**.

### (5) Load voltage long after the step: 18.75 V

After all the echoes have died out, nothing changes in time, and a lossless line at DC is just two wires. The circuit is $R_g$ in series with $R_L$:

$$
V_L(\infty) = V_0\,\frac{R_L}{R_g + R_L} = 30\times\frac{375}{600} = 18.75\ \mathrm{V}.
$$

The bounce diagram gives the same number. $V^+ = 30\times75/300 = 7.5\ \mathrm{V}$, $\Gamma_L = \tfrac23$, $\Gamma_g = \tfrac12$, and the load voltage sums to $7.5\,(1+\Gamma_L)/(1-\Gamma_L\Gamma_g) = 12.5/(2/3) = 18.75\ \mathrm{V}$. The distractors: $7.5\ \mathrm{V}$ is the first launched wave; $12.5\ \mathrm{V}$ is the load voltage right after the first arrival; $30\ \mathrm{V}$ ignores $R_g$. Answer: $\boldsymbol{18.75\ \mathrm{V}}$.

### (6) Γ from air into ε_r = 25: −2/3

In a non-magnetic dielectric $\eta = \eta_0/\sqrt{\epsilon_r} = \eta_0/5$. With region 1 air and region 2 the dielectric:

$$
\Gamma = \frac{\eta_2 - \eta_1}{\eta_2 + \eta_1} = \frac{\tfrac15 - 1}{\tfrac15 + 1} = \frac{-4/5}{6/5} = -\frac23 .
$$

The distractors: $-\tfrac{12}{13} = (1-25)/(1+25)$ uses the permittivities instead of the impedances; $+\tfrac23$ has the sign reversed; $\tfrac13 = 1+\Gamma$ is the transmission coefficient. Answer: $\boldsymbol{-\tfrac23}$.

## Answers for this variant

| item | quantity | answer |
|---|---|---|
| (1) | current reflection coefficient | $\tfrac13$ |
| (2) | launched voltage $V^+$ | $8\ \mathrm{V}$ |
| (3) | regime of dry sand at 100 kHz | neither: in between ($\sigma/\omega\epsilon = 0.45$) |
| (4) | polarization | left-hand circular |
| (5) | load voltage as $t\to\infty$ | $18.75\ \mathrm{V}$ |
| (6) | $\Gamma$ | $-\tfrac23$ |

## Traps

> [!trap] What these items are built to catch
> - **The voltage coefficient used for current.** A backward wave carries $I = -V/Z_0$, so the current coefficient is $-\Gamma_L$.
> - **The load felt at $t = 0^+$.** The launched wave depends on $R_g$ and $Z_0$ only; the load matters after the first round trip.
> - **The first arrival taken for the steady state.** Unless the generator is matched, more echoes follow; the final value ignores the line.
> - **Classifying by $\sigma$ alone.** The regime depends on $\sigma/\omega\epsilon$, which changes with frequency.
> - **The hand with the travel direction ignored.** Find the turning sense at one point, then compare it with the travel; the exponent $e^{+j\beta y}$ means travel toward $-\hat y$.
> - **Permittivities in place of impedances.** $\eta\propto1/\sqrt{\epsilon_r}$, so use $\sqrt{\epsilon_r}$, and keep the sign: into a denser medium $\Gamma < 0$.

## How the variants differ

Each variant draws six different generators out of fourteen, each with its own random numbers and its four options in random order. The pool, one line each:

- **phasor**: the phasor of $A\sin(\omega t\mp\beta z+\phi)$; $\sin x = \cos(x - 90^\circ)$, so $A\,e^{j(\phi-90^\circ)}e^{\mp j\beta z}$.
- **losstan**: classify a medium (seawater, moist soil, a ferrite, distilled water, dry sand, silicon) at one frequency from $\sigma/(2\pi f\epsilon_r\epsilon_0)$ against 0.1 and 10.
- **skin**: the skin depth at a new frequency; $\delta\propto1/\sqrt f$.
- **depth**: the fraction of the power left at $\tfrac12$, 1, $\tfrac32$ or 2 skin depths; power goes as $e^{-2z/\delta}$.
- **polname**: name the polarization of $E_0(\hat a + c\,\hat b)e^{\mp j\beta w}$ with $c = \pm j$, $\pm1$ or $\pm2j$; circular needs equal amplitudes and $\pm j$, and the hand follows from the travel direction.
- **standing**: in front of a mirror, nulls of $\mathbf{E}$ are $\lambda/2$ apart and the first null of $\mathbf{H}$ is $\lambda/4$ from the conductor.
- **gamma** (as item 6): $\Gamma = (\eta_2-\eta_1)/(\eta_2+\eta_1)$ with $\eta\propto1/\sqrt{\epsilon_r}$, from air into a dielectric or the other way.
- **backward**: the current of a single wave from its voltage; $I = \pm V/Z_0$ for travel toward $\pm z$.
- **inject** (as item 2): $V^+ = V_0Z_0/(R_g+Z_0)$.
- **gammai** (as item 1): the current reflection coefficient is $-\Gamma_L$.
- **steady** (as item 5): $V_L(\infty) = V_0R_L/(R_g+R_L)$.
- **echotime**: when the first echo from the load passes a probe at $z_p$; $t = (2\ell - z_p)/v$.
- **junction**: the pulse transmitted from line 1 into line 2; $\tau_{12} = 2Z_2/(Z_1+Z_2)$.
- **ppline**: how $Z_0 = \eta\,d/w$ of a parallel-plate line scales with the width, the separation, the permittivity, or the length (no effect).

## Related

- [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#2-the-load-reflection-coefficient|Lecture 28 §2 The load reflection coefficient]], [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#3-the-generator-injection-and-reflection|§3 The generator]] and [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#5-step-inputs-and-the-dc-limit|§5 Step inputs and the DC limit]]
- [[3-maxwell-and-waves/23-imperfect-dielectrics-and-good-conductors#1-when-does-a-medium-count-as-a-conductor|Lecture 23 §1 When does a medium count as a conductor?]]
- [[3-maxwell-and-waves/24-signal-transmission-and-circular-polarization#4-right-or-left-the-notes-rule|Lecture 24 §4 Right or left: the notes' rule]]
- [[3-maxwell-and-waves/25-wave-reflection-and-transmission#2-matching-tangential-e-and-h-γ-and-τ|Lecture 25 §2 Matching tangential E and H]]
- Concepts: [[concepts/loss-tangent|Loss tangent]] · [[concepts/wave-polarization|Wave polarization]] · [[concepts/reflection-and-transmission|Reflection and transmission coefficients]] · [[concepts/bounce-diagram|Bounce diagram]] · [[concepts/line-impedance-and-reflection-coefficient|Line impedance and reflection coefficient]]
- Practice: [[practice/28-bounce-diagrams#281-three-coefficients|28.1 Three coefficients]], [[practice/23-imperfect-dielectrics-and-good-conductors#231-six-media-at-one-frequency|23.1 Six media at one frequency]], [[practice/24-group-velocity-and-polarization#243-name-four-polarizations|24.3 Name four polarizations]], [[practice/25-reflection-and-transmission#251-four-interfaces|25.1 Four interfaces]]
- Past papers with multiple-choice sections: [[exams/e3-sp17#2-six-multiple-choice-items-18-points|SP17 Exam 3 #2]] · [[exams/e3-sp18#1-ten-multiple-choice-items-30-points|SP18 Exam 3 #1]] · [[exams/e3-fa23#1-four-concept-items-11-points|FA23 Exam 3 #1]]
- [[0-toolkit/09-lectures-21-30-summary#10-the-traps-that-cost-the-most-points|Lectures 21–30 summary §10 The traps that cost the most points]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
