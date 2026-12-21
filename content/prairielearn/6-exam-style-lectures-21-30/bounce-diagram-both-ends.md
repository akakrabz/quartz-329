---
title: "Voltage and current bounce diagrams, and the voltage at both ends"
description: "Worked variant (seed 6616) of the PrairieLearn question `bounce-diagram-both-ends`: a step source on a resistively terminated line — the three coefficients, the voltage and current waves, the staircases at both ends, the load-end plot and the DC limit."
tags: [prairielearn, worked-variant, transmission-lines, exam-3]
aliases: ["bounce-diagram-both-ends"]
---

This is the PrairieLearn question `transmission-lines/bounce-diagram-both-ends`. It appears in **Practice 8 · Exam-style problems, Lectures 21–30** and in the "bounce diagrams and cascades" pool of **Practice Exam 2 · Practice exam, Lectures 21–30**, and again in **Practice 9 · Final review** and the "Lectures 21–30" pool of **Practice Exam 3 · Final practice exam**. It uses [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams|Lecture 28]] (coefficients, bounce diagram, DC limit) and [[4-transmission-lines/29-bounce-diagram-examples|Lecture 29]] (reading a diagram at one point). This page solves one variant, seed 6616. The variants on [pl.vops.ch](https://pl.vops.ch) have other resistors, voltages, lengths and speeds. The signs of $\Gamma_L$ and $\Gamma_g$ change from variant to variant, and with them the shape of the staircases.

## The variant (seed 6616)

A source with open-circuit voltage $V_g(t) = 180\,u(t)\ \mathrm{V}$ and internal resistance $R_g = 200\ \Omega$ drives a lossless line at $z = 0$. The line has $Z_0 = 100\ \Omega$, length $\ell = 100\ \mathrm{m}$ and wave speed $v = 2\times10^{8}\ \mathrm{m/s}$. A resistor $R_L = 20\ \Omega$ terminates it at $z = \ell$. There is no voltage or current on the line before $t = 0$.

<figure class="ece-fig">
<svg viewBox="0 0 420 92" width="420" style="max-width:100%" role="img" aria-label="Generator at z = 0, line of length l, load at z = l"><g fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="30" cy="50" r="13"/><path d="M30 37V18h12l4-6 8 12 8-12 8 12 4-6h16M30 63v19h60M90 18h240M90 82h240M330 18v20M330 62v20"/><rect x="322" y="38" width="16" height="24"/></g><g fill="currentColor" font-size="12"><text x="24" y="54">+</text><text x="44" y="10">Rg</text><text x="0" y="54">Vg</text><text x="190" y="12">upper conductor, I along +z</text><text x="196" y="52">Z0, v</text><text x="345" y="54">RL</text><text x="84" y="92">z = 0</text><text x="316" y="92">z = l</text></g></svg>
<figcaption>The circuit as the question draws it: generator (V<sub>g</sub>, R<sub>g</sub>) at z = 0, line (Z<sub>0</sub>, v) of length ℓ, load R<sub>L</sub> at z = ℓ.</figcaption>
</figure>

$V(z,t)$ is the voltage of the upper conductor relative to the lower one, and $I(z,t)$ is the current along $+z$ in the upper conductor. $T = \ell/v$ is the one-way delay.

**(a)** Find the injection coefficient $\tau_g$ (launched voltage over source voltage) and the voltage reflection coefficients at the load and at the generator: $\tau_g$, $\Gamma_L$, $\Gamma_g$ (no units).

**(b)** Number the waves on the bounce diagram in the order they appear: $V_1^+$ is launched at $t = 0$, $V_1^-$ is its reflection at the load, $V_2^+$ the reflection of $V_1^-$ at the generator. Find the voltages of the second and third waves, $V_1^-$ and $V_2^+$ (V), and the *currents* carried by the first and second waves, $I_1^+$ and $I_1^-$ (mA, signed, with $I$ positive along $+z$).

**(c)** Find the voltage at the source end during $0 \lt t \lt 1\ \mu\mathrm{s}$ and during $1 \lt t \lt 2\ \mu\mathrm{s}$, and the voltage at the load end during $0.5 \lt t \lt 1.5\ \mu\mathrm{s}$ and during $1.5 \lt t \lt 2.5\ \mu\mathrm{s}$ (all in V).

**(d)** Which plot shows the voltage at the **load** end, $V(\ell,t)$? The dashed line marks the level $V_1^+$ of the first launched wave; all four plots use the same vertical scale.

<figure class="ece-fig">
<svg viewBox="0 0 764 352" width="764" style="max-width:100%;font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif" role="img" aria-label="the four answer plots"><text x="4" y="14" fill="currentColor" style="font-size:14px;font-weight:600">(a)</text><g transform="translate(0 20)"><g fill="none" stroke="currentColor"><path stroke-width="1" d="M50 12V124M50 120.0H362"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M111.2 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M172.4 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M233.6 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M294.8 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M356.0 16V120"/><path stroke-width="1" stroke-dasharray="7 4" d="M46 76.2H356"/><path stroke-width="2.4" d="M50.0 120.0V76.2H172.4V115.1H294.8V106.5H356.0"/></g><g fill="currentColor" font-size="11"><text x="43" y="80.2" text-anchor="end">V1+</text><text x="43" y="124.0" text-anchor="end">0</text><text x="50.0" y="136" text-anchor="middle">0</text><text x="111.2" y="136" text-anchor="middle">0.5</text><text x="172.4" y="136" text-anchor="middle">1</text><text x="233.6" y="136" text-anchor="middle">1.5</text><text x="294.8" y="136" text-anchor="middle">2</text><text x="356.0" y="136" text-anchor="middle">2.5</text><text x="356" y="148" text-anchor="end">t (&#956;s)</text><text x="56" y="12">V(l, t)</text></g></g><text x="398" y="14" fill="currentColor" style="font-size:14px;font-weight:600">(b)</text><g transform="translate(394 20)"><g fill="none" stroke="currentColor"><path stroke-width="1" d="M50 12V124M50 120.0H362"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M111.2 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M172.4 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M233.6 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M294.8 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M356.0 16V120"/><path stroke-width="1" stroke-dasharray="7 4" d="M46 76.2H356"/><path stroke-width="2.4" d="M50.0 120.0V120.0H111.2V76.2H233.6V115.1H356.0"/></g><g fill="currentColor" font-size="11"><text x="43" y="80.2" text-anchor="end">V1+</text><text x="43" y="124.0" text-anchor="end">0</text><text x="50.0" y="136" text-anchor="middle">0</text><text x="111.2" y="136" text-anchor="middle">0.5</text><text x="172.4" y="136" text-anchor="middle">1</text><text x="233.6" y="136" text-anchor="middle">1.5</text><text x="294.8" y="136" text-anchor="middle">2</text><text x="356.0" y="136" text-anchor="middle">2.5</text><text x="356" y="148" text-anchor="end">t (&#956;s)</text><text x="56" y="12">V(l, t)</text></g></g><text x="4" y="196" fill="currentColor" style="font-size:14px;font-weight:600">(c)</text><g transform="translate(0 202)"><g fill="none" stroke="currentColor"><path stroke-width="1" d="M50 12V124M50 120.0H362"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M111.2 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M172.4 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M233.6 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M294.8 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M356.0 16V120"/><path stroke-width="1" stroke-dasharray="7 4" d="M46 76.2H356"/><path stroke-width="2.4" d="M50.0 120.0V120.0H111.2V46.9H233.6V30.7H356.0"/></g><g fill="currentColor" font-size="11"><text x="43" y="80.2" text-anchor="end">V1+</text><text x="43" y="124.0" text-anchor="end">0</text><text x="50.0" y="136" text-anchor="middle">0</text><text x="111.2" y="136" text-anchor="middle">0.5</text><text x="172.4" y="136" text-anchor="middle">1</text><text x="233.6" y="136" text-anchor="middle">1.5</text><text x="294.8" y="136" text-anchor="middle">2</text><text x="356.0" y="136" text-anchor="middle">2.5</text><text x="356" y="148" text-anchor="end">t (&#956;s)</text><text x="56" y="12">V(l, t)</text></g></g><text x="398" y="196" fill="currentColor" style="font-size:14px;font-weight:600">(d)</text><g transform="translate(394 202)"><g fill="none" stroke="currentColor"><path stroke-width="1" d="M50 12V124M50 120.0H362"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M111.2 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M172.4 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M233.6 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M294.8 16V120"/><path stroke-width="0.6" stroke-dasharray="2 3" d="M356.0 16V120"/><path stroke-width="1" stroke-dasharray="7 4" d="M46 76.2H356"/><path stroke-width="2.4" d="M50.0 120.0V120.0H111.2V105.4H233.6V108.6H356.0"/></g><g fill="currentColor" font-size="11"><text x="43" y="80.2" text-anchor="end">V1+</text><text x="43" y="124.0" text-anchor="end">0</text><text x="50.0" y="136" text-anchor="middle">0</text><text x="111.2" y="136" text-anchor="middle">0.5</text><text x="172.4" y="136" text-anchor="middle">1</text><text x="233.6" y="136" text-anchor="middle">1.5</text><text x="294.8" y="136" text-anchor="middle">2</text><text x="356.0" y="136" text-anchor="middle">2.5</text><text x="356" y="148" text-anchor="end">t (&#956;s)</text><text x="56" y="12">V(l, t)</text></g></g></svg>
<figcaption>The four plots of part (d), in the order of this variant's render. The dashed line is the level V<sub>1</sub><sup>+</sup>; the time axis is in μs. PrairieLearn may show them in another order.</figcaption>
</figure>

**(e)** Find the voltage (V) and the current (mA) on the line a long time after the switch-on.

Try it on paper first: draw the voltage diagram up to $5T$ before you read on.

## The plan

> [!recipe] Route
> 1. Coefficients from the resistors: $\tau_g = Z_0/(R_g+Z_0)$, $\Gamma = (R-Z_0)/(R+Z_0)$ at each end, and $T = \ell/v$.
> 2. Waves in order: $V_1^+ = \tau_gV_0$, then multiply by $\Gamma_L$ at the load and by $\Gamma_g$ at the generator.
> 3. Currents: forward waves carry $+V/Z_0$, backward waves $-V/Z_0$.
> 4. End voltages: add every wave that has reached that end, each together with its own reflection. The source end steps at $0, 2T, 4T$; the load end at $T, 3T, 5T$.
> 5. Check against the DC circuit: the staircases must head for $V_0R_L/(R_g+R_L)$.

## Solution

<figure class="ece-fig">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 400" width="700" height="400" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:14px"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><text x="183.0" y="18.0" text-anchor="middle" fill="currentColor" style="font-size:13px;font-weight:600;">Voltage diagram (V)</text><line x1="78.0" y1="64.0" x2="314.0" y2="64.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah)" stroke-linecap="round"/><text x="320.0" y="68.0" text-anchor="start" fill="currentColor" style="font-size:13px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">z</text><line x1="78.0" y1="64.0" x2="78.0" y2="372.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah)" stroke-linecap="round"/><text x="78.0" y="386.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">t (μs)</text><text x="78.0" y="56.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">0</text><line x1="288.0" y1="64.0" x2="288.0" y2="354.0" stroke="currentColor" stroke-width="1.0" stroke-dasharray="3 3" opacity="0.6" stroke-linecap="round"/><text x="288.0" y="56.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">ℓ</text><line x1="74.0" y1="64.0" x2="82.0" y2="64.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="70.0" y="68.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">0</text><line x1="74.0" y1="122.0" x2="82.0" y2="122.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="70.0" y="126.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">0.5</text><line x1="74.0" y1="180.0" x2="82.0" y2="180.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="70.0" y="184.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">1</text><line x1="74.0" y1="238.0" x2="82.0" y2="238.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="70.0" y="242.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">1.5</text><line x1="74.0" y1="296.0" x2="82.0" y2="296.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="70.0" y="300.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">2</text><line x1="74.0" y1="354.0" x2="82.0" y2="354.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="70.0" y="358.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">2.5</text><text x="80.0" y="38.0" text-anchor="start" fill="var(--muted)" style="font-size:11px;">Γ<tspan baseline-shift="sub" style="font-size:9px">g</tspan> = 1/3</text><text x="286.0" y="38.0" text-anchor="end" fill="var(--muted)" style="font-size:11px;">Γ<tspan baseline-shift="sub" style="font-size:9px">L</tspan> = &#8722;2/3</text><line x1="78.0" y1="64.0" x2="288.0" y2="122.0" stroke="var(--accent)" stroke-width="2.3" marker-end="url(#ahs)" stroke-linecap="round"/><text x="186.2" y="83.4" text-anchor="start" fill="var(--accent)" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">V<tspan baseline-shift="sub" style="font-size:9px">1</tspan><tspan baseline-shift="super" style="font-size:9px">+</tspan> = 60</text><line x1="288.0" y1="122.0" x2="78.0" y2="180.0" stroke="var(--accent2)" stroke-width="2.3" marker-end="url(#ahs)" stroke-linecap="round"/><text x="179.8" y="141.4" text-anchor="end" fill="var(--accent2)" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">V<tspan baseline-shift="sub" style="font-size:9px">1</tspan><tspan baseline-shift="super" style="font-size:9px">−</tspan> = &#8722;40</text><line x1="78.0" y1="180.0" x2="288.0" y2="238.0" stroke="var(--accent)" stroke-width="2.3" marker-end="url(#ahs)" stroke-linecap="round"/><text x="186.2" y="199.4" text-anchor="start" fill="var(--accent)" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">V<tspan baseline-shift="sub" style="font-size:9px">2</tspan><tspan baseline-shift="super" style="font-size:9px">+</tspan> = &#8722;13.33</text><line x1="288.0" y1="238.0" x2="78.0" y2="296.0" stroke="var(--accent2)" stroke-width="2.3" marker-end="url(#ahs)" stroke-linecap="round"/><text x="179.8" y="257.4" text-anchor="end" fill="var(--accent2)" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">V<tspan baseline-shift="sub" style="font-size:9px">2</tspan><tspan baseline-shift="super" style="font-size:9px">−</tspan> = 8.889</text><line x1="78.0" y1="296.0" x2="288.0" y2="354.0" stroke="var(--accent)" stroke-width="2.3" marker-end="url(#ahs)" stroke-linecap="round"/><text x="186.2" y="315.4" text-anchor="start" fill="var(--accent)" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">V<tspan baseline-shift="sub" style="font-size:9px">3</tspan><tspan baseline-shift="super" style="font-size:9px">+</tspan> = 2.963</text><text x="535.0" y="18.0" text-anchor="middle" fill="currentColor" style="font-size:13px;font-weight:600;">Current diagram (mA)</text><line x1="430.0" y1="64.0" x2="666.0" y2="64.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah)" stroke-linecap="round"/><text x="672.0" y="68.0" text-anchor="start" fill="currentColor" style="font-size:13px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">z</text><line x1="430.0" y1="64.0" x2="430.0" y2="372.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah)" stroke-linecap="round"/><text x="430.0" y="386.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">t (μs)</text><text x="430.0" y="56.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">0</text><line x1="640.0" y1="64.0" x2="640.0" y2="354.0" stroke="currentColor" stroke-width="1.0" stroke-dasharray="3 3" opacity="0.6" stroke-linecap="round"/><text x="640.0" y="56.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">ℓ</text><line x1="426.0" y1="64.0" x2="434.0" y2="64.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="422.0" y="68.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">0</text><line x1="426.0" y1="122.0" x2="434.0" y2="122.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="422.0" y="126.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">0.5</text><line x1="426.0" y1="180.0" x2="434.0" y2="180.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="422.0" y="184.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">1</text><line x1="426.0" y1="238.0" x2="434.0" y2="238.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="422.0" y="242.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">1.5</text><line x1="426.0" y1="296.0" x2="434.0" y2="296.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="422.0" y="300.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">2</text><line x1="426.0" y1="354.0" x2="434.0" y2="354.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="422.0" y="358.0" text-anchor="end" fill="var(--muted)" style="font-size:11.5px;">2.5</text><text x="432.0" y="38.0" text-anchor="start" fill="var(--muted)" style="font-size:11px;">×(−Γ<tspan baseline-shift="sub" style="font-size:9px">g</tspan>)</text><text x="638.0" y="38.0" text-anchor="end" fill="var(--muted)" style="font-size:11px;">×(−Γ<tspan baseline-shift="sub" style="font-size:9px">L</tspan>)</text><line x1="430.0" y1="64.0" x2="640.0" y2="122.0" stroke="var(--accent)" stroke-width="2.3" marker-end="url(#ahs)" stroke-linecap="round"/><text x="538.2" y="83.4" text-anchor="start" fill="var(--accent)" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">I<tspan baseline-shift="sub" style="font-size:9px">1</tspan><tspan baseline-shift="super" style="font-size:9px">+</tspan> = 600</text><line x1="640.0" y1="122.0" x2="430.0" y2="180.0" stroke="var(--accent2)" stroke-width="2.3" marker-end="url(#ahs)" stroke-linecap="round"/><text x="531.8" y="141.4" text-anchor="end" fill="var(--accent2)" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">I<tspan baseline-shift="sub" style="font-size:9px">1</tspan><tspan baseline-shift="super" style="font-size:9px">−</tspan> = 400</text><line x1="430.0" y1="180.0" x2="640.0" y2="238.0" stroke="var(--accent)" stroke-width="2.3" marker-end="url(#ahs)" stroke-linecap="round"/><text x="538.2" y="199.4" text-anchor="start" fill="var(--accent)" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">I<tspan baseline-shift="sub" style="font-size:9px">2</tspan><tspan baseline-shift="super" style="font-size:9px">+</tspan> = &#8722;133.3</text><line x1="640.0" y1="238.0" x2="430.0" y2="296.0" stroke="var(--accent2)" stroke-width="2.3" marker-end="url(#ahs)" stroke-linecap="round"/><text x="531.8" y="257.4" text-anchor="end" fill="var(--accent2)" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">I<tspan baseline-shift="sub" style="font-size:9px">2</tspan><tspan baseline-shift="super" style="font-size:9px">−</tspan> = &#8722;88.89</text><line x1="430.0" y1="296.0" x2="640.0" y2="354.0" stroke="var(--accent)" stroke-width="2.3" marker-end="url(#ahs)" stroke-linecap="round"/><text x="538.2" y="315.4" text-anchor="start" fill="var(--accent)" style="font-size:11.5px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">I<tspan baseline-shift="sub" style="font-size:9px">3</tspan><tspan baseline-shift="super" style="font-size:9px">+</tspan> = 29.63</text><line x1="32.0" y1="67.0" x2="32.0" y2="177.0" stroke="var(--hi)" stroke-width="2.4" stroke-linecap="round"/><text x="28.0" y="126.0" text-anchor="end" fill="var(--hi)" style="font-size:11.5px;">60</text><line x1="32.0" y1="183.0" x2="32.0" y2="293.0" stroke="var(--hi)" stroke-width="2.4" stroke-linecap="round"/><text x="28.0" y="242.0" text-anchor="end" fill="var(--hi)" style="font-size:11.5px;">6.667</text><line x1="32.0" y1="299.0" x2="32.0" y2="351.0" stroke="var(--hi)" stroke-width="2.4" stroke-linecap="round"/><text x="28.0" y="329.0" text-anchor="end" fill="var(--hi)" style="font-size:11.5px;">18.52</text><line x1="302.0" y1="125.0" x2="302.0" y2="235.0" stroke="var(--hi)" stroke-width="2.4" stroke-linecap="round"/><text x="307.0" y="184.0" text-anchor="start" fill="var(--hi)" style="font-size:11.5px;">20</text><line x1="302.0" y1="241.0" x2="302.0" y2="351.0" stroke="var(--hi)" stroke-width="2.4" stroke-linecap="round"/><text x="307.0" y="300.0" text-anchor="start" fill="var(--hi)" style="font-size:11.5px;">15.56</text><text x="28.0" y="384.0" text-anchor="middle" fill="var(--hi)" style="font-size:11.5px;">V(0, t)</text><text x="318.0" y="384.0" text-anchor="middle" fill="var(--hi)" style="font-size:11.5px;">V(ℓ, t)</text></svg>
<figcaption><strong>Bounce diagrams for seed 6616.</strong> Left, voltage weights: ×Γ<sub>L</sub> = &#8722;2/3 at the load, ×Γ<sub>g</sub> = 1/3 at the generator. Right, the same waves as currents: forward waves carry V/Z<sub>0</sub>, backward waves −V/Z<sub>0</sub>. The red bars are the end voltages: at each end the arriving wave and its reflection appear together, so the level changes only at 0, 2T, 4T (source) and T, 3T (load). T = 0.5 μs.</figcaption>
</figure>

### (a) The three coefficients

At $t = 0$ no echo has come back, so the generator sees the line as a resistor $Z_0$ ([[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#3-the-generator-injection-and-reflection|Lecture 28 §3]]). The launched voltage is a voltage divider:

$$
\tau_g = \frac{Z_0}{R_g+Z_0} = \frac{100}{200+100} = \frac13 .
$$

Each end reflects with its own resistance in place of $R$ ([[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#2-the-load-reflection-coefficient|Lecture 28 §2]]):

$$
\begin{gathered}
\Gamma_L = \frac{R_L-Z_0}{R_L+Z_0} = \frac{20-100}{20+100} = -\frac23,\\[6pt]
\Gamma_g = \frac{R_g-Z_0}{R_g+Z_0} = \frac{200-100}{200+100} = \frac13 .
\end{gathered}
$$

$R_L \lt Z_0$, so $\Gamma_L$ is negative: the load echo is inverted. The source voltage plays no part in $\Gamma_g$. The one-way delay is $T = \ell/v = 100/(2\times10^8) = 0.5\ \mu\mathrm{s}$.

**$\tau_g = 1/3 = 0.3333$, $\Gamma_L = -2/3 = -0.6667$, $\Gamma_g = 1/3 = 0.3333$.**

### (b) Wave voltages and currents

The first wave is the launched one: $V_1^+ = \tau_gV_0 = \tfrac13\times180 = 60\ \mathrm{V}$. Each reflection multiplies by the coefficient of the end where it happens:

$$
\begin{gathered}
V_1^- = \Gamma_LV_1^+ = -\tfrac23\times60 = -40\ \mathrm{V},\\[4pt]
V_2^+ = \Gamma_gV_1^- = \tfrac13\times(-40) = -13.33\ \mathrm{V}.
\end{gathered}
$$

For the current, the direction of travel matters ([[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#1-the-circuit-and-the-conventions|Lecture 28 §1]]): a wave toward $+z$ carries $I = +V/Z_0$, a wave toward $-z$ carries $I = -V/Z_0$.

$$
\begin{gathered}
I_1^+ = \frac{V_1^+}{Z_0} = \frac{60}{100} = 0.6\ \mathrm{A} = 600\ \mathrm{mA},\\[4pt]
I_1^- = -\frac{V_1^-}{Z_0} = -\frac{-40}{100} = 0.4\ \mathrm{A} = 400\ \mathrm{mA}.
\end{gathered}
$$

The voltage echo is negative but its current is positive: the reflected current adds to the incident current. So the current diagram multiplies by $-\Gamma_L = +\tfrac23$ at the load and $-\Gamma_g = -\tfrac13$ at the generator (right half of the figure).

**$V_1^- = -40\ \mathrm{V}$, $V_2^+ = -13.33\ \mathrm{V}$, $I_1^+ = 600\ \mathrm{mA}$, $I_1^- = 400\ \mathrm{mA}$.**

### (c) The voltage at both ends

At an end, a wave and its reflection appear at the same instant, so the end voltage jumps by both at once ([[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#4-impulse-response-and-the-bounce-diagram|Lecture 28 §4]], recipe step 5). With a step source each wave stays on once it has passed, so the voltage is the running sum of the waves.

**Source end.** $0 \lt t \lt 1\ \mu\mathrm{s}$ is $0 \lt t \lt 2T$: only $V_1^+$ has passed.

$$
V(0,t) = V_1^+ = 60\ \mathrm{V}.
$$

At $t = 2T = 1\ \mu\mathrm{s}$ the echo $V_1^-$ arrives and launches $V_2^+$ at the same moment. For $1 \lt t \lt 2\ \mu\mathrm{s}$ ($2T$ to $4T$):

$$
V(0,t) = V_1^+ + V_1^- + V_2^+ = 60 - 40 - 13.33 = 6.667\ \mathrm{V}.
$$

**Load end.** Nothing arrives before $T = 0.5\ \mu\mathrm{s}$. For $0.5 \lt t \lt 1.5\ \mu\mathrm{s}$ ($T$ to $3T$) the first wave and its reflection are both there:

$$
V(\ell,t) = V_1^+ + V_1^- = V_1^+(1+\Gamma_L) = 60 - 40 = 20\ \mathrm{V}.
$$

For $1.5 \lt t \lt 2.5\ \mu\mathrm{s}$ ($3T$ to $5T$), $V_2^+$ arrives with its reflection $V_2^- = \Gamma_LV_2^+ = -\tfrac23\times(-13.33) = 8.889\ \mathrm{V}$:

$$
V(\ell,t) = 20 + V_2^+(1+\Gamma_L) = 20 - 13.33 + 8.889 = 15.56\ \mathrm{V}.
$$

Check: at the load $V/I$ must equal $R_L$. On $T$ to $3T$ the current is $I_1^+ + I_1^- = 1\ \mathrm{A}$, and $20\ \mathrm{V}/1\ \mathrm{A} = 20\ \Omega = R_L$.

**$V(0,t) = 60\ \mathrm{V}$, then $6.667\ \mathrm{V}$; $V(\ell,t) = 20\ \mathrm{V}$, then $15.56\ \mathrm{V}$.**

### (d) The load-end plot

Part (c) already gives the record: $0$ until $0.5\ \mu\mathrm{s}$, then $20\ \mathrm{V}$ (a third of $V_1^+ = 60\ \mathrm{V}$), then $15.56\ \mathrm{V}$ from $1.5\ \mu\mathrm{s}$. Compare each plot with it:

- **(a)** starts at $t = 0$ at the level $V_1^+$, drops at $1\ \mu\mathrm{s}$, rises at $2\ \mu\mathrm{s}$ (levels 60, 6.667, 18.52 V). That is the **source** end, which steps at $0, 2T, 4T$. Wrong.
- **(b)** has the right timing but jumps to $V_1^+$ at $0.5\ \mu\mathrm{s}$ and to $6.667\ \mathrm{V}$ at $1.5\ \mu\mathrm{s}$. It counts only the arriving waves and forgets that the reflection is there at the same instant. Wrong.
- **(c)** rises above $V_1^+$ (100 V, then 122.2 V). It uses $\Gamma_L = +\tfrac23$, the wrong sign: a load smaller than $Z_0$ reflects a negative wave. Wrong.
- **(d)** zero until $T$, a small step to a third of $V_1^+$, then a slightly lower level from $3T$. **Correct.**

PrairieLearn may list the plots in another order; recognise the right one by its first step: at $t = T$, of height $V_1^+(1+\Gamma_L)$.

**The plot that is zero until $0.5\ \mu\mathrm{s}$ and then steps to $V_1^+/3 = 20\ \mathrm{V}$ ((d) in this render).**

### (e) The steady state

Long after the switch-on nothing changes any more. At DC the line is just two wires, and the circuit is a divider ([[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#5-step-inputs-and-the-dc-limit|Lecture 28 §5]]):

$$
\begin{gathered}
V(t\to\infty) = V_0\,\frac{R_L}{R_g+R_L} = 180\times\frac{20}{220} = 16.36\ \mathrm{V},\\[6pt]
I(t\to\infty) = \frac{V_0}{R_g+R_L} = \frac{180}{220}\ \mathrm{A} = 818.2\ \mathrm{mA}.
\end{gathered}
$$

The staircases agree. The load went $20$, $15.56$, and next $16.54\ \mathrm{V}$: it swings around $16.36\ \mathrm{V}$ because $\Gamma_L\Gamma_g = -\tfrac29$ is negative, and each swing is $\tfrac29$ of the one before. The source end goes $60$, $6.667$, $18.52\ \mathrm{V}$ toward the same value.

**$V(t\to\infty) = 16.36\ \mathrm{V}$, $I(t\to\infty) = 818.2\ \mathrm{mA}$.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\tau_g$ | $1/3 = 0.3333$ |
| (a) | $\Gamma_L$ | $-2/3 = -0.6667$ |
| (a) | $\Gamma_g$ | $1/3 = 0.3333$ |
| (b) | $V_1^-$ | $-40\ \mathrm{V}$ |
| (b) | $V_2^+$ | $-13.33\ \mathrm{V}$ |
| (b) | $I_1^+$ | $600\ \mathrm{mA}$ |
| (b) | $I_1^-$ | $400\ \mathrm{mA}$ |
| (c) | $V(0,t)$, $0 \lt t \lt 1\ \mu\mathrm{s}$ | $60\ \mathrm{V}$ |
| (c) | $V(0,t)$, $1 \lt t \lt 2\ \mu\mathrm{s}$ | $6.667\ \mathrm{V}$ |
| (c) | $V(\ell,t)$, $0.5 \lt t \lt 1.5\ \mu\mathrm{s}$ | $20\ \mathrm{V}$ |
| (c) | $V(\ell,t)$, $1.5 \lt t \lt 2.5\ \mu\mathrm{s}$ | $15.56\ \mathrm{V}$ |
| (d) | load-end plot | zero until $T$, then $V_1^+(1+\Gamma_L) = 20\ \mathrm{V}$, then $15.56\ \mathrm{V}$ |
| (e) | $V(t\to\infty)$ | $16.36\ \mathrm{V}$ |
| (e) | $I(t\to\infty)$ | $818.2\ \mathrm{mA}$ |

## Traps

> [!trap] Where this question takes points
> - Putting $V_0$ into $\Gamma_g$, or using Lecture 25's $\tau = 1+\Gamma$ for the injection. $\tau_g = Z_0/(R_g+Z_0)$ is a divider; here $\tau_g = (1-\Gamma_g)/2$.
> - The current of a backward wave is $-V/Z_0$. A negative voltage echo carries a positive current ($I_1^- = +400\ \mathrm{mA}$ here).
> - Adding only the arriving wave at an end. The reflection is there at the same instant: the first load level is $V_1^+(1+\Gamma_L)$, not $V_1^+$.
> - Mixing up the two ends' timing: the source end steps at $0, 2T, 4T$, the load end at $T, 3T, 5T$. A record that starts at $t = 0$ is the source end.
> - Flipping the sign of $\Gamma_L$: a load below $Z_0$ gives a negative echo, so the load never rises above $V_1^+$ here.
> - Not checking the late-time answer against the DC divider; it catches most slips in (b) and (c).

## How the variants differ

`server.py` draws:

- $Z_0$ from 50, 60, 75, 100, 150 Ω; $R_g/Z_0$ from $\tfrac13, \tfrac12, 2, 3, \tfrac14, 4, \tfrac35, \tfrac32, \tfrac23$ and $R_L/Z_0$ from $\tfrac13, \tfrac12, 2, 3, 5, \tfrac15, 4, \tfrac14$, keeping only whole-ohm resistors and $\lvert\Gamma_g\Gamma_L\rvert \le \tfrac12$. Neither end is ever matched.
- $V_1^+$ from 6, 12, 24, 30, 60, 120 V; the source is then $V_0 = V_1^+(1+R_g/Z_0)$, so the numbers come out round.
- Times in ns or μs ($T$ from 0.5 to 5), $v$ from $1$, $1.5$, $2$, $3\times10^8\ \mathrm{m/s}$, and the length in m or cm.
- The four plots (source-end record, arriving waves only, wrong sign of $\Gamma_L$, correct) are shuffled.

The method never changes. What changes is the shape of the answers:

- $R_L \gt Z_0$ gives $\Gamma_L \gt 0$: the first load level is above $V_1^+$, and the wrong-sign plot is the one below it.
- $\Gamma_L\Gamma_g \lt 0$ (as here): the staircases overshoot and undershoot the DC value. $\Gamma_L\Gamma_g \gt 0$: they climb or fall to it without crossing.
- $R_g \lt Z_0$ gives $\Gamma_g \lt 0$ and $\tau_g \gt \tfrac12$.
- With times in ns, read the interval limits of part (c) in ns as well; they are always $0$–$2T$, $2T$–$4T$, $T$–$3T$, $3T$–$5T$.

## Related

- [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#3-the-generator-injection-and-reflection|Lecture 28 §3: injection and generator reflection]] and [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#4-impulse-response-and-the-bounce-diagram|§4: reading the bounce diagram]]
- [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#5-step-inputs-and-the-dc-limit|Lecture 28 §5: step inputs and the DC limit]]
- [[4-transmission-lines/29-bounce-diagram-examples#3-example-2-a-step-at-the-midpoint|Lecture 29 §3: a step watched at one point]]
- Concepts: [[concepts/bounce-diagram|Bounce diagram]], [[concepts/characteristic-impedance|Characteristic impedance]]
- Practice: [[practice/28-bounce-diagrams#289-voltage-and-current-diagrams|28.9 Voltage and current diagrams]], [[practice/29-bounce-diagram-examples#296-both-ends-of-a-short-line|29.6 Both ends of a short line]]
- Past papers: [[exams/e3-sp18#3-voltage-and-current-bounce-diagrams-30-points|SP18 Exam 3 #3]], [[exams/e3-sp17#5-bounce-diagram-and-two-snapshots-20-points|SP17 Exam 3 #5]]
- [[0-toolkit/09-lectures-21-30-summary#8-bounce-diagrams-lectures-2830|Lectures 21–30 summary §8: bounce diagrams]] and [[0-toolkit/09-lectures-21-30-summary#10-the-traps-that-cost-the-most-points|§10: the traps]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
