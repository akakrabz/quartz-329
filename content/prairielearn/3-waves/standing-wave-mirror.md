---
title: "A plane wave on a perfect mirror: standing-wave nodes, surface current and radiation pressure"
description: "Worked variant (seed 4945) of the PrairieLearn question `standing-wave-mirror`: the E and H nulls in front of a perfect mirror, the field peaks at a probe plane, the reflected wave, the surface current and the radiation pressure and force, and a pool of statements."
tags: [prairielearn, worked-variant, waves, standing-waves]
aliases: ["standing-wave-mirror"]
---

This is the PrairieLearn question `waves/standing-wave-mirror`, the Lecture 26 item of **Practice 7 · Concept checks, Lectures 20–30**. It draws on [[3-maxwell-and-waves/26-standing-waves-and-radiation-pressure|Lecture 26]] (standing waves, the mirror's surface current, radiation pressure), built on the perfect-conductor case of [[3-maxwell-and-waves/25-wave-reflection-and-transmission#3-special-cases|Lecture 25 §3]] and the hand rule of [[3-maxwell-and-waves/24-signal-transmission-and-circular-polarization#4-right-or-left-the-notes-rule|Lecture 24 §4]]. This page solves one variant (seed 4945), a linearly polarized wave. The variants on [pl.vops.ch](https://pl.vops.ch) have other frequencies, amplitudes, probe distances and patch areas, another mirror plane and side, and in two variants out of three a **circularly** polarized incident wave; then part (c) asks for the hands of the incident and reflected waves, and the circular wave carries twice the power.

## The variant (seed 4945)

Air (treat it as vacuum) fills the region $y \gt 0$. A perfect conductor fills $y \lt 0$; its flat surface, the plane $y = 0$, acts as a mirror. A uniform plane wave of frequency $f = 500\ \mathrm{MHz}$ arrives from the air side at normal incidence:

$$
\mathbf{E}_i(\mathbf{r},t) = 40\cos(\omega t + \beta y)\,\hat{z}\ \ \mathrm{V/m},\qquad \beta = \omega/c .
$$

It is reflected, and incident plus reflected wave fill the air. Use $c = 3\times10^{8}\ \mathrm{m/s}$, $\eta_0 = 120\pi\ \Omega$ and $\mu_0 = 4\pi\times10^{-7}\ \mathrm{H/m}$. $T = 1/f$ is the period. Distances are measured from the mirror surface into the air.

**(a)** Find the smallest *nonzero* distance from the mirror at which the total $\mathbf{E}$ is zero at every instant, and the smallest distance at which the total $\mathbf{H}$ is zero at every instant (both in cm).

**(b)** On the plane $y = 55\ \mathrm{cm}$, a distance $D = 55\ \mathrm{cm}$ in front of the mirror, find the largest values that $\lvert\mathbf{E}\rvert$ (V/m) and $\lvert\mathbf{H}\rvert$ (mA/m) of the total field reach during a period.

**(c)** Which statement describes the reflected wave? (Hand convention: right-circular if the right thumb points along the direction of travel and the fingers curl the way $\mathbf{E}$ rotates at a fixed point.)
- linearly polarized along $\hat{z}$, with $\mathbf{E}_r = -\mathbf{E}_i$ on the mirror at every instant
- linearly polarized along $\hat{z}$, with $\mathbf{E}_r = +\mathbf{E}_i$ on the mirror at every instant
- linearly polarized along $\hat{x}$: the reflection turns the polarization by $90^\circ$
- circularly polarized: the mirror current adds a component $90^\circ$ out of phase
- there is no reflected wave: the conductor absorbs the incident wave

**(d)** Find the largest magnitude of the surface current density $\lvert\mathbf{J}_s\rvert_{\max}$ (mA/m) on the mirror during a period, and the direction of $\mathbf{J}_s$ at $t = T/2$: $+\hat{z}$; $-\hat{z}$; $+\hat{x}$; $-\hat{x}$; $\mathbf{J}_s = 0$ at that instant.

**(e)** Find the time-average radiation pressure $\langle P_{rad}\rangle$ (nPa) on the mirror, and the time-average force $\lvert\langle\mathbf{F}\rangle\rvert$ (nN) the wave exerts on a $10\ \mathrm{m^2}$ patch of it.

**(f)** Select every true statement about the field in front of the mirror and the force on it. The pool for this variant has the 17 statements below; PrairieLearn shows six of them, picked at random, with between one and four true ones among them.
1. In this problem, the instantaneous Poynting vector $\mathbf{E}\times\mathbf{H}$ is zero at every point and every instant.
2. In this problem, the radiation pressure on the mirror has the same value at every instant.
3. Because $\langle\mathbf{S}\rangle = 0$ in front of the mirror, the time-average radiation pressure on it is zero.
4. In this problem, at a point where $\mathbf{E}$ is zero at every instant, the energy density still drops to zero at some instants.
5. A circularly polarized wave of either hand, reflected at normal incidence by a perfect mirror, comes back with the opposite hand.
6. At every point in front of the mirror the time-average Poynting vector $\langle\mathbf{S}\rangle$ is zero.
7. The total tangential $\mathbf{E}$ on the mirror surface is zero at every instant.
8. The largest $\lvert\mathbf{J}_s\rvert$ on the mirror equals the largest $\lvert\mathbf{H}\rvert$ of the incident wave alone.
9. The amplitude of the total $\mathbf{E}$ is largest right at the mirror surface.
10. The time-average energy density is zero at the points where $\mathbf{E}$ is always zero.
11. The surface current on the mirror flows parallel to the total $\mathbf{H}$ at the surface.
12. The points where $\mathbf{E}$ is always zero are also points where $\mathbf{H}$ is always zero.
13. Like the tangential $\mathbf{E}$, the total tangential $\mathbf{H}$ on the mirror surface is zero at every instant.
14. In this problem, at a point where neither field has a node, $\mathbf{E}$ is zero at the instants when $\lvert\mathbf{H}\rvert$ is largest.
15. Adjacent points where $\mathbf{E}$ is zero at every instant are $\lambda/2$ apart, with $\lambda$ the incident wavelength.
16. The pattern in front of the mirror does not travel: the points where $\mathbf{E}$ is always zero stay where they are.
17. A perfectly absorbing (black) surface placed in the same incident wave would feel half the mirror's time-average radiation pressure.

Try it on paper before reading on.

## The plan

> [!recipe] Route
> 1. Incident wave: $\omega t + \beta y$ travels toward $-\hat y$, into the mirror. $\lambda = c/f$.
> 2. Reflected wave from tangential $\mathbf{E} = 0$ on the mirror: $\Gamma = -1$, travel toward $+\hat y$. Add the phasors: $\lvert\tilde{\mathbf{E}}\rvert = 2E_0\lvert\sin\beta D\rvert$, $\lvert\tilde{\mathbf{H}}\rvert = (2E_0/\eta_0)\lvert\cos\beta D\rvert$.
> 3. Nulls from the mirror outward: $\mathbf{E}$ at $D = 0, \lambda/2, \ldots$; $\mathbf{H}$ at $\lambda/4, 3\lambda/4, \ldots$
> 4. Surface current: $\mathbf{J}_s = \hat n\times\mathbf{H}(0,t)$ with $\hat n$ out of the conductor; equivalently $\mathbf{J}_s = 2\mathbf{E}_i(0,t)/\eta_0$.
> 5. Pressure from the incident intensity: $\langle P_{rad}\rangle = 2\langle S_i\rangle/c$, then force $=$ pressure $\times$ area.

## Solution

### Setting up: incident, reflected and total fields

The argument $\omega t + \beta y$ has the same sign on $t$ and $y$, so the incident wave travels toward $-\hat y$, from the air into the mirror. In air $\lambda = c/f = 3\times10^8/5\times10^8 = 0.6\ \mathrm{m} = 60\ \mathrm{cm}$ and $\beta = 2\pi/\lambda = 10.47\ \mathrm{rad/m}$.

On a perfect conductor the total tangential $\mathbf{E}$ must vanish, so at $y = 0$ the reflected field must cancel the incident one: $\Gamma = -1$. The reflected wave travels toward $+\hat y$:

$$
\mathbf{E}_r = -40\cos(\omega t - \beta y)\,\hat z\ \ \mathrm{V/m}.
$$

In phasors, $\tilde{\mathbf{E}}_i = 40e^{j\beta y}\hat z$ and $\tilde{\mathbf{E}}_r = -40e^{-j\beta y}\hat z$, so

$$
\tilde{\mathbf{E}} = 40\,(e^{j\beta y} - e^{-j\beta y})\,\hat z = j80\sin(\beta y)\,\hat z
\quad\Rightarrow\quad \mathbf{E} = -80\sin(\beta y)\sin(\omega t)\,\hat z\ \mathrm{V/m}.
$$

Each wave's $\mathbf{H}$ is $\hat u\times\tilde{\mathbf{E}}/\eta_0$ with its own $\hat u$: $(-\hat y)\times\hat z = -\hat x$ for the incident wave and $(+\hat y)\times(-\hat z) = -\hat x$ for the reflected one. Both point the same way, so they add:

$$
\tilde{\mathbf{H}} = -\hat x\,\frac{40}{\eta_0}(e^{j\beta y} + e^{-j\beta y}) = -\hat x\,\frac{80}{\eta_0}\cos(\beta y)
\quad\Rightarrow\quad \mathbf{H} = -212.2\cos(\beta y)\cos(\omega t)\,\hat x\ \mathrm{mA/m}.
$$

Each total is a function of position times a function of time: a standing wave.

<figure class="ece-fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 690 330" width="690" height="330" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:14px"><defs><marker id="swm-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker><pattern id="swm-hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="var(--muted)" stroke-width="2"/></pattern></defs><rect x="50.0" y="80.0" width="40" height="190.0" fill="url(#swm-hatch)" stroke="none"/><line x1="90.0" y1="80.0" x2="90.0" y2="270.0" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><text x="70.0" y="288.0" text-anchor="middle" fill="var(--muted)" style="font-size:12px;">PEC</text><line x1="90.0" y1="270.0" x2="605.0" y2="270.0" stroke="currentColor" stroke-width="1.5" marker-end="url(#swm-ah)" stroke-linecap="round"/><text x="608.0" y="274.0" text-anchor="start" fill="currentColor" style="font-size:12px;">D (cm)</text><line x1="90.0" y1="270.0" x2="90.0" y2="275.0" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/><text x="90.0" y="290.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">0</text><line x1="215.0" y1="270.0" x2="215.0" y2="275.0" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/><text x="215.0" y="290.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">15</text><line x1="340.0" y1="270.0" x2="340.0" y2="275.0" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/><text x="340.0" y="290.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">30</text><line x1="465.0" y1="270.0" x2="465.0" y2="275.0" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/><text x="465.0" y="290.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">45</text><line x1="548.3" y1="270.0" x2="548.3" y2="275.0" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/><text x="548.3" y="290.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">55</text><line x1="590.0" y1="270.0" x2="590.0" y2="275.0" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/><text x="590.0" y="290.0" text-anchor="middle" fill="currentColor" style="font-size:12px;">60</text><path d="M90.0,270.0 L90.8,268.2 L91.7,266.4 L92.5,264.7 L93.3,262.9 L94.2,261.1 L95.0,259.3 L95.8,257.5 L96.7,255.8 L97.5,254.0 L98.3,252.2 L99.2,250.5 L100.0,248.7 L100.8,246.9 L101.7,245.2 L102.5,243.4 L103.3,241.6 L104.2,239.9 L105.0,238.1 L105.8,236.4 L106.7,234.7 L107.5,232.9 L108.3,231.2 L109.2,229.4 L110.0,227.7 L110.8,226.0 L111.7,224.3 L112.5,222.6 L113.3,220.9 L114.2,219.2 L115.0,217.5 L115.8,215.8 L116.7,214.1 L117.5,212.4 L118.3,210.7 L119.2,209.1 L120.0,207.4 L120.8,205.8 L121.7,204.1 L122.5,202.5 L123.3,200.9 L124.2,199.2 L125.0,197.6 L125.8,196.0 L126.7,194.4 L127.5,192.8 L128.3,191.2 L129.2,189.7 L130.0,188.1 L130.8,186.5 L131.7,185.0 L132.5,183.5 L133.3,181.9 L134.2,180.4 L135.0,178.9 L135.8,177.4 L136.7,175.9 L137.5,174.4 L138.3,173.0 L139.2,171.5 L140.0,170.1 L140.8,168.6 L141.7,167.2 L142.5,165.8 L143.3,164.4 L144.2,163.0 L145.0,161.6 L145.8,160.3 L146.7,158.9 L147.5,157.6 L148.3,156.2 L149.2,154.9 L150.0,153.6 L150.8,152.3 L151.7,151.1 L152.5,149.8 L153.3,148.5 L154.2,147.3 L155.0,146.1 L155.8,144.9 L156.7,143.7 L157.5,142.5 L158.3,141.3 L159.2,140.2 L160.0,139.0 L160.8,137.9 L161.7,136.8 L162.5,135.7 L163.3,134.6 L164.2,133.5 L165.0,132.5 L165.8,131.4 L166.7,130.4 L167.5,129.4 L168.3,128.4 L169.2,127.4 L170.0,126.5 L170.8,125.5 L171.7,124.6 L172.5,123.7 L173.3,122.8 L174.2,121.9 L175.0,121.0 L175.8,120.2 L176.7,119.3 L177.5,118.5 L178.3,117.7 L179.2,116.9 L180.0,116.2 L180.8,115.4 L181.7,114.7 L182.5,114.0 L183.3,113.3 L184.2,112.6 L185.0,111.9 L185.8,111.3 L186.7,110.7 L187.5,110.1 L188.3,109.5 L189.2,108.9 L190.0,108.3 L190.8,107.8 L191.7,107.3 L192.5,106.8 L193.3,106.3 L194.2,105.8 L195.0,105.3 L195.8,104.9 L196.7,104.5 L197.5,104.1 L198.3,103.7 L199.2,103.4 L200.0,103.0 L200.8,102.7 L201.7,102.4 L202.5,102.1 L203.3,101.8 L204.2,101.6 L205.0,101.3 L205.8,101.1 L206.7,100.9 L207.5,100.8 L208.3,100.6 L209.2,100.5 L210.0,100.3 L210.8,100.2 L211.7,100.1 L212.5,100.1 L213.3,100.0 L214.2,100.0 L215.0,100.0 L215.8,100.0 L216.7,100.0 L217.5,100.1 L218.3,100.1 L219.2,100.2 L220.0,100.3 L220.8,100.5 L221.7,100.6 L222.5,100.8 L223.3,100.9 L224.2,101.1 L225.0,101.3 L225.8,101.6 L226.7,101.8 L227.5,102.1 L228.3,102.4 L229.2,102.7 L230.0,103.0 L230.8,103.4 L231.7,103.7 L232.5,104.1 L233.3,104.5 L234.2,104.9 L235.0,105.3 L235.8,105.8 L236.7,106.3 L237.5,106.8 L238.3,107.3 L239.2,107.8 L240.0,108.3 L240.8,108.9 L241.7,109.5 L242.5,110.1 L243.3,110.7 L244.2,111.3 L245.0,111.9 L245.8,112.6 L246.7,113.3 L247.5,114.0 L248.3,114.7 L249.2,115.4 L250.0,116.2 L250.8,116.9 L251.7,117.7 L252.5,118.5 L253.3,119.3 L254.2,120.2 L255.0,121.0 L255.8,121.9 L256.7,122.8 L257.5,123.7 L258.3,124.6 L259.2,125.5 L260.0,126.5 L260.8,127.4 L261.7,128.4 L262.5,129.4 L263.3,130.4 L264.2,131.4 L265.0,132.5 L265.8,133.5 L266.7,134.6 L267.5,135.7 L268.3,136.8 L269.2,137.9 L270.0,139.0 L270.8,140.2 L271.7,141.3 L272.5,142.5 L273.3,143.7 L274.2,144.9 L275.0,146.1 L275.8,147.3 L276.7,148.5 L277.5,149.8 L278.3,151.1 L279.2,152.3 L280.0,153.6 L280.8,154.9 L281.7,156.2 L282.5,157.6 L283.3,158.9 L284.2,160.3 L285.0,161.6 L285.8,163.0 L286.7,164.4 L287.5,165.8 L288.3,167.2 L289.2,168.6 L290.0,170.1 L290.8,171.5 L291.7,173.0 L292.5,174.4 L293.3,175.9 L294.2,177.4 L295.0,178.9 L295.8,180.4 L296.7,181.9 L297.5,183.5 L298.3,185.0 L299.2,186.5 L300.0,188.1 L300.8,189.7 L301.7,191.2 L302.5,192.8 L303.3,194.4 L304.2,196.0 L305.0,197.6 L305.8,199.2 L306.7,200.9 L307.5,202.5 L308.3,204.1 L309.2,205.8 L310.0,207.4 L310.8,209.1 L311.7,210.7 L312.5,212.4 L313.3,214.1 L314.2,215.8 L315.0,217.5 L315.8,219.2 L316.7,220.9 L317.5,222.6 L318.3,224.3 L319.2,226.0 L320.0,227.7 L320.8,229.4 L321.7,231.2 L322.5,232.9 L323.3,234.7 L324.2,236.4 L325.0,238.1 L325.8,239.9 L326.7,241.6 L327.5,243.4 L328.3,245.2 L329.2,246.9 L330.0,248.7 L330.8,250.5 L331.7,252.2 L332.5,254.0 L333.3,255.8 L334.2,257.5 L335.0,259.3 L335.8,261.1 L336.7,262.9 L337.5,264.7 L338.3,266.4 L339.2,268.2 L340.0,270.0 L340.8,268.2 L341.7,266.4 L342.5,264.7 L343.3,262.9 L344.2,261.1 L345.0,259.3 L345.8,257.5 L346.7,255.8 L347.5,254.0 L348.3,252.2 L349.2,250.5 L350.0,248.7 L350.8,246.9 L351.7,245.2 L352.5,243.4 L353.3,241.6 L354.2,239.9 L355.0,238.1 L355.8,236.4 L356.7,234.7 L357.5,232.9 L358.3,231.2 L359.2,229.4 L360.0,227.7 L360.8,226.0 L361.7,224.3 L362.5,222.6 L363.3,220.9 L364.2,219.2 L365.0,217.5 L365.8,215.8 L366.7,214.1 L367.5,212.4 L368.3,210.7 L369.2,209.1 L370.0,207.4 L370.8,205.8 L371.7,204.1 L372.5,202.5 L373.3,200.9 L374.2,199.2 L375.0,197.6 L375.8,196.0 L376.7,194.4 L377.5,192.8 L378.3,191.2 L379.2,189.7 L380.0,188.1 L380.8,186.5 L381.7,185.0 L382.5,183.5 L383.3,181.9 L384.2,180.4 L385.0,178.9 L385.8,177.4 L386.7,175.9 L387.5,174.4 L388.3,173.0 L389.2,171.5 L390.0,170.1 L390.8,168.6 L391.7,167.2 L392.5,165.8 L393.3,164.4 L394.2,163.0 L395.0,161.6 L395.8,160.3 L396.7,158.9 L397.5,157.6 L398.3,156.2 L399.2,154.9 L400.0,153.6 L400.8,152.3 L401.7,151.1 L402.5,149.8 L403.3,148.5 L404.2,147.3 L405.0,146.1 L405.8,144.9 L406.7,143.7 L407.5,142.5 L408.3,141.3 L409.2,140.2 L410.0,139.0 L410.8,137.9 L411.7,136.8 L412.5,135.7 L413.3,134.6 L414.2,133.5 L415.0,132.5 L415.8,131.4 L416.7,130.4 L417.5,129.4 L418.3,128.4 L419.2,127.4 L420.0,126.5 L420.8,125.5 L421.7,124.6 L422.5,123.7 L423.3,122.8 L424.2,121.9 L425.0,121.0 L425.8,120.2 L426.7,119.3 L427.5,118.5 L428.3,117.7 L429.2,116.9 L430.0,116.2 L430.8,115.4 L431.7,114.7 L432.5,114.0 L433.3,113.3 L434.2,112.6 L435.0,111.9 L435.8,111.3 L436.7,110.7 L437.5,110.1 L438.3,109.5 L439.2,108.9 L440.0,108.3 L440.8,107.8 L441.7,107.3 L442.5,106.8 L443.3,106.3 L444.2,105.8 L445.0,105.3 L445.8,104.9 L446.7,104.5 L447.5,104.1 L448.3,103.7 L449.2,103.4 L450.0,103.0 L450.8,102.7 L451.7,102.4 L452.5,102.1 L453.3,101.8 L454.2,101.6 L455.0,101.3 L455.8,101.1 L456.7,100.9 L457.5,100.8 L458.3,100.6 L459.2,100.5 L460.0,100.3 L460.8,100.2 L461.7,100.1 L462.5,100.1 L463.3,100.0 L464.2,100.0 L465.0,100.0 L465.8,100.0 L466.7,100.0 L467.5,100.1 L468.3,100.1 L469.2,100.2 L470.0,100.3 L470.8,100.5 L471.7,100.6 L472.5,100.8 L473.3,100.9 L474.2,101.1 L475.0,101.3 L475.8,101.6 L476.7,101.8 L477.5,102.1 L478.3,102.4 L479.2,102.7 L480.0,103.0 L480.8,103.4 L481.7,103.7 L482.5,104.1 L483.3,104.5 L484.2,104.9 L485.0,105.3 L485.8,105.8 L486.7,106.3 L487.5,106.8 L488.3,107.3 L489.2,107.8 L490.0,108.3 L490.8,108.9 L491.7,109.5 L492.5,110.1 L493.3,110.7 L494.2,111.3 L495.0,111.9 L495.8,112.6 L496.7,113.3 L497.5,114.0 L498.3,114.7 L499.2,115.4 L500.0,116.2 L500.8,116.9 L501.7,117.7 L502.5,118.5 L503.3,119.3 L504.2,120.2 L505.0,121.0 L505.8,121.9 L506.7,122.8 L507.5,123.7 L508.3,124.6 L509.2,125.5 L510.0,126.5 L510.8,127.4 L511.7,128.4 L512.5,129.4 L513.3,130.4 L514.2,131.4 L515.0,132.5 L515.8,133.5 L516.7,134.6 L517.5,135.7 L518.3,136.8 L519.2,137.9 L520.0,139.0 L520.8,140.2 L521.7,141.3 L522.5,142.5 L523.3,143.7 L524.2,144.9 L525.0,146.1 L525.8,147.3 L526.7,148.5 L527.5,149.8 L528.3,151.1 L529.2,152.3 L530.0,153.6 L530.8,154.9 L531.7,156.2 L532.5,157.6 L533.3,158.9 L534.2,160.3 L535.0,161.6 L535.8,163.0 L536.7,164.4 L537.5,165.8 L538.3,167.2 L539.2,168.6 L540.0,170.1 L540.8,171.5 L541.7,173.0 L542.5,174.4 L543.3,175.9 L544.2,177.4 L545.0,178.9 L545.8,180.4 L546.7,181.9 L547.5,183.5 L548.3,185.0 L549.2,186.5 L550.0,188.1 L550.8,189.7 L551.7,191.2 L552.5,192.8 L553.3,194.4 L554.2,196.0 L555.0,197.6 L555.8,199.2 L556.7,200.9 L557.5,202.5 L558.3,204.1 L559.2,205.8 L560.0,207.4 L560.8,209.1 L561.7,210.7 L562.5,212.4 L563.3,214.1 L564.2,215.8 L565.0,217.5 L565.8,219.2 L566.7,220.9 L567.5,222.6 L568.3,224.3 L569.2,226.0 L570.0,227.7 L570.8,229.4 L571.7,231.2 L572.5,232.9 L573.3,234.7 L574.2,236.4 L575.0,238.1 L575.8,239.9 L576.7,241.6 L577.5,243.4 L578.3,245.2 L579.2,246.9 L580.0,248.7 L580.8,250.5 L581.7,252.2 L582.5,254.0 L583.3,255.8 L584.2,257.5 L585.0,259.3 L585.8,261.1 L586.7,262.9 L587.5,264.7 L588.3,266.4 L589.2,268.2 L590.0,270.0" fill="none" stroke="var(--accent)" stroke-width="2.4"/><path d="M90.0,100.0 L90.8,100.0 L91.7,100.0 L92.5,100.1 L93.3,100.1 L94.2,100.2 L95.0,100.3 L95.8,100.5 L96.7,100.6 L97.5,100.8 L98.3,100.9 L99.2,101.1 L100.0,101.3 L100.8,101.6 L101.7,101.8 L102.5,102.1 L103.3,102.4 L104.2,102.7 L105.0,103.0 L105.8,103.4 L106.7,103.7 L107.5,104.1 L108.3,104.5 L109.2,104.9 L110.0,105.3 L110.8,105.8 L111.7,106.3 L112.5,106.8 L113.3,107.3 L114.2,107.8 L115.0,108.3 L115.8,108.9 L116.7,109.5 L117.5,110.1 L118.3,110.7 L119.2,111.3 L120.0,111.9 L120.8,112.6 L121.7,113.3 L122.5,114.0 L123.3,114.7 L124.2,115.4 L125.0,116.2 L125.8,116.9 L126.7,117.7 L127.5,118.5 L128.3,119.3 L129.2,120.2 L130.0,121.0 L130.8,121.9 L131.7,122.8 L132.5,123.7 L133.3,124.6 L134.2,125.5 L135.0,126.5 L135.8,127.4 L136.7,128.4 L137.5,129.4 L138.3,130.4 L139.2,131.4 L140.0,132.5 L140.8,133.5 L141.7,134.6 L142.5,135.7 L143.3,136.8 L144.2,137.9 L145.0,139.0 L145.8,140.2 L146.7,141.3 L147.5,142.5 L148.3,143.7 L149.2,144.9 L150.0,146.1 L150.8,147.3 L151.7,148.5 L152.5,149.8 L153.3,151.1 L154.2,152.3 L155.0,153.6 L155.8,154.9 L156.7,156.2 L157.5,157.6 L158.3,158.9 L159.2,160.3 L160.0,161.6 L160.8,163.0 L161.7,164.4 L162.5,165.8 L163.3,167.2 L164.2,168.6 L165.0,170.1 L165.8,171.5 L166.7,173.0 L167.5,174.4 L168.3,175.9 L169.2,177.4 L170.0,178.9 L170.8,180.4 L171.7,181.9 L172.5,183.5 L173.3,185.0 L174.2,186.5 L175.0,188.1 L175.8,189.7 L176.7,191.2 L177.5,192.8 L178.3,194.4 L179.2,196.0 L180.0,197.6 L180.8,199.2 L181.7,200.9 L182.5,202.5 L183.3,204.1 L184.2,205.8 L185.0,207.4 L185.8,209.1 L186.7,210.7 L187.5,212.4 L188.3,214.1 L189.2,215.8 L190.0,217.5 L190.8,219.2 L191.7,220.9 L192.5,222.6 L193.3,224.3 L194.2,226.0 L195.0,227.7 L195.8,229.4 L196.7,231.2 L197.5,232.9 L198.3,234.7 L199.2,236.4 L200.0,238.1 L200.8,239.9 L201.7,241.6 L202.5,243.4 L203.3,245.2 L204.2,246.9 L205.0,248.7 L205.8,250.5 L206.7,252.2 L207.5,254.0 L208.3,255.8 L209.2,257.5 L210.0,259.3 L210.8,261.1 L211.7,262.9 L212.5,264.7 L213.3,266.4 L214.2,268.2 L215.0,270.0 L215.8,268.2 L216.7,266.4 L217.5,264.7 L218.3,262.9 L219.2,261.1 L220.0,259.3 L220.8,257.5 L221.7,255.8 L222.5,254.0 L223.3,252.2 L224.2,250.5 L225.0,248.7 L225.8,246.9 L226.7,245.2 L227.5,243.4 L228.3,241.6 L229.2,239.9 L230.0,238.1 L230.8,236.4 L231.7,234.7 L232.5,232.9 L233.3,231.2 L234.2,229.4 L235.0,227.7 L235.8,226.0 L236.7,224.3 L237.5,222.6 L238.3,220.9 L239.2,219.2 L240.0,217.5 L240.8,215.8 L241.7,214.1 L242.5,212.4 L243.3,210.7 L244.2,209.1 L245.0,207.4 L245.8,205.8 L246.7,204.1 L247.5,202.5 L248.3,200.9 L249.2,199.2 L250.0,197.6 L250.8,196.0 L251.7,194.4 L252.5,192.8 L253.3,191.2 L254.2,189.7 L255.0,188.1 L255.8,186.5 L256.7,185.0 L257.5,183.5 L258.3,181.9 L259.2,180.4 L260.0,178.9 L260.8,177.4 L261.7,175.9 L262.5,174.4 L263.3,173.0 L264.2,171.5 L265.0,170.1 L265.8,168.6 L266.7,167.2 L267.5,165.8 L268.3,164.4 L269.2,163.0 L270.0,161.6 L270.8,160.3 L271.7,158.9 L272.5,157.6 L273.3,156.2 L274.2,154.9 L275.0,153.6 L275.8,152.3 L276.7,151.1 L277.5,149.8 L278.3,148.5 L279.2,147.3 L280.0,146.1 L280.8,144.9 L281.7,143.7 L282.5,142.5 L283.3,141.3 L284.2,140.2 L285.0,139.0 L285.8,137.9 L286.7,136.8 L287.5,135.7 L288.3,134.6 L289.2,133.5 L290.0,132.5 L290.8,131.4 L291.7,130.4 L292.5,129.4 L293.3,128.4 L294.2,127.4 L295.0,126.5 L295.8,125.5 L296.7,124.6 L297.5,123.7 L298.3,122.8 L299.2,121.9 L300.0,121.0 L300.8,120.2 L301.7,119.3 L302.5,118.5 L303.3,117.7 L304.2,116.9 L305.0,116.2 L305.8,115.4 L306.7,114.7 L307.5,114.0 L308.3,113.3 L309.2,112.6 L310.0,111.9 L310.8,111.3 L311.7,110.7 L312.5,110.1 L313.3,109.5 L314.2,108.9 L315.0,108.3 L315.8,107.8 L316.7,107.3 L317.5,106.8 L318.3,106.3 L319.2,105.8 L320.0,105.3 L320.8,104.9 L321.7,104.5 L322.5,104.1 L323.3,103.7 L324.2,103.4 L325.0,103.0 L325.8,102.7 L326.7,102.4 L327.5,102.1 L328.3,101.8 L329.2,101.6 L330.0,101.3 L330.8,101.1 L331.7,100.9 L332.5,100.8 L333.3,100.6 L334.2,100.5 L335.0,100.3 L335.8,100.2 L336.7,100.1 L337.5,100.1 L338.3,100.0 L339.2,100.0 L340.0,100.0 L340.8,100.0 L341.7,100.0 L342.5,100.1 L343.3,100.1 L344.2,100.2 L345.0,100.3 L345.8,100.5 L346.7,100.6 L347.5,100.8 L348.3,100.9 L349.2,101.1 L350.0,101.3 L350.8,101.6 L351.7,101.8 L352.5,102.1 L353.3,102.4 L354.2,102.7 L355.0,103.0 L355.8,103.4 L356.7,103.7 L357.5,104.1 L358.3,104.5 L359.2,104.9 L360.0,105.3 L360.8,105.8 L361.7,106.3 L362.5,106.8 L363.3,107.3 L364.2,107.8 L365.0,108.3 L365.8,108.9 L366.7,109.5 L367.5,110.1 L368.3,110.7 L369.2,111.3 L370.0,111.9 L370.8,112.6 L371.7,113.3 L372.5,114.0 L373.3,114.7 L374.2,115.4 L375.0,116.2 L375.8,116.9 L376.7,117.7 L377.5,118.5 L378.3,119.3 L379.2,120.2 L380.0,121.0 L380.8,121.9 L381.7,122.8 L382.5,123.7 L383.3,124.6 L384.2,125.5 L385.0,126.5 L385.8,127.4 L386.7,128.4 L387.5,129.4 L388.3,130.4 L389.2,131.4 L390.0,132.5 L390.8,133.5 L391.7,134.6 L392.5,135.7 L393.3,136.8 L394.2,137.9 L395.0,139.0 L395.8,140.2 L396.7,141.3 L397.5,142.5 L398.3,143.7 L399.2,144.9 L400.0,146.1 L400.8,147.3 L401.7,148.5 L402.5,149.8 L403.3,151.1 L404.2,152.3 L405.0,153.6 L405.8,154.9 L406.7,156.2 L407.5,157.6 L408.3,158.9 L409.2,160.3 L410.0,161.6 L410.8,163.0 L411.7,164.4 L412.5,165.8 L413.3,167.2 L414.2,168.6 L415.0,170.1 L415.8,171.5 L416.7,173.0 L417.5,174.4 L418.3,175.9 L419.2,177.4 L420.0,178.9 L420.8,180.4 L421.7,181.9 L422.5,183.5 L423.3,185.0 L424.2,186.5 L425.0,188.1 L425.8,189.7 L426.7,191.2 L427.5,192.8 L428.3,194.4 L429.2,196.0 L430.0,197.6 L430.8,199.2 L431.7,200.9 L432.5,202.5 L433.3,204.1 L434.2,205.8 L435.0,207.4 L435.8,209.1 L436.7,210.7 L437.5,212.4 L438.3,214.1 L439.2,215.8 L440.0,217.5 L440.8,219.2 L441.7,220.9 L442.5,222.6 L443.3,224.3 L444.2,226.0 L445.0,227.7 L445.8,229.4 L446.7,231.2 L447.5,232.9 L448.3,234.7 L449.2,236.4 L450.0,238.1 L450.8,239.9 L451.7,241.6 L452.5,243.4 L453.3,245.2 L454.2,246.9 L455.0,248.7 L455.8,250.5 L456.7,252.2 L457.5,254.0 L458.3,255.8 L459.2,257.5 L460.0,259.3 L460.8,261.1 L461.7,262.9 L462.5,264.7 L463.3,266.4 L464.2,268.2 L465.0,270.0 L465.8,268.2 L466.7,266.4 L467.5,264.7 L468.3,262.9 L469.2,261.1 L470.0,259.3 L470.8,257.5 L471.7,255.8 L472.5,254.0 L473.3,252.2 L474.2,250.5 L475.0,248.7 L475.8,246.9 L476.7,245.2 L477.5,243.4 L478.3,241.6 L479.2,239.9 L480.0,238.1 L480.8,236.4 L481.7,234.7 L482.5,232.9 L483.3,231.2 L484.2,229.4 L485.0,227.7 L485.8,226.0 L486.7,224.3 L487.5,222.6 L488.3,220.9 L489.2,219.2 L490.0,217.5 L490.8,215.8 L491.7,214.1 L492.5,212.4 L493.3,210.7 L494.2,209.1 L495.0,207.4 L495.8,205.8 L496.7,204.1 L497.5,202.5 L498.3,200.9 L499.2,199.2 L500.0,197.6 L500.8,196.0 L501.7,194.4 L502.5,192.8 L503.3,191.2 L504.2,189.7 L505.0,188.1 L505.8,186.5 L506.7,185.0 L507.5,183.5 L508.3,181.9 L509.2,180.4 L510.0,178.9 L510.8,177.4 L511.7,175.9 L512.5,174.4 L513.3,173.0 L514.2,171.5 L515.0,170.1 L515.8,168.6 L516.7,167.2 L517.5,165.8 L518.3,164.4 L519.2,163.0 L520.0,161.6 L520.8,160.3 L521.7,158.9 L522.5,157.6 L523.3,156.2 L524.2,154.9 L525.0,153.6 L525.8,152.3 L526.7,151.1 L527.5,149.8 L528.3,148.5 L529.2,147.3 L530.0,146.1 L530.8,144.9 L531.7,143.7 L532.5,142.5 L533.3,141.3 L534.2,140.2 L535.0,139.0 L535.8,137.9 L536.7,136.8 L537.5,135.7 L538.3,134.6 L539.2,133.5 L540.0,132.5 L540.8,131.4 L541.7,130.4 L542.5,129.4 L543.3,128.4 L544.2,127.4 L545.0,126.5 L545.8,125.5 L546.7,124.6 L547.5,123.7 L548.3,122.8 L549.2,121.9 L550.0,121.0 L550.8,120.2 L551.7,119.3 L552.5,118.5 L553.3,117.7 L554.2,116.9 L555.0,116.2 L555.8,115.4 L556.7,114.7 L557.5,114.0 L558.3,113.3 L559.2,112.6 L560.0,111.9 L560.8,111.3 L561.7,110.7 L562.5,110.1 L563.3,109.5 L564.2,108.9 L565.0,108.3 L565.8,107.8 L566.7,107.3 L567.5,106.8 L568.3,106.3 L569.2,105.8 L570.0,105.3 L570.8,104.9 L571.7,104.5 L572.5,104.1 L573.3,103.7 L574.2,103.4 L575.0,103.0 L575.8,102.7 L576.7,102.4 L577.5,102.1 L578.3,101.8 L579.2,101.6 L580.0,101.3 L580.8,101.1 L581.7,100.9 L582.5,100.8 L583.3,100.6 L584.2,100.5 L585.0,100.3 L585.8,100.2 L586.7,100.1 L587.5,100.1 L588.3,100.0 L589.2,100.0 L590.0,100.0" fill="none" stroke="var(--accent2)" stroke-width="2.4" stroke-dasharray="7 4"/><circle cx="90.0" cy="270.0" r="4.5" fill="var(--accent)" stroke="none"/><circle cx="340.0" cy="270.0" r="4.5" fill="var(--accent)" stroke="none"/><circle cx="590.0" cy="270.0" r="4.5" fill="var(--accent)" stroke="none"/><circle cx="215.0" cy="270.0" r="4.5" fill="var(--accent2)" stroke="none"/><circle cx="465.0" cy="270.0" r="4.5" fill="var(--accent2)" stroke="none"/><text x="340.0" y="306.0" text-anchor="middle" fill="var(--accent)" style="font-size:12px;">E null</text><text x="215.0" y="306.0" text-anchor="middle" fill="var(--accent2)" style="font-size:12px;">H null</text><text x="465.0" y="306.0" text-anchor="middle" fill="var(--accent2)" style="font-size:12px;">H null</text><line x1="60.0" y1="22.0" x2="90.0" y2="22.0" stroke="var(--accent)" stroke-width="2.4" stroke-linecap="round"/><text x="98.0" y="26.0" text-anchor="start" fill="var(--accent)" style="font-size:12px;">|E| amplitude (peak 2E₀ = 80 V/m)</text><line x1="60" y1="44" x2="90" y2="44" stroke="var(--accent2)" stroke-width="2.4" stroke-dasharray="7 4"/><text x="98.0" y="48.0" text-anchor="start" fill="var(--accent2)" style="font-size:12px;">|H| amplitude (peak 2E₀/η₀ = 212.2 mA/m)</text><line x1="548.3" y1="90.0" x2="548.3" y2="270.0" stroke="var(--hi)" stroke-width="1.6" stroke-dasharray="4 4" stroke-linecap="round"/><circle cx="548.3" cy="185.0" r="5" fill="var(--accent)" stroke="none"/><circle cx="548.3" cy="122.8" r="5" fill="var(--accent2)" stroke="none"/><line x1="554.3" y1="185.0" x2="600.0" y2="185.0" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/><line x1="554.3" y1="122.8" x2="600.0" y2="122.8" stroke="var(--accent2)" stroke-width="1" stroke-linecap="round"/><text x="604.0" y="189.0" text-anchor="start" fill="var(--accent)" style="font-size:12px;">40 V/m</text><text x="604.0" y="126.8" text-anchor="start" fill="var(--accent2)" style="font-size:12px;">183.8 mA/m</text><text x="548.3" y="84.0" text-anchor="middle" fill="var(--hi)" style="font-size:12px;">D = 55 cm</text><line x1="660.0" y1="48.0" x2="540.0" y2="48.0" stroke="var(--muted)" stroke-width="2" marker-end="url(#swm-ah)" stroke-linecap="round"/><text x="660.0" y="32.0" text-anchor="end" fill="var(--muted)" style="font-size:12px;">incident wave, toward the mirror</text></svg><figcaption><strong>Amplitudes of the total fields in front of the mirror, this variant (λ = 60 cm).</strong> |<b>E</b>| (solid) is 2<i>E</i><sub>0</sub>|sin β<i>D</i>|: zero on the mirror and every λ/2 = 30 cm. |<b>H</b>| (dashed) is (2<i>E</i><sub>0</sub>/η<sub>0</sub>)|cos β<i>D</i>|: largest on the mirror, zero at λ/4 = 15 cm and 45 cm. At <i>D</i> = 55 cm (β<i>D</i> = 330°) they are 0.5 and 0.866 of their peaks.</figcaption></figure>

### (a) The nulls

$\lvert\tilde{\mathbf{E}}\rvert\propto\lvert\sin\beta D\rvert$ vanishes at $\beta D = 0, \pi, 2\pi, \ldots$, i.e. at $D = 0, \lambda/2, \lambda, \ldots$ The mirror itself is the $D = 0$ null; the first nonzero one is

$$
D = \frac{\lambda}{2} = 30\ \mathrm{cm}.
$$

$\lvert\tilde{\mathbf{H}}\rvert\propto\lvert\cos\beta D\rvert$ vanishes first at $\beta D = \pi/2$:

$$
D = \frac{\lambda}{4} = 15\ \mathrm{cm}.
$$

The mirror is an $\mathbf{H}$ maximum, not an $\mathbf{H}$ null.

**Answers: $\mathbf{E}$ null at $30\ \mathrm{cm}$, $\mathbf{H}$ null at $15\ \mathrm{cm}$.**

### (b) Peak values at D = 55 cm

$D = 55\ \mathrm{cm} = \tfrac{11}{12}\lambda$, so $\beta D = 330^\circ$, $\lvert\sin\beta D\rvert = 0.5$ and $\lvert\cos\beta D\rvert = 0.866$. Over a period $\sin\omega t$ and $\cos\omega t$ each reach $\pm1$, so

$$
\lvert\mathbf{E}\rvert_{\max} = 2E_0\lvert\sin\beta D\rvert = 80\times0.5 = 40\ \mathrm{V/m},
$$

$$
\lvert\mathbf{H}\rvert_{\max} = \frac{2E_0}{\eta_0}\lvert\cos\beta D\rvert = 212.2\times0.866 = 183.8\ \mathrm{mA/m}.
$$

They occur a quarter period apart ($\mathbf{E}\propto\sin\omega t$, $\mathbf{H}\propto\cos\omega t$).

**Answers: $\lvert\mathbf{E}\rvert_{\max} = 40\ \mathrm{V/m}$, $\lvert\mathbf{H}\rvert_{\max} = 183.8\ \mathrm{mA/m}$.**

### (c) The reflected wave

$\Gamma = -1$ is real and acts on the one tangential component, $E_z$. So the reflected wave is linearly polarized along the same axis $\hat z$, and on the mirror $\mathbf{E}_r = -\mathbf{E}_i$ at every instant. That is exactly what keeps the tangential $\mathbf{E}$ zero there.

The other options: $\mathbf{E}_r = +\mathbf{E}_i$ would double the tangential $\mathbf{E}$ on the conductor. The reflection does not turn the polarization; $\hat x$ is the axis of $\mathbf{H}$. A real $\Gamma$ adds no $90^\circ$ phase, so a linear wave stays linear. A perfect conductor transmits nothing ($\tau = 0$) and reflects everything.

**Answer: linearly polarized along $\hat z$, with $\mathbf{E}_r = -\mathbf{E}_i$ on the mirror at every instant.**

### (d) The surface current

On the mirror ($y = 0$) the total field is $\mathbf{H}(0,t) = -212.2\cos(\omega t)\,\hat x\ \mathrm{mA/m}$: twice the incident $\mathbf{H}$. The conductor fills $y \lt 0$, so the normal pointing out of it, into the air, is $\hat n = +\hat y$. Then

$$
\mathbf{J}_s = \hat n\times\mathbf{H}(0,t) = \hat y\times(-\hat x)\,212.2\cos\omega t = +\hat z\,212.2\cos(\omega t)\ \mathrm{mA/m},
$$

since $\hat y\times\hat x = -\hat z$. This is $2\mathbf{E}_i(0,t)/\eta_0$: the current runs along the incident $\mathbf{E}$ at the surface. Its largest magnitude is $2E_0/\eta_0 = 80/377 = 212.2\ \mathrm{mA/m}$, twice the incident wave's $106.1\ \mathrm{mA/m}$.

At $t = T/2$, $\omega t = \pi$ and $\cos\omega t = -1$: $\mathbf{J}_s$ points along $-\hat z$. At that instant $\mathbf{H}$ on the surface points along $+\hat x$.

The other options: $+\hat z$ is what the wrong normal ($-\hat y$, into the conductor) gives at $T/2$, or the right answer at $t = 0$. $+\hat x$ is the direction of $\mathbf{H}$ at that instant; $\mathbf{J}_s$ is perpendicular to $\mathbf{H}$. $-\hat x$ is also on the $\mathbf{H}$ axis. $\mathbf{J}_s = 0$ would need the tangential $\mathbf{H}$ to vanish at the mirror, and at $T/2$ it is at its largest.

**Answers: $\lvert\mathbf{J}_s\rvert_{\max} = 212.2\ \mathrm{mA/m}$; at $t = T/2$ it points along $-\hat z$.**

### (e) Radiation pressure and force

The pressure comes from the momentum the incident wave brings and the mirror sends back. First the incident intensity:

$$
\langle S_i\rangle = \frac{E_0^2}{2\eta_0} = \frac{40^2}{2\times377.0} = 2.122\ \mathrm{W/m^2}.
$$

A perfect mirror reverses the momentum flux, so it feels twice $\langle S_i\rangle/c$:

$$
\langle P_{rad}\rangle = \frac{2\langle S_i\rangle}{c} = \frac{2\times2.122}{3\times10^8} = 1.415\times10^{-8}\ \mathrm{Pa} = 14.15\ \mathrm{nPa},
$$

pushing along $-\hat y$, into the conductor. On $10\ \mathrm{m^2}$: $\lvert\langle\mathbf{F}\rangle\rvert = 14.15\times10 = 141.5\ \mathrm{nN}$.

Check by the force on the sheet current: the instantaneous pressure is $P(t) = \tfrac12\mu_0\lvert\mathbf{H}(0,t)\rvert^2 = \tfrac12\mu_0(0.2122)^2\cos^2\omega t$, whose average is $\tfrac14\mu_0(0.2122)^2 = 14.15\ \mathrm{nPa}$.

**Answers: $\langle P_{rad}\rangle = 14.15\ \mathrm{nPa}$, $\lvert\langle\mathbf{F}\rangle\rvert = 141.5\ \mathrm{nN}$.**

### (f) The statements

The totals found above, $\mathbf{E}\propto\sin\beta D\,\sin\omega t$ and $\mathbf{H}\propto\cos\beta D\,\cos\omega t$, decide almost all of them.

1. **False.** Only the average vanishes. $\mathbf{S} = \mathbf{E}\times\mathbf{H}\propto\sin(2\beta D)\sin(2\omega t)$ sloshes energy back and forth between the $\mathbf{E}$ and $\mathbf{H}$ antinodes.
2. **False.** $P(t) = \tfrac12\mu_0\lvert\mathbf{H}(0,t)\rvert^2\propto\cos^2\omega t$ pulses between zero and $28.3\ \mathrm{nPa}$, twice its mean.
3. **False.** The pressure comes from the incident momentum flux, $2\langle S_i\rangle/c = 14.15\ \mathrm{nPa}$. Zero net $\langle\mathbf{S}\rangle$ only says the reflected wave carries the power back.
4. **True.** At an $\mathbf{E}$ node (e.g. $D = 30\ \mathrm{cm}$) the energy density is $\tfrac12\mu_0H^2$ with $H\propto\cos\omega t$, which is zero at $\omega t = \pi/2, 3\pi/2$.
5. **True.** On the mirror $\mathbf{E}_r = -\mathbf{E}_i$, so the field turns the same way there, but the direction of travel reverses: the thumb flips, so the hand flips.
6. **True.** Incident and reflected waves carry equal average power in opposite directions; equivalently $\tilde{\mathbf{E}}\propto j\sin\beta D$ and $\tilde{\mathbf{H}}\propto\cos\beta D$ are $90^\circ$ apart, and $\mathrm{Re}\{j\} = 0$.
7. **True.** That is the perfect-conductor boundary condition, the one that fixes $\Gamma = -1$.
8. **False.** The surface $\mathbf{H}$ is twice the incident one, so $\lvert\mathbf{J}_s\rvert_{\max} = 2E_0/\eta_0 = 212.2\ \mathrm{mA/m}$, twice $106.1\ \mathrm{mA/m}$.
9. **False.** The mirror is an $\mathbf{E}$ node; the first $\mathbf{E}$ maximum is $\lambda/4 = 15\ \mathrm{cm}$ in front of it.
10. **False.** At an $\mathbf{E}$ node the energy is all magnetic and $\mathbf{H}$ is largest there; the time-average energy density $\epsilon_0E_0^2$ is the same at every point.
11. **False.** $\mathbf{J}_s = \hat n\times\mathbf{H}$ is perpendicular to $\mathbf{H}$; it runs along the incident $\mathbf{E}$.
12. **False.** $\mathbf{H}$ nodes are $\lambda/4$ away from the $\mathbf{E}$ nodes; at an $\mathbf{E}$ node $\mathbf{H}$ is largest.
13. **False.** The reflected $\mathbf{H}$ keeps the incident sign, so the tangential $\mathbf{H}$ doubles on the surface; $\mathbf{J}_s$ carries the jump to zero inside.
14. **True.** $\mathbf{E}\propto\sin\omega t$ and $\mathbf{H}\propto\cos\omega t$ at every point: when $\lvert\mathbf{H}\rvert$ peaks ($\omega t = 0, \pi$), $\mathbf{E} = 0$.
15. **True.** $\lvert\sin\beta D\rvert$ vanishes every $\beta D = \pi$, i.e. every $\lambda/2 = 30\ \mathrm{cm}$.
16. **True.** Each component is a function of position times a function of time, so the nodes stay put.
17. **True.** An absorber stops the momentum flux, $\langle S_i\rangle/c$; a mirror reverses it, $2\langle S_i\rangle/c$.

**True statements: 4, 5, 6, 7, 14, 15, 16, 17.** Tick those of them that appear among your six.

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | first nonzero $\mathbf{E}$ null | $30\ \mathrm{cm}$ |
| (a) | first $\mathbf{H}$ null | $15\ \mathrm{cm}$ |
| (b) | $\lvert\mathbf{E}\rvert_{\max}$ at $D = 55\ \mathrm{cm}$ | $40\ \mathrm{V/m}$ |
| (b) | $\lvert\mathbf{H}\rvert_{\max}$ at $D = 55\ \mathrm{cm}$ | $183.8\ \mathrm{mA/m}$ |
| (c) | reflected wave | linear along $\hat z$, $\mathbf{E}_r = -\mathbf{E}_i$ on the mirror |
| (d) | $\lvert\mathbf{J}_s\rvert_{\max}$ | $212.2\ \mathrm{mA/m}$ |
| (d) | direction of $\mathbf{J}_s$ at $t = T/2$ | $-\hat z$ |
| (e) | $\langle P_{rad}\rangle$ | $14.15\ \mathrm{nPa}$ |
| (e) | $\lvert\langle\mathbf{F}\rangle\rvert$ on $10\ \mathrm{m^2}$ | $141.5\ \mathrm{nN}$ |
| (f) | true statements | 4, 5, 6, 7, 14, 15, 16, 17 (of those shown) |

## Traps

> [!trap] What this question is built to catch
> - **Counting the mirror as the first E null.** The question asks for the smallest *nonzero* distance: $\lambda/2$, not $0$.
> - **E and H nulls in the same place.** $\mathbf{H}$ nodes sit $\lambda/4$ from the $\mathbf{E}$ nodes, and the mirror is an $\mathbf{H}$ maximum.
> - **$\mathbf{E}_r = +\mathbf{E}_i$, or tangential $\mathbf{H} = 0$ on the mirror.** $\Gamma = -1$ for $\mathbf{E}$; the reflected $\mathbf{H}$ keeps its sign and doubles the surface $\mathbf{H}$.
> - **The wrong normal.** $\hat n$ points out of the conductor, into the air; the other choice reverses $\mathbf{J}_s$. And $\mathbf{J}_s$ is perpendicular to $\mathbf{H}$, along the incident $\mathbf{E}$.
> - **Zero pressure because $\langle\mathbf{S}\rangle = 0$**, or $\langle S_i\rangle/c$ for a mirror. The mirror gets $2\langle S_i\rangle/c$; an absorber gets half that.
> - **Instantaneous against average.** $\mathbf{S}$ and $P$ pulse at $2\omega$ for a linear wave; only their averages are zero or $2\langle S_i\rangle/c$.

## How the variants differ

`server.py` draws:

- **Geometry:** the mirror is the plane $x = 0$, $y = 0$ or $z = 0$, with the air on its positive or negative side; the field axes and the sign of the incident field are random. Redo $\hat n$ and every cross product with this variant's axes; the answer to (d) is always "along $2\mathbf{E}_i(0,t)/\eta_0$".
- **Polarization:** linear (one variant in three, as here) or circular of either hand. For a circular wave: part (c) asks for the hands of both waves (the reflected one has the opposite hand), the instant in (d) can be $0$, $T/4$, $T/2$ or $3T/4$ (the current turns with the incident $\mathbf{E}$), $\langle S_i\rangle$ doubles and so do the pressure and force, $\lvert\mathbf{E}\rvert$ and $\lvert\mathbf{H}\rvert$ at a point are constant in time, and four statements of (f) change verdict (for a circular wave $\mathbf{E}\times\mathbf{H} = 0$ everywhere and the pressure is constant).
- **Numbers:** $f$ from 300 MHz to 10 GHz (so $\lambda$ from 100 cm to 3 cm), $E_0$ from 5 to 150 V/m, a probe distance between $\lambda/12$ and $7\lambda/6$ chosen so $\beta D$ is a convenient angle, and a patch of 1 to 10 m².

## Related

- [[3-maxwell-and-waves/26-standing-waves-and-radiation-pressure#1-incident-plus-reflected-the-standing-wave|Lecture 26 §1 Incident plus reflected]] · [[3-maxwell-and-waves/26-standing-waves-and-radiation-pressure#2-nodes-antinodes-and-time-quadrature|§2 Nodes, antinodes and time quadrature]] · [[3-maxwell-and-waves/26-standing-waves-and-radiation-pressure#3-no-net-power-the-energy-sloshes|§3 No net power]]
- [[3-maxwell-and-waves/26-standing-waves-and-radiation-pressure#4-the-mirrors-surface-current|Lecture 26 §4 The mirror's surface current]] · [[3-maxwell-and-waves/26-standing-waves-and-radiation-pressure#6-radiation-pressure|§6 Radiation pressure]]
- [[concepts/standing-waves|Standing waves]] · [[concepts/radiation-pressure|Radiation pressure]] · [[concepts/reflection-and-transmission|Reflection and transmission coefficients]] · [[concepts/poynting-vector|Poynting vector]]
- Worked problem: [[problems/a-circular-wave-meets-a-mirror|A circular wave meets a mirror]] (the circular case)
- Practice: [[practice/26-standing-waves-and-radiation-pressure#261-nodes-in-front-of-a-mirror|26.1 Nodes in front of a mirror]], [[practice/26-standing-waves-and-radiation-pressure#262-standing-waves-true-or-false|26.2 Standing waves, true or false]], [[practice/26-standing-waves-and-radiation-pressure#264-a-laser-on-a-small-mirror|26.4 A laser on a small mirror]], [[practice/25-reflection-and-transmission#257-a-plane-mirror-and-its-current|25.7 A plane mirror and its current]]
- [[0-toolkit/09-lectures-21-30-summary#6-reflection-standing-waves-radiation-pressure-lectures-2526|Lectures 21–30 summary §6 Reflection, standing waves, radiation pressure]] · [[exams/exam-3|Exam 3]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
