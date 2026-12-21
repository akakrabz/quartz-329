---
title: "A quarter-wave section between a source and a resistor, at the design frequency and at twice it"
description: "Worked variant (seed 3064) of the PrairieLearn question `quarter-wave-section-source`: a 75 Ω quarter-wave section between a 12 V, 50 Ω source and a 50 Ω resistor; its length, input impedance, the input and load phasors, the power, the best section, and what happens at twice the frequency."
tags: [prairielearn, worked-variant, transmission-lines, final-exam]
aliases: ["quarter-wave-section-source"]
---

This is the PrairieLearn question `transmission-lines/quarter-wave-section-source`. It is in the zone "Quarter-wave matching" of **Practice 9 · Final review**, and in the same zone of **Practice Exam 3 · Final practice exam**, where it is drawn against the quarter-wave match of a complex load. It draws on [[4-transmission-lines/33-half-wave-and-quarter-wave-transformers|Lecture 33]] (half-wave and quarter-wave transformers) and [[4-transmission-lines/37-average-power-and-quarter-wave-matching|Lecture 37]] (average power and quarter-wave matching). This page solves one variant, seed 3064. The variants on [pl.vops.ch](https://pl.vops.ch) change the source, the section's $Z_q$, the load, the wave speed and the design frequency; the method stays the same.

## The variant (seed 3064)

A generator with open-circuit voltage phasor $\tilde V_g = 12\angle0^\circ\ \mathrm{V}$ (peak value) and internal resistance $R_g = 50\ \Omega$ feeds a resistor $R_L = 50\ \Omega$ through a lossless line section with characteristic impedance $Z_q = 75\ \Omega$. Waves on the section travel at $v = 3\times10^{8}\ \mathrm{m/s}$, and its length is exactly a quarter wavelength at the operating frequency $f_0 = 750\ \mathrm{MHz}$.

<figure class="ece-fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 170" width="680" height="170" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:14px"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><circle cx="135.0" cy="90.0" r="16.0" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M127,90 q4,-8 8,0 t8,0" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><path d="M135,74 V50 H165 l5,-8 10,16 10,-16 10,16 10,-16 10,16 5,-8 H260" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><path d="M135,106 V130 H260" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><line x1="260.0" y1="50.0" x2="545.0" y2="50.0" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><line x1="260.0" y1="130.0" x2="545.0" y2="130.0" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><path d="M545,50 V72 M545,108 V130" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="535.0" y="72.0" width="20.0" height="36.0" rx="0" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="260.0" cy="50.0" r="3.5" fill="currentColor" stroke="none" stroke-width="1.5"/><circle cx="260.0" cy="130.0" r="3.5" fill="currentColor" stroke="none" stroke-width="1.5"/><circle cx="545.0" cy="50.0" r="3.5" fill="currentColor" stroke="none" stroke-width="1.5"/><circle cx="545.0" cy="130.0" r="3.5" fill="currentColor" stroke="none" stroke-width="1.5"/><text x="113.0" y="95.0" text-anchor="end" fill="currentColor" style="font-size:13px;">V<tspan baseline-shift="sub" style="font-size:9.4px">g</tspan> = 12∠0° V</text><text x="200.0" y="34.0" text-anchor="middle" fill="currentColor" style="font-size:13px;">R<tspan baseline-shift="sub" style="font-size:9.4px">g</tspan> = 50 Ω</text><text x="402.5" y="95.0" text-anchor="middle" fill="var(--accent)" style="font-size:13px;">Z<tspan baseline-shift="sub" style="font-size:9.4px">q</tspan> = 75 Ω,  ℓ = λ/4 at 750 MHz</text><text x="563.0" y="95.0" text-anchor="start" fill="currentColor" style="font-size:13px;">R<tspan baseline-shift="sub" style="font-size:9.4px">L</tspan> = 50 Ω</text><text x="260.0" y="152.0" text-anchor="middle" fill="var(--muted)" style="font-size:12px;">input</text><text x="545.0" y="152.0" text-anchor="middle" fill="var(--muted)" style="font-size:12px;">load</text><text x="268.0" y="95.0" text-anchor="start" fill="var(--hi)" style="font-size:12px;">Ṽ<tspan baseline-shift="sub" style="font-size:8.6px">in</tspan></text><line x1="264.0" y1="58.0" x2="264.0" y2="122.0" stroke="var(--hi)" stroke-width="1.0" stroke-dasharray="2 3" stroke-linecap="round"/></svg><figcaption>The circuit of this variant (redrawn from the question's sketch with the numbers filled in). The section is a quarter wave long at 750 MHz and a half wave long at 1500 MHz.</figcaption></figure>

**(a)** Find the length of the section, $\ell$ in cm.

**(b)** Find the input impedance of the section at $f_0$, $Z_{\text{in}}$ in $\Omega$.

**(c)** Find the amplitudes of the input voltage and input current, and the time-average power delivered to $R_L$: $\lvert\tilde V_{\text{in}}\rvert$ in V, $\lvert\tilde I_{\text{in}}\rvert$ in mA, $\langle P_L\rangle$ in mW.

**(d)** Find the amplitudes of the voltage across $R_L$ and of the current through it: $\lvert\tilde V_L\rvert$ in V, $\lvert\tilde I_L\rvert$ in mA.

**(e)** At $f_0$, how is the phase of the load voltage related to that of the input voltage?

- $\tilde V_L$ leads $\tilde V_{\text{in}}$ by $90^\circ$
- $\tilde V_L$ lags $\tilde V_{\text{in}}$ by $90^\circ$
- $\tilde V_L = -\tilde V_{\text{in}}$
- $\tilde V_L$ is in phase with $\tilde V_{\text{in}}$

**(f)** Keeping $R_g$, $R_L$ and the quarter-wave length, which characteristic impedance of the section would deliver the most power to $R_L$, and how much power is that? Best $Z_q$ in $\Omega$, $\langle P_L\rangle_{\max}$ in mW.

**(g)** Back to the original section ($Z_q = 75\ \Omega$). The frequency is doubled to $1500\ \mathrm{MHz}$. Find the new input impedance ($\Omega$), the amplitude of the load voltage (V) and the power delivered to $R_L$ (mW).

Try it yourself first, then read on.

## The plan

> [!recipe] A quarter-wave section between a source and a resistor
> 1. **Length:** $\lambda = v/f_0$, $\ell = \lambda/4$.
> 2. **Input impedance:** a quarter wave inverts the normalized impedance, $Z_{\text{in}} = Z_q^2/R_L$ (real, since $R_L$ is real).
> 3. **Source end:** a plain divider, $\tilde I_{\text{in}} = \tilde V_g/(R_g + Z_{\text{in}})$, $\tilde V_{\text{in}} = Z_{\text{in}}\tilde I_{\text{in}}$; power $\tfrac12\lvert\tilde I_{\text{in}}\rvert^2Z_{\text{in}}$, all of which reaches $R_L$.
> 4. **Across the section:** $\tilde V_L = -jZ_q\tilde I_{\text{in}}$ and $\tilde I_L = -j\tilde V_{\text{in}}/Z_q$. Check with $\tilde V_L = R_L\tilde I_L$ and the power.
> 5. **Best section:** the most power flows when the source sees $Z_{\text{in}} = R_g$, so $Z_q = \sqrt{R_gR_L}$.
> 6. **Twice the frequency:** the same piece is a half wave, so $Z_{\text{in}} = R_L$ whatever $Z_q$ is.

## Solution

### (a) The length

The section's length is a quarter of the wavelength *on the section* at $f_0$:

$$
\lambda = \frac{v}{f_0} = \frac{3\times10^8\ \mathrm{m/s}}{750\times10^6\ \mathrm{Hz}} = 0.4\ \mathrm{m} = 40\ \mathrm{cm},\qquad \ell = \frac{\lambda}{4} = 10\ \mathrm{cm}.
$$

**$\ell = 10\ \mathrm{cm}$.**

### (b) The input impedance

A quarter wave is half a turn of the Smith chart: it replaces $z$ by $1/z$ ([[4-transmission-lines/33-half-wave-and-quarter-wave-transformers#3-quarter-wave-transformers-slides-56|Lecture 33 §3]]). Normalize by the section's own impedance, $Z_q$:

$$
z_L = \frac{R_L}{Z_q} = \frac{50}{75} = 0.667,\qquad z_{\text{in}} = \frac{1}{z_L} = 1.5,\qquad Z_{\text{in}} = Z_q z_{\text{in}} = \frac{Z_q^2}{R_L} = \frac{75^2}{50}\ \Omega = 112.5\ \Omega .
$$

It is real because the load is real. The section has turned $50\ \Omega$ into $112.5\ \Omega$.

**$Z_{\text{in}} = 112.5\ \Omega$.**

### (c) Input voltage, input current and power

Seen from the generator, the section and $R_L$ are just $112.5\ \Omega$ in series with $R_g$:

$$
\lvert\tilde I_{\text{in}}\rvert = \frac{\lvert\tilde V_g\rvert}{R_g + Z_{\text{in}}} = \frac{12\ \mathrm{V}}{50 + 112.5\ \Omega} = \frac{12}{162.5}\ \mathrm{A} = 73.85\ \mathrm{mA},
$$

$$
\lvert\tilde V_{\text{in}}\rvert = \lvert\tilde I_{\text{in}}\rvert Z_{\text{in}} = (73.85\ \mathrm{mA})(112.5\ \Omega) = 8.308\ \mathrm{V}.
$$

Both are in phase with $\tilde V_g$, since everything at the source end is real. The power into the section, with peak phasors:

$$
\langle P\rangle = \tfrac12\lvert\tilde I_{\text{in}}\rvert^2 Z_{\text{in}} = \tfrac12(73.85\ \mathrm{mA})^2(112.5\ \Omega) = 306.7\ \mathrm{mW}.
$$

The section is lossless, so all of it reaches $R_L$.

**$\lvert\tilde V_{\text{in}}\rvert = 8.308\ \mathrm{V}$, $\lvert\tilde I_{\text{in}}\rvert = 73.85\ \mathrm{mA}$, $\langle P_L\rangle = 306.7\ \mathrm{mW}$.**

### (d) The load voltage and current

At $d = \lambda/4$ the wave factors are $e^{\pm j\beta d} = \pm j$, which gives Lecture 33's two quarter-wave relations (with $Z_0 = Z_q$):

$$
\tilde V_L = -jZ_q\tilde I_{\text{in}},\qquad \tilde I_L = -j\,\frac{\tilde V_{\text{in}}}{Z_q} .
$$

The input *current* sets the load *voltage*, and the input *voltage* sets the load *current*:

$$
\lvert\tilde V_L\rvert = Z_q\lvert\tilde I_{\text{in}}\rvert = (75\ \Omega)(73.85\ \mathrm{mA}) = 5.538\ \mathrm{V},\qquad
\lvert\tilde I_L\rvert = \frac{\lvert\tilde V_{\text{in}}\rvert}{Z_q} = \frac{8.308\ \mathrm{V}}{75\ \Omega} = 110.8\ \mathrm{mA}.
$$

**Checks.** Ohm's law at the load: $R_L\lvert\tilde I_L\rvert = 50\times0.1108 = 5.538\ \mathrm{V}$. Power at the load: $\tfrac12\lvert\tilde I_L\rvert^2R_L = \tfrac12(0.1108)^2(50) = 306.7\ \mathrm{mW}$, the same as at the input.

The load voltage is smaller than the input voltage and the load current larger: the section steps $112.5\ \Omega$ down to $50\ \Omega$ like a transformer.

**$\lvert\tilde V_L\rvert = 5.538\ \mathrm{V}$, $\lvert\tilde I_L\rvert = 110.8\ \mathrm{mA}$.**

### (e) The phase of the load voltage

From (d), $\tilde V_L = -jZ_q\tilde I_{\text{in}}$. $\tilde I_{\text{in}}$ is in phase with $\tilde V_{\text{in}}$ because $Z_{\text{in}}$ is real. The factor $-j = 1\angle{-90^\circ}$ is a quarter-cycle delay: the wave takes a quarter period to cross a quarter wavelength.

- **leads by $90^\circ$**: wrong. That would be $+j$; the load is farther from the source, so it is delayed.
- **lags by $90^\circ$**: **right**.
- **$\tilde V_L = -\tilde V_{\text{in}}$**: wrong. That is the half-wave result, which is part (g), at $2f_0$.
- **in phase**: wrong. That would need a whole wavelength (or no line).

**$\tilde V_L$ lags $\tilde V_{\text{in}}$ by $90^\circ$.**

### (f) The best section

The generator has a fixed real $R_g$. It delivers the most power when the impedance it sees equals $R_g$. Only $Z_q$ may change, so choose it to make $Z_{\text{in}} = R_g$:

$$
\frac{Z_q^2}{R_L} = R_g \quad\Rightarrow\quad Z_q = \sqrt{R_gR_L} = \sqrt{50\times50}\ \Omega = 50\ \Omega .
$$

The source is then matched and delivers its available power:

$$
\langle P_L\rangle_{\max} = \frac{\lvert\tilde V_g\rvert^2}{8R_g} = \frac{12^2}{8\times50}\ \mathrm{W} = 360\ \mathrm{mW}.
$$

In this variant $R_g = R_L$, so the best "section" is just a $50\ \Omega$ line: $R_L$ already matches the source, and the $75\ \Omega$ section spoils that.

**Check (c) against this.** The source sees $112.5\ \Omega$ instead of $50\ \Omega$, a reflection coefficient $(112.5-50)/(112.5+50) = 0.385$ referred to $R_g$. The delivered share is $1 - 0.385^2 = 0.852$, and $0.852\times360 = 306.7\ \mathrm{mW}$, as in (c).

**Best $Z_q = 50\ \Omega$, $\langle P_L\rangle_{\max} = 360\ \mathrm{mW}$.**

### (g) At twice the frequency

The length is fixed at $10\ \mathrm{cm}$. At $1500\ \mathrm{MHz}$ the wavelength halves to $20\ \mathrm{cm}$, so the section is now **half** a wavelength long ($\beta\ell = 180^\circ$, a full turn of the chart). A half wave repeats its load, whatever $Z_q$ is:

$$
Z_{\text{in}} = R_L = 50\ \Omega,\qquad \tilde V_L = -\tilde V_{\text{in}} .
$$

The source end is now a divider of $R_g$ and $50\ \Omega$:

$$
\lvert\tilde V_L\rvert = \lvert\tilde V_{\text{in}}\rvert = \lvert\tilde V_g\rvert\,\frac{R_L}{R_g + R_L} = 12\times\frac{50}{100}\ \mathrm{V} = 6\ \mathrm{V},
\qquad \langle P_L\rangle = \frac{\lvert\tilde V_L\rvert^2}{2R_L} = \frac{6^2}{2\times50}\ \mathrm{W} = 360\ \mathrm{mW}.
$$

Here that equals the maximum of (f), because $R_L = R_g$ is matched to the source once the section drops out. In most variants $R_L \ne R_g$ and the power at $2f_0$ is below the maximum.

**$Z_{\text{in}} = 50\ \Omega$, $\lvert\tilde V_L\rvert = 6\ \mathrm{V}$, $\langle P_L\rangle = 360\ \mathrm{mW}$.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\ell$ | $10\ \mathrm{cm}$ |
| (b) | $Z_{\text{in}}$ | $112.5\ \Omega$ |
| (c) | $\lvert\tilde V_{\text{in}}\rvert$ | $8.308\ \mathrm{V}$ |
| (c) | $\lvert\tilde I_{\text{in}}\rvert$ | $73.85\ \mathrm{mA}$ |
| (c) | $\langle P_L\rangle$ | $306.7\ \mathrm{mW}$ |
| (d) | $\lvert\tilde V_L\rvert$ | $5.538\ \mathrm{V}$ |
| (d) | $\lvert\tilde I_L\rvert$ | $110.8\ \mathrm{mA}$ |
| (e) | phase | $\tilde V_L$ lags $\tilde V_{\text{in}}$ by $90^\circ$ |
| (f) | best $Z_q$ | $50\ \Omega$ |
| (f) | $\langle P_L\rangle_{\max}$ | $360\ \mathrm{mW}$ |
| (g) | $Z_{\text{in}}$ at $2f_0$ | $50\ \Omega$ |
| (g) | $\lvert\tilde V_L\rvert$ at $2f_0$ | $6\ \mathrm{V}$ |
| (g) | $\langle P_L\rangle$ at $2f_0$ | $360\ \mathrm{mW}$ |

## Traps

> [!trap] What this question is built to catch
> - **The forgotten divider.** $\tilde V_{\text{in}}$ is not $\tilde V_g$: $R_g$ and $Z_{\text{in}}$ share it.
> - **Swapping the quarter-wave relations.** $\lvert\tilde V_L\rvert = Z_q\lvert\tilde I_{\text{in}}\rvert$ and $\lvert\tilde I_L\rvert = \lvert\tilde V_{\text{in}}\rvert/Z_q$. The load voltage is *not* $\lvert\tilde V_{\text{in}}\rvert$.
> - **Lead or lag.** The factor is $-j$: the load voltage lags by $90^\circ$. $\tilde V_L = -\tilde V_{\text{in}}$ is the half-wave case.
> - **The best $Z_q$ matches the source, not the line.** It makes $Z_q^2/R_L = R_g$, so $Z_q = \sqrt{R_gR_L}$; there is no other $Z_0$ in this circuit.
> - **At $2f_0$ the section is a half wave,** not "still a quarter wave": $Z_{\text{in}} = R_L$ and $Z_q$ drops out.
> - **The $\tfrac12$ in the power.** The phasors are peak values.

## How the variants differ

`server.py` draws $\lvert\tilde V_g\rvert$ from 2 to 20 V, $R_g$ from 25, 50, 75, 100 Ω, $Z_q$ from 50, 75, 100, 150 Ω and $R_L$ from 25 to 300 Ω, and the pair $(v, f_0)$ from eighteen choices ($v$ from $1.5$ to $3\times10^8$ m/s, $f_0$ from 100 to 750 MHz). It keeps only variants where:

- $Z_q \ne R_L$ (so the section does transform the load);
- $Z_q$ is more than 12% away from the best value $\sqrt{R_gR_L}$, and the power in (c) is at most 93% of the maximum (so (c) and (f) differ);
- $Z_q^2/R_L$ is more than 20% away from $R_L$, and the powers at $f_0$ and $2f_0$ differ by at least 6% (so (g) is a new answer).

The method never changes. Two things vary between variants: whether the section steps the impedance up ($Z_q > R_L$, as here) or down, and whether $R_g = R_L$, which makes the $2f_0$ power equal the maximum, as in this variant. Part (e) is always "lags by $90^\circ$"; only the order of the choices changes.

## Related

- [[4-transmission-lines/33-half-wave-and-quarter-wave-transformers#3-quarter-wave-transformers-slides-56|Lecture 33 §3: quarter-wave transformers]] · [[4-transmission-lines/33-half-wave-and-quarter-wave-transformers#1-half-wave-transformers-slides-23|§1: half-wave transformers]]
- [[4-transmission-lines/37-average-power-and-quarter-wave-matching#1-average-power-slide-2|Lecture 37 §1: average power]] · [[4-transmission-lines/37-average-power-and-quarter-wave-matching#2-impedance-matching-slide-5|§2: impedance matching]]
- [[concepts/quarter-wave-transformer|Quarter- and half-wave transformers]] · [[concepts/impedance-matching|Impedance matching]] · [[concepts/time-average-power|Time-average power]]
- [[practice/33-half-and-quarter-wave-transformers|Practice: half- and quarter-wave transformers]] · [[practice/37-quarter-wave-matching|Practice: quarter-wave matching]]
- [[exams/e3-steady-state-lines#s2-a-quarter-wave-section-between-source-and-load|Past Exam 3 type, S2: a quarter-wave section between source and load]]
- [[0-toolkit/10-lectures-31-37-summary#1-the-line-from-the-load|Lectures 31–37 summary §1: half and quarter waves]] · [[0-toolkit/10-lectures-31-37-summary#4-power-and-matching|§4: power and matching]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
