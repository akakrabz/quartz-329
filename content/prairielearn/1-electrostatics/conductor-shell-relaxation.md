---
title: "A charge inside a conducting shell; charge relaxation"
description: "Worked variant (seed 5606) of the PrairieLearn question `conductor-shell-relaxation`: induced charge on the two surfaces of a charged shell, the field outside and inside the metal, screening of the cavity, and the relaxation time of intrinsic silicon."
tags: [prairielearn, worked-variant, electrostatics, conductors]
aliases: ["conductor-shell-relaxation"]
---

This is the PrairieLearn question `electrostatics/conductor-shell-relaxation`, the Lecture 8 zone of **Practice 4 · Concept checks, Lectures 1–11**. It draws on [[1-electrostatics/08-conductors-dielectrics-and-polarization#2-conductors-in-electrostatics|Lecture 8 §2]] (conductors in equilibrium and charge relaxation), [[1-electrostatics/03-gauss-law-at-work|Lecture 3]] (Gauss's law with spherical symmetry) and [[1-electrostatics/06-circulation-and-boundary-conditions#3-the-boundary-conditions-from-the-integral-laws|Lecture 6 §3]] (the field just outside a conductor). This page solves one variant, seed 5606. The variants on [pl.vops.ch](https://pl.vops.ch) have different radii and charges (the shell may be neutral, and the field outside may point in or out, or vanish), a different material and fraction in (d), and a different time unit.

## The variant (seed 5606)

A thick conducting spherical shell, centred on the origin, has inner radius $a = 5\ \mathrm{cm}$ and outer radius $b = 8\ \mathrm{cm}$. It is isolated in free space and carries a net charge $Q_s = -8\ \mathrm{nC}$. A point charge $q = -3\ \mathrm{nC}$ is fixed at the centre of the cavity; the cavity and the region outside are vacuum. The system is in electrostatic equilibrium. Use $\epsilon_0 = 8.854\times10^{-12}\ \mathrm{F/m}$.

**(a)** The total charge on the inner surface ($r = a$) and on the outer surface ($r = b$) of the shell: $Q_{\text{inner}} =$ ___ nC, $Q_{\text{outer}} =$ ___ nC.

**(b)** The radial component of the electric field at $r = 11\ \mathrm{cm}$ (positive if $\mathbf{E}$ points outward): $E_r =$ ___ kV/m. At $r = 6.5\ \mathrm{cm}$, which is inside the metal, the electric field is

- a nonzero field pointing toward the cavity, which holds the inner-surface charge in place
- $\mathbf{E} = 0$
- $\mathbf{E} = \dfrac{q}{4\pi\epsilon_0 r^2}\,\hat r$, the field of $q$ alone, since electric field lines pass through metal
- $\mathbf{E} = \dfrac{q + Q_s}{4\pi\epsilon_0 r^2}\,\hat r$, from Gauss's law with all the charge of the system enclosed
- it cannot be found without knowing how the charge is distributed over the two surfaces

**(c)** The charge $q$ is now moved off centre (it stays inside the cavity without touching the wall), and equilibrium is re-established. What changes?

- Nothing changes at all: the inner-surface charge stays uniformly spread.
- Only the way the inner-surface charge is distributed (and with it the field in the cavity); the surface totals, the uniform outer-surface charge and the field outside the shell stay the same.
- A field appears inside the metal on the side nearest $q$.
- The total charge on the inner surface changes, because part of that surface is now closer to $q$.
- The outer-surface charge crowds toward the side nearest $q$, so the field outside is no longer that of a charge at the centre.

**(d)** Reaching equilibrium takes time. At $t = 0$ a uniform excess charge density $\rho_0$ is placed inside a large block of intrinsic (undoped) silicon at room temperature, with conductivity $\sigma = 4.4\times10^{-4}\ \mathrm{S/m}$ and permittivity $\epsilon = 11.7\,\epsilon_0$. Find the relaxation time $\tau$ of the material and the time $t_f$ at which the charge density inside the block has fallen to 1% of $\rho_0$: $\tau =$ ___ µs, $t_f =$ ___ µs.

**(e)** Select **all** the true statements (electrostatic equilibrium unless a statement says otherwise). PrairieLearn shows **five** of the fourteen statements below (at least one and at most four of them true), picked and ordered when the variant is made; all fourteen are judged in the solution, in the order the generator lists them.

1. Inside the metal, $\mathbf{E}$ is the field of $q$ alone, because a conductor does not block electric fields.
2. The whole shell, inner and outer surfaces included, is at one potential.
3. In electrostatic equilibrium, $\mathbf{E} = 0$ everywhere inside the metal of the shell.
4. After one relaxation time $\tau = \epsilon/\sigma$, an interior charge density has fallen to $1/e$ (about $37\%$) of its initial value.
5. A material whose relaxation time is much shorter than the time over which the applied fields change behaves as a conductor.
6. The shell's charge sits on its two surfaces; the charge density inside the metal is zero.
7. Excess charge placed inside a conductor decays because it is neutralized where it sits; none of it reaches the surface.
8. Just outside a charged conductor, $\mathbf{E}$ can have a component tangential to the surface where the surface is curved.
9. The outer surface of this shell carries charge of the same sign as $q$.
10. A copper wire carrying a steady current has $\mathbf{E} = 0$ inside it.
11. With $V(\infty) = 0$, every conductor in electrostatic equilibrium is at zero potential.
12. The total charge on the inner surface is $-q$ wherever $q$ sits in the cavity.
13. Just outside the outer surface, $\mathbf{E} = (\rho_s/\epsilon_0)\,\hat n$, where $\hat n$ is the outward normal and $\rho_s$ the local surface charge density.
14. If the shell is electrically neutral, its inner surface carries no charge.

Try it yourself before reading on.

## The plan

> [!recipe] Route
> 1. **Gaussian sphere inside the metal** ($a \lt r \lt b$): $\mathbf{E} = 0$ there, so it encloses zero net charge. That gives $Q_{\text{inner}} = -q$.
> 2. **Charge conservation on the shell:** $Q_{\text{inner}} + Q_{\text{outer}} = Q_s$, so $Q_{\text{outer}} = Q_s + q$.
> 3. **Gaussian sphere outside** ($r \gt b$): it encloses $q + Q_s$; $E_r = (q+Q_s)/4\pi\epsilon_0r^2$, with its sign.
> 4. **Moving $q$:** ask which surface can "see" $q$. Only the inner one; the metal screens the rest.
> 5. **Relaxation:** $\rho(t) = \rho_0e^{-t/\tau}$ with $\tau = \epsilon/\sigma$; solve $e^{-t_f/\tau} = f$ for $t_f = \tau\ln(1/f)$.

## Solution

<figure class="ece-fig">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 370" width="700" height="370" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:13px"><defs><marker id="cshah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><path d="M72.0,185 a128.0,128.0 0 1,0 256.0,0 a128.0,128.0 0 1,0 -256.0,0 Z M120.0,185 a80.0,80.0 0 1,0 160.0,0 a80.0,80.0 0 1,0 -160.0,0 Z" fill="var(--muted)" fill-opacity="0.25" fill-rule="evenodd" stroke="currentColor" stroke-width="1.5"/><text x="270.5" y="207.8" text-anchor="middle" fill="var(--hi)" font-size="13" font-weight="bold">+</text><text x="251.7" y="240.5" text-anchor="middle" fill="var(--hi)" font-size="13" font-weight="bold">+</text><text x="219.0" y="259.5" text-anchor="middle" fill="var(--hi)" font-size="13" font-weight="bold">+</text><text x="181.2" y="259.5" text-anchor="middle" fill="var(--hi)" font-size="13" font-weight="bold">+</text><text x="148.5" y="240.7" text-anchor="middle" fill="var(--hi)" font-size="13" font-weight="bold">+</text><text x="129.5" y="208.0" text-anchor="middle" fill="var(--hi)" font-size="13" font-weight="bold">+</text><text x="129.5" y="170.2" text-anchor="middle" fill="var(--hi)" font-size="13" font-weight="bold">+</text><text x="148.3" y="137.5" text-anchor="middle" fill="var(--hi)" font-size="13" font-weight="bold">+</text><text x="181.0" y="118.5" text-anchor="middle" fill="var(--hi)" font-size="13" font-weight="bold">+</text><text x="218.8" y="118.5" text-anchor="middle" fill="var(--hi)" font-size="13" font-weight="bold">+</text><text x="251.5" y="137.3" text-anchor="middle" fill="var(--hi)" font-size="13" font-weight="bold">+</text><text x="270.5" y="170.0" text-anchor="middle" fill="var(--hi)" font-size="13" font-weight="bold">+</text><text x="336.0" y="189.0" text-anchor="middle" fill="var(--accent)" font-size="14" font-weight="bold">−</text><text x="329.3" y="231.0" text-anchor="middle" fill="var(--accent)" font-size="14" font-weight="bold">−</text><text x="310.0" y="268.9" text-anchor="middle" fill="var(--accent)" font-size="14" font-weight="bold">−</text><text x="279.9" y="299.0" text-anchor="middle" fill="var(--accent)" font-size="14" font-weight="bold">−</text><text x="242.0" y="318.3" text-anchor="middle" fill="var(--accent)" font-size="14" font-weight="bold">−</text><text x="200.0" y="325.0" text-anchor="middle" fill="var(--accent)" font-size="14" font-weight="bold">−</text><text x="158.0" y="318.3" text-anchor="middle" fill="var(--accent)" font-size="14" font-weight="bold">−</text><text x="120.1" y="299.0" text-anchor="middle" fill="var(--accent)" font-size="14" font-weight="bold">−</text><text x="90.0" y="268.9" text-anchor="middle" fill="var(--accent)" font-size="14" font-weight="bold">−</text><text x="70.7" y="231.0" text-anchor="middle" fill="var(--accent)" font-size="14" font-weight="bold">−</text><text x="64.0" y="189.0" text-anchor="middle" fill="var(--accent)" font-size="14" font-weight="bold">−</text><text x="70.7" y="147.0" text-anchor="middle" fill="var(--accent)" font-size="14" font-weight="bold">−</text><text x="90.0" y="109.1" text-anchor="middle" fill="var(--accent)" font-size="14" font-weight="bold">−</text><text x="120.1" y="79.0" text-anchor="middle" fill="var(--accent)" font-size="14" font-weight="bold">−</text><text x="158.0" y="59.7" text-anchor="middle" fill="var(--accent)" font-size="14" font-weight="bold">−</text><text x="200.0" y="53.0" text-anchor="middle" fill="var(--accent)" font-size="14" font-weight="bold">−</text><text x="242.0" y="59.7" text-anchor="middle" fill="var(--accent)" font-size="14" font-weight="bold">−</text><text x="279.9" y="79.0" text-anchor="middle" fill="var(--accent)" font-size="14" font-weight="bold">−</text><text x="310.0" y="109.1" text-anchor="middle" fill="var(--accent)" font-size="14" font-weight="bold">−</text><text x="329.3" y="147.0" text-anchor="middle" fill="var(--accent)" font-size="14" font-weight="bold">−</text><circle cx="200" cy="185" r="9" fill="var(--accent)"/><line x1="195.5" y1="185" x2="204.5" y2="185" stroke="var(--light)" stroke-width="2"/><text x="200" y="211" text-anchor="middle" fill="currentColor">q = −3 nC</text><line x1="200" y1="185" x2="243.2" y2="117.7" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/><text x="233.8" y="148.0" fill="currentColor">a</text><line x1="200" y1="185" x2="105.6" y2="98.5" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/><text x="123.2" y="116.2" fill="currentColor">b</text><line x1="366.0" y1="185.0" x2="346.0" y2="185.0" stroke="var(--accent2)" stroke-width="2" marker-end="url(#cshah)"/><line x1="200.0" y1="351.0" x2="200.0" y2="331.0" stroke="var(--accent2)" stroke-width="2" marker-end="url(#cshah)"/><line x1="34.0" y1="185.0" x2="54.0" y2="185.0" stroke="var(--accent2)" stroke-width="2" marker-end="url(#cshah)"/><line x1="200.0" y1="19.0" x2="200.0" y2="39.0" stroke="var(--accent2)" stroke-width="2" marker-end="url(#cshah)"/><text x="385" y="90" text-anchor="start" fill="currentColor">Shell: a = 5 cm, b = 8 cm, net Q_s = −8 nC</text><text x="385" y="132" text-anchor="start" fill="var(--hi)">Inner surface r = a:  Q_inner = −q = +3 nC</text><text x="385" y="174" text-anchor="start" fill="var(--accent)">Outer surface r = b:  Q_outer = Q_s + q = −11 nC</text><text x="385" y="216" text-anchor="start" fill="currentColor">In the metal (a &lt; r &lt; b):  E = 0</text><text x="385" y="258" text-anchor="start" fill="var(--accent2)">Outside, r = 11 cm:  E_r = −8.171 kV/m (inward)</text></svg>
<figcaption><strong>This variant's shell.</strong> A Gaussian sphere inside the metal sees E = 0, so the inner surface must carry −q = +3 nC; the rest of the shell's charge, Q_s + q = −11 nC, sits uniformly on the outer surface. Outside, the shell looks like a point charge q + Q_s at the centre, so the field points inward.</figcaption>
</figure>

### (a) Charge on each surface

Draw a Gaussian sphere of radius $a \lt r \lt b$, entirely inside the metal. In electrostatic equilibrium $\mathbf{E} = 0$ at every point of it, so the flux is zero and the enclosed charge is zero:

$$
q + Q_{\text{inner}} = 0\quad\Longrightarrow\quad Q_{\text{inner}} = -q = -(-3\ \mathrm{nC}) = +3\ \mathrm{nC}.
$$

The shell as a whole carries $Q_s = -8\ \mathrm{nC}$, and the metal holds no charge in its interior ($\rho = \nabla\cdot\mathbf{D} = 0$ where $\mathbf{E} = 0$). So whatever is not on the inner surface is on the outer one:

$$
Q_{\text{outer}} = Q_s - Q_{\text{inner}} = Q_s + q = -8 + (-3) = -11\ \mathrm{nC}.
$$

**$Q_{\text{inner}} = +3\ \mathrm{nC}$, $Q_{\text{outer}} = -11\ \mathrm{nC}$.**

### (b) The field outside, and in the metal

With $q$ at the centre everything is spherically symmetric, so $\mathbf{E} = E_r(r)\,\hat r$ and Gauss's law on a sphere of radius $r = 11\ \mathrm{cm} \gt b$ gives $4\pi r^2\epsilon_0E_r = Q_{\text{enc}}$. That sphere encloses $q + Q_{\text{inner}} + Q_{\text{outer}} = q + Q_s = -11\ \mathrm{nC}$:

$$
E_r = \frac{q + Q_s}{4\pi\epsilon_0r^2} = \frac{-11\times10^{-9}\ \mathrm{C}}{4\pi(8.854\times10^{-12}\ \mathrm{F/m})(0.11\ \mathrm{m})^2} = -8171\ \mathrm{V/m}.
$$

The minus sign means the field points radially **inward**, as it must around a net negative charge.

**$E_r = -8.171\ \mathrm{kV/m}$.**

Inside the metal ($r = 6.5\ \mathrm{cm}$): **$\mathbf{E} = 0$.** Any field there would push the free charges, so equilibrium means the field has been cancelled; the induced $+3\ \mathrm{nC}$ on the inner surface is exactly what cancels the field of $q$.

Why the others are wrong:

- *"A field toward the cavity holds the charge in place":* no field is needed to keep charge on a surface in equilibrium; a field in the metal would make charge flow.
- *"The field of $q$ alone":* the free charges move until the inner-surface charge cancels that field in the metal.
- *"$(q + Q_s)/4\pi\epsilon_0r^2$":* a sphere inside the metal does not enclose the outer-surface charge. It encloses $q$ and $-q$, total zero.
- *"Cannot be found":* $\mathbf{E} = 0$ in a conductor in equilibrium holds whatever the surface distributions are.

### (c) Moving $q$ off centre

The Gaussian sphere in the metal still encloses zero net charge, so the inner surface still carries exactly $-q = +3\ \mathrm{nC}$ in total. But a *uniform* inner layer cancels the field of a *centred* charge only; with $q$ off centre the inner charge crowds toward $q$ so that $q$ plus the inner layer still give $\mathbf{E} = 0$ in the metal and beyond. The outer surface then feels nothing from inside, so its $-11\ \mathrm{nC}$ spreads uniformly, as on an isolated sphere. The field outside does not change.

- *Nothing changes:* wrong; the inner distribution must change.
- **Only the inner-surface distribution (and the cavity field) changes:** correct. The metal screens the cavity.
- *A field appears in the metal:* never in equilibrium.
- *The inner total changes:* Gauss's law in the metal fixes it at $-q$.
- *The outer charge crowds toward $q$:* the outer surface sees no field from $q$ and the inner layer together.

**Only the way the inner-surface charge is distributed (and the field in the cavity) changes.**

### (d) Relaxation time of intrinsic silicon

Continuity, $\partial\rho/\partial t = -\nabla\cdot\mathbf{J}$, with Ohm's law $\mathbf{J} = \sigma\mathbf{E}$ and Gauss's law $\nabla\cdot\mathbf{E} = \rho/\epsilon$, gives $\partial\rho/\partial t = -(\sigma/\epsilon)\rho$. So $\rho(t) = \rho_0e^{-t/\tau}$ with

$$
\tau = \frac{\epsilon}{\sigma} = \frac{11.7\times8.854\times10^{-12}\ \mathrm{F/m}}{4.4\times10^{-4}\ \mathrm{S/m}} = 2.354\times10^{-7}\ \mathrm{s} = 0.2354\ \mu\mathrm{s}.
$$

For 1%: $e^{-t_f/\tau} = 0.01$, so

$$
t_f = \tau\ln\frac{1}{0.01} = \tau\ln100 = 4.605\,\tau = 1.084\ \mu\mathrm{s}.
$$

The charge is not destroyed; it moves to the surface of the block.

**$\tau = 0.2354\ \mu\mathrm{s}$, $t_f = 1.084\ \mu\mathrm{s}$.**

### (e) The statements

True (8 of 14):

- **2. One potential.** With $\mathbf{E} = 0$ in the metal, $V(P_2) - V(P_1) = -\int\mathbf{E}\cdot d\mathbf{l} = 0$ between any two points of it. (Here that common value is $Q_{\text{outer}}/4\pi\epsilon_0b \approx -1.24\ \mathrm{kV}$.)
- **3. $\mathbf{E} = 0$ in the metal.** Any field would keep driving the free charges.
- **4. $1/e$ after one $\tau$.** $\rho = \rho_0e^{-t/\tau}$; it never reaches zero in finite time.
- **5. Fast relaxation means conductor.** The free charge keeps up with the field and is in equilibrium at every instant.
- **6. Charge only on the surfaces.** $\rho = \nabla\cdot\mathbf{D} = 0$ wherever $\mathbf{E} = 0$.
- **9. Outer surface has the sign of $q$.** $Q_{\text{outer}} = -11\ \mathrm{nC}$ and $q = -3\ \mathrm{nC}$: both negative. (This one depends on the variant.)
- **12. Inner total is $-q$ wherever $q$ sits.** The Gaussian sphere in the metal encloses zero for any position of $q$.
- **13. $\mathbf{E} = (\rho_s/\epsilon_0)\hat n$ just outside.** The boundary conditions with zero field inside: $\hat n\cdot\mathbf{D} = \rho_s$ and $\hat n\times\mathbf{E} = 0$.

False (6 of 14):

- **1. Field of $q$ alone in the metal.** The induced $-q$ on the inner surface cancels it.
- **7. Charge neutralized where it sits.** Charge is conserved: it migrates to the surface.
- **8. Tangential $\mathbf{E}$ on a curved surface.** Tangential $\mathbf{E}$ is continuous and zero inside, so it is zero just outside on any surface.
- **10. $\mathbf{E} = 0$ in a wire with steady current.** A current needs $\mathbf{E} = \mathbf{J}/\sigma \neq 0$; only $\rho = 0$ holds there.
- **11. Every conductor at zero potential.** $\mathbf{E} = 0$ makes $V$ constant, not zero; this shell is at about $-1.24\ \mathrm{kV}$.
- **14. Neutral shell, uncharged inner surface.** The inner surface carries $-q$ regardless; a neutral shell then has $+q$ outside.

**Select 2, 3, 4, 5, 6, 9, 12, 13** (of whichever five are shown, tick exactly those).

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $Q_{\text{inner}}$ | $+3\ \mathrm{nC}$ |
| (a) | $Q_{\text{outer}}$ | $-11\ \mathrm{nC}$ |
| (b) | $E_r$ at $r = 11\ \mathrm{cm}$ | $-8.171\ \mathrm{kV/m}$ (inward) |
| (b) | field in the metal | $\mathbf{E} = 0$ |
| (c) | what changes | only the inner-surface distribution (and the cavity field) |
| (d) | $\tau$ | $0.2354\ \mu\mathrm{s}$ |
| (d) | $t_f$ (1%) | $1.084\ \mu\mathrm{s}$ |
| (e) | true statements | 2, 3, 4, 5, 6, 9, 12, 13 |

## Traps

> [!trap] What this question is built to catch
> - **Sign of $Q_{\text{inner}}$.** It is $-q$: with $q = -3\ \mathrm{nC}$ the inner surface is *positive*. Write the sign in the box.
> - **Forgetting the shell's own charge.** The outer surface carries $Q_s + q$, not just $+q$ (that is the neutral-shell answer).
> - **Field in the metal from "all the charge".** A sphere inside the metal does not enclose the outer surface; it encloses $q - q = 0$.
> - **Thinking the outside can tell where $q$ is.** The metal screens the cavity: only the inner distribution responds when $q$ moves.
> - **"Neutral shell, uncharged inner surface"** and **"equipotential means $V = 0$"**: both false.
> - **Relaxation units.** $\tau = \epsilon/\sigma$ must use $\epsilon = \epsilon_r\epsilon_0$, and the boxes want the unit the question names (here µs). $t_f = \tau\ln(1/f)$, not $f\tau$.

## How the variants differ

`server.py` draws:

- **Geometry:** $a \in \{2, 3, 4, 5\}$ cm, $b = a + \{1, 2, 3\}$ cm, the field point $r = b + \{1,\dots,5\}$ cm; the "inside the metal" point is $(a+b)/2$.
- **Charges:** $q$ from $\pm1$ to $\pm6$ nC; the shell is neutral ($Q_s = 0$) with probability 0.3, otherwise $Q_s$ is from $\pm1$ to $\pm9$ nC. When $Q_s = 0$ the option "$(q+Q_s)/4\pi\epsilon_0r^2$" is not offered in (b). When $Q_s = -q$, $q + Q_s = 0$ and there is **no field outside at all**.
- **Sign of $E_r$:** follows $q + Q_s$; positive means outward.
- **Statement 9** ("outer surface has the sign of $q$") is true when $Q_s + q$ has the sign of $q$, false otherwise (also false when $Q_s + q = 0$). The other thirteen statements never change.
- **Material in (d):** sea water ($\sigma = 4$ S/m, $\epsilon_r = 81$, answer in ns), distilled water ($10^{-4}$ S/m, 81, µs), intrinsic silicon ($4.4\times10^{-4}$ S/m, 11.7, µs), intrinsic germanium (2.2 S/m, 16, ps), window glass ($10^{-12}$ S/m, 6, s), lightly doped silicon (10 S/m, 11.7, ps). **Fraction:** 50%, 10%, 5%, 1% or 0.1%, so $\ln(1/f)$ is 0.693, 2.303, 2.996, 4.605 or 6.908.
- Option orders in (b), (c) and (e) are shuffled.

The method is the same in every case: Gauss inside the metal, conservation, Gauss outside, then $\tau = \epsilon/\sigma$.

## Related

- [[1-electrostatics/08-conductors-dielectrics-and-polarization#2-conductors-in-electrostatics|Lecture 8 §2: conductors in electrostatics]]
- [[1-electrostatics/03-gauss-law-at-work|Lecture 3: Gauss's law at work]]
- [[1-electrostatics/06-circulation-and-boundary-conditions#3-the-boundary-conditions-from-the-integral-laws|Lecture 6 §3: the boundary conditions]]
- [[concepts/conductors|Conductors in electrostatics]] · [[concepts/gauss-law|Gauss's law]] · [[concepts/continuity-equation|Continuity equation]]
- [[practice/08-conductors-dielectrics-and-polarization|Practice set 8]], especially [[practice/08-conductors-dielectrics-and-polarization#89-charge-in-a-conducting-shells-cavity|8.9 Charge in a conducting shell's cavity]] and [[practice/08-conductors-dielectrics-and-polarization#82-four-relaxation-times|8.2 Four relaxation times]]
- [[exams/midterm-1#problem-types-and-traps|Midterm 1: problem types and traps]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
