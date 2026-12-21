---
title: "A matched source on a shorted or open line: steady state, then a pulse and its echo"
description: "Worked variant (seed 8880) of the PrairieLearn question `matched-source-pulse-echo`: a matched generator on an open-ended line — the DC steady state of a step, the coefficients, V and I at the source end during a long pulse and its echo, the source-end plot and where the energy goes."
tags: [prairielearn, worked-variant, transmission-lines, exam-3]
aliases: ["matched-source-pulse-echo"]
---

This is the PrairieLearn question `transmission-lines/matched-source-pulse-echo`. It appears in **Practice 8 · Exam-style problems, Lectures 21–30** and in the "bounce diagrams and cascades" pool of **Practice Exam 2 · Practice exam, Lectures 21–30**. It uses [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams|Lecture 28]] (coefficients, special terminations, DC limit) and [[4-transmission-lines/29-bounce-diagram-examples|Lecture 29]] (a pulse as a step minus a delayed step). This page solves one variant, seed 8880, with an **open** far end and a pulse much longer than the round trip. Other variants on [pl.vops.ch](https://pl.vops.ch) have a **shorted** far end, other numbers, or a pulse shorter than the round trip, so that the pulse and its echo never overlap at the source.

## The variant (seed 8880)

A source with internal resistance $R_g = 75\ \Omega$ drives a lossless line at $z = 0$. The line has $Z_0 = 75\ \Omega$, wave speed $v = 200\ \mathrm{m}/\mu\mathrm{s}$ and length $\ell = 400\ \mathrm{m}$, and its far end ($z = \ell$) is **left open-circuited**. The line is empty before $t = 0$.

$V(z,t)$ is the voltage of the upper conductor relative to the lower one, and $I(z,t)$ is the current along $+z$ (from the generator toward the far end) in the upper conductor. Times are in $\mu\mathrm{s}$.

**(a)** First let the source be a step, $V_g(t) = 120\,u(t)\ \mathrm{V}$. Find the steady-state ($t\to\infty$) voltage at the source end, $V(0,\infty)$ (V), and current at the far end, $I(\ell,\infty)$ (A).

**(b)** Find the injection coefficient and the voltage reflection coefficients at the far end and at the generator: $\tau_g$, $\Gamma_L$, $\Gamma_g$.

**(c)** Now the source is a rectangular pulse: $V_g = 120\ \mathrm{V}$ for $0 \lt t \lt 12\ \mu\mathrm{s}$ and zero otherwise. Find the voltage (V) and the current (A) at the source end, $z = 0$, at $t_a = 2\ \mu\mathrm{s}$, $t_b = 8\ \mu\mathrm{s}$ and $t_c = 14\ \mu\mathrm{s}$.

**(d)** Which plot shows $V(0,t)$ for the pulse of part (c)? Here $V_0 = 120\ \mathrm{V}$ is the height of the source pulse.

<figure class="ece-fig">
<svg viewBox="0 0 804 352" width="804" style="max-width:100%;font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif" role="img" aria-label="the four answer plots"><text x="4" y="14" fill="currentColor" style="font-size:14px;font-weight:600">(a)</text><g transform="translate(0 20)"><g fill="none" stroke="currentColor"><path stroke-width="1" d="M56 12V124M56 84.8H382"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M91.6 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M127.1 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M162.7 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M198.2 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M233.8 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M269.3 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M304.9 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M340.4 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M376.0 16V120"/><path stroke-width="0.8" stroke-dasharray="7 4" d="M52 56.6H376"/><path stroke-width="0.8" stroke-dasharray="7 4" d="M52 28.5H376"/><path stroke-width="0.8" stroke-dasharray="7 4" d="M52 113.0H376"/><path stroke-width="2.4" d="M56.0 84.8V56.6H127.1V28.5H269.3V56.6H340.4V84.8H376.0V84.8"/></g><g fill="currentColor" font-size="11"><text x="49" y="60.6" text-anchor="end">V0/2</text><text x="49" y="32.5" text-anchor="end">V0</text><text x="49" y="117.0" text-anchor="end">&#8722;V0/2</text><text x="49" y="88.8" text-anchor="end">0</text><text x="56.0" y="136" text-anchor="middle">0</text><text x="91.6" y="136" text-anchor="middle">2</text><text x="127.1" y="136" text-anchor="middle">4</text><text x="162.7" y="136" text-anchor="middle">6</text><text x="198.2" y="136" text-anchor="middle">8</text><text x="233.8" y="136" text-anchor="middle">10</text><text x="269.3" y="136" text-anchor="middle">12</text><text x="304.9" y="136" text-anchor="middle">14</text><text x="340.4" y="136" text-anchor="middle">16</text><text x="376.0" y="136" text-anchor="middle">18</text><text x="376" y="148" text-anchor="end">t (&#956;s)</text><text x="62" y="12">V(0, t)</text></g></g><text x="418" y="14" fill="currentColor" style="font-size:14px;font-weight:600">(b)</text><g transform="translate(414 20)"><g fill="none" stroke="currentColor"><path stroke-width="1" d="M56 12V124M56 84.8H382"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M91.6 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M127.1 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M162.7 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M198.2 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M233.8 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M269.3 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M304.9 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M340.4 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M376.0 16V120"/><path stroke-width="0.8" stroke-dasharray="7 4" d="M52 56.6H376"/><path stroke-width="0.8" stroke-dasharray="7 4" d="M52 28.5H376"/><path stroke-width="0.8" stroke-dasharray="7 4" d="M52 113.0H376"/><path stroke-width="2.4" d="M56.0 84.8V56.6H127.1V28.5H269.3V84.8H376.0V84.8"/></g><g fill="currentColor" font-size="11"><text x="49" y="60.6" text-anchor="end">V0/2</text><text x="49" y="32.5" text-anchor="end">V0</text><text x="49" y="117.0" text-anchor="end">&#8722;V0/2</text><text x="49" y="88.8" text-anchor="end">0</text><text x="56.0" y="136" text-anchor="middle">0</text><text x="91.6" y="136" text-anchor="middle">2</text><text x="127.1" y="136" text-anchor="middle">4</text><text x="162.7" y="136" text-anchor="middle">6</text><text x="198.2" y="136" text-anchor="middle">8</text><text x="233.8" y="136" text-anchor="middle">10</text><text x="269.3" y="136" text-anchor="middle">12</text><text x="304.9" y="136" text-anchor="middle">14</text><text x="340.4" y="136" text-anchor="middle">16</text><text x="376.0" y="136" text-anchor="middle">18</text><text x="376" y="148" text-anchor="end">t (&#956;s)</text><text x="62" y="12">V(0, t)</text></g></g><text x="4" y="196" fill="currentColor" style="font-size:14px;font-weight:600">(c)</text><g transform="translate(0 202)"><g fill="none" stroke="currentColor"><path stroke-width="1" d="M56 12V124M56 84.8H382"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M91.6 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M127.1 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M162.7 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M198.2 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M233.8 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M269.3 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M304.9 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M340.4 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M376.0 16V120"/><path stroke-width="0.8" stroke-dasharray="7 4" d="M52 56.6H376"/><path stroke-width="0.8" stroke-dasharray="7 4" d="M52 28.5H376"/><path stroke-width="0.8" stroke-dasharray="7 4" d="M52 113.0H376"/><path stroke-width="2.4" d="M56.0 84.8V56.6H91.6V28.5H269.3V56.6H304.9V84.8H376.0V84.8"/></g><g fill="currentColor" font-size="11"><text x="49" y="60.6" text-anchor="end">V0/2</text><text x="49" y="32.5" text-anchor="end">V0</text><text x="49" y="117.0" text-anchor="end">&#8722;V0/2</text><text x="49" y="88.8" text-anchor="end">0</text><text x="56.0" y="136" text-anchor="middle">0</text><text x="91.6" y="136" text-anchor="middle">2</text><text x="127.1" y="136" text-anchor="middle">4</text><text x="162.7" y="136" text-anchor="middle">6</text><text x="198.2" y="136" text-anchor="middle">8</text><text x="233.8" y="136" text-anchor="middle">10</text><text x="269.3" y="136" text-anchor="middle">12</text><text x="304.9" y="136" text-anchor="middle">14</text><text x="340.4" y="136" text-anchor="middle">16</text><text x="376.0" y="136" text-anchor="middle">18</text><text x="376" y="148" text-anchor="end">t (&#956;s)</text><text x="62" y="12">V(0, t)</text></g></g><text x="418" y="196" fill="currentColor" style="font-size:14px;font-weight:600">(d)</text><g transform="translate(414 202)"><g fill="none" stroke="currentColor"><path stroke-width="1" d="M56 12V124M56 84.8H382"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M91.6 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M127.1 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M162.7 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M198.2 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M233.8 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M269.3 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M304.9 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M340.4 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M376.0 16V120"/><path stroke-width="0.8" stroke-dasharray="7 4" d="M52 56.6H376"/><path stroke-width="0.8" stroke-dasharray="7 4" d="M52 28.5H376"/><path stroke-width="0.8" stroke-dasharray="7 4" d="M52 113.0H376"/><path stroke-width="2.4" d="M56.0 84.8V56.6H127.1V84.8H269.3V113.0H340.4V84.8H376.0V84.8"/></g><g fill="currentColor" font-size="11"><text x="49" y="60.6" text-anchor="end">V0/2</text><text x="49" y="32.5" text-anchor="end">V0</text><text x="49" y="117.0" text-anchor="end">&#8722;V0/2</text><text x="49" y="88.8" text-anchor="end">0</text><text x="56.0" y="136" text-anchor="middle">0</text><text x="91.6" y="136" text-anchor="middle">2</text><text x="127.1" y="136" text-anchor="middle">4</text><text x="162.7" y="136" text-anchor="middle">6</text><text x="198.2" y="136" text-anchor="middle">8</text><text x="233.8" y="136" text-anchor="middle">10</text><text x="269.3" y="136" text-anchor="middle">12</text><text x="304.9" y="136" text-anchor="middle">14</text><text x="340.4" y="136" text-anchor="middle">16</text><text x="376.0" y="136" text-anchor="middle">18</text><text x="376" y="148" text-anchor="end">t (&#956;s)</text><text x="62" y="12">V(0, t)</text></g></g></svg>
<figcaption>The four plots of part (d), in the order of this variant's render; time in μs, levels marked in units of V<sub>0</sub>. PrairieLearn may show them in another order.</figcaption>
</figure>

**(e)** Long after the pulse, when the line is quiet again, which statement about the energy is true?

- Half of the energy was dissipated at the open end, the other half in $R_g$.
- All the energy the source delivered has been turned into heat in $R_g$.
- The source delivered no net energy: the echo returned to it everything that was launched.
- The energy that was launched is still stored on the line, in its electric and magnetic fields.

Try it on paper first: sketch when the incident pulse and its echo are at $z = 0$ before you read on.

## The plan

> [!recipe] Route
> 1. Steady state of the step: at DC the line is two wires. Solve that circuit.
> 2. Coefficients: $R_g = Z_0$ gives $\tau_g = \tfrac12$ and $\Gamma_g = 0$; the open end gives $\Gamma_L = +1$.
> 3. With $\Gamma_g = 0$ there are only two waves: the incident pulse, at $z = 0$ while the source is on, and one echo, at $z = 0$ a round trip $2T$ later.
> 4. At each time, list which of the two is at $z = 0$ and add: $V = V^+ + V^-$, $I = (V^+ - V^-)/Z_0$.
> 5. Energy: ask where power can be dissipated. Only $R_g$ can.

## Solution

### (a) The steady state of a step

Long after a step nothing changes any more, and at DC the line is just a pair of wires ([[4-transmission-lines/29-bounce-diagram-examples#4-the-dc-limit|Lecture 29 §4]]). Here the wires end in an open circuit. No current can flow into an open end, so no current flows anywhere, and nothing drops across $R_g$:

$$
I(\ell,\infty) = 0,\qquad V(0,\infty) = V_0 - R_g\cdot0 = 120\ \mathrm{V}.
$$

The same follows from [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#5-step-inputs-and-the-dc-limit|Lecture 28 §5]]'s divider $V_0R_L/(R_g+R_L)$ with $R_L\to\infty$.

**$V(0,\infty) = 120\ \mathrm{V}$, $I(\ell,\infty) = 0\ \mathrm{A}$.**

### (b) The coefficients

$$
\begin{gathered}
\tau_g = \frac{Z_0}{R_g+Z_0} = \frac{75}{75+75} = \frac12,\qquad
\Gamma_g = \frac{R_g-Z_0}{R_g+Z_0} = 0,\\[6pt]
\Gamma_L = \lim_{R_L\to\infty}\frac{R_L-Z_0}{R_L+Z_0} = +1 .
\end{gathered}
$$

The open end forces $I = 0$ there, which needs an echo equal to the arriving wave in voltage ([[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#6-special-terminations|Lecture 28 §6]]). The generator is matched, so it absorbs whatever comes back. The one-way delay is $T = \ell/v = 400/200 = 2\ \mu\mathrm{s}$, and the round trip $2T = 4\ \mu\mathrm{s}$.

**$\tau_g = 0.5$, $\Gamma_L = 1$, $\Gamma_g = 0$.**

### (c) V and I at the source end

A pulse is a step minus the same step delayed by the pulse length. With $\Gamma_g = 0$ that means just two waves:

- **Incident pulse:** $V^+ = \tau_g\times120 = 60\ \mathrm{V}$, current $I^+ = V^+/Z_0 = 60/75 = 0.8\ \mathrm{A}$. It is at $z = 0$ while the source is on, $0 \lt t \lt 12\ \mu\mathrm{s}$.
- **Echo:** $V^- = \Gamma_LV^+ = 60\ \mathrm{V}$, current $-V^-/Z_0 = -0.8\ \mathrm{A}$ (it travels toward $-z$). It is at $z = 0$ from $2T = 4\ \mu\mathrm{s}$ to $12+4 = 16\ \mu\mathrm{s}$, and the matched generator absorbs it.

<figure class="ece-fig">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 380" width="640" height="380" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:14px"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><line x1="70.0" y1="50.0" x2="326.0" y2="50.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah)" stroke-linecap="round"/><text x="332.0" y="54.0" text-anchor="start" fill="currentColor" style="font-size:13px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">z</text><line x1="70.0" y1="50.0" x2="70.0" y2="358.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah)" stroke-linecap="round"/><text x="70.0" y="372.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">t (μs)</text><text x="70.0" y="42.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">0</text><line x1="300.0" y1="50.0" x2="300.0" y2="340.0" stroke="currentColor" stroke-width="1.0" stroke-dasharray="3 3" opacity="0.6" stroke-linecap="round"/><text x="300.0" y="42.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">ℓ</text><line x1="66.0" y1="50.0" x2="74.0" y2="50.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="62.0" y="54.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">0</text><line x1="66.0" y1="82.2" x2="74.0" y2="82.2" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="62.0" y="86.2" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">2</text><line x1="66.0" y1="114.4" x2="74.0" y2="114.4" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="62.0" y="118.4" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">4</text><line x1="66.0" y1="146.7" x2="74.0" y2="146.7" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="62.0" y="150.7" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">6</text><line x1="66.0" y1="178.9" x2="74.0" y2="178.9" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="62.0" y="182.9" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">8</text><line x1="66.0" y1="211.1" x2="74.0" y2="211.1" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="62.0" y="215.1" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">10</text><line x1="66.0" y1="243.3" x2="74.0" y2="243.3" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="62.0" y="247.3" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">12</text><line x1="66.0" y1="275.6" x2="74.0" y2="275.6" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="62.0" y="279.6" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">14</text><line x1="66.0" y1="307.8" x2="74.0" y2="307.8" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="62.0" y="311.8" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">16</text><line x1="66.0" y1="340.0" x2="74.0" y2="340.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="62.0" y="344.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">18</text><path d="M70,50.0 L300,82.2 L300,275.6 L70,243.3 Z" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.4" opacity="0.35" stroke-linejoin="round" stroke-linecap="round"/><path d="M300,82.2 L70,114.4 L70,307.8 L300,275.6 Z" fill="var(--accent2)" stroke="var(--accent2)" stroke-width="1.4" opacity="0.35" stroke-linejoin="round" stroke-linecap="round"/><text x="308.0" y="68.5" text-anchor="start" fill="var(--accent)" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">&#8592; incident: 60 V, 0.8 A</text><text x="185.0" y="313.7" text-anchor="middle" fill="var(--accent2)" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">echo: 60 V, &#8722;0.8 A</text><text x="185.0" y="195.0" text-anchor="middle" fill="currentColor" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">overlap: 120 V, 0 A</text><line x1="62.0" y1="82.2" x2="460.0" y2="82.2" stroke="var(--hi)" stroke-width="1.0" stroke-dasharray="2 3" stroke-linecap="round"/><circle cx="70.0" cy="82.2" r="4.0" fill="var(--hi)" stroke="none" stroke-width="1.5"/><line x1="62.0" y1="178.9" x2="460.0" y2="178.9" stroke="var(--hi)" stroke-width="1.0" stroke-dasharray="2 3" stroke-linecap="round"/><circle cx="70.0" cy="178.9" r="4.0" fill="var(--hi)" stroke="none" stroke-width="1.5"/><line x1="62.0" y1="275.6" x2="460.0" y2="275.6" stroke="var(--hi)" stroke-width="1.0" stroke-dasharray="2 3" stroke-linecap="round"/><circle cx="70.0" cy="275.6" r="4.0" fill="var(--hi)" stroke="none" stroke-width="1.5"/><text x="468.0" y="79.2" text-anchor="start" fill="var(--hi)" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">t<tspan baseline-shift="sub" style="font-size:9px">a</tspan> = 2 μs: incident only</text><text x="468.0" y="95.2" text-anchor="start" fill="currentColor" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">V = 60 V,  I = 0.8 A</text><text x="468.0" y="175.9" text-anchor="start" fill="var(--hi)" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">t<tspan baseline-shift="sub" style="font-size:9px">b</tspan> = 8 μs: incident + echo</text><text x="468.0" y="191.9" text-anchor="start" fill="currentColor" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">V = 120 V,  I = 0 A</text><text x="468.0" y="272.6" text-anchor="start" fill="var(--hi)" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">t<tspan baseline-shift="sub" style="font-size:9px">c</tspan> = 14 μs: echo only</text><text x="468.0" y="288.6" text-anchor="start" fill="currentColor" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">V = 60 V,  I = &#8722;0.8 A</text><text x="72.0" y="30.0" text-anchor="start" fill="var(--muted)" style="font-size:11px;">matched: Γ<tspan baseline-shift="sub" style="font-size:9px">g</tspan> = 0</text><text x="298.0" y="30.0" text-anchor="end" fill="var(--muted)" style="font-size:11px;">open: Γ<tspan baseline-shift="sub" style="font-size:9px">L</tspan> = +1</text></svg>
<figcaption><strong>The pulse and its echo in the z–t plane (seed 8880).</strong> The incident pulse (first band) leaves z = 0 during 0 &lt; t &lt; 12 μs and reaches the far end T = 2 μs later. The echo (second band) is the same pulse times Γ<sub>L</sub>, and is absorbed when it gets back to the matched generator, during 4 &lt; t &lt; 16 μs. Read z = 0 at the three times asked: where the bands overlap, add them.</figcaption>
</figure>

Now read $z = 0$ at the three times:

- $t_a = 2\ \mu\mathrm{s}$: the echo has not come back yet (it needs $4\ \mu\mathrm{s}$). Incident pulse only: $V = 60\ \mathrm{V}$, $I = 0.8\ \mathrm{A}$.
- $t_b = 8\ \mu\mathrm{s}$: the source is still on and the echo has arrived. Both: $V = 60+60 = 120\ \mathrm{V}$, $I = 0.8-0.8 = 0\ \mathrm{A}$.
- $t_c = 14\ \mu\mathrm{s}$: the source switched off at $12\ \mu\mathrm{s}$, but the echo of the pulse's last $4\ \mu\mathrm{s}$ is still arriving. Echo only: $V = 60\ \mathrm{V}$, $I = -0.8\ \mathrm{A}$.

At $t_b$ the source end looks like the DC answer of part (a): the overlap region is the line already "charged" to $V_0$ with no current. At $t_c$ the current is negative: the line is discharging back through $R_g$.

**$V(0,t_a) = 60\ \mathrm{V}$, $I(0,t_a) = 0.8\ \mathrm{A}$; $V(0,t_b) = 120\ \mathrm{V}$, $I(0,t_b) = 0\ \mathrm{A}$; $V(0,t_c) = 60\ \mathrm{V}$, $I(0,t_c) = -0.8\ \mathrm{A}$.**

### (d) The source-end plot

From (c): $V_0/2$ on $0$–$4\ \mu\mathrm{s}$, $V_0$ on $4$–$12\ \mu\mathrm{s}$, $V_0/2$ on $12$–$16\ \mu\mathrm{s}$, then zero. Each plot against that record:

- **(a)** exactly this record. **Correct.**
- **(b)** drops to zero at $12\ \mu\mathrm{s}$, when the source switches off. But the echo of the last part of the pulse is still on the line and keeps arriving until $16\ \mu\mathrm{s}$. Wrong.
- **(c)** the echo arrives at $2\ \mu\mathrm{s} = T$. It must go to the far end and back, $2T = 4\ \mu\mathrm{s}$. Wrong.
- **(d)** the echo is inverted (the level drops to $0$, then goes to $-V_0/2$). That is a short, $\Gamma_L = -1$; an open end gives an upright echo. Wrong.

PrairieLearn may list the plots in another order.

**The plot with $V_0/2$, then $V_0$ from $4\ \mu\mathrm{s}$, then $V_0/2$ from $12\ \mu\mathrm{s}$, and zero only after $16\ \mu\mathrm{s}$ ((a) in this render).**

### (e) Where the energy went

The power into the far end is $V(\ell,t)\,I(\ell,t)$, and at an open end $I = 0$ at all times: the far end takes nothing. The line is lossless, and once the echo has been absorbed it carries no $V$ and no $I$, so it stores nothing. The only place left is $R_g$.

You can follow it in this variant. At $z = 0$ power flows only while $I(0,t)\ne0$:

- $0$–$4\ \mu\mathrm{s}$: the source supplies $120\times0.8 = 96\ \mathrm{W}$; half heats $R_g$ ($0.8^2\times75 = 48\ \mathrm{W}$) and half goes onto the line.
- $4$–$12\ \mu\mathrm{s}$: $I(0,t) = 0$, so the source delivers nothing and $R_g$ is cold.
- $12$–$16\ \mu\mathrm{s}$: the source is off; the echo drives $-0.8\ \mathrm{A}$ through $R_g$, $48\ \mathrm{W}$ of heat.

Source: $96\times4 = 384\ \mu\mathrm{J}$. $R_g$: $48\times4 + 48\times4 = 384\ \mu\mathrm{J}$. The options:

- *Half dissipated at the open end*: wrong, the open end takes $VI = 0$.
- *All of it heat in $R_g$*: **correct**.
- *No net energy delivered*: wrong, the source supplied positive power while it was on; the echo was absorbed by $R_g$, not returned to the source.
- *Still stored on the line*: wrong, the line ends with $V = I = 0$ everywhere.

**All the energy the source delivered has been turned into heat in $R_g$.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $V(0,\infty)$ | $120\ \mathrm{V}$ |
| (a) | $I(\ell,\infty)$ | $0\ \mathrm{A}$ |
| (b) | $\tau_g$ | $0.5$ |
| (b) | $\Gamma_L$ | $1$ |
| (b) | $\Gamma_g$ | $0$ |
| (c) | $V(0,t_a)$, $I(0,t_a)$ | $60\ \mathrm{V}$, $0.8\ \mathrm{A}$ |
| (c) | $V(0,t_b)$, $I(0,t_b)$ | $120\ \mathrm{V}$, $0\ \mathrm{A}$ |
| (c) | $V(0,t_c)$, $I(0,t_c)$ | $60\ \mathrm{V}$, $-0.8\ \mathrm{A}$ |
| (d) | source-end plot | $V_0/2$, $V_0$ from $4\ \mu\mathrm{s}$, $V_0/2$ from $12\ \mu\mathrm{s}$, zero after $16\ \mu\mathrm{s}$ |
| (e) | energy | all of it heat in $R_g$ |

## Traps

> [!trap] Where this question takes points
> - Steady state: at DC the line is two wires. An open end means no current anywhere and $V = V_0$ (a short means $V = 0$ and $I = V_0/R_g$), whatever $Z_0$ is.
> - The echo of a backward wave carries $-V^-/Z_0$. At an open end the currents cancel where the voltages add; at a short it is the other way round.
> - Timing: the echo reaches $z = 0$ after the round trip $2T$, not after $T$.
> - Stopping the record when the source switches off. The echo of the last part of the pulse keeps arriving for another $2T$.
> - The sign of the echo: open end $\Gamma_L = +1$ (upright), short $\Gamma_L = -1$ (inverted).
> - Energy: neither an open end nor a short can absorb power ($I = 0$ or $V = 0$). Everything ends in $R_g$.

## How the variants differ

`server.py` draws:

- $Z_0 = R_g$ from 50, 60, 75, 100 Ω; $V_0$ from 30, 60, 120, 240 V; $v$ from 100, 150, 200, 300 m/μs; $T$ from 0.5, 1, 1.5, 2 μs (so $\ell = vT$).
- **Short or open** far end, 50/50. Short: (a) gives $V(0,\infty) = 0$ and $I(\ell,\infty) = V_0/R_g$; $\Gamma_L = -1$; in the overlap $V = 0$ and $I = V_0/Z_0$; the echo alone has $V = -V_0/2$ and $I = +V_0/2Z_0$.
- **Pulse length** $mT$ with $m$ from 1, 3, 4, 6.
  - $m \gt 2$ (pulse longer than the round trip, as here): the times are $T$ (incident only), the middle of the overlap $(2T+mT)/2$ (both), and $mT+T$ (echo only).
  - $m = 1$ (pulse shorter than the round trip): the times are $T/2$ (incident only), $3T/2$ (nothing: the pulse has left, the echo is not back, $V = I = 0$), and $5T/2$ (echo only). The pulse and its echo never meet at $z = 0$.
- The four plots (correct, echo of the wrong sign, echo after $T$, record cut at switch-off) and the four energy statements are shuffled.

## Related

- [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#6-special-terminations|Lecture 28 §6: special terminations]] (matched generator, open and shorted loads)
- [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#5-step-inputs-and-the-dc-limit|Lecture 28 §5]] and [[4-transmission-lines/29-bounce-diagram-examples#4-the-dc-limit|Lecture 29 §4: the DC limit]]
- [[4-transmission-lines/29-bounce-diagram-examples#3-example-2-a-step-at-the-midpoint|Lecture 29 §3]]: a pulse built as a step minus a delayed step (slide 14)
- [[4-transmission-lines/27-guided-tem-waves-on-transmission-lines#7-power-on-the-line|Lecture 27 §7: power on the line]]
- Concepts: [[concepts/bounce-diagram|Bounce diagram]], [[concepts/superposition|Superposition]]
- Practice: [[practice/28-bounce-diagrams#287-reflectometry-with-a-matched-source|28.7 Reflectometry with a matched source]], [[practice/28-bounce-diagrams#2812-open-line-charges-like-a-capacitor|28.12 Open line charges like a capacitor]]
- Past paper: [[exams/e3-fa23#5-a-shorted-line-steady-state-and-a-pulse-24-points|FA23 Exam 3 #5]]
- [[0-toolkit/09-lectures-21-30-summary#8-bounce-diagrams-lectures-2830|Lectures 21–30 summary §8: bounce diagrams]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
