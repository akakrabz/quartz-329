---
title: "Midterm 1 review"
description: "Midterm 1 of Fall 2026 (FA26 Exam 1, September 21; Lectures 1–10): what it covered and its four problems, Lectures 1–10 on one screen and the printed formula page, the past Exam 1 papers on hand, the six problem types that recur on them with method pages and twins, the traps, and where to practise: practice sets 2–10, the worked twins, the homework map and the PrairieLearn sets."
tags: [exams, exam-1]
aliases: ["Exam 1", "Exam 1 review"]
---

*[[exams/index|Exams]] · Midterm 1 (the paper is titled "Exam 1") · held September 21, 2026 · scope: Lectures 1–10 · one 4″×6″ handwritten card, closed book, no calculators · after it: [[exams/midterm-2|Midterm 2]]*

## What it covered

FA26 Exam 1 was held on September 21, 2026, from 7:00 to 8:15 pm. It covered **Lectures 1–10**, electrostatics from Coulomb's law to capacitance and conductance ([[1-electrostatics/index|Unit 1]]); the homeworks of that period are HW1–HW4. Lecture 11, the Lorentz–Drude models, came after it and belonged to [[exams/midterm-2|Midterm 2]].

| | status | detail |
|---|---|---|
| rules | from the cover page | closed book and closed notes, no calculators, one 4″×6″ index card of handwritten notes; reasoning shown for each answer, units wherever appropriate |
| length | from the cover page | 75 minutes, four problems, 100 points |
| the paper | on hand | the solution scan is in the course folder (`Exams/e1/329fa26_exam1_solutions.pdf`); no blank copy |
| formula page | **not recorded** | a printed Midterm 1 formula page is in the course folder; what it prints is under [[#equation-summary\|Equation summary]] |

The four problems, and the worked twin of each (same structure, different numbers):

| # | points | what it asked | lectures | worked twin |
|---|---|---|---|---|
| 1 | 25 | a field given by a formula: its curl, its potential, the charge density, a line integral | 4, 5 | [[problems/curl-potential-and-charge-from-a-field\|Curl, potential, and charge from a given field]] |
| 2 | 21 | a slab with a non-uniform charge density: the charge per unit area, $\mathbf{E}$ inside and outside by Gauss's law, the potential at a point outside | 3, 5 | [[problems/charged-slab-with-a-power-law-profile\|Charged slab with a non-uniform profile]] |
| 3 | 24 | the field on one side of a dielectric interface: $\mathbf{E}$ on the other side, then $\mathbf{D}$ and $\mathbf{P}$ on both | 6, 8, 9 | [[problems/fields-across-a-dielectric-interface\|Fields across a dielectric interface]] |
| 4 | 30 | a coax with two dielectric layers: $\mathbf{D}$, $\mathbf{E}$, the charge on the outer conductor, the voltage, the capacitance per unit length | 3, 8, 9, 10 | [[problems/two-layer-coaxial-capacitor\|Two-layer coaxial capacitor]] |

## Equation summary

- **On this site:** no separate summary page was written for Midterm 1. The table below has Lectures 1–10 on one screen. For more, the [[1-electrostatics/index|Unit 1 page]] lists the key results lecture by lecture, and the toolkit has the [[0-toolkit/01-coordinates-and-differential-elements|coordinates and differential elements]], the [[0-toolkit/02-vector-calculus-cheatsheet|vector calculus cheat sheet]] and the [[0-toolkit/03-units-and-constants|units and constants]].

| tool | equations | lecture |
|---|---|---|
| Coulomb, superposition | $\mathbf{E} = \dfrac{Q}{4\pi\epsilon_0R^2}\hat R$, $\hat R$ from the charge to the field point; fields add as vectors | [[1-electrostatics/02-coulombs-law-superposition-and-gauss\|L2]] |
| Gauss's law | $\oint_S\mathbf{D}\cdot d\mathbf{S} = Q_{\text{enc}}$; point $D_r = \dfrac{Q}{4\pi r^2}$; line $D_r = \dfrac{\rho_l}{2\pi r}$; sheet $D = \dfrac{\rho_s}{2}$ on each side | [[1-electrostatics/03-gauss-law-at-work\|L3]] |
| … inside uniform charge | slab (from the mid-plane) $D_x = \rho x$; cylinder $D_r = \dfrac{\rho r}{2}$; sphere $D_r = \dfrac{\rho r}{3}$; outside, use the total charge | [[1-electrostatics/03-gauss-law-at-work\|L3]] |
| divergence and curl | $\rho = \nabla\cdot\mathbf{D}$; a static $\mathbf{E}$ must have $\nabla\times\mathbf{E} = 0$ | [[1-electrostatics/04-divergence-and-curl\|L4]] |
| potential | $V(b)-V(a) = -\displaystyle\int_a^b\mathbf{E}\cdot d\mathbf{l}$; $\mathbf{E} = -\nabla V$; point charge $V = \dfrac{Q}{4\pi\epsilon_0R}$ | [[1-electrostatics/05-curl-free-fields-and-the-electrostatic-potential\|L5]] |
| Poisson, Laplace | $\nabla^2V = -\rho/\epsilon$; with no charge: $V$ linear between plates, $\propto\ln r$ in a coax, $\propto1/r$ between spheres | [[1-electrostatics/07-poisson-and-laplace\|L7]] |
| conductors | static: $\mathbf{E} = 0$ inside, one potential; $\mathbf{J} = \sigma\mathbf{E}$; relaxation $\rho = \rho_0e^{-\sigma t/\epsilon}$ | [[1-electrostatics/08-conductors-dielectrics-and-polarization\|L8]] |
| dielectrics | $\mathbf{P} = \epsilon_0\chi_e\mathbf{E}$; $\mathbf{D} = \epsilon_0\mathbf{E}+\mathbf{P} = \epsilon\mathbf{E}$; $\rho_b = -\nabla\cdot\mathbf{P}$; $\rho_{sb} = \mathbf{P}\cdot\hat n_{\text{out}}$ | [[1-electrostatics/08-conductors-dielectrics-and-polarization\|L8]], [[1-electrostatics/09-static-fields-in-dielectric-media\|L9]] |
| capacitance | $C = Q/V$; plates $\dfrac{\epsilon A}{d}$; coax $\dfrac{2\pi\epsilon\ell}{\ln(b/a)}$; spheres $\dfrac{4\pi\epsilon ab}{b-a}$ | [[1-electrostatics/10-capacitance-and-conductance\|L10]] |
| conductance, energy | $G = \dfrac\sigma\epsilon C$; $RC = \dfrac\epsilon\sigma$; $W = \tfrac12CV^2 = \displaystyle\int\tfrac12\epsilon E^2\,dV$ | [[1-electrostatics/10-capacitance-and-conductance\|L10]] |

- **The printed formula page:** `Lecture/329_mid1_formula.pdf` in the course folder (a FA25 version, one page). Whether it was handed out with the FA26 paper is not recorded.

| block on the printed page | what it prints | on this site |
|---|---|---|
| vector calculus | divergence, gradient and curl in Cartesian coordinates; $\nabla\cdot\nabla\times\mathbf{A} = 0$, $\nabla\times\nabla f = 0$, $\nabla\times\nabla\times\mathbf{A} = \nabla(\nabla\cdot\mathbf{A})-\nabla^2\mathbf{A}$ | the [[0-toolkit/02-vector-calculus-cheatsheet\|vector calculus cheat sheet]], which adds the cylindrical and spherical forms |
| field laws | the Lorentz force; $\mathbf{D} = \epsilon_0\mathbf{E}+\mathbf{P}$; Gauss's law in both forms; the conditions on tangential $\mathbf{E}$ and normal $\mathbf{D}$ at a boundary; for statics $\nabla\times\mathbf{E} = 0$, $\mathbf{E} = -\nabla V$, $V_A-V_B = \displaystyle\int_A^B\mathbf{E}\cdot d\mathbf{l}$, $\nabla^2V = -\rho/\epsilon$ | the rows from Gauss's law to Poisson, Laplace; the boundary conditions are on the [[concepts/boundary-conditions\|Boundary conditions]] page |
| some static E fields in a vacuum | a point charge, a line charge, a surface charge; a uniformly charged slab and cylinder, inside and outside | the two Gauss rows |
| E fields in material media | $\mathbf{J} = \sigma\mathbf{E}$ with the limits $\sigma = 0$ and $\sigma = \infty$; $\rho_b = -\nabla\cdot\mathbf{P}$; $\mathbf{P} = \epsilon_0\chi_e\mathbf{E}$; $\epsilon = \epsilon_0(1+\chi_e)$; $\mathbf{D} = \epsilon\mathbf{E}$ | the conductors and dielectrics rows |

Not printed on it: the uniformly charged sphere, the potential of a point charge, the bound surface charge, capacitance, conductance and the stored energy.

## Past papers

The Exam 1 papers in the course folder (`Exams/e1/`). No guide pages were written for them; their problems are on this site as twins with new numbers, listed by type in the next section.

| paper | what is on it | blank copy |
|---|---|---|
| FA26 Exam 1 (September 21, 2026) | the four problems above | no (solutions only) |
| SP18 Exam 1 (February 14, 2018) | seven multiple-choice items; circulation and potential difference around a square path; the flux of $\mathbf{D}$ out of a charged cube; the surface charge on a cylindrical dielectric boundary; a leaky spherical capacitor: field, current, voltage, conductance | **yes** |
| Summer 2017 HE1 (June 28, 2017) | point charges and the flux of a line charge; fields and potentials given by formulas; a conductor–dielectric–conductor sphere, and plates with a charged sheet between them | no (solutions only) |
| Summer 2018 HE1 (June 28, 2018) | charged slabs, a charged patch seen from near and far, flux through a plane; a field, and paths that give a chosen voltage; the layered sphere and the plates again | no (solutions only) |
| Summer 2019 HE1 (June 27, 2019; open book), with a conflict version | two charged slabs and a sheet, and a vector-identity question; a potential with its field and charge; the layered sphere and the plates | no (solutions only) |
| Summer 2020 HE1 | two unknown charges from two fluxes, a field tested for electrostatics; a charged slab, and a potential from a field; divergence and curl read off a picture, and the plates | no (solutions only) |

- SP18 Exam 1 #1(vi) is a magnetic-force item (Lecture 12): Midterm 2 material in Fall 2026.
- **Which to work timed:** SP18 Exam 1, from its blank copy. FA26 Exam 1 exists as solutions only, so cover the handwriting. The Summer papers have three problems each and make good untimed drill.

> [!recipe] Working a past paper
> 1. Timer on, everything closed except what the paper allows. Write units and a direction on every answer.
> 2. Grade against the official solution.
> 3. Sort each lost point: *did not know the equation* (→ the [[#equation-summary|table above]]), *set it up wrong* (→ the type's method below and its twin), *sign or arithmetic* (→ [[#problem-types-and-traps|the traps]]).
> 4. Redo the missed parts the next day without looking.

## Problem types and traps

The Exam 1 papers on hand draw on six problem types. Each row: where the type appeared (S = Summer hour exam 1, c = its 2019 conflict version), the pages that teach the method, and problems of the same type with full solutions. Those modelled on a past paper say so on their last line.

| # | type | appeared in | method | twins |
|---|---|---|---|---|
| 1 | **A field given by a formula:** is it electrostatic, its potential, the charge density, a line integral | FA26 #1; SP18 #1(iv), #2; S17 #2; S18 #2; S19 #2 (+c); S20 #1b, #2b, #3a | [[concepts/curl\|Curl]], [[concepts/conservative-field\|Conservative fields]], [[concepts/electrostatic-potential\|Electrostatic potential]], [[concepts/divergence\|Divergence]] | [[problems/curl-potential-and-charge-from-a-field\|worked]], [[practice/04-divergence-and-curl#49-electrostatic-or-not\|4.9]], [[practice/04-divergence-and-curl#48-circulation-from-a-given-curl\|4.8]], [[practice/05-electrostatic-potential#510-charged-slab-sheet-and-staircase\|5.10]] |
| 2 | **Gauss's law for slabs, sheets and symmetric charge:** the field in every region, a plot, then the potential | FA26 #2; SP18 #1(v), #3; S17 #1b; S18 #1a; S19 #1a (+c); S20 #2a | [[concepts/gauss-law\|Gauss's law]], [[concepts/symmetric-charge-distributions\|Symmetric charge distributions]] | [[problems/charged-slab-with-a-power-law-profile\|worked]], [[practice/03-gauss-law-at-work#39-two-slabs-and-a-sheet\|3.9]], [[practice/05-electrostatic-potential#510-charged-slab-sheet-and-staircase\|5.10]], [[practice/07-poisson-and-laplace#79-junction-with-an-intrinsic-layer\|7.9]] |
| 3 | **Point charges:** the field by superposition, the flux through a plane | S17 #1a; S18 #1b, #1c; S20 #1a | [[concepts/coulombs-law\|Coulomb's law]], [[concepts/superposition\|Superposition]], [[concepts/flux\|Flux]] | [[practice/02-coulombs-law-superposition-and-gauss#212-two-charges-one-given-field\|2.12]], [[problems/flux-through-a-plane-from-two-charges\|worked]] (the Lecture 3 challenge question) |
| 4 | **Fields across an interface:** tangential $\mathbf{E}$, normal $\mathbf{D}$, then $\mathbf{P}$ and the surface charge | FA26 #3; SP18 #1(ii), #1(iii), #4 | [[concepts/boundary-conditions\|Boundary conditions]], [[concepts/polarization\|Polarization]], [[concepts/electric-flux-density\|Electric flux density D]] | [[problems/fields-across-a-dielectric-interface\|worked]], [[practice/06-circulation-and-boundary-conditions#611-charged-shell-in-a-dielectric\|6.11]], [[practice/09-static-fields-in-dielectric-media#98-charged-surface-of-a-dielectric-rod\|9.8]] |
| 5 | **Layered conductors and dielectrics:** $\mathbf{D}$ from the free charge, $\mathbf{E}$ and $\mathbf{P}$ layer by layer, the surface charges, then $C$ or $G$ | FA26 #4; SP18 #5; S17, S18, S19 #3a (+c) | [[concepts/conductors\|Conductors]], [[concepts/static-fields-in-dielectrics\|Static fields in dielectrics]], [[concepts/capacitance\|Capacitance]], [[concepts/conductance\|Conductance]] | [[problems/two-layer-coaxial-capacitor\|worked]], [[practice/09-static-fields-in-dielectric-media#910-sphere-shell-and-two-dielectric-layers\|9.10]], [[practice/10-capacitance-and-conductance#109-leaky-spheres-one-lossy-half\|10.9]] |
| 6 | **Plates with a charged sheet between them:** a potential that is linear in each gap, the field in each gap, the three surface charges | S17, S18, S19 #3b (+c); S20 #3b | [[concepts/poissons-equation\|Poisson and Laplace]] | [[practice/07-poisson-and-laplace#78-plates-and-a-charged-sheet\|7.8]] |

Two SP18 multiple-choice items fall outside these types: #1(i), which equation holds in a graded dielectric (twin: [[practice/09-static-fields-in-dielectric-media#93-laplace-in-a-graded-dielectric|9.3]]), and #1(vii), a component of $\mathbf{B}$ from $\nabla\cdot\mathbf{B} = 0$.

> [!trap] The slips that cost points on these types
> 1. **The $\hat z$ bracket of the curl is $\partial_xE_y-\partial_yE_x$.** A reversed bracket can still give zero, and the error stays hidden until the next field. The FA26 key writes it reversed ([[0-toolkit/04-errata-in-the-course-materials#fa26-exam-1-solution-key|errata]]).
> 2. **One line integral, one path.** Antidifferentiating each component separately and adding counts the shared terms twice.
> 3. **Curl-free does not mean charge-free.** Charge is the divergence, $\rho = \epsilon_0\nabla\cdot\mathbf{E}$, with the $\epsilon_0$.
> 4. **$V(b)-V(a) = -\displaystyle\int_a^b\mathbf{E}\cdot d\mathbf{l}$.** Moving along $\mathbf{E}$, the potential falls.
> 5. **A non-uniform slab needs $Q_{\text{enc}}$ as an integral,** and a pillbox has two caps unless one of them sits where $E = 0$.
> 6. **An infinite slab has no potential reference at infinity.** Use the reference the problem gives.
> 7. **Across an interface with no free charge, tangential $\mathbf{E}$ and normal $\mathbf{D}$ are continuous.** The normal field is weaker in the medium with the higher $\epsilon$.
> 8. **$\mathbf{P} = \mathbf{D}-\epsilon_0\mathbf{E}$,** with both fields from the same medium; $\mathbf{P} = \epsilon_0\chi_e\mathbf{E}$ carries the $\epsilon_0$.
> 9. **$\mathbf{D}$ knows only the free charge:** $D_r = \lambda/2\pi r$ in a coax has no $\epsilon$ in it. Divide by each layer's $\epsilon$ for $\mathbf{E}$.
> 10. **The outer conductor of a coax carries $-\lambda$** on the surface that faces the inner one.
> 11. **A capacitance is positive:** $\mathcal{C} = \lambda/[V(a)-V(b)]$, the drop from the positive conductor to the negative one. Layers that the field crosses one after the other add in series.
> 12. **Units and a direction on every answer.**

Each worked twin calls out the traps of its own problem, step by step.

## Where to practise

- **Practice bank:** sets [[practice/02-coulombs-law-superposition-and-gauss|2]] · [[practice/03-gauss-law-at-work|3]] · [[practice/04-divergence-and-curl|4]] · [[practice/05-electrostatic-potential|5]] · [[practice/06-circulation-and-boundary-conditions|6]] · [[practice/07-poisson-and-laplace|7]] · [[practice/08-conductors-dielectrics-and-polarization|8]] · [[practice/09-static-fields-in-dielectric-media|9]] · [[practice/10-capacitance-and-conductance|10]], twelve problems each. The ones modelled on a past paper are collected on the [[practice/index#modelled-on-past-exams|practice hub]].
- **Worked problems** (full write-ups): [[problems/curl-potential-and-charge-from-a-field|a field given by a formula]] · [[problems/charged-slab-with-a-power-law-profile|a non-uniform charged slab]] · [[problems/fields-across-a-dielectric-interface|a dielectric interface]] · [[problems/two-layer-coaxial-capacitor|a two-layer coaxial capacitor]] · [[problems/flux-through-a-plane-from-two-charges|flux through a plane from two point charges]].
- **Homework:** HW1–HW4, by set:

| set | what it drilled | read · practise |
|---|---|---|
| HW1 | vector algebra; force and field of point charges; fields deduced from measured forces; the flux of a current density through the faces of a cube; charge and current densities of a plasma | [[1-electrostatics/01-fields-forces-and-the-maxwell-roadmap\|L1]], [[1-electrostatics/02-coulombs-law-superposition-and-gauss\|L2]] · [[practice/02-coulombs-law-superposition-and-gauss#21-coulomb-force-as-a-vector\|2.1]], [[practice/02-coulombs-law-superposition-and-gauss#22-where-the-field-vanishes\|2.2]], [[practice/02-coulombs-law-superposition-and-gauss#23-charge-at-a-cube-corner\|2.3]] |
| HW2 | a charge moving in a field; Gauss's law for sheets, slabs and a charged cylinder; two unknown charges from the field they make; sketching and computing divergence and curl; $\mathbf{E}$, its curl and its divergence from a potential | [[1-electrostatics/02-coulombs-law-superposition-and-gauss\|L2]]–[[1-electrostatics/05-curl-free-fields-and-the-electrostatic-potential\|L5]] · [[practice/02-coulombs-law-superposition-and-gauss#212-two-charges-one-given-field\|2.12]], [[practice/03-gauss-law-at-work#31-two-sheets-of-charge\|3.1]], [[practice/03-gauss-law-at-work#39-two-slabs-and-a-sheet\|3.9]], [[practice/04-divergence-and-curl#41-faucet-or-whirlpool\|4.1]], [[practice/05-electrostatic-potential#54-field-from-a-potential\|5.4]] |
| HW3 | the vacuum diode (Poisson's equation); $\nabla\cdot\mathbf{E}$ from a potential; circulation of two fields around a triangle; $\mathbf{D}$ from sheet charges written with $\delta$ functions; a charged metal sphere | [[1-electrostatics/04-divergence-and-curl\|L4]]–[[1-electrostatics/08-conductors-dielectrics-and-polarization\|L8]] · [[practice/07-poisson-and-laplace#710-space-charge-limited-vacuum-diode\|7.10]], [[practice/05-electrostatic-potential#56-two-fields-three-paths\|5.6]], [[practice/03-gauss-law-at-work#34-charges-written-with-delta-functions\|3.4]], [[practice/04-divergence-and-curl#410-charge-layers-from-a-piecewise-d\|4.10]] |
| HW4 | charged parallel plates; plates with a charged sheet between them; two dielectric slabs between plates; the discharge of a lossy capacitor; a slab slid between charged plates; a coax with layered materials | [[1-electrostatics/06-circulation-and-boundary-conditions\|L6]]–[[1-electrostatics/10-capacitance-and-conductance\|L10]] · [[practice/07-poisson-and-laplace#78-plates-and-a-charged-sheet\|7.8]], [[practice/10-capacitance-and-conductance#106-two-layers-between-charged-plates\|10.6]], [[practice/10-capacitance-and-conductance#107-one-slab-two-placements\|10.7]], [[practice/10-capacitance-and-conductance#1011-two-lossy-layers-in-series\|10.11]], [[problems/two-layer-coaxial-capacitor\|worked problem]] |

- **PrairieLearn** ([pl.vops.ch](https://pl.vops.ch), randomized and graded at once; see the [[0-toolkit/06-prairielearn-guide|guide]]): [[0-toolkit/06-prairielearn-guide#practice-1--exam-1-practice|Practice 1]], randomized versions of the four FA26 Exam 1 problems and of the flux question; [[0-toolkit/06-prairielearn-guide#practice-2--dielectrics-and-lossy-capacitors|Practice 2]], layered and lossy capacitors in the style of HW4; [[0-toolkit/06-prairielearn-guide#practice-4--concept-checks-lectures-111|Practice 4]], one concept question per lecture for Lectures 1–11. There is no timed practice exam for Midterm 1.

## Sources and checks

The date, the rules and the point values are from the cover page of the FA26 Exam 1 solution scan. The descriptions of the papers and the "appeared in" column follow the past-exam catalogue kept with the course material (`EXAM-CATALOGUE.md`), which lists every part of every paper on hand. The slips in the written steps of the FA26 key, none of which changes a boxed answer, are on the [[0-toolkit/04-errata-in-the-course-materials#fa26-exam-1-solution-key|errata page]]. Every practice answer was checked by its author's script and re-solved independently ([[practice/index#how-the-answers-were-checked|how]]); the numbers in the Lectures 1–10 table are checked in `tools/build14/checks/summary3.py`.
