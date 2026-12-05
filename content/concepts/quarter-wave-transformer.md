---
title: "Quarter- and half-wave transformers"
description: "A quarter-wave line inverts its load, Z_in Z_L = Z₀², and forces the load current −jV_in/Z₀; a half-wave line repeats its load with V and I reversed in sign. As a matching section, Z_q = √(Z₀Z₂) where the line impedance Z₂ is real."
tags: [concept, transmission-lines]
aliases: ["quarter-wave transformer", "half-wave transformer", "current forcing"]
---

> [!key] Two rules
> $$
> \begin{gathered}
> \ell = \frac\lambda4:\quad Z_{\text{in}} = \frac{Z_0^2}{Z_L},\qquad \tilde I_L = -j\frac{\tilde V_{\text{in}}}{Z_0},\qquad \tilde V_L = -jZ_0\tilde I_{\text{in}},\\[6pt]
> \ell = \frac\lambda2:\quad Z_{\text{in}} = Z_L,\qquad \tilde V_{\text{in}} = -\tilde V_L,\qquad \tilde I_{\text{in}} = -\tilde I_L .
> \end{gathered}
> $$

**Physics.** Both follow from $\tilde V(d) = V^+e^{j\beta d}+V^-e^{-j\beta d}$ and $\tilde I(d) = (V^+e^{j\beta d}-V^-e^{-j\beta d})/Z_0$ with $e^{\pm j\beta\ell} = \pm j$ or $-1$.
- **Quarter wave:** the factor $j$ multiplies $V^+$ and $-j$ multiplies $V^-$, which swaps the roles of sum and difference: the input voltage is set by the load **current**, the input current by the load **voltage**. Hence the inversion about $Z_0$.
- **Current forcing:** $\tilde I_L$ depends on $\tilde V_{\text{in}}$ and $Z_0$, not on $Z_L$. Several loads fed from one point through quarter-wave lines carry equal currents.
- **Half wave:** both waves pick up $-1$, so the line is invisible apart from the sign.
- A lossless section delivers to the load all the power it takes in.
- Chain the rules for longer lines: $3\lambda/4$ inverts, $\lambda$ repeats.
- **As a matching section** (Lecture 37): a real $Z_2$ behind a section of $Z_q = \sqrt{Z_0Z_2}$ looks like $Z_0$. A resistive load is matched at the load; a reactive one at a voltage maximum ($Z_2 = Z_0\cdot\text{VSWR}$) or minimum ($Z_2 = Z_0/\text{VSWR}$), the only places where the line impedance is real ([[concepts/impedance-matching|impedance matching]]).

**Examples.**
- Slides, Lecture 33 (Example 1): $Z_L = 50+j50\ \Omega$ behind a 50 Ω quarter-wave line looks like $25-j25\ \Omega$. Driven by 100 V behind $j25\ \Omega$: $\tilde V_{\text{in}} = 100-j100$ V, $\tilde I_L = -2-j2$ A, and the load takes 200 W. (The notes put 100 V directly at the input: $\tilde I_L = -j2$ A, 100 W.)
- Slides (Example 2) and notes: 100 Ω behind $0.75\lambda$ of 50 Ω line looks like 25 Ω.
- Slides (Example 3): from one input at $j10$ V, a half-wave line to 50 Ω and a quarter-wave line to 100 Ω take 1 W and 2 W; $Z_{\text{in}} = 50\parallel25 = 16.7\ \Omega$.
- Matching: a section with $Z_q = \sqrt{Z_0R_L}$ makes a resistive load $R_L$ look like $Z_0$. For 200 Ω on a 50 Ω system, $Z_q = 100\ \Omega$.
- Slides, Lecture 37 (slide 10, worked on the site): $Z_L = 30+j60\ \Omega$ on 50 Ω is matched by 105.4 Ω at $d_{\max} = 0.099\lambda$ or by 23.7 Ω at $d_{\min} = 0.349\lambda$; slides 13–14: $z_L = 4$ at its nearest minimum needs $Z_q = 0.5Z_0$.
- A quarter-wave shorted stub: $Z_0^2/0 = \infty$, an open circuit ([[concepts/stub-input-impedance|Input impedance of a stub]]).

> [!trap]
> - $Z_0^2/Z_L$ only at odd multiples of $\lambda/4$, at one frequency.
> - Current forcing needs the input **voltage**; get it from a divider with $Z_{\text{in}}$ first.
> - Keep the $-j$: it is a quarter period of delay.

> [!exam] On exams
> After Midterm 3 in Fall 2026: final-exam material. On past Exam 3 papers: SP18 Exam 3 #4(b): a resistive load behind a quarter-wave line, in series with a resistor and a source: $Z_{\text{in}}$, then $\tilde V_{\text{in}}$ by a divider. Worked twin: [[exams/e3-steady-state-lines#s2-a-quarter-wave-section-between-source-and-load|S2]].

**Where it appears.** [[4-transmission-lines/33-half-wave-and-quarter-wave-transformers|Lecture 33]] (the two proofs, the two challenge questions, three examples; the notes' examples in its closing section). The general length is [[4-transmission-lines/34-line-termination|Lecture 34]]. As a matching section: [[4-transmission-lines/37-average-power-and-quarter-wave-matching|Lecture 37]].

**Practice.** [[practice/topics#half--and-quarter-wave-transformers|Half- and quarter-wave transformers]] (8 problems) — for example [[practice/33-half-and-quarter-wave-transformers#331-five-inputs|33.1 Five inputs]] (easy), [[practice/33-half-and-quarter-wave-transformers#335-five-quarter-waves-and-a-complex-load|33.5 Five quarter waves and a complex load]] (medium), [[practice/33-half-and-quarter-wave-transformers#337-one-line-at-three-frequencies|33.7 One line at three frequencies]] (hard).

Related: [[concepts/impedance-matching|Power on a line and impedance matching]] · [[concepts/stub-input-impedance|Input impedance of a stub]] · [[concepts/line-resonances|Resonances of a line segment]] · [[concepts/characteristic-impedance|Characteristic impedance]] · [[concepts/reflection-and-transmission|Reflection and transmission]].
