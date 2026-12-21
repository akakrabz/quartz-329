---
title: "Line parameters and reading V and I waves on a TEM line"
description: "Worked variant (seed 2856) of the PrairieLearn question `line-parameters-waves`: the line parameters, speed and Z₀ of a glass-filled coax, then V, I, direction and power of a Gaussian pulse on it, and how v and Z₀ change when the filling is replaced by air."
tags: [prairielearn, worked-variant, transmission-lines]
aliases: ["line-parameters-waves"]
---

This is the PrairieLearn question `transmission-lines/line-parameters-waves`, the Lecture 27 question of **Practice 7 · Concept checks, Lectures 20–30**. It draws on [[4-transmission-lines/27-guided-tem-waves-on-transmission-lines|Lecture 27]]: the line parameters from the geometrical factor, the d'Alembert waves $V = f(t\mp z/v)$ with $I = \pm V/Z_0$, and the power $p = VI$. This page solves one variant (seed 2856). The variants on [pl.vops.ch](https://pl.vops.ch) have different numbers and sometimes a different case: a parallel-plate line instead of a coax, a pulse written in $z\mp vt$ instead of $t\mp z/v$, a pulse travelling toward $+z$, a negative amplitude, a different change to the line in (e), and a different six statements in (b).

## The variant (seed 2856)

A long, lossless transmission line along $z$ is a coaxial cable with inner-conductor radius $a = 0.4\ \text{mm}$ and outer-conductor inner radius $b = 0.8\ \text{mm}$. The space between the conductors is filled with a glass ($\epsilon_r = 6.25$, $\mu_r = 1$). Take $\mu_0 = 4\pi\times10^{-7}\ \text{H/m}$ and $\epsilon_0 = 10^{-9}/36\pi\ \text{F/m}$, so that $c = 3\times10^{8}\ \text{m/s}$ and $\eta_0 = 120\pi\ \Omega$.

Reference directions: $V(z,t)$ is the potential of the inner conductor relative to the outer one, and $I(z,t)$ is the current along $+z$ on the inner conductor (the outer conductor carries the return current).

**(a)** Find the inductance and capacitance per unit length, the wave speed and the characteristic impedance of the line. Boxes: $\mathcal{L}$ in nH/m, $\mathcal{C}$ in pF/m, $v$ in units of $10^8$ m/s, $Z_0$ in Ω.

**(b)** Select every true statement about TEM waves on lossless two-conductor lines, each filled with one homogeneous medium. PrairieLearn shows six statements drawn from a pool of fifteen; these are the six drawn for this seed:

- A. Signals on a coax travel faster when the ratio $b/a$ of its radii is larger.
- B. Of two lines with the same cross-section and filling, the longer one has the larger $Z_0$.
- C. Doubling the plate width $W$ of a parallel-plate line, with the gap fixed, doubles its $Z_0$.
- D. Halving both radii of a coax, with the same filling, halves its capacitance per metre.
- E. A single wave travelling toward $-z$ with $V>0$ has $I>0$, with $V$ and $I$ defined by the reference directions above.
- F. For any two-conductor line filled with one homogeneous medium, $\mathcal{L}\mathcal{C} = \mu\epsilon$.

**(c)** The line carries a single pulse; at the times and places considered nothing has been reflected. Its voltage is

$$
V(z,t) = 4\,\exp\!\left[-\left(\frac{t + z/v - 150\ \text{ns}}{20\ \text{ns}}\right)^{2}\right]\ \text{V},
$$

where $v$ is the wave speed of this line. Find $V$ (in V) and $I$ (in mA) at $z = 1.2\ \text{m}$, $t = 160\ \text{ns}$ (signed, with the reference directions above), and the direction in which the pulse travels: toward $+z$ / toward $-z$ / neither: it oscillates in place, like a standing wave / it cannot be told without knowing the sign of the current.

**(d)** At that point and instant, find the power carried along the line in the $+z$ direction, in W (negative if it flows toward $-z$).

**(e)** The line is rebuilt so that the filling is replaced by air ($\epsilon_r = 1$, $\mu_r = 1$), with the same conductors. How do the wave speed and the characteristic impedance change?

- $v$ multiplied by 2.5; $Z_0$ multiplied by 0.4
- $v$ unchanged; $Z_0$ unchanged
- $v$ multiplied by 2.5; $Z_0$ multiplied by 2.5
- $v$ multiplied by 2.5; $Z_0$ unchanged
- $v$ unchanged; $Z_0$ multiplied by 2.5

Try it yourself before reading on.

## The plan

> [!recipe] Route
> 1. Find the geometrical factor of the cross-section: for a coax $\text{GF} = 2\pi/\ln(b/a)$. Then $\mathcal{C} = \epsilon\,\text{GF}$ and $\mathcal{L} = \mu/\text{GF}$.
> 2. $v = 1/\sqrt{\mathcal{L}\mathcal{C}}$ and $Z_0 = \sqrt{\mathcal{L}/\mathcal{C}}$. Check: $\mathcal{L}\mathcal{C} = \mu\epsilon$, so $v = c/\sqrt{\epsilon_r}$.
> 3. For the pulse, read the direction from the argument: $t + z/v$ travels toward $-z$.
> 4. Evaluate $V$ at the point; then $I = -V/Z_0$ for a backward wave, and $p = VI$.
> 5. For the rebuilt line, ask which of $v$ and $Z_0$ depends on the filling and which on the geometry.

## Solution

### (a) Line parameters, speed and $Z_0$

Every line filled with one homogeneous medium has $\mathcal{C} = \epsilon\,\text{GF}$ and $\mathcal{L} = \mu/\text{GF}$ with the same geometrical factor ([[4-transmission-lines/27-guided-tem-waves-on-transmission-lines#4-other-cross-sections-the-geometrical-factor|Lecture 27 §4]]). Here $b/a = 2$:

$$
\text{GF} = \frac{2\pi}{\ln(b/a)} = \frac{2\pi}{\ln 2} = 9.065 .
$$

The inductance does not care about the glass ($\mu_r = 1$):

$$
\mathcal{L} = \frac{\mu_0}{2\pi}\ln\frac ba = (2\times10^{-7}\ \text{H/m})(0.6931) = 1.386\times10^{-7}\ \text{H/m} = 138.6\ \text{nH/m}.
$$

The capacitance carries the full $\epsilon = 6.25\,\epsilon_0 = 5.526\times10^{-11}$ F/m:

$$
\mathcal{C} = \epsilon\,\text{GF} = (5.526\times10^{-11}\ \text{F/m})(9.065) = 5.009\times10^{-10}\ \text{F/m} = 500.9\ \text{pF/m}.
$$

Check the product: $\mathcal{L}\mathcal{C} = 6.944\times10^{-17}\ \text{s}^2/\text{m}^2 = \mu_0\epsilon$, as it must be. So the speed is that of a plane wave in the glass:

$$
v = \frac{1}{\sqrt{\mathcal{L}\mathcal{C}}} = \frac{c}{\sqrt{\epsilon_r}} = \frac{3\times10^8\ \text{m/s}}{2.5} = 1.2\times10^8\ \text{m/s}.
$$

The characteristic impedance is the ratio:

$$
Z_0 = \sqrt{\frac{\mathcal{L}}{\mathcal{C}}} = \sqrt{\frac{1.386\times10^{-7}}{5.009\times10^{-10}}}\ \Omega = 16.64\ \Omega .
$$

Same number the short way: $\eta = \eta_0/\sqrt{\epsilon_r} = 150.8\ \Omega$ and $Z_0 = \eta/\text{GF} = (\eta/2\pi)\ln(b/a) = (24\ \Omega)\ln 2 = 16.64\ \Omega$.

**$\mathcal{L} = 138.6$ nH/m, $\mathcal{C} = 500.9$ pF/m, $v = 1.2\times10^8$ m/s (type 1.2), $Z_0 = 16.64\ \Omega$.**

### (b) The six statements

- **A. False.** $v = 1/\sqrt{\mathcal{L}\mathcal{C}} = 1/\sqrt{\mu\epsilon}$: the GF cancels in the product, so $b/a$ does not enter the speed. Only the filling sets $v$.
- **B. False.** $Z_0 = \sqrt{\mathcal{L}/\mathcal{C}}$ is a ratio of per-metre quantities. The length of the line never enters.
- **C. False.** For plates $\text{GF} = W/d$ and $Z_0 = \eta\,d/W$. Doubling $W$ doubles $\mathcal{C}$ and halves $\mathcal{L}$, so $Z_0$ is **halved**, not doubled.
- **D. False.** $\mathcal{C} = 2\pi\epsilon/\ln(b/a)$ depends only on the ratio $b/a$, which halving both radii leaves at 2. The capacitance per metre is unchanged.
- **E. False.** A backward wave has $I = -V/Z_0$ ([[4-transmission-lines/27-guided-tem-waves-on-transmission-lines#3-wave-equation-speed-and-characteristic-impedance|Lecture 27 §3]]). With $V>0$ the current along $+z$ on the inner conductor is negative. Part (c) is exactly this case.
- **F. True.** $\mathcal{C} = \epsilon\,\text{GF}$ and $\mathcal{L} = \mu/\text{GF}$ share one GF, which cancels: $\mathcal{L}\mathcal{C} = \mu\epsilon$. Part (a) checked it numerically.

**Select F only.**

### (c) $V$, $I$ and the direction

Direction first. The pulse depends on $z$ and $t$ only through $t + z/v$. Follow the peak, where the bracket is zero: $t + z/v = 150$ ns. As $t$ grows, $z$ must shrink to keep the sum fixed. So the shape slides rigidly **toward $-z$**. It is not a standing wave (that would be a function of $z$ times a function of $t$), and the argument alone decides the direction; no current is needed.

Now the value. Convert $z/v$ to time: $z/v = 1.2\ \text{m}/(1.2\times10^8\ \text{m/s}) = 10$ ns. The bracket is

$$
\frac{t + z/v - 150\ \text{ns}}{20\ \text{ns}} = \frac{160 + 10 - 150}{20} = 1,
$$

so

$$
V = 4e^{-1}\ \text{V} = 1.472\ \text{V}.
$$

For a wave toward $-z$, $I = -V/Z_0$ (put $V = f(t+z/v)$ into $-\partial I/\partial z = \mathcal{C}\,\partial V/\partial t$):

$$
I = -\frac{1.472\ \text{V}}{16.64\ \Omega} = -0.08846\ \text{A} = -88.46\ \text{mA}.
$$

The minus sign means the current on the inner conductor at that point flows toward $-z$, with the pulse.

**$V = 1.472$ V, $I = -88.46$ mA, toward $-z$.**

### (d) Power

The power carried along $+z$ is $p = VI$ ([[4-transmission-lines/27-guided-tem-waves-on-transmission-lines#7-power-on-the-line|Lecture 27 §7]]):

$$
p = (1.472\ \text{V})(-0.08846\ \text{A}) = -\frac{V^2}{Z_0} = -0.1302\ \text{W}.
$$

Negative: the power flows toward $-z$, with the pulse. A single wave always carries its power in its own direction, whatever the sign of $V$, because $p = \pm V^2/Z_0$.

**$p = -0.1302$ W.**

### (e) Replacing the glass by air

Track each quantity:

- $\mathcal{L} = \mu_0/\text{GF}$ does not involve $\epsilon$: unchanged.
- $\mathcal{C} = \epsilon\,\text{GF}$ drops by the factor 6.25.
- $v = 1/\sqrt{\mathcal{L}\mathcal{C}}$ goes up by $\sqrt{6.25} = 2.5$: from $1.2\times10^8$ to $3\times10^8$ m/s.
- $Z_0 = \sqrt{\mathcal{L}/\mathcal{C}}$ also goes up by $\sqrt{6.25} = 2.5$: from $16.64$ to $41.59\ \Omega$ ($= 60\ln 2$).

Why the other options fail:

- "$Z_0$ unchanged" (with or without a change in $v$) forgets that $Z_0 = \eta/\text{GF}$ and $\eta = \sqrt{\mu/\epsilon}$ depends on the filling.
- "$Z_0$ multiplied by 0.4" inverts the factor: $\mathcal{C}$ falls, so $\mathcal{L}/\mathcal{C}$ rises.
- "$v$ unchanged" forgets that $v = 1/\sqrt{\mu\epsilon}$ is the filling's plane-wave speed.

**$v$ multiplied by 2.5; $Z_0$ multiplied by 2.5.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\mathcal{L}$ | 138.6 nH/m |
| (a) | $\mathcal{C}$ | 500.9 pF/m |
| (a) | $v$ | $1.2\times10^8$ m/s (type 1.2) |
| (a) | $Z_0$ | 16.64 Ω |
| (b) | true statements | F only ($\mathcal{L}\mathcal{C} = \mu\epsilon$) |
| (c) | $V(1.2\ \text{m}, 160\ \text{ns})$ | 1.472 V |
| (c) | $I(1.2\ \text{m}, 160\ \text{ns})$ | −88.46 mA |
| (c) | direction | toward $-z$ |
| (d) | $p$ | −0.1302 W |
| (e) | rebuilt with air | $v$ × 2.5; $Z_0$ × 2.5 |

## Traps

> [!trap] What this question is built to catch
> - **The sign of $I$ for a backward wave.** $I = -V/Z_0$ toward $-z$. Typing $+88.46$ mA is the most common slip; the reference direction for $I$ is fixed ($+z$ on the inner conductor), not "the way the wave goes".
> - **Reading the direction.** $t + z/v$ (or $z + vt$) means toward $-z$. The sign of the amplitude has nothing to do with the direction.
> - **$Z_0$ is not $\eta$ and not a resistance.** $Z_0 = \eta/\text{GF}$ carries the geometry; a lossless line dissipates nothing.
> - **What depends on what.** $v$ depends on the filling only; $Z_0$ on filling and geometry. Scaling every dimension by the same factor changes neither, because GF is a ratio.
> - **Units in the boxes.** $\mathcal{L}$ in nH/m, $\mathcal{C}$ in pF/m, $v$ in units of $10^8$ m/s, $I$ in mA.
> - **The sign of $p$.** Power flows with the wave, so a backward pulse has $p<0$ even when $V>0$.

## How the variants differ

`server.py` randomizes:

- **The line.** A coax ($a$ from 0.3 to 1.5 mm, $b/a$ from 2 to 8) or a parallel-plate line ($W$ from 8 to 30 mm, $d$ from 0.5 to 2 mm, $W/d\ge8$). For plates use $\text{GF} = W/d$: $\mathcal{L} = \mu_0d/W$, $\mathcal{C} = \epsilon W/d$, $Z_0 = \eta d/W$, and $V$ is the plate at $x = 0$ relative to the plate at $x = d$.
- **The filling.** Air, polyethylene (2.25), polystyrene (2.56), an epoxy resin (4), a glass (6.25) or alumina (9). Only $\mathcal{C}$, $v$ and $Z_0$ feel it.
- **The pulse.** Amplitude 3 to 15 V, sometimes negative; direction $+z$ or $-z$; written as a function of $t\mp z/v$ (width in ns) or of $z\mp vt$ (width in m). The point is chosen so that the bracket equals $0$, $\pm0.5$ or $\pm1$, so $V = V_0$, $V_0e^{-1/4}$ or $V_0e^{-1}$. A forward pulse has $I = +V/Z_0$ and $p = +V^2/Z_0$; a backward one has $I = -V/Z_0$ and $p = -V^2/Z_0$. A negative amplitude flips $V$ and $I$ but never the sign of $p$.
- **The change in (e).** One of: every dimension multiplied by 2 or 3 (neither $v$ nor $Z_0$ changes); a new filling ($v$ and $Z_0$ both multiplied by $\sqrt{\epsilon_{r,\text{old}}/\epsilon_{r,\text{new}}}$); for a coax, the outer radius raised to $b' = b^2/a$ ($\ln(b'/a) = 2\ln(b/a)$: $Z_0$ doubles, $v$ unchanged); for plates, the width doubled ($Z_0$ halved) or the gap doubled ($Z_0$ doubled), $v$ unchanged in both.
- **The six statements in (b)**, drawn from fifteen (at most four true). The pool:
  - True: $\mathcal{L}\mathcal{C} = \mu\epsilon$ for any homogeneously filled line.
  - True: the voltage and current waves travel at the same speed.
  - True: $I = +V/Z_0$ toward $+z$, $I = -V/Z_0$ toward $-z$.
  - True: $Z_0$ depends on cross-section and filling, $v$ on the filling only.
  - True: a section $\Delta z\ll\lambda$ is a series inductor $\mathcal{L}\Delta z$ followed by a shunt capacitor $\mathcal{C}\Delta z$ ([[4-transmission-lines/27-guided-tem-waves-on-transmission-lines#6-the-distributed-circuit-model|Lecture 27 §6]]).
  - True: for one travelling wave the electric and magnetic energies per metre are equal ($\tfrac12\mathcal{L}I^2 = \tfrac12\mathcal{C}V^2$).
  - True: with both waves present, $V/I = Z_0(f+g)/(f-g)$ is in general neither $+Z_0$ nor $-Z_0$.
  - False: the longer line has the larger $Z_0$ (length never enters).
  - False: $Z_0$ is a resistance that dissipates $I^2Z_0$ per metre.
  - False: doubling a plate line's width doubles $Z_0$ (it halves it).
  - False: a coax with larger $b/a$ is faster ($v$ is the filling's).
  - False: a backward wave with $V>0$ has $I>0$.
  - False: halving both radii halves $\mathcal{C}$ (only $b/a$ matters).
  - False: $Z_0 = \eta$ for every line.
  - False: $VI$ has a cross term $2fg/Z_0$ ($VI = (f^2-g^2)/Z_0$).

## Related

- [[4-transmission-lines/27-guided-tem-waves-on-transmission-lines#3-wave-equation-speed-and-characteristic-impedance|Lecture 27 §3: waves, speed and $Z_0$]]
- [[4-transmission-lines/27-guided-tem-waves-on-transmission-lines#4-other-cross-sections-the-geometrical-factor|Lecture 27 §4: the geometrical factor]]
- [[4-transmission-lines/27-guided-tem-waves-on-transmission-lines#7-power-on-the-line|Lecture 27 §7: power on the line]]
- [[concepts/characteristic-impedance|Characteristic impedance]] · [[concepts/telegraphers-equations|Telegrapher's equations]]
- [[practice/27-transmission-line-basics|Practice — Lecture 27]], especially [[practice/27-transmission-line-basics#279-a-pulse-on-a-coax|27.9 A pulse on a coax]]
- Worked problems: [[problems/coax-inductance-and-the-lc-product|Coax inductance and the LC product]] · [[problems/a-backward-pulse-on-a-parallel-plate-line|A backward pulse on a parallel-plate line]]
- [[0-toolkit/09-lectures-21-30-summary#7-transmission-lines-lecture-27|Lectures 21–30 summary §7: transmission lines]] · [[exams/exam-3|Exam 3]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
