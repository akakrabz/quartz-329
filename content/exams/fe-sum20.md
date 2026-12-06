---
title: "Summer 2020 final — guide and twins"
description: "The only past final in the course folder, problem by problem: a potential from a field and plates around a charged sheet, a wire on the axis of a solenoid wound on a magnetic rod, the emf and voltmeter readings in a plane wave, two current sheets and the phase that sets the polarization, an impulse bounce diagram with its step response and steady state. For each: what it asks, the method, the traps, where the site teaches it, and twins with new numbers. It has no Smith-chart problem."
tags: [final-exam, past-exam]
aliases: ["Summer 2020 final", "S20 FE"]
---

*[[exams/index|Exams]] · part of the [[exams/final|Final exam]] entry · Summer 2020 final (Kudeki) · five problems of 25 points · the scan has no cover page, so no date and no rules are recorded, and whether these five problems are the whole paper is not known · file: `Exams/329sum20FEsol.pdf` (solutions written on the exam)*

> [!recipe] How to use this page
> This paper is practice for the **three** questions of the Fall 2026 final that the student's note calls "exam 1, exam 2, exam 3 problems" ([[exams/final#what-is-known|What is known]]). It has **no** Smith-chart, VSWR or matching problem, so it says nothing about the other six; for those use the [[exams/final-practice|practice final]]. A Summer-session paper is also no guide to the Fall paper's length or format. Work it timed and closed-book, grade it against the solution PDF, then use the **Method** and the **twins** below for whatever you missed. This page does not repeat the key.

| # | pts | what it is | lectures | block of the final | twins |
|---|---|---|---|---|---|
| 1 | 25 | (a) a potential from a given field; (b) grounded plates around a charged sheet at a given potential | 5–8 | Exam 1 | [[problems/curl-potential-and-charge-from-a-field\|worked problem]], [[practice/07-poisson-and-laplace#78-plates-and-a-charged-sheet\|7.8]], [[practice/06-circulation-and-boundary-conditions#610-plates-around-a-charged-sheet\|6.10]] |
| 2 | 25 | a wire on the axis of a solenoid wound on a rod with $\mu = 2\mu_0$: $\mathbf H$ outside and inside, $\mathbf B$ inside, the jump at the surface | 12, 13, 17 | Exam 2 | [[practice/17-magnetization-and-maxwell-in-matter#175-a-nickel-rod-as-a-solenoid\|17.5]], [[practice/13-current-sheets-solenoids-and-vector-potential#133-a-solenoid-inside-a-solenoid\|13.3]] |
| 3 | 25 | a plane wave in free space: $\lambda$ and $f$, $\nabla\cdot\mathbf E$, the emf around a rectangle, two voltmeter readings | 4, 14, 18 | Exam 2 | [[practice/18-wave-equation-and-plane-waves#181-which-way-and-how-fast\|18.1]], [[practice/05-electrostatic-potential#59-circulation-and-two-voltmeters\|5.9]], [[practice/14-faradays-law-and-induced-emf#1410-voltmeters-around-a-ramping-solenoid\|14.10]] |
| 4 | 25 | two current sheets half a wavelength apart: the radiated phasor, the phases for linear and circular polarization, the power | 19–21, 24 | Exams 2 and 3 | [[problems/two-sheets-a-quarter-wave-apart\|worked problem]], [[practice/21-phasors-and-monochromatic-waves#2110-two-sheets-two-current-directions\|21.10]], [[practice/24-group-velocity-and-polarization#2410-a-wave-with-a-free-phase\|24.10]] |
| 5 | 25 | a line with mismatched source and load: impulse bounce diagram, $V$ and $I$ at mid-line, the step response, the steady state | 28, 29 | Exam 3 | [[practice/28-bounce-diagrams#2811-impulse-response-at-a-third-point\|28.11]], [[practice/28-bounce-diagrams#283-a-step-meets-four-loads\|28.3]] |

## 1. A potential, and plates around a charged sheet (25 points)

**Asks.** (a) (10 pts) The potential $V(x,y,z)$ of $\mathbf E = y\hat x+x\hat y+\cos(z)\hat z$ V/m with $V(0,0,0) = 2$ V. (b) (15 pts) Plates at $z = 0$ and $z = 4$ m, both at 0 V, vacuum between; the surface $z = 1$ m carries $\rho_s$ and sits at 6 V. Find $\rho_s$ and the plate charges $\rho_0$, $\rho_4$ from the piecewise-linear solution of Laplace's equation.

**Method.** [[concepts/electrostatic-potential|Electrostatic potential]] · [[concepts/poissons-equation|Poisson's and Laplace's equations]] · [[concepts/boundary-conditions|Boundary conditions]]
1. (a) Check $\nabla\times\mathbf E = 0$. Then find $f$ with $\nabla f = \mathbf E$ by inspection or by integrating along axis-parallel segments; $V = -f+C$, and $C$ from the given value.
2. (b) Between charge-free surfaces $V$ is linear in $z$: draw $V(z)$ as straight segments through the three given values.
3. $E_z = -dV/dz$ on each segment, $D_z = \epsilon_0E_z$.
4. A plate's charge is $\mathbf D\cdot\hat n$ with $\hat n$ pointing from the plate into the gap; the sheet's charge is the jump $D_z(\text{above})-D_z(\text{below})$.

**Traps.** (a) The sign: $\mathbf E = -\nabla V$, so the function whose gradient is $\mathbf E$ is $-V$. (b) The top plate's normal points down ($-\hat z$). The three charges add up to zero (a closed system of plates).

**Twins.** [[problems/curl-potential-and-charge-from-a-field|Worked problem — Curl, potential, and charge from a given field]] · [[practice/05-electrostatic-potential#54-field-from-a-potential|5.4 Field from a potential]] · [[practice/07-poisson-and-laplace#78-plates-and-a-charged-sheet|7.8 Plates and a charged sheet]] · [[practice/06-circulation-and-boundary-conditions#610-plates-around-a-charged-sheet|6.10 Plates around a charged sheet]] · [[practice/05-electrostatic-potential#510-charged-slab-sheet-and-staircase|5.10 Charged slab, sheet and staircase]]

## 2. A wire inside a solenoid on a magnetic rod (25 points)

**Asks.** A solenoid with $N = 500$ turns/m and $I_s = 2$ mA is wound on a rod of radius $a = 1$ m with $\mu = 2\mu_0$; a wire on the $z$ axis carries $I_w = 1$ A along $+\hat z$. (a) (6 pts) $\mathbf H$ at $2\hat x$ m (outside). (b) (6 pts) $\mathbf H$ at $0.5\hat x$ m (inside). (c) (6 pts) $\mathbf B(x,0,0)$ for $\lvert x\rvert\lt1$ m. (d) (7 pts) Essay: how $\mathbf B(x,0,0)$ changes across the surface at $x = 1$ m.

**Method.** [[concepts/amperes-law|Ampère's law]] · [[concepts/solenoids-and-toroids|Solenoids and toroids]] · [[concepts/magnetization|Magnetization]]
1. Ampère's law for $\mathbf H$ sees only free current: the wire gives $H_\phi = I_w/2\pi r$ at every $r$, inside the rod or not.
2. The solenoid gives $H_z = NI_s$ inside its winding and zero outside, whatever the rod is made of.
3. Add the two, then $\mathbf B = \mu\mathbf H$ with the $\mu$ of the point: $2\mu_0$ in the rod.
4. (d) At the winding: $H_z$ jumps by the surface current $NI_s$ (so $B_z$ drops to zero outside); $H_\phi$ is continuous (no surface current along $z$), so $B_\phi = \mu H_\phi$ jumps by the ratio of the permeabilities. $B_x$, the normal component, is continuous (here zero).

**Traps.** $\mu$ does not enter $\mathbf H$, only $\mathbf B$. At $(x,0,0)$, $\hat\phi = \hat y$ for $x\gt0$ and $-\hat y$ for $x\lt0$; writing $\hat y/x$ covers both signs. The solenoid contributes nothing at $2\hat x$.

**Twins.** [[practice/17-magnetization-and-maxwell-in-matter#175-a-nickel-rod-as-a-solenoid|17.5 A nickel rod as a solenoid]] · [[practice/17-magnetization-and-maxwell-in-matter#177-a-wire-of-magnetic-steel|17.7 A wire of magnetic steel]] · [[practice/13-current-sheets-solenoids-and-vector-potential#133-a-solenoid-inside-a-solenoid|13.3 A solenoid inside a solenoid]] · [[practice/06-circulation-and-boundary-conditions#612-a-tilted-current-sheet|6.12 A tilted current sheet]] (the jump in $\mathbf H$)

## 3. A plane wave, an emf and two voltmeters (25 points)

**Asks.** $\mathbf E(x,t) = \hat z\cos(2\pi ft-2\pi x)$ V/m in free space. (a) (6 pts) $\lambda$ in m and $f$ in MHz. (b) (4 pts) $\nabla\cdot\mathbf E$ at $t = 0$. (c) (8 pts) At $t = 0$, the emf around the rectangle in the $xz$ plane with corners $(0,0)$ and $(\tfrac12,1)$ m, traversed clockwise as seen looking in $+\hat y$. (d) (4 pts) A voltmeter along the side $x = \tfrac12$, + at $(\tfrac12,0)$. (e) (3 pts) A voltmeter on the diagonal, + at $(0,0)$.

**Method.** [[concepts/plane-waves|Plane waves]] · [[concepts/faradays-law|Faraday's law]] · [[concepts/electromotive-force|Electromotive force]]
1. $\beta$ is the coefficient of $x$; $\lambda = 2\pi/\beta$, $f = c/\lambda$.
2. $\nabla\cdot\mathbf E = \partial E_z/\partial z$ here.
3. The emf is $\oint\mathbf E\cdot d\mathbf l$ around the path at the given instant (equivalently $-d\Psi/dt$). Only the sides along $\hat z$ contribute; the field differs between $x = 0$ and $x = \tfrac12$.
4. A voltmeter reads $\int\mathbf E\cdot d\mathbf l$ from its + lead to its − lead **along its own leads**. For the diagonal, either integrate along it or use the symmetry of the two triangles it makes with part (c).

**Traps.** "Clockwise looking in $+\hat y$": for that viewer $\hat x$ points right and $\hat z$ up, so the side at $x = 0$ is traversed upward. A zero divergence does not mean a zero emf. The two voltmeters between nearby points read different values because the field is not conservative.

**Twins.** [[practice/18-wave-equation-and-plane-waves#181-which-way-and-how-fast|18.1 Which way and how fast]] · [[practice/18-wave-equation-and-plane-waves#183-phase-rate-and-snapshot-period|18.3 Phase rate and snapshot period]] · [[practice/05-electrostatic-potential#59-circulation-and-two-voltmeters|5.9 Circulation and two voltmeters]] · [[practice/14-faradays-law-and-induced-emf#1410-voltmeters-around-a-ramping-solenoid|14.10 Voltmeters around a ramping solenoid]] · [[problems/sliding-bar-and-the-voltmeter-readings|Worked problem — Sliding bar and the voltmeter readings]] · practice final [[exams/final-practice#8-exam-2-material-two-voltmeters-one-pair-of-nodes|problem 8]]

## 4. Two current sheets and the polarization (25 points)

**Asks.** Sheets at $x = 0$ and $x = \lambda/2$ in free space carry $\mathbf J_s = \cos(\omega t+\phi)\hat z$ and $\cos(\omega t)\hat y$ A/m. (a) (10 pts) Write the phasor radiated into $x\gt\lambda/2$ as $Pe^{-j\beta x}(\hat y+Q\hat z)$: find $P$ (V/m) and $Q$ (depending on $\phi$). (b) (9 pts) The values of $\phi$ for linear, right-circular and left-circular polarization. (c) (6 pts) The time-averaged Poynting vector in each case.

**Method.** [[concepts/current-sheet-radiation|Current-sheet radiation]] · [[concepts/wave-polarization|Wave polarization]] · [[concepts/time-average-power|Time-average power]]
1. Each sheet radiates $\tilde{\mathbf E} = -\tfrac{\eta_0}2\tilde{\mathbf J}_se^{-j\beta\lvert x-x_0\rvert}$ on both sides.
2. For $x\gt\lambda/2$, the second sheet's wave carries $e^{-j\beta(x-\lambda/2)} = e^{-j\beta x}e^{j\pi}$: an extra sign. Factor out $e^{-j\beta x}$ and the coefficient of $\hat y$ to get $P$ and $Q$.
3. Linear when the two components are in phase or opposite ($Q$ real). Circular when $\lvert Q\rvert = 1$ and the phases differ by $90^\circ$; the hand from which component leads, with the thumb along the propagation direction ($\hat y\times\hat z = \hat x$ here).
4. $\langle\mathbf S\rangle = \lvert\tilde{\mathbf E}\rvert^2/2\eta_0$ along $\hat x$.

**Traps.** Forgetting the $e^{j\pi}$ from the half-wave spacing flips every answer in (b). The handedness rule must be applied with the propagation direction, not the $\hat z$ axis. The power does not depend on $\phi$ when the two amplitudes are equal.

**Twins.** [[problems/two-sheets-a-quarter-wave-apart|Worked problem — Two sheets a quarter wave apart]] · [[practice/21-phasors-and-monochromatic-waves#2110-two-sheets-two-current-directions|21.10 Two sheets, two current directions]] · [[practice/24-group-velocity-and-polarization#2410-a-wave-with-a-free-phase|24.10 A wave with a free phase]] · [[practice/24-group-velocity-and-polarization#249-building-a-right-circular-wave|24.9 Building a right-circular wave]]

## 5. An impulse bounce diagram (25 points)

**Asks.** $Z_0 = 50\ \Omega$, $l = 600$ m, $v = c$; source resistance $R_g = 25\ \Omega$ at $z = 0$, load $R_L = 50/3\ \Omega$. (a) (10 pts) The bounce diagram of $V(z,t)$ for $f(t) = \delta(t)$ over $0\lt t\lt10$ μs, with $\tau_g$, $\Gamma_L$, $\Gamma_g$ and the impulse amplitudes. (b) (4 pts) $V(l/2,t)$ and $I(l/2,t)$ as sums of delayed impulses. (c) (6 pts) $V(l/2,t)$ for $f(t) = 10u(t)$. (d) (unmarked) The steady-state $V_L$ and $I_L$.

**Method.** [[concepts/bounce-diagram|Bounce diagram]] · [[concepts/characteristic-impedance|Characteristic impedance]]
1. $\tau_g = Z_0/(R_g+Z_0)$, $\Gamma_L = (R_L-Z_0)/(R_L+Z_0)$, $\Gamma_g = (R_g-Z_0)/(R_g+Z_0)$; one-way delay $l/v$.
2. Draw the zig-zag and multiply the amplitude by $\Gamma_L$ or $\Gamma_g$ at each end.
3. At $z = l/2$ the impulses arrive at odd multiples of $l/2v$; the voltage takes each with its sign, the current takes $+V/Z_0$ for right-moving and $-V/Z_0$ for left-moving impulses.
4. The step response is the running sum of the impulse amplitudes (times 10).
5. Steady state: the line is a wire, so $V_L$ is the divider $10R_L/(R_g+R_L)$.

**Traps.** The sign of the current of a left-moving wave. The plot in (c) is a staircase whose steps alternate in sign here (both $\Gamma$'s are negative), settling to the divider value.

**Twins.** [[practice/28-bounce-diagrams#2811-impulse-response-at-a-third-point|28.11 Impulse response at a third point]] · [[practice/28-bounce-diagrams#283-a-step-meets-four-loads|28.3 A step meets four loads]] · [[practice/29-bounce-diagram-examples#295-inputs-that-settle|29.5 Inputs that settle]] · practice final [[exams/final-practice#9-exam-3-material-two-lines-in-cascade|problem 9]] (two lines)

### Sources for this page

The problem statements were read from the solution scan `Exams/329sum20FEsol.pdf` (five pages, no cover); the past-exam catalogue in the course folder lists the same parts. The written solutions were read in full for this page; no slip was found in them. The methods, traps and twin choices are this site's.
