---
title: "Poisson's equation in an abrupt pn junction"
description: "Worked variant (seed 9371) of the PrairieLearn question `pn-junction-poisson`: depletion widths from neutrality, the peak field and the built-in potential of a silicon junction, and which statements about V(x) and E(x) are true."
tags: [prairielearn, worked-variant, electrostatics, poisson]
aliases: ["pn-junction-poisson"]
---

This is the PrairieLearn question `electrostatics/pn-junction-poisson`, the Lecture 7 zone of **Practice 4 · Concept checks, Lectures 1–11**. It draws on [[1-electrostatics/07-poisson-and-laplace#3-poissons-equation-where-there-is-charge|Lecture 7 §3]] (Poisson's equation through the junction), [[1-electrostatics/03-gauss-law-at-work#4-superposition-of-the-building-blocks|Lecture 3 §4]] (the field of the two charge layers) and [[1-electrostatics/06-circulation-and-boundary-conditions|Lecture 6]] (why $E_x$ is continuous at $x = 0$). This page solves one variant, seed 9371. The variants on [pl.vops.ch](https://pl.vops.ch) have different dopings, put the p side on the left or the right, and give either $W_p$ or $W_n$; the direction answer in (d) and one statement in (e) change with them.

## The variant (seed 9371)

An abrupt silicon pn junction ($\epsilon = 11.7\,\epsilon_0$, with $\epsilon_0 = 8.854\times10^{-12}\ \mathrm{F/m}$) has its metallurgical junction in the plane $x = 0$; everything varies with $x$ only. The p side ($x \gt 0$) is doped with acceptors, $N_a = 3\times10^{16}\ \mathrm{cm^{-3}}$ $(= 3\times10^{22}\ \mathrm{m^{-3}})$, and the n side ($x \lt 0$) with donors, $N_d = 10^{16}\ \mathrm{cm^{-3}}$ $(= 10^{22}\ \mathrm{m^{-3}})$.

Use the **depletion approximation**: in equilibrium (no applied voltage) the charge density is $\rho = -eN_a$ in a p-side depletion layer of width $W_p$ next to the junction, $\rho = +eN_d$ in an n-side depletion layer of width $W_n$, and $\rho = 0$ in the neutral material beyond them ($e = 1.602\times10^{-19}\ \mathrm{C}$). The depletion region is found to extend $W_p = 89.5\ \mathrm{nm}$ into the p side from the junction.

**(a)** The width of the depletion layer on the other side of the junction: $W_n =$ ___ nm.

**(b)** The largest magnitude of the electric field in the junction, $\lvert E\rvert_{\max} =$ ___ MV/m, and where it occurs:

- at the outer edge of the p-side depletion layer, $x = +W_p$
- nowhere in particular: $\lvert E\rvert$ is the same everywhere in the depletion region
- at the outer edge of the n-side depletion layer, $x = -W_n$
- in the middle of the wider depletion layer
- at the metallurgical junction, $x = 0$

**(c)** The built-in potential, $V_{\text{bi}} = V(\text{outer edge of the n layer}) - V(\text{outer edge of the p layer})$: $V_{\text{bi}} =$ ___ V.

**(d)** Inside the depletion region, the electric field points

- along $-\hat{x}$ everywhere in the depletion region
- away from the junction plane $x = 0$ on both sides
- toward the junction plane $x = 0$ from both sides
- nowhere: in equilibrium there is no electric field in the depletion region
- along $+\hat{x}$ everywhere in the depletion region

**(e)** Select **all** the true statements about this junction in the depletion approximation. PrairieLearn shows **five** of the fourteen statements below (at least one and at most four of them true), picked and ordered when the variant is made; all fourteen are judged in the solution, in the order the generator lists them.

1. $E_x$ jumps at $x = 0$ because the charge density changes sign there.
2. $E_x$ is continuous at the metallurgical junction $x = 0$.
3. Because the junction is in equilibrium, the electrostatic potential $V$ is the same in the neutral p and n regions.
4. Going from the p side to the n side, $V(x)$ increases monotonically across the depletion region.
5. In each depletion layer $V(x)$ is a parabola (quadratic in $x$).
6. Where $\rho \gt 0$ (the n-side depletion layer), $V(x)$ is concave down.
7. Where $\rho \lt 0$ (the p-side depletion layer), $V(x)$ is concave down.
8. The built-in potential equals the area under the graph of $\lvert E_x\rvert$ versus $x$ across the depletion region.
9. In this junction the n-side depletion layer is wider than the p-side layer.
10. In the depletion approximation, $\mathbf{E} = 0$ throughout the neutral regions outside the depletion layers.
11. Inside each depletion layer, $V(x)$ obeys Poisson's equation $d^2V/dx^2 = -\rho/\epsilon$, not Laplace's equation.
12. In each depletion layer $V(x)$ is linear in $x$, as Laplace's equation requires.
13. The more heavily doped side holds the wider depletion layer, because it has more charge to offer.
14. The more lightly doped side holds the wider depletion layer.

Try it yourself before reading on.

## The plan

> [!recipe] Route
> 1. **Neutrality first.** The field is zero in both neutral regions, so the two layers carry equal and opposite charge per unit area: $eN_aW_p = eN_dW_n$. That gives the missing width.
> 2. **Integrate Gauss's law once**, $dE_x/dx = \rho/\epsilon$, from an outer edge where $E_x = 0$. $E_x$ is linear in each layer and peaks at $x = 0$: $\lvert E\rvert_{\max} = eN_aW_p/\epsilon$.
> 3. **Integrate again**, $dV/dx = -E_x$. The step in $V$ is the area of the $\lvert E_x\rvert$ triangle, $\tfrac12\lvert E\rvert_{\max}(W_p + W_n)$.
> 4. **Direction:** field lines run from the $+$ donor ions (n side) to the $-$ acceptor ions (p side). Read off which way that is in *this* orientation.
> 5. **Statements:** test each against $V'' = -\rho/\epsilon$, continuity of $E_x$ (no surface charge), and $N_aW_p = N_dW_n$.

## Solution

<figure class="ece-fig">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 410" width="640" height="410" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:13px"><defs><marker id="pnah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><rect x="173.1" y="30" width="294.4" height="350" fill="var(--accent)" fill-opacity="0.10"/><rect x="467.5" y="30" width="98.1" height="350" fill="var(--hi)" fill-opacity="0.10"/><text x="457.5" y="22" text-anchor="end" fill="var(--accent)">n layer: donors, ρ &gt; 0, Wₙ = 268.5 nm</text><text x="635" y="22" text-anchor="end" fill="var(--hi)">p layer: ρ &lt; 0, Wₚ = 89.5 nm</text><text x="80" y="398" text-anchor="start" fill="var(--muted)">neutral n (E = 0)</text><text x="590" y="398" text-anchor="end" fill="var(--muted)">neutral p (E = 0)</text><line x1="70" y1="170" x2="615" y2="170" stroke="currentColor" stroke-width="1.2" marker-end="url(#pnah)"/><text x="620" y="174" text-anchor="start" fill="currentColor" font-style="italic">x</text><line x1="467.5" y1="40" x2="467.5" y2="380" stroke="currentColor" stroke-width="1" opacity="0.5"/><text x="461.5" y="48" text-anchor="end" fill="currentColor">Eₓ</text><path d="M70.0,170.0 L173.1,170.0 L467.5,50.0 L565.6,170.0 L600.0,170.0" fill="none" stroke="var(--accent)" stroke-width="2.4" stroke-linejoin="round"/><text x="475.5" y="54.0" text-anchor="start" fill="currentColor">+4.152 MV/m at x = 0</text><text x="173.1" y="186" text-anchor="middle" fill="currentColor">−268.5</text><text x="565.6" y="186" text-anchor="middle" fill="currentColor">+89.5 nm</text><line x1="70" y1="330" x2="615" y2="330" stroke="currentColor" stroke-width="1.2" marker-end="url(#pnah)"/><text x="620" y="334" text-anchor="start" fill="currentColor" font-style="italic">x</text><text x="461.5" y="208" text-anchor="end" fill="currentColor">V</text><path d="M70.0,220.0 L173.1,220.0 L176.7,220.0 L180.4,220.1 L184.1,220.1 L187.8,220.2 L191.5,220.3 L195.1,220.5 L198.8,220.6 L202.5,220.8 L206.2,221.0 L209.9,221.3 L213.5,221.6 L217.2,221.9 L220.9,222.2 L224.6,222.5 L228.3,222.9 L231.9,223.3 L235.6,223.7 L239.3,224.2 L243.0,224.7 L246.7,225.2 L250.3,225.7 L254.0,226.2 L257.7,226.8 L261.4,227.4 L265.1,228.1 L268.8,228.7 L272.4,229.4 L276.1,230.1 L279.8,230.8 L283.5,231.6 L287.2,232.4 L290.8,233.2 L294.5,234.0 L298.2,234.9 L301.9,235.8 L305.6,236.7 L309.2,237.6 L312.9,238.6 L316.6,239.6 L320.3,240.6 L324.0,241.7 L327.6,242.7 L331.3,243.8 L335.0,245.0 L338.7,246.1 L342.4,247.3 L346.0,248.5 L349.7,249.7 L353.4,251.0 L357.1,252.2 L360.8,253.5 L364.4,254.9 L368.1,256.2 L371.8,257.6 L375.5,259.0 L379.2,260.4 L382.8,261.9 L386.5,263.4 L390.2,264.9 L393.9,266.4 L397.6,268.0 L401.2,269.6 L404.9,271.2 L408.6,272.8 L412.3,274.5 L416.0,276.2 L419.7,277.9 L423.3,279.6 L427.0,281.4 L430.7,283.2 L434.4,285.0 L438.1,286.8 L441.7,288.7 L445.4,290.6 L449.1,292.5 L452.8,294.5 L456.5,296.4 L460.1,298.4 L463.8,300.5 L467.5,302.5 L468.7,303.2 L470.0,303.9 L471.2,304.5 L472.4,305.2 L473.6,305.8 L474.9,306.5 L476.1,307.1 L477.3,307.7 L478.5,308.3 L479.8,308.9 L481.0,309.5 L482.2,310.1 L483.4,310.7 L484.7,311.3 L485.9,311.8 L487.1,312.4 L488.4,312.9 L489.6,313.5 L490.8,314.0 L492.0,314.5 L493.3,315.0 L494.5,315.5 L495.7,316.0 L496.9,316.5 L498.2,317.0 L499.4,317.5 L500.6,317.9 L501.9,318.4 L503.1,318.8 L504.3,319.3 L505.5,319.7 L506.8,320.1 L508.0,320.5 L509.2,320.9 L510.4,321.3 L511.7,321.7 L512.9,322.1 L514.1,322.4 L515.3,322.8 L516.6,323.1 L517.8,323.5 L519.0,323.8 L520.3,324.1 L521.5,324.4 L522.7,324.7 L523.9,325.0 L525.2,325.3 L526.4,325.6 L527.6,325.9 L528.8,326.1 L530.1,326.4 L531.3,326.6 L532.5,326.9 L533.8,327.1 L535.0,327.3 L536.2,327.5 L537.4,327.7 L538.7,327.9 L539.9,328.1 L541.1,328.3 L542.3,328.4 L543.6,328.6 L544.8,328.8 L546.0,328.9 L547.2,329.0 L548.5,329.2 L549.7,329.3 L550.9,329.4 L552.2,329.5 L553.4,329.6 L554.6,329.7 L555.8,329.7 L557.1,329.8 L558.3,329.8 L559.5,329.9 L560.7,329.9 L562.0,330.0 L563.2,330.0 L564.4,330.0 L565.6,330.0 L600.0,330.0" fill="none" stroke="var(--accent2)" stroke-width="2.4" stroke-linejoin="round"/><text x="80" y="212.0" text-anchor="start" fill="currentColor">V = 0.7432 V: the n side is high</text><text x="590" y="348" text-anchor="end" fill="currentColor">V = 0 on the p side (reference)</text><text x="177.1" y="269.5" text-anchor="end" fill="var(--muted)" font-size="12">dome (ρ &gt; 0)</text><text x="521.5" y="297.0" text-anchor="start" fill="var(--muted)" font-size="12">bowl (ρ &lt; 0)</text></svg>
<figcaption><strong>This variant's junction, to scale.</strong> Top: Eₓ(x) is a triangle, zero at both outer edges and largest at the junction, and positive everywhere (along +x̂, from the n side to the p side). Bottom: V(x) with the p side as reference; a dome in the n layer (ρ &gt; 0), a bowl in the p layer (ρ &lt; 0). The step is the built-in potential, and most of it sits in the wider, lightly doped n layer.</figcaption>
</figure>

### (a) The other depletion width

Start outside the depletion region on the p side, where $\mathbf{E} = 0$, and integrate $dE_x/dx = \rho/\epsilon$ across both layers. For $E_x$ to come back to zero in the neutral n region, the total charge per unit area of the two layers must be zero:

$$
eN_aW_p = eN_dW_n .
$$

Per unit area each layer holds $eN_aW_p = (1.602\times10^{-19})(3\times10^{22})(89.5\times10^{-9}) = 4.301\times10^{-4}\ \mathrm{C/m^2}$. So

$$
W_n = W_p\,\frac{N_a}{N_d} = 89.5\ \mathrm{nm}\times\frac{3\times10^{16}}{10^{16}} = 268.5\ \mathrm{nm}.
$$

The lightly doped n side has one third of the ion density, so it needs three times the width to supply the same charge. The depletion region is $-268.5\ \mathrm{nm} \lt x \lt 89.5\ \mathrm{nm}$, $358\ \mathrm{nm}$ in all.

**$W_n = 268.5\ \mathrm{nm}$.**

### (b) The peak field and where it is

The charge densities are $\rho = -eN_a = -4806\ \mathrm{C/m^3}$ in the p layer ($0 \lt x \lt W_p$) and $\rho = +eN_d = +1602\ \mathrm{C/m^3}$ in the n layer ($-W_n \lt x \lt 0$).

Integrate $dE_x/dx = \rho/\epsilon$ from the outer edge of the n layer, $x = -W_n$, where $E_x = 0$. In the n layer $\rho \gt 0$, so $E_x$ grows linearly:

$$
E_x(x) = \frac{eN_d}{\epsilon}\,(x + W_n),\qquad -W_n \lt x \lt 0 .
$$

At $x = 0$ the slope changes sign (now $\rho \lt 0$) and $E_x$ falls linearly back to zero at $x = W_p$. So the magnitude is largest at the junction:

$$
\lvert E\rvert_{\max} = \frac{eN_dW_n}{\epsilon} = \frac{eN_aW_p}{\epsilon}
= \frac{4.301\times10^{-4}\ \mathrm{C/m^2}}{11.7\times8.854\times10^{-12}\ \mathrm{F/m}}
= 4.152\times10^{6}\ \mathrm{V/m}.
$$

The two forms agree because of (a): the peak equals the charge per unit area of either layer divided by $\epsilon$.

The options: at $x = +W_p$ and at $x = -W_n$ the field is **zero**, not largest (that is where the integration starts and ends). "The same everywhere" would need $\rho = 0$, but $dE_x/dx = \rho/\epsilon \neq 0$ in the layers. "The middle of the wider layer" is nothing special: $\lvert E_x\rvert$ keeps growing all the way to $x = 0$. The junction is correct.

**$\lvert E\rvert_{\max} = 4.152\ \mathrm{MV/m}$, at the metallurgical junction $x = 0$.**

### (c) The built-in potential

$dV/dx = -E_x$, so the change in $V$ across the region is minus the integral of $E_x$. Here $E_x \gt 0$ everywhere inside, so $V$ *falls* as $x$ increases: the n side (left) is the high side. The size of the step is the area of the triangle:

$$
V_{\text{bi}} = \tfrac12\,\lvert E\rvert_{\max}\,(W_p + W_n) = \tfrac12\,(4.152\times10^{6}\ \mathrm{V/m})(358\times10^{-9}\ \mathrm{m}) = 0.7432\ \mathrm{V}.
$$

Check with Lecture 7's form, two parabolas matched at $x = 0$:

$$
V_{\text{bi}} = \frac{e\,(N_aW_p^2 + N_dW_n^2)}{2\epsilon} = 0.1858\ \mathrm{V} + 0.5574\ \mathrm{V} = 0.7432\ \mathrm{V}.
$$

The split shows that three quarters of the step sits across the wide, lightly doped n layer. A value near $0.7$ V is what a silicon junction at room temperature should give.

**$V_{\text{bi}} = 0.7432\ \mathrm{V}$.**

### (d) Direction of the field

Field lines start on the positive donor ions (n side, $x \lt 0$) and end on the negative acceptor ions (p side, $x \gt 0$). From left to right is $+\hat{x}$. The profile in (b) agrees: $E_x = eN_d(x+W_n)/\epsilon \gt 0$.

The other options: $-\hat{x}$ would run from p to n, backwards. "Toward" or "away from" the junction on both sides would need $E_x$ to change sign at $x = 0$, but $E_x$ is continuous there and at its largest. "No field" is wrong: the uncovered ions do produce a field, and that built-in field is what holds the junction in equilibrium; $\mathbf{E} = 0$ only in the neutral regions.

**Along $+\hat{x}$ everywhere in the depletion region.**

### (e) The statements

True (9 of 14):

- **2. $E_x$ continuous at $x = 0$.** There is no surface charge at $x = 0$, only a step in the volume density, so $\epsilon E_x$ has no jump.
- **4. $V$ rises monotonically from p to n.** $\mathbf{E}$ points from n to p everywhere in the region, so moving from p to n you walk against $\mathbf{E}$ and $V$ keeps rising.
- **5. $V$ is a parabola in each layer.** Integrating $V'' = -\rho/\epsilon$ twice with constant $\rho$ gives a quadratic.
- **6. Concave down where $\rho \gt 0$.** $V'' = -\rho/\epsilon \lt 0$ in the n layer: a dome.
- **8. $V_{\text{bi}}$ is the area under $\lvert E_x\rvert$.** That is exactly how (c) was done: $V_{\text{bi}} = -\int\mathbf{E}\cdot d\mathbf{l}$ from the p edge to the n edge, and the path runs against $\mathbf{E}$.
- **9. The n layer is wider here.** $W_n = 268.5\ \mathrm{nm} \gt W_p = 89.5\ \mathrm{nm}$. (This is the one statement whose truth depends on the variant.)
- **10. $\mathbf{E} = 0$ in the neutral regions.** The two layers carry equal and opposite charge per unit area, so their fields cancel outside them.
- **11. Poisson, not Laplace, in the layers.** The ionized dopants make $\rho \neq 0$ there.
- **14. The lighter-doped side holds the wider layer.** $N_aW_p = N_dW_n$: fewer ions per volume need more length for the same charge.

False (5 of 14):

- **1. $E_x$ jumps at $x = 0$.** A jump needs a surface charge; a step in $\rho$ only changes the slope of $E_x$.
- **3. Same $V$ in both neutral regions.** The n region sits $V_{\text{bi}}$ higher; the field between them is what balances diffusion.
- **7. Concave down where $\rho \lt 0$.** $V'' = -\rho/\epsilon \gt 0$ in the p layer: concave up, a bowl.
- **12. $V$ linear in each layer.** Linear $V$ is Laplace's answer, valid only where $\rho = 0$.
- **13. Heavier-doped side wider.** Neutrality makes the heavily doped layer the thinner one.

**Select 2, 4, 5, 6, 8, 9, 10, 11, 14** (of whichever five are shown, tick exactly those).

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $W_n$ | $268.5\ \mathrm{nm}$ |
| (b) | $\lvert E\rvert_{\max}$ | $4.152\ \mathrm{MV/m}$ |
| (b) | where | at the metallurgical junction, $x = 0$ |
| (c) | $V_{\text{bi}}$ | $0.7432\ \mathrm{V}$ |
| (d) | direction | along $+\hat{x}$ everywhere in the depletion region |
| (e) | true statements | 2, 4, 5, 6, 8, 9, 10, 11, 14 |

## Traps

> [!trap] What this question is built to catch
> - **Wider layer on the heavier side.** It is the other way round: $N_aW_p = N_dW_n$ puts the wide layer on the lightly doped side.
> - **A jump in $E_x$ at $x = 0$.** Only a surface charge makes $E$ jump. The volume density changes sign there, so the *slope* of $E_x$ changes, not its value.
> - **Peak field at an outer edge.** The outer edges are where $E_x = 0$; the peak is at the junction.
> - **Reading the direction from a picture, not the variant.** E runs from n to p. Whether that is $+\hat x$ or $-\hat x$ depends on which side the p region is on in your variant.
> - **Curvature signs.** $V'' = -\rho/\epsilon$: dome where $\rho \gt 0$ (n side), bowl where $\rho \lt 0$ (p side).
> - **Units.** Dopings are given in $\mathrm{cm^{-3}}$: multiply by $10^6$ for $\mathrm{m^{-3}}$, and widths in nm by $10^{-9}$ before using $e N W/\epsilon$.

## How the variants differ

`server.py` draws:

- **Dopings** $N_a$ and $N_d$ from $\{1, 2, 3, 5\}\times10^{15}$, $\{1, 2, 3, 5\}\times10^{16}$ and $10^{17}\ \mathrm{cm^{-3}}$, at least a factor of 2 apart. Either side can be the heavier one.
- **Orientation:** the p side is $x \lt 0$ or $x \gt 0$ (equal odds). With the p side on the left, $E$ points along $-\hat{x}$ and $V$ rises with $x$; with it on the right, as here, $E$ points along $+\hat{x}$.
- **Which width is given:** $W_p$ or $W_n$. Then (a) asks for the other one, $W_n = W_pN_a/N_d$ or $W_p = W_nN_d/N_a$. The given width is the textbook depletion width for that doping pair at 300 K, rounded to 3 significant figures, so $V_{\text{bi}}$ always comes out between about 0.6 and 0.8 V.
- **Statement 9** ("the n-side layer is wider") is true when $N_d \lt N_a$ and false otherwise. The other thirteen statements have the same truth in every variant.
- The order of the options in (b), (d) and (e) is shuffled.

The method never changes: neutrality, one integration for $E$, a second for $V$.

## Related

- [[1-electrostatics/07-poisson-and-laplace#3-poissons-equation-where-there-is-charge|Lecture 7 §3: Poisson's equation where there is charge]]
- [[1-electrostatics/03-gauss-law-at-work#4-superposition-of-the-building-blocks|Lecture 3 §4: superposition of the building blocks]]
- [[1-electrostatics/10-capacitance-and-conductance#7-a-nonlinear-capacitor-the-diode-junction|Lecture 10 §7: the diode junction as a capacitor]]
- [[concepts/pn-junction|The pn junction]] · [[concepts/poissons-equation|Poisson's and Laplace's equations]] · [[concepts/boundary-conditions|Boundary conditions]]
- [[practice/07-poisson-and-laplace|Practice set 7: Poisson and Laplace]], especially [[practice/07-poisson-and-laplace#79-junction-with-an-intrinsic-layer|7.9 Junction with an intrinsic layer]]
- [[practice/10-capacitance-and-conductance#108-diode-junction-capacitance|10.8 Diode junction capacitance]]
- [[exams/midterm-1#problem-types-and-traps|Midterm 1: problem types and traps]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
