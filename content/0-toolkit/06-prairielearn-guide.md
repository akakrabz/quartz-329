---
title: "PrairieLearn guide"
description: "How to use the course's randomized practice questions on pl.vops.ch: signing in, how variants, tries and points work, how to enter answers, the ten assessments and the exam each belongs to, and a short note on how to approach each of the 62 questions."
tags: [toolkit, practice, prairielearn]
aliases: ["PrairieLearn", "PL", "pl.vops.ch", "practice exam"]
---

The site's practice problems are fixed and printed. The PrairieLearn questions are **randomized**: every attempt gives new numbers, new orientations and new statement pools, and the server grades your answer at once. Use the site to learn a method and PrairieLearn to check that the method works on numbers you haven't seen.

> [!tip] The link
> **[pl.vops.ch](https://pl.vops.ch)**: sign in with Google, then open **ECE 329 Fields and Waves I → Fall 2026**.

## 1. Getting in

1. Open [pl.vops.ch](https://pl.vops.ch) and choose **Sign in with Google**.
2. On the home page, open **ECE 329 Fields and Waves I**, course instance **Fall 2026**. If it isn't listed, use **Add or remove courses** on the home page to enrol. If it isn't there either, the server's owner has to add your account.
3. The **Assessments** page lists ten assessments (§3): eight practice sets and two timed practice exams. Open one, then open a question.

## 2. How a question works

- **Variants.** Each time you open a question you get a *variant* with its own numbers. **Save & Grade** grades the current variant. **New variant** gives you fresh numbers once you have finished or given up on one.
- **Points (practice sets).** A correct variant earns its points (usually 5) up to the question's maximum (usually 15), so full credit means three correct variants. That is deliberate: getting the same method right three times is what makes it stick. Points here count for nothing outside this server.
- **Tries.** Each variant allows 2–3 submissions. After a wrong one, a **hint** may unfold below the question. Try the question once on paper before reading it.
- **The solution.** When a variant is finished, its worked answer appears below the question. Read it even when you were right; it often shows a faster route or a check.
- **Entering numbers.** Most answers must be within **1 %** (a few within 2 %), so carry three or four significant figures and round only at the end. When a part says *signed*, the sign is the direction: give $-12.5$, not $12.5$, for a component along $-\hat z$. Each box shows its unit; enter the number in that unit. "Coefficient of $\epsilon_0$" means you type the number only.
- **Symbolic answers** (Exam 1 practice, problem 1): use `x`, `y`, `z`, `E0` and `epsilon`, write every product with `*`, and powers with `**` (`3*x**2*y`).
- **Select all that apply.** Each statement is marked separately, so partial credit counts. Judge every statement on its own; the number of true statements changes from variant to variant.
- **Matching.** Each item on the left has exactly one partner; partners can repeat.

> [!note] Coverage
> Lectures 1–30: one concept question per lecture (Practice 4, 5, 7) plus the exam-style sets. Lectures 31 onward are not on the server; use the site's practice sets [[practice/31-resonances-of-line-segments|31]], [[practice/32-stubs-and-input-impedance|32]], [[practice/33-half-and-quarter-wave-transformers|33]] and [[practice/34-line-impedance-and-reflection-coefficient|34]].

## 3. The assessments

| assessment | what is in it | lectures | belongs to |
|---|---|---|---|
| Practice 1 · Exam 1 practice | randomized versions of the four FA26 Exam 1 problems, and the Lecture 3 flux question | 2–10 | [[exams/midterm-1\|Midterm 1]] |
| Practice 2 · Dielectrics and lossy capacitors | HW4-style layered and lossy capacitors | 6–10 | [[exams/midterm-1\|Midterm 1]] |
| Practice 3 · Magnetostatics | Ampère, current sheets, a solenoid, Faraday | 12–15 | [[exams/midterm-2\|Midterm 2]], first pass |
| Practice 4 · Concept checks L1–11 | one concept question per lecture | 1–11 | [[exams/midterm-1\|Midterm 1]]; the Lecture 11 question (Drude) belongs to Midterm 2 |
| Practice 5 · Concept checks L12–19 | one concept question per lecture | 12–19 | [[exams/midterm-2\|Midterm 2]] |
| Practice 6 · Midterm 2 exam-style | nine multi-part problems modelled on past Exam 2 papers | 11–19 | [[exams/midterm-2\|Midterm 2]], untimed |
| Practice 7 · Concept checks L20–30 | one question per lecture: power, phasors, lossy media, polarization, reflection, standing waves, lines, bounce diagrams | 20–30 | [[exams/midterm-3\|Midterm 3]]; the Lecture 20 question (Poynting's theorem) belongs to Midterm 2 |
| Practice 8 · Midterm 3 exam-style | ten multi-part problems modelled on the types that recur on past Exam 3 papers; no Smith chart, nothing from Lectures 31–33 | 21–30 | [[exams/midterm-3\|Midterm 3]], untimed |
| Practice Exam 1 · Midterm 2 practice exam | five problems drawn from pools, **75-minute timer** | 11–19 | [[exams/midterm-2\|Midterm 2]], timed, last |
| Practice Exam 2 · Midterm 3 practice exam | five problems drawn from pools, **75-minute timer** | 21–30 | [[exams/midterm-3\|Midterm 3]], timed, last |

**The two practice exams** are set up like a real exam: one quick-fire set plus one problem from each of four pools, with a 75-minute timer. Each question is worth 20 points if your first submission is right, 14 on the second and 8 on the third. You can start a fresh instance (different draws and numbers) as often as you like. Take one with the page closed and a sheet of scrap paper.

- **Practice Exam 1** (Midterm 2). Pools: Ampère and the vector potential, Faraday, inductance, waves. Afterwards compare its draws with the [[0-toolkit/05-midterm-2-summary#11-the-traps-that-cost-the-most-points|Midterm 2 traps list]].
- **Practice Exam 2** (Midterm 3). Pools: waves in lossy media, polarization and reflection, line basics and reading a line, bounce diagrams and cascades. The real papers are closed book with no calculator; here a calculator is needed to type decimal answers. Afterwards compare its draws with the [[0-toolkit/09-midterm-3-summary#10-the-traps-that-cost-the-most-points|Midterm 3 traps list]].

## 4. The questions, and how to approach them

Each note says what the question exercises and the route through it: which law to use, in what order, and what to check. It is a plan, not a hint. The hints that open after a wrong submission go a step further.

### Practice 1 · Exam 1 practice

- **Conservative field: curl, potential, charge density, line integral** (Lectures 4–5). Take the curl component by component first: that tells you whether a potential exists. Build $V$ so that $-\nabla V$ gives back every component, then differentiate it to check. $\rho$ follows from $\epsilon_0\nabla\cdot\mathbf{E}$. Use $V$ for the line integral rather than parametrizing a path; then check the sign: $\int_A^B\mathbf{E}\cdot d\mathbf{l} = V(A)-V(B)$.
- **Gauss's law: non-uniform charged slab** (Lectures 3, 5). Integrate $\rho$ across the thickness for the charge per unit area. Then use the slab's mirror symmetry to place a Gaussian pillbox where the field is known, and get $E$ inside (a function of $x$) and outside (a constant). Integrate $E$ piecewise from $0$ to $b$ for the potential, minding the sign.
- **Boundary conditions at a dielectric interface** (Lectures 6, 8, 9). Split the given field into tangential and normal parts. Each part obeys its own condition across the plane, so carry each across separately. Then $\mathbf{D} = \epsilon\mathbf{E}$ and $\mathbf{P} = \mathbf{D}-\epsilon_0\mathbf{E}$ on each side, and the bound surface charge from the polarizations, with the stated $\hat n$.
- **Coaxial cable with two dielectric layers** (Lectures 3, 8–10). Gauss's law with a cylinder gives $\mathbf{D}$, which knows only about free charge. Divide by each layer's $\epsilon$ for $\mathbf{E}$, then integrate across both layers for the voltage. The capacitance per unit length is charge over voltage.
- **Flux through a plane from two point charges** (Lectures 2–3). Superpose: find each charge's flux through the whole plane on its own, then add them. Watch which way each charge's field crosses the plane relative to the stated $\hat n$.

### Practice 2 · Dielectrics and lossy capacitors

- **Two dielectric layers between parallel plates** (Lectures 6, 9, 10). Start from the measured field. With no free charge on the interface, find the quantity that is continuous across it and use it to get the other slab's field. Get the potentials from $V(z) = -\int_0^zE_z\,dz'$, starting at the grounded plate. The plate charge is $\mathbf{D}$ at the plate, and the capacitance per unit area is charge over voltage.
- **Charge sheet between two grounded plates** (Lectures 6, 7). In each charge-free region $V$ is linear. Pin it with $V = 0$ at both plates and the unknown $V_0$ at the sheet, then let the jump in $D_z$ across the sheet fix $V_0$. The induced charges follow from $\mathbf{D}$ at each plate. Check that the induced charges and the sheet's charge add to zero.
- **Filling a capacitor with a dielectric** (Lectures 8–10). First decide what is held fixed: the plate charge (battery removed) or the voltage (battery connected). That decides whether $\mathbf{D}$ or $\mathbf{E}$ stays the same, and everything else follows from $\mathbf{D} = \epsilon\mathbf{E}$, $\mathbf{P} = \mathbf{D}-\epsilon_0\mathbf{E}$ and $w = \tfrac12\mathbf{D}\cdot\mathbf{E}$. For the conducting fluid, ask what a steady state allows in each case.
- **Lossy capacitor: capacitance, conductance and self-discharge** (Lectures 8, 10). $C$ from the geometry, then $G$ from the same geometry. Compare the two formulas before computing the time constant. Then the charge decays exponentially, and the initial current is the initial charge divided by the time constant.

### Practice 3 · Magnetostatics

- **Ampère's law: magnetic field of a coaxial cable** (Lecture 12). One Amperian circle per region. Most of the work is $I_{\text{enc}}$: what fraction of each conductor's current lies inside the circle, with signs. Then $H_\phi = I_{\text{enc}}/2\pi r$. Redo the outside region for the "same direction" variant.
- **Two parallel current sheets: superposition and force** (Lecture 13). Write each sheet's field on both of its sides with $\tfrac12\mathbf{J}_s\times\hat n$, with $\hat n$ pointing toward the field point. Then add them region by region. For the force on sheet 2, decide whose field acts on it before using $\mathbf{J}_s\times\mathbf{B}$.
- **Long solenoid: field, flux, inductance and stored energy** (Lectures 13, 15). Chain: Ampère gives $H$, then flux through one turn, then $L = N\Psi/I$, then $W = \tfrac12LI^2$, then the $L/R$ time constant. Check $W$ against $\int\tfrac12\mu_0H^2\,dV$.
- **Faraday's law: emf and current in a loop** (Lecture 14). Flux through one turn from $\mathbf{B}\cdot d\mathbf{S}$ with the stated $d\mathbf{S}$, then the emf of $N$ turns, then $I = \mathcal{E}/R$. Read the circulation direction from the sign, and confirm it with Lenz.

### Practice 4 · Concept checks, Lectures 1–11

- **Lorentz force and the velocity selector** (Lectures 1–2). Compute $\mathbf{v}\times\mathbf{B}$ with a determinant, add $\mathbf{E}$ and multiply by $q$. For the power, ask which part of the force can do work. For the selector, test each of the six injection directions: the beam passes undeflected only when the electric and magnetic forces cancel.
- **Two point charges: the null point** (Lecture 2). Decide the region first, using the signs and sizes of the charges, then solve the one equation for the position there. At an off-axis point, add the two Coulomb fields as vectors, component by component.
- **Gauss's law: which symmetry, which surface** (Lecture 3). Match each distribution to its symmetry (spherical, cylindrical, planar) and the field shape that follows. Gauss's law gives the field only when symmetry fixes its direction and makes its size constant on the surface. For the ball and shell, find $Q_{\text{enc}}$ region by region.
- **Divergence and curl of a linear field** (Lecture 4). Divergence and curl straight from the matrix entries. Use Stokes's theorem for the circulation. Then ask which equations the field would have to obey to be a static $\mathbf{E}$, a $\mathbf{B}$, or a steady current, and test it against them.
- **Potential by superposition, work and potential energy** (Lecture 5). Potentials add as scalars. The work of a slow external agent is the change of the charge's potential energy, so only the end points matter. Keep "work by the agent" and "work by the field" apart; they differ by a sign.
- **Magnetic boundary conditions at current sheets** (Lecture 6). Use the two magnetic conditions with $\hat n$ from medium 2 into medium 1: tangential $\mathbf{H}$ jumps by the surface current, normal $\mathbf{B}$ is continuous. Write the cross product out in components every time. To find $\mathbf{J}_s$ from fields, run the same condition backwards.
- **Poisson's equation in a pn junction** (Lecture 7). Overall charge neutrality relates the two depletion widths. Integrating Poisson's equation once gives a field that varies linearly in each layer, peaking at the junction. Integrating again gives the built-in potential, which is the area under the field.
- **A charge inside a conducting shell; relaxation** (Lecture 8). $\mathbf{E} = 0$ in the metal plus Gauss's law fixes the charge on each surface. The field in each region then follows from Gauss's law. For "what changes", ask which surface can feel the cavity charge's position. Relaxation is an exponential with the material's own time constant.
- **Bound charge in an electret slab** (Lectures 8–9). Volume bound charge comes from the divergence of $\mathbf{P}$, and surface bound charge from $\mathbf{P}$ at each face with its outward normal. Add them as a check: the total is fixed. With no free charge anywhere, ask what $\mathbf{D}$ must be, then get $\mathbf{E}$.
- **Pulling capacitor plates apart** (Lecture 10). Again decide first what is fixed: charge or voltage. Then compute $C$ and $W$ before and after. Write the energy balance: your work plus the battery's work equals the change in stored energy. The force comes from the energy, or from $\tfrac12\rho_sE$.
- **Drude and Lorentz models** (Lecture 11). DC conductivity from $Nq^2\tau/m$, then mobility, then drift speed from the field the wire carries. For AC, compare $\omega\tau$ with 1: that one number gives the size and phase of $\sigma(\omega)$. For the Lorentz part, ask where the frequency sits relative to the resonance.

### Practice 5 · Concept checks, Lectures 12–19

- **Biot–Savart for loops of arcs and radial segments** (Lecture 12). Break the loop into pieces and apply Biot–Savart to each piece at O. Decide each piece's contribution from the geometry of $d\mathbf{l}\times\hat R$ before integrating anything, then add with signs from each piece's sense of circulation.
- **Ampère's law by symmetry; toroid; vector potential** (Lecture 13). For each current distribution, find the direction symmetry forces on $\mathbf{H}$ and the Amperian path that follows. For the toroid: a circle inside the core, then integrate $B$ over the rectangular cross-section for the flux. Set the sign by the winding sense.
- **Motional emf of a rotating rod** (Lecture 14). Each piece of the rod moves at a different speed, so integrate $(\mathbf{v}\times\mathbf{B})\cdot d\mathbf{l}$ along it. The direction of $\mathbf{v}\times\mathbf{B}$ says which end the positive charge piles up at. With a load, find the current, and get the power two ways (electrical and mechanical) as a check.
- **Mutual inductance and switching on an RL circuit** (Lecture 15). The solenoid's field inside, then the flux through each pick-up turn (only through that turn's own area), then $M$, then the emf from $dI_1/dt$. For the switch-on, write the circuit equation and its exponential solution, and read the time constant.
- **Displacement current; fields at a perfect conductor** (Lecture 16). Charge conservation links the lead current to $\partial\mathbf{D}/\partial t$ in the gap. Ampère–Maxwell around a circle gives $H_\phi$, inside and beyond the plate radius. At the metal, the field just outside gives the surface charge and surface current. Use the normal pointing out of the conductor.
- **Magnetization, B and H in a magnet; materials; interfaces** (Lecture 17). Get the surface magnetization current from $\mathbf{M}$ and the side wall's normal, then compare it with a solenoid's $nI$. Inside a long magnet, find $\mathbf{B}$ first, then $\mathbf{H} = \mathbf{B}/\mu_0-\mathbf{M}$. Classify materials by the sign and size of $\chi_m$. At an interface, carry the normal $\mathbf{B}$ and tangential $\mathbf{H}$ across separately.
- **Reading a plane-wave pulse** (Lecture 18). Read the direction from the relative sign of the time and position terms, and the speed from the ratio of their coefficients. $\epsilon_r$ follows from the speed. Get $\mathbf{H}$ from $\hat u\times\mathbf{E}/\eta$ with this medium's $\eta$, and find where the peak sits by setting the pulse's argument to its peak value.
- **A cosine current sheet: parameters, fields, Poynting vector** (Lecture 19). Wave parameters from the medium's speed and the frequency. At the field point, evaluate the sheet's delayed current on that side, then $\mathbf{E}$ and $\mathbf{H}$ with their directions. Take $\mathbf{S} = \mathbf{E}\times\mathbf{H}$ and check that it points away from the sheet.

### Practice 6 · Midterm 2 exam-style (also the pools of Practice Exam 1)

- **Quick-fire multiple choice** (Lectures 11–19). Six one-concept items. Work each on paper before looking at the choices, because the wrong choices are the usual slips (a dropped ½, a reversed cross product, the wrong $\epsilon$).
- **Two current slabs and a sheet** (Lectures 12–13). Superpose three sources: two slabs and a sheet. Outside a slab, it acts like a sheet carrying its total current per unit width; inside, its own contribution changes linearly. Do each source alone, add at the five points, and sketch $H$ against position to check the jumps and slopes.
- **From a vector potential to B, the current and E** (Lectures 13, 15). $\nabla\cdot\mathbf{A}$ and $\mathbf{B} = \nabla\times\mathbf{A}$ term by term. Then, depending on the variant, the surface current from the jump in tangential $\mathbf{H}$, or the volume current from $\nabla\times\mathbf{H}$. For the time-varying part, use $\mathbf{E} = -\partial\mathbf{A}/\partial t$.
- **Nested solenoids, Lenz, coaxial loop** (Lectures 13–14). Each ideal solenoid contributes only inside itself, so add them region by region. Cancellation is one equation for $I_2$. For the induced emf, find the flux through the loop region by region (each region with its own field), then differentiate. Get the direction from Lenz.
- **A loop moving through a graded field** (Lecture 14). First decide which motions change the flux at all. That depends on the loop's orientation and on the direction of the field's variation. Then write $\Psi(t)$ by integrating $\mathbf{B}$ over the loop at its current position, differentiate, divide by $R$, and find the direction with Lenz.
- **Three voltmeters in a changing flux** (Lecture 14). Find the circuit current from the total emf and resistance. Then, for each meter, apply Faraday's law to the closed path formed by its leads and a branch of the circuit. Account for the resistor drops along the branch and for any flux that path encloses.
- **Inductance and energy of a magnetically filled parallel-plate line** (Lectures 13, 15, 17). The plates are two opposite current sheets, so find $H$ between them and outside. Then $B = \mu H$, the flux through the gap's side cross-section, $L = \Psi/I$, and the energy two ways. Get the magnetization and its surface current from $\mathbf{M} = \chi_m\mathbf{H}$.
- **A pulse on the move through a dielectric** (Lecture 18). Write the field at any $(z, t)$ by shifting the given snapshot by the distance travelled since $t_0$, in the right direction. Each event is then a lookup in the snapshot. The medium follows from the speed, and $\mathbf{H}$ from $\hat u\times\mathbf{E}/\eta$.
- **A current-sheet pulse launches two waves** (Lecture 19). Fix the field directions from $\mathbf{J}_s$ and the side you are on. At a given point and time, evaluate the source waveform at the delayed time. Compare the two sides: $\mathbf{E}$ behaves one way across the sheet and $\mathbf{H}$ the other. A probe record is the waveform delayed; a snapshot is the waveform laid out in space.
- *Pool alternates in Practice Exam 1:* **Mutual inductance and RL** (above, Practice 5) can be drawn in place of the parallel-plate line.

### Practice 7 · Concept checks, Lectures 20–30

- **Poynting's theorem: a power ledger** (Lecture 20). Decide each statement from the theorem's three terms and their signs. For the wire, get $\mathbf{E}$ from $\mathbf{J}/\sigma$ and $\mathbf{H}$ at the surface from Ampère, then $\mathbf{S} = \mathbf{E}\times\mathbf{H}$ and the power through the side; compare it with $I^2R$. For the wave, $\langle S\rangle$ from the amplitude and this medium's $\eta$, then the power through the window; mind its tilt.
- **Phasors: conversion and power** (Lecture 21). Put every field in cosine form before matching it to a phasor. Get $\tilde{\mathbf{H}}$ from $\hat u\times\tilde{\mathbf{E}}/\eta$ component by component, keeping each $j$, then $\langle\mathbf{S}\rangle = \tfrac12\text{Re}\{\tilde{\mathbf{E}}\times\tilde{\mathbf{H}}^*\}$. Read a template's direction from the signs in its exponent. For the plasma, compare $f$ with $f_p$ first.
- **Decoding a damped wave** (Lecture 22). Read $\alpha$, $\beta$ and the direction from the exponent, then $\lambda$ and $1/\alpha$. Build $\eta$ from $\gamma$ and $\omega\mu$, then $\sigma$ and $\epsilon_r$ from $\gamma/\eta$. For the other field, combine $\lvert\eta\rvert$, $\angle\eta$ and the right-hand rule.
- **Good conductors and skin depth** (Lecture 23). Classify each medium by its loss tangent at that frequency, using its own $\epsilon$. Then use the good-conductor formulas for $\delta$ and $\lvert\eta\rvert$. Power falls twice as fast as the field; convert to dB only at the end.
- **Polarization and group velocity** (Lecture 24). For each field, find the travel direction first, then the shape and hand from the two components at a fixed point (Lecture 24's rule). Add the components' powers for $\langle S\rangle$. For the plasma, find $f_p$, then $v_p$ and $v_g$, and ask which one carries a signal.
- **Reflection at an interface** (Lecture 25). Both $\eta$'s first, then $\Gamma$ and $\tau$. Give each wave's $\mathbf{H}$ with its own travel direction. Use the power fractions for real $\eta$'s. For the perfect conductor, take the total $\mathbf{H}$ at the wall and the normal out of the conductor.
- **Standing waves at a mirror** (Lecture 26). Build the reflected wave from tangential $\mathbf{E} = 0$ at the mirror, then add. Locate nulls from the mirror outward; get the surface current from the total $\mathbf{H}$ there, and the pressure from the incident intensity.
- **Line parameters and V, I waves** (Lecture 27). $\mathcal L$ and $\mathcal C$ from the geometry, then $v$ and $Z_0$; check $v$ against the filling alone. For the pulse: direction from the argument, then $I$ from $V$ with the sign for that direction. For the rebuilt line, ask which of $v$ and $Z_0$ depends on the geometry.
- **Step response and bounce diagrams** (Lecture 28). Injection, then both reflection coefficients. Draw the diagram up to the latest time asked; add the segments crossed at the probe, with the sign rule for currents. Check the late-time answer against the DC circuit.
- **Pulses: records and snapshots** (Lecture 29). Draw the diagram with the pulse's duration. A snapshot holds every segment started by that instant, reflected pieces reversed in space; where pieces overlap, add them.
- **Junctions of two lines** (Lecture 30). Find the impedance a wave sees at the junction from each side, then $\Gamma$ and $\tau = 1 + \Gamma$ both ways. Run the diagram across both lines with their own transit times. For the late-time value, treat the lines as wires.

### Practice 8 · Midterm 3 exam-style (also the pools of Practice Exam 2)

- **Midterm 3 quick-fire: six short multiple-choice items** (Lectures 21–30). Six one-concept items drawn from fourteen: a phasor, a loss tangent, a skin depth, a depth of penetration, a polarization, a standing wave, a reflection coefficient, a backward wave on a line, an injection coefficient, a current echo, a steady state, an echo time, a junction, a parallel-plate line. Work each on paper before looking at the choices, because the wrong choices are the usual slips.
- **A damped wave in a magnetic, conducting medium** (Lectures 21–23). Read the direction, $\alpha$ and $\beta$ from the exponent, then $\lambda$, $v_p$ and $\delta$. Get $\eta$ in polar form from $\gamma\eta = j\omega\mu$, with this medium's $\mu$. For $\tilde{\mathbf{H}}$: divide by $\lvert\eta\rvert$, let it lag by $\tau$, and fix its direction with the right-hand rule. $\langle\mathbf{S}\rangle$ carries the squared envelope and $\cos\tau$. The loss tangent follows from $\tau$; at the new frequency, rescale it before classifying.
- **Power against depth in a good conductor** (Lectures 22–23). Equal $\alpha$ and $\beta$ mark a good conductor, which fixes $\tau$. Then $\delta = 1/\alpha$, $\lambda$ from $\beta$, $f$ from the good-conductor formula for $\alpha$, and $\lvert\eta\rvert$. The power density falls twice as fast as the field; convert to decibels at the end. The heat in a layer is the power that enters it minus the power that leaves. For the last part, ask how $\delta$ depends on the quantity that changed.
- **A two-component wave: phasors, power and handedness** (Lectures 21, 24). Convert the sine to a cosine before writing the phasor. Get $\mathbf{H}$ from $\hat u\times\mathbf{E}/\eta$, component by component. The powers of the two components add. Circular needs equal amplitudes and a quarter-cycle phase; the hand follows from which component leads and from the travel direction. A wave given through $\mathbf{H}$ has the polarization of its $\mathbf{E}$.
- **Working back from a transmitted wave** (Lecture 25). $\beta_1 = \omega/c$ in free space; read $\beta_2$ off the transmitted phasor for $\epsilon_r$ and $\eta_t$. Then $\Gamma$ and $\tau = 1+\Gamma$, with region 1 the side the wave comes from. Divide by $\tau$ for the incident amplitude, multiply by $\Gamma$ for the reflected one. The reflected wave travels back with region 1's $\beta$, and its $\mathbf{H}$ takes the other sign. Check the power split: the reflected and transmitted fractions add to one.
- **A parallel-plate line: impedance, fields, plate currents and power** (Lecture 27). $Z_0$ from $\eta$ and the geometry, $v$ from the filling. For the pulse: the plate current gives $H$, the travel direction turns $\mathbf{H}$ into $\mathbf{E}$, then $V$ from $E$ and the plate charge from $\mathbf{D}$. Keep three signs apart: which plate, which way its current flows, which way the pulse travels. $V/I$ is $+Z_0$ or $-Z_0$ according to the travel direction. For the sinusoid, the average power follows from the voltage amplitude and $Z_0$.
- **Reading a line from two pulses seen at a probe** (Lectures 27–29). The first arrival time gives $v$, and $v$ gives $\epsilon_r$. The ratio of the second pulse to the first is $\Gamma_L$, which gives $R_L$. A missing third pulse tells you about the generator; then the first height fixes the launched pulse. At the load, the incident pulse and its echo appear together. With the new $R_g$, redo the injection and follow the echo once more around the line.
- **Voltage and current bounce diagrams, and the voltage at both ends** (Lectures 28–29). Three coefficients and the one-way delay first. Number the waves; each reflection multiplies the voltage by $\Gamma$ and the current by $-\Gamma$. At an end, add every wave that has arrived there, each together with its reflection. Choose the load-end plot by the size and time of its first step. Check the late-time values against the DC circuit.
- **A matched source on a shorted or open line: steady state, then a pulse and its echo** (Lectures 28–29). Steady state first: at DC the line is two wires. With a matched generator there are only two waves, the launched one and one echo. A pulse is a step minus a delayed step: superpose the two step responses at each time asked. The current echo has the opposite sign to the voltage echo. For the energy question, ask where the echo can deliver its energy.
- **Three line sections in cascade: coefficients, timing and the first echoes** (Lectures 28, 30). The injection uses the first section alone. At a junction, the section beyond acts as a load equal to its $Z_0$; keep the subscripts in the order of travel, and take the current coefficients from the voltage ones. Times are sums of one-way delays along the path. An echo's height is the product of every coefficient it met on the way out and back. At the generator end, add the arriving echo and its re-reflection.
- *Pools in Practice Exam 2:* the quick-fire set, then one of the two lossy-media problems, one of the two-component wave and the transmitted wave, one of the parallel-plate line and the two pulses, and one of the last three (both-ends diagram, matched source, three sections).

## 5. A way to use it for a review

The same three steps for either exam: the concept checks, then the exam-style set untimed, then the timed practice exam.

| step | Midterm 2 | Midterm 3 |
|---|---|---|
| 1. One variant of each concept question, to find your weak lectures | Practice 5 | Practice 7 |
| 2. The exam-style set, untimed: one variant of each problem; redo the ones you missed with **New variant** until one is right first try | Practice 6 | Practice 8 |
| 3. The timed practice exam, last | Practice Exam 1 | Practice Exam 2 |

Afterwards, sort every lost point the way the past-paper recipe does ([[exams/midterm-2#past-papers|Midterm 2]], [[exams/midterm-3#past-papers|Midterm 3]]) and fix the cheapest pile first. For Midterm 1 there is no timed set: Practice 4 first, then Practice 1 and Practice 2 ([[exams/midterm-1#where-to-practise|Midterm 1 review]]).

**For the final** ([[exams/final#where-to-practise|Final exam]]): nothing on the server covers Lectures 31–37, which the student's note gives six of the nine questions. For the three questions from the midterms, one timed run of each is enough: Practice 1 (the Exam 1 problems), Practice Exam 1 (Midterm 2) and Practice Exam 2 (Midterm 3). The Smith-chart practice is on the site: practice sets 34–37 and the [[exams/final-practice|practice final]].
