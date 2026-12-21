---
title: "An unknown load from a standing-wave measurement"
description: "Worked variant (seed 3265) of the PrairieLearn question `vswr-slotted-line`: from probe readings of 12 V and 4 V and minima at 0.6 cm and 3.6 cm on a 100 Ω air line, find λ, f, the VSWR, Γ_L, the load, the nearest maximum and the power; with the true/false pool on standing waves."
tags: [prairielearn, worked-variant, transmission-lines, smith-chart]
aliases: ["vswr-slotted-line"]
---

This is the PrairieLearn question `transmission-lines/vswr-slotted-line`. It is the "Standing waves and VSWR" problem of both **Practice 9 · Final review** and **Practice Exam 3 · Final practice exam**. It uses [[4-transmission-lines/36-standing-waves-and-vswr|Lecture 36]] (the standing-wave pattern, the VSWR, and the notes' method of reading a load back from a measurement) and [[4-transmission-lines/37-average-power-and-quarter-wave-matching#1-average-power-slide-2|Lecture 37 §1]] (average power). This page solves one variant, seed 3265. The variants on [pl.vops.ch](https://pl.vops.ch) have other readings, spacings and $Z_0$; when the first minimum is farther than $\lambda/4$ from the load, the load is inductive instead of capacitive and the nearest maximum is on the other side of the minimum.

## The variant (seed 3265)

A lossless, air-filled line ($v = c = 3\times10^{8}\ \mathrm{m/s}$) with $Z_0 = 100\ \Omega$ ends in an unknown load $Z_L$. A probe sliding along the line measures the magnitude of the voltage phasor. It finds a largest value $\lvert\tilde V\rvert_{\max} = 12\ \mathrm{V}$ and a smallest value $\lvert\tilde V\rvert_{\min} = 4\ \mathrm{V}$, and the two voltage *minima* nearest the load are at $d = 0.6\ \mathrm{cm}$ and $d = 3.6\ \mathrm{cm}$ from the load.

$d$ is measured from the load toward the generator. Phasors are peak values. Give $\angle\Gamma_L$ between $-180^\circ$ and $180^\circ$.

**(a)** Find the wavelength on the line (cm) and the frequency (GHz).

**(b)** Find the VSWR and $\lvert\Gamma_L\rvert$.

**(c)** Before computing: from the position of the first minimum alone, the load is (PrairieLearn may show the options in another order)
- capacitive: $\text{Im}\,Z_L \lt 0$
- purely resistive, with $R_L \gt Z_0$
- purely resistive, with $R_L \lt Z_0$
- inductive: $\text{Im}\,Z_L \gt 0$

**(d)** Find the angle of $\Gamma_L$ (degrees) and the load impedance: $\text{Re}\,Z_L$ and $\text{Im}\,Z_L$ ($\Omega$).

**(e)** How far from the load is the nearest voltage *maximum* (cm)?

**(f)** What percentage of the incident power does the load reflect? Find also the amplitude of the incident voltage wave $\lvert V^+\rvert$ (V) and the time-average power delivered to the load $\langle P\rangle$ (mW).

**(g)** Select every true statement about standing waves on a lossless line. PrairieLearn shows five statements drawn at random from a pool of twelve; the whole pool is solved below.

Try it first, then read on.

## The plan

> [!recipe] From the probe readings back to the load
> 1. **Wavelength:** adjacent minima are $\lambda/2$ apart. Then $f = v/\lambda$.
> 2. **Magnitude:** $S = V_{\max}/V_{\min}$, $\lvert\Gamma_L\rvert = (S-1)/(S+1)$.
> 3. **Angle:** at a minimum $\Gamma(d_{\min})$ is real and negative, so $\angle\Gamma_L - 720^\circ\cdot d_{\min}/\lambda = -180^\circ$. On the chart: start at $z = 1/S$ on the left-hand axis and turn $d_{\min}$ **toward the load** (counter-clockwise).
> 4. **Load:** $z_L = (1+\Gamma_L)/(1-\Gamma_L)$, $Z_L = Z_0z_L$.
> 5. **Maximum:** a quarter wave from the minimum, on the side that stays in $[0, \lambda/2)$.
> 6. **Power:** $\lvert V^+\rvert = (V_{\max}+V_{\min})/2$, $\langle P\rangle = \lvert V^+\rvert^2(1-\lvert\Gamma_L\rvert^2)/2Z_0 = V_{\max}V_{\min}/2Z_0$.

## Solution

<figure class="ece-fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 400" width="680" height="400" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:14px"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><path d="M356.0,200.0 L355.6,189.5 L354.9,182.6 L353.8,175.7 L352.3,168.9 L350.5,162.1 L348.4,155.5 L345.9,149.0 L341.5,139.5 L338.1,133.3 L334.5,127.4 L330.5,121.6 L326.3,116.1 L321.8,110.8 L316.9,105.7 L311.9,100.9 L306.6,96.4 L298.2,90.1 L292.3,86.3 L286.3,82.8 L280.1,79.7 L273.7,76.8 L267.2,74.3 L260.5,72.2 L253.8,70.4 L247.0,68.9 L236.6,67.4 L229.6,66.8 L222.7,66.7 L215.7,66.8 L208.7,67.4 L201.8,68.3 L194.9,69.6 L184.8,72.2 L178.2,74.3 L171.6,76.8 L165.3,79.7 L159.0,82.8 L153.0,86.3 L147.1,90.1 L138.8,96.4 L133.4,100.9 L128.4,105.7 L123.6,110.8 L119.0,116.1 L114.8,121.6 L110.8,127.4 L107.2,133.3 L103.9,139.5 L99.5,149.0 L97.0,155.5 L94.8,162.1 L93.0,168.9 L91.6,175.7 L90.1,186.1 L89.5,193.0 L89.3,200.0 L89.5,207.0 L90.1,213.9 L91.0,220.9 L92.2,227.7 L94.8,237.9 L97.0,244.5 L99.5,251.0 L102.3,257.4 L105.5,263.6 L109.0,269.7 L112.8,275.5 L116.9,281.2 L121.3,286.6 L128.4,294.3 L133.4,299.1 L138.8,303.6 L144.3,307.9 L150.0,311.8 L159.0,317.2 L165.3,320.3 L171.6,323.2 L178.2,325.7 L184.8,327.8 L191.5,329.6 L198.4,331.1 L205.3,332.2 L212.2,332.9 L222.7,333.3 L229.6,333.2 L236.6,332.6 L243.5,331.7 L250.4,330.4 L260.5,327.8 L267.2,325.7 L273.7,323.2 L280.1,320.3 L286.3,317.2 L292.3,313.7 L298.2,309.9 L306.6,303.6 L311.9,299.1 L316.9,294.3 L321.8,289.2 L326.3,283.9 L332.6,275.5 L336.4,269.7 L339.8,263.6 L343.0,257.4 L345.9,251.0 L348.4,244.5 L350.5,237.9 L353.1,227.7 L354.4,220.9 L355.3,213.9 L355.8,207.0 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.4,188.9 L353.7,177.8 L350.8,167.0 L347.9,159.2 L343.1,149.1 L337.2,139.6 L332.2,132.9 L324.8,124.6 L318.6,118.9 L309.7,112.1 L300.2,106.3 L290.2,101.5 L279.6,97.7 L268.8,95.1 L257.7,93.7 L249.3,93.3 L238.2,93.9 L227.2,95.7 L219.0,97.7 L208.5,101.5 L198.4,106.3 L191.2,110.5 L182.2,117.1 L173.9,124.6 L168.2,130.7 L161.4,139.6 L155.6,149.1 L150.8,159.2 L147.1,169.7 L144.5,180.6 L143.0,191.6 L142.7,200.0 L143.0,208.4 L144.5,219.4 L147.1,230.3 L150.8,240.8 L155.6,250.9 L161.4,260.4 L168.2,269.3 L173.9,275.4 L182.2,282.9 L191.2,289.5 L198.4,293.7 L208.5,298.5 L219.0,302.3 L229.9,304.9 L241.0,306.3 L249.3,306.7 L260.5,306.1 L268.8,304.9 L279.6,302.3 L290.2,298.5 L300.2,293.7 L307.4,289.5 L316.5,282.9 L324.8,275.4 L332.2,267.1 L338.8,258.1 L344.4,248.4 L347.9,240.8 L350.8,233.0 L353.7,222.2 L355.4,211.1 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.8,193.7 L354.7,185.4 L352.7,177.3 L349.9,169.4 L346.3,161.8 L341.9,154.7 L336.8,148.0 L332.6,143.4 L326.3,137.8 L321.3,134.1 L314.2,129.7 L306.6,126.1 L298.7,123.3 L292.6,121.7 L284.4,120.4 L276.0,120.0 L267.6,120.4 L261.4,121.3 L253.3,123.3 L245.4,126.1 L239.7,128.7 L232.4,132.9 L225.7,137.8 L219.4,143.4 L215.2,148.0 L210.1,154.7 L205.7,161.8 L202.1,169.4 L199.3,177.3 L197.7,183.4 L196.4,191.6 L196.0,200.0 L196.4,208.4 L197.7,216.6 L199.9,224.7 L202.1,230.6 L205.7,238.2 L210.1,245.3 L215.2,252.0 L219.4,256.6 L225.7,262.2 L232.4,267.1 L239.7,271.3 L245.4,273.9 L253.3,276.7 L261.4,278.7 L267.6,279.6 L276.0,280.0 L282.3,279.8 L290.6,278.7 L298.7,276.7 L306.6,273.9 L312.3,271.3 L319.6,267.1 L326.3,262.2 L332.6,256.6 L338.2,250.3 L343.1,243.6 L347.3,236.3 L349.9,230.6 L352.7,222.7 L354.7,214.6 L355.8,206.3 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.7,194.4 L354.8,188.9 L353.8,184.9 L351.9,179.6 L349.5,174.6 L346.6,169.8 L344.1,166.4 L340.4,162.3 L336.2,158.6 L332.9,156.0 L328.1,153.1 L323.1,150.7 L317.8,148.9 L312.4,147.6 L306.9,146.8 L302.7,146.7 L297.1,147.0 L292.9,147.6 L287.5,148.9 L282.3,150.7 L278.5,152.5 L273.6,155.3 L269.1,158.6 L265.0,162.3 L261.2,166.4 L257.9,171.0 L255.1,175.8 L253.4,179.6 L251.5,184.9 L250.2,190.3 L249.5,195.8 L249.3,200.0 L249.6,205.6 L250.5,211.1 L251.9,216.5 L253.4,220.4 L255.8,225.4 L258.7,230.2 L262.1,234.6 L265.0,237.7 L269.1,241.4 L273.6,244.7 L277.2,246.9 L282.3,249.3 L287.5,251.1 L292.9,252.4 L298.5,253.2 L302.7,253.3 L308.2,253.0 L313.8,252.2 L317.8,251.1 L323.1,249.3 L328.1,246.9 L331.7,244.7 L336.2,241.4 L340.4,237.7 L344.1,233.6 L346.6,230.2 L349.5,225.4 L351.9,220.4 L353.8,215.1 L354.8,211.1 L355.7,205.6 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.4,194.5 L354.0,189.8 L351.7,185.5 L348.2,181.1 L343.9,177.6 L339.5,175.4 L334.9,173.9 L329.3,173.3 L324.5,173.8 L319.1,175.4 L314.8,177.6 L310.5,181.1 L307.0,185.5 L304.7,189.8 L303.1,195.1 L302.7,200.0 L303.1,204.9 L304.7,210.2 L307.4,215.1 L310.5,218.9 L314.8,222.4 L319.1,224.6 L324.5,226.2 L329.3,226.7 L334.9,226.1 L339.5,224.6 L343.9,222.4 L348.2,218.9 L351.3,215.1 L354.0,210.2 L355.4,205.5 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M48.3,138.5 L66.8,145.9 L85.5,152.9 L104.7,159.5 L122.6,165.2 L144.0,171.4 L163.4,176.5 L184.2,181.3 L200.3,184.7 L216.4,187.7 L237.4,191.2 L257.1,193.9 L279.0,196.3 L297.4,197.8 L317.2,199.1 L336.6,199.8 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M48.3,261.5 L66.8,254.1 L85.5,247.1 L104.7,240.5 L122.6,234.8 L144.0,228.6 L163.4,223.5 L184.2,218.7 L200.3,215.3 L216.4,212.3 L237.4,208.8 L257.1,206.1 L279.0,203.7 L297.4,202.2 L317.2,200.9 L336.6,200.2 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M100.0,72.0 L111.1,86.0 L123.2,99.6 L136.4,112.7 L149.4,124.3 L158.8,132.0 L165.7,137.3 L181.2,148.1 L189.7,153.4 L198.6,158.6 L212.4,166.0 L226.6,172.7 L236.0,176.7 L245.4,180.3 L263.4,186.3 L271.9,188.7 L283.7,191.7 L300.9,195.2 L319.6,197.9 L337.9,199.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M100.0,328.0 L111.1,314.0 L123.2,300.4 L136.4,287.3 L149.4,275.7 L158.8,268.0 L165.7,262.7 L181.2,251.9 L189.7,246.6 L198.6,241.4 L212.4,234.0 L226.6,227.3 L236.0,223.3 L245.4,219.7 L263.4,213.7 L271.9,211.3 L283.7,208.3 L300.9,204.8 L319.6,202.1 L337.9,200.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M196.0,40.0 L196.2,47.6 L196.7,54.9 L197.5,62.0 L198.9,70.1 L200.7,78.3 L202.6,85.6 L205.4,93.9 L207.6,99.9 L210.4,106.3 L213.6,113.0 L217.4,120.0 L221.8,127.1 L226.7,134.2 L232.1,141.3 L241.3,151.5 L251.3,161.0 L258.3,166.7 L265.4,171.9 L272.5,176.5 L279.6,180.6 L286.4,184.1 L293.0,187.1 L299.2,189.6 L307.8,192.6 L315.4,194.8 L324.0,196.8 L332.6,198.3 L340.1,199.2 L347.9,199.8 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M196.0,360.0 L196.2,352.4 L196.7,345.1 L197.5,338.0 L198.9,329.9 L200.7,321.7 L202.6,314.4 L205.4,306.1 L207.6,300.1 L210.4,293.7 L213.6,287.0 L217.4,280.0 L221.8,272.9 L226.7,265.8 L232.1,258.7 L241.3,248.5 L251.3,239.0 L258.3,233.3 L265.4,228.1 L272.5,223.5 L279.6,219.4 L286.4,215.9 L293.0,212.9 L299.2,210.4 L307.8,207.4 L315.4,205.2 L324.0,203.2 L332.6,201.7 L340.1,200.8 L347.9,200.2 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M292.0,72.0 L288.7,76.7 L285.9,81.4 L283.4,86.3 L281.0,92.2 L279.5,96.7 L278.0,102.2 L276.8,108.6 L276.3,113.4 L276.0,118.6 L276.1,124.3 L276.7,130.3 L277.7,136.5 L280.4,146.1 L284.3,155.5 L289.4,164.4 L295.5,172.3 L299.8,176.9 L304.2,181.0 L308.7,184.5 L313.1,187.5 L317.3,190.0 L323.1,192.9 L328.4,195.1 L333.0,196.6 L338.1,198.0 L343.9,199.1 L349.8,199.8 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M292.0,328.0 L288.7,323.3 L285.9,318.6 L283.4,313.7 L281.0,307.8 L279.5,303.3 L278.0,297.8 L276.8,291.4 L276.3,286.6 L276.0,281.4 L276.1,275.7 L276.7,269.7 L277.7,263.5 L280.4,253.9 L284.3,244.5 L289.4,235.6 L295.5,227.7 L299.8,223.1 L304.2,219.0 L308.7,215.5 L313.1,212.5 L317.3,210.0 L323.1,207.1 L328.4,204.9 L333.0,203.4 L338.1,202.0 L343.9,200.9 L349.8,200.2 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M343.7,138.5 L338.6,141.2 L334.2,144.6 L330.6,148.5 L327.5,153.5 L325.3,158.9 L324.3,163.7 L324.0,168.9 L324.6,174.3 L326.2,179.5 L328.4,184.3 L331.2,188.3 L335.3,192.4 L340.1,195.8 L344.9,198.0 L350.2,199.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M343.7,261.5 L338.6,258.8 L334.2,255.4 L330.6,251.5 L327.5,246.5 L325.3,241.1 L324.3,236.3 L324.0,231.1 L324.6,225.7 L326.2,220.5 L328.4,215.7 L331.2,211.7 L335.3,207.6 L340.1,204.2 L344.9,202.0 L350.2,200.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><line x1="36.0" y1="200.0" x2="356.0" y2="200.0" stroke="currentColor" stroke-width="0.9" opacity="0.6" stroke-linecap="round"/><path d="M356.0,200.0 L355.8,191.6 L355.1,183.3 L353.3,170.8 L351.6,162.6 L349.4,154.6 L346.8,146.6 L343.8,138.8 L340.4,131.1 L336.6,123.7 L332.4,116.4 L327.9,109.4 L322.9,102.6 L317.7,96.1 L309.1,86.9 L303.1,81.1 L296.7,75.7 L290.0,70.6 L283.1,65.8 L276.0,61.4 L268.6,57.4 L257.2,52.2 L249.4,49.2 L241.4,46.6 L233.4,44.4 L225.2,42.7 L212.7,40.9 L204.4,40.2 L196.0,40.0 L187.6,40.2 L179.3,40.9 L166.8,42.7 L158.6,44.4 L150.6,46.6 L142.6,49.2 L134.8,52.2 L127.1,55.6 L119.7,59.4 L108.9,65.8 L102.0,70.6 L95.3,75.7 L88.9,81.1 L82.9,86.9 L77.1,92.9 L71.7,99.3 L66.6,106.0 L61.8,112.9 L57.4,120.0 L53.4,127.4 L48.2,138.8 L45.2,146.6 L42.6,154.6 L40.4,162.6 L38.7,170.8 L36.9,183.3 L36.2,191.6 L36.0,200.0 L36.2,208.4 L36.9,216.7 L38.0,225.0 L39.5,233.3 L42.6,245.4 L45.2,253.4 L48.2,261.2 L51.6,268.9 L55.4,276.3 L59.6,283.6 L64.1,290.6 L69.1,297.4 L74.3,303.9 L82.9,313.1 L88.9,318.9 L95.3,324.3 L102.0,329.4 L108.9,334.2 L116.0,338.6 L123.4,342.6 L134.8,347.8 L146.6,352.2 L154.6,354.5 L162.7,356.5 L171.0,358.0 L179.3,359.1 L187.6,359.8 L196.0,360.0 L208.6,359.5 L216.9,358.6 L225.2,357.3 L233.4,355.6 L241.4,353.4 L249.4,350.8 L257.2,347.8 L268.6,342.6 L276.0,338.6 L283.1,334.2 L290.0,329.4 L296.7,324.3 L303.1,318.9 L309.1,313.1 L314.9,307.1 L320.3,300.7 L325.4,294.0 L330.2,287.1 L334.6,280.0 L338.6,272.6 L343.8,261.2 L348.2,249.4 L350.5,241.4 L352.5,233.3 L354.0,225.0 L355.1,216.7 L355.8,208.4 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/><text x="38.0" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">0</text><text x="91.3" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">0.2</text><text x="144.7" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">0.5</text><text x="198.0" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">1</text><text x="251.3" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">2</text><text x="304.7" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">5</text><text x="35.8" y="136.7" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j0.2</text><text x="35.8" y="270.3" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j0.2</text><text x="91.8" y="64.6" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j0.5</text><text x="91.8" y="342.4" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j0.5</text><text x="196.0" y="29.9" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j1</text><text x="196.0" y="377.1" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j1</text><text x="300.2" y="64.6" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j2</text><text x="300.2" y="342.4" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j2</text><text x="356.2" y="136.7" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j5</text><text x="356.2" y="270.3" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j5</text><path d="M276.0,200.0 L275.6,191.6 L274.7,185.4 L272.7,177.3 L269.9,169.4 L266.3,161.8 L261.9,154.7 L256.8,148.0 L252.6,143.4 L246.3,137.8 L241.3,134.1 L234.2,129.7 L226.6,126.1 L218.7,123.3 L212.6,121.7 L204.4,120.4 L196.0,120.0 L187.6,120.4 L179.4,121.7 L173.3,123.3 L165.4,126.1 L159.7,128.7 L152.4,132.9 L145.7,137.8 L139.4,143.4 L135.2,148.0 L130.1,154.7 L125.7,161.8 L122.1,169.4 L119.3,177.3 L117.7,183.4 L116.4,191.6 L116.0,200.0 L116.4,208.4 L117.7,216.6 L119.3,222.7 L122.1,230.6 L124.7,236.3 L128.9,243.6 L133.8,250.3 L139.4,256.6 L145.7,262.2 L152.4,267.1 L159.7,271.3 L165.4,273.9 L173.3,276.7 L181.4,278.7 L187.6,279.6 L196.0,280.0 L202.3,279.8 L210.6,278.7 L218.7,276.7 L226.6,273.9 L232.3,271.3 L239.6,267.1 L246.3,262.2 L252.6,256.6 L258.2,250.3 L263.1,243.6 L267.3,236.3 L269.9,230.6 L272.7,222.7 L274.7,214.6 L275.6,208.4 L276.0,200.0" fill="none" stroke="var(--accent)" stroke-width="1.2" stroke-dasharray="4 3" stroke-linejoin="round" stroke-linecap="round"/><path d="M116.0,200.0 L116.3,206.7 L117.0,212.5 L118.3,219.1 L119.9,224.7 L121.9,230.2 L124.7,236.3 L127.6,241.4 L131.3,247.0 L135.4,252.3 L139.4,256.6 L143.7,260.6 L149.0,264.7 L153.8,268.0 L159.7,271.3 L165.0,273.7 L171.3,276.1" fill="none" stroke="var(--hi)" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M153.3,267.7 L153.4,267.7 L153.4,267.7 L153.5,267.8 L153.5,267.8 L153.6,267.8 L153.6,267.9 L153.7,267.9 L153.7,267.9 L153.8,268.0 L153.8,268.0 L153.9,268.0 L153.9,268.0 L154.0,268.1 L154.0,268.1 L154.1,268.1 L154.1,268.2 L154.2,268.2 L154.2,268.2 L154.3,268.3 L154.3,268.3 L154.4,268.3 L154.4,268.4 L154.5,268.4 L154.6,268.4 L154.6,268.5 L154.7,268.5 L154.7,268.5 L154.8,268.5 L154.8,268.6 L154.9,268.6 L154.9,268.6 L155.0,268.7 L155.0,268.7 L155.1,268.7 L155.1,268.8 L155.2,268.8 L155.2,268.8 L155.3,268.9 L155.3,268.9 L155.4,268.9 L155.4,268.9 L155.5,269.0 L155.5,269.0 L155.6,269.0 L155.6,269.1 L155.7,269.1 L155.7,269.1 L155.8,269.2 L155.8,269.2 L155.9,269.2 L155.9,269.2 L156.0,269.3 L156.0,269.3 L156.1,269.3 L156.2,269.4 L156.2,269.4 L156.3,269.4 L156.3,269.5 L156.4,269.5 L156.4,269.5 L156.5,269.5 L156.5,269.6 L156.6,269.6 L156.6,269.6 L156.7,269.7 L156.7,269.7 L156.8,269.7 L156.8,269.8 L156.9,269.8 L156.9,269.8 L157.0,269.8 L157.0,269.9 L157.1,269.9 L157.1,269.9 L157.2,270.0 L157.2,270.0 L157.3,270.0 L157.4,270.0 L157.4,270.1 L157.5,270.1" fill="none" stroke="var(--hi)" stroke-width="1.3" marker-end="url(#ah)" stroke-linejoin="round" stroke-linecap="round"/><path d="M175.7,262.4 L169.0,259.8 L164.7,257.7 L160.6,255.2 L156.6,252.5 L152.9,249.4 L149.4,246.1 L146.1,242.6 L143.1,238.8 L140.4,234.9 L138.0,230.7 L135.9,226.4 L133.4,219.6 L132.1,215.0 L131.2,210.3 L130.6,205.5 L130.4,200.7 L130.7,193.5 L131.4,188.7 L132.4,184.0 L133.7,179.4 L135.4,174.9 L137.4,170.5 L139.7,166.3 L142.3,162.3 L145.2,158.5 L150.1,153.1 L153.7,149.9 L157.4,146.9 L161.4,144.2 L165.6,141.9 L172.2,138.9 L176.7,137.3 L181.4,136.1 L186.1,135.2 L190.9,134.6 L195.7,134.4 L200.5,134.6 L205.2,135.1 L210.0,135.9 L214.6,137.1 L219.2,138.6 L225.8,141.5 L232.0,145.2 L235.9,148.0 L239.6,151.0 L243.1,154.3 L246.3,157.9 L249.3,161.7 L251.9,165.7 L254.3,169.9 L256.3,174.3 L258.1,178.8 L259.5,183.4 L260.9,190.4 L261.4,195.2 L261.6,200.0" fill="none" stroke="var(--accent2)" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round"/><path d="M261.1,192.1 L261.1,192.2 L261.2,192.3 L261.2,192.4 L261.2,192.5 L261.2,192.6 L261.2,192.7 L261.2,192.8 L261.2,192.9 L261.2,193.0 L261.2,193.1 L261.2,193.2 L261.3,193.3 L261.3,193.4 L261.3,193.5 L261.3,193.6 L261.3,193.7 L261.3,193.8 L261.3,193.9 L261.3,194.0 L261.3,194.1 L261.3,194.2 L261.4,194.3 L261.4,194.4 L261.4,194.5 L261.4,194.6 L261.4,194.7 L261.4,194.8 L261.4,194.9 L261.4,195.0 L261.4,195.1 L261.4,195.2 L261.4,195.3 L261.4,195.4 L261.4,195.5 L261.5,195.6 L261.5,195.7 L261.5,195.8 L261.5,195.9 L261.5,196.0 L261.5,196.1 L261.5,196.2 L261.5,196.3 L261.5,196.4 L261.5,196.5 L261.5,196.6 L261.5,196.7 L261.5,196.8 L261.5,196.9 L261.5,197.0 L261.5,197.0 L261.5,197.1 L261.5,197.2 L261.5,197.3 L261.6,197.4 L261.6,197.5 L261.6,197.6 L261.6,197.7 L261.6,197.8 L261.6,197.9 L261.6,198.0 L261.6,198.1 L261.6,198.2 L261.6,198.3 L261.6,198.4 L261.6,198.5 L261.6,198.6 L261.6,198.7 L261.6,198.8 L261.6,198.9 L261.6,199.0 L261.6,199.1 L261.6,199.2 L261.6,199.3 L261.6,199.4 L261.6,199.5 L261.6,199.6 L261.6,199.7 L261.6,199.8 L261.6,199.9 L261.6,200.0" fill="none" stroke="var(--accent2)" stroke-width="1.2" marker-end="url(#ah)" stroke-linejoin="round" stroke-linecap="round"/><circle cx="116.0" cy="200.0" r="4.4" fill="var(--accent2)" stroke="none" stroke-width="1.5"/><text x="110.0" y="191.0" text-anchor="end" fill="var(--accent2)" style="font-size:11.5px;">V<tspan baseline-shift="sub" style="font-size:8.3px">min</tspan>: 1/3</text><circle cx="276.0" cy="200.0" r="4.4" fill="var(--accent2)" stroke="none" stroke-width="1.5"/><text x="286.0" y="190.0" text-anchor="start" fill="var(--accent2)" style="font-size:11.5px;">V<tspan baseline-shift="sub" style="font-size:8.3px">max</tspan>: 3</text><circle cx="171.3" cy="276.1" r="4.6" fill="var(--hi)" stroke="none" stroke-width="1.5"/><text x="162.3" y="291.1" text-anchor="end" fill="var(--hi)" style="font-size:11.5px;">z<tspan baseline-shift="sub" style="font-size:8.3px">L</tspan></text><text x="408.0" y="40.0" text-anchor="start" fill="currentColor" style="font-size:11.2px;font-weight:600;">Z₀ = 100 Ω; V<tspan baseline-shift="sub" style="font-size:8.1px">max</tspan> = 12 V, V<tspan baseline-shift="sub" style="font-size:8.1px">min</tspan> = 4 V</text><text x="408.0" y="58.0" text-anchor="start" fill="currentColor" style="font-size:11.2px;font-weight:600;">minima at 0.6 cm and 3.6 cm</text><text x="408.0" y="85.0" text-anchor="start" fill="currentColor" style="font-size:11.2px;">λ = 2 × 3.0 cm = 6 cm, f = c/λ = 5 GHz</text><text x="408.0" y="103.0" text-anchor="start" fill="var(--accent2)" style="font-size:11.2px;">VSWR = 12/4 = 3,  |Γ<tspan baseline-shift="sub" style="font-size:8.1px">L</tspan>| = 2/4 = 0.5</text><text x="408.0" y="121.0" text-anchor="start" fill="var(--accent2)" style="font-size:11.2px;">start at z = 1/3 (left axis): the minimum</text><text x="408.0" y="148.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;">d<tspan baseline-shift="sub" style="font-size:8.1px">min</tspan> = 0.6 cm = 0.1λ toward the load:</text><text x="408.0" y="166.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;">counter-clockwise 72°</text><text x="408.0" y="184.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;">Γ<tspan baseline-shift="sub" style="font-size:8.1px">L</tspan> = 0.5 ∠ −108°,  z<tspan baseline-shift="sub" style="font-size:8.1px">L</tspan> = 0.481 − j0.61</text><text x="408.0" y="202.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;font-weight:600;">Z<tspan baseline-shift="sub" style="font-size:8.1px">L</tspan> = 48.1 − j61 Ω  (lower half: capacitive)</text><text x="408.0" y="229.0" text-anchor="start" fill="var(--accent2)" style="font-size:11.2px;">V<tspan baseline-shift="sub" style="font-size:8.1px">max</tspan> a quarter turn on: 0.1λ + 0.25λ = 0.35λ</text><text x="408.0" y="247.0" text-anchor="start" fill="var(--accent2)" style="font-size:11.2px;font-weight:600;">d<tspan baseline-shift="sub" style="font-size:8.1px">max</tspan> = 0.35 × 6 cm = 2.1 cm</text></svg><figcaption>The measurement read backwards on the chart (computed). The VSWR of 3 fixes the circle, |Γ| = 0.5; a voltage minimum is where it crosses the left-hand axis, at z = 1/3. The load is 0.1λ from that minimum toward the load: the red arc turns 72° counter-clockwise to z<sub>L</sub> = 0.481 − j0.61. The thin green arc goes the other way, from the load toward the generator, past the minimum to the maximum on the right-hand axis, 0.35λ in all.</figcaption></figure>

### (a) Wavelength and frequency

$\lvert\tilde V(d)\rvert = \lvert V^+\rvert\,\lvert1+\Gamma_Le^{-j2\beta d}\rvert$ repeats when $2\beta d$ grows by $2\pi$, that is every $\lambda/2$. So the two minima are half a wavelength apart:

$$
\frac{\lambda}{2} = 3.6 - 0.6 = 3.0\ \text{cm},\qquad \lambda = 6\ \text{cm},\qquad f = \frac{c}{\lambda} = \frac{3\times10^8\ \text{m/s}}{0.06\ \text{m}} = 5\times10^9\ \text{Hz}.
$$

**$\lambda = 6$ cm, $f = 5$ GHz.**

### (b) VSWR and $\lvert\Gamma_L\rvert$

$$
\text{VSWR} = \frac{V_{\max}}{V_{\min}} = \frac{12}{4} = 3,\qquad \lvert\Gamma_L\rvert = \frac{S-1}{S+1} = \frac{2}{4} = 0.5 .
$$

On the chart this is the circle through $r = 3$ on the right-hand axis and $r = 1/3$ on the left.

**VSWR $= 3$, $\lvert\Gamma_L\rvert = 0.5$.**

### (c) Capacitive or inductive

In wavelengths the first minimum is at $d_{\min} = 0.6/6 = 0.1\lambda$, less than $\lambda/4$. Going from the load toward the generator the point turns clockwise on its circle. It meets the left-hand axis (a minimum) after $0.1\lambda$, before the right-hand axis (a maximum, $\lambda/4$ further on). Starting clockwise and reaching the left end first means starting in the lower half of the chart: the load is capacitive.

- **capacitive:** right.
- **resistive, $R_L \gt Z_0$:** then $\Gamma_L$ is real and positive, a maximum sits at the load, and the first minimum is exactly $\lambda/4$ away (1.5 cm, not 0.6 cm).
- **resistive, $R_L \lt Z_0$:** then a minimum sits at the load itself, at $d = 0$.
- **inductive:** an upper-half load reaches the right-hand axis (a maximum) first, and its first minimum is farther than $\lambda/4$.

**Capacitive.**

### (d) $\angle\Gamma_L$ and $Z_L$

At the minimum, $\Gamma(d_{\min}) = \Gamma_Le^{-j2\beta d_{\min}}$ is real and negative, angle $-180^\circ$:

$$
\angle\Gamma_L - 720^\circ\cdot\frac{d_{\min}}{\lambda} = -180^\circ\quad\Rightarrow\quad \angle\Gamma_L = 720^\circ\times0.1 - 180^\circ = 72^\circ - 180^\circ = -108^\circ .
$$

On the chart: start at $1/3$ on the left-hand axis and turn $0.1\lambda$ counter-clockwise ($72^\circ$, toward the load). Then

$$
\Gamma_L = 0.5\angle{-108^\circ} = -0.155 - j0.476,\qquad z_L = \frac{1+\Gamma_L}{1-\Gamma_L} = \frac{0.845 - j0.476}{1.155 + j0.476} = 0.481 - j0.610,
$$

$$
Z_L = Z_0z_L = 48.1 - j61.0\ \Omega .
$$

The negative reactance confirms (c).

**$\angle\Gamma_L = -108^\circ$; $Z_L = 48.1 - j61.0\ \Omega$.**

### (e) The nearest maximum

Maxima and minima alternate every $\lambda/4 = 1.5$ cm. The minimum is at 0.6 cm; $0.6 - 1.5$ is negative, so the nearest maximum is the one after it:

$$
d_{\max} = d_{\min} + \frac{\lambda}{4} = 0.6 + 1.5 = 2.1\ \text{cm}.
$$

On the chart: from the load, $0.1\lambda$ clockwise to the minimum and $0.25\lambda$ more to the maximum, $0.35\lambda = 2.1$ cm in all (the thin green arc).

**$d_{\max} = 2.1$ cm.**

### (f) Power

The fraction of the incident power that comes back is $\lvert\Gamma_L\rvert^2 = 0.25$. The two readings are $V_{\max} = \lvert V^+\rvert(1+\lvert\Gamma_L\rvert)$ and $V_{\min} = \lvert V^+\rvert(1-\lvert\Gamma_L\rvert)$, so their average is $\lvert V^+\rvert$:

$$
\lvert V^+\rvert = \frac{12+4}{2} = 8\ \text{V}\qquad(\text{check: }8\times1.5 = 12,\ 8\times0.5 = 4).
$$

With peak phasors the power reaching the load is

$$
\langle P\rangle = \frac{\lvert V^+\rvert^2}{2Z_0}\big(1-\lvert\Gamma_L\rvert^2\big) = \frac{64}{200}\times0.75 = 0.24\ \text{W} = \frac{V_{\max}V_{\min}}{2Z_0} = \frac{12\times4}{200}\ \text{W}.
$$

**Reflected 25 %; $\lvert V^+\rvert = 8$ V; $\langle P\rangle = 240$ mW.**

### (g) The statement pool

PrairieLearn shows five of these twelve; judge each on its own.

- **Adjacent voltage maxima are $\lambda/2$ apart.** True: the pattern repeats when $2\beta d$ advances by $2\pi$.
- **A voltage maximum and the nearest voltage minimum are $\lambda/2$ apart.** False: they are $\lambda/4$ apart.
- **At a voltage minimum the line impedance is purely real and equals $Z_0/\text{VSWR}$.** True: there $\Gamma = -\lvert\Gamma_L\rvert$, so $z = (1-\lvert\Gamma_L\rvert)/(1+\lvert\Gamma_L\rvert) = 1/S$.
- **At a voltage maximum the line impedance equals $Z_0$.** False: it is $Z_0S$, real but equal to $Z_0$ only for a matched load.
- **The current magnitude is largest where the voltage magnitude is smallest.** True: $\lvert\tilde I\rvert \propto \lvert1-\Gamma(d)\rvert$, largest where $\lvert1+\Gamma(d)\rvert$ is smallest.
- **$\lvert\Gamma(d)\rvert$ is larger at a voltage maximum than at a voltage minimum.** False: on a lossless line $\lvert\Gamma(d)\rvert = \lvert\Gamma_L\rvert$ everywhere.
- **The time-average power crossing the line is the same at a voltage maximum and at a voltage minimum.** True: a lossless line absorbs nothing.
- **If the load were replaced by a short circuit, a voltage minimum would sit exactly at the load.** True: a short forces $\tilde V = 0$ there.
- **A matched load ($Z_L = Z_0$) gives VSWR $= 0$.** False: it gives VSWR $= 1$; the VSWR is never below 1.
- **An open-circuited line has an infinite VSWR.** True: $\lvert\Gamma_L\rvert = 1$ makes $V_{\min} = 0$.
- **If the load were a resistor larger than $Z_0$, a voltage maximum would sit at the load.** True: $\Gamma_L$ is real and positive.
- **Two loads that give the same VSWR on the same line must be the same impedance.** False: the VSWR fixes only $\lvert\Gamma_L\rvert$; every point of the circle is a different load.

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\lambda$, $f$ | $6$ cm, $5$ GHz |
| (b) | VSWR, $\lvert\Gamma_L\rvert$ | $3$, $0.5$ |
| (c) | the load is | capacitive |
| (d) | $\angle\Gamma_L$ | $-108^\circ$ |
| (d) | $\text{Re}\,Z_L$, $\text{Im}\,Z_L$ | $48.1\ \Omega$, $-61.0\ \Omega$ |
| (e) | $d_{\max}$ | $2.1$ cm |
| (f) | reflected, $\lvert V^+\rvert$, $\langle P\rangle$ | $25\ \%$, $8$ V, $240$ mW |
| (g) | true statements | the ones marked True above (five are shown) |

## Traps

> [!trap] What this question is built to catch
> - **Minima are $\lambda/2$ apart, not $\lambda$.** Doubling the spacing is the first step.
> - **The turn from the minimum to the load is toward the load,** counter-clockwise. Turning clockwise by $0.1\lambda$ gives $0.5\angle108^\circ$, an inductive load, the mirror image of the right answer.
> - **$720^\circ\cdot d/\lambda$, not $360^\circ\cdot d/\lambda$:** the angle of $\Gamma$ changes by $2\beta d$.
> - **A first minimum within $\lambda/4$ means capacitive;** a resistive load puts an extreme exactly at $d = 0$.
> - **$\lvert V^+\rvert$ is the average of the two readings,** not $V_{\max}$. And the reflected fraction is $\lvert\Gamma_L\rvert^2$, not $\lvert\Gamma_L\rvert$.
> - **Peak phasors:** $\langle P\rangle$ has the factor $\tfrac12$.

## How the variants differ

- **Numbers.** VSWR from $\{1.5, 2, 2.5, 3, 4, 5\}$; $V_{\min}$ from $\{0.5, 1, 2, 3, 4\}$ V (so $V_{\max} = SV_{\min}$); $Z_0$ = 50, 75 or 100 Ω; $(\lambda, f)$ one of (6 cm, 5 GHz), (10, 3), (12, 2.5), (15, 2), (20, 1.5), (30, 1), (60 cm, 0.5 GHz) on an air line.
- **Where the first minimum is:** $d_{\min}/\lambda$ from $\{0.05, 0.1, 0.125, 0.15, 0.2, 0.3, 0.35, 0.375, 0.4, 0.45\}$, never 0 or 0.25, so the load is never purely resistive.
  - $d_{\min} \lt \lambda/4$ (this variant): capacitive, $\angle\Gamma_L$ negative, $d_{\max} = d_{\min} + \lambda/4$.
  - $d_{\min} \gt \lambda/4$: inductive, $\angle\Gamma_L$ positive, $d_{\max} = d_{\min} - \lambda/4$.
  - The formula $\angle\Gamma_L = 720^\circ\cdot d_{\min}/\lambda - 180^\circ$ covers both.
- **The statements:** five of the twelve above, in a random order.

## Related

- [[4-transmission-lines/36-standing-waves-and-vswr#2-standing-wave-parameters-where-the-extremes-are-slide-3|Lecture 36 §2: where the extremes are]] · [[4-transmission-lines/36-standing-waves-and-vswr#6-useful-facts-the-vswr-is-z-at-a-maximum-and-y-at-a-minimum-slide-10|§6: the VSWR is z at a maximum]]
- [[4-transmission-lines/36-standing-waves-and-vswr#9-recipe-and-traps-this-sites|Lecture 36 recipe and traps]] (the second recipe: from a measurement back to the load) · [[4-transmission-lines/36-standing-waves-and-vswr#beyond-the-slides-course-notes|the course notes' examples]]
- [[4-transmission-lines/37-average-power-and-quarter-wave-matching#1-average-power-slide-2|Lecture 37 §1: average power]]
- [[concepts/vswr|VSWR]] · [[concepts/smith-chart|Smith chart]] · [[concepts/time-average-power|Time-average power]]
- Practice: [[practice/36-vswr#365-the-load-from-a-slotted-line|36.5 The load from a slotted line]] · [[practice/36-vswr#363-vswr-facts-true-or-false|36.3 VSWR facts, true or false]]
- [[exams/final-practice#3-a-load-from-a-vswr-measurement|Practice final, problem 3]] · [[0-toolkit/10-lectures-31-37-summary#3-standing-waves-and-vswr|Lectures 31–37 summary: standing waves and VSWR]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
