---
title: "Final — equation summary for Lectures 31–37"
description: "Lines in sinusoidal steady state and the Smith chart on one page, the part of the final the student's note calls 'smith chart related (complex impedance)': phasors measured from the load, Γ(d), Z(d) and the tangent formula, stubs and resonances, the quarter- and half-wave rules, the four moves on the chart, VSWR and the positions of the extremes, power on a line, quarter-wave matching; the traps; and where the summaries of Lectures 1–30 are."
tags: [toolkit, final-exam, transmission-lines]
aliases: ["Final equation summary", "Smith chart formula sheet", "Lectures 31-37 summary"]
---

*[[0-toolkit/index|Toolkit]] · the equation summary of the [[exams/final|Final exam]] entry · Lectures [[4-transmission-lines/31-periodic-oscillations-in-lossless-tl-circuits|31]]–[[4-transmission-lines/37-average-power-and-quarter-wave-matching|37]] · the other three questions: [[exams/midterm-1#equation-summary|Lectures 1–10]] · [[0-toolkit/05-midterm-2-summary|Midterm 2 summary]] · [[0-toolkit/09-midterm-3-summary|Midterm 3 summary]]*

One page for the six "smith chart related" questions. Every relation here is derived on the lecture and topic pages linked in each box; this page only collects them. The symbols are the lectures': $d$ is the distance from the load toward the generator, $\beta = 2\pi/\lambda$, phasors are peak values, and lowercase $z$, $y$ are normalized by the $Z_0$ of the line the point sits on.

## 1. The line from the load

> [!key] Phasors, Γ(d) and Z(d) ([[concepts/line-impedance-and-reflection-coefficient|Line impedance and Γ(d)]], Lecture 34)
> $$
> \begin{gathered}
> \tilde V(d) = V^+e^{j\beta d}+V^-e^{-j\beta d},\qquad \tilde I(d) = \frac{V^+e^{j\beta d}-V^-e^{-j\beta d}}{Z_0},\\[6pt]
> \Gamma_L = \frac{Z_L-Z_0}{Z_L+Z_0} = \frac{z_L-1}{z_L+1},\qquad \Gamma(d) = \Gamma_Le^{-j2\beta d},\\[6pt]
> z(d) = \frac{Z(d)}{Z_0} = \frac{1+\Gamma(d)}{1-\Gamma(d)},\qquad y(d) = \frac1{z(d)} = \frac{1-\Gamma(d)}{1+\Gamma(d)} .
> \end{gathered}
> $$
> The same input impedance without Γ, for a line of length $\ell$:
> $$
> z_{\text{in}} = \frac{z_L+j\tan\beta\ell}{1+jz_L\tan\beta\ell},\qquad Z_L = Z_0\,\frac{Z_{\text{in}}-jZ_0\tan\beta\ell}{Z_0-jZ_{\text{in}}\tan\beta\ell}\quad\text{(back from the input to the load)} .
> $$

> [!key] Stubs, resonances, half and quarter waves (Lectures 31–33)
> $$
> \begin{gathered}
> \text{shorted stub: } Z = jZ_0\tan\beta\ell,\quad Y = -j\frac{\cot\beta\ell}{Z_0};\qquad \text{open stub: } Z = -jZ_0\cot\beta\ell,\quad Y = j\frac{\tan\beta\ell}{Z_0},\\[6pt]
> \ell = \frac\lambda2:\ Z_{\text{in}} = Z_L,\ \ \tilde V_{\text{in}} = -\tilde V_L;\qquad \ell = \frac\lambda4:\ Z_{\text{in}} = \frac{Z_0^2}{Z_L},\ \ \tilde I_L = -j\frac{\tilde V_{\text{in}}}{Z_0},\ \ \tilde V_L = -jZ_0\tilde I_{\text{in}},\\[6pt]
> \text{resonances: like ends } \ell = n\frac\lambda2,\ f_n = \frac{nv}{2\ell};\qquad \text{unlike ends } \ell = (2n+1)\frac\lambda4,\ f_n = (2n+1)\frac{v}{4\ell} .
> \end{gathered}
> $$
> A short forces $\tilde V = 0$, an open end $\tilde I = 0$. Pages: [[concepts/stub-input-impedance|Stub input impedance]] · [[concepts/line-resonances|Line resonances]] · [[concepts/quarter-wave-transformer|Quarter- and half-wave transformers]] · the short version [[exams/e3-steady-state-lines|Lines in sinusoidal steady state]].

## 2. The chart: four moves

> [!key] On the Smith chart ([[concepts/smith-chart|Smith chart]], Lectures 34–35)
> | move | on the chart | by formula |
> |---|---|---|
> | **normalize** | plot $z = Z/Z_0$ | divide by the $Z_0$ of *this* line |
> | **rotate** toward the generator by $d$ | clockwise on the $\lvert\Gamma\rvert$ circle, read the WTG scale; one full turn is $\lambda/2$ | $\Gamma(d) = \Gamma_Le^{-j2\beta d}$: the angle drops by $720^\circ\cdot d/\lambda$ |
> | **rotate** toward the load | counter-clockwise, WTL scale | the angle grows by $720^\circ\cdot d/\lambda$ |
> | **invert** $z\leftrightarrow y$ | the opposite point of the same circle (a $\lambda/4$ turn) | $y = 1/z$, $\Gamma_y = -\Gamma_z$ |
> | **add in parallel** | work in admittance: $y = y_1+y_2$ (same $Y_0$) | sum the admittances, then invert |
>
> Landmarks: centre $\Gamma = 0$ (matched); left end $z = 0$ (short); right end $z = \infty$ (open); the outer circle $\lvert\Gamma\rvert = 1$ is pure reactance (stubs live there); the upper half is inductive, the lower half capacitive.

## 3. Standing waves and VSWR

> [!key] The pattern ([[concepts/vswr|VSWR]], Lecture 36)
> $$
> \lvert\tilde V(d)\rvert = \lvert V^+\rvert\,\lvert1+\Gamma(d)\rvert,\qquad V_{\max} = \lvert V^+\rvert(1+\lvert\Gamma_L\rvert),\qquad V_{\min} = \lvert V^+\rvert(1-\lvert\Gamma_L\rvert),
> $$
> $$
> \text{VSWR} = S = \frac{1+\lvert\Gamma_L\rvert}{1-\lvert\Gamma_L\rvert},\qquad \lvert\Gamma_L\rvert = \frac{S-1}{S+1},\qquad z(d_{\max}) = S,\qquad z(d_{\min}) = \frac1S,
> $$
> $$
> d_{\max} = \frac{\theta\lambda}{4\pi}\ \ (\theta = \angle\Gamma_L\text{ taken in }[0,2\pi)),\qquad d_{\min} = d_{\max}\pm\frac\lambda4,\qquad\text{each repeating every }\frac\lambda2 .
> $$
> On the chart: the $\lvert\Gamma\rvert$ circle crosses the positive real axis at $r = S$ (a voltage maximum) and the negative real axis at $r = 1/S$ (a minimum). **A load from a measurement:** $\lvert\Gamma_L\rvert$ from $S$, then start at $z = 1/S$ and turn $d_{\min}$ toward the load (counter-clockwise); by formula $\theta = 4\pi d_{\min}/\lambda-\pi$. Adjacent minima are $\lambda/2$ apart.

## 4. Power and matching

> [!key] Power on a lossless line, and the quarter-wave match ([[concepts/impedance-matching|Impedance matching]], Lecture 37)
> $$
> \langle P\rangle = \tfrac12\text{Re}\{\tilde V\tilde I^*\} = \frac{\lvert V^+\rvert^2}{2Z_0}\big(1-\lvert\Gamma_L\rvert^2\big)\quad\text{at every }d;\qquad \text{reflected fraction }\lvert\Gamma_L\rvert^2 .
> $$
> A source with $R_g = Z_0$ launches $\lvert V^+\rvert = \lvert\tilde V_g\rvert/2$ whatever the load. Otherwise find $Z_{\text{in}}$ and use the divider $\tilde V_{\text{in}} = \tilde V_gZ_{\text{in}}/(R_g+Z_{\text{in}})$.
> $$
> Z_q = \sqrt{Z_0Z_2},\qquad Z_2 = \begin{cases}R_L & \text{a resistive load, section at the load}\\ Z_0S & \text{section at }d_{\max}\\ Z_0/S & \text{section at }d_{\min}\end{cases}
> $$
> A quarter-wave section matches only a **real** $Z_2$, and only at the design frequency.

## 5. The traps

- **Normalize by the right $Z_0$.** At a junction of two lines, or a quarter-wave section, each segment has its own $Z_0$: un-normalize before moving to the next segment.
- **One turn is half a wavelength.** $\Gamma$'s angle changes by $2\beta d$, so $d = \lambda/4$ is half a turn and $\lambda/8$ is a quarter turn.
- **Clockwise is toward the generator.** Going from a measured input back to the load is counter-clockwise.
- **Parallel means admittance.** Shunt elements and stubs across a line add as $y$'s; series elements add as $z$'s.
- **$\theta$ in $[0, 2\pi)$.** With a negative angle, $d_{\max} = \theta\lambda/4\pi$ comes out negative: add $\lambda/2$.
- **The maximum is at $r = S$ on the right**, the minimum at $1/S$ on the left. A purely resistive load larger than $Z_0$ has a maximum at the load; smaller, a minimum.
- **Peak phasors.** $\langle P\rangle$ has the factor $\tfrac12$; it is the same at the input and at the load of a lossless line.
- **A quarter-wave section needs a real impedance at its far end.** For a complex load, move to $d_{\max}$ or $d_{\min}$ first.
- **Chart readings carry about 0.01–0.02 of error.** Write the chart answer, and check it by the formula when time allows.

## 6. The other three questions

By the student's note, three questions are "exam 1, exam 2, exam 3 problems". Their summaries:
- **Lectures 1–10:** [[exams/midterm-1#equation-summary|Midterm 1 equation summary]] (on the entry itself).
- **Lectures 11–20:** [[0-toolkit/05-midterm-2-summary|Midterm 2 — equation summary]].
- **Lectures 21–30:** [[0-toolkit/09-midterm-3-summary|Midterm 3 — equation summary]]; "Exam 3 will be up to multi-line only" (the same note), which is Lecture 30.

Their problem types and twins are on the [[exams/final#problem-types-and-traps|final-exam entry]], and the [[exams/final-practice|practice final]] has one problem from each block.

### Sources for this page

Collected from the Lecture 31–37 pages and the topic pages linked in each box, whose numbers are checked in `tools/build14/`, `tools/build15/` and `tools/build17/`. The relations on this page are the lectures'; the trap list and the arrangement are this site's.
