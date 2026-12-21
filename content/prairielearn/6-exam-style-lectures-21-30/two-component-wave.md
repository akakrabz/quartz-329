---
title: "A two-component wave: phasors, power and handedness"
description: "Worked variant (seed 3381) of the PrairieLearn question `two-component-wave`: the phasor of a cosine-plus-sine wave travelling toward −x, H at one instant, the average power, how to make it right-circular, and naming three polarizations given through H."
tags: [prairielearn, worked-variant, waves]
aliases: ["two-component-wave"]
---

This is the PrairieLearn question `waves/two-component-wave`. It appears in **Practice 8 · Exam-style problems, Lectures 21–30**, in the "Polarization and reflection" pool of **Practice Exam 2 · Practice exam, Lectures 21–30** and in the "Lectures 21–30" pool of **Practice Exam 3 · Final practice exam**. It draws on [[3-maxwell-and-waves/21-monochromatic-waves-and-phasor-notation|Lecture 21]] (phasors, the partner field, time averages) and [[3-maxwell-and-waves/24-signal-transmission-and-circular-polarization|Lecture 24]] (circular polarization and the right/left rule). This page solves one variant, seed 3381. The variants on [pl.vops.ch](https://pl.vops.ch) have different numbers and change the axes, the travel direction, the medium (free space or a dielectric), the phase of the sine, the hand asked for in (d), and the three waves in (e).

## The variant (seed 3381)

A uniform plane wave in free space has the electric field

$$
\mathbf{E} = \hat{z}\,24\pi\cos(\omega t + \beta x) + \hat{y}\,60\pi\sin(\omega t + \beta x -30^\circ)\ \ \mathrm{V/m},
$$

with $\omega > 0$ and $\beta > 0$. Phasors follow $\mathbf{E} = \mathrm{Re}\{\tilde{\mathbf{E}}\,e^{j\omega t}\}$. Use $\eta_0 = 120\pi\ \Omega$.

Handedness: point your thumb along the direction of travel. If the fingers of your right hand curl the way the field turns at a fixed point, the wave is right-handed; if those of your left hand do, it is left-handed.

**(a)** Which is the phasor $\tilde{\mathbf{E}}$ of this field?
- $\big(\hat{z}\,24\pi - j\,\hat{y}\,60\pi\,e^{-j30^\circ}\big)\,e^{-j\beta x}$
- $\big(\hat{z}\,24\pi + \hat{y}\,60\pi\,e^{-j30^\circ}\big)\,e^{+j\beta x}$
- $\big(\hat{z}\,24\pi - j\,\hat{y}\,60\pi\,e^{j30^\circ}\big)\,e^{+j\beta x}$
- $\big(\hat{z}\,24\pi - j\,\hat{y}\,60\pi\,e^{-j30^\circ}\big)\,e^{+j\beta x}$

**(b)** Find the two components of the magnetic field $\mathbf{H}$ at the origin at $t = 0$ (signed): $H_z$ and $H_y$, in A/m.

**(c)** Find the $x$ component of the time-average Poynting vector (signed: positive means along $+\hat x$), $\langle S_x\rangle$ in $\mathrm{W/m^2}$.

**(d)** Keep the form $\mathbf{E} = \hat{z}\,A\cos(\cdot) + \hat{y}\,B\sin(\cdot + \phi)$ with the same arguments and the same $A > 0$, but choose $B$ and $\phi$ freely. Which choice makes the wave **right-circular**?
- $B = A,\ \phi = 180^\circ$
- $B = A,\ \phi = 0^\circ$
- $B = 2A,\ \phi = 0^\circ$
- $B = A,\ \phi = -90^\circ$

**(e)** A different plane wave, travelling along $-\hat{z}$ in free space, is given through its magnetic field,

$$
\mathbf{H} = \hat{x}\,A\cos(\omega t + kz) + \hat{y}\,B\cos(\omega t + kz + \phi)\ \ \mathrm{mA/m}.
$$

Name its polarization (linear, right-circular, left-circular or elliptical) for each set of constants:
1. $A = 4,\ B = 5,\ \phi = 0^\circ$
2. $A = 5,\ B = 5,\ \phi = -90^\circ$
3. $A = 5,\ B = 4,\ \phi = -90^\circ$

PrairieLearn may shuffle the options in (a) and (d). Try the variant yourself before reading on.

## The plan

> [!recipe] Two perpendicular components
> 1. Find the travel direction from the sign in front of $\beta x$: $\omega t + \beta x$ travels toward $-\hat x$.
> 2. Turn the sine into a cosine, $\sin\theta = \cos(\theta - 90^\circ)$, then read the phasor: $\cos(\omega t + \psi)\to e^{j\psi}$, and $e^{-j90^\circ} = -j$.
> 3. $\mathbf{H} = \hat u\times\mathbf{E}/\eta$, one component at a time, with the instantaneous $\mathbf{E}$.
> 4. The two perpendicular components carry power separately: $\langle S\rangle = (A^2+B^2)/(2\eta)$ along $\hat u$.
> 5. Handedness: look at the field at one point at $\omega t = 0$ and a quarter period later; circular needs equal amplitudes and two *cosines* a quarter cycle apart.
> 6. A wave given through $\mathbf{H}$ has the polarization of its $\mathbf{E}$: $\mathbf{H}$ turns the same way.

## Solution

### (a) The phasor

The argument is $\omega t + \beta x$: a fixed phase moves toward smaller $x$ as $t$ grows, so the wave travels toward $-\hat x$, and the space factor of the phasor is $e^{+j\beta x}$.

The first component is a cosine with no extra phase: its phasor is $\hat z\,24\pi$. The second is a sine. Rewrite it as a cosine first:

$$
60\pi\sin(\omega t + \beta x - 30^\circ) = 60\pi\cos(\omega t + \beta x - 30^\circ - 90^\circ)
\ \longrightarrow\ 60\pi\,e^{-j30^\circ}e^{-j90^\circ} = -j\,60\pi\,e^{-j30^\circ}.
$$

So $\tilde{\mathbf{E}} = \big(\hat z\,24\pi - j\,\hat y\,60\pi\,e^{-j30^\circ}\big)e^{+j\beta x}$.

Each wrong option makes one slip: $e^{-j\beta x}$ travels toward $+\hat x$; dropping the $-j$ treats the sine as a cosine; $e^{+j30^\circ}$ flips the sign of the given phase. Answer: $\boldsymbol{\big(\hat{z}\,24\pi - j\,\hat{y}\,60\pi\,e^{-j30^\circ}\big)\,e^{+j\beta x}}$.

### (b) H at the origin at t = 0

Free space is lossless, so $\eta_0$ is real and $\mathbf{H} = \hat u\times\mathbf{E}/\eta_0$ holds at every instant, not only for phasors. At $x = 0$, $t = 0$:

$$
E_z = 24\pi\cos0 = 24\pi = 75.40\ \mathrm{V/m},\qquad E_y = 60\pi\sin(-30^\circ) = -30\pi = -94.25\ \mathrm{V/m}.
$$

With $\hat u = -\hat x$ the two cross products are $(-\hat x)\times\hat z = +\hat y$ and $(-\hat x)\times\hat y = -\hat z$. Take one component at a time:

$$
H_y = +\frac{E_z}{\eta_0} = \frac{24\pi}{120\pi} = 0.2\ \mathrm{A/m},\qquad
H_z = -\frac{E_y}{\eta_0} = -\frac{-30\pi}{120\pi} = 0.25\ \mathrm{A/m}.
$$

Answers: $\boldsymbol{H_z = 0.25\ \mathrm{A/m}}$, $\boldsymbol{H_y = 0.2\ \mathrm{A/m}}$. Notice the swap: $H_y$ comes from $E_z$ and $H_z$ from $E_y$. The first box asks for $H_z$.

### (c) Average power

Each linearly polarized component is a plane wave of its own, and the two do not interfere. In $\mathbf{E}\times\mathbf{H}$ the cross terms vanish: the $\mathbf{H}$ made by $E_z$ points along $\hat y$, parallel to $E_y$, and the $\mathbf{H}$ made by $E_y$ points along $\hat z$, parallel to $E_z$. So the powers add and the phase $\phi$ drops out:

$$
\langle\mathbf{S}\rangle = \hat u\,\frac{A^2+B^2}{2\eta_0} = -\hat x\,\frac{(24\pi)^2+(60\pi)^2}{240\pi} = -\hat x\,\frac{4176\pi}{240} = -\hat x\,54.66\ \mathrm{W/m^2}.
$$

Answer: $\boldsymbol{\langle S_x\rangle = -54.66\ \mathrm{W/m^2}}$ (negative, because the wave travels toward $-\hat x$).

### (d) Making it right-circular

Circular needs equal amplitudes, $B = A$, and the two components a quarter cycle apart. The second component is already a sine, which is a cosine shifted by $-90^\circ$, so $\phi = 0^\circ$ or $180^\circ$ keeps the quarter cycle. Test both at $x = 0$:

- $\phi = 0^\circ$: $\mathbf{E} = \hat z\,A\cos\omega t + \hat y\,A\sin\omega t$. At $\omega t = 0$ it points along $\hat z$; a quarter period later along $+\hat y$. The tip turns $\hat z\to\hat y$. The leading component is $\hat z$ and the lagging one $\hat y$, and $\hat z\times\hat y = -\hat x$, which is the travel direction: **right-circular**.
- $\phi = 180^\circ$: the sine flips sign, the tip turns $\hat z\to-\hat y$: left-circular.
- $B = 2A,\ \phi = 0^\circ$: unequal amplitudes trace an ellipse.
- $B = A,\ \phi = -90^\circ$: $\sin(\theta - 90^\circ) = -\cos\theta$, so both components are cosines in opposite phase: linear.

<figure class="ece-fig">
<svg viewBox="0 0 660 300" width="660" height="300" xmlns="http://www.w3.org/2000/svg" role="img" style="font-family:system-ui,sans-serif;font-size:14px"><defs><marker id="tcah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><circle cx="190" cy="150" r="85" fill="none" stroke="var(--muted)" stroke-dasharray="4 3"/><line x1="75" y1="150" x2="305" y2="150" stroke="var(--muted)" marker-end="url(#tcah)"/><line x1="190" y1="265" x2="190" y2="35" stroke="var(--muted)" marker-end="url(#tcah)"/><text x="311" y="155" fill="currentColor" font-style="italic">y</text><text x="198" y="39" fill="currentColor" font-style="italic">z</text><circle cx="190" cy="150" r="9" fill="none" stroke="var(--accent2)" stroke-width="1.5"/><line x1="184" y1="144" x2="196" y2="156" stroke="var(--accent2)" stroke-width="1.5"/><line x1="184" y1="156" x2="196" y2="144" stroke="var(--accent2)" stroke-width="1.5"/><text x="176" y="174" text-anchor="end" fill="var(--accent2)" style="font-size:12px">travel −x (into page)</text><line x1="190" y1="150" x2="190" y2="69" stroke="var(--hi)" stroke-width="2.6" marker-end="url(#tcah)"/><text x="178" y="87" text-anchor="end" fill="var(--hi)" style="font-size:12px">ωt = 0</text><line x1="190" y1="150" x2="271" y2="150" stroke="var(--hi)" stroke-width="2.6" stroke-dasharray="6 3" marker-end="url(#tcah)"/><text x="265" y="140" text-anchor="end" fill="var(--hi)" style="font-size:12px">ωt = 90°</text><polyline points="210.6,53.2 213.4,53.8 216.1,54.5 218.9,55.3 221.6,56.2 224.3,57.1 226.9,58.1 229.6,59.2 232.2,60.4 234.7,61.7 237.2,63.0 239.7,64.4 242.2,65.9 244.6,67.4 246.9,69.0 249.2,70.7 251.5,72.4 253.7,74.2 255.9,76.1 258.0,78.0 260.0,80.0 262.0,82.0 263.9,84.1 265.8,86.3 267.6,88.5 269.3,90.8 271.0,93.1 272.6,95.4 274.1,97.8 275.6,100.3 277.0,102.8 278.3,105.3 279.6,107.8 280.8,110.4 281.9,113.1 282.9,115.7 283.8,118.4 284.7,121.1 285.5,123.9 286.2,126.6 286.8,129.4" fill="none" stroke="var(--hi)" stroke-width="2" marker-end="url(#tcah)"/><text x="335" y="95" fill="currentColor" style="font-size:13px">B = A, φ = 0, at x = 0:</text><text x="335" y="119" fill="currentColor" style="font-size:13px">E = ẑ A cos ωt + ŷ A sin ωt</text><text x="335" y="143" fill="var(--hi)" style="font-size:13px">tip runs ẑ → ŷ: clockwise on the page</text><text x="335" y="167" fill="var(--muted)" style="font-size:13px">looking along the travel (into the page)</text><text x="335" y="191" fill="var(--hi)" style="font-size:13px">clockwise = right-circular</text><text x="335" y="215" fill="var(--muted)" style="font-size:13px">check: ẑ × ŷ = −x̂ = travel direction</text></svg>
<figcaption><strong>Part (d), the right-circular choice.</strong> With B = A and φ = 0 the field at a fixed point turns from ẑ to ŷ in a quarter period. The wave travels toward −x̂, into the page, and seen along the travel the tip turns clockwise: right-circular by the notes' rule.</figcaption>
</figure>

Answer: $\boldsymbol{B = A,\ \phi = 0^\circ}$.

### (e) Three waves given through H

$\mathbf{E} = \eta_0\,\mathbf{H}\times\hat u$ is $\mathbf{H}$ turned by $90^\circ$ about the travel axis and scaled. A fixed rotation does not change the shape of the curve the tip traces or its turning sense, so $\mathbf{E}$ has the same polarization as $\mathbf{H}$, and you can classify $\mathbf{H}$ directly. The travel direction is $-\hat z$.

1. $A = 4,\ B = 5,\ \phi = 0^\circ$: both components are in phase, so the tip moves back and forth on a tilted line: **linear**, whatever $A$ and $B$ are.
2. $A = 5,\ B = 5,\ \phi = -90^\circ$: equal amplitudes, a quarter cycle apart, so circular. $\cos(\theta - 90^\circ) = \sin\theta$, so at $z = 0$ the tip turns from $\hat x$ (at $\omega t = 0$) to $\hat y$ (a quarter period later). $\hat x\times\hat y = +\hat z$, opposite to the travel $-\hat z$: **left-circular**.
3. $A = 5,\ B = 4,\ \phi = -90^\circ$: a quarter cycle apart but unequal amplitudes: **elliptical**.

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\tilde{\mathbf{E}}$ | $\big(\hat z\,24\pi - j\,\hat y\,60\pi\,e^{-j30^\circ}\big)e^{+j\beta x}$ |
| (b) | $H_z(0,0)$ | $0.25\ \mathrm{A/m}$ |
| (b) | $H_y(0,0)$ | $0.2\ \mathrm{A/m}$ |
| (c) | $\langle S_x\rangle$ | $-54.66\ \mathrm{W/m^2}$ |
| (d) | right-circular choice | $B = A,\ \phi = 0^\circ$ |
| (e) | $A = 4,\ B = 5,\ \phi = 0^\circ$ | linear |
| (e) | $A = 5,\ B = 5,\ \phi = -90^\circ$ | left-circular |
| (e) | $A = 5,\ B = 4,\ \phi = -90^\circ$ | elliptical |

## Traps

> [!trap] What this question is built to catch
> - **A sine read as a cosine.** Convert first: $\sin\theta = \cos(\theta - 90^\circ)$, which puts a $-j$ in the phasor.
> - **The sign of the space factor.** $\omega t + \beta x$ travels toward $-\hat x$; its phasor carries $e^{+j\beta x}$.
> - **The phase with the wrong sign.** A phase added to $\omega t$ appears as $e^{+j\phi}$ with its own sign: $-30^\circ$ gives $e^{-j30^\circ}$.
> - **Mixing up the components of $\mathbf{H}$.** $H_y$ comes from $E_z$ and $H_z$ from $E_y$, each with the sign of its own cross product.
> - **Interference in the power.** Perpendicular components add their powers; the phase does not matter.
> - **Circular from a sine and a cosine with $\phi = \pm90^\circ$.** That makes two cosines in phase: linear. And the hand flips with the travel direction.

## How the variants differ

`server.py` draws:

- The travel axis $w$ and the two field axes (any arrangement), and the travel sign. The argument is $\omega t \mp \beta w$; the space factor and every cross product follow from it.
- The medium: free space or a lossless, non-magnetic dielectric with $\epsilon_r = 2.25$, 4 or 9, so $\eta = 120\pi/\sqrt{\epsilon_r}$.
- The two amplitudes, two different values from $6\pi$, $12\pi$, $18\pi$, $24\pi$, $30\pi$, $60\pi$ V/m, and the phase of the sine, one of $\pm30^\circ$, $\pm45^\circ$, $\pm60^\circ$, $\pm120^\circ$, $\pm135^\circ$, $\pm150^\circ$.
- In (a), the correct phasor plus three of four slips ($+j$ instead of $-j$, no $j$, the phase's sign flipped, the space factor flipped).
- In (d), whether right- or left-circular is asked; the options are always $B = A$ with $\phi = 0^\circ$ and $180^\circ$, $B = A$ with $\phi = \pm90^\circ$ (linear), and $B = 2A$ with $\phi = 0^\circ$ (elliptical). Which of $0^\circ$ and $180^\circ$ is right depends on the axes and the travel direction: test it at $\omega t = 0$ and a quarter period later.
- In (e), the travel direction ($\pm\hat z$) and three rows from a pool of five: circular with $\phi = +90^\circ$, circular with $\phi = -90^\circ$, linear with unequal amplitudes ($\phi = 0^\circ$ or $180^\circ$), elliptical (equal amplitudes at $\pm45^\circ$, $60^\circ$ or $120^\circ$, or unequal amplitudes at $\pm90^\circ$), and linear with equal amplitudes ($\phi = 0^\circ$ or $180^\circ$). For travel toward $+\hat z$ the hands of the circular rows swap.

## Related

- [[3-maxwell-and-waves/24-signal-transmission-and-circular-polarization#4-right-or-left-the-notes-rule|Lecture 24 §4 Right or left: the notes' rule]], [[3-maxwell-and-waves/24-signal-transmission-and-circular-polarization#5-linear-circular-elliptical|§5 Linear, circular, elliptical]] and [[3-maxwell-and-waves/24-signal-transmission-and-circular-polarization#8-power-of-a-circular-wave|§8 Power of a circular wave]]
- [[3-maxwell-and-waves/21-monochromatic-waves-and-phasor-notation#3-phasors-a-rotating-arrow-and-its-shadow|Lecture 21 §3 Phasors]], [[3-maxwell-and-waves/21-monochromatic-waves-and-phasor-notation#4-plane-wave-phasors-and-the-direction-of-travel-trap|§4 The direction-of-travel trap]] and [[3-maxwell-and-waves/21-monochromatic-waves-and-phasor-notation#7-time-averages-straight-from-phasors|§7 Time averages]]
- Concepts: [[concepts/wave-polarization|Wave polarization]] · [[concepts/phasors|Phasors]] · [[concepts/plane-waves|Plane waves]] · [[concepts/time-average-power|Time-average power]]
- Worked problem: [[problems/phasors-e-and-power-from-a-given-h|Phasors, E and power from a given H]]
- Practice: [[practice/24-group-velocity-and-polarization#248-starting-from-h|24.8 Starting from H]], [[practice/24-group-velocity-and-polarization#249-building-a-right-circular-wave|24.9 Building a right-circular wave]] and [[practice/21-phasors-and-monochromatic-waves#212-phasors-both-ways|21.2 Phasors both ways]]
- Past papers: [[exams/e3-sp17#4-a-two-component-wave-phasors-power-handedness-18-points|SP17 Exam 3 #4]] · [[exams/e3-fa23#2-name-the-polarization-9-points|FA23 Exam 3 #2]]
- [[0-toolkit/09-lectures-21-30-summary#5-polarization-and-group-velocity-lecture-24|Lectures 21–30 summary §5 Polarization]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
