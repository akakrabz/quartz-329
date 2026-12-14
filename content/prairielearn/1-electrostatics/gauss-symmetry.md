---
title: "Gauss's law: which symmetry, which surface, which field"
description: "Worked variant (seed 1000) of the PrairieLearn question `gauss-symmetry`: matching charge distributions to how their field falls off, the one case Gauss's law cannot solve, the field of a uniform ball inside a charged shell, and five statements about it."
tags: [prairielearn, worked-variant, electrostatics, exam-1]
aliases: ["gauss-symmetry"]
---

This is the PrairieLearn question `electrostatics/gauss-symmetry`, in **Practice 4 · Concept checks, Lectures 1–11** (its Lecture 3 slot). It uses Gauss's law and the three symmetries of [[1-electrostatics/03-gauss-law-at-work#3-the-three-symmetries|Lecture 3 §3]], with the law itself from [[1-electrostatics/03-gauss-law-at-work#2-gausss-law-restated-for-use|Lecture 3 §2]]. This page solves one variant (seed 1000). The variants on [pl.vops.ch](https://pl.vops.ch) draw other distributions for (a) and (b) from pools, and use other radii and charges in (c); the charges can be negative, or cancel outside the shell, which changes which statements in (d) are true.

## The variant (seed 1000)

This question is about using Gauss's law, $\oint_S\mathbf{D}\cdot d\mathbf{S} = Q_{\text{enc}}$ with $d\mathbf{S}$ outward, together with symmetry. Everything is in free space ($\mathbf{D} = \epsilon_0\mathbf{E}$, $\epsilon_0 = 8.854\times10^{-12}\ \text{F/m}$). "Infinite" objects are truly infinite, "thin" objects have negligible thickness, and every stated charge density is uniform unless a dependence is given.

**(a)** For each charge distribution, the field point moves within the stated region while the charges stay fixed. Match each one with how the magnitude of the field depends on the distance $s$ defined in that statement. (PrairieLearn may show the statements in another order.)

1. An infinitely long coaxial cable whose inner conductor carries $+\rho_l$ per unit length and whose outer conductor carries $-\rho_l$; field point outside the cable, at distance $s$ from its axis.
2. An infinitely long, uniformly charged thin straight line; field point at distance $s$ from the line.
3. An infinite plane sheet with uniform surface charge density $\rho_s$; field point at distance $s$ from the sheet.
4. An infinitely long coaxial cable whose inner conductor carries $+\rho_l$ per unit length and whose outer conductor carries $-\rho_l$; field point between the conductors, at distance $s$ from the axis.
5. A solid ball of radius $a$ with charge spread uniformly through its volume; field point outside it, at distance $s \gt a$ from its centre.

Options: (A) $\lvert\mathbf{E}\rvert\propto 1/s^2$ · (B) $\lvert\mathbf{E}\rvert\propto 1/s$ · (C) $\lvert\mathbf{E}\rvert$ is nonzero and independent of $s$ · (D) $\lvert\mathbf{E}\rvert\propto s$ · (E) $\mathbf{E} = 0$.

**(b)** For which **one** of these charge distributions is Gauss's law, applied with a single Gaussian surface chosen using symmetry, **not** enough to find $\mathbf{E}$?

- a thin spherical shell with uniform surface charge
- an infinitely long solid cylinder with uniform volume charge
- a thin circular ring with uniform line charge, the field point on its axis
- an infinite plane sheet with uniform surface charge
- none of them: Gauss's law holds for every closed surface, so it gives $\mathbf{E}$ for every one of these distributions

**(c)** A non-conducting solid ball of radius $a = 4\ \text{cm}$ carries charge $Q_b = +3\ \text{nC}$ spread uniformly through its volume (take $\epsilon = \epsilon_0$ inside it). It is surrounded by a concentric thin spherical shell of radius $b = 9\ \text{cm}$ carrying charge $Q_s = +12\ \text{nC}$ spread uniformly over its surface. Find the radial field component $E_r$ (positive when $\mathbf{E}$ points away from the centre), in kV/m, at these distances from the centre: $r_1 = 1.6\ \text{cm}$, $r_2 = 7\ \text{cm}$, $r_3 = 11\ \text{cm}$.

**(d)** For the ball and shell of part (c), select **all** the statements that are true. (PrairieLearn may show them in another order.)

1. Just outside the shell, $\lvert\mathbf{E}\rvert$ is larger than just inside it.
2. At $r_1$, $E_r$ is the same as if all of the ball's charge were concentrated at its centre.
3. Changing the shell's charge $Q_s$ (keeping it uniform) would change $E_r$ at $r_3$.
4. $E_r$ has opposite signs at $r_2$ and at $r_3$.
5. $E_r$ is continuous at $r = b$, across the shell.

Try it yourself before reading on.

## The plan

> [!recipe] Route
> 1. Name the symmetry (spherical, cylindrical, planar). It fixes the direction of $\mathbf{E}$ and the surface: a concentric sphere, a coaxial cylinder (caps carry no flux), or a pillbox (sides carry no flux, both caps count).
> 2. On that surface $\oint\mathbf{D}\cdot d\mathbf{S} = D\times\text{area}$. Set it equal to $Q_{\text{enc}}$ and read off how $E$ depends on the distance.
> 3. No such surface (no symmetry) means Gauss's law is true but cannot be solved for $\mathbf{E}$.
> 4. For the ball and shell: $E_r = Q_{\text{enc}}(r)/(4\pi\epsilon_0 r^2)$, with $Q_{\text{enc}}$ found region by region.
> 5. Test each statement against $Q_{\text{enc}}$: what a sphere at that radius does and does not enclose.

## Solution

### (a) How each field depends on the distance

For each case, take the surface the symmetry gives and count the enclosed charge.

1. **Coax, outside.** A coaxial cylinder of radius $s$ and length $L$ outside the cable encloses $+\rho_lL - \rho_lL = 0$. The flux through it is zero, and by symmetry $E$ is the same all over its side, so **$\mathbf{E} = 0$** (E).
2. **Infinite line.** A coaxial cylinder of radius $s$: the caps carry no flux, so $\epsilon_0E\,2\pi sL = \rho_lL$ and $E = \rho_l/(2\pi\epsilon_0 s)$. **$\lvert\mathbf{E}\rvert\propto 1/s$** (B).
3. **Infinite sheet.** A pillbox straddling the sheet, both caps of area $A$: $2\epsilon_0EA = \rho_sA$, so $E = \rho_s/(2\epsilon_0)$ at every distance. **Nonzero and independent of $s$** (C).
4. **Coax, between the conductors.** A coaxial cylinder there encloses only the inner conductor's $+\rho_lL$, so the field is that of a line charge. **$\lvert\mathbf{E}\rvert\propto 1/s$** (B).
5. **Uniform ball, outside.** A concentric sphere of radius $s \gt a$ encloses all of $Q$: $\epsilon_0E\,4\pi s^2 = Q$. The ball acts like a point charge at its centre. **$\lvert\mathbf{E}\rvert\propto 1/s^2$** (A).

Option (D), $\lvert\mathbf{E}\rvert\propto s$, is not used in this variant. It belongs to field points *inside* a uniform ball, cylinder or slab, where the enclosed charge grows faster than the surface.

**1 → E, 2 → B, 3 → C, 4 → B, 5 → A.**

### (b) Where Gauss's law is not enough

Gauss's law is always true, but it fixes only the total flux. It gives $\mathbf{E}$ only when symmetry lets you choose a closed surface on which $\lvert\mathbf{E}\rvert$ is constant and normal (or the field is tangential).

- *Thin spherical shell*: spherical symmetry. Concentric spheres give $E = 0$ inside and the point-charge field outside. Gauss works.
- *Infinite solid cylinder*: cylindrical symmetry. Coaxial cylinders give $E\propto r$ inside and $E\propto1/r$ outside. Gauss works.
- *Ring, field point on its axis*: **no surface works.** A ring has symmetry about its axis, but no closed surface around it has $\lvert\mathbf{E}\rvert$ constant over it. On the axis the Coulomb integral is easy instead ([[concepts/five-step-recipe|the 5-step recipe]]).
- *Infinite sheet*: planar symmetry. A pillbox gives $2EA = \rho_sA/\epsilon_0$. Gauss works.
- *"None of them"*: wrong. "Holds for every surface" is not the same as "can be solved for $\mathbf{E}$".

**The thin ring, field point on its axis.**

### (c) The ball inside the shell

By spherical symmetry $\mathbf{E} = E_r(r)\,\hat{r}$. A concentric Gaussian sphere of radius $r$ gives $\epsilon_0E_r\,4\pi r^2 = Q_{\text{enc}}(r)$, so

$$
E_r = \frac{Q_{\text{enc}}(r)}{4\pi\epsilon_0 r^2},\qquad \frac{1}{4\pi\epsilon_0} = 8.988\times10^{9}\ \text{m/F}.
$$

All that changes from region to region is $Q_{\text{enc}}$.

**$r_1 = 1.6$ cm, inside the ball.** The charge is uniform through the volume, so a sphere of radius $r_1$ encloses the volume fraction $(r_1/a)^3$:

$$
Q_{\text{enc}} = Q_b\left(\frac{r_1}{a}\right)^3 = (3\ \text{nC})\left(\frac{1.6}{4}\right)^3 = (3)(0.064) = 0.192\ \text{nC},
$$

$$
E_r(r_1) = \frac{(8.988\times10^{9})(0.192\times10^{-9})}{(0.016)^2} = 6741\ \text{V/m} = 6.741\ \text{kV/m}.
$$

(Equivalently $E_r = Q_b r_1/(4\pi\epsilon_0 a^3)$: linear in $r$ inside the ball.)

**$r_2 = 7$ cm, between the ball and the shell.** The sphere encloses the whole ball and none of the shell: $Q_{\text{enc}} = Q_b = 3$ nC.

$$
E_r(r_2) = \frac{(8.988\times10^{9})(3\times10^{-9})}{(0.07)^2} = 5503\ \text{V/m} = 5.503\ \text{kV/m}.
$$

**$r_3 = 11$ cm, outside the shell.** The sphere encloses both: $Q_{\text{enc}} = Q_b + Q_s = 15$ nC.

$$
E_r(r_3) = \frac{(8.988\times10^{9})(15\times10^{-9})}{(0.11)^2} = 11\,142\ \text{V/m} = 11.14\ \text{kV/m}.
$$

All three are positive: the enclosed charge is positive in every region, so $\mathbf{E}$ points away from the centre.

**$E_r(r_1) = 6.741\ \text{kV/m}$, $E_r(r_2) = 5.503\ \text{kV/m}$, $E_r(r_3) = 11.14\ \text{kV/m}$.**

### (d) Which statements are true

Two numbers help: just inside the shell $E_r = \dfrac{Q_b}{4\pi\epsilon_0 b^2} = \dfrac{(8.988)(3)}{0.0081}\ \text{V/m} = 3.329\ \text{kV/m}$; just outside it $E_r = \dfrac{Q_b+Q_s}{4\pi\epsilon_0 b^2} = 16.64\ \text{kV/m}$.

1. *Just outside the shell, $\lvert\mathbf{E}\rvert$ is larger than just inside.* **True.** $16.64 \gt 3.329$ kV/m: the shell adds $+12$ nC to the enclosed charge.
2. *At $r_1$, as if all of the ball's charge were at its centre.* **False.** Only the charge inside $r_1$ counts. The point-charge value would be $Q_b/(4\pi\epsilon_0r_1^2) = 105.3$ kV/m; the true field is smaller by the factor $(r_1/a)^3 = 0.064$.
3. *Changing $Q_s$ would change $E_r$ at $r_3$.* **True.** A sphere of radius $r_3 \gt b$ encloses $Q_b + Q_s$. (At $r_1$ and $r_2$ it would not: a uniform shell makes no field inside itself.)
4. *Opposite signs at $r_2$ and $r_3$.* **False.** $E_r(r_2)$ has the sign of $Q_b = +3$ nC and $E_r(r_3)$ the sign of $Q_b+Q_s = +15$ nC: both positive.
5. *$E_r$ is continuous at $r = b$.* **False.** The shell's surface charge makes $E_r$ jump by $Q_s/(4\pi\epsilon_0b^2) = +13.32$ kV/m, from $3.329$ to $16.64$ kV/m. ($E_r$ *is* continuous at $r = a$, where there is no surface charge.)

**Select 1 and 3.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | matching | coax outside → $\mathbf{E} = 0$; line → $1/s$; sheet → constant; coax between → $1/s$; ball outside → $1/s^2$ |
| (b) | Gauss not enough | the thin ring, field point on its axis |
| (c) | $E_r(r_1 = 1.6\ \text{cm})$ | $6.741\ \text{kV/m}$ |
| (c) | $E_r(r_2 = 7\ \text{cm})$ | $5.503\ \text{kV/m}$ |
| (c) | $E_r(r_3 = 11\ \text{cm})$ | $11.14\ \text{kV/m}$ |
| (d) | true statements | 1, 3 |

## Traps

> [!trap] What this question is built to catch
> - **Inside a uniform ball only the fraction $(r/a)^3$ is enclosed.** Using all of $Q_b$ at $r_1$ gives $105.3$ kV/m instead of $6.741$.
> - **A uniform shell makes no field inside itself.** It enters $E_r$ only at radii larger than $b$.
> - **A surface charge makes $E_r$ jump;** a volume charge does not. The jump at the shell is $Q_s/(4\pi\epsilon_0b^2)$.
> - **Equal and opposite line charges cancel outside a coax.** Between the conductors only the inner one counts.
> - **"Gauss's law always holds" is not "Gauss's law always gives $\mathbf{E}$".** It needs a surface where symmetry makes $\lvert\mathbf{E}\rvert$ constant and normal.
> - **A pillbox through a sheet has two caps:** $2EA$, not $EA$.

## How the variants differ

`server.py` randomizes:

- **(a)** Five statements drawn from a pool of seventeen, with at least three different answers and no answer used more than twice. The pool, by answer:
  - $1/s^2$: a point charge; a uniform ball outside; a uniform shell outside. (Concentric sphere encloses everything.)
  - $1/s$: an infinite line; a uniform solid cylinder outside; a coax between the conductors. (Coaxial cylinder encloses a fixed charge per length.)
  - constant: an infinite sheet; a uniform slab outside; two sheets $\pm\rho_s$, between them. (Pillbox encloses a fixed charge per area.)
  - $\propto s$: a uniform ball inside; a uniform cylinder inside; a uniform slab inside. (Enclosed charge grows like volume.)
  - zero: a shell inside; a coax outside; two sheets $\pm\rho_s$, outside; two sheets $+\rho_s$, $+\rho_s$, between them; two shells $\pm Q$, outside both. (No net enclosed charge, or two sheet fields that cancel.)
- **(b)** The correct answer is one of five shapes without the needed symmetry: a finite rod, a uniform cube, a finite disk, a ring on its axis, or a solid hemisphere. The three distractors come from seven symmetric shapes, including non-uniform $\rho(r)$ balls and $\rho(\lvert x\rvert)$ slabs (still symmetric, still solvable). The "none of them" option is always last.
- **(c)** $a$ from 2 to 5 cm, $b$ 2 to 5 cm larger; $r_1$ a fraction of $a$, $r_2$ between $a$ and $b$, $r_3$ beyond $b$. $Q_b$ from $\pm2$ to $\pm8$ nC, $Q_s$ from $\pm2$ to $\pm12$ nC, and in about one variant in ten $Q_s = -Q_b$, so the field outside the shell is zero. The method is the same; keep the signs: $E_r$ has the sign of $Q_{\text{enc}}$.
- **(d)** Five statements from a pool of twelve, at most one per theme, one to four true. Several depend on the charges: whether $\lvert\mathbf{E}\rvert$ grows across the shell, whether $E_r$ changes sign between $r_2$ and $r_3$ (it does when $Q_b$ and $Q_b+Q_s$ have opposite signs), and whether the field outside is zero.

## Related

- [[1-electrostatics/03-gauss-law-at-work#2-gausss-law-restated-for-use|Lecture 3 §2 Gauss's law, restated for use]] · [[1-electrostatics/03-gauss-law-at-work#3-the-three-symmetries|Lecture 3 §3 The three symmetries]] ([[1-electrostatics/03-gauss-law-at-work#3a-infinite-line-charge-cylindrical|§3a line]], [[1-electrostatics/03-gauss-law-at-work#3b-infinite-sheet-planar|§3b sheet]], [[1-electrostatics/03-gauss-law-at-work#3c-uniform-slab-planar-with-interior|§3c slab]]) · [[1-electrostatics/03-gauss-law-at-work#7-summary|Lecture 3 §7 Summary]]
- [[concepts/gauss-law|Gauss's law]] · [[concepts/symmetric-charge-distributions|Symmetric charge distributions]] · [[concepts/five-step-recipe|The 5-step recipe]] (when Gauss is not enough)
- Practice: [[practice/03-gauss-law-at-work#36-sphere-with-a-graded-density|3.6 Sphere with a graded density]], [[practice/03-gauss-law-at-work#31-two-sheets-of-charge|3.1 Two sheets of charge]], [[practice/02-coulombs-law-superposition-and-gauss#26-ring-of-charge-on-its-axis|2.6 Ring of charge on its axis]], and the list [[practice/topics#planar-cylindrical-and-spherical-symmetry|Planar, cylindrical and spherical symmetry]]
- [[exams/midterm-1#problem-types-and-traps|Midterm 1: problem types]] (type 2, Gauss's law for symmetric charge) · [[exams/final-practice#7-exam-1-material-a-charged-ball-in-two-shells|Final practice, problem 7: a charged ball in two shells]]
- [[0-toolkit/06-prairielearn-guide#practice-4--concept-checks-lectures-111|PrairieLearn guide: Practice 4]] · [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
