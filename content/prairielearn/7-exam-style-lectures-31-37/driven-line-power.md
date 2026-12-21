---
title: "A driven line: input impedance, power, and the load's voltage and current"
description: "Worked variant (seed 1082) of the PrairieLearn question `driven-line-power`: a generator with internal resistance drives a 0.3λ line ending in a complex load; find Z_in, the input phasors, the power and its share of the available power, |V⁺|, and the load's voltage and current."
tags: [prairielearn, worked-variant, transmission-lines, final-exam]
aliases: ["driven-line-power"]
---

This is the PrairieLearn question `transmission-lines/driven-line-power`. It is the zone "A driven line and its power" in **Practice 9 · Final review** and in **Practice Exam 3 · Final practice exam**. It draws on [[4-transmission-lines/35-smith-chart-examples|Lecture 35]] (carrying a load to the input on the chart) and [[4-transmission-lines/37-average-power-and-quarter-wave-matching|Lecture 37]] (average power on a lossless line). This page solves one variant, seed 1082. The variants on [pl.vops.ch](https://pl.vops.ch) have other numbers: $Z_0$, the load, the line length, the source voltage, and whether $R_g$ equals $Z_0$ (a matched source) or not. Part (f) also shows a different five of its nine statements each time.

## The variant (seed 1082)

A sinusoidal generator with open-circuit voltage phasor $\tilde V_g = 2\angle0^\circ\ \mathrm{V}$ (peak value) and internal resistance $R_g = 25\ \Omega$ drives a lossless line with $Z_0 = 50\ \Omega$ and length $\ell = 0.3\lambda$. The line ends in a load $Z_L = 100 - j20\ \Omega$.

<figure class="ece-fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 170" width="680" height="170" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:14px"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><circle cx="135.0" cy="90.0" r="16.0" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M127,90 q4,-8 8,0 t8,0" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><path d="M135,74 V50 H165 l5,-8 10,16 10,-16 10,16 10,-16 10,16 5,-8 H260" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><path d="M135,106 V130 H260" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><line x1="260.0" y1="50.0" x2="545.0" y2="50.0" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><line x1="260.0" y1="130.0" x2="545.0" y2="130.0" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><path d="M545,50 V72 M545,108 V130" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="535.0" y="72.0" width="20.0" height="36.0" rx="0" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="260.0" cy="50.0" r="3.5" fill="currentColor" stroke="none" stroke-width="1.5"/><circle cx="260.0" cy="130.0" r="3.5" fill="currentColor" stroke="none" stroke-width="1.5"/><circle cx="545.0" cy="50.0" r="3.5" fill="currentColor" stroke="none" stroke-width="1.5"/><circle cx="545.0" cy="130.0" r="3.5" fill="currentColor" stroke="none" stroke-width="1.5"/><text x="113.0" y="95.0" text-anchor="end" fill="currentColor" style="font-size:13px;">V<tspan baseline-shift="sub" style="font-size:9.4px">g</tspan> = 2∠0° V</text><text x="200.0" y="34.0" text-anchor="middle" fill="currentColor" style="font-size:13px;">R<tspan baseline-shift="sub" style="font-size:9.4px">g</tspan> = 25 Ω</text><text x="402.5" y="95.0" text-anchor="middle" fill="var(--accent)" style="font-size:13px;">Z₀ = 50 Ω,  ℓ = 0.3λ</text><text x="563.0" y="95.0" text-anchor="start" fill="currentColor" style="font-size:13px;">Z<tspan baseline-shift="sub" style="font-size:9.4px">L</tspan> = 100 − j20 Ω</text><text x="260.0" y="152.0" text-anchor="middle" fill="var(--muted)" style="font-size:12px;">input</text><text x="545.0" y="152.0" text-anchor="middle" fill="var(--muted)" style="font-size:12px;">load</text><text x="268.0" y="95.0" text-anchor="start" fill="var(--hi)" style="font-size:12px;">Ṽ<tspan baseline-shift="sub" style="font-size:8.6px">in</tspan></text><line x1="264.0" y1="58.0" x2="264.0" y2="122.0" stroke="var(--hi)" stroke-width="1.0" stroke-dasharray="2 3" stroke-linecap="round"/></svg><figcaption>The circuit of this variant (redrawn from the question's sketch with the numbers filled in). Seen from the generator, the line and its load are one impedance Z<sub>in</sub> across the input terminals.</figcaption></figure>

$\tilde V_{\text{in}}$ and $\tilde I_{\text{in}}$ are the voltage across the input terminals of the line and the current into them. Give the phase of $\tilde V_{\text{in}}$ between $-180^\circ$ and $180^\circ$.

**(a)** Find the input impedance of the line: $\mathrm{Re}\,Z_{\text{in}}$ and $\mathrm{Im}\,Z_{\text{in}}$, in $\Omega$.

**(b)** Find the input voltage phasor and the magnitude of the input current: $\lvert\tilde V_{\text{in}}\rvert$ in V, $\angle\tilde V_{\text{in}}$ in degrees, $\lvert\tilde I_{\text{in}}\rvert$ in mA.

**(c)** Find the time-average power delivered to the load, $\langle P_L\rangle$ in mW, and express it as a percentage of the largest power this generator could deliver to any load (its available power), in %.

**(d)** Find the amplitude of the wave travelling toward the load, $\lvert V^+\rvert$ in V.

**(e)** Find the magnitudes of the load voltage and of the load current: $\lvert\tilde V_L\rvert$ in V, $\lvert\tilde I_L\rvert$ in mA.

**(f)** Select every true statement about this circuit. PrairieLearn shows five of the nine statements below, picked at random, with between one and four of them true:

1. The time-average power absorbed by the load equals the time-average power entering the line at its input.
2. $\lvert\Gamma(d)\rvert$ is the same at the input of the line as at the load.
3. Doubling the amplitude of $\tilde V_g$ quadruples the power delivered to the load.
4. Making the line $\lambda/2$ longer leaves $Z_{\text{in}}$, and so the delivered power, unchanged.
5. The time-average power entering the line is $\tfrac12\lvert\tilde I_{\text{in}}\rvert^2\,\mathrm{Re}\{Z_{\text{in}}\}$.
6. The time-average power entering the line is $\lvert V^+\rvert^2/2Z_0$.
7. Making the line $\lambda/4$ longer leaves $Z_{\text{in}}$ unchanged.
8. The time-average power entering the line is $\tfrac12\lvert\tilde V_{\text{in}}\rvert\,\lvert\tilde I_{\text{in}}\rvert$.
9. If the load were replaced by an open circuit, the generator would still deliver time-average power to the line.

Try it yourself first, with a Smith chart for (a), then read on.

## The plan

> [!recipe] A driven line, from the load to the source and back
> 1. **Carry the load to the input.** Normalize, find $\Gamma_L$, turn it $720^\circ\cdot\ell/\lambda$ clockwise, read $z_{\text{in}}$, multiply by $Z_0$.
> 2. **Solve the source end as a lumped circuit.** The line and load are now just $Z_{\text{in}}$ in series with $R_g$: $\tilde I_{\text{in}} = \tilde V_g/(R_g+Z_{\text{in}})$, $\tilde V_{\text{in}} = Z_{\text{in}}\tilde I_{\text{in}}$.
> 3. **Power at the input.** $\langle P\rangle = \tfrac12\lvert\tilde I_{\text{in}}\rvert^2\,\mathrm{Re}\,Z_{\text{in}}$ (peak phasors). The line is lossless, so all of it reaches the load. Compare with the available power $\lvert\tilde V_g\rvert^2/8R_g$.
> 4. **Back to the waves.** $\langle P\rangle = \lvert V^+\rvert^2(1-\lvert\Gamma_L\rvert^2)/2Z_0$ gives $\lvert V^+\rvert$.
> 5. **The load.** $\lvert\tilde V_L\rvert = \lvert V^+\rvert\,\lvert1+\Gamma_L\rvert$ and $\lvert\tilde I_L\rvert = \lvert\tilde V_L\rvert/\lvert Z_L\rvert$. Check that $\tfrac12\lvert\tilde I_L\rvert^2R_L$ gives the same power.

## Solution

### (a) The input impedance

The generator does not care that there is a line. It only sees the impedance across its terminals, so find that first.

Normalize the load by the line's $Z_0$:

$$
z_L = \frac{Z_L}{Z_0} = \frac{100 - j20}{50} = 2 - j0.4 .
$$

Its reflection coefficient ([[4-transmission-lines/34-line-termination#5-converting-between-impedance-and-reflection-slide-6|Lecture 34 §5]]):

$$
\Gamma_L = \frac{z_L - 1}{z_L + 1} = \frac{1 - j0.4}{3 - j0.4} = 0.345 - j0.087 = 0.356\angle{-14.2^\circ}.
$$

Moving a distance $d$ toward the generator multiplies $\Gamma$ by $e^{-j2\beta d}$. At the input, $d = \ell = 0.3\lambda$, so the angle drops by

$$
2\beta\ell = 720^\circ\cdot\frac{\ell}{\lambda} = 720^\circ\times0.3 = 216^\circ \quad\text{(clockwise on the chart)}.
$$

The magnitude stays $0.356$; the angle becomes $-14.2^\circ - 216^\circ = -230.2^\circ$, which is the same direction as $+129.8^\circ$:

$$
\Gamma_{\text{in}} = 0.356\angle129.8^\circ = -0.228 + j0.273 .
$$

Turn it back into an impedance:

$$
z_{\text{in}} = \frac{1+\Gamma_{\text{in}}}{1-\Gamma_{\text{in}}} = \frac{0.772 + j0.273}{1.228 - j0.273} = 0.552 + j0.346 .
$$

On a printed chart: the radius through $z_L$ meets the WTG scale at $0.270\lambda$; add $0.3\lambda$ to get $0.570\lambda$, which is $0.070\lambda$ after taking off $0.5\lambda$. The radius at $0.070\lambda$ cuts the $\lvert\Gamma\rvert = 0.356$ circle at $z_{\text{in}} \approx 0.55 + j0.35$.

<figure class="ece-fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 400" width="680" height="400" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:14px"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><path d="M356.0,200.0 L355.6,189.5 L354.9,182.6 L353.8,175.7 L352.3,168.9 L350.5,162.1 L348.4,155.5 L345.9,149.0 L341.5,139.5 L338.1,133.3 L334.5,127.4 L330.5,121.6 L326.3,116.1 L321.8,110.8 L316.9,105.7 L311.9,100.9 L306.6,96.4 L298.2,90.1 L292.3,86.3 L286.3,82.8 L280.1,79.7 L273.7,76.8 L267.2,74.3 L260.5,72.2 L253.8,70.4 L247.0,68.9 L236.6,67.4 L229.6,66.8 L222.7,66.7 L215.7,66.8 L208.7,67.4 L201.8,68.3 L194.9,69.6 L184.8,72.2 L178.2,74.3 L171.6,76.8 L165.3,79.7 L159.0,82.8 L153.0,86.3 L147.1,90.1 L138.8,96.4 L133.4,100.9 L128.4,105.7 L123.6,110.8 L119.0,116.1 L114.8,121.6 L110.8,127.4 L107.2,133.3 L103.9,139.5 L99.5,149.0 L97.0,155.5 L94.8,162.1 L93.0,168.9 L91.6,175.7 L90.1,186.1 L89.5,193.0 L89.3,200.0 L89.5,207.0 L90.1,213.9 L91.0,220.9 L92.2,227.7 L94.8,237.9 L97.0,244.5 L99.5,251.0 L102.3,257.4 L105.5,263.6 L109.0,269.7 L112.8,275.5 L116.9,281.2 L121.3,286.6 L128.4,294.3 L133.4,299.1 L138.8,303.6 L144.3,307.9 L150.0,311.8 L159.0,317.2 L165.3,320.3 L171.6,323.2 L178.2,325.7 L184.8,327.8 L191.5,329.6 L198.4,331.1 L205.3,332.2 L212.2,332.9 L222.7,333.3 L229.6,333.2 L236.6,332.6 L243.5,331.7 L250.4,330.4 L260.5,327.8 L267.2,325.7 L273.7,323.2 L280.1,320.3 L286.3,317.2 L292.3,313.7 L298.2,309.9 L306.6,303.6 L311.9,299.1 L316.9,294.3 L321.8,289.2 L326.3,283.9 L332.6,275.5 L336.4,269.7 L339.8,263.6 L343.0,257.4 L345.9,251.0 L348.4,244.5 L350.5,237.9 L353.1,227.7 L354.4,220.9 L355.3,213.9 L355.8,207.0 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.4,188.9 L353.7,177.8 L350.8,167.0 L347.9,159.2 L343.1,149.1 L337.2,139.6 L332.2,132.9 L324.8,124.6 L318.6,118.9 L309.7,112.1 L300.2,106.3 L290.2,101.5 L279.6,97.7 L268.8,95.1 L257.7,93.7 L249.3,93.3 L238.2,93.9 L227.2,95.7 L219.0,97.7 L208.5,101.5 L198.4,106.3 L191.2,110.5 L182.2,117.1 L173.9,124.6 L168.2,130.7 L161.4,139.6 L155.6,149.1 L150.8,159.2 L147.1,169.7 L144.5,180.6 L143.0,191.6 L142.7,200.0 L143.0,208.4 L144.5,219.4 L147.1,230.3 L150.8,240.8 L155.6,250.9 L161.4,260.4 L168.2,269.3 L173.9,275.4 L182.2,282.9 L191.2,289.5 L198.4,293.7 L208.5,298.5 L219.0,302.3 L229.9,304.9 L241.0,306.3 L249.3,306.7 L260.5,306.1 L268.8,304.9 L279.6,302.3 L290.2,298.5 L300.2,293.7 L307.4,289.5 L316.5,282.9 L324.8,275.4 L332.2,267.1 L338.8,258.1 L344.4,248.4 L347.9,240.8 L350.8,233.0 L353.7,222.2 L355.4,211.1 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.8,193.7 L354.7,185.4 L352.7,177.3 L349.9,169.4 L346.3,161.8 L341.9,154.7 L336.8,148.0 L332.6,143.4 L326.3,137.8 L321.3,134.1 L314.2,129.7 L306.6,126.1 L298.7,123.3 L292.6,121.7 L284.4,120.4 L276.0,120.0 L267.6,120.4 L261.4,121.3 L253.3,123.3 L245.4,126.1 L239.7,128.7 L232.4,132.9 L225.7,137.8 L219.4,143.4 L215.2,148.0 L210.1,154.7 L205.7,161.8 L202.1,169.4 L199.3,177.3 L197.7,183.4 L196.4,191.6 L196.0,200.0 L196.4,208.4 L197.7,216.6 L199.9,224.7 L202.1,230.6 L205.7,238.2 L210.1,245.3 L215.2,252.0 L219.4,256.6 L225.7,262.2 L232.4,267.1 L239.7,271.3 L245.4,273.9 L253.3,276.7 L261.4,278.7 L267.6,279.6 L276.0,280.0 L282.3,279.8 L290.6,278.7 L298.7,276.7 L306.6,273.9 L312.3,271.3 L319.6,267.1 L326.3,262.2 L332.6,256.6 L338.2,250.3 L343.1,243.6 L347.3,236.3 L349.9,230.6 L352.7,222.7 L354.7,214.6 L355.8,206.3 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.7,194.4 L354.8,188.9 L353.8,184.9 L351.9,179.6 L349.5,174.6 L346.6,169.8 L344.1,166.4 L340.4,162.3 L336.2,158.6 L332.9,156.0 L328.1,153.1 L323.1,150.7 L317.8,148.9 L312.4,147.6 L306.9,146.8 L302.7,146.7 L297.1,147.0 L292.9,147.6 L287.5,148.9 L282.3,150.7 L278.5,152.5 L273.6,155.3 L269.1,158.6 L265.0,162.3 L261.2,166.4 L257.9,171.0 L255.1,175.8 L253.4,179.6 L251.5,184.9 L250.2,190.3 L249.5,195.8 L249.3,200.0 L249.6,205.6 L250.5,211.1 L251.9,216.5 L253.4,220.4 L255.8,225.4 L258.7,230.2 L262.1,234.6 L265.0,237.7 L269.1,241.4 L273.6,244.7 L277.2,246.9 L282.3,249.3 L287.5,251.1 L292.9,252.4 L298.5,253.2 L302.7,253.3 L308.2,253.0 L313.8,252.2 L317.8,251.1 L323.1,249.3 L328.1,246.9 L331.7,244.7 L336.2,241.4 L340.4,237.7 L344.1,233.6 L346.6,230.2 L349.5,225.4 L351.9,220.4 L353.8,215.1 L354.8,211.1 L355.7,205.6 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.4,194.5 L354.0,189.8 L351.7,185.5 L348.2,181.1 L343.9,177.6 L339.5,175.4 L334.9,173.9 L329.3,173.3 L324.5,173.8 L319.1,175.4 L314.8,177.6 L310.5,181.1 L307.0,185.5 L304.7,189.8 L303.1,195.1 L302.7,200.0 L303.1,204.9 L304.7,210.2 L307.4,215.1 L310.5,218.9 L314.8,222.4 L319.1,224.6 L324.5,226.2 L329.3,226.7 L334.9,226.1 L339.5,224.6 L343.9,222.4 L348.2,218.9 L351.3,215.1 L354.0,210.2 L355.4,205.5 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M48.3,138.5 L66.8,145.9 L85.5,152.9 L104.7,159.5 L122.6,165.2 L144.0,171.4 L163.4,176.5 L184.2,181.3 L200.3,184.7 L216.4,187.7 L237.4,191.2 L257.1,193.9 L279.0,196.3 L297.4,197.8 L317.2,199.1 L336.6,199.8 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M48.3,261.5 L66.8,254.1 L85.5,247.1 L104.7,240.5 L122.6,234.8 L144.0,228.6 L163.4,223.5 L184.2,218.7 L200.3,215.3 L216.4,212.3 L237.4,208.8 L257.1,206.1 L279.0,203.7 L297.4,202.2 L317.2,200.9 L336.6,200.2 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M100.0,72.0 L111.1,86.0 L123.2,99.6 L136.4,112.7 L149.4,124.3 L158.8,132.0 L165.7,137.3 L181.2,148.1 L189.7,153.4 L198.6,158.6 L212.4,166.0 L226.6,172.7 L236.0,176.7 L245.4,180.3 L263.4,186.3 L271.9,188.7 L283.7,191.7 L300.9,195.2 L319.6,197.9 L337.9,199.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M100.0,328.0 L111.1,314.0 L123.2,300.4 L136.4,287.3 L149.4,275.7 L158.8,268.0 L165.7,262.7 L181.2,251.9 L189.7,246.6 L198.6,241.4 L212.4,234.0 L226.6,227.3 L236.0,223.3 L245.4,219.7 L263.4,213.7 L271.9,211.3 L283.7,208.3 L300.9,204.8 L319.6,202.1 L337.9,200.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M196.0,40.0 L196.2,47.6 L196.7,54.9 L197.5,62.0 L198.9,70.1 L200.7,78.3 L202.6,85.6 L205.4,93.9 L207.6,99.9 L210.4,106.3 L213.6,113.0 L217.4,120.0 L221.8,127.1 L226.7,134.2 L232.1,141.3 L241.3,151.5 L251.3,161.0 L258.3,166.7 L265.4,171.9 L272.5,176.5 L279.6,180.6 L286.4,184.1 L293.0,187.1 L299.2,189.6 L307.8,192.6 L315.4,194.8 L324.0,196.8 L332.6,198.3 L340.1,199.2 L347.9,199.8 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M196.0,360.0 L196.2,352.4 L196.7,345.1 L197.5,338.0 L198.9,329.9 L200.7,321.7 L202.6,314.4 L205.4,306.1 L207.6,300.1 L210.4,293.7 L213.6,287.0 L217.4,280.0 L221.8,272.9 L226.7,265.8 L232.1,258.7 L241.3,248.5 L251.3,239.0 L258.3,233.3 L265.4,228.1 L272.5,223.5 L279.6,219.4 L286.4,215.9 L293.0,212.9 L299.2,210.4 L307.8,207.4 L315.4,205.2 L324.0,203.2 L332.6,201.7 L340.1,200.8 L347.9,200.2 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M292.0,72.0 L288.7,76.7 L285.9,81.4 L283.4,86.3 L281.0,92.2 L279.5,96.7 L278.0,102.2 L276.8,108.6 L276.3,113.4 L276.0,118.6 L276.1,124.3 L276.7,130.3 L277.7,136.5 L280.4,146.1 L284.3,155.5 L289.4,164.4 L295.5,172.3 L299.8,176.9 L304.2,181.0 L308.7,184.5 L313.1,187.5 L317.3,190.0 L323.1,192.9 L328.4,195.1 L333.0,196.6 L338.1,198.0 L343.9,199.1 L349.8,199.8 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M292.0,328.0 L288.7,323.3 L285.9,318.6 L283.4,313.7 L281.0,307.8 L279.5,303.3 L278.0,297.8 L276.8,291.4 L276.3,286.6 L276.0,281.4 L276.1,275.7 L276.7,269.7 L277.7,263.5 L280.4,253.9 L284.3,244.5 L289.4,235.6 L295.5,227.7 L299.8,223.1 L304.2,219.0 L308.7,215.5 L313.1,212.5 L317.3,210.0 L323.1,207.1 L328.4,204.9 L333.0,203.4 L338.1,202.0 L343.9,200.9 L349.8,200.2 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M343.7,138.5 L338.6,141.2 L334.2,144.6 L330.6,148.5 L327.5,153.5 L325.3,158.9 L324.3,163.7 L324.0,168.9 L324.6,174.3 L326.2,179.5 L328.4,184.3 L331.2,188.3 L335.3,192.4 L340.1,195.8 L344.9,198.0 L350.2,199.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M343.7,261.5 L338.6,258.8 L334.2,255.4 L330.6,251.5 L327.5,246.5 L325.3,241.1 L324.3,236.3 L324.0,231.1 L324.6,225.7 L326.2,220.5 L328.4,215.7 L331.2,211.7 L335.3,207.6 L340.1,204.2 L344.9,202.0 L350.2,200.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><line x1="36.0" y1="200.0" x2="356.0" y2="200.0" stroke="currentColor" stroke-width="0.9" opacity="0.6" stroke-linecap="round"/><path d="M356.0,200.0 L355.8,191.6 L355.1,183.3 L353.3,170.8 L351.6,162.6 L349.4,154.6 L346.8,146.6 L343.8,138.8 L340.4,131.1 L336.6,123.7 L332.4,116.4 L327.9,109.4 L322.9,102.6 L317.7,96.1 L309.1,86.9 L303.1,81.1 L296.7,75.7 L290.0,70.6 L283.1,65.8 L276.0,61.4 L268.6,57.4 L257.2,52.2 L249.4,49.2 L241.4,46.6 L233.4,44.4 L225.2,42.7 L212.7,40.9 L204.4,40.2 L196.0,40.0 L187.6,40.2 L179.3,40.9 L166.8,42.7 L158.6,44.4 L150.6,46.6 L142.6,49.2 L134.8,52.2 L127.1,55.6 L119.7,59.4 L108.9,65.8 L102.0,70.6 L95.3,75.7 L88.9,81.1 L82.9,86.9 L77.1,92.9 L71.7,99.3 L66.6,106.0 L61.8,112.9 L57.4,120.0 L53.4,127.4 L48.2,138.8 L45.2,146.6 L42.6,154.6 L40.4,162.6 L38.7,170.8 L36.9,183.3 L36.2,191.6 L36.0,200.0 L36.2,208.4 L36.9,216.7 L38.0,225.0 L39.5,233.3 L42.6,245.4 L45.2,253.4 L48.2,261.2 L51.6,268.9 L55.4,276.3 L59.6,283.6 L64.1,290.6 L69.1,297.4 L74.3,303.9 L82.9,313.1 L88.9,318.9 L95.3,324.3 L102.0,329.4 L108.9,334.2 L116.0,338.6 L123.4,342.6 L134.8,347.8 L146.6,352.2 L154.6,354.5 L162.7,356.5 L171.0,358.0 L179.3,359.1 L187.6,359.8 L196.0,360.0 L208.6,359.5 L216.9,358.6 L225.2,357.3 L233.4,355.6 L241.4,353.4 L249.4,350.8 L257.2,347.8 L268.6,342.6 L276.0,338.6 L283.1,334.2 L290.0,329.4 L296.7,324.3 L303.1,318.9 L309.1,313.1 L314.9,307.1 L320.3,300.7 L325.4,294.0 L330.2,287.1 L334.6,280.0 L338.6,272.6 L343.8,261.2 L348.2,249.4 L350.5,241.4 L352.5,233.3 L354.0,225.0 L355.1,216.7 L355.8,208.4 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/><text x="38.0" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">0</text><text x="91.3" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">0.2</text><text x="144.7" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">0.5</text><text x="198.0" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">1</text><text x="251.3" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">2</text><text x="304.7" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">5</text><text x="35.8" y="136.7" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j0.2</text><text x="35.8" y="270.3" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j0.2</text><text x="91.8" y="64.6" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j0.5</text><text x="91.8" y="342.4" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j0.5</text><text x="196.0" y="29.9" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j1</text><text x="196.0" y="377.1" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j1</text><text x="300.2" y="64.6" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j2</text><text x="300.2" y="342.4" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j2</text><text x="356.2" y="136.7" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j5</text><text x="356.2" y="270.3" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j5</text><path d="M252.9,200.0 L252.8,195.5 L252.0,189.6 L250.6,183.8 L248.6,178.2 L246.0,172.8 L242.9,167.8 L240.2,164.2 L236.3,159.7 L231.8,155.8 L227.0,152.2 L223.2,150.0 L217.8,147.4 L213.6,145.8 L207.8,144.3 L202.0,143.4 L196.0,143.1 L191.5,143.2 L185.6,144.0 L179.8,145.4 L174.2,147.4 L170.2,149.3 L165.0,152.2 L160.2,155.8 L155.7,159.7 L152.7,163.0 L149.1,167.8 L146.0,172.8 L143.4,178.2 L141.8,182.4 L140.3,188.2 L139.4,194.0 L139.1,200.0 L139.2,204.5 L140.0,210.4 L141.4,216.2 L143.4,221.8 L145.3,225.8 L148.2,231.0 L151.8,235.8 L155.7,240.3 L159.0,243.3 L163.8,246.9 L168.8,250.0 L174.2,252.6 L178.4,254.2 L184.2,255.7 L190.0,256.6 L196.0,256.9 L202.0,256.6 L206.4,256.0 L212.2,254.6 L217.8,252.6 L221.8,250.7 L227.0,247.8 L231.8,244.2 L236.3,240.3 L239.3,237.0 L242.9,232.2 L246.0,227.2 L248.6,221.8 L250.2,217.6 L251.7,211.8 L252.6,206.0 L252.9,200.0" fill="none" stroke="var(--accent)" stroke-width="1.2" stroke-dasharray="4 3" stroke-linejoin="round" stroke-linecap="round"/><circle cx="251.2" cy="214.0" r="4.6" fill="var(--accent)" stroke="none" stroke-width="1.5"/><text x="259.2" y="228.0" text-anchor="start" fill="var(--accent)" style="font-size:11.5px;">z<tspan baseline-shift="sub" style="font-size:8.3px">L</tspan></text><path d="M251.2,214.0 L249.0,220.8 L246.8,225.7 L243.2,231.8 L238.8,237.5 L233.8,242.6 L229.6,246.0 L223.6,249.8 L217.1,252.9 L210.3,255.1 L203.3,256.5 L196.2,256.9 L190.8,256.7 L185.5,256.0 L178.6,254.2 L171.9,251.6 L165.7,248.2 L161.3,245.1 L155.9,240.4 L151.1,235.0 L147.1,229.1 L143.8,222.8 L141.4,216.1 L139.8,209.1 L139.2,203.8 L139.2,196.6 L139.7,191.3 L141.3,184.3 L143.7,177.6 L146.9,171.2 L150.9,165.3 L154.4,161.2 L159.6,156.3" fill="none" stroke="var(--hi)" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M140.8,185.9 L140.9,185.8 L140.9,185.8 L140.9,185.7 L140.9,185.7 L140.9,185.7 L140.9,185.6 L140.9,185.6 L140.9,185.5 L140.9,185.5 L141.0,185.5 L141.0,185.4 L141.0,185.4 L141.0,185.3 L141.0,185.3 L141.0,185.3 L141.0,185.2 L141.0,185.2 L141.0,185.1 L141.1,185.1 L141.1,185.0 L141.1,185.0 L141.1,185.0 L141.1,184.9 L141.1,184.9 L141.1,184.8 L141.1,184.8 L141.1,184.8 L141.2,184.7 L141.2,184.7 L141.2,184.6 L141.2,184.6 L141.2,184.6 L141.2,184.5 L141.2,184.5 L141.2,184.4 L141.2,184.4 L141.3,184.3 L141.3,184.3 L141.3,184.3 L141.3,184.2 L141.3,184.2 L141.3,184.1 L141.3,184.1 L141.3,184.1 L141.4,184.0 L141.4,184.0 L141.4,183.9 L141.4,183.9 L141.4,183.9 L141.4,183.8 L141.4,183.8 L141.4,183.7 L141.4,183.7 L141.5,183.6 L141.5,183.6 L141.5,183.6 L141.5,183.5 L141.5,183.5 L141.5,183.4 L141.5,183.4 L141.5,183.4 L141.6,183.3 L141.6,183.3 L141.6,183.2 L141.6,183.2 L141.6,183.2 L141.6,183.1 L141.6,183.1 L141.6,183.0 L141.7,183.0 L141.7,183.0 L141.7,182.9 L141.7,182.9 L141.7,182.8 L141.7,182.8 L141.7,182.8 L141.8,182.7 L141.8,182.7 L141.8,182.6 L141.8,182.6" fill="none" stroke="var(--hi)" stroke-width="1.3" marker-end="url(#ah)" stroke-linejoin="round" stroke-linecap="round"/><circle cx="159.6" cy="156.3" r="4.6" fill="var(--hi)" stroke="none" stroke-width="1.5"/><text x="151.6" y="147.3" text-anchor="end" fill="var(--hi)" style="font-size:11.5px;">z<tspan baseline-shift="sub" style="font-size:8.3px">in</tspan></text><text x="408.0" y="40.0" text-anchor="start" fill="currentColor" style="font-size:11.2px;font-weight:600;">Z₀ = 50 Ω, Z<tspan baseline-shift="sub" style="font-size:8.1px">L</tspan> = 100 − j20 Ω, ℓ = 0.3λ</text><text x="408.0" y="67.0" text-anchor="start" fill="var(--accent)" style="font-size:11.2px;">z<tspan baseline-shift="sub" style="font-size:8.1px">L</tspan> = 2 − j0.4</text><text x="408.0" y="85.0" text-anchor="start" fill="var(--accent)" style="font-size:11.2px;">Γ<tspan baseline-shift="sub" style="font-size:8.1px">L</tspan> = 0.356 ∠ −14.2°</text><text x="408.0" y="103.0" text-anchor="start" fill="currentColor" style="font-size:11.2px;">WTG scale: 0.270λ</text><text x="408.0" y="130.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;">turn clockwise 720° × 0.3 = 216°</text><text x="408.0" y="148.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;">WTG: 0.270λ + 0.3λ → 0.070λ</text><text x="408.0" y="166.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;">Γ<tspan baseline-shift="sub" style="font-size:8.1px">in</tspan> = 0.356 ∠ 129.8°</text><text x="408.0" y="184.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;">z<tspan baseline-shift="sub" style="font-size:8.1px">in</tspan> = 0.552 + j0.346</text><text x="408.0" y="202.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;font-weight:600;">Z<tspan baseline-shift="sub" style="font-size:8.1px">in</tspan> = 27.6 + j17.3 Ω</text></svg><figcaption>Part (a) on the chart (computed). The load z<sub>L</sub> = 2 − j0.4 sits on the |Γ| = 0.356 circle. Moving 0.3λ toward the generator turns it 216° clockwise along that circle to z<sub>in</sub> = 0.552 + j0.346, above the axis: the input is inductive even though the load is capacitive.</figcaption></figure>

**Check by formula.** The line-impedance formula with $\tan\beta\ell = \tan108^\circ = -3.078$:

$$
Z_{\text{in}} = Z_0\,\frac{Z_L + jZ_0\tan\beta\ell}{Z_0 + jZ_L\tan\beta\ell} = 50\,\frac{100 - j173.9}{-11.55 - j307.8} = 27.6 + j17.3\ \Omega .
$$

De-normalize: $Z_{\text{in}} = 50\,(0.552 + j0.346)$.

**$\mathrm{Re}\,Z_{\text{in}} = 27.6\ \Omega$, $\mathrm{Im}\,Z_{\text{in}} = 17.3\ \Omega$.**

### (b) The input voltage and current

The source end is now an ordinary series circuit: $\tilde V_g$, then $R_g$, then $Z_{\text{in}}$. The total impedance is

$$
R_g + Z_{\text{in}} = 25 + 27.6 + j17.3 = 52.6 + j17.3\ \Omega = 55.37\angle18.2^\circ\ \Omega .
$$

The current is the source voltage over the total impedance:

$$
\tilde I_{\text{in}} = \frac{\tilde V_g}{R_g + Z_{\text{in}}} = \frac{2\angle0^\circ}{55.37\angle18.2^\circ\ \Omega} = 36.12\angle{-18.2^\circ}\ \mathrm{mA}.
$$

The input voltage is that current times $Z_{\text{in}} = 32.56\angle32.1^\circ\ \Omega$ (the voltage-divider result):

$$
\tilde V_{\text{in}} = \tilde I_{\text{in}}Z_{\text{in}} = (36.12\ \mathrm{mA})(32.56\ \Omega)\angle(-18.2^\circ + 32.1^\circ) = 1.176\angle13.9^\circ\ \mathrm{V}.
$$

The voltage leads the current by $32.1^\circ$ because $Z_{\text{in}}$ is inductive.

**$\lvert\tilde V_{\text{in}}\rvert = 1.176\ \mathrm{V}$, $\angle\tilde V_{\text{in}} = 13.9^\circ$, $\lvert\tilde I_{\text{in}}\rvert = 36.12\ \mathrm{mA}$.**

### (c) The power and its share of the available power

The phasors are peak values, so the time-average power into the input is ([[4-transmission-lines/37-average-power-and-quarter-wave-matching#1-average-power-slide-2|Lecture 37 §1]])

$$
\langle P\rangle = \tfrac12\mathrm{Re}\{\tilde V_{\text{in}}\tilde I_{\text{in}}^*\} = \tfrac12\lvert\tilde I_{\text{in}}\rvert^2\,\mathrm{Re}\,Z_{\text{in}} = \tfrac12(36.12\ \mathrm{mA})^2(27.6\ \Omega) = 18.01\ \mathrm{mW}.
$$

Only $\mathrm{Re}\,Z_{\text{in}}$ takes power; the reactive part just stores energy. The line is lossless, so the same $18.01\ \mathrm{mW}$ reaches the load.

The **available power** is the most this generator can give to any load. A source with a real internal resistance gives the most to a load equal to $R_g$ (the conjugate of $R_g$). Then half of $\tilde V_g$ falls across that load:

$$
P_{\text{av}} = \frac12\,\frac{(\lvert\tilde V_g\rvert/2)^2}{R_g} = \frac{\lvert\tilde V_g\rvert^2}{8R_g} = \frac{2^2}{8\times25}\ \mathrm{W} = 20\ \mathrm{mW}.
$$

So the load gets $18.01/20 = 0.900$ of it.

**$\langle P_L\rangle = 18.01\ \mathrm{mW}$, which is $90.0\%$ of the available power.**

### (d) The forward wave

On a lossless line the net power is what the forward wave brings minus what the reflected wave takes back (Lecture 37 §1):

$$
\langle P\rangle = \frac{\lvert V^+\rvert^2}{2Z_0}\big(1-\lvert\Gamma_L\rvert^2\big).
$$

Here $1-\lvert\Gamma_L\rvert^2 = 1-0.356^2 = 0.873$. Solve for $\lvert V^+\rvert$:

$$
\lvert V^+\rvert = \sqrt{\frac{2Z_0\langle P\rangle}{1-\lvert\Gamma_L\rvert^2}} = \sqrt{\frac{2\times50\ \Omega\times18.01\ \mathrm{mW}}{0.873}} = 1.436\ \mathrm{V}.
$$

**Check from the input end.** At the input the total voltage is $V^+e^{j\beta\ell}(1+\Gamma_{\text{in}})$, and $\lvert1+\Gamma_{\text{in}}\rvert = \lvert0.772 + j0.273\rvert = 0.819$. So $\lvert V^+\rvert = 1.176/0.819 = 1.436\ \mathrm{V}$. The two routes agree.

This source is not matched ($R_g = 25\ \Omega \ne Z_0$), so the shortcut $\lvert V^+\rvert = \lvert\tilde V_g\rvert/2$ does not apply. The generator first launches $\lvert\tilde V_g\rvert Z_0/(R_g+Z_0) = 1.333\ \mathrm{V}$, and the part of the reflected wave that it re-reflects ($\Gamma_g = (R_g-Z_0)/(R_g+Z_0) = -1/3$) changes the steady forward wave to $1.333/\lvert1-\Gamma_g\Gamma_{\text{in}}\rvert = 1.436\ \mathrm{V}$.

**$\lvert V^+\rvert = 1.436\ \mathrm{V}$.**

### (e) The load voltage and current

At the load ($d = 0$) the two waves add with the load's own reflection coefficient:

$$
\lvert\tilde V_L\rvert = \lvert V^+\rvert\,\lvert1+\Gamma_L\rvert = 1.436\times\lvert1.345 - j0.087\rvert = 1.436\times1.348 = 1.935\ \mathrm{V}.
$$

The load current follows from Ohm's law with $\lvert Z_L\rvert = \lvert100 - j20\rvert = 101.98\ \Omega$:

$$
\lvert\tilde I_L\rvert = \frac{\lvert\tilde V_L\rvert}{\lvert Z_L\rvert} = \frac{1.935\ \mathrm{V}}{101.98\ \Omega} = 18.98\ \mathrm{mA}.
$$

(Same result from the waves: $\lvert\tilde I_L\rvert = \lvert V^+\rvert\,\lvert1-\Gamma_L\rvert/Z_0 = 1.436\times0.661/50$.)

**Check the power at the load:** $\tfrac12\lvert\tilde I_L\rvert^2R_L = \tfrac12(18.98\ \mathrm{mA})^2(100\ \Omega) = 18.01\ \mathrm{mW}$, the same as at the input.

**$\lvert\tilde V_L\rvert = 1.935\ \mathrm{V}$, $\lvert\tilde I_L\rvert = 18.98\ \mathrm{mA}$.**

### (f) The statements

1. **True.** A lossless line stores energy but absorbs none on average. Parts (c) and (e) show it: $18.01\ \mathrm{mW}$ at both ends.
2. **True.** $\Gamma(d) = \Gamma_Le^{-j2\beta d}$ changes only its angle: $0.356$ at both ends in (a).
3. **True.** Everything in the circuit is linear, so every phasor doubles and the power, a square, goes up four times.
4. **True.** $\lambda/2$ more turns $\Gamma$ a full $360^\circ$, back to the same point, so $Z_{\text{in}}$ and everything at the source repeat.
5. **True.** $\tfrac12\mathrm{Re}\{\tilde V\tilde I^*\}$ with $\tilde V = Z_{\text{in}}\tilde I$ gives $\tfrac12\lvert\tilde I\rvert^2\,\mathrm{Re}\,Z_{\text{in}}$; the $\tfrac12$ is there because the phasors are peak values.
6. **False.** $\lvert V^+\rvert^2/2Z_0 = 20.62\ \mathrm{mW}$ is the incident power alone. The net power is $0.873$ of it, because $\Gamma_L \ne 0$.
7. **False.** $\lambda/4$ more is half a turn of the chart: it replaces $z_{\text{in}}$ by $1/z_{\text{in}}$, here $65.1 - j40.7\ \Omega$ instead of $27.6 + j17.3\ \Omega$.
8. **False.** That leaves out the power factor. $\tfrac12\lvert\tilde V_{\text{in}}\rvert\lvert\tilde I_{\text{in}}\rvert = 21.25\ \mathrm{mW}$; times $\cos32.1^\circ$ it is the true $18.01\ \mathrm{mW}$.
9. **False.** A lossless line ending in an open circuit has a purely imaginary input impedance, $-jZ_0\cot\beta\ell$, so no average power enters it.

In this variant statements 1–5 are true and 6–9 false. Tick the true ones among the five you are shown.

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\mathrm{Re}\,Z_{\text{in}}$ | $27.6\ \Omega$ |
| (a) | $\mathrm{Im}\,Z_{\text{in}}$ | $17.3\ \Omega$ |
| (b) | $\lvert\tilde V_{\text{in}}\rvert$ | $1.176\ \mathrm{V}$ |
| (b) | $\angle\tilde V_{\text{in}}$ | $13.9^\circ$ |
| (b) | $\lvert\tilde I_{\text{in}}\rvert$ | $36.12\ \mathrm{mA}$ |
| (c) | $\langle P_L\rangle$ | $18.01\ \mathrm{mW}$ |
| (c) | share of the available power | $90.0\%$ |
| (d) | $\lvert V^+\rvert$ | $1.436\ \mathrm{V}$ |
| (e) | $\lvert\tilde V_L\rvert$ | $1.935\ \mathrm{V}$ |
| (e) | $\lvert\tilde I_L\rvert$ | $18.98\ \mathrm{mA}$ |
| (f) | true statements | 1, 2, 3, 4, 5 (of those shown) |

## Traps

> [!trap] What this question is built to catch
> - **Turning the wrong way, or by $\beta\ell$.** Toward the generator is clockwise, by $720^\circ\cdot\ell/\lambda$ ($216^\circ$ here), not $360^\circ\cdot\ell/\lambda$.
> - **Forgetting $R_g$.** $\tilde V_{\text{in}}$ is not $\tilde V_g$: the source resistance and $Z_{\text{in}}$ form a divider.
> - **Dropping the $\tfrac12$, or the power factor.** With peak phasors $\langle P\rangle = \tfrac12\lvert\tilde I\rvert^2\,\mathrm{Re}\,Z$. $\tfrac12\lvert\tilde V\rvert\lvert\tilde I\rvert$ is too big when $Z_{\text{in}}$ is not real.
> - **Taking $\lvert V^+\rvert^2/2Z_0$ as the delivered power.** That is the incident power; the load gets $1-\lvert\Gamma_L\rvert^2$ of it.
> - **Assuming $\lvert V^+\rvert = \lvert\tilde V_g\rvert/2$.** That holds only for a matched source, $R_g = Z_0$. Here $R_g = 25\ \Omega$, so get $\lvert V^+\rvert$ from the power or from the input voltage.
> - **Available power is $\lvert\tilde V_g\rvert^2/8R_g$,** not $\lvert\tilde V_g\rvert^2/2R_g$ (that would be the source shorted through $R_g$).

## How the variants differ

`server.py` draws:

- $Z_0$ from 50, 75 and 100 Ω.
- A normalized load $z_L = r \pm jx$ with $r$ from 0.2 to 3 and $x$ from 0.4 to 2, either sign, so the load may be inductive or capacitive. It keeps only loads with $0.2 \le \lvert\Gamma_L\rvert \le 0.72$ and whole-ohm values of $Z_L$.
- The length $\ell/\lambda$ from 0.1, 0.125, 0.15, 0.2, 0.3, 0.35, 0.375, 0.4, 0.6, 0.625 and 0.7. A length above $0.5\lambda$ just goes round the chart more than once; subtract $0.5\lambda$ first.
- $R_g$: half the time $R_g = Z_0$ (a matched source), otherwise one of 25, 50, 75, 100, 150 Ω different from $Z_0$.
- $\lvert\tilde V_g\rvert$ from 2, 5, 10, 12 and 20 V.
- It rejects variants where $Z_{\text{in}}$ is almost real ($\cos\phi > 0.97$), where $z_{\text{in}}$ is very large or small, or where the phase of $\tilde V_{\text{in}}$ is near $0^\circ$ or $\pm180^\circ$.

The method is the same for every variant. Two things change. With a **matched source** ($R_g = Z_0$), part (d) has a shortcut: $\lvert V^+\rvert = \lvert\tilde V_g\rvert/2$ whatever the load, which checks the power route. When $z_{\text{in}}$ lands **below the axis** (capacitive), the voltage lags the current and $\angle\tilde V_{\text{in}}$ can come out negative. Part (f) shows five of the nine statements, and the true ones among them are always 1–5 above.

## Related

- [[4-transmission-lines/35-smith-chart-examples#4-example-1-from-the-load-to-the-input-impedance-and-admittance-slides-56-and-the-first-inked-chart|Lecture 35 §4: from the load to the input impedance]]
- [[4-transmission-lines/35-smith-chart-examples#10-recipe-and-traps-this-sites|Lecture 35 §10: the chart recipe]]
- [[4-transmission-lines/34-line-termination#3-key-definition-generalized-reflection-coefficient-slide-4|Lecture 34 §3: the generalized reflection coefficient]]
- [[4-transmission-lines/37-average-power-and-quarter-wave-matching#1-average-power-slide-2|Lecture 37 §1: average power]]
- [[concepts/time-average-power|Time-average power]] · [[concepts/smith-chart|Smith chart]] · [[concepts/line-impedance-and-reflection-coefficient|Line impedance and reflection coefficient]]
- [[practice/35-smith-chart-examples|Practice: Smith chart examples]] · [[practice/37-quarter-wave-matching|Practice: quarter-wave matching]]
- [[exams/final-practice#6-a-driven-line-and-its-power|Practice final, problem 6: a driven line and its power]]
- [[0-toolkit/10-lectures-31-37-summary#4-power-and-matching|Lectures 31–37 summary §4: power and matching]] · [[0-toolkit/10-lectures-31-37-summary#5-the-traps|§5: the traps]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
