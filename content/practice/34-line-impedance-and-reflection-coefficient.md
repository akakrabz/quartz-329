---
title: "Practice — Lecture 34: Line impedance and the reflection coefficient"
description: "8 practice problems (4 easy, 2 medium, 2 hard) on a line with any load: Γ_L of resistive, reactive and complex loads, how Γ(d) turns along the line, the line impedance and admittance at a distance, Smith-chart landmarks and directions, finding a load from a measured input impedance, a driven line solved for V⁺ and the load power, and a series RLC load at three frequencies; hints on the medium and hard ones, a worked solution for each."
tags: [practice, transmission-lines]
lecture: 34
---

*Practice for [[4-transmission-lines/34-line-termination|Lecture 34]] · concepts: [[concepts/line-impedance-and-reflection-coefficient]] · [[concepts/smith-chart]] · all practice: [[practice/index|hub]] · by difficulty: [[practice/easy|easy]] · [[practice/medium|medium]] · [[practice/hard|hard]] · [[practice/topics|by topic]]*

*After Midterm 3 (November 16), which stopped at multi-line circuits: final-exam material.*

Work each problem on paper first. Open the **hint** only when stuck, and the **solution** only after you have an answer you would hand in. Every answer here has been checked numerically.

The page runs on three formulas (load at $d = 0$, $d$ measured toward the generator):
- **At the load:** $\Gamma_L = (Z_L-Z_0)/(Z_L+Z_0)$.
- **Along the line:** $\Gamma(d) = \Gamma_Le^{-2j\beta d}$. Same magnitude, angle reduced by $2\beta d = 720^\circ\times d/\lambda$: clockwise toward the generator.
- **Impedance:** $z = Z/Z_0 = (1+\Gamma)/(1-\Gamma)$, $\Gamma = (z-1)/(z+1)$, $y = 1/z$.

A calculator helps with the polar forms; the numbers are chosen so that most conversions come out even.

## Easy

### 34.1 Five loads

> [!easy] Easy · load reflection coefficient · normalized impedance
> A lossless line has $Z_0 = 50\ \Omega$. Find the normalized load impedance $z_L$ and the load reflection coefficient $\Gamma_L$, in rectangular and polar form, for
> (a) $Z_L = 150\ \Omega$; (b) a short; (c) an open; (d) $Z_L = j50\ \Omega$; (e) $Z_L = 50-j50\ \Omega$.
>
> *Source: original.*

> [!solution]- Solution
> $z_L = Z_L/Z_0$ and $\Gamma_L = (z_L-1)/(z_L+1)$.
>
> (a) $z_L = 3$: $\Gamma_L = 2/4 = 0.5 = 0.5\angle0^\circ$.
>
> (b) $z_L = 0$: $\Gamma_L = -1 = 1\angle180^\circ$.
>
> (c) $z_L = \infty$: $\Gamma_L = +1 = 1\angle0^\circ$.
>
> (d) $z_L = j$: $\Gamma_L = \dfrac{j-1}{j+1} = \dfrac{(j-1)(1-j)}{2} = j = 1\angle90^\circ$. A pure reactance reflects everything, with a phase shift.
>
> (e) $z_L = 1-j$: $\Gamma_L = \dfrac{-j}{2-j} = \dfrac{-j(2+j)}{5} = 0.2-j0.4 = 0.447\angle{-63.4^\circ}$.
>
> **Check:** every passive load gives $\lvert\Gamma_L\rvert\le1$; the capacitive load (e) has a negative angle, the inductive load (d) a positive one.
>
> **Answer.** (a) $3$; $0.5\angle0^\circ$. (b) $0$; $-1$. (c) $\infty$; $+1$. (d) $j$; $j = 1\angle90^\circ$. (e) $1-j$; $0.2-j0.4 = 0.447\angle{-63.4^\circ}$.

### 34.2 Gamma along the line, true or false

> [!easy] Easy · true or false · generalized reflection coefficient
> A lossless line with $Z_0 = 75\ \Omega$ ends in $Z_L = 25\ \Omega$. True or false?
> (a) $\lvert\Gamma(d)\rvert$ is the same at every point of the line.
> (b) At $d = \lambda/4$, $\Gamma(d) = \Gamma_L$.
> (c) $\Gamma(d)$ returns to $\Gamma_L$ every $\lambda/2$.
> (d) Moving toward the generator, the angle of $\Gamma(d)$ increases.
> (e) At $d = \lambda/8$, $\Gamma = +j0.5$.
> (f) The line impedance $Z(d)$ has the same magnitude at every point.
>
> *Source: SP18 Exam 3 #1(vi) style, with numbers and new statements.*

> [!solution]- Solution
> $\Gamma_L = (25-75)/(25+75) = -0.5$ and $\Gamma(d) = \Gamma_Le^{-2j\beta d}$.
>
> (a) **True.** The exponential has unit magnitude: $\lvert\Gamma(d)\rvert = 0.5$ everywhere.
>
> (b) **False.** $2\beta d = 180^\circ$ there, so $\Gamma(\lambda/4) = -\Gamma_L = +0.5$.
>
> (c) **True.** $2\beta(\lambda/2) = 360^\circ$.
>
> (d) **False.** The angle is $\angle\Gamma_L-2\beta d$: it decreases. On the chart that is clockwise.
>
> (e) **True.** $\Gamma(\lambda/8) = -0.5\,e^{-j90^\circ} = -0.5(-j) = +j0.5$.
>
> (f) **False.** $Z(0) = 25\ \Omega$ and $Z(\lambda/4) = 75\cdot\dfrac{1+0.5}{1-0.5} = 225\ \Omega$. The reflection coefficient keeps its magnitude; the impedance does not.
>
> **Answer.** True, false, true, false, true, false.

### 34.3 The rotation that went the wrong way

> [!easy] Easy · find the error · generalized reflection coefficient
> A 50 Ω line ends in $Z_L = 50+j50\ \Omega$. A student wants the line impedance at $d = \lambda/8$ and writes:
> "$\Gamma_L = \dfrac{j50}{100+j50} = 0.2+j0.4 = 0.447\angle63.4^\circ$. Moving $\lambda/8$ turns $\Gamma$ by $2\beta d = 90^\circ$, so $\Gamma(\lambda/8) = 0.447\angle153.4^\circ = -0.4+j0.2$. Then $z = \dfrac{1+\Gamma}{1-\Gamma} = 0.4+j0.2$ and $Z = 20+j10\ \Omega$."
> Find the error and give the correct $Z(\lambda/8)$.
>
> *Source: original.*

> [!solution]- Solution
> $\Gamma_L$ is right. The turn has the wrong sense: toward the generator the angle **decreases**, $\Gamma(d) = \Gamma_Le^{-2j\beta d}$.
> $$
> \Gamma(\lambda/8) = 0.447\angle(63.4^\circ-90^\circ) = 0.447\angle{-26.6^\circ} = 0.4-j0.2 .
> $$
> $$
> z = \frac{1.4-j0.2}{0.6+j0.2} = \frac{(1.4-j0.2)(0.6-j0.2)}{0.4} = 2-j,\qquad Z(\lambda/8) = 100-j50\ \Omega .
> $$
> **Check:** the student's $0.4+j0.2$ equals $1/(2-j)$. Turning 90° the wrong way lands on the point opposite the right one, which is the admittance $y(\lambda/8)$, not the impedance.
>
> **Answer.** The rotation must be clockwise ($-90^\circ$): $\Gamma(\lambda/8) = 0.4-j0.2$, $Z(\lambda/8) = 100-j50\ \Omega$.

### 34.4 Where on the chart

> [!easy] Easy · multiple choice · Smith chart
> Which statement about the Smith chart is true?
> (a) The centre of the chart is a short circuit.
> (b) Every purely resistive load lies on the rim.
> (c) A capacitive load lies in the lower half.
> (d) Moving toward the generator turns the point counter-clockwise.
> (e) Half a wavelength of line moves the point to the opposite side of the chart.
>
> *Source: original.*

> [!solution]- Solution
> **(c).** The lower half is $x\lt0$: for $z = r+jx$ with $x\lt0$ the imaginary part of $\Gamma = (z-1)/(z+1)$ is negative.
>
> The others:
> - (a) The centre is $\Gamma = 0$, the matched load $z = 1$. The short is the left end of the horizontal axis.
> - (b) Resistive loads have real $\Gamma$: they lie on the horizontal axis. The rim is $\lvert\Gamma\rvert = 1$, the pure reactances.
> - (d) Toward the generator is clockwise.
> - (e) Half a wavelength is a full turn, back to the same point. A quarter wavelength reaches the opposite side.
>
> **Answer.** (c).

## Medium

### 34.5 A capacitive load at four distances

> [!medium] Medium · line impedance · generalized reflection coefficient
> A lossless line with $Z_0 = 75\ \Omega$ ends in $Z_L = 45-j60\ \Omega$.
> (a) Find $z_L$ and $\Gamma_L$.
> (b) Find $\Gamma(d)$ and $Z(d)$ at $d = \lambda/8$, $\lambda/4$ and $3\lambda/8$.
> (c) Find the normalized admittance $y(\lambda/4)$ and the admittance $Y(\lambda/4)$ in mS.
> (d) What is the shortest distance from the load at which the line impedance is purely resistive, and what is it there?
>
> *Source: original; the method is the five steps of Lecture 34, slide 10.*

> [!hint]- Hint
> $\Gamma_L$ comes out purely imaginary. Each $\lambda/8$ is a quarter turn clockwise, so $\Gamma$ visits the four axis directions.

> [!solution]- Solution
> **(a)** $z_L = (45-j60)/75 = 0.6-j0.8$.
> $$
> \Gamma_L = \frac{-0.4-j0.8}{1.6-j0.8} = \frac{(-0.4-j0.8)(1.6+j0.8)}{1.6^2+0.8^2} = \frac{-j1.6}{3.2} = -j0.5 = 0.5\angle{-90^\circ}.
> $$
>
> **(b)** Each $\lambda/8$ subtracts $90^\circ$, and $z = (1+\Gamma)/(1-\Gamma)$:
>
> | $d$ | $\Gamma(d)$ | $z(d)$ | $Z(d)$ |
> |---|---|---|---|
> | $\lambda/8$ | $0.5\angle{-180^\circ} = -0.5$ | $0.5/1.5 = \tfrac13$ | $25\ \Omega$ |
> | $\lambda/4$ | $0.5\angle{-270^\circ} = +j0.5$ | $\dfrac{1+j0.5}{1-j0.5} = 0.6+j0.8$ | $45+j60\ \Omega$ |
> | $3\lambda/8$ | $0.5\angle{-360^\circ} = +0.5$ | $1.5/0.5 = 3$ | $225\ \Omega$ |
>
> **(c)** $y(\lambda/4) = \dfrac{1}{0.6+j0.8} = 0.6-j0.8$, so $Y = y/Z_0 = (0.6-j0.8)/75 = 8-j10.7$ mS.
>
> **(d)** $Z$ is real where $\Gamma$ is real. Turning clockwise from $-90^\circ$, the first real value is $-0.5$ at $d = \lambda/8$: $Z = 25\ \Omega$.
>
> **Check:** $y(\lambda/4) = z_L$, as $y(d) = z(d-\lambda/4)$ requires. The two resistive values, 25 Ω and 225 Ω, are a quarter wavelength apart and multiply to $75^2$.
>
> **Answer.** (a) $z_L = 0.6-j0.8$, $\Gamma_L = -j0.5$. (b) $-0.5$, $25\ \Omega$; $+j0.5$, $45+j60\ \Omega$; $+0.5$, $225\ \Omega$. (c) $y = 0.6-j0.8$, $Y = 8-j10.7$ mS. (d) $d = \lambda/8$, where $Z = 25\ \Omega$.

### 34.6 The load from the input

> [!medium] Medium · Smith chart · generalized reflection coefficient
> A lossless line with $Z_0 = 100\ \Omega$ is $\ell = 5\lambda/8$ long. The impedance measured at its input is $Z_{in} = 80+j60\ \Omega$.
> (a) Find $z_{in}$ and $\Gamma_{in} = \Gamma(\ell)$.
> (b) By what angle, and in which sense, must the point be turned to reach the load?
> (c) Find $\Gamma_L$ and $Z_L$.
> (d) Find the normalized load admittance $y_L$, the point of the chart where it sits, and $Y_L$ in mS.
> (e) The line is made $\lambda/8$ longer. Find the new $Z_{in}$.
>
> *Source: original; the reverse use of Lecture 31, slide 16 (counter-clockwise, toward the load).*

> [!hint]- Hint
> Half a wavelength is a full turn and changes nothing. Only the remaining $\lambda/8$ matters, and going from the input to the load is counter-clockwise.

> [!solution]- Solution
> **(a)** $z_{in} = 0.8+j0.6$.
> $$
> \Gamma_{in} = \frac{-0.2+j0.6}{1.8+j0.6} = \frac{(-0.2+j0.6)(1.8-j0.6)}{1.8^2+0.6^2} = \frac{j1.2}{3.6} = \frac j3 = 0.333\angle90^\circ.
> $$
>
> **(b)** $2\beta\ell = 720^\circ\times\tfrac58 = 450^\circ = 360^\circ+90^\circ$. The full turn drops out: turn by $90^\circ$ **counter-clockwise** (toward the load).
>
> **(c)** $\Gamma_L = \Gamma_{in}e^{+j2\beta\ell} = 0.333\angle(90^\circ+90^\circ) = -\tfrac13$.
> $$
> z_L = \frac{1-\tfrac13}{1+\tfrac13} = 0.5,\qquad Z_L = 50\ \Omega .
> $$
>
> **(d)** $y_L = 1/z_L = 2$: the opposite point of the same circle, $\Gamma = +\tfrac13$ on the horizontal axis. $Y_L = y_L/Z_0 = 20$ mS.
>
> **(e)** One more $\lambda/8$ toward the generator is another $90^\circ$ clockwise from $\Gamma_{in}$: $\Gamma = \tfrac13\angle0^\circ$, $z = 2$, $Z_{in} = 200\ \Omega$.
>
> **Check:** forward from the load, $\Gamma(\ell) = -\tfrac13e^{-j450^\circ} = -\tfrac13(-j) = j/3$ ✓. In (e) the line is $3\lambda/4$ long, an odd number of quarter waves: $Z_0^2/Z_L = 100^2/50 = 200\ \Omega$ ✓.
>
> **Answer.** (a) $z_{in} = 0.8+j0.6$, $\Gamma_{in} = j/3$. (b) $450^\circ$, of which $90^\circ$ counts, counter-clockwise. (c) $\Gamma_L = -\tfrac13$, $Z_L = 50\ \Omega$. (d) $y_L = 2$, at $\Gamma = +\tfrac13$; 20 mS. (e) $200\ \Omega$.

## Hard

### 34.7 A driven line from source to load

> [!hard] Hard · line impedance · generalized reflection coefficient
> A generator with $\tilde V_g = 20\angle0^\circ$ V and internal impedance $Z_g = 10+j30\ \Omega$ drives a lossless line with $Z_0 = 50\ \Omega$ and $v = 2\times10^8$ m/s at $f = 100$ MHz. The line is $\ell = 0.75$ m long and ends in $Z_L = 25\ \Omega$.
> (a) Find $\lambda$ and $\ell/\lambda$.
> (b) Find $\Gamma_L$ and $\Gamma(\ell)$.
> (c) Find the input impedance $Z(\ell)$.
> (d) Find $\tilde I(\ell)$ and $\tilde V(\ell)$.
> (e) Find the forward-wave amplitude $V^+$.
> (f) Find $\tilde V_L$, $\tilde I_L$ and $V(0,t)$.
> (g) Find the average power delivered to the load, check it at the input, and compare it with the power this generator could deliver to a conjugate-matched load.
>
> *Source: Lecture 34, slide 3 (the divider at the input that gives $V^+$), with this site's numbers.*

> [!hint]- Hint
> Work from the load to the input for the impedance ($\Gamma_L\to\Gamma(\ell)\to Z(\ell)$), solve the lumped circuit at the input, then come back with $\tilde V(\ell) = V^+e^{j\beta\ell}(1+\Gamma(\ell))$ and $\tilde V_L = V^+(1+\Gamma_L)$. $Z_g+Z(\ell)$ comes out real.

> [!solution]- Solution
> **(a)** $\lambda = v/f = 2$ m, so $\ell/\lambda = 0.375 = 3/8$, $\beta\ell = 135^\circ$ and $2\beta\ell = 270^\circ$.
>
> **(b)** $\Gamma_L = \dfrac{25-50}{25+50} = -\dfrac13 = \tfrac13\angle180^\circ$. Then $\Gamma(\ell) = \tfrac13\angle(180^\circ-270^\circ) = \tfrac13\angle{-90^\circ} = -j/3$.
>
> **(c)**
> $$
> z(\ell) = \frac{1-j/3}{1+j/3} = \frac{(3-j)^2}{10} = 0.8-j0.6,\qquad Z(\ell) = 40-j30\ \Omega .
> $$
>
> **(d)** $Z_g+Z(\ell) = 50\ \Omega$, so $\tilde I(\ell) = 20/50 = 0.4\angle0^\circ$ A and $\tilde V(\ell) = (40-j30)(0.4) = 16-j12$ V $= 20\angle{-36.9^\circ}$ V.
>
> **(e)** $\tilde V(\ell) = V^+e^{j\beta\ell}(1+\Gamma(\ell))$ with $e^{j135^\circ}(1-j/3) = -0.471+j0.943$:
> $$
> V^+ = \frac{16-j12}{-0.471+j0.943} = -16.97-j8.49\ \text{V} = 18.97\angle{-153.4^\circ}\ \text{V}.
> $$
>
> **(f)** $\tilde V_L = V^+(1+\Gamma_L) = \tfrac23V^+ = -11.31-j5.66$ V $= 12.65\angle{-153.4^\circ}$ V, and $\tilde I_L = \tilde V_L/Z_L = 0.506\angle{-153.4^\circ}$ A. In time, $V(0,t) = 12.65\cos(2\pi\times10^8t-153.4^\circ)$ V.
>
> **(g)** $P_L = \lvert\tilde V_L\rvert^2/2R_L = 160/50 = 3.2$ W. At the input, $\tfrac12\lvert\tilde I(\ell)\rvert^2\,\text{Re}\,Z(\ell) = \tfrac12(0.16)(40) = 3.2$ W ✓. A conjugate match would take $\lvert\tilde V_g\rvert^2/8R_g = 400/80 = 5$ W: this load gets 64 % of it.
>
> **Check:** KVL at the source, $\tilde V(\ell)+Z_g\tilde I(\ell) = 16-j12+(10+j30)(0.4) = 20$ V ✓. $\lvert V^+\rvert = 6\sqrt{10}$ and $\lvert\tilde V_L\rvert = 4\sqrt{10}$: with a real negative $\Gamma_L$ the load is a voltage minimum, $\lvert V^+\rvert(1-\tfrac13)$.
>
> **Answer.** (a) 2 m; 0.375. (b) $\Gamma_L = -\tfrac13$, $\Gamma(\ell) = -j/3$. (c) $40-j30\ \Omega$. (d) $0.4\angle0^\circ$ A; $16-j12$ V. (e) $18.97\angle{-153.4^\circ}$ V. (f) $12.65\angle{-153.4^\circ}$ V; $0.506\angle{-153.4^\circ}$ A; $12.65\cos(2\pi\times10^8t-153.4^\circ)$ V. (g) 3.2 W, against 5 W available.

### 34.8 A series RLC load at three frequencies

> [!hard] Hard · load reflection coefficient · line impedance · Smith chart
> A lossless line with $Z_0 = 50\ \Omega$ and $v = 2\times10^8$ m/s is terminated by a series combination of $R = 50\ \Omega$, $L = 0.5\ \mu$H and $C = 50$ pF.
> (a) Find the load impedance and $\Gamma_L$ at $\omega = 10^8$, $2\times10^8$ and $4\times10^8$ rad/s.
> (b) What fraction of the incident power is reflected at each frequency?
> (c) At $\omega = 4\times10^8$ rad/s, find $\Gamma$, $z$, $Z$ and $y$ at $d = \lambda/8$.
> (d) How long is $\lambda/8$ in metres at that frequency?
> (e) At $\omega = 4\times10^8$ rad/s, find the shortest distance from the load at which the line impedance is purely resistive, and its value there.
>
> *Source: Lecture 34, slide 7 (a series RLC load), re-parameterized: a load that is matched at its resonance, a third frequency, and the line impedance away from the load.*

> [!hint]- Hint
> $Z = R+j(\omega L-1/\omega C)$. One of the three frequencies is the load's resonance. At the other two the reactances are equal and opposite, so the two $\Gamma_L$ are complex conjugates. For (e), turn clockwise until $\Gamma$ is real.

> [!solution]- Solution
> **(a)** $Z = R+j(\omega L-1/\omega C)$, $z = Z/50$, $\Gamma_L = (z-1)/(z+1)$:
>
> | $\omega$ (rad/s) | $\omega L$ | $1/\omega C$ | $Z$ | $z$ | $\Gamma_L$ |
> |---|---|---|---|---|---|
> | $10^8$ | 50 Ω | 200 Ω | $50-j150\ \Omega$ | $1-j3$ | $\dfrac{-j3}{2-j3} = \dfrac{9-j6}{13} = 0.692-j0.462 = 0.832\angle{-33.7^\circ}$ |
> | $2\times10^8$ | 100 Ω | 100 Ω | $50\ \Omega$ | $1$ | $0$ |
> | $4\times10^8$ | 200 Ω | 50 Ω | $50+j150\ \Omega$ | $1+j3$ | $\dfrac{9+j6}{13} = 0.692+j0.462 = 0.832\angle33.7^\circ$ |
>
> The middle one is the resonance, $1/\sqrt{LC} = 2\times10^8$ rad/s, where the load is 50 Ω and matched.
>
> **(b)** $\lvert\Gamma_L\rvert^2 = \dfrac{81+36}{169} = \dfrac{9}{13} = 0.692$ at $10^8$ and at $4\times10^8$ rad/s; zero at resonance.
>
> **(c)** A quarter turn clockwise: $\Gamma(\lambda/8) = -j\,\Gamma_L = \dfrac{6-j9}{13} = 0.462-j0.692 = 0.832\angle{-56.3^\circ}$.
> $$
> z = \frac{1+\Gamma}{1-\Gamma} = \frac{19-j9}{7+j9} = \frac{(19-j9)(7-j9)}{130} = 0.4-j1.8,\qquad Z = 20-j90\ \Omega,
> $$
> $$
> y = \frac{1}{0.4-j1.8} = \frac{0.4+j1.8}{3.4} = 0.118+j0.529 .
> $$
>
> **(d)** $f = \omega/2\pi = 63.7$ MHz, $\lambda = v/f = 2\times10^8\cdot2\pi/(4\times10^8) = \pi = 3.14$ m, so $\lambda/8 = 0.393$ m.
>
> **(e)** Clockwise from $33.7^\circ$ the first real value is at angle $0^\circ$: $720^\circ\,d/\lambda = 33.7^\circ$, $d = 0.0468\lambda = 0.147$ m. There $\Gamma = +0.832$ and
> $$
> z = \frac{1+0.832}{1-0.832} = 10.9,\qquad Z = 545\ \Omega .
> $$
>
> **Check:** (c) by the equivalent tangent form, $z(\lambda/8) = \dfrac{z_L+j}{1+jz_L} = \dfrac{1+j4}{-2+j} = 0.4-j1.8$ ✓. In (a) the two off-resonance loads are conjugates, and so are their reflection coefficients.
>
> **Answer.** (a) $50-j150\ \Omega$, $0.832\angle{-33.7^\circ}$; $50\ \Omega$, $0$; $50+j150\ \Omega$, $0.832\angle33.7^\circ$. (b) $9/13 = 69\,\%$, $0$, $69\,\%$. (c) $\Gamma = 0.832\angle{-56.3^\circ}$, $z = 0.4-j1.8$, $Z = 20-j90\ \Omega$, $y = 0.118+j0.529$. (d) 0.393 m. (e) $d = 0.0468\lambda = 0.147$ m, $Z = 545\ \Omega$.

### Sources for this page
Slides, Lecture 34 (`Lect34-Line termination.pdf`): the definitions of $\Gamma_L$, $\Gamma(d)$, $Z(d)$, $z$ and $y$ and the conversions (all problems), the divider that gives $V^+$ on slide 3 (34.7), the series RLC example of slide 7 with new values (34.8), the five steps of slide 10 (34.5, 34.6); the rotation directions as on the Lecture 31 summary slide. Past exams, re-parameterized: SP18 Exam 3 #1(vi) (34.2), the only item on this lecture in the papers on hand; no past paper in the course folder has a Smith-chart question, so no hard problem here is modelled on one. The rest is original. Every number is checked by `practice/checks/L34.py` and re-solved independently in `practice/review/R34.py` (lumped-ladder lines with $\Gamma$ taken from the total $V$ and $I$, the time-domain line simulator for the resistive cases, and a 2×2 boundary-condition solve for the driven line).

*Previous: [[practice/33-half-and-quarter-wave-transformers|Lecture 33 practice]] · next: [[practice/35-smith-chart-examples|Lecture 35 practice]] · [[practice/index|all practice]]*
