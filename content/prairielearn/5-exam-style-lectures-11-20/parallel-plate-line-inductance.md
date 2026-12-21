---
title: "Inductance and energy of a magnetically filled parallel-plate line"
description: "Worked variant (seed 9986) of the PrairieLearn question `parallel-plate-line-inductance`: the plate currents, H and B between the plates, the linked flux and inductance, the stored energy two ways, the magnetization surface current of the filling, and how B, Ψ and L scale."
tags: [prairielearn, worked-variant, magnetostatics, exam-2]
aliases: ["parallel-plate-line-inductance"]
---

This is the PrairieLearn question `magnetostatics/parallel-plate-line-inductance`. It appears in **Practice 6 · Exam-style problems, Lectures 11–19** and in the "Inductance" pool of **Practice Exam 1 · Practice exam, Lectures 11–19**, where it can be drawn instead of the mutual-inductance question. It draws on [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential#1-the-current-sheet|Lecture 13 §1]] (the current sheet), [[2-magnetostatics/15-inductance-magnetic-energy-and-the-potentials#3-computing-l-the-ampère-chain|Lecture 15 §3–5]] (inductance, energy, the parallel-plate line) and [[3-maxwell-and-waves/17-magnetization-and-maxwells-equations-in-matter#3-the-magnetization-current|Lecture 17 §3–4]] (magnetization current, $\mathbf{B} = \mu\mathbf{H}$). This page solves one variant, seed 9986. The variants on [pl.vops.ch](https://pl.vops.ch) have different numbers and materials ($\mu_r$ from 10 to 2000); the plates can lie on $y = 0, d$ instead of $x = 0, d$; the current can go out along either plate; and part (f) uses other factors for the gap and the current.

## The variant (seed 9986)

A shorted parallel-plate line is made of two thin, perfectly conducting plates of width $w = 2.5\ \mathrm{cm}$ and length $\ell = 1.5\ \mathrm{m}$, on the planes $x = 0$ and $x = d$, with gap $d = 1.5\ \mathrm{mm}$. The line runs along $z$. A source at $z = 0$ drives a steady current $I = 1.5\ \mathrm{A}$ into the plate at $x = d$. The current flows along that plate to a short at $z = \ell$ and returns along the plate at $x = 0$. Since $d \ll w, \ell$, neglect fringing and treat each plate as a uniform, infinitely thin current sheet.

The gap is completely filled with a powdered-iron composite of relative permeability $\mu_r = 10$. Treat it as linear: the fields here stay well below saturation. Everything outside the plates is air ($\mu_0$). Use $\mu_0 = 4\pi\times10^{-7}\ \mathrm{H/m}$.

<figure class="ece-fig">
<svg viewBox="0 0 420 210" width="420" style="max-width:100%;height:auto" role="img" aria-label="Side view of the shorted parallel-plate line"><rect x="90" y="70" width="230" height="60" fill="currentColor" fill-opacity="0.12" stroke="none"/><g fill="none" stroke="currentColor"><path d="M90 70H320M90 130H320" stroke-width="4"/><path d="M320 70V130" stroke-width="4"/><path d="M90 70H60V88M60 112V130H90" stroke-width="1.5"/><circle cx="60" cy="100" r="12" stroke-width="1.5"/><path d="M60 107V93M55 98L60 92L65 98" stroke-width="1.5"/><path d="M170 56H250M242 51L250 56L242 61" stroke-width="1.5"/><path d="M250 144H170M178 139L170 144L178 149" stroke-width="1.5"/><path d="M360 120H400M394 115L400 120L394 125M360 120V80M355 86L360 80L365 86" stroke-width="1.2"/></g><g fill="currentColor" font-family="sans-serif" font-size="13" text-anchor="middle"><text fill="currentColor" x="210" y="51">I</text><text fill="currentColor" x="210" y="160">I</text><text fill="currentColor" x="205" y="105">magnetic filling</text><text fill="currentColor" x="112" y="64" font-size="12">x = d</text><text fill="currentColor" x="112" y="148" font-size="12">x = 0</text><text fill="currentColor" x="60" y="164" font-size="12">source, z = 0</text><text fill="currentColor" x="320" y="164" font-size="12">short, z = &#8467;</text><text fill="currentColor" x="410" y="124" font-size="12">z</text><text fill="currentColor" x="360" y="74" font-size="12">x</text><text fill="currentColor" x="210" y="24" font-size="12">width w along y, out of the page</text></g></svg>
<figcaption>The variant's figure: side view in the $(z, x)$ plane. The source at $z = 0$ drives $I$ along the top plate ($x = d$) to the short at $z = \ell$; it returns along the bottom plate ($x = 0$). The shaded gap is the magnetic filling; the width $w$ runs along $y$, out of the page.</figcaption>
</figure>

**(a)** The surface current density on each plate, as signed $z$-components (positive along $+\hat{z}$), in A/m: plate at $x = d$, $J_{s,z}$; plate at $x = 0$, $J_{s,z}$.

**(b)** Between the plates, the magnetic field $\mathbf{B}$ points along (PrairieLearn shows these options in a shuffled order)

1. $+\hat{x}$, normal to the plates
2. $-\hat{y}$
3. nowhere: $\mathbf{B} = 0$ between the plates, because the equal and opposite plate currents cancel
4. $+\hat{y}$
5. $+\hat{z}$, along the current in the plate at $x = d$

and its magnitude, with that of $\mathbf{H}$, is: $\lvert\mathbf{H}\rvert$ in A/m, $\lvert\mathbf{B}\rvert$ in mT.

**(c)** The magnetic flux linked by the current path, $\Psi$ in μWb, and the inductance of the line, $L$ in μH.

**(d)** The stored magnetic energy, computed from the field: the energy density in the gap, $w_m$ in J/m³, and the total energy $W$ in μJ (which should agree with $\tfrac12LI^2$).

**(e)** The filling is magnetized. Find the magnetization (bound) surface current density on the face of the filling that touches the plate at $x = d$, as a signed $z$-component $J_{sM,z}$, in kA/m.

**(f)** The line is rebuilt with gap $\tfrac{1}{3}\,d$, still completely filled with the same material and still with gap $\ll w$, and is driven with current $2\,I$. Compared with the original line, by what factors do the field $B$ between the plates, the linked flux $\Psi$ and the inductance $L$ change? (Shuffled on PrairieLearn.)

1. $B\times 2$, $\Psi\times \tfrac{2}{3}$, $L\times \tfrac{2}{3}$
2. $B\times 6$, $\Psi\times 2$, $L\times 1$
3. $B\times 2$, $\Psi\times \tfrac{2}{3}$, $L\times \tfrac{1}{3}$
4. $B\times 2$, $\Psi\times 6$, $L\times 3$

Try it yourself before reading on.

## The plan

> [!recipe] The Ampère chain, with a magnetic filling
> 1. **Plate currents.** The current spreads across the width: $\lvert\mathbf{J}_s\rvert = I/w$, along $+\hat z$ on the outgoing plate and $-\hat z$ on the return plate.
> 2. **$\mathbf{H}$ from the free currents.** Add $\tfrac12\mathbf{J}_s\times\hat n$ for the two plates: they add between the plates and cancel outside. The filling carries no free current, so $\mathbf{H}$ does not depend on $\mu_r$. Then $\mathbf{B} = \mu_r\mu_0\mathbf{H}$.
> 3. **Flux and inductance.** The current path bounds a $d\times\ell$ rectangle in the $(z, x)$ plane: $\Psi = Bd\ell$, $L = \Psi/I$.
> 4. **Energy.** $w_m = \tfrac12\mu H^2$ in the gap only; $W = w_m\,wd\ell$; check against $\tfrac12LI^2$.
> 5. **Magnetization last.** $\mathbf{M} = (\mu_r - 1)\mathbf{H}$, then $\mathbf{J}_{sM} = \mathbf{M}\times\hat n$ with $\hat n$ the filling's outward normal.

## Solution

### (a) The plate currents

The current $I$ spreads uniformly across the width $w$ of each plate:

$$
\lvert\mathbf{J}_s\rvert = \frac{I}{w} = \frac{1.5\ \mathrm{A}}{0.025\ \mathrm{m}} = 60\ \mathrm{A/m}.
$$

The plate at $x = d$ is the outgoing plate: its current flows from the source toward the short, along $+\hat z$. The plate at $x = 0$ carries the return current, along $-\hat z$.

Plate at $x = d$: $J_{s,z} = $ **60 A/m**. Plate at $x = 0$: $J_{s,z} = $ **−60 A/m**.

### (b) The direction and size of $\mathbf{H}$ and $\mathbf{B}$

Take a point in the gap ($0 < x < d$) and add the two sheet fields $\tfrac12\mathbf{J}_s\times\hat n$, with $\hat n$ from each plate toward the point.

- Plate at $x = d$: the point is below it, so $\hat n = -\hat x$. $\tfrac12(60\,\hat z)\times(-\hat x) = -30\,(\hat z\times\hat x) = -30\,\hat y$ A/m.
- Plate at $x = 0$: the point is above it, so $\hat n = +\hat x$. $\tfrac12(-60\,\hat z)\times\hat x = -30\,\hat y$ A/m.

The two halves add:

$$
\mathbf{H} = -60\,\hat y\ \mathrm{A/m} = \frac{I}{w}\,(-\hat y)\qquad(0 < x < d).
$$

Outside the line ($x < 0$ or $x > d$) both plates are on the same side of the point, the two contributions are equal and opposite, and $\mathbf{H} = 0$.

**Why $\mu_r$ does not change $H$.** Ampère's law in matter counts free current only, and the filling carries none. A rectangle around one plate gives $Hw = I$ whether the gap is air or iron. The material changes $\mathbf{B}$:

$$
B = \mu_r\mu_0H = (10)(4\pi\times10^{-7})(60) = 7.540\times10^{-4}\ \mathrm{T} = 0.754\ \mathrm{mT},
$$

along $-\hat y$, the same direction as $\mathbf{H}$.

The options:

1. Wrong. A current sheet's magnetic field is tangential to the sheet. A field normal to the plates is what a charged capacitor has.
2. **Right.** Each plate gives $\tfrac12\mathbf{J}_s\times\hat n$ along $-\hat y$, and the two add.
3. Wrong. The fields cancel *outside* the line. Between the plates they add.
4. Wrong. This is the reversed cross product. Put the current first: $\hat z\times\hat x = +\hat y$, and $\hat n = -\hat x$ for the top plate.
5. Wrong. A sheet's field is perpendicular to its current.

Direction **$-\hat y$**; $\lvert\mathbf{H}\rvert = $ **60 A/m**; $\lvert\mathbf{B}\rvert = $ **0.754 mT**.

### (c) The flux and the inductance

The current path runs out along the top plate, down through the short, back along the bottom plate and up through the source. It bounds a rectangle of height $d$ and length $\ell$ in the $(z, x)$ plane. $\mathbf{B}$ is uniform in the gap and crosses that rectangle at right angles, so

$$
\Psi = B\,d\,\ell = (7.540\times10^{-4}\ \mathrm{T})(1.5\times10^{-3}\ \mathrm{m})(1.5\ \mathrm{m}) = 1.696\times10^{-6}\ \mathrm{Wb}.
$$

$$
L = \frac{\Psi}{I} = \frac{1.696\ \mu\mathrm{Wb}}{1.5\ \mathrm{A}} = 1.131\ \mu\mathrm{H}.
$$

In symbols, $L = \mu_r\mu_0\,d\ell/w$: the per-metre inductance $\mu d/w$ of [[2-magnetostatics/15-inductance-magnetic-energy-and-the-potentials#5-transmission-line-geometries-𝓛-𝓒-and-their-product|Lecture 15 §5]] times $\ell$. The current cancels, and the filling multiplies the air-gap value by $\mu_r = 10$.

$\Psi = $ **1.696 μWb**; $L = $ **1.131 μH**.

### (d) The stored energy, two ways

The energy density in the gap:

$$
w_m = \tfrac12\mu H^2 = \tfrac12BH = \tfrac12(7.540\times10^{-4})(60) = 0.02262\ \mathrm{J/m^3}.
$$

The field fills only the gap (it is zero outside), of volume $wd\ell = (0.025)(1.5\times10^{-3})(1.5) = 5.625\times10^{-5}\ \mathrm{m^3}$:

$$
W = w_m\,wd\ell = (0.02262)(5.625\times10^{-5}) = 1.272\times10^{-6}\ \mathrm{J}.
$$

Check with the circuit formula: $\tfrac12LI^2 = \tfrac12(1.131\times10^{-6})(1.5)^2 = 1.272\times10^{-6}$ J. They agree.

$w_m = $ **0.02262 J/m³**; $W = $ **1.272 μJ**.

### (e) The magnetization surface current

In a linear material $\mathbf{M} = \chi_m\mathbf{H}$, with no $\mu_0$, and $\chi_m = \mu_r - 1 = 9$:

$$
\mathbf{M} = 9\,(-60\,\hat y) = -540\,\hat y\ \mathrm{A/m}.
$$

On the face of the filling at $x = d$, the outward normal of the filling is $\hat n = +\hat x$:

$$
\mathbf{J}_{sM} = \mathbf{M}\times\hat n = (-540\,\hat y)\times\hat x = -540\,(\hat y\times\hat x) = -540\,(-\hat z) = +540\,\hat z\ \mathrm{A/m}.
$$

It flows in the same direction as the free current in the plate it touches. **Check:** free plus bound current on that face is $60 + 540 = 600$ A/m $= \mu_r I/w$. Treating everything as vacuum with these total currents, the sheet formula gives $B = \mu_0(600) = 0.754$ mT, the same as in (b).

$J_{sM,z} = $ **0.54 kA/m**.

### (f) How $B$, $\Psi$ and $L$ scale

Use the three formulas:

- $B = \mu I/w$ has no $d$ in it, so it only follows the current: $\times2$.
- $\Psi = Bd\ell$ follows both: $\times\,2\times\tfrac13 = \tfrac23$.
- $L = \mu d\ell/w$ has no $I$ in it, so it only follows the gap: $\times\tfrac13$.

1. Wrong. $L = \Psi/I$ depends only on the geometry and $\mu$: the current cancels.
2. Wrong. This treats $B$ like a capacitor's $E = V/d$. Here $B$ is set by the surface current alone, whatever the gap.
3. **Right.**
4. Wrong. That is how a capacitance $C = \epsilon w\ell/d$ scales. A wider gap encloses more flux per ampere, so $L$ grows with $d$.

Answer: **option 3**, $B\times2$, $\Psi\times\tfrac23$, $L\times\tfrac13$.

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $J_{s,z}$, plate at $x = d$ | $60$ A/m |
| (a) | $J_{s,z}$, plate at $x = 0$ | $-60$ A/m |
| (b) | direction of $\mathbf{B}$ in the gap | $-\hat y$ |
| (b) | $\lvert\mathbf{H}\rvert$ | $60$ A/m |
| (b) | $\lvert\mathbf{B}\rvert$ | $0.754$ mT |
| (c) | $\Psi$ | $1.696$ μWb |
| (c) | $L$ | $1.131$ μH |
| (d) | $w_m$ | $0.02262$ J/m³ |
| (d) | $W$ | $1.272$ μJ |
| (e) | $J_{sM,z}$ on the face $x = d$ | $0.54$ kA/m |
| (f) | scale factors | $B\times2$, $\Psi\times\tfrac23$, $L\times\tfrac13$ |

## Traps

> [!trap] What this question is built to catch
> - **Multiplying $H$ by $\mu_r$.** Free currents set $\mathbf{H}$; the material sets $\mathbf{B}$. $H = I/w$ with or without the filling.
> - **The cross product reversed.** $\tfrac12\mathbf{J}_s\times\hat n$, current first, $\hat n$ from the plate toward the point. The reversed order gives $+\hat y$.
> - **"Opposite currents cancel".** They cancel outside the line, not between the plates.
> - **Capacitor thinking in (f).** $B$ does not grow when the gap shrinks ($E = V/d$ does), and $L\propto d$, not $1/d$.
> - **$\mathbf{M} = \chi_m\mathbf{H}$ has no $\mu_0$**, and $\mathbf{J}_{sM} = \mathbf{M}\times\hat n$ in that order, with $\hat n$ pointing *out of the filling* (here $+\hat x$, into the plate).
> - **Energy outside the gap.** $\mathbf{H} = 0$ outside the plates, so the volume is $wd\ell$ only.

## How the variants differ

`server.py` randomizes:

- **The material**: a powdered-iron composite ($\mu_r = 10$ or 75), a nickel–zinc ferrite (125 or 800) or a manganese–zinc ferrite (2000), with the numbers chosen so $B$ stays in the linear range.
- **The numbers**: $w$ from 2 to 10 cm, $d$ from 0.2 to 2 mm, $\ell$ from 0.25 to 2 m, $I$ from 0.2 to 10 A.
- **The plate axis**: plates on $x = 0, d$ (this variant) or on $y = 0, d$. With plates on $y = 0, d$, $\mathbf{H}$ lies along $\pm\hat x$ instead of $\pm\hat y$: $\mathbf{H} = s\,(I/w)(\hat u\times\hat z)$, with $\hat y\times\hat z = +\hat x$ and $\hat x\times\hat z = -\hat y$.
- **The outgoing plate**: the plate at $u = d$ (this variant) or the plate at $u = 0$. Swapping it flips the signs in (a), the direction in (b) and the sign of $J_{sM,z}$ in (e). The bound current always runs with the free current of the plate it touches.
- **Part (f)**: the gap is scaled by 2, 3, $\tfrac12$ or $\tfrac13$ and the current by 2, 3, 4, $\tfrac12$, $\tfrac13$ or $\tfrac14$. Always $B\times k_I$, $\Psi\times k_dk_I$, $L\times k_d$.
- **The order of the options** in (b) and (f).

## Related

- [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential#1-the-current-sheet|Lecture 13 §1, the current sheet]]
- [[2-magnetostatics/15-inductance-magnetic-energy-and-the-potentials#3-computing-l-the-ampère-chain|Lecture 15 §3, computing L]] · [[2-magnetostatics/15-inductance-magnetic-energy-and-the-potentials#5-transmission-line-geometries-𝓛-𝓒-and-their-product|§5, line geometries]]
- [[3-maxwell-and-waves/17-magnetization-and-maxwells-equations-in-matter#3-the-magnetization-current|Lecture 17 §3, the magnetization current]] · [[3-maxwell-and-waves/17-magnetization-and-maxwells-equations-in-matter#4-h-redefined-maxwells-equations-in-matter|§4, H redefined]] · [[3-maxwell-and-waves/17-magnetization-and-maxwells-equations-in-matter#6-boundary-conditions-in-magnetic-media|§6, boundary conditions]]
- [[concepts/inductance|Inductance]] · [[concepts/magnetic-energy|Magnetic energy]] · [[concepts/magnetization|Magnetization]] · [[concepts/permeability|Permeability]] · [[concepts/current-sheets-and-slabs|Current sheets and slabs]] · [[concepts/transmission-line-parameters|Transmission-line parameters]]
- Practice: [[practice/15-inductance-and-magnetic-energy#1510-shorted-parallel-plate-line|15.10 Shorted parallel-plate line]] · [[practice/13-current-sheets-solenoids-and-vector-potential#136-parallel-plate-line-find-the-error|13.6 Parallel-plate line, find the error]] · [[practice/17-magnetization-and-maxwell-in-matter#173-ferrite-between-sheets-find-the-error|17.3 Ferrite between sheets, find the error]]
- [[0-toolkit/05-lectures-11-20-summary#5-inductance-energy-potentials-lecture-15|Lectures 11–20 summary §5]] · [[0-toolkit/05-lectures-11-20-summary#7-magnetic-materials-lecture-17|§7, magnetic materials]] · [[0-toolkit/05-lectures-11-20-summary#11-the-traps-that-cost-the-most-points|§11, the traps]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
