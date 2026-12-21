---
title: "Nested solenoids: cancelling the core field, Lenz's rule, and a coaxial loop"
description: "Worked variant (seed 3403) of the PrairieLearn question `nested-solenoids-lenz`: the field of two coaxial ideal solenoids region by region, the inner current that cancels the core field, Lenz's rule for a shorted inner coil, and the emf of a coaxial loop while both currents ramp."
tags: [prairielearn, worked-variant, magnetostatics, exam-2]
aliases: ["nested-solenoids-lenz"]
---

This is the PrairieLearn question `magnetostatics/nested-solenoids-lenz`. It appears in **Practice 6 · Exam-style problems, Lectures 11–19** and **Practice 9 · Final review**. It is also in the "Ampère's law and the vector potential" pool of **Practice Exam 1 · Practice exam, Lectures 11–19** and in the "Lectures 11–20" pool of **Practice Exam 3 · Final practice exam**. It draws on [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential#3-the-solenoid|Lecture 13 §3]] (the ideal solenoid) and on [[2-magnetostatics/14-faradays-law-and-induced-emf#1-the-law-and-the-flux-it-is-about|Lecture 14 §1]] and [[2-magnetostatics/14-faradays-law-and-induced-emf#2-moving-loops-the-emf-and-lenz|§2]] (Faraday's law, the flux, Lenz). This page solves one variant, seed 3403. The variants on [pl.vops.ch](https://pl.vops.ch) have different numbers and can change the case: the common axis can be $x$, $y$ or $z$; $I_1$ can circulate either way; in (d) $I_1$ can decrease instead of increase; and in (e) the loop can sit inside the inner coil or outside both coils instead of between the windings.

## The variant (seed 3403)

Two long, tightly wound solenoids in free space share the $x$ axis; treat both as ideal (infinitely long). Use $\mu_0 = 4\pi\times10^{-7}\ \mathrm{H/m}$.

- Outer coil: radius $a_1 = 6\ \mathrm{cm}$, $n_1 = 1500$ turns/m, current $I_1 = 0.8\ \mathrm{A}$ circulating **counterclockwise** as seen from the $+x$ side (looking back toward the origin).
- Inner coil: radius $a_2 = 1.5\ \mathrm{cm}$, $n_2 = 1200$ turns/m, current $I_2$, counted **positive when it circulates in the same sense as $I_1$**.

Report every field as its signed $x$-component (positive means along $+\hat{x}$); $r$ is the distance from the axis.

<figure class="ece-fig">
<svg viewBox="0 0 220 220" width="220" style="max-width:100%;height:auto" role="img" aria-label="End view seen from the +x side: the outer winding (radius a1, with the sense of I1), the inner winding (radius a2) and the dashed loop of radius r0 used in part (e)"> <circle cx="110" cy="110" r="88.0" fill="none" stroke="currentColor" stroke-width="2"/> <circle cx="110" cy="110" r="22.0" fill="none" stroke="currentColor" stroke-width="1.5"/> <circle cx="110" cy="110" r="55.0" fill="none" stroke="currentColor" stroke-width="1" stroke-dasharray="4 3"/> <polygon points="104.0,22.0 114.0,17.0 114.0,27.0" fill="currentColor"/> <circle cx="110" cy="110" r="4" fill="none" stroke="currentColor"/> <circle cx="110" cy="110" r="1.3" fill="currentColor"/> <text fill="currentColor" x="110" y="216" font-size="10" text-anchor="middle">end view, +x toward you</text> <text fill="currentColor" x="190.3" y="166.2" font-size="11" text-anchor="middle">a<tspan baseline-shift="sub" font-size="8">1</tspan></text> <text fill="currentColor" x="120.3" y="138.2" font-size="11" text-anchor="middle">a<tspan baseline-shift="sub" font-size="8">2</tspan></text> <text fill="currentColor" x="56.8" y="147.3" font-size="11" text-anchor="middle">r<tspan baseline-shift="sub" font-size="8">0</tspan></text> </svg>
<figcaption>The variant's figure: end view from the $+x$ side. Outer winding of radius $a_1$ with the arrow showing $I_1$ counterclockwise, inner winding of radius $a_2$, and the dashed loop of radius $r_0$ used in part (e). The symbol in the centre is $+\hat x$, toward you.</figcaption>
</figure>

**(a)** With $I_2 = 1\ \mathrm{A}$, find $H_x$ in the core, $r < a_2$, in kA/m.

**(b)** What current $I_2$ (signed, counted in $I_1$'s sense) makes $\mathbf{H} = 0$ for $r < a_2$? In A.

**(c)** With the $I_2$ of part (b), find $H_x$ between the windings, $a_2 < r < a_1$, in kA/m.

**(d)** The inner coil is disconnected from its supply and its two ends are joined, so it becomes a closed coil carrying no current. Then $I_1$ slowly **increases**. What current is induced in the inner coil?

1. It circulates opposite to $I_1$, so inside the inner coil its own field opposes the outer coil's field.
2. No current is induced: the inner coil is not connected to the outer coil, and an ideal solenoid has no field outside its own winding.
3. It circulates in the same sense as $I_1$, so inside the inner coil its own field adds to the outer coil's field.
4. No current is induced: the outer coil's field is uniform over the inner coil's cross-section, and a uniform field induces nothing.

**(e)** Now both coils are driven by current sources, with $dI_1/dt = -5\ \mathrm{A/s}$ and $dI_2/dt = -5\ \mathrm{A/s}$ ($I_2$ still counted in $I_1$'s sense). A single circular wire loop of radius $r_0 = 3.75\ \mathrm{cm}$, coaxial with the solenoids (dashed in the figure), is traversed in the same sense as $I_1$. Find the emf around the loop in that direction, in μV.

Try it yourself before reading on.

## The plan

> [!recipe] Region by region, then flux, then Lenz
> 1. **Direction.** $I_1$ is counterclockwise seen from $+x$. By the right-hand rule (fingers along the current, thumb along $\mathbf{H}$), a positive current in either coil makes $\mathbf{H}$ along $+\hat x$ inside that coil.
> 2. **Each ideal coil gives $nI$ inside its own winding and nothing outside.** At a given $r$, add only the coils whose winding encloses that $r$.
> 3. **Cancellation** is one equation, $n_1I_1 + n_2I_2 = 0$.
> 4. **Flux through a coaxial loop**: each coil contributes $\mu_0nI$ times the part of the loop's disk that lies inside that coil. A loop that encloses a whole coil links all of its flux.
> 5. **emf** $= -d\Psi/dt$, with $d\mathbf{S}$ along $+\hat x$ (the loop is traversed in $I_1$'s sense). Check every direction with Lenz.

## Solution

### (a) $H_x$ in the core with $I_2 = 1$ A

A point with $r < a_2$ is inside both windings, so both coils contribute. Both currents are positive in $I_1$'s sense, so both fields point along $+\hat x$:

$$
H_x = n_1I_1 + n_2I_2 = (1500)(0.8) + (1200)(1) = 1200 + 1200 = 2400\ \mathrm{A/m}.
$$

$H_x = $ **2.4 kA/m**.

### (b) The inner current that cancels the core field

Set the core field to zero:

$$
n_1I_1 + n_2I_2 = 0 \quad\Rightarrow\quad I_2 = -\frac{n_1I_1}{n_2} = -\frac{(1500)(0.8)}{1200} = -1\ \mathrm{A}.
$$

The minus sign means the inner current circulates opposite to $I_1$, so the inner coil's field points along $-\hat x$ and cancels the outer coil's field inside it. Note that the cancelling current depends on the turn densities, not on the radii.

$I_2 = $ **−1 A**.

### (c) $H_x$ between the windings

A point with $a_2 < r < a_1$ is inside the outer winding but outside the inner one. An ideal solenoid has no field outside its own winding, whatever its current. So only the outer coil counts:

$$
H_x = n_1I_1 = (1500)(0.8) = 1200\ \mathrm{A/m}.
$$

Cancelling the core field does not cancel the field in the annulus. (Outside both windings, $r > a_1$, $\mathbf{H} = 0$.)

$H_x = $ **1.2 kA/m**.

### (d) Lenz's rule for the shorted inner coil

Each turn of the inner coil sits inside the outer coil and links the flux $\mu_0n_1I_1\,\pi a_2^2$ along $+\hat x$. As $I_1$ increases, that flux grows. By Faraday's law each turn has an emf $-d\Psi/dt$, so current flows in the closed coil. By Lenz's rule the induced current makes a field that opposes the *change*: its field inside the inner coil must point along $-\hat x$, so it circulates opposite to $I_1$.

1. **Right.** The flux through each inner turn is growing, and the induced current's field pushes back against the growth.
2. Wrong. No wire connection is needed for induction. The inner coil sits inside the outer coil, where the outer coil's field is strong.
3. Wrong. That would prop up a shrinking flux. Here the flux is growing.
4. Wrong. Uniform in space is not constant in time. The flux through every inner turn changes, so there is an emf around every turn.

Answer: **option 1**.

### (e) The emf of the coaxial loop

**Where is the loop?** $r_0 = 3.75$ cm lies between the windings ($a_2 = 1.5$ cm $< r_0 <$ $a_1 = 6$ cm).

**The flux.** Traversing the loop in $I_1$'s sense puts $d\mathbf{S}$ along $+\hat x$. Split the disk $r < r_0$ by region:

- The outer coil's field $\mu_0n_1I_1$ fills the whole disk, because the whole disk is inside the outer winding: area $\pi r_0^2$.
- The inner coil's field $\mu_0n_2I_2$ fills only $r < a_2$. The loop encloses the whole inner coil, so it links all of that flux: area $\pi a_2^2$.

$$
\Psi = \mu_0\pi\left(n_1I_1\,r_0^2 + n_2I_2\,a_2^2\right).
$$

**The emf.** Only the currents change:

$$
\mathcal{E} = -\frac{d\Psi}{dt} = -\mu_0\pi\left[n_1\frac{dI_1}{dt}\,r_0^2 + n_2\frac{dI_2}{dt}\,a_2^2\right].
$$

Substitute ($\mu_0\pi = 4\pi^2\times10^{-7} = 3.948\times10^{-6}$ H/m):

$$
\begin{aligned}
\mu_0\pi\,n_1\frac{dI_1}{dt}\,r_0^2 &= (3.948\times10^{-6})(1500)(-5)(0.0375)^2 = -41.64\ \mu\mathrm{Wb/s},\\
\mu_0\pi\,n_2\frac{dI_2}{dt}\,a_2^2 &= (3.948\times10^{-6})(1200)(-5)(0.015)^2 = -5.33\ \mu\mathrm{Wb/s},\\
\mathcal{E} &= -(-41.64 - 5.33)\ \mu\mathrm{V} = 46.97\ \mu\mathrm{V}.
\end{aligned}
$$

**Lenz check.** Both currents fall, so the flux along $+\hat x$ shrinks. The induced emf tries to keep it up, so it drives current in $I_1$'s sense: positive, as found.

$\mathcal{E} = $ **46.97 μV**.

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $H_x$ in the core, $I_2 = 1$ A | $2.4$ kA/m |
| (b) | $I_2$ for zero core field | $-1$ A |
| (c) | $H_x$ between the windings | $1.2$ kA/m |
| (d) | induced current, $I_1$ increasing | option 1: opposite to $I_1$ |
| (e) | emf around the loop, in $I_1$'s sense | $46.97$ μV |

## Traps

> [!trap] What this question is built to catch
> - **Adding the inner coil's field in the annulus.** An ideal solenoid's field stops at its own winding. Between the windings only the outer coil counts, whatever $I_2$ is.
> - **Using $\pi r_0^2$ for the inner coil in (e).** A loop that encloses the inner coil links all of its flux, $\mu_0n_2I_2\,\pi a_2^2$, even though the inner coil's field never reaches the wire.
> - **"No contact, no current" and "uniform field, no emf".** Induction needs a changing flux, not a wire connection and not a gradient.
> - **Lenz opposes the change, not the field.** With $I_1$ increasing the induced current is opposite to $I_1$; with $I_1$ decreasing (other variants) it is in the same sense.
> - **Signs of the ramp rates.** Both rates are negative here, so the emf comes out positive. Keep the signs inside the bracket and check the result with Lenz.

## How the variants differ

`server.py` randomizes:

- **The axis** ($x$, $y$ or $z$) and **the sense of $I_1$** (counterclockwise or clockwise seen from the $+$axis side). With $I_1$ clockwise, positive currents make $\mathbf{H}$ along the $-$axis, so every signed answer in (a) and (c) flips; (b) and the emf in (e) are counted in $I_1$'s sense and do not.
- **The numbers**: $n_1$ from 1000 to 3000 turns/m, $n_2$ from 400 to 2500 turns/m, $a_1$ from 3 to 6 cm, $a_2$ from 1 to 2.5 cm, $I_1$ from 0.2 to 1.5 A, $I_2$ in (a) of either sign.
- **Part (d)**: $I_1$ increases or decreases. Increasing: the induced current is opposite to $I_1$. Decreasing: in the same sense.
- **Part (e)**: the loop is in one of three regions, and the flux changes form:
  - inside the inner coil ($r_0 < a_2$): both fields fill the whole disk, $\Psi = \mu_0\pi r_0^2\,(n_1I_1 + n_2I_2)$;
  - between the windings (this variant): $\Psi = \mu_0\pi\,(n_1I_1r_0^2 + n_2I_2a_2^2)$;
  - outside both coils ($r_0 > a_1$): the loop links all of both fluxes even though $\mathbf{B} = 0$ on the wire, $\Psi = \mu_0\pi\,(n_1I_1a_1^2 + n_2I_2a_2^2)$.

  The ramp rates are $\pm5$ to $\pm40$ A/s, chosen so the two terms do not nearly cancel.
- **The order of the options** in (d) is shuffled.

## Related

- [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential#3-the-solenoid|Lecture 13 §3, the solenoid]]
- [[2-magnetostatics/14-faradays-law-and-induced-emf#1-the-law-and-the-flux-it-is-about|Lecture 14 §1, the flux]] · [[2-magnetostatics/14-faradays-law-and-induced-emf#2-moving-loops-the-emf-and-lenz|§2, the emf and Lenz]]
- [[concepts/solenoids-and-toroids|Solenoids and toroids]] · [[concepts/faradays-law|Faraday's law]] · [[concepts/magnetic-flux|Magnetic flux]] · [[concepts/electromotive-force|Electromotive force]]
- Practice: [[practice/13-current-sheets-solenoids-and-vector-potential#133-a-solenoid-inside-a-solenoid|13.3 A solenoid inside a solenoid]] · [[practice/14-faradays-law-and-induced-emf#144-lenzs-rule-true-or-false|14.4 Lenz's rule, true or false]] · [[practice/14-faradays-law-and-induced-emf#1412-shrinking-ring-in-a-ramping-solenoid|14.12 Shrinking ring in a ramping solenoid]] · [[practice/15-inductance-and-magnetic-energy#158-two-coaxial-solenoids|15.8 Two coaxial solenoids]]
- [[0-toolkit/05-lectures-11-20-summary#3-magnetostatics-lectures-1213|Lectures 11–20 summary §3]] · [[0-toolkit/05-lectures-11-20-summary#4-faradays-law-and-emf-lecture-14|§4, Faraday's law]] · [[0-toolkit/05-lectures-11-20-summary#11-the-traps-that-cost-the-most-points|§11, the traps]]
- [[exams/exam-2#problem-types-and-traps|Exam 2: problem types and traps]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
