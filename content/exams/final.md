---
title: "Final exam"
description: "The ECE 329 final: cumulative, weighted toward lines in sinusoidal steady state and the Smith chart (Lectures 31–37), with the rest drawn from Exam 1, 2 and 3 material. Scope lecture by lecture, the equation summaries, the past papers with a guide to the Summer 2020 final and a practice final, the problem types and traps, and where to practise."
tags: [exams, final-exam]
aliases: ["Final exam review", "Final exam"]
---

*[[exams/index|Exams]] · Final exam · scope: Lectures 1–37, weighted toward 31–37 · previous: [[exams/exam-3|Exam 3]] · [[exams/final-practice|practice final]] · [[0-toolkit/10-lectures-31-37-summary|Lectures 31–37 on one page]]*

## What it covered

The final is cumulative but weighted toward the material after Exam 3: **lines in sinusoidal steady state and the Smith chart, Lectures 31–37**. In Fall 2026 the expected split was nine questions, six on the Smith chart and complex impedance and three drawn from the Exam 1, Exam 2 and Exam 3 material (Exam 3's block ending at multi-line circuits, Lecture 30). The [[exams/final-practice|practice final]] and the PrairieLearn practice exam follow that split.

### Scope by lecture

| block | lectures | share | review entry | equation summary |
|---|---|---|---|---|
| lines in sinusoidal steady state, the Smith chart | 31–37 | **6 of 9** | this page, Lectures [[4-transmission-lines/31-periodic-oscillations-in-lossless-tl-circuits\|31]]–[[4-transmission-lines/37-average-power-and-quarter-wave-matching\|37]] | [[0-toolkit/10-lectures-31-37-summary\|Lectures 31–37 on one page]] |
| electrostatics, Exam 1 material | 1–10 | about 1 of 9 | [[exams/exam-1\|Exam 1 review]] | [[exams/exam-1#equation-summary\|Lectures 1–10 on one screen]] |
| magnetostatics, induction, Maxwell, waves, Exam 2 material | 11–20 | about 1 of 9 | [[exams/exam-2\|Exam 2 review]] | [[0-toolkit/05-lectures-11-20-summary\|Lectures 11–20 summary]] |
| waves in media, reflection, lines in the time domain, Exam 3 material | 21–30 | about 1 of 9 | [[exams/exam-3\|Exam 3 review]] | [[0-toolkit/09-lectures-21-30-summary\|Lectures 21–30 summary]] |
| single-stub matching | 38 | — | no page: only a blank deck is in the folder | — |

Lecture 38's deck (`Blank notes/Lect38-Single Stub_Matching.pdf`) is in the course folder without ink. A stub-matching question counts as Smith-chart work; the nearest material on this site is the stub and admittance work of [[4-transmission-lines/32-input-impedance-and-microwave-resonators|Lecture 32]], [[4-transmission-lines/35-smith-chart-examples|Lecture 35]] (a shunt-connected line) and problem 5 of the [[exams/final-practice|practice final]].

## Equation summary

**Lines in sinusoidal steady state and the Smith chart:** [[0-toolkit/10-lectures-31-37-summary|Equation summary for Lectures 31–37]], one page: the line from the load, stubs and resonances, the four moves on the chart, VSWR and the extremes, power and the quarter-wave match, and the traps. The relations most problems need:

> [!key] The core of Lectures 31–37
> $$
> \Gamma_L = \frac{z_L-1}{z_L+1},\qquad \Gamma(d) = \Gamma_Le^{-j2\beta d},\qquad z = \frac{1+\Gamma}{1-\Gamma},\qquad z_{\text{in}} = \frac{z_L+j\tan\beta\ell}{1+jz_L\tan\beta\ell},
> $$
> $$
> \text{VSWR} = \frac{1+\lvert\Gamma_L\rvert}{1-\lvert\Gamma_L\rvert},\qquad d_{\max} = \frac{\theta\lambda}{4\pi},\qquad d_{\min} = d_{\max}\pm\frac\lambda4,\qquad \langle P\rangle = \frac{\lvert V^+\rvert^2}{2Z_0}\big(1-\lvert\Gamma_L\rvert^2\big),\qquad Z_q = \sqrt{Z_0Z_2} .
> $$
> Toward the generator is clockwise, one turn is $\lambda/2$, the opposite point is the admittance, and shunt elements add as admittances.

Each lecture page also ends its slide walk-through with a summary and a *Recipe and traps* section:

| what | lecture page | topic page | practice |
|---|---|---|---|
| phasors on a line measured from the load; the standing waves on shorted and open lines; the three resonance conditions; a first look at the Smith chart | [[4-transmission-lines/31-periodic-oscillations-in-lossless-tl-circuits\|Lecture 31]] | [[concepts/line-resonances\|Line resonances]] | [[practice/31-resonances-of-line-segments\|set 31]] |
| the input impedance of shorted and open stubs; reading $z$ and $\Gamma$ on the Smith chart; $y(d) = z(d\pm\lambda/4)$; series and parallel resonance | [[4-transmission-lines/32-input-impedance-and-microwave-resonators\|Lecture 32]] | [[concepts/stub-input-impedance\|Stub input impedance]] | [[practice/32-stubs-and-input-impedance\|set 32]] |
| half-wave and quarter-wave transformers | [[4-transmission-lines/33-half-wave-and-quarter-wave-transformers\|Lecture 33]] | [[concepts/quarter-wave-transformer\|Quarter- and half-wave transformers]] | [[practice/33-half-and-quarter-wave-transformers\|set 33]] |
| the line impedance $Z(d)$, the generalized reflection coefficient $\Gamma(d)$, normalized $z$ and $y$, the Smith chart as a map and its five steps | [[4-transmission-lines/34-line-termination\|Lecture 34]] | [[concepts/line-impedance-and-reflection-coefficient\|Line impedance and Γ(d)]], [[concepts/smith-chart\|Smith chart]] | [[practice/34-line-impedance-and-reflection-coefficient\|set 34]] |
| four worked uses of the chart: load to input, input to load, a driven line and its power, a shunt-connected line | [[4-transmission-lines/35-smith-chart-examples\|Lecture 35]] | [[concepts/smith-chart\|Smith chart]] | [[practice/35-smith-chart-examples\|set 35]] |
| the standing-wave pattern, VSWR $= z(d_{\max})$, $d_{\max}$ and $d_{\min}$, a load from a measurement | [[4-transmission-lines/36-standing-waves-and-vswr\|Lecture 36]] | [[concepts/vswr\|VSWR]] | [[practice/36-vswr\|set 36]] |
| average power and $\lvert\Gamma_L\rvert^2$; quarter-wave matching at the load or at a voltage extreme | [[4-transmission-lines/37-average-power-and-quarter-wave-matching\|Lecture 37]] | [[concepts/impedance-matching\|Impedance matching]], [[concepts/quarter-wave-transformer\|Quarter- and half-wave transformers]] | [[practice/37-quarter-wave-matching\|set 37]] |

The short version of Lectures 31–33, with the stub table, the resonance conditions and the quarter-wave relations, is [[exams/e3-steady-state-lines|Lines in sinusoidal steady state]], §1–3.

**The three earlier blocks.** [[exams/exam-1#equation-summary|Lectures 1–10 on one screen]] · [[0-toolkit/05-lectures-11-20-summary|Lectures 11–20 equation summary]] (Lectures 11–20) · [[0-toolkit/09-lectures-21-30-summary|Lectures 21–30 equation summary]] (Lectures 21–30).

**Printed formula page.** None for the final is in the course folder. The folder has printed pages for the hour exams (`Lecture/329_mid1_formula.pdf`, `329_mid2_formula.pdf`, `329_mid3_formula.pdf`), described on the three exam entries.

## Past papers

- **[[exams/final-practice|Practice final]]** (this site's): nine problems in the 6-and-3 split, six Smith-chart problems and one each from the Exam 1, 2 and 3 material, with folded solutions checked twice. Work it timed, as the last full rehearsal.
- **The only past final on hand** is the Summer 2020 one (`Exams/329sum20FEsol.pdf`), with a guide: **[[exams/fe-sum20|Summer 2020 final — guide and twins]]**. Five 25-point problems on the scan. It has **no Smith-chart problem**, so it is practice for the questions on earlier material only: a potential and plates around a charged sheet (Lectures 5–8); a wire inside a solenoid on a magnetic rod (12, 13, 17); a plane wave with its emf and voltmeters (14, 18); two current sheets and the polarization (19–24); an impulse bounce diagram (28–29).
- **No past paper in the course folder has a Smith-chart, VSWR or matching question.** The chart practice on this site is the slide examples on the Lecture 31, 32 and 34–37 pages, practice sets 34–37, and the practice final.
- **Past Exam 3 papers** each have one problem on Lectures 31–34, which are after Exam 3's scope: [[exams/e3-sp17#6-a-shorted-line-in-series-with-a-resistor-11-points|SP17 #6]], [[exams/e3-sp18#1-ten-multiple-choice-items-30-points|SP18 #1(vi), (viii)–(x)]] and [[exams/e3-sp18#4-a-line-in-series-with-a-resistor-20-points|#4]], [[exams/e3-sp19#5-resonances-from-two-measurements-15-points|SP19 #5]], [[exams/e3-fa23#7-resonances-and-standing-wave-shapes-16-points|FA23 #7]]. Each guide gives the method and the twins.
- **Past papers of the three hour exams:** [[exams/exam-1#past-papers|Exam 1 papers]] · [[exams/exam-2#past-papers|Exam 2 papers]] · [[exams/exam-3#past-papers|Exam 3 papers]], with the guides.

**How to work one.** Closed book, a printed Smith chart, a timer. Grade against the key, then sort every lost point into one of three piles: *didn't know the method* (re-read the topic page's key box and work its twins), *knew it but slipped* (add the slip to your trap list), *ran out of time* (redo the problem the next day without looking).

## Problem types and traps

**Smith-chart types.** No past paper has one, so these types come from the lectures' own examples; each has a worked example on its lecture page, practice problems, and a problem on the practice final:

| # | type | lectures | method | practise |
|---|---|---|---|---|
| A | **load to input:** $z_L$, $\Gamma_L$, turn toward the generator, read $z_{\text{in}}$, invert for $y_{\text{in}}$ | 34, 35 | [[4-transmission-lines/35-smith-chart-examples\|Lecture 35]], [[concepts/smith-chart\|Smith chart]] | [[practice/35-smith-chart-examples#352-load-to-input-on-a-75-ω-line\|35.2]], [[exams/final-practice#1-a-load-carried-to-the-input\|PF 1]] |
| B | **input to load:** the same turn, counter-clockwise | 35 | [[4-transmission-lines/35-smith-chart-examples\|Lecture 35]] | [[practice/35-smith-chart-examples#354-input-to-load\|35.4]], [[exams/final-practice#2-from-the-input-back-to-the-load\|PF 2]] |
| C | **VSWR and the extremes;** a load from a slotted-line measurement | 36 | [[4-transmission-lines/36-standing-waves-and-vswr\|Lecture 36]], [[concepts/vswr\|VSWR]] | [[practice/36-vswr#365-the-load-from-a-slotted-line\|36.5]], [[exams/final-practice#3-a-load-from-a-vswr-measurement\|PF 3]] |
| D | **quarter-wave match:** at the load for a resistive load, at $d_{\max}$ or $d_{\min}$ for a complex one | 33, 37 | [[4-transmission-lines/37-average-power-and-quarter-wave-matching\|Lecture 37]], [[concepts/impedance-matching\|Impedance matching]] | [[practice/37-quarter-wave-matching#375-both-choices-for-a-capacitive-load\|37.5]], [[exams/final-practice#4-matching-a-complex-load-with-a-quarter-wave-section\|PF 4]] |
| E | **shunt elements and stubs:** a stub or a second line across the main line, added as admittances | 32, 35 | [[4-transmission-lines/35-smith-chart-examples\|Lecture 35]], [[concepts/stub-input-impedance\|Stub input impedance]] | [[practice/35-smith-chart-examples#357-a-stub-across-the-line\|35.7]], [[exams/final-practice#5-a-line-and-a-stub-in-parallel\|PF 5]] |
| F | **a driven line:** $Z_{\text{in}}$, the divider at the source, $\tilde V_{\text{in}}$, $\tilde I_{\text{in}}$, power, the load's voltage and current | 35, 37 | [[4-transmission-lines/35-smith-chart-examples\|Lecture 35]], [[4-transmission-lines/37-average-power-and-quarter-wave-matching\|Lecture 37]] | [[practice/35-smith-chart-examples#356-a-driven-line-and-its-power\|35.6]], [[exams/final-practice#6-a-driven-line-and-its-power\|PF 6]] |

**Lines in sinusoidal steady state on past Exam 3 papers** (Lectures 31–34, without the chart). Each has a worked twin, S1 to S5, on [[exams/e3-steady-state-lines#4-worked-twins|Lines in sinusoidal steady state]]:

| # | type | appeared in | method | twins |
|---|---|---|---|---|
| 1 | **A stub in series with a resistor and a source:** the lengths or wavelengths at which the current stops | SP17 #6; SP18 #4(a) | [[4-transmission-lines/32-input-impedance-and-microwave-resonators\|Lecture 32]], [[concepts/stub-input-impedance\|Stub input impedance]] | [[exams/e3-steady-state-lines#s1-an-open-stub-that-blocks-the-source\|S1]], [[practice/32-stubs-and-input-impedance#327-a-shorted-line-that-stops-the-current\|32.7]] |
| 2 | **A quarter-wave section between source and load:** $Z_{\text{in}} = Z_0^2/Z_L$, then a voltage divider | SP18 #4(b) | [[4-transmission-lines/33-half-wave-and-quarter-wave-transformers\|Lecture 33]], [[concepts/quarter-wave-transformer\|Quarter- and half-wave transformers]] | [[exams/e3-steady-state-lines#s2-a-quarter-wave-section-between-source-and-load\|S2]], [[practice/33-half-and-quarter-wave-transformers#337-one-line-at-three-frequencies\|33.7]] |
| 3 | **Resonances from two end conditions,** and the standing-wave shapes that go with them | SP19 #5; FA23 #7 | [[4-transmission-lines/31-periodic-oscillations-in-lossless-tl-circuits\|Lecture 31]], [[concepts/line-resonances\|Line resonances]] | [[exams/e3-steady-state-lines#s3-resonances-from-two-measurements\|S3]], [[practice/31-resonances-of-line-segments#317-a-resonator-from-two-zero-readings\|31.7]] |
| 4 | **A stub at several frequencies:** the current phasor on a shorted line, the input impedance at multiples of a resonance frequency | SP18 #1(viii)–(x) | [[4-transmission-lines/32-input-impedance-and-microwave-resonators\|Lecture 32]] | [[exams/e3-steady-state-lines#s4-an-open-stub-at-four-frequencies\|S4]] |
| 5 | **The reflection coefficient along the line:** $\Gamma(d) = \Gamma_Le^{-j2\beta d}$ | SP18 #1(vi) | [[4-transmission-lines/34-line-termination\|Lecture 34]], [[concepts/line-impedance-and-reflection-coefficient\|Line impedance and Γ(d)]] | [[exams/e3-steady-state-lines#s5-the-reflection-coefficient-along-the-line\|S5]], [[practice/34-line-impedance-and-reflection-coefficient#342-gamma-along-the-line-true-or-false\|34.2]] |

**The traps** for Lectures 31–37, in one list (the full list with the reasons is §5 of the [[0-toolkit/10-lectures-31-37-summary#5-the-traps|equation summary]]):
- normalize by the $Z_0$ of the line the point sits on, and un-normalize at every junction;
- one turn of the chart is $\lambda/2$; $\lambda/4$ is half a turn and turns $z$ into $y$;
- toward the generator is clockwise (WTG), toward the load counter-clockwise (WTL);
- parallel elements add as admittances;
- $d_{\max} = \theta\lambda/4\pi$ needs $\theta$ in $[0, 2\pi)$;
- the voltage maximum is at $r = \text{VSWR}$ on the right of the real axis, the minimum at $1/\text{VSWR}$ on the left;
- a quarter-wave section matches only a real impedance: move a complex load to $d_{\max}$ or $d_{\min}$ first;
- phasors are peak values, so $\langle P\rangle$ has a $\tfrac12$; a source with $R_g = Z_0$ launches $\lvert V^+\rvert = \lvert\tilde V_g\rvert/2$;
- chart readings are good to about 0.02: check by the formula when there is time.

The traps lecture by lecture are in each lecture page's *Recipe and traps* section: [[4-transmission-lines/31-periodic-oscillations-in-lossless-tl-circuits#9-recipe-and-traps-this-sites|31]] · [[4-transmission-lines/32-input-impedance-and-microwave-resonators#13-recipe-and-traps-this-sites|32]] · [[4-transmission-lines/33-half-wave-and-quarter-wave-transformers#10-recipe-and-traps-this-sites|33]] · [[4-transmission-lines/34-line-termination#9-recipe-and-traps-this-sites|34]] · [[4-transmission-lines/35-smith-chart-examples#10-recipe-and-traps-this-sites|35]] · [[4-transmission-lines/36-standing-waves-and-vswr#9-recipe-and-traps-this-sites|36]] · [[4-transmission-lines/37-average-power-and-quarter-wave-matching#10-recipe-and-traps-this-sites|37]].

**The questions on earlier material.** Their types and traps: [[exams/exam-1#problem-types-and-traps|Exam 1]] (six types) · [[exams/exam-2#problem-types-and-traps|Exam 2]] (eleven types) · [[exams/exam-3#problem-types-and-traps|Exam 3]] (ten types). With only one question from each, the types that recur most are the best bets: a field given by a formula and the composite sphere or slab (Exam 1); Ampère's law with sheets and solenoids, and induced emf with voltmeters (Exam 2); damped waves, reflection, and bounce diagrams on one or two lines (Exam 3).

## Where to practise

- **[[exams/final-practice|Practice final]]:** nine problems in the 6-and-3 split, folded solutions.
- **Practice bank:** sets [[practice/31-resonances-of-line-segments|31]] · [[practice/32-stubs-and-input-impedance|32]] · [[practice/33-half-and-quarter-wave-transformers|33]] · [[practice/34-line-impedance-and-reflection-coefficient|34]] · [[practice/35-smith-chart-examples|35]] · [[practice/36-vswr|36]] · [[practice/37-quarter-wave-matching|37]], eight problems each.
- **Worked twins:** S1 to S5 on [[exams/e3-steady-state-lines#4-worked-twins|Lines in sinusoidal steady state]], and the slide examples written out on the seven lecture pages.
- **Past finals:** [[exams/fe-sum20|Summer 2020 final]], for the questions on earlier material.
- **PrairieLearn** ([[0-toolkit/06-prairielearn-guide#practice-9--final-review-also-the-pools-of-practice-exam-3|guide]]): **Practice 9 · Final review** has nine randomized exam-style questions on Lectures 31–37, one for each of the types A to F above and for the stub and quarter-wave types of past Exam 3 papers, followed by a few questions from each earlier block; **Practice Exam 3** is a timed practice final of nine problems in the 6-and-3 split. For more on the questions on earlier material: **Practice 2** (the FA26 Exam 1 problems), **Practice Exam 1** (Lectures 11–19) and **Practice Exam 2** (Lectures 21–30). One variant of each of the nine Lecture 31–37 questions is worked step by step under [[prairielearn/7-exam-style-lectures-31-37/index|Lectures 31–37: worked variants]].
- **The three earlier blocks:** the *Where to practise* section of each entry: [[exams/exam-1#where-to-practise|Exam 1]] · [[exams/exam-2#where-to-practise|Exam 2]] · [[exams/exam-3#where-to-practise|Exam 3]].

## Sources and checks

The "appeared in" column and the description of the Summer 2020 paper follow the past-exam catalogue kept with the course material (`EXAM-CATALOGUE.md`) and the scan itself. The S1–S5 twins and the practice final's numbers were computed by script and re-derived by a second, independent route; the Lecture 31–37 pages and practice sets were checked the same way.
