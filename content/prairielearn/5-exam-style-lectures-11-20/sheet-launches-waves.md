---
title: "A current-sheet pulse launches two plane waves"
description: "Worked variant (seed 2840) of the PrairieLearn question `sheet-launches-waves`: a trapezoid current pulse on the sheet z = 0 in a ceramic with epsilon_r = 9: field directions on both sides, E and H at two points, a probe record and a snapshot."
tags: [prairielearn, worked-variant, waves]
aliases: ["sheet-launches-waves"]
---

This is the PrairieLearn question `waves/sheet-launches-waves`. It is in **Practice 6 · Exam-style problems, Lectures 11–19** (waves and current sheets), in the waves pool of **Practice Exam 1 · Practice exam, Lectures 11–19**, and in the "Lectures 11–20" pool of **Practice Exam 3 · Final practice exam**. It draws on [[3-maxwell-and-waves/19-dalembert-solutions-and-radiation-from-current-sheets|Lecture 19]]: what launches a plane wave ([[3-maxwell-and-waves/19-dalembert-solutions-and-radiation-from-current-sheets#3-what-launches-a-plane-wave-the-notes-route|§3]]), the same result from boundary conditions ([[3-maxwell-and-waves/19-dalembert-solutions-and-radiation-from-current-sheets#4-the-same-result-from-boundary-conditions-slides|§4]]), reading the result ([[3-maxwell-and-waves/19-dalembert-solutions-and-radiation-from-current-sheets#5-reading-the-result|§5]]) and world lines ([[3-maxwell-and-waves/19-dalembert-solutions-and-radiation-from-current-sheets#6-transforming-time-and-space-slide-11|§6]]), with $v$ and $\eta$ in matter from [[3-maxwell-and-waves/18-the-wave-equation-and-plane-tem-waves#7-in-matter-and-on-a-cable|Lecture 18 §7]]. This page solves one variant (seed 2840). The variants on [pl.vops.ch](https://pl.vops.ch) change the plane of the sheet and the direction and sign of its current, the medium, the pulse's shape and timing, the two field points (which side sees the rising or the falling part), and the probe.

## The variant (seed 2840)

An infinitely thin sheet in the plane $z = 0$ carries the surface current

$$
\mathbf{J}_s(t) = J_0\,g(t)\,\hat{x},\qquad J_0 = 120\ \mathrm{mA/m}.
$$

The waveform $g(t)$ (figure) is zero for $t \lt 0$. It rises linearly to $1$ at $t = 3\ \mathrm{ns}$, stays at $1$ until $t = 5\ \mathrm{ns}$, falls linearly back to $0$ at $t = 6\ \mathrm{ns}$, and stays zero afterwards. All space on both sides of the sheet is filled with an alumina ceramic, $\epsilon_r = 9$; the medium is lossless and non-magnetic ($\mu = \mu_0$). Use $c = 3.00\times10^{8}\ \mathrm{m/s}$ and $\eta_0 = 120\pi\ \Omega$. Positions are in metres and times in nanoseconds.

<figure class="ece-fig">
<svg viewBox="0 0 400 140" width="400" style="max-width:100%;height:auto" role="img" aria-label="Waveform g(t) of the sheet current"><g fill="none" stroke="currentColor"><path d="M40 110H392M386 105L392 110L386 115M50 114V18M45 24L50 18L55 24" stroke-width="1.2"/><path d="M50 110L178.0 40L263.3 40L306.0 110L370.0 110" stroke-width="2.5"/><path d="M50 40H178.0" stroke-dasharray="3 3" stroke-width="1"/><path d="M178.0 40V110" stroke-dasharray="3 3" stroke-width="1"/><path d="M263.3 40V110" stroke-dasharray="3 3" stroke-width="1"/></g><g fill="currentColor" font-family="sans-serif" font-size="12" text-anchor="middle"><text x="50.0" y="127">0</text><text x="178.0" y="127">3</text><text x="263.3" y="127">5</text><text x="306.0" y="127">6</text><text x="392" y="127" text-anchor="end">t (ns)</text><text x="40" y="44" text-anchor="end">1</text><text x="64" y="16" text-anchor="start">g(t)</text></g></svg>
<figcaption>The source waveform $g(t)$ as the question draws it: a 3 ns rise, a 2 ns flat top, a 1 ns fall, so the pulse lasts $T = 6$ ns.</figcaption>
</figure>

**(a)** Wherever the radiated fields are nonzero, they point along:

- $z \gt 0$: $\mathbf{H}$ along $-\hat{y}$, $\mathbf{E}$ along $-\hat{x}$; $z \lt 0$: $\mathbf{H}$ along $-\hat{y}$, $\mathbf{E}$ along $-\hat{x}$
- $z \gt 0$: $\mathbf{H}$ along $-\hat{y}$, $\mathbf{E}$ along $-\hat{x}$; $z \lt 0$: $\mathbf{H}$ along $+\hat{y}$, $\mathbf{E}$ along $+\hat{x}$
- $z \gt 0$: $\mathbf{H}$ along $+\hat{y}$, $\mathbf{E}$ along $-\hat{x}$; $z \lt 0$: $\mathbf{H}$ along $-\hat{y}$, $\mathbf{E}$ along $-\hat{x}$
- $z \gt 0$: $\mathbf{H}$ along $-\hat{y}$, $\mathbf{E}$ along $-\hat{x}$; $z \lt 0$: $\mathbf{H}$ along $+\hat{y}$, $\mathbf{E}$ along $-\hat{x}$
- $z \gt 0$: $\mathbf{H}$ along $-\hat{y}$, $\mathbf{E}$ along $+\hat{x}$; $z \lt 0$: $\mathbf{H}$ along $+\hat{y}$, $\mathbf{E}$ along $+\hat{x}$

**(b)** The fields at $z = -0.375\ \mathrm{m}$ at time $t = 9\ \mathrm{ns}$, as signed components: $E_x$ in $\mathrm{V/m}$ and $H_y$ in $\mathrm{mA/m}$.

**(c)** The same components at the same instant, $t = 9\ \mathrm{ns}$, but on the other side of the sheet, at $z = 0.825\ \mathrm{m}$: $E_x$ in $\mathrm{V/m}$ and $H_y$ in $\mathrm{mA/m}$.

**(d)** A probe at $z = 1.2\ \mathrm{m}$ records the fields. They are nonzero only during the interval $t_{\text{on}} \lt t \lt t_{\text{off}}$. Find its ends, in $\mathrm{ns}$.

**(e)** Which description of the fields at the instant $t = 9\ \mathrm{ns}$ (a snapshot against $z$) is correct?

- nonzero only for $0.9\ \mathrm{m} \lt \lvert z\rvert \lt 2.7\ \mathrm{m}$, on both sides of the sheet; strongest (and constant) for $1.2\ \mathrm{m} \lt \lvert z\rvert \lt 1.8\ \mathrm{m}$
- nonzero only for $0.3\ \mathrm{m} \lt \lvert z\rvert \lt 0.9\ \mathrm{m}$, on both sides of the sheet; strongest (and constant) for $0.4\ \mathrm{m} \lt \lvert z\rvert \lt 0.6\ \mathrm{m}$
- nonzero only for $0.3\ \mathrm{m} \lt \lvert z\rvert \lt 0.9\ \mathrm{m}$, on both sides of the sheet; strongest (and constant) for $0.6\ \mathrm{m} \lt \lvert z\rvert \lt 0.8\ \mathrm{m}$
- zero everywhere: the current stopped at $t = 6$ ns, so the sheet no longer produces any field
- nonzero only for $0.3\ \mathrm{m} \lt \lvert z\rvert \lt 0.9\ \mathrm{m}$, only on the side $z \gt 0$ (zero for $z \lt 0$); strongest (and constant) for $0.4\ \mathrm{m} \lt \lvert z\rvert \lt 0.6\ \mathrm{m}$

Try it yourself before reading on. Write down $v$ and $\eta$ for the ceramic first; every part uses them.

## The plan

> [!recipe] Route
> 1. **Medium:** $v = c/\sqrt{\epsilon_r}$ and $\eta = \eta_0/\sqrt{\epsilon_r}$.
> 2. **Sheet formulas** (Lecture 19), with $d$ the distance from the sheet and $\hat n$ the unit normal from the sheet toward the field point: $\mathbf{E} = -\tfrac{\eta}{2}\mathbf{J}_s(t - d/v)$ and $\mathbf{H} = \tfrac12\mathbf{J}_s(t - d/v)\times\hat n$.
> 3. **Directions:** $\mathbf{E}$ opposes the current on both sides; $\mathbf{H}$ flips with $\hat n$. Check that $\mathbf{E}\times\mathbf{H}$ points away from the sheet.
> 4. **A point at a time:** find the emission time $t' = t - d/v$, read $g(t')$ off the waveform, then the two formulas.
> 5. **Record and snapshot:** a probe at distance $d$ sees $g$ delayed by $d/v$, in time order. A snapshot at $t_1$ puts a feature emitted at $t'$ at distance $v(t_1 - t')$, so the waveform appears mirrored, start outermost.

## Solution

### The medium

The ceramic has $\epsilon_r = 9$ and $\mu_r = 1$:

$$
v = \frac{c}{\sqrt{\epsilon_r}} = \frac{0.3\ \mathrm{m/ns}}{3} = 0.1\ \mathrm{m/ns},\qquad
\eta = \frac{\eta_0}{\sqrt{\epsilon_r}} = \frac{120\pi}{3} = 40\pi = 125.7\ \Omega,\qquad \frac{\eta}{2} = 62.83\ \Omega.
$$

### (a) The field directions

While $g \gt 0$ the current flows along $+\hat x$.

- **$\mathbf{E}$:** $\mathbf{E} = -\tfrac{\eta}{2}\mathbf{J}_s$ points against the current, along $-\hat x$, on **both** sides. Tangential $\mathbf{E}$ cannot jump at the sheet.
- **$\mathbf{H}$ for $z \gt 0$:** $\hat n = +\hat z$, and $\hat x\times\hat z = -\hat y$, so $\mathbf{H}$ is along $-\hat y$.
- **$\mathbf{H}$ for $z \lt 0$:** $\hat n = -\hat z$, and $\hat x\times(-\hat z) = +\hat y$, so $\mathbf{H}$ is along $+\hat y$. It reverses across the sheet; its tangential jump equals $J_s$.

Check with the Poynting direction: for $z \gt 0$, $(-\hat x)\times(-\hat y) = +\hat z$; for $z \lt 0$, $(-\hat x)\times(+\hat y) = -\hat z$. Both point away from the sheet, as they must for waves the sheet launches.

The wrong choices each break one of these rules: $\mathbf{H}$ the same on both sides (forgets that $\hat n$ flips); $\mathbf{E}$ reversing across the sheet (tangential $\mathbf{E}$ is continuous); $\mathbf{H}$ along $+\hat y$ above (that is $\hat n\times\mathbf{J}_s$, the reverse order); $\mathbf{E}$ along $+\hat x$ (along the current, so $\mathbf{E}\times\mathbf{H}$ would point toward the sheet).

**$z \gt 0$: $\mathbf{H}$ along $-\hat y$, $\mathbf{E}$ along $-\hat x$; $z \lt 0$: $\mathbf{H}$ along $+\hat y$, $\mathbf{E}$ along $-\hat x$.**

### (b) The fields at z = −0.375 m, t = 9 ns

The point is on the side $z \lt 0$ at distance $d = 0.375$ m. What it sees at 9 ns left the sheet one travel time earlier:

$$
t' = t - \frac{d}{v} = 9 - \frac{0.375}{0.1} = 9 - 3.75 = 5.25\ \mathrm{ns}.
$$

That is on the falling edge (5 to 6 ns): $g(5.25) = (6 - 5.25)/1 = 0.75$, so $J_{s,x}(t') = 120\times0.75 = 90\ \mathrm{mA/m}$. Then

$$
E_x = -\frac{\eta}{2}J_{s,x} = -(62.83\ \Omega)(0.090\ \mathrm{A/m}) = -5.655\ \mathrm{V/m}.
$$

For $\mathbf{H}$, $\hat n = -\hat z$ on this side: $\tfrac12(90\ \mathrm{mA/m})\,\hat x\times(-\hat z) = +45\ \mathrm{mA/m}\ \hat y$.

**$E_x = -5.655\ \mathrm{V/m}$, $H_y = 45\ \mathrm{mA/m}$.**

### (c) The fields at z = 0.825 m, t = 9 ns

Now $z \gt 0$, $d = 0.825$ m:

$$
t' = 9 - \frac{0.825}{0.1} = 9 - 8.25 = 0.75\ \mathrm{ns},
$$

on the rising edge (0 to 3 ns): $g(0.75) = 0.75/3 = 0.25$, so $J_{s,x} = 120\times0.25 = 30\ \mathrm{mA/m}$. Then

$$
E_x = -(62.83\ \Omega)(0.030\ \mathrm{A/m}) = -1.885\ \mathrm{V/m},
$$

and with $\hat n = +\hat z$, $\tfrac12(30\ \mathrm{mA/m})\,\hat x\times\hat z = -15\ \mathrm{mA/m}\ \hat y$.

The two points see different parts of the pulse, so the sizes differ. The signs show the rule of (a): $E_x$ is negative on both sides, $H_y$ changes sign across the sheet.

**$E_x = -1.885\ \mathrm{V/m}$, $H_y = -15\ \mathrm{mA/m}$.**

### (d) The probe record

A point at distance $d = 1.2$ m sees the whole source waveform delayed by $d/v = 1.2/0.1 = 12$ ns. The start of the pulse (emitted at $t' = 0$) arrives at 12 ns; the end (emitted at $t' = 6$ ns) passes at $12 + 6 = 18$ ns. A record keeps the waveform's time order: it rises for 3 ns, stays flat for 2 ns, falls for 1 ns.

**$t_{\text{on}} = 12\ \mathrm{ns}$, $t_{\text{off}} = 18\ \mathrm{ns}$.**

### (e) The snapshot at t = 9 ns

At $t_1 = 9$ ns, a feature emitted at $t'$ has travelled $v(t_1 - t')$ from the sheet, on both sides.

- Start of the pulse ($t' = 0$): $0.1\times9 = 0.9$ m. This is the outer edge.
- End of the pulse ($t' = 6$ ns): $0.1\times3 = 0.3$ m. This is the inner edge.
- Flat top ($3 \le t' \le 5$ ns): from $0.1\times4 = 0.4$ m to $0.1\times6 = 0.6$ m.

So the fields are nonzero for $0.3 \lt \lvert z\rvert \lt 0.9$ m on both sides, strongest and constant for $0.4 \lt \lvert z\rvert \lt 0.6$ m. The snapshot is the waveform mirrored: the 3 ns rise is spread over the outer 0.3 m (0.6 to 0.9 m), the 1 ns fall over the inner 0.1 m (0.3 to 0.4 m).

<figure class="ece-fig">
<svg viewBox="0 0 520 290" width="520" style="max-width:100%;height:auto" role="img" aria-label="Snapshot of E_x and H_y against z at t = 9 ns"><path d="M50 70H508M502 66L508 70L502 74" fill="none" stroke="currentColor" stroke-width="1"/><path d="M280.0 15V125" fill="none" stroke="var(--hi)" stroke-width="3"/><path d="M60.0 70.0L82.0 70.0L148.0 115.0L192.0 115.0L214.0 70.0L280.0 70.0L346.0 70.0L368.0 115.0L412.0 115.0L478.0 70.0L500.0 70.0" fill="none" stroke="var(--accent)" stroke-width="2.4"/><circle cx="197.5" cy="103.8" r="4" fill="var(--hi)"/><circle cx="461.5" cy="81.2" r="4" fill="var(--hi)"/><g fill="currentColor" font-family="sans-serif" font-size="12"><text x="8" y="30">Ex</text><text x="8" y="44" font-size="11" fill="var(--muted)">(V/m)</text><text x="390.0" y="129.0" text-anchor="middle">-7.54</text><text x="170.0" y="129.0" text-anchor="middle">-7.54</text></g><path d="M50 200H508M502 196L508 200L502 204" fill="none" stroke="currentColor" stroke-width="1"/><path d="M280.0 145V255" fill="none" stroke="var(--hi)" stroke-width="3"/><path d="M60.0 200.0L82.0 200.0L148.0 155.0L192.0 155.0L214.0 200.0L280.0 200.0L346.0 200.0L368.0 245.0L412.0 245.0L478.0 200.0L500.0 200.0" fill="none" stroke="var(--accent2)" stroke-width="2.4"/><circle cx="197.5" cy="166.2" r="4" fill="var(--hi)"/><circle cx="461.5" cy="211.2" r="4" fill="var(--hi)"/><g fill="currentColor" font-family="sans-serif" font-size="12"><text x="8" y="160">Hy</text><text x="8" y="174" font-size="11" fill="var(--muted)">(mA/m)</text><text x="390.0" y="259.0" text-anchor="middle">-60</text><text x="170.0" y="149.0" text-anchor="middle">60</text></g><g fill="currentColor" font-family="sans-serif" font-size="11" text-anchor="middle"><text x="82.0" y="284">-0.9</text><text x="148.0" y="284">-0.6</text><text x="192.0" y="268">-0.4</text><text x="214.0" y="284">-0.3</text><text x="346.0" y="284">0.3</text><text x="368.0" y="268">0.4</text><text x="412.0" y="284">0.6</text><text x="478.0" y="284">0.9</text><text x="280.0" y="282" fill="var(--hi)">sheet</text><text x="508" y="252" text-anchor="end">z (m)</text></g></svg>
<figcaption>The snapshot at $t = 9$ ns. $E_x$ (top) is the same on both sides, at most $-(\eta/2)J_0 = -7.54$ V/m. $H_y$ (bottom) flips sign across the sheet, at most $J_0/2 = 60$ mA/m. Each side holds the waveform mirrored: the 1 ns fall is the steep inner edge, the 3 ns rise the gentle outer one. The dots are the points of (b) and (c).</figcaption>
</figure>

The wrong choices:

- *0.9 to 2.7 m:* those distances use $c$. In the ceramic the waves travel at $v = c/3$.
- *Strongest for 0.6 to 0.8 m:* that copies the time waveform onto the distance axis without mirroring it. What left the sheet first has travelled farthest.
- *Zero everywhere:* the fields are delayed by $d/v$. Waves launched while the current flowed keep travelling outward after it stops.
- *Only on $z \gt 0$:* a sheet radiates one wave from each face, with equal $\lvert\mathbf{E}\rvert$ and $\lvert\mathbf{H}\rvert$ at equal distances.

**Nonzero only for $0.3\ \mathrm{m} \lt \lvert z\rvert \lt 0.9\ \mathrm{m}$ on both sides; strongest (and constant) for $0.4\ \mathrm{m} \lt \lvert z\rvert \lt 0.6\ \mathrm{m}$.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | directions | $z \gt 0$: $\mathbf{H}$ along $-\hat y$, $\mathbf{E}$ along $-\hat x$; $z \lt 0$: $\mathbf{H}$ along $+\hat y$, $\mathbf{E}$ along $-\hat x$ |
| (b) | $E_x$ at $z = -0.375$ m | $-5.655\ \mathrm{V/m}$ |
| (b) | $H_y$ at $z = -0.375$ m | $45\ \mathrm{mA/m}$ |
| (c) | $E_x$ at $z = 0.825$ m | $-1.885\ \mathrm{V/m}$ |
| (c) | $H_y$ at $z = 0.825$ m | $-15\ \mathrm{mA/m}$ |
| (d) | $t_{\text{on}}$ | $12\ \mathrm{ns}$ |
| (d) | $t_{\text{off}}$ | $18\ \mathrm{ns}$ |
| (e) | snapshot at 9 ns | $0.3 \lt \lvert z\rvert \lt 0.9$ m both sides, flat for $0.4 \lt \lvert z\rvert \lt 0.6$ m |

## Traps

> [!trap] What this question is built to catch
> - **Reversing the cross product.** $\mathbf{H} = \tfrac12\mathbf{J}_s\times\hat n$, current first, with $\hat n$ pointing from the sheet to the field point. $\hat n\times\mathbf{J}_s$ gives the opposite $\mathbf{H}$.
> - **Flipping $\mathbf{E}$ across the sheet, or not flipping $\mathbf{H}$.** $\mathbf{E}$ is even (same on both sides, against the current); $\mathbf{H}$ is odd.
> - **Using $c$ and $\eta_0$ in the dielectric.** Here $v = 0.1$ m/ns and $\eta/2 = 62.83\ \Omega$.
> - **Evaluating $g$ at $t$ instead of $t - d/v$.** At 9 ns the current is already off; the points see what was emitted at 5.25 ns and 0.75 ns.
> - **Copying the waveform onto the $z$ axis.** A record keeps time order; a snapshot is mirrored, with the start of the pulse outermost.
> - **Thinking the fields vanish when the current stops.** They keep travelling outward.

## How the variants differ

`server.py` draws:

- the sheet's plane and the current's axis: (plane, current) = ($x = 0$, $\hat y$), ($y = 0$, $\hat z$), ($z = 0$, $\hat x$) or ($z = 0$, $\hat y$), with the current's sign $\pm$;
- the medium: air ($\epsilon_r = 1$), polyethylene (2.25), a glass (6.25) or an alumina ceramic (9);
- the waveform: a triangle or a trapezoid, with unequal rise and fall times from 1 to 4 ns and a flat top of 1 to 3 ns; $J_0$ from 40 to 240 mA/m;
- the instant $t_1$, 1 to 4 ns after the pulse ends; two points at $t_1$ on opposite sides, one seeing the rising edge and one the falling edge (at a quarter, a half or three quarters of the peak), in either order;
- the probe's distance (0.6 to 2.4 m) and side.

What changes in the method:

- **Another plane or current axis:** redo the cross products. With $\hat a$ the current's direction and $\hat n$ toward the field point, $\mathbf{H}$ is along $\hat a\times\hat n$ (times the sign of the current), and $\mathbf{E}$ along $-\hat a$ on both sides.
- **A negative current:** every $\mathbf{E}$ and $\mathbf{H}$ reverses; the rules do not change.
- **Air:** $v = c$ and $\eta = 120\pi$, and (e) has no "vacuum speed" choice.
- **A triangle pulse:** the snapshot has a single strongest point, at $\lvert n\rvert = v(t_1 - t_r)$, instead of a flat stretch.

## Related

- [[3-maxwell-and-waves/19-dalembert-solutions-and-radiation-from-current-sheets#5-reading-the-result|Lecture 19 §5: reading the result]] · [[3-maxwell-and-waves/19-dalembert-solutions-and-radiation-from-current-sheets#3-what-launches-a-plane-wave-the-notes-route|§3: the notes' route]] · [[3-maxwell-and-waves/19-dalembert-solutions-and-radiation-from-current-sheets#6-transforming-time-and-space-slide-11|§6: world lines]]
- [[concepts/current-sheet-radiation|Radiation from a current sheet]] · [[concepts/boundary-conditions|Boundary conditions]] · [[concepts/intrinsic-impedance|Intrinsic impedance]]
- [[problems/a-current-sheet-launches-two-waves|Worked problem: a current sheet launches two waves]]
- [[practice/19-radiation-from-current-sheets#196-a-triangle-pulse-in-glass|Practice 19.6: a triangle pulse in glass]] · [[practice/19-radiation-from-current-sheets#199-a-sheet-launches-a-step-and-a-ramp|19.9: a sheet launches a step and a ramp]]
- [[exams/exam-2#problem-types-and-traps|Exam 2: problem types and traps]] (type 10) · [[0-toolkit/05-lectures-11-20-summary#8-plane-waves-and-current-sheets-lectures-1819|Lectures 11–20 summary §8]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
