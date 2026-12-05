---
title: "Practice — Lecture 36: Standing waves on a line and the VSWR"
description: "8 practice problems (4 easy, 2 medium, 2 hard) on the standing-wave pattern of a mismatched line: VSWR and |Γ| for five loads, where the voltage and current maxima and minima are, VSWR facts, the VSWR read off the chart, a load found from a slotted-line measurement, a chart example with new numbers, the whole pattern of a driven line, and the notes' measurement chain from VSWR and d_max to the load voltage and current; hints on the medium and hard ones, a worked solution for each."
tags: [practice, transmission-lines]
lecture: 36
---

*Practice for [[4-transmission-lines/36-standing-waves-and-vswr|Lecture 36]] · concepts: [[concepts/vswr]] · [[concepts/smith-chart]] · all practice: [[practice/index|hub]] · by difficulty: [[practice/easy|easy]] · [[practice/medium|medium]] · [[practice/hard|hard]] · [[practice/topics|by topic]]*

*After Midterm 3 (November 16), which stopped at multi-line circuits: final-exam material.*

Work each problem on paper first. Open the **hint** only when stuck, and the **solution** only after you have an answer you would hand in. Every answer here has been checked numerically.

The page runs on four facts (load at $d = 0$, $\Gamma_L = \lvert\Gamma\rvert e^{j\theta}$ with $0\le\theta\lt2\pi$):
- **Pattern:** $\lvert\tilde V(d)\rvert = \lvert V^+\rvert\lvert1+\Gamma(d)\rvert$, $\lvert\tilde I(d)\rvert = \lvert V^+\rvert\lvert1-\Gamma(d)\rvert/Z_0$.
- **Ratio:** $\text{VSWR} = \dfrac{1+\lvert\Gamma\rvert}{1-\lvert\Gamma\rvert}$, $\lvert\Gamma\rvert = \dfrac{\text{VSWR}-1}{\text{VSWR}+1}$.
- **Positions:** $d_{\max} = \theta\lambda/4\pi$, $d_{\min} = d_{\max}\pm\lambda/4$, repeating every $\lambda/2$.
- **Impedance at the extremes:** $z(d_{\max}) = \text{VSWR}$, $z(d_{\min}) = 1/\text{VSWR}$, both real.

## Easy

### 36.1 Five loads, five VSWRs

> [!easy] Easy · VSWR · load reflection coefficient
> A 50 Ω line ends in (a) 50 Ω, (b) 100 Ω, (c) 25 Ω, (d) $50+j50\ \Omega$, (e) $j50\ \Omega$. For each find $\lvert\Gamma_L\rvert$, the VSWR and the distance from the load to the first voltage maximum.
>
> *Source: original.*

> [!solution]- Solution
> $\Gamma_L = (z_L-1)/(z_L+1)$, VSWR $= (1+\lvert\Gamma\rvert)/(1-\lvert\Gamma\rvert)$, $d_{\max} = \theta\lambda/4\pi$.
>
> (a) $z_L = 1$: $\Gamma_L = 0$, VSWR = 1. No standing wave: no maximum, the amplitude is the same everywhere.
>
> (b) $z_L = 2$: $\Gamma_L = 1/3$ at $0^\circ$, VSWR = 2, maximum at the load ($d_{\max} = 0$).
>
> (c) $z_L = 0.5$: $\Gamma_L = -1/3$, at $180^\circ$, VSWR = 2, first maximum at $\lambda/4$ (a minimum at the load).
>
> (d) $z_L = 1+j$: $\Gamma_L = 0.2+j0.4 = 0.447\angle63.4^\circ$, VSWR $= 1.447/0.553 = 2.62$, $d_{\max} = 63.4/720\,\lambda = 0.088\lambda$.
>
> (e) $z_L = j$: $\Gamma_L = j$, $\lvert\Gamma_L\rvert = 1$, VSWR $= \infty$, $d_{\max} = 90/720\,\lambda = \lambda/8$ (a true null at $3\lambda/8$).
>
> **Check:** (b) and (c) have the same VSWR. VSWR alone cannot tell a load above $Z_0$ from one below it; the position of the maximum can.
>
> **Answer.** VSWR 1, 2, 2, 2.62, ∞; first maximum —, 0, $\lambda/4$, $0.088\lambda$, $\lambda/8$.

### 36.2 Where are the peaks?

> [!easy] Easy · VSWR · voltage maximum and minimum
> On a 50 Ω line $\Gamma_L = 0.4\angle{-90^\circ}$ and the forward wave has $\lvert V^+\rvert = 5$ V. Find $V_{\max}$, $V_{\min}$, the VSWR, the first positions of both, and the largest and smallest current amplitudes and where they occur.
>
> *Source: original.*

> [!solution]- Solution
> $V_{\max} = 5(1.4) = 7$ V and $V_{\min} = 5(0.6) = 3$ V, VSWR $= 7/3 = 2.33$.
>
> **Positions.** $\theta = -90^\circ$ is $270^\circ$ in $[0^\circ, 360^\circ)$, so $d_{\max} = 270/720\,\lambda = 0.375\lambda$. The first minimum is $\lambda/4$ earlier, $d_{\min} = 0.125\lambda$. (On the chart: $\Gamma_L$ points straight down; a quarter turn clockwise reaches the negative real axis, the minimum, after $\lambda/8$; three quarter turns reach the positive real axis.)
>
> **Current.** $\lvert I\rvert$ is largest where $\lvert V\rvert$ is smallest: $I_{\max} = V_{\max}/Z_0 = 7/50 = 0.14$ A at $d = 0.125\lambda$, and $I_{\min} = 3/50 = 0.06$ A at $0.375\lambda$.
>
> **Check:** the line impedance at the minimum is $V_{\min}/I_{\max} = 3/0.14 = 21.4\ \Omega = Z_0/\text{VSWR}$.
>
> **Answer.** 7 V at $0.375\lambda$, 3 V at $0.125\lambda$, VSWR 2.33; current 0.14 A at $0.125\lambda$, 0.06 A at $0.375\lambda$.

### 36.3 VSWR facts, true or false

> [!easy] Easy · VSWR · true or false
> True or false? One line of reason each.
> (a) Doubling the generator voltage doubles the VSWR.
> (b) Two loads with the same $\lvert\Gamma_L\rvert$ but different angles give the same VSWR.
> (c) A VSWR of 1/2 means the voltage minimum is half the maximum.
> (d) At a voltage minimum the line impedance is real and equal to $Z_0/\text{VSWR}$.
> (e) Consecutive voltage maxima are a quarter wavelength apart.
> (f) A purely reactive load gives an infinite VSWR.
>
> *Source: original.*

> [!solution]- Solution
> (a) **False.** $V_{\max}$ and $V_{\min}$ both double; their ratio depends only on $\lvert\Gamma_L\rvert$.
>
> (b) **True.** The angle moves the pattern along the line, not its depth.
>
> (c) **False.** VSWR $= V_{\max}/V_{\min}\ge1$; a minimum of half the maximum is VSWR = 2.
>
> (d) **True.** There $\Gamma(d) = -\lvert\Gamma\rvert$, so $z = (1-\lvert\Gamma\rvert)/(1+\lvert\Gamma\rvert) = 1/\text{VSWR}$.
>
> (e) **False.** $\lambda/2$ apart (one full turn of the chart); a maximum and the next minimum are $\lambda/4$ apart.
>
> (f) **True.** $\lvert\Gamma_L\rvert = 1$ for $z_L = jx$; the minima are true zeros.
>
> **Answer.** F, T, F, T, F, T.

### 36.4 Read it off the chart

> [!easy] Easy · VSWR · Smith chart
> A load has $z_L = 0.4-j0.8$. On the chart, find $\lvert\Gamma_L\rvert$, the VSWR, and the distances from the load to the first voltage maximum and the first voltage minimum. Check $z(d_{\max})$ and $y(d_{\min})$.
>
> *Source: original.*

> [!solution]- Solution
> **Plot and circle.** $z_L = 0.4-j0.8$ is in the lower (capacitive) half. By formula $\Gamma_L = \dfrac{-0.6-j0.8}{1.4-j0.8} = -0.077-j0.615 = 0.620\angle{-97.1^\circ}$.
>
> **VSWR.** The circle crosses the right half of the axis at $r = (1+0.620)/(1-0.620) = 4.27$.
>
> **Positions.** The radius through $z_L$ meets the WTG scale at $0.385\lambda$. Clockwise, the left half of the axis (WTG $0.5\lambda$) comes first: $d_{\min} = 0.5-0.385 = 0.115\lambda$. The right half (WTG $0.25\lambda$, i.e. $0.75\lambda$) comes a quarter wave later: $d_{\max} = 0.365\lambda$. By formula: $\theta = 262.9^\circ$, $d_{\max} = 262.9/720\,\lambda = 0.365\lambda$, $d_{\min} = d_{\max}-\lambda/4 = 0.115\lambda$.
>
> **Check:** $z(d_{\max}) = 4.27$ and $z(d_{\min}) = 0.234$, whose opposite point $y(d_{\min}) = 4.27$: VSWR $= z(d_{\max}) = y(d_{\min})$.
>
> **Answer.** $\lvert\Gamma_L\rvert = 0.62$, VSWR 4.27, $d_{\min} = 0.115\lambda$, $d_{\max} = 0.365\lambda$.

## Medium

### 36.5 The load from a slotted line

> [!medium] Medium · VSWR · slotted-line measurement
> A probe slid along a 50 Ω line measures a VSWR of 3, the first voltage minimum $0.1\lambda$ from the load, and $\lvert V_{\min}\rvert = 6$ V there. Find (a) $Z_L$, (b) the power absorbed by the load, (c) $\lvert V^+\rvert$ and $V_{\max}$.
>
> *Source: original (the notes' Example 1, other numbers).*

> [!hint]- Hint
> At the minimum $\Gamma(d_{\min}) = -\lvert\Gamma\rvert$ exactly. Turn it back toward the load by $d_{\min}$, counter-clockwise. For the power, the line impedance at the minimum is real.

> [!solution]- Solution
> **(a)** $\lvert\Gamma\rvert = (3-1)/(3+1) = 0.5$. At the minimum $\Gamma = -0.5$. Back to the load: $\Gamma_L = -0.5e^{+j2\beta(0.1\lambda)} = -0.5e^{j72^\circ} = 0.5\angle{-108^\circ}$. Then $z_L = \dfrac{1+\Gamma_L}{1-\Gamma_L} = 0.481-j0.610$, so $Z_L = 24.1-j30.5\ \Omega$.
> On the chart: plot $z(d_{\min}) = 1/3$ on the left half of the axis (WTL reading 0) and rotate $0.1\lambda$ counter-clockwise on its circle.
>
> **(b)** $Z(d_{\min}) = 50/3 = 16.7\ \Omega$, real, so $P = \tfrac12\lvert V_{\min}\rvert^2/Z(d_{\min}) = \tfrac12(36)/16.7 = 1.08$ W; on a lossless line this is $P_L$.
>
> **(c)** $\lvert V^+\rvert(1-\lvert\Gamma\rvert) = 6$ V gives $\lvert V^+\rvert = 12$ V and $V_{\max} = 12(1.5) = 18$ V.
>
> **Check:** $\frac{\lvert V^+\rvert^2}{2Z_0}(1-\lvert\Gamma\rvert^2) = \frac{144}{100}(0.75) = 1.08$ W; $z_L$ carried $0.1\lambda$ toward the generator by the tangent form is $0.333$.
>
> **Answer.** (a) $Z_L = 24.1-j30.5\ \Omega$; (b) 1.08 W; (c) 12 V, 18 V.

### 36.6 VSWR, Γ and the input impedance

> [!medium] Medium · VSWR · Smith chart · line impedance
> A 50 Ω line of length $0.3\lambda$ ends in $Z_L = 30+j40\ \Omega$. Find (a) $\Gamma_L$, (b) the VSWR, (c) $d_{\max}$ and $d_{\min}$, (d) $Z_{in}$. (e) Is the input at, between, or near a voltage extreme?
>
> *Source: original (Lecture 36's example, other numbers).*

> [!hint]- Hint
> $z_L = 0.6+j0.8$ has $\lvert z_L\rvert = 1$; work out $\Gamma_L$ exactly before reaching for the chart.

> [!solution]- Solution
> **(a)** $\Gamma_L = \dfrac{-0.4+j0.8}{1.6+j0.8} = \dfrac{(-0.4+j0.8)(1.6-j0.8)}{3.2} = \dfrac{j1.6}{3.2} = j0.5 = 0.5\angle90^\circ$.
>
> **(b)** VSWR $= 1.5/0.5 = 3$.
>
> **(c)** $d_{\max} = 90/720\,\lambda = \lambda/8$; $d_{\min} = \lambda/8+\lambda/4 = 3\lambda/8$.
>
> **(d)** $\ell = 0.3\lambda$ turns $\Gamma$ by $216^\circ$ clockwise: $\Gamma(\ell) = 0.5\angle{-126^\circ}$. Then $z_{in} = 0.408-j0.440$ and $Z_{in} = 20.4-j22.0\ \Omega$ (tangent form: $\tan108^\circ = -3.078$, same result).
>
> **(e)** $0.3\lambda$ is $0.075\lambda$ before the minimum at $0.375\lambda$: between the maximum at $0.125\lambda$ and the minimum, closer to the minimum. Indeed $\lvert1+\Gamma(\ell)\rvert = 0.81$, against 1.5 and 0.5 at the extremes.
>
> **Answer.** (a) $j0.5$; (b) 3; (c) $\lambda/8$, $3\lambda/8$; (d) $20.4-j22.0\ \Omega$; (e) between, nearer the minimum.

## Hard

### 36.7 The whole pattern of a driven line

> [!hard] Hard · VSWR · voltage maximum and minimum · line impedance
> A source $V_g = 10\angle0^\circ$ V with $Z_g = 50\ \Omega$ feeds a 50 Ω line of length $0.5\lambda$ ending in $Z_L = 100-j100\ \Omega$. Find (a) $\Gamma_L$ and the VSWR, (b) $\tilde V(\ell)$ and $\lvert V^+\rvert$, (c) $V_{\max}$, $V_{\min}$ and their positions on the line, (d) the voltage amplitude at the load, (e) the power delivered to the load.
>
> *Source: original.*

> [!hint]- Hint
> A half-wave line repeats its load at the input. With $Z_g = Z_0$ the generator launches a forward wave of amplitude $V_g/2$ whatever the load.

> [!solution]- Solution
> **(a)** $z_L = 2-j2$, $\Gamma_L = \dfrac{1-j2}{3-j2} = 0.538-j0.308 = 0.620\angle{-29.7^\circ}$, VSWR $= 1.620/0.380 = 4.27$.
>
> **(b)** $Z_{in} = Z_L$ for a half wave. $\tilde V(\ell) = 10\,\dfrac{100-j100}{150-j100} = 7.69-j1.54$ V, $\lvert\tilde V(\ell)\rvert = 7.84$ V. And $\tilde V(\ell) = V^+e^{j\beta\ell}(1+\Gamma(\ell))$ with $e^{j\pi} = -1$ and $\Gamma(\ell) = \Gamma_L$: $\lvert V^+\rvert = 7.84/\lvert1+\Gamma_L\rvert = 5$ V, which is $V_g/2$ since $Z_g = Z_0$.
>
> **(c)** $V_{\max} = 5(1.620) = 8.10$ V and $V_{\min} = 5(0.380) = 1.90$ V. $\theta = 330.3^\circ$, so $d_{\max} = 330.3/720\,\lambda = 0.459\lambda$ and $d_{\min} = 0.459\lambda-0.25\lambda = 0.209\lambda$; both lie on this $0.5\lambda$ line.
>
> **(d)** $\lvert V_L\rvert = 5\lvert1+\Gamma_L\rvert = 7.84$ V, equal to $\lvert\tilde V(\ell)\rvert$ (half wave: same magnitude, opposite sign).
>
> **(e)** $P_L = \frac{\lvert V^+\rvert^2}{2Z_0}(1-\lvert\Gamma_L\rvert^2) = \frac{25}{100}(1-0.385) = 0.154$ W. Check at the input: $\tfrac12\text{Re}\{\tilde V\tilde I^*\} = \tfrac12\lvert\tilde V(\ell)\rvert^2\,\text{Re}\{1/Z_{in}^*\} = \tfrac12(61.5)(0.005) = 0.154$ W.
>
> **Answer.** (a) $0.620\angle{-29.7^\circ}$, VSWR 4.27; (b) $7.69-j1.54$ V, $\lvert V^+\rvert = 5$ V; (c) 8.10 V at $0.459\lambda$, 1.90 V at $0.209\lambda$; (d) 7.84 V; (e) 0.154 W.

### 36.8 From a measurement to the load voltage and current

> [!hard] Hard · VSWR · slotted-line measurement · voltage maximum and minimum
> On a 75 Ω line a probe finds VSWR = 2 and the first voltage maximum $0.05\lambda$ from the load, with $\tilde V(d_{\max}) = 12\angle0^\circ$ V. The line is $0.55\lambda$ long and its generator has $Z_g = 75\ \Omega$. Find (a) $Z_L$, (b) the load power, (c) $V_g$, (d) $V^+$ and $V^-$, (e) $\tilde V_L$ and $\tilde I_L$. Check (e) against (a) and (b).
>
> *Source: original (the notes' Examples 1–4 as one chain, from a maximum).*

> [!hint]- Hint
> At $d_{\max}$, $\Gamma = +\lvert\Gamma\rvert$ and $Z = Z_0\cdot\text{VSWR}$. Between $d_{\max}$ and the input there is exactly a half wavelength.

> [!solution]- Solution
> **(a)** $\lvert\Gamma\rvert = 1/3$. $\Gamma_L = \tfrac13e^{+j2\beta(0.05\lambda)} = \tfrac13\angle36^\circ$, $z_L = 1.555+j0.685$, $Z_L = 116.6+j51.4\ \Omega$.
>
> **(b)** $Z(d_{\max}) = 75\times2 = 150\ \Omega$, real: $P_L = \tfrac12\cdot12^2/150 = 0.48$ W.
>
> **(c)** From $0.05\lambda$ to $0.55\lambda$ is $\lambda/2$: $\tilde V_{in} = -12$ V and $Z_{in} = 150\ \Omega$. The divider $\tilde V_{in} = V_g\,Z_{in}/(Z_g+Z_{in})$ gives $V_g = -12\cdot225/150 = -18$ V.
>
> **(d)** $\tilde V(d_{\max}) = V^+e^{j\beta d_{\max}}(1+\tfrac13) = 12$ with $e^{j\beta d_{\max}} = e^{j18^\circ}$: $V^+ = 9\angle{-18^\circ}$ V, and $V^- = \Gamma_LV^+ = 3\angle18^\circ$ V.
>
> **(e)** $\tilde V_L = V^++V^- = 11.41-j1.85$ V $= 11.56\angle{-9.2^\circ}$ V; $\tilde I_L = (V^+-V^-)/75 = 0.0761-j0.0494$ A $= 0.0907\angle{-33.0^\circ}$ A.
>
> **Check:** $\tilde V_L/\tilde I_L = 116.6+j51.4\ \Omega = Z_L$ and $\tfrac12\text{Re}\{\tilde V_L\tilde I_L^*\} = 0.48$ W. Also $\lvert V^+\rvert = 9$ V $= \lvert V_g\rvert/2$, as it must be with $Z_g = Z_0$.
>
> **Answer.** (a) $116.6+j51.4\ \Omega$; (b) 0.48 W; (c) $-18$ V; (d) $V^+ = 9\angle{-18^\circ}$ V, $V^- = 3\angle18^\circ$ V; (e) $11.41-j1.85$ V, $0.0761-j0.0494$ A.

### Sources for this page
Problems written for this site on the pattern of the Lecture 36 deck (`Lect36-VSWR.pdf`) and the course notes' Examples 1–4 for Lecture 36. Author's checks: `tools/practice/checks/L36.py`; independent re-solution: `tools/practice/review/R36.py`.

*Previous: [[practice/35-smith-chart-examples|Lecture 35 practice]] · next: [[practice/37-quarter-wave-matching|Lecture 37 practice]] · [[practice/index|all practice]]*
