---
title: "A parallel-plate line: impedance, fields, plate currents and power"
description: "Worked variant (seed 4295) of the PrairieLearn question `parallel-plate-line-fields`: a ceramic-filled parallel-plate line — Z₀ and v, the fields, voltage and plate charge of a backward pulse from a plate current, the sign of V/I, and the voltage and power of a sinusoidal wave."
tags: [prairielearn, worked-variant, transmission-lines, exam-3]
aliases: ["parallel-plate-line-fields"]
---

This is the PrairieLearn question `transmission-lines/parallel-plate-line-fields`. It appears in **Practice 8 · Exam-style problems, Lectures 21–30** and in the "line basics and reading a line" pool of **Practice Exam 2 · Practice exam, Lectures 21–30**. It uses [[4-transmission-lines/27-guided-tem-waves-on-transmission-lines|Lecture 27]] (the parallel-plate line, $V$ and $I$ from the fields, $Z_0$, power), with the boundary conditions at a perfect conductor from [[3-maxwell-and-waves/16-charge-conservation-displacement-current-and-maxwells-equations#4-boundary-conditions--same-for-dynamics|Lecture 16 §4]] and the phasor power of [[3-maxwell-and-waves/21-monochromatic-waves-and-phasor-notation|Lecture 21]]. This page solves one variant, seed 4295: a pulse travelling toward $-z$, with the current given on the top plate. The variants on [pl.vops.ch](https://pl.vops.ch) change the geometry, the filling and the numbers, and also the travel direction, which plate the current is given on, and which way it flows: eight sign cases.

## The variant (seed 4295)

A parallel-plate transmission line runs along $z$. Its perfectly conducting plates lie in the planes $x = 0$ (bottom) and $x = d$ (top), with $d = 1\ \mathrm{mm}$; each is $W = 5\ \mathrm{cm}$ wide along $y$. The gap is filled with a ceramic ($\epsilon_r = 16$, $\mu = \mu_0$). Because $W \gg d$, the fields between the plates are uniform, $\mathbf{E} = \hat x\,E_x$ and $\mathbf{H} = \hat y\,H_y$, and are zero outside.

<figure class="ece-fig">
<svg viewBox="0 0 430 162" width="430" style="max-width:100%" role="img" aria-label="Cross-section of the parallel-plate line: bottom plate at x = 0, top plate at x = d, width W along y, z into the page"><g fill="none" stroke="currentColor" stroke-width="1.5"><rect x="110" y="38" width="220" height="7" fill="currentColor" fill-opacity="0.35"/><rect x="110" y="98" width="220" height="7" fill="currentColor" fill-opacity="0.35"/><path d="M110 136h220M110 132v8M330 132v8M348 45v53M344 45h8M344 98h8"/><path d="M40 120V70M40 70l-4 8M40 70l4 8M40 120h50M90 120l-8-4M90 120l-8 4"/><circle cx="40" cy="120" r="7"/><path d="M35 115l10 10M45 115l-10 10"/></g><g fill="currentColor" font-size="13"><text x="214" y="154">W</text><text x="356" y="76">d</text><text x="36" y="62">x</text><text x="95" y="124">y</text><text x="4" y="146">z (into page)</text><text x="176" y="30">top plate, x = d</text><text x="166" y="121">bottom plate, x = 0</text><text x="220" y="76" text-anchor="middle">&#949;r = 16</text></g></svg>
<figcaption>The cross-section as the question draws it: x up, y across, z into the page.</figcaption>
</figure>

$V$ is the voltage of the top plate relative to the bottom plate, and $I$ is the current flowing along $+z$ in the top plate. Use $c = 3\times10^{8}\ \mathrm{m/s}$, $\eta_0 = 120\pi\ \Omega$ and $\epsilon_0 = 10^{-9}/36\pi\ \mathrm{F/m}$.

**(a)** Find the characteristic impedance of the line, $Z_0$ ($\Omega$), and the speed of waves on it, $v$ (in units of $10^{8}\ \mathrm{m/s}$).

**(b)** A single pulse travels toward $-z$. At one cross-section, at one instant, the **top plate** carries a total current of $1\ \mathrm{A}$ flowing in the $+z$ direction (spread evenly over its inner face). Find, at that cross-section and instant, the fields between the plates (signed), $H_y$ (A/m) and $E_x$ (V/m), the voltage $V$ (V), and the surface charge density on the inner face of the top plate, $\rho_s(\text{top})$ ($\mathrm{nC/m^2}$).

**(c)** For the pulse of part (b), the ratio $V/I$ equals

- It depends on which plate's current was specified.
- $+Z_0$
- $-Z_0$
- $+\eta$, the intrinsic impedance of the filling

**(d)** The pulse is replaced by a sinusoidal wave with $\tilde{\mathbf{E}} = \hat x\,60\pi\,e^{-j\beta z}\ \mathrm{V/m}$ between the plates. Find the amplitude of the voltage between the plates, $\lvert\tilde V\rvert$ (V), and the time-average power the wave carries through a cross-section of the line, $\langle P\rangle$ (W).

Try it on paper first: fix the sign of $H_y$ before you touch $E_x$.

## The plan

> [!recipe] Route
> 1. $Z_0 = \eta\,d/W$ with $\eta = \eta_0/\sqrt{\epsilon_r}$; $v = c/\sqrt{\epsilon_r}$.
> 2. Plate current → $H_y$: $\mathbf{J}_s = \hat n\times\mathbf{H}$ with $\hat n$ pointing out of the metal into the gap ($-\hat x$ on the top plate), and $I = J_sW$.
> 3. $H_y$ → $E_x$: magnitude $\eta\lvert H_y\rvert$, sign such that $\mathbf{E}\times\mathbf{H}$ points along the travel.
> 4. $V = -\int_{\text{bottom}}^{\text{top}}\mathbf{E}\cdot d\mathbf{l} = -E_xd$; $\rho_s = \hat n\cdot\mathbf{D}$ on the top plate.
> 5. Sinusoid: $\lvert\tilde V\rvert = E_0d$ and $\langle P\rangle = \lvert\tilde V\rvert^2/2Z_0$, checked against $\langle S\rangle Wd$.

## Solution

> [!warning] This question's references are not Lecture 27's
> [[4-transmission-lines/27-guided-tem-waves-on-transmission-lines#2-fields-to-v-and-i-the-telegraphers-equations|Lecture 27 §2]] takes $V = E_xd$ (the plate at $x = 0$ relative to the plate at $x = d$) and $I = H_yW$ on the plate at $x = 0$. This question measures $V$ of the **top** plate ($x = d$) relative to the bottom one, and $I$ on the **top** plate. So here $V = -E_xd$ and $I = -H_yW$. Both signs flip, so $V/I = \pm Z_0$ keeps its meaning: $+Z_0$ toward $+z$, $-Z_0$ toward $-z$. Derive each sign from the question's own definitions, not from the lecture's formulas.

### (a) Characteristic impedance and speed

The filling's intrinsic impedance and the plane-wave speed in it:

$$
\eta = \frac{\eta_0}{\sqrt{\epsilon_r}} = \frac{120\pi}{4} = 30\pi = 94.25\ \Omega,\qquad v = \frac{c}{\sqrt{\epsilon_r}} = \frac{3\times10^8}{4} = 0.75\times10^{8}\ \mathrm{m/s}.
$$

$V$ is the field times the separation, $I$ the field times the width, so $Z_0 = \lvert V/I\rvert = \eta\,d/W$ ([[4-transmission-lines/27-guided-tem-waves-on-transmission-lines#3-wave-equation-speed-and-characteristic-impedance|Lecture 27 §3]]):

$$
Z_0 = \eta\,\frac dW = 94.25\times\frac{1\ \mathrm{mm}}{50\ \mathrm{mm}} = 1.885\ \Omega.
$$

Same result from the line parameters: $\mathcal{L} = \mu_0d/W = 25.13\ \mathrm{nH/m}$, $\mathcal{C} = \epsilon W/d = 7.074\ \mathrm{nF/m}$, $Z_0 = \sqrt{\mathcal{L}/\mathcal{C}} = 1.885\ \Omega$, $v = 1/\sqrt{\mathcal{L}\mathcal{C}} = 0.75\times10^8\ \mathrm{m/s}$. A wide, thin, high-$\epsilon_r$ line has a very low $Z_0$.

**$Z_0 = 1.885\ \Omega$, $v = 0.75\times10^{8}\ \mathrm{m/s}$.**

### (b) Fields, voltage and charge of the pulse

<figure class="ece-fig">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 270" width="640" height="270" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:14px"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><rect x="150.0" y="60.0" width="300.0" height="10.0" rx="0" fill="currentColor" stroke="currentColor" stroke-width="1" opacity="0.35"/><rect x="150.0" y="190.0" width="300.0" height="10.0" rx="0" fill="currentColor" stroke="currentColor" stroke-width="1" opacity="0.35"/><text x="460.0" y="69.0" text-anchor="start" fill="currentColor" style="font-size:12px;">top plate, x = d</text><text x="460.0" y="199.0" text-anchor="start" fill="currentColor" style="font-size:12px;">bottom plate, x = 0</text><circle cx="190.0" cy="45.0" r="7.0" fill="none" stroke="var(--hi)" stroke-width="1.4"/><line x1="185.1" y1="40.1" x2="194.9" y2="49.9" stroke="var(--hi)" stroke-width="1.4" stroke-linecap="round"/><line x1="185.1" y1="49.9" x2="194.9" y2="40.1" stroke="var(--hi)" stroke-width="1.4" stroke-linecap="round"/><circle cx="190.0" cy="215.0" r="7.0" fill="none" stroke="var(--hi)" stroke-width="1.4"/><circle cx="190.0" cy="215.0" r="1.8" fill="var(--hi)" stroke="none" stroke-width="1.5"/><circle cx="300.0" cy="45.0" r="7.0" fill="none" stroke="var(--hi)" stroke-width="1.4"/><line x1="295.1" y1="40.1" x2="304.9" y2="49.9" stroke="var(--hi)" stroke-width="1.4" stroke-linecap="round"/><line x1="295.1" y1="49.9" x2="304.9" y2="40.1" stroke="var(--hi)" stroke-width="1.4" stroke-linecap="round"/><circle cx="300.0" cy="215.0" r="7.0" fill="none" stroke="var(--hi)" stroke-width="1.4"/><circle cx="300.0" cy="215.0" r="1.8" fill="var(--hi)" stroke="none" stroke-width="1.5"/><circle cx="410.0" cy="45.0" r="7.0" fill="none" stroke="var(--hi)" stroke-width="1.4"/><line x1="405.1" y1="40.1" x2="414.9" y2="49.9" stroke="var(--hi)" stroke-width="1.4" stroke-linecap="round"/><line x1="405.1" y1="49.9" x2="414.9" y2="40.1" stroke="var(--hi)" stroke-width="1.4" stroke-linecap="round"/><circle cx="410.0" cy="215.0" r="7.0" fill="none" stroke="var(--hi)" stroke-width="1.4"/><circle cx="410.0" cy="215.0" r="1.8" fill="var(--hi)" stroke="none" stroke-width="1.5"/><text x="140.0" y="49.0" text-anchor="end" fill="var(--hi)" style="font-size:11.5px;">I = 1 A along +z</text><text x="140.0" y="219.0" text-anchor="end" fill="var(--hi)" style="font-size:11.5px;">return, −z</text><text x="170.0" y="85.0" text-anchor="middle" fill="currentColor" style="font-size:16px;font-weight:600;">−</text><text x="170.0" y="186.0" text-anchor="middle" fill="currentColor" style="font-size:16px;font-weight:600;">+</text><text x="200.0" y="85.0" text-anchor="middle" fill="currentColor" style="font-size:16px;font-weight:600;">−</text><text x="200.0" y="186.0" text-anchor="middle" fill="currentColor" style="font-size:16px;font-weight:600;">+</text><text x="230.0" y="85.0" text-anchor="middle" fill="currentColor" style="font-size:16px;font-weight:600;">−</text><text x="230.0" y="186.0" text-anchor="middle" fill="currentColor" style="font-size:16px;font-weight:600;">+</text><text x="260.0" y="85.0" text-anchor="middle" fill="currentColor" style="font-size:16px;font-weight:600;">−</text><text x="260.0" y="186.0" text-anchor="middle" fill="currentColor" style="font-size:16px;font-weight:600;">+</text><text x="290.0" y="85.0" text-anchor="middle" fill="currentColor" style="font-size:16px;font-weight:600;">−</text><text x="290.0" y="186.0" text-anchor="middle" fill="currentColor" style="font-size:16px;font-weight:600;">+</text><text x="320.0" y="85.0" text-anchor="middle" fill="currentColor" style="font-size:16px;font-weight:600;">−</text><text x="320.0" y="186.0" text-anchor="middle" fill="currentColor" style="font-size:16px;font-weight:600;">+</text><text x="350.0" y="85.0" text-anchor="middle" fill="currentColor" style="font-size:16px;font-weight:600;">−</text><text x="350.0" y="186.0" text-anchor="middle" fill="currentColor" style="font-size:16px;font-weight:600;">+</text><text x="380.0" y="85.0" text-anchor="middle" fill="currentColor" style="font-size:16px;font-weight:600;">−</text><text x="380.0" y="186.0" text-anchor="middle" fill="currentColor" style="font-size:16px;font-weight:600;">+</text><text x="410.0" y="85.0" text-anchor="middle" fill="currentColor" style="font-size:16px;font-weight:600;">−</text><text x="410.0" y="186.0" text-anchor="middle" fill="currentColor" style="font-size:16px;font-weight:600;">+</text><line x1="205.0" y1="172.0" x2="205.0" y2="92.0" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#ah)" stroke-linecap="round"/><line x1="395.0" y1="172.0" x2="395.0" y2="92.0" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#ah)" stroke-linecap="round"/><text x="218.0" y="134.0" text-anchor="start" fill="var(--accent)" style="font-size:12px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">E<tspan baseline-shift="sub" style="font-size:9px">x</tspan> = 1885 V/m</text><line x1="345.0" y1="156.0" x2="255.0" y2="156.0" stroke="var(--accent2)" stroke-width="2.2" marker-end="url(#ah)" stroke-linecap="round"/><text x="300.0" y="172.0" text-anchor="middle" fill="var(--accent2)" style="font-size:12px;paint-order:stroke;stroke:var(--paper);stroke-width:3px;stroke-linejoin:round">H<tspan baseline-shift="sub" style="font-size:9px">y</tspan> = &#8722;20 A/m</text><circle cx="560.0" cy="130.0" r="9.0" fill="none" stroke="currentColor" stroke-width="1.4"/><circle cx="560.0" cy="130.0" r="1.8" fill="currentColor" stroke="none" stroke-width="1.5"/><text x="560.0" y="158.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">travel −z</text><text x="560.0" y="174.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">(out of page)</text><line x1="40.0" y1="240.0" x2="40.0" y2="196.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah)" stroke-linecap="round"/><line x1="40.0" y1="240.0" x2="84.0" y2="240.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah)" stroke-linecap="round"/><text x="40.0" y="190.0" text-anchor="middle" fill="currentColor" style="font-size:13px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">x</text><text x="92.0" y="244.0" text-anchor="start" fill="currentColor" style="font-size:13px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">y</text><circle cx="40.0" cy="240.0" r="5.0" fill="none" stroke="currentColor" stroke-width="1.4"/><line x1="36.5" y1="236.5" x2="43.5" y2="243.5" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/><line x1="36.5" y1="243.5" x2="43.5" y2="236.5" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/><text x="52.0" y="258.0" text-anchor="start" fill="var(--muted)" style="font-size:10.5px;">z into page</text><text x="300.0" y="252.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">V = V(top) − V(bottom) = −E<tspan baseline-shift="sub" style="font-size:9px">x</tspan>d = &#8722;1.885 V</text></svg>
<figcaption><strong>The pulse of part (b) at one cross-section (seed 4295).</strong> The top plate's current (⊗, into the page = +z) fixes H<sub>y</sub> through J<sub>s</sub> = n̂ × H with n̂ = −x̂ (the currents flow on the inner faces; their symbols are drawn outside the plates for room); travel toward −z (out of the page) then fixes E<sub>x</sub>, since E × H must point that way. E<sub>x</sub> &gt; 0 points from the bottom plate to the top plate, so the top plate carries the negative charge and sits at the lower potential.</figcaption>
</figure>

**$H_y$ from the plate current.** On a perfect conductor $\mathbf{J}_s = \hat n\times\mathbf{H}$, with $\hat n$ pointing out of the metal into the region with the field ([[4-transmission-lines/27-guided-tem-waves-on-transmission-lines#1-from-a-plane-wave-to-a-guided-wave|Lecture 27 §1]], table). The top plate's field is below it, so $\hat n = -\hat x$:

$$
\mathbf{J}_s = (-\hat x)\times(\hat y\,H_y) = -\hat z\,H_y .
$$

The current, $1\ \mathrm{A}$ along $+z$, is spread over $W = 0.05\ \mathrm{m}$: $J_{sz} = 1/0.05 = 20\ \mathrm{A/m}$. So $-H_y = 20$:

$$
H_y = -20\ \mathrm{A/m}.
$$

(The bottom plate, $\hat n = +\hat x$, carries $+\hat z H_y = -20\hat z\ \mathrm{A/m}$: the $1\ \mathrm{A}$ return current.)

**$E_x$ from the travel direction.** For a single wave $\lvert E_x\rvert = \eta\lvert H_y\rvert = 94.25\times20 = 1885\ \mathrm{V/m}$, and $\mathbf{E}\times\mathbf{H} = E_xH_y\,\hat z$ must point along the travel, $-\hat z$. With $H_y \lt 0$ that needs $E_x \gt 0$:

$$
E_x = +1885\ \mathrm{V/m}.
$$

**Voltage.** The top plate relative to the bottom plate, along a path straight up the gap:

$$
V = -\int_0^d E_x\,dx = -E_xd = -1885\times10^{-3} = -1.885\ \mathrm{V}.
$$

$E_x \gt 0$ points from the bottom plate to the top plate, so the top plate is at the lower potential.

**Charge.** On the top plate's inner face, $\rho_s = \hat n\cdot\mathbf{D}$ with $\hat n = -\hat x$:

$$
\rho_s(\text{top}) = -\epsilon_r\epsilon_0E_x = -16\times\frac{10^{-9}}{36\pi}\times1885 = -266.7\times10^{-9}\ \mathrm{C/m^2} = -266.7\ \mathrm{nC/m^2}.
$$

Negative charge on the top plate is where $\mathbf{E}$ ends: consistent with $E_x \gt 0$.

**$H_y = -20\ \mathrm{A/m}$, $E_x = 1885\ \mathrm{V/m}$, $V = -1.885\ \mathrm{V}$, $\rho_s(\text{top}) = -266.7\ \mathrm{nC/m^2}$.**

### (c) The sign of V/I

$I$ is the top plate's $+z$ current, $+1\ \mathrm{A}$:

$$
\frac VI = \frac{-1.885\ \mathrm{V}}{1\ \mathrm{A}} = -1.885\ \Omega = -Z_0 .
$$

A single wave toward $+z$ has $V/I = +Z_0$; toward $-z$, $V/I = -Z_0$ ([[4-transmission-lines/27-guided-tem-waves-on-transmission-lines#3-wave-equation-speed-and-characteristic-impedance|Lecture 27 §3]], trap box). The options:

- *It depends on which plate's current was specified*: no, the plates always carry equal and opposite currents, and $I$ is defined on the top plate either way. Wrong.
- *$+Z_0$*: that belongs to a wave toward $+z$. Wrong.
- *$-Z_0$*: **correct**.
- *$+\eta$*: $\eta$ is the ratio of the fields, $E/H$. The ratio of $V = Ed$ to $I = HW$ is $\eta d/W = Z_0$ in size. Wrong.

The power $VI = (-1.885)(1) = -1.885\ \mathrm{W}$: $1.885\ \mathrm{W}$ flows toward $-z$, with the pulse.

**$V/I = -Z_0$.**

### (d) The sinusoidal wave

$e^{-j\beta z}$ is a wave toward $+z$ with field amplitude $E_0 = 60\pi\ \mathrm{V/m}$. The voltage amplitude is the field amplitude times the gap:

$$
\lvert\tilde V\rvert = E_0d = 60\pi\times10^{-3} = 0.1885\ \mathrm{V}.
$$

For one wave, $\langle P\rangle = \lvert\tilde V\rvert^2/2Z_0$ ([[4-transmission-lines/27-guided-tem-waves-on-transmission-lines#7-power-on-the-line|Lecture 27 §7]]):

$$
\langle P\rangle = \frac{0.1885^2}{2\times1.885} = 9.425\times10^{-3}\ \mathrm{W}.
$$

Check with the fields: $\langle S\rangle = E_0^2/2\eta = (60\pi)^2/(2\times30\pi) = 60\pi = 188.5\ \mathrm{W/m^2}$, uniform over the gap's cross-section $Wd = 5\times10^{-5}\ \mathrm{m^2}$: $188.5\times5\times10^{-5} = 9.425\times10^{-3}\ \mathrm{W}$.

**$\lvert\tilde V\rvert = 0.1885\ \mathrm{V}$, $\langle P\rangle = 0.009425\ \mathrm{W}$.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $Z_0$ | $1.885\ \Omega$ |
| (a) | $v$ | $0.75\times10^{8}\ \mathrm{m/s}$ |
| (b) | $H_y$ | $-20\ \mathrm{A/m}$ |
| (b) | $E_x$ | $1885\ \mathrm{V/m}$ |
| (b) | $V$ | $-1.885\ \mathrm{V}$ |
| (b) | $\rho_s(\text{top})$ | $-266.7\ \mathrm{nC/m^2}$ |
| (c) | $V/I$ | $-Z_0$ |
| (d) | $\lvert\tilde V\rvert$ | $0.1885\ \mathrm{V}$ |
| (d) | $\langle P\rangle$ | $0.009425\ \mathrm{W}$ |

## Traps

> [!trap] Where this question takes points
> - $Z_0 = \eta\,d/W$: separation over width, not $W/d$.
> - The normal in $\mathbf{J}_s = \hat n\times\mathbf{H}$ points out of the metal into the field region: $-\hat x$ on the top plate, $+\hat x$ on the bottom one. The wrong normal flips $H_y$.
> - Three signs to keep apart: which plate the current is given on, which way it flows, and which way the pulse travels. Fix $H_y$ from the plate, then $E_x$ from the travel.
> - $V$ here is top relative to bottom, $V = -E_xd$. Copying Lecture 27's $V = E_xd$ gives the wrong sign.
> - The plate charge follows $E_x$, not the current: $\rho_s(\text{top}) = -\epsilon E_x$.
> - $V/I = \pm Z_0$ by the travel direction, never $\eta$.

## How the variants differ

`server.py` draws:

- $(W, d)$ from nine pairs between $(50\ \mathrm{cm}, 10\ \mathrm{mm})$ and $(4\ \mathrm{cm}, 1\ \mathrm{mm})$; the filling from air, polyethylene ($2.25$), a dielectric ($4$), a ceramic ($9$ or $16$).
- The **travel direction** $\pm z$, the **plate** the current is given on (top or bottom) and the **direction** of that current ($\pm z$): eight sign cases. The size is 0.5, 1, 2, 4 or 5 A.
- The sinusoid's amplitude $E_0 = 30\pi$, $60\pi$, $120\pi$ or $240\pi\ \mathrm{V/m}$.
- The four options of (c) are shuffled.

What changes in the method:

- Current given on the **bottom** plate: use $\hat n = +\hat x$, so $J_{sz} = +H_y$. The top plate's current $I$ is then minus the given one.
- Travel toward **$+z$**: $E_x$ has the same sign as $H_y$, and $V/I = +Z_0$.
- Whatever the case, $V = -E_xd$ and $\rho_s(\text{top}) = -\epsilon E_x$; and $V/I$ is $+Z_0$ or $-Z_0$ by the travel alone.

## Related

- [[4-transmission-lines/27-guided-tem-waves-on-transmission-lines#1-from-a-plane-wave-to-a-guided-wave|Lecture 27 §1: plate charges and currents]] and [[4-transmission-lines/27-guided-tem-waves-on-transmission-lines#2-fields-to-v-and-i-the-telegraphers-equations|§2: fields to V and I]]
- [[4-transmission-lines/27-guided-tem-waves-on-transmission-lines#3-wave-equation-speed-and-characteristic-impedance|Lecture 27 §3: speed, Z₀ and the sign of V/I]] and [[4-transmission-lines/27-guided-tem-waves-on-transmission-lines#7-power-on-the-line|§7: power on the line]]
- Worked problem: [[problems/a-backward-pulse-on-a-parallel-plate-line|A backward pulse on a parallel-plate line]]
- Concepts: [[concepts/characteristic-impedance|Characteristic impedance]], [[concepts/boundary-conditions|Boundary conditions]], [[concepts/intrinsic-impedance|Intrinsic impedance]], [[concepts/poynting-vector|Poynting vector]]
- Practice: [[practice/27-transmission-line-basics#273-charges-and-currents-on-turned-plates|27.3 Charges and currents on turned plates]], [[practice/27-transmission-line-basics#279-a-pulse-on-a-coax|27.9 A pulse on a coax]]
- Past paper: [[exams/e3-sp19#2-a-parallel-plate-line-20-points|SP19 Exam 3 #2]]
- [[0-toolkit/09-lectures-21-30-summary#7-transmission-lines-lecture-27|Lectures 21–30 summary §7: transmission lines]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
