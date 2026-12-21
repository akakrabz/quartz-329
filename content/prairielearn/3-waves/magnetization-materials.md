---
title: "Magnetization current, B and H in a magnet, magnetic materials, a permeability interface"
description: "Worked variant (seed 5315) of the PrairieLearn question `magnetization-materials`: the bound current and fields of a rod magnet, classifying materials by χm, and B across a μ interface."
tags: [prairielearn, worked-variant, waves, magnetization]
aliases: ["magnetization-materials"]
---

This page works through the PrairieLearn question `waves/magnetization-materials`, which is the Lecture 17 question of **Practice 4 · Concept checks, Lectures 12–19**. It draws on [[3-maxwell-and-waves/17-magnetization-and-maxwells-equations-in-matter|Lecture 17]]: the magnetization current (§3), $\mathbf{H}$ in matter (§4), dia-, para- and ferromagnetism (§5) and boundary conditions in magnetic media (§6). The solenoid it compares with is from [[2-magnetostatics/13-current-sheets-solenoids-and-the-vector-potential|Lecture 13]]. It solves one variant (seed 5315). The variants on [pl.vops.ch](https://pl.vops.ch) have other numbers. The rod may lie along another axis and be magnetized along $+$ or $-$ that axis, the materials in (c) are drawn from a list, the interface can be any coordinate plane, and PrairieLearn shows six statements in (e), drawn from a pool of fifteen.

## The variant (seed 5315)

Magnetized matter (Lecture 17). Use $\mu_0 = 4\pi\times10^{-7}\ \mathrm{H/m}$.

**Parts (a) and (b): a rod magnet.** A long cylindrical sintered NdFeB magnet of radius $a = 4\ \mathrm{mm}$ and length $\ell = 20\ \mathrm{cm}$ lies along the $y$ axis, centred on the origin. It is uniformly magnetized,

$$
\mathbf{M} = -1000\,\hat y\ \ \mathrm{kA/m},
$$

and there is no free current anywhere. Let $\hat r$ be the unit vector pointing radially away from the rod's axis, and $\hat\phi$ the azimuthal unit vector, which circulates counterclockwise when seen from the $+y$ side (so that $\hat r\times\hat\phi = \hat y$).

**(a)** Give the magnitude of the magnetization (bound) surface current density on the rod's curved side wall, $\lvert\mathbf{J}_{sM}\rvert$ in $\mathrm{kA/m}$, and the current $I$ (in A) that a long air-core solenoid of the same size with $n = 2500$ turns per metre would have to carry to produce the same $\mathbf{B}$ inside. Then: where, and in which direction, does the rod's magnetization current flow?

- **A.** only on the two flat end faces, which are perpendicular to $\mathbf{M}$
- **B.** on the curved side wall, along the rod's axis (parallel or antiparallel to $\mathbf{M}$)
- **C.** on the curved side wall, along $-\hat\phi$
- **D.** nowhere: a uniform $\mathbf{M}$ has $\nabla\times\mathbf{M} = \mathbf{0}$
- **E.** on the curved side wall, along $+\hat\phi$

**(b)** On the axis, far from both ends, give the $y$ component of $\mathbf{B}$ inside the rod (signed: positive along $+\hat y$), in $\mathrm{mT}$, and choose the description of the fields there that is correct.

- **A.** $\mathbf{B}\approx\mu_0\mathbf{M}$ and $\mathbf{H}\approx\mathbf{0}$ inside; just outside the side wall $\mathbf{B}\approx\mathbf{0}$.
- **B.** $\mathbf{B}\approx\mu_0\mathbf{M}$ inside and $\mathbf{B}\approx\tfrac12\mu_0\mathbf{M}$ just outside the side wall, as on the two sides of a flat current sheet.
- **C.** $\mathbf{B}\approx\mu_0\mathbf{M}$ and $\mathbf{H}\approx\mathbf{M}$ inside; just outside the side wall $\mathbf{B}\approx\mathbf{0}$.
- **D.** $\mathbf{B}\approx\mathbf{0}$ and $\mathbf{H}\approx-\mathbf{M}$ inside, because the field of the bound current cancels the magnetization.
- **E.** $\mathbf{B}\approx\tfrac12\mu_0\mathbf{M}$ and $\mathbf{H}\approx-\tfrac12\mathbf{M}$ inside.

**(c)** Classify each material (diamagnetic, paramagnetic or ferromagnetic) from its susceptibility $\chi_m$ or its relative permeability $\mu_r = 1+\chi_m$ (handbook values; for ferromagnets, a typical small-field value, since their $B$ is not proportional to $H$).

1. a material with $\mu_r\approx 1.000\,012$
2. a material with $\mu_r\approx 250$
3. a material with $\chi_m\approx 2.7\times10^{-4}$
4. a material with $\chi_m\approx -9.6\times10^{-6}$
5. a material with $\chi_m\approx 5.0\times10^{3}$

**(d)** Two linear, isotropic magnetic media meet at the plane $y = 0$: medium 1, with $\mu_{r1} = 2$, fills $y \gt 0$, and medium 2, with $\mu_{r2} = 100$, fills $y \lt 0$. The interface carries no free surface current. Just inside medium 1 the flux density is

$$
\mathbf{B}_1 = -3\,\hat x + 7\,\hat y + 4\,\hat z\ \ \mathrm{mT}.
$$

Find $\mathbf{B}_2$ just inside medium 2 ($B_{2x}$, $B_{2y}$, $B_{2z}$ in mT), and the $y$ component of the magnetization $\mathbf{M}_2$ there (signed), $M_{2y}$ in $\mathrm{kA/m}$.

**(e)** Select every true statement. PrairieLearn shows six statements from this pool of fifteen (between one and four of the six are true):

1. For iron, $B/(\mu_0H)$ is not a material constant: it depends on $H$ and on the sample's magnetic history.
2. A diamagnetic sample is pulled toward the region of strongest field, as a paramagnet is.
3. In magnetostatics, $\oint_C\mathbf{H}\cdot d\mathbf{l}$ equals the *free* current through $C$, even where $C$ runs through magnetized material.
4. $\nabla\cdot\mathbf{H} = 0$ everywhere, including across an interface between media with different $\mu$.
5. The magnetization current density $\nabla\times\mathbf{M}$ has zero divergence, so it never piles up charge anywhere.
6. In a linear medium $\mathbf{H} = \mathbf{B}/\mu-\mathbf{M}$.
7. A magnetized ferromagnet can have $\mathbf{B}\neq\mathbf{0}$ where $\mathbf{H} = \mathbf{0}$ (on the hysteresis loop this is the remanence $B_r$).
8. In a diamagnetic material, $\mathbf{M}$ points opposite to $\mathbf{H}$.
9. With no free surface current, the tangential component of $\mathbf{B}$ is continuous across an interface between media with different $\mu$.
10. The coercivity $H_c$ is the size of the reverse field needed to bring $B$ back to zero after the material has been magnetized.
11. A paramagnet responds to a field through domains that grow and turn, as a ferromagnet does but more weakly.
12. In part (d), the field lines in medium 2 make a larger angle with the interface normal than those in medium 1.
13. In a linear medium $\mathbf{M} = \mu_0\chi_m\mathbf{H}$, just as $\mathbf{P} = \epsilon_0\chi_e\mathbf{E}$.
14. $\mathbf{H} = \mathbf{B}/\mu_0-\mathbf{M}$ holds in every material, linear or not.
15. Switching off the applied field always returns a ferromagnet to $\mathbf{M} = \mathbf{0}$.

The letters label the choices in the order rendered for this seed; PrairieLearn may display them in another order. Try it on paper before reading on.

## The plan

> [!recipe] Route
> 1. Bound current: $\nabla\times\mathbf{M}$ in the volume, $\mathbf{J}_{sM} = \mathbf{M}\times\hat n$ on each surface, with $\hat n$ the **outward** normal. Do the cross product with this rod's unit vectors.
> 2. A uniformly magnetized long rod is a solenoid with $nI$ replaced by $M$. So $\mathbf{B}\approx\mu_0\mathbf{M}$ inside, far from the ends, and $\mathbf{H} = \mathbf{B}/\mu_0 - \mathbf{M}\approx\mathbf{0}$.
> 3. Classify by $\chi_m = \mu_r - 1$: negative means dia, small and positive means para, $\gg 1$ means ferro.
> 4. At the interface: normal $\mathbf{B}$ is continuous, tangential $\mathbf{H}$ is continuous (no free $\mathbf{J}_s$). So the tangential $\mathbf{B}$ scales by $\mu_{r2}/\mu_{r1}$. Then $\mathbf{M}_2 = \chi_{m2}\mathbf{H}_2$, with no $\mu_0$.

## Solution

### (a) The bound current and the equivalent solenoid

**Volume.** $\mathbf{M}$ is uniform, so $\nabla\times\mathbf{M} = \mathbf{0}$: there is no volume current.

**End faces.** The outward normal is $\pm\hat y$, parallel to $\mathbf{M}$, so $\mathbf{M}\times\hat n = \mathbf{0}$: no current there.

**Side wall.** The outward normal is $\hat r$. From $\hat r\times\hat\phi = \hat y$, the cyclic order $(\hat r, \hat\phi, \hat y)$ gives $\hat y\times\hat r = \hat\phi$. So

$$
\mathbf{J}_{sM} = \mathbf{M}\times\hat r = (-1000\,\hat y)\times\hat r = -1000\,\hat\phi\ \ \mathrm{kA/m}.
$$

The magnitude is $M_0 = 1000\ \mathrm{kA/m}$. It circulates round the side wall like a solenoid's winding, with the sense $-\hat\phi$.

**Equivalent solenoid.** An air-core solenoid has $B = \mu_0nI$ inside, and the rod has $B = \mu_0M_0$. Equal fields need $nI = M_0$:

$$
I = \frac{M_0}{n} = \frac{1000\times10^{3}\ \mathrm{A/m}}{2500\ \mathrm{m^{-1}}} = 400\ \mathrm{A}.
$$

That is how strong a permanent magnet is.

Choice **C** ($-\hat\phi$) is right. E ($+\hat\phi$) is the sign slip you get from writing $\hat n\times\mathbf{M}$ or using the inward normal. B is impossible because $\mathbf{M}\times\hat n$ is perpendicular to $\mathbf{M}$. A is wrong because the end faces have $\hat n\parallel\mathbf{M}$. D forgets that $\mathbf{M}$ drops to zero across the side wall, and that edge carries current.

(After you submit, the course's answer panel for this variant says "$-\hat\phi$ comes from writing $\hat n\times\mathbf{M}$". That sentence is written for rods magnetized along $+\hat y$ and is backwards here. The graded key, $-\hat\phi$, is correct.)

**$\lvert\mathbf{J}_{sM}\rvert = 1000\ \mathrm{kA/m}$, $I = 400\ \mathrm{A}$, choice C.**

### (b) B and H inside the rod

The rod is $\ell/a = 50$ radii long, so far from the ends it looks like an infinite solenoid with $nI\to M$. The field is $\mathbf{B}\approx\mu_0\mathbf{M}$ inside and $\mathbf{B}\approx\mathbf{0}$ just outside the side wall:

$$
B_y = \mu_0M_y = (4\pi\times10^{-7})(-1000\times10^{3})\ \mathrm{T} = -1.257\ \mathrm{T} = -1257\ \mathrm{mT}.
$$

Then $\mathbf{H} = \mathbf{B}/\mu_0 - \mathbf{M}\approx\mathbf{M} - \mathbf{M} = \mathbf{0}$. That is a permanent magnet sitting at its remanence.

Choice **A** is right.

- B treats the side wall like a flat sheet. A closed cylindrical sheet confines its field inside, so just outside it is about zero.
- C uses the vacuum relation $\mathbf{H} = \mathbf{B}/\mu_0$ inside matter.
- D carries over the dielectric picture with the wrong sign. Inside a current loop the field points along the loop's moment, so the bound current adds to $\mathbf{B}$.
- E gives the values at the centre of an end face, where only half the equivalent solenoid lies on one side.

**$B_y = -1257\ \mathrm{mT}$, choice A.**

### (c) Classifying the materials

Turn every entry into $\chi_m = \mu_r - 1$ and read its sign and size.

1. $\mu_r = 1.000\,012$ gives $\chi_m = 1.2\times10^{-5}$: positive and $\ll 1$, so **paramagnetic**.
2. $\mu_r = 250$ gives $\chi_m \approx 249 \gg 1$, so **ferromagnetic**.
3. $\chi_m = 2.7\times10^{-4}$: positive and $\ll 1$, so **paramagnetic**.
4. $\chi_m = -9.6\times10^{-6}$: negative, so **diamagnetic**.
5. $\chi_m = 5.0\times10^{3} \gg 1$, so **ferromagnetic**.

The tiny $\mu_r$ in entry 1 is the trap: anything just above 1 is paramagnetic, however close it is to 1.

### (d) B across the interface, and M₂

The interface is $y = 0$, so the normal component is $B_y$ and the tangential components are $B_x$ and $B_z$.

**Normal $\mathbf{B}$ is continuous** ($\nabla\cdot\mathbf{B} = 0$ on a pillbox): $B_{2y} = B_{1y} = 7\ \mathrm{mT}$.

**Tangential $\mathbf{H}$ is continuous** (no free surface current): $\mathbf{B}_{2t}/\mu_2 = \mathbf{B}_{1t}/\mu_1$. So the tangential components are multiplied by $\mu_{r2}/\mu_{r1} = 100/2 = 50$:

$$
B_{2x} = 50(-3) = -150\ \mathrm{mT},\qquad B_{2z} = 50(4) = 200\ \mathrm{mT}.
$$

$$
\mathbf{B}_2 = -150\,\hat x + 7\,\hat y + 200\,\hat z\ \ \mathrm{mT}.
$$

**Magnetization.** First $H_{2y} = B_{2y}/(\mu_{r2}\mu_0)$, then $M_{2y} = \chi_{m2}H_{2y}$ with $\chi_{m2} = \mu_{r2} - 1 = 99$:

$$
H_{2y} = \frac{7\times10^{-3}}{100\,(4\pi\times10^{-7})} = 55.70\ \mathrm{A/m},\qquad M_{2y} = 99\,(55.70) = 5515\ \mathrm{A/m} = 5.515\ \mathrm{kA/m}.
$$

Check: $\mu_0(H_{2y} + M_{2y}) = (4\pi\times10^{-7})(5570.4) = 7.0\ \mathrm{mT} = B_{2y}$. Note that $H_y$ itself is not continuous: $H_{1y} = B_{1y}/(2\mu_0) = 2785\ \mathrm{A/m}$.

**$B_{2x} = -150$, $B_{2y} = 7$, $B_{2z} = 200\ \mathrm{mT}$; $M_{2y} = 5.515\ \mathrm{kA/m}$.**

### (e) The statement pool

Judge whichever six PrairieLearn shows you:

1. **True.** Ferromagnets are non-linear and hysteretic. A tabulated $\mu_r$ is only a typical small-field slope.
2. **False.** Diamagnets are weakly pushed out of strong-field regions. Paramagnets are pulled in.
3. **True.** $\nabla\times\mathbf{H} = \mathbf{J}_{\text{free}}$: the magnetization current has been absorbed into $\mathbf{H}$.
4. **False.** The law is $\nabla\cdot\mathbf{B} = 0$. At an interface $B_n$ is continuous, so $H_n = B_n/\mu$ jumps (part (d)).
5. **True.** The divergence of a curl is zero: bound loop currents close on themselves.
6. **False.** $\mathbf{B}/\mu$ already is $\mathbf{H}$. The correct forms are $\mathbf{H} = \mathbf{B}/\mu_0 - \mathbf{M} = \mathbf{B}/\mu$.
7. **True.** That is a permanent magnet, like the rod in (b).
8. **True.** $\chi_m \lt 0$, so $\mathbf{M} = \chi_m\mathbf{H}$ is antiparallel to $\mathbf{H}$.
9. **False.** Tangential $\mathbf{H}$ is continuous. Tangential $\mathbf{B}$ jumps by the ratio of the permeabilities (×50 in part (d)).
10. **True.** That is the definition of coercivity on the hysteresis loop.
11. **False.** Domains belong to ferromagnets only. A paramagnet's atomic moments are partly aligned against thermal agitation.
12. **True.** $\tan\theta$ from the normal is $\lvert B_t\rvert/B_n$. In medium 1 that is $5/7$ ($35.5^\circ$). In medium 2 it is $250/7$ ($88.4^\circ$). In general $\tan\theta_1/\tan\theta_2 = \mu_1/\mu_2$, and here $\mu_{r2} \gt \mu_{r1}$.
13. **False.** $\mathbf{M}$ and $\mathbf{H}$ are both in A/m, so $\mathbf{M} = \chi_m\mathbf{H}$ with no $\mu_0$.
14. **True.** It is the definition of $\mathbf{H}$. Only $\mathbf{B} = \mu\mathbf{H}$ needs a linear medium.
15. **False.** Hysteresis: a remanent magnetization survives at $H = 0$.

**True: 1, 3, 5, 7, 8, 10, 12, 14. False: 2, 4, 6, 9, 11, 13, 15.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\lvert\mathbf{J}_{sM}\rvert$ | $1000\ \mathrm{kA/m}$ |
| (a) | $I$ (equivalent solenoid) | $400\ \mathrm{A}$ |
| (a) | where and which way | C: side wall, along $-\hat\phi$ |
| (b) | $B_y$ inside | $-1257\ \mathrm{mT}$ |
| (b) | fields inside | A: $\mathbf{B}\approx\mu_0\mathbf{M}$, $\mathbf{H}\approx\mathbf{0}$, $\mathbf{B}\approx\mathbf{0}$ outside |
| (c) | classes 1–5 | para, ferro, para, dia, ferro |
| (d) | $B_{2x}$, $B_{2y}$, $B_{2z}$ | $-150$, $7$, $200\ \mathrm{mT}$ |
| (d) | $M_{2y}$ | $5.515\ \mathrm{kA/m}$ |
| (e) | true in the pool | 1, 3, 5, 7, 8, 10, 12, 14 |

## Traps

> [!trap] What this question is built to catch
> - $\hat n\times\mathbf{M}$ instead of $\mathbf{M}\times\hat n$, or the inward normal: either one reverses the bound current.
> - $\mathbf{H} = \mathbf{B}/\mu_0$ inside a magnet. In matter $\mathbf{H} = \mathbf{B}/\mu_0 - \mathbf{M}$, which is about $\mathbf{0}$ inside a long rod magnet.
> - Treating the closed side wall like a flat sheet ($\tfrac12$ on each side). A solenoid's field stays inside.
> - Carrying both $B_n$ and $\mathbf{B}_t$ across unchanged. Only $B_n$ and $\mathbf{H}_t$ are continuous, so $\mathbf{B}_t$ scales by $\mu_2/\mu_1$.
> - $\mathbf{M} = \mu_0\chi_m\mathbf{H}$: there is no $\mu_0$, because $\mathbf{M}$ and $\mathbf{H}$ have the same unit.
> - Calling a material with $\mu_r$ just above 1 "non-magnetic" or diamagnetic. The sign of $\chi_m$ decides.

## How the variants differ

- **Rod.** The axis is $x$, $y$ or $z$, and $\mathbf{M}$ points along $+$ or $-$ that axis. The current is along $+\hat\phi$ for $+$ and $-\hat\phi$ for $-$, with $\hat\phi$ defined by $\hat r\times\hat\phi = \hat u$. The material sets $M_0$ (NdFeB, samarium-cobalt, alnico or hard ferrite, 300–1100 kA/m). $a$, $\ell$ and $n$ change, so $I = M_0/n$ changes. The method is the same.
- **Classification.** One diamagnet, one paramagnet and one ferromagnet are always present, plus two more from the pool (bismuth, water, copper, aluminium, platinum, liquid oxygen, iron, mumetal and others). Each is shown as either $\chi_m$ or $\mu_r$.
- **Interface.** The plane is $x$, $y$ or $z = 0$, with random $\mu_{r1}$ and $\mu_{r2}$ (medium 2 can have the smaller $\mu$) and random integer components of $\mathbf{B}_1$. Statement 12 is true exactly when $\mu_{r2} \gt \mu_{r1}$.
- **Pool.** The fifteen statements are always the same; only statement 12's truth depends on the variant. PrairieLearn picks six of them.

## Related

- [[3-maxwell-and-waves/17-magnetization-and-maxwells-equations-in-matter#3-the-magnetization-current|Lecture 17 §3: the magnetization current]] · [[3-maxwell-and-waves/17-magnetization-and-maxwells-equations-in-matter#4-h-redefined-maxwells-equations-in-matter|§4: H redefined]] · [[3-maxwell-and-waves/17-magnetization-and-maxwells-equations-in-matter#5-dia--para--and-ferromagnetism|§5: dia-, para- and ferromagnetism]] · [[3-maxwell-and-waves/17-magnetization-and-maxwells-equations-in-matter#6-boundary-conditions-in-magnetic-media|§6: boundary conditions]]
- [[concepts/magnetization|Magnetization]] · [[concepts/permeability|Permeability]] · [[concepts/magnetic-materials|Dia-, para- and ferromagnetism]] · [[concepts/boundary-conditions|Boundary conditions]] · [[concepts/solenoids-and-toroids|Solenoids and toroids]]
- [[practice/17-magnetization-and-maxwell-in-matter|Practice: magnetization and Maxwell in matter]]
- [[0-toolkit/05-lectures-11-20-summary#7-magnetic-materials-lecture-17|Lectures 11–20 summary §7]] · [[exams/exam-2|Exam 2]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
