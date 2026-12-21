---
title: "Reading a plane-wave pulse: direction, speed, permittivity and H"
description: "Worked variant (seed 4322) of the PrairieLearn question `plane-wave-reading`: reading the direction and speed of a pulse from its argument, then ε_r, η, the H field and where the peak sits."
tags: [prairielearn, worked-variant, waves, plane-waves]
aliases: ["plane-wave-reading"]
---

This page works through the PrairieLearn question `waves/plane-wave-reading`, which is the Lecture 18 question of **Practice 4 · Concept checks, Lectures 12–19**. It draws on [[3-maxwell-and-waves/18-the-wave-equation-and-plane-tem-waves|Lecture 18]]: the d'Alembert solutions (§4), $\mathbf{H}$ from $\mathbf{E}$ through the intrinsic impedance (§5) and reading a wave (§6). It solves one variant (seed 4322). The variants on [pl.vops.ch](https://pl.vops.ch) have other numbers. The axes change, the pulse can travel toward $+$ or $-$, the argument may be written in "time form" ($t$ first) or "space form" (position first), sometimes with an overall minus sign, and the pulse may be Gaussian, triangular or one-sided exponential. PrairieLearn shows six statements in (e), drawn from a pool of sixteen.

## The variant (seed 4322)

A lossless, non-magnetic ($\mu_r = 1$) dielectric fills all space. A plane-wave pulse travels through it with electric field

$$
\mathbf{E} = 2\,\hat y\; g(s)\ \ \mathrm{V/m},\qquad s = \frac{t + 5\,z + 5}{2},
$$

where $t$ is in nanoseconds and $z$ in metres, and $g$ is a one-sided exponential pulse:

$$
g(s) = e^{-s}\ \text{for}\ s\ge 0,\qquad g(s) = 0\ \text{for}\ s \lt 0.
$$

The pulse has its peak, $g = 1$, at $s = 0$. Use $c = 1/\sqrt{\mu_0\epsilon_0} = 2.998\times10^{8}\ \mathrm{m/s}$ and $\mu_0 = 4\pi\times10^{-7}\ \mathrm{H/m}$.

**(a)** In which direction does the pulse travel?

- **A.** toward $+z$
- **B.** toward $+y$, the direction of $\mathbf{E}$ at the peak
- **C.** nowhere: the pulse stays where it is and only changes in time
- **D.** toward $-z$

**(b)** Find the speed of the pulse, $v$ in units of $10^{8}\ \mathrm{m/s}$, and the relative permittivity $\epsilon_r$ of the medium.

**(c)** Find the magnitude of the magnetic field $\mathbf{H}$ at the pulse peak, in $\mathrm{mA/m}$, and its direction there.

- **A.** along the direction of travel
- **B.** $+\hat y$ (parallel to $\mathbf{E}$)
- **C.** $-\hat x$
- **D.** $+\hat x$
- **E.** nowhere: $\mathbf{H} = \mathbf{0}$ at the peak, because $\mathbf{H}$ lags $\mathbf{E}$ by a quarter period

**(d)** At $t = 15\ \mathrm{ns}$ the field peaks on one plane $z = \text{const}$. Where is that plane (in m)?

**(e)** Select every true statement. PrairieLearn shows six statements from this pool of sixteen (between one and four of the six are true):

1. Doubling the amplitude of $\mathbf{E}$ would make the pulse travel faster.
2. The peak of this pulse reaches $z = 0\ \mathrm{m}$ before it reaches $z = 3\ \mathrm{m}$.
3. In $f(t-z/v)$, the coefficient of $z$ is the speed of the wave.
4. A field $\mathbf{E} = \hat z\,f(t-z/v)$ can be a plane wave travelling along $z$ in a charge-free region.
5. With $\mu_r = 1$, a larger $\epsilon_r$ gives a larger intrinsic impedance $\eta$.
6. The pulse keeps its shape as it travels, because every frequency component moves at the same speed in this medium.
7. For a plane wave in any lossless medium, $\lvert\mathbf{E}\rvert/\lvert\mathbf{H}\rvert = 377\ \Omega$.
8. For the sum of a wave travelling toward $+z$ and one travelling toward $-z$, $E_x/H_y = \eta$ at every point.
9. The sum of a pulse travelling toward $+z$ and a different pulse travelling toward $-z$ also satisfies the wave equation.
10. As it travels through this lossless medium, the pulse's peak value slowly decreases.
11. For this wave, $\lvert\mathbf{B}\rvert = \lvert\mathbf{E}\rvert/v$ at every point.
12. At every point, $\mathbf{E}\perp\mathbf{H}$, and both are perpendicular to the direction of travel.
13. At a fixed point, $\mathbf{H}$ reaches its peak a quarter period after $\mathbf{E}$ does.
14. For any waveforms $f$ and $h$, both $f(t-z/v)$ and $h(z-vt)$ describe waves travelling toward $+z$ at speed $v$.
15. For this wave, $\lvert\mathbf{E}\rvert = (\eta_0/\sqrt{\epsilon_r})\,\lvert\mathbf{H}\rvert$ at every point and instant.
16. In vacuum, a wave with the same peak $\lvert\mathbf{E}\rvert$ would have a smaller peak $\lvert\mathbf{H}\rvert$ than this one.

The letters label the choices in the order rendered for this seed; PrairieLearn may display them in another order. Try it on paper before reading on.

## The plan

> [!recipe] Route
> 1. Follow one feature of the pulse, the peak $s = 0$. Solve "numerator $= 0$" for $z$ as a function of $t$. Its slope gives both the direction and the speed.
> 2. $\mu_r = 1$, so $v = c/\sqrt{\epsilon_r}$ gives $\epsilon_r = (c/v)^2$.
> 3. $\eta = \eta_0/\sqrt{\epsilon_r} = \mu_0v$. Then $\lvert\mathbf{H}\rvert = \lvert\mathbf{E}\rvert/\eta$ and $\mathbf{H} = \hat u\times\mathbf{E}/\eta$. Check that $\mathbf{E}\times\mathbf{H}$ points along $\hat u$.
> 4. The plane where the field peaks at a given $t$ is the same "numerator $= 0$" equation from step 1.

## Solution

### (a) Direction of travel

The peak is where $s = 0$, that is $t + 5z + 5 = 0$. Solve for its position:

$$
z_{\text{peak}}(t) = -\frac{t + 5}{5}\ \ \text{(t in ns, z in m)}.
$$

As $t$ grows, $z_{\text{peak}}$ decreases: the pattern moves toward $-z$. The shortcut gives the same answer: the $t$ and $z$ terms have the **same** sign, which means travel toward $-z$. Opposite signs would mean $+z$.

Choice **D** is right.

- A is the result of misreading the sign rule.
- B confuses the polarization (the direction of $\mathbf{E}$) with the direction of travel. A TEM wave travels perpendicular to $\mathbf{E}$.
- C is wrong because $s$ mixes $t$ and $z$, so a fixed value of $s$ sits at a position that moves.

**Toward $-z$ (D).**

### (b) Speed and permittivity

The slope of $z_{\text{peak}}(t)$ is $-1/5\ \mathrm{m/ns}$. The coefficient of $z$, $5\ \mathrm{ns/m}$, is the **slowness** $1/v$, not the speed:

$$
v = \frac{1}{5\ \mathrm{ns/m}} = 0.2\ \mathrm{m/ns} = 2\times10^{8}\ \mathrm{m/s}.
$$

With $\mu_r = 1$, $v = c/\sqrt{\epsilon_r}$, so

$$
\epsilon_r = \left(\frac{c}{v}\right)^2 = \left(\frac{2.998}{2}\right)^2 = 2.247.
$$

The denominator 2 in $s$ only sets the pulse's width. It has nothing to do with the speed.

**$v = 2\times10^{8}\ \mathrm{m/s}$ (enter 2), $\epsilon_r = 2.247$.**

### (c) H at the peak

The intrinsic impedance of this medium is

$$
\eta = \frac{\eta_0}{\sqrt{\epsilon_r}} = \mu_0v = (4\pi\times10^{-7})(2\times10^{8}) = 251.3\ \Omega.
$$

For one travelling wave $\lvert\mathbf{H}\rvert = \lvert\mathbf{E}\rvert/\eta$ at every point and instant. At the peak $\lvert\mathbf{E}\rvert = 2\ \mathrm{V/m}$:

$$
\lvert\mathbf{H}\rvert = \frac{2\ \mathrm{V/m}}{251.3\ \Omega} = 7.958\times10^{-3}\ \mathrm{A/m}.
$$

Direction: $\mathbf{H} = \tfrac{1}{\eta}\,\hat u\times\mathbf{E}$ with $\hat u = -\hat z$ and $\mathbf{E}$ along $+\hat y$:

$$
(-\hat z)\times(+\hat y) = +\hat x.
$$

Check: $\mathbf{E}\times\mathbf{H}$ is along $\hat y\times\hat x = -\hat z$, the direction of travel.

Choice **D** ($+\hat x$) is right.

- C, $-\hat x$, would make $\mathbf{E}\times\mathbf{H}$ point backwards.
- A and B are impossible because $\mathbf{H}$ is perpendicular to both $\hat u$ and $\mathbf{E}$.
- E is wrong because in a single travelling wave in a lossless medium, $\mathbf{H} = \hat u\times\mathbf{E}/\eta$ at every instant, so $\mathbf{H}$ and $\mathbf{E}$ peak together.

**$\lvert\mathbf{H}\rvert = 7.958\ \mathrm{mA/m}$, along $+\hat x$ (D).**

### (d) Where the peak is at 15 ns

Use the same equation as in (a), with $t = 15$:

$$
z_{\text{peak}} = -\frac{15 + 5}{5} = -4\ \mathrm{m}.
$$

Sanity check: at $t = -5\ \mathrm{ns}$ the peak was at $z = 0$. In the 20 ns since, it has moved $0.2\times20 = 4\ \mathrm{m}$ toward $-z$. With this one-sided pulse, the field is zero just ahead of the peak (on the $-z$ side, where $s \lt 0$) and decays behind it.

**$z = -4\ \mathrm{m}$.**

### (e) The statement pool

1. **False.** The speed $1/\sqrt{\mu\epsilon}$ depends only on the medium. The equations are linear.
2. **False.** The pulse travels toward $-z$, so it reaches $z = 3\ \mathrm{m}$ first.
3. **False.** The coefficient of $z$ is $1/v$, the slowness.
4. **False.** $\nabla\cdot\mathbf{E} = \partial E_z/\partial z = -f'/v \ne 0$, which breaks Gauss's law with $\rho = 0$. A plane wave has no field component along its direction of travel.
5. **False.** $\eta = \eta_0/\sqrt{\epsilon_r}$ decreases as $\epsilon_r$ grows.
6. **True.** With constant $\mu$ and $\epsilon$, $v = 1/\sqrt{\mu\epsilon}$ is the same for every frequency, so there is no dispersion.
7. **False.** $377\ \Omega$ is $\eta_0$, the vacuum value. In a medium $\eta = \eta_0\sqrt{\mu_r/\epsilon_r}$ (here $251.3\ \Omega$).
8. **False.** For $E_x = Af + Bg$, Faraday gives $H_y = (Af - Bg)/\eta$. The ratio is $\eta$ only if one wave is absent.
9. **True.** The wave equation is linear, and d'Alembert's general solution is exactly such a sum.
10. **False.** A uniform plane wave does not spread, and the medium is lossless.
11. **True.** $\lvert\mathbf{B}\rvert = \mu_0\lvert\mathbf{E}\rvert/\eta$ and $\eta = \mu_0v$.
12. **True.** A uniform plane TEM wave has $\mathbf{H} = \hat u\times\mathbf{E}/\eta$ with $\mathbf{E}\perp\hat u$.
13. **False.** $\mathbf{E}$ and $\mathbf{H}$ are in step in a single lossless travelling wave.
14. **True.** $h(z - vt) = h\big(-v(t - z/v)\big)$ is also a function of $t - z/v$.
15. **True.** That is $\lvert\mathbf{E}\rvert = \eta\lvert\mathbf{H}\rvert$ with this medium's $\eta$.
16. **True.** $\lvert\mathbf{H}\rvert = \lvert\mathbf{E}\rvert/\eta$, and $\eta_0 \gt \eta_0/\sqrt{\epsilon_r}$.

**True: 6, 9, 11, 12, 14, 15, 16. False: 1, 2, 3, 4, 5, 7, 8, 10, 13.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | direction | D: toward $-z$ |
| (b) | $v$ | $2\times10^{8}\ \mathrm{m/s}$ (enter 2) |
| (b) | $\epsilon_r$ | $2.247$ |
| (c) | $\lvert\mathbf{H}\rvert$ at the peak | $7.958\ \mathrm{mA/m}$ |
| (c) | direction of $\mathbf{H}$ | D: $+\hat x$ |
| (d) | peak plane at $t = 15\ \mathrm{ns}$ | $z = -4\ \mathrm{m}$ |
| (e) | true in the pool | 6, 9, 11, 12, 14, 15, 16 |

## Traps

> [!trap] What this question is built to catch
> - Reading the direction from the sign of one term alone. Only the **relative** sign of the $t$ and position terms matters. An overall minus sign, or the order of the terms, changes nothing.
> - Taking the coefficient of $z$ (in ns/m) as the speed. It is the slowness, $1/v$.
> - Using $\eta_0 = 377\ \Omega$ in a dielectric. Here $\eta = \eta_0/\sqrt{\epsilon_r} = \mu_0v = 251.3\ \Omega$.
> - Getting $\hat u\times\mathbf{E}$ backwards. Always check that $\mathbf{E}\times\mathbf{H}$ points along the travel.
> - Taking the polarization ($\hat y$) for the direction of travel.
> - Thinking $\mathbf{H}$ lags $\mathbf{E}$ by a quarter period in a lossless travelling wave. They peak together.

## How the variants differ

- **Axes and signs.** The travel axis $u$ and the field axis $e$ are any two of $x, y, z$. $\mathbf{E}$ points along $\pm\hat e$, with $E_0$ from 2 to 15 V/m. The pulse travels toward $\pm\hat u$.
- **Time form**, as here: $s = (t \mp p\,u - t_0)/\tau$ with $t$ in ns. The slowness is $p$ (4–10 ns/m), so $v = 1/p$. The peak plane at $t_1$ is where the numerator vanishes.
- **Space form**: $s = (u \mp v\,t - u_0)/w$ with $v$ in m/ns. Here the coefficient of $t$ **is** the speed, and the peak is at $u_0 \pm v\,t_1$.
- **Flip.** In about 40 % of variants the whole numerator is multiplied by $-1$ and its terms reordered. The relative sign of the $t$ and $u$ terms, which decides the direction, does not change.
- **Shape.** Gaussian $e^{-s^2}$, triangle $1 - \lvert s\rvert$, or one-sided exponential. All peak at $s = 0$, so the shape never changes the answers.
- **Pool.** Sixteen statements, of which the "reaches $u = a$ before $u = b$" statement uses random points and depends on the direction of travel. PrairieLearn shows six.

## Related

- [[3-maxwell-and-waves/18-the-wave-equation-and-plane-tem-waves#4-the-1d-wave-equation-and-its-solutions|Lecture 18 §4: the 1D wave equation and its solutions]] · [[3-maxwell-and-waves/18-the-wave-equation-and-plane-tem-waves#5-h-from-e-the-intrinsic-impedance|§5: H from E]] · [[3-maxwell-and-waves/18-the-wave-equation-and-plane-tem-waves#6-reading-a-wave|§6: reading a wave]]
- [[concepts/plane-waves|Plane waves]] · [[concepts/intrinsic-impedance|Intrinsic impedance]] · [[concepts/wave-equation|Wave equation]]
- [[practice/18-wave-equation-and-plane-waves|Practice: the wave equation and plane waves]]
- [[0-toolkit/05-lectures-11-20-summary#8-plane-waves-and-current-sheets-lectures-1819|Lectures 11–20 summary §8]] · [[0-toolkit/07-wave-parameters-map#3-reading-a-wave-versus-building-one|Wave parameters: reading a wave]] · [[exams/exam-2|Exam 2]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
