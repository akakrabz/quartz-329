---
title: "Filling a capacitor with a dielectric: charge fixed or voltage fixed?"
description: "Worked variant (seed 3909) of the PrairieLearn question `dielectric-insertion`: plate charge, D, E, P and stored energy when isolated plates are filled with a dielectric, then what a conducting fluid does in steady state."
tags: [prairielearn, worked-variant, electrostatics, exam-1]
aliases: ["dielectric-insertion"]
---

This is the PrairieLearn question `electrostatics/dielectric-insertion`. It appears in **Practice 3 · Dielectrics and lossy capacitors (Lectures 8–10)**. It uses the conductor rules and $\mathbf{D} = \epsilon\mathbf{E}$ ([[1-electrostatics/08-conductors-dielectrics-and-polarization#5-linear-dielectrics-χe-εr-and-ε|Lecture 8 §5]]), the rules for dielectric layers ([[1-electrostatics/09-static-fields-in-dielectric-media#1-the-rules|Lecture 9 §1]]), and the stored energy and the leaky capacitor ([[1-electrostatics/10-capacitance-and-conductance#5-energy-stored-in-a-capacitor-and-in-the-field|Lecture 10 §5–6]]). This page solves one variant, seed 3909, in which **the battery is disconnected** before the fill. The variants on [pl.vops.ch](https://pl.vops.ch) change the field, the permittivity and the conductivity, and half of them keep **the battery connected** instead. That case is solved in outline under "How the variants differ".

## The variant (seed 3909)

A pair of parallel copper plates at $z = 0$ and $z = W$ is charged by a battery so that the gap (initially vacuum) holds the uniform field

$$
\mathbf{E}_0 = 9\,\hat{z}\ \mathrm{V/m},
$$

with zero field outside. **The battery is then disconnected, leaving the plates isolated.** The gap is then completely filled with a non-conducting fluid of permittivity $\epsilon = 3\,\epsilon_0$.

Enter $\mathbf{D}$, $\mathbf{P}$ and surface charge densities as the coefficient of $\epsilon_0$ (all vectors are along $\hat{z}$; give the signed $z$-component).

**(a)** Before the fill: the surface charge density on the plate at $z = 0$, $\rho_s(0)/\epsilon_0$.

**(b)** After the fill: the fields in the gap, $D_z/\epsilon_0$, $E_z$ in $\mathrm{V/m}$, and $P_z/\epsilon_0$.

**(c)** The ratio of the stored electrostatic energy after the fill to that before, $W_{\text{after}}/W_{\text{before}}$.

**(d)** Now some salt is dissolved in the fluid, raising its conductivity to $\sigma = 1\ \mathrm{S/m}$ (the permittivity stays $\epsilon$). After a steady state is reached, which statement is correct?

- $\mathbf{E}$, $\mathbf{D}$ and $\mathbf{P}$ are unchanged; a steady current density $\mathbf{J} = \sigma\mathbf{E}$ flows through the gap, supplied by the battery.
- $\mathbf{E}$ is unchanged, but $\mathbf{D}$ and $\mathbf{P}$ drop to zero because a conducting medium cannot be polarized.
- $\mathbf{E} = 0$ inside the fluid (it is now a conductor), but $\mathbf{D}$ and $\mathbf{P}$ keep their pre-salt values because the plate charge has not moved.
- $\mathbf{E} = \mathbf{D} = \mathbf{P} = 0$: the conduction current $\mathbf{J} = \sigma\mathbf{E}$ carries the plate charge across the gap until the plates are neutral, and nothing replaces it.

The number boxes accept answers within 1%. Try it yourself before reading on.

## The plan

> [!recipe] First ask what is held fixed
> 1. Before the fill, a pillbox on the $z = 0$ plate gives $\rho_s(0) = D_z = \epsilon_0E_0$.
> 2. Decide what the fill cannot change. Isolated plates keep their charge, so $D_z = \rho_s$ is fixed. (A connected battery would fix $V$, hence $E_z = V/W$.)
> 3. Get the other field from $\mathbf{D} = \epsilon\mathbf{E}$, then $\mathbf{P} = \mathbf{D} - \epsilon_0\mathbf{E}$.
> 4. The energy density $\tfrac12D_zE_z$ fills the same volume before and after, so the energy ratio is the ratio of $D_zE_z$.
> 5. For a conducting fluid, ask where the moving charge comes from and whether anything replaces it.

## Solution

### (a) Plate charge before the fill

Put a pillbox across the surface of the plate at $z = 0$. The bottom cap is in the copper, where the field is zero. The top cap is in the gap, where $D_z = \epsilon_0E_0$. The outward normal of the plate's surface, pointing into the gap, is $\hat{n} = +\hat{z}$, so

$$
\rho_s(0) = \hat{n}\cdot\mathbf{D} = +\epsilon_0E_0 = 9\,\epsilon_0\ \mathrm{C/m^2}.
$$

The field points from $z = 0$ toward $z = W$, so the plate at $z = 0$ is the positive one: the sign checks.

**(a) $\rho_s(0)/\epsilon_0 = 9$.**

### (b) $\mathbf{D}$, $\mathbf{E}$ and $\mathbf{P}$ after the fill

The plates are isolated and the fluid does not conduct, so no free charge can reach or leave the plates. $\rho_s(0)$ stays $9\epsilon_0$. The same pillbox then says $D_z$ in the gap is unchanged:

$$
D_z = \rho_s(0) = 9\,\epsilon_0.
$$

$\mathbf{D}$ knows only the free charge, so filling the gap does nothing to it. The field is $\mathbf{D}$ divided by the new permittivity:

$$
E_z = \frac{D_z}{\epsilon} = \frac{9\,\epsilon_0}{3\,\epsilon_0}\ \mathrm{V/m} = 3\ \mathrm{V/m}.
$$

The polarization is what is left of $\mathbf{D}$ after the vacuum part:

$$
P_z = D_z - \epsilon_0E_z = 9\,\epsilon_0 - 3\,\epsilon_0 = 6\,\epsilon_0.
$$

Check with $P_z = (\epsilon_r - 1)\epsilon_0E_z = 2\times3\,\epsilon_0 = 6\,\epsilon_0$. Physically, the fluid's face at $z = 0$ carries bound charge $\mathbf{P}\cdot\hat{n} = -6\,\epsilon_0$ ($\hat{n} = -\hat{z}$ out of the fluid there). It cancels 6 of the plate's 9 units, and the remaining $3\,\epsilon_0$ makes $E_z = 3\ \mathrm{V/m}$.

**(b) $D_z/\epsilon_0 = 9$, $E_z = 3\ \mathrm{V/m}$, $P_z/\epsilon_0 = 6$.**

### (c) Energy ratio

The energy density is $w = \tfrac12\mathbf{D}\cdot\mathbf{E}$, uniform in the gap, and the gap volume is the same before and after. So

$$
\frac{W_{\text{after}}}{W_{\text{before}}} = \frac{D_zE_z\big|_{\text{after}}}{D_zE_z\big|_{\text{before}}} = \frac{(9\epsilon_0)(3)}{(9\epsilon_0)(9)} = \frac{1}{3} = \frac{1}{\epsilon_r}.
$$

In circuit terms: $Q$ is fixed and $C$ grew by $\epsilon_r$, so $W = Q^2/2C$ fell by $\epsilon_r$. The missing energy went into the fluid: the fringing field pulls a dielectric into a charged capacitor, and that pull does work on it.

**(c) $W_{\text{after}}/W_{\text{before}} = 0.3333$.**

### (d) The salted fluid, in steady state

Now the fluid conducts, so $\mathbf{J} = \sigma\mathbf{E}$ flows wherever $\mathbf{E} \ne 0$. It carries positive charge from the $z = 0$ plate toward the $z = W$ plate (or negative charge the other way), which reduces both plate charges. The plates are isolated: nothing puts charge back. The current stops only when $\mathbf{E} = 0$. This is the capacitor discharging through its own conductance, $Q(t) = Q_0e^{-t/\tau}$ with $\tau = \epsilon/\sigma = 3\times8.854\times10^{-12}/1 \approx 2.7\times10^{-11}\ \mathrm{s}$: the steady state arrives almost at once.

When $\mathbf{E} = 0$, also $\mathbf{D} = \epsilon\mathbf{E} = 0$ and $\mathbf{P} = (\epsilon - \epsilon_0)\mathbf{E} = 0$. The stored energy has been turned into heat in the fluid.

Each option:

- *"$\mathbf{E}$, $\mathbf{D}$, $\mathbf{P}$ unchanged; a steady $\mathbf{J}$ supplied by the battery."* **Wrong here.** This is the answer when the battery stays connected. In this variant there is no battery to supply the current.
- *"$\mathbf{E}$ unchanged, but $\mathbf{D}$ and $\mathbf{P}$ drop to zero because a conducting medium cannot be polarized."* **Wrong.** The salt changes $\sigma$, not $\epsilon$: $\mathbf{D} = \epsilon\mathbf{E}$ still holds, so $\mathbf{D}$ and $\mathbf{E}$ vanish together or not at all.
- *"$\mathbf{E} = 0$, but $\mathbf{D}$ and $\mathbf{P}$ keep their pre-salt values because the plate charge has not moved."* **Wrong.** With $\mathbf{E} = 0$, $\mathbf{D} = \epsilon\mathbf{E} = 0$. And the plate charge did move: that is how $\mathbf{E}$ became zero.
- *"$\mathbf{E} = \mathbf{D} = \mathbf{P} = 0$: the conduction current carries the plate charge across until the plates are neutral, and nothing replaces it."* **Correct.**

**(d) $\mathbf{E} = \mathbf{D} = \mathbf{P} = 0$ (the fourth option).**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\rho_s(0)/\epsilon_0$ | $9$ |
| (b) | $D_z/\epsilon_0$ | $9$ |
| (b) | $E_z$ | $3\ \mathrm{V/m}$ |
| (b) | $P_z/\epsilon_0$ | $6$ |
| (c) | $W_{\text{after}}/W_{\text{before}}$ | $0.3333$ |
| (d) | steady state | $\mathbf{E} = \mathbf{D} = \mathbf{P} = 0$ (fourth option) |

## Traps

> [!trap] What this question is built to catch
> - **Not deciding what is fixed.** Battery removed: $Q$, hence $D$, fixed. Battery connected: $V$, hence $E$, fixed. Mixing them up swaps the answers to (b) and (c).
> - **Dividing $\mathbf{E}$ by $\epsilon_r$ out of habit.** That is right only at fixed charge. At fixed voltage $\mathbf{E}$ stays the same and $\mathbf{D}$ grows.
> - **$\mathbf{P} = \chi_e\mathbf{E}$ without the $\epsilon_0$,** or $\mathbf{P} = \mathbf{D} - \epsilon\mathbf{E}$ (always zero). Use $\mathbf{P} = \mathbf{D} - \epsilon_0\mathbf{E}$.
> - **Assuming the energy always rises when a dielectric goes in.** It falls by $1/\epsilon_r$ at fixed $Q$ and rises by $\epsilon_r$ at fixed $V$.
> - **Treating "it conducts" as "$\mathbf{E} = 0$ but nothing else changes".** $\mathbf{D} = \epsilon\mathbf{E}$ still holds. Whether $\mathbf{E}$ dies depends on whether a battery keeps replacing the charge.

## How the variants differ

`server.py` draws the case (battery disconnected or connected, 50/50), $E_0 \in \{2, 3, 4, 5, 6, 9, 12\}$ V/m, $\epsilon_r \in \{2, 3, 4, 5, 9, 81\}$ and $\sigma \in \{0.5, 1, 2, 4\}$ S/m. The value of $\sigma$ never enters an answer. The order of the four options in (d) is shuffled.

- **(a)** is the same in both cases: $\rho_s(0)/\epsilon_0 = E_0$.
- **Battery disconnected** (this page): $D_z/\epsilon_0 = E_0$, $E_z = E_0/\epsilon_r$, $P_z/\epsilon_0 = E_0(1 - 1/\epsilon_r)$, $W_{\text{after}}/W_{\text{before}} = 1/\epsilon_r$; in (d) the plates discharge through the fluid and $\mathbf{E} = \mathbf{D} = \mathbf{P} = 0$.
- **Battery connected**: $V$ and the gap are fixed, so $E_z = E_0$; then $D_z/\epsilon_0 = \epsilon_rE_0$, $P_z/\epsilon_0 = (\epsilon_r - 1)E_0$, and $W_{\text{after}}/W_{\text{before}} = \epsilon_r$ (the battery supplied the extra charge and energy). In (d) the battery holds $\mathbf{E}$, so $\mathbf{E}$, $\mathbf{D}$ and $\mathbf{P}$ are unchanged and a steady $\mathbf{J} = \sigma\mathbf{E}$ flows: $C$ in parallel with $G = (\sigma/\epsilon)C$.

## Related

- [[1-electrostatics/08-conductors-dielectrics-and-polarization#5-linear-dielectrics-χe-εr-and-ε|Lecture 8 §5: linear dielectrics]] (its HW4 #5 example is this setup with $\epsilon = 81\epsilon_0$ and salt water)
- [[1-electrostatics/08-conductors-dielectrics-and-polarization#2-conductors-in-electrostatics|Lecture 8 §2: conductors and the relaxation time]]
- [[1-electrostatics/09-static-fields-in-dielectric-media#1-the-rules|Lecture 9 §1: the rules]]
- [[1-electrostatics/10-capacitance-and-conductance#5-energy-stored-in-a-capacitor-and-in-the-field|Lecture 10 §5: stored energy]] and [[1-electrostatics/10-capacitance-and-conductance#6-conductance-the-leaky-capacitor|§6: the leaky capacitor]]
- [[concepts/permittivity|Permittivity, susceptibility, and D = εE]], [[concepts/polarization|Polarization P and bound charge]], [[concepts/electrostatic-energy|Electrostatic energy]], [[concepts/conductance|Conductance and the leaky capacitor]]
- [[practice/10-capacitance-and-conductance#102-slide-in-a-slab|Practice 10.2: slide in a slab]] and [[practice/10-capacitance-and-conductance#104-energy-density-in-a-dielectric|10.4: energy density in a dielectric]]
- [[prairielearn/1-electrostatics/capacitor-plate-separation|Worked variant: pulling capacitor plates apart]] (the same "what is fixed?" question, for a moving plate)
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
