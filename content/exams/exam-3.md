---
title: "Exam 3 review"
description: "Exam 3 (Lectures 21–30, built on Lectures 1–20; no Smith chart): scope by lecture, the equation summary and the printed formula page, the past Exam 3 papers with a guide page each, the ten problem types that recur with method pages and worked twins, the earlier tools those problems rely on, and where to practise."
tags: [exams, exam-3]
aliases: ["Exam 3", "Exam 3 review", "midterm-3"]
---

*[[exams/index|Exams]] · Exam 3 · scope: **Lectures 21–30** (up to multi-line circuits), with Lectures 1–20 as background · no Smith chart · previous: [[exams/exam-2|Exam 2]] · next: [[exams/final|the final exam]]*

## What it covered

Exam 3 covers **Lectures 21–30 and Homeworks 8–11**: phasors, lossy media, polarization, reflection, standing waves, line basics, bounce diagrams and lines in cascade, up to multi-line circuits (Lecture 30). There is no Smith chart. Lectures 1–20 are formally in scope, but as background: every Spring and Fall Exam 3 paper on hand is made of post-Exam 2 material, and the earlier lectures come in only as tools inside the new problems ([[#earlier-material-these-problems-use|listed below]]). The format is the usual one: one 4″×6″ card, closed book, no calculators, problems of the length and difficulty of the past papers and the homework.

No calculators shapes the numbers on these papers: $c = 3\times10^8$ m/s, $\eta_0 = 120\pi\ \Omega$, $\epsilon_0 = 10^{-9}/36\pi$ F/m, $\mu_0 = 4\pi\times10^{-7}$ H/m, 3-4-5 triangles, 30° and 45° angles. Leave $\pi$ and square roots in the answer.

### Scope by lecture

| | lectures | what |
|---|---|---|
| **in scope** | 21–30, with HW8–HW11 | phasors, lossy media, polarization, reflection, standing waves, line basics, bounce diagrams, lines in cascade |
| background the new problems use | 1–20, with HW1–HW7 | formally in scope; the pieces that actually come up are listed [[#earlier-material-these-problems-use\|below]]; their own entries are [[exams/exam-1\|Exam 1]] and [[exams/exam-2\|Exam 2]] |
| **after its scope** | 31–34 and the Smith chart | standing waves and resonances on stubs ([[4-transmission-lines/31-periodic-oscillations-in-lossless-tl-circuits\|Lecture 31]]), input impedance and resonators ([[4-transmission-lines/32-input-impedance-and-microwave-resonators\|Lecture 32]]), half- and quarter-wave transformers ([[4-transmission-lines/33-half-wave-and-quarter-wave-transformers\|Lecture 33]]), line impedance, $\Gamma(d)$ and the Smith chart ([[4-transmission-lines/34-line-termination\|Lecture 34]]) |

- Every Spring and Fall Exam 3 on hand has one problem from Lectures 31–34. The guide pages mark it and link the lecture page that covers it; in this course it is [[exams/final|final-exam]] material.
- **Homework 11** is mapped by set, not problem by problem, in the [[0-toolkit/09-lectures-21-30-summary#12-what-the-homeworks-drilled|summary, §12]].

## Equation summary

- **On this site:** the [[0-toolkit/09-lectures-21-30-summary|Lectures 21–30 equation summary]]. It has the equations of Lectures 21–30 with a sign or direction rule beside each (§1–8), among them the [[0-toolkit/09-lectures-21-30-summary#4-the-two-regimes-and-skin-depth-lecture-23|regime table]] (§4); the earlier tools these problems use (§9); the traps (§10); a short list (§11); what Homeworks 8–11 drilled (§12); and a practice list (§13). Beside it: [[0-toolkit/07-wave-parameters-map|Wave parameters on one page]] for $\alpha$, $\beta$, $\gamma$, $\eta$, $\delta$, $\tau$ and the loss tangent, and the [[0-toolkit/08-waves-in-media-figures|figure reference]].
- **The printed formula page:** `Lecture/329_mid3_formula.pdf` in the course folder, two pages, a Spring 2023 version by its file title. The Spring 2017–2019 papers print the constants and the regime table on their own page 2; the Fall 2023 paper prints neither.

| block on the printed page | what it prints | in the summary |
|---|---|---|
| TEM waves in perfect dielectrics | the wave equation; a sheet $\mathbf{J}_s = -J_s(t)\hat x$ at $z = 0$ radiates $E_x = \tfrac\eta2J_s(t\mp z/v_p)$ and $H_y = \pm\tfrac12J_s(t\mp z/v_p)$ for $z\gtrless0$; $v_p = 1/\sqrt{\mu\epsilon}$, $c$, $\eta = \sqrt{\mu/\epsilon}$, $\eta_0 = 120\pi\ \Omega$; $\hat e\times\hat h = \hat v_p$; $\mathbf{S} = \mathbf{E}\times\mathbf{H}$ and Poynting's theorem | §1 and §9 |
| cosinusoidal TEM waves in material media | the damped wave in time and as phasors, with $\mathbf{H}$ behind $\mathbf{E}$ by $\tau$; $\gamma = \alpha+j\beta$ and $\eta = \lvert\eta\rvert e^{j\tau}$ written with $\epsilon-j\sigma/\omega$; $\tau = \tfrac12\tan^{-1}(\sigma/\omega\epsilon)$; $\eta\gamma = j\omega\mu$ and $\gamma/\eta = \sigma+j\omega\epsilon$, solved for $\sigma$, $\mu$ and $\epsilon$; $v_p = \omega/\beta = \lambda f$; the cases $\sigma = 0$, $\sigma/\omega\epsilon\ll1$ and $\sigma/\omega\epsilon\gg1$; $\Gamma = \dfrac{\eta_2-\eta_1}{\eta_2+\eta_1}$ and $\tau = 1+\Gamma$ | §2–4 and §6 |
| guided TEM waves on transmission lines | the telegrapher's equations; $V(z,t)$ and $I(z,t)$ for an impulse source, as sums over the bounces weighted by $\tau_g(\Gamma_L\Gamma_g)^n$; $Z_0 = \sqrt{\mathcal{L}/\mathcal{C}}$; $\tau_g$, $\Gamma_L$, $\Gamma_g$ | §7–8 |
| page 2 | the regime table: $\beta$, $\alpha$, $\lvert\eta\rvert$, $\tau$, $\lambda$, $\delta$ for a perfect dielectric, an imperfect dielectric, a good conductor and a perfect conductor | §4, the same table without the perfect-conductor row |

Not printed on it: the polarization conditions and the handedness rule (§5); the standing wave in front of a mirror and radiation pressure (§6); the time-average $\langle\mathbf{S}\rangle$ formulas (§2–3); the geometric factors of the parallel-plate line and the coax (§7); the junction coefficients of lines in cascade (§8).

## Past papers

Points out of 100, as printed on each paper:

| paper | layout | blank copy | waves in media (L21–26) | line basics (L27) | bounce diagrams (L28–30) | Lectures 31–34 (after this scope) | guide |
|---|---|---|---|---|---|---|---|
| FA23 Exam 3 | 7 questions: four multiple choice, three written | no (solutions only) | 30 | 0 | 54 | 16 | [[exams/e3-fa23\|FA23]] |
| SP19 Exam 3 | 5 written problems, answer boxes | no (solutions only) | 40 | 20 | 25 | 15 | [[exams/e3-sp19\|SP19]] |
| SP18 Exam 3 | 10 multiple choice, 3 written | **yes** | 29 | 6 | 33 | 32 | [[exams/e3-sp18\|SP18]] |
| SP17 Exam 3 | true/false, multiple choice, 4 written | **yes** | 60 | 3 | 26 | 11 | [[exams/e3-sp17\|SP17]] |
| Summer 2017–2020 HE3 | 3 written problems each | no | Lectures 17–25, no transmission lines | — | — | — | [[exams/e3-summer-hour-exams\|Summer papers]] |

Bounce diagrams are a quarter to a half of every Spring and Fall paper, and the waves-in-media problems are the same four or five types each time. These numbers describe those four papers.

**The guides.** [[exams/e3-fa23|FA23 Exam 3]] · [[exams/e3-sp19|SP19 Exam 3]] · [[exams/e3-sp18|SP18 Exam 3]] · [[exams/e3-sp17|SP17 Exam 3]]: problem by problem, what each part asks, the method, the traps, the twins. [[exams/e3-summer-hour-exams|Summer 2017–2020 hour exam 3]]: the four Summer papers by problem type, with one worked twin. The guides do not reproduce the papers or their keys: work from the PDFs in `Exams/e3/`.

**Which to work timed** (closed book, no calculator, one 4″×6″ card):
1. **SP18 Exam 3** first: it has a blank copy. Its Lecture 21–30 part is everything except #1(vi), (viii)–(x) and #4: 68 points, about 50 minutes.
2. **FA23 Exam 3**, #1–#6, second: the most recent, and the heaviest on bounce diagrams. Only the solutions exist, so cover the handwriting.
3. **SP19** (#1–#4) or **SP17** (#1–#5) after that. SP19 has an answer-box layout; SP17 has a blank copy.

The parts left out of that list (SP17 #6; SP18 #1(vi), (viii)–(x) and #4; SP19 #5; FA23 #7) are Lectures 31–34. They are after this exam's scope ([[exams/final|final-exam]] material): each guide links the lecture page that covers its problem, and [[exams/e3-steady-state-lines|Lines in sinusoidal steady state]] has worked twins of them.

The Summer papers have no transmission lines and allowed calculators. Use them as extra drill on polarization and lossy media, not as timed papers.

> [!recipe] Working a past paper
> 1. Timer on, everything closed except a 4″×6″ card of your own. Write units and a direction on every answer.
> 2. Grade against the official solution. The guide pages here do not repeat the keys.
> 3. Sort each lost point: *did not know the equation* (→ the [[0-toolkit/09-lectures-21-30-summary|summary]], then your card), *set it up wrong* (→ the type's method below and its twin), *sign or arithmetic* (→ [[0-toolkit/09-lectures-21-30-summary#10-the-traps-that-cost-the-most-points|the traps]]).
> 4. Redo the missed parts the next day without looking.

## Problem types and traps

Past third exams are built from the same ten problem types, year after year. Each has a method that can be learned as a procedure, and each has worked twins here.

Each row: where the type appeared (S = Summer hour exam 3, FE = Summer 2020 final), the page that teaches the method, and twins: problems of the same type with new numbers and full solutions.

| # | type | appeared in | method | twins |
|---|---|---|---|---|
| 1 | **Decode a damped wave:** $\alpha$, $\beta$, $\gamma$, $\lambda$, $v_p$, $\eta$, then $\mathbf{H}$ | SP17 #3 (27 pts), SP19 #1 (25 pts), S18 #1b | [[concepts/propagation-constant\|Propagation constant]], [[0-toolkit/07-wave-parameters-map\|parameter map]] | [[practice/22-damped-waves-in-conducting-media#223-reading-a-damped-wave\|22.3]], [[practice/22-damped-waves-in-conducting-media#229-decoding-a-wave-toward-minus-y\|22.9]], [[practice/22-damped-waves-in-conducting-media#2210-two-components-in-a-magnetic-medium\|22.10]], [[problems/decoding-a-damped-wave\|worked]] |
| 2 | **Regimes and skin depth:** classify by $\sigma/\omega\epsilon$, then $\delta$, $\lambda$, power against depth | SP17 #1a, #2(i); SP18 #1(i); SP19 #1d–e; FA23 #1(b), #6; S17 #2b; S18, S19 #3b; S20 #3 | [[concepts/loss-tangent\|Loss tangent]], [[concepts/skin-depth\|Skin depth]] | [[practice/23-imperfect-dielectrics-and-good-conductors#232-inside-a-good-conductor\|23.2]], [[practice/23-imperfect-dielectrics-and-good-conductors#233-regimes-true-or-false\|23.3]], [[practice/23-imperfect-dielectrics-and-good-conductors#235-power-against-depth-in-seawater\|23.5]], [[practice/23-imperfect-dielectrics-and-good-conductors#236-wavelength-and-depth-measured-underground\|23.6]], [[practice/23-imperfect-dielectrics-and-good-conductors#239-down-into-a-deep-lake\|23.9]] |
| 3 | **Polarization:** name it, or find the condition for circular | SP17 #4c; SP18 #1(iii), (iv); SP19 #3a; FA23 #1(a), #2; S17 #2a; S18 #3a; S19 #1a, #3a; FE #4 | [[concepts/wave-polarization\|Wave polarization]] | [[practice/24-group-velocity-and-polarization#243-name-four-polarizations\|24.3]], [[practice/24-group-velocity-and-polarization#244-true-or-false-on-one-wave\|24.4]], [[practice/24-group-velocity-and-polarization#248-starting-from-h\|24.8]], [[practice/24-group-velocity-and-polarization#249-building-a-right-circular-wave\|24.9]], [[practice/24-group-velocity-and-polarization#2410-a-wave-with-a-free-phase\|24.10]] |
| 4 | **Phasors, the partner field, $\langle\mathbf{S}\rangle$** | SP17 #2(iii), #4a–b; S19 #1a; S20 #1a | [[concepts/phasors\|Phasors]], [[concepts/time-average-power\|Time-average power]] | [[practice/21-phasors-and-monochromatic-waves#214-which-electric-field\|21.4]], [[practice/21-phasors-and-monochromatic-waves#217-partner-fields-on-three-axes\|21.7]], [[practice/20-poynting-theorem-and-power#206-split-then-add\|20.6]], [[problems/phasors-e-and-power-from-a-given-h\|worked]] |
| 5 | **Reflection at an interface:** $\Gamma$, $\tau$, work back from the transmitted wave, a mirror | SP17 #2(iv); SP18 #2 (20 pts); SP19 #3b; S17 #3 | [[concepts/reflection-and-transmission\|Reflection and transmission]] | [[practice/25-reflection-and-transmission#251-four-interfaces\|25.1]], [[practice/25-reflection-and-transmission#253-into-a-good-conductor\|25.3]], [[practice/25-reflection-and-transmission#259-out-of-the-glass\|25.9]], [[practice/25-reflection-and-transmission#2512-identifying-a-material\|25.12]], [[practice/25-reflection-and-transmission#2511-a-circular-wave-on-a-mirror\|25.11]] |
| 6 | **Standing-wave concept items** | SP17 #1b–c; SP19 #3c; FA23 #1(c), (d) | [[concepts/standing-waves\|Standing waves]] | [[practice/26-standing-waves-and-radiation-pressure#262-standing-waves-true-or-false\|26.2]], [[practice/26-standing-waves-and-radiation-pressure#263-travelling-standing-or-both\|26.3]], [[practice/26-standing-waves-and-radiation-pressure#269-is-it-a-standing-wave\|26.9]] |
| 7 | **Line basics:** $Z_0$ of a parallel-plate line, fields ↔ $V$, $I$, plate charges and currents, $V/I = \pm Z_0$ | SP17 #2(ii); SP18 #1(ii), (v); SP19 #2 (20 pts) | [[4-transmission-lines/27-guided-tem-waves-on-transmission-lines\|Lecture 27]], [[concepts/characteristic-impedance\|Characteristic impedance]] | [[practice/27-transmission-line-basics#271-strip-line-parameters\|27.1]], [[practice/27-transmission-line-basics#272-telegraphers-equations-true-or-false\|27.2]], [[practice/27-transmission-line-basics#273-charges-and-currents-on-turned-plates\|27.3]], [[practice/27-transmission-line-basics#279-a-pulse-on-a-coax\|27.9]], [[practice/28-bounce-diagrams#282-line-conventions\|28.2]] |
| 8 | **Bounce diagram on one line:** three coefficients, $V$ and $I$ diagrams, end-voltage plots, snapshots, steady state | SP17 #5 (20 pts); SP18 #3 (30 pts); FA23 #5 (24 pts); FE #5 | [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams\|Lecture 28]], [[4-transmission-lines/29-bounce-diagram-examples\|Lecture 29]], [[concepts/bounce-diagram\|Bounce diagram]] | [[practice/28-bounce-diagrams#281-three-coefficients\|28.1]], [[practice/28-bounce-diagrams#289-voltage-and-current-diagrams\|28.9]], [[practice/28-bounce-diagrams#2810-a-pulse-into-a-resistive-load\|28.10]], [[practice/29-bounce-diagram-examples#296-both-ends-of-a-short-line\|29.6]], [[practice/29-bounce-diagram-examples#299-one-sine-cycle-on-a-mismatched-line\|29.9]] |
| 9 | **Read a line from its pulses:** find $R_g$, $R_L$, $v$ from what a probe sees (time-domain reflectometry) | SP17 #2(v), (vi); FA23 #4 (18 pts); Lecture 30 slides, Example 3 | [[concepts/bounce-diagram\|Bounce diagram]], [[4-transmission-lines/30-multi-line-circuits#2-a-bounce-diagram-across-two-lines\|Lecture 30 §2]] | [[practice/29-bounce-diagram-examples#298-one-pulse-and-nothing-else\|29.8]], [[practice/30-multi-line-circuits#3010-locating-a-splice-by-its-echoes\|30.10]], [[problems/reading-a-line-from-two-pulses\|worked]] |
| 10 | **Lines in cascade:** junction $\Gamma$ and $\tau$ for voltage and current, timing, diagram across two or three lines | SP18 #1(vii); SP19 #4 (25 pts); FA23 #3 (12 pts); Lecture 30 slides, Example 1 | [[4-transmission-lines/30-multi-line-circuits\|Lecture 30]] | [[practice/30-multi-line-circuits#301-coefficients-both-ways\|30.1]], [[practice/30-multi-line-circuits#303-no-echo-toward-the-source\|30.3]], [[practice/30-multi-line-circuits#308-three-sections-and-the-first-echoes\|30.8]], [[practice/30-multi-line-circuits#309-two-lines-and-a-mismatched-source\|30.9]] |

**After Exam 3's scope.** Every Spring and Fall Exam 3 on hand also has a problem on stubs, resonances or quarter-wave sections (SP17 #6; SP18 #1(vi), (viii)–(x), #4; SP19 #5; FA23 #7). That is Lectures 31–34, final-exam material: [[exams/e3-steady-state-lines|Lines in sinusoidal steady state]], [[4-transmission-lines/31-periodic-oscillations-in-lossless-tl-circuits|Lecture 31]], [[4-transmission-lines/32-input-impedance-and-microwave-resonators|Lecture 32]], [[4-transmission-lines/33-half-wave-and-quarter-wave-transformers|Lecture 33]], [[4-transmission-lines/34-line-termination|Lecture 34]], and the [[exams/final|final exam]] entry.

**The traps.** The fifteen sign, factor and direction rules that cost the most points on these types, and four earlier-lecture slips that still cost points here, are in the [[0-toolkit/09-lectures-21-30-summary#10-the-traps-that-cost-the-most-points|summary, §10]]. Each guide page lists the traps of its own problems. Two slips in the official keys (SP18 #3(d), SP19 #1(d)) are on the [[0-toolkit/04-errata-in-the-course-materials#past-exam-3-solution-keys|errata page]].

### Earlier material these problems use

The ten types above are post-Exam 2 problems, but they are built with tools from before it. These are the ones that actually appear inside them. If one feels shaky, the linked section is a ten-minute read.

| tool from earlier | where the new problems use it | where it is explained |
|---|---|---|
| $\mathbf{H} = \hat u\times\mathbf{E}/\eta$, $\mathbf{E} = \eta\,\mathbf{H}\times\hat u$, with $\mathbf{E}\times\mathbf{H}$ along the travel | every wave problem: types 1, 3, 4, 5 | [[3-maxwell-and-waves/18-the-wave-equation-and-plane-tem-waves#5-h-from-e-the-intrinsic-impedance\|Lecture 18 §5]], [[concepts/intrinsic-impedance\|Intrinsic impedance]] |
| $v = 1/\sqrt{\mu\epsilon}$, $\eta = \sqrt{\mu/\epsilon}$, and $\epsilon_r$ from a measured speed | types 1, 5, 7, 9 | [[concepts/plane-waves\|Plane waves]] |
| reading $f(t\mp z/v)$: direction, a record at one place, a snapshot at one time | bounce-diagram plots and snapshots, type 8 | [[3-maxwell-and-waves/18-the-wave-equation-and-plane-tem-waves#6-reading-a-wave\|Lecture 18 §6]] |
| a current sheet radiates $\mathbf{E} = -\tfrac\eta2\mathbf{J}_s(t-\lvert\xi\rvert/v)$ to both sides | polarization built from two sheets (HW10 #4), HW9 #2 and #5 | [[concepts/current-sheet-radiation\|Current-sheet radiation]] |
| $\mathbf{S} = \mathbf{E}\times\mathbf{H}$, $\langle\cos^2\rangle = \tfrac12$, $\mathbf{J}\cdot\mathbf{E}$ | power against depth, power of a circular wave, power on a line: types 1, 2, 4, 7 | [[concepts/time-average-power\|Time-average power]], [[concepts/poynting-theorem\|Poynting's theorem]] |
| boundary conditions: tangential $\mathbf{E}$ and $\mathbf{H}$ continuous; at a perfect conductor $\rho_s = \hat n\cdot\mathbf{D}$, $\mathbf{J}_s = \hat n\times\mathbf{H}$ | $\Gamma$ and $\tau$, the mirror, plate charges and currents: types 5, 6, 7 | [[3-maxwell-and-waves/16-charge-conservation-displacement-current-and-maxwells-equations#4-boundary-conditions--same-for-dynamics\|Lecture 16 §4]], [[concepts/boundary-conditions\|Boundary conditions]] |
| conduction current $\sigma\mathbf{E}$ against displacement current $\partial\mathbf{D}/\partial t$ | the loss tangent, type 2 | [[concepts/displacement-current\|Displacement current]] |
| $\mathcal{L}$ and $\mathcal{C}$ per metre of parallel plates and of a coax, $\mathcal{L}\mathcal{C} = \mu\epsilon$ | $Z_0$ and $v$ of a line, type 7 | [[concepts/transmission-line-parameters\|Line parameters]] |
| a voltage divider, a Thévenin source, the DC steady state of a resistive circuit | $\tau_g$ and the $t\to\infty$ check of every bounce diagram, types 8–10 | [[4-transmission-lines/28-distributed-circuits-and-bounce-diagrams\|Lecture 28]] |

These are collected, with their equations, in the [[0-toolkit/09-lectures-21-30-summary#9-tools-from-earlier-lectures-that-these-problems-use|summary, §9]].

Anything from Lectures 1–20 is formally in scope. For more than the table: the [[exams/exam-2|Exam 2 review]] and its [[0-toolkit/05-lectures-11-20-summary|equation summary]] have Lectures 11–20, and the [[exams/exam-1|Exam 1 review]] has Lectures 1–10 on one screen and a worked twin of each FA26 Exam 1 problem.

## Where to practise

- **Practice bank:** sets [[practice/21-phasors-and-monochromatic-waves|21]] · [[practice/22-damped-waves-in-conducting-media|22]] · [[practice/23-imperfect-dielectrics-and-good-conductors|23]] · [[practice/24-group-velocity-and-polarization|24]] · [[practice/25-reflection-and-transmission|25]] · [[practice/26-standing-waves-and-radiation-pressure|26]] · [[practice/27-transmission-line-basics|27]] · [[practice/28-bounce-diagrams|28]] · [[practice/29-bounce-diagram-examples|29]] · [[practice/30-multi-line-circuits|30]], twelve problems each. The summary's [[0-toolkit/09-lectures-21-30-summary#13-the-practice-list|practice list]] picks two to five per lecture and marks the ones modelled on a past paper; all of those are collected on the [[practice/index#modelled-on-past-exams|practice hub]].
- **Worked problems** (full write-ups): [[problems/phasors-e-and-power-from-a-given-h|phasors, E and power from a given H]] · [[problems/decoding-a-damped-wave|decoding a damped wave]] · [[problems/a-radio-wave-into-moist-ground|a radio wave into moist ground]] · [[problems/two-sheets-a-quarter-wave-apart|two sheets a quarter wave apart]] · [[problems/working-back-from-a-transmitted-wave|working back from a transmitted wave]] · [[problems/a-circular-wave-meets-a-mirror|a circular wave meets a mirror]] · [[problems/a-backward-pulse-on-a-parallel-plate-line|a backward pulse on a parallel-plate line]] · [[problems/reading-a-line-from-two-pulses|reading a line from two pulses]] · [[problems/a-ramp-pulse-meets-its-echo|a ramp pulse meets its echo]] · [[problems/echoes-trapped-on-the-second-line|echoes trapped on the second line]].
- **Homework:** HW8–HW10 problem by problem and HW11 by set in the [[0-toolkit/09-lectures-21-30-summary#12-what-the-homeworks-drilled|summary, §12]]; the [[homework/hw8-waves-in-free-space|HW8 companion]] has a parallel example for each HW8 problem.
- **PrairieLearn** ([pl.vops.ch](https://pl.vops.ch), randomized and graded at once; see the [[0-toolkit/06-prairielearn-guide|guide]]): [[0-toolkit/06-prairielearn-guide#practice-7--concept-checks-lectures-2030|Practice 7]], one concept question per lecture for Lectures 20–30; [[0-toolkit/06-prairielearn-guide#practice-8--exam-style-problems-lectures-2130-also-the-pools-of-practice-exam-2|Practice 8]], ten exam-style problems that follow the types above, untimed; and **Practice Exam 2**, five problems drawn from pools under a 75-minute timer ([[0-toolkit/06-prairielearn-guide#3-the-assessments|how it is set up]]).

## Sources and checks

- **The papers were re-solved by script** before their guides were written (83 checks covering the computed parts of the four Spring and Fall papers and the four Summer papers; bounce-diagram parts by a time-domain simulation of the line). Concept items with no number to compute were checked by reading, and the 2019 conflict paper was read but not re-solved. 81 of the 83 agree with the official keys. Two are slips in the keys, shown on the guide pages and listed in the [[0-toolkit/04-errata-in-the-course-materials#past-exam-3-solution-keys|errata]]: the load-end level in SP18 #3(d), and an intermediate factor in SP19 #1(d) that does not change its boxed answer.
- **The twins** on the steady-state and Summer pages were computed by script and re-derived by a second route (line simulation, the spectrum of a ringing line, a lumped-ladder model): 52 checks, all passing.
- Twins that link into the [[practice/index|practice bank]] were checked when the bank was built, each by its author's script and by an independent re-solution.
- The guides describe what each problem asks and how to do it. They do not reproduce the papers or their keys: work from the PDFs in `Exams/`.
