---
title: "Lecture 33 — Half-wave and quarter-wave transformers"
description: "Two line lengths that need no general formula. A half-wave line repeats its load, Z_in = Z_L, and inverts the signs of V and I. A quarter-wave line gives Z_in Z_L = Z₀² and forces the load current −jV_in/Z₀ whatever the load is. The deck's two challenge questions and three examples, worked from the ink."
tags: [lecture, transmission-lines]
lecture: 33
aliases: ["Half and quarter wave transformers", "Lect33 Half Quarter Wave Transformers", "TL circuits with half- and quarter-wave transformers"]
---

*Lecture 33 · slides "Lecture 33 — Half-wave and quarter-wave transformers" (`Lect33-Half_Quarter Wave Transformers.pdf`, 15 slides; annotated copy of Nov 13) · prev: [[4-transmission-lines/32-input-impedance-and-microwave-resonators|Lecture 32]] · next: [[4-transmission-lines/34-line-termination|Lecture 34]] · worked twin: [[exams/e3-steady-state-lines#s2-a-quarter-wave-section-between-source-and-load|A quarter-wave section between source and load]] · practice: [[practice/33-half-and-quarter-wave-transformers|8 problems]]*

*After Midterm 3 (November 16), which stopped at multi-line circuits: final-exam material.*

> [!abstract] In one breath
> Replace the short or open of Lecture 32 by any load $Z_L$ and make the line exactly $\lambda/2$ or $\lambda/4$ long at the drive frequency. Then $e^{\pm j\beta\ell}$ is $-1$ or $\pm j$, and the phasor waves give two short rules. Half wave: $\tilde V_{in} = -\tilde V_L$ and $\tilde I_{in} = -\tilde I_L$, so $Z_{in} = Z_L$. Quarter wave: $\tilde I_L = -j\tilde V_{in}/Z_0$ and $\tilde V_L = -j\tilde I_{in}Z_0$, so $Z_{in}Z_L = Z_0^2$, and the load current is set by the input voltage alone (current forcing). The title slide's ink states the plan: for $\ell = \lambda/2$, and then the same for $\ell = \lambda/4$, compare $Z_{in}$ with $Z_L$, $\tilde V_{in}$ with the load's voltage and current, and $\tilde I_{in}$ with $\tilde I_L$. (The second item of that ink reads "$V_{in}$ vs $I_L$?"; whether $V_L$ was meant is not clear, and the slides go on to give both relations.)

## 1. Half-wave transformers (slides 2–3)

**The statement (slide 2).** Given a fixed drive frequency $\omega$, there is a length of line $\ell = \lambda/2$ such that

$$
\tilde I_L = -\tilde I_{in},\qquad \tilde V_L = -\tilde V_{in} .
$$

The slide's note: current and voltage both invert their algebraic signs. The circuit is the usual one, a generator $F = V_g$ with $Z_g$ at $d = \lambda/2$ and the load $Z_L$ at $d = 0$, with the phasors of [[4-transmission-lines/31-periodic-oscillations-in-lossless-tl-circuits#1-lines-in-co-sinusoidal-steady-state-slides-23|Lecture 31]]:

$$
\tilde V(d) = V^+e^{j\beta d}+V^-e^{-j\beta d},\qquad \tilde I(d) = \frac{V^+e^{j\beta d}-V^-e^{-j\beta d}}{Z_0} .
$$

**The proof (slide 3).** At the load, $d = 0$ (ink):

$$
\tilde V_L = \tilde V(0) = V^++V^-,\qquad \tilde I_L = \tilde I(0) = \frac{V^+-V^-}{Z_0} .
$$

At the input, $d = \lambda/2$ with $\beta = 2\pi/\lambda$, both exponentials are $e^{\pm j\beta\lambda/2} = e^{\pm j\pi} = -1$:

$$
\begin{aligned}
\tilde V_{in} &= \tilde V(\lambda/2) = -V^+-V^- = -\tilde V(0) = -\tilde V_L,\\[4pt]
\tilde I_{in} &= \frac{V^+e^{j\beta d}-V^-e^{-j\beta d}}{Z_0}\bigg|_{d = \lambda/2} = \frac{-V^++V^-}{Z_0} = -\tilde I(0) = -\tilde I_L .
\end{aligned}
$$

> [!key] Half-wave transformer
> $$
> \tilde V_{in} = -\tilde V_L\qquad\text{and}\qquad \tilde I_{in} = -\tilde I_L .
> $$

The ink's sketch beside the proof is half a cycle of a sinusoid drawn along the line: half a wavelength away, a sinusoid has the opposite sign.

## 2. Challenge question: the input impedance of a half-wave transformer (slide 4)

What is the input impedance of a half-wave transformer?

(a) $Z_{in} = Z_0$  (b) $Z_{in} = Z_0+Z_L$  (c) $Z_{in} = 1/(1/Z_0+1/Z_L)$  (d) $Z_{in} = Z_L$  (e) $Z_{in} = Z_0^2/Z_L$

**Answer (d)** (circled in ink). Divide the two results of §1:

$$
Z_{in} = \frac{\tilde V_{in}}{\tilde I_{in}} = \frac{-\tilde V_L}{-\tilde I_L} = Z_L .
$$

> [!key] Half-wave transformer: the load is repeated
> $$
> Z_{in} = Z_L .
> $$
> $Z_0$ does not appear: any half-wave line shows its load at its input.

The ink adds the Smith-chart view. Going from $z_L$ to $z_{in}$ is a rotation toward the generator ("R.T.G."), and for $\lambda/2$ the rotation is a full circle, so $z_{in}$ lands on $z_L$.

## 3. Quarter-wave transformers (slides 5–6)

**The statement (slide 5).** Given a fixed drive frequency $\omega$, there is a length of line $\ell = \lambda/4$ such that

$$
\tilde I_L = -j\,\frac{\tilde V_{in}}{Z_0},\qquad \tilde V_L = -j\,\tilde I_{in}Z_0 .
$$

The slide's note: the current through the load does not depend on $Z_L$ (**current forcing**). The ink puts it as $\tilde I_L\propto\tilde V_{in}$.

**The proof (slide 6).** At $d = \lambda/4$ the exponentials are $e^{\pm j\beta\lambda/4} = e^{\pm j\pi/2} = \pm j$. With $\tilde V(0) = V^++V^-$ and $\tilde I(0) = (V^+-V^-)/Z_0$ as before:

$$
\begin{aligned}
\tilde V_{in} &= jV^+-jV^- = j(V^+-V^-) = j\tilde I_LZ_0 &&\Longrightarrow\quad \tilde I_L = -j\,\tilde V_{in}/Z_0,\\[4pt]
\tilde I_{in} &= \frac{jV^+-(-jV^-)}{Z_0} = \frac{j(V^++V^-)}{Z_0} = j\,\frac{\tilde V_L}{Z_0} &&\Longrightarrow\quad \tilde V_L = -j\,\tilde I_{in}Z_0 .
\end{aligned}
$$

The ink labels the first result the "current forcing equation" and writes out the middle step of the second, $j(V^++V^-)/Z_0$ with $V^++V^- = \tilde V_L$.

> [!key] Quarter-wave transformer
> $$
> \tilde I_L = -j\,\frac{\tilde V_{in}}{Z_0}\quad(\text{current forcing}),\qquad \tilde V_L = -j\,\tilde I_{in}Z_0 .
> $$
> The factor $j$ swaps the roles of sum and difference: the input **voltage** fixes the load **current**, and the input **current** fixes the load **voltage**.

## 4. Challenge question: the input impedance of a quarter-wave transformer (slide 7)

What is the input impedance of a quarter-wave transformer? The same five choices.

**Answer (e)** (circled in ink). Divide the two results of §3 at the load:

$$
Z_L = \frac{\tilde V_L}{\tilde I_L} = \frac{-j\,\tilde I_{in}Z_0}{-j\,\tilde V_{in}/Z_0} = \frac{Z_0^2}{Z_{in}} .
$$

> [!key] Quarter-wave transformer: the load is inverted
> $$
> Z_{in}Z_L = Z_0^2,\qquad z_{in}z_L = 1\quad\text{with}\quad z = \frac{Z(d)}{Z_0} .
> $$

The ink ties the normalized form to [[4-transmission-lines/32-input-impedance-and-microwave-resonators#5-yd-is-zd-shifted-by-λ4-slides-1011|Lecture 32]]: a distance of $\lambda/4$ turns $z$ into $y$, $z(d\pm\lambda/4) = y(d)$, so $z_{in} = y_L = 1/z_L$.

## 5. A half-wave transformer as two quarter-wave transformers (slide 8)

Cut the half-wave line in the middle, at $d = \lambda/4$. Seen from the input at $d = \lambda/2$, the first quarter wave gives, at the mid-point,

$$
\tilde I_{\text{mid}} = -j\,\tilde V_{in}/Z_0,\qquad \tilde V_{\text{mid}} = -j\,\tilde I_{in}Z_0
$$

(the slide labels these $I_L$ and $V_L$, the "load" of the first section). They are the input of the second quarter wave, whose load values the slide writes with primes:

$$
\tilde I_L' = -j\,\frac{\tilde V_{\text{mid}}}{Z_0} = \frac{-j\,(-j\,\tilde I_{in}Z_0)}{Z_0} = -\tilde I_{in},\qquad
\tilde V_L' = -j\,\tilde I_{\text{mid}}Z_0 = -j\,(-j\,\tilde V_{in}/Z_0)Z_0 = -\tilde V_{in} .
$$

The first of these is the ink's line, $-j(-j\tilde I_{in}Z_0)/Z_0$. Two quarter-wave rules in a row give the half-wave rule: two inversions of the impedance repeat it, and $(-j)^2 = -1$ is the sign change.

<figure class="ece-fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 210" width="660" height="210" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:14px"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><line x1="60.0" y1="40.0" x2="230.0" y2="40.0" stroke="var(--accent)" stroke-width="3.2" stroke-linecap="round"/><line x1="60.0" y1="96.0" x2="230.0" y2="96.0" stroke="var(--accent)" stroke-width="3.2" stroke-linecap="round"/><text x="145.0" y="72.0" text-anchor="middle" fill="currentColor" style="font-size:12.5px;">Z₀</text><line x1="230.0" y1="40.0" x2="248.0" y2="40.0" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/><line x1="230.0" y1="96.0" x2="248.0" y2="96.0" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/><rect x="241.0" y="50.0" width="14.0" height="36.0" rx="0" fill="none" stroke="currentColor" stroke-width="1.4"/><text x="264.0" y="72.0" text-anchor="start" fill="currentColor" style="font-size:12.5px;">Z<tspan baseline-shift="sub" style="font-size:9px">L</tspan></text><line x1="60.0" y1="116.0" x2="230.0" y2="116.0" stroke="currentColor" stroke-width="0.9" marker-end="url(#ahs)" stroke-linecap="round"/><line x1="230.0" y1="116.0" x2="60.0" y2="116.0" stroke="currentColor" stroke-width="0.9" marker-end="url(#ahs)" stroke-linecap="round"/><text x="145.0" y="132.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">ℓ = λ/2</text><circle cx="60.0" cy="40.0" r="3.0" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="60.0" cy="96.0" r="3.0" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><text x="52.0" y="72.0" text-anchor="end" fill="var(--muted)" style="font-size:11px;">in</text><text x="160.0" y="158.0" text-anchor="middle" fill="currentColor" style="font-size:12.5px;">Z<tspan baseline-shift="sub" style="font-size:9px">in</tspan> = Z<tspan baseline-shift="sub" style="font-size:9px">L</tspan></text><text x="160.0" y="175.0" text-anchor="middle" fill="currentColor" style="font-size:12.5px;">V<tspan baseline-shift="sub" style="font-size:9px">in</tspan> = −V<tspan baseline-shift="sub" style="font-size:9px">L</tspan></text><text x="160.0" y="192.0" text-anchor="middle" fill="currentColor" style="font-size:12.5px;">I<tspan baseline-shift="sub" style="font-size:9px">in</tspan> = −I<tspan baseline-shift="sub" style="font-size:9px">L</tspan></text><line x1="390.0" y1="40.0" x2="560.0" y2="40.0" stroke="var(--accent)" stroke-width="3.2" stroke-linecap="round"/><line x1="390.0" y1="96.0" x2="560.0" y2="96.0" stroke="var(--accent)" stroke-width="3.2" stroke-linecap="round"/><text x="475.0" y="72.0" text-anchor="middle" fill="currentColor" style="font-size:12.5px;">Z₀</text><line x1="560.0" y1="40.0" x2="578.0" y2="40.0" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/><line x1="560.0" y1="96.0" x2="578.0" y2="96.0" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/><rect x="571.0" y="50.0" width="14.0" height="36.0" rx="0" fill="none" stroke="currentColor" stroke-width="1.4"/><text x="594.0" y="72.0" text-anchor="start" fill="currentColor" style="font-size:12.5px;">Z<tspan baseline-shift="sub" style="font-size:9px">L</tspan></text><line x1="390.0" y1="116.0" x2="560.0" y2="116.0" stroke="currentColor" stroke-width="0.9" marker-end="url(#ahs)" stroke-linecap="round"/><line x1="560.0" y1="116.0" x2="390.0" y2="116.0" stroke="currentColor" stroke-width="0.9" marker-end="url(#ahs)" stroke-linecap="round"/><text x="475.0" y="132.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">ℓ = λ/4</text><circle cx="390.0" cy="40.0" r="3.0" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><circle cx="390.0" cy="96.0" r="3.0" fill="currentColor" stroke="currentColor" stroke-width="1.5"/><text x="382.0" y="72.0" text-anchor="end" fill="var(--muted)" style="font-size:11px;">in</text><text x="490.0" y="158.0" text-anchor="middle" fill="currentColor" style="font-size:12.5px;">Z<tspan baseline-shift="sub" style="font-size:9px">in</tspan> Z<tspan baseline-shift="sub" style="font-size:9px">L</tspan> = Z₀²</text><text x="490.0" y="175.0" text-anchor="middle" fill="currentColor" style="font-size:12.5px;">I<tspan baseline-shift="sub" style="font-size:9px">L</tspan> = −j V<tspan baseline-shift="sub" style="font-size:9px">in</tspan> / Z₀</text><text x="490.0" y="192.0" text-anchor="middle" fill="currentColor" style="font-size:12.5px;">V<tspan baseline-shift="sub" style="font-size:9px">L</tspan> = −j Z₀ I<tspan baseline-shift="sub" style="font-size:9px">in</tspan></text></svg><figcaption>The two special lengths. A half-wave section repeats its load and flips the sign of voltage and current. A quarter-wave section inverts the load about Z₀ and fixes the load current from the input voltage alone, whatever the load is.</figcaption></figure>

## 6. Example 1: a quarter-wave line and a complex load (slides 9–11)

**Part 1 (slide 9).** For $Z_L = 50+50j\ \Omega$, find $Z_{in}$ for a $\lambda/4$ transformer with $Z_0 = 50\ \Omega$.

From the ink:

$$
Z_{in} = \frac{Z_0^2}{Z_L} = \frac{50^2}{50(1+j)} = \frac{50\,(1-j)}{(1+j)(1-j)} = 25(1-j)\ \Omega .
$$

An inductive load has become a capacitive input. Slide 10 is a blank Smith chart for the same step: $z_L = 1+j1$ and $z_{in} = 0.5-j0.5$ are opposite points of the circle $\lvert\Gamma\rvert = 0.447$.

The ink then draws the circuit the generator sees, $V_g$ and $Z_g$ in series with $Z_{in}$, and writes the divider that part 2 needs:

$$
\tilde V_{in} = \frac{Z_{in}}{Z_{in}+Z_g}\,\tilde V_g .
$$

**Part 2 (slide 11).** Find $V_{in}$ if a source with open-circuit voltage $V_g = 100$ V and Thevenin impedance $Z_g = j25\ \Omega$ is connected. Find $I_L$ and $\langle P_L\rangle$.

The ink gives the route and no numbers: a quarter wave, so $\tilde I_L$ follows from $\tilde V_{in}$ (found on the previous slide's divider); then $\tilde V_L = \tilde I_LZ_L$; then $\langle P\rangle = \tfrac12\text{Re}\{\tilde V_L\tilde I_L^*\}$. Carried out:

1. **Input voltage.** $Z_{in}+Z_g = 25-j25+j25 = 25\ \Omega$, so
   $$
   \tilde V_{in} = \frac{25-j25}{25}\,(100) = 100-j100\ \text{V} = 141.4\angle{-45^\circ}\ \text{V}.
   $$
2. **Load current**, by current forcing:
   $$
   \tilde I_L = -j\,\frac{\tilde V_{in}}{Z_0} = \frac{-j\,(100-j100)}{50} = -2-j2\ \text{A} = 2.83\angle{-135^\circ}\ \text{A}.
   $$
3. **Load voltage.** $\tilde V_L = \tilde I_LZ_L = (-2-j2)(50+j50) = -100(1+j)^2 = -j200$ V.
4. **Power.**
   $$
   \langle P_L\rangle = \tfrac12\text{Re}\{\tilde V_L\tilde I_L^*\} = \tfrac12\text{Re}\{(-j200)(-2+j2)\} = \tfrac12(400) = 200\ \text{W}.
   $$

Checks: $\tfrac12\lvert\tilde I_L\rvert^2R_L = \tfrac12(8)(50) = 200$ W. At the input $\tilde I_{in} = \tilde V_g/(Z_g+Z_{in}) = 100/25 = 4$ A and $\tfrac12\lvert\tilde I_{in}\rvert^2\,\text{Re}\,Z_{in} = \tfrac12(16)(25) = 200$ W: the lossless line passes on all the power it takes in. The other rule gives the same load voltage, $\tilde V_L = -j\tilde I_{in}Z_0 = -j(4)(50) = -j200$ V.

## 7. Example 2: three quarter waves (slide 12)

**The question.** For $Z_L = 100\ \Omega$, find $Z_{in}$ for a $3\lambda/4$ TL if $Z_0 = 50\ \Omega$. (The figure marks $d = 0.25\lambda$, $0.5\lambda$ and $0.75\lambda$ on the line and shows a source $V_g = j10$ V with $Z_g = 25\ \Omega$ at $d = 0.75\lambda$.)

**The solution (ink).** Split $3\lambda/4$ into $\lambda/2$ plus $\lambda/4$, starting from the load:

1. The first $\lambda/2$ repeats the load: $Z(0.5\lambda) = Z_L = 100\ \Omega$.
2. The remaining $\lambda/4$ inverts what it sees:
   $$
   Z(0.75\lambda) = \frac{Z_0^2}{Z(0.5\lambda)} = \frac{50^2}{100} = 25\ \Omega .
   $$

So $Z_{in} = 25\ \Omega$. Slide 13 is a blank Smith chart for the same answer: $z_L = 2$, one and a half turns clockwise, $z_{in} = 0.5$.

## 8. Example 3: two lines from one input (slide 14)

**The circuit.** Two lines with $Z_0 = 50\ \Omega$ are connected in parallel at one input, where the voltage is $V_{in} = j10$ V. One is $\lambda/2$ long and ends in $Z_{L1} = 50\ \Omega$. The other is $\lambda/4$ long and ends in $Z_{L2} = 100\ \Omega$. Determine $V_{L1}$, $V_{L2}$, $I_{L1}$, $I_{L2}$, $\langle P_{L1}\rangle$, $\langle P_{L2}\rangle$ and $Z_{in}$. (The slide's list prints $\langle P_{L1}\rangle$ twice; the second is $\langle P_{L2}\rangle$.)

**The $\lambda/2$ line (ink).** Voltage and current change sign, and the load is repeated:

$$
\begin{gathered}
\tilde V_{L1} = -\tilde V_{in} = -j10\ \text{V},\qquad
\tilde I_{L1} = \frac{\tilde V_{L1}}{Z_{L1}} = \frac{-j10}{50} = -0.2j\ \text{A},\qquad Z_{in1} = Z_{L1} = 50\ \Omega,\\[4pt]
\langle P_{L1}\rangle = \tfrac12\text{Re}\{\tilde V_{L1}\tilde I_{L1}^*\} = \tfrac12\text{Re}\{(-j10)(0.2j)\} = 1\ \text{W}.
\end{gathered}
$$

**The $\lambda/4$ line (ink).** Current forcing first, then Ohm's law at the load:

$$
\begin{gathered}
\tilde I_{L2} = -j\,\frac{\tilde V_{in}}{Z_0} = -j\cdot\frac{j10}{50} = 0.2\ \text{A},\qquad
\tilde V_{L2} = \tilde I_{L2}Z_{L2} = 20\ \text{V},\\[4pt]
\langle P_{L2}\rangle = \tfrac12\text{Re}\{(20)(0.2)\} = 2\ \text{W},\qquad
Z_{in2} = \frac{Z_0^2}{Z_{L2}} = \frac{50^2}{100} = 25\ \Omega .
\end{gathered}
$$

**The input (ink).** The two inputs are in parallel:

$$
Z_{in} = 50\parallel25 = \frac{50\times25}{50+25} = \frac{50}{3}\ \Omega .
$$

Check (this site's): the input takes $\tfrac12\lvert\tilde V_{in}\rvert^2/Z_{in} = \tfrac12(100)(3/50) = 3$ W, the sum of the two load powers. The 100 Ω load takes twice the power of the 50 Ω one although both lines see the same input voltage: the quarter-wave line makes it look like 25 Ω.

## 9. Summary (slide 15)

- TL transformers can be used to change the load impedance $Z_L$ to a new value as seen at the input port, $Z_{in}$, and thus adjust $V_L$ and $I_L$.
- If the TL is $\lambda/4$ long, we have current forcing: $\tilde I_L = -j\tilde V_{in}/Z_0$, $\tilde V_L = -j\tilde I_{in}Z_0$, and $Z_LZ_{in} = Z_0^2$.
- If the TL is $\lambda/2$ long, $I$ and $V$ both change their own signs: $\tilde I_L = -\tilde I_{in}$, $\tilde V_L = -\tilde V_{in}$, and $Z_L = Z_{in}$.
- The deck's numbers: $50+j50\ \Omega$ becomes $25-j25\ \Omega$; with 100 V behind $j25\ \Omega$, $\tilde V_{in} = 100-j100$ V, $\tilde I_L = -2-j2$ A and $\langle P_L\rangle = 200$ W; 100 Ω behind $3\lambda/4$ becomes 25 Ω; the two-line circuit takes 1 W and 2 W, with $Z_{in} = 50/3\ \Omega$.
- Next, [[4-transmission-lines/34-line-termination|Lecture 34]]: lines of any length, with the line impedance $Z(d)$ and the generalized reflection coefficient $\Gamma(d)$.

Concept pages: [[concepts/quarter-wave-transformer]] · [[concepts/stub-input-impedance]] · [[concepts/smith-chart]] · [[concepts/characteristic-impedance]].

> [!exam] On exams
> Past papers: SP18 Exam 3 #4(b) is the first half of this deck's Example 1: a load on a line that is $\lambda/4$ long at the source frequency, in series with a resistor and a source; find $Z_{in}$ and $\tilde V_{in}$ ([[exams/e3-sp18#4-a-line-in-series-with-a-resistor-20-points|guide]]). The half-wave rule is behind "the line looks like a short every $\lambda/2$ from a short" in FA23 #7(c). In Fall 2026 this lecture came after Midterm 3, so it is material for the final exam.

## 10. Recipe and traps (this site's)

> [!recipe] A source, a quarter- or half-wave line, a load
> 1. $Z_{in}$: $Z_0^2/Z_L$ for $\lambda/4$, $Z_L$ for $\lambda/2$. For $3\lambda/4$, $\lambda$, … split the line into these two and work from the load.
> 2. $\tilde V_{in}$ by voltage division between the source impedance and $Z_{in}$.
> 3. Quarter wave: $\tilde I_L = -j\tilde V_{in}/Z_0$, then $\tilde V_L = Z_L\tilde I_L$. Half wave: $\tilde V_L = -\tilde V_{in}$, then $\tilde I_L = \tilde V_L/Z_L$.
> 4. Power: $\langle P_L\rangle = \tfrac12\text{Re}\{\tilde V_L\tilde I_L^*\} = \tfrac12\lvert\tilde I_L\rvert^2R_L$, and check it against the input.

> [!trap] Quarter- and half-wave lines
> - $Z_0^2/Z_L$ holds at $\lambda/4$ (and $3\lambda/4$, …) only, at the one frequency where the length is right. Other lengths need Lecture 34.
> - Current forcing uses the **input voltage**: find $\tilde V_{in}$ first, by the divider with $Z_{in}$, if the source has an internal impedance.
> - The $-j$ and the $-1$ are phase shifts of a quarter and a half period. Dropping them leaves magnitudes right and phasors wrong.
> - With a complex $Z_L$, divide properly: $1/(1+j) = (1-j)/2$.

## Beyond the slides (course notes)

Prof. Kudeki's notes for this lecture derive the same two rules and work four examples. Their Example 1 is the slides' Example 1, part 1. The others differ from the deck's and are kept here.

- **Matched load.** $Z_L = Z_0$ gives $Z_{in} = Z_0$ for every length; Lecture 32's stubs are the cases $Z_L = 0$ and $Z_L = \infty$ (a quarter-wave shorted stub has $Z_{in} = Z_0^2/0 = \infty$).
- **Power.** A lossless line delivers to its load all the power it takes in: $\tfrac12\text{Re}\{\tilde V_{in}\tilde I_{in}^*\} = \tfrac12\text{Re}\{\tilde V_L\tilde I_L^*\}$. Compute it at whichever end is easier.

> [!example] Notes' Example 2 — current forcing with the input voltage given
> The line and load of Example 1, with $\tilde V_{in} = 100\angle0^\circ$ V at the input (no source impedance). $\tilde I_L = -j\,100/50 = -j2$ A. $\tilde V_L = (50+j50)(-j2) = 100-j100$ V. $P_L = \tfrac12\text{Re}\{\tilde V_L\tilde I_L^*\} = \tfrac12\text{Re}\{(100-j100)(j2)\} = 100$ W. Check: $\tfrac12\lvert\tilde I_L\rvert^2R_L = \tfrac12(4)(50) = 100$ W. (The slides' part 2 has a source impedance, so its input voltage is larger, $100-j100$ V, and its power is 200 W.)

> [!example] Notes' Example 3 — the slides' Example 2, continued to the load
> $Z_L = 100\ \Omega$, $\ell = 0.75\lambda$, $Z_0 = 50\ \Omega$, with the source of the slide's figure, $\tilde V_g = j10$ V and $Z_g = 25\ \Omega$ at $d = 0.75\lambda$.
> - Impedance: $Z_{in} = 25\ \Omega$ (the slides' result).
> - Divider: $\tilde V_{in} = j10\cdot\tfrac{25}{25+25} = j5$ V.
> - Half-wave rule from $d = 0.75\lambda$ to $0.25\lambda$: $\tilde V(0.25\lambda) = -j5$ V.
> - Current forcing over the last quarter wave: $\tilde I_L = -j(-j5)/50 = -0.1$ A, so $\tilde V_L = -10$ V.
>
> Check (this site's): the input takes $\tfrac12(5)(0.2) = 0.5$ W and the load dissipates $\tfrac12(0.1)^2(100) = 0.5$ W.

> [!example] Notes' Example 4 — two loads fed through quarter-wave lines
> Two quarter-wave lines, both $Z_0 = 50\ \Omega$, share one input with $\tilde V_{in} = 5$ V and feed $Z_{L1} = 50\ \Omega$ and $Z_{L2} = 100\ \Omega$. Current forcing gives both loads the same current, $-j5/50 = -j0.1$ A. Then $\tilde V_{L1} = -j5$ V, $\tilde V_{L2} = -j10$ V, and the total power is $\tfrac12(5)(0.1)+\tfrac12(10)(0.1) = 0.75$ W. Unequal loads, equal currents: this is why quarter-wave feeds are used where several elements must carry the same current. (The slides' Example 3 makes one of the two lines a half wave instead.)

> [!example] Matching with a quarter-wave section (this site's)
> A 200 Ω load on a 50 Ω system reflects with $\Gamma_L = 0.6$. Insert a quarter-wave section with $Z_q = \sqrt{50\cdot200} = 100\ \Omega$: its input is $100^2/200 = 50\ \Omega$, and the 50 Ω line sees a match. Only at the frequency where the section is $\lambda/4$ long.

> [!tip] Practice this lecture
> [[practice/33-half-and-quarter-wave-transformers|8 practice problems]] — 4 easy, 2 medium, 2 hard — each with a folded hint and a worked solution. Start with [[practice/33-half-and-quarter-wave-transformers#331-five-inputs|33.1 Five inputs]]; the [[practice/index|practice hub]] has the whole bank by difficulty and by topic.

### Sources for this page
Slides "Lecture 33 — Half-wave and quarter-wave transformers" (Shao, after Goddard and Cunningham; `Lect33-Half_Quarter Wave Transformers.pdf`, 15 slides; annotated copy of Nov 13 with ink on slides 1–9, 11, 12 and 14; the page footers read "Lectures 34"): §§1–9 follow the deck slide by slide; the examples are written out from the ink, and Example 1 part 2, for which the ink gives only the method, is carried through here. Kudeki notes, Lecture 33 (6 pages), for the last section: the remarks on matched loads and power, Examples 2–4. This site's own: the mid-point labels in §5, the Smith-chart remarks on slides 10 and 13, the power checks, the recipe and traps, the matching example, the figure. Recomputed in `tools/build15/checks/slides31_34.py` (Example 1 also with a chain matrix, Example 3 with the line simulator); the notes' examples in `tools/build14/checks/L31_33.py`.
