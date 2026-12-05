---
title: "Lecture 34 — Line termination: line impedance and the generalized reflection coefficient"
description: "A line of any length with any load. The load fixes Γ_L = (Z_L − Z₀)/(Z_L + Z₀); the generalized reflection coefficient Γ(d) = Γ_L e^{−2jβd} turns clockwise toward the generator; the line impedance is Z(d) = Z₀(1 + Γ(d))/(1 − Γ(d)). Normalized z and y, the conversion both ways, the deck's RLC-load example worked out, and the five steps for working on the Smith chart."
tags: [lecture, transmission-lines]
lecture: 34
aliases: ["Line termination", "Lect34 Line termination", "Line impedance and generalized reflection coefficient"]
---

*Lecture 34 · slides "Lecture 34 — Line Impedance; Generalized Reflection Coefficient" (`Lect34-Line termination.pdf`, 10 slides; annotated copy of Nov 13, ink on slides 2–6) · prev: [[4-transmission-lines/33-half-wave-and-quarter-wave-transformers|Lecture 33]] · next: [[4-transmission-lines/35-smith-chart-examples|Lecture 35]] · worked twin: [[exams/e3-steady-state-lines#s5-the-reflection-coefficient-along-the-line|The reflection coefficient along the line]] · practice: [[practice/34-line-impedance-and-reflection-coefficient|8 problems]]*

*After Midterm 3 (November 16), which stopped at multi-line circuits: final-exam material.*

> [!abstract] In one breath
> Lectures 31–33 handled special loads (a short, an open) and special lengths ($\lambda/4$, $\lambda/2$). This lecture removes both restrictions. The load sets the ratio of the backward to the forward wave, $\Gamma_L = (Z_L-Z_0)/(Z_L+Z_0)$. Anywhere else on the line the same ratio is $\Gamma(d) = \Gamma_Le^{-2j\beta d}$: the magnitude stays, the angle turns clockwise as $d$ grows. The ratio of total voltage to total current at $d$, the line impedance, follows from it: $Z(d) = Z_0\,(1+\Gamma(d))/(1-\Gamma(d))$. Normalize by $Z_0$ and the pair $z\leftrightarrow\Gamma$ is a fixed map of the half plane $r\ge0$ onto the unit disk. That map, drawn once and for all, is the Smith chart.

## 1. Boundary condition at the load (slide 2)

On the line, with $d$ measured from the load ([[4-transmission-lines/31-periodic-oscillations-in-lossless-tl-circuits#1-lines-in-co-sinusoidal-steady-state-slides-23|Lecture 31]]),

$$
\tilde V(d) = V^+e^{j\beta d}+V^-e^{-j\beta d},\qquad \tilde I(d) = \frac{1}{Z_0}\big(V^+e^{j\beta d}-V^-e^{-j\beta d}\big).
$$

The load $Z_L$ at $d = 0$ ties the two amplitudes together. Ohm's law there, $\tilde V(0) = Z_L\tilde I(0)$, reads $V^++V^- = Z_L(V^+-V^-)/Z_0$, and solving for $V^-$:

> [!key] Load reflection coefficient
> $$
> \Gamma_L = \frac{Z_L-Z_0}{Z_L+Z_0},\qquad V^- = \Gamma_LV^+ .
> $$
> It is [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams|Lecture 28]]'s $\Gamma_L$, now a complex number because $Z_L$ is complex.

Put $V^- = \Gamma_LV^+$ back and factor out the forward wave:

$$
\begin{aligned}
\tilde V(d) &= V^+e^{j\beta d}+V^-e^{-j\beta d} = V^+e^{j\beta d}\big(1+\Gamma_Le^{-2j\beta d}\big),\\[4pt]
\tilde I(d) &= \frac{1}{Z_0}\big(V^+e^{j\beta d}-V^-e^{-j\beta d}\big) = \frac{V^+}{Z_0}e^{j\beta d}\big(1-\Gamma_Le^{-2j\beta d}\big).
\end{aligned}
$$

The ink labels the common factor $V^+e^{j\beta d}$ as "$V^+(d)$", the forward wave at $d$, and circles the term $\Gamma_Le^{-2j\beta d}$ in both lines: that term is the subject of slide 4.

## 2. Key definition: line impedance (slide 3)

> [!key] Line impedance
> $$
> Z(d)\equiv\frac{\tilde V(d)}{\tilde I(d)} = Z_0\,\frac{1+\Gamma_Le^{-2j\beta d}}{1-\Gamma_Le^{-2j\beta d}} .
> $$

The slide's note, in red: $Z_0$ was defined in Lecture 27 as the voltage-to-current ratio of the **forward wave**. Here $Z(d)$ is defined as the **total** voltage to **total** current ratio (forward plus backward). They are equal only when there is no backward wave.

**Equivalent circuit.** Everything from the point $d$ to the load can be replaced by the one impedance $Z(d)$. At the input, $d = \ell$, the generator $F = V_g$ with $Z_g$ then sees $Z(\ell)$, and the input voltage is a voltage divider:

$$
\tilde V(\ell) = \tilde F\,\frac{Z(\ell)}{Z(\ell)+Z_g} = V^+\big(e^{j\beta\ell}+\Gamma_Le^{-j\beta\ell}\big).
$$

The left side is known once $Z(\ell)$ is known; the right side is slide 2's $\tilde V(d)$ at $d = \ell$. The slide's conclusion: this allows you to solve for $V^+$ and thus get $V(d,t)$ and $I(d,t)$ everywhere.

Three checks against earlier lectures (this site's): at $d = 0$ the formula gives $Z_0(1+\Gamma_L)/(1-\Gamma_L) = Z_L$; a matched load, $\Gamma_L = 0$, gives $Z(d) = Z_0$ at every $d$; a short, $\Gamma_L = -1$, gives $Z_0(1-e^{-2j\beta d})/(1+e^{-2j\beta d}) = jZ_0\tan\beta d$, the line impedance of Lectures 31 and 32.

## 3. Key definition: generalized reflection coefficient (slide 4)

> [!key] Generalized reflection coefficient
> $$
> \Gamma(d)\equiv\frac{\tilde V^-(d)}{\tilde V^+(d)} = \frac{V^-e^{-j\beta d}}{V^+e^{j\beta d}} = \Gamma_Le^{-2j\beta d} .
> $$
> The backward wave over the forward wave, taken at the point $d$. At $d = 0$ it is $\Gamma_L$.

The slide's remark: it allows you to find the backward wave if the forward wave is known.

What the formula says, with the ink's sketch (a circle of radius $\lvert\Gamma\rvert$, the point $\Gamma_L$ on it, and an arrow marked "R.T.G., CW rotation"):

- $\lvert\Gamma(d)\rvert = \lvert\Gamma_L\rvert$ at every point of a lossless line. In the complex plane $\Gamma(d)$ stays on a circle about the origin.
- Its angle is $\angle\Gamma_L-2\beta d$. Moving toward the generator (R.T.G., rotation toward generator, $d$ increasing) turns it **clockwise**.
- The turn is $2\beta d = 4\pi d/\lambda$: a full circle for $d = \lambda/2$, half a circle for $d = \lambda/4$.

With it the results of slides 2 and 3 are one line each: $\tilde V(d) = V^+e^{j\beta d}(1+\Gamma(d))$, $\tilde I(d) = \dfrac{V^+}{Z_0}e^{j\beta d}(1-\Gamma(d))$, and $Z(d) = Z_0\dfrac{1+\Gamma(d)}{1-\Gamma(d)}$.

## 4. Key definitions: admittance and normalized impedance (slide 5)

| name | definition | in terms of $\Gamma(d)$ |
|---|---|---|
| characteristic admittance | $Y_0\equiv\dfrac{1}{Z_0}$ | |
| normalized impedance | $z(d)\equiv\dfrac{Z(d)}{Z_0}$ | $z(d) = \dfrac{1+\Gamma(d)}{1-\Gamma(d)}$ |
| normalized admittance | $y(d)\equiv\dfrac{1}{z(d)}$ | $y(d) = \dfrac{1-\Gamma(d)}{1+\Gamma(d)}$ |

All three use $\Gamma(d) = \Gamma_Le^{-2j\beta d}$, which the ink labels "generalized $\Gamma$". Normalized quantities have no units: $z = 1$ means $Z = Z_0$. The formula for $y$ is the formula for $z$ with $\Gamma$ replaced by $-\Gamma$, the reason $y(d) = z(d\pm\lambda/4)$ in [[4-transmission-lines/32-input-impedance-and-microwave-resonators#5-yd-is-zd-shifted-by-λ4-slides-1011|Lecture 32]].

## 5. Converting between impedance and reflection (slide 6)

Solve $z = (1+\Gamma)/(1-\Gamma)$ for $\Gamma$: $z-z\Gamma = 1+\Gamma$, so $\Gamma(z+1) = z-1$.

> [!key] The two conversions
> $$
> z(d) = \frac{1+\Gamma(d)}{1-\Gamma(d)}\qquad\Longleftrightarrow\qquad \Gamma(d) = \frac{z(d)-1}{z(d)+1},\qquad\text{with}\quad \Gamma(d) = \Gamma_Le^{-2j\beta d} .
> $$

The ink writes $z(d) = r+jx$ beside them: the normalized impedance has a resistive part $r$ and a reactive part $x$, the two numbers the Smith chart's grid is ruled in. At $d = 0$ the second conversion is slide 2's $\Gamma_L$ divided through by $Z_0$.

## 6. Example: Γ_L of a series RLC load (slides 7–8)

**The question.** Find $\Gamma_L$ for a TL with $Z_0 = 60\ \Omega$ that is terminated with an RLC series combination, $R = 30\ \Omega$, $L = 1\ \mu$H, $C = 100$ pF, at the radian frequencies (a) $\omega = 10^8$ and (b) $\omega = 2\times10^8$ rad/s. Hint: $Z_c = 1/(j\omega C)$ and $Z_L = j\omega L$ (the hint's $Z_L$ is the inductor, not the load).

The annotated deck has no ink on this slide; the solution is worked here.

**The load.** In series the three impedances add:

$$
Z_{\text{load}} = R+j\omega L+\frac{1}{j\omega C} = R+j\Big(\omega L-\frac{1}{\omega C}\Big).
$$

**(a) $\omega = 10^8$ rad/s.**

1. $\omega L = (10^8)(10^{-6}) = 100\ \Omega$ and $\dfrac{1}{\omega C} = \dfrac{1}{(10^8)(10^{-10})} = 100\ \Omega$.
2. The reactances cancel, $Z_{\text{load}} = 30\ \Omega$: this is the load's series resonance, $\omega = 1/\sqrt{LC} = 10^8$ rad/s.
3. $\Gamma_L = \dfrac{30-60}{30+60} = -\dfrac13$, that is $\lvert\Gamma_L\rvert = \tfrac13$ at an angle of 180°. Normalized, $z_L = 0.5$.

**(b) $\omega = 2\times10^8$ rad/s.**

1. $\omega L = 200\ \Omega$ and $\dfrac{1}{\omega C} = 50\ \Omega$, so $Z_{\text{load}} = 30+j150\ \Omega$: above resonance the load is inductive. Normalized, $z_L = 0.5+j2.5$.
2. $\Gamma_L = \dfrac{30+j150-60}{30+j150+60} = \dfrac{-30+j150}{90+j150}$.
3. Multiply top and bottom by the conjugate of the denominator:
   $$
   \Gamma_L = \frac{(-30+j150)(90-j150)}{90^2+150^2} = \frac{19800+j18000}{30600} = 0.647+j0.588 .
   $$
4. In polar form $\lvert\Gamma_L\rvert = \sqrt{0.647^2+0.588^2} = 0.874$ and $\angle\Gamma_L = \tan^{-1}(0.588/0.647) = 42.3^\circ$.

**Answer.** (a) $\Gamma_L = -\tfrac13$. (b) $\Gamma_L = 0.647+j0.588 = 0.874\angle42.3^\circ$.

The same load reflects a ninth of the incident power at its resonance ($\lvert\Gamma_L\rvert^2 = 1/9$) and about three quarters of it at twice that frequency ($0.874^2 = 0.76$). Slide 8 is a blank Smith chart for placing the two answers; the figure below is that chart, computed.

<figure class="ece-fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 400" width="660" height="400" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:14px"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><path d="M354.0,198.0 L353.6,187.7 L352.9,180.8 L351.8,174.0 L350.4,167.3 L348.6,160.6 L346.4,154.0 L344.0,147.6 L341.2,141.3 L338.0,135.2 L334.6,129.2 L330.8,123.4 L326.8,117.8 L322.5,112.5 L315.4,104.9 L310.4,100.2 L305.2,95.7 L299.7,91.5 L294.0,87.6 L285.2,82.3 L279.0,79.2 L272.7,76.4 L266.3,73.9 L259.7,71.8 L253.1,70.0 L246.3,68.5 L239.5,67.5 L232.7,66.7 L222.3,66.3 L215.4,66.5 L208.6,67.1 L201.7,68.0 L195.0,69.2 L184.9,71.8 L178.4,73.9 L171.9,76.4 L165.6,79.2 L159.5,82.3 L153.5,85.7 L147.8,89.5 L142.2,93.5 L136.8,97.9 L129.2,104.9 L124.5,109.9 L120.0,115.1 L115.8,120.6 L111.9,126.3 L106.6,135.2 L103.5,141.3 L100.7,147.6 L98.2,154.0 L96.1,160.6 L94.3,167.3 L92.9,174.0 L91.4,184.2 L90.8,191.1 L90.7,198.0 L90.8,204.9 L91.4,211.8 L92.3,218.6 L93.5,225.4 L96.1,235.4 L98.2,242.0 L100.7,248.4 L103.5,254.7 L106.6,260.8 L110.1,266.8 L113.8,272.6 L120.0,280.9 L124.5,286.1 L129.2,291.1 L134.2,295.8 L139.5,300.3 L144.9,304.5 L150.6,308.4 L156.5,312.0 L162.6,315.3 L171.9,319.6 L178.4,322.1 L184.9,324.2 L191.6,326.0 L198.3,327.5 L205.1,328.5 L212.0,329.3 L222.3,329.7 L229.2,329.5 L236.1,328.9 L242.9,328.0 L249.7,326.8 L259.7,324.2 L266.3,322.1 L272.7,319.6 L279.0,316.8 L285.2,313.7 L291.1,310.3 L296.9,306.5 L305.2,300.3 L310.4,295.8 L315.4,291.1 L320.2,286.1 L324.7,280.9 L330.8,272.6 L334.6,266.8 L338.0,260.8 L341.2,254.7 L344.0,248.4 L346.4,242.0 L348.6,235.4 L350.4,228.7 L351.8,222.0 L352.9,215.2 L353.6,208.3 L354.0,198.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M354.0,198.0 L353.4,187.0 L351.7,176.1 L348.8,165.5 L346.0,157.7 L342.5,150.2 L337.0,140.6 L330.5,131.7 L323.1,123.5 L315.0,116.1 L306.0,109.7 L296.5,104.1 L289.0,100.7 L278.6,97.0 L267.9,94.4 L256.9,93.0 L248.7,92.7 L237.7,93.2 L226.8,95.0 L216.1,97.8 L208.4,100.7 L198.4,105.4 L191.3,109.7 L182.4,116.1 L174.2,123.5 L166.8,131.7 L161.9,138.3 L156.1,147.7 L151.4,157.7 L147.7,168.1 L145.1,178.8 L143.7,189.7 L143.3,198.0 L143.9,209.0 L145.6,219.9 L148.5,230.5 L151.4,238.3 L156.1,248.3 L161.9,257.7 L168.6,266.4 L174.2,272.5 L180.3,278.1 L189.0,284.8 L198.4,290.6 L208.4,295.3 L218.8,299.0 L229.5,301.6 L240.4,303.0 L248.7,303.3 L259.7,302.8 L267.9,301.6 L278.6,299.0 L289.0,295.3 L296.5,291.9 L306.0,286.3 L315.0,279.9 L323.1,272.5 L328.8,266.4 L335.5,257.7 L341.2,248.3 L346.0,238.3 L349.7,227.9 L352.2,217.2 L353.4,209.0 L354.0,198.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M354.0,198.0 L353.8,191.8 L352.7,183.6 L350.7,175.6 L348.0,167.8 L344.4,160.3 L340.1,153.3 L335.1,146.7 L330.9,142.1 L326.3,137.9 L319.7,132.9 L312.7,128.6 L305.2,125.0 L297.4,122.3 L289.4,120.3 L281.2,119.2 L275.0,119.0 L266.7,119.4 L258.6,120.7 L250.6,122.9 L244.8,125.0 L237.3,128.6 L232.0,131.7 L225.3,136.6 L219.1,142.1 L214.9,146.7 L209.9,153.3 L205.6,160.3 L202.0,167.8 L199.3,175.6 L197.3,183.6 L196.2,191.8 L196.0,198.0 L196.4,206.3 L197.7,214.4 L199.3,220.4 L202.0,228.2 L205.6,235.7 L208.7,241.0 L213.6,247.7 L219.1,253.9 L223.7,258.1 L230.3,263.1 L237.3,267.4 L244.8,271.0 L252.6,273.7 L260.6,275.7 L268.8,276.8 L275.0,277.0 L281.2,276.8 L289.4,275.7 L297.4,273.7 L305.2,271.0 L312.7,267.4 L318.0,264.3 L324.7,259.4 L330.9,253.9 L335.1,249.3 L340.1,242.7 L344.4,235.7 L348.0,228.2 L350.7,220.4 L352.7,212.4 L353.8,204.2 L354.0,198.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M354.0,198.0 L353.7,192.5 L353.1,188.4 L351.8,183.0 L350.0,177.8 L348.3,174.1 L345.5,169.3 L342.3,164.9 L338.6,160.8 L335.5,158.0 L331.2,154.6 L326.5,151.7 L321.5,149.3 L316.3,147.5 L310.9,146.2 L305.5,145.5 L301.3,145.3 L295.8,145.6 L291.7,146.2 L286.4,147.5 L281.2,149.3 L276.2,151.7 L271.5,154.6 L268.2,157.1 L264.1,160.8 L260.4,164.9 L257.2,169.3 L254.4,174.1 L252.7,177.8 L250.8,183.0 L249.5,188.4 L248.8,193.9 L248.7,198.0 L248.8,202.1 L249.5,207.6 L250.8,213.0 L252.7,218.2 L255.0,223.1 L257.9,227.8 L261.3,232.2 L264.1,235.2 L268.2,238.9 L271.5,241.4 L276.2,244.3 L281.2,246.7 L286.4,248.5 L291.7,249.8 L297.2,250.5 L301.3,250.7 L306.8,250.4 L310.9,249.8 L316.3,248.5 L321.5,246.7 L325.2,244.9 L330.0,242.2 L334.5,238.9 L338.6,235.2 L341.4,232.2 L344.7,227.8 L347.6,223.1 L350.0,218.2 L351.8,213.0 L353.1,207.6 L353.8,202.1 L354.0,198.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M354.0,198.0 L353.4,192.5 L352.0,187.9 L349.8,183.7 L346.3,179.4 L342.6,176.3 L337.7,173.7 L332.5,172.1 L327.7,171.7 L322.9,172.1 L317.6,173.7 L312.8,176.3 L309.0,179.4 L305.6,183.7 L303.3,187.9 L301.8,193.2 L301.3,198.0 L301.8,202.8 L303.3,208.1 L306.0,212.9 L309.0,216.6 L312.8,219.7 L317.6,222.3 L322.9,223.9 L327.7,224.3 L332.5,223.9 L337.7,222.3 L342.6,219.7 L346.3,216.6 L349.8,212.3 L352.0,208.1 L353.6,202.8 L354.0,198.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M50.2,137.2 L68.4,144.6 L86.9,151.5 L105.8,158.0 L123.5,163.6 L144.6,169.8 L163.8,174.8 L184.3,179.6 L200.2,182.9 L216.2,185.9 L236.9,189.3 L256.3,191.9 L277.9,194.3 L296.1,195.9 L315.6,197.1 L334.9,197.8 L353.7,198.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M50.2,258.8 L68.4,251.4 L86.9,244.5 L105.8,238.0 L123.5,232.4 L144.6,226.2 L163.8,221.2 L184.3,216.4 L200.2,213.1 L216.2,210.1 L236.9,206.7 L256.3,204.1 L277.9,201.7 L296.1,200.1 L315.6,198.9 L334.9,198.2 L353.7,198.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M101.2,71.6 L112.2,85.4 L124.1,98.8 L137.1,111.8 L149.9,123.3 L159.2,130.8 L166.1,136.1 L181.4,146.7 L189.8,152.0 L198.5,157.1 L212.2,164.4 L226.2,171.0 L235.5,175.0 L244.8,178.5 L262.6,184.5 L270.9,186.9 L282.6,189.8 L299.6,193.3 L318.0,195.9 L336.1,197.5 L353.7,198.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M101.2,324.4 L112.2,310.6 L124.1,297.2 L137.1,284.2 L149.9,272.7 L159.2,265.2 L166.1,259.9 L181.4,249.3 L189.8,244.0 L198.5,238.9 L212.2,231.6 L226.2,225.0 L235.5,221.0 L244.8,217.5 L262.6,211.5 L270.9,209.1 L282.6,206.2 L299.6,202.7 L318.0,200.1 L336.1,198.5 L353.7,198.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M196.0,40.0 L196.2,47.5 L196.7,54.7 L197.5,61.7 L198.8,69.7 L200.6,77.9 L202.6,85.1 L205.2,93.2 L207.5,99.2 L210.2,105.5 L213.4,112.1 L217.2,119.0 L221.4,126.0 L226.3,133.0 L231.7,140.0 L240.7,150.1 L250.6,159.5 L257.5,165.1 L264.5,170.2 L271.6,174.8 L278.5,178.8 L285.3,182.3 L291.8,185.2 L297.9,187.7 L306.4,190.6 L313.9,192.8 L322.4,194.8 L330.9,196.3 L338.3,197.2 L346.0,197.8 L353.7,198.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M196.0,356.0 L196.2,348.5 L196.7,341.3 L197.5,334.3 L198.8,326.3 L200.6,318.1 L202.6,310.9 L205.2,302.8 L207.5,296.8 L210.2,290.5 L213.4,283.9 L217.2,277.0 L221.4,270.0 L226.3,263.0 L231.7,256.0 L240.7,245.9 L250.6,236.5 L257.5,230.9 L264.5,225.8 L271.6,221.2 L278.5,217.2 L285.3,213.7 L291.8,210.8 L297.9,208.3 L306.4,205.4 L313.9,203.2 L322.4,201.2 L330.9,199.7 L338.3,198.8 L346.0,198.2 L353.7,198.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M290.8,71.6 L287.6,76.2 L284.8,80.9 L282.3,85.8 L279.9,91.5 L278.4,96.0 L277.0,101.4 L275.8,107.7 L275.3,112.5 L275.0,117.6 L275.1,123.2 L275.7,129.1 L276.7,135.3 L279.3,144.7 L283.2,154.1 L288.3,162.8 L294.2,170.6 L298.5,175.2 L302.9,179.2 L307.3,182.7 L311.6,185.7 L315.8,188.1 L321.6,191.0 L326.7,193.1 L331.3,194.7 L336.3,196.0 L342.0,197.1 L347.9,197.8 L353.7,198.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M290.8,324.4 L287.6,319.8 L284.8,315.1 L282.3,310.2 L279.9,304.5 L278.4,300.0 L277.0,294.6 L275.8,288.3 L275.3,283.5 L275.0,278.4 L275.1,272.8 L275.7,266.9 L276.7,260.7 L279.3,251.3 L283.2,241.9 L288.3,233.2 L294.2,225.4 L298.5,220.8 L302.9,216.8 L307.3,213.3 L311.6,210.3 L315.8,207.9 L321.6,205.0 L326.7,202.9 L331.3,201.3 L336.3,200.0 L342.0,198.9 L347.9,198.2 L353.7,198.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M341.8,137.2 L336.8,139.9 L332.5,143.3 L328.9,147.2 L325.8,152.1 L323.7,157.4 L322.7,162.2 L322.4,167.3 L323.0,172.7 L324.5,177.8 L326.8,182.5 L329.5,186.4 L333.5,190.5 L338.3,193.8 L343.1,196.1 L348.3,197.5 L353.7,198.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><path d="M341.8,258.8 L336.8,256.1 L332.5,252.7 L328.9,248.8 L325.8,243.9 L323.7,238.6 L322.7,233.8 L322.4,228.7 L323.0,223.3 L324.5,218.2 L326.8,213.5 L329.5,209.6 L333.5,205.5 L338.3,202.2 L343.1,199.9 L348.3,198.5 L353.7,198.0" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.45" stroke-linejoin="round" stroke-linecap="round"/><line x1="38.0" y1="198.0" x2="354.0" y2="198.0" stroke="currentColor" stroke-width="0.9" opacity="0.6" stroke-linecap="round"/><path d="M354.0,198.0 L353.8,189.7 L353.1,181.5 L352.1,173.3 L350.5,165.1 L347.5,153.1 L344.9,145.3 L342.0,137.5 L338.6,130.0 L334.9,122.6 L330.7,115.4 L326.2,108.5 L321.3,101.8 L316.1,95.4 L307.7,86.3 L298.6,77.9 L292.2,72.7 L285.5,67.8 L278.6,63.3 L271.4,59.1 L264.0,55.4 L256.5,52.0 L248.7,49.1 L240.9,46.5 L232.9,44.4 L224.8,42.6 L216.6,41.4 L208.4,40.5 L196.0,40.0 L187.7,40.2 L179.5,40.9 L171.3,41.9 L163.1,43.5 L155.1,45.4 L147.2,47.7 L135.5,52.0 L128.0,55.4 L120.6,59.1 L109.9,65.5 L103.1,70.2 L96.6,75.2 L90.3,80.6 L84.3,86.3 L75.9,95.4 L70.7,101.8 L65.8,108.5 L61.3,115.4 L57.1,122.6 L53.4,130.0 L50.0,137.5 L47.1,145.3 L44.5,153.1 L42.4,161.1 L40.6,169.2 L39.4,177.4 L38.5,185.6 L38.0,198.0 L38.2,206.3 L38.9,214.5 L39.9,222.7 L41.5,230.9 L43.4,238.9 L45.7,246.8 L50.0,258.5 L53.4,266.0 L57.1,273.4 L63.5,284.1 L68.2,290.9 L73.2,297.4 L78.6,303.7 L84.3,309.7 L93.4,318.1 L99.8,323.3 L106.5,328.2 L113.4,332.7 L120.6,336.9 L128.0,340.6 L135.5,344.0 L143.3,346.9 L151.1,349.5 L159.1,351.6 L167.2,353.4 L175.4,354.6 L183.6,355.5 L196.0,356.0 L204.3,355.8 L212.5,355.1 L220.7,354.1 L228.9,352.5 L236.9,350.6 L244.8,348.3 L256.5,344.0 L267.7,338.8 L275.0,334.8 L282.1,330.5 L288.9,325.8 L295.4,320.8 L301.7,315.4 L307.7,309.7 L316.1,300.6 L321.3,294.2 L326.2,287.5 L330.7,280.6 L334.9,273.4 L338.6,266.0 L342.0,258.5 L344.9,250.7 L347.5,242.9 L349.6,234.9 L351.4,226.8 L352.6,218.6 L353.5,210.4 L354.0,198.0" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/><text x="40.0" y="209.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">0</text><text x="92.7" y="209.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">0.2</text><text x="145.3" y="209.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">0.5</text><text x="198.0" y="209.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">1</text><text x="250.7" y="209.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">2</text><text x="303.3" y="209.0" text-anchor="start" fill="var(--muted)" style="font-size:9.5px;">5</text><text x="37.8" y="135.6" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j0.2</text><text x="37.8" y="267.4" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j0.2</text><text x="93.1" y="64.4" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j0.5</text><text x="93.1" y="338.6" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j0.5</text><text x="196.0" y="30.1" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j1</text><text x="196.0" y="372.9" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j1</text><text x="298.9" y="64.4" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j2</text><text x="298.9" y="338.6" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j2</text><text x="354.2" y="135.6" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">+j5</text><text x="354.2" y="267.4" text-anchor="middle" fill="var(--muted)" style="font-size:9.5px;">−j5</text><path d="M248.7,198.0 L248.5,193.9 L247.8,188.4 L246.5,183.0 L244.7,177.8 L242.3,172.9 L239.4,168.2 L236.9,164.9 L233.2,160.8 L230.2,158.0 L225.8,154.6 L221.1,151.7 L216.2,149.3 L211.0,147.5 L205.6,146.2 L200.1,145.5 L196.0,145.3 L190.5,145.6 L186.4,146.2 L181.0,147.5 L175.8,149.3 L172.1,151.1 L167.3,153.8 L162.9,157.1 L158.8,160.8 L156.0,163.8 L152.6,168.2 L149.7,172.9 L147.3,177.8 L145.5,183.0 L144.2,188.4 L143.5,193.9 L143.3,198.0 L143.6,203.5 L144.2,207.6 L145.5,213.0 L147.3,218.2 L149.1,221.9 L151.8,226.7 L155.1,231.1 L158.8,235.2 L161.8,238.0 L166.2,241.4 L170.9,244.3 L175.8,246.7 L181.0,248.5 L186.4,249.8 L191.9,250.5 L196.0,250.7 L201.5,250.4 L205.6,249.8 L211.0,248.5 L216.2,246.7 L221.1,244.3 L225.8,241.4 L230.2,238.0 L233.2,235.2 L236.0,232.2 L239.4,227.8 L242.3,223.1 L244.7,218.2 L246.5,213.0 L247.8,207.6 L248.5,202.1 L248.7,198.0" fill="none" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="4 3" stroke-linejoin="round" stroke-linecap="round"/><line x1="196.0" y1="198.0" x2="143.3" y2="198.0" stroke="var(--accent)" stroke-width="2.2" stroke-linecap="round"/><circle cx="143.3" cy="198.0" r="4.6" fill="var(--accent)" stroke="none" stroke-width="1.5"/><text x="139.3" y="189.0" text-anchor="middle" fill="var(--accent)" style="font-size:12px;font-weight:600;">(a)</text><path d="M334.2,198.0 L334.0,190.8 L333.4,183.6 L332.5,176.4 L331.1,169.3 L328.5,158.8 L326.2,151.9 L323.6,145.1 L320.7,138.5 L317.4,132.1 L313.8,125.8 L309.9,119.7 L303.4,111.0 L298.7,105.5 L293.7,100.3 L288.5,95.3 L283.0,90.6 L277.2,86.2 L271.3,82.1 L265.1,78.3 L258.7,74.9 L248.9,70.4 L242.1,67.8 L235.2,65.5 L228.3,63.7 L221.2,62.1 L214.0,61.0 L206.8,60.3 L196.0,59.8 L185.2,60.3 L178.0,61.0 L170.8,62.1 L163.7,63.7 L156.8,65.5 L149.9,67.8 L143.1,70.4 L136.5,73.3 L130.1,76.6 L123.8,80.2 L117.7,84.1 L111.9,88.4 L106.3,92.9 L98.3,100.3 L93.3,105.5 L88.6,111.0 L82.1,119.7 L78.2,125.8 L74.6,132.1 L71.3,138.5 L68.4,145.1 L65.8,151.9 L63.5,158.8 L60.9,169.3 L59.5,176.4 L58.6,183.6 L58.0,190.8 L57.8,198.0 L58.3,208.8 L59.0,216.0 L60.1,223.2 L61.7,230.3 L63.5,237.2 L65.8,244.1 L68.4,250.9 L71.3,257.5 L74.6,263.9 L80.1,273.3 L84.2,279.2 L88.6,285.0 L93.3,290.5 L98.3,295.7 L103.5,300.7 L109.0,305.4 L117.7,311.9 L123.8,315.8 L130.1,319.4 L136.5,322.7 L143.1,325.6 L149.9,328.2 L156.8,330.5 L167.3,333.1 L174.4,334.5 L181.6,335.4 L188.8,336.0 L196.0,336.2 L203.2,336.0 L210.4,335.4 L217.6,334.5 L224.7,333.1 L231.8,331.5 L238.7,329.4 L248.9,325.6 L258.7,321.1 L265.1,317.7 L271.3,313.9 L277.2,309.8 L283.0,305.4 L288.5,300.7 L293.7,295.7 L298.7,290.5 L303.4,285.0 L309.9,276.3 L313.8,270.2 L317.4,263.9 L320.7,257.5 L323.6,250.9 L326.2,244.1 L328.5,237.2 L331.1,226.7 L332.5,219.6 L333.4,212.4 L334.0,205.2 L334.2,198.0" fill="none" stroke="var(--hi)" stroke-width="1.3" stroke-dasharray="4 3" stroke-linejoin="round" stroke-linecap="round"/><line x1="196.0" y1="198.0" x2="298.2" y2="105.1" stroke="var(--hi)" stroke-width="2.2" stroke-linecap="round"/><circle cx="298.2" cy="105.1" r="4.6" fill="var(--hi)" stroke="none" stroke-width="1.5"/><text x="311.2" y="93.1" text-anchor="start" fill="var(--hi)" style="font-size:12px;font-weight:600;">(b)</text><path d="M243.4,198.0 L243.2,193.6 L242.6,189.3 L241.6,185.1 L240.2,180.9 L238.4,176.9 L236.3,173.1 L233.9,169.5 L231.1,166.1" fill="none" stroke="var(--hi)" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round"/><text x="255.9" y="179.2" text-anchor="start" fill="var(--hi)" style="font-size:10.5px;">42.3°</text><path d="M298.2,105.1 L303.0,110.5 L307.4,116.3 L314.4,126.8 L320.4,137.9 L323.4,144.5 L326.0,151.3 L329.8,163.4 L331.4,170.4 L332.6,177.5 L333.9,190.1 L334.2,197.3 L334.0,204.6 L332.8,217.2 L331.6,224.3 L330.1,231.4 L326.5,243.5 L323.9,250.3 L321.0,256.9 L315.1,268.1 L311.2,274.2 L307.1,280.1 L299.1,290.0 L294.2,295.2 L288.9,300.2" fill="none" stroke="var(--hi)" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M334.1,192.5 L334.1,192.7 L334.1,192.9 L334.1,193.2 L334.1,193.4 L334.1,193.6 L334.1,193.8 L334.1,194.0 L334.1,194.2 L334.1,194.4 L334.1,194.6 L334.1,194.8 L334.1,195.0 L334.1,195.3 L334.1,195.5 L334.1,195.7 L334.2,195.9 L334.2,196.1 L334.2,196.3 L334.2,196.5 L334.2,196.7 L334.2,196.9 L334.2,197.2 L334.2,197.4 L334.2,197.6 L334.2,197.8 L334.2,198.0 L334.2,198.2 L334.2,198.4 L334.2,198.6 L334.2,198.8 L334.2,199.1 L334.2,199.3 L334.2,199.5 L334.2,199.7 L334.2,199.9 L334.2,200.1 L334.1,200.3 L334.1,200.5 L334.1,200.7 L334.1,201.0 L334.1,201.2 L334.1,201.4 L334.1,201.6 L334.1,201.8 L334.1,202.0 L334.1,202.2 L334.1,202.4 L334.1,202.6 L334.1,202.9 L334.1,203.1 L334.1,203.3 L334.1,203.5 L334.0,203.7 L334.0,203.9 L334.0,204.1 L334.0,204.3 L334.0,204.5 L334.0,204.8 L334.0,205.0 L334.0,205.2 L334.0,205.4 L334.0,205.6 L333.9,205.8 L333.9,206.0 L333.9,206.2 L333.9,206.4 L333.9,206.6 L333.9,206.9 L333.9,207.1 L333.9,207.3 L333.8,207.5 L333.8,207.7 L333.8,207.9 L333.8,208.1 L333.8,208.3 L333.8,208.5 L333.7,208.8 L333.7,209.0 L333.7,209.2 L333.7,209.4" fill="none" stroke="var(--hi)" stroke-width="1.3" marker-end="url(#ah)" stroke-linejoin="round" stroke-linecap="round"/><circle cx="288.9" cy="300.2" r="4.6" fill="none" stroke="var(--hi)" stroke-width="2.0"/><text x="297.9" y="313.2" text-anchor="start" fill="var(--hi)" style="font-size:11.5px;">z(λ/8)</text><line x1="196.0" y1="198.0" x2="93.8" y2="290.9" stroke="var(--hi)" stroke-width="1.0" stroke-dasharray="2 3" stroke-linecap="round"/><rect x="89.8" y="286.9" width="8.0" height="8.0" rx="0" fill="var(--hi)" stroke="none" stroke-width="1.5"/><text x="85.8" y="305.9" text-anchor="end" fill="var(--hi)" style="font-size:11.5px;">y(0)</text><text x="408.0" y="38.0" text-anchor="start" fill="currentColor" style="font-size:11.2px;font-weight:600;">Z₀ = 60 Ω; series load R = 30 Ω,</text><text x="408.0" y="56.0" text-anchor="start" fill="currentColor" style="font-size:11.2px;font-weight:600;">L = 1 μH, C = 100 pF</text><text x="408.0" y="83.0" text-anchor="start" fill="var(--accent)" style="font-size:11.2px;font-weight:600;">(a)  ω = 10⁸ rad/s</text><text x="408.0" y="101.0" text-anchor="start" fill="currentColor" style="font-size:11.2px;">z(0) = 0.5</text><text x="408.0" y="119.0" text-anchor="start" fill="currentColor" style="font-size:11.2px;">Γ(0) = −0.333   (|Γ| = 0.333, angle 180°)</text><text x="408.0" y="146.0" text-anchor="start" fill="var(--hi)" style="font-size:11.2px;font-weight:600;">(b)  ω = 2 × 10⁸ rad/s</text><text x="408.0" y="164.0" text-anchor="start" fill="currentColor" style="font-size:11.2px;">z(0) = 0.5 + j2.5</text><text x="408.0" y="182.0" text-anchor="start" fill="currentColor" style="font-size:11.2px;">Γ(0) = 0.647 + j0.588</text><text x="408.0" y="200.0" text-anchor="start" fill="currentColor" style="font-size:11.2px;">       = 0.874 ∠ 42.3°</text><text x="408.0" y="218.0" text-anchor="start" fill="currentColor" style="font-size:11.2px;">y(0) = 0.077 − j0.385   (opposite point)</text><text x="408.0" y="245.0" text-anchor="start" fill="currentColor" style="font-size:11.2px;">a quarter turn clockwise, d = λ/8:</text><text x="408.0" y="263.0" text-anchor="start" fill="currentColor" style="font-size:11.2px;">Γ(λ/8) = 0.874 ∠ −47.7°</text><text x="408.0" y="281.0" text-anchor="start" fill="currentColor" style="font-size:11.2px;">z(λ/8) = 0.4 − j2.2</text><line x1="408.0" y1="305.0" x2="436.0" y2="305.0" stroke="var(--hi)" stroke-width="1.3" stroke-dasharray="4 3" stroke-linecap="round"/><text x="442.0" y="309.0" text-anchor="start" fill="currentColor" style="font-size:11.2px;">circles of constant |Γ|</text></svg><figcaption>The Lecture 34 slide example on the Smith chart (slide 8 of the deck is a blank chart for it). At ω = 10⁸ rad/s the series RLC load is at resonance, purely resistive, and sits on the horizontal axis at z = 0.5, Γ = −1/3. At 2 × 10⁸ rad/s it is strongly inductive, z = 0.5 + j2.5, near the rim in the upper half. The rest follows the deck's five steps for case (b): the |Γ| circle, a clockwise quarter turn for d = λ/8, and the admittance at the diametrically opposite point.</figcaption></figure>

## 7. The Smith chart: one map, five steps (slides 9–10)

The deck's two summary slides restate the definitions and add the chart.

> [!key] What the Smith chart is (slide 9)
> The Smith chart is a bilinear transformation of the half plane $z(d)$ with $r\ge0$ onto the unit circle $\lvert\Gamma\rvert\le1$:
> $$
> \Gamma(d) = \frac{z(d)-1}{z(d)+1},\qquad z(d) = \frac{1+\Gamma(d)}{1-\Gamma(d)} .
> $$

Every passive impedance ($r\ge0$) lands on or inside the unit circle of the $\Gamma$ plane. The chart is that disk with the curves $r = \text{const}$ and $x = \text{const}$ drawn on it, so a point can be read either as a $\Gamma$ (distance and angle from the centre) or as a $z$ (which $r$ circle, which $x$ arc). The grid itself is described on the [[concepts/smith-chart|Smith chart]] page; reading it was practised on [[4-transmission-lines/32-input-impedance-and-microwave-resonators#3-exercise-reading-the-smith-chart-slide-6|slide 6 of Lecture 32]].

> [!recipe] Work with the Smith chart (slide 10)
> 1. Calculate $z(0)$ and find it on the chart using $r$ and $x$.
> 2. Find $\Gamma(0)$ as the distance and angle from the origin.
> 3. Move clockwise along the circle of radius $\lvert\Gamma(0)\rvert$ to obtain $\Gamma(d)$.
> 4. Read off $z(d)$ by looking at the grid location $(r, x)$.
> 5. If needed, find $y(d)$ on the same circle, 180° away.

**The five steps on case (b) of the example** (this site's continuation; the slides stop at $\Gamma_L$). Take $d = \lambda/8$, the open circle in the figure:

1. $z(0) = 0.5+j2.5$: on the $r = 0.5$ circle, at the $x = 2.5$ arc, in the upper half.
2. $\Gamma(0) = 0.874\angle42.3^\circ$.
3. The turn is $2\beta d = 4\pi d/\lambda = 90^\circ$ clockwise: $\Gamma(\lambda/8) = 0.874\angle{-47.7^\circ}$.
4. Read $z(\lambda/8) = 0.4-j2.2$, so $Z(\lambda/8) = 60\,(0.4-j2.2) = 24-j132\ \Omega$. An eighth of a wavelength from this inductive load the line looks capacitive.
5. The opposite point of the circle is $y(\lambda/8) = 1/(0.4-j2.2) = 0.08+j0.44$.

By formula, step 4 is $z = \dfrac{1+\Gamma}{1-\Gamma}$ with $\Gamma = -j\,\Gamma(0) = 0.588-j0.647$.

## 8. Summary (slides 9–10)

- Line impedance: $Z(d)\equiv\dfrac{\tilde V(d)}{\tilde I(d)} = Z_0\,\dfrac{1+\Gamma_Le^{-2j\beta d}}{1-\Gamma_Le^{-2j\beta d}}$. Total voltage over total current; $Z_0$ is the ratio for the forward wave alone.
- Generalized reflection coefficient: $\Gamma(d)\equiv\dfrac{\tilde V^-(d)}{\tilde V^+(d)} = \dfrac{V^-e^{-j\beta d}}{V^+e^{j\beta d}} = \Gamma_Le^{-2j\beta d}$, with $\Gamma_L = \dfrac{Z_L-Z_0}{Z_L+Z_0}$. Constant magnitude, clockwise toward the generator, a full turn per $\lambda/2$.
- Normalized: $z = Z/Z_0 = \dfrac{1+\Gamma}{1-\Gamma}$, $y = \dfrac1z = \dfrac{1-\Gamma}{1+\Gamma}$, $\Gamma = \dfrac{z-1}{z+1}$.
- The Smith chart is this map drawn on the unit disk; work on it in five steps: $z(0)$, $\Gamma(0)$, rotate, read $z(d)$, opposite point for $y(d)$.
- The deck's example: a series RLC load on 60 Ω has $\Gamma_L = -\tfrac13$ at $\omega = 10^8$ rad/s and $0.874\angle42.3^\circ$ at $2\times10^8$ rad/s.
- At the input, $\tilde V(\ell) = \tilde F\,Z(\ell)/(Z(\ell)+Z_g)$ fixes $V^+$, and with it every voltage and current on the line.

Concept pages: [[concepts/line-impedance-and-reflection-coefficient]] · [[concepts/smith-chart]] · [[concepts/quarter-wave-transformer]] · [[concepts/stub-input-impedance]].

> [!exam] On exams
> In Fall 2026 this lecture came after Midterm 3, so it is material for the final exam. The student's own note about the final (`examreview.txt` in the course folder) reads: "6 of 9 final exam questions will be smith chart related (Complex impedence)" and "Other 3 will be exam 1, exam 2, exam 3 problems." The conversions of this lecture ($Z_L\to z\to\Gamma$, the rotation $\Gamma(d) = \Gamma_Le^{-2j\beta d}$, and back to $z$ or $y$) are what every Smith-chart question is made of. On the past Exam 3 papers on hand the topic appears once, as a multiple-choice item on how $\Gamma(d)$ varies along the line (SP18 Exam 3 #1(vi)); its twin is [[exams/e3-steady-state-lines#s5-the-reflection-coefficient-along-the-line|S5]].

## 9. Recipe and traps (this site's)

> [!recipe] A source, a line of any length, a load: everything by formula
> 1. $\Gamma_L = (Z_L-Z_0)/(Z_L+Z_0)$, in polar form.
> 2. Electrical length: $2\beta\ell = 4\pi\ell/\lambda$ (720° per wavelength). $\Gamma(\ell) = \Gamma_Le^{-2j\beta\ell}$: same magnitude, angle reduced by $2\beta\ell$.
> 3. $Z(\ell) = Z_0\,(1+\Gamma(\ell))/(1-\Gamma(\ell))$.
> 4. $\tilde V(\ell) = \tilde F\,Z(\ell)/(Z(\ell)+Z_g)$, then $V^+ = \tilde V(\ell)\big/\big[e^{j\beta\ell}(1+\Gamma(\ell))\big]$.
> 5. Anywhere: $\tilde V(d) = V^+e^{j\beta d}(1+\Gamma(d))$, $\tilde I(d) = (V^+/Z_0)e^{j\beta d}(1-\Gamma(d))$; at the load $\tilde V_L = V^+(1+\Gamma_L)$.
> 6. Power to the load: $\tfrac12\text{Re}\{\tilde V_L\tilde I_L^*\}$, equal to the power into the line, $\tfrac12\text{Re}\{\tilde V(\ell)\tilde I(\ell)^*\}$.

> [!trap] Line impedance and Γ(d)
> - $Z(d)$ is not $Z_0$. $Z_0$ belongs to one travelling wave; $Z(d)$ to the sum of two. They agree only on a matched line.
> - The exponent is $2\beta d$, not $\beta d$: the forward wave loses the phase $\beta d$ going to the load and the backward wave loses it again coming back.
> - Toward the generator is **clockwise**, a decreasing angle. Toward the load is counter-clockwise.
> - Normalize before using the chart or the formulas for $z$ and $y$: $z = Z/Z_0$, and multiply by $Z_0$ at the end.
> - $\lvert\Gamma\rvert$ is constant along the line; $Z(d)$ is not.
> - $y = 1/z$ is a complex division. On the chart it is the opposite point, with no arithmetic.

## Beyond the slides (course notes)

Prof. Kudeki's notes for this lecture ("Line impedance, generalized reflection coefficient, Smith Chart") make the same definitions in the same order. What they add to the deck:

**Why $\lvert\Gamma\rvert\le1$.** With $Z = R+jX$ and real $Z_0$,

$$
\lvert\Gamma\rvert = \frac{\lvert Z-Z_0\rvert}{\lvert Z+Z_0\rvert} = \frac{\sqrt{(R-Z_0)^2+X^2}}{\sqrt{(R+Z_0)^2+X^2}}\le1\quad\text{whenever}\quad R\ge0 .
$$

Since $\lvert\Gamma(d)\rvert = \lvert\Gamma_L\rvert$, the whole line stays on or inside the unit circle.

**The grid lines are circles.** Write $\Gamma = \Gamma_r+j\Gamma_i$ and $z = r+jx$. From $\Gamma = (z-1)/(z+1)$,

$$
\Gamma_r = \frac{r^2+x^2-1}{(r+1)^2+x^2},\qquad \Gamma_i = \frac{2x}{(r+1)^2+x^2},
$$

and by substitution

$$
\Big(\Gamma_r-\frac{r}{r+1}\Big)^2+\Gamma_i^2 = \Big(\frac{1}{r+1}\Big)^2,\qquad (\Gamma_r-1)^2+\Big(\Gamma_i-\frac1x\Big)^2 = \Big(\frac1x\Big)^2 .
$$

The first is a circle for each $r$, the second a circle for each $x$: a bilinear map sends straight lines to circles. These are the circles and arcs of the chart ([[concepts/smith-chart|Smith chart]]).

> [!example] Notes' Example 1 — an inductive load, an eighth of a wavelength away
> A line with $Z_0 = 50\ \Omega$ is terminated by $Z_L = 50+j100\ \Omega$. Find $Z_{in} = Z(\ell)$ at $d = \ell = \lambda/8$, and the normalized input admittance $y(\ell)$.
> - $z(0) = (50+j100)/50 = 1+j2$. Enter it on the chart: $\Gamma(0) = \dfrac{j2}{2+j2} = 0.707\angle45^\circ$.
> - Rotate clockwise by $\lambda/8$, a quarter circle: $\Gamma(\ell) = 0.707\angle{-45^\circ}$, where the grid reads $z(\ell) = 1-j2$.
> - Right across from it, $y(\ell) = 0.2+j0.4$.
> - $Z_{in} = Z_0z(\ell) = 50(1-j2) = 50-j100\ \Omega$.

<figure class="ece-fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 650 300" width="650" height="300" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:14px"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><line x1="556.0" y1="162.7" x2="42.0" y2="162.7" stroke="currentColor" stroke-width="1.3" marker-end="url(#ah)" stroke-linecap="round"/><text x="36.0" y="166.7" text-anchor="end" fill="currentColor" style="font-size:13px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">d</text><line x1="556.0" y1="232.0" x2="556.0" y2="22.0" stroke="currentColor" stroke-width="1.3" marker-end="url(#ah)" stroke-linecap="round"/><text x="562.0" y="24.0" text-anchor="start" fill="currentColor" style="font-size:12px;">r, x</text><line x1="556.0" y1="159.7" x2="556.0" y2="165.7" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="556.0" y="248.0" text-anchor="middle" fill="var(--muted)" style="font-size:10.5px;">0 (load)</text><line x1="473.0" y1="159.7" x2="473.0" y2="165.7" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="473.0" y="248.0" text-anchor="middle" fill="var(--muted)" style="font-size:10.5px;">λ/8</text><line x1="390.0" y1="159.7" x2="390.0" y2="165.7" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="390.0" y="248.0" text-anchor="middle" fill="var(--muted)" style="font-size:10.5px;">λ/4</text><line x1="307.0" y1="159.7" x2="307.0" y2="165.7" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="307.0" y="248.0" text-anchor="middle" fill="var(--muted)" style="font-size:10.5px;">3λ/8</text><line x1="224.0" y1="159.7" x2="224.0" y2="165.7" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="224.0" y="248.0" text-anchor="middle" fill="var(--muted)" style="font-size:10.5px;">λ/2</text><line x1="141.0" y1="159.7" x2="141.0" y2="165.7" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="141.0" y="248.0" text-anchor="middle" fill="var(--muted)" style="font-size:10.5px;">5λ/8</text><line x1="58.0" y1="159.7" x2="58.0" y2="165.7" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><text x="58.0" y="248.0" text-anchor="middle" fill="var(--muted)" style="font-size:10.5px;">3λ/4</text><line x1="553.0" y1="202.3" x2="559.0" y2="202.3" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><text x="564.0" y="206.3" text-anchor="start" fill="var(--muted)" style="font-size:10px;">−2</text><line x1="553.0" y1="123.1" x2="559.0" y2="123.1" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><text x="564.0" y="127.1" text-anchor="start" fill="var(--muted)" style="font-size:10px;">2</text><line x1="553.0" y1="83.5" x2="559.0" y2="83.5" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><text x="564.0" y="87.5" text-anchor="start" fill="var(--muted)" style="font-size:10px;">4</text><line x1="553.0" y1="43.9" x2="559.0" y2="43.9" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><text x="564.0" y="47.9" text-anchor="start" fill="var(--muted)" style="font-size:10px;">6</text><line x1="58.0" y1="142.9" x2="556.0" y2="142.9" stroke="var(--muted)" stroke-width="0.7" stroke-dasharray="2 4" stroke-linecap="round"/><text x="54.0" y="146.9" text-anchor="end" fill="var(--muted)" style="font-size:10px;">1</text><path d="M556.0,142.9 L550.7,138.2 L546.0,132.7 L541.7,125.9 L537.7,117.8 L534.1,108.3 L530.8,97.7 L519.8,56.2 L517.2,49.7 L515.8,47.9 L514.5,47.3 L513.5,47.6 L512.2,49.1 L509.5,55.2 L496.9,102.1 L492.6,114.6 L488.3,124.1 L483.0,132.7 L476.7,139.9 L469.3,145.4 L460.7,149.6 L454.1,151.9 L446.8,153.7 L428.5,156.4 L403.6,158.2 L370.4,159.2 L326.3,159.2 L289.7,158.0 L264.2,155.9 L254.2,154.5 L245.6,152.6 L234.3,148.8 L229.3,146.3 L225.0,143.6 L221.0,140.5 L217.4,136.8 L214.0,132.7 L211.1,128.2 L205.7,117.8 L201.1,105.3 L197.4,93.0 L190.1,64.2 L187.1,54.2 L184.8,49.1 L183.5,47.6 L182.5,47.3 L181.2,47.9 L179.8,49.7 L177.2,56.2 L166.2,97.7 L163.2,107.3 L159.9,116.2 L156.3,124.1 L152.6,130.3 L148.6,135.7 L144.0,140.5 L138.3,144.7 L131.7,148.4 L124.1,151.3 L115.1,153.6 L104.5,155.5 L91.9,156.9 L58.0,158.7" fill="none" stroke="var(--accent)" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><path d="M556.0,123.1 L540.7,110.7 L535.4,107.4 L533.1,106.7 L530.8,107.0 L528.8,108.2 L526.8,110.6 L523.5,118.1 L520.1,130.9 L510.5,186.2 L506.9,202.8 L504.5,210.0 L502.2,214.8 L499.6,217.7 L496.9,218.7 L493.9,218.2 L490.3,216.1 L472.0,201.6 L459.4,193.4 L445.4,186.6 L429.5,180.7 L412.2,175.8 L391.7,171.0 L319.9,157.4 L296.0,152.4 L275.1,147.0 L257.9,141.3 L245.2,136.0 L234.0,129.9 L223.3,122.6 L207.1,109.5 L203.7,107.5 L201.1,106.7 L198.4,107.1 L195.8,109.2 L193.5,113.0 L191.1,119.2 L189.1,126.5 L186.8,137.5 L179.2,182.5 L175.5,200.3 L173.5,207.3 L171.2,213.0 L168.9,216.6 L166.6,218.3 L163.6,218.6 L159.6,217.0 L155.3,213.9 L142.7,203.6 L135.4,198.3 L125.7,192.5 L115.4,187.5 L103.8,182.9 L90.9,178.7 L75.9,174.7 L58.0,170.6" fill="none" stroke="var(--hi)" stroke-width="2.0" stroke-dasharray="6 4" stroke-linejoin="round" stroke-linecap="round"/><circle cx="514.5" cy="47.3" r="3.6" fill="var(--accent)" stroke="none" stroke-width="1.5"/><text x="507.5" y="39.3" text-anchor="end" fill="var(--accent)" style="font-size:10.5px;">r max = 5.83</text><circle cx="348.5" cy="159.3" r="3.6" fill="var(--accent)" stroke="none" stroke-width="1.5"/><text x="341.5" y="175.3" text-anchor="end" fill="var(--accent)" style="font-size:10.5px;">r min = 0.17</text><circle cx="556.0" cy="123.1" r="3.6" fill="var(--hi)" stroke="none" stroke-width="1.5"/><circle cx="556.0" cy="142.9" r="3.6" fill="var(--accent)" stroke="none" stroke-width="1.5"/><circle cx="473.0" cy="202.3" r="3.6" fill="var(--hi)" stroke="none" stroke-width="1.5"/><circle cx="473.0" cy="142.9" r="3.6" fill="var(--accent)" stroke="none" stroke-width="1.5"/><text x="580.0" y="127.1" text-anchor="start" fill="var(--hi)" style="font-size:10.5px;">x(0) = 2</text><text x="580.0" y="146.9" text-anchor="start" fill="var(--accent)" style="font-size:10.5px;">r(0) = 1</text><text x="467.0" y="134.9" text-anchor="end" fill="var(--accent)" style="font-size:10.5px;">r(λ/8) = 1</text><text x="465.0" y="217.3" text-anchor="end" fill="var(--hi)" style="font-size:10.5px;">x(λ/8) = −2</text><line x1="120.0" y1="284.0" x2="150.0" y2="284.0" stroke="var(--accent)" stroke-width="2.2" stroke-linecap="round"/><text x="156.0" y="288.0" text-anchor="start" fill="currentColor" style="font-size:11.5px;">r(d) = Re z(d)</text><line x1="330.0" y1="284.0" x2="360.0" y2="284.0" stroke="var(--hi)" stroke-width="2.0" stroke-dasharray="6 4" stroke-linecap="round"/><text x="366.0" y="288.0" text-anchor="start" fill="currentColor" style="font-size:11.5px;">x(d) = Im z(d)</text></svg><figcaption>Normalized line impedance z(d) = r + jx along a line whose load is z(0) = 1 + j2 (the course notes' Lecture 34 example, |Γ| = 0.707), from z(d) = (1 + Γ(d))/(1 − Γ(d)) with Γ(d) = Γ(0)e<sup>−j2βd</sup>. The load is on the right and d grows to the left, as on the slides. The pattern repeats every λ/2. Where Γ(d) is real the line impedance is purely resistive: largest, (1 + |Γ|)/(1 − |Γ|) = 5.83, at d = λ/16, and smallest, 0.17, a quarter wavelength further.</figcaption></figure>

> [!example] A driven line, solved for V⁺ (this site's)
> Slide 3 says the divider at the input lets you solve for $V^+$. One case carried through: $\tilde F = 10\angle0^\circ$ V, $Z_g = 50\ \Omega$, $Z_0 = 50\ \Omega$, $\ell = \lambda/8$, $Z_L = 100\ \Omega$.
> 1. $\Gamma_L = (100-50)/(100+50) = \tfrac13$.
> 2. $2\beta\ell = 90^\circ$, so $\Gamma(\ell) = \tfrac13e^{-j90^\circ} = -j/3$.
> 3. $Z(\ell) = 50\,\dfrac{1-j/3}{1+j/3} = 50\,\dfrac{(3-j)^2}{10} = 40-j30\ \Omega$.
> 4. $\tilde V(\ell) = 10\,\dfrac{40-j30}{90-j30} = 5-j1.67$ V.
> 5. $V^+ = \dfrac{\tilde V(\ell)}{e^{j45^\circ}(1-j/3)} = 5\angle{-45^\circ}$ V. (With $Z_g = Z_0$ the generator launches $\tilde F/2$, which then travels $\lambda/8$ to the load.)
> 6. $\tilde V_L = V^+(1+\Gamma_L) = \tfrac43(5\angle{-45^\circ}) = 6.67\angle{-45^\circ}$ V, so $V(0,t) = 6.67\cos(\omega t-45^\circ)$ V, and $\langle P_L\rangle = \lvert\tilde V_L\rvert^2/2R_L = 0.222$ W.
>
> Check: the power into the line, $\tfrac12\text{Re}\{\tilde V(\ell)\tilde I(\ell)^*\}$ with $\tilde I(\ell) = \tilde V(\ell)/Z(\ell)$, is also 0.222 W.

The notes close by pointing to the course's Smith-chart tool, which marks $z(d)$ and, across from it, $y(d)$ on the constant-$\lvert\Gamma_L\rvert$ circle. It also prints the real value $z(d_{\max})$, the VSWR, which is the subject of [[4-transmission-lines/36-standing-waves-and-vswr|Lecture 36]].

> [!tip] Practice this lecture
> [[practice/34-line-impedance-and-reflection-coefficient|8 practice problems]] — 4 easy, 2 medium, 2 hard — each with a folded hint and a worked solution. Start with [[practice/34-line-impedance-and-reflection-coefficient#341-five-loads|34.1 Five loads]]; the [[practice/index|practice hub]] has the whole bank by difficulty and by topic.

### Sources for this page
Slides "Lecture 34 — Line Impedance; Generalized Reflection Coefficient" (Shao, after Goddard and Cunningham; `Lect34-Line termination.pdf`, 10 slides; annotated copy of Nov 13 with ink on slides 2–6; slide 7's example carries no ink and slide 8 is a blank Smith chart): §§1–8 follow the deck slide by slide; the example is solved here. Kudeki notes, Lecture 34 (8 pages), for the last section: the bound on $\lvert\Gamma\rvert$, the grid circles, Example 1, the closing remark. This site's own: the three checks in §2, the reading of slide 4's sketch, the five steps carried out on case (b), the power remark, the recipe and traps, the driven-line example, the figures. Recomputed in `tools/build15/checks/slides31_34.py` (the driven line also with the time-domain line simulator).
