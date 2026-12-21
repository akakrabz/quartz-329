---
title: "Carrying an impedance along a line"
description: "Worked variant (seed 2790) of the PrairieLearn question `impedance-along-the-line`: a 100 + j100 Ω load on 0.4λ of 50 Ω line, carried to the input on the Smith chart and by formula, with Γ at both ends, the input admittance and the VSWR."
tags: [prairielearn, worked-variant, transmission-lines, smith-chart]
aliases: ["impedance-along-the-line"]
---

This is the PrairieLearn question `transmission-lines/impedance-along-the-line`. It is the "Carrying an impedance along a line" problem of **Practice 9 · Final review**, and **Practice Exam 3 · Final practice exam** draws it or `smith-chart-reading` for its first chart problem. It uses [[4-transmission-lines/34-line-termination|Lecture 34]] (line impedance and $\Gamma(d) = \Gamma_Le^{-j2\beta d}$) and [[4-transmission-lines/35-smith-chart-examples#4-example-1-from-the-load-to-the-input-impedance-and-admittance-slides-56-and-the-first-inked-chart|Lecture 35, Example 1]] (a load carried to the input, then the opposite point). This page solves one variant, seed 2790. The variants on [pl.vops.ch](https://pl.vops.ch) have other impedances and lengths, sometimes give the length in centimetres with $v$ and $f$, and half of them run the other way: the input impedance is known and you find the load.

## The variant (seed 2790)

A lossless transmission line with characteristic impedance $Z_0 = 50\ \Omega$ is terminated by a load $Z_L = 100 + j100\ \Omega$. The line is $\ell = 0.4\lambda$ long. Find the input impedance $Z_{\text{in}}$.

Distances $d$ are measured from the load toward the generator, $\Gamma(d)$ is the voltage reflection coefficient at $d$, and angles of $\Gamma$ are to be given between $-180^\circ$ and $180^\circ$.

**(a)** Find the electrical length of the line, $\beta\ell$, in degrees.

**(b)** Normalize the known impedance: $z_L = r + jx$.

**(c)** Find the reflection coefficient at that end, $\Gamma_L$: $\lvert\Gamma_L\rvert$ and $\angle\Gamma_L$ (degrees).

**(d)** On the Smith chart, how does the point move from $z_L$ to $z_{\text{in}}$ along its circle of constant $\lvert\Gamma\rvert$? Options (PrairieLearn may show them in another order):
- counter-clockwise by $144^\circ$
- clockwise by $144^\circ$
- clockwise by $288^\circ$
- counter-clockwise by $288^\circ$

**(e)** Find the angle of the reflection coefficient at the other end, $\angle\Gamma_{\text{in}}$ (degrees).

**(f)** Find $Z_{\text{in}}$ in ohms: $\text{Re}\,Z_{\text{in}}$ and $\text{Im}\,Z_{\text{in}}$.

**(g)** Find the admittance at that end, $Y_{\text{in}} = 1/Z_{\text{in}}$, in millisiemens: $\text{Re}\,Y_{\text{in}}$ and $\text{Im}\,Y_{\text{in}}$.

**(h)** Find the VSWR on the line.

Try it on a chart first, then read on.

## The plan

> [!recipe] Load to input in five moves
> 1. **Electrical length:** $\beta\ell = 360^\circ\cdot\ell/\lambda$. The chart turn is twice that.
> 2. **Normalize and plot:** $z_L = Z_L/Z_0$, then $\Gamma_L = (z_L-1)/(z_L+1)$.
> 3. **Rotate:** keep $\lvert\Gamma\rvert$, lower the angle by $2\beta\ell = 720^\circ\cdot\ell/\lambda$ (clockwise, toward the generator); fold into $-180^\circ$ to $180^\circ$.
> 4. **Back to impedance:** $z_{\text{in}} = (1+\Gamma_{\text{in}})/(1-\Gamma_{\text{in}})$, $Z_{\text{in}} = Z_0z_{\text{in}}$; the admittance is the opposite point, $Y_{\text{in}} = y_{\text{in}}/Z_0$.
> 5. **Check** with the tangent formula, and read the VSWR where the circle crosses the right-hand axis.

## Solution

<figure class="ece-fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 400" width="680" height="400" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:14px"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><path d="M356.0,200.0 L355.6,189.5 L354.9,182.6 L353.8,175.7 L352.3,168.9 L350.5,162.1 L348.4,155.5 L345.9,149.0 L341.5,139.5 L338.1,133.3 L334.5,127.4 L330.5,121.6 L326.3,116.1 L321.8,110.8 L316.9,105.7 L311.9,100.9 L306.6,96.4 L298.2,90.1 L292.3,86.3 L286.3,82.8 L280.1,79.7 L273.7,76.8 L267.2,74.3 L260.5,72.2 L253.8,70.4 L247.0,68.9 L236.6,67.4 L229.6,66.8 L222.7,66.7 L215.7,66.8 L208.7,67.4 L201.8,68.3 L194.9,69.6 L184.8,72.2 L178.2,74.3 L171.6,76.8 L165.3,79.7 L159.0,82.8 L153.0,86.3 L147.1,90.1 L138.8,96.4 L133.4,100.9 L128.4,105.7 L123.6,110.8 L119.0,116.1 L114.8,121.6 L110.8,127.4 L107.2,133.3 L103.9,139.5 L99.5,149.0 L97.0,155.5 L94.8,162.1 L93.0,168.9 L91.6,175.7 L90.1,186.1 L89.5,193.0 L89.3,200.0 L89.5,207.0 L90.1,213.9 L91.0,220.9 L92.2,227.7 L94.8,237.9 L97.0,244.5 L99.5,251.0 L102.3,257.4 L105.5,263.6 L109.0,269.7 L112.8,275.5 L116.9,281.2 L121.3,286.6 L128.4,294.3 L133.4,299.1 L138.8,303.6 L144.3,307.9 L150.0,311.8 L159.0,317.2 L165.3,320.3 L171.6,323.2 L178.2,325.7 L184.8,327.8 L191.5,329.6 L198.4,331.1 L205.3,332.2 L212.2,332.9 L222.7,333.3 L229.6,333.2 L236.6,332.6 L243.5,331.7 L250.4,330.4 L260.5,327.8 L267.2,325.7 L273.7,323.2 L280.1,320.3 L286.3,317.2 L292.3,313.7 L298.2,309.9 L306.6,303.6 L311.9,299.1 L316.9,294.3 L321.8,289.2 L326.3,283.9 L332.6,275.5 L336.4,269.7 L339.8,263.6 L343.0,257.4 L345.9,251.0 L348.4,244.5 L350.5,237.9 L353.1,227.7 L354.4,220.9 L355.3,213.9 L355.8,207.0 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.4,188.9 L353.7,177.8 L350.8,167.0 L347.9,159.2 L343.1,149.1 L337.2,139.6 L332.2,132.9 L324.8,124.6 L318.6,118.9 L309.7,112.1 L300.2,106.3 L290.2,101.5 L279.6,97.7 L268.8,95.1 L257.7,93.7 L249.3,93.3 L238.2,93.9 L227.2,95.7 L219.0,97.7 L208.5,101.5 L198.4,106.3 L191.2,110.5 L182.2,117.1 L173.9,124.6 L168.2,130.7 L161.4,139.6 L155.6,149.1 L150.8,159.2 L147.1,169.7 L144.5,180.6 L143.0,191.6 L142.7,200.0 L143.0,208.4 L144.5,219.4 L147.1,230.3 L150.8,240.8 L155.6,250.9 L161.4,260.4 L168.2,269.3 L173.9,275.4 L182.2,282.9 L191.2,289.5 L198.4,293.7 L208.5,298.5 L219.0,302.3 L229.9,304.9 L241.0,306.3 L249.3,306.7 L260.5,306.1 L268.8,304.9 L279.6,302.3 L290.2,298.5 L300.2,293.7 L307.4,289.5 L316.5,282.9 L324.8,275.4 L332.2,267.1 L338.8,258.1 L344.4,248.4 L347.9,240.8 L350.8,233.0 L353.7,222.2 L355.4,211.1 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.8,193.7 L354.7,185.4 L352.7,177.3 L349.9,169.4 L346.3,161.8 L341.9,154.7 L336.8,148.0 L332.6,143.4 L326.3,137.8 L321.3,134.1 L314.2,129.7 L306.6,126.1 L298.7,123.3 L292.6,121.7 L284.4,120.4 L276.0,120.0 L267.6,120.4 L261.4,121.3 L253.3,123.3 L245.4,126.1 L239.7,128.7 L232.4,132.9 L225.7,137.8 L219.4,143.4 L215.2,148.0 L210.1,154.7 L205.7,161.8 L202.1,169.4 L199.3,177.3 L197.7,183.4 L196.4,191.6 L196.0,200.0 L196.4,208.4 L197.7,216.6 L199.9,224.7 L202.1,230.6 L205.7,238.2 L210.1,245.3 L215.2,252.0 L219.4,256.6 L225.7,262.2 L232.4,267.1 L239.7,271.3 L245.4,273.9 L253.3,276.7 L261.4,278.7 L267.6,279.6 L276.0,280.0 L282.3,279.8 L290.6,278.7 L298.7,276.7 L306.6,273.9 L312.3,271.3 L319.6,267.1 L326.3,262.2 L332.6,256.6 L338.2,250.3 L343.1,243.6 L347.3,236.3 L349.9,230.6 L352.7,222.7 L354.7,214.6 L355.8,206.3 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.7,194.4 L354.8,188.9 L353.8,184.9 L351.9,179.6 L349.5,174.6 L346.6,169.8 L344.1,166.4 L340.4,162.3 L336.2,158.6 L332.9,156.0 L328.1,153.1 L323.1,150.7 L317.8,148.9 L312.4,147.6 L306.9,146.8 L302.7,146.7 L297.1,147.0 L292.9,147.6 L287.5,148.9 L282.3,150.7 L278.5,152.5 L273.6,155.3 L269.1,158.6 L265.0,162.3 L261.2,166.4 L257.9,171.0 L255.1,175.8 L253.4,179.6 L251.5,184.9 L250.2,190.3 L249.5,195.8 L249.3,200.0 L249.6,205.6 L250.5,211.1 L251.9,216.5 L253.4,220.4 L255.8,225.4 L258.7,230.2 L262.1,234.6 L265.0,237.7 L269.1,241.4 L273.6,244.7 L277.2,246.9 L282.3,249.3 L287.5,251.1 L292.9,252.4 L298.5,253.2 L302.7,253.3 L308.2,253.0 L313.8,252.2 L317.8,251.1 L323.1,249.3 L328.1,246.9 L331.7,244.7 L336.2,241.4 L340.4,237.7 L344.1,233.6 L346.6,230.2 L349.5,225.4 L351.9,220.4 L353.8,215.1 L354.8,211.1 L355.7,205.6 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.4,194.5 L354.0,189.8 L351.7,185.5 L348.2,181.1 L343.9,177.6 L339.5,175.4 L334.9,173.9 L329.3,173.3 L324.5,173.8 L319.1,175.4 L314.8,177.6 L310.5,181.1 L307.0,185.5 L304.7,189.8 L303.1,195.1 L302.7,200.0 L303.1,204.9 L304.7,210.2 L307.4,215.1 L310.5,218.9 L314.8,222.4 L319.1,224.6 L324.5,226.2 L329.3,226.7 L334.9,226.1 L339.5,224.6 L343.9,222.4 L348.2,218.9 L351.3,215.1 L354.0,210.2 L355.4,205.5 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M48.3,138.5 L66.8,145.9 L85.5,152.9 L104.7,159.5 L122.6,165.2 L144.0,171.4 L163.4,176.5 L184.2,181.3 L200.3,184.7 L216.4,187.7 L237.4,191.2 L257.1,193.9 L279.0,196.3 L297.4,197.8 L317.2,199.1 L336.6,199.8 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M48.3,261.5 L66.8,254.1 L85.5,247.1 L104.7,240.5 L122.6,234.8 L144.0,228.6 L163.4,223.5 L184.2,218.7 L200.3,215.3 L216.4,212.3 L237.4,208.8 L257.1,206.1 L279.0,203.7 L297.4,202.2 L317.2,200.9 L336.6,200.2 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M100.0,72.0 L111.1,86.0 L123.2,99.6 L136.4,112.7 L149.4,124.3 L158.8,132.0 L165.7,137.3 L181.2,148.1 L189.7,153.4 L198.6,158.6 L212.4,166.0 L226.6,172.7 L236.0,176.7 L245.4,180.3 L263.4,186.3 L271.9,188.7 L283.7,191.7 L300.9,195.2 L319.6,197.9 L337.9,199.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M100.0,328.0 L111.1,314.0 L123.2,300.4 L136.4,287.3 L149.4,275.7 L158.8,268.0 L165.7,262.7 L181.2,251.9 L189.7,246.6 L198.6,241.4 L212.4,234.0 L226.6,227.3 L236.0,223.3 L245.4,219.7 L263.4,213.7 L271.9,211.3 L283.7,208.3 L300.9,204.8 L319.6,202.1 L337.9,200.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M196.0,40.0 L196.2,47.6 L196.7,54.9 L197.5,62.0 L198.9,70.1 L200.7,78.3 L202.6,85.6 L205.4,93.9 L207.6,99.9 L210.4,106.3 L213.6,113.0 L217.4,120.0 L221.8,127.1 L226.7,134.2 L232.1,141.3 L241.3,151.5 L251.3,161.0 L258.3,166.7 L265.4,171.9 L272.5,176.5 L279.6,180.6 L286.4,184.1 L293.0,187.1 L299.2,189.6 L307.8,192.6 L315.4,194.8 L324.0,196.8 L332.6,198.3 L340.1,199.2 L347.9,199.8 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M196.0,360.0 L196.2,352.4 L196.7,345.1 L197.5,338.0 L198.9,329.9 L200.7,321.7 L202.6,314.4 L205.4,306.1 L207.6,300.1 L210.4,293.7 L213.6,287.0 L217.4,280.0 L221.8,272.9 L226.7,265.8 L232.1,258.7 L241.3,248.5 L251.3,239.0 L258.3,233.3 L265.4,228.1 L272.5,223.5 L279.6,219.4 L286.4,215.9 L293.0,212.9 L299.2,210.4 L307.8,207.4 L315.4,205.2 L324.0,203.2 L332.6,201.7 L340.1,200.8 L347.9,200.2 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M292.0,72.0 L288.7,76.7 L285.9,81.4 L283.4,86.3 L281.0,92.2 L279.5,96.7 L278.0,102.2 L276.8,108.6 L276.3,113.4 L276.0,118.6 L276.1,124.3 L276.7,130.3 L277.7,136.5 L280.4,146.1 L284.3,155.5 L289.4,164.4 L295.5,172.3 L299.8,176.9 L304.2,181.0 L308.7,184.5 L313.1,187.5 L317.3,190.0 L323.1,192.9 L328.4,195.1 L333.0,196.6 L338.1,198.0 L343.9,199.1 L349.8,199.8 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M292.0,328.0 L288.7,323.3 L285.9,318.6 L283.4,313.7 L281.0,307.8 L279.5,303.3 L278.0,297.8 L276.8,291.4 L276.3,286.6 L276.0,281.4 L276.1,275.7 L276.7,269.7 L277.7,263.5 L280.4,253.9 L284.3,244.5 L289.4,235.6 L295.5,227.7 L299.8,223.1 L304.2,219.0 L308.7,215.5 L313.1,212.5 L317.3,210.0 L323.1,207.1 L328.4,204.9 L333.0,203.4 L338.1,202.0 L343.9,200.9 L349.8,200.2 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M343.7,138.5 L338.6,141.2 L334.2,144.6 L330.6,148.5 L327.5,153.5 L325.3,158.9 L324.3,163.7 L324.0,168.9 L324.6,174.3 L326.2,179.5 L328.4,184.3 L331.2,188.3 L335.3,192.4 L340.1,195.8 L344.9,198.0 L350.2,199.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M343.7,261.5 L338.6,258.8 L334.2,255.4 L330.6,251.5 L327.5,246.5 L325.3,241.1 L324.3,236.3 L324.0,231.1 L324.6,225.7 L326.2,220.5 L328.4,215.7 L331.2,211.7 L335.3,207.6 L340.1,204.2 L344.9,202.0 L350.2,200.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><line x1="36.0" y1="200.0" x2="356.0" y2="200.0" stroke="currentColor" stroke-width="0.9" opacity="0.6" stroke-linecap="round"/><path d="M356.0,200.0 L355.8,191.6 L355.1,183.3 L353.3,170.8 L351.6,162.6 L349.4,154.6 L346.8,146.6 L343.8,138.8 L340.4,131.1 L336.6,123.7 L332.4,116.4 L327.9,109.4 L322.9,102.6 L317.7,96.1 L309.1,86.9 L303.1,81.1 L296.7,75.7 L290.0,70.6 L283.1,65.8 L276.0,61.4 L268.6,57.4 L257.2,52.2 L249.4,49.2 L241.4,46.6 L233.4,44.4 L225.2,42.7 L212.7,40.9 L204.4,40.2 L196.0,40.0 L187.6,40.2 L179.3,40.9 L166.8,42.7 L158.6,44.4 L150.6,46.6 L142.6,49.2 L134.8,52.2 L127.1,55.6 L119.7,59.4 L108.9,65.8 L102.0,70.6 L95.3,75.7 L88.9,81.1 L82.9,86.9 L77.1,92.9 L71.7,99.3 L66.6,106.0 L61.8,112.9 L57.4,120.0 L53.4,127.4 L48.2,138.8 L45.2,146.6 L42.6,154.6 L40.4,162.6 L38.7,170.8 L36.9,183.3 L36.2,191.6 L36.0,200.0 L36.2,208.4 L36.9,216.7 L38.0,225.0 L39.5,233.3 L42.6,245.4 L45.2,253.4 L48.2,261.2 L51.6,268.9 L55.4,276.3 L59.6,283.6 L64.1,290.6 L69.1,297.4 L74.3,303.9 L82.9,313.1 L88.9,318.9 L95.3,324.3 L102.0,329.4 L108.9,334.2 L116.0,338.6 L123.4,342.6 L134.8,347.8 L146.6,352.2 L154.6,354.5 L162.7,356.5 L171.0,358.0 L179.3,359.1 L187.6,359.8 L196.0,360.0 L208.6,359.5 L216.9,358.6 L225.2,357.3 L233.4,355.6 L241.4,353.4 L249.4,350.8 L257.2,347.8 L268.6,342.6 L276.0,338.6 L283.1,334.2 L290.0,329.4 L296.7,324.3 L303.1,318.9 L309.1,313.1 L314.9,307.1 L320.3,300.7 L325.4,294.0 L330.2,287.1 L334.6,280.0 L338.6,272.6 L343.8,261.2 L348.2,249.4 L350.5,241.4 L352.5,233.3 L354.0,225.0 L355.1,216.7 L355.8,208.4 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/><text x="38.0" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">0</text><text x="91.3" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">0.2</text><text x="144.7" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">0.5</text><text x="198.0" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">1</text><text x="251.3" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">2</text><text x="304.7" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">5</text><text x="35.8" y="136.7" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j0.2</text><text x="35.8" y="270.3" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j0.2</text><text x="91.8" y="64.6" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j0.5</text><text x="91.8" y="342.4" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j0.5</text><text x="196.0" y="29.9" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j1</text><text x="196.0" y="377.1" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j1</text><text x="300.2" y="64.6" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j2</text><text x="300.2" y="342.4" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j2</text><text x="356.2" y="136.7" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j5</text><text x="356.2" y="270.3" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j5</text><path d="M295.2,200.0 L294.7,189.6 L293.1,179.4 L290.4,169.3 L287.7,162.0 L283.2,152.7 L277.8,143.8 L273.1,137.6 L266.2,129.8 L260.4,124.5 L252.2,118.2 L243.3,112.8 L234.0,108.3 L226.7,105.6 L216.6,102.9 L206.4,101.3 L196.0,100.8 L185.6,101.3 L175.4,102.9 L165.3,105.6 L158.0,108.3 L151.0,111.6 L142.0,116.8 L133.6,122.9 L125.8,129.8 L118.9,137.6 L112.8,146.0 L108.8,152.7 L104.3,162.0 L101.6,169.3 L98.9,179.4 L97.3,189.6 L96.8,200.0 L97.3,210.4 L98.9,220.6 L101.6,230.7 L104.3,238.0 L107.6,245.0 L112.8,254.0 L118.9,262.4 L125.8,270.2 L133.6,277.1 L142.0,283.2 L148.7,287.2 L158.0,291.7 L165.3,294.4 L175.4,297.1 L185.6,298.7 L196.0,299.2 L206.4,298.7 L216.6,297.1 L226.7,294.4 L234.0,291.7 L243.3,287.2 L250.0,283.2 L258.4,277.1 L266.2,270.2 L273.1,262.4 L279.2,254.0 L283.2,247.3 L287.7,238.0 L290.4,230.7 L293.1,220.6 L294.7,210.4 L295.2,200.0" fill="none" stroke="var(--accent)" stroke-width="1.2" stroke-dasharray="4 3" stroke-linejoin="round" stroke-linecap="round"/><path d="M282.2,150.8 L286.0,158.2 L287.6,162.0 L290.5,169.8 L292.7,177.8 L294.2,185.9 L295.1,194.2 L295.2,202.5 L294.6,210.8 L293.4,219.0 L291.5,227.1 L288.8,235.0 L285.6,242.6 L281.7,250.0 L279.5,253.5 L274.8,260.3 L269.4,266.7 L263.6,272.6 L257.3,278.0 L254.0,280.5 L247.0,285.1 L239.7,289.1 L232.1,292.4 L224.3,295.1 L216.2,297.2 L208.0,298.5 L203.9,298.9 L195.6,299.2 L187.3,298.8 L179.0,297.8 L170.9,296.0 L163.0,293.6 L155.2,290.5 L147.8,286.7 L140.7,282.4 L134.0,277.5 L127.8,272.0 L122.0,266.1 L119.3,262.9 L114.3,256.3 L109.8,249.2 L106.0,241.8 L102.8,234.2 L100.3,226.3 L98.4,218.2 L97.8,214.1 L96.9,205.8 L96.8,197.5 L97.4,189.2 L98.6,181.0 L100.5,172.9 L103.2,165.0 L106.4,157.4 L108.3,153.6 L112.5,146.5 L117.2,139.7 L122.6,133.3 L128.4,127.4 L134.7,122.0 L138.0,119.5 L145.0,114.9 L152.3,110.9 L159.9,107.6 L167.7,104.9 L175.8,102.8" fill="none" stroke="var(--hi)" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M127.1,128.6 L127.1,128.5 L127.2,128.5 L127.3,128.4 L127.3,128.4 L127.4,128.3 L127.4,128.3 L127.5,128.2 L127.5,128.2 L127.6,128.1 L127.6,128.1 L127.7,128.0 L127.7,128.0 L127.8,127.9 L127.8,127.9 L127.9,127.8 L128.0,127.8 L128.0,127.7 L128.1,127.7 L128.1,127.6 L128.2,127.6 L128.2,127.5 L128.3,127.5 L128.3,127.4 L128.4,127.4 L128.4,127.3 L128.5,127.3 L128.6,127.2 L128.6,127.2 L128.7,127.1 L128.7,127.1 L128.8,127.0 L128.8,127.0 L128.9,126.9 L128.9,126.9 L129.0,126.8 L129.0,126.8 L129.1,126.7 L129.2,126.7 L129.2,126.6 L129.3,126.6 L129.3,126.5 L129.4,126.5 L129.4,126.4 L129.5,126.4 L129.5,126.3 L129.6,126.3 L129.7,126.2 L129.7,126.2 L129.8,126.1 L129.8,126.1 L129.9,126.0 L129.9,126.0 L130.0,125.9 L130.0,125.9 L130.1,125.8 L130.2,125.8 L130.2,125.7 L130.3,125.7 L130.3,125.6 L130.4,125.6 L130.4,125.5 L130.5,125.5 L130.5,125.4 L130.6,125.4 L130.7,125.3 L130.7,125.3 L130.8,125.2 L130.8,125.2 L130.9,125.1 L130.9,125.1 L131.0,125.0 L131.0,125.0 L131.1,124.9 L131.2,124.9 L131.2,124.8 L131.3,124.8 L131.3,124.7 L131.4,124.7 L131.4,124.6 L131.5,124.6" fill="none" stroke="var(--hi)" stroke-width="1.3" marker-end="url(#ah)" stroke-linejoin="round" stroke-linecap="round"/><circle cx="295.2" cy="200.0" r="4.2" fill="var(--accent2)" stroke="none" stroke-width="1.5"/><text x="303.2" y="186.0" text-anchor="start" fill="var(--accent2)" style="font-size:11.5px;">VSWR = 4.27</text><line x1="175.8" y1="102.8" x2="216.2" y2="297.2" stroke="var(--hi)" stroke-width="1.0" stroke-dasharray="2 3" stroke-linecap="round"/><rect x="212.2" y="293.2" width="8.0" height="8.0" rx="0" fill="var(--hi)" stroke="none" stroke-width="1.5"/><text x="224.2" y="312.2" text-anchor="start" fill="var(--hi)" style="font-size:11.5px;">y<tspan baseline-shift="sub" style="font-size:8.3px">in</tspan></text><circle cx="282.2" cy="150.8" r="4.6" fill="var(--accent)" stroke="none" stroke-width="1.5"/><text x="290.2" y="142.8" text-anchor="start" fill="var(--accent)" style="font-size:11.5px;">z<tspan baseline-shift="sub" style="font-size:8.3px">L</tspan></text><circle cx="175.8" cy="102.8" r="4.6" fill="var(--hi)" stroke="none" stroke-width="1.5"/><text x="166.8" y="94.8" text-anchor="end" fill="var(--hi)" style="font-size:11.5px;">z<tspan baseline-shift="sub" style="font-size:8.3px">in</tspan></text><text x="408.0" y="40.0" text-anchor="start" fill="currentColor" style="font-size:11.2px;font-weight:600;">Z₀ = 50 Ω, Z<tspan baseline-shift="sub" style="font-size:8.1px">L</tspan> = 100 + j100 Ω, ℓ = 0.4λ</text><text x="408.0" y="67.0" text-anchor="start" fill="var(--accent)" style="font-size:11.2px;">z<tspan baseline-shift="sub" style="font-size:8.1px">L</tspan> = 2 + j2</text><text x="408.0" y="85.0" text-anchor="start" fill="var(--accent)" style="font-size:11.2px;">Γ<tspan baseline-shift="sub" style="font-size:8.1px">L</tspan> = 0.620 ∠ 29.7°,  WTG 0.209λ</text><text x="408.0" y="103.0" text-anchor="start" fill="var(--accent2)" style="font-size:11.2px;">VSWR = 4.27 (right-hand axis)</text><text x="408.0" y="130.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;">turn 720° × 0.4 = 288° clockwise</text><text x="408.0" y="148.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;">0.209λ + 0.4λ = 0.609λ → 0.109λ</text><text x="408.0" y="166.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;">Γ<tspan baseline-shift="sub" style="font-size:8.1px">in</tspan> = 0.620 ∠ 101.7°</text><text x="408.0" y="184.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;">z<tspan baseline-shift="sub" style="font-size:8.1px">in</tspan> = 0.376 + j0.742</text><text x="408.0" y="202.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;font-weight:600;">Z<tspan baseline-shift="sub" style="font-size:8.1px">in</tspan> = 18.8 + j37.1 Ω</text><text x="408.0" y="220.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;">y<tspan baseline-shift="sub" style="font-size:8.1px">in</tspan> = 0.544 − j1.073  (opposite point)</text><text x="408.0" y="238.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;font-weight:600;">Y<tspan baseline-shift="sub" style="font-size:8.1px">in</tspan> = 10.87 − j21.45 mS</text></svg><figcaption>This variant on the chart (computed). z<sub>L</sub> = 2 + j2 sits on the |Γ| = 0.620 circle. The line is 0.4λ long, so the point turns 288° clockwise (toward the generator; the red arc, more than half a turn) to z<sub>in</sub> = 0.376 + j0.742. The square across the centre is y<sub>in</sub>, and the circle crosses the right-hand axis at the VSWR, 4.27.</figcaption></figure>

### (a) Electrical length

A full wavelength is $360^\circ$ of phase, so

$$
\beta\ell = \frac{2\pi}{\lambda}\,\ell = 360^\circ\times0.4 = 144^\circ .
$$

**$\beta\ell = 144^\circ$.**

### (b) Normalize

$$
z_L = \frac{Z_L}{Z_0} = \frac{100 + j100}{50} = 2 + j2 .
$$

On the chart: where the $r = 2$ circle meets the $x = 2$ arc, in the upper (inductive) half.

**$r = 2$, $x = 2$.**

### (c) $\Gamma_L$

$$
\Gamma_L = \frac{z_L-1}{z_L+1} = \frac{1+j2}{3+j2} = \frac{(1+j2)(3-j2)}{3^2+2^2} = \frac{7+j4}{13} = 0.538 + j0.308,
$$

$$
\lvert\Gamma_L\rvert = \frac{\sqrt{65}}{13} = 0.620,\qquad \angle\Gamma_L = \arctan\frac47 = 29.7^\circ .
$$

On the chart, the radius through $z_L$ meets the WTG ring at $0.209\lambda$ and the angle ring at about $30^\circ$.

**$\lvert\Gamma_L\rvert = 0.620$, $\angle\Gamma_L = 29.7^\circ$.**

### (d) Which way, and how far

Going from the load to the input is going toward the generator, $d$ increasing. In $\Gamma(d) = \Gamma_Le^{-j2\beta d}$ the angle *decreases* by $2\beta\ell$, a clockwise turn on the chart:

$$
2\beta\ell = 720^\circ\cdot\frac{\ell}{\lambda} = 720^\circ\times0.4 = 288^\circ .
$$

- **counter-clockwise by $144^\circ$:** wrong sense and wrong size.
- **clockwise by $144^\circ$:** that is $\beta\ell$. The chart turns by $2\beta\ell$: one full turn is only $\lambda/2$.
- **clockwise by $288^\circ$:** right.
- **counter-clockwise by $288^\circ$:** right size, but counter-clockwise is toward the load.

**Clockwise by $288^\circ$.**

### (e) $\angle\Gamma_{\text{in}}$

The magnitude stays 0.620. The angle:

$$
\angle\Gamma_{\text{in}} = 29.7^\circ - 288^\circ = -258.3^\circ \;\to\; -258.3^\circ + 360^\circ = 101.7^\circ .
$$

On the WTG ring: $0.209\lambda + 0.4\lambda = 0.609\lambda$, minus $0.5\lambda$ gives $0.109\lambda$, which is the radius at about $102^\circ$ on the angle ring.

**$\angle\Gamma_{\text{in}} = 101.7^\circ$.**

### (f) $Z_{\text{in}}$

$\Gamma_{\text{in}} = 0.620\angle101.7^\circ = -0.126 + j0.607$, and

$$
z_{\text{in}} = \frac{1+\Gamma_{\text{in}}}{1-\Gamma_{\text{in}}} = \frac{0.874 + j0.607}{1.126 - j0.607} = 0.376 + j0.742,\qquad Z_{\text{in}} = 50\,z_{\text{in}} = 18.8 + j37.1\ \Omega .
$$

On the chart, $z_{\text{in}}$ is just outside the $r = 0.4$ circle ($r$ a little below 0.4), about half way between the $x = 0.5$ and $x = 1$ arcs. Check with the tangent formula, $\tan144^\circ = -0.7265$:

$$
z_{\text{in}} = \frac{z_L + j\tan\beta\ell}{1 + jz_L\tan\beta\ell} = \frac{2 + j(2 - 0.7265)}{1 + j(2+j2)(-0.7265)} = \frac{2 + j1.273}{2.453 - j1.453} = 0.376 + j0.742 .
$$

**$Z_{\text{in}} = 18.8 + j37.1\ \Omega$.**

### (g) $Y_{\text{in}}$

The admittance is the point straight across the centre from $z_{\text{in}}$ (the square in the figure), read on the same grid:

$$
y_{\text{in}} = \frac{1}{z_{\text{in}}} = 0.544 - j1.073,\qquad Y_{\text{in}} = \frac{y_{\text{in}}}{Z_0} = (0.544 - j1.073)\times20\ \text{mS} = 10.87 - j21.45\ \text{mS},
$$

since $1/(50\ \Omega) = 20$ mS. Directly: $1000/(18.8 + j37.1) = 10.87 - j21.45$ mS.

**$Y_{\text{in}} = 10.87 - j21.45\ \text{mS}$.**

### (h) VSWR

$\lvert\Gamma\rvert$ is the same everywhere on the line, so the VSWR is too:

$$
\text{VSWR} = \frac{1+\lvert\Gamma_L\rvert}{1-\lvert\Gamma_L\rvert} = \frac{1.620}{0.380} = 4.27 .
$$

On the chart it is the $r$ value where the circle crosses the right-hand axis, between the $r = 2$ and $r = 5$ circles.

**VSWR $= 4.27$.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\beta\ell$ | $144^\circ$ |
| (b) | $r$, $x$ | $2$, $2$ |
| (c) | $\lvert\Gamma_L\rvert$, $\angle\Gamma_L$ | $0.620$, $29.7^\circ$ |
| (d) | the move | clockwise by $288^\circ$ |
| (e) | $\angle\Gamma_{\text{in}}$ | $101.7^\circ$ |
| (f) | $\text{Re}\,Z_{\text{in}}$, $\text{Im}\,Z_{\text{in}}$ | $18.8\ \Omega$, $37.1\ \Omega$ |
| (g) | $\text{Re}\,Y_{\text{in}}$, $\text{Im}\,Y_{\text{in}}$ | $10.87$ mS, $-21.45$ mS |
| (h) | VSWR | $4.27$ |

## Traps

> [!trap] What this question is built to catch
> - **$\beta\ell$ is not the chart turn.** The angle of $\Gamma$ changes by $2\beta\ell$ (here $288^\circ$, not $144^\circ$); one full turn of the chart is $\lambda/2$.
> - **Clockwise toward the generator, counter-clockwise toward the load.** In the variants that give $Z_{\text{in}}$ and ask for $Z_L$, the angle goes *up*.
> - **Fold the angle.** $29.7^\circ - 288^\circ = -258.3^\circ$ is the right direction but outside $-180^\circ$ to $180^\circ$; add $360^\circ$.
> - **Un-normalize at the end:** $Z = Z_0z$ and $Y = y/Z_0$ (here $\times20$ mS). Boxes in ohms or millisiemens, not normalized numbers.
> - **$\lvert\Gamma\rvert$ and the VSWR do not change along a lossless line.** If your $\lvert\Gamma_{\text{in}}\rvert$ differs from $\lvert\Gamma_L\rvert$, the arithmetic slipped.

## How the variants differ

- **Direction (half the variants each).** *Load to input* (this one): clockwise, the angle drops by $720^\circ\cdot\ell/\lambda$. *Input to load*: the statement gives a measured $Z_{\text{in}}$, every part asks about the other end, the right choice in (d) is counter-clockwise, and the angle rises by $720^\circ\cdot\ell/\lambda$. The tangent formula then runs backwards: $z_L = (z_{\text{in}} - j\tan\beta\ell)/(1 - jz_{\text{in}}\tan\beta\ell)$.
- **How the length is given (half each).** In wavelengths (this one), or in centimetres with $v$ and $f$: find $\lambda = v/f$ first, then $\ell/\lambda$.
- **Numbers.** $Z_0$ is 50, 75 or 100 Ω; the known $z$ has $r$ from 0.2 to 3 and $x = \pm0.4$ to $\pm2$, with $Z$ in whole ohms; $\ell/\lambda$ is one of 0.1, 0.125, 0.15, 0.2, 0.3, 0.35, 0.375, 0.4, 0.6, 0.625, 0.7, 0.85.
- **Lengths over $\lambda/2$** (0.6, 0.625, 0.7, 0.85) turn more than $360^\circ$; the choice in (d) then says "one full turn and … more". Only the extra part matters, because the line repeats every $\lambda/2$.

## Related

- [[4-transmission-lines/35-smith-chart-examples#4-example-1-from-the-load-to-the-input-impedance-and-admittance-slides-56-and-the-first-inked-chart|Lecture 35, Example 1: load to input and admittance]] · [[4-transmission-lines/35-smith-chart-examples#5-example-2-from-the-input-to-the-load-slides-78-and-the-second-inked-chart|Example 2: input back to the load]]
- [[4-transmission-lines/35-smith-chart-examples#10-recipe-and-traps-this-sites|Lecture 35 recipe and traps]] · [[4-transmission-lines/34-line-termination#9-recipe-and-traps-this-sites|Lecture 34 recipe and traps]]
- [[concepts/line-impedance-and-reflection-coefficient|Line impedance and reflection coefficient]] · [[concepts/smith-chart|Smith chart]] · [[concepts/vswr|VSWR]]
- Practice: [[practice/35-smith-chart-examples#352-load-to-input-on-a-75-ω-line|35.2 Load to input on a 75 Ω line]] · [[practice/35-smith-chart-examples#354-input-to-load|35.4 Input to load]] · [[practice/34-line-impedance-and-reflection-coefficient#346-the-load-from-the-input|34.6 The load from the input]]
- [[exams/final-practice#1-a-load-carried-to-the-input|Practice final, problem 1]] · [[exams/final-practice#2-from-the-input-back-to-the-load|problem 2]] · [[0-toolkit/10-lectures-31-37-summary#2-the-chart-four-moves|Lectures 31–37 summary: the chart, four moves]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
