---
title: "Practice — Lecture 37: Average power and quarter-wave matching"
description: "8 practice problems (4 easy, 2 medium, 2 hard) on power and matching on a lossless line: power fractions from the VSWR, quarter-wave sections for resistive loads, true-or-false on the three segments of a matched line, forward, reflected and load power, both quarter-wave designs for a capacitive load, the segment circles of a small load, the match away from its design frequency, and what matching does to the delivered power and the line voltages; hints on the medium and hard ones, a worked solution for each."
tags: [practice, transmission-lines]
lecture: 37
---

*Practice for [[4-transmission-lines/37-average-power-and-quarter-wave-matching|Lecture 37]] · concepts: [[concepts/impedance-matching]] · [[concepts/quarter-wave-transformer]] · [[concepts/vswr]] · all practice: [[practice/index|hub]] · by difficulty: [[practice/easy|easy]] · [[practice/medium|medium]] · [[practice/hard|hard]] · [[practice/topics|by topic]]*

*After Midterm 3 (November 16), which stopped at multi-line circuits: final-exam material.*

Work each problem on paper first. Open the **hint** only when stuck, and the **solution** only after you have an answer you would hand in. Every answer here has been checked numerically.

The page runs on three results:
- **Power:** $\langle P\rangle = \dfrac{\lvert V^+\rvert^2}{2Z_0}\big(1-\lvert\Gamma_L\rvert^2\big)$ everywhere on a lossless line; $\lvert\Gamma_L\rvert^2$ is the fraction reflected.
- **Quarter wave:** a $\lambda/4$ section of $Z_q$ turns a real $Z_2$ into $Z_q^2/Z_2$; it matches when $Z_q = \sqrt{Z_0Z_2}$.
- **Where $Z_2$ is real:** at a resistive load; otherwise at $d_{\max} = \theta\lambda/4\pi$ ($Z_2 = Z_0S$) and $d_{\min} = d_{\max}\pm\lambda/4$ ($Z_2 = Z_0/S$), with $S$ the VSWR.

## Easy

### 37.1 From VSWR to power

> [!easy] Easy · power reflection · VSWR
> For a VSWR of (a) 1.5, (b) 2, (c) 3, (d) 5.83, (e) ∞, find $\lvert\Gamma_L\rvert$, the fraction of the incident power reflected, and the fraction delivered to the load.
>
> *Source: original.*

> [!solution]- Solution
> $\lvert\Gamma\rvert = (S-1)/(S+1)$; reflected $\lvert\Gamma\rvert^2$; delivered $1-\lvert\Gamma\rvert^2$.
>
> | VSWR | $\lvert\Gamma_L\rvert$ | reflected | delivered |
> |---|---|---|---|
> | 1.5 | 0.2 | 4% | 96% |
> | 2 | 1/3 | 11.1% | 88.9% |
> | 3 | 0.5 | 25% | 75% |
> | 5.83 | 0.707 | 50% | 50% |
> | ∞ | 1 | 100% | 0 |
>
> **Check:** a VSWR of 2, which looks bad on a standing-wave plot, still delivers almost 89% of the power; half the power is lost only at a VSWR of $3+2\sqrt2 = 5.83$.
>
> **Answer.** As in the table.

### 37.2 Quarter-wave sections for resistive loads

> [!easy] Easy · quarter-wave matching · impedance matching
> A 50 Ω line is to be matched with a quarter-wave section placed right at the load. Find $Z_q$ for (a) 200 Ω, (b) 12.5 Ω, (c) 75 Ω. (d) At 2.5 GHz, with waves travelling at $2\times10^8$ m/s in the section, how long is it?
>
> *Source: original.*

> [!solution]- Solution
> A resistive load can be matched at $d_q = 0$ with $Z_q = \sqrt{Z_0Z_L}$.
>
> (a) $\sqrt{50\cdot200} = 100\ \Omega$. (b) $\sqrt{50\cdot12.5} = 25\ \Omega$. (c) $\sqrt{50\cdot75} = 61.2\ \Omega$.
>
> **Check** (a): $Z_q^2/Z_L = 10^4/200 = 50\ \Omega$.
>
> (d) $\lambda = v/f = 2\times10^8/2.5\times10^9 = 8$ cm in the section, so the section is 2 cm long.
>
> **Answer.** (a) 100 Ω; (b) 25 Ω; (c) 61.2 Ω; (d) 2 cm.

### 37.3 The matched line, true or false

> [!easy] Easy · quarter-wave matching · true or false
> A load is matched to a $Z_0$ line with a quarter-wave section placed at a distance $d_q$ from it (segment 1 from the generator to the section, segment 2 the section, segment 3 from the section to the load). True or false?
> (a) $\lvert\Gamma\rvert$ in segment 2 equals $\lvert\Gamma_L\rvert$.
> (b) The impedance looking into segment 2 from segment 1 is $Z_0$.
> (c) A section placed at a voltage maximum of segment 3 has $Z_q\gt Z_0$.
> (d) The section is a quarter wavelength measured in its own medium.
> (e) Moving the same section $\lambda/4$ farther from the load keeps the match.
>
> *Source: original (in the spirit of the deck's challenge question).*

> [!solution]- Solution
> (a) **False.** Segment 2 has its own $Z_q$ and its own circle. For $z_L = 4$ matched at the nearest minimum (Lecture 37, slides 13–14), $\lvert\Gamma\rvert$ is 0.6 in segment 3 and $1/3$ in segment 2.
>
> (b) **True.** That is the match: $Z_1 = Z_q^2/Z_2 = Z_0$.
>
> (c) **True.** At a maximum $Z_2 = Z_0S\gt Z_0$, so $Z_q = Z_0\sqrt S\gt Z_0$. At a minimum it is the other way round.
>
> (d) **True.** The phase turned in the section depends on the wavelength there.
>
> (e) **False.** $\lambda/4$ farther out is a minimum where the maximum was: $Z_2$ becomes $Z_0/S$ and the same section gives $Z_q^2/(Z_0/S) = Z_0S^2$. For $Z_L = 50+j50\ \Omega$ that is 343 Ω instead of 50 Ω. Moving it by $\lambda/2$ would be fine.
>
> **Answer.** F, T, T, T, F.

### 37.4 One watt forward

> [!easy] Easy · average power on a line · power reflection
> On a 50 Ω line the forward wave has $\lvert V^+\rvert = 10$ V and the load is 150 Ω. Find the forward power, the reflected power and the power absorbed by the load. Check with the load voltage and current.
>
> *Source: original.*

> [!solution]- Solution
> **Forward:** $\lvert V^+\rvert^2/2Z_0 = 100/100 = 1$ W.
>
> **Reflection:** $\Gamma_L = (150-50)/(150+50) = 0.5$, so $\lvert\Gamma_L\rvert^2 = 0.25$: 0.25 W reflected, $1-0.25 = 0.75$ W absorbed.
>
> **Check:** $\tilde V_L = V^+(1+\Gamma_L) = 15$ V and $\tilde I_L = (V^+/Z_0)(1-\Gamma_L) = 0.1$ A (taking $V^+$ real), $\tfrac12(15)(0.1) = 0.75$ W. The load is at a voltage maximum (15 V); the minimum, 5 V, is $\lambda/4$ away.
>
> **Answer.** 1 W forward, 0.25 W reflected, 0.75 W to the load.

## Medium

### 37.5 Both choices for a capacitive load

> [!medium] Medium · quarter-wave matching · Smith chart
> Design a quarter-wave match for $Z_L = 25-j25\ \Omega$ on a 50 Ω line: find $\Gamma_L$, the VSWR, both possible positions $d_q$ and the $Z_q$ for each. Which position is closer to the load?
>
> *Source: original (Lecture 37's slide 10, other numbers).*

> [!hint]- Hint
> $\theta$ comes out negative; add $360^\circ$ before using $d_{\max} = \theta\lambda/4\pi$. Or turn $z_L$ clockwise on the chart and see which half of the real axis you reach first.

> [!solution]- Solution
> $z_L = 0.5-j0.5$, $\Gamma_L = -0.2-j0.4 = 0.447\angle{-116.6^\circ}$, VSWR $= 1.447/0.553 = 2.62$.
>
> $\theta = 243.4^\circ$ (in $[0^\circ, 360^\circ)$), so $d_{\max} = 243.4/720\,\lambda = 0.338\lambda$ and $d_{\min} = d_{\max}-0.25\lambda = 0.088\lambda$. The **minimum comes first**: a capacitive load turns clockwise into the left half of the axis before the right.
>
> - **At the minimum** ($d_q = 0.088\lambda$): $Z_2 = 50/2.62 = 19.1\ \Omega$, $Z_q = \sqrt{50\cdot19.1} = 30.9\ \Omega$.
> - **At the maximum** ($d_q = 0.338\lambda$): $Z_2 = 50\cdot2.62 = 130.9\ \Omega$, $Z_q = \sqrt{50\cdot130.9} = 80.9\ \Omega$.
>
> **Check:** $30.9\times80.9 = 2500 = Z_0^2$. Cascading load, $0.088\lambda$ of 50 Ω and $\lambda/4$ of 30.9 Ω gives exactly 50 Ω at the input; so does the other design.
>
> **Answer.** VSWR 2.62; $Z_q = 30.9\ \Omega$ at $0.088\lambda$ (closer) or $80.9\ \Omega$ at $0.338\lambda$.

### 37.6 Three circles for a small load

> [!medium] Medium · quarter-wave matching · VSWR
> A 12.5 Ω load is on a 50 Ω line. (a) Where are the voltage maximum and minimum nearest the load? (b) Design a quarter-wave match placed at the nearest voltage **maximum**: $d_q$, $Z_q$, and the VSWR in each of the three segments. (c) Compare with the match placed right at the load.
>
> *Source: original (Lecture 37's slides 13–14, the other way round).*

> [!hint]- Hint
> In segment 2 normalize by $Z_q$, not by $Z_0$.

> [!solution]- Solution
> **(a)** $\Gamma_L = (0.25-1)/(0.25+1) = -0.6$: a minimum at the load ($z = 0.25$), and the nearest maximum at $\lambda/4$, where $z = 1/0.25 = 4$, $Z = 200\ \Omega$.
>
> **(b)** $d_q = \lambda/4$, $Z_q = \sqrt{50\cdot200} = 100\ \Omega$.
> - Segment 3 (50 Ω): from 0.25 to 4, VSWR 4.
> - Segment 2 ($Z_q = 100\ \Omega$): its load is 200 Ω, normalized $200/100 = 2$; a half turn later $0.5$, i.e. $50\ \Omega$. VSWR 2.
> - Segment 1: $z = 1$, VSWR 1.
>
> **(c)** At the load: $Z_q = \sqrt{50\cdot12.5} = 25\ \Omega$; its load normalized to 25 Ω is 0.5, VSWR 2 in the section, and no segment 3 at all. Both work; the second is shorter, the first uses a 100 Ω section.
>
> **Answer.** (a) minimum at the load, maximum at $\lambda/4$; (b) $d_q = \lambda/4$, $Z_q = 100\ \Omega$, VSWR 4, 2, 1; (c) $Z_q = 25\ \Omega$ at $d_q = 0$.

## Hard

### 37.7 Away from the design frequency

> [!hard] Hard · quarter-wave matching · impedance matching
> A 100 Ω load is matched to a 50 Ω line with a 70.7 Ω section that is a quarter wavelength long at $f_0 = 1$ GHz. At $f = 1.2$ GHz (same speed of propagation), find the impedance seen by the 50 Ω line, the VSWR on it and the fraction of the power reflected. Compare with no matching section at all. What happens at 0.8 GHz?
>
> *Source: original (the "cons" of the deck's summary, slide 16).*

> [!hint]- Hint
> The section's electrical length scales with frequency: at 1.2 GHz it is $0.25\times1.2 = 0.3$ wavelengths. Use the tangent form with $Z_q$ as the line impedance.

> [!solution]- Solution
> **Length:** $0.3\lambda$, $\beta\ell = 108^\circ$, $\tan108^\circ = -3.078$.
>
> **Input of the section** (line impedance $Z_q = 70.71\ \Omega$, load 100 Ω):
> $$
> Z_{in} = Z_q\,\frac{Z_L+jZ_q\tan\beta\ell}{Z_q+jZ_L\tan\beta\ell} = 70.71\,\frac{100-j217.6}{70.71-j307.8} = 52.5+j10.9\ \Omega .
> $$
>
> **On the 50 Ω line:** $\Gamma = \dfrac{Z_{in}-50}{Z_{in}+50} = 0.109\angle71.0^\circ$, VSWR $= 1.109/0.891 = 1.24$, reflected $0.109^2 = 1.2\%$.
>
> **Without the section:** $\Gamma = 1/3$, 11.1% reflected. A 20% frequency error leaves a tenth of the original mismatch loss.
>
> **At 0.8 GHz** the section is $0.2\lambda$; $Z_{in} = 52.5-j10.9\ \Omega$, the conjugate, with the same $\lvert\Gamma\rvert = 0.109$. The mismatch grows symmetrically on both sides of $f_0$.
>
> **Answer.** $Z_{in} = 52.5+j10.9\ \Omega$, VSWR 1.24, 1.2% reflected (11.1% without the section); at 0.8 GHz the conjugate, same numbers.

### 37.8 What matching buys

> [!hard] Hard · quarter-wave matching · average power on a line
> A source $V_g = 10\angle0^\circ$ V with $Z_g = 50\ \Omega$ drives a 50 Ω line ending in $Z_L = 30+j60\ \Omega$ (Lecture 37's slide 10 load). (a) How much power reaches the load without matching, whatever the line length? (b) With the 105.4 Ω quarter-wave section at $d_{\max} = 0.099\lambda$, how much? (c) In the matched case, find the forward-wave amplitude and the largest and smallest voltage amplitudes in segment 3 (between the section and the load) and in the section itself.
>
> *Source: original.*

> [!hint]- Hint
> With $Z_g = Z_0$ the generator launches $\lvert V^+\rvert = V_g/2$ into the first 50 Ω segment, whatever is beyond. In the matched case the same power flows through every segment; on each segment $\langle P\rangle = \lvert V^+\rvert^2(1-\lvert\Gamma\rvert^2)/2Z$ with that segment's $Z$ and $\Gamma$.

> [!solution]- Solution
> **(a)** $\lvert V^+\rvert = 5$ V, forward power $25/100 = 0.25$ W. $\Gamma_L = 0.2+j0.6$, $\lvert\Gamma_L\rvert^2 = 0.4$: the load gets $0.25(1-0.4) = 0.15$ W, and the line length does not matter (the reflected wave is absorbed by the matched source).
>
> **(b)** Matched: no reflection in segment 1, so all 0.25 W reaches the load (the line is lossless).
>
> **(c)** **Segment 3** (50 Ω, $\lvert\Gamma\rvert = 0.632$): $0.25 = \lvert V_3^+\rvert^2(1-0.4)/100$ gives $\lvert V_3^+\rvert = 6.45$ V. The segment runs only from the load to $d_{\max} = 0.099\lambda$, so it holds the maximum, $6.45(1.632) = 10.54$ V at the section (where $Z_2 = 222\ \Omega$; check $\sqrt{2(0.25)(222)} = 10.54$ V), but not the pattern's minimum, $6.45(0.368) = 2.37$ V, which would fall at $0.349\lambda$, beyond the section. The smallest amplitude on the segment is at the load: $\lvert V_L\rvert = 6.45\lvert1+\Gamma_L\rvert = 6.45\lvert1.2+j0.6\rvert = 8.66$ V.
> **Segment 2** ($Z_q = 105.4\ \Omega$; its load $222/105.4 = 2.107$, $\lvert\Gamma\rvert = 0.356$): $\lvert V_2^+\rvert = 7.77$ V, $V_{\max} = 10.54$ V at its load end and $V_{\min} = 5.00$ V at its input end, where $Z = 50\ \Omega$ and the voltage is the 5 V of segment 1.
>
> **Check:** the voltage near the load exceeds the source's 10 V: a matching network stores reactive energy in its standing waves, and a quarter-wave section steps the voltage up by $\sqrt{Z_2/Z_0} = 2.107$ at the same power.
>
> **Answer.** (a) 0.15 W; (b) 0.25 W; (c) segment 3: $\lvert V^+\rvert = 6.45$ V, largest 10.54 V (at the section), smallest 8.66 V (at the load); section: 10.54 V and 5.00 V.

### Sources for this page
Problems written for this site on the pattern of the Lecture 37 deck (`Lect37-QuarterWave_Matching.pdf`) and the course notes for Lecture 37. Author's checks: `tools/practice/checks/L37.py`; independent re-solution: `tools/practice/review/R37.py`.

*Previous: [[practice/36-vswr|Lecture 36 practice]] · [[practice/index|all practice]]*
