---
title: "Quick-fire, Lectures 31–37: six short multiple-choice items on lines in steady state and the Smith chart"
description: "Worked variant (seed 502) of the PrairieLearn question `quickfire-lectures-31-37`: six one-relation items (a landmark of the chart, a half-wave line, a turn on the chart, the absorbed fraction from a VSWR, the power from V⁺ and Γ_L, the impedance at a voltage maximum), with every choice explained and the sixteen-item pool listed."
tags: [prairielearn, worked-variant, transmission-lines, smith-chart]
aliases: ["quickfire-mc-final"]
---

This is the PrairieLearn question `review/quickfire-lectures-31-37`. It is the first zone, "Quick-fire multiple choice (Lectures 31–37)", of **Practice 9 · Final review**, and the zone "Short answers (Lectures 31–37)" of **Practice Exam 3 · Final practice exam**. Its items come from every steady-state lecture: [[4-transmission-lines/31-periodic-oscillations-in-lossless-tl-circuits|Lecture 31]], [[4-transmission-lines/32-input-impedance-and-microwave-resonators|32]], [[4-transmission-lines/33-half-wave-and-quarter-wave-transformers|33]], [[4-transmission-lines/34-line-termination|34]], [[4-transmission-lines/35-smith-chart-examples|35]], [[4-transmission-lines/36-standing-waves-and-vswr|36]] and [[4-transmission-lines/37-average-power-and-quarter-wave-matching|37]]. This page solves one variant, seed 502. Each variant on [pl.vops.ch](https://pl.vops.ch) draws six of sixteen item types, with their own numbers, so yours will mostly show other items; the last section lists all sixteen with the relation each one tests.

## The variant (seed 502)

Six independent quick-fire items on lines in sinusoidal steady state (Lectures 31–37). Each has exactly one correct choice. Distances $d$ are measured from the load toward the generator, $\Gamma(d)$ is the voltage reflection coefficient at $d$, phasors are peak values, and lowercase $z$ and $y$ are normalized to the line's $Z_0$.

The choices are listed in the order the generator produced them; PrairieLearn may show them in another order.

**(1)** On the Smith chart (impedance grid), a purely reactive load $Z_L = jX$ (with $X$ finite and not zero) is plotted

- on the circle $r = 1$, off the horizontal axis
- on the horizontal axis, inside the outer circle and away from the centre
- at the centre of the chart
- on the outer circle, off the horizontal axis

**(2)** A lossless line with $Z_0 = 100\ \Omega$ is exactly half a wavelength long and ends in $Z_L = 20 - j60\ \Omega$. Its input impedance is

- $50 + j150\ \Omega$
- $100\ \Omega$
- $20 - j60\ \Omega$
- $20 + j60\ \Omega$

**(3)** On the Smith chart, moving a distance $3\lambda/8$ along a lossless line from the load toward the generator turns the point on its circle of constant $\lvert\Gamma\rvert$

- counter-clockwise by $135^\circ$
- clockwise by $270^\circ$
- clockwise by $135^\circ$
- counter-clockwise by $270^\circ$

**(4)** The VSWR measured on a lossless line is $1.5$. What percentage of the incident power is absorbed by the load?

- $4\%$
- $80\%$
- $66.7\%$
- $96\%$

**(5)** On a lossless line with $Z_0 = 50\ \Omega$ the wave travelling toward the load has amplitude $\lvert V^+\rvert = 4\ \mathrm{V}$ (peak), and the load has $\Gamma_L = 0.6\angle 40^\circ$. The time-average power absorbed by the load is

- $205\ \mathrm{mW}$
- $160\ \mathrm{mW}$
- $102\ \mathrm{mW}$
- $64\ \mathrm{mW}$

**(6)** The VSWR on a lossless line with $Z_0 = 50\ \Omega$ is $4$. At a voltage maximum the line impedance $Z(d)$ is

- $12.5\ \Omega$
- $50\ \Omega$
- $800\ \Omega$
- $200\ \Omega$

Try all six first, then read on.

## The plan

> [!recipe] One relation per item
> 1. **Name the relation** before you read the choices: a chart landmark, $\Gamma(d) = \Gamma_Le^{-j2\beta d}$, half and quarter waves, $S \leftrightarrow \lvert\Gamma\rvert$, the power formula.
> 2. **Compute the answer** from it, with units.
> 3. **Find it among the choices.** The wrong choices are the same relation with one slip: a missing factor of 2, the wrong sign or sense, $\lvert\Gamma\rvert$ instead of $\lvert\Gamma\rvert^2$, the value at the other extreme.
> 4. **If your number is not there,** look for the slip in your own work before guessing.

## Solution

<figure class="ece-fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 400" width="680" height="400" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:14px"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><path d="M356.0,200.0 L355.6,189.5 L354.9,182.6 L353.8,175.7 L352.3,168.9 L350.5,162.1 L348.4,155.5 L345.9,149.0 L341.5,139.5 L338.1,133.3 L334.5,127.4 L330.5,121.6 L326.3,116.1 L321.8,110.8 L316.9,105.7 L311.9,100.9 L306.6,96.4 L298.2,90.1 L292.3,86.3 L286.3,82.8 L280.1,79.7 L273.7,76.8 L267.2,74.3 L260.5,72.2 L253.8,70.4 L247.0,68.9 L236.6,67.4 L229.6,66.8 L222.7,66.7 L215.7,66.8 L208.7,67.4 L201.8,68.3 L194.9,69.6 L184.8,72.2 L178.2,74.3 L171.6,76.8 L165.3,79.7 L159.0,82.8 L153.0,86.3 L147.1,90.1 L138.8,96.4 L133.4,100.9 L128.4,105.7 L123.6,110.8 L119.0,116.1 L114.8,121.6 L110.8,127.4 L107.2,133.3 L103.9,139.5 L99.5,149.0 L97.0,155.5 L94.8,162.1 L93.0,168.9 L91.6,175.7 L90.1,186.1 L89.5,193.0 L89.3,200.0 L89.5,207.0 L90.1,213.9 L91.0,220.9 L92.2,227.7 L94.8,237.9 L97.0,244.5 L99.5,251.0 L102.3,257.4 L105.5,263.6 L109.0,269.7 L112.8,275.5 L116.9,281.2 L121.3,286.6 L128.4,294.3 L133.4,299.1 L138.8,303.6 L144.3,307.9 L150.0,311.8 L159.0,317.2 L165.3,320.3 L171.6,323.2 L178.2,325.7 L184.8,327.8 L191.5,329.6 L198.4,331.1 L205.3,332.2 L212.2,332.9 L222.7,333.3 L229.6,333.2 L236.6,332.6 L243.5,331.7 L250.4,330.4 L260.5,327.8 L267.2,325.7 L273.7,323.2 L280.1,320.3 L286.3,317.2 L292.3,313.7 L298.2,309.9 L306.6,303.6 L311.9,299.1 L316.9,294.3 L321.8,289.2 L326.3,283.9 L332.6,275.5 L336.4,269.7 L339.8,263.6 L343.0,257.4 L345.9,251.0 L348.4,244.5 L350.5,237.9 L353.1,227.7 L354.4,220.9 L355.3,213.9 L355.8,207.0 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.4,188.9 L353.7,177.8 L350.8,167.0 L347.9,159.2 L343.1,149.1 L337.2,139.6 L332.2,132.9 L324.8,124.6 L318.6,118.9 L309.7,112.1 L300.2,106.3 L290.2,101.5 L279.6,97.7 L268.8,95.1 L257.7,93.7 L249.3,93.3 L238.2,93.9 L227.2,95.7 L219.0,97.7 L208.5,101.5 L198.4,106.3 L191.2,110.5 L182.2,117.1 L173.9,124.6 L168.2,130.7 L161.4,139.6 L155.6,149.1 L150.8,159.2 L147.1,169.7 L144.5,180.6 L143.0,191.6 L142.7,200.0 L143.0,208.4 L144.5,219.4 L147.1,230.3 L150.8,240.8 L155.6,250.9 L161.4,260.4 L168.2,269.3 L173.9,275.4 L182.2,282.9 L191.2,289.5 L198.4,293.7 L208.5,298.5 L219.0,302.3 L229.9,304.9 L241.0,306.3 L249.3,306.7 L260.5,306.1 L268.8,304.9 L279.6,302.3 L290.2,298.5 L300.2,293.7 L307.4,289.5 L316.5,282.9 L324.8,275.4 L332.2,267.1 L338.8,258.1 L344.4,248.4 L347.9,240.8 L350.8,233.0 L353.7,222.2 L355.4,211.1 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.8,193.7 L354.7,185.4 L352.7,177.3 L349.9,169.4 L346.3,161.8 L341.9,154.7 L336.8,148.0 L332.6,143.4 L326.3,137.8 L321.3,134.1 L314.2,129.7 L306.6,126.1 L298.7,123.3 L292.6,121.7 L284.4,120.4 L276.0,120.0 L267.6,120.4 L261.4,121.3 L253.3,123.3 L245.4,126.1 L239.7,128.7 L232.4,132.9 L225.7,137.8 L219.4,143.4 L215.2,148.0 L210.1,154.7 L205.7,161.8 L202.1,169.4 L199.3,177.3 L197.7,183.4 L196.4,191.6 L196.0,200.0 L196.4,208.4 L197.7,216.6 L199.9,224.7 L202.1,230.6 L205.7,238.2 L210.1,245.3 L215.2,252.0 L219.4,256.6 L225.7,262.2 L232.4,267.1 L239.7,271.3 L245.4,273.9 L253.3,276.7 L261.4,278.7 L267.6,279.6 L276.0,280.0 L282.3,279.8 L290.6,278.7 L298.7,276.7 L306.6,273.9 L312.3,271.3 L319.6,267.1 L326.3,262.2 L332.6,256.6 L338.2,250.3 L343.1,243.6 L347.3,236.3 L349.9,230.6 L352.7,222.7 L354.7,214.6 L355.8,206.3 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.7,194.4 L354.8,188.9 L353.8,184.9 L351.9,179.6 L349.5,174.6 L346.6,169.8 L344.1,166.4 L340.4,162.3 L336.2,158.6 L332.9,156.0 L328.1,153.1 L323.1,150.7 L317.8,148.9 L312.4,147.6 L306.9,146.8 L302.7,146.7 L297.1,147.0 L292.9,147.6 L287.5,148.9 L282.3,150.7 L278.5,152.5 L273.6,155.3 L269.1,158.6 L265.0,162.3 L261.2,166.4 L257.9,171.0 L255.1,175.8 L253.4,179.6 L251.5,184.9 L250.2,190.3 L249.5,195.8 L249.3,200.0 L249.6,205.6 L250.5,211.1 L251.9,216.5 L253.4,220.4 L255.8,225.4 L258.7,230.2 L262.1,234.6 L265.0,237.7 L269.1,241.4 L273.6,244.7 L277.2,246.9 L282.3,249.3 L287.5,251.1 L292.9,252.4 L298.5,253.2 L302.7,253.3 L308.2,253.0 L313.8,252.2 L317.8,251.1 L323.1,249.3 L328.1,246.9 L331.7,244.7 L336.2,241.4 L340.4,237.7 L344.1,233.6 L346.6,230.2 L349.5,225.4 L351.9,220.4 L353.8,215.1 L354.8,211.1 L355.7,205.6 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.4,194.5 L354.0,189.8 L351.7,185.5 L348.2,181.1 L343.9,177.6 L339.5,175.4 L334.9,173.9 L329.3,173.3 L324.5,173.8 L319.1,175.4 L314.8,177.6 L310.5,181.1 L307.0,185.5 L304.7,189.8 L303.1,195.1 L302.7,200.0 L303.1,204.9 L304.7,210.2 L307.4,215.1 L310.5,218.9 L314.8,222.4 L319.1,224.6 L324.5,226.2 L329.3,226.7 L334.9,226.1 L339.5,224.6 L343.9,222.4 L348.2,218.9 L351.3,215.1 L354.0,210.2 L355.4,205.5 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M48.3,138.5 L66.8,145.9 L85.5,152.9 L104.7,159.5 L122.6,165.2 L144.0,171.4 L163.4,176.5 L184.2,181.3 L200.3,184.7 L216.4,187.7 L237.4,191.2 L257.1,193.9 L279.0,196.3 L297.4,197.8 L317.2,199.1 L336.6,199.8 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M48.3,261.5 L66.8,254.1 L85.5,247.1 L104.7,240.5 L122.6,234.8 L144.0,228.6 L163.4,223.5 L184.2,218.7 L200.3,215.3 L216.4,212.3 L237.4,208.8 L257.1,206.1 L279.0,203.7 L297.4,202.2 L317.2,200.9 L336.6,200.2 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M100.0,72.0 L111.1,86.0 L123.2,99.6 L136.4,112.7 L149.4,124.3 L158.8,132.0 L165.7,137.3 L181.2,148.1 L189.7,153.4 L198.6,158.6 L212.4,166.0 L226.6,172.7 L236.0,176.7 L245.4,180.3 L263.4,186.3 L271.9,188.7 L283.7,191.7 L300.9,195.2 L319.6,197.9 L337.9,199.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M100.0,328.0 L111.1,314.0 L123.2,300.4 L136.4,287.3 L149.4,275.7 L158.8,268.0 L165.7,262.7 L181.2,251.9 L189.7,246.6 L198.6,241.4 L212.4,234.0 L226.6,227.3 L236.0,223.3 L245.4,219.7 L263.4,213.7 L271.9,211.3 L283.7,208.3 L300.9,204.8 L319.6,202.1 L337.9,200.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M196.0,40.0 L196.2,47.6 L196.7,54.9 L197.5,62.0 L198.9,70.1 L200.7,78.3 L202.6,85.6 L205.4,93.9 L207.6,99.9 L210.4,106.3 L213.6,113.0 L217.4,120.0 L221.8,127.1 L226.7,134.2 L232.1,141.3 L241.3,151.5 L251.3,161.0 L258.3,166.7 L265.4,171.9 L272.5,176.5 L279.6,180.6 L286.4,184.1 L293.0,187.1 L299.2,189.6 L307.8,192.6 L315.4,194.8 L324.0,196.8 L332.6,198.3 L340.1,199.2 L347.9,199.8 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M196.0,360.0 L196.2,352.4 L196.7,345.1 L197.5,338.0 L198.9,329.9 L200.7,321.7 L202.6,314.4 L205.4,306.1 L207.6,300.1 L210.4,293.7 L213.6,287.0 L217.4,280.0 L221.8,272.9 L226.7,265.8 L232.1,258.7 L241.3,248.5 L251.3,239.0 L258.3,233.3 L265.4,228.1 L272.5,223.5 L279.6,219.4 L286.4,215.9 L293.0,212.9 L299.2,210.4 L307.8,207.4 L315.4,205.2 L324.0,203.2 L332.6,201.7 L340.1,200.8 L347.9,200.2 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M292.0,72.0 L288.7,76.7 L285.9,81.4 L283.4,86.3 L281.0,92.2 L279.5,96.7 L278.0,102.2 L276.8,108.6 L276.3,113.4 L276.0,118.6 L276.1,124.3 L276.7,130.3 L277.7,136.5 L280.4,146.1 L284.3,155.5 L289.4,164.4 L295.5,172.3 L299.8,176.9 L304.2,181.0 L308.7,184.5 L313.1,187.5 L317.3,190.0 L323.1,192.9 L328.4,195.1 L333.0,196.6 L338.1,198.0 L343.9,199.1 L349.8,199.8 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M292.0,328.0 L288.7,323.3 L285.9,318.6 L283.4,313.7 L281.0,307.8 L279.5,303.3 L278.0,297.8 L276.8,291.4 L276.3,286.6 L276.0,281.4 L276.1,275.7 L276.7,269.7 L277.7,263.5 L280.4,253.9 L284.3,244.5 L289.4,235.6 L295.5,227.7 L299.8,223.1 L304.2,219.0 L308.7,215.5 L313.1,212.5 L317.3,210.0 L323.1,207.1 L328.4,204.9 L333.0,203.4 L338.1,202.0 L343.9,200.9 L349.8,200.2 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M343.7,138.5 L338.6,141.2 L334.2,144.6 L330.6,148.5 L327.5,153.5 L325.3,158.9 L324.3,163.7 L324.0,168.9 L324.6,174.3 L326.2,179.5 L328.4,184.3 L331.2,188.3 L335.3,192.4 L340.1,195.8 L344.9,198.0 L350.2,199.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M343.7,261.5 L338.6,258.8 L334.2,255.4 L330.6,251.5 L327.5,246.5 L325.3,241.1 L324.3,236.3 L324.0,231.1 L324.6,225.7 L326.2,220.5 L328.4,215.7 L331.2,211.7 L335.3,207.6 L340.1,204.2 L344.9,202.0 L350.2,200.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><line x1="36.0" y1="200.0" x2="356.0" y2="200.0" stroke="currentColor" stroke-width="0.9" opacity="0.6" stroke-linecap="round"/><path d="M356.0,200.0 L355.8,191.6 L355.1,183.3 L353.3,170.8 L351.6,162.6 L349.4,154.6 L346.8,146.6 L343.8,138.8 L340.4,131.1 L336.6,123.7 L332.4,116.4 L327.9,109.4 L322.9,102.6 L317.7,96.1 L309.1,86.9 L303.1,81.1 L296.7,75.7 L290.0,70.6 L283.1,65.8 L276.0,61.4 L268.6,57.4 L257.2,52.2 L249.4,49.2 L241.4,46.6 L233.4,44.4 L225.2,42.7 L212.7,40.9 L204.4,40.2 L196.0,40.0 L187.6,40.2 L179.3,40.9 L166.8,42.7 L158.6,44.4 L150.6,46.6 L142.6,49.2 L134.8,52.2 L127.1,55.6 L119.7,59.4 L108.9,65.8 L102.0,70.6 L95.3,75.7 L88.9,81.1 L82.9,86.9 L77.1,92.9 L71.7,99.3 L66.6,106.0 L61.8,112.9 L57.4,120.0 L53.4,127.4 L48.2,138.8 L45.2,146.6 L42.6,154.6 L40.4,162.6 L38.7,170.8 L36.9,183.3 L36.2,191.6 L36.0,200.0 L36.2,208.4 L36.9,216.7 L38.0,225.0 L39.5,233.3 L42.6,245.4 L45.2,253.4 L48.2,261.2 L51.6,268.9 L55.4,276.3 L59.6,283.6 L64.1,290.6 L69.1,297.4 L74.3,303.9 L82.9,313.1 L88.9,318.9 L95.3,324.3 L102.0,329.4 L108.9,334.2 L116.0,338.6 L123.4,342.6 L134.8,347.8 L146.6,352.2 L154.6,354.5 L162.7,356.5 L171.0,358.0 L179.3,359.1 L187.6,359.8 L196.0,360.0 L208.6,359.5 L216.9,358.6 L225.2,357.3 L233.4,355.6 L241.4,353.4 L249.4,350.8 L257.2,347.8 L268.6,342.6 L276.0,338.6 L283.1,334.2 L290.0,329.4 L296.7,324.3 L303.1,318.9 L309.1,313.1 L314.9,307.1 L320.3,300.7 L325.4,294.0 L330.2,287.1 L334.6,280.0 L338.6,272.6 L343.8,261.2 L348.2,249.4 L350.5,241.4 L352.5,233.3 L354.0,225.0 L355.1,216.7 L355.8,208.4 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/><text x="38.0" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">0</text><text x="91.3" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">0.2</text><text x="144.7" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">0.5</text><text x="198.0" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">1</text><text x="251.3" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">2</text><text x="304.7" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">5</text><text x="35.8" y="136.7" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j0.2</text><text x="35.8" y="270.3" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j0.2</text><text x="91.8" y="64.6" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j0.5</text><text x="91.8" y="342.4" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j0.5</text><text x="196.0" y="29.9" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j1</text><text x="196.0" y="377.1" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j1</text><text x="300.2" y="64.6" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j2</text><text x="300.2" y="342.4" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j2</text><text x="356.2" y="136.7" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j5</text><text x="356.2" y="270.3" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j5</text><path d="M356.0,200.0 L355.8,191.6 L355.1,183.3 L353.3,170.8 L351.6,162.6 L349.4,154.6 L346.8,146.6 L343.8,138.8 L340.4,131.1 L336.6,123.7 L332.4,116.4 L327.9,109.4 L322.9,102.6 L317.7,96.1 L309.1,86.9 L303.1,81.1 L296.7,75.7 L290.0,70.6 L283.1,65.8 L276.0,61.4 L268.6,57.4 L257.2,52.2 L249.4,49.2 L241.4,46.6 L233.4,44.4 L225.2,42.7 L212.7,40.9 L204.4,40.2 L196.0,40.0 L187.6,40.2 L179.3,40.9 L166.8,42.7 L158.6,44.4 L150.6,46.6 L142.6,49.2 L134.8,52.2 L127.1,55.6 L119.7,59.4 L108.9,65.8 L102.0,70.6 L95.3,75.7 L88.9,81.1 L82.9,86.9 L77.1,92.9 L71.7,99.3 L66.6,106.0 L61.8,112.9 L57.4,120.0 L53.4,127.4 L48.2,138.8 L45.2,146.6 L42.6,154.6 L40.4,162.6 L38.7,170.8 L36.9,183.3 L36.2,191.6 L36.0,200.0 L36.2,208.4 L36.9,216.7 L38.0,225.0 L39.5,233.3 L42.6,245.4 L45.2,253.4 L48.2,261.2 L51.6,268.9 L55.4,276.3 L59.6,283.6 L64.1,290.6 L69.1,297.4 L74.3,303.9 L82.9,313.1 L88.9,318.9 L95.3,324.3 L102.0,329.4 L108.9,334.2 L116.0,338.6 L123.4,342.6 L134.8,347.8 L146.6,352.2 L154.6,354.5 L162.7,356.5 L171.0,358.0 L179.3,359.1 L187.6,359.8 L196.0,360.0 L208.6,359.5 L216.9,358.6 L225.2,357.3 L233.4,355.6 L241.4,353.4 L249.4,350.8 L257.2,347.8 L268.6,342.6 L276.0,338.6 L283.1,334.2 L290.0,329.4 L296.7,324.3 L303.1,318.9 L309.1,313.1 L314.9,307.1 L320.3,300.7 L325.4,294.0 L330.2,287.1 L334.6,280.0 L338.6,272.6 L343.8,261.2 L348.2,249.4 L350.5,241.4 L352.5,233.3 L354.0,225.0 L355.1,216.7 L355.8,208.4 L356.0,200.0" fill="none" stroke="var(--hi)" stroke-width="3.0" stroke-linejoin="round" stroke-linecap="round"/><circle cx="100.0" cy="72.0" r="4.2" fill="var(--hi)" stroke="none" stroke-width="1.5"/><circle cx="196.0" cy="40.0" r="4.2" fill="var(--hi)" stroke="none" stroke-width="1.5"/><circle cx="292.0" cy="328.0" r="4.2" fill="var(--hi)" stroke="none" stroke-width="1.5"/><text x="205.0" y="58.0" text-anchor="start" fill="var(--hi)" style="font-size:11.5px;">z = j1</text><circle cx="196.0" cy="144.0" r="4.4" fill="var(--accent)" stroke="none" stroke-width="1.5"/><text x="204.0" y="138.0" text-anchor="start" fill="var(--accent)" style="font-size:11.5px;">start</text><path d="M196.0,144.0 L200.4,144.2 L204.8,144.7 L209.1,145.5 L213.3,146.7 L217.4,148.3 L221.4,150.1 L227.1,153.4 L232.4,157.4 L235.6,160.4 L238.6,163.6 L241.3,167.1 L243.7,170.7 L245.9,174.6 L247.7,178.6 L249.9,184.8 L250.9,189.1 L251.6,193.4 L252.0,197.8 L252.0,202.2 L251.6,206.6 L250.9,210.9 L249.3,217.3 L247.7,221.4 L245.9,225.4 L243.7,229.3 L241.3,232.9 L238.6,236.4 L235.6,239.6 L232.4,242.6 L228.9,245.3 L225.3,247.7 L221.4,249.9 L217.4,251.7 L213.3,253.3 L206.9,254.9 L202.6,255.6 L198.2,256.0 L193.8,256.0 L189.4,255.6 L185.1,254.9 L180.8,253.9 L174.6,251.7 L170.6,249.9 L166.7,247.7 L163.1,245.3 L159.6,242.6 L156.4,239.6 L153.4,236.4 L149.4,231.1 L146.1,225.4 L144.3,221.4 L142.7,217.3 L141.5,213.1 L140.7,208.8 L140.2,204.4 L140.0,200.0" fill="none" stroke="var(--accent)" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><path d="M147.7,228.4 L147.7,228.3 L147.7,228.3 L147.7,228.3 L147.6,228.2 L147.6,228.2 L147.6,228.2 L147.6,228.1 L147.5,228.1 L147.5,228.0 L147.5,228.0 L147.5,228.0 L147.5,227.9 L147.4,227.9 L147.4,227.9 L147.4,227.8 L147.4,227.8 L147.4,227.8 L147.3,227.7 L147.3,227.7 L147.3,227.6 L147.3,227.6 L147.3,227.6 L147.2,227.5 L147.2,227.5 L147.2,227.5 L147.2,227.4 L147.2,227.4 L147.1,227.3 L147.1,227.3 L147.1,227.3 L147.1,227.2 L147.1,227.2 L147.0,227.2 L147.0,227.1 L147.0,227.1 L147.0,227.1 L146.9,227.0 L146.9,227.0 L146.9,226.9 L146.9,226.9 L146.9,226.9 L146.8,226.8 L146.8,226.8 L146.8,226.8 L146.8,226.7 L146.8,226.7 L146.7,226.7 L146.7,226.6 L146.7,226.6 L146.7,226.5 L146.7,226.5 L146.6,226.5 L146.6,226.4 L146.6,226.4 L146.6,226.4 L146.6,226.3 L146.5,226.3 L146.5,226.2 L146.5,226.2 L146.5,226.2 L146.5,226.1 L146.5,226.1 L146.4,226.1 L146.4,226.0 L146.4,226.0 L146.4,225.9 L146.4,225.9 L146.3,225.9 L146.3,225.8 L146.3,225.8 L146.3,225.8 L146.3,225.7 L146.2,225.7 L146.2,225.6 L146.2,225.6 L146.2,225.6 L146.2,225.5 L146.1,225.5 L146.1,225.5 L146.1,225.4" fill="none" stroke="var(--accent)" stroke-width="1.3" marker-end="url(#ah)" stroke-linejoin="round" stroke-linecap="round"/><circle cx="140.0" cy="200.0" r="4.4" fill="var(--accent)" stroke="none" stroke-width="1.5"/><text x="132.0" y="192.0" text-anchor="end" fill="var(--accent)" style="font-size:11.5px;">end</text><path d="M292.0,200.0 L291.5,190.0 L289.9,180.0 L287.3,170.3 L284.7,163.3 L280.4,154.2 L275.1,145.6 L270.6,139.6 L263.9,132.1 L256.4,125.4 L250.4,120.9 L241.8,115.6 L232.7,111.3 L223.3,108.0 L216.0,106.1 L206.0,104.5 L196.0,104.0 L186.0,104.5 L176.0,106.1 L168.7,108.0 L159.3,111.3 L150.2,115.6 L143.7,119.5 L135.6,125.4 L128.1,132.1 L121.4,139.6 L115.5,147.7 L110.5,156.4 L107.3,163.3 L104.0,172.7 L102.1,180.0 L100.5,190.0 L100.0,200.0 L100.5,210.0 L102.1,220.0 L104.0,227.3 L107.3,236.7 L111.6,245.8 L115.5,252.3 L121.4,260.4 L128.1,267.9 L133.7,273.0 L141.6,279.1 L150.2,284.4 L159.3,288.7 L166.3,291.3 L176.0,293.9 L186.0,295.5 L196.0,296.0 L203.5,295.7 L213.5,294.4 L223.3,292.0 L232.7,288.7 L241.8,284.4 L248.3,280.5 L256.4,274.6 L263.9,267.9 L269.0,262.3 L275.1,254.4 L280.4,245.8 L284.7,236.7 L287.3,229.7 L289.9,220.0 L291.5,210.0 L292.0,200.0" fill="none" stroke="var(--accent2)" stroke-width="1.4" stroke-dasharray="5 3" stroke-linejoin="round" stroke-linecap="round"/><circle cx="292.0" cy="200.0" r="4.6" fill="var(--accent2)" stroke="none" stroke-width="1.5"/><text x="252.0" y="246.0" text-anchor="start" fill="var(--accent2)" style="font-size:11.5px;">V<tspan baseline-shift="sub" style="font-size:8.3px">max</tspan>: z = 4</text><circle cx="100.0" cy="200.0" r="4.6" fill="var(--accent2)" stroke="none" stroke-width="1.5"/><text x="66.0" y="246.0" text-anchor="start" fill="var(--accent2)" style="font-size:11.5px;">V<tspan baseline-shift="sub" style="font-size:8.3px">min</tspan>: z = 1/4</text><text x="408.0" y="40.0" text-anchor="start" fill="currentColor" style="font-size:11.2px;font-weight:600;">Three of this variant's items on one chart</text><text x="408.0" y="67.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;">(1) outer circle |Γ| = 1, r = 0:</text><text x="408.0" y="85.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;">     every pure reactance z = jx</text><text x="408.0" y="112.0" text-anchor="start" fill="var(--accent)" style="font-size:11.2px;">(3) 3λ/8 toward the generator:</text><text x="408.0" y="130.0" text-anchor="start" fill="var(--accent)" style="font-size:11.2px;">     720° × 3/8 = 270° clockwise</text><text x="408.0" y="148.0" text-anchor="start" fill="var(--accent)" style="font-size:11.2px;">     (from any start point)</text><text x="408.0" y="175.0" text-anchor="start" fill="var(--accent2)" style="font-size:11.2px;">(6) VSWR = 4: |Γ| = 0.6</text><text x="408.0" y="193.0" text-anchor="start" fill="var(--accent2)" style="font-size:11.2px;">     z = 4 at a maximum,</text><text x="408.0" y="211.0" text-anchor="start" fill="var(--accent2)" style="font-size:11.2px;">     z = 1/4 = 0.25 at a minimum</text></svg><figcaption>Items (1), (3) and (6) on the chart (computed). Pure reactances lie on the rim (red). A move of 3λ/8 toward the generator is a 270° clockwise turn on the |Γ| circle (blue, shown from a sample point). The VSWR = 4 circle (dashed) cuts the right-hand axis at z = 4, the impedance at a voltage maximum, and the left-hand axis at z = 0.25, the impedance at a minimum.</figcaption></figure>

### (1) Where a pure reactance sits on the chart

A pure reactance has $z = jx$: resistance $r = 0$. Its reflection coefficient has magnitude one:

$$
\lvert\Gamma\rvert = \left\lvert\frac{jx - 1}{jx + 1}\right\rvert = \frac{\sqrt{x^2+1}}{\sqrt{x^2+1}} = 1 .
$$

So it is on the outer circle ($\lvert\Gamma\rvert = 1$ is also the circle $r = 0$). It is off the horizontal axis because $x \ne 0$ and $x$ is finite: the axis ends are the short ($x = 0$) and the open ($x$ infinite). This is where stubs live ([[4-transmission-lines/35-smith-chart-examples#2-the-z-chart-slide-3|Lecture 35 §2]]).

- *on the circle $r = 1$*: wrong. That circle holds $z = 1 + jx$: a resistance equal to $Z_0$ plus some reactance.
- *on the horizontal axis*: wrong. The axis is $x = 0$, pure resistances.
- *at the centre*: wrong. The centre is $z = 1$ only, a matched load.
- *on the outer circle, off the horizontal axis*: **right**.

**On the outer circle, off the horizontal axis.**

### (2) A half-wave line

Half a wavelength turns $\Gamma$ by $720^\circ\times\tfrac12 = 360^\circ$, a full circle back to the start. So the input impedance repeats the load, whatever $Z_0$ is ([[4-transmission-lines/33-half-wave-and-quarter-wave-transformers#1-half-wave-transformers-slides-23|Lecture 33 §1]]):

$$
Z_{\text{in}} = Z_L = 20 - j60\ \Omega .
$$

- $50 + j150\ \Omega$: wrong. That is $Z_0^2/Z_L = 10^4/(20 - j60)$, the quarter-wave result.
- $100\ \Omega$: wrong. $Z_{\text{in}} = Z_0$ only for a matched load.
- $20 - j60\ \Omega$: **right**.
- $20 + j60\ \Omega$: wrong. The line does not conjugate the load.

**$20 - j60\ \Omega$.**

### (3) A turn on the chart

Moving toward the generator multiplies $\Gamma$ by $e^{-j2\beta d}$. The angle decreases, which is clockwise on the chart, by

$$
2\beta d = 720^\circ\cdot\frac{d}{\lambda} = 720^\circ\times\frac38 = 270^\circ .
$$

One full turn of the chart is only $\lambda/2$, because the wave goes out to the load and back.

- *counter-clockwise by $135^\circ$*: wrong sense and wrong size ($360^\circ\cdot d/\lambda$).
- *clockwise by $270^\circ$*: **right**.
- *clockwise by $135^\circ$*: right sense, but $135^\circ = 360^\circ\cdot d/\lambda$ uses $\beta d$ instead of $2\beta d$.
- *counter-clockwise by $270^\circ$*: right size, wrong sense. Counter-clockwise is toward the load.

**Clockwise by $270^\circ$.**

### (4) The absorbed fraction from a VSWR

Get $\lvert\Gamma_L\rvert$ from the VSWR $S$ ([[4-transmission-lines/36-standing-waves-and-vswr#3-the-pattern-and-the-vswr-slides-45|Lecture 36 §3]]):

$$
\lvert\Gamma_L\rvert = \frac{S-1}{S+1} = \frac{0.5}{2.5} = 0.2 .
$$

The reflected fraction of the power is $\lvert\Gamma_L\rvert^2 = 0.04$, so the load absorbs ([[4-transmission-lines/37-average-power-and-quarter-wave-matching#1-average-power-slide-2|Lecture 37 §1]])

$$
1 - \lvert\Gamma_L\rvert^2 = 1 - 0.04 = 0.96 = 96\% .
$$

- $4\%$: wrong. That is the reflected fraction.
- $80\%$: wrong. $1 - \lvert\Gamma_L\rvert$ forgets that power goes as the square of the voltage.
- $66.7\%$: wrong. $1/S = V_{\min}/V_{\max}$ is a voltage ratio, not a power fraction.
- $96\%$: **right**.

**$96\%$.**

### (5) The power absorbed by the load

The net power is the incident power times the absorbed fraction (Lecture 37 §1). The angle of $\Gamma_L$ does not matter:

$$
\langle P\rangle = \frac{\lvert V^+\rvert^2}{2Z_0}\big(1-\lvert\Gamma_L\rvert^2\big) = \frac{(4\ \mathrm{V})^2}{2\times50\ \Omega}\,(1 - 0.6^2) = (160\ \mathrm{mW})(0.64) = 102.4\ \mathrm{mW}.
$$

- $205\ \mathrm{mW}$: wrong. The factor $\tfrac12$ is missing; the phasors are peak values.
- $160\ \mathrm{mW}$: wrong. That is the incident power alone.
- $102\ \mathrm{mW}$: **right** ($102.4$ rounded).
- $64\ \mathrm{mW}$: wrong. $160\times(1 - 0.6)$ uses $\lvert\Gamma_L\rvert$ instead of $\lvert\Gamma_L\rvert^2$.

**$102\ \mathrm{mW}$.**

### (6) The impedance at a voltage maximum

At a voltage maximum $\Gamma(d)$ is real and positive, $\Gamma = +\lvert\Gamma_L\rvert$, so $z$ is real and as large as it gets on the line ([[4-transmission-lines/36-standing-waves-and-vswr#6-useful-facts-the-vswr-is-z-at-a-maximum-and-y-at-a-minimum-slide-10|Lecture 36 §6]]):

$$
z_{\max} = \frac{1 + \lvert\Gamma_L\rvert}{1 - \lvert\Gamma_L\rvert} = S = 4,\qquad Z = Z_0S = 50\times4\ \Omega = 200\ \Omega .
$$

Where the voltage is largest the current is smallest, so the impedance is large. On the chart, the $\lvert\Gamma\rvert = 0.6$ circle crosses the right-hand axis at $r = 4$.

- $12.5\ \Omega$: wrong. $Z_0/S$ is the impedance at a voltage *minimum*.
- $50\ \Omega$: wrong. $Z(d) = Z_0$ everywhere only when the VSWR is 1.
- $800\ \Omega$: wrong. $Z_0S^2$: the VSWR enters once, not squared.
- $200\ \Omega$: **right**.

**$200\ \Omega$.**

## Answers for this variant

| item | asks for | answer |
|---|---|---|
| (1) | where $Z_L = jX$ is plotted | on the outer circle, off the horizontal axis |
| (2) | $Z_{\text{in}}$ of a $\lambda/2$ line ending in $20 - j60\ \Omega$ | $20 - j60\ \Omega$ |
| (3) | the turn for $3\lambda/8$ toward the generator | clockwise by $270^\circ$ |
| (4) | absorbed share of the incident power at VSWR 1.5 | $96\%$ |
| (5) | $\langle P\rangle$ for $\lvert V^+\rvert = 4\ \mathrm{V}$, $\lvert\Gamma_L\rvert = 0.6$, $Z_0 = 50\ \Omega$ | $102\ \mathrm{mW}$ |
| (6) | $Z$ at a voltage maximum, VSWR 4, $Z_0 = 50\ \Omega$ | $200\ \Omega$ |

## Traps

> [!trap] What these items are built to catch
> - **$\beta d$ instead of $2\beta d$.** The angle of $\Gamma$ changes by $720^\circ\cdot d/\lambda$; one turn of the chart is $\lambda/2$.
> - **Clockwise is toward the generator,** counter-clockwise toward the load.
> - **Half wave repeats, quarter wave inverts.** $Z_{\text{in}} = Z_L$ for $\lambda/2$; $Z_0^2/Z_L$ for $\lambda/4$.
> - **$\lvert\Gamma\rvert^2$, not $\lvert\Gamma\rvert$,** is the reflected share of the power; and the load absorbs the rest, not the reflected part.
> - **The $\tfrac12$ with peak phasors:** $\langle P\rangle = \lvert V^+\rvert^2(1-\lvert\Gamma_L\rvert^2)/2Z_0$.
> - **Maximum or minimum.** $Z = Z_0S$ at a voltage maximum, $Z_0/S$ at a minimum.

## How the variants differ

Each variant draws six of the sixteen generators in `server.py`, each with its own random numbers, and shuffles the four choices of each item. The pool, one line each with the fact or formula it tests:

1. **$\Gamma$ at a distance:** $\Gamma(d) = \Gamma_Le^{-j2\beta d}$; the angle drops by $720^\circ\cdot d/\lambda$ ($d = \lambda/12, \lambda/8, \lambda/6, 3\lambda/8$).
2. **A quarter-wave line:** $Z_{\text{in}} = Z_0^2/R_L$.
3. **A half-wave line:** $Z_{\text{in}} = Z_L$, whatever $Z_0$ is (item 2 here).
4. **$y$ from $z$:** $y = 1/z = z^*/\lvert z\rvert^2$, the opposite point of the chart.
5. **A VSWR for a resistor:** $S = R_L/Z_0$ or $Z_0/R_L$, whichever is above 1.
6. **The absorbed fraction:** $\lvert\Gamma_L\rvert = (S-1)/(S+1)$, absorbed $1-\lvert\Gamma_L\rvert^2$ (item 4 here).
7. **The nearest voltage maximum:** $d_{\max} = \theta\lambda/720^\circ$ with $\theta = \angle\Gamma_L$ taken between $0^\circ$ and $360^\circ$.
8. **A matching section at the load:** $Z_q = \sqrt{Z_0R_L}$.
9. **A stub of $\lambda/8$ or $3\lambda/8$:** shorted $jZ_0\tan\beta\ell$, open $-jZ_0\cot\beta\ell$, with $\tan45^\circ = 1$ and $\tan135^\circ = -1$, so $\pm jZ_0$.
10. **A resonance:** like ends $\ell = \lambda/2$, $f = v/2\ell$; unlike ends $\ell = \lambda/4$, $f = v/4\ell$.
11. **A turn on the chart:** $720^\circ\cdot d/\lambda$, clockwise toward the generator (item 3 here).
12. **A landmark of the chart:** short at the left end, open at the right end, match at the centre; pure reactances on the rim, resistances on the axis (item 1 here).
13. **The spacing of the pattern:** maxima (or minima) $\lambda/2$ apart, a maximum and the next minimum $\lambda/4$ apart.
14. **The wave launched by a matched source:** $R_g = Z_0$ gives $\lvert V^+\rvert = \lvert\tilde V_g\rvert/2$ for any load and length.
15. **The impedance at an extreme:** $Z_0S$ at a voltage maximum, $Z_0/S$ at a minimum (item 6 here).
16. **The power:** $\langle P\rangle = \lvert V^+\rvert^2(1-\lvert\Gamma_L\rvert^2)/2Z_0$ (item 5 here).

## Related

- [[4-transmission-lines/35-smith-chart-examples#1-the-chart-is-the-γ-plane-slide-2|Lecture 35 §1: the chart is the Γ plane]] · [[4-transmission-lines/35-smith-chart-examples#2-the-z-chart-slide-3|§2: the Z chart]]
- [[4-transmission-lines/33-half-wave-and-quarter-wave-transformers#1-half-wave-transformers-slides-23|Lecture 33 §1: half-wave transformers]] · [[4-transmission-lines/33-half-wave-and-quarter-wave-transformers#3-quarter-wave-transformers-slides-56|§3: quarter-wave transformers]]
- [[4-transmission-lines/36-standing-waves-and-vswr#3-the-pattern-and-the-vswr-slides-45|Lecture 36 §3: the pattern and the VSWR]] · [[4-transmission-lines/36-standing-waves-and-vswr#6-useful-facts-the-vswr-is-z-at-a-maximum-and-y-at-a-minimum-slide-10|§6: z at a maximum and y at a minimum]]
- [[4-transmission-lines/37-average-power-and-quarter-wave-matching#1-average-power-slide-2|Lecture 37 §1: average power]]
- [[concepts/smith-chart|Smith chart]] · [[concepts/vswr|VSWR]] · [[concepts/time-average-power|Time-average power]]
- [[practice/35-smith-chart-examples|Practice: Smith chart examples]] · [[practice/36-vswr|Practice: VSWR]]
- [[0-toolkit/10-lectures-31-37-summary#2-the-chart-four-moves|Lectures 31–37 summary §2: the chart's four moves]] · [[0-toolkit/10-lectures-31-37-summary#3-standing-waves-and-vswr|§3: standing waves and VSWR]] · [[0-toolkit/10-lectures-31-37-summary#5-the-traps|§5: the traps]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
