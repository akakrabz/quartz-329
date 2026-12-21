---
title: "Coaxial cable with two dielectric layers"
description: "Worked variant (seed 4993) of the PrairieLearn question `coax-two-layer`: D, E, the outer conductor's charge, V(a) − V(b) and the capacitance per unit length of a coax with two dielectric layers."
tags: [prairielearn, worked-variant, electrostatics, exam-1]
aliases: ["coax-two-layer"]
---

This is the PrairieLearn question `electrostatics/coax-two-layer`. It appears in **Practice 2 · Electrostatics problems (Lectures 1–10)** and in **Practice Exam 3 · Final practice exam**, where it is one of five questions the "Lectures 1–10" slot can draw. It uses Gauss's law with a cylinder ([[1-electrostatics/03-gauss-law-at-work#3a-infinite-line-charge-cylindrical|Lecture 3 §3a]]), $\mathbf{D}$ and the conductor rules ([[1-electrostatics/08-conductors-dielectrics-and-polarization|Lecture 8]]), dielectric layers ([[1-electrostatics/09-static-fields-in-dielectric-media|Lecture 9]]) and the coax capacitance ([[1-electrostatics/10-capacitance-and-conductance#3-the-coaxial-cable|Lecture 10 §3]]). This page solves one variant, seed 4993. The variants on [pl.vops.ch](https://pl.vops.ch) have different radii, permittivities and line charge, and in some of them the inner layer has the higher permittivity, so $\mathbf{E}$ jumps up at the interface instead of down. The method is the same.

## The variant (seed 4993)

A long coaxial cable has an inner conductor of radius $a = 2\ \mathrm{mm}$, an outer conductor of inner radius $b = 15\ \mathrm{mm}$, and a dielectric interface at $r = c = 5\ \mathrm{mm}$:

$$
\epsilon_1 = 2\,\epsilon_0\ \ (a < r < c),\qquad \epsilon_2 = 4\,\epsilon_0\ \ (c < r < b).
$$

The inner conductor carries a charge per unit length $+\lambda = 2\ \mathrm{nC/m}$; the outer conductor carries the return charge. Use $\epsilon_0 = 8.854\times10^{-12}\ \mathrm{F/m}$.

**(a)** Magnitude of the electric flux density at $r = 3.5\ \mathrm{mm}$ (inside layer 1): $\lvert\mathbf{D}\rvert$ in $\mathrm{nC/m^2}$.

**(b)** Magnitude of the electric field at $r = 10\ \mathrm{mm}$ (inside layer 2): $\lvert\mathbf{E}\rvert$ in $\mathrm{V/m}$.

**(c)** Charge per unit length on the (inner surface of the) outer conductor: $\lambda_{\text{outer}}$ in $\mathrm{nC/m}$.

**(d)** The potential difference $V(a) - V(b)$ between the conductors, in $\mathrm{V}$.

**(e)** The capacitance per unit length of the cable: $\mathcal{C}$ in $\mathrm{pF/m}$.

Each box accepts answers within 1%. Try it yourself before reading on.

## The plan

> [!recipe] Charge given: Gauss first, then layer by layer
> 1. Gauss's law on a coaxial cylinder of radius $r$ gives $D_r = \lambda/(2\pi r)$. It holds in **both** layers, because $\mathbf{D}$ counts free charge only.
> 2. Divide by the local permittivity for $\mathbf{E}$: $\epsilon_1$ for $r < c$, $\epsilon_2$ for $r > c$.
> 3. $\mathbf{E} = 0$ inside the outer conductor's metal, so a cylinder inside the metal encloses zero net charge: $\lambda_{\text{outer}} = -\lambda$.
> 4. Integrate $E_r$ from $a$ to $b$, split at $c$, for $V(a) - V(b)$. It must come out positive (from $+$ to $-$).
> 5. $\mathcal{C} = \lambda/[V(a)-V(b)]$. Check it as two layer capacitances in series.

## Solution

<figure class="ece-fig">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300" width="640" height="300" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:13px"><defs><marker id="ahc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><circle cx="150" cy="160" r="129.6" fill="var(--muted)" fill-opacity="0.55" stroke="currentColor" stroke-width="1.2"/><circle cx="150" cy="160" r="120.0" fill="var(--accent2)" fill-opacity="0.18" stroke="currentColor" stroke-width="1.2"/><circle cx="150" cy="160" r="40.0" fill="var(--accent)" fill-opacity="0.30" stroke="currentColor" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="150" cy="160" r="16.0" fill="var(--muted)" stroke="currentColor" stroke-width="1.2"/><text x="150.0" y="164.5" text-anchor="middle" fill="currentColor" style="font-size:12px;font-weight:600;">+λ</text><line x1="166.0" y1="160.0" x2="270.0" y2="160.0" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><line x1="166.0" y1="155.0" x2="166.0" y2="165.0" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/><text x="172.0" y="152.0" text-anchor="middle" fill="currentColor" style="font-size:13px;font-style:italic;font-weight:600;">a</text><line x1="190.0" y1="155.0" x2="190.0" y2="165.0" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/><text x="196.0" y="152.0" text-anchor="middle" fill="currentColor" style="font-size:13px;font-style:italic;font-weight:600;">c</text><line x1="270.0" y1="155.0" x2="270.0" y2="165.0" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/><text x="263.0" y="152.0" text-anchor="middle" fill="currentColor" style="font-size:13px;font-style:italic;font-weight:600;">b</text><text x="190.0" y="230.0" text-anchor="middle" fill="var(--accent2)" style="font-size:12px;font-weight:600;">ε₂ = 4ε₀</text><text x="150.0" y="190.0" text-anchor="middle" fill="var(--accent)" style="font-size:11px;font-weight:600;">ε₁ = 2ε₀</text><text x="150.0" y="22.0" text-anchor="middle" fill="currentColor" style="font-size:12px;font-weight:600;">cross-section (to scale)</text><text x="150.0" y="294.0" text-anchor="middle" fill="currentColor" style="font-size:11px;">−λ on the inner face of the outer conductor</text><line x1="360.0" y1="250.0" x2="607.5" y2="250.0" stroke="currentColor" stroke-width="1.3" marker-end="url(#ahc)" stroke-linecap="round"/><text x="615.5" y="254.0" text-anchor="start" fill="currentColor" style="font-size:13px;font-style:italic;">r</text><line x1="360.0" y1="256.0" x2="360.0" y2="32.0" stroke="currentColor" stroke-width="1.3" marker-end="url(#ahc)" stroke-linecap="round"/><text x="366.0" y="30.0" text-anchor="start" fill="currentColor" style="font-size:12px;">|E| (V/m)</text><line x1="390.0" y1="250.0" x2="390.0" y2="50.0" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3" opacity="0.6" stroke-linecap="round"/><text x="390.0" y="266.0" text-anchor="middle" fill="currentColor" style="font-size:11px;">a = 2</text><line x1="435.0" y1="250.0" x2="435.0" y2="50.0" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3" opacity="0.6" stroke-linecap="round"/><text x="435.0" y="266.0" text-anchor="middle" fill="currentColor" style="font-size:11px;">c = 5</text><line x1="585.0" y1="250.0" x2="585.0" y2="50.0" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3" opacity="0.6" stroke-linecap="round"/><text x="585.0" y="266.0" text-anchor="middle" fill="currentColor" style="font-size:11px;">b = 15</text><text x="603.0" y="280.0" text-anchor="end" fill="currentColor" style="font-size:11px;">mm</text><line x1="356.0" y1="205.6" x2="360.0" y2="205.6" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/><text x="353.0" y="209.6" text-anchor="end" fill="currentColor" style="font-size:10px;">2000</text><line x1="356.0" y1="161.1" x2="360.0" y2="161.1" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/><text x="353.0" y="165.1" text-anchor="end" fill="currentColor" style="font-size:10px;">4000</text><line x1="356.0" y1="116.7" x2="360.0" y2="116.7" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/><text x="353.0" y="120.7" text-anchor="end" fill="currentColor" style="font-size:10px;">6000</text><line x1="356.0" y1="72.2" x2="360.0" y2="72.2" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/><text x="353.0" y="76.2" text-anchor="end" fill="currentColor" style="font-size:10px;">8000</text><path d="M390.0,50.3 L390.8,55.1 L391.5,59.8 L392.2,64.2 L393.0,68.4 L393.8,72.5 L394.5,76.3 L395.2,80.0 L396.0,83.6 L396.8,87.0 L397.5,90.2 L398.2,93.4 L399.0,96.4 L399.8,99.3 L400.5,102.1 L401.2,104.7 L402.0,107.3 L402.8,109.8 L403.5,112.3 L404.2,114.6 L405.0,116.8 L405.8,119.0 L406.5,121.1 L407.2,123.2 L408.0,125.2 L408.8,127.1 L409.5,129.0 L410.2,130.8 L411.0,132.5 L411.8,134.2 L412.5,135.9 L413.2,137.5 L414.0,139.0 L414.8,140.6 L415.5,142.0 L416.2,143.5 L417.0,144.9 L417.8,146.2 L418.5,147.6 L419.2,148.9 L420.0,150.1 L420.8,151.4 L421.5,152.6 L422.2,153.7 L423.0,154.9 L423.8,156.0 L424.5,157.1 L425.2,158.2 L426.0,159.2 L426.8,160.2 L427.5,161.2 L428.2,162.2 L429.0,163.2 L429.8,164.1 L430.5,165.0 L431.2,165.9 L432.0,166.8 L432.8,167.6 L433.5,168.5 L434.2,169.3 L435.0,170.1" fill="none" stroke="var(--accent)" stroke-width="2.4" stroke-linejoin="round"/><path d="M435.0,210.1 L437.5,211.3 L440.0,212.6 L442.5,213.7 L445.0,214.8 L447.5,215.8 L450.0,216.7 L452.5,217.6 L455.0,218.5 L457.5,219.3 L460.0,220.0 L462.5,220.8 L465.0,221.5 L467.5,222.1 L470.0,222.8 L472.5,223.4 L475.0,223.9 L477.5,224.5 L480.0,225.0 L482.5,225.5 L485.0,226.0 L487.5,226.5 L490.0,227.0 L492.5,227.4 L495.0,227.8 L497.5,228.2 L500.0,228.6 L502.5,229.0 L505.0,229.3 L507.5,229.7 L510.0,230.0 L512.5,230.4 L515.0,230.7 L517.5,231.0 L520.0,231.3 L522.5,231.6 L525.0,231.8 L527.5,232.1 L530.0,232.4 L532.5,232.6 L535.0,232.9 L537.5,233.1 L540.0,233.4 L542.5,233.6 L545.0,233.8 L547.5,234.0 L550.0,234.2 L552.5,234.4 L555.0,234.6 L557.5,234.8 L560.0,235.0 L562.5,235.2 L565.0,235.4 L567.5,235.6 L570.0,235.7 L572.5,235.9 L575.0,236.1 L577.5,236.2 L580.0,236.4 L582.5,236.5 L585.0,236.7" fill="none" stroke="var(--accent2)" stroke-width="2.4" stroke-linejoin="round"/><line x1="435.0" y1="170.1" x2="435.0" y2="210.1" stroke="var(--hi)" stroke-width="1.6" stroke-dasharray="2 3" stroke-linecap="round"/><text x="443.0" y="172.1" text-anchor="start" fill="var(--hi)" style="font-size:11px;">E halves at r = c:</text><text x="443.0" y="186.1" text-anchor="start" fill="var(--hi)" style="font-size:11px;">ε doubles, D is continuous</text><circle cx="412.5" cy="135.9" r="3.5" fill="var(--hi)" stroke="none"/><text x="421.5" y="139.9" text-anchor="start" fill="currentColor" style="font-size:11px;">5136 V/m at r = 3.5 mm</text><circle cx="510.0" cy="230.0" r="3.5" fill="var(--hi)" stroke="none"/><line x1="510.0" y1="225.0" x2="516.0" y2="212.0" stroke="currentColor" stroke-width="0.9" stroke-linecap="round"/><text x="534.0" y="208.0" text-anchor="middle" fill="currentColor" style="font-size:11px;">898.8 V/m at r = 10 mm: part (b)</text></svg>
<figcaption><strong>The seed-4993 cable.</strong> Left: the two layers drawn to scale. Right: |E| = λ/(2πεr) falls as 1/r in each layer and halves at the interface, because D = λ/(2πr) is continuous there while ε doubles. The voltage V(a) − V(b) is the area under this curve from a to b.</figcaption>
</figure>

### (a) $\lvert\mathbf{D}\rvert$ at $r = 3.5$ mm

The cable is long and round, so $\mathbf{D}$ points along $\hat{r}$ and depends only on $r$. Take a coaxial cylinder of radius $r$ and length $L$ with $a < r < b$. The end caps carry no flux, and the side has area $2\pi rL$. The free charge inside is $\lambda L$ (the dielectrics hold no free charge). Gauss's law:

$$
D_r\,(2\pi rL) = \lambda L \quad\Longrightarrow\quad \mathbf{D} = \hat{r}\,\frac{\lambda}{2\pi r}.
$$

No $\epsilon$ appears: the same formula holds in both layers. At $r = 3.5\ \mathrm{mm}$:

$$
\lvert\mathbf{D}\rvert = \frac{2\times10^{-9}\ \mathrm{C/m}}{2\pi\,(3.5\times10^{-3}\ \mathrm{m})} = 9.095\times10^{-8}\ \mathrm{C/m^2}.
$$

**(a) $\lvert\mathbf{D}\rvert = 90.95\ \mathrm{nC/m^2}$.**

### (b) $\lvert\mathbf{E}\rvert$ at $r = 10$ mm

$r = 10\ \mathrm{mm}$ is in layer 2, where $\epsilon_2 = 4\epsilon_0$. Divide $D_r$ by that permittivity:

$$
E_r = \frac{D_r}{\epsilon_2} = \frac{\lambda}{2\pi\epsilon_2 r} = \frac{2\times10^{-9}}{2\pi\,(4\times8.854\times10^{-12})(10\times10^{-3})}\ \mathrm{V/m}.
$$

A useful number for the rest of the problem is $\lambda/(2\pi\epsilon_0) = 35.95\ \mathrm{V}$. Then $E_r = 35.95/(4\times0.010) = 898.8\ \mathrm{V/m}$.

**(b) $\lvert\mathbf{E}\rvert = 898.8\ \mathrm{V/m}$.**

The figure shows the whole profile. At $r = c$ the normal component $D_r$ is continuous (no free charge on the interface), so $E_r$ drops by $\epsilon_2/\epsilon_1 = 2$: from $3595\ \mathrm{V/m}$ just inside layer 1 to $1798\ \mathrm{V/m}$ just inside layer 2.

### (c) Charge on the outer conductor

Take a Gaussian cylinder whose side lies inside the metal of the outer conductor. There $\mathbf{E} = 0$, so $\mathbf{D} = 0$, and the enclosed net charge per unit length must be zero. It encloses $+\lambda$ on the inner conductor and whatever sits on the inner face of the outer conductor. So that face carries $-\lambda$.

**(c) $\lambda_{\text{outer}} = -2\ \mathrm{nC/m}$** (negative: it is the return charge).

### (d) $V(a) - V(b)$

Going from $a$ to $b$ along $\hat{r}$ we move with the field, so the potential falls: $V(a) - V(b) = \int_a^b E_r\,dr$, a positive number. Split the integral at $c$, because $E_r$ has a different formula in each layer:

$$
V(a) - V(b) = \int_a^c\frac{\lambda\,dr}{2\pi\epsilon_1 r} + \int_c^b\frac{\lambda\,dr}{2\pi\epsilon_2 r}
= \frac{\lambda}{2\pi\epsilon_0}\left[\frac{\ln(c/a)}{2} + \frac{\ln(b/c)}{4}\right].
$$

With $\ln(c/a) = \ln 2.5 = 0.9163$ and $\ln(b/c) = \ln 3 = 1.0986$:

$$
V(a) - V(b) = 35.95\ \mathrm{V}\times\left[0.4581 + 0.2747\right] = 16.47\ \mathrm{V} + 9.87\ \mathrm{V} = 26.34\ \mathrm{V}.
$$

The thin inner layer takes most of the voltage: the field is strongest there, because it is close to the axis and has the lower $\epsilon$.

**(d) $V(a) - V(b) = 26.34\ \mathrm{V}$.**

### (e) Capacitance per unit length

$\mathcal{C}$ is the charge per unit length over the voltage between the conductors:

$$
\mathcal{C} = \frac{\lambda}{V(a)-V(b)} = \frac{2\times10^{-9}\ \mathrm{C/m}}{26.34\ \mathrm{V}} = 7.592\times10^{-11}\ \mathrm{F/m}.
$$

Check: the field crosses the two layers one after the other, so they are capacitors in series. Each layer alone is a coax: $\mathcal{C}_1 = 2\pi\epsilon_1/\ln(c/a) = 121.4\ \mathrm{pF/m}$ and $\mathcal{C}_2 = 2\pi\epsilon_2/\ln(b/c) = 202.6\ \mathrm{pF/m}$. Then $1/\mathcal{C} = 1/121.4 + 1/202.6$, so $\mathcal{C} = 75.92\ \mathrm{pF/m}$, the same number.

**(e) $\mathcal{C} = 75.92\ \mathrm{pF/m}$.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\lvert\mathbf{D}\rvert$ at $r = 3.5$ mm | $90.95\ \mathrm{nC/m^2}$ |
| (b) | $\lvert\mathbf{E}\rvert$ at $r = 10$ mm | $898.8\ \mathrm{V/m}$ |
| (c) | $\lambda_{\text{outer}}$ | $-2\ \mathrm{nC/m}$ |
| (d) | $V(a) - V(b)$ | $26.34\ \mathrm{V}$ |
| (e) | $\mathcal{C}$ | $75.92\ \mathrm{pF/m}$ |

## Traps

> [!trap] What this question is built to catch
> - **Putting an $\epsilon$ into $\mathbf{D}$.** $D_r = \lambda/2\pi r$ in both layers. Dividing by $\epsilon_1$ in (a) gives a number in the wrong units and the wrong size.
> - **Using the wrong layer's $\epsilon$ for $\mathbf{E}$.** Check which side of $r = c$ the point is on. In (b) it is layer 2, so $4\epsilon_0$.
> - **Giving $\lambda_{\text{outer}}$ as $+\lambda$, or as zero.** The box wants the signed charge on the inner face of the outer conductor: $-\lambda$.
> - **Integrating across both layers with one $\epsilon$,** for example $(\lambda/2\pi\epsilon_1)\ln(b/a)$. Split the integral at $c$.
> - **A negative voltage or capacitance.** Integrate from the positive conductor to the negative one; $\mathcal{C}$ is always positive.
> - **Adding the layer capacitances.** Layers crossed one after the other are in series: add $1/\mathcal{C}$, not $\mathcal{C}$.

## How the variants differ

`server.py` draws:

- $a \in \{0.5, 1, 1.5, 2\}$ mm, $c = a\times\{2, 2.5, 3\}$, $b = c\times\{1.5, 2, 3\}$;
- two different relative permittivities from $\{1, 2, 2.2, 3, 4, 5, 6\}$, in random order, so either layer can have the higher $\epsilon$;
- $\lambda \in \{1, 2, 4, 5, 8, 10\}$ nC/m.

Part (a) always asks for $\lvert\mathbf{D}\rvert$ at the middle of layer 1, $r = (a+c)/2$, and part (b) for $\lvert\mathbf{E}\rvert$ at the middle of layer 2, $r = (c+b)/2$. Nothing else changes: (c) is always $-\lambda$, and (d) and (e) always follow the same two-term formula. When $\epsilon_1 > \epsilon_2$, $E_r$ jumps *up* at $r = c$, and the outer layer can take the larger share of the voltage.

## Related

- [[1-electrostatics/03-gauss-law-at-work#3a-infinite-line-charge-cylindrical|Lecture 3 §3a: the cylindrical Gaussian surface]]
- [[1-electrostatics/08-conductors-dielectrics-and-polarization#4-the-displacement-field-d-and-gausss-law-in-matter|Lecture 8 §4: D and Gauss's law in matter]]
- [[1-electrostatics/09-static-fields-in-dielectric-media#1-the-rules|Lecture 9 §1: the rules for dielectric layers]]
- [[1-electrostatics/10-capacitance-and-conductance#3-the-coaxial-cable|Lecture 10 §3: the coaxial cable]] and [[1-electrostatics/10-capacitance-and-conductance#4-layered-dielectrics-series-and-parallel|§4: layers in series and parallel]]
- [[concepts/capacitance|Capacitance]], [[concepts/electric-flux-density|Electric flux density D]], [[concepts/conductors|Conductors in electrostatics]]
- [[problems/two-layer-coaxial-capacitor|Worked problem: two-layer coaxial capacitor]] (the same problem type with the permittivities the other way round)
- [[practice/09-static-fields-in-dielectric-media#910-sphere-shell-and-two-dielectric-layers|Practice 9.10: sphere, shell and two dielectric layers]] and [[practice/10-capacitance-and-conductance#1011-two-lossy-layers-in-series|Practice 10.11: two lossy layers in series]]
- [[exams/exam-1#problem-types-and-traps|Exam 1: problem types and traps]] (type 5, layered conductors and dielectrics)
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
