---
title: "Motional emf of a rotating rod: polarity, current and power"
description: "Worked variant (seed 4811) of the PrairieLearn question `rotating-rod-emf`: the emf of a rod turning about one end in a uniform field, which end is positive, the current and mechanical power with a load, and a select-all on the homopolar generator."
tags: [prairielearn, worked-variant, magnetostatics, faraday]
aliases: ["rotating-rod-emf"]
---

This is the PrairieLearn question `magnetostatics/rotating-rod-emf`. It is the Lecture 14 item of **Practice 4 · Concept checks, Lectures 12–19**. It draws on motional emf from [[2-magnetostatics/14-faradays-law-and-induced-emf#4-motional-emf-the-sliding-bar|Lecture 14 §4]] and the emf and Lenz's rule of [[2-magnetostatics/14-faradays-law-and-induced-emf#2-moving-loops-the-emf-and-lenz|§2]], with the magnetic force of [[2-magnetostatics/12-magnetic-force-biot-savart-and-amperes-law#1-the-observation-and-the-definition-of-b|Lecture 12 §1]]. This page solves one variant, seed 4811. The variants on [pl.vops.ch](https://pl.vops.ch) have different numbers, a different rotation axis ($x$, $y$ or $z$), and either sense of rotation and either sign of $\mathbf{B}$, which decides whether the tip or the pivot is the positive end.

## The variant (seed 4811)

A thin copper rod of length $L = 25\ \mathrm{cm}$ lies in the $zx$-plane with one end on a fixed pivot at the origin. It turns in that plane about the $y$ axis with constant angular velocity $\boldsymbol{\omega} = 80\,\hat y\ \mathrm{rad/s}$, i.e. counterclockwise as seen from the $+y$ side looking back toward the origin. A uniform, static magnetic field $\mathbf{B} = -150\,\hat y\ \mathrm{mT}$ fills the region.

The rod's free end (the tip) slides on a circular conducting rail of radius $L$ in the same plane, centred on the pivot. The rod, the rail and all leads have negligible resistance, and the self-inductance of any circuit they form is negligible. In parts (a) and (b) nothing else is connected: the circuit is open.

**(a)** The magnitude of the emf generated in the rod, i.e. of the open-circuit voltage between its two ends, $\lvert\mathcal{E}\rvert$, in $\mathrm{mV}$.

**(b)** With the circuit open, which end of the rod is at the higher electric potential?

- the tip (the free end)
- the pivot
- neither: the field is uniform and static, so no emf is induced
- the tip during half of each revolution and the pivot during the other half
- it depends on whether the mobile charges in copper are negative or positive

**(c)** A resistor $R = 5\ \Omega$ is now connected between the pivot and a point of the rail, and $\omega$ is held constant. Find the magnitude of the current through the resistor, $I$, in $\mathrm{mA}$, and the mechanical power $P$ that must be supplied to keep the rod turning (there is no friction), in $\mathrm{mW}$.

**(d)** Select all the true statements about this rod and circuit.

1. The magnitude of the emf equals $\lvert\mathbf{B}\rvert$ times the area the rod sweeps out per unit time.
2. Replacing the resistor by one with a larger resistance would increase the mechanical power needed to keep $\omega$ constant.
3. The emf between the pivot and the tip depends on the rod's angular position.
4. With the resistor connected, the current inside the rod flows from the pivot toward the tip.
5. Adding a uniform field component lying in the plane of rotation would not change the emf between the pivot and the tip.

The question has no figure; this one is drawn for this page.

<figure class="ece-fig">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 320" width="400" height="320" role="img" aria-label="Rod rotating counterclockwise about the y axis seen from +y, field into the page, v cross B pointing toward the pivot" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:13px;max-width:100%"><defs><marker id="ahr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><line x1="25.0" y1="170.0" x2="320.0" y2="170.0" stroke="var(--muted)" stroke-width="1" marker-end="url(#ahr)" stroke-linecap="round"/><text x="326.0" y="174.0" text-anchor="start" fill="currentColor" style="font-style:italic;">z</text><line x1="170.0" y1="305.0" x2="170.0" y2="20.0" stroke="var(--muted)" stroke-width="1" marker-end="url(#ahr)" stroke-linecap="round"/><text x="178.0" y="24.0" text-anchor="start" fill="currentColor" style="font-style:italic;">x</text><text x="160.0" y="186.0" text-anchor="end" fill="var(--muted)" style="font-size:12px;">y ⊙</text><circle cx="170" cy="170" r="120" fill="none" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="6 4"/><line x1="170.0" y1="170.0" x2="247.1" y2="78.1" stroke="currentColor" stroke-width="4" stroke-linecap="round"/><circle cx="170" cy="170" r="4.5" fill="currentColor"/><text x="255.1" y="74.1" text-anchor="start" fill="currentColor" style="font-size:12.5px;">tip</text><text x="180.0" y="200.0" text-anchor="start" fill="currentColor" style="font-size:12.5px;">pivot (+)</text><path d="M184.4 130.5 A42 42 0 0 0 143.0 137.8" fill="none" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#ahr)"/><text x="130.0" y="122.0" text-anchor="end" fill="var(--accent2)" style="font-size:12.5px;">ω = +80 ŷ</text><line x1="231.7" y1="96.5" x2="201.1" y2="70.7" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#ahr)" stroke-linecap="round"/><text x="197.1" y="64.7" text-anchor="end" fill="var(--accent2)" style="font-size:12.5px;font-style:italic;">v</text><line x1="223.1" y1="128.4" x2="198.7" y2="157.5" stroke="var(--hi)" stroke-width="2" marker-end="url(#ahr)" stroke-linecap="round"/><text x="242.4" y="145.4" text-anchor="start" fill="var(--hi)" style="font-size:12.5px;">v × B (toward pivot)</text><circle cx="70.0" cy="70.0" r="6" fill="none" stroke="var(--accent)" stroke-width="1.4"/><line x1="66.3" y1="66.3" x2="73.7" y2="73.7" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/><line x1="66.3" y1="73.7" x2="73.7" y2="66.3" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/><circle cx="70.0" cy="265.0" r="6" fill="none" stroke="var(--accent)" stroke-width="1.4"/><line x1="66.3" y1="261.3" x2="73.7" y2="268.7" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/><line x1="66.3" y1="268.7" x2="73.7" y2="261.3" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/><circle cx="285.0" cy="265.0" r="6" fill="none" stroke="var(--accent)" stroke-width="1.4"/><line x1="281.3" y1="261.3" x2="288.7" y2="268.7" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/><line x1="281.3" y1="268.7" x2="288.7" y2="261.3" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/><text x="70.0" y="54.0" text-anchor="middle" fill="var(--accent)" style="font-size:12px;">B = −150 ŷ mT</text><text x="70.0" y="292.0" text-anchor="middle" fill="var(--accent)" style="font-size:12px;">(into page)</text></svg>
<figcaption>The rod seen from +y, so +ẑ points right, +x̂ up and +ŷ out of the page. It turns counterclockwise (ω = +80 ŷ rad/s) through a field that points into the page (B = −150 ŷ mT). Each point moves with v = ω × r, perpendicular to the rod, and v × B points along the rod toward the pivot, so the pivot is the positive end.</figcaption>
</figure>

Try it yourself before reading on.

## The plan

> [!recipe] Route
> 1. Velocity of the point at distance $s$ from the pivot: $\mathbf{v} = \boldsymbol\omega\times\mathbf{r}$, speed $\omega s$.
> 2. Force per unit charge $\mathbf{v}\times\mathbf{B}$. With $\mathbf{B}$ along the axis it simplifies to $(\boldsymbol\omega\cdot\mathbf{B})\,\mathbf{r}$: along the rod, growing linearly with $s$.
> 3. Integrate along the rod: $\mathcal{E} = \int_0^L(\boldsymbol\omega\cdot\mathbf{B})\,s\,ds = \tfrac12(\boldsymbol\omega\cdot\mathbf{B})L^2$.
> 4. Polarity: positive charge piles up at the end $\mathbf{v}\times\mathbf{B}$ pushes it toward. That end is $+$.
> 5. With the load: $I = \lvert\mathcal{E}\rvert/R$, and $P = \lvert\mathcal{E}\rvert I = I^2R$ (check with the braking torque).

## Solution

### (a) The emf

**Speed along the rod.** Each piece of the rod moves at a different speed, so you cannot use one $v$ for the whole rod. A point at distance $s$ from the pivot moves on a circle with $\mathbf{v} = \boldsymbol\omega\times\mathbf{r}$, speed $\omega s$, perpendicular to the rod.

**Force per unit charge.** Use the vector identity $(\mathbf{a}\times\mathbf{b})\times\mathbf{c} = \mathbf{b}(\mathbf{a}\cdot\mathbf{c}) - \mathbf{a}(\mathbf{b}\cdot\mathbf{c})$:

$$
\mathbf{v}\times\mathbf{B} = (\boldsymbol\omega\times\mathbf{r})\times\mathbf{B} = \mathbf{r}\,(\boldsymbol\omega\cdot\mathbf{B}) - \boldsymbol\omega\,(\mathbf{r}\cdot\mathbf{B}) = (\boldsymbol\omega\cdot\mathbf{B})\,\mathbf{r}.
$$

The last term drops because $\mathbf{r}$ lies in the plane of rotation and $\mathbf{B}$ is along the axis, so $\mathbf{r}\cdot\mathbf{B} = 0$. So $\mathbf{v}\times\mathbf{B}$ points along the rod and grows linearly with $s$.

Here $\boldsymbol\omega\cdot\mathbf{B} = (80\ \mathrm{rad/s})(-0.15\ \mathrm{T}) = -12\ \mathrm{T/s}$.

**Integrate from the pivot to the tip.** With $d\mathbf{l} = \hat s\,ds$ along the rod:

$$
\mathcal{E}_{\text{pivot}\to\text{tip}} = \int_0^L(\mathbf{v}\times\mathbf{B})\cdot d\mathbf{l} = \int_0^L(\boldsymbol\omega\cdot\mathbf{B})\,s\,ds = \tfrac12(\boldsymbol\omega\cdot\mathbf{B})L^2 = \tfrac12(-12)(0.25)^2\ \mathrm{V} = -0.375\ \mathrm{V}.
$$

The magnitude is $\tfrac12B\omega L^2 = 375\ \mathrm{mV}$. Using the tip speed $\omega L = 20\ \mathrm{m/s}$ for the whole rod would give twice this; the average speed is $\omega L/2$.

**Cross-check with the flux rule.** In a time $dt$ the rod sweeps a sector of area $\tfrac12L^2\omega\,dt$. So the flux it cuts per second is $B\cdot\tfrac12L^2\omega = (0.15)(0.5)(0.0625)(80) = 0.375\ \mathrm{V}$. Same answer.

**$\lvert\mathcal{E}\rvert = 375\ \mathrm{mV}$.**

### (b) Which end is positive

$\mathbf{v}\times\mathbf{B} = (\boldsymbol\omega\cdot\mathbf{B})\,\mathbf{r} = -12\,\mathbf{r}$ (in V/m, with $\mathbf{r}$ in metres): it points **inward**, from the tip toward the pivot. It pushes positive charge to the pivot (and negative charge to the tip).

Check it at one instant without the identity. Put the rod along $+\hat z$, so $\mathbf{r} = s\hat z$. Then $\mathbf{v} = 80\hat y\times s\hat z = 80s\,\hat x$, and $\mathbf{v}\times\mathbf{B} = 80s\,\hat x\times(-0.15\,\hat y) = -12s\,\hat z$. That points back toward the pivot.

In the open rod, charge piles up until the electrostatic field cancels $\mathbf{v}\times\mathbf{B}$ inside: $\mathbf{E} = -\mathbf{v}\times\mathbf{B}$. Because $\mathbf{B}$ is static, this $\mathbf{E}$ is curl-free and the potential is well defined:

$$
V_{\text{tip}} - V_{\text{pivot}} = -\int_{\text{pivot}}^{\text{tip}}\mathbf{E}\cdot d\mathbf{l} = \int_{\text{pivot}}^{\text{tip}}(\mathbf{v}\times\mathbf{B})\cdot d\mathbf{l} = -375\ \mathrm{mV}.
$$

The pivot is 375 mV above the tip.

- *The tip:* wrong for this variant's signs. It would be right if $\boldsymbol\omega\cdot\mathbf{B} > 0$.
- *The pivot:* **correct.**
- *Neither, field uniform and static:* wrong. A loop translating rigidly through a uniform field gets no emf, but this rod rotates: its charges move across $\mathbf{B}$.
- *Alternating:* wrong. $(\boldsymbol\omega\cdot\mathbf{B})\,\mathbf{r}$ points inward at every angle. This is a DC (homopolar) generator.
- *Depends on the carriers:* wrong. Every charge feels the same force per unit charge, and the carriers settle where $\mathbf{E} = -\mathbf{v}\times\mathbf{B}$ whatever their sign.

**(b): the pivot.**

### (c) Current and mechanical power

**Current.** The rod is a battery of emf 375 mV with no internal resistance (rod, rail and leads are ideal, and self-inductance is neglected). So

$$
I = \frac{\lvert\mathcal{E}\rvert}{R} = \frac{0.375\ \mathrm{V}}{5\ \Omega} = 0.075\ \mathrm{A}.
$$

Inside the rod, the source, the current flows toward the $+$ end: from the tip to the pivot. It returns from the pivot through $R$ to the rail.

**$I = 75\ \mathrm{mA}$.**

**Power.** The current in the rod sits in $\mathbf{B}$, so it feels $I\,d\mathbf{l}\times\mathbf{B}$. Its torque about the pivot opposes $\boldsymbol\omega$ (Lenz: the induced current brakes the motion that causes it). Its size is

$$
\tau_B = \int_0^L s\,IB\,ds = \tfrac12IBL^2 = \tfrac12(0.075)(0.15)(0.25)^2\ \mathrm{N\,m} = 0.3516\ \mathrm{mN\,m}.
$$

To hold $\omega$ constant the agent must supply an equal torque, so

$$
P = \tau_B\,\omega = \tfrac12IBL^2\omega = \lvert\mathcal{E}\rvert\,I = I^2R = (0.075\ \mathrm{A})^2(5\ \Omega) = 0.028125\ \mathrm{W}.
$$

All of it ends up as heat in $R$. Energy is conserved: mechanical power in, electrical power out.

**$P = 28.1\ \mathrm{mW}$ (exactly 28.125).**

### (d) Select all

1. *$\lvert\mathcal{E}\rvert = B\times$ area swept per unit time.* **True.** The sector swept per second is $\tfrac12L^2\omega$, and $B\cdot\tfrac12L^2\omega = 375\ \mathrm{mV}$, as in the cross-check in (a).
2. *A larger resistance needs more power.* **False.** $P = \mathcal{E}^2/R$. Same emf, larger $R$: less current, less power. (With $R = 10\ \Omega$, $P$ would be $14.06\ \mathrm{mW}$.)
3. *The emf depends on the angle.* **False.** Every position of the rod is equivalent with respect to the axial field; $\tfrac12B\omega L^2$ is constant in time.
4. *Current inside the rod flows from the pivot to the tip.* **False.** In this variant the pivot is the $+$ terminal. Inside the source the current flows toward $+$: tip to pivot.
5. *An in-plane field component would not change the emf.* **True.** For such a component $\mathbf{v}\times\mathbf{B}$ points along the rotation axis, perpendicular to the rod, so it adds nothing to $\int(\mathbf{v}\times\mathbf{B})\cdot d\mathbf{l}$.

**(d): statements 1 and 5 are true.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\lvert\mathcal{E}\rvert$ | $375\ \mathrm{mV}$ |
| (b) | higher-potential end | the pivot |
| (c) | $I$ | $75\ \mathrm{mA}$ |
| (c) | $P$ | $28.1\ \mathrm{mW}$ (28.125) |
| (d) | true statements | 1 and 5 |

## Traps

> [!trap] What this question is built to catch
> - **One speed for the whole rod.** Using the tip speed $\omega L$ doubles the emf. The speed grows linearly from zero at the pivot.
> - **Polarity from a sketch.** Compute $\mathbf{v}\times\mathbf{B}$ with the cross product, or use $(\boldsymbol\omega\cdot\mathbf{B})\,\mathbf{r}$: positive means the tip is $+$, negative means the pivot is $+$.
> - **"Uniform static field, so no emf."** That holds for a rigidly translating loop, not for a rotating rod.
> - **Expecting AC.** The polarity is the same at every angle; this is a DC machine.
> - **Current direction inside the source.** Inside the rod the current flows toward the $+$ end, opposite to its direction through the load.
> - **Power and resistance.** At fixed emf, $P = \mathcal{E}^2/R$ falls as $R$ grows.

## How the variants differ

`server.py` randomizes:

- **Numbers.** $L$ (10 to 40 cm), $\lvert\mathbf{B}\rvert$ (20 to 250 mT), $\omega$ (20 to 120 rad/s), $R$ (0.5 to 10 Ω), kept so that the emf is 10–500 mV and the current 2 mA–1 A.
- **Geometry.** The rotation axis is $x$, $y$ or $z$ (the rod turns in the $yz$, $zx$ or $xy$ plane). The method is the same.
- **Signs.** $\boldsymbol\omega$ and $\mathbf{B}$ each point along $+$ or $-$ the axis. If $\boldsymbol\omega\cdot\mathbf{B} > 0$ the tip is $+$ and the current in the rod flows from the pivot to the tip; if $\boldsymbol\omega\cdot\mathbf{B} < 0$ (this variant) the pivot is $+$. The magnitudes in (a) and (c) do not change.
- **Part (d).** Five statements from a pool of 13, with one to four true. The other true ones: all of the emf is motional ($\partial\mathbf{B}/\partial t = 0$); doubling $L$ multiplies the emf by 4; the tip-speed shortcut overestimates by a factor of 2; reversing the rotation swaps the positive end; with the circuit open no torque is needed. The other false ones: no emf because $\mathbf{B}$ is uniform and static; the magnetic force pushes the rod forward; the current reverses twice per revolution. The statement about the current direction in the rod is true or false depending on the signs.

## Related

- [[2-magnetostatics/14-faradays-law-and-induced-emf#4-motional-emf-the-sliding-bar|Lecture 14 §4, motional emf]] · [[2-magnetostatics/14-faradays-law-and-induced-emf#2-moving-loops-the-emf-and-lenz|§2, the emf and Lenz]]
- [[concepts/motional-emf|Motional emf and the voltmeter paradox]] · [[concepts/electromotive-force|Electromotive force]] · [[concepts/faradays-law|Faraday's law]] · [[concepts/lorentz-force|Lorentz force]]
- Practice: [[practice/14-faradays-law-and-induced-emf#146-rotating-rod-on-a-circular-rail|14.6 Rotating rod on a circular rail]] · [[practice/14-faradays-law-and-induced-emf#145-a-sliding-bar-find-the-error|14.5 A sliding bar, find the error]] · [[practice/14-faradays-law-and-induced-emf#1411-magnetic-braking|14.11 Magnetic braking]]
- [[0-toolkit/05-lectures-11-20-summary#4-faradays-law-and-emf-lecture-14|Lectures 11–20 summary §4]] · [[exams/exam-2|Exam 2]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
