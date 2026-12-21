---
title: "Three voltmeters on a square circuit in a changing flux"
description: "Worked variant (seed 8336) of the PrairieLearn question `voltmeters-changing-flux`: flux, emf and current in a resistor square, then what three voltmeters on the same two corners read, and what changes when the flux is confined to a solenoid."
tags: [prairielearn, worked-variant, magnetostatics]
aliases: ["voltmeters-changing-flux"]
---

This is the PrairieLearn question `magnetostatics/voltmeters-changing-flux`. It is in **Practice 6 · Exam-style problems, Lectures 11–19** (Faraday's law), in the Faraday pool of **Practice Exam 1 · Practice exam, Lectures 11–19**, in the Lectures 11–20 block of **Practice 9 · Final review**, and in the "Lectures 11–20" pool of **Practice Exam 3 · Final practice exam**. It draws on [[2-magnetostatics/14-faradays-law-and-induced-emf|Lecture 14]]: the flux rule ([[2-magnetostatics/14-faradays-law-and-induced-emf#1-the-law-and-the-flux-it-is-about|§1]]), Lenz ([[2-magnetostatics/14-faradays-law-and-induced-emf#2-moving-loops-the-emf-and-lenz|§2]]) and the voltmeter paradox ([[2-magnetostatics/14-faradays-law-and-induced-emf#5-when-voltage-stops-being-a-number-the-voltmeter-paradox|§5]]). This page solves one variant (seed 8336). The variants on [pl.vops.ch](https://pl.vops.ch) change the square's size, which sides carry resistors, the field's rate (and so the sense of the current), the corners the meters sit on, and which half of the square holds the solenoid in part (f).

## The variant (seed 8336)

A square circuit ABCD of side $s = 30\ \mathrm{cm}$ lies in the plane $z = 0$, with corners A $= (0, 0)$, B $= (s, 0)$, C $= (s, s)$ and D $= (0, s)$; $x$ points to the right and $y$ up the page, so $\hat{z}$ points out of the page. The circuit contains $R_1 = 6\ \Omega$ on side AB, $R_2 = 5\ \Omega$ on side CD and $R_3 = 12\ \Omega$ on side DA. Side BC is a plain wire. All other wiring is ideal (perfectly conducting), and the magnetic field of the circuit's own current is negligible. A spatially uniform magnetic field

$$
\mathbf{B}(t) = \left(0.6 - 5\,t\right)\hat{z}\ \ \mathrm{T}\qquad(t\ \text{in seconds})
$$

fills the whole plane, inside the circuit and around it.

Three ideal voltmeters (infinite internal resistance, so they draw no current) each have their $+$ (red) lead on corner B and their $-$ (black) lead on corner D. Their leads (dashed in the figure) are routed as follows:

- $V_1$: alongside sides BC and CD, around the outside of corner C;
- $V_2$: alongside sides BA and AD, around the outside of corner A;
- $V_3$: straight across the square along the diagonal BD, with the meter at the centre.

The leads of $V_1$ and $V_2$ run as close to the circuit as possible, so the area between them and the sides they follow is negligible. A voltmeter displays the voltage of its own path: $\int\mathbf{E}\cdot d\mathbf{l}$ from its $+$ lead to its $-$ lead, taken along its leads and through the meter. Use the reference circulation A$\to$B$\to$C$\to$D$\to$A (counterclockwise seen from $+z$), so that $d\mathbf{S} = \hat{z}\,dS$ on the square.

<figure class="ece-fig">
<svg viewBox="0 0 400 296" width="400" style="max-width:100%;height:auto" role="img" aria-label="Square circuit ABCD with its resistors and the routes of the three voltmeter leads"><g fill="none" stroke="currentColor" stroke-width="2"><path d="M120 220L176 220L180 227L188 213L196 227L204 213L212 227L220 213L224 220L280 220"/><path d="M280 220L280 60"/><path d="M280 60L224 60L220 53L212 67L204 53L196 67L188 53L180 67L176 60L120 60"/><path d="M120 60L120 116L113 120L127 128L113 136L127 144L113 152L127 160L120 164L120 220"/></g><g fill="none" stroke="currentColor" stroke-width="1.3" stroke-dasharray="5 3"><path d="M280 220L296 220L296 56M284 44L120 44L120 60"/><path d="M280 220L280 236L116 236M104 224L104 60L120 60"/><path d="M280 220L209 149M191 131L120 60"/></g><g fill="none" stroke="currentColor" stroke-width="1.3"><circle cx="296" cy="44" r="12"/><circle cx="104" cy="236" r="12"/><circle cx="200" cy="140" r="12"/></g><g fill="currentColor" font-size="12" text-anchor="middle" font-family="sans-serif"><text x="296" y="48">V1</text><text x="104" y="240">V2</text><text x="200" y="144">V3</text><text x="266" y="78">C</text><text x="134" y="210">A</text><text x="294" y="238">B</text><text x="307" y="251" font-size="15">+</text><text x="106" y="50">D</text><text x="93" y="37" font-size="15">−</text><text x="200" y="202">R1</text><text x="200" y="86">R2</text><text x="142" y="144">R3</text><text x="200" y="290">R1 = 6 Ω,  R2 = 5 Ω,  R3 = 12 Ω</text></g></svg>
<figcaption>The variant's circuit as the question draws it: $R_1$ on AB, $R_2$ on CD, $R_3$ on DA, BC a plain wire. All three meters have $+$ on B and $-$ on D. $V_1$'s leads go round corner C, $V_2$'s round corner A, $V_3$'s along the diagonal.</figcaption>
</figure>

**(a)** The magnetic flux through the circuit at $t = 0.1\ \mathrm{s}$ (with $d\mathbf{S} = \hat{z}\,dS$): $\Psi =$ ? $\mathrm{mWb}$

**(b)** The emf around the circuit in the reference direction A$\to$B$\to$C$\to$D (signed): $\mathcal{E} =$ ? $\mathrm{mV}$

**(c)** The current in the circuit, counted positive when it flows A$\to$B$\to$C$\to$D: $I =$ ? $\mathrm{mA}$

**(d)** The three readings, with the signs defined above ($+$ lead on B, $-$ lead on D): $V_1$, $V_2$, $V_3$, each in $\mathrm{mV}$.

**(e)** $V_1$ and $V_2$ touch the same two corners, yet they read different values. Why?

- Together, the two meters' leads form a closed loop around the changing flux (the square itself). Since $\oint\mathbf{E}\cdot d\mathbf{l} = -d\Psi/dt \neq 0$ around that loop, $\int\mathbf{E}\cdot d\mathbf{l}$ from B to D depends on the path, and $V_1 - V_2$ equals the emf of the loop.
- The meters draw different currents from the circuit, so they load it differently.
- The resistors along $V_1$'s route carry a different current from those along $V_2$'s route.
- The changing field induces an $\mathbf{E}$ along the ideal wires, and it adds to one reading but not to the other.
- One of the two meters is effectively connected with reversed polarity.

**(f)** Now replace the uniform field by a long, thin solenoid, perpendicular to the plane, that pierces the square inside triangle BAD; there is no magnetic field anywhere else in the plane. Its flux changes at exactly the rate the flux through the square changed before, so the circuit's emf and current are unchanged, and the meters and their leads stay where they are. What does $V_3$ read now?

- $V_3 = V_1 = 97.83\ \mathrm{mV}$
- unchanged, $V_3 = \tfrac12(V_1 + V_2) = -127.2\ \mathrm{mV}$, because the total $d\Psi/dt$ through the square is the same
- $V_3 = 0$: no changing field reaches the leads, so the meter reads nothing
- $V_3 = V_2 = -352.2\ \mathrm{mV}$

Try it yourself before reading on: (a)–(c) take a minute, and (d) is the point of the question.

## The plan

> [!recipe] Route
> 1. **Flux:** the field is uniform, so $\Psi = B_z(t)\,s^2$ at the time asked.
> 2. **Emf:** $\mathcal{E} = -d\Psi/dt = -s^2\,dB_z/dt$. It depends on the *rate*, not on $B_z$ itself. Its sign is measured against the reference direction.
> 3. **Current:** the meters draw nothing, so it is one loop: $I = \mathcal{E}/(R_1 + R_2 + R_3)$.
> 4. **Each reading:** close the meter's path with a branch of the circuit between the same corners and apply Faraday's law to that closed loop. If the loop has no area, the reading is the sum of the $IR$ drops along the branch. If it has area, add that loop's emf.
> 5. **Check:** $V_1 - V_2 = \mathcal{E}$, and $V_3$ lies halfway because the diagonal cuts the flux in half.

## Solution

### (a) The flux at t = 0.1 s

The field is the same everywhere on the square and points along $\hat z$, the same direction as $d\mathbf{S}$. So the flux is just field times area:

$$
B_z(0.1\ \mathrm{s}) = 0.6 - 5\times0.1 = 0.1\ \mathrm{T},\qquad \Psi = B_z s^2 = (0.1\ \mathrm{T})(0.30\ \mathrm{m})^2 = 9\times10^{-3}\ \mathrm{Wb}.
$$

**$\Psi = 9\ \mathrm{mWb}$.**

### (b) The emf

The emf comes from the rate of change of the flux. $dB_z/dt = -5$ T/s for all $t$, so

$$
\mathcal{E} = -\frac{d\Psi}{dt} = -s^2\frac{dB_z}{dt} = -(0.09\ \mathrm{m^2})(-5\ \mathrm{T/s}) = +0.45\ \mathrm{V}.
$$

The sign is positive: the emf pushes charge in the reference direction A$\to$B$\to$C$\to$D, counterclockwise seen from $+z$. Lenz agrees: the $+\hat z$ flux is falling, so the induced current makes its own $+\hat z$ field inside the loop, and that takes a counterclockwise current. The emf does not depend on $t$, and the 9 mWb of part (a) plays no role here.

**$\mathcal{E} = +450\ \mathrm{mV}$.**

### (c) The current

The meters are ideal, so no current leaves the square: it is a single loop with all three resistors in series. KVL around the loop reads "emf = sum of the $IR$ drops":

$$
I = \frac{\mathcal{E}}{R_1 + R_2 + R_3} = \frac{450\ \mathrm{mV}}{(6 + 5 + 12)\ \Omega} = \frac{450}{23}\ \mathrm{mA} = 19.57\ \mathrm{mA}.
$$

It is positive, so the current flows A$\to$B$\to$C$\to$D: rightward through $R_1$, up the plain wire BC, leftward through $R_2$, down through $R_3$.

**$I = 19.57\ \mathrm{mA}$.**

### (d) The three readings

Two facts do all the work.

- Along an ideal wire or an ideal lead, $\mathbf{E} = 0$ inside the conductor, so $\int\mathbf{E}\cdot d\mathbf{l} = 0$.
- Across a resistor, $\int\mathbf{E}\cdot d\mathbf{l} = +IR$ if you walk in the direction of the current and $-IR$ if you walk against it.

A reading is $\int\mathbf{E}\cdot d\mathbf{l}$ from B to D along the meter's own path. That path alone is not closed, so Faraday's law says nothing about it. Close it with a branch of the circuit from D back to B, and apply Faraday's law to the loop you have made.

**$V_1$.** Its leads hug BC and CD. Walk out along the leads from B to D, then back along the circuit D$\to$C$\to$B. This loop encloses no area, so $\oint\mathbf{E}\cdot d\mathbf{l} = 0$:

$$
V_1 + \int_{D\to C\to B}\mathbf{E}\cdot d\mathbf{l} = 0\quad\Longrightarrow\quad V_1 = \int_{B\to C\to D}\mathbf{E}\cdot d\mathbf{l}.
$$

So $V_1$ is the drop along the circuit from B through C to D. That route follows the current: BC is a plain wire (0), and D is reached through $R_2$ in the direction of the current ($+IR_2$):

$$
V_1 = 0 + IR_2 = (19.57\ \mathrm{mA})(5\ \Omega) = 97.83\ \mathrm{mV}.
$$

**$V_2$.** The same argument with the other branch: $V_2 = \int_{B\to A\to D}\mathbf{E}\cdot d\mathbf{l}$ along the circuit. This route runs *against* the current in both resistors: B$\to$A through $R_1$ (the current goes A$\to$B) and A$\to$D through $R_3$ (the current goes D$\to$A). Each contributes $-IR$:

$$
V_2 = -IR_1 - IR_3 = -(19.57\ \mathrm{mA})(6 + 12)\ \Omega = -352.2\ \mathrm{mV}.
$$

Check: $V_1 - V_2 = 97.83 + 352.17 = 450\ \mathrm{mV} = \mathcal{E}$. The two sets of leads together go all the way round the square, so they must differ by its emf.

**$V_3$.** Close the diagonal with the branch through C. Walk B$\to$C$\to$D along the circuit, then D$\to$B along the diagonal (backwards through $V_3$'s path). This triangle BCD is traversed counterclockwise seen from $+z$, so its $d\mathbf{S}$ is $+\hat z$, and it has area $s^2/2$. Its emf is half the square's:

$$
\oint_{BCDB}\mathbf{E}\cdot d\mathbf{l} = -\frac{dB_z}{dt}\,\frac{s^2}{2} = \frac{\mathcal{E}}{2} = 225\ \mathrm{mV}.
$$

Going round, the circuit part B$\to$C$\to$D contributes $V_1$ (we just found that it equals the drop along that branch), and the diagonal walked from D to B contributes $-V_3$:

$$
V_1 - V_3 = \frac{\mathcal{E}}{2}\quad\Longrightarrow\quad V_3 = 97.83 - 225 = -127.2\ \mathrm{mV}.
$$

The same with triangle BDA gives $V_3 - V_2 = \mathcal{E}/2$, so $V_3 = -352.17 + 225 = -127.2$ mV again. Both together say $V_3 = \tfrac12(V_1 + V_2)$: the diagonal splits the changing flux in half.

**$V_1 = 97.83\ \mathrm{mV}$, $V_2 = -352.2\ \mathrm{mV}$, $V_3 = -127.2\ \mathrm{mV}$.**

### (e) Why V1 and V2 differ

The correct choice is the first: **the two meters' leads form a closed loop around the changing flux.** Walk out along $V_1$'s leads (B$\to$C$\to$D) and back along $V_2$'s (D$\to$A$\to$B): that is the square, counterclockwise. Around it $\oint\mathbf{E}\cdot d\mathbf{l} = V_1 - V_2 = \mathcal{E} \neq 0$. With $\partial\mathbf{B}/\partial t \neq 0$ the field $\mathbf{E}$ has a curl, so there is no single "voltage between B and D". Each meter reports the voltage of its own path.

The other choices are wrong:

- *Different loading:* ideal meters draw no current at all. The readings would differ even with no circuit current.
- *Different currents in the resistors:* there is one loop, so every resistor carries the same $I$. The two routes contain different resistors and enclose different flux.
- *Induced $\mathbf{E}$ along the ideal wires:* inside a perfect conductor the total $\mathbf{E}$ is zero. Surface charge on the wires cancels the induced field there, so wires and leads add nothing to either reading.
- *Reversed polarity:* both meters have $+$ on B. A reversed meter would show the opposite sign, not a difference equal to the emf.

### (f) The flux confined to a solenoid

The rule from (d) still holds: two readings differ by the emf of the loop formed by their two paths, and that emf is $-d/dt$ of the flux *that loop encloses*.

The solenoid pierces triangle BAD, the half next to $V_2$'s leads. Now look at the loop formed by $V_3$'s diagonal and $V_1$'s leads: it is triangle BCD, and it encloses no changing flux. So those two readings are equal:

$$
V_3 = V_1 = 97.83\ \mathrm{mV}.
$$

The loop formed by the diagonal and $V_2$'s leads (triangle BAD) now holds the whole solenoid, so $V_3 - V_2 = \mathcal{E} = 450$ mV, which agrees: $97.83 - (-352.17) = 450$. Nothing else changes. The circuit still links the same $d\Psi/dt$, so $\mathcal{E}$, $I$, $V_1$ and $V_2$ keep their values.

The other choices are wrong:

- *Unchanged:* the emf and current are unchanged, but $V_3$ depends on where the changing flux sits relative to its own leads. The halves no longer share it equally.
- *$V_3 = 0$:* the induced $\mathbf{E}$ reaches far outside the solenoid, and $V_3$ still sees the $IR$ drops of the circuit.
- *$V_3 = V_2$:* the loop formed by $V_3$'s and $V_2$'s leads encloses the whole solenoid, so those two differ by the full emf.

**$V_3 = V_1 = 97.83\ \mathrm{mV}$.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\Psi$ at $t = 0.1$ s | $9\ \mathrm{mWb}$ |
| (b) | $\mathcal{E}$ (A$\to$B$\to$C$\to$D) | $450\ \mathrm{mV}$ |
| (c) | $I$ (positive A$\to$B$\to$C$\to$D) | $19.57\ \mathrm{mA}$ |
| (d) | $V_1$ | $97.83\ \mathrm{mV}$ |
| (d) | $V_2$ | $-352.2\ \mathrm{mV}$ |
| (d) | $V_3$ | $-127.2\ \mathrm{mV}$ |
| (e) | why $V_1 \neq V_2$ | the leads form a closed loop around changing flux |
| (f) | $V_3$ with the solenoid in triangle BAD | $V_3 = V_1 = 97.83\ \mathrm{mV}$ |

## Traps

> [!trap] What this question is built to catch
> - **Using $B_z(t)$ in place of $dB_z/dt$.** The flux at 0.1 s is 9 mWb, but the emf is $-s^2\,dB_z/dt = 450$ mV at every time.
> - **Losing the sign of the emf.** Measure it against the stated reference direction. Here $dB_z/dt \lt 0$, so $\mathcal{E} \gt 0$ and the current runs A$\to$B$\to$C$\to$D. Check with Lenz.
> - **Adding every $IR$ with a plus sign.** On $V_2$'s route (B$\to$A$\to$D) you walk against the current, so each resistor gives $-IR$.
> - **Treating "the voltage between B and D" as one number.** It is not: each meter reads its own path, and two paths differ by the emf of the loop between them.
> - **Guessing $V_3 = 0$ or $V_3 = \tfrac12(V_1 + V_2)$ without a reason.** The halfway value holds only for the uniform field. With the solenoid, $V_3$ equals the reading whose loop with the diagonal encloses no flux.

## How the variants differ

`server.py` draws:

- the side $s$ (10 to 40 cm);
- which sides are plain wires: one side, or two opposite sides; the others get distinct resistances from 2 to 20 Ω, named $R_1, R_2, R_3$ in the order AB, BC, CD, DA;
- the corner X for the $+$ leads (any of A to D), with the $-$ leads on the opposite corner. $V_1$'s leads always go round the corner after X counterclockwise, $V_2$'s round the corner after X clockwise;
- $B_z = B_0 + \beta t$ with $B_0$ from $\pm0.4$ to $\pm1.2$ T and $\beta$ from $-5$ to $+5$ T/s (never 0), and the time $t_1$ for part (a);
- for (f), whether the solenoid sits in $V_1$'s half or $V_2$'s half.

What changes in the method:

- **$\beta \gt 0$** makes $\mathcal{E}$ and $I$ negative: the current runs clockwise, A$\to$D$\to$C$\to$B. Keep the signs in the formulas and they take care of it: $V_1 = +I(\text{resistance on }V_1\text{'s route})$ and $V_2 = -I(\text{resistance on }V_2\text{'s route})$, with $I$ signed.
- **A plain wire on a meter's route** contributes 0. The generator always leaves at least one resistor on each route and makes the two route resistances unequal, so $V_1$ and $V_2$ never have the same size.
- **A negative $B_z(t_1)$** makes $\Psi$ negative in (a). It does not affect (b) to (f).
- **(f) in $V_1$'s half:** then the diagonal and $V_2$'s leads enclose no flux, and $V_3 = V_2$.

## Related

- [[2-magnetostatics/14-faradays-law-and-induced-emf#5-when-voltage-stops-being-a-number-the-voltmeter-paradox|Lecture 14 §5: the voltmeter paradox]] and [[2-magnetostatics/14-faradays-law-and-induced-emf#1-the-law-and-the-flux-it-is-about|§1: the flux rule]]
- [[concepts/electromotive-force|Electromotive force and path-dependent voltage]] · [[concepts/motional-emf|Motional emf and the voltmeter paradox]] · [[concepts/faradays-law|Faraday's law]]
- [[practice/14-faradays-law-and-induced-emf#1410-voltmeters-around-a-ramping-solenoid|Practice 14.10: voltmeters around a ramping solenoid]] (the flux confined to a solenoid, as in (f))
- [[problems/sliding-bar-and-the-voltmeter-readings|Worked problem: the sliding bar, and what a voltmeter reads]]
- [[exams/exam-2#problem-types-and-traps|Exam 2: problem types and traps]] (type 6) · [[0-toolkit/05-lectures-11-20-summary#4-faradays-law-and-emf-lecture-14|Lectures 11–20 summary §4]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
