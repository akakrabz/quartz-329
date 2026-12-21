---
title: "Flux through a plane from two point charges"
description: "Worked variant (seed 9087) of the PrairieLearn question `flux-through-plane`: the flux of D through the whole z = 0 plane from +2Q above and −Q below, with the normal pointing down, by the half-space argument and superposition."
tags: [prairielearn, worked-variant, electrostatics, exam-1]
aliases: ["flux-through-plane"]
---

This is the PrairieLearn question `electrostatics/flux-through-plane`, in **Practice 2 · Electrostatics problems (Lectures 1–10)** (the Lecture 3 flux question there). It is the in-class challenge question of [[1-electrostatics/03-gauss-law-at-work#2-gausss-law-restated-for-use|Lecture 3 §2]] with other numbers, and it uses flux from [[1-electrostatics/03-gauss-law-at-work#1-flux-counting-arrows-through-a-surface|Lecture 3 §1]] and Gauss's law from [[1-electrostatics/02-coulombs-law-superposition-and-gauss#5-from-coulomb-to-gauss|Lecture 2 §5]]. This page solves one variant (seed 9087). The variants on [pl.vops.ch](https://pl.vops.ch) change the two charges (sizes and signs) and, in about one variant in three, the direction of the plane's normal; the method never changes.

## The variant (seed 9087)

A point charge $+2Q$ sits at $(0,0,+h)$ and a point charge $-Q$ sits at $(0,0,-h)$, in free space. Take the normal of the entire $z = 0$ plane to be $\hat{n} = -\hat{z}$.

What is the electric flux $\psi_E = \displaystyle\int_{z=0}\mathbf{D}\cdot\hat{n}\,dS$ through the whole plane?

- $Q$
- $-\dfrac{3Q}{2}$
- $\dfrac{3Q}{2}$
- $-\dfrac{Q}{2}$
- $\dfrac{Q}{2}$

Try it yourself before reading on.

## The plan

> [!recipe] Route
> 1. Flux is linear in $\mathbf{D}$, so take one charge at a time and add the two fluxes.
> 2. A point charge sends exactly half of its flux through any infinite plane that does not contain it: magnitude $\lvert q\rvert/2$.
> 3. For the sign, ask which way that charge's lines cross the plane, then compare with $\hat{n}$: along $\hat{n}$ is $+$, against is $-$.
> 4. Add. Do **not** use $Q_{\text{enc}}$: the plane is an open surface.

## Solution

<figure class="ece-fig">
<svg viewBox="0 0 560 250" width="560" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="13"><line x1="15" y1="125" x2="265" y2="125" stroke="var(--muted)" stroke-width="3"/><line x1="149.5" y1="70.5" x2="263.0" y2="136.0" stroke="var(--accent)" stroke-width="1.5"/><polygon points="211.9,106.5 204.1,106.1 207.6,100.0" fill="var(--accent)"/><line x1="145.5" y1="74.5" x2="185.6" y2="144.1" stroke="var(--accent)" stroke-width="1.5"/><polygon points="167.6,112.8 161.0,108.5 167.1,105.0" fill="var(--accent)"/><line x1="140.0" y1="76.0" x2="140.0" y2="147.0" stroke="var(--accent)" stroke-width="1.5"/><polygon points="140.0,115.1 136.5,108.1 143.5,108.1" fill="var(--accent)"/><line x1="134.5" y1="74.5" x2="94.4" y2="144.1" stroke="var(--accent)" stroke-width="1.5"/><polygon points="112.4,112.8 112.9,105.0 119.0,108.5" fill="var(--accent)"/><line x1="130.5" y1="70.5" x2="17.0" y2="136.0" stroke="var(--accent)" stroke-width="1.5"/><polygon points="68.1,106.5 72.4,100.0 75.9,106.1" fill="var(--accent)"/><line x1="130.5" y1="59.5" x2="110.6" y2="48.0" stroke="var(--accent)" stroke-width="1.5" stroke-dasharray="4 3" opacity="0.6"/><polygon points="119.5,53.2 127.3,53.6 123.8,59.7" stroke-dasharray="4 3" opacity="0.6" fill="var(--accent)"/><line x1="134.5" y1="55.5" x2="123.0" y2="35.6" stroke="var(--accent)" stroke-width="1.5" stroke-dasharray="4 3" opacity="0.6"/><polygon points="128.2,44.5 134.7,48.8 128.6,52.3" stroke-dasharray="4 3" opacity="0.6" fill="var(--accent)"/><line x1="140.0" y1="54.0" x2="140.0" y2="31.0" stroke="var(--accent)" stroke-width="1.5" stroke-dasharray="4 3" opacity="0.6"/><polygon points="140.0,41.4 143.5,48.4 136.5,48.4" stroke-dasharray="4 3" opacity="0.6" fill="var(--accent)"/><line x1="145.5" y1="55.5" x2="157.0" y2="35.6" stroke="var(--accent)" stroke-width="1.5" stroke-dasharray="4 3" opacity="0.6"/><polygon points="151.8,44.5 151.4,52.3 145.3,48.8" stroke-dasharray="4 3" opacity="0.6" fill="var(--accent)"/><line x1="149.5" y1="59.5" x2="169.4" y2="48.0" stroke="var(--accent)" stroke-width="1.5" stroke-dasharray="4 3" opacity="0.6"/><polygon points="160.5,53.2 156.2,59.7 152.7,53.6" stroke-dasharray="4 3" opacity="0.6" fill="var(--accent)"/><circle cx="140" cy="65" r="10" fill="var(--accent)"/><text x="140" y="18" text-anchor="middle" fill="var(--accent)">+2Q at z = +h, alone</text><text x="240" y="143" text-anchor="end" font-size="12" fill="var(--muted)">z = 0</text><line x1="248" y1="129" x2="248" y2="159" stroke="var(--hi)" stroke-width="2.4"/><polygon points="248,167 243,157 253,157" fill="var(--hi)"/><text x="240" y="165" text-anchor="end" fill="var(--hi)">n̂</text><line x1="295" y1="125" x2="545" y2="125" stroke="var(--muted)" stroke-width="3"/><line x1="449.4" y1="202.0" x2="429.5" y2="190.5" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="4 3" opacity="0.6"/><polygon points="438.5,195.7 446.3,196.1 442.8,202.2" stroke-dasharray="4 3" opacity="0.6" fill="var(--accent2)"/><line x1="437.0" y1="214.4" x2="425.5" y2="194.5" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="4 3" opacity="0.6"/><polygon points="430.7,203.5 437.2,207.8 431.1,211.3" stroke-dasharray="4 3" opacity="0.6" fill="var(--accent2)"/><line x1="420.0" y1="219.0" x2="420.0" y2="196.0" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="4 3" opacity="0.6"/><polygon points="420.0,206.3 423.5,213.3 416.5,213.3" stroke-dasharray="4 3" opacity="0.6" fill="var(--accent2)"/><line x1="403.0" y1="214.4" x2="414.5" y2="194.5" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="4 3" opacity="0.6"/><polygon points="409.3,203.5 408.9,211.3 402.8,207.8" stroke-dasharray="4 3" opacity="0.6" fill="var(--accent2)"/><line x1="390.6" y1="202.0" x2="410.5" y2="190.5" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="4 3" opacity="0.6"/><polygon points="401.5,195.7 397.2,202.2 393.7,196.1" stroke-dasharray="4 3" opacity="0.6" fill="var(--accent2)"/><line x1="297.0" y1="114.0" x2="410.5" y2="179.5" stroke="var(--accent2)" stroke-width="1.5"/><polygon points="359.4,150.0 351.6,149.6 355.1,143.5" fill="var(--accent2)"/><line x1="374.4" y1="105.9" x2="414.5" y2="175.5" stroke="var(--accent2)" stroke-width="1.5"/><polygon points="396.4,144.2 389.9,139.9 396.0,136.4" fill="var(--accent2)"/><line x1="420.0" y1="103.0" x2="420.0" y2="174.0" stroke="var(--accent2)" stroke-width="1.5"/><polygon points="420.0,142.1 416.5,135.1 423.5,135.1" fill="var(--accent2)"/><line x1="465.6" y1="105.9" x2="425.5" y2="175.5" stroke="var(--accent2)" stroke-width="1.5"/><polygon points="443.6,144.2 444.0,136.4 450.1,139.9" fill="var(--accent2)"/><line x1="543.0" y1="114.0" x2="429.5" y2="179.5" stroke="var(--accent2)" stroke-width="1.5"/><polygon points="480.6,150.0 484.9,143.5 488.4,149.6" fill="var(--accent2)"/><circle cx="420" cy="185" r="10" fill="var(--accent2)"/><text x="420" y="244" text-anchor="middle" fill="var(--accent2)">−Q at z = −h, alone</text><text x="295" y="143" text-anchor="start" font-size="12" fill="var(--muted)">z = 0</text><line x1="528" y1="129" x2="528" y2="159" stroke="var(--hi)" stroke-width="2.4"/><polygon points="528,167 523,157 533,157" fill="var(--hi)"/><text x="520" y="165" text-anchor="end" fill="var(--hi)">n̂</text></svg>
<figcaption>Each charge on its own. Solid lines are the half that cross the z = 0 plane; dashed lines never reach it. The +2Q above sends its lines down through the plane, and the lines that reach the −Q below also come down through the plane. With n̂ pointing down, both crossings are along n̂.</figcaption>
</figure>

### One idea: half of a point charge's flux crosses any plane

Gauss's law says the flux of $\mathbf{D}$ out of a closed surface around a point charge $q$ is $q$. The charge's field lines spread out uniformly in every direction. An infinite plane that does not contain the charge cuts off one whole half of space as seen from the charge, so exactly half of the lines cross it. The flux through the plane therefore has magnitude $\lvert q\rvert/2$. Its sign depends only on whether those lines cross along or against the chosen $\hat{n}$.

(If you want it with an integral: for a charge $q$ at height $h$ above the plane, $D_z = -\dfrac{qh}{4\pi(\rho^2+h^2)^{3/2}}$ on the plane, and $\displaystyle\int_0^\infty D_z\,2\pi\rho\,d\rho = -\dfrac{q}{2}$ for the normal $+\hat{z}$.)

### The charge $+2Q$ above the plane

A positive charge's field points away from it. The half of its lines that reach the plane come down through it, along $-\hat{z}$. That is along $\hat{n} = -\hat{z}$, so the contribution is positive:

$$
\psi_{\text{above}} = +\frac{2Q}{2} = +Q .
$$

### The charge $-Q$ below the plane

A negative charge's field points toward it. The lines that cross the plane are on their way down to the charge below, so they also cross along $-\hat{z}$, along $\hat{n}$. The contribution is positive again:

$$
\psi_{\text{below}} = +\frac{Q}{2}.
$$

Note what happened: a *positive* charge above and a *negative* charge below both push flux the same way (downward) through the plane. The sign comes from the crossing direction, not from the sign of the charge alone.

### Add

$$
\psi_E = \psi_{\text{above}} + \psi_{\text{below}} = Q + \frac{Q}{2} = \frac{3Q}{2}.
$$

### Why the other choices are wrong

- $-\dfrac{3Q}{2}$: the right magnitude with the normal taken as $+\hat{z}$. Flipping $\hat{n}$ flips every sign.
- $Q$: the enclosed charge $+2Q - Q$. That is the flux through a *closed* surface around both charges, not through an open plane.
- $\dfrac{Q}{2}$: each charge given the sign of its own charge, $+\dfrac{2Q}{2} - \dfrac{Q}{2}$. The $-Q$ term has the wrong sign: its lines cross along $\hat{n}$.
- $-\dfrac{Q}{2}$: the same slip with the sign of the whole answer flipped.

**$\psi_E = \dfrac{3Q}{2}$.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| — | $\psi_E$ through $z = 0$, $\hat{n} = -\hat{z}$ | $\dfrac{3Q}{2}$ |

## Traps

> [!trap] What this question is built to catch
> - **The sign comes from the crossing direction relative to $\hat{n}$,** not from the sign of the charge. A positive charge above and a negative charge below both send flux downward.
> - **An open surface is not a closed one.** Adding the charges ($+2Q - Q = Q$) gives the closed-surface answer; through the plane each charge contributes only half, with its own sign.
> - **Read $\hat{n}$ off the statement.** The same configuration gives $-\tfrac{3Q}{2}$ with $\hat{n} = +\hat{z}$.
> - **Half, not all.** Each charge sends exactly $\lvert q\rvert/2$ through an infinite plane, however close it is to the plane.

## How the variants differ

`server.py` randomizes three things:

- the charge above, $q_{\text{above}}$, from $\pm Q$, $\pm2Q$, $\pm3Q$;
- the charge below, $q_{\text{below}}$, from the same list;
- the normal: $\hat{n} = +\hat{z}$ in about two variants out of three, $-\hat{z}$ otherwise.

The result is always

$$
\psi_E = \frac{q_{\text{below}} - q_{\text{above}}}{2}\ \text{for}\ \hat{n} = +\hat{z},\qquad \psi_E = \frac{q_{\text{above}} - q_{\text{below}}}{2}\ \text{for}\ \hat{n} = -\hat{z}.
$$

A charge above sends its flux down if positive and up if negative; a charge below sends it up if positive and down if negative. Two equal charges with $\hat{n}$ either way give $\psi_E = 0$, which then appears as a choice. The four distractors are the first four distinct wrong values in this list of slips: both charges as $+q/2$ with their own signs; the same with the sign flipped; the enclosed charge $q_{\text{above}} + q_{\text{below}}$; the reversed normal; the above and below signs swapped; zero; then answers that count only one charge.

## Related

- [[1-electrostatics/03-gauss-law-at-work#1-flux-counting-arrows-through-a-surface|Lecture 3 §1 Flux]] · [[1-electrostatics/03-gauss-law-at-work#2-gausss-law-restated-for-use|Lecture 3 §2 Gauss's law, restated for use]] · [[1-electrostatics/02-coulombs-law-superposition-and-gauss#5-from-coulomb-to-gauss|Lecture 2 §5 From Coulomb to Gauss]]
- [[concepts/flux|Flux]] · [[concepts/gauss-law|Gauss's law]] · [[concepts/superposition|Superposition]]
- Worked problem with other charges and both normals: [[problems/flux-through-a-plane-from-two-charges|Flux through a plane from two point charges]]
- Practice: [[practice/03-gauss-law-at-work#37-point-charge-flux-through-a-disk|3.7 Point-charge flux through a disk]], [[practice/03-gauss-law-at-work#312-flux-bookkeeping-line-and-sheet|3.12 Flux bookkeeping, line and sheet]], and the list [[practice/topics#gausss-law-and-flux|Gauss's law and flux]]
- [[exams/exam-1#problem-types-and-traps|Exam 1: problem types]] (type 3, point charges and the flux through a plane)
- [[0-toolkit/06-prairielearn-guide#practice-2--electrostatics-problems-lectures-110|PrairieLearn guide: Practice 2]] · [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
