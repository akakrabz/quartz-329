---
title: "Reading a line from two pulses seen at a probe"
description: "Worked variant (seed 8800) of the PrairieLearn question `two-pulses-at-a-probe`: from two pulses recorded at the midpoint of a line, find the wave speed and permittivity, the load, the generator and the pulse height, the load voltage, and the record after the generator is changed."
tags: [prairielearn, worked-variant, transmission-lines, exam-3]
aliases: ["two-pulses-at-a-probe"]
---

This is the PrairieLearn question `transmission-lines/two-pulses-at-a-probe`. It appears in **Practice 8 · Exam-style problems, Lectures 21–30** and in the "line basics and reading a line" pool of **Practice Exam 2 · Practice exam, Lectures 21–30**. It uses [[4-transmission-lines/27-guided-tem-waves-on-transmission-lines|Lecture 27]] (wave speed in the filling), [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams|Lecture 28]] (injection, reflection, the bounce diagram) and [[4-transmission-lines/29-bounce-diagram-examples|Lecture 29]] (reading a diagram at one point). This page solves one variant, seed 8800. The variants on [pl.vops.ch](https://pl.vops.ch) have other impedances, lengths, speeds and source heights, put the probe a quarter, half or three quarters of the way along, and give the second pulse either sign (a load above or below $Z_0$).

## The variant (seed 8800)

A lossless, non-magnetic transmission line has $Z_0 = 150\ \Omega$ and length $\ell = 60\ \mathrm{m}$. Its generator (at $z = 0$) has an unknown internal resistance $R_g$ and produces one very narrow rectangular pulse at $t = 0$, of open-circuit height $20\ \mathrm{V}$. The load at $z = \ell$ is an unknown resistor $R_L$. The line is empty before $t = 0$.

A voltage probe at the midpoint of the line, at $z_p = 30\ \mathrm{m}$, records exactly two pulses and then nothing more: one of height $A$ at $t = 0.15\ \mu\mathrm{s}$ and one of height $-\tfrac12A$ at $t = 0.45\ \mu\mathrm{s}$.

<figure class="ece-fig">
<svg viewBox="0 0 400 150" width="400" style="max-width:100%" role="img" aria-label="Voltage at the probe against time: two narrow pulses"><g fill="none" stroke="currentColor" stroke-width="1"><path d="M44 14V132M44 86H390"/><path stroke-width="2.2" d="M44 86H128.2V32h6V86H302.5V113.0h6V86H384"/></g><g fill="currentColor" font-size="12"><text x="131.2" y="26" text-anchor="middle">A</text><text x="305.5" y="128.0" text-anchor="middle">&#8722;A/2</text><text x="131.2" y="102" text-anchor="middle">0.15</text><text x="305.5" y="78" text-anchor="middle">0.45</text><text x="38" y="90" text-anchor="end">0</text><text x="384" y="146" text-anchor="end">t (&#956;s)</text><text x="50" y="18">V at the probe</text></g></svg>
<figcaption>The probe record as the question draws it: a pulse of height A at 0.15 μs and one of −A/2 at 0.45 μs, then nothing.</figcaption>
</figure>

Use $c = 300\ \mathrm{m}/\mu\mathrm{s}$.

**(a)** Find the wave speed on the line, $v$ ($\mathrm{m}/\mu\mathrm{s}$), and the relative permittivity $\epsilon_r$ of its filling.

**(b)** Find the load reflection coefficient $\Gamma_L$ and the load resistance $R_L$ ($\Omega$).

**(c)** What does the absence of a third pulse tell you?

- The load absorbs the pulse completely: $\Gamma_L = 0$.
- The second pulse cancels the first one, so nothing is left on the line.
- The echo is completely absorbed when it returns to the generator: $\Gamma_g = 0$.
- The line is lossy, so later echoes are too small to see.

Find the generator resistance $R_g$ ($\Omega$) and the height $A$ of the first pulse (V).

**(d)** Find the height of the voltage pulse that appears across the load when the pulse arrives there, $V(\ell)_{\text{peak}}$ (V).

**(e)** The generator's resistance is now changed to $R_g' = 50\ \Omega$; the source pulse, the line and the load stay the same. Find the new height of the first pulse at the probe (V), and the arrival time ($\mu\mathrm{s}$) and height (V) of the *third* pulse that the probe now records.

Try it on paper first: ask what path each recorded pulse has travelled.

## The plan

> [!recipe] Route
> 1. **Times give the speed.** Pulse 1 has travelled $z_p$; pulse 2 has gone to the load and back to the probe, $2\ell - z_p$. Then $\epsilon_r = (c/v)^2$.
> 2. **The ratio gives the load.** Pulse 2 is pulse 1 after one load reflection: $\Gamma_L$ = ratio, then $R_L = Z_0(1+\Gamma_L)/(1-\Gamma_L)$.
> 3. **The silence gives the generator.** No third pulse means the echo is not re-launched: $\Gamma_g = 0$, $R_g = Z_0$.
> 4. **The launched height** is the divider $Z_0/(R_g+Z_0)$ times the open-circuit pulse.
> 5. At the load, add the arriving pulse and its echo. For a new $R_g'$, redo the injection and follow the echo once more around the line ($2\ell + z_p$).

## Solution

<figure class="ece-fig">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 360" width="660" height="360" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:14px"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><text x="180.0" y="16.0" text-anchor="middle" fill="currentColor" style="font-size:12.5px;font-weight:600;">R<tspan baseline-shift="sub" style="font-size:9px">g</tspan> = 150 Ω (matched)</text><line x1="80.0" y1="56.0" x2="306.0" y2="56.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah)" stroke-linecap="round"/><text x="312.0" y="60.0" text-anchor="start" fill="currentColor" style="font-size:13px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">z</text><line x1="80.0" y1="56.0" x2="80.0" y2="334.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah)" stroke-linecap="round"/><text x="80.0" y="348.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">t (μs)</text><text x="80.0" y="48.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">0</text><line x1="280.0" y1="56.0" x2="280.0" y2="316.0" stroke="currentColor" stroke-width="1.0" stroke-dasharray="3 3" opacity="0.6" stroke-linecap="round"/><text x="280.0" y="48.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">ℓ</text><line x1="76.0" y1="56.0" x2="84.0" y2="56.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="72.0" y="60.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">0</text><line x1="76.0" y1="137.2" x2="84.0" y2="137.2" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="72.0" y="141.2" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">0.3</text><line x1="76.0" y1="218.5" x2="84.0" y2="218.5" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="72.0" y="222.5" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">0.6</text><line x1="76.0" y1="299.8" x2="84.0" y2="299.8" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="72.0" y="303.8" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">0.9</text><line x1="180.0" y1="56.0" x2="180.0" y2="316.0" stroke="var(--hi)" stroke-width="1.4" stroke-dasharray="5 4" stroke-linecap="round"/><text x="180.0" y="32.0" text-anchor="middle" fill="var(--hi)" style="font-size:11px;">probe, z = 30 m</text><line x1="80.0" y1="56.0" x2="280.0" y2="137.2" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="240.5" y="110.3" text-anchor="start" fill="var(--accent)" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">10 V</text><circle cx="180.0" cy="96.6" r="4.2" fill="var(--hi)" stroke="none" stroke-width="1.5"/><text x="172.0" y="111.6" text-anchor="end" fill="var(--hi)" style="font-size:10.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">0.15 μs</text><line x1="280.0" y1="137.2" x2="80.0" y2="218.5" stroke="var(--accent2)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="225.5" y="148.4" text-anchor="end" fill="var(--accent2)" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">&#8722;5 V</text><circle cx="180.0" cy="177.9" r="4.2" fill="var(--hi)" stroke="none" stroke-width="1.5"/><text x="188.0" y="192.9" text-anchor="start" fill="var(--hi)" style="font-size:10.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">0.45 μs</text><text x="180.0" y="244.5" text-anchor="middle" fill="var(--muted)" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">absorbed at z = 0: nothing more</text><text x="510.0" y="16.0" text-anchor="middle" fill="currentColor" style="font-size:12.5px;font-weight:600;">R<tspan baseline-shift="sub" style="font-size:9px">g</tspan>′ = 50 Ω</text><line x1="410.0" y1="56.0" x2="636.0" y2="56.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah)" stroke-linecap="round"/><text x="642.0" y="60.0" text-anchor="start" fill="currentColor" style="font-size:13px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">z</text><line x1="410.0" y1="56.0" x2="410.0" y2="334.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah)" stroke-linecap="round"/><text x="410.0" y="348.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">t (μs)</text><text x="410.0" y="48.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">0</text><line x1="610.0" y1="56.0" x2="610.0" y2="316.0" stroke="currentColor" stroke-width="1.0" stroke-dasharray="3 3" opacity="0.6" stroke-linecap="round"/><text x="610.0" y="48.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">ℓ</text><line x1="406.0" y1="56.0" x2="414.0" y2="56.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="402.0" y="60.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">0</text><line x1="406.0" y1="137.2" x2="414.0" y2="137.2" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="402.0" y="141.2" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">0.3</text><line x1="406.0" y1="218.5" x2="414.0" y2="218.5" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="402.0" y="222.5" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">0.6</text><line x1="406.0" y1="299.8" x2="414.0" y2="299.8" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="402.0" y="303.8" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">0.9</text><line x1="510.0" y1="56.0" x2="510.0" y2="316.0" stroke="var(--hi)" stroke-width="1.4" stroke-dasharray="5 4" stroke-linecap="round"/><text x="510.0" y="32.0" text-anchor="middle" fill="var(--hi)" style="font-size:11px;">probe, z = 30 m</text><line x1="410.0" y1="56.0" x2="610.0" y2="137.2" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="570.5" y="110.3" text-anchor="start" fill="var(--accent)" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">15 V</text><circle cx="510.0" cy="96.6" r="4.2" fill="var(--hi)" stroke="none" stroke-width="1.5"/><text x="502.0" y="111.6" text-anchor="end" fill="var(--hi)" style="font-size:10.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">0.15 μs</text><line x1="610.0" y1="137.2" x2="410.0" y2="218.5" stroke="var(--accent2)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="555.5" y="148.4" text-anchor="end" fill="var(--accent2)" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">&#8722;7.5 V</text><circle cx="510.0" cy="177.9" r="4.2" fill="var(--hi)" stroke="none" stroke-width="1.5"/><text x="518.0" y="192.9" text-anchor="start" fill="var(--hi)" style="font-size:10.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">0.45 μs</text><line x1="410.0" y1="218.5" x2="610.0" y2="299.8" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="570.5" y="272.8" text-anchor="start" fill="var(--accent)" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">3.75 V</text><circle cx="510.0" cy="259.1" r="4.2" fill="var(--hi)" stroke="none" stroke-width="1.5"/><text x="502.0" y="274.1" text-anchor="end" fill="var(--hi)" style="font-size:10.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">0.75 μs</text></svg>
<figcaption><strong>Bounce diagrams for seed 8800, with the probe line.</strong> Left: the generator of part (c), matched, so the load's echo dies at z = 0 and the probe sees two pulses. Right: part (e), R<sub>g</sub>′ = 50 Ω re-launches the echo with Γ<sub>g</sub>′ = &#8722;1/2, so a third pulse crosses the probe. Each red dot is one pulse in the probe record; the paths are z<sub>p</sub>, 2ℓ − z<sub>p</sub> and 2ℓ + z<sub>p</sub>.</figcaption>
</figure>

### (a) Speed and permittivity

The first pulse is the launched one, seen on its way out. It has covered $z_p = 30\ \mathrm{m}$ in $0.15\ \mu\mathrm{s}$:

$$
v = \frac{z_p}{t_1} = \frac{30\ \mathrm{m}}{0.15\ \mu\mathrm{s}} = 200\ \mathrm{m}/\mu\mathrm{s}.
$$

Check with the second pulse, which has gone on to the load and come back to the probe: $(2\ell - z_p)/v = (120-30)/200 = 0.45\ \mu\mathrm{s}$, as recorded.

On a line filled with one non-magnetic medium the wave speed is the plane-wave speed in the filling, $v = c/\sqrt{\epsilon_r}$ ([[4-transmission-lines/27-guided-tem-waves-on-transmission-lines#3-wave-equation-speed-and-characteristic-impedance|Lecture 27 §3]]):

$$
\epsilon_r = \Big(\frac cv\Big)^2 = \Big(\frac{300}{200}\Big)^2 = 2.25 .
$$

**$v = 200\ \mathrm{m}/\mu\mathrm{s}$, $\epsilon_r = 2.25$.**

### (b) The load

The second pulse is the first one after a single reflection at the load, and the line is lossless, so the height ratio is $\Gamma_L$:

$$
\Gamma_L = \frac{-A/2}{A} = -\frac12 .
$$

Invert $\Gamma_L = (R_L-Z_0)/(R_L+Z_0)$:

$$
R_L = Z_0\,\frac{1+\Gamma_L}{1-\Gamma_L} = 150\times\frac{1/2}{3/2} = 50\ \Omega.
$$

A negative echo means $R_L \lt Z_0$, which fits.

**$\Gamma_L = -0.5$, $R_L = 50\ \Omega$.**

### (c) The silence, the generator and the height

The echo travels on past the probe to the generator. If the generator reflected any of it, that wave would travel back toward the load and cross the probe a third time, at $(2\ell+z_p)/v$. Nothing comes, so the generator absorbs the echo completely.

- *The load absorbs the pulse completely, $\Gamma_L = 0$*: then there would be no second pulse at all. Wrong.
- *The second pulse cancels the first*: they pass the probe at different times, travelling in opposite directions; they do not cancel. Wrong.
- *The echo is absorbed at the generator, $\Gamma_g = 0$*: **correct**.
- *The line is lossy*: it is stated to be lossless, and a mismatched generator on a lossless line keeps producing pulses. Wrong.

$\Gamma_g = 0$ means $R_g = Z_0 = 150\ \Omega$. The pulse that travels is not the open-circuit $20\ \mathrm{V}$: at $t = 0$ the generator sees the line as $Z_0$, a voltage divider ([[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#3-the-generator-injection-and-reflection|Lecture 28 §3]]):

$$
A = 20\times\frac{Z_0}{R_g+Z_0} = 20\times\frac{150}{300} = 10\ \mathrm{V}.
$$

**The echo is completely absorbed at the generator, $\Gamma_g = 0$; $R_g = 150\ \Omega$, $A = 10\ \mathrm{V}$.**

### (d) The load voltage

At the load the arriving pulse and its echo are present at the same instant ([[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#4-impulse-response-and-the-bounce-diagram|Lecture 28 §4]], step 5):

$$
V(\ell)_{\text{peak}} = A(1+\Gamma_L) = 10\times\frac12 = 5\ \mathrm{V}.
$$

Check: the load current is $(10+5)/150 = 0.1\ \mathrm{A}$ (the echo's current is $-(-5)/150$), and $5\ \mathrm{V}/0.1\ \mathrm{A} = 50\ \Omega = R_L$.

**$V(\ell)_{\text{peak}} = 5\ \mathrm{V}$.**

### (e) With $R_g' = 50\ \Omega$

New injection, same divider with the new resistor:

$$
A' = 20\times\frac{150}{50+150} = 15\ \mathrm{V},\qquad \Gamma_g' = \frac{50-150}{50+150} = -\frac12 .
$$

The second pulse is still $\Gamma_LA' = -7.5\ \mathrm{V}$ at $0.45\ \mu\mathrm{s}$. Now the generator re-launches it. The third pulse has gone to the load, back to the generator and out to the probe again: a path of $2\ell + z_p = 150\ \mathrm{m}$, with one load and one generator reflection:

$$
\begin{gathered}
t_3 = \frac{2\ell+z_p}{v} = \frac{150}{200} = 0.75\ \mu\mathrm{s},\\[6pt]
C = A'\,\Gamma_L\,\Gamma_g' = 15\times\Big(-\frac12\Big)\times\Big(-\frac12\Big) = 3.75\ \mathrm{V}.
\end{gathered}
$$

Two negative reflections make the third pulse positive. A fourth would follow at $1.05\ \mu\mathrm{s}$; the question stops at the third.

**First pulse $15\ \mathrm{V}$; third pulse at $0.75\ \mu\mathrm{s}$, height $3.75\ \mathrm{V}$.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $v$ | $200\ \mathrm{m}/\mu\mathrm{s}$ |
| (a) | $\epsilon_r$ | $2.25$ |
| (b) | $\Gamma_L$ | $-0.5$ |
| (b) | $R_L$ | $50\ \Omega$ |
| (c) | no third pulse | echo absorbed at the generator, $\Gamma_g = 0$ |
| (c) | $R_g$ | $150\ \Omega$ |
| (c) | $A$ | $10\ \mathrm{V}$ |
| (d) | $V(\ell)_{\text{peak}}$ | $5\ \mathrm{V}$ |
| (e) | first pulse with $R_g'$ | $15\ \mathrm{V}$ |
| (e) | third pulse: time | $0.75\ \mu\mathrm{s}$ |
| (e) | third pulse: height | $3.75\ \mathrm{V}$ |

## Traps

> [!trap] Where this question takes points
> - Using $2\ell/v$ or $\ell/v$ for the second pulse. It is seen at the probe, so its path is $2\ell - z_p$; a third would have $2\ell + z_p$.
> - Taking the open-circuit height as the launched pulse. The line launches $Z_0/(R_g+Z_0)$ of it: $A = 10\ \mathrm{V}$, not $20\ \mathrm{V}$.
> - Reading the silence as $\Gamma_L = 0$. The second pulse *is* the load echo; the silence is about the generator.
> - At the load, forgetting the echo that appears at the same instant: $A(1+\Gamma_L)$, not $A$.
> - With the new generator, keeping the old launched height. Both $\tau_g$ and $\Gamma_g$ change with $R_g$.
> - $\epsilon_r = (c/v)^2$, not $c/v$: the speed goes as $1/\sqrt{\epsilon_r}$.

## How the variants differ

`server.py` draws:

- $Z_0$ from 50, 60, 75, 100, 150 Ω and $\Gamma_L$ from $\pm\tfrac12$, $\pm\tfrac13$, $\pm\tfrac15$, $\pm\tfrac35$ (so $R_L$ comes out in whole ohms).
- $v$ from 100, 150, 200, 300 m/μs (so $\epsilon_r$ is 9, 4, 2.25 or 1) and $\ell$ from 60 to 600 m.
- The probe at a quarter, half or three quarters of the line.
- $R_g' = Z_0\times$ one of $3, \tfrac13, 2, \tfrac12, 4, \tfrac14$, and the source height from 10 to 100 V.
- The four statements of (c) are shuffled.

The method is the same for every draw. With the probe at $z_p = \ell/4$ or $3\ell/4$ the two times are no longer 1 : 3: they are $z_p/v$ and $(2\ell - z_p)/v$, e.g. 1 : 7 at a quarter. A positive second pulse means $R_L \gt Z_0$. In part (e) the sign of the third pulse is the sign of $\Gamma_L\Gamma_g'$; $R_g' \gt Z_0$ makes $\Gamma_g' \gt 0$ and $A' \lt A$.

## Related

- [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#4-impulse-response-and-the-bounce-diagram|Lecture 28 §4: impulse response and the bounce diagram]] (crossing times at a point)
- [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#3-the-generator-injection-and-reflection|Lecture 28 §3: injection and generator reflection]]
- [[4-transmission-lines/27-guided-tem-waves-on-transmission-lines#3-wave-equation-speed-and-characteristic-impedance|Lecture 27 §3: wave speed in the filling]]
- Worked problem: [[problems/reading-a-line-from-two-pulses|Reading a line from two pulses]]
- Concepts: [[concepts/bounce-diagram|Bounce diagram]], [[concepts/characteristic-impedance|Characteristic impedance]]
- Practice: [[practice/28-bounce-diagrams#284-arrival-times-at-a-point|28.4 Arrival times at a point]], [[practice/29-bounce-diagram-examples#298-one-pulse-and-nothing-else|29.8 One pulse and nothing else]], [[practice/30-multi-line-circuits#3010-locating-a-splice-by-its-echoes|30.10 Locating a splice by its echoes]]
- Past paper: [[exams/e3-fa23#4-two-pulses-at-the-midpoint-18-points|FA23 Exam 3 #4]]
- [[0-toolkit/09-lectures-21-30-summary#8-bounce-diagrams-lectures-2830|Lectures 21–30 summary §8: bounce diagrams]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
