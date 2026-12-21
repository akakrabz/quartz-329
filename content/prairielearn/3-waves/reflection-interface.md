---
title: "Normal incidence on an interface: Γ, τ, the power split and the mirror limit"
description: "Worked variant (seed 6546) of the PrairieLearn question `reflection-interface`: Γ and τ at a dielectric interface, the reflected and transmitted fields, the transmitted power, the sign of the reflected E, the surface current on a perfect conductor, and a pool of statements."
tags: [prairielearn, worked-variant, waves, reflection]
aliases: ["reflection-interface"]
---

This is the PrairieLearn question `waves/reflection-interface`, the Lecture 25 item of **Practice 7 · Concept checks, Lectures 20–30**. It draws on [[3-maxwell-and-waves/25-wave-reflection-and-transmission|Lecture 25]] (reflection and transmission at normal incidence), with the boundary conditions of [[1-electrostatics/06-circulation-and-boundary-conditions|Lecture 6]] and the mirror's surface current of [[3-maxwell-and-waves/26-standing-waves-and-radiation-pressure#4-the-mirrors-surface-current|Lecture 26 §4]]. This page solves one variant (seed 6546). The variants on [pl.vops.ch](https://pl.vops.ch) use other media (some magnetic), another interface plane and incident side, another field axis, sign and amplitude, and sometimes a matched pair of media that reflects nothing; then $\eta_2 \lt \eta_1$ makes $\Gamma$ negative, or $\eta_2 = \eta_1$ makes it zero.

## The variant (seed 6546)

The plane $y = 0$ separates two lossless media. Region 1, $y \gt 0$, is a lossless medium with $\epsilon_r = 9$, $\mu_r = 1$; region 2, $y \lt 0$, is a lossless medium with $\epsilon_r = 6.25$, $\mu_r = 1$. The interface carries no surface charge or current. A uniform plane wave in region 1 is normally incident on the interface:

$$
\mathbf{E}_i(\mathbf{r},t) = 12\cos(\omega t + \beta_1 y)\,\hat{x}\ \ \mathrm{V/m},\qquad \beta_1 = \omega\sqrt{\mu_1\epsilon_1}.
$$

It produces a reflected wave in region 1 and a transmitted wave in region 2. Use $\eta_0 = 120\pi\ \Omega$. Phasors follow $\mathbf{E} = \mathrm{Re}\{\tilde{\mathbf{E}}\,e^{j\omega t}\}$. Signed answers: positive means along the positive coordinate axis.

**(a)** Find the reflection coefficient $\Gamma$ and the transmission coefficient $\tau$ (ratios of electric fields at the interface).

**(b)** On the interface ($y = 0$) at $t = 0$, find the $x$ components of the reflected field $\mathbf{E}_r$ and the transmitted field $\mathbf{E}_t$ (V/m), and the $z$ component of the reflected magnetic field $\mathbf{H}_r$ (mA/m). (Because $\mathbf{E}_i$ is a cosine, these are also the phasor amplitudes at $y = 0$.)

**(c)** What percentage of the incident time-average power enters region 2? Find also the $y$ component of the transmitted wave's time-average Poynting vector $\langle S_{t,y}\rangle$ (signed, mW/m²).

**(d)** At the interface, the reflected electric field
- is $90^\circ$ out of phase with the incident $\mathbf{E}$
- is zero at every instant: there is no reflected wave
- points the same way as the incident $\mathbf{E}$ at every instant ($0^\circ$ phase difference)
- points opposite to the incident $\mathbf{E}$ at every instant ($180^\circ$ phase difference)

**(e)** Region 2 is now replaced by a perfect conductor (same interface, same incident wave). Find the amplitude of the surface current density $\lvert\mathbf{J}_s\rvert_{\max}$ (mA/m) on the conductor, and its direction at $t = 0$: $+\hat{x}$; $+\hat{y}$, normal to the surface; $-\hat{z}$; $-\hat{x}$; $+\hat{z}$.

**(f)** Select every true statement about normal incidence on a planar interface. The pool for this variant has the 13 statements below; PrairieLearn shows six of them, picked at random, with between one and four true ones among them.
1. Sending a wave the other way across the interface of parts (a) to (d) (from region 2 into region 1) replaces $\Gamma$ by $-\Gamma$, so the reflected fraction of the power, $\Gamma^2$, is the same.
2. A lossless material with $\mu_r = \epsilon_r = 3$ in contact with vacuum reflects nothing at normal incidence, although waves travel at $c/3$ in it.
3. With no surface current on the interface, the total tangential $\mathbf{H}$ is continuous across it at every instant.
4. If $\eta_2 \gt \eta_1$, the reflected $\mathbf{E}$ at the interface points opposite to the incident $\mathbf{E}$.
5. The fraction of the incident power that is transmitted always equals $\tau^2$.
6. At the surface of a perfect conductor, the total tangential $\mathbf{E}$ and the total tangential $\mathbf{H}$ both vanish.
7. Two lossless media in which waves travel at the same speed never reflect a normally incident wave.
8. At every instant, the total tangential $\mathbf{E}$ just on the region-1 side of the interface equals the tangential $\mathbf{E}$ just on the region-2 side.
9. For the two media of parts (a) to (d), the transmitted $\mathbf{E}$ at the interface is larger in amplitude than the incident $\mathbf{E}$.
10. At the interface, the reflected $\mathbf{H}$ equals $-\Gamma$ times the incident $\mathbf{H}$.
11. A transmission coefficient $\tau \gt 1$ does not violate energy conservation.
12. Because energy is conserved, $\lvert\tau\rvert$ can never exceed $1$.
13. For every pair of media, $\tau = 1 - \Gamma$.

Try it on paper before reading on.

## The plan

> [!recipe] Route
> 1. Find which side is region 1 and which way the incident wave travels: $\cos(\omega t + \beta_1 y)$ travels toward $-\hat y$, from $y \gt 0$ into $y \lt 0$.
> 2. Both impedances, $\eta = \eta_0\sqrt{\mu_r/\epsilon_r}$; then $\Gamma = (\eta_2-\eta_1)/(\eta_2+\eta_1)$ and $\tau = 1 + \Gamma$.
> 3. Fields at $y = 0$: $E_r = \Gamma E_0$, $E_t = \tau E_0$; each $\mathbf{H} = \hat u\times\mathbf{E}/\eta$ with its own travel direction and its own medium's $\eta$.
> 4. Power: a fraction $\Gamma^2$ reflects, $1 - \Gamma^2$ is transmitted; $\langle S_t\rangle = \tau^2E_0^2/2\eta_2$ along the travel.
> 5. Perfect conductor: $\Gamma = -1$, the tangential $\mathbf{H}$ doubles, $\mathbf{J}_s = \hat n\times\mathbf{H}$ with $\hat n$ pointing out of the conductor.

## Solution

### (a) Γ and τ

The argument $\omega t + \beta_1 y$ has the same sign on $t$ and $y$, so the incident wave travels toward $-\hat y$: it starts in region 1 ($y \gt 0$) and hits the interface from above. Region 1 is the side it comes from.

Both media are non-magnetic, so

$$
\eta_1 = \frac{\eta_0}{\sqrt9} = \frac{120\pi}{3} = 125.7\ \Omega,\qquad \eta_2 = \frac{\eta_0}{\sqrt{6.25}} = \frac{120\pi}{2.5} = 150.8\ \Omega .
$$

Then

$$
\Gamma = \frac{\eta_2-\eta_1}{\eta_2+\eta_1} = \frac{150.8 - 125.7}{150.8 + 125.7} = \frac{1}{11} = 0.09091,\qquad \tau = 1 + \Gamma = \frac{12}{11} = 1.091 .
$$

A shortcut for non-magnetic media: $\Gamma = (n_1 - n_2)/(n_1 + n_2) = (3 - 2.5)/(3 + 2.5)$, the same $1/11$.

**Answers: $\Gamma = 0.09091$, $\tau = 1.091$.**

### (b) The fields at the interface

At $y = 0$ and $t = 0$ the incident field is $12\,\hat x\ \mathrm{V/m}$, which is also its phasor there. Scale it:

$$
E_{r,x} = \Gamma\times12 = 1.091\ \mathrm{V/m},\qquad E_{t,x} = \tau\times12 = 13.09\ \mathrm{V/m}.
$$

For the magnetic fields, give each wave its own travel direction:

- incident, toward $-\hat y$: $\mathbf{H}_i = (-\hat y)\times(12\,\hat x)/\eta_1 = +\hat z\,95.49\ \mathrm{mA/m}$;
- reflected, toward $+\hat y$: $\mathbf{H}_r = (+\hat y)\times(1.091\,\hat x)/\eta_1 = -\hat z\,8.681\ \mathrm{mA/m}$;
- transmitted, toward $-\hat y$: $\mathbf{H}_t = (-\hat y)\times(13.09\,\hat x)/\eta_2 = +\hat z\,86.81\ \mathrm{mA/m}$.

So $H_{r,z} = -8.681\ \mathrm{mA/m}$, which is $-\Gamma$ times the incident $95.49$: the reflected $\mathbf{E}$ keeps the incident sign, the reflected $\mathbf{H}$ flips, because the travel reversed. Check: $95.49 - 8.681 = 86.81$, the transmitted value, so the tangential $\mathbf{H}$ is continuous as it must be.

<figure class="ece-fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 340" width="640" height="340" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:14px"><defs><marker id="ri-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><rect x="20" y="175" width="600" height="160" fill="var(--accent2)" opacity="0.08"/><line x1="20" y1="175" x2="620" y2="175" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><text x="30" y="22" text-anchor="start" fill="currentColor" style="font-size:14px;">region 1 (y &gt; 0): ε<tspan dy="4" font-size="11">r</tspan><tspan dy="-4">&#160;= 9,&#160; η</tspan><tspan dy="4" font-size="11">1</tspan><tspan dy="-4">&#160;= 125.7 Ω</tspan></text><text x="30" y="328" text-anchor="start" fill="currentColor" style="font-size:14px;">region 2 (y &lt; 0): ε<tspan dy="4" font-size="11">r</tspan><tspan dy="-4">&#160;= 6.25,&#160; η</tspan><tspan dy="4" font-size="11">2</tspan><tspan dy="-4">&#160;= 150.8 Ω</tspan></text><text x="612" y="167" text-anchor="end" fill="var(--muted)" style="font-size:12px;">interface y = 0</text><line x1="150" y1="60" x2="150" y2="165" stroke="var(--muted)" stroke-width="2" marker-end="url(#ri-ah)" stroke-linecap="round"/><text x="150" y="52" text-anchor="middle" fill="currentColor" style="font-size:13px;">incident, toward −y</text><line x1="164" y1="110" x2="224" y2="110" stroke="var(--accent)" stroke-width="2.4" marker-end="url(#ri-ah)" stroke-linecap="round"/><text x="194" y="100" text-anchor="middle" fill="var(--accent)" style="font-size:13px;">E = 12 V/m</text><circle cx="180" cy="135" r="8" fill="none" stroke="var(--accent2)" stroke-width="1.8"/><circle cx="180" cy="135" r="2.6" fill="var(--accent2)"/><text x="194" y="140" text-anchor="start" fill="var(--accent2)" style="font-size:13px;">H<tspan dy="4" font-size="11">z</tspan><tspan dy="-4">&#160;= 95.5 mA/m</tspan></text><line x1="340" y1="165" x2="340" y2="60" stroke="var(--muted)" stroke-width="2" marker-end="url(#ri-ah)" stroke-linecap="round"/><text x="340" y="52" text-anchor="middle" fill="currentColor" style="font-size:13px;">reflected, toward +y</text><line x1="354" y1="110" x2="378" y2="110" stroke="var(--accent)" stroke-width="2.4" marker-end="url(#ri-ah)" stroke-linecap="round"/><text x="386" y="114" text-anchor="start" fill="var(--accent)" style="font-size:13px;">E = ΓE₀ = 1.09 V/m</text><circle cx="362" cy="140" r="8" fill="none" stroke="var(--accent2)" stroke-width="1.8"/><line x1="357" y1="135" x2="367" y2="145" stroke="var(--accent2)" stroke-width="1.8" stroke-linecap="round"/><line x1="357" y1="145" x2="367" y2="135" stroke="var(--accent2)" stroke-width="1.8" stroke-linecap="round"/><text x="376" y="145" text-anchor="start" fill="var(--accent2)" style="font-size:13px;">H<tspan dy="4" font-size="11">z</tspan><tspan dy="-4">&#160;= −8.68 mA/m</tspan></text><line x1="250" y1="185" x2="250" y2="300" stroke="var(--muted)" stroke-width="2" marker-end="url(#ri-ah)" stroke-linecap="round"/><text x="264" y="298" text-anchor="start" fill="currentColor" style="font-size:13px;">transmitted, toward −y</text><line x1="264" y1="215" x2="330" y2="215" stroke="var(--accent)" stroke-width="2.4" marker-end="url(#ri-ah)" stroke-linecap="round"/><text x="338" y="220" text-anchor="start" fill="var(--accent)" style="font-size:13px;">E = τE₀ = 13.09 V/m</text><circle cx="280" cy="245" r="8" fill="none" stroke="var(--accent2)" stroke-width="1.8"/><circle cx="280" cy="245" r="2.6" fill="var(--accent2)"/><text x="294" y="250" text-anchor="start" fill="var(--accent2)" style="font-size:13px;">H<tspan dy="4" font-size="11">z</tspan><tspan dy="-4">&#160;= 86.8 mA/m</tspan></text><line x1="572" y1="100" x2="612" y2="100" stroke="currentColor" stroke-width="1.5" marker-end="url(#ri-ah)" stroke-linecap="round"/><text x="620" y="105" text-anchor="start" fill="currentColor" style="font-size:14px;font-style:italic;">x</text><line x1="572" y1="100" x2="572" y2="60" stroke="currentColor" stroke-width="1.5" marker-end="url(#ri-ah)" stroke-linecap="round"/><text x="572" y="54" text-anchor="middle" fill="currentColor" style="font-size:14px;font-style:italic;">y</text><circle cx="572" cy="100" r="8" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="572" cy="100" r="2.6" fill="currentColor"/><text x="572" y="124" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">z out of page</text></svg><figcaption><strong>The three waves of this variant at the interface, at <i>t</i> = 0.</strong> All three <b>E</b> point along +<i>x</i> (Γ &gt; 0). Each <b>H</b> = <b>û</b> × <b>E</b>/η follows its own travel direction: +<i>z</i> (dot, out of the page) for the two waves going down, −<i>z</i> (cross) for the reflected wave going up.</figcaption></figure>

**Answers: $E_{r,x} = 1.091\ \mathrm{V/m}$, $E_{t,x} = 13.09\ \mathrm{V/m}$, $H_{r,z} = -8.681\ \mathrm{mA/m}$.**

### (c) Transmitted power

With real impedances, a fraction $\Gamma^2$ of the incident power reflects:

$$
\Gamma^2 = \frac{1}{121} = 0.008264,\qquad 1 - \Gamma^2 = 0.9917 = 99.17\ \%.
$$

In numbers: $\langle S_i\rangle = E_0^2/2\eta_1 = 144/(2\times125.7) = 573.0\ \mathrm{mW/m^2}$, $\langle S_r\rangle = \Gamma^2\times573.0 = 4.735\ \mathrm{mW/m^2}$, and

$$
\lvert\langle S_t\rangle\rvert = \frac{(\tau E_0)^2}{2\eta_2} = \frac{13.09^2}{2\times150.8} = 568.2\ \mathrm{mW/m^2},
$$

and $4.735 + 568.2 = 573.0$: the books balance. The transmitted wave travels toward $-\hat y$, so the signed component is negative.

Note that $\tau^2 = 1.190$ is *not* the transmitted fraction: the transmitted wave lives in a medium with a different $\eta$. The fraction is $\tau^2\eta_1/\eta_2 = 1.190\times125.7/150.8 = 0.9917$.

**Answers: $99.17\ \%$ transmitted, $\langle S_{t,y}\rangle = -568.2\ \mathrm{mW/m^2}$.**

### (d) The sign of the reflected E

$\tilde E_r(0) = \Gamma\,\tilde E_i(0)$ with a real, positive $\Gamma = 0.09091$, because $\eta_2 = 150.8\ \Omega$ exceeds $\eta_1 = 125.7\ \Omega$. So the reflected $\mathbf{E}$ points the same way as the incident $\mathbf{E}$ at every instant.

The other options: a $90^\circ$ shift needs a complex $\Gamma$, which two lossless media cannot give. No reflection needs $\eta_2 = \eta_1$. "Opposite" would need $\eta_2 \lt \eta_1$; it is the reflected $\mathbf{H}$, not $\mathbf{E}$, that is inverted here.

**Answer: it points the same way as the incident $\mathbf{E}$ at every instant.**

### (e) The perfect conductor

A perfect conductor has $\eta_2 = 0$, so $\Gamma = -1$ and $\tau = 0$. The reflected $\mathbf{E}$ cancels the incident one at the wall, and the reflected $\mathbf{H}$, which carries $-\Gamma = +1$, equals the incident one. The total tangential $\mathbf{H}$ at $y = 0$ doubles:

$$
\tilde{\mathbf{H}}(0) = 2\tilde{\mathbf{H}}_i(0) = \hat z\,\frac{2\times12}{125.7} = 191.0\,\hat z\ \mathrm{mA/m}.
$$

The surface current is $\mathbf{J}_s = \hat n\times\mathbf{H}$, with $\hat n$ pointing out of the conductor into region 1. The conductor fills $y \lt 0$, so $\hat n = +\hat y$, and

$$
\tilde{\mathbf{J}}_s = \hat y\times191.0\,\hat z = 191.0\,\hat x\ \mathrm{mA/m},\qquad \mathbf{J}_s(t) = 191.0\cos(\omega t)\,\hat x\ \mathrm{mA/m}.
$$

Its amplitude is $2E_0/\eta_1 = 191.0\ \mathrm{mA/m}$; at $t = 0$ it points along $+\hat x$, parallel to the incident $\mathbf{E}$ at the surface.

The other options: $-\hat x$ is what $\hat n = -\hat y$ (into the conductor) would give. $\pm\hat z$ is the axis of $\mathbf{H}$, and $\hat n\times\mathbf{H}$ is perpendicular to $\mathbf{H}$. A surface current has no normal component.

**Answers: $\lvert\mathbf{J}_s\rvert_{\max} = 191.0\ \mathrm{mA/m}$, along $+\hat x$ at $t = 0$.**

### (f) The statements

1. **True.** Swapping $\eta_1$ and $\eta_2$ flips the sign of $\eta_2 - \eta_1$: $\Gamma = 0.09091$ becomes $-0.09091$; $\Gamma^2$ is the same.
2. **True.** $\eta = \eta_0\sqrt{3/3} = \eta_0$, so $\Gamma = 0$. Reflection depends on $\mu/\epsilon$; speed depends on $\mu\epsilon$.
3. **True.** $\hat n\times(\mathbf{H}_1 - \mathbf{H}_2) = \mathbf{J}_s = 0$. Part (b)'s check is an example.
4. **False.** $\eta_2 \gt \eta_1$ gives $\Gamma \gt 0$: the reflected $\mathbf{E}$ is in phase, as in (d). The reflected $\mathbf{H}$ is the one inverted.
5. **False.** The fraction is $\tau^2\eta_1/\eta_2 = 1 - \Gamma^2$; here $\tau^2 = 1.19$ while the fraction is $0.9917$.
6. **False.** Tangential $\mathbf{E}$ vanishes, but tangential $\mathbf{H}$ doubles to $2E_0/\eta_1$; the jump to zero inside is carried by $\mathbf{J}_s$.
7. **False.** Equal speed means equal $\mu\epsilon$, not equal $\mu/\epsilon$. Counterexample: $\epsilon_r = 1$, $\mu_r = 4$ against $\epsilon_r = 4$, $\mu_r = 1$: both $c/2$, but $\eta = 2\eta_0$ against $\eta_0/2$, so $\Gamma = \pm0.6$.
8. **True.** That is the condition $1 + \Gamma = \tau$; equal phasors give equal real fields at every $t$.
9. **True.** $\tau = 1.091 \gt 1$, because $\eta_2 \gt \eta_1$: $13.09\ \mathrm{V/m}$ against $12\ \mathrm{V/m}$.
10. **True.** $\tilde{\mathbf{H}} = \hat u\times\tilde{\mathbf{E}}/\eta$: $\tilde{\mathbf{E}}$ scales by $\Gamma$ and $\hat u$ reverses.
11. **True.** The power fraction $\tau^2\eta_1/\eta_2 = 1 - \Gamma^2$ stays at or below 1. This interface has $\tau = 1.091$ and transmits 99.17 %.
12. **False.** $\tau = 2\eta_2/(\eta_2 + \eta_1)$ exceeds 1 whenever $\eta_2 \gt \eta_1$, as here. Power is bounded, the field ratio is not.
13. **False.** $\tau = 1 + \Gamma$. The magnetic-field ratio is the one that involves $1 - \Gamma$: $\tau\eta_1/\eta_2 = 1 - \Gamma$.

**True statements: 1, 2, 3, 8, 9, 10, 11.** Tick those of them that appear among your six.

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\Gamma$ | $0.09091$ |
| (a) | $\tau$ | $1.091$ |
| (b) | $E_{r,x}$ at $y = 0$, $t = 0$ | $1.091\ \mathrm{V/m}$ |
| (b) | $E_{t,x}$ at $y = 0$, $t = 0$ | $13.09\ \mathrm{V/m}$ |
| (b) | $H_{r,z}$ at $y = 0$, $t = 0$ | $-8.681\ \mathrm{mA/m}$ |
| (c) | power transmitted | $99.17\ \%$ |
| (c) | $\langle S_{t,y}\rangle$ | $-568.2\ \mathrm{mW/m^2}$ |
| (d) | reflected $\mathbf{E}$ at the interface | same direction as the incident $\mathbf{E}$ ($0^\circ$) |
| (e) | $\lvert\mathbf{J}_s\rvert_{\max}$ | $191.0\ \mathrm{mA/m}$ |
| (e) | direction of $\mathbf{J}_s$ at $t = 0$ | $+\hat x$ |
| (f) | true statements | 1, 2, 3, 8, 9, 10, 11 (of those shown) |

## Traps

> [!trap] What this question is built to catch
> - **Swapping the regions.** Region 1 is the side the incident wave comes from; read it from the argument ($\omega t + \beta_1 y$: toward $-y$, so region 1 is $y \gt 0$). Swapping flips the sign of $\Gamma$.
> - **One $\hat u$ for all three waves.** The reflected wave travels the other way, so its $\mathbf{H}$ carries $-\Gamma$; a wrong sign on $H_{r,z}$ is the classic slip.
> - **$\tau = 1 - \Gamma$, or $\lvert\tau\rvert \le 1$.** $\tau = 1 + \Gamma$, and it exceeds 1 whenever $\eta_2 \gt \eta_1$.
> - **$\tau^2$ as the transmitted fraction.** Use $1 - \Gamma^2$, or $\tau^2\eta_1/\eta_2$.
> - **The normal into the conductor.** $\mathbf{J}_s = \hat n\times\mathbf{H}$ with $\hat n$ out of the conductor; the wrong normal reverses $\mathbf{J}_s$.
> - **Tangential $\mathbf{H} = 0$ at a perfect conductor.** It doubles; only tangential $\mathbf{E}$ vanishes.

## How the variants differ

`server.py` draws:

- **Geometry:** the interface is $x = 0$, $y = 0$ or $z = 0$; region 1 is on its positive or negative side; the incident $\mathbf{E}$ lies along one of the other two axes, with either sign and an amplitude of 2 to 20 V/m. The signed answers follow these choices: redo every cross product with this variant's axes.
- **Media:** two different lossless media from $(\epsilon_r, \mu_r)$ = (1, 1), (2.25, 1), (4, 1), (6.25, 1), (9, 1), (16, 1), (1, 4), (4, 9), (9, 4). With a magnetic medium the $n$-shortcut fails; use $\eta = \eta_0\sqrt{\mu_r/\epsilon_r}$. If $\eta_2 \lt \eta_1$, then $\Gamma \lt 0$, $\tau \lt 1$, and the answer to (d) is "opposite".
- **Matched pairs:** about one variant in ten pairs media with equal $\eta$ (air with $\epsilon_r = \mu_r = 4$ or $2.25$, or (2.25, 1) with (9, 4)). Then $\Gamma = 0$, $\tau = 1$, all the power is transmitted, and (d) is "no reflected wave", although the media differ.
- **Part (e)** always gives $\lvert\mathbf{J}_s\rvert_{\max} = 2E_0/\eta_1$ along the incident $\mathbf{E}$ at the surface; only its axis and sign change.
- **Part (f):** the same 13 statements. Only statement 9 can change its verdict: it is false when $\eta_2 \le \eta_1$ ($\tau \le 1$).

## Related

- [[3-maxwell-and-waves/25-wave-reflection-and-transmission#2-matching-tangential-e-and-h-γ-and-τ|Lecture 25 §2 Matching tangential E and H: Γ and τ]] · [[3-maxwell-and-waves/25-wave-reflection-and-transmission#3-special-cases|§3 Special cases]] · [[3-maxwell-and-waves/25-wave-reflection-and-transmission#4-power-balance|§4 Power balance]]
- [[3-maxwell-and-waves/26-standing-waves-and-radiation-pressure#4-the-mirrors-surface-current|Lecture 26 §4 The mirror's surface current]]
- [[concepts/reflection-and-transmission|Reflection and transmission coefficients]] · [[concepts/boundary-conditions|Boundary conditions]] · [[concepts/intrinsic-impedance|Intrinsic impedance]] · [[concepts/time-average-power|Time averages and average power]]
- Worked problem: [[problems/working-back-from-a-transmitted-wave|Working back from a transmitted wave]]
- Practice: [[practice/25-reflection-and-transmission#251-four-interfaces|25.1 Four interfaces]], [[practice/25-reflection-and-transmission#252-signs-at-the-interface|25.2 Signs at the interface]], [[practice/25-reflection-and-transmission#254-an-amplifying-dielectric|25.4 An amplifying dielectric]], [[practice/25-reflection-and-transmission#257-a-plane-mirror-and-its-current|25.7 A plane mirror and its current]]
- [[0-toolkit/09-lectures-21-30-summary#6-reflection-standing-waves-radiation-pressure-lectures-2526|Lectures 21–30 summary §6 Reflection, standing waves, radiation pressure]] · [[exams/exam-3|Exam 3]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
