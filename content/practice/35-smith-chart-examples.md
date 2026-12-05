---
title: "Practice — Lecture 35: Smith chart examples"
description: "8 practice problems (4 easy, 2 medium, 2 hard) on using the Smith chart: admittance as the opposite point, a load carried to the input and an input carried back to the load, rotation facts, a capacitor across the input, a driven line with its power, a stub connected across a line, and two branches of different characteristic impedance; hints on the medium and hard ones, a worked solution for each."
tags: [practice, transmission-lines]
lecture: 35
---

*Practice for [[4-transmission-lines/35-smith-chart-examples|Lecture 35]] · concepts: [[concepts/smith-chart]] · [[concepts/line-impedance-and-reflection-coefficient]] · all practice: [[practice/index|hub]] · by difficulty: [[practice/easy|easy]] · [[practice/medium|medium]] · [[practice/hard|hard]] · [[practice/topics|by topic]]*

*After Midterm 3 (November 16), which stopped at multi-line circuits: final-exam material.*

Work each problem on paper first, on a printed chart if you have one. Open the **hint** only when stuck, and the **solution** only after you have an answer you would hand in. Every answer here has been checked numerically; chart readings should agree to about 0.02.

The page runs on four moves (load at $d = 0$, $d$ toward the generator):
- **Normalize:** $z = Z/Z_0$, with the $Z_0$ of the line the impedance sits on.
- **Rotate:** clockwise toward the generator (WTG scale), counter-clockwise toward the load (WTL scale), one turn per $\lambda/2$. By formula $\Gamma(d) = \Gamma_Le^{-2j\beta d}$, or the tangent form $z_{in} = \dfrac{z_L+j\tan\beta\ell}{1+jz_L\tan\beta\ell}$.
- **Invert:** the opposite point of the same circle is $y = 1/z$.
- **Add in parallel:** $y = y_1+y_2$ (with a common $Y_0$).

## Easy

### 35.1 Opposite points

> [!easy] Easy · Smith chart · normalized impedance
> A system has $Z_0 = 50\ \Omega$. For each normalized impedance, find the normalized admittance $y$ (as the opposite point on the chart, then check by division) and the admittance $Y$ in mS:
> (a) $z = 1+j$; (b) $z = 0.5-j0.5$; (c) $z = 2$; (d) $z = j$; (e) $z = 0$.
> Then: what length of line takes a point to its opposite point?
>
> *Source: original.*

> [!solution]- Solution
> The opposite point is $-\Gamma$, and $\frac{1+(-\Gamma)}{1-(-\Gamma)} = \frac{1-\Gamma}{1+\Gamma} = \frac1z$. $Y = y/Z_0$.
>
> (a) $y = \dfrac{1}{1+j} = \dfrac{1-j}{2} = 0.5-j0.5$; $Y = 10-j10$ mS.
>
> (b) $y = \dfrac{1}{0.5-j0.5} = 1+j$; $Y = 20+j20$ mS. (a) and (b) are each other's opposite points.
>
> (c) $y = 0.5$; $Y = 10$ mS. Both lie on the real axis, on either side of the centre.
>
> (d) $y = -j$; $Y = -j20$ mS. An inductive reactance is a negative (inductive) susceptance; the point moves from the top of the rim to the bottom.
>
> (e) $z = 0$ is the short, $\Gamma = -1$; the opposite point is $\Gamma = +1$, read as $y = \infty$: a short has infinite admittance.
>
> A half turn of the chart is a quarter wavelength of line: $\lambda/4$, in either direction ($y(d) = z(d\pm\lambda/4)$).
>
> **Answer.** (a) $0.5-j0.5$, $10-j10$ mS; (b) $1+j$, $20+j20$ mS; (c) $0.5$, 10 mS; (d) $-j$, $-j20$ mS; (e) $\infty$. A quarter wavelength.

### 35.2 Load to input on a 75 Ω line

> [!easy] Easy · Smith chart · line impedance
> A load $Z_L = 150+j75\ \Omega$ terminates a line with $Z_0 = 75\ \Omega$. Using the chart, find the input impedance $Z_{in}$ and the normalized input admittance $y_{in}$ for $\ell = 0.1\lambda$. Give the WTG readings you use.
>
> *Source: original (the numbers of the slides' Example 1 on a different line).*

> [!solution]- Solution
> **Normalize with 75 Ω:** $z_L = (150+j75)/75 = 2+j$. ($\Gamma_L = 0.4+j0.2 = 0.447\angle26.6^\circ$.)
>
> **Rotate:** the radius through $z_L$ meets the WTG scale at $0.213\lambda$; add $0.1\lambda$ to reach $0.313\lambda$. On the $\lvert\Gamma\rvert = 0.447$ circle this point is $z_{in} = 1.40-j1.11$: the turn of $72^\circ$ has carried the load from the inductive half into the capacitive half.
>
> **De-normalize:** $Z_{in} = 75(1.40-j1.11) = 104.8-j83.5\ \Omega$.
>
> **Admittance:** the opposite point, $y_{in} = 0.44+j0.35$.
>
> **Check** with the tangent form: $\tan(36^\circ) = 0.7265$, $z_{in} = \dfrac{2+j1.7265}{1+j(2+j)(0.7265)} = \dfrac{2+j1.7265}{0.2735+j1.453} = 1.398-j1.113$.
>
> **Answer.** $Z_{in} = 104.8-j83.5\ \Omega$; $y_{in} = 0.44+j0.35$ (WTG $0.213\lambda\to0.313\lambda$).

### 35.3 Rotation facts, true or false

> [!easy] Easy · Smith chart · true or false
> True or false? Give a one-line reason for each.
> (a) Moving $0.3\lambda$ toward the load from a point gives the same impedance as moving $0.2\lambda$ toward the generator.
> (b) The point opposite $z = 0.5+j0.5$ is the impedance a quarter wavelength away, in either direction.
> (c) Starting at $0.45\lambda$ on the WTG scale and moving $0.2\lambda$ toward the generator ends at $0.15\lambda$.
> (d) With a long enough piece of lossless line, a load on the rim of the chart can be brought to the centre.
> (e) The normalized admittances of two elements in parallel add, provided both are normalized to the same $Y_0$.
> (f) Rotating counter-clockwise from $z_{in}$ by $0.1\lambda$ gives the impedance $0.1\lambda$ closer to the generator.
>
> *Source: original.*

> [!solution]- Solution
> (a) **True.** $0.3\lambda$ counter-clockwise and $0.2\lambda$ clockwise together are $0.5\lambda$, a full turn: the same point.
>
> (b) **True.** A quarter wavelength is a half turn either way; both directions reach the opposite point, which is $1/z = 1-j$.
>
> (c) **True.** $0.45\lambda+0.2\lambda = 0.65\lambda$, and the scale repeats every $0.5\lambda$.
>
> (d) **False.** On a lossless line $\lvert\Gamma\rvert$ never changes. A rim point ($\lvert\Gamma\rvert = 1$, a pure reactance) stays on the rim; it only moves around it.
>
> (e) **True.** $Y = Y_1+Y_2$; dividing by one $Y_0$ keeps it a sum. With different $Y_0$ the normalized numbers cannot be added.
>
> (f) **False.** Counter-clockwise is toward the load.
>
> **Answer.** T, T, T, F, T, F.

### 35.4 Input to load

> [!easy] Easy · Smith chart · line impedance
> A $0.2\lambda$ line with $Z_0 = 50\ \Omega$ has $Z_{in} = 25-j25\ \Omega$. Find the load impedance $Z_L$ and the normalized load admittance $y_L$. Give the WTL readings.
>
> *Source: original (slides' Example 2, other numbers).*

> [!solution]- Solution
> **Normalize:** $z_{in} = 0.5-j0.5$; $\Gamma_{in} = \dfrac{-0.5-j0.5}{1.5-j0.5} = -0.2-j0.4 = 0.447\angle{-116.6^\circ}$.
>
> **Rotate toward the load** (counter-clockwise): the radius through $z_{in}$ meets the WTL scale at $0.088\lambda$; add $0.2\lambda$ to reach $0.288\lambda$. The angle becomes $-116.6^\circ+144^\circ = 27.4^\circ$, and the point there is $z_L = 1.97+j1.01$.
>
> **De-normalize:** $Z_L = 50(1.97+j1.01) = 98.5+j50.7\ \Omega$. Opposite point: $y_L = 0.40-j0.21$.
>
> **Check:** carry $z_L$ forward $0.2\lambda$ with the tangent form ($\tan72^\circ = 3.078$): $\dfrac{1.97+j(1.01+3.078)}{1-3.078(1.01)+j3.078(1.97)} = 0.50-j0.50$.
>
> **Answer.** $Z_L = 98.5+j50.7\ \Omega$; $y_L = 0.40-j0.21$ (WTL $0.088\lambda\to0.288\lambda$).

## Medium

### 35.5 A capacitor across the input

> [!medium] Medium · Smith chart · line impedance · shunt elements
> A load $Z_L = 25+j50\ \Omega$ is at the end of a $0.1\lambda$ line with $Z_0 = 50\ \Omega$. A capacitor whose reactance is $-j50\ \Omega$ at the operating frequency is connected across the input terminals. Find the input impedance $Z_{in}$ and admittance $Y_{in}$ of the combination.
>
> *Source: original (slides' Example 1 with a reactive shunt).*

> [!hint]- Hint
> Get $y$ of the line's input from the chart, then add the capacitor's normalized admittance, $y_c = Z_0/Z_c = 50/(-j50)$, which is $+j1$: capacitive susceptance is positive.

> [!solution]- Solution
> **The line alone.** $z_L = 0.5+j1$, $\Gamma_L = 0.620\angle82.9^\circ$, WTG $0.135\lambda$. Moving $0.1\lambda$ toward the generator reaches $0.235\lambda$, near the right-hand end of the axis: $z_{in,TL} = 3.70+j1.41$. The opposite point is $y_{in,TL} = 0.236-j0.090$.
>
> **The capacitor.** $y_c = \dfrac{Z_0}{Z_c} = \dfrac{50}{-j50} = j1$.
>
> **In parallel:** $y_{in} = 0.236-j0.090+j1 = 0.236+j0.910$. On the chart: along the circle $g = 0.236$, upward by 1 in susceptance.
>
> **Back to impedance:** across the centre, $z_{in} = 1/y_{in} = 0.267-j1.029$.
>
> **De-normalize:** $Z_{in} = 13.4-j51.5\ \Omega$, $Y_{in} = y_{in}/50 = 4.73+j18.2$ mS.
>
> **Check:** $Z_{in} = (-j50)\parallel(50\cdot z_{in,TL}) = \dfrac{(-j50)(184.8+j70.3)}{184.8+j20.3} = 13.4-j51.5\ \Omega$.
>
> **Answer.** $Z_{in} = 13.4-j51.5\ \Omega$; $Y_{in} = 4.73+j18.2$ mS.

### 35.6 A driven line and its power

> [!medium] Medium · Smith chart · line impedance · average power on a line
> A source $V_g = 20\angle0^\circ$ V with $R_g = 50\ \Omega$ drives a line with $Z_0 = 50\ \Omega$ and $\ell = 1.25\lambda$. The load is $R_L = 100\ \Omega$ in series with an inductor of reactance $50\ \Omega$. Find (a) $z(0)$ and $\Gamma(0)$, (b) $\Gamma(\ell)$ and $Z_{in}$, (c) $\tilde V(\ell)$ and $\tilde I(\ell)$, (d) the average power delivered to the load, and (e) $\tilde V_L$ and $\tilde I_L$ at the load.
>
> *Source: original (slides' Example 3, other numbers).*

> [!hint]- Hint
> $1.25\lambda$ is two and a half turns, which on the chart is the same as half a turn. Then the source sees $Z_{in}$; the power is $\frac12\text{Re}\{\tilde V\tilde I^*\}$ at the input.

> [!solution]- Solution
> **(a)** $Z_L = 100+j50\ \Omega$, $z(0) = 2+j$, $\Gamma(0) = 0.4+j0.2 = 0.447\angle26.6^\circ$.
>
> **(b)** $1.25\lambda = 2(0.5\lambda)+0.25\lambda$: the opposite point. $\Gamma(\ell) = -\Gamma(0) = -0.4-j0.2$, and $z_{in} = 1/z_L = 1/(2+j) = 0.4-j0.2$, so $Z_{in} = 20-j10\ \Omega$.
>
> **(c)** The source sees $Z_{in}$:
> $$
> \tilde V(\ell) = 20\,\frac{20-j10}{70-j10} = 6-j2\ \text{V} = 6.32\angle{-18.4^\circ}\ \text{V},\qquad \tilde I(\ell) = \frac{20}{70-j10} = 0.28+j0.04\ \text{A} = 0.283\angle8.1^\circ\ \text{A}.
> $$
>
> **(d)** $\langle P\rangle = \tfrac12\text{Re}\{(6-j2)(0.28-j0.04)\} = \tfrac12(1.68-0.08) = 0.80$ W, the same at the load (lossless line). Equivalently $\tfrac12\lvert\tilde I\rvert^2R_{in} = \tfrac12(0.08)(20) = 0.80$ W.
>
> **(e)** $1.25\lambda$ is a quarter wave plus a whole wavelength, and a whole wavelength (two half waves, two sign flips) changes nothing. So Lecture 33's quarter-wave rules apply, $\tilde V_L = -jZ_0\tilde I_{in}$ and $\tilde I_L = -j\tilde V_{in}/Z_0$:
> $$
> \tilde V_L = -j50(0.28+j0.04) = 2-j14\ \text{V},\qquad \tilde I_L = -j\,\frac{6-j2}{50} = -0.04-j0.12\ \text{A}.
> $$
> **Check:** $\tilde V_L/\tilde I_L = 100+j50\ \Omega = Z_L$, and $\tfrac12\text{Re}\{\tilde V_L\tilde I_L^*\} = \tfrac12(-0.08+1.68) = 0.80$ W.
>
> **Answer.** (a) $2+j$, $0.447\angle26.6^\circ$; (b) $-0.4-j0.2$, $Z_{in} = 20-j10\ \Omega$; (c) $6-j2$ V, $0.28+j0.04$ A; (d) 0.80 W; (e) $\tilde V_L = 2-j14$ V, $\tilde I_L = -0.04-j0.12$ A.

## Hard

### 35.7 A stub across the line

> [!hard] Hard · Smith chart · line impedance · shunt elements
> A line with $Z_0 = 50\ \Omega$ is $0.375\lambda$ long and ends in $Z_L = 100\ \Omega$. At $d = 0.125\lambda$ from the load an open-circuited stub of the same line, $0.1\lambda$ long, is connected across it. Find (a) the impedance of the main line at $d = 0.125\lambda$ without the stub, (b) the stub's normalized input admittance, (c) the combined admittance at the junction, and (d) the input impedance at $d = 0.375\lambda$. (e) What would $Z_{in}$ be without the stub?
>
> *Source: original (slides' Example 4 with a stub).*

> [!hint]- Hint
> Work in admittance at the junction. The last stretch is exactly a quarter wavelength: what does a quarter wave do to a normalized impedance?

> [!solution]- Solution
> **(a)** $z_L = 2$ ($\Gamma_L = 1/3$, WTG $0.25\lambda$). Rotate $0.125\lambda$, a quarter turn clockwise: $\Gamma = \tfrac13e^{-j90^\circ} = -j/3$, so $z(0.125\lambda) = \dfrac{1-j/3}{1+j/3} = 0.8-j0.6$, and across the centre $y = 0.8+j0.6$.
>
> **(b)** An open stub of length $\ell_s$ has $y_{stub} = j\tan\beta\ell_s = j\tan36^\circ = j0.727$ ([[concepts/stub-input-impedance|stub input impedance]]). On the chart, read as admittances: the open end has $y = 0$, the left end of the axis; $0.1\lambda$ clockwise along the rim reaches $+j0.727$.
>
> **(c)** $y_{11} = (0.8+j0.6)+j0.727 = 0.8+j1.327$.
>
> **(d)** The rest of the line is $0.375\lambda-0.125\lambda = 0.25\lambda$, a quarter wave, which inverts: $z_{in} = 1/z_{11} = y_{11} = 0.8+j1.327$. So $Z_{in} = 50(0.8+j1.327) = 40+j66.3\ \Omega$. On the chart: plot $y_{11}$, rotate $0.25\lambda$ (half a turn) to the opposite point, read it as an admittance $y_{in}$, then jump across once more for $z_{in}$: two half turns, back to the same grid point.
>
> **(e)** Without the stub the whole line is $0.375\lambda$ and $z_{in} = 1/(0.8-j0.6) = 0.8+j0.6$, $Z_{in} = 40+j30\ \Omega$. The stub changed only the reactive part.
>
> **Check:** $\lvert\Gamma\rvert$ on the input stretch is $\lvert(y_{11}-1)/(y_{11}+1)\rvert = 0.600$, VSWR $4.0$; on the load stretch it is $1/3$, VSWR 2. A shunt element changes the circle.
>
> **Answer.** (a) $0.8-j0.6$; (b) $j0.727$; (c) $0.8+j1.327$; (d) $Z_{in} = 40+j66.3\ \Omega$; (e) $40+j30\ \Omega$.

### 35.8 Two branches of different impedance

> [!hard] Hard · Smith chart · line impedance · shunt elements
> At a junction two branch lines are connected in parallel. Branch A: $Z_{0A} = 50\ \Omega$, $0.25\lambda$ long, ending in 100 Ω. Branch B: $Z_{0B} = 75\ \Omega$, $0.125\lambda$ long, short-circuited at its far end. The junction is fed by a 50 Ω line $0.2\lambda$ long. Find (a) the input impedance of each branch, (b) the impedance at the junction, (c) the input impedance of the feed line. (d) Find the error: a student normalizes branch B by 50 Ω "since the system is 50 Ω". What does that give?
>
> *Source: original (the ink note of the slides' Example 4: if $Z_{01}\ne Z_{02}$, de-normalize first).*

> [!hint]- Hint
> Each branch is normalized by its own $Z_0$ and de-normalized before the branches meet. Add admittances in siemens.

> [!solution]- Solution
> **(a)** Branch A is a quarter wave: $Z_A = 50^2/100 = 25\ \Omega$. Branch B is a shorted stub of $\lambda/8$: $Z_B = jZ_{0B}\tan45^\circ = j75\ \Omega$ (on the chart: from the short, a quarter turn clockwise along the rim to $z = +j1$, then $\times75$).
>
> **(b)** In siemens: $Y_J = \dfrac{1}{25}+\dfrac{1}{j75} = 0.04-j0.01333$ S, so $Z_J = 1/Y_J = 22.5+j7.5\ \Omega$.
>
> **(c)** Normalize by the feed line's 50 Ω: $z_J = 0.45+j0.15$, $\Gamma_J = 0.391\angle158.8^\circ$. Rotate $0.2\lambda$ toward the generator: $z_{in} = 2.13+j0.50$, $Z_{in} = 106.7+j25.2\ \Omega$. (Tangent form with $\tan72^\circ = 3.078$ gives the same.)
>
> **(d)** The student uses $y_B = 50/(j50) = -j1$, as if the shorted $\lambda/8$ stub were 50 Ω line, giving $z_J = 1/(2-j1) = 0.4+j0.2$ and $Z_{in} = 125.9+j23.1\ \Omega$: the resistive part about 18% too high. The error is in $Z_B$ ($j50$ instead of $j75\ \Omega$): a normalized number belongs to one $Z_0$.
>
> **Answer.** (a) $Z_A = 25\ \Omega$, $Z_B = j75\ \Omega$; (b) $Z_J = 22.5+j7.5\ \Omega$; (c) $Z_{in} = 106.7+j25.2\ \Omega$; (d) $125.9+j23.1\ \Omega$, wrong because branch B was normalized by the wrong $Z_0$.

### Sources for this page
Problems written for this site on the pattern of the four examples of the Lecture 35 deck (`Lect35-Smith Chart.pdf`); 35.8 follows the deck's ink note on lines of different $Z_0$. Author's checks: `tools/practice/checks/L35.py`; independent re-solution: `tools/practice/review/R35.py`.

*Previous: [[practice/34-line-impedance-and-reflection-coefficient|Lecture 34 practice]] · next: [[practice/36-vswr|Lecture 36 practice]] · [[practice/index|all practice]]*
