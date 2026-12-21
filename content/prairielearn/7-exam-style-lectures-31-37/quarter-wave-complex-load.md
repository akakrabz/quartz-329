---
title: "Matching a complex load with a quarter-wave section"
description: "Worked variant (seed 1732) of the PrairieLearn question `quarter-wave-complex-load`: a 20 − j50 Ω load on a 50 Ω line at 500 MHz, its VSWR and voltage extremes, and the two quarter-wave sections that match it; with the true/false pool on the matched line."
tags: [prairielearn, worked-variant, transmission-lines, smith-chart]
aliases: ["quarter-wave-complex-load"]
---

This is the PrairieLearn question `transmission-lines/quarter-wave-complex-load`. It is one of the two "Quarter-wave matching" problems of **Practice 9 · Final review**, and **Practice Exam 3 · Final practice exam** draws it or `quarter-wave-section-source` for that zone. It uses [[4-transmission-lines/36-standing-waves-and-vswr|Lecture 36]] (where the voltage maxima and minima are, and the line impedance there) and [[4-transmission-lines/37-average-power-and-quarter-wave-matching#3-a-quarter-wave-matching-transformer-for-a-reactive-load-slides-68|Lecture 37 §§3–5]] (the quarter-wave match for a reactive load). This page solves one variant, seed 1732. The variants on [pl.vops.ch](https://pl.vops.ch) have other loads, $Z_0$, frequencies and speeds; when the load is inductive the first real point met is a voltage maximum instead of a minimum.

## The variant (seed 1732)

A lossless line with $Z_0 = 50\ \Omega$ feeds a load $Z_L = 20 - j50\ \Omega$ at $f = 500\ \mathrm{MHz}$. Waves on this line, and on any section inserted in it, travel at $v = 2.5\times10^{8}\ \mathrm{m/s}$. The load is to be matched to the line with a quarter-wave section of a different characteristic impedance $Z_q$, inserted in the line at a distance $d$ from the load.

$d$ is measured from the load toward the generator.

**(a)** Before matching: find $\lvert\Gamma_L\rvert$, the VSWR on the line, and the percentage of the incident power that the load reflects.

**(b)** Find the distance from the load to the nearest voltage maximum and to the nearest voltage minimum (cm).

**(c)** Find the line impedance at the voltage maximum and at the voltage minimum (both are real), in ohms.

**(d)** Going from the load toward the generator, the first place where a quarter-wave section can be inserted is (PrairieLearn may show the options in another order)
- a voltage maximum, where the line impedance is $Z_0/\text{VSWR}$
- a voltage maximum, where the line impedance is $Z_0\,\text{VSWR}$
- a voltage minimum, where the line impedance is $Z_0/\text{VSWR}$
- a voltage minimum, where the line impedance is $Z_0\,\text{VSWR}$

**(e)** Find the $Z_q$ that matches the load if the section is inserted at $d_{\max}$, the $Z_q$ needed if it is inserted at $d_{\min}$ instead (both in ohms), and the length of the section (cm).

**(f)** With the match in place, find the VSWR *inside* the quarter-wave section.

**(g)** Select every true statement about this match. PrairieLearn shows five statements drawn at random from a pool of ten; the whole pool is solved below.

Try it first, then read on.

## The plan

> [!recipe] Quarter-wave match for a complex load
> 1. **The load on the chart:** $z_L = Z_L/Z_0$, $\Gamma_L = (z_L-1)/(z_L+1) = \lvert\Gamma_L\rvert\angle\theta$, $S = (1+\lvert\Gamma_L\rvert)/(1-\lvert\Gamma_L\rvert)$, reflected fraction $\lvert\Gamma_L\rvert^2$.
> 2. **Where the impedance is real:** $d_{\max} = \theta\lambda/4\pi$ with $\theta$ taken in $[0^\circ, 360^\circ)$; $d_{\min} = d_{\max} \pm \lambda/4$, whichever is in $[0, \lambda/2)$. On the chart: clockwise from $z_L$ to the two ends of the horizontal axis.
> 3. **The impedance there:** $Z_0S$ at a maximum, $Z_0/S$ at a minimum.
> 4. **The section:** $Z_q = \sqrt{Z_0Z_2}$ with $Z_2$ that real impedance; length $\lambda/4$ in the section.
> 5. **Inside the section** the load $Z_2$ sits on a line $Z_q$: VSWR $= Z_2/Z_q$ or $Z_q/Z_2$.

## Solution

<figure class="ece-fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 400" width="680" height="400" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:14px"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><path d="M356.0,200.0 L355.6,189.5 L354.9,182.6 L353.8,175.7 L352.3,168.9 L350.5,162.1 L348.4,155.5 L345.9,149.0 L341.5,139.5 L338.1,133.3 L334.5,127.4 L330.5,121.6 L326.3,116.1 L321.8,110.8 L316.9,105.7 L311.9,100.9 L306.6,96.4 L298.2,90.1 L292.3,86.3 L286.3,82.8 L280.1,79.7 L273.7,76.8 L267.2,74.3 L260.5,72.2 L253.8,70.4 L247.0,68.9 L236.6,67.4 L229.6,66.8 L222.7,66.7 L215.7,66.8 L208.7,67.4 L201.8,68.3 L194.9,69.6 L184.8,72.2 L178.2,74.3 L171.6,76.8 L165.3,79.7 L159.0,82.8 L153.0,86.3 L147.1,90.1 L138.8,96.4 L133.4,100.9 L128.4,105.7 L123.6,110.8 L119.0,116.1 L114.8,121.6 L110.8,127.4 L107.2,133.3 L103.9,139.5 L99.5,149.0 L97.0,155.5 L94.8,162.1 L93.0,168.9 L91.6,175.7 L90.1,186.1 L89.5,193.0 L89.3,200.0 L89.5,207.0 L90.1,213.9 L91.0,220.9 L92.2,227.7 L94.8,237.9 L97.0,244.5 L99.5,251.0 L102.3,257.4 L105.5,263.6 L109.0,269.7 L112.8,275.5 L116.9,281.2 L121.3,286.6 L128.4,294.3 L133.4,299.1 L138.8,303.6 L144.3,307.9 L150.0,311.8 L159.0,317.2 L165.3,320.3 L171.6,323.2 L178.2,325.7 L184.8,327.8 L191.5,329.6 L198.4,331.1 L205.3,332.2 L212.2,332.9 L222.7,333.3 L229.6,333.2 L236.6,332.6 L243.5,331.7 L250.4,330.4 L260.5,327.8 L267.2,325.7 L273.7,323.2 L280.1,320.3 L286.3,317.2 L292.3,313.7 L298.2,309.9 L306.6,303.6 L311.9,299.1 L316.9,294.3 L321.8,289.2 L326.3,283.9 L332.6,275.5 L336.4,269.7 L339.8,263.6 L343.0,257.4 L345.9,251.0 L348.4,244.5 L350.5,237.9 L353.1,227.7 L354.4,220.9 L355.3,213.9 L355.8,207.0 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.4,188.9 L353.7,177.8 L350.8,167.0 L347.9,159.2 L343.1,149.1 L337.2,139.6 L332.2,132.9 L324.8,124.6 L318.6,118.9 L309.7,112.1 L300.2,106.3 L290.2,101.5 L279.6,97.7 L268.8,95.1 L257.7,93.7 L249.3,93.3 L238.2,93.9 L227.2,95.7 L219.0,97.7 L208.5,101.5 L198.4,106.3 L191.2,110.5 L182.2,117.1 L173.9,124.6 L168.2,130.7 L161.4,139.6 L155.6,149.1 L150.8,159.2 L147.1,169.7 L144.5,180.6 L143.0,191.6 L142.7,200.0 L143.0,208.4 L144.5,219.4 L147.1,230.3 L150.8,240.8 L155.6,250.9 L161.4,260.4 L168.2,269.3 L173.9,275.4 L182.2,282.9 L191.2,289.5 L198.4,293.7 L208.5,298.5 L219.0,302.3 L229.9,304.9 L241.0,306.3 L249.3,306.7 L260.5,306.1 L268.8,304.9 L279.6,302.3 L290.2,298.5 L300.2,293.7 L307.4,289.5 L316.5,282.9 L324.8,275.4 L332.2,267.1 L338.8,258.1 L344.4,248.4 L347.9,240.8 L350.8,233.0 L353.7,222.2 L355.4,211.1 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.8,193.7 L354.7,185.4 L352.7,177.3 L349.9,169.4 L346.3,161.8 L341.9,154.7 L336.8,148.0 L332.6,143.4 L326.3,137.8 L321.3,134.1 L314.2,129.7 L306.6,126.1 L298.7,123.3 L292.6,121.7 L284.4,120.4 L276.0,120.0 L267.6,120.4 L261.4,121.3 L253.3,123.3 L245.4,126.1 L239.7,128.7 L232.4,132.9 L225.7,137.8 L219.4,143.4 L215.2,148.0 L210.1,154.7 L205.7,161.8 L202.1,169.4 L199.3,177.3 L197.7,183.4 L196.4,191.6 L196.0,200.0 L196.4,208.4 L197.7,216.6 L199.9,224.7 L202.1,230.6 L205.7,238.2 L210.1,245.3 L215.2,252.0 L219.4,256.6 L225.7,262.2 L232.4,267.1 L239.7,271.3 L245.4,273.9 L253.3,276.7 L261.4,278.7 L267.6,279.6 L276.0,280.0 L282.3,279.8 L290.6,278.7 L298.7,276.7 L306.6,273.9 L312.3,271.3 L319.6,267.1 L326.3,262.2 L332.6,256.6 L338.2,250.3 L343.1,243.6 L347.3,236.3 L349.9,230.6 L352.7,222.7 L354.7,214.6 L355.8,206.3 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.7,194.4 L354.8,188.9 L353.8,184.9 L351.9,179.6 L349.5,174.6 L346.6,169.8 L344.1,166.4 L340.4,162.3 L336.2,158.6 L332.9,156.0 L328.1,153.1 L323.1,150.7 L317.8,148.9 L312.4,147.6 L306.9,146.8 L302.7,146.7 L297.1,147.0 L292.9,147.6 L287.5,148.9 L282.3,150.7 L278.5,152.5 L273.6,155.3 L269.1,158.6 L265.0,162.3 L261.2,166.4 L257.9,171.0 L255.1,175.8 L253.4,179.6 L251.5,184.9 L250.2,190.3 L249.5,195.8 L249.3,200.0 L249.6,205.6 L250.5,211.1 L251.9,216.5 L253.4,220.4 L255.8,225.4 L258.7,230.2 L262.1,234.6 L265.0,237.7 L269.1,241.4 L273.6,244.7 L277.2,246.9 L282.3,249.3 L287.5,251.1 L292.9,252.4 L298.5,253.2 L302.7,253.3 L308.2,253.0 L313.8,252.2 L317.8,251.1 L323.1,249.3 L328.1,246.9 L331.7,244.7 L336.2,241.4 L340.4,237.7 L344.1,233.6 L346.6,230.2 L349.5,225.4 L351.9,220.4 L353.8,215.1 L354.8,211.1 L355.7,205.6 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.4,194.5 L354.0,189.8 L351.7,185.5 L348.2,181.1 L343.9,177.6 L339.5,175.4 L334.9,173.9 L329.3,173.3 L324.5,173.8 L319.1,175.4 L314.8,177.6 L310.5,181.1 L307.0,185.5 L304.7,189.8 L303.1,195.1 L302.7,200.0 L303.1,204.9 L304.7,210.2 L307.4,215.1 L310.5,218.9 L314.8,222.4 L319.1,224.6 L324.5,226.2 L329.3,226.7 L334.9,226.1 L339.5,224.6 L343.9,222.4 L348.2,218.9 L351.3,215.1 L354.0,210.2 L355.4,205.5 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M48.3,138.5 L66.8,145.9 L85.5,152.9 L104.7,159.5 L122.6,165.2 L144.0,171.4 L163.4,176.5 L184.2,181.3 L200.3,184.7 L216.4,187.7 L237.4,191.2 L257.1,193.9 L279.0,196.3 L297.4,197.8 L317.2,199.1 L336.6,199.8 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M48.3,261.5 L66.8,254.1 L85.5,247.1 L104.7,240.5 L122.6,234.8 L144.0,228.6 L163.4,223.5 L184.2,218.7 L200.3,215.3 L216.4,212.3 L237.4,208.8 L257.1,206.1 L279.0,203.7 L297.4,202.2 L317.2,200.9 L336.6,200.2 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M100.0,72.0 L111.1,86.0 L123.2,99.6 L136.4,112.7 L149.4,124.3 L158.8,132.0 L165.7,137.3 L181.2,148.1 L189.7,153.4 L198.6,158.6 L212.4,166.0 L226.6,172.7 L236.0,176.7 L245.4,180.3 L263.4,186.3 L271.9,188.7 L283.7,191.7 L300.9,195.2 L319.6,197.9 L337.9,199.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M100.0,328.0 L111.1,314.0 L123.2,300.4 L136.4,287.3 L149.4,275.7 L158.8,268.0 L165.7,262.7 L181.2,251.9 L189.7,246.6 L198.6,241.4 L212.4,234.0 L226.6,227.3 L236.0,223.3 L245.4,219.7 L263.4,213.7 L271.9,211.3 L283.7,208.3 L300.9,204.8 L319.6,202.1 L337.9,200.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M196.0,40.0 L196.2,47.6 L196.7,54.9 L197.5,62.0 L198.9,70.1 L200.7,78.3 L202.6,85.6 L205.4,93.9 L207.6,99.9 L210.4,106.3 L213.6,113.0 L217.4,120.0 L221.8,127.1 L226.7,134.2 L232.1,141.3 L241.3,151.5 L251.3,161.0 L258.3,166.7 L265.4,171.9 L272.5,176.5 L279.6,180.6 L286.4,184.1 L293.0,187.1 L299.2,189.6 L307.8,192.6 L315.4,194.8 L324.0,196.8 L332.6,198.3 L340.1,199.2 L347.9,199.8 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M196.0,360.0 L196.2,352.4 L196.7,345.1 L197.5,338.0 L198.9,329.9 L200.7,321.7 L202.6,314.4 L205.4,306.1 L207.6,300.1 L210.4,293.7 L213.6,287.0 L217.4,280.0 L221.8,272.9 L226.7,265.8 L232.1,258.7 L241.3,248.5 L251.3,239.0 L258.3,233.3 L265.4,228.1 L272.5,223.5 L279.6,219.4 L286.4,215.9 L293.0,212.9 L299.2,210.4 L307.8,207.4 L315.4,205.2 L324.0,203.2 L332.6,201.7 L340.1,200.8 L347.9,200.2 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M292.0,72.0 L288.7,76.7 L285.9,81.4 L283.4,86.3 L281.0,92.2 L279.5,96.7 L278.0,102.2 L276.8,108.6 L276.3,113.4 L276.0,118.6 L276.1,124.3 L276.7,130.3 L277.7,136.5 L280.4,146.1 L284.3,155.5 L289.4,164.4 L295.5,172.3 L299.8,176.9 L304.2,181.0 L308.7,184.5 L313.1,187.5 L317.3,190.0 L323.1,192.9 L328.4,195.1 L333.0,196.6 L338.1,198.0 L343.9,199.1 L349.8,199.8 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M292.0,328.0 L288.7,323.3 L285.9,318.6 L283.4,313.7 L281.0,307.8 L279.5,303.3 L278.0,297.8 L276.8,291.4 L276.3,286.6 L276.0,281.4 L276.1,275.7 L276.7,269.7 L277.7,263.5 L280.4,253.9 L284.3,244.5 L289.4,235.6 L295.5,227.7 L299.8,223.1 L304.2,219.0 L308.7,215.5 L313.1,212.5 L317.3,210.0 L323.1,207.1 L328.4,204.9 L333.0,203.4 L338.1,202.0 L343.9,200.9 L349.8,200.2 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M343.7,138.5 L338.6,141.2 L334.2,144.6 L330.6,148.5 L327.5,153.5 L325.3,158.9 L324.3,163.7 L324.0,168.9 L324.6,174.3 L326.2,179.5 L328.4,184.3 L331.2,188.3 L335.3,192.4 L340.1,195.8 L344.9,198.0 L350.2,199.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M343.7,261.5 L338.6,258.8 L334.2,255.4 L330.6,251.5 L327.5,246.5 L325.3,241.1 L324.3,236.3 L324.0,231.1 L324.6,225.7 L326.2,220.5 L328.4,215.7 L331.2,211.7 L335.3,207.6 L340.1,204.2 L344.9,202.0 L350.2,200.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><line x1="36.0" y1="200.0" x2="356.0" y2="200.0" stroke="currentColor" stroke-width="0.9" opacity="0.6" stroke-linecap="round"/><path d="M356.0,200.0 L355.8,191.6 L355.1,183.3 L353.3,170.8 L351.6,162.6 L349.4,154.6 L346.8,146.6 L343.8,138.8 L340.4,131.1 L336.6,123.7 L332.4,116.4 L327.9,109.4 L322.9,102.6 L317.7,96.1 L309.1,86.9 L303.1,81.1 L296.7,75.7 L290.0,70.6 L283.1,65.8 L276.0,61.4 L268.6,57.4 L257.2,52.2 L249.4,49.2 L241.4,46.6 L233.4,44.4 L225.2,42.7 L212.7,40.9 L204.4,40.2 L196.0,40.0 L187.6,40.2 L179.3,40.9 L166.8,42.7 L158.6,44.4 L150.6,46.6 L142.6,49.2 L134.8,52.2 L127.1,55.6 L119.7,59.4 L108.9,65.8 L102.0,70.6 L95.3,75.7 L88.9,81.1 L82.9,86.9 L77.1,92.9 L71.7,99.3 L66.6,106.0 L61.8,112.9 L57.4,120.0 L53.4,127.4 L48.2,138.8 L45.2,146.6 L42.6,154.6 L40.4,162.6 L38.7,170.8 L36.9,183.3 L36.2,191.6 L36.0,200.0 L36.2,208.4 L36.9,216.7 L38.0,225.0 L39.5,233.3 L42.6,245.4 L45.2,253.4 L48.2,261.2 L51.6,268.9 L55.4,276.3 L59.6,283.6 L64.1,290.6 L69.1,297.4 L74.3,303.9 L82.9,313.1 L88.9,318.9 L95.3,324.3 L102.0,329.4 L108.9,334.2 L116.0,338.6 L123.4,342.6 L134.8,347.8 L146.6,352.2 L154.6,354.5 L162.7,356.5 L171.0,358.0 L179.3,359.1 L187.6,359.8 L196.0,360.0 L208.6,359.5 L216.9,358.6 L225.2,357.3 L233.4,355.6 L241.4,353.4 L249.4,350.8 L257.2,347.8 L268.6,342.6 L276.0,338.6 L283.1,334.2 L290.0,329.4 L296.7,324.3 L303.1,318.9 L309.1,313.1 L314.9,307.1 L320.3,300.7 L325.4,294.0 L330.2,287.1 L334.6,280.0 L338.6,272.6 L343.8,261.2 L348.2,249.4 L350.5,241.4 L352.5,233.3 L354.0,225.0 L355.1,216.7 L355.8,208.4 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/><text x="38.0" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">0</text><text x="91.3" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">0.2</text><text x="144.7" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">0.5</text><text x="198.0" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">1</text><text x="251.3" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">2</text><text x="304.7" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">5</text><text x="35.8" y="136.7" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j0.2</text><text x="35.8" y="270.3" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j0.2</text><text x="91.8" y="64.6" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j0.5</text><text x="91.8" y="342.4" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j0.5</text><text x="196.0" y="29.9" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j1</text><text x="196.0" y="377.1" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j1</text><text x="300.2" y="64.6" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j2</text><text x="300.2" y="342.4" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j2</text><text x="356.2" y="136.7" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j5</text><text x="356.2" y="270.3" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j5</text><path d="M304.5,200.0 L304.1,191.5 L302.6,180.2 L300.0,169.2 L296.2,158.5 L291.3,148.3 L285.4,138.6 L278.5,129.6 L272.7,123.3 L264.3,115.7 L255.1,109.0 L245.2,103.4 L237.5,99.8 L229.5,96.9 L218.5,93.9 L207.3,92.1 L196.0,91.5 L184.7,92.1 L173.5,93.9 L162.5,96.9 L154.5,99.8 L144.3,104.7 L134.6,110.6 L125.6,117.5 L119.3,123.3 L111.7,131.7 L105.0,140.9 L99.4,150.8 L95.8,158.5 L92.9,166.5 L89.9,177.5 L88.1,188.7 L87.5,200.0 L88.1,211.3 L89.9,222.5 L92.9,233.5 L95.8,241.5 L100.7,251.7 L105.0,259.1 L111.7,268.3 L119.3,276.7 L127.7,284.3 L134.6,289.4 L144.3,295.3 L154.5,300.2 L165.2,304.0 L176.2,306.6 L187.5,308.1 L196.0,308.5 L204.5,308.1 L215.8,306.6 L226.8,304.0 L237.5,300.2 L247.7,295.3 L257.4,289.4 L266.4,282.5 L272.7,276.7 L280.3,268.3 L287.0,259.1 L291.3,251.7 L296.2,241.5 L300.0,230.8 L302.6,219.8 L304.1,208.5 L304.5,200.0" fill="none" stroke="var(--accent)" stroke-width="1.2" stroke-dasharray="4 3" stroke-linejoin="round" stroke-linecap="round"/><path d="M204.6,308.1 L194.2,308.4 L188.3,308.2 L182.3,307.6 L176.4,306.7 L170.6,305.4 L160.6,302.5 L155.0,300.4 L149.5,298.0 L140.3,293.1 L135.3,289.9 L130.4,286.4 L122.4,279.7 L118.2,275.5 L114.1,271.1 L107.7,262.9 L102.0,254.1 L99.2,248.9 L96.7,243.5 L92.9,233.7 L91.2,228.0 L89.8,222.2 L88.2,211.9 L87.7,206.0 L87.5,200.0" fill="none" stroke="var(--hi)" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><path d="M97.0,244.2 L96.9,244.0 L96.8,243.9 L96.7,243.7 L96.7,243.5 L96.6,243.4 L96.5,243.2 L96.4,243.0 L96.4,242.8 L96.3,242.7 L96.2,242.5 L96.1,242.3 L96.1,242.1 L96.0,242.0 L95.9,241.8 L95.8,241.6 L95.8,241.4 L95.7,241.3 L95.6,241.1 L95.6,240.9 L95.5,240.7 L95.4,240.6 L95.3,240.4 L95.3,240.2 L95.2,240.0 L95.1,239.8 L95.1,239.7 L95.0,239.5 L94.9,239.3 L94.9,239.1 L94.8,239.0 L94.7,238.8 L94.7,238.6 L94.6,238.4 L94.5,238.3 L94.5,238.1 L94.4,237.9 L94.3,237.7 L94.3,237.5 L94.2,237.4 L94.1,237.2 L94.1,237.0 L94.0,236.8 L93.9,236.7 L93.9,236.5 L93.8,236.3 L93.7,236.1 L93.7,235.9 L93.6,235.8 L93.5,235.6 L93.5,235.4 L93.4,235.2 L93.4,235.0 L93.3,234.9 L93.2,234.7 L93.2,234.5 L93.1,234.3 L93.1,234.1 L93.0,234.0 L92.9,233.8 L92.9,233.6 L92.8,233.4 L92.8,233.2 L92.7,233.1 L92.7,232.9 L92.6,232.7 L92.5,232.5 L92.5,232.3 L92.4,232.2 L92.4,232.0 L92.3,231.8 L92.3,231.6 L92.2,231.4 L92.1,231.2 L92.1,231.1 L92.0,230.9 L92.0,230.7 L91.9,230.5 L91.9,230.3 L91.8,230.2 L91.8,230.0" fill="none" stroke="var(--hi)" stroke-width="1.3" marker-end="url(#ah)" stroke-linejoin="round" stroke-linecap="round"/><path d="M203.3,290.8 L196.0,291.1 L188.7,290.8 L181.5,289.9 L174.4,288.5 L167.4,286.5 L160.6,283.9 L150.8,279.1 L141.7,273.1 L136.0,268.6 L130.7,263.6 L125.9,258.1 L121.5,252.4 L117.5,246.2 L114.1,239.8 L111.2,233.2 L108.8,226.3 L106.3,215.7 L105.3,208.5 L104.9,201.2 L105.1,193.9 L105.9,186.7 L107.2,179.6 L109.1,172.5 L111.6,165.7 L114.6,159.1 L120.1,149.6 L124.3,143.7 L129.1,138.2 L134.2,133.1 L139.7,128.3 L145.6,124.1 L151.9,120.3 L158.4,117.0 L165.1,114.3 L175.6,111.2 L186.3,109.4 L193.6,108.9 L200.8,109.0 L208.1,109.7 L215.3,111.0 L222.3,112.8 L229.2,115.2 L239.1,119.7 L245.3,123.4 L251.3,127.6 L256.9,132.2 L262.1,137.3 L266.9,142.8 L271.2,148.6 L275.1,154.8 L278.5,161.3 L282.5,171.4 L284.5,178.4 L285.9,185.5 L286.8,192.7 L287.1,200.0" fill="none" stroke="var(--accent2)" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/><path d="M286.2,187.3 L286.2,187.4 L286.3,187.6 L286.3,187.8 L286.3,187.9 L286.3,188.1 L286.3,188.2 L286.4,188.4 L286.4,188.6 L286.4,188.7 L286.4,188.9 L286.4,189.0 L286.5,189.2 L286.5,189.3 L286.5,189.5 L286.5,189.7 L286.5,189.8 L286.5,190.0 L286.6,190.1 L286.6,190.3 L286.6,190.5 L286.6,190.6 L286.6,190.8 L286.6,190.9 L286.7,191.1 L286.7,191.2 L286.7,191.4 L286.7,191.6 L286.7,191.7 L286.7,191.9 L286.8,192.0 L286.8,192.2 L286.8,192.4 L286.8,192.5 L286.8,192.7 L286.8,192.8 L286.8,193.0 L286.8,193.2 L286.9,193.3 L286.9,193.5 L286.9,193.6 L286.9,193.8 L286.9,193.9 L286.9,194.1 L286.9,194.3 L286.9,194.4 L286.9,194.6 L286.9,194.7 L287.0,194.9 L287.0,195.1 L287.0,195.2 L287.0,195.4 L287.0,195.5 L287.0,195.7 L287.0,195.9 L287.0,196.0 L287.0,196.2 L287.0,196.3 L287.0,196.5 L287.0,196.7 L287.0,196.8 L287.1,197.0 L287.1,197.1 L287.1,197.3 L287.1,197.4 L287.1,197.6 L287.1,197.8 L287.1,197.9 L287.1,198.1 L287.1,198.2 L287.1,198.4 L287.1,198.6 L287.1,198.7 L287.1,198.9 L287.1,199.0 L287.1,199.2 L287.1,199.4 L287.1,199.5 L287.1,199.7 L287.1,199.8 L287.1,200.0" fill="none" stroke="var(--accent2)" stroke-width="1.2" marker-end="url(#ah)" stroke-linejoin="round" stroke-linecap="round"/><circle cx="87.5" cy="200.0" r="5.0" fill="var(--hi)" stroke="none" stroke-width="1.5"/><text x="91.5" y="183.0" text-anchor="middle" fill="var(--hi)" style="font-size:11.5px;">1/S = 0.192</text><circle cx="304.5" cy="200.0" r="5.0" fill="var(--accent2)" stroke="none" stroke-width="1.5"/><text x="312.5" y="187.0" text-anchor="start" fill="var(--accent2)" style="font-size:11.5px;">S = 5.21</text><circle cx="204.6" cy="308.1" r="4.6" fill="var(--accent)" stroke="none" stroke-width="1.5"/><text x="212.6" y="324.1" text-anchor="start" fill="var(--accent)" style="font-size:11.5px;">z<tspan baseline-shift="sub" style="font-size:8.3px">L</tspan> = 0.4 − j1</text><text x="408.0" y="40.0" text-anchor="start" fill="currentColor" style="font-size:11.2px;font-weight:600;">Z₀ = 50 Ω, Z<tspan baseline-shift="sub" style="font-size:8.1px">L</tspan> = 20 − j50 Ω, λ = v/f = 50 cm</text><text x="408.0" y="67.0" text-anchor="start" fill="var(--accent)" style="font-size:11.2px;">Γ<tspan baseline-shift="sub" style="font-size:8.1px">L</tspan> = 0.678 ∠ −85.4° = 0.678 ∠ 274.6°</text><text x="408.0" y="85.0" text-anchor="start" fill="var(--accent)" style="font-size:11.2px;">VSWR = 5.21,  reflected 45.9 %</text><text x="408.0" y="103.0" text-anchor="start" fill="var(--muted)" style="font-size:11.2px;">radius through z<tspan baseline-shift="sub" style="font-size:8.1px">L</tspan>: 0.369λ WTG</text><text x="408.0" y="130.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;font-weight:600;">at the voltage minimum (left axis, 0.5λ):</text><text x="408.0" y="148.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;">d<tspan baseline-shift="sub" style="font-size:8.1px">min</tspan> = 0.5λ − 0.369λ = 0.131λ = 6.57 cm</text><text x="408.0" y="166.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;font-weight:600;">Z = 50/5.21 = 9.60 Ω → Z<tspan baseline-shift="sub" style="font-size:8.1px">q</tspan> = 21.9 Ω</text><text x="408.0" y="193.0" text-anchor="start" fill="var(--accent2)" style="font-size:11.2px;font-weight:600;">at the voltage maximum (right axis):</text><text x="408.0" y="211.0" text-anchor="start" fill="var(--accent2)" style="font-size:11.2px;">d<tspan baseline-shift="sub" style="font-size:8.1px">max</tspan> = d<tspan baseline-shift="sub" style="font-size:8.1px">min</tspan> + 0.25λ = 0.381λ = 19.07 cm</text><text x="408.0" y="229.0" text-anchor="start" fill="var(--accent2)" style="font-size:11.2px;font-weight:600;">Z = 50 × 5.21 = 260.4 Ω → Z<tspan baseline-shift="sub" style="font-size:8.1px">q</tspan> = 114.1 Ω</text></svg><figcaption>Where the line impedance is real (computed). z<sub>L</sub> = 0.4 − j1 is in the lower (capacitive) half, so the clockwise turn toward the generator meets the left-hand axis first: a voltage minimum, z = 1/S, after 0.131λ (red). Half a turn later (green, 0.381λ from the load) it meets the right-hand axis, a voltage maximum, z = S = 5.21. A quarter-wave section can go at either crossing.</figcaption></figure>

### (a) Before matching

$$
z_L = \frac{20 - j50}{50} = 0.4 - j1,\qquad \Gamma_L = \frac{z_L-1}{z_L+1} = \frac{-0.6 - j1}{1.4 - j1} = \frac{(-0.6-j1)(1.4+j1)}{1.4^2+1^2} = \frac{0.16 - j2}{2.96} = 0.054 - j0.676 .
$$

$$
\lvert\Gamma_L\rvert = 0.678,\qquad \text{VSWR} = \frac{1.678}{0.322} = 5.21,\qquad \lvert\Gamma_L\rvert^2 = 0.459 .
$$

**$\lvert\Gamma_L\rvert = 0.678$, VSWR $= 5.21$, reflected $45.9\ \%$.**

### (b) The nearest maximum and minimum

The wavelength: $\lambda = v/f = 2.5\times10^8/5\times10^8 = 0.5\ \text{m} = 50\ \text{cm}$.

The angle of $\Gamma_L$ is $\arctan(-0.676/0.054) = -85.4^\circ$, in the lower half of the chart. $\lvert\tilde V(d)\rvert = \lvert V^+\rvert\,\lvert1+\Gamma_Le^{-j2\beta d}\rvert$ is largest where the angle of $\Gamma(d)$ has dropped to $0^\circ$ (mod $360^\circ$). From $-85.4^\circ$ that needs a drop of $360^\circ - 85.4^\circ = 274.6^\circ$, which is $\theta$ taken in $[0^\circ, 360^\circ)$:

$$
d_{\max} = \frac{\theta}{720^\circ}\,\lambda = \frac{274.6^\circ}{720^\circ}\,\lambda = 0.381\lambda = 19.07\ \text{cm} .
$$

The minimum is a quarter wave away; $0.381\lambda + 0.25\lambda$ is past $\lambda/2$, so take the one before:

$$
d_{\min} = d_{\max} - \frac{\lambda}{4} = 0.131\lambda = 6.57\ \text{cm} .
$$

On the chart: the radius through $z_L$ reads $0.369\lambda$ on the WTG ring. Clockwise, the left end of the axis is at $0.5\lambda$ ($0.131\lambda$ away) and the right end at $0.75\lambda$, that is $0.25\lambda$ on the ring ($0.381\lambda$ away).

**$d_{\max} = 19.07$ cm, $d_{\min} = 6.57$ cm.**

### (c) The line impedance at the extremes

At a maximum $\Gamma(d) = +\lvert\Gamma_L\rvert$, so $z = (1+\lvert\Gamma_L\rvert)/(1-\lvert\Gamma_L\rvert) = S$; at a minimum $\Gamma(d) = -\lvert\Gamma_L\rvert$ and $z = 1/S$ ([[4-transmission-lines/36-standing-waves-and-vswr#6-useful-facts-the-vswr-is-z-at-a-maximum-and-y-at-a-minimum-slide-10|Lecture 36 §6]]):

$$
Z(d_{\max}) = Z_0S = 50\times5.208 = 260.4\ \Omega,\qquad Z(d_{\min}) = \frac{Z_0}{S} = \frac{50}{5.208} = 9.60\ \Omega .
$$

**$Z(d_{\max}) = 260.4\ \Omega$, $Z(d_{\min}) = 9.60\ \Omega$.**

### (d) Which comes first

A quarter-wave section turns $Z_2$ into $Z_q^2/Z_2$, which can equal the real $Z_0$ only if $Z_2$ is real; on this line $Z(d)$ is real only at the maxima and minima. The load is in the lower half of the chart, so the clockwise turn meets the left end of the axis first: a voltage minimum, where $z = 1/S$ (the red arc in the figure, $6.57$ cm).

- **maximum, $Z_0/\text{VSWR}$:** at a maximum the impedance is high, $Z_0S$, not low.
- **maximum, $Z_0\,\text{VSWR}$:** the right impedance for a maximum, but this load is capacitive, so a minimum comes first.
- **minimum, $Z_0/\text{VSWR}$:** right.
- **minimum, $Z_0\,\text{VSWR}$:** at a minimum the impedance is low, $Z_0/S$, not high.

**A voltage minimum, where the line impedance is $Z_0/\text{VSWR}$.**

### (e) The two sections

The section must turn the real $Z_2$ at its far end into $Z_0$: $Z_q^2/Z_2 = Z_0$, so $Z_q = \sqrt{Z_0Z_2}$.

$$
\text{at }d_{\max}:\ Z_q = \sqrt{50\times260.4} = Z_0\sqrt S = 114.1\ \Omega,\qquad \text{at }d_{\min}:\ Z_q = \sqrt{50\times9.60} = \frac{Z_0}{\sqrt S} = 21.9\ \Omega .
$$

The two multiply to $Z_0^2 = 2500\ \Omega^2$. Waves in the section travel at the same $v$, so its quarter wavelength is

$$
\ell_q = \frac{\lambda}{4} = \frac{50}{4} = 12.5\ \text{cm} .
$$

**$Z_q = 114.1\ \Omega$ at $d_{\max}$, $21.9\ \Omega$ at $d_{\min}$; length $12.5$ cm.**

### (f) VSWR inside the section

The section is a line of impedance $Z_q$ ending in the real impedance $Z_2$. For a real load the VSWR is the ratio of the larger to the smaller resistance:

$$
\text{VSWR}_q = \frac{Z_0S}{Z_0\sqrt S} = \sqrt S = \sqrt{5.208} = 2.28\qquad\Big(\text{or }\frac{Z_0/\sqrt S}{Z_0/S} = \sqrt S\text{ for the other design}\Big).
$$

**VSWR$_q = 2.28$.**

### (g) The statement pool

PrairieLearn shows five of these ten.

- **With the section in place, the VSWR on the main line between the generator and the section is 1.** True: the section presents $Z_0$, so nothing is reflected up the main line.
- **On the piece of line between the load and the section, the VSWR is the same as before matching.** True: that piece still ends in $Z_L$, so its $\lvert\Gamma\rvert$ is still 0.678.
- **A quarter-wave section connected directly at this load, with $Z_q = \sqrt{Z_0\lvert Z_L\rvert}$, would also match it.** False: $\sqrt{50\times53.9} = 51.9\ \Omega$ gives $Z_q^2/Z_L = 18.6 + j46.4\ \Omega$, complex. A quarter-wave section can match only a real impedance.
- **Once built, the match holds at every frequency.** False: the section is a quarter wave, and sits at a voltage extreme, only at the design frequency.
- **With the match in place and lossless lines, all the power sent down the main line reaches the load.** True: nothing is reflected at the section, and nothing is absorbed on the way.
- **Inside the quarter-wave section there is no standing wave.** False: it ends in $Z_2 \ne Z_q$; its VSWR is $\sqrt S = 2.28$.
- **A half-wave section of any characteristic impedance, inserted instead, would leave the mismatch as it was.** True: a half-wave section repeats the impedance at its far end.
- **The section works at any distance from the load, as long as it is a quarter wave long.** False: it needs a real impedance at its far end, only at maxima and minima.
- **Moving the section $\lambda/2$ farther from the load, with the same $Z_q$, also gives a match.** True: the line impedance repeats every $\lambda/2$.
- **The design at a voltage maximum and the design at a voltage minimum use the same $Z_q$.** False: $114.1\ \Omega$ and $21.9\ \Omega$.

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\lvert\Gamma_L\rvert$, VSWR, reflected | $0.678$, $5.21$, $45.9\ \%$ |
| (b) | $d_{\max}$, $d_{\min}$ | $19.07$ cm, $6.57$ cm |
| (c) | $Z(d_{\max})$, $Z(d_{\min})$ | $260.4\ \Omega$, $9.60\ \Omega$ |
| (d) | first insertion point | a voltage minimum, $Z_0/\text{VSWR}$ |
| (e) | $Z_q$ at $d_{\max}$, at $d_{\min}$ | $114.1\ \Omega$, $21.9\ \Omega$ |
| (e) | length | $12.5$ cm |
| (f) | VSWR$_q$ | $2.28$ |
| (g) | true statements | the ones marked True above (five are shown) |

## Traps

> [!trap] What this question is built to catch
> - **Not at the load.** A complex $Z_L$ needs a complex $Z_q$; go to a voltage extreme first, where the line impedance is real.
> - **$\theta$ in $[0^\circ, 360^\circ)$.** With $\theta = -85.4^\circ$, $\theta\lambda/4\pi$ is negative: add $360^\circ$ (here $274.6^\circ$), or $\lambda/2$ to the distance.
> - **High at a maximum, low at a minimum:** $Z_0S$ and $Z_0/S$. Swapping them swaps the two sections.
> - **Capacitive loads meet a minimum first, inductive loads a maximum.** Read the half of the chart before choosing in (d).
> - **De-normalize:** $Z_q = Z_0\sqrt S$, not $\sqrt S$.
> - **Three pieces of line:** the generator side is flat (VSWR 1), the section has VSWR $\sqrt S$, the load side keeps the original VSWR.

## How the variants differ

- **Numbers.** $Z_0$ = 50, 75 or 100 Ω; $z_L = r \pm jx$ with $r$ from 0.2 to 3 and $x$ from 0.4 to 2 (whole ohms), kept if $0.25 \le \lvert\Gamma_L\rvert \le 0.72$; $v$ (1.5, 2, 2.5 or $3\times10^8$ m/s) and $f$ (100 MHz to 1 GHz) from a list, so $\lambda$ is anything from 20 cm to 3 m.
- **Capacitive load** ($x \lt 0$, this variant): the minimum comes first, $d_{\min} = d_{\max} - \lambda/4$, and (d) is "a minimum, $Z_0/\text{VSWR}$".
- **Inductive load** ($x \gt 0$): $\theta$ is between $0^\circ$ and $180^\circ$, the maximum comes first, $d_{\min} = d_{\max} + \lambda/4$, and (d) is "a maximum, $Z_0\,\text{VSWR}$".
- **The statements:** five of the ten above, in a random order. The answers (e)–(f) use the same two formulas in every case.

## Related

- [[4-transmission-lines/37-average-power-and-quarter-wave-matching#3-a-quarter-wave-matching-transformer-for-a-reactive-load-slides-68|Lecture 37 §3: a quarter-wave transformer for a reactive load]] · [[4-transmission-lines/37-average-power-and-quarter-wave-matching#5-example-design-a-qwt-two-choices-slide-10|§5: two choices]] · [[4-transmission-lines/37-average-power-and-quarter-wave-matching#8-three-segments-on-the-chart-slides-1314-and-the-inked-chart|§8: three segments on the chart]]
- [[4-transmission-lines/37-average-power-and-quarter-wave-matching#10-recipe-and-traps-this-sites|Lecture 37 recipe and traps]] · [[4-transmission-lines/36-standing-waves-and-vswr#6-useful-facts-the-vswr-is-z-at-a-maximum-and-y-at-a-minimum-slide-10|Lecture 36 §6: the VSWR is z at a maximum]]
- [[concepts/quarter-wave-transformer|Quarter-wave transformer]] · [[concepts/impedance-matching|Impedance matching]] · [[concepts/vswr|VSWR]]
- Practice: [[practice/37-quarter-wave-matching#375-both-choices-for-a-capacitive-load|37.5 Both choices for a capacitive load]] · [[practice/37-quarter-wave-matching#373-the-matched-line-true-or-false|37.3 The matched line, true or false]] · [[practice/37-quarter-wave-matching#376-three-circles-for-a-small-load|37.6 Three circles for a small load]]
- [[exams/final-practice#4-matching-a-complex-load-with-a-quarter-wave-section|Practice final, problem 4]] · [[0-toolkit/10-lectures-31-37-summary#4-power-and-matching|Lectures 31–37 summary: power and matching]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
