---
title: "Lossy capacitor: capacitance, conductance and self-discharge"
description: "Worked variant (seed 412) of the PrairieLearn question `lossy-capacitor-relaxation`: C and G of a coax filled with a slightly conducting dielectric, the time constant ε/σ, the charge left after a given time and the initial discharge current."
tags: [prairielearn, worked-variant, electrostatics, exam-1]
aliases: ["lossy-capacitor-relaxation"]
---

This is the PrairieLearn question `electrostatics/lossy-capacitor-relaxation`. It appears in **Practice 3 · Dielectrics and lossy capacitors (Lectures 8–10)**. It uses the coax capacitance and the leaky capacitor ([[1-electrostatics/10-capacitance-and-conductance#3-the-coaxial-cable|Lecture 10 §3]] and [[1-electrostatics/10-capacitance-and-conductance#6-conductance-the-leaky-capacitor|§6]]) and the relaxation time $\epsilon/\sigma$ ([[1-electrostatics/08-conductors-dielectrics-and-polarization#2-conductors-in-electrostatics|Lecture 8 §2]]). This page solves one variant, seed 412, where the structure is a **coaxial cable**. The variants on [pl.vops.ch](https://pl.vops.ch) change the numbers and draw the geometry from three: parallel plates, a coax, or two concentric spheres. Only part (a) and the number in (b) depend on which one you get.

## The variant (seed 412)

A coaxial cable of length $\ell = 0.5\ \mathrm{m}$ has an inner conductor of radius $a = 0.5\ \mathrm{mm}$ and an outer conductor of inner radius $b = 2.0\ \mathrm{mm}$. The medium between the conductors has permittivity $\epsilon = 6\,\epsilon_0$ and a small conductivity $\sigma = 1\times10^{-8}\ \mathrm{S/m}$. At $t = 0$ the inner (or lower) conductor holds a charge $Q_0 = 2\ \mathrm{nC}$ and the other conductor holds $-Q_0$; there is no external circuit. Use $\epsilon_0 = 8.854\times10^{-12}\ \mathrm{F/m}$ and neglect fringing.

**(a)** The capacitance of the structure: $C$ in $\mathrm{pF}$.

**(b)** The conductance between the two conductors: $G$ in $\mathrm{nS}$.

**(c)** The time constant of the self-discharge: $\tau$ in $\mu\mathrm{s}$.

**(d)** The charge remaining on the inner conductor at $t = 7970\ \mu\mathrm{s}$: $Q(t)$ in $\mathrm{nC}$.

**(e)** The discharge current flowing through the medium at $t = 0^+$: $I(0^+)$ in $\mu\mathrm{A}$.

Each box accepts answers within 1%. Try it yourself before reading on.

## The plan

> [!recipe] One geometric factor, two constants
> 1. $C$ from the geometry: here the coax, $C = 2\pi\epsilon\ell/\ln(b/a)$.
> 2. $G$ from the same geometry with $\epsilon \to \sigma$: $G = (\sigma/\epsilon)\,C$.
> 3. Compare the two formulas before computing: $\tau = C/G = \epsilon/\sigma$. The geometry cancels.
> 4. With no external circuit the charge decays as $Q(t) = Q_0e^{-t/\tau}$.
> 5. The initial current is $I(0^+) = GV_0 = Q_0/\tau$.

## Solution

### (a) Capacitance

Put $+Q_0$ on the inner conductor. Gauss's law on a coaxial cylinder of radius $r$ and length $\ell$ gives $D_r = Q_0/(2\pi r\ell)$, so $E_r = Q_0/(2\pi\epsilon r\ell)$. The voltage from inner to outer is $V_0 = \int_a^b E_r\,dr = \dfrac{Q_0}{2\pi\epsilon\ell}\ln(b/a)$, so

$$
C = \frac{Q_0}{V_0} = \frac{2\pi\epsilon\,\ell}{\ln(b/a)} = \frac{2\pi\,(6\times8.854\times10^{-12})(0.5)}{\ln 4}\ \mathrm{F}
= \frac{1.669\times10^{-10}}{1.386}\ \mathrm{F} = 1.204\times10^{-10}\ \mathrm{F}.
$$

**(a) $C = 120.4\ \mathrm{pF}$.**

### (b) Conductance

The conductivity lets the same field drive a current density $\mathbf{J} = \sigma\mathbf{E}$ from the inner conductor to the outer one. $\mathbf{J}$ and $\mathbf{D} = \epsilon\mathbf{E}$ have the same pattern, so for the same $V$ the current $I = \oint\mathbf{J}\cdot d\mathbf{S}$ and the charge $Q = \oint\mathbf{D}\cdot d\mathbf{S}$ are in the ratio $\sigma/\epsilon$. That is, $G = I/V$ is the capacitance formula with $\epsilon$ replaced by $\sigma$:

$$
G = \frac{2\pi\sigma\ell}{\ln(b/a)} = \frac{\sigma}{\epsilon}\,C = \frac{1\times10^{-8}}{6\times8.854\times10^{-12}}\times120.4\ \mathrm{pF} = 188.2\ \mathrm{s^{-1}}\times120.4\ \mathrm{pF} = 2.266\times10^{-8}\ \mathrm{S}.
$$

Check directly: $2\pi(10^{-8})(0.5)/\ln 4 = 3.142\times10^{-8}/1.386 = 2.266\times10^{-8}\ \mathrm{S}$.

**(b) $G = 22.66\ \mathrm{nS}$.**

### (c) Time constant

The lossy capacitor is $C$ in parallel with $G$, and nothing else is connected. The current through $G$ comes off the plates: $C\,dV/dt = -GV$, so $dQ/dt = -Q/\tau$ with

$$
\tau = \frac{C}{G} = \frac{\epsilon}{\sigma} = \frac{6\times8.854\times10^{-12}}{1\times10^{-8}}\ \mathrm{s} = 5.312\times10^{-3}\ \mathrm{s}.
$$

The geometry has cancelled: plates, coax or spheres filled with this medium all discharge with this $\tau$. It is the charge-relaxation time of the medium itself (Lecture 8).

**(c) $\tau = 5312\ \mu\mathrm{s}$** (that is, $5.312\ \mathrm{ms}$; the box wants microseconds).

### (d) Charge left at $t = 7970\ \mu\mathrm{s}$

$$
Q(t) = Q_0\,e^{-t/\tau} = 2\ \mathrm{nC}\times e^{-7970/5312} = 2\ \mathrm{nC}\times e^{-1.500} = 2\times0.2231\ \mathrm{nC}.
$$

The time is about $1.5\tau$, so a bit less than a quarter of the charge is left.

**(d) $Q(t) = 0.4462\ \mathrm{nC}$.**

### (e) Current at $t = 0^+$

At $t = 0^+$ the voltage is still $V_0 = Q_0/C = 2\ \mathrm{nC}/120.4\ \mathrm{pF} = 16.61\ \mathrm{V}$, so

$$
I(0^+) = GV_0 = \frac{G}{C}\,Q_0 = \frac{Q_0}{\tau} = \frac{2\times10^{-9}\ \mathrm{C}}{5.312\times10^{-3}\ \mathrm{s}} = 3.765\times10^{-7}\ \mathrm{A}.
$$

It is also $-dQ/dt$ at $t = 0$: the initial slope of the exponential.

**(e) $I(0^+) = 0.3765\ \mu\mathrm{A}$.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $C$ | $120.4\ \mathrm{pF}$ |
| (b) | $G$ | $22.66\ \mathrm{nS}$ |
| (c) | $\tau$ | $5312\ \mu\mathrm{s}$ |
| (d) | $Q$ at $t = 7970\ \mu\mathrm{s}$ | $0.4462\ \mathrm{nC}$ |
| (e) | $I(0^+)$ | $0.3765\ \mu\mathrm{A}$ |

## Traps

> [!trap] What this question is built to catch
> - **Working out $G$ by a long route** and then $\tau = C/G$ by division, with rounding errors. Compare the formulas first: $\tau = \epsilon/\sigma$ whatever the geometry.
> - **Thinking a bigger or smaller capacitor discharges faster.** $C$ and $G$ scale together; $\tau$ depends only on the medium.
> - **$\log_{10}$ instead of $\ln$** in the coax formula. $\ln 4 = 1.386$, $\log_{10}4 = 0.602$.
> - **Units.** $\tau$ comes out in seconds; the box wants $\mu\mathrm{s}$. $G$ in $\mathrm{nS}$, $I$ in $\mu\mathrm{A}$.
> - **Using $I = Q_0/C$ or $I = GQ_0$.** The initial current is $GV_0 = Q_0/\tau$.

## How the variants differ

`server.py` draws the geometry, then the numbers:

- **parallel plates**, $A \in \{10, 20, 50, 100\}\ \mathrm{cm^2}$, $d \in \{0.5, 1, 2\}$ mm: $C = \epsilon A/d$, $G = \sigma A/d$;
- **coax** (this page), $a \in \{0.5, 1, 2\}$ mm, $b/a \in \{2, 3, 4, 5\}$, $\ell \in \{0.5, 1, 2\}$ m: $C = 2\pi\epsilon\ell/\ln(b/a)$, $G = 2\pi\sigma\ell/\ln(b/a)$;
- **concentric spheres**, $a \in \{1, 2, 5, 10\}$ cm, $b/a \in \{2, 3, 4\}$: $C = 4\pi\epsilon ab/(b-a)$, $G = 4\pi\sigma ab/(b-a)$.

In every case $\epsilon_r \in \{2, 2.2, 3, 4, 5, 6\}$, $\sigma \in \{1, 2, 5\}\times10^{-8}$, $10^{-7}$ or $10^{-6}$ S/m, and $Q_0 \in \{1, 2, 5, 10\}$ nC. The time in (d) is $0.5$, $1.5$, $2$ or $3$ times $\tau$, rounded to three figures, so $Q(t)/Q_0$ is close to $e^{-0.5}$, $e^{-1.5}$, $e^{-2}$ or $e^{-3}$. Parts (c), (d) and (e) never depend on the geometry.

## Related

- [[1-electrostatics/10-capacitance-and-conductance#6-conductance-the-leaky-capacitor|Lecture 10 §6: conductance, the leaky capacitor]] and [[1-electrostatics/10-capacitance-and-conductance#3-the-coaxial-cable|§3: the coaxial cable]]
- [[1-electrostatics/08-conductors-dielectrics-and-polarization#2-conductors-in-electrostatics|Lecture 8 §2: relaxation time ε/σ]]
- [[concepts/conductance|Conductance and the leaky capacitor]], [[concepts/capacitance|Capacitance]]
- [[practice/10-capacitance-and-conductance#103-leakage-of-a-long-cable|Practice 10.3: leakage of a long cable]], [[practice/10-capacitance-and-conductance#105-which-capacitor-leaks-first|10.5: which capacitor leaks first]], [[practice/10-capacitance-and-conductance#109-leaky-spheres-one-lossy-half|10.9: leaky spheres, one lossy half]]
- [[practice/08-conductors-dielectrics-and-polarization#82-four-relaxation-times|Practice 8.2: four relaxation times]]
- [[exams/exam-1#problem-types-and-traps|Exam 1: problem types and traps]] (type 5, which ends with $C$ or $G$)
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
