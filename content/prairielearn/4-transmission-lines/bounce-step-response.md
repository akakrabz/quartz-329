---
title: "Step response of a terminated line and bounce-diagram readings"
description: "Worked variant (seed 5561) of the PrairieLearn question `bounce-step-response`: a 16 V step behind 25 Ω drives an open-ended 50 Ω line; injection, both reflection coefficients, voltage and current read off the bounce diagram, the DC limit, and what a short at the far end would change."
tags: [prairielearn, worked-variant, transmission-lines, bounce-diagrams]
aliases: ["bounce-step-response"]
---

This is the PrairieLearn question `transmission-lines/bounce-step-response`, the Lecture 28 question of **Practice 7 · Concept checks, Lectures 20–30**. It draws on [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams|Lecture 28]] (injection, $\Gamma_g$ and $\Gamma_L$, reading a bounce diagram, the DC limit) and the step example of [[4-transmission-lines/29-bounce-diagram-examples|Lecture 29]]. This page solves one variant (seed 5561). The variants on [pl.vops.ch](https://pl.vops.ch) have different numbers and often a different case: a resistor, a short or a matched load instead of the open end; an ideal or matched source; a filled line; times in ns; the probe at one of the ends; and a different "what if" in (e).

## The variant (seed 5561)

A step source with open-circuit voltage $f_i(t) = 16\,u(t)\ \text{V}$ and internal resistance $R_g = 25\ \Omega$ is connected to the end $z = 0$ of a lossless line with characteristic impedance $Z_0 = 50\ \Omega$ and length $\ell = 300\ \text{m}$, filled with air. At $z = \ell$ the line is left open ($R_L\to\infty$). The line carries no voltage or current for $t<0$. Use $c = 3\times10^8\ \text{m/s}$.

<figure class="ece-fig">
<svg viewBox="0 0 420 92" width="420" style="max-width:100%;height:auto" role="img" aria-label="Generator at z = 0, line of length l, load at z = l"><g fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="30" cy="50" r="13"/><path d="M30 37V18h12l4-6 8 12 8-12 8 12 4-6h16M30 63v19h60M90 18h240M90 82h240M330 18v20M330 62v20"/><rect x="322" y="38" width="16" height="24"/></g><g fill="currentColor" font-size="12"><text x="24" y="54">+</text><text x="44" y="10">Rg</text><text x="0" y="54">fi</text><text x="190" y="12">upper conductor, I along +z</text><text x="196" y="52">Z0, v</text><text x="345" y="54">RL</text><text x="84" y="92">z = 0</text><text x="316" y="92">z = l</text></g></svg>
<figcaption>The question's circuit. In this variant f<sub>i</sub> = 16u(t) V, R<sub>g</sub> = 25 Ω, Z<sub>0</sub> = 50 Ω, ℓ = 300 m of air line (T = 1 μs), and R<sub>L</sub> → ∞: the drawing shows a load box in every variant, here the end is open.</figcaption>
</figure>

Conventions (Lecture 28): $+z$ points from the generator toward the load. $V(z,t)$ is the voltage of the upper conductor relative to the lower one, and $I(z,t)$ is the current flowing along $+z$ in the upper conductor (returning in the lower one). Times are counted from the switch-on at $t = 0$.

**(a)** Find the voltage $V^+$ of the first wave launched onto the line (before any echo returns), in V, the load reflection coefficient $\Gamma_L$ and the generator reflection coefficient $\Gamma_g$ (both for voltage).

**(b)** Find the voltage (in V) at $z_p = 150\ \text{m}$, at the three times $t_1 = 1\ \mu\text{s}$, $t_2 = 3\ \mu\text{s}$ and $t_3 = 6\ \mu\text{s}$.

**(c)** Find the current (in mA) at $z_q = 200\ \text{m}$, at $t = 4\ \mu\text{s}$, positive when it flows along $+z$ in the upper conductor.

**(d)** Find the voltage (V) and current (mA) on the line long after the switch-on ($t\to\infty$).

**(e)** Suppose instead the end $z = \ell$ were short-circuited (same source and line). Which statement about the new circuit is correct?

- A. No current flows at $z = \ell$, because there is no voltage across the short.
- B. The voltage at $z = \ell$ is zero at every instant; at $t = T$ the current there jumps to twice the arriving wave's current, and as $t\to\infty$ the current approaches $V_g/R_g$.
- C. The voltage at $z = \ell$ is zero at every instant and the current there doubles at $t = T$; as $t\to\infty$ the current approaches $V_g/(R_g+Z_0)$, since the line still presents $Z_0$.
- D. The short reflects the arriving voltage with $\Gamma_L = +1$, so the echo has the same polarity as the arriving wave.
- E. At $t = T$ the voltage at $z = \ell$ jumps to twice the arriving wave's voltage.

Try it yourself before reading on.

## The plan

> [!recipe] Route
> 1. Speed and one-way delay: $v = c/\sqrt{\epsilon_r}$, $T = \ell/v$.
> 2. Coefficients: $\tau_g = Z_0/(R_g+Z_0)$ gives $V^+ = \tau_gV_g$; $\Gamma_L$ and $\Gamma_g$ from $(R-Z_0)/(R+Z_0)$, each with its own end's resistance.
> 3. Draw the bounce diagram with the weights up to the latest time asked (here $6\ \mu$s).
> 4. At a probe point, list the crossings: forward segments at $z/v + 2nT$, backward ones at $2T - z/v + 2nT$. $V$ is the running sum of the weights crossed; for $I$ divide by $Z_0$ and flip the sign of the backward ones.
> 5. Check $t\to\infty$ against the DC circuit (the line is two wires).

## Solution

### (a) Launch and the two reflection coefficients

The line is filled with air, so $v = c = 300$ m/μs and the one-way delay is

$$
T = \frac{\ell}{v} = \frac{300\ \text{m}}{300\ \text{m}/\mu\text{s}} = 1\ \mu\text{s}.
$$

Until an echo comes back, the source sees the line as a resistor $Z_0$ ([[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#3-the-generator-injection-and-reflection|Lecture 28 §3]]). That is a voltage divider:

$$
\tau_g = \frac{Z_0}{R_g+Z_0} = \frac{50}{25+50} = \frac23,\qquad V^+ = \tau_gV_g = \frac23(16\ \text{V}) = 10.67\ \text{V},
$$

with current $I^+ = V^+/Z_0 = 213.3$ mA. Each end reflects voltage by $(R-Z_0)/(R+Z_0)$ with its own resistance:

$$
\Gamma_L = \lim_{R_L\to\infty}\frac{R_L-Z_0}{R_L+Z_0} = +1,\qquad \Gamma_g = \frac{R_g-Z_0}{R_g+Z_0} = \frac{25-50}{25+50} = -\frac13 .
$$

Each round trip multiplies the weights by $\Gamma_L\Gamma_g = -\tfrac13$.

**$V^+ = 10.67$ V, $\Gamma_L = 1$, $\Gamma_g = -0.3333$.**

### The bounce diagram

Start with $10.67$ V, multiply by $\Gamma_L = 1$ at the load and by $\Gamma_g = -\tfrac13$ at the generator. Each segment crosses the line in $T = 1\ \mu$s.

| segment | travels | during $t$ (μs) | weight | $w$ (V) | current $\pm w/Z_0$ (mA) |
|---|---|---|---|---|---|
| 1 | toward the load | 0 to 1 | $\tau_gV_g$ | 10.67 | +213.3 |
| 2 | toward the generator | 1 to 2 | $\tau_g\Gamma_LV_g$ | 10.67 | −213.3 |
| 3 | toward the load | 2 to 3 | $\tau_g\Gamma_L\Gamma_gV_g$ | −3.556 | −71.11 |
| 4 | toward the generator | 3 to 4 | $\tau_g\Gamma_L^2\Gamma_gV_g$ | −3.556 | +71.11 |
| 5 | toward the load | 4 to 5 | $\tau_g\Gamma_L^2\Gamma_g^2V_g$ | 1.185 | +23.70 |
| 6 | toward the generator | 5 to 6 | $\tau_g\Gamma_L^3\Gamma_g^2V_g$ | 1.185 | −23.70 |

<figure class="ece-fig">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 430" width="660" height="430" role="img" aria-label="Bounce diagram of the variant with the probe readings" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:13px;max-width:100%;height:auto"><defs><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><text x="20.0" y="18.0" text-anchor="start" fill="currentColor" style="font-size:12.5px;font-weight:600;">Bounce diagram, weights in V</text><line x1="62.0" y1="58.0" x2="318.0" y2="58.0" stroke="currentColor" stroke-width="1.4" marker-end="url(#ahs)" stroke-linecap="round"/><text x="322.0" y="62.0" text-anchor="start" fill="currentColor" style="font-size:12.5px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">z</text><line x1="62.0" y1="58.0" x2="62.0" y2="403.6" stroke="currentColor" stroke-width="1.4" marker-end="url(#ahs)" stroke-linecap="round"/><text x="62.0" y="418.6" text-anchor="middle" fill="currentColor" style="font-size:12.5px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">t</text><line x1="292.0" y1="58.0" x2="292.0" y2="389.2" stroke="currentColor" stroke-width="1.4" stroke-dasharray="3 3" opacity="0.6" stroke-linecap="round"/><text x="62.0" y="50.0" text-anchor="middle" fill="currentColor" style="font-size:11px;">0</text><text x="292.0" y="50.0" text-anchor="middle" fill="currentColor" style="font-size:11px;">300 m</text><text x="58.0" y="32.0" text-anchor="start" fill="var(--muted)" style="font-size:11px;">Γ<tspan baseline-shift="sub" style="font-size:9px">g</tspan> = −1/3</text><text x="298.0" y="32.0" text-anchor="end" fill="var(--muted)" style="font-size:11px;">Γ<tspan baseline-shift="sub" style="font-size:9px">L</tspan> = +1 (open)</text><text x="54.0" y="110.0" text-anchor="end" fill="var(--muted)" style="font-size:10.5px;">1 μs</text><line x1="59.0" y1="106.0" x2="62.0" y2="106.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="54.0" y="158.0" text-anchor="end" fill="var(--muted)" style="font-size:10.5px;">2 μs</text><line x1="59.0" y1="154.0" x2="62.0" y2="154.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="54.0" y="206.0" text-anchor="end" fill="var(--muted)" style="font-size:10.5px;">3 μs</text><line x1="59.0" y1="202.0" x2="62.0" y2="202.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="54.0" y="254.0" text-anchor="end" fill="var(--muted)" style="font-size:10.5px;">4 μs</text><line x1="59.0" y1="250.0" x2="62.0" y2="250.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="54.0" y="302.0" text-anchor="end" fill="var(--muted)" style="font-size:10.5px;">5 μs</text><line x1="59.0" y1="298.0" x2="62.0" y2="298.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="54.0" y="350.0" text-anchor="end" fill="var(--muted)" style="font-size:10.5px;">6 μs</text><line x1="59.0" y1="346.0" x2="62.0" y2="346.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="54.0" y="398.0" text-anchor="end" fill="var(--muted)" style="font-size:10.5px;">7 μs</text><line x1="59.0" y1="394.0" x2="62.0" y2="394.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><line x1="62.0" y1="58.0" x2="292.0" y2="106.0" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="131.0" y="87.4" text-anchor="end" fill="var(--accent)" style="font-size:11.5px;font-weight:600;">+10.67</text><line x1="292.0" y1="106.0" x2="62.0" y2="154.0" stroke="var(--accent2)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="234.5" y="133.0" text-anchor="start" fill="var(--accent2)" style="font-size:11.5px;font-weight:600;">+10.67</text><line x1="62.0" y1="154.0" x2="292.0" y2="202.0" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="131.0" y="183.4" text-anchor="end" fill="var(--accent)" style="font-size:11.5px;font-weight:600;">−3.556</text><line x1="292.0" y1="202.0" x2="62.0" y2="250.0" stroke="var(--accent2)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="234.5" y="229.0" text-anchor="start" fill="var(--accent2)" style="font-size:11.5px;font-weight:600;">−3.556</text><line x1="62.0" y1="250.0" x2="292.0" y2="298.0" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="131.0" y="279.4" text-anchor="end" fill="var(--accent)" style="font-size:11.5px;font-weight:600;">+1.185</text><line x1="292.0" y1="298.0" x2="62.0" y2="346.0" stroke="var(--accent2)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="234.5" y="325.0" text-anchor="start" fill="var(--accent2)" style="font-size:11.5px;font-weight:600;">+1.185</text><line x1="62.0" y1="346.0" x2="200.0" y2="374.8" stroke="var(--accent)" stroke-width="2.2" stroke-linecap="round"/><text x="131.0" y="375.4" text-anchor="end" fill="var(--accent)" style="font-size:11.5px;font-weight:600;">−0.3951</text><line x1="177.0" y1="58.0" x2="177.0" y2="389.2" stroke="var(--hi)" stroke-width="1.3" stroke-dasharray="5 4" stroke-linecap="round"/><text x="177.0" y="50.0" text-anchor="middle" fill="var(--hi)" style="font-size:11.5px;">z<tspan baseline-shift="sub" style="font-size:9px">p</tspan></text><line x1="215.3" y1="58.0" x2="215.3" y2="389.2" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="2 3" stroke-linecap="round"/><text x="217.3" y="50.0" text-anchor="middle" fill="var(--muted)" style="font-size:11.5px;">z<tspan baseline-shift="sub" style="font-size:9px">q</tspan></text><circle cx="177.0" cy="106.0" r="4.2" fill="var(--hi)" stroke="none"/><text x="170.0" y="110.0" text-anchor="end" fill="var(--hi)" style="font-size:11px;">t<tspan baseline-shift="sub" style="font-size:9px">1</tspan></text><circle cx="177.0" cy="202.0" r="4.2" fill="var(--hi)" stroke="none"/><text x="170.0" y="206.0" text-anchor="end" fill="var(--hi)" style="font-size:11px;">t<tspan baseline-shift="sub" style="font-size:9px">2</tspan></text><circle cx="177.0" cy="346.0" r="4.2" fill="var(--hi)" stroke="none"/><text x="170.0" y="350.0" text-anchor="end" fill="var(--hi)" style="font-size:11px;">t<tspan baseline-shift="sub" style="font-size:9px">3</tspan></text><circle cx="215.3" cy="250.0" r="4.2" fill="var(--muted)" stroke="none"/><text x="222.3" y="264.0" text-anchor="start" fill="var(--muted)" style="font-size:11px;">t<tspan baseline-shift="sub" style="font-size:9px">q</tspan></text><text x="400.0" y="30.0" text-anchor="start" fill="currentColor" style="font-size:12px;font-weight:600;">V(z<tspan baseline-shift="sub" style="font-size:9px">p</tspan>, t), z<tspan baseline-shift="sub" style="font-size:9px">p</tspan> = 150 m</text><line x1="400.0" y1="205.0" x2="620.0" y2="205.0" stroke="currentColor" stroke-width="1.4" marker-end="url(#ahs)" stroke-linecap="round"/><line x1="400.0" y1="205.0" x2="400.0" y2="67.0" stroke="currentColor" stroke-width="1.4" marker-end="url(#ahs)" stroke-linecap="round"/><line x1="397.0" y1="205.0" x2="400.0" y2="205.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="394.0" y="209.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;">0</text><line x1="397.0" y1="141.9" x2="400.0" y2="141.9" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="394.0" y="145.9" text-anchor="end" fill="var(--muted)" style="font-size:10px;">10.67</text><line x1="397.0" y1="110.5" x2="400.0" y2="110.5" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="394.0" y="114.5" text-anchor="end" fill="var(--muted)" style="font-size:10px;">16</text><line x1="397.0" y1="79.0" x2="400.0" y2="79.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="394.0" y="83.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;">21.33</text><line x1="400.0" y1="110.5" x2="610.0" y2="110.5" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="5 4" stroke-linecap="round"/><text x="523.0" y="105.5" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">DC: 16 V</text><polyline points="400.0,205.0 401.2,205.0 402.5,205.0 403.8,205.0 405.0,205.0 406.2,205.0 407.5,205.0 408.8,205.0 410.0,205.0 411.2,205.0 412.5,205.0 413.8,205.0 415.0,142.0 416.2,142.0 417.5,142.0 418.8,142.0 420.0,142.0 421.2,142.0 422.5,142.0 423.8,142.0 425.0,142.0 426.2,142.0 427.5,142.0 428.8,142.0 430.0,142.0 431.2,142.0 432.5,142.0 433.8,142.0 435.0,142.0 436.2,142.0 437.5,142.0 438.8,142.0 440.0,142.0 441.2,142.0 442.5,142.0 443.8,142.0 445.0,78.9 446.2,78.9 447.5,78.9 448.8,78.9 450.0,78.9 451.2,78.9 452.5,78.9 453.8,78.9 455.0,78.9 456.2,78.9 457.5,78.9 458.8,78.9 460.0,78.9 461.2,78.9 462.5,78.9 463.8,78.9 465.0,78.9 466.2,78.9 467.5,78.9 468.8,78.9 470.0,78.9 471.2,78.9 472.5,78.9 473.8,78.9 475.0,99.9 476.2,99.9 477.5,99.9 478.8,99.9 480.0,99.9 481.2,99.9 482.5,99.9 483.8,99.9 485.0,99.9 486.2,99.9 487.5,99.9 488.8,99.9 490.0,99.9 491.2,99.9 492.5,99.9 493.8,99.9 495.0,99.9 496.2,99.9 497.5,99.9 498.8,99.9 500.0,99.9 501.2,99.9 502.5,99.9 503.8,99.9 505.0,121.0 506.2,121.0 507.5,121.0 508.8,121.0 510.0,121.0 511.2,121.0 512.5,121.0 513.8,121.0 515.0,121.0 516.2,121.0 517.5,121.0 518.8,121.0 520.0,121.0 521.2,121.0 522.5,121.0 523.8,121.0 525.0,121.0 526.2,121.0 527.5,121.0 528.8,121.0 530.0,121.0 531.2,121.0 532.5,121.0 533.8,121.0 535.0,114.0 536.2,114.0 537.5,114.0 538.8,114.0 540.0,114.0 541.2,114.0 542.5,114.0 543.8,114.0 545.0,114.0 546.2,114.0 547.5,114.0 548.8,114.0 550.0,114.0 551.2,114.0 552.5,114.0 553.8,114.0 555.0,114.0 556.2,114.0 557.5,114.0 558.8,114.0 560.0,114.0 561.2,114.0 562.5,114.0 563.8,114.0 565.0,107.0 566.2,107.0 567.5,107.0 568.8,107.0 570.0,107.0 571.2,107.0 572.5,107.0 573.8,107.0 575.0,107.0 576.2,107.0 577.5,107.0 578.8,107.0 580.0,107.0 581.2,107.0 582.5,107.0 583.8,107.0 585.0,107.0 586.2,107.0 587.5,107.0 588.8,107.0 590.0,107.0 591.2,107.0 592.5,107.0 593.8,107.0 595.0,109.3 596.2,109.3 597.5,109.3 598.8,109.3 600.0,109.3 601.2,109.3 602.5,109.3 603.8,109.3 605.0,109.3 606.2,109.3 607.5,109.3 608.8,109.3 610.0,109.3" fill="none" stroke="var(--accent)" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><circle cx="430.0" cy="142.0" r="4.0" fill="var(--hi)" stroke="none"/><text x="430.0" y="134.0" text-anchor="middle" fill="var(--hi)" style="font-size:10.5px;">t<tspan baseline-shift="sub" style="font-size:9px">1</tspan></text><circle cx="490.0" cy="99.9" r="4.0" fill="var(--hi)" stroke="none"/><text x="490.0" y="91.9" text-anchor="middle" fill="var(--hi)" style="font-size:10.5px;">t<tspan baseline-shift="sub" style="font-size:9px">2</tspan></text><circle cx="580.0" cy="107.0" r="4.0" fill="var(--hi)" stroke="none"/><text x="580.0" y="99.0" text-anchor="middle" fill="var(--hi)" style="font-size:10.5px;">t<tspan baseline-shift="sub" style="font-size:9px">3</tspan></text><line x1="400.0" y1="205.0" x2="400.0" y2="208.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="400.0" y="219.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">0</text><line x1="430.0" y1="205.0" x2="430.0" y2="208.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="430.0" y="219.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">1</text><line x1="460.0" y1="205.0" x2="460.0" y2="208.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="460.0" y="219.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">2</text><line x1="490.0" y1="205.0" x2="490.0" y2="208.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="490.0" y="219.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">3</text><line x1="520.0" y1="205.0" x2="520.0" y2="208.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="520.0" y="219.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">4</text><line x1="550.0" y1="205.0" x2="550.0" y2="208.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="550.0" y="219.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">5</text><line x1="580.0" y1="205.0" x2="580.0" y2="208.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="580.0" y="219.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">6</text><line x1="610.0" y1="205.0" x2="610.0" y2="208.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="610.0" y="219.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">7</text><text x="622.0" y="219.0" text-anchor="start" fill="var(--muted)" style="font-size:10px;">t (μs)</text><text x="400.0" y="258.0" text-anchor="start" fill="currentColor" style="font-size:12px;font-weight:600;">I(z<tspan baseline-shift="sub" style="font-size:9px">q</tspan>, t), z<tspan baseline-shift="sub" style="font-size:9px">q</tspan> = 200 m</text><line x1="400.0" y1="345.0" x2="620.0" y2="345.0" stroke="currentColor" stroke-width="1.4" marker-end="url(#ahs)" stroke-linecap="round"/><line x1="400.0" y1="369.0" x2="400.0" y2="277.0" stroke="currentColor" stroke-width="1.4" marker-end="url(#ahs)" stroke-linecap="round"/><line x1="397.0" y1="362.1" x2="400.0" y2="362.1" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="394.0" y="366.1" text-anchor="end" fill="var(--muted)" style="font-size:10px;">-71.1</text><line x1="397.0" y1="345.0" x2="400.0" y2="345.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="394.0" y="349.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;">0</text><line x1="397.0" y1="293.8" x2="400.0" y2="293.8" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="394.0" y="297.8" text-anchor="end" fill="var(--muted)" style="font-size:10px;">213.3</text><polyline points="400.0,345.0 401.2,345.0 402.5,345.0 403.8,345.0 405.0,345.0 406.2,345.0 407.5,345.0 408.8,345.0 410.0,345.0 411.2,345.0 412.5,345.0 413.8,345.0 415.0,345.0 416.2,345.0 417.5,345.0 418.8,345.0 420.0,293.8 421.2,293.8 422.5,293.8 423.8,293.8 425.0,293.8 426.2,293.8 427.5,293.8 428.8,293.8 430.0,293.8 431.2,293.8 432.5,293.8 433.8,293.8 435.0,293.8 436.2,293.8 437.5,293.8 438.8,293.8 440.0,345.0 441.2,345.0 442.5,345.0 443.8,345.0 445.0,345.0 446.2,345.0 447.5,345.0 448.8,345.0 450.0,345.0 451.2,345.0 452.5,345.0 453.8,345.0 455.0,345.0 456.2,345.0 457.5,345.0 458.8,345.0 460.0,345.0 461.2,345.0 462.5,345.0 463.8,345.0 465.0,345.0 466.2,345.0 467.5,345.0 468.8,345.0 470.0,345.0 471.2,345.0 472.5,345.0 473.8,345.0 475.0,345.0 476.2,345.0 477.5,345.0 478.8,345.0 480.0,362.1 481.2,362.1 482.5,362.1 483.8,362.1 485.0,362.1 486.2,362.1 487.5,362.1 488.8,362.1 490.0,362.1 491.2,362.1 492.5,362.1 493.8,362.1 495.0,362.1 496.2,362.1 497.5,362.1 498.8,362.1 500.0,345.0 501.2,345.0 502.5,345.0 503.8,345.0 505.0,345.0 506.2,345.0 507.5,345.0 508.8,345.0 510.0,345.0 511.2,345.0 512.5,345.0 513.8,345.0 515.0,345.0 516.2,345.0 517.5,345.0 518.8,345.0 520.0,345.0 521.2,345.0 522.5,345.0 523.8,345.0 525.0,345.0 526.2,345.0 527.5,345.0 528.8,345.0 530.0,345.0 531.2,345.0 532.5,345.0 533.8,345.0 535.0,345.0 536.2,345.0 537.5,345.0 538.8,345.0 540.0,339.3 541.2,339.3 542.5,339.3 543.8,339.3 545.0,339.3 546.2,339.3 547.5,339.3 548.8,339.3 550.0,339.3 551.2,339.3 552.5,339.3 553.8,339.3 555.0,339.3 556.2,339.3 557.5,339.3 558.8,339.3 560.0,345.0 561.2,345.0 562.5,345.0 563.8,345.0 565.0,345.0 566.2,345.0 567.5,345.0 568.8,345.0 570.0,345.0 571.2,345.0 572.5,345.0 573.8,345.0 575.0,345.0 576.2,345.0 577.5,345.0 578.8,345.0 580.0,345.0 581.2,345.0 582.5,345.0 583.8,345.0 585.0,345.0 586.2,345.0 587.5,345.0 588.8,345.0 590.0,345.0 591.2,345.0 592.5,345.0 593.8,345.0 595.0,345.0 596.2,345.0 597.5,345.0 598.8,345.0 600.0,346.9 601.2,346.9 602.5,346.9 603.8,346.9 605.0,346.9 606.2,346.9 607.5,346.9 608.8,346.9 610.0,346.9" fill="none" stroke="var(--accent2)" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><circle cx="520.0" cy="345.0" r="4.0" fill="var(--muted)" stroke="none"/><text x="520.0" y="337.0" text-anchor="middle" fill="var(--muted)" style="font-size:10.5px;">t<tspan baseline-shift="sub" style="font-size:9px">q</tspan></text><line x1="400.0" y1="345.0" x2="400.0" y2="348.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><line x1="430.0" y1="345.0" x2="430.0" y2="348.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><line x1="460.0" y1="345.0" x2="460.0" y2="348.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><line x1="490.0" y1="345.0" x2="490.0" y2="348.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><line x1="520.0" y1="345.0" x2="520.0" y2="348.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><line x1="550.0" y1="345.0" x2="550.0" y2="348.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><line x1="580.0" y1="345.0" x2="580.0" y2="348.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><line x1="610.0" y1="345.0" x2="610.0" y2="348.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="622.0" y="359.0" text-anchor="start" fill="var(--muted)" style="font-size:10px;">t (μs)</text><text x="394.0" y="273.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;">mA</text></svg>
<figcaption><strong>The variant's bounce diagram (left) and the two probe records (right).</strong> Forward segments (toward the open end) and backward segments carry their voltage weights in V. The dashed line at z<sub>p</sub> = 150 m meets them at 0.5, 1.5, 2.5, … μs; the dotted line at z<sub>q</sub> = 200 m at 0.667, 1.333, 2.667, 3.333 μs. The records come from a time-stepping simulation of the circuit.</figcaption>
</figure>

### (b) $V(z_p,t)$ at three times

At $z_p = 150$ m, $z_p/v = 0.5\ \mu$s. Forward segments cross at $0.5 + 2n$ μs and backward ones at $2T - z_p/v + 2nT = 1.5 + 2n$ μs. So one crossing every microsecond:

| crossing at $t$ (μs) | segment | step in $V$ (V) | $V(z_p)$ after it (V) |
|---|---|---|---|
| 0.5 | 1 (forward) | +10.67 | 10.67 |
| 1.5 | 2 (backward) | +10.67 | 21.33 |
| 2.5 | 3 (forward) | −3.556 | 17.78 |
| 3.5 | 4 (backward) | −3.556 | 14.22 |
| 4.5 | 5 (forward) | +1.185 | 15.41 |
| 5.5 | 6 (backward) | +1.185 | 16.59 |

For a step, $V$ at a point is the sum of the weights of every segment that has crossed it by that time ([[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#4-impulse-response-and-the-bounce-diagram|Lecture 28 §4]], recipe step 4). Read the table at each time:

- $t_1 = 1\ \mu$s: only segment 1 has passed. $V = 10.67$ V.
- $t_2 = 3\ \mu$s: segments 1, 2, 3. $V = 10.67 + 10.67 - 3.556 = 17.78$ V.
- $t_3 = 6\ \mu$s: segments 1 to 6. $V = 17.78 - 3.556 + 1.185 + 1.185 = 16.59$ V.

The staircase overshoots and undershoots its final 16 V because $\Gamma_L\Gamma_g<0$.

**$V(z_p,t_1) = 10.67$ V, $V(z_p,t_2) = 17.78$ V, $V(z_p,t_3) = 16.59$ V.**

### (c) $I(z_q, 4\ \mu\text{s})$

At $z_q = 200$ m, $z_q/v = 0.667\ \mu$s. Forward crossings at $0.667 + 2n$ μs, backward ones at $2 - 0.667 + 2n = 1.333 + 2n$ μs. Before $t = 4\ \mu$s four segments have passed (the next comes at 4.667 μs). Each forward segment adds $+w/Z_0$, each backward one $-w/Z_0$:

| crossing at $t$ (μs) | segment | step in $I$ (mA) | $I(z_q)$ after it (mA) |
|---|---|---|---|
| 0.667 | 1 (forward) | +213.3 | 213.3 |
| 1.333 | 2 (backward) | −213.3 | 0 |
| 2.667 | 3 (forward) | −71.11 | −71.11 |
| 3.333 | 4 (backward) | +71.11 | 0 |

The open end has $\Gamma_L = +1$: every echo carries the same voltage as the wave that made it, and so the opposite current. Once a forward segment and its echo have both passed a point, their currents cancel. At $t = 4\ \mu$s segments 1 to 4 have passed in pairs, so

$$
I(z_q, 4\ \mu\text{s}) = \frac{1}{Z_0}\big(10.67 - 10.67 - 3.556 + 3.556\big)\ \text{V} = 0 .
$$

Note that $V(z_q)$ is $14.22$ V at that moment, not zero: after an echo has passed, the total current is not $V/Z_0$.

**$I(z_q, 4\ \mu\text{s}) = 0$ mA.**

### (d) The DC limit

Long after the switch-on, the line is just two wires ([[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#5-step-inputs-and-the-dc-limit|Lecture 28 §5]]). With the far end open, no current flows anywhere, so $R_g$ drops nothing:

$$
V(z,\infty) = V_g = 16\ \text{V},\qquad I(z,\infty) = 0 .
$$

Check with the bounce series:

$$
V(z,\infty) = V_g\tau_g\frac{1+\Gamma_L}{1-\Gamma_L\Gamma_g} = (10.67\ \text{V})\frac{2}{4/3} = 16\ \text{V}.
$$

**$V(z,\infty) = 16$ V, $I(z,\infty) = 0$ mA.**

### (e) A short at the far end instead

With $R_L = 0$, $\Gamma_L = (0-Z_0)/(0+Z_0) = -1$ ([[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#6-special-terminations|Lecture 28 §6]]). At the short:

- voltage: arriving plus echo is $(1+\Gamma_L)\times$ arriving $= 0$, at every instant;
- current: the echo's current is $-\Gamma_L = +1$ times the arriving current, so the two add: $(1-\Gamma_L) = 2$ times the arriving $213.3$ mA, from $t = T$;
- DC: the line is two wires shorted at the far end, so the source sees only $R_g$ and the current tends to $V_g/R_g = 16/25 = 640$ mA.

Option by option:

- **A. Wrong.** Zero voltage across a short does not mean zero current. The arriving and reflected currents add.
- **B. Right.** All three claims hold.
- **C. Wrong.** The first half is right, but at DC the line is not a resistor $Z_0$; $Z_0$ only matters while waves are travelling. The current tends to $V_g/R_g$, not $V_g/(R_g+Z_0) = 213.3$ mA (that is only the first wave's current).
- **D. Wrong.** A short has $\Gamma_L = -1$: the voltage echo is inverted. ($+1$ is the open end of this variant.)
- **E. Wrong.** Doubling of the voltage happens at an open end. A short forces $V(\ell,t) = 0$.

**B.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $V^+$ | 10.67 V |
| (a) | $\Gamma_L$ | 1 |
| (a) | $\Gamma_g$ | −0.3333 |
| (b) | $V(150\ \text{m}, 1\ \mu\text{s})$ | 10.67 V |
| (b) | $V(150\ \text{m}, 3\ \mu\text{s})$ | 17.78 V |
| (b) | $V(150\ \text{m}, 6\ \mu\text{s})$ | 16.59 V |
| (c) | $I(200\ \text{m}, 4\ \mu\text{s})$ | 0 mA |
| (d) | $V(z,\infty)$ | 16 V |
| (d) | $I(z,\infty)$ | 0 mA |
| (e) | with a short | B: $V(\ell) = 0$, $I(\ell)$ doubles at $T$, $I\to V_g/R_g$ |

## Traps

> [!trap] What this question is built to catch
> - **$\Gamma_g$ uses $R_g$ alone; the source voltage enters only through $\tau_g$.** In general $\tau_g = (1-\Gamma_g)/2$, not $1+\Gamma_g$. (In this variant both happen to equal $\tfrac23$, because $R_g = Z_0/2$; with $R_g = 2Z_0$ they would be $\tfrac13$ and $\tfrac43$.)
> - **Current signs.** A backward segment adds $-w/Z_0$ to the current. Forgetting the flip gives $I(z_q) = 426.7 - 142.2 = 284.4$ mA instead of 0.
> - **Timing.** Backward segments pass $z$ at $2T - z/v + 2nT$, not at $T + z/v$. Count only the crossings strictly before the time asked; one crossing too many or too few is what the variant is built to reject.
> - **The DC shortcut at a finite time.** 16 V is the answer only for $t\to\infty$; at $t_3 = 6\ \mu$s the line is still at 16.59 V.
> - **$V/I = Z_0$ only for one forward wave.** After an echo has passed, $I\ne V/Z_0$.
> - **At DC the line is two wires.** $Z_0$ is not a resistance; it never appears in the DC answer.

## How the variants differ

`server.py` randomizes:

- **The circuit.** $Z_0 \in \{50, 60, 75, 100\}\ \Omega$. Generator: resistive ($R_g = Z_0/3$, $Z_0/2$, $2Z_0$ or $3Z_0$), matched ($R_g = Z_0$: $\tau_g = \tfrac12$, $\Gamma_g = 0$, echoes are absorbed) or ideal ($R_g = 0$: $\tau_g = 1$, $\Gamma_g = -1$). Load: a resistor $Z_0/4$ to $4Z_0$, open ($\Gamma_L = 1$), short ($\Gamma_L = -1$) or matched ($\Gamma_L = 0$, no echo). An ideal source with an open or shorted end is never drawn.
- **Sizes.** $V_g$ from 6 to 30 V; filling air, $\epsilon_r = 2.25$, 4 or 9 ($v = c$, $c/1.5$, $c/2$, $c/3$); $T$ from 1 to 4 μs (lengths in m) or ns (lengths in cm).
- **The probe.** $z_p$ at $\tfrac14$, $\tfrac13$, $\tfrac12$, $\tfrac23$ or $\tfrac34$ of $\ell$, or at an end. At an end the arriving segment and the one it launches cross together: add both, e.g. $(1+\Gamma_L)w$ at the load. With a matched load the first time asked is before the wave arrives ($V = 0$).
- **The times** are chosen at least $T/8$ from every crossing, so the count is unambiguous, and so that neither the DC value nor the value after one more crossing is accepted.
- **The what-if in (e)**, one of three: a matched generator (when does every point stop changing? at $T$ if the load is matched too, else at $2T$, when the echo is absorbed); an open end ($V(\ell)$ doubles at $T$, $I(\ell) = 0$, $V\to V_g$); a short (this variant).

## Related

- [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#3-the-generator-injection-and-reflection|Lecture 28 §3: injection and generator reflection]]
- [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#4-impulse-response-and-the-bounce-diagram|Lecture 28 §4: reading V and I off a bounce diagram]]
- [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#5-step-inputs-and-the-dc-limit|Lecture 28 §5: step inputs and the DC limit]] · [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#6-special-terminations|§6: special terminations]]
- [[4-transmission-lines/29-bounce-diagram-examples#3-example-2-a-step-at-the-midpoint|Lecture 29 §3: a step at the midpoint]] · [[4-transmission-lines/29-bounce-diagram-examples#4-the-dc-limit|§4: the DC limit]]
- [[concepts/bounce-diagram|Bounce diagram]] · [[concepts/characteristic-impedance|Characteristic impedance]]
- [[practice/28-bounce-diagrams|Practice — Lecture 28]], especially [[practice/28-bounce-diagrams#283-a-step-meets-four-loads|28.3 A step meets four loads]] and [[practice/28-bounce-diagrams#284-arrival-times-at-a-point|28.4 Arrival times at a point]]
- [[0-toolkit/09-lectures-21-30-summary#8-bounce-diagrams-lectures-2830|Lectures 21–30 summary §8: bounce diagrams]] · [[exams/exam-3|Exam 3]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
