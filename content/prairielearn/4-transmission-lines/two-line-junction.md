---
title: "Two lines in cascade: junction coefficients, echoes and the DC load voltage"
description: "Worked variant (seed 1485) of the PrairieLearn question `two-line-junction`: a 20 V step behind a matched 60 Ω source drives a 60 Ω line joined to an open-ended 40 Ω line; junction coefficients both ways, the first split, the junction voltage after the load's echo returns, the DC load voltage, the resistor that would match the junction, and five statements about junctions."
tags: [prairielearn, worked-variant, transmission-lines, bounce-diagrams]
aliases: ["two-line-junction"]
---

This is the PrairieLearn question `transmission-lines/two-line-junction`, the Lecture 30 question of **Practice 7 · Concept checks, Lectures 20–30**. It draws on [[4-transmission-lines/30-multi-line-circuits|Lecture 30]] (junction coefficients, bounce diagrams across two lines, resistors at a junction) and on [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams|Lecture 28]] for the generator, the load and the DC limit. This page solves one variant (seed 1485). The variants on [pl.vops.ch](https://pl.vops.ch) have different numbers and sometimes a different case: a resistor across the junction, a resistive load instead of the open end, a mismatched source, line 2 with the higher impedance (then a shunt resistor matches the junction, not a series one), and different transit times.

## The variant (seed 1485)

A step source with open-circuit voltage $V_0\,u(t)$, $V_0 = 20\ \text{V}$, and internal resistance $R_g = 60\ \Omega$ drives line 1 at $z = 0$. Line 1 ($Z_1 = 60\ \Omega$, $v_1 = 150\ \text{m}/\mu\text{s}$) runs from $z = 0$ to a junction at $z = \ell_1 = 150\ \text{m}$. There it joins line 2 ($Z_2 = 40\ \Omega$, $v_2 = 150\ \text{m}/\mu\text{s}$, length $\ell_2 = 450\ \text{m}$), which is left open at $z = \ell_1 + \ell_2 = 600\ \text{m}$. Both lines are lossless and carry no voltage or current for $t<0$.

<figure class="ece-fig">
<svg viewBox="0 0 440 92" width="440" style="max-width:100%;height:auto" role="img" aria-label="Generator, line 1, junction, line 2, load"><g fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="26" cy="50" r="12"/><path d="M26 38V18h10l4-6 8 12 8-12 8 12 4-6h12M26 62v20h54M80 18h300M80 82h300M380 18v20M380 62v20M230 6v8M230 86v6"/><rect x="372" y="38" width="16" height="24"/></g><g fill="currentColor" font-size="12"><text x="38" y="10">Rg</text><text x="120" y="54">line 1: Z1, v1</text><text x="282" y="54">line 2: Z2, v2</text><text x="394" y="54">RL</text><text x="74" y="92">z = 0</text><text x="214" y="92">z = l1</text></g></svg>
<figcaption>The question's circuit. In this variant V<sub>0</sub> = 20 V, R<sub>g</sub> = 60 Ω, line 1: 60 Ω, 150 m (T<sub>1</sub> = 1 μs); line 2: 40 Ω, 450 m (T<sub>2</sub> = 3 μs); the drawing shows a load box in every variant, here the end is open.</figcaption>
</figure>

Conventions (Lectures 28–30): $+z$ points from the generator toward the load on both lines. $V(z,t)$ is the voltage of the upper conductor relative to the lower one; on each line a wave toward $+z$ carries $I = V/Z$ and a wave toward $-z$ carries $I = -V/Z$, with that line's $Z$. Reflection and transmission coefficients are voltage ratios; subscript $12$ is for a wave arriving at the junction from line 1, $21$ for one arriving from line 2.

**(a)** Find the junction's reflection and transmission coefficients for waves arriving from each side: $\Gamma_{12}$, $\tau_{12}$, $\Gamma_{21}$, $\tau_{21}$.

**(b)** When the first wave launched by the generator reaches the junction, find the voltage (in V) of the wave transmitted onto line 2 and of the wave reflected back toward the generator (signed).

**(c)** Find the voltage at the junction, $V(\ell_1,t)$, at $t = 8\ \mu\text{s}$, in V.

**(d)** Find the load voltage $V_L$ as $t\to\infty$, in V.

**(e)** Which single resistor, added at the junction, would make $\Gamma_{12} = 0$, so that waves arriving from line 1 are not reflected there?

- A. a resistor of 120 Ω connected across the junction (between the two conductors)
- B. a resistor of 20 Ω inserted in series in the upper conductor at the junction
- C. none: no resistor at the junction can do it; only making $R_L = Z_2$ removes the echo toward the generator
- D. a resistor of 60 Ω connected across the junction (between the two conductors)
- E. a resistor of 20 Ω connected across the junction (between the two conductors)

**(f)** Select every true statement about junctions between lines. PrairieLearn shows five statements drawn from a pool of twelve; these are the five drawn for this seed:

- A. A voltage transmission coefficient greater than 1 at a junction does not violate energy conservation.
- B. For a wave arriving from line 1, the reflected current is $-\Gamma_{12}$ times the incident current.
- C. As $t\to\infty$ the junction voltage equals the load voltage.
- D. If $Z_1 = Z_2$ and there is no resistor at the junction, nothing reflects there, even if $v_1\ne v_2$.
- E. A wave returning from the load is transmitted into line 1 with the coefficient $\tau_{12}$.

Try it yourself before reading on.

## The plan

> [!recipe] Route
> 1. At the junction a wave from line $j$ sees line $k$ as a resistor $Z_k$: $\Gamma_{jk} = (Z_k - Z_j)/(Z_k + Z_j)$ and $\tau_{jk} = 1 + \Gamma_{jk}$. Do both directions.
> 2. Ends: $\tau_g$ and $\Gamma_g$ with $Z_1$; $\Gamma_L$ with $Z_2$. Transit times $T_1 = \ell_1/v_1$, $T_2 = \ell_2/v_2$.
> 3. Launch $\tau_gV_0$ and follow every wave with its own line's delay; at the junction each arrival spawns two waves.
> 4. The junction voltage jumps by $\tau_{12}w$ for a wave $w$ arriving from line 1, by $\tau_{21}w$ for one from line 2. Add the jumps before the time asked.
> 5. DC: both lines are wires; use the lumped circuit. For (e), ask what impedance the arriving wave must see.

## Solution

### (a) Junction coefficients both ways

A wave arriving on line 1 sees line 2 as a resistor $Z_2 = 40\ \Omega$ until something comes back from beyond it ([[4-transmission-lines/30-multi-line-circuits#1-a-junction-between-two-lines|Lecture 30 §1]]). "Far side minus arriving side":

$$
\Gamma_{12} = \frac{Z_2 - Z_1}{Z_2 + Z_1} = \frac{40 - 60}{40 + 60} = -0.2,\qquad \tau_{12} = 1 + \Gamma_{12} = 0.8 .
$$

$\tau = 1 + \Gamma$ because the voltage is the same on both sides of the junction: $V^+ + V^- = V^{++}$. From line 2 the roles swap:

$$
\Gamma_{21} = \frac{Z_1 - Z_2}{Z_1 + Z_2} = +0.2,\qquad \tau_{21} = 1 + \Gamma_{21} = 1.2 .
$$

**$\Gamma_{12} = -0.2$, $\tau_{12} = 0.8$, $\Gamma_{21} = 0.2$, $\tau_{21} = 1.2$.**

### (b) The first split

The generator sees line 1, so $\tau_g$ uses $Z_1$:

$$
\tau_g = \frac{Z_1}{R_g + Z_1} = \frac{60}{120} = \frac12,\qquad V^+ = \tau_gV_0 = 10\ \text{V}.
$$

It reaches the junction at $T_1 = 150/150 = 1\ \mu$s and splits:

$$
\text{transmitted: } \tau_{12}V^+ = 0.8(10\ \text{V}) = 8\ \text{V},\qquad \text{reflected: } \Gamma_{12}V^+ = -0.2(10\ \text{V}) = -2\ \text{V}.
$$

Check the voltage: $10 + (-2) = 8$ V on both sides of the junction.

**Transmitted 8 V, reflected −2 V.**

### (c) The junction voltage at $t = 8\ \mu$s

The other coefficients: the generator is matched, $\Gamma_g = (60 - 60)/(60 + 60) = 0$, so every wave returning to $z = 0$ is absorbed. The load is open, $\Gamma_L = +1$ (with $Z_2$). Line 2 takes $T_2 = 450/150 = 3\ \mu$s.

Follow the waves ([[4-transmission-lines/30-multi-line-circuits#2-a-bounce-diagram-across-two-lines|Lecture 30 §2]], recipe):

| launched at $t$ (μs) | on | voltage (V) | what happens next |
|---|---|---|---|
| 0 | line 1, toward the junction | 10 | arrives at 1 μs, splits |
| 1 | line 1, toward the generator | −2 | absorbed at 2 μs ($\Gamma_g = 0$) |
| 1 | line 2, toward the load | 8 | reflected at the open end at 4 μs, ×1 |
| 4 | line 2, toward the junction | 8 | arrives at 7 μs, splits |
| 7 | line 1, toward the generator | $\tau_{21}\cdot8 = 9.6$ | absorbed at 8 μs |
| 7 | line 2, toward the load | $\Gamma_{21}\cdot8 = 1.6$ | back at the junction at 13 μs |

Each arrival raises the junction voltage by $\tau$ times the arriving voltage (the voltage on the far side of the junction is the transmitted wave, which equals $\tau$ times the arriving one):

| arrives at $t$ (μs) | from | arriving (V) | factor | step (V) | $V(\ell_1)$ after (V) |
|---|---|---|---|---|---|
| 1 | line 1 | 10 | $\tau_{12} = 0.8$ | 8 | 8 |
| 7 | line 2 | 8 | $\tau_{21} = 1.2$ | 9.6 | 17.6 |

Nothing else reaches the junction before 13 μs. So

$$
V(\ell_1, 8\ \mu\text{s}) = 8 + 9.6 = 17.6\ \text{V}.
$$

Cross-check by adding the waves present just beside the junction on the line-2 side at 8 μs: the 8 V forward wave, the 8 V wave coming back from the load, and the 1.6 V wave just re-launched: $8 + 8 + 1.6 = 17.6$ V.

<figure class="ece-fig">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 420" width="660" height="420" role="img" aria-label="Bounce diagram across the two lines, and the junction voltage" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:13px;max-width:100%;height:auto"><defs><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><text x="20.0" y="18.0" text-anchor="start" fill="currentColor" style="font-size:12.5px;font-weight:600;">Bounce diagram across both lines, voltages in V</text><line x1="60.0" y1="58.0" x2="414.0" y2="58.0" stroke="currentColor" stroke-width="1.4" marker-end="url(#ahs)" stroke-linecap="round"/><text x="418.0" y="62.0" text-anchor="start" fill="currentColor" style="font-size:12.5px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">z</text><line x1="60.0" y1="58.0" x2="60.0" y2="397.2" stroke="currentColor" stroke-width="1.4" marker-end="url(#ahs)" stroke-linecap="round"/><text x="60.0" y="412.2" text-anchor="middle" fill="currentColor" style="font-size:12.5px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">t</text><line x1="142.5" y1="58.0" x2="142.5" y2="387.6" stroke="var(--muted)" stroke-width="1.2" stroke-linecap="round"/><line x1="390.0" y1="58.0" x2="390.0" y2="387.6" stroke="currentColor" stroke-width="1.4" stroke-dasharray="3 3" opacity="0.6" stroke-linecap="round"/><text x="60.0" y="50.0" text-anchor="middle" fill="currentColor" style="font-size:11px;">0</text><text x="142.5" y="50.0" text-anchor="middle" fill="currentColor" style="font-size:11px;">150 m</text><text x="390.0" y="50.0" text-anchor="middle" fill="currentColor" style="font-size:11px;">600 m</text><text x="56.0" y="32.0" text-anchor="start" fill="var(--muted)" style="font-size:11px;">Γ<tspan baseline-shift="sub" style="font-size:9px">g</tspan> = 0</text><text x="398.0" y="32.0" text-anchor="end" fill="var(--muted)" style="font-size:11px;">Γ<tspan baseline-shift="sub" style="font-size:9px">L</tspan> = +1</text><line x1="57.0" y1="90.0" x2="60.0" y2="90.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="53.0" y="94.0" text-anchor="end" fill="var(--muted)" style="font-size:10.5px;">1 μs</text><line x1="57.0" y1="122.0" x2="60.0" y2="122.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="53.0" y="126.0" text-anchor="end" fill="var(--muted)" style="font-size:10.5px;">2 μs</text><line x1="57.0" y1="186.0" x2="60.0" y2="186.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="53.0" y="190.0" text-anchor="end" fill="var(--muted)" style="font-size:10.5px;">4 μs</text><line x1="57.0" y1="282.0" x2="60.0" y2="282.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="53.0" y="286.0" text-anchor="end" fill="var(--muted)" style="font-size:10.5px;">7 μs</text><line x1="57.0" y1="314.0" x2="60.0" y2="314.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="53.0" y="318.0" text-anchor="end" fill="var(--muted)" style="font-size:10.5px;">8 μs</text><line x1="57.0" y1="378.0" x2="60.0" y2="378.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="53.0" y="382.0" text-anchor="end" fill="var(--muted)" style="font-size:10.5px;">10 μs</text><line x1="60.0" y1="58.0" x2="142.5" y2="90.0" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="84.8" y="81.6" text-anchor="end" fill="var(--accent)" style="font-size:11.5px;font-weight:600;">+10</text><line x1="142.5" y1="90.0" x2="60.0" y2="122.0" stroke="var(--accent2)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="101.2" y="121.0" text-anchor="start" fill="var(--accent2)" style="font-size:11.5px;font-weight:600;">−2</text><line x1="142.5" y1="90.0" x2="390.0" y2="186.0" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="253.9" y="148.2" text-anchor="end" fill="var(--accent)" style="font-size:11.5px;font-weight:600;">+8</text><line x1="390.0" y1="186.0" x2="142.5" y2="282.0" stroke="var(--accent2)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="315.8" y="229.8" text-anchor="start" fill="var(--accent2)" style="font-size:11.5px;font-weight:600;">+8</text><line x1="142.5" y1="282.0" x2="60.0" y2="314.0" stroke="var(--accent2)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="105.4" y="289.4" text-anchor="end" fill="var(--accent2)" style="font-size:11.5px;font-weight:600;">+9.6</text><line x1="142.5" y1="282.0" x2="390.0" y2="378.0" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#ahs)" stroke-linecap="round"/><text x="278.6" y="349.8" text-anchor="end" fill="var(--accent)" style="font-size:11.5px;font-weight:600;">+1.6</text><text x="82.0" y="138.0" text-anchor="start" fill="var(--muted)" style="font-size:10.5px;">absorbed</text><circle cx="142.5" cy="314.0" r="4.2" fill="var(--hi)" stroke="none"/><text x="136.5" y="332.0" text-anchor="end" fill="var(--hi)" style="font-size:11px;">(c): t = 8 μs</text><text x="450.0" y="70.0" text-anchor="start" fill="currentColor" style="font-size:12px;font-weight:600;">V(ℓ<tspan baseline-shift="sub" style="font-size:9px">1</tspan>, t) at the junction</text><line x1="450.0" y1="330.0" x2="640.0" y2="330.0" stroke="currentColor" stroke-width="1.4" marker-end="url(#ahs)" stroke-linecap="round"/><line x1="450.0" y1="330.0" x2="450.0" y2="94.0" stroke="currentColor" stroke-width="1.4" marker-end="url(#ahs)" stroke-linecap="round"/><line x1="447.0" y1="330.0" x2="450.0" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="444.0" y="334.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;">0</text><line x1="447.0" y1="246.4" x2="450.0" y2="246.4" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="444.0" y="250.4" text-anchor="end" fill="var(--muted)" style="font-size:10px;">8</text><line x1="447.0" y1="146.0" x2="450.0" y2="146.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="444.0" y="150.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;">17.6</text><line x1="447.0" y1="120.9" x2="450.0" y2="120.9" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="444.0" y="124.9" text-anchor="end" fill="var(--muted)" style="font-size:10px;">20</text><line x1="450.0" y1="120.9" x2="630.0" y2="120.9" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="5 4" stroke-linecap="round"/><text x="465.0" y="114.9" text-anchor="start" fill="var(--muted)" style="font-size:10px;">DC: 20 V</text><polyline points="450.0,330.0 450.8,330.0 451.5,330.0 452.2,330.0 453.0,330.0 453.8,330.0 454.5,330.0 455.2,330.0 456.0,330.0 456.8,330.0 457.5,330.0 458.2,330.0 459.0,330.0 459.8,330.0 460.5,330.0 461.2,330.0 462.0,330.0 462.8,330.0 463.5,330.0 464.2,330.0 465.0,246.4 465.8,246.4 466.5,246.4 467.2,246.4 468.0,246.4 468.8,246.4 469.5,246.4 470.2,246.4 471.0,246.4 471.8,246.4 472.5,246.4 473.2,246.4 474.0,246.4 474.8,246.4 475.5,246.4 476.2,246.4 477.0,246.4 477.8,246.4 478.5,246.4 479.2,246.4 480.0,246.4 480.8,246.4 481.5,246.4 482.2,246.4 483.0,246.4 483.8,246.4 484.5,246.4 485.2,246.4 486.0,246.4 486.8,246.4 487.5,246.4 488.2,246.4 489.0,246.4 489.8,246.4 490.5,246.4 491.2,246.4 492.0,246.4 492.8,246.4 493.5,246.4 494.2,246.4 495.0,246.4 495.8,246.4 496.5,246.4 497.2,246.4 498.0,246.4 498.8,246.4 499.5,246.4 500.2,246.4 501.0,246.4 501.8,246.4 502.5,246.4 503.2,246.4 504.0,246.4 504.8,246.4 505.5,246.4 506.2,246.4 507.0,246.4 507.8,246.4 508.5,246.4 509.2,246.4 510.0,246.4 510.8,246.4 511.5,246.4 512.2,246.4 513.0,246.4 513.8,246.4 514.5,246.4 515.2,246.4 516.0,246.4 516.8,246.4 517.5,246.4 518.2,246.4 519.0,246.4 519.8,246.4 520.5,246.4 521.2,246.4 522.0,246.4 522.8,246.4 523.5,246.4 524.2,246.4 525.0,246.4 525.8,246.4 526.5,246.4 527.2,246.4 528.0,246.4 528.8,246.4 529.5,246.4 530.2,246.4 531.0,246.4 531.8,246.4 532.5,246.4 533.2,246.4 534.0,246.4 534.8,246.4 535.5,246.4 536.2,246.4 537.0,246.4 537.8,246.4 538.5,246.4 539.2,246.4 540.0,246.4 540.8,246.4 541.5,246.4 542.2,246.4 543.0,246.4 543.8,246.4 544.5,246.4 545.2,246.4 546.0,246.4 546.8,246.4 547.5,246.4 548.2,246.4 549.0,246.4 549.8,246.4 550.5,246.4 551.2,246.4 552.0,246.4 552.8,246.4 553.5,246.4 554.2,246.4 555.0,146.0 555.8,146.0 556.5,146.0 557.2,146.0 558.0,146.0 558.8,146.0 559.5,146.0 560.2,146.0 561.0,146.0 561.8,146.0 562.5,146.0 563.2,146.0 564.0,146.0 564.8,146.0 565.5,146.0 566.2,146.0 567.0,146.0 567.8,146.0 568.5,146.0 569.2,146.0 570.0,146.0 570.8,146.0 571.5,146.0 572.2,146.0 573.0,146.0 573.8,146.0 574.5,146.0 575.2,146.0 576.0,146.0 576.8,146.0 577.5,146.0 578.2,146.0 579.0,146.0 579.8,146.0 580.5,146.0 581.2,146.0 582.0,146.0 582.8,146.0 583.5,146.0 584.2,146.0 585.0,146.0 585.8,146.0 586.5,146.0 587.2,146.0 588.0,146.0 588.8,146.0 589.5,146.0 590.2,146.0 591.0,146.0 591.8,146.0 592.5,146.0 593.2,146.0 594.0,146.0 594.8,146.0 595.5,146.0 596.2,146.0 597.0,146.0 597.8,146.0 598.5,146.0 599.2,146.0 600.0,146.0 600.8,146.0 601.5,146.0 602.2,146.0 603.0,146.0 603.8,146.0 604.5,146.0 605.2,146.0 606.0,146.0 606.8,146.0 607.5,146.0 608.2,146.0 609.0,146.0 609.8,146.0 610.5,146.0 611.2,146.0 612.0,146.0 612.8,146.0 613.5,146.0 614.2,146.0 615.0,146.0 615.8,146.0 616.5,146.0 617.2,146.0 618.0,146.0 618.8,146.0 619.5,146.0 620.2,146.0 621.0,146.0 621.8,146.0 622.5,146.0 623.2,146.0 624.0,146.0 624.8,146.0 625.5,146.0 626.2,146.0 627.0,146.0 627.8,146.0 628.5,146.0 629.2,146.0 630.0,146.0" fill="none" stroke="var(--accent)" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><circle cx="570.0" cy="146.0" r="4.0" fill="var(--hi)" stroke="none"/><text x="572.0" y="164.0" text-anchor="middle" fill="var(--hi)" style="font-size:10.5px;">17.6 V</text><line x1="450.0" y1="330.0" x2="450.0" y2="333.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="450.0" y="344.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">0</text><line x1="480.0" y1="330.0" x2="480.0" y2="333.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="480.0" y="344.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">2</text><line x1="510.0" y1="330.0" x2="510.0" y2="333.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="510.0" y="344.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">4</text><line x1="540.0" y1="330.0" x2="540.0" y2="333.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="540.0" y="344.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">6</text><line x1="570.0" y1="330.0" x2="570.0" y2="333.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="570.0" y="344.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">8</text><line x1="600.0" y1="330.0" x2="600.0" y2="333.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="600.0" y="344.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">10</text><line x1="630.0" y1="330.0" x2="630.0" y2="333.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="630.0" y="344.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">12</text><text x="634.0" y="358.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;">t (μs)</text><text x="450.0" y="372.0" text-anchor="start" fill="var(--muted)" style="font-size:11px;">junction, from line 1: Γ<tspan baseline-shift="sub" style="font-size:9px">12</tspan> = −0.2, τ<tspan baseline-shift="sub" style="font-size:9px">12</tspan> = 0.8</text><text x="450.0" y="390.0" text-anchor="start" fill="var(--muted)" style="font-size:11px;">junction, from line 2: Γ<tspan baseline-shift="sub" style="font-size:9px">21</tspan> = +0.2, τ<tspan baseline-shift="sub" style="font-size:9px">21</tspan> = 1.2</text></svg>
<figcaption><strong>The variant's bounce diagram across both lines (left) and the junction voltage (right).</strong> Line 1 (0–150 m) takes 1 μs, line 2 (150–600 m) takes 3 μs. The matched generator absorbs the waves that return to z = 0. The junction steps to 8 V at 1 μs and to 17.6 V at 7 μs; the next change comes at 13 μs. The record on the right comes from a time-stepping simulation of the circuit.</figcaption>
</figure>

**$V(\ell_1, 8\ \mu\text{s}) = 17.6$ V.**

### (d) The DC load voltage

As $t\to\infty$ both lines are just pairs of wires ([[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#5-step-inputs-and-the-dc-limit|Lecture 28 §5]]). The far end is open, so no current flows, $R_g$ drops nothing, and

$$
V_L(\infty) = V_0 = 20\ \text{V}.
$$

The junction staircase (8, 17.6, then $+1.92$ at 13 μs, $+0.384$ at 19 μs, …) climbs toward the same 20 V: the steps form a geometric series with ratio $\Gamma_{21}\Gamma_L = 0.2$, and $8 + 9.6/(1 - 0.2) = 20$ V.

**$V_L(\infty) = 20$ V.**

### (e) A resistor that matches the junction

$\Gamma_{12} = 0$ needs the arriving wave to see exactly $Z_1 = 60\ \Omega$ ([[4-transmission-lines/30-multi-line-circuits#4-resistors-at-a-junction|Lecture 30 §4]]). Right now it sees $Z_2 = 40\ \Omega$, too little.

- A resistor **in series** adds to what the wave sees: $R + Z_2$. Choose $R = Z_1 - Z_2 = 20\ \Omega$: $20 + 40 = 60\ \Omega$. This works.
- A resistor **across** the junction puts $R$ in parallel with $Z_2$: $R\parallel Z_2<Z_2 = 40\ \Omega$. That can only make things worse.

Option by option:

- **A. Wrong.** $120\parallel40 = 30\ \Omega$. (120 Ω is $Z_1Z_2/\lvert Z_2 - Z_1\rvert$, the shunt that would match if $Z_2$ were larger than $Z_1$.)
- **B. Right.** $R + Z_2 = 20 + 40 = 60\ \Omega = Z_1$.
- **C. Wrong.** $R_L$ controls only the echo from the far end. The junction echo depends on the impedance the wave sees at the junction, which a resistor there changes.
- **D. Wrong.** $60\parallel40 = 24\ \Omega$.
- **E. Wrong.** $20\parallel40 = 13.3\ \Omega$. 20 Ω is the right value but in the wrong place: across instead of in series.

**B.**

### (f) The five statements

- **A. True.** Power goes as $V^2/Z$. Into a higher impedance, $\tau>1$ but the transmitted power is $\tau^2Z_1/Z_2 = 1 - \Gamma^2\le1$ of the incident power. Example: $Z_2 = 3Z_1$ gives $\tau = 1.5$ and $1.5^2/3 = 0.75$ transmitted, $\Gamma^2 = 0.25$ reflected.
- **B. True.** The reflected wave travels toward $-z$ on line 1, so its current is $-V^-/Z_1 = -\Gamma_{12}V^+/Z_1$, which is $-\Gamma_{12}$ times the incident current $V^+/Z_1$. Here: $+0.2$ times.
- **C. True.** At DC every point of line 2 is at the same voltage (here 20 V at both the junction and the load).
- **D. True.** $\Gamma_{12} = (Z_2 - Z_1)/(Z_2 + Z_1) = 0$ whatever the speeds; speeds set only the timing.
- **E. False.** It travels from line 2 into line 1, so it uses $\tau_{21} = 1.2$, not $\tau_{12} = 0.8$. Part (c) used $\tau_{21}$ at 7 μs.

**Select A, B, C and D.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\Gamma_{12}$ | −0.2 |
| (a) | $\tau_{12}$ | 0.8 |
| (a) | $\Gamma_{21}$ | 0.2 |
| (a) | $\tau_{21}$ | 1.2 |
| (b) | transmitted onto line 2 | 8 V |
| (b) | reflected onto line 1 | −2 V |
| (c) | $V(\ell_1, 8\ \mu\text{s})$ | 17.6 V |
| (d) | $V_L(\infty)$ | 20 V |
| (e) | matching resistor | B: 20 Ω in series |
| (f) | true statements | A, B, C, D |

## Traps

> [!trap] What this question is built to catch
> - **Subscripts follow the wave.** $\Gamma_{12}$ is for a wave arriving from line 1: "far side minus arriving side". A wave coming back from line 2 uses $\Gamma_{21}$ and $\tau_{21}$ (statement E).
> - **Each end sees its own line.** $\tau_g$ and $\Gamma_g$ use $Z_1$; $\Gamma_L$ uses $Z_2$. Here $R_g = Z_1$ makes the generator matched, so waves returning to $z = 0$ vanish.
> - **Two transit times.** The echo from the load reaches the junction at $T_1 + 2T_2 = 7\ \mu$s, not at $3T_1$. Stopping after the first split gives 8 V for (c).
> - **Junction voltage steps by $\tau w$.** Adding the arriving voltage $w$ itself (8 + 8 = 16 V) forgets the reflected part; the junction voltage is arriving plus reflected, $(1 + \Gamma_{21})w$.
> - **Current coefficients.** Reflected over incident current is $-\Gamma_{12}$; transmitted over incident current is $\tau_{12}Z_1/Z_2 = 1.2$ here, not $\tau_{12}$.
> - **Series or shunt.** A series resistor raises what the wave sees, a shunt lowers it. The DC answer has no $Z$ in it at all.

## How the variants differ

`server.py` randomizes:

- **The lines.** $Z_1\in\{50, 60, 75, 100\}\ \Omega$ and $Z_2 = Z_1$ times $\tfrac13$, $\tfrac12$, $\tfrac23$, $\tfrac32$, 2 or 3. Transit times $T_1\ne T_2$ from 1, 2, 3 μs; speeds 100 to 300 m/μs, so the lengths change but the timing does not.
- **The ends.** $R_g = Z_1$ times $\tfrac13$, $\tfrac12$, 1, 2 or 3 (with $\Gamma_g\ne0$ the echoes returning to $z = 0$ are re-launched toward the junction with $\Gamma_g$); $R_L = Z_2$ times $\tfrac13$ to 3, or (about one variant in eight) open. $V_0$ from 10 to 36 V.
- **A shunt resistor across the junction** (four variants in ten): $R = Z_2/2$, $Z_2$, $2Z_2$, $3Z_2$ or $Z_1$. Then a wave from line 1 sees $R\parallel Z_2$ and one from line 2 sees $R\parallel Z_1$; $\tau = 1 + \Gamma$ still holds at the node, but $\Gamma_{21}\ne-\Gamma_{12}$, the power statement becomes false (the resistor absorbs some), and the DC load voltage is $V_0(R\parallel R_L)/(R_g + R\parallel R_L)$. Part (e) then asks for the resistor after the shunt is removed.
- **The time in (c)** lies after both second-order arrivals at the junction, $3T_1$ (from the generator) and $T_1 + 2T_2$ (from the load), and before the next arrival, so at least one echo is always included; the DC value and the next level are never accepted.
- **Part (e).** If $Z_2<Z_1$ (this variant), a series resistor $Z_1 - Z_2$; if $Z_2>Z_1$, a shunt $Z_1Z_2/(Z_2 - Z_1)$. The wrong options: the other connection, the right value in the wrong place, $Z_1$ across the junction, and "none".
- **The five statements in (f)**, from twelve: $\Gamma_{21} = -\Gamma_{12}$ (true without a shunt); $\tau_{12} = 1 + \Gamma_{12}$ (true); $\tau>1$ does not violate energy conservation (true); reflected plus transmitted power equals incident (true without a shunt); $\tau_{12}\tau_{21} = 1$ (false: $1 - \Gamma_{12}^2$); the speeds enter $\Gamma$ and $\tau$ (false); equal $Z$ means no reflection whatever the speeds (true); $\tau_g$, $\Gamma_g$ with $Z_1$ and $\Gamma_L$ with $Z_2$ (true); a returning wave uses $\tau_{12}$ (false); transmitted current is $\tau_{12}$ times incident (false); junction voltage equals load voltage at DC (true); reflected current is $-\Gamma_{12}$ times incident (true).

## Related

- [[4-transmission-lines/30-multi-line-circuits#1-a-junction-between-two-lines|Lecture 30 §1: a junction between two lines]]
- [[4-transmission-lines/30-multi-line-circuits#2-a-bounce-diagram-across-two-lines|Lecture 30 §2: a bounce diagram across two lines]]
- [[4-transmission-lines/30-multi-line-circuits#4-resistors-at-a-junction|Lecture 30 §4: resistors at a junction]]
- [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams#5-step-inputs-and-the-dc-limit|Lecture 28 §5: the DC limit]]
- [[concepts/bounce-diagram|Bounce diagram]] · [[concepts/reflection-and-transmission|Reflection and transmission]]
- [[practice/30-multi-line-circuits|Practice — Lecture 30]], especially [[practice/30-multi-line-circuits#301-coefficients-both-ways|30.1 Coefficients both ways]], [[practice/30-multi-line-circuits#302-junction-facts|30.2 Junction facts]] and [[practice/30-multi-line-circuits#307-a-series-resistor-in-the-splice|30.7 A series resistor in the splice]]
- Worked problem: [[problems/echoes-trapped-on-the-second-line|Echoes trapped on the second line]]
- [[0-toolkit/09-lectures-21-30-summary#8-bounce-diagrams-lectures-2830|Lectures 21–30 summary §8: bounce diagrams]] · [[exams/exam-3|Exam 3]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
