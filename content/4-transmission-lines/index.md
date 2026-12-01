---
title: "Unit 4 · Transmission lines"
description: "Lectures 27–38: guided TEM waves on two-conductor lines, bounce diagrams, sinusoidal steady state, input impedance, the Smith chart, and impedance matching."
tags: [transmission-lines]
---

A transmission line is Maxwell's equations reduced to two wires — voltages and currents that travel, reflect, and interfere. Transients are handled with bounce diagrams, sinusoidal steady state with phasors and the Smith chart. This is where the course pays off for anyone who will ever route a fast signal.

> [!tip] Where this unit stands
> Midterm 3 (November 16) covered this unit through Lecture 30, multi-line circuits; the [[exams/midterm-3|Midterm 3 review]] and the [[0-toolkit/09-midterm-3-summary#8-bounce-diagrams-lectures-2830|equation summary, §8]] remain the reference for bounce diagrams. Lectures 31–34 came after it and are final-exam material ([[exams/final|final exam entry]]). The student's own note about the final reads "6 of 9 final exam questions will be smith chart related (Complex impedence)" and "Other 3 will be exam 1, exam 2, exam 3 problems." The Smith chart starts in Lectures 31–34.

| # | page | one line | practice |
|---|---|---|---|
| 27 | [[4-transmission-lines/27-guided-tem-waves-on-transmission-lines\|Guided TEM waves on transmission lines]] | plates confine a plane wave: $V = E_xd$, $I = H_yW$; telegrapher's equations; $v = 1/\sqrt{\mathcal{L}\mathcal{C}}$, $Z_0 = \sqrt{\mathcal{L}/\mathcal{C}}$; $V = f + g$, $I = (f-g)/Z_0$ | [[practice/27-transmission-line-basics\|12 problems]] |
| 28 | [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams\|Distributed circuits and bounce diagrams]] | generator launches $\tau_g = Z_0/(R_g+Z_0)$; $\Gamma = (R-Z_0)/(R+Z_0)$ at each end; bounce diagram; DC limit | [[practice/28-bounce-diagrams\|12 problems]] |
| 29 | [[4-transmission-lines/29-bounce-diagram-examples\|Bounce diagram examples]] | impulse response read off the diagram; burst, step and pulse sources; records and snapshots | [[practice/29-bounce-diagram-examples\|12 problems]] |
| 30 | [[4-transmission-lines/30-multi-line-circuits\|Multi-line circuits]] | junction $\Gamma = (Z_k-Z_j)/(Z_k+Z_j)$, $\tau = 1+\Gamma$; resistors at junctions; bounce diagrams across lines | [[practice/30-multi-line-circuits\|12 problems]] |
| 31 | [[4-transmission-lines/31-periodic-oscillations-in-lossless-tl-circuits\|Oscillations in short and open stubs]] | phasors measured from the load, $\tilde V(d) = V^+e^{j\beta d}+V^-e^{-j\beta d}$; standing waves on shorted and open lines, $Z(d) = jZ_0\tan\beta d$, $Y(d) = jY_0\tan\beta d$; stub resonances $\ell = (2n+1)\lambda/4$ or $n\lambda/2$; first look at the Smith chart | [[practice/31-resonances-of-line-segments\|8 problems]] |
| 32 | [[4-transmission-lines/32-input-impedance-and-microwave-resonators\|Input impedance and microwave resonators]] | shorted stub $Z_{in} = jZ_0\tan\beta\ell$, open stub $Y_{in} = jY_0\tan\beta\ell$; reading $z$ and $\Gamma$ on the Smith chart; $y(d) = z(d\pm\lambda/4)$; series and parallel resonance; stubs in circuits | [[practice/32-stubs-and-input-impedance\|8 problems]] |
| 33 | [[4-transmission-lines/33-half-wave-and-quarter-wave-transformers\|Half-wave and quarter-wave transformers]] | $\lambda/2$: $Z_{in} = Z_L$, signs flip; $\lambda/4$: $Z_{in}Z_L = Z_0^2$, $\tilde I_L = -j\tilde V_{in}/Z_0$ (current forcing); a half wave as two quarter waves | [[practice/33-half-and-quarter-wave-transformers\|8 problems]] |
| 34 | [[4-transmission-lines/34-line-termination\|Line termination: line impedance and the generalized reflection coefficient]] | $\Gamma_L = (Z_L-Z_0)/(Z_L+Z_0)$, $\Gamma(d) = \Gamma_Le^{-2j\beta d}$, $Z(d) = Z_0(1+\Gamma(d))/(1-\Gamma(d))$; normalized $z$ and $y$; the Smith chart as a map, worked in five steps | [[practice/34-line-impedance-and-reflection-coefficient\|8 problems]] |
| 36 | Smith chart and VSWR | *coming* | — |
| 37 | Smith chart and impedance matching | *coming* | — |
| 38 | Distribution networks | *coming* | — |

> [!note] Sources of the lecture pages
> Lectures 27–30 were written from the course notes (Kudeki) and carry the slide decks (Shao) as *Slides, Lecture …* boxes, with the ink of the annotated copies (builds 13 and 14). Lectures 31–34 are organized the other way round (build 15): each page walks through its slide deck slide by slide, in the deck's notation, with every example worked from the ink, and keeps what only the course notes have in a closing section, *Beyond the slides (course notes)*. Every bounce-diagram and steady-state number was checked against an independent simulation of the line.

**Worked problems:** [[problems/a-backward-pulse-on-a-parallel-plate-line]] (Lecture 27) · [[problems/reading-a-line-from-two-pulses]] (Lecture 28) · [[problems/a-ramp-pulse-meets-its-echo]] (Lecture 29) · [[problems/echoes-trapped-on-the-second-line]] (Lecture 30) · for Lectures 31–34, the five worked twins on [[exams/e3-steady-state-lines#4-worked-twins|Lines in sinusoidal steady state]]

**Concepts:** [[concepts/telegraphers-equations]] · [[concepts/characteristic-impedance]] · [[concepts/bounce-diagram]] · [[concepts/line-resonances]] · [[concepts/stub-input-impedance]] · [[concepts/quarter-wave-transformer]] · [[concepts/line-impedance-and-reflection-coefficient]] · [[concepts/smith-chart]] · [[concepts/inductance]] · [[concepts/capacitance]] · [[concepts/reflection-and-transmission]]

Planned demos for this unit: reflected waves on a line, open/short standing-wave modes, and an in-browser Smith chart.
