---
title: "A loaded line and a stub in parallel"
description: "Worked variant (seed 8561) of the PrairieLearn question `shunt-stub-admittance`: a 40 − j100 Ω load on 0.15λ of 50 Ω line in parallel with a 0.1λ open stub; the branch admittances, the input impedance, and the stub length that makes the input real."
tags: [prairielearn, worked-variant, transmission-lines, smith-chart]
aliases: ["shunt-stub-admittance"]
---

This is the PrairieLearn question `final/shunt-stub-admittance`. It is one of the two "Parallel connections, stubs and resonances" problems of **Practice 9 · Final review**, and **Practice Exam 3 · Final practice exam** draws it or `stub-resonances` for that zone. It uses [[4-transmission-lines/32-input-impedance-and-microwave-resonators#4-input-admittance-of-an-open-stub-slides-79|Lecture 32]] (the input admittance of a stub) and [[4-transmission-lines/35-smith-chart-examples#7-example-4-a-shunt-connected-line-slides-1316-and-the-last-two-inked-charts|Lecture 35, Example 4]] (a shunt-connected line, solved by adding admittances). This page solves one variant, seed 8561. The variants on [pl.vops.ch](https://pl.vops.ch) have other loads and lengths, and half of them use a short-circuited stub instead of an open one.

## The variant (seed 8561)

Two lossless line sections with the same characteristic impedance $Z_0 = 50\ \Omega$ are connected in parallel at the input terminals, as sketched (each thick bar is a two-conductor line). Line 1 is $\ell_1 = 0.15\lambda$ long and ends in a load $Z_L = 40 - j100\ \Omega$. The stub is $\ell_2 = 0.1\lambda$ long and its far end is open-circuited.

<!-- fig: question -->
<figure class="ece-fig"><svg viewBox="0 0 430 170" width="430" style="max-width:100%" role="img" aria-label="A loaded line and a stub joined in parallel at the input terminals"> <g fill="none" stroke="currentColor" stroke-width="1.5"> <path d="M40 50H102"/><circle cx="36" cy="50" r="4"/> <rect x="102" y="42" width="230" height="16"/><rect x="332" y="34" width="34" height="32"/> <rect x="102" y="58" width="16" height="88"/> </g> <g fill="currentColor" font-size="12"> <text x="18" y="34">input</text><text x="160" y="34">line 1: Z0, length l1</text><text x="341" y="55">ZL</text> <text x="134" y="104">stub: Z0, length l2</text><text x="134" y="150">open-circuited end</text> </g> </svg><figcaption>The circuit as PrairieLearn draws it: line 1 (Z<sub>0</sub>, length ℓ<sub>1</sub>) ends in Z<sub>L</sub>; the stub (Z<sub>0</sub>, length ℓ<sub>2</sub>, open-circuited end) is joined to it in parallel at the input terminals.</figcaption></figure>

Lowercase letters are normalized to this $Z_0$: $y = YZ_0 = g + jb$.

**(a)** Find the normalized input admittance of line 1 alone, $y_1 = g_1 + jb_1$.

**(b)** Find the normalized input admittance of the stub alone, $y_s = jb_s$.

**(c)** At this frequency the stub by itself behaves as (PrairieLearn may show the options in another order)
- a capacitor
- a short circuit
- an open circuit
- an inductor

**(d)** Find the total normalized admittance at the input terminals, $g$ and $b$, and the input impedance in ohms, $\text{Re}\,Z_{\text{in}}$ and $\text{Im}\,Z_{\text{in}}$.

**(e)** The stub is now cut to a new length, keeping its far end open-circuited, so that the input impedance of the combination is purely real. Find the shortest such length $\ell_2$ (in $\lambda$), and the input impedance $Z_{\text{in}}$ it gives ($\Omega$).

Try it first, then read on.

## The plan

> [!recipe] Parallel branches: work in admittance
> 1. **Line 1 to its input:** $z_L = Z_L/Z_0$, turn $0.15\lambda$ clockwise (or the tangent formula) to $z_{\text{in},1}$; the opposite point is $y_1$.
> 2. **The stub:** open, $y_s = j\tan\beta\ell_2$; shorted, $y_s = -j\cot\beta\ell_2$. A stub has no conductance.
> 3. **Add** (parallel branches share the voltage, their currents add): $y = y_1 + y_s$. On the chart: along the circle $g = g_1$.
> 4. **Back to ohms:** $Z_{\text{in}} = Z_0/y$.
> 5. **A real input:** choose the stub so that $b_s = -b_1$; then $y = g_1$ and $Z_{\text{in}} = Z_0/g_1$. Take the smallest positive length.

## Solution

<!-- fig: solution -->
<figure class="ece-fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 400" width="680" height="400" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:14px"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><path d="M356.0,200.0 L355.6,189.5 L354.9,182.6 L353.8,175.7 L352.3,168.9 L350.5,162.1 L348.4,155.5 L345.9,149.0 L341.5,139.5 L338.1,133.3 L334.5,127.4 L330.5,121.6 L326.3,116.1 L321.8,110.8 L316.9,105.7 L311.9,100.9 L306.6,96.4 L298.2,90.1 L292.3,86.3 L286.3,82.8 L280.1,79.7 L273.7,76.8 L267.2,74.3 L260.5,72.2 L253.8,70.4 L247.0,68.9 L236.6,67.4 L229.6,66.8 L222.7,66.7 L215.7,66.8 L208.7,67.4 L201.8,68.3 L194.9,69.6 L184.8,72.2 L178.2,74.3 L171.6,76.8 L165.3,79.7 L159.0,82.8 L153.0,86.3 L147.1,90.1 L138.8,96.4 L133.4,100.9 L128.4,105.7 L123.6,110.8 L119.0,116.1 L114.8,121.6 L110.8,127.4 L107.2,133.3 L103.9,139.5 L99.5,149.0 L97.0,155.5 L94.8,162.1 L93.0,168.9 L91.6,175.7 L90.1,186.1 L89.5,193.0 L89.3,200.0 L89.5,207.0 L90.1,213.9 L91.0,220.9 L92.2,227.7 L94.8,237.9 L97.0,244.5 L99.5,251.0 L102.3,257.4 L105.5,263.6 L109.0,269.7 L112.8,275.5 L116.9,281.2 L121.3,286.6 L128.4,294.3 L133.4,299.1 L138.8,303.6 L144.3,307.9 L150.0,311.8 L159.0,317.2 L165.3,320.3 L171.6,323.2 L178.2,325.7 L184.8,327.8 L191.5,329.6 L198.4,331.1 L205.3,332.2 L212.2,332.9 L222.7,333.3 L229.6,333.2 L236.6,332.6 L243.5,331.7 L250.4,330.4 L260.5,327.8 L267.2,325.7 L273.7,323.2 L280.1,320.3 L286.3,317.2 L292.3,313.7 L298.2,309.9 L306.6,303.6 L311.9,299.1 L316.9,294.3 L321.8,289.2 L326.3,283.9 L332.6,275.5 L336.4,269.7 L339.8,263.6 L343.0,257.4 L345.9,251.0 L348.4,244.5 L350.5,237.9 L353.1,227.7 L354.4,220.9 L355.3,213.9 L355.8,207.0 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.4,188.9 L353.7,177.8 L350.8,167.0 L347.9,159.2 L343.1,149.1 L337.2,139.6 L332.2,132.9 L324.8,124.6 L318.6,118.9 L309.7,112.1 L300.2,106.3 L290.2,101.5 L279.6,97.7 L268.8,95.1 L257.7,93.7 L249.3,93.3 L238.2,93.9 L227.2,95.7 L219.0,97.7 L208.5,101.5 L198.4,106.3 L191.2,110.5 L182.2,117.1 L173.9,124.6 L168.2,130.7 L161.4,139.6 L155.6,149.1 L150.8,159.2 L147.1,169.7 L144.5,180.6 L143.0,191.6 L142.7,200.0 L143.0,208.4 L144.5,219.4 L147.1,230.3 L150.8,240.8 L155.6,250.9 L161.4,260.4 L168.2,269.3 L173.9,275.4 L182.2,282.9 L191.2,289.5 L198.4,293.7 L208.5,298.5 L219.0,302.3 L229.9,304.9 L241.0,306.3 L249.3,306.7 L260.5,306.1 L268.8,304.9 L279.6,302.3 L290.2,298.5 L300.2,293.7 L307.4,289.5 L316.5,282.9 L324.8,275.4 L332.2,267.1 L338.8,258.1 L344.4,248.4 L347.9,240.8 L350.8,233.0 L353.7,222.2 L355.4,211.1 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.8,193.7 L354.7,185.4 L352.7,177.3 L349.9,169.4 L346.3,161.8 L341.9,154.7 L336.8,148.0 L332.6,143.4 L326.3,137.8 L321.3,134.1 L314.2,129.7 L306.6,126.1 L298.7,123.3 L292.6,121.7 L284.4,120.4 L276.0,120.0 L267.6,120.4 L261.4,121.3 L253.3,123.3 L245.4,126.1 L239.7,128.7 L232.4,132.9 L225.7,137.8 L219.4,143.4 L215.2,148.0 L210.1,154.7 L205.7,161.8 L202.1,169.4 L199.3,177.3 L197.7,183.4 L196.4,191.6 L196.0,200.0 L196.4,208.4 L197.7,216.6 L199.9,224.7 L202.1,230.6 L205.7,238.2 L210.1,245.3 L215.2,252.0 L219.4,256.6 L225.7,262.2 L232.4,267.1 L239.7,271.3 L245.4,273.9 L253.3,276.7 L261.4,278.7 L267.6,279.6 L276.0,280.0 L282.3,279.8 L290.6,278.7 L298.7,276.7 L306.6,273.9 L312.3,271.3 L319.6,267.1 L326.3,262.2 L332.6,256.6 L338.2,250.3 L343.1,243.6 L347.3,236.3 L349.9,230.6 L352.7,222.7 L354.7,214.6 L355.8,206.3 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.7,194.4 L354.8,188.9 L353.8,184.9 L351.9,179.6 L349.5,174.6 L346.6,169.8 L344.1,166.4 L340.4,162.3 L336.2,158.6 L332.9,156.0 L328.1,153.1 L323.1,150.7 L317.8,148.9 L312.4,147.6 L306.9,146.8 L302.7,146.7 L297.1,147.0 L292.9,147.6 L287.5,148.9 L282.3,150.7 L278.5,152.5 L273.6,155.3 L269.1,158.6 L265.0,162.3 L261.2,166.4 L257.9,171.0 L255.1,175.8 L253.4,179.6 L251.5,184.9 L250.2,190.3 L249.5,195.8 L249.3,200.0 L249.6,205.6 L250.5,211.1 L251.9,216.5 L253.4,220.4 L255.8,225.4 L258.7,230.2 L262.1,234.6 L265.0,237.7 L269.1,241.4 L273.6,244.7 L277.2,246.9 L282.3,249.3 L287.5,251.1 L292.9,252.4 L298.5,253.2 L302.7,253.3 L308.2,253.0 L313.8,252.2 L317.8,251.1 L323.1,249.3 L328.1,246.9 L331.7,244.7 L336.2,241.4 L340.4,237.7 L344.1,233.6 L346.6,230.2 L349.5,225.4 L351.9,220.4 L353.8,215.1 L354.8,211.1 L355.7,205.6 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.4,194.5 L354.0,189.8 L351.7,185.5 L348.2,181.1 L343.9,177.6 L339.5,175.4 L334.9,173.9 L329.3,173.3 L324.5,173.8 L319.1,175.4 L314.8,177.6 L310.5,181.1 L307.0,185.5 L304.7,189.8 L303.1,195.1 L302.7,200.0 L303.1,204.9 L304.7,210.2 L307.4,215.1 L310.5,218.9 L314.8,222.4 L319.1,224.6 L324.5,226.2 L329.3,226.7 L334.9,226.1 L339.5,224.6 L343.9,222.4 L348.2,218.9 L351.3,215.1 L354.0,210.2 L355.4,205.5 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M48.3,138.5 L66.8,145.9 L85.5,152.9 L104.7,159.5 L122.6,165.2 L144.0,171.4 L163.4,176.5 L184.2,181.3 L200.3,184.7 L216.4,187.7 L237.4,191.2 L257.1,193.9 L279.0,196.3 L297.4,197.8 L317.2,199.1 L336.6,199.8 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M48.3,261.5 L66.8,254.1 L85.5,247.1 L104.7,240.5 L122.6,234.8 L144.0,228.6 L163.4,223.5 L184.2,218.7 L200.3,215.3 L216.4,212.3 L237.4,208.8 L257.1,206.1 L279.0,203.7 L297.4,202.2 L317.2,200.9 L336.6,200.2 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M100.0,72.0 L111.1,86.0 L123.2,99.6 L136.4,112.7 L149.4,124.3 L158.8,132.0 L165.7,137.3 L181.2,148.1 L189.7,153.4 L198.6,158.6 L212.4,166.0 L226.6,172.7 L236.0,176.7 L245.4,180.3 L263.4,186.3 L271.9,188.7 L283.7,191.7 L300.9,195.2 L319.6,197.9 L337.9,199.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M100.0,328.0 L111.1,314.0 L123.2,300.4 L136.4,287.3 L149.4,275.7 L158.8,268.0 L165.7,262.7 L181.2,251.9 L189.7,246.6 L198.6,241.4 L212.4,234.0 L226.6,227.3 L236.0,223.3 L245.4,219.7 L263.4,213.7 L271.9,211.3 L283.7,208.3 L300.9,204.8 L319.6,202.1 L337.9,200.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M196.0,40.0 L196.2,47.6 L196.7,54.9 L197.5,62.0 L198.9,70.1 L200.7,78.3 L202.6,85.6 L205.4,93.9 L207.6,99.9 L210.4,106.3 L213.6,113.0 L217.4,120.0 L221.8,127.1 L226.7,134.2 L232.1,141.3 L241.3,151.5 L251.3,161.0 L258.3,166.7 L265.4,171.9 L272.5,176.5 L279.6,180.6 L286.4,184.1 L293.0,187.1 L299.2,189.6 L307.8,192.6 L315.4,194.8 L324.0,196.8 L332.6,198.3 L340.1,199.2 L347.9,199.8 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M196.0,360.0 L196.2,352.4 L196.7,345.1 L197.5,338.0 L198.9,329.9 L200.7,321.7 L202.6,314.4 L205.4,306.1 L207.6,300.1 L210.4,293.7 L213.6,287.0 L217.4,280.0 L221.8,272.9 L226.7,265.8 L232.1,258.7 L241.3,248.5 L251.3,239.0 L258.3,233.3 L265.4,228.1 L272.5,223.5 L279.6,219.4 L286.4,215.9 L293.0,212.9 L299.2,210.4 L307.8,207.4 L315.4,205.2 L324.0,203.2 L332.6,201.7 L340.1,200.8 L347.9,200.2 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M292.0,72.0 L288.7,76.7 L285.9,81.4 L283.4,86.3 L281.0,92.2 L279.5,96.7 L278.0,102.2 L276.8,108.6 L276.3,113.4 L276.0,118.6 L276.1,124.3 L276.7,130.3 L277.7,136.5 L280.4,146.1 L284.3,155.5 L289.4,164.4 L295.5,172.3 L299.8,176.9 L304.2,181.0 L308.7,184.5 L313.1,187.5 L317.3,190.0 L323.1,192.9 L328.4,195.1 L333.0,196.6 L338.1,198.0 L343.9,199.1 L349.8,199.8 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M292.0,328.0 L288.7,323.3 L285.9,318.6 L283.4,313.7 L281.0,307.8 L279.5,303.3 L278.0,297.8 L276.8,291.4 L276.3,286.6 L276.0,281.4 L276.1,275.7 L276.7,269.7 L277.7,263.5 L280.4,253.9 L284.3,244.5 L289.4,235.6 L295.5,227.7 L299.8,223.1 L304.2,219.0 L308.7,215.5 L313.1,212.5 L317.3,210.0 L323.1,207.1 L328.4,204.9 L333.0,203.4 L338.1,202.0 L343.9,200.9 L349.8,200.2 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M343.7,138.5 L338.6,141.2 L334.2,144.6 L330.6,148.5 L327.5,153.5 L325.3,158.9 L324.3,163.7 L324.0,168.9 L324.6,174.3 L326.2,179.5 L328.4,184.3 L331.2,188.3 L335.3,192.4 L340.1,195.8 L344.9,198.0 L350.2,199.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M343.7,261.5 L338.6,258.8 L334.2,255.4 L330.6,251.5 L327.5,246.5 L325.3,241.1 L324.3,236.3 L324.0,231.1 L324.6,225.7 L326.2,220.5 L328.4,215.7 L331.2,211.7 L335.3,207.6 L340.1,204.2 L344.9,202.0 L350.2,200.5 L355.7,200.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><line x1="36.0" y1="200.0" x2="356.0" y2="200.0" stroke="currentColor" stroke-width="0.9" opacity="0.6" stroke-linecap="round"/><path d="M356.0,200.0 L355.8,191.6 L355.1,183.3 L353.3,170.8 L351.6,162.6 L349.4,154.6 L346.8,146.6 L343.8,138.8 L340.4,131.1 L336.6,123.7 L332.4,116.4 L327.9,109.4 L322.9,102.6 L317.7,96.1 L309.1,86.9 L303.1,81.1 L296.7,75.7 L290.0,70.6 L283.1,65.8 L276.0,61.4 L268.6,57.4 L257.2,52.2 L249.4,49.2 L241.4,46.6 L233.4,44.4 L225.2,42.7 L212.7,40.9 L204.4,40.2 L196.0,40.0 L187.6,40.2 L179.3,40.9 L166.8,42.7 L158.6,44.4 L150.6,46.6 L142.6,49.2 L134.8,52.2 L127.1,55.6 L119.7,59.4 L108.9,65.8 L102.0,70.6 L95.3,75.7 L88.9,81.1 L82.9,86.9 L77.1,92.9 L71.7,99.3 L66.6,106.0 L61.8,112.9 L57.4,120.0 L53.4,127.4 L48.2,138.8 L45.2,146.6 L42.6,154.6 L40.4,162.6 L38.7,170.8 L36.9,183.3 L36.2,191.6 L36.0,200.0 L36.2,208.4 L36.9,216.7 L38.0,225.0 L39.5,233.3 L42.6,245.4 L45.2,253.4 L48.2,261.2 L51.6,268.9 L55.4,276.3 L59.6,283.6 L64.1,290.6 L69.1,297.4 L74.3,303.9 L82.9,313.1 L88.9,318.9 L95.3,324.3 L102.0,329.4 L108.9,334.2 L116.0,338.6 L123.4,342.6 L134.8,347.8 L146.6,352.2 L154.6,354.5 L162.7,356.5 L171.0,358.0 L179.3,359.1 L187.6,359.8 L196.0,360.0 L208.6,359.5 L216.9,358.6 L225.2,357.3 L233.4,355.6 L241.4,353.4 L249.4,350.8 L257.2,347.8 L268.6,342.6 L276.0,338.6 L283.1,334.2 L290.0,329.4 L296.7,324.3 L303.1,318.9 L309.1,313.1 L314.9,307.1 L320.3,300.7 L325.4,294.0 L330.2,287.1 L334.6,280.0 L338.6,272.6 L343.8,261.2 L348.2,249.4 L350.5,241.4 L352.5,233.3 L354.0,225.0 L355.1,216.7 L355.8,208.4 L356.0,200.0" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/><text x="38.0" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">0</text><text x="91.3" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">0.2</text><text x="144.7" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">0.5</text><text x="198.0" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">1</text><text x="251.3" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">2</text><text x="304.7" y="211.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">5</text><text x="35.8" y="136.7" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j0.2</text><text x="35.8" y="270.3" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j0.2</text><text x="91.8" y="64.6" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j0.5</text><text x="91.8" y="342.4" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j0.5</text><text x="196.0" y="29.9" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j1</text><text x="196.0" y="377.1" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j1</text><text x="300.2" y="64.6" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j2</text><text x="300.2" y="342.4" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j2</text><text x="356.2" y="136.7" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j5</text><text x="356.2" y="270.3" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j5</text><path d="M315.5,200.0 L315.4,193.7 L314.9,187.5 L314.0,181.3 L312.9,175.2 L310.6,166.1 L308.7,160.1 L306.4,154.3 L303.9,148.5 L301.0,143.0 L297.9,137.6 L294.5,132.3 L288.9,124.8 L284.8,120.0 L280.5,115.5 L273.6,109.1 L268.8,105.2 L263.7,101.5 L258.4,98.1 L253.0,95.0 L247.5,92.1 L241.7,89.6 L235.9,87.3 L229.9,85.4 L220.8,83.1 L214.7,82.0 L208.5,81.1 L202.3,80.6 L196.0,80.5 L189.7,80.6 L183.5,81.1 L177.3,82.0 L171.2,83.1 L162.1,85.4 L156.1,87.3 L150.3,89.6 L144.5,92.1 L139.0,95.0 L130.9,99.8 L125.7,103.3 L120.8,107.1 L116.0,111.2 L111.5,115.5 L107.2,120.0 L103.1,124.8 L99.3,129.7 L95.8,134.9 L91.0,143.0 L88.1,148.5 L85.6,154.3 L83.3,160.1 L81.4,166.1 L79.1,175.2 L78.0,181.3 L77.1,187.5 L76.6,193.7 L76.5,200.0 L76.6,206.3 L77.1,212.5 L78.0,218.7 L79.1,224.8 L81.4,233.9 L83.3,239.9 L85.6,245.7 L88.1,251.5 L91.0,257.0 L95.8,265.1 L99.3,270.3 L103.1,275.2 L107.2,280.0 L111.5,284.5 L118.4,290.9 L123.2,294.8 L128.3,298.5 L133.6,301.9 L139.0,305.0 L144.5,307.9 L150.3,310.4 L156.1,312.7 L162.1,314.6 L168.1,316.2 L174.2,317.5 L180.4,318.5 L186.6,319.2 L196.0,319.5 L202.3,319.4 L208.5,318.9 L214.7,318.0 L220.8,316.9 L229.9,314.6 L235.9,312.7 L241.7,310.4 L247.5,307.9 L253.0,305.0 L261.1,300.2 L266.3,296.7 L271.2,292.9 L276.0,288.8 L280.5,284.5 L286.9,277.6 L290.8,272.8 L294.5,267.7 L297.9,262.4 L301.0,257.0 L303.9,251.5 L306.4,245.7 L308.7,239.9 L310.6,233.9 L312.2,227.9 L313.5,221.8 L314.5,215.6 L315.2,209.4 L315.5,200.0" fill="none" stroke="var(--accent)" stroke-width="1.2" stroke-dasharray="4 3" stroke-linejoin="round" stroke-linecap="round"/><path d="M356.0,200.0 L355.7,194.9 L354.9,189.8 L353.6,184.8 L352.3,181.2 L350.0,176.5 L348.1,173.2 L345.0,169.0 L341.6,165.2 L337.8,161.7 L333.6,158.7 L330.3,156.7 L325.6,154.5 L320.8,152.8 L317.0,151.9 L311.9,151.0 L306.8,150.8 L301.6,151.0 L297.8,151.6 L292.8,152.8 L287.9,154.5 L284.4,156.1 L280.0,158.7 L275.8,161.7 L272.0,165.2 L268.5,169.0 L265.5,173.2 L263.5,176.5 L261.3,181.2 L259.6,186.0 L258.4,191.0 L257.8,194.9 L257.6,200.0 L257.8,205.1 L258.4,209.0 L259.6,214.0 L261.3,218.8 L263.5,223.5 L266.2,227.9 L269.3,232.0 L272.0,234.8 L274.8,237.4 L278.9,240.6 L283.3,243.3 L287.9,245.5 L292.8,247.2 L296.5,248.1 L301.6,249.0 L306.8,249.2 L310.6,249.1 L315.7,248.4 L320.8,247.2 L325.6,245.5 L329.1,243.9 L333.6,241.3 L337.8,238.3 L341.6,234.8 L345.0,231.0 L348.1,226.8 L350.0,223.5 L352.3,218.8 L353.6,215.2 L354.9,210.2 L355.7,205.1 L356.0,200.0" fill="none" stroke="var(--accent2)" stroke-width="0.9" stroke-dasharray="2 3" stroke-linejoin="round" stroke-linecap="round"/><path d="M276.4,288.4 L270.7,293.3 L264.7,297.8 L260.0,300.9 L253.6,304.7 L248.6,307.3 L241.7,310.4 L234.7,313.1 L227.5,315.3 L220.2,317.0 L212.8,318.3 L205.4,319.2 L199.8,319.5 L194.1,319.5 L186.6,319.2 L179.2,318.3 L171.8,317.0 L164.5,315.3 L159.1,313.7 L152.0,311.1 L145.1,308.1 L140.1,305.6 L133.6,301.9 L127.3,297.8 L121.3,293.3 L115.6,288.4 L110.2,283.2 L106.3,279.0 L101.6,273.3 L98.2,268.7 L94.1,262.5 L90.4,255.9 L87.1,249.2" fill="none" stroke="var(--accent)" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M118.1,290.7 L118.1,290.6 L118.0,290.5 L117.9,290.5 L117.9,290.4 L117.8,290.4 L117.7,290.3 L117.6,290.3 L117.6,290.2 L117.5,290.1 L117.4,290.1 L117.4,290.0 L117.3,290.0 L117.2,289.9 L117.2,289.8 L117.1,289.8 L117.0,289.7 L117.0,289.7 L116.9,289.6 L116.8,289.5 L116.8,289.5 L116.7,289.4 L116.6,289.4 L116.6,289.3 L116.5,289.3 L116.4,289.2 L116.4,289.1 L116.3,289.1 L116.2,289.0 L116.2,289.0 L116.1,288.9 L116.0,288.8 L116.0,288.8 L115.9,288.7 L115.8,288.7 L115.8,288.6 L115.7,288.5 L115.6,288.5 L115.6,288.4 L115.5,288.4 L115.4,288.3 L115.4,288.2 L115.3,288.2 L115.2,288.1 L115.2,288.0 L115.1,288.0 L115.0,287.9 L115.0,287.9 L114.9,287.8 L114.8,287.7 L114.8,287.7 L114.7,287.6 L114.6,287.6 L114.6,287.5 L114.5,287.4 L114.5,287.4 L114.4,287.3 L114.3,287.3 L114.3,287.2 L114.2,287.1 L114.1,287.1 L114.1,287.0 L114.0,286.9 L113.9,286.9 L113.9,286.8 L113.8,286.8 L113.7,286.7 L113.7,286.6 L113.6,286.6 L113.5,286.5 L113.5,286.5 L113.4,286.4 L113.3,286.3 L113.3,286.3 L113.2,286.2 L113.2,286.1 L113.1,286.1 L113.0,286.0 L113.0,286.0 L112.9,285.9 L112.8,285.8" fill="none" stroke="var(--accent)" stroke-width="1.3" marker-end="url(#ah)" stroke-linejoin="round" stroke-linecap="round"/><line x1="87.1" y1="249.2" x2="304.9" y2="150.8" stroke="var(--accent)" stroke-width="1.0" stroke-dasharray="2 3" stroke-linecap="round"/><path d="M304.9,150.8 L309.9,150.9 L315.1,151.5" fill="none" stroke="var(--hi)" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"/><line x1="315.1" y1="151.5" x2="76.9" y2="248.5" stroke="var(--hi)" stroke-width="1.0" stroke-dasharray="2 3" stroke-linecap="round"/><path d="M304.9,150.8 L300.2,151.2 L295.6,152.1 L291.2,153.3 L286.6,155.1 L282.5,157.2 L278.4,159.8 L274.8,162.6 L271.4,165.8 L268.2,169.4 L265.7,172.9 L263.0,177.4 L261.1,181.6 L259.6,186.0 L258.5,190.5 L257.8,195.2 L257.6,200.0" fill="none" stroke="var(--accent2)" stroke-width="2.0" stroke-dasharray="6 3" stroke-linejoin="round" stroke-linecap="round"/><circle cx="257.6" cy="200.0" r="4.4" fill="var(--accent2)" stroke="none" stroke-width="1.5"/><text x="250.6" y="217.0" text-anchor="end" fill="var(--accent2)" style="font-size:11.5px;">(e) y = g<tspan baseline-shift="sub" style="font-size:8.3px">1</tspan></text><circle cx="276.4" cy="288.4" r="4.4" fill="var(--accent)" stroke="none" stroke-width="1.5"/><text x="285.4" y="294.4" text-anchor="start" fill="var(--accent)" style="font-size:11.5px;">z<tspan baseline-shift="sub" style="font-size:8.3px">L</tspan></text><circle cx="87.1" cy="249.2" r="4.4" fill="var(--accent)" stroke="none" stroke-width="1.5"/><text x="91.1" y="238.2" text-anchor="end" fill="var(--accent)" style="font-size:11.5px;">z<tspan baseline-shift="sub" style="font-size:8.3px">in,1</tspan></text><rect x="300.9" y="146.8" width="8.0" height="8.0" rx="0" fill="var(--accent)" stroke="none" stroke-width="1.5"/><text x="297.9" y="166.8" text-anchor="end" fill="var(--accent)" style="font-size:11.5px;">y<tspan baseline-shift="sub" style="font-size:8.3px">1</tspan></text><circle cx="315.1" cy="151.5" r="4.6" fill="var(--hi)" stroke="none" stroke-width="1.5"/><text x="321.1" y="143.5" text-anchor="start" fill="var(--hi)" style="font-size:11.5px;">y</text><circle cx="76.9" cy="248.5" r="4.6" fill="var(--hi)" stroke="none" stroke-width="1.5"/><text x="69.9" y="265.5" text-anchor="end" fill="var(--hi)" style="font-size:11.5px;">z<tspan baseline-shift="sub" style="font-size:8.3px">in</tspan></text><text x="408.0" y="40.0" text-anchor="start" fill="currentColor" style="font-size:11.2px;font-weight:600;">Z₀ = 50 Ω, Z<tspan baseline-shift="sub" style="font-size:8.1px">L</tspan> = 40 − j100 Ω, ℓ₁ = 0.15λ,</text><text x="408.0" y="58.0" text-anchor="start" fill="currentColor" style="font-size:11.2px;font-weight:600;">open stub ℓ₂ = 0.1λ in parallel</text><text x="408.0" y="85.0" text-anchor="start" fill="var(--accent)" style="font-size:11.2px;">z<tspan baseline-shift="sub" style="font-size:8.1px">L</tspan> = 0.8 − j2,  Γ<tspan baseline-shift="sub" style="font-size:8.1px">L</tspan> = 0.747 ∠ −47.7°</text><text x="408.0" y="103.0" text-anchor="start" fill="var(--accent)" style="font-size:11.2px;">0.15λ clockwise (108°): z<tspan baseline-shift="sub" style="font-size:8.1px">in,1</tspan> = 0.151 − j0.211</text><text x="408.0" y="121.0" text-anchor="start" fill="var(--accent)" style="font-size:11.2px;">across the centre: y<tspan baseline-shift="sub" style="font-size:8.1px">1</tspan> = 2.25 + j3.13</text><text x="408.0" y="148.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;">stub: y<tspan baseline-shift="sub" style="font-size:8.1px">s</tspan> = j tan 36° = j0.727</text><text x="408.0" y="166.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;">along g = 2.251: y = 2.251 + j3.857</text><text x="408.0" y="184.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;">across: z<tspan baseline-shift="sub" style="font-size:8.1px">in</tspan> = 0.1128 − j0.1934</text><text x="408.0" y="202.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;font-weight:600;">Z<tspan baseline-shift="sub" style="font-size:8.1px">in</tspan> = 5.64 − j9.67 Ω</text><text x="408.0" y="229.0" text-anchor="start" fill="var(--accent2)" style="font-size:11.2px;">(e) stub must give −j3.131: y = 2.251</text><text x="408.0" y="247.0" text-anchor="start" fill="var(--accent2)" style="font-size:11.2px;font-weight:600;">Z<tspan baseline-shift="sub" style="font-size:8.1px">in</tspan> = 50/2.251 = 22.22 Ω</text></svg><figcaption>The parallel connection on the chart (computed). Line 1 turns z<sub>L</sub> 0.15λ clockwise on its |Γ| = 0.747 circle to z<sub>in,1</sub>; the point across the centre, read on the same grid as g + jb, is y<sub>1</sub> = 2.25 + j3.13. The open stub adds susceptance only, so the total moves along the circle g = 2.25 (dotted): up by 0.727 to y (red), whose opposite point is z<sub>in</sub>. For part (e) the stub must instead remove the 3.13, which brings the point down the same circle to the real axis (green, dashed): y = 2.25, Z<sub>in</sub> = 22.2 Ω.</figcaption></figure>

### (a) Line 1 alone

Normalize and find $\Gamma_L$:

$$
z_L = \frac{40 - j100}{50} = 0.8 - j2,\qquad \Gamma_L = \frac{z_L-1}{z_L+1} = \frac{-0.2 - j2}{1.8 - j2} = \frac{3.64 - j4}{7.24} = 0.747\angle{-47.7^\circ}.
$$

Moving $0.15\lambda$ toward the generator turns $\Gamma$ clockwise by $720^\circ\times0.15 = 108^\circ$ (on the WTG ring: $0.316\lambda + 0.15\lambda = 0.466\lambda$):

$$
\Gamma_{\text{in},1} = 0.747\angle({-47.7^\circ} - 108^\circ) = 0.747\angle{-155.7^\circ},\qquad z_{\text{in},1} = \frac{1+\Gamma_{\text{in},1}}{1-\Gamma_{\text{in},1}} = 0.151 - j0.211 .
$$

The admittance is the point straight across the centre, read on the same grid: $y_1 = 1/z_{\text{in},1}$. The tangent formula gives both at once. With $\tan54^\circ = 1.376$,

$$
z_{\text{in},1} = \frac{z_L + j\tan\beta\ell_1}{1 + jz_L\tan\beta\ell_1} = \frac{0.8 - j0.624}{3.753 + j1.101},\qquad y_1 = \frac{3.753 + j1.101}{0.8 - j0.624} = 2.25 + j3.13 .
$$

**$g_1 = 2.25$, $b_1 = 3.13$.**

### (b) The stub alone

An open stub has $Z = -jZ_0\cot\beta\ell_2$, so $y_s = Z_0/Z = j\tan\beta\ell_2$ ([[4-transmission-lines/32-input-impedance-and-microwave-resonators#4-input-admittance-of-an-open-stub-slides-79|Lecture 32 §4]]). Here $\beta\ell_2 = 360^\circ\times0.1 = 36^\circ$:

$$
y_s = j\tan36^\circ = j0.727 .
$$

On the chart (read as an admittance chart) the open end is $y = 0$, the left end of the axis; $0.1\lambda$ clockwise along the rim lands on $+j0.727$.

**$b_s = 0.727$.**

### (c) What the stub looks like

A positive susceptance is capacitive ($Y = j\omega C$); a negative one is inductive.

- **a capacitor:** right, $y_s = j0.727$.
- **a short circuit:** needs an infinite admittance: a shorted stub of $\lambda/2$ or an open one of $\lambda/4$.
- **an open circuit:** needs zero admittance: a shorted stub of $\lambda/4$ or an open one of $\lambda/2$.
- **an inductor:** needs a negative susceptance.

**A capacitor.**

### (d) The total, and $Z_{\text{in}}$

In parallel the admittances add, and the stub only adds susceptance:

$$
y = y_1 + y_s = (2.25 + j3.13) + j0.727 = 2.25 + j3.86 .
$$

On the chart the point slides along the circle $g = 2.25$ (the red arc). Back to ohms:

$$
Z_{\text{in}} = \frac{Z_0}{y} = \frac{50}{2.25 + j3.86} = \frac{50(2.25 - j3.86)}{2.25^2 + 3.86^2} = 5.64 - j9.67\ \Omega .
$$

On the chart, $z_{\text{in}} = 0.113 - j0.193$ is the point across the centre from $y$.

**$g = 2.25$, $b = 3.86$; $Z_{\text{in}} = 5.64 - j9.67\ \Omega$.**

### (e) The stub that makes the input real

$Z_{\text{in}}$ is real when $y$ is real, so the stub must cancel line 1's susceptance: $b_s = -b_1 = -3.13$. For an open stub

$$
\tan\beta\ell_2 = -3.131 .
$$

$\arctan(-3.131) = -72.3^\circ$ is a negative length; $\tan$ repeats every $180^\circ$, so the smallest positive solution is $\beta\ell_2 = 180^\circ - 72.3^\circ = 107.7^\circ$:

$$
\ell_2 = \frac{107.7^\circ}{360^\circ}\,\lambda = 0.299\lambda .
$$

The stub is now longer than $\lambda/4$, so it behaves as an inductor. What is left is $y = g_1 = 2.25$, the green point on the axis:

$$
Z_{\text{in}} = \frac{Z_0}{g_1} = \frac{50}{2.251} = 22.22\ \Omega .
$$

**$\ell_2 = 0.299\lambda$; $Z_{\text{in}} = 22.2\ \Omega$.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $g_1$, $b_1$ | $2.25$, $3.13$ |
| (b) | $b_s$ | $0.727$ |
| (c) | the stub behaves as | a capacitor |
| (d) | $g$, $b$ | $2.25$, $3.86$ |
| (d) | $\text{Re}\,Z_{\text{in}}$, $\text{Im}\,Z_{\text{in}}$ | $5.64\ \Omega$, $-9.67\ \Omega$ |
| (e) | $\ell_2$ | $0.299\lambda$ |
| (e) | $Z_{\text{in}}$ | $22.2\ \Omega$ |

## Traps

> [!trap] What this question is built to catch
> - **Parallel means admittance.** Adding $Z_{\text{in},1}$ and the stub's impedance treats them as in series.
> - **Carry the load to the junction first.** $y_L = 1/z_L$ is the admittance at the load, $0.15\lambda$ away; the branch's admittance at the terminals is $1/z_{\text{in},1}$.
> - **Open and shorted stubs swap formulas:** open $y_s = j\tan\beta\ell$, shorted $y_s = -j\cot\beta\ell$. A stub never adds conductance.
> - **Sign of the susceptance:** positive is a capacitor, negative an inductor (the opposite of the sign rule for reactance).
> - **The smallest positive length.** $\arctan$ returns a negative angle for a negative tangent; add $180^\circ$.
> - **$Z_{\text{in}} = Z_0/y$,** not $Z_0y$: un-normalizing an admittance divides.

## How the variants differ

- **Open or shorted stub (half each).** Shorted: $y_s = -j\cot\beta\ell_2$, an inductor below $\lambda/4$; the real-input condition is $\cot\beta\ell_2 = b_1$. Open (this variant): $y_s = j\tan\beta\ell_2$, a capacitor below $\lambda/4$; the condition is $\tan\beta\ell_2 = -b_1$.
- **The sign of $b_1$.** Here $b_1 \gt 0$, so an open stub must be longer than $\lambda/4$ (between $\lambda/4$ and $\lambda/2$). With $b_1 \lt 0$ an open stub of less than $\lambda/4$ does it. For a shorted stub it is the other way round.
- **Numbers.** $Z_0$ = 50, 75 or 100 Ω; $z_L = r \pm jx$ with $r$ from 0.2 to 3 and $x$ from 0 to 2 (a purely resistive load is possible); $\ell_1$ from $0.1\lambda$ to $0.7\lambda$ and $\ell_2$ from $0.05\lambda$ to $0.45\lambda$, from fixed lists. Lengths over $\lambda/2$ simply go round the chart more than once.

## Related

- [[4-transmission-lines/32-input-impedance-and-microwave-resonators#1-input-impedance-of-a-shorted-stub-slides-24|Lecture 32 §1: a shorted stub]] · [[4-transmission-lines/32-input-impedance-and-microwave-resonators#4-input-admittance-of-an-open-stub-slides-79|§4: an open stub's admittance]] · [[4-transmission-lines/32-input-impedance-and-microwave-resonators#5-yd-is-zd-shifted-by-λ4-slides-1011|§5: y(d) is z(d) shifted by λ/4]]
- [[4-transmission-lines/35-smith-chart-examples#7-example-4-a-shunt-connected-line-slides-1316-and-the-last-two-inked-charts|Lecture 35, Example 4: a shunt-connected line]] · [[4-transmission-lines/35-smith-chart-examples#10-recipe-and-traps-this-sites|Lecture 35 recipe and traps]]
- [[concepts/stub-input-impedance|Stub input impedance]] · [[concepts/smith-chart|Smith chart]] · [[concepts/impedance-matching|Impedance matching]]
- Practice: [[practice/35-smith-chart-examples#357-a-stub-across-the-line|35.7 A stub across the line]] · [[practice/32-stubs-and-input-impedance#325-a-stub-across-the-load|32.5 A stub across the load]]
- [[exams/final-practice#5-a-line-and-a-stub-in-parallel|Practice final, problem 5]] · [[0-toolkit/10-final-summary#2-the-chart-four-moves|Final summary: the chart, four moves]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
