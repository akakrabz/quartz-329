---
title: "Faraday's law: emf and current in a loop with a changing field"
description: "Worked variant (seed 3524) of the PrairieLearn question `faraday-loop-emf`: flux, signed emf and current of a stationary N-turn coil in a uniform field that ramps linearly, with the direction from the sign and from Lenz's rule."
tags: [prairielearn, worked-variant, magnetostatics, faraday]
aliases: ["faraday-loop-emf"]
---

This is the PrairieLearn question `magnetostatics/faraday-loop-emf`, the question in the zone "Faraday's law" of **Practice 5 · Magnetostatics — Ampère, Faraday and inductance (Lectures 12–15)**. It draws on Lecture 14: [[2-magnetostatics/14-faradays-law-and-induced-emf#1-the-law-and-the-flux-it-is-about|§1]] (the law, and how $C$ fixes $d\mathbf{S}$), [[2-magnetostatics/14-faradays-law-and-induced-emf#2-moving-loops-the-emf-and-lenz|§2]] (emf, $I = \mathcal{E}/R$ and Lenz) and [[2-magnetostatics/14-faradays-law-and-induced-emf#3-transformer-emf-three-examples-from-the-lecture|§3]] (transformer emf). This page solves one variant (seed 3524). The variants on [pl.vops.ch](https://pl.vops.ch) have different coil sizes, turns, resistance and field. The case also changes: the field either grows ($dB_z/dt > 0$, as here, so the current is clockwise) or shrinks ($dB_z/dt < 0$, so it is counterclockwise). The multiple-choice options appear in a different order in each variant.

## The variant (seed 3524)

A stationary rectangular coil of $N = 5$ turns, sides $a = 5\ \mathrm{cm}$ and $b = 5\ \mathrm{cm}$, lies in the $z = 0$ plane and has total resistance $R = 1\ \Omega$. It is immersed in the spatially uniform, time-varying field

$$
\mathbf{B}(t) = \left(0.5 + 2\,t\right)\hat z\ \ \mathrm{T}\qquad(t \text{ in seconds}).
$$

Take the circulation direction $C$ around the coil to be **counterclockwise when viewed from above** (from $+z$), so that the surface normal is $d\mathbf{S} = \hat z\,dS$.

- **(a)** The magnetic flux through a single turn at $t = 0.1\ \mathrm{s}$: $\Psi =$ ___ mWb
- **(b)** The emf induced around the $N$-turn coil in the direction $C$ (signed): $\mathcal{E} =$ ___ V
- **(c)** The current in the coil, counted positive in the direction $C$: $I =$ ___ mA
- **(d)** Viewed from above, the induced current circulates
  - clockwise (opposite to $C$)
  - counterclockwise (in the direction of $C$)
  - it alternates direction, because the flux changes sign at $t = 0.25$ s
  - it does not circulate: a stationary loop in a uniform field carries no current
- **(e)** At the centre of the coil, the magnetic field produced by the induced current itself points along
  - $-\hat z$
  - in the plane of the loop, along the wire
  - $+\hat z$
  - it is zero, because the induced field cancels $\mathbf{B}$ exactly

Each number box accepts answers within 1 % of the correct value.

<figure class="ece-fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 290" width="640" height="290" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:14px"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><rect x="90.0" y="50.0" width="180.0" height="180.0" rx="0" fill="var(--accent)" stroke="none" stroke-width="1.5" opacity="0.08"/><rect x="90.0" y="50.0" width="180.0" height="180.0" rx="0" fill="none" stroke="currentColor" stroke-width="2.4"/><circle cx="112.0" cy="72.0" r="5.0" fill="none" stroke="var(--accent)" stroke-width="1.4"/><circle cx="112.0" cy="72.0" r="1.8" fill="var(--accent)" stroke="none" stroke-width="1.5"/><circle cx="112.0" cy="117.0" r="5.0" fill="none" stroke="var(--accent)" stroke-width="1.4"/><circle cx="112.0" cy="117.0" r="1.8" fill="var(--accent)" stroke="none" stroke-width="1.5"/><circle cx="112.0" cy="162.0" r="5.0" fill="none" stroke="var(--accent)" stroke-width="1.4"/><circle cx="112.0" cy="162.0" r="1.8" fill="var(--accent)" stroke="none" stroke-width="1.5"/><circle cx="112.0" cy="207.0" r="5.0" fill="none" stroke="var(--accent)" stroke-width="1.4"/><circle cx="112.0" cy="207.0" r="1.8" fill="var(--accent)" stroke="none" stroke-width="1.5"/><circle cx="157.0" cy="72.0" r="5.0" fill="none" stroke="var(--accent)" stroke-width="1.4"/><circle cx="157.0" cy="72.0" r="1.8" fill="var(--accent)" stroke="none" stroke-width="1.5"/><circle cx="157.0" cy="117.0" r="5.0" fill="none" stroke="var(--accent)" stroke-width="1.4"/><circle cx="157.0" cy="117.0" r="1.8" fill="var(--accent)" stroke="none" stroke-width="1.5"/><circle cx="157.0" cy="162.0" r="5.0" fill="none" stroke="var(--accent)" stroke-width="1.4"/><circle cx="157.0" cy="162.0" r="1.8" fill="var(--accent)" stroke="none" stroke-width="1.5"/><circle cx="157.0" cy="207.0" r="5.0" fill="none" stroke="var(--accent)" stroke-width="1.4"/><circle cx="157.0" cy="207.0" r="1.8" fill="var(--accent)" stroke="none" stroke-width="1.5"/><circle cx="202.0" cy="72.0" r="5.0" fill="none" stroke="var(--accent)" stroke-width="1.4"/><circle cx="202.0" cy="72.0" r="1.8" fill="var(--accent)" stroke="none" stroke-width="1.5"/><circle cx="202.0" cy="117.0" r="5.0" fill="none" stroke="var(--accent)" stroke-width="1.4"/><circle cx="202.0" cy="117.0" r="1.8" fill="var(--accent)" stroke="none" stroke-width="1.5"/><circle cx="202.0" cy="162.0" r="5.0" fill="none" stroke="var(--accent)" stroke-width="1.4"/><circle cx="202.0" cy="162.0" r="1.8" fill="var(--accent)" stroke="none" stroke-width="1.5"/><circle cx="202.0" cy="207.0" r="5.0" fill="none" stroke="var(--accent)" stroke-width="1.4"/><circle cx="202.0" cy="207.0" r="1.8" fill="var(--accent)" stroke="none" stroke-width="1.5"/><circle cx="247.0" cy="72.0" r="5.0" fill="none" stroke="var(--accent)" stroke-width="1.4"/><circle cx="247.0" cy="72.0" r="1.8" fill="var(--accent)" stroke="none" stroke-width="1.5"/><circle cx="247.0" cy="117.0" r="5.0" fill="none" stroke="var(--accent)" stroke-width="1.4"/><circle cx="247.0" cy="117.0" r="1.8" fill="var(--accent)" stroke="none" stroke-width="1.5"/><circle cx="247.0" cy="162.0" r="5.0" fill="none" stroke="var(--accent)" stroke-width="1.4"/><circle cx="247.0" cy="162.0" r="1.8" fill="var(--accent)" stroke="none" stroke-width="1.5"/><circle cx="247.0" cy="207.0" r="5.0" fill="none" stroke="var(--accent)" stroke-width="1.4"/><circle cx="247.0" cy="207.0" r="1.8" fill="var(--accent)" stroke="none" stroke-width="1.5"/><path d="M288,210 L288,80" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="5 4" marker-end="url(#ah)" stroke-linejoin="round" stroke-linecap="round"/><text x="294.0" y="140.0" text-anchor="start" fill="var(--muted)" style="font-size:14px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">C</text><line x1="240.0" y1="244.0" x2="130.0" y2="244.0" stroke="var(--hi)" stroke-width="2.6" marker-end="url(#ah)" stroke-linecap="round"/><line x1="76.0" y1="200.0" x2="76.0" y2="90.0" stroke="var(--hi)" stroke-width="2.6" marker-end="url(#ah)" stroke-linecap="round"/><text x="180.0" y="264.0" text-anchor="middle" fill="var(--hi)" style="font-size:12px;font-weight:600;">induced I = 25 mA, clockwise</text><circle cx="180.0" cy="140.0" r="11.0" fill="none" stroke="var(--hi)" stroke-width="1.4"/><line x1="173.2" y1="133.2" x2="186.8" y2="146.8" stroke="var(--hi)" stroke-width="1.4" stroke-linecap="round"/><line x1="173.2" y1="146.8" x2="186.8" y2="133.2" stroke="var(--hi)" stroke-width="1.4" stroke-linecap="round"/><text x="196.0" y="128.0" text-anchor="start" fill="var(--hi)" style="font-size:10.5px;">own field</text><text x="180.0" y="38.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">5 cm × 5 cm, N = 5, R = 1 Ω</text><text x="340.0" y="70.0" text-anchor="start" fill="currentColor" style="font-size:12px;">seen from +z: ẑ points out of the page</text><text x="340.0" y="98.0" text-anchor="start" fill="var(--accent)" style="font-size:12px;font-weight:600;">B = (0.5 + 2t) ẑ T: out of the page, growing</text><text x="340.0" y="126.0" text-anchor="start" fill="var(--muted)" style="font-size:12px;">C counterclockwise, so dS = ẑ dS</text><text x="340.0" y="154.0" text-anchor="start" fill="currentColor" style="font-size:12px;font-weight:600;">emf = −N ab dB/dt = −0.025 V (against C)</text><text x="340.0" y="182.0" text-anchor="start" fill="var(--hi)" style="font-size:12px;font-weight:600;">I = emf/R = −25 mA: clockwise</text><text x="340.0" y="210.0" text-anchor="start" fill="var(--hi)" style="font-size:12px;">its own field at the centre: −ẑ, into the page</text><text x="340.0" y="238.0" text-anchor="start" fill="currentColor" style="font-size:12px;">Lenz: it opposes the growth of +ẑ flux</text></svg><figcaption><strong>Seed 3524, seen from above.</strong> The field comes out of the page and grows. The reference direction C is counterclockwise, which ties d<b>S</b> to +ẑ. The emf comes out negative, so the current runs against C (clockwise). A clockwise current makes a field into the page at the centre, fighting the growth of the outward flux.</figcaption></figure>

Try it yourself before reading on.

## The plan

> [!recipe] Route
> 1. Orientation first: $C$ counterclockwise from above, so $d\mathbf{S} = +\hat z\,dS$ (right-hand rule).
> 2. Flux through one turn: $\Psi(t) = \int\mathbf{B}\cdot d\mathbf{S} = B_z(t)\,ab$, because $\mathbf{B}$ is uniform.
> 3. Emf of $N$ turns in series along $C$: $\mathcal{E} = -N\,d\Psi/dt$.
> 4. Current along $C$: $I = \mathcal{E}/R$. The sign tells you the direction.
> 5. Check with Lenz: the current's own field must oppose the *change* in flux.

## Solution

### (a) Flux through one turn at t = 0.1 s

$\mathbf{B}$ is the same everywhere on the coil and points along $\hat z$, the same direction as $d\mathbf{S}$. So the flux integral is $B_z$ times the area. The area is $ab = (0.05\ \mathrm{m})(0.05\ \mathrm{m}) = 2.5\times10^{-3}\ \mathrm{m^2}$, and at $t = 0.1$ s the field is $B_z = 0.5 + 2(0.1) = 0.7\ \mathrm{T}$:

$$
\Psi = B_z\,ab = (0.7\ \mathrm{T})(2.5\times10^{-3}\ \mathrm{m^2}) = 1.75\times10^{-3}\ \mathrm{Wb}.
$$

**$\Psi = 1.75\ \mathrm{mWb}$**

### (b) Emf around the coil

Faraday's law for one turn is $\oint_C\mathbf{E}\cdot d\mathbf{l} = -d\Psi/dt$, with $\Psi$ computed using the $d\mathbf{S}$ that $C$ fixes. The $N$ turns are in series, and each links the same flux, so their emfs add:

$$
\mathcal{E} = -N\frac{d\Psi}{dt} = -N\,ab\,\frac{dB_z}{dt} = -(5)(2.5\times10^{-3}\ \mathrm{m^2})(2\ \mathrm{T/s}) = -0.025\ \mathrm{V}.
$$

$B_z$ grows linearly, so $d\Psi/dt$ is the same at every instant. The emf is constant, and the time $t = 0.1$ s from part (a) plays no role here. The minus sign is meaningful. It says the emf drives charge *against* $C$.

**$\mathcal{E} = -0.025\ \mathrm{V}$**

### (c) Current

$$
I = \frac{\mathcal{E}}{R} = \frac{-0.025\ \mathrm{V}}{1\ \Omega} = -0.025\ \mathrm{A} = -25\ \mathrm{mA}.
$$

The current is counted positive along $C$, so the negative sign means it actually flows clockwise seen from above. $I = \mathcal{E}/R$ ignores the coil's self-inductance. That is exact here once the current has settled, because $I$ is constant and $L\,dI/dt = 0$ ([[2-magnetostatics/15-inductance-magnetic-energy-and-the-potentials#2-the-rl-decay-and-when-i--ℰr-was-allowed|Lecture 15 §2]]).

**$I = -25\ \mathrm{mA}$**

### (d) Sense of the current

- *Clockwise (opposite to $C$)*: **correct**. $\mathcal{E} < 0$ and $I < 0$ along a counterclockwise $C$.
- *Counterclockwise*: wrong. That is the answer if you drop the minus sign in Faraday's law. It would be right in a variant with a shrinking field.
- *It alternates direction, because the flux changes sign at $t = 0.25$ s*: wrong twice. First, $B_z = 0.5 + 2t$ is positive for every $t \ge 0$. It would be zero only at $t = -0.25$ s. Second, even when the flux does pass through zero, as it can in variants with a negative slope, the emf depends on $d\Psi/dt$. That is constant, so the current keeps its direction.
- *It does not circulate*: wrong. A stationary loop does not need to move. A changing $\mathbf{B}$ is enough, because $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$ makes a circulating $\mathbf{E}$ (transformer emf).

**Clockwise (opposite to $C$).**

### (e) The induced current's own field

Apply the right-hand rule to a clockwise current seen from $+z$: curl your fingers clockwise and your thumb points into the page. So at the centre, the induced current's field is along $-\hat z$. This is Lenz's rule: the $+\hat z$ flux is growing, and the coil answers with a $-\hat z$ field that opposes the growth.

- *$-\hat z$*: **correct**.
- *In the plane of the loop, along the wire*: wrong. At the centre of a flat loop, every side contributes a field normal to the plane.
- *$+\hat z$*: wrong. That would be the field of a counterclockwise current, or "opposing the flux" instead of "opposing the change in flux".
- *It is zero, because the induced field cancels $\mathbf{B}$ exactly*: wrong. Lenz's rule opposes the change. It does not cancel the field. With $25\ \mathrm{mA}$ in 5 turns, the induced field at the centre is only about $2.8\ \mu\mathrm{T}$, against an applied $0.7\ \mathrm{T}$.

**$-\hat z$**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\Psi$ per turn at $t = 0.1$ s | $1.75\ \mathrm{mWb}$ |
| (b) | $\mathcal{E}$ along $C$ | $-0.025\ \mathrm{V}$ |
| (c) | $I$ along $C$ | $-25\ \mathrm{mA}$ |
| (d) | sense seen from above | clockwise (opposite to $C$) |
| (e) | induced field at the centre | $-\hat z$ |

## Traps

> [!trap] What this question is built to catch
> - **Dropping the minus sign.** The signed boxes want $-0.025$ V and $-25$ mA. Writing $+$ is graded wrong, and it also gives the wrong answer to (d).
> - **Forgetting $N$.** The flux in (a) is per turn, but the emf in (b) is for all $N$ turns: $-N\,d\Psi/dt$. Leaving $N$ out gives $-5$ mV and $-5$ mA.
> - **Using $B$ instead of $dB/dt$.** The emf comes from the rate of change, $2$ T/s, not from the field value at $t = 0.1$ s. The time matters only in (a).
> - **cm² instead of m².** $5\ \mathrm{cm}\times5\ \mathrm{cm} = 25\ \mathrm{cm^2} = 2.5\times10^{-3}\ \mathrm{m^2}$. With $a b$ in cm², every number is $10^4$ times too big.
> - **Opposing the flux instead of the change.** The induced field opposes the *change* in flux. Here the flux is $+\hat z$ and growing, so the induced field is $-\hat z$. In a shrinking-field variant, the same $+\hat z$ flux gives a $+\hat z$ induced field.

## How the variants differ

`server.py` draws $N \in \{1, 5, 10, 20, 50\}$, $a, b \in \{5, 10, 20\}$ cm, $R \in \{1, 2, 4, 5, 10\}\ \Omega$, $B_0 \in \{0.2, 0.5, 1, 2\}$ T, slope $k = dB_z/dt \in \{\pm0.5, \pm1, \pm2, \pm4\}$ T/s and $t_1 \in \{0, 0.1, 0.2, 0.5\}$ s. It also shuffles the order of the four options in (d) and in (e). The answers are always

$$
\Psi = (B_0 + kt_1)\,ab,\qquad \mathcal{E} = -N\,ab\,k,\qquad I = \mathcal{E}/R.
$$

The cases:

- **$k > 0$ (growing field, as here)**: $\mathcal{E} < 0$, $I < 0$. The current is clockwise and the induced field is $-\hat z$.
- **$k < 0$ (shrinking field)**: $\mathcal{E} > 0$, $I > 0$. The current is counterclockwise and the induced field is $+\hat z$, propping up the falling flux.
- **$k < 0$ with large $t_1$**: $B_z(t_1) = B_0 + kt_1$ can be negative (e.g. $B_0 = 0.2$, $k = -4$, $t_1 = 0.1$ gives $-0.2$ T). Then (a) is negative, and the sign goes into the box. The flux really does pass through zero at $t = B_0/\lvert k\rvert$, which makes the "alternates direction" option tempting. The emf and current still do not change sign, because $d\Psi/dt$ stays the same.

## Related

- [[2-magnetostatics/14-faradays-law-and-induced-emf#1-the-law-and-the-flux-it-is-about|Lecture 14 §1: the law and the flux]], [[2-magnetostatics/14-faradays-law-and-induced-emf#2-moving-loops-the-emf-and-lenz|§2: emf and Lenz]], [[2-magnetostatics/14-faradays-law-and-induced-emf#3-transformer-emf-three-examples-from-the-lecture|§3: transformer emf examples]]
- [[concepts/faradays-law|Faraday's law]] · [[concepts/magnetic-flux|Magnetic flux]] · [[concepts/electromotive-force|Electromotive force]]
- [[practice/14-faradays-law-and-induced-emf#142-current-from-a-ramping-field|Practice 14.2: current from a ramping field]], [[practice/14-faradays-law-and-induced-emf#144-lenzs-rule-true-or-false|14.4: Lenz's rule, true or false]]
- [[0-toolkit/05-lectures-11-20-summary#4-faradays-law-and-emf-lecture-14|Lectures 11–20 summary §4: Faraday's law and emf]] and [[0-toolkit/05-lectures-11-20-summary#11-the-traps-that-cost-the-most-points|§11: the traps]]
- [[exams/exam-2#problem-types-and-traps|Exam 2: problem types and traps]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
