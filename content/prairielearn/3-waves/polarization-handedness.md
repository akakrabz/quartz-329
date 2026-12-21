---
title: "Naming polarizations by the hand rule, the power of a circular wave, and group velocity in a plasma"
description: "Worked variant (seed 9673) of the PrairieLearn question `polarization-handedness`: name five polarizations with the hand rule, find the power and |H| of a circular wave, the plasma frequency, phase and group velocities and a message delay, and judge a pool of polarization statements."
tags: [prairielearn, worked-variant, waves, polarization]
aliases: ["polarization-handedness"]
---

This is the PrairieLearn question `waves/polarization-handedness`, the Lecture 24 item of **Practice 7 · Concept checks, Lectures 20–30**. It draws on [[3-maxwell-and-waves/24-signal-transmission-and-circular-polarization|Lecture 24]] (group velocity, circular and elliptical polarization, the hand rule), with phasors from [[3-maxwell-and-waves/21-monochromatic-waves-and-phasor-notation|Lecture 21]] and the plasma from [[3-maxwell-and-waves/22-phasor-maxwell-equations-and-damped-waves#8-when-the-conductivity-depends-on-frequency|Lecture 22 §8]]. This page solves one variant (seed 9673). The variants on [pl.vops.ch](https://pl.vops.ch) have other fields to name (different axes, travel directions, amplitudes, phases and mixes of phasor and real forms), a circular wave of another hand, axis or amplitude, possibly in a dielectric, and another electron density, carrier and slab.

## The variant (seed 9673)

Every field below is a uniform plane wave in a lossless medium, with $\omega \gt 0$ and $\beta \gt 0$. Phasors follow the course convention $\mathbf{E}(\mathbf{r},t) = \mathrm{Re}\{\tilde{\mathbf{E}}(\mathbf{r})\,e^{j\omega t}\}$, so a sine carries a factor $-j$.

**Handedness** (Lecture 24): point your thumb along the direction of travel. If the fingers of your **right** hand curl the way $\mathbf{E}$ rotates at a fixed point, the wave is right-handed; if those of your **left** hand do, it is left-handed. A circular or elliptical wave is named right- or left-circular, right- or left-handed elliptical.

Constants: $c = 3\times10^{8}\ \mathrm{m/s}$, $\eta_0 = 120\pi\ \Omega$, $e = 1.602\times10^{-19}\ \mathrm{C}$, $m_e = 9.109\times10^{-31}\ \mathrm{kg}$, $\epsilon_0 = 8.854\times10^{-12}\ \mathrm{F/m}$.

**(a)** Match each field to its polarization: *linear*, *right-circular*, *left-circular*, *right-handed elliptical* or *left-handed elliptical*.
1. $\tilde{\mathbf{E}} = (-8\,\hat{z} + 2j\,\hat{x})\,e^{-j\beta y}$
2. $\tilde{\mathbf{E}} = -j(-8j\,\hat{x} + 8\,\hat{y})\,e^{j\beta z}$
3. $\mathbf{E} = -5\sin(\omega t + \beta y)\,\hat{z} - 4\sin(\omega t + \beta y)\,\hat{x}$
4. $\mathbf{E} = -4\sin(\omega t - \beta x)\,\hat{z} - 3\cos(\omega t - \beta x)\,\hat{y}$
5. $\mathbf{E} = -2\cos(\omega t - \beta y)\,\hat{x} - 2\sin(\omega t - \beta y)\,\hat{z}$

**(b)** A circularly polarized plane wave in vacuum ($\epsilon = \epsilon_0$, $\mu = \mu_0$) has

$$
\mathbf{E} = 2\sin(\omega t + \beta y)\,\hat{z} - 2\cos(\omega t + \beta y)\,\hat{x}\ \ \mathrm{V/m},\qquad \beta = \omega\sqrt{\mu_0\epsilon}.
$$

Find the $y$ component of the time-average Poynting vector $\langle S_y\rangle$ in mW/m² (signed: positive means along $+\hat{y}$), and the magnitude of $\mathbf{H}$ at a fixed point at any instant, in mA/m. Then: at a fixed point, the instantaneous Poynting vector $\mathbf{S} = \mathbf{E}\times\mathbf{H}$ of this wave
- pulses between $0$ and $2\langle\mathbf{S}\rangle$, twice per period
- is constant in time and equal to $\langle\mathbf{S}\rangle$
- averages to zero over a period, because $\mathbf{E}$ and $\mathbf{H}$ keep rotating
- rotates in the plane transverse to the travel, following $\mathbf{E}$

**(c)** A layer of the ionosphere is a collisionless electron plasma with $N = 3\times10^{11}$ electrons/m³ (ions immobile). A narrowband AM signal on a carrier of frequency $f = 7.5\ \mathrm{MHz}$ crosses a slab of it $L = 250\ \mathrm{km}$ thick at normal incidence. Find the plasma frequency $f_p$ (MHz), the phase and group velocities $v_p$ and $v_g$ at the carrier (in units of $10^{8}\ \mathrm{m/s}$), and the time the message takes to cross the slab (ms). Which speed does the message (the envelope) travel at?
- the group velocity $v_g$, which is less than $c$
- no velocity: a collisionless plasma reflects signals at every frequency
- the phase velocity $v_p$, which is greater than $c$
- the average $(v_p + v_g)/2$ of the two speeds
- the vacuum speed $c$: the plasma moves only the crests, not the envelope

**(d)** Select every true statement. The pool for this variant has the 12 statements below; PrairieLearn shows six of them, picked at random, with between one and four true ones among them.
1. Reversing the direction of travel while keeping the same rotation of $\mathbf{E}$ at a fixed point keeps the handedness.
2. For travel along $+\hat{x}$, the phasor $(\hat{y} - j\hat{z})e^{-j\beta x}$ is right-circular.
3. Adding a right-circular and a left-circular wave of unequal amplitudes, travelling in the same direction, gives a linearly polarized wave.
4. At a fixed point, the $\mathbf{E}$ of a circular wave makes one full turn every half period.
5. The rotating sheet current $\mathbf{J}_s = J_0[\cos(\omega t)\,\hat{z} + \sin(\omega t)\,\hat{x}]$ on the plane $y = 0$ radiates waves of the same handedness into both half-spaces.
6. In a lossless medium, a circularly polarized wave carries twice the time-average power density of either of its two linear components alone.
7. Two perpendicular components that are $90^\circ$ out of phase always add up to a circularly polarized wave.
8. In a circularly polarized plane wave, $\mathbf{H}$ rotates in the same sense as $\mathbf{E}$.
9. Seen by an observer looking along the direction of travel (from behind the wave), the $\mathbf{E}$ of a right-circular wave turns clockwise.
10. If two perpendicular components have the same time dependence, for example both $\propto\cos(\omega t-\beta z)$, the wave is linearly polarized whatever their amplitudes.
11. Multiplying a wave's phasor $\tilde{\mathbf{E}}$ by $e^{j\pi/3}$ changes neither its polarization nor its handedness.
12. A linearly polarized wave is the sum of a right-circular and a left-circular wave of equal amplitude travelling in the same direction.

Try it on paper before reading on.

## The plan

> [!recipe] Route
> 1. For each field, find the travel direction $\hat u$ first: $e^{-j\beta y}$ or $\omega t - \beta y$ travels toward $+y$; $e^{+j\beta z}$ or $\omega t + \beta z$ toward $-z$.
> 2. On the plane where the exponent is 1, take two snapshots a quarter period apart: $\mathbf{E}(0) = \mathrm{Re}\{\tilde{\mathbf{E}}\}$ and $\mathbf{E}(T/4) = -\mathrm{Im}\{\tilde{\mathbf{E}}\}$ (for a real field, set $\omega t = 0$ and $\omega t = \pi/2$).
> 3. Hand: the sign of $\hat u\cdot[\mathbf{E}(0)\times\mathbf{E}(T/4)]$: positive right, negative left, zero linear. Shape: circular if the snapshots are perpendicular and equally long, else elliptical.
> 4. Power of a circular wave: add the two components' powers, $\langle S\rangle = (\lvert\tilde E_a\rvert^2 + \lvert\tilde E_b\rvert^2)/2\eta$, with the sign of the travel.
> 5. Plasma: $\omega_p^2 = Ne^2/(m_e\epsilon_0)$, then $v_p = c/\sqrt{1 - f_p^2/f^2}$, $v_g = c\sqrt{1 - f_p^2/f^2}$; the message rides at $v_g$.

## Solution

### (a) Naming the five fields

The snapshot test is the notes' rule in numbers: $\mathbf{E}(0)$ then $\mathbf{E}(T/4)$ shows which way the vector turns, and the cross product with the thumb direction $\hat u$ says whether that turn is right- or left-handed.

**Field 1:** $(-8\,\hat z + 2j\,\hat x)\,e^{-j\beta y}$. The factor $e^{-j\beta y}$ travels toward $+\hat y$. At $y = 0$: $\mathbf{E}(0) = \mathrm{Re} = -8\hat z$ and $\mathbf{E}(T/4) = -\mathrm{Im} = -2\hat x$. Then

$$
\mathbf{E}(0)\times\mathbf{E}(T/4) = (-8\hat z)\times(-2\hat x) = 16\,\hat z\times\hat x = 16\,\hat y,\qquad \hat u\cdot(16\hat y) = +16 \gt 0 .
$$

Right-handed. The snapshots are perpendicular but have lengths 8 and 2, so the path is an ellipse. **Right-handed elliptical.**

**Field 2:** $-j(-8j\,\hat x + 8\,\hat y)\,e^{j\beta z}$. Multiply out the overall factor first: $-j\cdot(-8j) = 8j^2 = -8$ and $-j\cdot8 = -8j$, so $\tilde{\mathbf{E}} = (-8\hat x - 8j\hat y)e^{+j\beta z}$, travelling toward $-\hat z$. Snapshots: $\mathbf{E}(0) = -8\hat x$, $\mathbf{E}(T/4) = +8\hat y$, and

$$
(-8\hat x)\times(8\hat y) = -64\,\hat z,\qquad (-\hat z)\cdot(-64\hat z) = +64 \gt 0 .
$$

Right-handed, with equal, perpendicular snapshots. **Right-circular.** (An overall factor like $-j$ only shifts the pattern in time; it never changes the answer. Leaving it in and reading $\mathbf{E}(0) = 8\hat y$, $\mathbf{E}(T/4) = 8\hat x$ from the bracket gives the same hand.)

**Field 3:** $-5\sin(\omega t + \beta y)\,\hat z - 4\sin(\omega t + \beta y)\,\hat x$. Both components have the same time function, so $\mathbf{E}$ always points along the fixed line of $-4\hat x - 5\hat z$ (or its reverse). Snapshots: $\mathbf{E}(0) = \mathbf 0$, $\mathbf{E}(T/4) = -4\hat x - 5\hat z$; their cross product is zero. **Linear.** (It travels toward $-\hat y$, but that does not matter for a linear wave.)

**Field 4:** $-4\sin(\omega t - \beta x)\,\hat z - 3\cos(\omega t - \beta x)\,\hat y$. Travel toward $+\hat x$. At $x = 0$: $\omega t = 0$ gives $\mathbf{E}(0) = -3\hat y$; $\omega t = \pi/2$ gives $\mathbf{E}(T/4) = -4\hat z$. Then

$$
(-3\hat y)\times(-4\hat z) = 12\,\hat x,\qquad \hat x\cdot(12\hat x) = +12 \gt 0 .
$$

Right-handed, lengths 3 and 4. **Right-handed elliptical.**

**Field 5:** $-2\cos(\omega t - \beta y)\,\hat x - 2\sin(\omega t - \beta y)\,\hat z$. Travel toward $+\hat y$. $\mathbf{E}(0) = -2\hat x$, $\mathbf{E}(T/4) = -2\hat z$, and

$$
(-2\hat x)\times(-2\hat z) = 4\,\hat x\times\hat z = -4\,\hat y,\qquad \hat y\cdot(-4\hat y) = -4 \lt 0 .
$$

Left-handed, equal and perpendicular. **Left-circular.**

**Answers: 1 right-handed elliptical, 2 right-circular, 3 linear, 4 right-handed elliptical, 5 left-circular.**

### (b) Power and |H| of the circular wave

The argument $\omega t + \beta y$ travels toward $-\hat y$. In vacuum $\eta = \eta_0 = 120\pi = 377\ \Omega$. Both components have amplitude $E_0 = 2\ \mathrm{V/m}$, and in a lossless medium their powers simply add, whatever the phase between them:

$$
\langle S_y\rangle = -\frac{E_0^2 + E_0^2}{2\eta_0} = -\frac{4 + 4}{2\times377} = -10.61\ \mathrm{mW/m^2}.
$$

The minus sign is the travel direction. Each component alone would carry $5.305\ \mathrm{mW/m^2}$.

$\mathbf{H} = \hat u\times\mathbf{E}/\eta_0$ is $\mathbf{E}$ turned $90^\circ$ about $\hat u$ and scaled. Since $\lvert\mathbf{E}\rvert = \sqrt{4\sin^2 + 4\cos^2} = 2\ \mathrm{V/m}$ at every instant,

$$
\lvert\mathbf{H}\rvert = \frac{E_0}{\eta_0} = \frac{2}{377} = 5.305\ \mathrm{mA/m}\quad\text{at every instant.}
$$

Instantaneous $\mathbf{S}$: $\lvert\mathbf{E}\rvert$ and $\lvert\mathbf{H}\rvert$ never change and $\mathbf{E}\perp\mathbf{H}$, so $\mathbf{E}\times\mathbf{H}$ has constant length, always along $-\hat y$. It is constant in time and equal to $\langle\mathbf{S}\rangle$. "Pulses at $2\omega$" describes a linear wave, whose $\lvert\mathbf{E}\rvert^2\propto\cos^2$. It does not average to zero (the power flows steadily) and it does not rotate (it stays along $\hat u$).

(Not asked, but the same test as in (a) shows this wave is left-circular: $\mathbf{E}(0) = -2\hat x$, $\mathbf{E}(T/4) = 2\hat z$, and $(-\hat y)\cdot[(-2\hat x)\times(2\hat z)] = -4$.)

**Answers: $\langle S_y\rangle = -10.61\ \mathrm{mW/m^2}$, $\lvert\mathbf{H}\rvert = 5.305\ \mathrm{mA/m}$; $\mathbf{S}$ is constant in time and equal to $\langle\mathbf{S}\rangle$.**

### (c) The plasma slab

**Plasma frequency.**

$$
\omega_p^2 = \frac{Ne^2}{m_e\epsilon_0} = \frac{(3\times10^{11})(1.602\times10^{-19})^2}{(9.109\times10^{-31})(8.854\times10^{-12})} = 9.546\times10^{14}\ \mathrm{s^{-2}},
$$

so $\omega_p = 3.090\times10^{7}\ \mathrm{rad/s}$ and $f_p = \omega_p/2\pi = 4.917\ \mathrm{MHz}$. The carrier, 7.5 MHz, is above $f_p$, so the wave propagates.

**Velocities.** The dispersion relation is $\beta = \tfrac1c\sqrt{\omega^2 - \omega_p^2}$. With $f_p/f = 4.917/7.5 = 0.6557$,

$$
\sqrt{1 - f_p^2/f^2} = \sqrt{1 - 0.4299} = 0.7551,
$$

$$
v_p = \frac{\omega}{\beta} = \frac{c}{0.7551} = 3.973\times10^{8}\ \mathrm{m/s},\qquad
v_g = \frac{d\omega}{d\beta} = c\times0.7551 = 2.265\times10^{8}\ \mathrm{m/s}.
$$

Check: $v_pv_g = c^2$.

**Delay.** The message is the envelope, which moves at $v_g$:

$$
t = \frac{L}{v_g} = \frac{250\times10^{3}}{2.265\times10^{8}} = 1.104\ \mathrm{ms},
$$

against $0.8333\ \mathrm{ms}$ in vacuum. A crest would cross in $0.6292\ \mathrm{ms}$, but crests carry no information, so $v_p \gt c$ breaks nothing.

The other options: $v_p$ is the crest speed; there is no averaging rule; the envelope is slowed, not left at $c$; and a collisionless plasma reflects only frequencies below $f_p$.

**Answers: $f_p = 4.917\ \mathrm{MHz}$, $v_p = 3.973\times10^{8}\ \mathrm{m/s}$, $v_g = 2.265\times10^{8}\ \mathrm{m/s}$, crossing time $1.104\ \mathrm{ms}$; the message travels at $v_g \lt c$.**

### (d) The statements

1. **False.** Reversing the travel flips the thumb while the fingers keep curling the same way, so the hand flips: $(\hat x - j\hat y)e^{-j\beta z}$ is right-circular, $(\hat x - j\hat y)e^{+j\beta z}$ left-circular.
2. **True.** At $x = 0$: $\mathbf{E}(0) = \hat y$, $\mathbf{E}(T/4) = -\mathrm{Im}\{-j\hat z\} = \hat z$, and $\hat x\cdot(\hat y\times\hat z) = +1$. Equal and perpendicular: right-circular.
3. **False.** Only equal amplitudes cancel the rotation into a line. Unequal ones give an ellipse with the hand of the larger part.
4. **False.** It makes one turn per period: the rotation frequency is the wave frequency.
5. **False.** The radiated field is $\mathbf{E} = -\tfrac{\eta}{2}\mathbf{J}_s(t\mp y/v)$ on the two sides, so it turns the same way at the sheet on both sides, but the two waves travel in opposite directions: one is right-circular, the other left-circular.
6. **True.** $\langle\mathbf{S}\rangle = (\lvert\tilde E_a\rvert^2 + \lvert\tilde E_b\rvert^2)/2\eta$, two equal terms; part (b) is an example ($10.61$ against $5.305\ \mathrm{mW/m^2}$).
7. **False.** Equal amplitudes are needed too: $(3\hat x - 2j\hat y)e^{-j\beta z}$ is right-handed elliptical.
8. **True.** $\mathbf{H} = \hat u\times\mathbf{E}/\eta$ is $\mathbf{E}$ turned $90^\circ$ about $\hat u$ at every instant: same path shape, same sense of rotation.
9. **True.** With the right thumb pointing away from you, along the travel, the fingers curl clockwise as you see them.
10. **True.** $\mathbf{E} = (A\hat x + B\hat y)\cos(\omega t - \beta z)$ stays on the line of $A\hat x + B\hat y$.
11. **True.** An overall factor $e^{j\pi/3}$ only shifts the whole pattern in time by $(\pi/3)/\omega$; field 2 in part (a) is an example with the factor $-j$.
12. **True.** For travel along $+z$, $\hat x = \tfrac12(\hat x - j\hat y) + \tfrac12(\hat x + j\hat y)$: half right-circular plus half left-circular.

**True statements: 2, 6, 8, 9, 10, 11, 12.** Tick those of them that appear among your six.

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | field 1, $(-8\hat z + 2j\hat x)e^{-j\beta y}$ | right-handed elliptical |
| (a) | field 2, $-j(-8j\hat x + 8\hat y)e^{j\beta z}$ | right-circular |
| (a) | field 3, both sines | linear |
| (a) | field 4, $-4\sin\,\hat z - 3\cos\,\hat y$ toward $+x$ | right-handed elliptical |
| (a) | field 5, $-2\cos\,\hat x - 2\sin\,\hat z$ toward $+y$ | left-circular |
| (b) | $\langle S_y\rangle$ | $-10.61\ \mathrm{mW/m^2}$ |
| (b) | $\lvert\mathbf{H}\rvert$ | $5.305\ \mathrm{mA/m}$ |
| (b) | instantaneous $\mathbf{S}$ | constant, equal to $\langle\mathbf{S}\rangle$ |
| (c) | $f_p$ | $4.917\ \mathrm{MHz}$ |
| (c) | $v_p$ | $3.973\times10^{8}\ \mathrm{m/s}$ |
| (c) | $v_g$ | $2.265\times10^{8}\ \mathrm{m/s}$ |
| (c) | crossing time | $1.104\ \mathrm{ms}$ |
| (c) | message speed | the group velocity $v_g \lt c$ |
| (d) | true statements | 2, 6, 8, 9, 10, 11, 12 (of those shown) |

## Traps

> [!trap] What this question is built to catch
> - **Forgetting the travel direction.** The same rotation is right-handed for one travel direction and left-handed for the other. Read $\hat u$ from the exponent or argument before anything else.
> - **Sines without the $-j$.** $\sin(\omega t - \beta z) = \mathrm{Re}\{-j\,e^{j(\omega t - \beta z)}\}$; in the snapshot method a sine term is zero at $\omega t = 0$ and full at $\omega t = \pi/2$.
> - **Calling every $90^\circ$ pair circular.** Circular needs equal amplitudes too; fields 1 and 4 are ellipses.
> - **Letting an overall factor ($-1$, $\pm j$) change the answer.** It shifts the pattern in time only.
> - **One component's power for a circular wave.** Add both: $\langle S\rangle$ doubles. Keep the sign of the travel.
> - **The message at $v_p$.** $v_p \gt c$ is the crest speed; the envelope, and the message, move at $v_g = c\sqrt{1 - f_p^2/f^2}$.

## How the variants differ

`server.py` draws:

- **Part (a):** five polarization categories, at least four different ones and always both right- and left-circular; two fields written as phasors, two as real cosines and sines, the fifth either way; each field on a random axis with a random travel sign (at least one toward $+$ and one toward $-$). Ellipses come in three kinds: equal amplitudes with a phase of $60^\circ$, $45^\circ$, $120^\circ$ or $135^\circ$; unequal amplitudes at $90^\circ$; unequal amplitudes at another phase. Phasors sometimes carry an overall factor $j$, $-j$ or $-1$. The snapshot method handles all of them: circular needs the two snapshots to be equally long *and* perpendicular, so equal amplitudes at $60^\circ$ give an ellipse.
- **Part (b):** a circular wave of either hand, amplitude 2 to 12 V/m, on any axis and travel sign, in vacuum or in a non-magnetic dielectric with $\epsilon_r$ = 2.25, 4, 6.25 or 9 (then $\eta = \eta_0/\sqrt{\epsilon_r}$).
- **Part (c):** $N$ from $2\times10^{11}$ to $2\times10^{12}\ \mathrm{m^{-3}}$, a carrier about 1.2 to 2.5 times $f_p$ (rounded up to a half megahertz, never below $1.15f_p$), a slab 100 to 300 km thick.
- **Part (d):** the same 12 statements. Statement 2's axes, sign and verdict change from variant to variant (here true); the rotating-sheet statement uses a random plane and axis pair, and the overall factor in statement 11 is $j$, $-1$, $-j$ or $e^{j\pi/3}$ (always true).

## Related

- [[3-maxwell-and-waves/24-signal-transmission-and-circular-polarization#4-right-or-left-the-notes-rule|Lecture 24 §4 Right or left: the notes' rule]] and [[3-maxwell-and-waves/24-signal-transmission-and-circular-polarization#5-linear-circular-elliptical|§5 Linear, circular, elliptical]]
- [[3-maxwell-and-waves/24-signal-transmission-and-circular-polarization#2-dispersive-media-group-velocity|Lecture 24 §2 Group velocity]] · [[3-maxwell-and-waves/24-signal-transmission-and-circular-polarization#7-a-rotating-current-sheet|§7 A rotating current sheet]] · [[3-maxwell-and-waves/24-signal-transmission-and-circular-polarization#8-power-of-a-circular-wave|§8 Power of a circular wave]]
- [[concepts/wave-polarization|Wave polarization]] · [[concepts/group-velocity|Group velocity]] · [[concepts/dispersion-relation|Dispersion relation]] · [[concepts/phasors|Phasors]] · [[concepts/time-average-power|Time averages and average power]]
- Practice: [[practice/24-group-velocity-and-polarization#243-name-four-polarizations|24.3 Name four polarizations]], [[practice/24-group-velocity-and-polarization#245-the-forgotten-travel-direction|24.5 The forgotten travel direction]], [[practice/24-group-velocity-and-polarization#241-crests-and-envelope-in-a-plasma|24.1 Crests and envelope in a plasma]]
- [[0-toolkit/09-lectures-21-30-summary#5-polarization-and-group-velocity-lecture-24|Lectures 21–30 summary §5 Polarization and group velocity]] · [[exams/exam-3|Exam 3]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
