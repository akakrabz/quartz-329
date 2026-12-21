---
title: "A pulse on the move through a dielectric"
description: "Worked variant (seed 5510) of the PrairieLearn question `pulse-on-the-move`: a trapezoid pulse sliding toward -z, the field at three events, the general expression, the permittivity from the speed, and H at one event."
tags: [prairielearn, worked-variant, waves]
aliases: ["pulse-on-the-move"]
---

This is the PrairieLearn question `waves/pulse-on-the-move`. It is in **Practice 6 · Exam-style problems, Lectures 11–19** (waves and current sheets) and in the waves pool of **Practice Exam 1 · Practice exam, Lectures 11–19**. It draws on [[3-maxwell-and-waves/18-the-wave-equation-and-plane-tem-waves|Lecture 18]]: d'Alembert's solutions ([[3-maxwell-and-waves/18-the-wave-equation-and-plane-tem-waves#4-the-1d-wave-equation-and-its-solutions|§4]]), $\mathbf{H}$ from $\mathbf{E}$ ([[3-maxwell-and-waves/18-the-wave-equation-and-plane-tem-waves#5-h-from-e-the-intrinsic-impedance|§5]]), reading a wave ([[3-maxwell-and-waves/18-the-wave-equation-and-plane-tem-waves#6-reading-a-wave|§6]]) and waves in matter ([[3-maxwell-and-waves/18-the-wave-equation-and-plane-tem-waves#7-in-matter-and-on-a-cable|§7]]); the world lines of [[3-maxwell-and-waves/19-dalembert-solutions-and-radiation-from-current-sheets#6-transforming-time-and-space-slide-11|Lecture 19 §6]] are the same idea drawn in the $z$–$t$ plane. This page solves one variant (seed 5510). The variants on [pl.vops.ch](https://pl.vops.ch) change the direction of travel ($+z$ or $-z$), the polarization ($\hat x$ or $\hat y$), the speed, the pulse's shape (triangle or trapezoid), size, sign and position, and the three events.

## The variant (seed 5510)

A uniform, non-magnetic medium ($\mu = \mu_0$) fills all space. A plane electromagnetic pulse travels through it toward $-z$ at speed $v = 0.18\ \mathrm{m/ns}$ ($= 1.8\times10^{8}\ \mathrm{m/s}$), and is observed to keep exactly its shape and size as it travels. At $t = t_0 = 3\ \mathrm{ns}$ its electric field is $\mathbf{E}(z, t_0) = \hat{y}\,F(z)$, where the snapshot $F(z)$ (figure) is zero outside $0.4\ \mathrm{m} \lt z \lt 2.4\ \mathrm{m}$. It changes linearly from $0$ at $z = 0.4\ \mathrm{m}$ to $-2\ \mathrm{V/m}$ at $z = 1\ \mathrm{m}$, keeps that value up to $z = 1.6\ \mathrm{m}$, then returns linearly to $0$ at $z = 2.4\ \mathrm{m}$.

Positions are in metres and times in nanoseconds throughout. Use $c = 1/\sqrt{\mu_0\epsilon_0} = 2.998\times10^{8}\ \mathrm{m/s}$ and $\mu_0 = 4\pi\times10^{-7}\ \mathrm{H/m}$.

<figure class="ece-fig">
<svg viewBox="0 0 400 176" width="400" style="max-width:100%;height:auto" role="img" aria-label="Snapshot of the pulse at t0"><g fill="none" stroke="currentColor"><path d="M30 58H392M386 53L392 58L386 63" stroke-width="1.2"/><path d="M35.0 58L103.8 58L167.5 128L231.2 128L316.2 58" stroke-width="2.5"/><path d="M167.5 128V58" stroke-dasharray="3 3" stroke-width="1"/><path d="M231.2 128V58" stroke-dasharray="3 3" stroke-width="1"/><path d="M350 160H300M306 155L300 160L306 165" stroke-width="1.5"/></g><g fill="currentColor" font-family="sans-serif" font-size="12" text-anchor="middle"><text x="103.8" y="50">0.4</text><text x="167.5" y="50">1</text><text x="231.2" y="50">1.6</text><text x="316.2" y="50">2.4</text><text x="392" y="50" text-anchor="end">z (m)</text><text x="199.35" y="144">&#8722;2 V/m</text><text x="325" y="174">travel</text><text x="110" y="160">Ey(z, 3 ns)</text></g></svg>
<figcaption>The snapshot $E_y(z, t_0 = 3\ \mathrm{ns}) = F(z)$ as the question draws it: a trapezoid from 0.4 m to 2.4 m with a flat bottom at $-2$ V/m between 1 m and 1.6 m. It travels toward $-z$.</figcaption>
</figure>

**(a)** The signed field component $E_y$ at three events, in $\mathrm{V/m}$:

- $E_y(z = -0.59\ \mathrm{m},\ t = 11\ \mathrm{ns})$
- $E_y(z = 0.92\ \mathrm{m},\ t = 9\ \mathrm{ns})$
- $E_y(z = 0.36\ \mathrm{m},\ t = 1\ \mathrm{ns})$

**(b)** With $F$ the snapshot function defined above, which expression gives the field at every $z$ and $t$ ($z$ in m, $t$ in ns)?

- $\mathbf{E}(z,t) = \hat{y}\,F\big(z + 0.18\,(t + 3)\big)$
- $\mathbf{E}(z,t) = \hat{y}\,F\big(z + 0.18\,t\big)$
- $\mathbf{E}(z,t) = \hat{y}\,F\big(z + 0.18\,(t - 3)\big)$
- $\mathbf{E}(z,t) = \hat{y}\,F\big(z + (t - 3)/0.18\big)$
- $\mathbf{E}(z,t) = \hat{y}\,F\big(z - 0.18\,(t - 3)\big)$

**(c)** The relative permittivity of the medium ($\mu_r = 1$): $\epsilon_r =$ ?

**(d)** The magnetic field at the first event of (a), $z = -0.59\ \mathrm{m}$, $t = 11\ \mathrm{ns}$: its magnitude $\lvert\mathbf{H}\rvert$ in $\mathrm{mA/m}$, and its direction, one of

- $-\hat{x}$
- $-\hat{y}$, parallel to $\mathbf{E}$
- $+\hat{x}$
- $-\hat{z}$, along the direction of travel

**(e)** Could this medium be a conductor ($\sigma \gt 0$)?

- No. In a conductor the current $\mathbf{J} = \sigma\mathbf{E}$ dissipates energy, so the pulse would shrink and change shape as it travels. A pulse that travels unchanged at $v \lt c$ is in a lossless dielectric.
- Yes: only a conductor can make a wave travel slower than $c$.
- Yes: the field changes along the pulse, which shows that the pulse is being attenuated.
- It cannot be decided without knowing the frequencies contained in the pulse.

Try it yourself before reading on. Sketch the pulse at each event's time before you read off a value.

## The plan

> [!recipe] Route
> 1. **Shift rule:** a pattern sliding rigidly toward $-z$ at speed $v$ has $\mathbf{E}(z,t) = \mathbf{E}\big(z + v(t - t_0),\ t_0\big)$: the field at $(z, t)$ is the snapshot value at the point $\zeta = z + v(t - t_0)$ that the pattern has carried to $z$.
> 2. **Each event:** compute $\zeta$, then read $F(\zeta)$ off the snapshot (which ramp or flat part, or outside).
> 3. **Check the direction** with one feature: at a later time the front must be further toward $-z$.
> 4. **Medium:** lossless, so $v = c/\sqrt{\epsilon_r}$ with $\mu_r = 1$; then $\eta = \mu_0 v = \eta_0/\sqrt{\epsilon_r}$.
> 5. **H:** $\lvert\mathbf{H}\rvert = \lvert\mathbf{E}\rvert/\eta$ and $\mathbf{H} = \hat u\times\mathbf{E}/\eta$ with $\hat u = -\hat z$; check that $\mathbf{E}\times\mathbf{H}$ points along $-\hat z$.

## Solution

### (a) The field at three events

The pulse keeps its shape and moves toward $-z$ at $0.18$ m/ns. In the time $t - t_0$ every feature moves a distance $v(t - t_0)$ toward $-z$. So a feature that sat at $\zeta$ in the snapshot sits at $z = \zeta - v(t - t_0)$ at time $t$. Turn that round: the field at $(z, t)$ is the snapshot value at

$$
\zeta = z + v\,(t - t_0),\qquad E_y(z,t) = F(\zeta).
$$

The snapshot has two ramps:

$$
F(\zeta) = -2\,\frac{\zeta - 0.4}{0.6}\quad(0.4 \lt \zeta \lt 1),\qquad F(\zeta) = -2\,\frac{2.4 - \zeta}{0.8}\quad(1.6 \lt \zeta \lt 2.4),
$$

$F = -2$ V/m on the flat part $1 \le \zeta \le 1.6$, and $F = 0$ outside $0.4 \lt \zeta \lt 2.4$.

**Event 1** ($z = -0.59$ m, $t = 11$ ns). The pulse has moved $0.18\times(11 - 3) = 1.44$ m toward $-z$:

$$
\zeta_1 = -0.59 + 0.18\,(11 - 3) = -0.59 + 1.44 = 0.85\ \mathrm{m}.
$$

That is on the left ramp: $E_y = -2\times(0.85 - 0.4)/0.6 = -2\times0.75 = -1.5$ V/m.

**Event 2** ($z = 0.92$ m, $t = 9$ ns). The shift is $0.18\times6 = 1.08$ m:

$$
\zeta_2 = 0.92 + 1.08 = 2.0\ \mathrm{m},
$$

on the right ramp: $E_y = -2\times(2.4 - 2.0)/0.8 = -2\times0.5 = -1.0$ V/m.

**Event 3** ($z = 0.36$ m, $t = 1$ ns). This time is *before* $t_0$, so $t - t_0 = -2$ ns and the pulse was $0.36$ m further toward $+z$:

$$
\zeta_3 = 0.36 + 0.18\,(1 - 3) = 0.36 - 0.36 = 0\ \mathrm{m},
$$

outside $0.4 \lt \zeta \lt 2.4$, so $E_y = 0$. In words: the front of a $-z$ pulse is its low-$z$ end. At $t_0$ the front was at 0.4 m; at $t = 1$ ns it was at $0.4 + 0.36 = 0.76$ m. The point $z = 0.36$ m was still ahead of it: the pulse had not arrived yet.

<figure class="ece-fig">
<svg viewBox="0 0 520 330" width="520" style="max-width:100%;height:auto" role="img" aria-label="Snapshots of the pulse at the three event times, with each event marked"><path d="M70 40H505M499 36L505 40L499 44" fill="none" stroke="currentColor" stroke-width="1"/><path d="M246.0 40L304.7 84L363.3 84L441.4 40" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="4 3"/><path d="M80.0 40L281.2 40L339.8 84L398.4 84L476.6 40L500.0 40" fill="none" stroke="var(--accent)" stroke-width="2.4"/><path d="M242.1 32V92" fill="none" stroke="var(--hi)" stroke-width="1" stroke-dasharray="2 2"/><circle cx="242.1" cy="40.0" r="4" fill="var(--hi)"/><g fill="currentColor" font-family="sans-serif" font-size="12"><text x="8" y="44">t = 1 ns</text><text x="248.1" y="30" fill="var(--hi)">event 3: z = 0.36 m, E = 0 V/m</text><text x="8" y="60" fill="var(--muted)" font-size="11">shift +0.36 m</text></g><path d="M70 140H505M499 136L505 140L499 144" fill="none" stroke="currentColor" stroke-width="1"/><path d="M246.0 140L304.7 184L363.3 184L441.4 140" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="4 3"/><path d="M80.0 140L140.6 140L199.2 184L257.8 184L335.9 140L500.0 140" fill="none" stroke="var(--accent)" stroke-width="2.4"/><path d="M296.8 132V192" fill="none" stroke="var(--hi)" stroke-width="1" stroke-dasharray="2 2"/><circle cx="296.8" cy="162.0" r="4" fill="var(--hi)"/><g fill="currentColor" font-family="sans-serif" font-size="12"><text x="8" y="144">t = 9 ns</text><text x="302.8" y="130" fill="var(--hi)">event 2: z = 0.92 m, E = -1 V/m</text><text x="8" y="160" fill="var(--muted)" font-size="11">shift -1.08 m</text></g><path d="M70 240H505M499 236L505 240L499 244" fill="none" stroke="currentColor" stroke-width="1"/><path d="M246.0 240L304.7 284L363.3 284L441.4 240" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="4 3"/><path d="M80.0 240L105.4 240L164.0 284L222.6 284L300.7 240L500.0 240" fill="none" stroke="var(--accent)" stroke-width="2.4"/><path d="M149.3 232V292" fill="none" stroke="var(--hi)" stroke-width="1" stroke-dasharray="2 2"/><circle cx="149.3" cy="273.0" r="4" fill="var(--hi)"/><g fill="currentColor" font-family="sans-serif" font-size="12"><text x="8" y="244">t = 11 ns</text><text x="155.3" y="230" fill="var(--hi)">event 1: z = -0.59 m, E = -1.5 V/m</text><text x="8" y="260" fill="var(--muted)" font-size="11">shift -1.44 m</text></g><g fill="currentColor" font-family="sans-serif" font-size="11" text-anchor="middle"><text x="109.3" y="322">-1</text><text x="207.0" y="322">0</text><text x="304.7" y="322">1</text><text x="402.3" y="322">2</text><text x="500.0" y="322">3</text><text x="505" y="308" text-anchor="end">z (m)</text></g></svg>
<figcaption>The same pulse at the three event times (solid), with the $t_0 = 3$ ns snapshot dashed. Each row is the snapshot slid by $-v(t - t_0)$: $+0.36$ m at 1 ns (earlier, so further toward $+z$), $-1.08$ m at 9 ns, $-1.44$ m at 11 ns. The dot is the event; its height is the answer.</figcaption>
</figure>

**$E_y = -1.5\ \mathrm{V/m}$, $-1\ \mathrm{V/m}$ and $0$.**

### (b) The general expression

Two tests decide it.

- **At $t = t_0$ the expression must give $F(z)$ itself.** That rules out $F\big(z + 0.18\,t\big)$ (its shift vanishes at $t = 0$, not at 3 ns) and $F\big(z + 0.18\,(t + 3)\big)$ (the shift since $t_0$ is $v(t - t_0)$).
- **Later, every feature must sit further toward $-z$.** A feature at $\zeta$ is at $z = \zeta - v(t - t_0)$, so the argument is $z + v(t - t_0)$. The version with $z - 0.18\,(t - 3)$ moves the pulse toward $+z$.

The last wrong choice, $z + (t - 3)/0.18$, divides by $v$: that has units of ns²/m, not metres. The distance moved is $v$ times the elapsed time.

**$\mathbf{E}(z,t) = \hat{y}\,F\big(z + 0.18\,(t - 3)\big)$.**

### (c) The relative permittivity

The pulse keeps its exact shape and size, so the medium is lossless (see (e)). In a lossless medium $v = c/\sqrt{\mu_r\epsilon_r}$, and here $\mu_r = 1$:

$$
\epsilon_r = \left(\frac{c}{v}\right)^2 = \left(\frac{2.998\times10^{8}}{1.8\times10^{8}}\right)^2 = (1.6655)^2 = 2.774.
$$

**$\epsilon_r = 2.774$.**

### (d) H at event 1

First the medium's intrinsic impedance. With $\mu = \mu_0$, $\eta = \sqrt{\mu_0/\epsilon} = \mu_0 v$:

$$
\eta = (4\pi\times10^{-7}\ \mathrm{H/m})(1.8\times10^{8}\ \mathrm{m/s}) = 226.2\ \Omega,
$$

the same as $\eta_0/\sqrt{\epsilon_r} = 376.7/1.6655$. At event 1, $\lvert E_y\rvert = 1.5$ V/m, so

$$
\lvert\mathbf{H}\rvert = \frac{\lvert\mathbf{E}\rvert}{\eta} = \frac{1.5\ \mathrm{V/m}}{226.2\ \Omega} = 6.631\times10^{-3}\ \mathrm{A/m}.
$$

For the direction use $\mathbf{H} = \hat u\times\mathbf{E}/\eta$ with the travel direction $\hat u = -\hat z$. At this event $E_y \lt 0$, so $\mathbf{E}$ points along $-\hat y$:

$$
(-\hat z)\times(-\hat y) = \hat z\times\hat y = -\hat x .
$$

Check: $\mathbf{E}\times\mathbf{H}$ is along $(-\hat y)\times(-\hat x) = \hat y\times\hat x = -\hat z$, the direction of travel. The other choices fail: $+\hat x$ would make $\mathbf{E}\times\mathbf{H}$ point toward $+z$; $\mathbf{H}$ is never parallel to $\mathbf{E}$ in a plane wave; and a plane wave has no field component along its travel.

**$\lvert\mathbf{H}\rvert = 6.631\ \mathrm{mA/m}$, along $-\hat x$.**

### (e) Could it be a conductor?

**No.** With $\sigma \gt 0$ the current $\mathbf{J} = \sigma\mathbf{E}$ turns field energy into heat, and the wave equation gains a loss term. A pulse would then shrink and change shape as it travels. This one keeps its exact shape and size, which is what a lossless dielectric does. The other choices fail:

- *Only a conductor slows a wave:* any dielectric with $\epsilon_r \gt 1$ slows it, $v = c/\sqrt{\mu_r\epsilon_r}$, with no loss at all.
- *The field changes along the pulse:* that variation is the pulse's shape, and it is the same at every time. Attenuation would make the same feature smaller at later times.
- *It depends on the frequencies:* in a lossless medium every frequency travels at the same $v$, so any waveform keeps its shape. A shape that is observed not to change already rules out loss.

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $E_y(-0.59\ \mathrm{m}, 11\ \mathrm{ns})$ | $-1.5\ \mathrm{V/m}$ |
| (a) | $E_y(0.92\ \mathrm{m}, 9\ \mathrm{ns})$ | $-1\ \mathrm{V/m}$ |
| (a) | $E_y(0.36\ \mathrm{m}, 1\ \mathrm{ns})$ | $0\ \mathrm{V/m}$ |
| (b) | expression | $\hat y\,F\big(z + 0.18\,(t - 3)\big)$ |
| (c) | $\epsilon_r$ | $2.774$ |
| (d) | $\lvert\mathbf{H}\rvert$ at event 1 | $6.631\ \mathrm{mA/m}$ |
| (d) | direction of $\mathbf{H}$ | $-\hat x$ |
| (e) | conductor? | no: the pulse would decay and distort |

## Traps

> [!trap] What this question is built to catch
> - **Shifting the wrong way.** For a $-z$ pulse the argument is $z + v(t - t_0)$. Test it on the front: at a later time it must be further toward $-z$. Every event is chosen so that the wrong shift lands on a different value.
> - **Shifting from $t = 0$ instead of $t_0$.** The snapshot is given at $t_0 = 3$ ns, so the elapsed time is $t - 3$.
> - **Forgetting events before $t_0$.** At $t = 1$ ns the pulse had not yet reached $z = 0.36$ m: the field there is 0.
> - **Reversing $\hat u\times\mathbf{E}$.** Put the travel direction first, use the sign of $E_y$ at the event, and check that $\mathbf{E}\times\mathbf{H}$ points along the travel.
> - **Using $\eta_0$ or $c$ in the medium.** Here $\eta = \eta_0/\sqrt{\epsilon_r} = 226.2\ \Omega$, not 377 Ω.

## How the variants differ

`server.py` draws:

- the direction of travel, $+z$ or $-z$, and the polarization, $\hat x$ or $\hat y$;
- the speed $v$ (0.10, 0.12, 0.15, 0.18 or 0.25 m/ns), so $\epsilon_r$ runs from about 1.4 to 9;
- the shape: a triangle, or a trapezoid with a flat part of 0.4 or 0.6 m; unequal ramp lengths from 0.4 to 1.2 m; the peak value $E_0$ from 2 to 10 V/m with either sign; the start $z_A$; and $t_0$ from 2 to 8 ns;
- three events: one on each ramp (at a quarter, a half or three quarters of the peak), at times up to 10 ns after $t_0$ (the second may be up to 2 ns before it), and one just ahead of the front at a time before $t_0$, where the field is zero.

What changes in the method:

- **Toward $+z$:** $\zeta = z - v(t - t_0)$, the front is the high-$z$ end, and the correct (b) choice has a minus sign.
- **$\hat x$ polarization:** $\mathbf{H} = \hat u\times\mathbf{E}/\eta$ uses $\hat z\times\hat x = +\hat y$ instead of $\hat z\times\hat y = -\hat x$. With the sign of $E$ at the event and the sign of $\hat u$, that gives the four possible directions $\pm\hat x$, $\pm\hat y$.
- **A triangle** has no flat part: each event is on one of the two ramps that meet at the peak.

## Related

- [[3-maxwell-and-waves/18-the-wave-equation-and-plane-tem-waves#6-reading-a-wave|Lecture 18 §6: reading a wave]] · [[3-maxwell-and-waves/18-the-wave-equation-and-plane-tem-waves#5-h-from-e-the-intrinsic-impedance|§5: H from E]] · [[3-maxwell-and-waves/18-the-wave-equation-and-plane-tem-waves#7-in-matter-and-on-a-cable|§7: in matter]]
- [[3-maxwell-and-waves/19-dalembert-solutions-and-radiation-from-current-sheets#6-transforming-time-and-space-slide-11|Lecture 19 §6: world lines]]
- [[concepts/plane-waves|Plane waves]] · [[concepts/intrinsic-impedance|Intrinsic impedance]] · [[concepts/wave-equation|Wave equation]]
- [[problems/a-pulse-on-the-move|Worked problem: a pulse on the move]] (the site's own version of this problem type)
- [[practice/18-wave-equation-and-plane-waves#189-triangle-pulse-in-a-magnetic-medium|Practice 18.9: triangle pulse in a magnetic medium]] · [[practice/18-wave-equation-and-plane-waves#188-from-probe-record-to-snapshots|18.8: from probe record to snapshots]]
- [[exams/exam-2#problem-types-and-traps|Exam 2: problem types and traps]] (type 9) · [[0-toolkit/05-lectures-11-20-summary#8-plane-waves-and-current-sheets-lectures-1819|Lectures 11–20 summary §8]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
