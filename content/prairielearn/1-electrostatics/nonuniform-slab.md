---
title: "Gauss's law: non-uniform charged slab"
description: "Worked variant (seed 1869) of the PrairieLearn question `nonuniform-slab`: a slab with ρ = ρ0|x/a|, its charge per unit area, the field inside and outside from a two-cap pillbox, and the potential at x = 4a with V(0) = 0."
tags: [prairielearn, worked-variant, electrostatics, exam-1]
aliases: ["nonuniform-slab"]
---

This is the PrairieLearn question `electrostatics/nonuniform-slab`, the randomized version of the slab problem of the FA26 Exam 1 family. It is in **Practice 2 · Electrostatics problems (Lectures 1–10)**, in **Practice 9 · Final review** (among its Lectures 1–10 questions), and in the Lectures 1–10 pool of **Practice Exam 3 · Final practice exam**. It uses the pillbox and the uniform slab of [[1-electrostatics/03-gauss-law-at-work#3c-uniform-slab-planar-with-interior|Lecture 3 §3c]] and the potential from a field, [[1-electrostatics/05-curl-free-fields-and-the-electrostatic-potential#5-from-e-to-v-two-recipes|Lecture 5 §5]]. This page solves one variant (seed 1869), which has the linear profile $\lvert x/a\rvert^1$. The variants on [pl.vops.ch](https://pl.vops.ch) change $\rho_0$, $a$, $b$ and the interior point, and also the **power** of the profile: $\lvert x/a\rvert^2$ or $\lvert x/a\rvert^3$ instead of $\lvert x/a\rvert$ (see [How the variants differ](#how-the-variants-differ)).

## The variant (seed 1869)

An infinite slab of charge occupies $-a \lt x \lt a$ (with $a = 10\ \text{mm}$) and extends without limit in $y$ and $z$. Its volume charge density is

$$
\rho(x) = \begin{cases}\rho_0\left\lvert\dfrac{x}{a}\right\rvert, & \lvert x\rvert \lt a\\[6pt] 0, & \lvert x\rvert \gt a\end{cases}
\qquad \rho_0 = 10\ \text{nC/m}^3 .
$$

Use $\epsilon_0 = 8.854\times10^{-12}\ \text{F/m}$.

**(a)** Total charge per unit area of the slab (per unit area parallel to the $yz$-plane): $\rho_s^{\text{tot}}$ in nC/m².

**(b)** Using Gauss's law, find the magnitude of $\mathbf{E}$ at the interior point $x = \tfrac14 a$, and at any exterior point $x \gt a$: $\lvert\mathbf{E}(x = \tfrac14 a)\rvert$ and $\lvert\mathbf{E}(x \gt a)\rvert$ in V/m.

**(c)** Taking $V(0) = 0$, find the potential at $x = b = 4a$: $V(b)$ in V.

Try it yourself before reading on.

## The plan

> [!recipe] Route
> 1. Charge per area: integrate $\rho$ across the thickness. The profile is even, so do $0$ to $a$ and double.
> 2. Symmetry: $\rho$ is even in $x$, so $E_x$ is odd, $E_x(0) = 0$, and the field points away from the mid-plane on both sides.
> 3. Pillbox with caps at $\pm x$: **both** caps carry flux, $2\epsilon_0E_xA = Q_{\text{enc}}$, and $Q_{\text{enc}}$ is an integral because $\rho$ varies.
> 4. Outside, the pillbox encloses everything: the field of a sheet carrying $\rho_s^{\text{tot}}$. Check that the two expressions agree at $x = a$.
> 5. Potential: $V(b) = -\int_0^b E_x\,dx$, split at $x = a$ where $E_x$ changes form.

## Solution

### (a) Charge per unit area

Think of a column of the slab with cross-section $A$ in the $yz$-plane. Its charge is $A\int_{-a}^{a}\rho\,dx$, so the charge per unit area is that integral. The profile is even, so integrate from $0$ to $a$ and double:

$$
\rho_s^{\text{tot}} = \int_{-a}^{a}\rho_0\frac{\lvert x\rvert}{a}\,dx = \frac{2\rho_0}{a}\int_0^a x\,dx = \frac{2\rho_0}{a}\cdot\frac{a^2}{2} = \rho_0 a .
$$

With numbers, $\rho_0 a = (10\ \text{nC/m}^3)(0.010\ \text{m}) = 0.1\ \text{nC/m}^2$.

A uniform slab of the same peak density would hold $2\rho_0a$; the linear profile holds half of that.

**$\rho_s^{\text{tot}} = 0.1\ \text{nC/m}^2$.**

### (b) The field inside and outside

**Symmetry.** $\rho$ depends only on $x$ and is even. So $\mathbf{E} = E_x(x)\,\hat{x}$, and $E_x$ is odd: $E_x(-x) = -E_x(x)$, which forces $E_x(0) = 0$. For positive charge the field points away from the mid-plane on both sides.

**Surface.** A pillbox with caps of area $A$ at $-x$ and $+x$. The sides are parallel to $\mathbf{D}$ and carry no flux. On each cap the outward normal and the field both point away from the mid-plane, so each cap contributes $D_x(x)A$. Gauss's law:

$$
2\epsilon_0E_x(x)\,A = Q_{\text{enc}} = A\int_{-x}^{x}\rho(x')\,dx' .
$$

**Inside** ($0 \lt x \lt a$). The enclosed charge per area is an integral, because $\rho$ varies:

$$
\int_{-x}^{x}\rho_0\frac{\lvert x'\rvert}{a}\,dx' = \frac{2\rho_0}{a}\cdot\frac{x^2}{2} = \frac{\rho_0x^2}{a}
\quad\Longrightarrow\quad
E_x = \frac{\rho_0\,x^2}{2\epsilon_0 a}.
$$

At $x = a/4 = 2.5\ \text{mm}$:

$$
E_x = \frac{(10\times10^{-9})(2.5\times10^{-3})^2}{2(8.854\times10^{-12})(0.010)} = \frac{6.25\times10^{-14}}{1.771\times10^{-13}} = 0.3529\ \text{V/m}.
$$

**Outside** ($x \gt a$). The pillbox now encloses the whole slab, $\rho_s^{\text{tot}}A = \rho_0aA$, whatever $x$ is:

$$
2\epsilon_0E_xA = \rho_0aA \quad\Longrightarrow\quad E_x = \frac{\rho_0a}{2\epsilon_0} = \frac{(10\times10^{-9})(0.010)}{2(8.854\times10^{-12})} = 5.647\ \text{V/m}.
$$

**Checks.** At $x = a$ the inside formula gives $\rho_0a^2/(2\epsilon_0a) = \rho_0a/(2\epsilon_0)$, the outside value: $E_x$ is continuous, as it must be with no surface charge at the faces. Outside, the slab looks like a sheet with $\rho_s = \rho_0a$, whose field is $\rho_s/(2\epsilon_0)$, the same. And inside, $\epsilon_0\,dE_x/dx = \rho_0x/a = \rho(x)$.

**$\lvert\mathbf{E}(a/4)\rvert = 0.3529\ \text{V/m}$, $\lvert\mathbf{E}(x \gt a)\rvert = 5.647\ \text{V/m}$.**

### (c) The potential at $x = b = 4a$

The potential difference is minus the line integral of $\mathbf{E}$:

$$
V(b) - V(0) = -\int_0^b E_x\,dx, \qquad V(0) = 0 .
$$

$E_x$ has one form inside and another outside, so split the integral at $x = a$.

**From $0$ to $a$** (inside form):

$$
V(a) = -\int_0^a\frac{\rho_0x^2}{2\epsilon_0a}\,dx = -\frac{\rho_0}{2\epsilon_0a}\cdot\frac{a^3}{3} = -\frac{\rho_0a^2}{6\epsilon_0} = -\frac{0.11294\ \text{V}}{6} = -0.01882\ \text{V},
$$

using $\rho_0a^2/\epsilon_0 = (10\times10^{-9})(10^{-4})/(8.854\times10^{-12}) = 0.11294\ \text{V}$.

**From $a$ to $b$** (constant outside field, over a distance $b - a = 3a = 30\ \text{mm}$):

$$
V(b) - V(a) = -\frac{\rho_0a}{2\epsilon_0}(b-a) = -(5.647\ \text{V/m})(0.030\ \text{m}) = -0.16942\ \text{V}.
$$

**Add:**

$$
V(b) = -0.01882 - 0.16942 = -0.1882\ \text{V}.
$$

In closed form, $V(b) = \dfrac{\rho_0a^2}{3\epsilon_0} - \dfrac{\rho_0ab}{2\epsilon_0} = 0.03765 - 0.22589 = -0.1882\ \text{V}$. It is negative: moving out along $\mathbf{E}$, away from positive charge, the potential falls.

**$V(b) = -0.1882\ \text{V}$.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\rho_s^{\text{tot}}$ | $0.1\ \text{nC/m}^2$ |
| (b) | $\lvert\mathbf{E}(x = a/4)\rvert$ | $0.3529\ \text{V/m}$ |
| (b) | $\lvert\mathbf{E}(x \gt a)\rvert$ | $5.647\ \text{V/m}$ |
| (c) | $V(b = 4a)$ | $-0.1882\ \text{V}$ |

## Traps

> [!trap] What this question is built to catch
> - **$Q_{\text{enc}}$ is an integral.** Copying the uniform-slab result $\rho x/\epsilon_0$ is wrong here; with $\rho\propto\lvert x\rvert$ the field grows like $x^2$.
> - **Two caps.** A pillbox straddling the mid-plane has flux through both caps, $2\epsilon_0E_xA$. One cap is fine only if the other sits at $x = 0$, where $E_x = 0$.
> - **Split the potential integral at $x = a$.** Using the outside field all the way from 0 gives $-\rho_0ab/(2\epsilon_0) = -0.2259$ V, off by $\rho_0a^2/(3\epsilon_0)$.
> - **Keep the minus sign** in $V(b) = -\int_0^bE_x\,dx$. Outside a positive slab the potential is negative relative to the mid-plane.
> - **No reference at infinity.** For an infinite slab $V$ does not settle down far away; use the given $V(0) = 0$.
> - **Units.** $a$ in mm and $\rho_0$ in nC/m³: convert to m and C/m³ before dividing by $\epsilon_0$.

## How the variants differ

`server.py` randomizes:

- **The power** $k$ in $\rho = \rho_0\lvert x/a\rvert^k$: $k = 1$ (this page), 2 or 3. The method is identical; only the integrals change. For any $k$:

$$
\rho_s^{\text{tot}} = \frac{2\rho_0a}{k+1},\qquad
E_x^{\text{in}} = \frac{\rho_0\,x^{k+1}}{(k+1)\epsilon_0a^k},\qquad
E_x^{\text{out}} = \frac{\rho_0a}{(k+1)\epsilon_0},\qquad
V(b) = \frac{\rho_0a^2}{(k+2)\epsilon_0} - \frac{\rho_0ab}{(k+1)\epsilon_0}.
$$

- **The numbers:** $\rho_0$ from 2 to 20 nC/m³, $a$ from 1 to 10 mm, $b = 2a$, $3a$ or $4a$, and the interior point at $a/4$, $a/2$ or $3a/4$.

## Related

- [[1-electrostatics/03-gauss-law-at-work#3c-uniform-slab-planar-with-interior|Lecture 3 §3c Uniform slab]] · [[1-electrostatics/03-gauss-law-at-work#3-the-three-symmetries|Lecture 3 §3 The three symmetries]] · [[1-electrostatics/05-curl-free-fields-and-the-electrostatic-potential#5-from-e-to-v-two-recipes|Lecture 5 §5 From E to V]]
- [[concepts/gauss-law|Gauss's law]] · [[concepts/symmetric-charge-distributions|Symmetric charge distributions]] · [[concepts/charge-density|Charge densities]] · [[concepts/electrostatic-potential|Electrostatic potential]]
- Worked problem, the same family with $k = 2$: [[problems/charged-slab-with-a-power-law-profile|Charged slab with a non-uniform profile]]
- Practice: [[practice/03-gauss-law-at-work#38-find-the-error-an-odd-slab|3.8 Find the error, an odd slab]], [[practice/03-gauss-law-at-work#39-two-slabs-and-a-sheet|3.9 Two slabs and a sheet]], [[practice/05-electrostatic-potential#510-charged-slab-sheet-and-staircase|5.10 Charged slab, sheet and staircase]]
- [[exams/exam-1#problem-types-and-traps|Exam 1: problem types]] (type 2, slabs and sheets) · [[exams/final#problem-types-and-traps|Final exam: problem types]]
- [[0-toolkit/06-prairielearn-guide#practice-2--electrostatics-problems-lectures-110|PrairieLearn guide: Practice 2]] · [[0-toolkit/06-prairielearn-guide#practice-9--final-review-also-the-pools-of-practice-exam-3|Practice 9 and Practice Exam 3]] · [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
