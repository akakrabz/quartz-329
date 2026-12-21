---
title: "Long solenoid: field, flux, inductance and stored energy"
description: "Worked variant (seed 883) of the PrairieLearn question `solenoid-inductance-energy`: the Ampère chain for a long solenoid, from H = nI to the flux per turn, L = NΨ/I, W = ½LI² and the L/R time constant."
tags: [prairielearn, worked-variant, magnetostatics, inductance]
aliases: ["solenoid-inductance-energy"]
---

This is the PrairieLearn question `magnetostatics/solenoid-inductance-energy`, the question in the zone "Inductance and stored energy" of **Practice 5 · Magnetostatics — Ampère, Faraday and inductance (Lectures 12–15)**. It draws on [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential#3-the-solenoid|Lecture 13 §3]] (the field of a solenoid) and on Lecture 15: [[2-magnetostatics/15-inductance-magnetic-energy-and-the-potentials#3-computing-l-the-ampère-chain|§3]] (the Ampère chain for $L$), [[2-magnetostatics/15-inductance-magnetic-energy-and-the-potentials#4-energy-½li²-and-½μh²-per-cubic-metre|§4]] (energy) and [[2-magnetostatics/15-inductance-magnetic-energy-and-the-potentials#2-the-rl-decay-and-when-i--ℰr-was-allowed|§2]] (the RL decay). This page solves one variant (seed 883). The variants on [pl.vops.ch](https://pl.vops.ch) have a different number of turns, length, radius, current and resistance. The method is the same for all of them.

## The variant (seed 883)

A solenoid of length $\ell = 10\ \mathrm{cm}$ and radius $a = 10\ \mathrm{mm}$ is wound with $N = 100$ turns of wire having total resistance $R = 2\ \Omega$, on a non-magnetic core ($\mu = \mu_0 = 4\pi\times10^{-7}\ \mathrm{H/m}$). It carries a steady current $I = 0.5\ \mathrm{A}$. Treat it as a long solenoid (uniform interior field, zero exterior field).

- **(a)** The magnetic field intensity inside the solenoid: $\lvert\mathbf{H}\rvert =$ ___ A/m
- **(b)** The magnetic flux through a single turn: $\Psi =$ ___ $\mu\mathrm{Wb}$
- **(c)** The self-inductance of the solenoid: $L =$ ___ $\mu\mathrm{H}$
- **(d)** The magnetic energy stored in the solenoid: $W =$ ___ $\mu\mathrm{J}$
- **(e)** The current source is replaced by a short circuit at $t = 0$. The time constant with which the current decays through the winding resistance: $\tau =$ ___ $\mu\mathrm{s}$

Each box accepts answers within 1 % of the correct value. Note the units: (b)–(e) are all in micro-units.

Try it yourself before reading on.

## The plan

> [!recipe] Route: the Ampère chain $I\to\mathbf{H}\to\mathbf{B}\to\Psi\to L$
> 1. Ampère's law on a rectangle with one long side inside: $H = nI$ with $n = N/\ell$ turns per metre.
> 2. $B = \mu_0H$, uniform over the cross-section, so the flux through one turn is $\Psi = B\,\pi a^2$.
> 3. All $N$ turns link that flux: $L = N\Psi/I$.
> 4. $W = \tfrac12LI^2$. Check it against $\tfrac12\mu_0H^2$ times the interior volume.
> 5. Shorted coil: $L\,dI/dt = -RI$, so $\tau = L/R$.

## Solution

Convert everything to SI first: $\ell = 0.1\ \mathrm{m}$, $a = 0.01\ \mathrm{m}$.

### (a) Field inside

The winding is a cylindrical sheet of current, $n = N/\ell$ turns per metre, each carrying $I$. Take a rectangle with one side of length $L_r$ inside the coil, parallel to the axis, and the opposite side outside. The outside field is zero, and the short sides are perpendicular to the field inside. So only the inside leg contributes: $H\,L_r = (nL_r)I$, which gives $H = nI$ ([[concepts/solenoids-and-toroids|Solenoids and toroids]]). The field does not depend on the radius or on where you are inside.

$$
n = \frac{N}{\ell} = \frac{100}{0.1\ \mathrm{m}} = 1000\ \mathrm{m^{-1}},\qquad H = nI = 1000\times0.5 = 500\ \mathrm{A/m}.
$$

**$\lvert\mathbf{H}\rvert = 500\ \mathrm{A/m}$**

### (b) Flux through one turn

The core is non-magnetic, so $B = \mu_0H = 4\pi\times10^{-7}\times500 = 6.283\times10^{-4}\ \mathrm{T} = 0.6283\ \mathrm{mT}$. $B$ is uniform over the disc spanned by one turn, so the flux integral is just $B$ times the area:

$$
\Psi = \int\mathbf{B}\cdot d\mathbf{S} = B\,\pi a^2 = (6.283\times10^{-4}\ \mathrm{T})\times\pi(0.01\ \mathrm{m})^2 = (6.283\times10^{-4})(3.1416\times10^{-4})\ \mathrm{Wb} = 1.974\times10^{-7}\ \mathrm{Wb}.
$$

In the box's unit that is $0.1974\ \mu\mathrm{Wb}$.

**$\Psi = 0.1974\ \mu\mathrm{Wb}$**

### (c) Self-inductance

Every one of the $N$ turns links the same $\Psi$. The total flux linkage is $N\Psi$, and the inductance is linkage per ampere:

$$
L = \frac{N\Psi}{I} = \frac{100\times1.974\times10^{-7}\ \mathrm{Wb}}{0.5\ \mathrm{A}} = 3.948\times10^{-5}\ \mathrm{H} = 39.48\ \mu\mathrm{H}.
$$

In closed form, $L = \mu_0N^2\pi a^2/\ell$: the current cancels, as it must. $N$ enters twice: once through the field, since more turns per metre give more $H$, and once through the linkage, since more turns each catch the flux.

**$L = 39.48\ \mu\mathrm{H}$**

### (d) Stored energy

$$
W = \tfrac12LI^2 = \tfrac12\times3.948\times10^{-5}\ \mathrm{H}\times(0.5\ \mathrm{A})^2 = 4.935\times10^{-6}\ \mathrm{J} = 4.935\ \mu\mathrm{J}.
$$

Check it from the field side ([[concepts/magnetic-energy|Magnetic energy]]). The energy density inside is $w = \tfrac12\mu_0H^2 = \tfrac12(4\pi\times10^{-7})(500)^2 = 0.1571\ \mathrm{J/m^3}$. The field fills the interior volume $\pi a^2\ell = 3.142\times10^{-5}\ \mathrm{m^3}$ and is zero outside. So $W = 0.1571\times3.142\times10^{-5} = 4.935\times10^{-6}\ \mathrm{J}$, the same answer.

**$W = 4.935\ \mu\mathrm{J}$**

### (e) Decay time constant

Once the source is replaced by a short, the only things left in the loop are the coil's inductance and its own winding resistance. Going around the loop, the self-emf $-L\,dI/dt$ drives the current through $R$:

$$
RI = -L\frac{dI}{dt}\quad\Longrightarrow\quad I(t) = I_0\,e^{-t/\tau},\qquad \tau = \frac{L}{R} = \frac{3.948\times10^{-5}\ \mathrm{H}}{2\ \Omega} = 1.974\times10^{-5}\ \mathrm{s}.
$$

The stored $4.935\ \mu\mathrm{J}$ ends up as heat in $R$.

**$\tau = 19.74\ \mu\mathrm{s}$**

> [!note] How good is "long" here?
> This coil has $a/\ell = 0.1$. For a finite coil, the on-axis field at the centre is $0.981\,\mu_0nI$ and at the ends about $0.50\,\mu_0nI$. A real coil this shape would therefore have a somewhat smaller $L$ than the long-solenoid value. The question tells you to use the long-solenoid model, and the answer key does.

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\lvert\mathbf{H}\rvert$ inside | $500\ \mathrm{A/m}$ |
| (b) | $\Psi$ per turn | $0.1974\ \mu\mathrm{Wb}$ |
| (c) | $L$ | $39.48\ \mu\mathrm{H}$ |
| (d) | $W$ | $4.935\ \mu\mathrm{J}$ |
| (e) | $\tau$ | $19.74\ \mu\mathrm{s}$ |

## Traps

> [!trap] What this question is built to catch
> - **$N$ instead of $n$.** $H = nI$ with $n = N/\ell$ in turns per **metre**. $H = NI$ gives $50$ A/m here, and $\ell$ in cm gives $5$ A/m.
> - **Dropping one factor of $N$.** $L = \Psi/I$ (forgetting the linkage) gives $0.3948\ \mu\mathrm{H}$, 100 times too small. $L$ goes as $N^2$.
> - **Area slips.** The radius is $a = 10$ mm, so $A = \pi a^2 = 3.142\times10^{-4}\ \mathrm{m^2}$. Treating 10 mm as the diameter gives $\Psi$, $L$, $W$ and $\tau$ four times too small. Leaving $a$ in mm makes them $10^6$ times too big.
> - **Unit prefixes.** The boxes want $\mu$Wb, $\mu$H, $\mu$J and $\mu$s. Type $39.48$, not $3.948\times10^{-5}$.
> - **$\tau$ upside down.** An RL time constant is $L/R$ (an RC one is $RC$). $R/L$ has units of 1/s, and $RL$ has no meaning as a time.
> - **Missing the ½.** $W = \tfrac12LI^2$. The energy-density check $\tfrac12\mu_0H^2\times$ volume catches this.

## How the variants differ

`server.py` draws $N \in \{100, 200, 500, 1000\}$, $\ell \in \{5, 10, 20, 25\}$ cm, $a \in \{2, 5, 10, 20\}$ mm restricted to $a \le \ell/5$, $I \in \{0.5, 1, 2, 5\}$ A and $R \in \{0.5, 1, 2, 5\}\ \Omega$. There is no change of case: the chain is always $H = NI/\ell$, $\Psi = \mu_0H\pi a^2$, $L = \mu_0N^2\pi a^2/\ell$, $W = \tfrac12LI^2$, $\tau = L/R$. Only (a), (b) and (d) depend on $I$; $L$ and $\tau$ do not. The restriction $a \le \ell/5$ keeps the coil long enough for the model, but some draws are at that limit ($a/\ell = 0.2$), where the finite-coil correction is larger than here.

## Related

- [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential#3-the-solenoid|Lecture 13 §3: the solenoid]]
- [[2-magnetostatics/15-inductance-magnetic-energy-and-the-potentials#3-computing-l-the-ampère-chain|Lecture 15 §3: the Ampère chain]], [[2-magnetostatics/15-inductance-magnetic-energy-and-the-potentials#4-energy-½li²-and-½μh²-per-cubic-metre|§4: energy]], [[2-magnetostatics/15-inductance-magnetic-energy-and-the-potentials#2-the-rl-decay-and-when-i--ℰr-was-allowed|§2: the RL decay]]
- [[concepts/solenoids-and-toroids|Solenoids and toroids]] · [[concepts/inductance|Inductance]] · [[concepts/magnetic-energy|Magnetic energy]] · [[concepts/magnetic-flux|Magnetic flux]]
- [[practice/15-inductance-and-magnetic-energy#151-a-long-solenoid-by-the-numbers|Practice 15.1: a long solenoid by the numbers]], [[practice/15-inductance-and-magnetic-energy#152-a-shorted-coil-lets-go|15.2: a shorted coil lets go]]
- [[0-toolkit/05-lectures-11-20-summary#5-inductance-energy-potentials-lecture-15|Lectures 11–20 summary §5: inductance and energy]] and [[0-toolkit/05-lectures-11-20-summary#11-the-traps-that-cost-the-most-points|§11: the traps]]
- [[exams/exam-2#problem-types-and-traps|Exam 2: problem types and traps]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
