---
title: "Final exam"
description: "The ECE 329 final, Tuesday, December 15, 2026, 8:00 AM. By the student's own note, six of nine questions are on the Smith chart and complex impedance (Lectures 31–37) and three are Exam 1, Exam 2 and Exam 3 problems. The entry has the scope lecture by lecture, the equation summaries, the past papers with a guide to the Summer 2020 final and a practice final built to the 6-and-3 split, the problem types and traps, where to practise, and a day-by-day plan for December 6–15."
tags: [exams, final-exam]
aliases: ["Final exam review"]
---

*[[exams/index|Exams]] · Final exam · **Tuesday, December 15, 2026, 8:00 AM** · before it: [[exams/midterm-3|Midterm 3]] · [[exams/final-practice|practice final]] · [[0-toolkit/10-final-summary|Lectures 31–37 on one page]]*

## What is known

| | status | detail |
|---|---|---|
| date and time | from the student (December 5) | **Tuesday, December 15, 2026, 8:00 AM** |
| room, length, rules, formula page | **not known** | no announcement is in the course folder; see the course page |
| the questions | from the student's own note | nine; six "smith chart related", three from the midterms (quoted below) |
| weighting | not known | the note does not say whether the nine questions carry equal points |

> [!quote] The student's own note (`examreview.txt` in the course folder)
> "6 of 9 final exam questions will be smith chart related (Complex impedence)"
>
> "Other 3 will be exam 1, exam 2, exam 3 problems."
>
> "Exam 3 will be up to multi-line only."

The three lines are the student's note, quoted as written; no announcement text is in the course folder. The third line also describes Midterm 3, whose scope ended at multi-line circuits, Lecture 30 ([[exams/midterm-3#what-it-covered|Midterm 3]]). Read with the second line, the final's "exam 3" question most likely stays within Lectures 21–30, but the note does not say so in so many words.

**Is it cumulative?** By the note, yes, but lightly: three of nine questions go back to the three midterms, presumably one each, and six are on the material after Midterm 3. This entry plans for exactly that. If the course page says something different, the course page wins.

### Scope by lecture

| block | lectures | questions, by the note | review entry | equation summary |
|---|---|---|---|---|
| lines in sinusoidal steady state, the Smith chart | 31–37 | **6 of 9** | this page, Lectures [[4-transmission-lines/31-periodic-oscillations-in-lossless-tl-circuits\|31]]–[[4-transmission-lines/37-average-power-and-quarter-wave-matching\|37]] | [[0-toolkit/10-final-summary\|Lectures 31–37 on one page]] |
| electrostatics, Exam 1 material | 1–10 | 1 of 9 (if one each) | [[exams/midterm-1\|Midterm 1 review]] | [[exams/midterm-1#equation-summary\|Lectures 1–10 on one screen]] |
| magnetostatics, induction, Maxwell, waves, Exam 2 material | 11–20 | 1 of 9 | [[exams/midterm-2\|Midterm 2 review]] | [[0-toolkit/05-midterm-2-summary\|Midterm 2 summary]] |
| waves in media, reflection, lines in the time domain, Exam 3 material | 21–30 | 1 of 9 | [[exams/midterm-3\|Midterm 3 review]] | [[0-toolkit/09-midterm-3-summary\|Midterm 3 summary]] |
| single-stub matching | 38 | not known | no page: only a blank deck is in the folder | — |

Lecture 38's deck (`Blank notes/Lect38-Single Stub_Matching.pdf`) is in the course folder without ink. If it was taught before the final, a stub-matching question would count as "smith chart related"; the nearest material on this site is the stub and admittance work of [[4-transmission-lines/32-input-impedance-and-microwave-resonators|Lecture 32]], [[4-transmission-lines/35-smith-chart-examples|Lecture 35]] (a shunt-connected line) and problem 5 of the [[exams/final-practice|practice final]].

Where the six "smith chart related" questions live:

| part of the note | where it lives on this site |
|---|---|
| "smith chart related (Complex impedence)" | Lectures [[4-transmission-lines/31-periodic-oscillations-in-lossless-tl-circuits\|31]], [[4-transmission-lines/32-input-impedance-and-microwave-resonators\|32]], [[4-transmission-lines/33-half-wave-and-quarter-wave-transformers\|33]], [[4-transmission-lines/34-line-termination\|34]], [[4-transmission-lines/35-smith-chart-examples\|35]], [[4-transmission-lines/36-standing-waves-and-vswr\|36]], [[4-transmission-lines/37-average-power-and-quarter-wave-matching\|37]]; the topic pages [[concepts/smith-chart\|Smith chart]], [[concepts/line-impedance-and-reflection-coefficient\|Line impedance and Γ(d)]], [[concepts/vswr\|VSWR]] and [[concepts/impedance-matching\|impedance matching]]; practice sets [[practice/31-resonances-of-line-segments\|31]], [[practice/32-stubs-and-input-impedance\|32]], [[practice/33-half-and-quarter-wave-transformers\|33]], [[practice/34-line-impedance-and-reflection-coefficient\|34]], [[practice/35-smith-chart-examples\|35]], [[practice/36-vswr\|36]], [[practice/37-quarter-wave-matching\|37]] |
| the "exam 1" problems | [[exams/midterm-1\|Midterm 1 review]] (Lectures 1–10) |
| the "exam 2" problems | [[exams/midterm-2\|Midterm 2 review]] (Lectures 11–20) |
| the "exam 3" problems | [[exams/midterm-3\|Midterm 3 review]] (Lectures 21–30) |

## Equation summary

**Lines in sinusoidal steady state and the Smith chart:** [[0-toolkit/10-final-summary|Final — equation summary for Lectures 31–37]], one page: the line from the load, stubs and resonances, the four moves on the chart, VSWR and the extremes, power and the quarter-wave match, and the traps. The relations most problems need:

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

**The three midterms.** [[exams/midterm-1#equation-summary|Lectures 1–10 on one screen]] · [[0-toolkit/05-midterm-2-summary|Midterm 2 equation summary]] (Lectures 11–20) · [[0-toolkit/09-midterm-3-summary|Midterm 3 equation summary]] (Lectures 21–30).

**Printed formula page.** None for the final is in the course folder. The folder has printed pages from earlier midterms (`Lecture/329_mid1_formula.pdf`, `329_mid2_formula.pdf`, `329_mid3_formula.pdf`), described on the three midterm entries; whether anything is handed out with the final is not known.

## Past papers

- **[[exams/final-practice|Practice final]]** (this site's, December 5): nine problems in the note's split, six Smith-chart problems and one each from the Exam 1, 2 and 3 material, with folded solutions checked twice. Work it timed, as the last full rehearsal.
- **The only past final on hand** is the Summer 2020 one (`Exams/329sum20FEsol.pdf`), now with a guide: **[[exams/fe-sum20|Summer 2020 final — guide and twins]]**. Five 25-point problems on the scan; whether that is the whole paper is not known. It has **no Smith-chart problem**, so it is practice for the three "exam 1, 2, 3" questions only: a potential and plates around a charged sheet (Lectures 5–8); a wire inside a solenoid on a magnetic rod (12, 13, 17); a plane wave with its emf and voltmeters (14, 18); two current sheets and the polarization (19–24); an impulse bounce diagram (28–29).
- **No past paper in the course folder has a Smith-chart, VSWR or matching question.** The chart practice on this site is the slide examples on the Lecture 31, 32 and 34–37 pages, practice sets 34–37, and the practice final.
- **Past Exam 3 papers** each have one problem on Lectures 31–34, which came after FA26 Midterm 3: [[exams/e3-sp17#6-a-shorted-line-in-series-with-a-resistor-11-points|SP17 #6]], [[exams/e3-sp18#1-ten-multiple-choice-items-30-points|SP18 #1(vi), (viii)–(x)]] and [[exams/e3-sp18#4-a-line-in-series-with-a-resistor-20-points|#4]], [[exams/e3-sp19#5-resonances-from-two-measurements-15-points|SP19 #5]], [[exams/e3-fa23#7-resonances-and-standing-wave-shapes-16-points|FA23 #7]]. Each guide gives the method and the twins.
- **Past papers of the three midterms:** [[exams/midterm-1#past-papers|Exam 1 papers]] · [[exams/midterm-2#past-papers|Exam 2 papers]] · [[exams/midterm-3#past-papers|Exam 3 papers]], with the guides.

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

**The traps** for Lectures 31–37, in one list (the full list with the reasons is §5 of the [[0-toolkit/10-final-summary#5-the-traps|equation summary]]):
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

**The three midterm questions.** Their types and traps: [[exams/midterm-1#problem-types-and-traps|Midterm 1]] (six types) · [[exams/midterm-2#problem-types-and-traps|Midterm 2]] (eleven types) · [[exams/midterm-3#problem-types-and-traps|Midterm 3]] (ten types). With only one question from each, the types that recur most are the best bets: a field given by a formula and the composite sphere or slab (Exam 1); Ampère's law with sheets and solenoids, and induced emf with voltmeters (Exam 2); damped waves, reflection, and bounce diagrams on one or two lines (Exam 3).

## Where to practise

- **[[exams/final-practice|Practice final]]:** nine problems in the note's split, folded solutions.
- **Practice bank:** sets [[practice/31-resonances-of-line-segments|31]] · [[practice/32-stubs-and-input-impedance|32]] · [[practice/33-half-and-quarter-wave-transformers|33]] · [[practice/34-line-impedance-and-reflection-coefficient|34]] · [[practice/35-smith-chart-examples|35]] · [[practice/36-vswr|36]] · [[practice/37-quarter-wave-matching|37]], eight problems each.
- **Worked twins:** S1 to S5 on [[exams/e3-steady-state-lines#4-worked-twins|Lines in sinusoidal steady state]], and the slide examples written out on the seven lecture pages.
- **Past finals:** [[exams/fe-sum20|Summer 2020 final]], for the three midterm questions.
- **PrairieLearn** ([[0-toolkit/06-prairielearn-guide#practice-9--final-review-also-the-pools-of-practice-exam-3|guide]]): **Practice 9 · Final review** has nine randomized exam-style questions on Lectures 31–37, one for each of the types A to F above and for the stub and quarter-wave types of past Exam 3 papers, followed by a few questions from each midterm block; **Practice Exam 3** is a timed practice final of nine problems in the note's split (its 180-minute timer is an assumption). Both were added on December 12. For more on the three midterm questions: **Practice 1** (Exam 1 problems), **Practice Exam 1** (Midterm 2) and **Practice Exam 2** (Midterm 3). One variant of each of the nine Lecture 31–37 questions is worked step by step under [[prairielearn/7-final/index|Final review: worked variants]].
- **The three midterms:** the *Where to practise* section of each entry: [[exams/midterm-1#where-to-practise|Midterm 1]] · [[exams/midterm-2#where-to-practise|Midterm 2]] · [[exams/midterm-3#where-to-practise|Midterm 3]].

### A plan for December 6–15

This exam is at 8:00 AM on December 15, and the ECE 310 final is the same day at 1:30 PM; CS 374 is on Friday, December 11, at 8:00 AM. The plan front-loads the Smith chart, keeps December 9–11 light for CS 374, and leaves the afternoon of December 14 for ECE 310. Each day is about two hours of ECE 329 unless it says otherwise; the plan is a suggestion, not anything from the course.

| day | ECE 329 work | why then |
|---|---|---|
| **Sun Dec 6** | Read the [[0-toolkit/10-final-summary\|equation summary]] once. Lecture 34 §7 (the chart's five steps), then practice set 34. | the chart's mechanics carry all six questions |
| **Mon Dec 7** | Lecture 35's four examples with a printed chart; practice set 35 (35.2, 35.4–35.7). | types A, B, E, F |
| **Tue Dec 8** | Lecture 36 and set 36; Lecture 37 and set 37. | types C and D |
| **Wed Dec 9** | 30 minutes: Lectures 31–33 via [[exams/e3-steady-state-lines\|Lines in sinusoidal steady state]] (stubs, resonances, quarter-wave rules). | CS 374 week |
| **Thu Dec 10** | 20 minutes: redo two chart problems you missed, nothing new. | CS 374 tomorrow |
| **Fri Dec 11** | CS 374 at 8:00 AM. Evening, if you have energy: the [[exams/fe-sum20\|Summer 2020 final]] #1 and #5 (one Exam 1, one Exam 3 problem), untimed. | |
| **Sat Dec 12** | **The [[exams/final-practice\|practice final]], timed** (about three hours), then grade it with the three piles of *How to work one* above. | the full rehearsal, with two days left to fix what it shows |
| **Sun Dec 13** | Morning: fix the practice final's piles (twins from the tables above). Afternoon: one problem type per midterm from the three entries (the types named under *The three midterm questions*). Rest of the day: ECE 310. | |
| **Mon Dec 14** | Morning only: the equation summary from memory on a blank page, then check it; redo any problem from the practice final you got wrong. Afternoon and evening: ECE 310. Early night. | two exams tomorrow |
| **Tue Dec 15** | ECE 329 at 8:00 AM. Bring a printed Smith chart only if the course allows it (see the course page). Between the two exams: food, a walk, then ECE 310's summary, not ECE 329. | |

## Sources and checks

The date and time are from the student (December 5). The three quoted lines are from `examreview.txt`, the student's own note in the course folder; this page adds nothing to them about the exam itself, and the plan is this site's suggestion. The "appeared in" column and the description of the Summer 2020 paper follow the past-exam catalogue kept with the course material (`EXAM-CATALOGUE.md`) and the scan itself. The S1–S5 twins are computed in `tools/build14/checks/twins.py` and re-derived in `review_twins.py`; the practice final's numbers are computed in `tools/build18/checks/practice_final.py` and re-derived by a second route in `review_practice_final.py`; the Lecture 31–37 pages and practice sets have their own checks ([[4-transmission-lines/index|Unit 4]]).
