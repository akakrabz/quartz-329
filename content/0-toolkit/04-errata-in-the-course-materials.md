---
title: "Errata in the course materials"
description: "Slips found in the lecture slides (Lectures 1–37), the course notes (Lectures 1–37), the FA26 Exam 1 key, two past Exam 3 keys and the homework solutions while writing these notes — each with the correct statement. None of them is propagated into this site; several are the exact mistakes students make."
tags: [toolkit, exam-1]
aliases: ["errata", "known errors in the slides", "errors in the exam key"]
---

Course materials are written fast and by hand, and every set has a few slips. This page lists the ones found while digesting the sources for Lectures 1–37 (the Lecture 20–29 slides were added in build 13; the Lecture 30–32 decks and the annotated Lecture 27 and 29 decks in build 14; the annotated Lecture 31–34 decks in build 15; the annotated Lecture 35–37 decks and the notes for Lectures 36–37 in build 17), so that you (a) do not copy them onto your notecard and (b) recognize them for what they are when a formula on a slide looks wrong. Only substantive items are listed — things that would change an answer or a sign — not spelling. Each entry gives the source, what it says, and what it should say.

> [!tip] How to read this page
> "Slide" means the annotated lecture decks (Shao, after Goddard and Cunningham); "notes" means Prof. Kudeki's lecture notes; "key" means the FA26 Exam 1 solutions (and, in their own section, two past Exam 3 keys); "HW sol." means the FA26 homework solution sets. Nothing here is a criticism of the materials — most of these are momentary hand slips that the authors corrected verbally or on the next line. They are listed because they are copied verbatim into notecards every semester.

## Lecture slides

| where | as written | should be | why it matters |
|---|---|---|---|
| L1 slides 25, 28 | $\vec A\times\vec B = \lvert\vec A\rvert\lvert\vec B\rvert\sin\theta$ | $\lvert\vec A\times\vec B\rvert = \lvert\vec A\rvert\lvert\vec B\rvert\sin\theta$ | the cross product is a vector; only its magnitude is that expression |
| L3 slide 17 | line charge as $\lambda\,\delta(x-x_0)$ | $\lambda\,\delta(x-x_0)\,\delta(y-y_0)$ | a line needs two δ's to have units C/m³ (slide 16's point charge was corrected by hand to three δ's) |
| L3 slide 20 | $\vec D = \frac{\rho_s}{2}\,\text{sgn}(z)$ | $\vec D = \hat z\,\frac{\rho_s}{2}\,\text{sgn}(z)$ | the unit vector is missing; slide 22 then places the same sheet at $x=0$ |
| L4 slides 13–14, pp. 26–28 | $d\vec B/dt$, $d\vec D/dt$, $d\rho/dt$ in the differential Maxwell equations | $\partial\vec B/\partial t$, etc. | fields depend on $(x,y,z,t)$; the time derivative is partial |
| L5 slide 3 | "Gradient of $E$: $\nabla V\equiv\ldots$" | gradient of $V$ | one takes the gradient of the scalar |
| L5 slide 18 | "$\vec E = -\nabla\Phi$ satisfies Gauss's law by the identity $\nabla\cdot\nabla\Phi = 0$" | the identity is $\nabla\times\nabla\Phi = 0$, which makes $-\nabla\Phi$ satisfy $\nabla\times\vec E = 0$ | $\nabla\cdot\nabla\Phi = \nabla^2\Phi$ is the Laplacian, and Gauss's law turns it into Poisson's equation, not zero ([[1-electrostatics/07-poisson-and-laplace\|Lecture 7]]) |
| L6–7 slide 5 | $D_1 - D_2 = \rho$ | $D_{1n} - D_{2n} = \rho_s$ | the jump is set by *surface* charge [C/m²]; the boxed equation on the same slide is right |
| L6–7 slide 12 (ink) | $J_s = I/S$, $I = \int_S J_s\,d\vec S$ | these are the *volume* current relations ($\vec J$ in A/m²); a surface current density $\vec J_s$ is current per unit *width* [A/m], $I = \int\vec J_s\cdot\hat u\,dl$ across a line | units of the Ampère boundary condition $\hat n\times(\vec H_1-\vec H_2) = \vec J_s$ |
| L6–7 slide 13 (ink) | "$D_{2n} = 5\hat y$" | $D_{1n} = 5$ | the unknown was $D_{1n}$; the circled answer (d) is right |
| L8 slide 5 vs 14 | $\rho$ used for resistivity [Ω·m] and then for charge density | resistivity $= 1/\sigma$ | the same letter for two quantities on one deck |
| L8 slide 15 | header "$H_{\text{cond}} = 0$" presented as a boundary fact | a course *assumption* (slide 17 says so) | a static $\vec H$ can exist inside a perfect conductor; the course chooses to take it as zero |
| L9 slide 7, 13 | $\vec P$ "due to the total $\vec E_a$ field" / "under applied $\vec E$" | $\vec P = \epsilon_0\chi_e\vec E_{\text{tot}}$, the **total** field (corrected in ink on slide 7) | using the applied field alone overestimates $\vec P$ by $(1+\chi_e)$ |
| L9 slide 17 (ink) | $V = -\nabla E$ | $\vec E = -\nabla V$ | inverted; the circled answer (a) is still right |
| L10 slide 3 | $V(z) = V_0x/d$; $\rho_s = \vec a_n\cdot(D_{n1}-D_{n2})$ | $V(x) = V_0x/d$; $\hat n\cdot(\vec D_1-\vec D_2) = \rho_s$ | mismatched coordinate; a vector dotted into scalar components |
| L10 slide 4 | $V = \int_0^d\vec E\cdot d\vec l$ | $V(d)-V(0) = -\int_0^d\vec E\cdot d\vec l$, or "the drop from + to −" | as written it gives a negative plate voltage for the stated field; the pen "= $E\,d$" silently uses magnitudes |
| L10 slide 7 | Gauss on a cylinder "of radius $r>a$" | $a<r<b$ | for $r>b$ the enclosed charge is zero |
| L10 slide 10 | "work by the battery … $dW = V_c\,dq$" | the battery supplies $V\,dq$; $V_c\,dq$ is what the *capacitor* stores | over a full charge the battery supplies $CV^2$ and half is dissipated ([[1-electrostatics/10-capacitance-and-conductance\|Lecture 10 §5]]) |
| L10 slide 11 (ink) | energy density "[W/m³]" | J/m³ | watts are power |
| Exam 1 review, slide 21 | "$\vec E = \nabla V$ for some scalar $V$" | $\vec E = -\nabla V$ | the course convention (the same deck's slide 22 and equation sheet have the minus sign) |
| Exam 1 review, slide 24 (ink) | $\hat n\cdot(\vec P_1-\vec P_2) = \rho_{sb}$ | $\hat n\cdot(\vec P_1-\vec P_2) = -\rho_{sb}$ | the minus sign is what makes $\epsilon_0E_n$ jump by $\rho_s+\rho_{sb}$ while $D_n$ jumps by $\rho_s$ ([[concepts/polarization]]) |
| Exam 1 review, slides 13–15 and equation sheet | $\epsilon\oint\vec E\cdot d\vec S = Q_{\text{enc}}$ | valid only when one uniform $\epsilon$ fills the region; in general $\oint\vec D\cdot d\vec S = Q_{\text{free}}$ | with two dielectrics inside the surface there is no single $\epsilon$ to pull out |
| L11–12 slide 17 | line current $\vec J = \hat z I(z)\,\delta(x-x_0)(y-y_0)$ | $\hat z\,I(z)\,\delta(x-x_0)\,\delta(y-y_0)$ (fixed in ink) | each δ carries 1/m; one is missing |
| L11–12 slide 15 | $\int_0^{2\pi}\big(\tfrac{\mu_0I}{2\pi}\big)$ | $\int_0^{2\pi}\tfrac{\mu_0I}{2\pi}\,d\phi = \mu_0I$ | the $d\phi$ is dropped |
| L11–12 slide 16 | "$\nabla\cdot\vec H = 0$" listed as a law of magnetostatics | $\nabla\cdot\vec B = 0$; the $\vec H$ form holds only where $\mu$ is uniform | fine in free space, wrong across a magnetic interface |
| L11–12 slide 8 | "magnetic flux at point 1 due to current 2" | magnetic flux *density* $d\vec B$ | flux is an integral over a surface, in Wb |
| L13 slides 5, 6, 10 | $\vec J_{s0}$ with a vector arrow; $\mathbf I_s = \vec J_{s0}\hat z\,dx$ | $\vec J_s = J_{s0}\hat z$ with scalar $J_{s0}$; the strip current is $dI = J_{s0}\,dx$ (ink fixes slide 5) | a magnitude is a scalar |
| L13 slide 20 | $\nabla\times\vec H = \vec J + d\vec D/dt$; ink $\oiint_S\nabla\times\vec H\cdot d\vec S$ for Stokes | $\partial\vec D/\partial t$; Stokes is over the *open* surface, $\iint_S$ | a closed-surface integral of a curl is identically zero |
| L13 slide 13 | "the magnetic field outside the solenoid is 0" stated as given | it follows from Ampère's law on a loop with both legs outside plus the field vanishing far away (course notes, Lecture 13) | an assumption presented as a fact |
| L14 slides 12–13 | $\tau$ in $B_0e^{-t/\tau}$ called a time constant beside $RC$ and $L/R$ | it is the decay constant of the *applied* field, not a circuit constant | three unrelated $\tau$'s in two lectures |
| L15 slide 13 | typed sign in the inductor's $v$–$i$ relation inconsistent with the symbol's $+/-$ | $V = L\,dI/dt$ is the *drop* in the direction of $I$; the self-emf $-L\,dI/dt$ is the *rise* | the circuit symbol on the same slide is right |
| L15 slide 15 | solenoid $L = N^2\mu_0A\ell$ with $N$ = turns per length and $n$ = total turns | $L = n^2\mu_0A\ell = N^2\mu_0A/\ell$ with $n$ = turns per metre, $N = n\ell$ (the notes' convention) | the two symbols are swapped relative to the notes |
| L16 slides 3, 5 | continuity with total derivatives, $\nabla\cdot\vec J = -d\rho/dt$ | $\nabla\cdot\vec J = -\partial\rho/\partial t$ (the total $dQ/dt$ is fine for a fixed volume) | $\rho$ is a field of $(x,y,z,t)$ |
| L16 slide 6 | line current $B_\phi = \mu_0I/(2\pi R)$ with $R$ the cylindrical radius, next to a point charge with spherical $R$; "$B = \tfrac{\mu_0}{2}\vec J_s\times\hat a_n$" | $B_\phi = \mu_0I/(2\pi r)$; $\vec B = \tfrac{\mu_0}{2}\vec J_s\times\hat a_n$ | one letter for two radii; a scalar equated to a vector |
| L16 slide 10 | $D_{1n} = \rho$ at a perfect conductor | $D_{1n} = \rho_s$ | surface charge density, C/m² (corrected in ink in the 2 Oct copy of the deck) |
| L16 slide 8 | $\lvert\vec H_{t1}\rvert - \lvert\vec H_{t2}\rvert = \pm\lvert\vec J_s\rvert$ | $\hat a_n\times(\vec H_1-\vec H_2) = \vec J_s$ | the magnitude form hides the direction; use the vector form |
| L17 slide 13 | platinum $\chi_m = +2.90\times10^{-5}$; liquid oxygen $\chi_m = +3.50\times10^{-5}$ | about $+2.7\times10^{-4}$ and $+3.5\times10^{-3}$ (handbook values) | exponent slips; use the slide's table only for orders of magnitude, never to memorize |
| L17 slide 13 | paramagnets: "domains reorient" | the individual atomic moments turn toward $\mathbf{H}$ | domains belong to ferromagnets; a paramagnet has none |
| L17 slide 15 | silver and lead $\mu_r = 0.99993$ | about $0.99998$ for both | slide 12's own $\chi_m = -1.70\times10^{-5}$ for lead gives $\mu_r = 0.99998$ |
| L17 slide 16 | one sheet value $-0.1\,\hat a_y$ in the statement (the figure shows $-0.1$ on top and $+0.1$ below); hint "$\vec H = \big(\tfrac{\vec J}{2}\big)\hat x\times\hat a_n$" | two sheets of opposite current, as drawn; $\mathbf{H} = \tfrac12\mathbf{J}_s\times\hat a_n$ | the stray $\hat x$ is not part of the sheet formula |
| L17 slide 18 | inside a magnetic column "$\mathbf{H}\neq0$ … it can be reduced or increased" | it is $\mathbf{B}$ (and $\mathbf{M}$) that changes; $\mathbf{H}$, fixed by the free current, is the same as without the material in the deck's own model (slide 19) | free currents set $\mathbf{H}$, the medium sets $\mathbf{B}$ |
| L17 slides 7, 8, 10, 19 | $\mathbf{M} = \chi_m\mathbf{H}_{\text{ext}}$ | $\mathbf{M} = \chi_m\mathbf{H}$, with $\mathbf{H}$ the field inside the material | the two agree only where the material does not change $\mathbf{H}$ (a long rod or a slab along the field) |
| L18 slides 2, 3, 8–10 | $d/dt$ in the point forms, including the boxed $\partial E_x/\partial z = -\mu_0\,dH_y/dt$ | $\partial/\partial t$ | the same slip as in Lectures 4, 14–16 |
| L18 slide 5 | the static-sheet sketch draws $\mathbf{H}$ for a current *out of* the page | the opposite circulation, for slide 4's $\mathbf{J}_s = -J_s(t)\hat a_x$ (as on slides 6–11) | figure only; the equations are right |
| L18 slides 11–13 | the sheet current $J_s(t)$ renamed $J_x(t)$ and then used as the volume density in $\partial_zH_y = -J_x-\partial_tD_x$ | a sheet needs $J_s(t)\,\delta(z)$ there | notation; the term is dropped on slide 14 anyway |
| L19 slides 18–21 | $\mathbf{H} = 2x[u(x)-u(x-100)]$ A/m, plotted with a peak of 2 | the formula peaks at 200 A/m; one of the two is off by 100 | every answer of the four-part example scales with it; the medium and the direction of $\mathbf{J}_s$ are also left unstated |
| L19 slide 6 | a small "$H_y = (A/\eta_0)f(t)$" in the $z = 0^-$ column | $E_x(0^-) = Af(t)$ belongs there; the $H_y$ on that side has the opposite sign | stray line from the $z = 0^+$ column |
| L19 slide 7 | $\hat a_n$ and "region 1" not identified | $\hat a_n = \hat a_z$, region 1 is $z>0$ | the boundary-condition signs depend on it |
| L20 slide 7 | $\vec S = \vec E\times\vec H = \lvert E_x\rvert\lvert H_y\rvert\,\hat a_z$, beside the circled "$z\gtrless0$" | $\vec S = E_xH_y\,\hat a_z$: $+\lvert E_x\rvert\lvert H_y\rvert\,\hat a_z$ above the sheet, $-\lvert E_x\rvert\lvert H_y\rvert\,\hat a_z$ below | the magnitude form sends power toward $+z$ on both sides; below the sheet it flows toward $-z$ |
| L20 slide 7 (ink) | $S_z = E_xE_y$ | $S_z = E_xH_y$ | in-class slip; this wave has no $E_y$ |
| L20 slide 9 (ink) | (b) $P = \eta_0H_0^2\cos(15\pi/2)$ | $\eta_0H_0^2\cos^2(15\pi/2)$ | the square is dropped; the answer, 0 W, is unaffected |
| L21–22a slide 2 | magnetic column: "$\vec H\neq0$ inside but it can be reduced or increased" | as for L17 slide 18: free currents set $\vec H$; the material changes $\vec B$ (and $\vec M$) | the Lecture 17 slip, repeated |
| L21–22a slide 18 | boxed "$\tilde E_x = \bar\eta\tilde H_y$" for the sheet's waves in $z\gtrless0$ | $\tilde E_x = \pm\bar\eta\tilde H_y$ for $z\gtrless0$ | below the sheet $\tilde H_y = -\tfrac12\tilde J_{S0}e^{\bar\gamma z}$, so the ratio is $-\bar\eta$ |
| L21–22a slide 19 (textbook figure) | $H_y^+ = \frac{E_m^+}{\eta}e^{-\alpha z}\cos(\omega t - \beta z - \theta)$, $\theta = \tfrac12\tan^{-1}\frac{\sigma}{\omega\epsilon}$ | $E_m^+/\lvert\bar\eta\rvert$; this $\theta$ is the slides' $\tau = \angle\bar\eta$ | on slides 13–17 $\theta$ is $\mathbf{E}$'s phase constant (which the sheet makes equal to $\tau$) |
| L21–22a slide 21 | red box beside the $\mathbf{E}$ curve: $\vec H(z,t) = \pm\frac{J_{S0}}{2}e^{\mp\alpha z}\cos(\omega t\mp\beta z)\,\vec a_x$ | $\vec E(z,t) = \frac{\lvert\bar\eta\rvert J_{S0}}{2}e^{\mp\alpha z}\cos(\omega t\mp\beta z + \tau)\,\vec a_x$ (slide 17) | the $\mathbf{H}$ formula pasted into the $\mathbf{E}$ box: amplitude off by $\lvert\bar\eta\rvert$, no phase lead $\tau$ |
| L21–22a slide 21 | "$\alpha$ … Units = 1/m or Np/m or dB/m" (the ink strikes "Np/m" and "dB/m") | 1/m = Np/m; a loss quoted in dB/m is $8.686\,\alpha$ | $e^{-\alpha z}$ needs $\alpha$ in Np/m, as slide 12's own ink writes |
| L21–22a slide 23 | $\vec E(z,t) = \frac{\lvert\bar\eta\rvert J_{S0}}{2}e^{\mp\alpha z}\cos(\omega t\mp\beta z + \tau)\,\vec a_y$ | $\vec a_x$ (slides 17, 26) | with $\mathbf{E}$ and $\mathbf{H}$ both along $\vec a_y$, $\vec E\times\vec H = 0$: no power flow |
| L22b–23 slides 20, 21, 25 | good conductor boxed as equalities: $\alpha = \beta = \sqrt{\omega\mu\sigma/2}$, $\lvert\bar\eta\rvert = \sqrt{\omega\mu/\sigma}$, $\tau = \pi/4$ (slide 25 also writes the imperfect-dielectric $\alpha = \tfrac\sigma2\sqrt{\mu/\epsilon}$ with $=$) | $\approx$; exactly $\tau = \tfrac12\tan^{-1}(\sigma/\omega\epsilon)<45^\circ$ (42.1° at $\sigma/\omega\epsilon = 10$) | the slides' own derivation has $\approx$ one line earlier (the notes' p. 7 row is the same slip); 45° is a limit, not a value |
| L24 slide 13 (ink) | elliptical when "$E_1\neq E_2$, $\phi\neq0^\circ, \pm90^\circ$" | elliptical unless linear ($\phi = 0$ or $180^\circ$, or one component zero) or circular ($E_1 = E_2$ with $\phi = \pm90^\circ$) | read either way it misclassifies: $E_1\neq E_2$ at $\phi = 90^\circ$ is elliptical (axes along $\hat x$, $\hat y$), $E_1 = E_2$ at $45^\circ$ is elliptical, and $E_1\neq E_2$ at $180^\circ$ is linear |
| L25–26 slide 18 | reflected wave $(-\hat x)\frac{\eta_1}{2}J_s(t-\frac{z}{v_p})$, set equal to $-\hat x\lvert\bar E_1^+\rvert\cos(\omega t+\beta z+\angle\bar E_1^+)$ | $J_s(t+z/v_p) = J_s(t-\lvert z\rvert/v_p)$ in $z<0$ | as written the middle expression is $\cos(\omega t-\beta z+\ldots)$, a wave toward $+z$; the final form (the $\Gamma=-1$ wave) is right |
| L25–26 slide 18 | $\vec H(z,t) = \hat y\frac{2}{\eta_1}\lvert\bar E_1^+\rvert\cos(\omega t+\angle\bar E_1^+)$ | $\vec H(0^-,t)$; at other $z$ there is a factor $\cos\beta_1z$ (slides 15, 17) | it is the field at the mirror only; $\mathbf{H}$ vanishes at $z=-\lambda/4$ |
| L25–26 slide 11 (both inked copies), figure | $\mathbf{E}_r$ along $+\hat x$, $\mathbf{H}_r$ along $-\hat y$ (the $\Gamma>0$ picture of slides 1, 3, 19) | for $\Gamma=-1/5$: $\mathbf{E}_r$ along $-\hat x$, $\mathbf{H}_r$ along $+\hat y$, as the ink's $\tilde{\mathbf E}_r$, $\tilde{\mathbf H}_r$ have | the same slip as the notes' p. 5 margin figure; $\langle\mathbf{S}_r\rangle$ is along $-\hat z$ either way |
| L25–26 slides 8, 10 (ink) | $\Gamma = (\eta_2-\eta_1)/(\eta_2+\eta_2)$; an $\mathbf{E}$ crest labelled $5\lambda/2$ | $(\eta_2-\eta_1)/(\eta_2+\eta_1)$; $5\lambda/4$ from the mirror | in-class slips; the answers ($\Gamma=0$; nodes every $\lambda/2$) are unaffected |
| L27 slide 6 | $[\rho_s]_{x=d} = [\hat a_n\cdot\vec D]_{x=d} = -\hat a_x\times\epsilon E_x\hat a_x = -\epsilon E_x$, and for the $+\rho_s$ plate $[\rho_s]_{x=d} = \hat a_x\times\epsilon E_x\hat a_x = \epsilon E_x$ | $-\hat x\cdot\epsilon E_x\hat x = -\epsilon E_x$ at $x = d$; $[\rho_s]_{x=0} = \hat x\cdot\epsilon E_x\hat x = +\epsilon E_x$ | a dot product, not a cross product ($\hat x\times\hat x = 0$); the $+\rho_s$ line is the $x = 0$ plate |
| L28 slide 23 (summary), current diagram | ends labelled $-\Gamma_g$, $-\Gamma_L$, but the segments keep the voltage labels $\tau_g$, $\tau_g\Gamma_L$, $\tau_g\Gamma_L\Gamma_g$, $\tau_g\Gamma_L^2\Gamma_g$, … | backward segments $-\tau_g\Gamma_L$, $-\tau_g\Gamma_L^2\Gamma_g$, $-\tau_g\Gamma_L^3\Gamma_g^2$ (forward ones unchanged), all $\times V_0/Z_0$ for amperes | read as drawn, the slides' own example would give a first current echo of $+\tfrac13$ A; slide 14 has $I^- = -\tfrac13$ A |
| L29 slide 3 | "If $\Gamma_g\Gamma_L<1$, … the voltage and current reach constant, steady state values" | $\lvert\Gamma_g\Gamma_L\rvert<1$ | an ideal source on an open line has $\Gamma_g\Gamma_L = -1<1$, yet $V(\ell/2,t)$ steps 1, 2, 1, 0, 1, … V forever |
| L29 slide 13, LTspice plots | third (green) traces labelled $V(z = 1200,t)$ and $I(z = 1200,t)$ | $V(z = 2400,t)$, $I(z = 2400,t)$: the load (LTspice nodes V(vl), I(R2)) | the green traces first step at 8 μs, the arrival time at 2400 m, and their levels 4/3, 8/9, 28/27 V are the load's |
| L29 slides 10–14 | bounce-diagram axis "$l = 0$ m, $l = 1200$ m, $l = 2400$ m"; slide 12 "at $l = 1200$ m" | $z = 0$, $1200$, $2400$ m | $l$ is the line's length (2400 m); positions are $z$ |
| L29 slide 14 | $f_i(t) = u(t-4) - u(t)$ | $u(t) - u(t-4)$, a +1 V pulse 4 μs long: corrected in ink (struck out and rewritten in the annotated deck) | as printed it is a −1 V pulse, so every level of $V(1200,t)$ changes sign; the site now works the corrected version |
| L30 slide 8 (ink) | "$\tfrac89$" written beside "what is the power transmitted down each line?" | $\tfrac89$ of the incident power is transmitted in total; each of the two lines carries $\tfrac49$ | junction voltage $\tfrac23V^+$ on each $Z_0$: $(\tfrac23)^2 = \tfrac49$ per line, and $\tfrac19+\tfrac49+\tfrac49 = 1$ |
| L31 slide 7 | $\tilde V(d) = V^+(e^{j\beta d}+e^{j\beta d})$ and $\tilde I(d) = \frac{V^+}{Z_0}(e^{j\beta d}-e^{j\beta d})$ for the open-circuited line | the second exponential is $e^{-j\beta d}$ in both: $V^+(e^{j\beta d}+e^{-j\beta d}) = 2V^+\cos\beta d$, $\frac{V^+}{Z_0}(e^{j\beta d}-e^{-j\beta d}) = 2jY_0V^+\sin\beta d$ | as printed the current would vanish everywhere; the results after the equal signs are right |
| L31 slide 8 | $I(d,t) = 2Y_0\lvert V^+\rvert\sin(\beta d)\sin(\omega t+\theta)$ on the open-circuited line | $I(d,t) = -2Y_0\lvert V^+\rvert\sin(\beta d)\sin(\omega t+\theta)$ | $\text{Re}[2jY_0V^+\sin(\beta d)e^{j\omega t}]$ carries $j = e^{j\pi/2}$, the step that gives the minus sign in $V(d,t)$ on slide 5; amplitudes and nulls are unaffected, the direction of the instantaneous power flow is |
| L31 slide 12 (figure labels and ink) | the three wavelengths are $\lambda_1, \lambda_2, \lambda_3$ in the figure and $\lambda_0, \lambda_2, \lambda_3$ in the ink, and the last two frequencies are both labelled $f_2$ | with the slide's own formula $f_n = (2n+1)v_p/4\ell$, patterns (a), (b), (c) are $n = 0, 1, 2$ | labels only: the inked values $4\ell$, $4\ell/3$, $4\ell/5$ and $v_p/4\ell$, $3v_p/4\ell$, $5v_p/4\ell$ are right |
| L32 slide 2 | "At $z = l$, $Z_{in} = Z(l)$" | at $d = \ell$ (corrected in ink) | the input is at $z = -\ell$; the formula is written in $d$ |
| L32 slide 8 | "If $\tan(\beta l)\lt0$, shorted TL is inductive; if $\tan(\beta l)\gt0$, shorted TL is capacitive" on the open-stub slide | open TL in both lines | copied from slide 3; for a shorted line the signs are the other way round |
| L32 slide 11 (ink) | $y(d) = 0.17+0.05j$ read off the chart for $z(d) = 7-0.5j$ | $y = 1/(7-j0.5) = 0.142+j0.010$ | a rough reading in the crowded corner of the chart: the inked point lies on $\lvert\Gamma\rvert = 0.71$, the circle through $z$ is $\lvert\Gamma\rvert = 0.751$ |
| L32 slide 15 | "$n = 0, 1, 2, \ldots$" under $f_n = nv_p/2l$ | $n = 1, 2, \ldots$ for a resonance; $n = 0$ is DC | at DC a shorted line is a short and an open line an open for any length, with no standing wave; the Lecture 31 deck (slides 13–14) has $n\ge1$ |
| L32 slide 20 | "An open TL stub of length $l$ is connected in series with C and $R_L$", under the title "Parallel network" | the stub is in parallel with $C$, and that pair is in series with $R_L$ (the figure and the ink) | read as printed it is a different circuit, $R_L+1/j\omega C-jZ_0\cot\beta\ell$ |
| L33 slide 14 | "Determine $V_{L1}, V_{L2}, I_{L1}, I_{L2}, \langle P_{L1}\rangle, \langle P_{L1}\rangle$, and $Z_{in}$" | $\langle P_{L1}\rangle, \langle P_{L2}\rangle$ | a repeated subscript; the ink finds both, 1 W and 2 W |
| L35 slide 11 (ink) | $\langle P\rangle = \frac12\cdot\frac{75\cdot100}{85^2+35^2}$ W, which is 0.444 W | $\frac12\cdot\frac{100^2\cdot75}{85^2+35^2} = 44.4$ W | the source voltage enters $\tilde V_{in}\tilde I_{in}^*$ twice, once through $\tilde V_{in}$ and once through $\tilde I_{in}$; the inked line is low by a factor of 100 ([[4-transmission-lines/35-smith-chart-examples#6-example-3-a-general-line-problem-slides-912-and-the-third-inked-chart\|Lecture 35 §6]]) |
| L36 slide 12 (ink, read carefully) | $z_{in} = 1-j0.85$ read off the chart | $0.990-j0.901$ by formula (the VSWR 2.4 and $\Gamma_L = 0.42e^{j24^\circ}$ inked on the same chart are right) | a reading one grid line off on the reactance arc; to two figures the answer is $Z_{in} = 49.5-j45.0\ \Omega$ ([[4-transmission-lines/36-standing-waves-and-vswr#7-example-vswr-load-reflection-coefficient-and-input-impedance-slides-1112\|Lecture 36 §7]]) |

## Course notes (Kudeki)

| where | as written | should be |
|---|---|---|
| L5 p. 7 | "$V(x,y,x) = -x^2-3(y+1)z$" | $V(x,y,z)$ |
| L5 p. 1 | determinant expansion written $\hat x0-\hat y0-\hat z0$ | the cofactor signs are $+,-,+$ (harmless here, every term is zero) |
| L5 | Examples are numbered 1, 2, 3, 5, 6 | there is no Example 4; nothing is missing |
| L6 p. 9 | "$D_x$ is zero in $z<0$" | in $x<0$ |
| L7 p. 6 | "in terms of $V_{12}$" | $V_{21}$, as defined two lines earlier |
| L8 p. 12 | boundary condition "relevant for $\vec D = \epsilon\vec E+\vec P$" | $\vec D = \epsilon_0\vec E+\vec P$ |
| L9 pp. 4, 7 (margin graphs) | $V(z)$ for the two-layer plates, and $\epsilon(z) = 4\epsilon_0/(4-z)$, drawn as straight lines | qualitative sketches: the actual rise is 2 V then 1 V (not the other way round), and $\epsilon(z)$ is convex |
| L10 p. 7 | coax length written "$l$" once | $\ell$, as everywhere else |
| L11 pp. 4–5 | superconductivity: "the DC conductivity vanishes" | the DC *resistivity* vanishes ($\sigma\to\infty$) |
| L12 p. 7 | surface current written $\mathbf J_s(x,y)$ for a sheet on $x = x_0$ | $\mathbf J_s(y,z)$ (the displayed equation has it right) |
| L13 p. 2 | "where $_y(x)$ is an odd function"; "for $x<\tfrac W2$" | $B_y(x)$; $\lvert x\rvert<\tfrac W2$ |
| L13 p. 9 | "the Earth's magnetic field had such a dipole topology" | has |
| L14 p. 4, footnote 3 | Scanlon et al., *Am. J. Phys.* 37, 689 (1969); Saslow, *Am. J. Phys.* 58, 22 (2021) | Scanlon et al. is on p. 698 (as footnote 5 says); the Saslow reference is *The Physics Teacher* 59, 22 (2021) |
| L14 p. 12 | "passes through small a loop" | a small loop |
| L15 p. 4 | solenoid field "as examined in Example 3 of Lecture 12" | Example 3 of Lecture 13 (stale cross-reference) |
| L15 p. 7 | "$\mathcal L$ and $\mathcal C$ are proportional to $\epsilon_0$ and $\mu_0$, respectively" | the other way round: $\mathcal L\propto\mu_0$, $\mathcal C\propto\epsilon_0$ |
| L15 p. 3 | "an $N$-turn coil … the resistive $n$-turn coil" | one symbol; $N$ plays no role once $L$ is given |
| L16 p. 5, p. 7 | "this results would be"; "By, contrast"; "requires $\nabla\cdot\mathbf B$ to an invariant scalar" | this result would be; By contrast; to be a time-invariant scalar |
| L17 p. 2 | $\mathbf{D} = \epsilon_e\mathbf{E}+\mathbf{P}$ | $\mathbf{D} = \epsilon_o\mathbf{E}+\mathbf{P}$; the same page also uses $\epsilon$ and $\mu$ before p. 8 defines them |
| L17 p. 6 | figure caption $N_l$, text $N_a$ | one symbol for the number of loops per unit length |
| L17 p. 7 | "$H$ is the same in both regions" | true for that geometry, where the free current alone fixes $H$ by symmetry; not a general rule |
| L17 p. 4, footnote 6, p. 12 | "**M**called"; "dispacement", "chare"; an unclosed parenthesis | typos |
| L18 p. 8, margin | shifted rectangle and triangle pulses labelled at $-\tau/2$ and $\tau/2$ | $t_o-\tau/2$ and $t_o+\tau/2$ |
| L19 pp. 4–5, Example 3 | asks for $\mathbf{H}(z,t)$ but never gives it; margin plot ordinate "$f(t)$ (V)" | $\mathbf{H} = \hat y\,f(t-z/c)/\eta_o$; the unit is V/m |
| L20 p. 4, Example 1 (a) | "we that an $x$-polarized surface current …" | "we see that …" |
| L20 pp. 4 and 6, margin figure | the arrow above the sheet ($z>0$) is unlabelled | it is $\mathbf{H}^+ = -\hat y\,\tfrac12f(t-z/v)$; the drawn direction is right |
| L20 pp. 6–7 | $\langle\mathbf{E}\times\mathbf{H}\rangle = \pm60\pi\,\hat z$ and $\langle-\mathbf{J}_s\cdot\mathbf{E}\rangle = 120\pi$ W/m², written as equalities | $\approx$: with $\eta_0 = 376.73\ \Omega$ they are 188.4 and 376.7 W/m² ($120\pi$ is 0.07 % high) |
| L20 p. 1 | the stored-energy step $\mathbf{E}\cdot\partial_t\mathbf{D} = \partial_t(\tfrac12\epsilon E^2)$ is used without its condition | it needs $\mathbf{D} = \epsilon\mathbf{E}$, $\mathbf{B} = \mu\mathbf{H}$ with $\epsilon$, $\mu$ constant in time (not a hysteretic core) |
| L21 p. 5, Example 1 table, last row | "(see the right column)" | the field is in the left column |
| L21 p. 2, items 2–3 | $K$ for both kelvin and Boltzmann's constant; $T$ for both temperature and period; $N$, $e$, $m$ in $\omega_p$ not defined | $k_B$ for Boltzmann's constant; $N$ = free-electron density, $e$ and $m$ the electron's charge and mass |
| L21 pp. 2–3 | "$v = \omega/\beta$ … for all types of wave motions" | $\omega/\beta$ is the *phase* velocity; in a plasma it exceeds $c$ while energy travels at $v_g = d\omega/d\beta<c$ |
| L21 p. 2, item 3 | $\beta = \sqrt{\omega^2-\omega_p^2}/c$ given without its range | valid for $\omega>\omega_p$; below $\omega_p$ no wave propagates |
| L21 p. 4, spectrum chart | drawn as if to scale | schematic: compute $f = c/\lambda$ from its wavelength labels |
| L21 pp. 2, 3, 8 | "wave-wavenumber"; a stray second "$z$" axis label; "For, instance"; "The proof of these are"; the margin $\mathbf{H}$ above the sheet unlabelled | typos; that arrow is $\mathbf{H}^+ = -\hat y\,\tfrac12f(t-z/v)$ |
| L22 pp. 2, 6, 8 | "and and"; "Maxwell's equation take"; "so small that are justified"; "Snaphot"; "making low frequencies to be preferable" | typos |
| L22 p. 6 | the binomial rule is introduced "with $p = \tfrac12$" | $\tfrac12$ is used for $\gamma$, but the step for $\eta$ uses $-\tfrac12$ |
| L22 p. 7 | good conductor "$\lvert\eta\rvert = \sqrt{\omega\mu/\sigma}$, $\tau = 45^\circ$" as equalities | $\approx$; exactly $\tau = \tfrac12\tan^{-1}(\sigma/\omega\epsilon)<45^\circ$ |
| L22 p. 1 | $\epsilon$, $\mu$, $\sigma$ all depend on frequency "as seen in Lecture 11" | Lecture 11 derives $\sigma(\omega)$ (and remarks on $\chi_e$); $\mu(\omega)$ is not treated there |
| L23 p. 1, table | approximate entries written as equalities | $\approx$ in the imperfect-dielectric and good-conductor rows |
| L23 p. 2, Example 1 | $\lvert\eta\rvert$ "for a perfect dielectric" | the imperfect-dielectric row (same value) |
| L23 p. 4, Example 2 | seawater keeps Example 1's $\epsilon = 4\epsilon_0$: $\sigma/\omega\epsilon = 18\times10^6$ | with seawater's $81\epsilon_0$, $8.9\times10^5$; no result changes |
| L23 pp. 3, 5 | Examples 1–2 change the medium and the frequency together, then conclude that low frequencies are better | compare seawater at both: 673 dB/m at 1 GHz against 1.09 dB/m at 1 kHz — the conclusion stands |
| L23 p. 6, Example 3 | "$25/\pi\approx7.95$ m"; "$\approx10^6$"; a missing $\times$ before the last factor | 7.96 m; $8.9\times10^5$ |
| L24 p. 9, Example 3 | $\tilde{\mathbf{H}}_c$ printed in V/m; $\langle\mathbf{S}\rangle = \hat z/\eta_o$ without a unit | A/m; W/m² |
| L24 p. 2, footnote 1 | dispersive when "$\beta$ is a non-linear function of $\omega$" | when $\beta$ is not *proportional* to $\omega$ (an affine $\beta(\omega)$ is linear yet dispersive) |
| L24 pp. 3, 4, 9 | "fields vectors"; an unclosed quote around "handedness"; "$\mathbf{E}_c$ and is given as" | typos |
| L25 pp. 1, 4 | the $\sigma_2\to\infty$ case is promised "at the end", then deferred | $\mathbf{J}_s = \hat x\,2E_0/\eta_1$ and the standing wave are in Lecture 26 |
| L25 p. 4, footnote 1 | "a $\lambda/4$ thick layer" | $\lambda$ inside the coating, $\lambda_0/n_c$ |
| L25 p. 5, margin figure | drawn for $\Gamma>0$, reused for Example 1 where $\Gamma = -1/5$ | there $\mathbf{E}_r$ is along $-\hat x$, $\mathbf{H}_r$ along $+\hat y$ |
| L25 p. 6, Example 1 | $\tilde{\mathbf{H}}_t$ denominator "$5\tfrac23\eta_o$" (reads as a mixed number) | $5\cdot\tfrac23\eta_o$ |
| L25 pp. 4–6 | "a 'anti-glare'"; "An plane-wave"; "add up the that of" | typos |
| L26 p. 1, margin figure | Lecture 25's $\Gamma>0$ picture reused for $\Gamma = -1$ | $\mathbf{E}_r$ along $-\hat x$, $\mathbf{H}_r$ along $+\hat y$ |
| L26 p. 6, radiation-pressure box | $\tfrac12\text{Re}\{(\sigma_2\tau E_o)(\mu_2\tau E_o/\eta_2)\}$ without the conjugate on $\tilde B_t$ | conjugate the second factor; the result is unchanged |
| L26 p. 6 | "Rothman and Boughn, Am. J. Phys. 77, 122, 1977" | volume 77 is 2009 |
| L26 pp. 2, 3 | "taking the real time"; "see of how" | "real part"; "see how" |
| L27 p. 3, footnote 1 | Heaviside "of close-up method" | cover-up method |
| L27 p. 8 | the cell is called a "T-network" | drawn as an L-section (one series, one shunt arm); both give the same equations as $\Delta z\to0$ |
| L27 pp. 3, 5 | "known as known as"; "a 3 V battery makes contact" | typos |
| L28 p. 8, last bullet | backward-wave delays listed as $z/v - 2\ell/v$ | $2\ell/v - z/v$ (and $+2nT$) |
| L28 p. 6 | $h_z(t)$ used without definition; the margin diagram's dashed line unexplained | $h_z(t) = V(z,t)$ for an impulse source; the dashed line is presumably an observation point (the site's figure draws one at $z_p$) |
| L29 p. 3 | "$V(1200,t)\to1$ V in Example 1" | Example 2 |
| L29 p. 4, Example 3 | "the circuit described in Example 1" | the numbers are Example 2's ($\Gamma_g = -1$, $\Gamma_L = \tfrac13$) |
| L29 pp. 2–3, margin plot | vertical axis "v(4,t)" | the curve is $V(1200,t)$ |
| L30 p. 1 | "$Z_2 = 2Z_2$" | $Z_2 = 2Z_1$ |
| L30 p. 4, margin plot | labelled "$V(z, 3\,\mu\text{s})$" | at 3 µs the front is only at 450 m; the curve is a late snapshot |
| L31 p. 8, Example 1(c) | voltage-mode amplitude written "$300\mathcal{L}$" | a mixed-unit shorthand ($v = 300$ m/µs times $\mathcal{L}$): the amplitude is $v\mathcal{L} = Z_0 = 50$ V per ampere of current mode ([[4-transmission-lines/31-periodic-oscillations-in-lossless-tl-circuits#notes-example-1-a-600-m-segment-open-at-z--0-and-shorted-at-z--ℓ\|Lecture 31, closing section]]) |
| L36 p. 8, Example 4 | "$V(d) = V^+e^{j\beta d}-V^-e^{-j\beta d}$" | $V(d) = V^+e^{j\beta d}+V^-e^{-j\beta d}$; only the current has the minus sign, and the next line ($V_L = V^++V^-$) and the numbers use the correct sign ([[4-transmission-lines/36-standing-waves-and-vswr#beyond-the-slides-course-notes\|Lecture 36, closing section]]) |

## FA26 Exam 1 solution key

None of these changes a boxed answer; all of them are exactly the slips graders take points for.

| part | as written | should be |
|---|---|---|
| 1(a) | $\hat z$-component of the curl written $\big(\partial_yE_x - \partial_xE_y\big)$ | $\big(\partial_xE_y - \partial_yE_x\big)$ — harmless only because both partials are equal for this field; copied into a field with nonzero curl it flips the sign |
| 3(a) | $D_{1z} = -10\epsilon_0$ (struck out by the grader) | $D_{1z} = \epsilon_1E_{1z} = 2\epsilon_0\cdot(-10)$: use the permittivity of the medium you are in |
| 3(a) | a stray "$4\epsilon$" in $E_{2z}$ (struck out) | $E_{2z} = D_{2z}/\epsilon_2 = -4$, no $\epsilon$ left over |
| 4(e) | $\mathcal C = Q/V$ evaluated with $V = V(b)-V(a)<0$, giving a negative $\mathcal C$ in the intermediate line; the box adds the minus sign silently | $\mathcal C = \lambda/[V(a)-V(b)]$: the drop from the positive conductor to the negative one ([[problems/two-layer-coaxial-capacitor]]) |

## Past Exam 3 solution keys

Found while re-solving the Exam 3 papers for the [[exams/midterm-3|Midterm 3 review]] (`tools/build14/checks/exam3_keys.py`). Every other value that was re-solved, in the four Spring and Fall keys and the four Summer keys, agrees.

| paper, part | as written | should be |
|---|---|---|
| SP18 Exam 3 #3(d) | load-end voltage drawn at $\tfrac{25}{4}$ V for $0.75<t<2$ ns, with the note "only the first wave reaches" | the first wave **and its reflection** are both at the load from $t = T$: $V_L = (1+\Gamma_L)\tfrac{25}{4} = \tfrac32\cdot\tfrac{25}{4} = \tfrac{75}{8} = 9.375$ V. The key's own part (c) uses the $\tfrac{25}{8}$ V reflected wave. A load voltage is never the incident wave alone unless $\Gamma_L = 0$ ([[exams/e3-sp18#3-voltage-and-current-bounce-diagrams-30-points\|SP18 guide]]) |
| SP19 Exam 3 #1(d) | $\dfrac{\gamma}{\eta} = \dfrac{2e^{j60^\circ}}{4\pi^2e^{j30^\circ}}$ | $\lvert\eta\rvert = 8\pi^2\ \Omega$ from the key's own part (b), so $\gamma/\eta = \dfrac{1}{4\pi^2}e^{j30^\circ}$ S/m. The factor cancels in $\sigma/\omega\epsilon = \text{Re}/\text{Im}$, and the boxed $\sqrt3$ is right ([[exams/e3-sp19#1-decoding-a-damped-wave-in-a-magnetic-medium-25-points\|SP19 guide]]) |

## Homework solution sets (FA26)

| where | as written | should be |
|---|---|---|
| HW3 #1(d) | "$\rho_s = \vec D\cdot\hat n = D_x\big\rvert_{x=d}$" | $\hat n = -\hat x$ at the anode, so $\rho_s = -D_x(d) = +8\epsilon_0/3d$; the final value is right, the intermediate sign is not |
| HW3 #5 (hint) | $d\vec l = (-\hat x-\hat y)\,dx$ *and* limits $\int_1^{-1}$ | one or the other: reversing the direction in $d\vec l$ and in the limits counts it twice (harmless here because the slant-edge integrands vanish) |
| HW3 #6(e) | "$\int 4\,dz$" | $\int 4\,dy$ |
| HW3 #7(f) | bound surface charges left as functions of $r$ | evaluate at $r=a$ (inner face) and $r=b$ (outer face) |
| HW4 #4(e) | general solution "$a_1e^{-Gt/C}+a_2$" | $a_2 = 0$ is forced by the ODE itself, not by a boundary condition |
| HW4 #6 | a stray label $\vec P_4$; only *free* surface charges reported | the four surfaces also carry bound charge (listed in [[1-electrostatics/09-static-fields-in-dielectric-media\|Lecture 9]]'s pattern: $\rho_{sb} = \vec P\cdot\hat n$) |
| HW9 #2(c) | general line "$\tilde{\mathbf{H}} = \pm jE_oe^{\mp j\beta z}\hat y$" | $\pm jH_oe^{\mp j\beta z}\hat y$ with $H_o = E_o/\eta_0$; the explicit lines under it ($0.103j$ A/m) are right |
| HW9 #3(f) | power lost in the unit cube "$\approx3.7441$ kW" | $250\sqrt3\pi^2(1-e^{-2}) = 4273.7\times0.8647 = 3.695$ kW; the same value comes from integrating $\tfrac12\sigma\lvert\tilde E\rvert^2$ over the cube |
| HW9 #4(a) | "$\lvert\eta\rvert = 0.4215$", then "$\eta = 0.243\angle45^\circ\ \Omega$" | $\eta = 0.4215\angle45^\circ\ \Omega = 0.298(1+j)\ \Omega$; the second line contradicts the first |
| HW9 #4(d) | loss tangent at 900 Hz computed with $2\pi\times300$: "$2.96\times10^6$" | $\sigma/\omega\epsilon = 9.86\times10^5$ at 900 Hz (conclusion unchanged: a good conductor) |
| HW9 #4(d) | "$\lambda = 2\pi/\beta = 57.71$ m" | $2\pi/0.1192 = 52.70$ m |
| HW9 #5(g) | $\langle\mathbf{J}\cdot\mathbf{E}\rangle$ of the sheet given in W/m³ | a surface current: $\langle\mathbf{J}_s\cdot\mathbf{E}\rangle = -\eta = -80\pi$ W/**m²**, minus the sum of the two sides' $\langle S\rangle$ |

## Notation that varies between sources (not errors, but easy to trip on)

- Lectures 20–29 slides: complex constants carry an overbar ($\bar\gamma$, $\bar\eta$, $\bar E_1^+$) where this site uses plain symbols and a tilde only on phasor fields; "skin depth" names $1/\alpha$ in any medium (the notes say "penetration depth" outside good conductors); Lecture 24's slides use $\alpha$ for the tilt angle of a linear wave, not the attenuation; and the regime chart (Lectures 22b–23, slide 16) draws the boundaries at $\sigma/\omega\epsilon = 0.01$ and 100, where the notes and this site use 0.1 and 10 (slide 17 itself uses 0.1).
- Transmission lines (slides 27–29): $V^+$, $V^-$, $R_S$, $\Gamma_S$, $\tau_s$ for the site's forward/backward amplitudes and $R_g$, $\Gamma_g$, $\tau_g$; positions sometimes labelled $l$ instead of $z$.
- Line charge density: $\lambda$, $\lambda_0$, $\rho_l$, $\rho_\ell$. This site uses $\rho_l$, and $\lambda$ only where the exam does.
- Unit normal at an interface: $\hat a_n$ (slides, "points into medium 1"), $\hat n$ (ink), and Kudeki's $\pm$ superscripts ($\hat n$ from $-$ to $+$). Same content; see [[concepts/boundary-conditions]].
- Component subscripts: $D_{n1}$ (typed slides) vs $D_{1n}$ (ink, notes). This site writes $D_{1n}$.
- Potential difference: $V_{ab}$ means $V_a - V_b$ in the notes and HW, but the slides also write $V_{ab} = -\int_a^b\vec E\cdot d\vec l$, which is $V_b - V_a$. This site always writes the difference out: $V(b) - V(a)$.
- Permittivity of free space: $\epsilon_0$ (slides), $\epsilon_o$ (notes); relative permittivity is given as "$2\epsilon_0$" on the slides and as $\epsilon_r$ in the notes.
- Volume: the notes use $dV$ and $V$ for a volume on the same page where $V$ is the potential; this site writes $d^3\mathbf r'$ or $d\mathcal V$ where it could be confused.
- Unit vectors: $\hat a_x$ (slides) vs $\hat x$ (notes, this site); the spherical radius is $r$ in the notes and $R$ on the review's differential-element table.
- The review deck's "Stoke's theorem" is Stokes' theorem, after G. G. Stokes (the course notes write it the same way in Lectures 12 and 14).
- Three different $\tau$'s: the Drude collision time (Lecture 11, $\sim10^{-14}$ s), the relaxation time $\epsilon/\sigma$ (Lectures 8, 10), and the circuit time constants $RC$ and $L/R$ (Lectures 10, 15). Lecture 14 also uses $\tau$ for the decay of an applied field.
- $L$ is overloaded in Lectures 13–15: the length of an Amperian rectangle, the equatorial radius of a dipole field line ($r = L\sin^2\theta$), a loop's length in a footnote, and the inductance. This site writes $\ell$ for lengths wherever confusion is possible.
- Turns: the notes use $n$ for turns per metre and $N = n\ell$ for the total; one slide swaps them.
- Scalar potential: $V$ in the notes, $\Phi$ on the potentials slides. Magnetic flux: $\Psi$ in the notes; some slides write $\Phi$ or $\psi_m$.
- Biot–Savart's vector from source to field point: $\mathbf r$, $r$ in the notes (clashing with the cylindrical $r$ of $\mu_0I/2\pi r$), $\hat a_R$, $R$ on the slides. This site writes $\mathbf R$, $\hat R$.
- Boundary-condition sides: Kudeki's $\pm$ superscripts ($\hat n$ from $-$ to $+$) and the slides' subscripts 1/2 ($\hat a_n$ from 2 into 1) are the same convention with different labels.
- Magnetic constants: $\mu_o$ (notes) vs $\mu_0$ (slides, this site); the slides call magnetization "magnetic polarization" once (Lecture 17, slide 10). $\chi_m$ has no $\mu_0$: $\mathbf{M} = \chi_m\mathbf{H}$, unlike $\mathbf{P} = \epsilon_0\chi_e\mathbf{E}$.
- Lectures 18–19: the slides switch between $J_s(t)$ and $J_x(t)$ for the sheet current (L18 slides 11–13, L19 slide 2), and L19 slides 15 and 22 use $f$ for both the waveform and the frequency. Both sources write $v$ for the speed in a general medium and $c$ for vacuum, as this site does.
- Lectures 20–23: the notes use $\tau$ for the angle of $\eta$ (a fourth $\tau$, after the collision, relaxation and circuit times); $\eta_o$, $E_o$, $\epsilon_o$ with a subscript o; and $p$ in Lecture 22 for a binomial exponent where this site's Lecture 23 uses $p = \sigma/\omega\epsilon$.

*If you find another one, it belongs here — the pages that quote a slide slip also say so inline, but this is the list to check against before an exam.*
