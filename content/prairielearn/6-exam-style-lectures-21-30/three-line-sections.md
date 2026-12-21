---
title: "Three line sections in cascade: coefficients, timing and the first echoes"
description: "Worked variant (seed 5734) of the PrairieLearn question `three-line-sections`: a narrow pulse into three cascaded lines — injection, junction coefficients for voltage and current, the arrival times and heights of the junction-2 echo and of the first load pulse, and the generator-end voltage."
tags: [prairielearn, worked-variant, transmission-lines, exam-3]
aliases: ["three-line-sections"]
---

This is the PrairieLearn question `transmission-lines/three-line-sections`. It appears in **Practice 8 · Exam-style problems, Lectures 21–30** and in the "bounce diagrams and cascades" pool of **Practice Exam 2 · Practice exam, Lectures 21–30**, and again in **Practice 9 · Final review** and the "Lectures 21–30" pool of **Practice Exam 3 · Final practice exam**. It uses [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams|Lecture 28]] (injection, end reflections) and [[4-transmission-lines/30-multi-line-circuits|Lecture 30]] (junctions between lines, multi-line bounce diagrams). This page solves one variant, seed 5734. The variants on [pl.vops.ch](https://pl.vops.ch) have other impedances, delays and source heights. Sometimes the generator is matched ($R_g = Z_1$), and then part (e) has no re-reflection to add.

## The variant (seed 5734)

Three lossless line sections are joined in cascade between a generator and a resistive load, as shown; $T_1$, $T_2$, $T_3$ are their one-way delays. At $t = 0$ the generator produces one very narrow rectangular pulse of open-circuit height $60\ \mathrm{V}$ (much shorter than any of the delays). The lines are empty before $t = 0$.

<figure class="ece-fig">
<svg viewBox="0 0 450 104" width="450" style="max-width:100%" role="img" aria-label="Generator, three line sections in cascade, load"><g fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="30" cy="56" r="13"/><path d="M30 43V24h12l4-6 8 12 8-12 8 12 4-6h16M30 69v19h60M90 24h270M90 88h270M360 24v20M360 68v20"/><rect x="352" y="44" width="16" height="24"/><path stroke-dasharray="3 3" d="M180 16V96M270 16V96"/></g><g fill="currentColor" font-size="12"><text x="40" y="12">Rg = 75 &#937;</text><text x="372" y="60">RL = 75 &#937;</text><text x="135.0" y="50" text-anchor="middle">Z1 = 150 &#937;</text><text x="135.0" y="68" text-anchor="middle">T1 = 1 &#956;s</text><text x="225.0" y="50" text-anchor="middle">Z2 = 300 &#937;</text><text x="225.0" y="68" text-anchor="middle">T2 = 2.5 &#956;s</text><text x="315.0" y="50" text-anchor="middle">Z3 = 150 &#937;</text><text x="315.0" y="68" text-anchor="middle">T3 = 2 &#956;s</text><text x="76" y="102">z = 0</text><text x="150" y="12">junction 1</text><text x="244" y="12">junction 2</text></g></svg>
<figcaption>The cascade as the question draws it: generator, sections 1–3 with their impedances and one-way delays, load.</figcaption>
</figure>

In numbers: $R_g = 75\ \Omega$; $Z_1 = 150\ \Omega$, $T_1 = 1\ \mu\mathrm{s}$; $Z_2 = 300\ \Omega$, $T_2 = 2.5\ \mu\mathrm{s}$; $Z_3 = 150\ \Omega$, $T_3 = 2\ \mu\mathrm{s}$; $R_L = 75\ \Omega$.

Reflection and transmission coefficients are voltage ratios unless a part says otherwise. The subscript $jk$ refers to a wave travelling in section $j$ and arriving at the junction with section $k$. Currents are positive along $+z$ (toward the load) in the upper conductor.

**(a)** Find the injection coefficient $\tau_g$ and the height of the pulse launched onto section 1, $V_1^+$ (V).

**(b)** Find the voltage reflection and transmission coefficients at junction 1 for a wave arriving from section 1, $\Gamma_{12}$ and $\tau_{12}$, and the *current* reflection coefficient at junction 2 for a wave arriving from section 2, $\Gamma^I_{23}$.

**(c)** Find the earliest time ($\mu\mathrm{s}$) at which an echo produced at **junction 2** arrives back at the generator end, and the voltage (V) of that echo as a wave on section 1 (just before it reaches the generator).

**(d)** Find the time ($\mu\mathrm{s}$) at which the pulse first reaches the load, and the height of the voltage pulse across the load at that moment, $V_{\text{load}}$ (V).

**(e)** The first echo of all returns to the generator at $t = 2\ \mu\mathrm{s}$. Find the height of the voltage pulse seen at the generator end ($z = 0$) at that moment, $V(0)$ (V).

**(f)** At junction 1, the ratio of the *current* transmitted into section 2 to the current of the wave arriving from section 1 is

- $-\Gamma_{12} = \dfrac{Z_1-Z_2}{Z_1+Z_2}$
- $1-\Gamma_{12} = \dfrac{2Z_1}{Z_1+Z_2}$
- $-(1+\Gamma_{12}) = -\dfrac{2Z_2}{Z_1+Z_2}$
- $1+\Gamma_{12} = \dfrac{2Z_2}{Z_1+Z_2}$

Try it on paper first: list every coefficient in both directions before you follow any pulse.

## The plan

> [!recipe] Route
> 1. Injection with the first section alone: at $t = 0$ the generator sees $Z_1$, whatever lies beyond.
> 2. At each junction the section ahead acts as a load equal to its own $Z_0$: $\Gamma_{jk} = (Z_k-Z_j)/(Z_k+Z_j)$, $\tau_{jk} = 1+\Gamma_{jk}$. Get both directions. Current: reflection $-\Gamma_{jk}$, transmission $1-\Gamma_{jk}$.
> 3. Times: add the one-way delays along the path.
> 4. Heights: launched height times one coefficient per junction or end met, $\tau$ for each crossing, $\Gamma$ for each turn back.
> 5. At an end, the arriving pulse and its own reflection appear together: multiply by $1+\Gamma$ of that end.

## Solution

### (a) The launched pulse

At $t = 0$ the generator sees only section 1, a resistor $Z_1$ until an echo returns ([[4-transmission-lines/30-multi-line-circuits#2-a-bounce-diagram-across-two-lines|Lecture 30 §2]]: the generator's coefficients use the first line's $Z_0$). Voltage divider:

$$
\tau_g = \frac{Z_1}{R_g+Z_1} = \frac{150}{75+150} = \frac23,\qquad V_1^+ = \tau_g\times60 = 40\ \mathrm{V}.
$$

**$\tau_g = 2/3 = 0.6667$, $V_1^+ = 40\ \mathrm{V}$.**

### (b) Junction coefficients

A wave on section 1 reaching junction 1 sees section 2 as a resistor $Z_2$ ([[4-transmission-lines/30-multi-line-circuits#1-a-junction-between-two-lines|Lecture 30 §1]]). "Ahead minus here" over the sum:

$$
\Gamma_{12} = \frac{Z_2-Z_1}{Z_2+Z_1} = \frac{300-150}{300+150} = \frac13,\qquad \tau_{12} = 1+\Gamma_{12} = \frac43 .
$$

$\tau_{12} \gt 1$ is not a gain: the transmitted wave is on a higher-impedance line, so it carries less current and less power.

At junction 2, coming from section 2, the voltage coefficient is

$$
\Gamma_{23} = \frac{Z_3-Z_2}{Z_3+Z_2} = \frac{150-300}{150+300} = -\frac13 .
$$

The reflected wave travels toward $-z$, so its current is $-V/Z_2$ while the incident current is $+V/Z_2$. The current ratio is therefore minus the voltage ratio:

$$
\Gamma^I_{23} = -\Gamma_{23} = +\frac13 .
$$

**$\Gamma_{12} = 1/3 = 0.3333$, $\tau_{12} = 4/3 = 1.333$, $\Gamma^I_{23} = 1/3 = 0.3333$.**

### (c) The echo of junction 2

The figure shows the paths this question needs.

<figure class="ece-fig">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 420" width="660" height="420" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:14px"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><line x1="70.0" y1="60.0" x2="576.0" y2="60.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah)" stroke-linecap="round"/><text x="582.0" y="64.0" text-anchor="start" fill="currentColor" style="font-size:13px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">z</text><line x1="70.0" y1="60.0" x2="70.0" y2="398.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah)" stroke-linecap="round"/><text x="70.0" y="412.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">t (μs)</text><text x="70.0" y="52.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">gen.</text><line x1="230.0" y1="60.0" x2="230.0" y2="380.0" stroke="currentColor" stroke-width="1.0" stroke-dasharray="3 3" opacity="0.6" stroke-linecap="round"/><text x="230.0" y="52.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">junction 1</text><line x1="390.0" y1="60.0" x2="390.0" y2="380.0" stroke="currentColor" stroke-width="1.0" stroke-dasharray="3 3" opacity="0.6" stroke-linecap="round"/><text x="390.0" y="52.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">junction 2</text><line x1="550.0" y1="60.0" x2="550.0" y2="380.0" stroke="currentColor" stroke-width="1.0" stroke-dasharray="3 3" opacity="0.6" stroke-linecap="round"/><text x="550.0" y="52.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">load</text><line x1="66.0" y1="60.0" x2="74.0" y2="60.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="62.0" y="64.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">0</text><line x1="66.0" y1="100.0" x2="74.0" y2="100.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="62.0" y="104.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">1</text><line x1="66.0" y1="140.0" x2="74.0" y2="140.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="62.0" y="144.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">2</text><line x1="66.0" y1="180.0" x2="74.0" y2="180.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="62.0" y="184.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">3</text><line x1="66.0" y1="220.0" x2="74.0" y2="220.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="62.0" y="224.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">4</text><line x1="66.0" y1="260.0" x2="74.0" y2="260.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="62.0" y="264.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">5</text><line x1="66.0" y1="300.0" x2="74.0" y2="300.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="62.0" y="304.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">6</text><line x1="66.0" y1="340.0" x2="74.0" y2="340.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="62.0" y="344.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">7</text><line x1="66.0" y1="380.0" x2="74.0" y2="380.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="62.0" y="384.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">8</text><text x="150.0" y="34.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">Z<tspan baseline-shift="sub" style="font-size:9px">1</tspan> = 150 Ω, T<tspan baseline-shift="sub" style="font-size:9px">1</tspan> = 1 μs</text><text x="310.0" y="34.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">Z<tspan baseline-shift="sub" style="font-size:9px">2</tspan> = 300 Ω, T<tspan baseline-shift="sub" style="font-size:9px">2</tspan> = 2.5 μs</text><text x="470.0" y="34.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">Z<tspan baseline-shift="sub" style="font-size:9px">3</tspan> = 150 Ω, T<tspan baseline-shift="sub" style="font-size:9px">3</tspan> = 2 μs</text><line x1="70.0" y1="60.0" x2="230.0" y2="100.0" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="152.9" y="70.4" text-anchor="start" fill="var(--accent)" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">V<tspan baseline-shift="sub" style="font-size:9px">1</tspan><tspan baseline-shift="super" style="font-size:9px">+</tspan> = 40</text><line x1="230.0" y1="100.0" x2="70.0" y2="140.0" stroke="var(--accent2)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="147.1" y="110.4" text-anchor="end" fill="var(--accent2)" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">Γ<tspan baseline-shift="sub" style="font-size:9px">12</tspan>V<tspan baseline-shift="sub" style="font-size:9px">1</tspan><tspan baseline-shift="super" style="font-size:9px">+</tspan> = 13.33</text><line x1="70.0" y1="140.0" x2="230.0" y2="180.0" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#ahs)" stroke-linecap="round"/><text x="192.9" y="160.4" text-anchor="start" fill="var(--muted)" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">&#8722;4.444</text><line x1="230.0" y1="100.0" x2="390.0" y2="200.0" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="308.4" y="136.8" text-anchor="start" fill="var(--accent)" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">τ<tspan baseline-shift="sub" style="font-size:9px">12</tspan>V<tspan baseline-shift="sub" style="font-size:9px">1</tspan><tspan baseline-shift="super" style="font-size:9px">+</tspan> = 53.33</text><line x1="390.0" y1="200.0" x2="230.0" y2="300.0" stroke="var(--accent2)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="303.6" y="241.8" text-anchor="end" fill="var(--accent2)" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">Γ<tspan baseline-shift="sub" style="font-size:9px">23</tspan>τ<tspan baseline-shift="sub" style="font-size:9px">12</tspan>V<tspan baseline-shift="sub" style="font-size:9px">1</tspan><tspan baseline-shift="super" style="font-size:9px">+</tspan> = &#8722;17.78</text><line x1="230.0" y1="300.0" x2="70.0" y2="340.0" stroke="var(--hi)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="147.1" y="310.4" text-anchor="end" fill="var(--hi)" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">echo = &#8722;11.85</text><line x1="230.0" y1="300.0" x2="390.0" y2="380.0" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#ahs)" stroke-linecap="round"/><text x="331.4" y="339.3" text-anchor="start" fill="var(--muted)" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">5.926</text><line x1="390.0" y1="200.0" x2="550.0" y2="280.0" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="475.4" y="231.3" text-anchor="start" fill="var(--accent)" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">τ<tspan baseline-shift="sub" style="font-size:9px">23</tspan>τ<tspan baseline-shift="sub" style="font-size:9px">12</tspan>V<tspan baseline-shift="sub" style="font-size:9px">1</tspan><tspan baseline-shift="super" style="font-size:9px">+</tspan> = 35.56</text><line x1="550.0" y1="280.0" x2="390.0" y2="360.0" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#ahs)" stroke-linecap="round"/><text x="456.6" y="315.3" text-anchor="end" fill="var(--muted)" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">&#8722;11.85</text><circle cx="70.0" cy="140.0" r="4.5" fill="var(--hi)" stroke="none" stroke-width="1.5"/><text x="62.0" y="144.0" text-anchor="end" fill="var(--hi)" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">V(0) = 8.889</text><circle cx="70.0" cy="340.0" r="4.5" fill="var(--hi)" stroke="none" stroke-width="1.5"/><text x="62.0" y="344.0" text-anchor="end" fill="var(--hi)" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">t = 7</text><circle cx="550.0" cy="280.0" r="4.5" fill="var(--hi)" stroke="none" stroke-width="1.5"/><text x="558.0" y="274.0" text-anchor="start" fill="var(--hi)" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">V(load) = 23.7</text><text x="558.0" y="290.0" text-anchor="start" fill="var(--hi)" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">at t = 5.5</text></svg>
<figcaption><strong>The paths the question asks about (seed 5734), voltages in V.</strong> Every section is drawn the same width, so its segments slope according to its own delay. A wave reaching a junction splits: ×Γ back, ×τ on. The red segment is the echo of junction 2 in part (c); the red dots are the readings of parts (c)–(e). Dashed grey segments are the next offspring (re-reflections), which none of the parts needs; the rest of the lattice is left out.</figcaption>
</figure>

**Time.** The pulse crosses section 1 ($T_1$) and section 2 ($T_2$), turns back at junction 2, and crosses both again:

$$
t = 2(T_1+T_2) = 2(1+2.5) = 7\ \mu\mathrm{s}.
$$

**Height.** Multiply the launched pulse by every coefficient on the path. Out through junction 1 ($\tau_{12}$), back at junction 2 ($\Gamma_{23}$), and through junction 1 again, now **from section 2** ($\tau_{21}$):

$$
\begin{gathered}
\tau_{21} = 1+\Gamma_{21} = 1-\Gamma_{12} = \frac23,\\[6pt]
\text{echo} = V_1^+\,\tau_{12}\,\Gamma_{23}\,\tau_{21} = 40\times\frac43\times\Big(-\frac13\Big)\times\frac23 = -11.85\ \mathrm{V}.
\end{gathered}
$$

In steps: $53.33\ \mathrm{V}$ enters section 2, $-17.78\ \mathrm{V}$ comes back from junction 2, and $-11.85\ \mathrm{V}$ gets through to section 1. No other path has the length $2(T_1+T_2)$: echoes trapped in section 1 come back at even multiples of $T_1$ (2, 4, 6, 8 μs), and anything from the load needs $11\ \mu\mathrm{s}$.

The question asks for the wave on section 1 *before* it reaches the generator, so do not multiply by $1+\Gamma_g$ here.

**$t = 7\ \mu\mathrm{s}$, echo $= -11.85\ \mathrm{V}$.**

### (d) The first pulse at the load

**Time.** All three sections once: $T_1+T_2+T_3 = 1+2.5+2 = 5.5\ \mu\mathrm{s}$.

**Height.** Through junction 1 ($\tau_{12} = \tfrac43$) and junction 2 ($\tau_{23} = 1+\Gamma_{23} = \tfrac23$), so the pulse arriving on section 3 is $40\times\tfrac43\times\tfrac23 = 35.56\ \mathrm{V}$. At the load it appears together with its own reflection ([[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#4-impulse-response-and-the-bounce-diagram|Lecture 28 §4]], step 5). The load sees section 3:

$$
\begin{gathered}
\Gamma_L = \frac{R_L-Z_3}{R_L+Z_3} = \frac{75-150}{75+150} = -\frac13,\\[6pt]
V_{\text{load}} = V_1^+\,\tau_{12}\,\tau_{23}\,(1+\Gamma_L) = 35.56\times\frac23 = 23.70\ \mathrm{V}.
\end{gathered}
$$

**$t = 5.5\ \mu\mathrm{s}$, $V_{\text{load}} = 23.70\ \mathrm{V}$.**

### (e) The generator end at the first echo

The first echo is the reflection at junction 1: $\Gamma_{12}V_1^+ = \tfrac13\times40 = 13.33\ \mathrm{V}$, back at $z = 0$ after $2T_1 = 2\ \mu\mathrm{s}$. The generator is not matched:

$$
\Gamma_g = \frac{R_g-Z_1}{R_g+Z_1} = \frac{75-150}{75+150} = -\frac13 .
$$

So the generator end shows the arriving echo plus its own re-reflection, which leaves at the same instant:

$$
V(0) = \Gamma_{12}V_1^+(1+\Gamma_g) = 13.33\times\frac23 = 8.889\ \mathrm{V}.
$$

(The re-reflected $-4.444\ \mathrm{V}$ is the dashed grey wave in the figure.)

**$V(0) = 8.889\ \mathrm{V}$.**

### (f) Current transmission at junction 1

Each wave's current is its voltage over its **own** line's impedance. Incident: $I_i = V_i/Z_1$. Transmitted (still travelling toward $+z$): $I_t = V_t/Z_2 = \tau_{12}V_i/Z_2$. So

$$
\frac{I_t}{I_i} = \tau_{12}\frac{Z_1}{Z_2} = \frac{2Z_2}{Z_1+Z_2}\cdot\frac{Z_1}{Z_2} = \frac{2Z_1}{Z_1+Z_2} = 1-\Gamma_{12} = \frac23 .
$$

Check with KCL at the junction: the incident current plus the reflected wave's current, $V_i/Z_1 - \Gamma_{12}V_i/Z_1 = (1-\Gamma_{12})V_i/Z_1$, is what flows into section 2. The same.

- $-\Gamma_{12}$: the current **reflection** coefficient (the wave sent back). Wrong.
- $1-\Gamma_{12} = 2Z_1/(Z_1+Z_2)$: **correct**.
- $-(1+\Gamma_{12})$: the minus sign belongs to backward waves; the transmitted wave travels toward $+z$. Wrong.
- $1+\Gamma_{12}$: the **voltage** transmission coefficient. It ignores that the two currents are divided by different impedances. Wrong.

**$1-\Gamma_{12} = \dfrac{2Z_1}{Z_1+Z_2}$ $(= 2/3$ here$)$.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\tau_g$ | $2/3 = 0.6667$ |
| (a) | $V_1^+$ | $40\ \mathrm{V}$ |
| (b) | $\Gamma_{12}$ | $1/3 = 0.3333$ |
| (b) | $\tau_{12}$ | $4/3 = 1.333$ |
| (b) | $\Gamma^I_{23}$ | $1/3 = 0.3333$ |
| (c) | arrival time of the junction-2 echo | $7\ \mu\mathrm{s}$ |
| (c) | echo on section 1 | $-11.85\ \mathrm{V}$ |
| (d) | first arrival at the load | $5.5\ \mu\mathrm{s}$ |
| (d) | $V_{\text{load}}$ | $23.70\ \mathrm{V}$ |
| (e) | $V(0)$ at $2\ \mu\mathrm{s}$ | $8.889\ \mathrm{V}$ |
| (f) | current transmission ratio | $1-\Gamma_{12} = 2Z_1/(Z_1+Z_2)$ |

## Traps

> [!trap] Where this question takes points
> - Injection with the wrong impedance. At $t = 0$ only $Z_1$ counts, not the load and not a combination of the sections.
> - Subscripts against the travel. On the way back through junction 1 the wave comes from section 2: use $\tau_{21} = 1-\Gamma_{12}$, not $\tau_{12}$.
> - Taking the load or $R_L$ as the "load" of junction 2. A junction sees the next section's $Z_0$, whatever is connected further on.
> - Current coefficients: reflection is $-\Gamma$, transmission is $1-\Gamma$, not $1+\Gamma$ and not $-(1+\Gamma)$.
> - At an end, forgetting the reflection that appears at the same moment: multiply by $1+\Gamma_L$ at the load and $1+\Gamma_g$ at the generator. But a "wave on section 1", as in (c), is the wave alone.
> - Times are sums of one-way delays along the path; an echo from junction 2 takes $2(T_1+T_2)$, not $2T_2$.

## How the variants differ

`server.py` draws:

- $Z_1$, $Z_2$, $Z_3$ from 25, 50, 75, 100, 150, 300 Ω, with $Z_2 \ne Z_1$ and $Z_2 \ne Z_3$ (so both junctions reflect; $Z_1 = Z_3$ is allowed).
- $R_g = Z_1\times$ and $R_L = Z_3\times$ one of $1, 1, \tfrac12, 2, 3, \tfrac13$ (whole ohms only). The factor 1 is listed twice, so a matched end is the most common single case.
- $(T_1, T_2)$ from eight pairs chosen so that nothing else reaches the generator at $2(T_1+T_2)$; $T_3$ from 0.5, 1, 2 μs.
- The source height from 10, 20, 30, 60, 120 V.
- The four options of (f) are shuffled.

What changes in the method:

- $Z_2 \gt Z_1$ (as here): $\Gamma_{12} \gt 0$, $\tau_{12} \gt 1$. $Z_2 \lt Z_1$: the junction-1 echo is negative and $\tau_{12} \lt 1$.
- $R_g = Z_1$: $\Gamma_g = 0$ and part (e) is just $\Gamma_{12}V_1^+$, the echo is absorbed. $R_L = Z_3$: $\Gamma_L = 0$ and $V_{\text{load}}$ is the arriving pulse itself.
- The sign of the junction-2 echo is the sign of $\Gamma_{23}$, since $\tau_{12}$, $\tau_{21}$ are always positive.

## Related

- [[4-transmission-lines/30-multi-line-circuits#1-a-junction-between-two-lines|Lecture 30 §1: a junction between two lines]] (both directions, current coefficients)
- [[4-transmission-lines/30-multi-line-circuits#2-a-bounce-diagram-across-two-lines|Lecture 30 §2: a bounce diagram across lines]], including the slides' three-section example
- [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#3-the-generator-injection-and-reflection|Lecture 28 §3: injection and generator reflection]]
- Concepts: [[concepts/bounce-diagram|Bounce diagram]], [[concepts/reflection-and-transmission|Reflection and transmission]]
- Worked problem: [[problems/echoes-trapped-on-the-second-line|Echoes trapped on the second line]]
- Practice: [[practice/30-multi-line-circuits#308-three-sections-and-the-first-echoes|30.8 Three sections and the first echoes]], [[practice/30-multi-line-circuits#301-coefficients-both-ways|30.1 Coefficients both ways]]
- Past papers: [[exams/e3-fa23#3-three-line-sections-in-cascade-12-points|FA23 Exam 3 #3]], [[exams/e3-sp19#4-two-lines-in-cascade-25-points|SP19 Exam 3 #4]]
- [[0-toolkit/09-lectures-21-30-summary#8-bounce-diagrams-lectures-2830|Lectures 21–30 summary §8: bounce diagrams]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
