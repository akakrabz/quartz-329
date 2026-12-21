---
title: "A stub as a circuit element: its reactance, where it blocks a source, and line resonances"
description: "Worked variant (seed 3539) of the PrairieLearn question `stub-resonances`: a 20 cm open stub at 125 MHz, its reactance and equivalent capacitor, the frequencies where it is an open or a short, the current in a series loop, and the resonances of the same line with both ends open."
tags: [prairielearn, worked-variant, transmission-lines, final-exam]
aliases: ["stub-resonances"]
---

This is the PrairieLearn question `transmission-lines/stub-resonances`. It is in the zone "Parallel connections, stubs and resonances" of **Practice 9 · Final review**, and in the same zone of **Practice Exam 3 · Final practice exam**, where it is drawn against the shunt-stub problem. It draws on [[4-transmission-lines/31-periodic-oscillations-in-lossless-tl-circuits|Lecture 31]] (standing waves on stubs and the resonance conditions) and [[4-transmission-lines/32-input-impedance-and-microwave-resonators|Lecture 32]] (the input impedance of a stub). This page solves one variant, seed 3539. The variants on [pl.vops.ch](https://pl.vops.ch) change the numbers and two cases: the stub's far end is shorted or open, and the resonator in part (h) has two shorted ends, two open ends, or one of each.

## The variant (seed 3539)

A stub is a piece of lossless transmission line used as a circuit element. This one has $Z_0 = 50\ \Omega$, is $\ell = 20\ \mathrm{cm}$ long, and its far end is left open. Waves on it travel at $v = 2\times10^{8}\ \mathrm{m/s}$. Its input impedance is purely reactive, $Z_{\text{in}} = jX$.

**(a)** At $f = 125\ \mathrm{MHz}$, find the wavelength on the stub, $\lambda$ in cm, and its electrical length $\beta\ell$ in degrees.

**(b)** Find the input reactance $X$ at that frequency (with its sign), in $\Omega$.

**(c)** At that frequency the stub behaves as

- an inductor
- a capacitor
- a short circuit
- an open circuit

**(d)** Find the capacitance $C$ of the lumped element that has the same reactance at that frequency, in pF.

**(e)** As the frequency is raised from zero, find the lowest frequency (above zero) at which the stub's input is an *open circuit*, and the lowest frequency (above zero) at which it is a *short circuit*, both in MHz.

**(f)** The stub's input terminals are now connected in series with a resistor $R = 25\ \Omega$ and an ideal source $v(t) = 1\cos(2\pi ft)\ \mathrm{V}$, forming a single loop. At which of these frequencies is the steady-state current in the loop zero? Select all that apply.

- $250\ \mathrm{MHz}$
- $500\ \mathrm{MHz}$
- $750\ \mathrm{MHz}$
- $1000\ \mathrm{MHz}$
- $1250\ \mathrm{MHz}$
- $1500\ \mathrm{MHz}$

**(g)** In that loop, find the amplitude of the current at $f = 125\ \mathrm{MHz}$, and the largest amplitude the current reaches at any frequency, both in mA.

**(h)** The same piece of line is taken out of the circuit and set up as a resonator with both ends left open. Find its two lowest resonance frequencies, in MHz.

Try it yourself first, then read on.

## The plan

> [!recipe] A stub at one frequency, then at all of them
> 1. **Electrical length first.** $\lambda = v/f$ and $\beta\ell = 360^\circ\cdot\ell/\lambda$.
> 2. **The stub formula for this end.** Open: $Z_{\text{in}} = -jZ_0\cot\beta\ell$. Shorted: $Z_{\text{in}} = jZ_0\tan\beta\ell$. The sign of $X$ says inductor ($+$) or capacitor ($-$).
> 3. **Find $f_0 = v/4\ell$,** where the stub is a quarter wave. Every special frequency is a multiple of it: each quarter wave swaps open and short, each half wave repeats the end.
> 4. **In a series loop** the current stops where the stub's input is an open circuit, and is largest ($V_0/R$) where it is a short.
> 5. **For the resonator,** compare the ends: like ends need $\ell = n\lambda/2$, unlike ends $\ell = (2n+1)\lambda/4$.

## Solution

### (a) Wavelength and electrical length

The wavelength on the stub uses the speed on the stub, not $c$:

$$
\lambda = \frac{v}{f} = \frac{2\times10^8\ \mathrm{m/s}}{125\times10^6\ \mathrm{Hz}} = 1.6\ \mathrm{m} = 160\ \mathrm{cm}.
$$

The electrical length is the stub's length as a fraction of a wavelength, in degrees:

$$
\beta\ell = \frac{2\pi}{\lambda}\,\ell = 360^\circ\cdot\frac{\ell}{\lambda} = 360^\circ\times\frac{20}{160} = 45^\circ .
$$

The stub is $\lambda/8$ long at this frequency.

**$\lambda = 160\ \mathrm{cm}$, $\beta\ell = 45^\circ$.**

### (b) The input reactance

The far end is open. For an open stub ([[4-transmission-lines/32-input-impedance-and-microwave-resonators#4-input-admittance-of-an-open-stub-slides-79|Lecture 32 §4]]) $Y_{\text{in}} = jY_0\tan\beta\ell$, so

$$
Z_{\text{in}} = \frac{1}{Y_{\text{in}}} = -jZ_0\cot\beta\ell = -j(50\ \Omega)\cot45^\circ = -j50\ \Omega .
$$

**$X = -50\ \Omega$.**

### (c) What it behaves as

$X$ is negative, and a capacitor's reactance $-1/\omega C$ is negative. An open stub shorter than $\lambda/4$ is always capacitive: near the open end the current is small and the voltage large, so the stub stores mostly electric energy.

- **an inductor**: wrong. An inductor has $X = +\omega L > 0$.
- **a capacitor**: **right**, $X = -50\ \Omega < 0$.
- **a short circuit**: wrong. That needs $X = 0$ (here, at 250 MHz).
- **an open circuit**: wrong. That needs $X$ infinite (here, at 500 MHz).

**A capacitor.**

### (d) The equivalent capacitance

Set the capacitor's reactance equal to the stub's at $f = 125\ \mathrm{MHz}$, where $\omega = 2\pi f = 7.854\times10^8\ \mathrm{rad/s}$:

$$
-\frac{1}{\omega C} = X \quad\Rightarrow\quad C = \frac{1}{\omega\lvert X\rvert} = \frac{1}{(7.854\times10^8\ \mathrm{s^{-1}})(50\ \Omega)} = 25.46\ \mathrm{pF}.
$$

This equivalence holds at 125 MHz only. At other frequencies the stub's reactance follows $\cot\beta\ell$, not $1/\omega C$.

**$C = 25.46\ \mathrm{pF}$.**

### (e) The first open and the first short

$\beta\ell$ grows in proportion to $f$. The key frequency is where the stub is exactly a quarter wave:

$$
f_0 = \frac{v}{4\ell} = \frac{2\times10^8\ \mathrm{m/s}}{4\times0.2\ \mathrm{m}} = 250\ \mathrm{MHz} \qquad(\beta\ell = 90^\circ).
$$

A quarter wave of line turns the open end into a short at the input ($\cot90^\circ = 0$). A half wave repeats the open end ($\cot180^\circ$ is infinite). So, going up from zero:

- the first **short** is at $\ell = \lambda/4$: $f = f_0 = 250\ \mathrm{MHz}$;
- the first **open** is at $\ell = \lambda/2$: $f = 2f_0 = 500\ \mathrm{MHz}$.

<figure class="ece-fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 330" width="680" height="330" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:14px"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><line x1="144.4" y1="43.4" x2="144.4" y2="286.6" stroke="var(--accent2)" stroke-width="1.0" stroke-dasharray="3 3" stroke-linecap="round"/><text x="144.4" y="302.6" text-anchor="middle" fill="var(--muted)" style="font-size:10.5px;">250</text><text x="144.4" y="37.4" text-anchor="middle" fill="var(--accent2)" style="font-size:10.5px;">short</text><line x1="228.8" y1="43.4" x2="228.8" y2="286.6" stroke="var(--hi)" stroke-width="1.0" stroke-dasharray="3 3" stroke-linecap="round"/><text x="228.8" y="302.6" text-anchor="middle" fill="var(--muted)" style="font-size:10.5px;">500</text><text x="228.8" y="37.4" text-anchor="middle" fill="var(--hi)" style="font-size:10.5px;">open</text><line x1="313.1" y1="43.4" x2="313.1" y2="286.6" stroke="var(--accent2)" stroke-width="1.0" stroke-dasharray="3 3" stroke-linecap="round"/><text x="313.1" y="302.6" text-anchor="middle" fill="var(--muted)" style="font-size:10.5px;">750</text><text x="313.1" y="37.4" text-anchor="middle" fill="var(--accent2)" style="font-size:10.5px;">short</text><line x1="397.5" y1="43.4" x2="397.5" y2="286.6" stroke="var(--hi)" stroke-width="1.0" stroke-dasharray="3 3" stroke-linecap="round"/><text x="397.5" y="302.6" text-anchor="middle" fill="var(--muted)" style="font-size:10.5px;">1000</text><text x="397.5" y="37.4" text-anchor="middle" fill="var(--hi)" style="font-size:10.5px;">open</text><line x1="481.9" y1="43.4" x2="481.9" y2="286.6" stroke="var(--accent2)" stroke-width="1.0" stroke-dasharray="3 3" stroke-linecap="round"/><text x="481.9" y="302.6" text-anchor="middle" fill="var(--muted)" style="font-size:10.5px;">1250</text><text x="481.9" y="37.4" text-anchor="middle" fill="var(--accent2)" style="font-size:10.5px;">short</text><line x1="566.2" y1="43.4" x2="566.2" y2="286.6" stroke="var(--hi)" stroke-width="1.0" stroke-dasharray="3 3" stroke-linecap="round"/><text x="566.2" y="302.6" text-anchor="middle" fill="var(--muted)" style="font-size:10.5px;">1500</text><text x="566.2" y="37.4" text-anchor="middle" fill="var(--hi)" style="font-size:10.5px;">open</text><line x1="60.0" y1="165.0" x2="606.0" y2="165.0" stroke="currentColor" stroke-width="1.3" marker-end="url(#ah)" stroke-linecap="round"/><text x="610.0" y="169.0" text-anchor="start" fill="currentColor" style="font-size:12px;">f (MHz)</text><line x1="60.0" y1="286.6" x2="60.0" y2="29.4" stroke="currentColor" stroke-width="1.3" marker-end="url(#ah)" stroke-linecap="round"/><text x="54.0" y="23.4" text-anchor="end" fill="currentColor" style="font-size:12px;">X / Z₀</text><line x1="57.0" y1="241.0" x2="63.0" y2="241.0" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><text x="54.0" y="245.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;">−2</text><line x1="57.0" y1="203.0" x2="63.0" y2="203.0" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><text x="54.0" y="207.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;">−1</text><line x1="57.0" y1="127.0" x2="63.0" y2="127.0" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><text x="54.0" y="131.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;">+1</text><line x1="57.0" y1="89.0" x2="63.0" y2="89.0" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><text x="54.0" y="93.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;">+2</text><path d="M76.3,286.4 L76.6,283.8 L77.0,281.3 L77.3,278.9 L77.6,276.5 L78.0,274.3 L78.3,272.1 L78.7,270.0 L79.0,268.0 L79.3,266.0 L79.7,264.1 L80.0,262.3 L80.3,260.5 L80.7,258.8 L81.0,257.1 L81.4,255.5 L81.7,253.9 L82.0,252.4 L82.4,250.9 L82.7,249.5 L83.0,248.1 L83.4,246.7 L83.7,245.4 L84.1,244.1 L84.4,242.9 L84.7,241.6 L85.1,240.4 L85.4,239.3 L85.7,238.1 L86.1,237.0 L86.4,235.9 L86.8,234.9 L87.1,233.8 L87.4,232.8 L87.8,231.8 L88.1,230.9 L88.4,229.9 L88.8,229.0 L89.1,228.1 L89.5,227.2 L89.8,226.3 L90.1,225.5 L90.5,224.7 L90.8,223.8 L91.1,223.0 L91.5,222.2 L91.8,221.5 L92.2,220.7 L92.5,220.0 L92.8,219.2 L93.2,218.5 L93.5,217.8 L93.8,217.1 L94.2,216.4 L94.5,215.8 L94.9,215.1 L95.2,214.5 L95.5,213.8 L95.9,213.2 L96.2,212.6 L96.5,212.0 L96.9,211.4 L97.2,210.8 L97.6,210.2 L97.9,209.6 L98.2,209.1 L98.6,208.5 L98.9,208.0 L99.2,207.4 L99.6,206.9 L99.9,206.4 L100.3,205.8 L100.6,205.3 L100.9,204.8 L101.3,204.3 L101.6,203.8 L101.9,203.3 L102.3,202.9 L102.6,202.4 L103.0,201.9 L103.3,201.5 L103.6,201.0 L104.0,200.6 L104.3,200.1 L104.6,199.7 L105.0,199.2 L105.3,198.8 L105.7,198.4 L106.0,198.0 L106.3,197.5 L106.7,197.1 L107.0,196.7 L107.3,196.3 L107.7,195.9 L108.0,195.5 L108.4,195.1 L108.7,194.7 L109.0,194.4 L109.4,194.0 L109.7,193.6 L110.0,193.2 L110.4,192.9 L110.7,192.5 L111.1,192.1 L111.4,191.8 L111.7,191.4 L112.1,191.1 L112.4,190.7 L112.7,190.4 L113.1,190.0 L113.4,189.7 L113.8,189.4 L114.1,189.0 L114.4,188.7 L114.8,188.4 L115.1,188.0 L115.4,187.7 L115.8,187.4 L116.1,187.1 L116.5,186.7 L116.8,186.4 L117.1,186.1 L117.5,185.8 L117.8,185.5 L118.1,185.2 L118.5,184.9 L118.8,184.6 L119.2,184.3 L119.5,184.0 L119.8,183.7 L120.2,183.4 L120.5,183.1 L120.8,182.8 L121.2,182.5 L121.5,182.2 L121.9,181.9 L122.2,181.6 L122.5,181.4 L122.9,181.1 L123.2,180.8 L123.6,180.5 L123.9,180.2 L124.2,180.0 L124.6,179.7 L124.9,179.4 L125.2,179.1 L125.6,178.9 L125.9,178.6 L126.3,178.3 L126.6,178.1 L126.9,177.8 L127.3,177.5 L127.6,177.3 L127.9,177.0 L128.3,176.7 L128.6,176.5 L129.0,176.2 L129.3,176.0 L129.6,175.7 L130.0,175.4 L130.3,175.2 L130.6,174.9 L131.0,174.7 L131.3,174.4 L131.7,174.2 L132.0,173.9 L132.3,173.7 L132.7,173.4 L133.0,173.2 L133.3,172.9 L133.7,172.7 L134.0,172.4 L134.4,172.2 L134.7,171.9 L135.0,171.7 L135.4,171.4 L135.7,171.2 L136.0,170.9 L136.4,170.7 L136.7,170.5 L137.1,170.2 L137.4,170.0 L137.7,169.7 L138.1,169.5 L138.4,169.2 L138.7,169.0 L139.1,168.8 L139.4,168.5 L139.8,168.3 L140.1,168.0 L140.4,167.8 L140.8,167.6 L141.1,167.3 L141.4,167.1 L141.8,166.8 L142.1,166.6 L142.5,166.4 L142.8,166.1 L143.1,165.9 L143.5,165.6 L143.8,165.4 L144.1,165.2 L144.5,164.9 L144.8,164.7 L145.2,164.4 L145.5,164.2 L145.8,164.0 L146.2,163.7 L146.5,163.5 L146.8,163.3 L147.2,163.0 L147.5,162.8 L147.9,162.5 L148.2,162.3 L148.5,162.1 L148.9,161.8 L149.2,161.6 L149.5,161.3 L149.9,161.1 L150.2,160.8 L150.6,160.6 L150.9,160.4 L151.2,160.1 L151.6,159.9 L151.9,159.6 L152.2,159.4 L152.6,159.1 L152.9,158.9 L153.3,158.7 L153.6,158.4 L153.9,158.2 L154.3,157.9 L154.6,157.7 L154.9,157.4 L155.3,157.2 L155.6,156.9 L156.0,156.7 L156.3,156.4 L156.6,156.2 L157.0,155.9 L157.3,155.7 L157.6,155.4 L158.0,155.2 L158.3,154.9 L158.7,154.6 L159.0,154.4 L159.3,154.1 L159.7,153.9 L160.0,153.6 L160.3,153.4 L160.7,153.1 L161.0,152.8 L161.4,152.6 L161.7,152.3 L162.0,152.0 L162.4,151.8 L162.7,151.5 L163.0,151.2 L163.4,151.0 L163.7,150.7 L164.1,150.4 L164.4,150.1 L164.7,149.9 L165.1,149.6 L165.4,149.3 L165.7,149.0 L166.1,148.7 L166.4,148.5 L166.8,148.2 L167.1,147.9 L167.4,147.6 L167.8,147.3 L168.1,147.0 L168.4,146.7 L168.8,146.4 L169.1,146.1 L169.5,145.8 L169.8,145.5 L170.1,145.2 L170.5,144.9 L170.8,144.6 L171.1,144.3 L171.5,144.0 L171.8,143.7 L172.2,143.4 L172.5,143.1 L172.8,142.7 L173.2,142.4 L173.5,142.1 L173.9,141.8 L174.2,141.4 L174.5,141.1 L174.9,140.8 L175.2,140.4 L175.5,140.1 L175.9,139.8 L176.2,139.4 L176.6,139.1 L176.9,138.7 L177.2,138.4 L177.6,138.0 L177.9,137.6 L178.2,137.3 L178.6,136.9 L178.9,136.5 L179.3,136.2 L179.6,135.8 L179.9,135.4 L180.3,135.0 L180.6,134.6 L180.9,134.2 L181.3,133.8 L181.6,133.4 L182.0,133.0 L182.3,132.6 L182.6,132.2 L183.0,131.8 L183.3,131.4 L183.6,130.9 L184.0,130.5 L184.3,130.1 L184.7,129.6 L185.0,129.2 L185.3,128.7 L185.7,128.2 L186.0,127.8 L186.3,127.3 L186.7,126.8 L187.0,126.4 L187.4,125.9 L187.7,125.4 L188.0,124.9 L188.4,124.4 L188.7,123.8 L189.0,123.3 L189.4,122.8 L189.7,122.3 L190.1,121.7 L190.4,121.2 L190.7,120.6 L191.1,120.0 L191.4,119.4 L191.7,118.9 L192.1,118.3 L192.4,117.7 L192.8,117.0 L193.1,116.4 L193.4,115.8 L193.8,115.1 L194.1,114.5 L194.4,113.8 L194.8,113.1 L195.1,112.5 L195.5,111.8 L195.8,111.0 L196.1,110.3 L196.5,109.6 L196.8,108.8 L197.1,108.1 L197.5,107.3 L197.8,106.5 L198.2,105.7 L198.5,104.8 L198.8,104.0 L199.2,103.1 L199.5,102.2 L199.8,101.3 L200.2,100.4 L200.5,99.5 L200.9,98.5 L201.2,97.5 L201.5,96.5 L201.9,95.5 L202.2,94.5 L202.5,93.4 L202.9,92.3 L203.2,91.2 L203.6,90.0 L203.9,88.8 L204.2,87.6 L204.6,86.4 L204.9,85.1 L205.2,83.8 L205.6,82.4 L205.9,81.0 L206.3,79.6 L206.6,78.1 L206.9,76.6 L207.3,75.1 L207.6,73.5 L207.9,71.8 L208.3,70.1 L208.6,68.4 L209.0,66.6 L209.3,64.7 L209.6,62.8 L210.0,60.8 L210.3,58.7 L210.6,56.5 L211.0,54.3 L211.3,52.0 L211.7,49.6 L212.0,47.1 L212.3,44.5 L212.5,43.6" fill="none" stroke="var(--accent)" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><path d="M245.0,286.4 L245.4,283.8 L245.7,281.3 L246.1,278.9 L246.4,276.5 L246.7,274.3 L247.1,272.1 L247.4,270.0 L247.7,268.0 L248.1,266.0 L248.4,264.1 L248.8,262.3 L249.1,260.5 L249.4,258.8 L249.8,257.1 L250.1,255.5 L250.4,253.9 L250.8,252.4 L251.1,250.9 L251.5,249.5 L251.8,248.1 L252.1,246.7 L252.5,245.4 L252.8,244.1 L253.1,242.9 L253.5,241.6 L253.8,240.4 L254.2,239.3 L254.5,238.1 L254.8,237.0 L255.2,235.9 L255.5,234.9 L255.8,233.8 L256.2,232.8 L256.5,231.8 L256.9,230.9 L257.2,229.9 L257.5,229.0 L257.9,228.1 L258.2,227.2 L258.5,226.3 L258.9,225.5 L259.2,224.7 L259.6,223.8 L259.9,223.0 L260.2,222.2 L260.6,221.5 L260.9,220.7 L261.2,220.0 L261.6,219.2 L261.9,218.5 L262.3,217.8 L262.6,217.1 L262.9,216.4 L263.3,215.8 L263.6,215.1 L263.9,214.5 L264.3,213.8 L264.6,213.2 L265.0,212.6 L265.3,212.0 L265.6,211.4 L266.0,210.8 L266.3,210.2 L266.6,209.6 L267.0,209.1 L267.3,208.5 L267.7,208.0 L268.0,207.4 L268.3,206.9 L268.7,206.4 L269.0,205.8 L269.3,205.3 L269.7,204.8 L270.0,204.3 L270.4,203.8 L270.7,203.3 L271.0,202.9 L271.4,202.4 L271.7,201.9 L272.0,201.5 L272.4,201.0 L272.7,200.6 L273.1,200.1 L273.4,199.7 L273.7,199.2 L274.1,198.8 L274.4,198.4 L274.7,198.0 L275.1,197.5 L275.4,197.1 L275.8,196.7 L276.1,196.3 L276.4,195.9 L276.8,195.5 L277.1,195.1 L277.4,194.7 L277.8,194.4 L278.1,194.0 L278.5,193.6 L278.8,193.2 L279.1,192.9 L279.5,192.5 L279.8,192.1 L280.1,191.8 L280.5,191.4 L280.8,191.1 L281.2,190.7 L281.5,190.4 L281.8,190.0 L282.2,189.7 L282.5,189.4 L282.8,189.0 L283.2,188.7 L283.5,188.4 L283.9,188.0 L284.2,187.7 L284.5,187.4 L284.9,187.1 L285.2,186.7 L285.5,186.4 L285.9,186.1 L286.2,185.8 L286.6,185.5 L286.9,185.2 L287.2,184.9 L287.6,184.6 L287.9,184.3 L288.2,184.0 L288.6,183.7 L288.9,183.4 L289.3,183.1 L289.6,182.8 L289.9,182.5 L290.3,182.2 L290.6,181.9 L290.9,181.6 L291.3,181.4 L291.6,181.1 L292.0,180.8 L292.3,180.5 L292.6,180.2 L293.0,180.0 L293.3,179.7 L293.7,179.4 L294.0,179.1 L294.3,178.9 L294.7,178.6 L295.0,178.3 L295.3,178.1 L295.7,177.8 L296.0,177.5 L296.4,177.3 L296.7,177.0 L297.0,176.7 L297.4,176.5 L297.7,176.2 L298.0,176.0 L298.4,175.7 L298.7,175.4 L299.1,175.2 L299.4,174.9 L299.7,174.7 L300.1,174.4 L300.4,174.2 L300.7,173.9 L301.1,173.7 L301.4,173.4 L301.8,173.2 L302.1,172.9 L302.4,172.7 L302.8,172.4 L303.1,172.2 L303.4,171.9 L303.8,171.7 L304.1,171.4 L304.5,171.2 L304.8,170.9 L305.1,170.7 L305.5,170.5 L305.8,170.2 L306.1,170.0 L306.5,169.7 L306.8,169.5 L307.2,169.2 L307.5,169.0 L307.8,168.8 L308.2,168.5 L308.5,168.3 L308.8,168.0 L309.2,167.8 L309.5,167.6 L309.9,167.3 L310.2,167.1 L310.5,166.8 L310.9,166.6 L311.2,166.4 L311.5,166.1 L311.9,165.9 L312.2,165.6 L312.6,165.4 L312.9,165.2 L313.2,164.9 L313.6,164.7 L313.9,164.4 L314.2,164.2 L314.6,164.0 L314.9,163.7 L315.3,163.5 L315.6,163.3 L315.9,163.0 L316.3,162.8 L316.6,162.5 L316.9,162.3 L317.3,162.1 L317.6,161.8 L318.0,161.6 L318.3,161.3 L318.6,161.1 L319.0,160.8 L319.3,160.6 L319.6,160.4 L320.0,160.1 L320.3,159.9 L320.7,159.6 L321.0,159.4 L321.3,159.1 L321.7,158.9 L322.0,158.7 L322.3,158.4 L322.7,158.2 L323.0,157.9 L323.4,157.7 L323.7,157.4 L324.0,157.2 L324.4,156.9 L324.7,156.7 L325.0,156.4 L325.4,156.2 L325.7,155.9 L326.1,155.7 L326.4,155.4 L326.7,155.2 L327.1,154.9 L327.4,154.6 L327.7,154.4 L328.1,154.1 L328.4,153.9 L328.8,153.6 L329.1,153.4 L329.4,153.1 L329.8,152.8 L330.1,152.6 L330.4,152.3 L330.8,152.0 L331.1,151.8 L331.5,151.5 L331.8,151.2 L332.1,151.0 L332.5,150.7 L332.8,150.4 L333.1,150.1 L333.5,149.9 L333.8,149.6 L334.2,149.3 L334.5,149.0 L334.8,148.7 L335.2,148.5 L335.5,148.2 L335.8,147.9 L336.2,147.6 L336.5,147.3 L336.9,147.0 L337.2,146.7 L337.5,146.4 L337.9,146.1 L338.2,145.8 L338.5,145.5 L338.9,145.2 L339.2,144.9 L339.6,144.6 L339.9,144.3 L340.2,144.0 L340.6,143.7 L340.9,143.4 L341.2,143.1 L341.6,142.7 L341.9,142.4 L342.3,142.1 L342.6,141.8 L342.9,141.4 L343.3,141.1 L343.6,140.8 L344.0,140.4 L344.3,140.1 L344.6,139.8 L345.0,139.4 L345.3,139.1 L345.6,138.7 L346.0,138.4 L346.3,138.0 L346.7,137.6 L347.0,137.3 L347.3,136.9 L347.7,136.5 L348.0,136.2 L348.3,135.8 L348.7,135.4 L349.0,135.0 L349.4,134.6 L349.7,134.2 L350.0,133.8 L350.4,133.4 L350.7,133.0 L351.0,132.6 L351.4,132.2 L351.7,131.8 L352.1,131.4 L352.4,130.9 L352.7,130.5 L353.1,130.1 L353.4,129.6 L353.7,129.2 L354.1,128.7 L354.4,128.2 L354.8,127.8 L355.1,127.3 L355.4,126.8 L355.8,126.4 L356.1,125.9 L356.4,125.4 L356.8,124.9 L357.1,124.4 L357.5,123.8 L357.8,123.3 L358.1,122.8 L358.5,122.3 L358.8,121.7 L359.1,121.2 L359.5,120.6 L359.8,120.0 L360.2,119.4 L360.5,118.9 L360.8,118.3 L361.2,117.7 L361.5,117.0 L361.8,116.4 L362.2,115.8 L362.5,115.1 L362.9,114.5 L363.2,113.8 L363.5,113.1 L363.9,112.5 L364.2,111.8 L364.5,111.0 L364.9,110.3 L365.2,109.6 L365.6,108.8 L365.9,108.1 L366.2,107.3 L366.6,106.5 L366.9,105.7 L367.2,104.8 L367.6,104.0 L367.9,103.1 L368.3,102.2 L368.6,101.3 L368.9,100.4 L369.3,99.5 L369.6,98.5 L369.9,97.5 L370.3,96.5 L370.6,95.5 L371.0,94.5 L371.3,93.4 L371.6,92.3 L372.0,91.2 L372.3,90.0 L372.6,88.8 L373.0,87.6 L373.3,86.4 L373.7,85.1 L374.0,83.8 L374.3,82.4 L374.7,81.0 L375.0,79.6 L375.3,78.1 L375.7,76.6 L376.0,75.1 L376.4,73.5 L376.7,71.8 L377.0,70.1 L377.4,68.4 L377.7,66.6 L378.0,64.7 L378.4,62.8 L378.7,60.8 L379.1,58.7 L379.4,56.5 L379.7,54.3 L380.1,52.0 L380.4,49.6 L380.7,47.1 L381.1,44.5 L381.2,43.6" fill="none" stroke="var(--accent)" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><path d="M413.8,286.4 L414.1,283.8 L414.5,281.3 L414.8,278.9 L415.1,276.5 L415.5,274.3 L415.8,272.1 L416.2,270.0 L416.5,268.0 L416.8,266.0 L417.2,264.1 L417.5,262.3 L417.8,260.5 L418.2,258.8 L418.5,257.1 L418.9,255.5 L419.2,253.9 L419.5,252.4 L419.9,250.9 L420.2,249.5 L420.5,248.1 L420.9,246.7 L421.2,245.4 L421.6,244.1 L421.9,242.9 L422.2,241.6 L422.6,240.4 L422.9,239.3 L423.2,238.1 L423.6,237.0 L423.9,235.9 L424.3,234.9 L424.6,233.8 L424.9,232.8 L425.3,231.8 L425.6,230.9 L425.9,229.9 L426.3,229.0 L426.6,228.1 L427.0,227.2 L427.3,226.3 L427.6,225.5 L428.0,224.7 L428.3,223.8 L428.6,223.0 L429.0,222.2 L429.3,221.5 L429.7,220.7 L430.0,220.0 L430.3,219.2 L430.7,218.5 L431.0,217.8 L431.3,217.1 L431.7,216.4 L432.0,215.8 L432.4,215.1 L432.7,214.5 L433.0,213.8 L433.4,213.2 L433.7,212.6 L434.0,212.0 L434.4,211.4 L434.7,210.8 L435.1,210.2 L435.4,209.6 L435.7,209.1 L436.1,208.5 L436.4,208.0 L436.7,207.4 L437.1,206.9 L437.4,206.4 L437.8,205.8 L438.1,205.3 L438.4,204.8 L438.8,204.3 L439.1,203.8 L439.4,203.3 L439.8,202.9 L440.1,202.4 L440.5,201.9 L440.8,201.5 L441.1,201.0 L441.5,200.6 L441.8,200.1 L442.1,199.7 L442.5,199.2 L442.8,198.8 L443.2,198.4 L443.5,198.0 L443.8,197.5 L444.2,197.1 L444.5,196.7 L444.8,196.3 L445.2,195.9 L445.5,195.5 L445.9,195.1 L446.2,194.7 L446.5,194.4 L446.9,194.0 L447.2,193.6 L447.5,193.2 L447.9,192.9 L448.2,192.5 L448.6,192.1 L448.9,191.8 L449.2,191.4 L449.6,191.1 L449.9,190.7 L450.2,190.4 L450.6,190.0 L450.9,189.7 L451.3,189.4 L451.6,189.0 L451.9,188.7 L452.3,188.4 L452.6,188.0 L452.9,187.7 L453.3,187.4 L453.6,187.1 L454.0,186.7 L454.3,186.4 L454.6,186.1 L455.0,185.8 L455.3,185.5 L455.6,185.2 L456.0,184.9 L456.3,184.6 L456.7,184.3 L457.0,184.0 L457.3,183.7 L457.7,183.4 L458.0,183.1 L458.3,182.8 L458.7,182.5 L459.0,182.2 L459.4,181.9 L459.7,181.6 L460.0,181.4 L460.4,181.1 L460.7,180.8 L461.1,180.5 L461.4,180.2 L461.7,180.0 L462.1,179.7 L462.4,179.4 L462.7,179.1 L463.1,178.9 L463.4,178.6 L463.8,178.3 L464.1,178.1 L464.4,177.8 L464.8,177.5 L465.1,177.3 L465.4,177.0 L465.8,176.7 L466.1,176.5 L466.5,176.2 L466.8,176.0 L467.1,175.7 L467.5,175.4 L467.8,175.2 L468.1,174.9 L468.5,174.7 L468.8,174.4 L469.2,174.2 L469.5,173.9 L469.8,173.7 L470.2,173.4 L470.5,173.2 L470.8,172.9 L471.2,172.7 L471.5,172.4 L471.9,172.2 L472.2,171.9 L472.5,171.7 L472.9,171.4 L473.2,171.2 L473.5,170.9 L473.9,170.7 L474.2,170.5 L474.6,170.2 L474.9,170.0 L475.2,169.7 L475.6,169.5 L475.9,169.2 L476.2,169.0 L476.6,168.8 L476.9,168.5 L477.3,168.3 L477.6,168.0 L477.9,167.8 L478.3,167.6 L478.6,167.3 L478.9,167.1 L479.3,166.8 L479.6,166.6 L480.0,166.4 L480.3,166.1 L480.6,165.9 L481.0,165.6 L481.3,165.4 L481.6,165.2 L482.0,164.9 L482.3,164.7 L482.7,164.4 L483.0,164.2 L483.3,164.0 L483.7,163.7 L484.0,163.5 L484.3,163.3 L484.7,163.0 L485.0,162.8 L485.4,162.5 L485.7,162.3 L486.0,162.1 L486.4,161.8 L486.7,161.6 L487.0,161.3 L487.4,161.1 L487.7,160.8 L488.1,160.6 L488.4,160.4 L488.7,160.1 L489.1,159.9 L489.4,159.6 L489.7,159.4 L490.1,159.1 L490.4,158.9 L490.8,158.7 L491.1,158.4 L491.4,158.2 L491.8,157.9 L492.1,157.7 L492.4,157.4 L492.8,157.2 L493.1,156.9 L493.5,156.7 L493.8,156.4 L494.1,156.2 L494.5,155.9 L494.8,155.7 L495.1,155.4 L495.5,155.2 L495.8,154.9 L496.2,154.6 L496.5,154.4 L496.8,154.1 L497.2,153.9 L497.5,153.6 L497.8,153.4 L498.2,153.1 L498.5,152.8 L498.9,152.6 L499.2,152.3 L499.5,152.0 L499.9,151.8 L500.2,151.5 L500.5,151.2 L500.9,151.0 L501.2,150.7 L501.6,150.4 L501.9,150.1 L502.2,149.9 L502.6,149.6 L502.9,149.3 L503.2,149.0 L503.6,148.7 L503.9,148.5 L504.3,148.2 L504.6,147.9 L504.9,147.6 L505.3,147.3 L505.6,147.0 L505.9,146.7 L506.3,146.4 L506.6,146.1 L507.0,145.8 L507.3,145.5 L507.6,145.2 L508.0,144.9 L508.3,144.6 L508.6,144.3 L509.0,144.0 L509.3,143.7 L509.7,143.4 L510.0,143.1 L510.3,142.7 L510.7,142.4 L511.0,142.1 L511.4,141.8 L511.7,141.4 L512.0,141.1 L512.4,140.8 L512.7,140.4 L513.0,140.1 L513.4,139.8 L513.7,139.4 L514.1,139.1 L514.4,138.7 L514.7,138.4 L515.1,138.0 L515.4,137.6 L515.7,137.3 L516.1,136.9 L516.4,136.5 L516.8,136.2 L517.1,135.8 L517.4,135.4 L517.8,135.0 L518.1,134.6 L518.4,134.2 L518.8,133.8 L519.1,133.4 L519.5,133.0 L519.8,132.6 L520.1,132.2 L520.5,131.8 L520.8,131.4 L521.1,130.9 L521.5,130.5 L521.8,130.1 L522.2,129.6 L522.5,129.2 L522.8,128.7 L523.2,128.2 L523.5,127.8 L523.8,127.3 L524.2,126.8 L524.5,126.4 L524.9,125.9 L525.2,125.4 L525.5,124.9 L525.9,124.4 L526.2,123.8 L526.5,123.3 L526.9,122.8 L527.2,122.3 L527.6,121.7 L527.9,121.2 L528.2,120.6 L528.6,120.0 L528.9,119.4 L529.2,118.9 L529.6,118.3 L529.9,117.7 L530.3,117.0 L530.6,116.4 L530.9,115.8 L531.3,115.1 L531.6,114.5 L531.9,113.8 L532.3,113.1 L532.6,112.5 L533.0,111.8 L533.3,111.0 L533.6,110.3 L534.0,109.6 L534.3,108.8 L534.6,108.1 L535.0,107.3 L535.3,106.5 L535.7,105.7 L536.0,104.8 L536.3,104.0 L536.7,103.1 L537.0,102.2 L537.3,101.3 L537.7,100.4 L538.0,99.5 L538.4,98.5 L538.7,97.5 L539.0,96.5 L539.4,95.5 L539.7,94.5 L540.0,93.4 L540.4,92.3 L540.7,91.2 L541.1,90.0 L541.4,88.8 L541.7,87.6 L542.1,86.4 L542.4,85.1 L542.7,83.8 L543.1,82.4 L543.4,81.0 L543.8,79.6 L544.1,78.1 L544.4,76.6 L544.8,75.1 L545.1,73.5 L545.4,71.8 L545.8,70.1 L546.1,68.4 L546.5,66.6 L546.8,64.7 L547.1,62.8 L547.5,60.8 L547.8,58.7 L548.1,56.5 L548.5,54.3 L548.8,52.0 L549.2,49.6 L549.5,47.1 L549.8,44.5 L550.0,43.6" fill="none" stroke="var(--accent)" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><path d="M582.5,286.6 L582.6,286.0 L582.7,285.5 L582.7,285.0 L582.8,284.5 L582.9,284.0 L582.9,283.4 L583.0,282.9 L583.1,282.4 L583.1,281.9 L583.2,281.4 L583.3,280.9 L583.3,280.4 L583.4,280.0 L583.5,279.5 L583.5,279.0 L583.6,278.5 L583.7,278.0 L583.7,277.6 L583.8,277.1 L583.9,276.6 L583.9,276.2 L584.0,275.7 L584.1,275.3 L584.1,274.8 L584.2,274.4 L584.3,273.9 L584.3,273.5 L584.4,273.1 L584.5,272.6 L584.5,272.2 L584.6,271.8 L584.7,271.4 L584.7,270.9 L584.8,270.5 L584.9,270.1 L585.0,269.7 L585.0,269.3 L585.1,268.9 L585.2,268.5 L585.2,268.1 L585.3,267.7 L585.4,267.3 L585.4,266.9 L585.5,266.5 L585.6,266.1 L585.6,265.7 L585.7,265.3 L585.8,265.0 L585.8,264.6 L585.9,264.2 L586.0,263.8 L586.0,263.5 L586.1,263.1 L586.2,262.7 L586.2,262.4 L586.3,262.0 L586.4,261.7 L586.4,261.3 L586.5,261.0 L586.6,260.6 L586.6,260.3 L586.7,259.9 L586.8,259.6 L586.8,259.2 L586.9,258.9 L587.0,258.5 L587.0,258.2 L587.1,257.9 L587.2,257.5 L587.2,257.2 L587.3,256.9 L587.4,256.6 L587.5,256.2 L587.5,255.9 L587.6,255.6 L587.7,255.3 L587.7,255.0 L587.8,254.6 L587.9,254.3 L587.9,254.0 L588.0,253.7 L588.1,253.4 L588.1,253.1 L588.2,252.8 L588.3,252.5 L588.3,252.2 L588.4,251.9 L588.5,251.6 L588.5,251.3 L588.6,251.0 L588.7,250.7 L588.7,250.4 L588.8,250.1 L588.9,249.8 L588.9,249.6 L589.0,249.3 L589.1,249.0 L589.1,248.7 L589.2,248.4 L589.3,248.2 L589.3,247.9 L589.4,247.6 L589.5,247.3 L589.5,247.1 L589.6,246.8 L589.7,246.5 L589.7,246.3 L589.8,246.0 L589.9,245.7 L589.9,245.5 L590.0,245.2 L590.1,244.9 L590.2,244.7 L590.2,244.4 L590.3,244.2 L590.4,243.9 L590.4,243.7 L590.5,243.4 L590.6,243.2 L590.6,242.9 L590.7,242.7 L590.8,242.4 L590.8,242.2 L590.9,241.9 L591.0,241.7 L591.0,241.4 L591.1,241.2 L591.2,241.0 L591.2,240.7 L591.3,240.5 L591.4,240.3 L591.4,240.0 L591.5,239.8 L591.6,239.6 L591.6,239.3 L591.7,239.1 L591.8,238.9 L591.8,238.6 L591.9,238.4 L592.0,238.2 L592.0,238.0 L592.1,237.7 L592.2,237.5 L592.2,237.3 L592.3,237.1 L592.4,236.9 L592.4,236.6 L592.5,236.4 L592.6,236.2 L592.6,236.0 L592.7,235.8 L592.8,235.6 L592.9,235.4 L592.9,235.1 L593.0,234.9 L593.1,234.7 L593.1,234.5 L593.2,234.3 L593.3,234.1 L593.3,233.9 L593.4,233.7 L593.5,233.5 L593.5,233.3 L593.6,233.1 L593.7,232.9 L593.7,232.7 L593.8,232.5 L593.9,232.3 L593.9,232.1 L594.0,231.9 L594.1,231.7 L594.1,231.5 L594.2,231.3 L594.3,231.1 L594.3,230.9 L594.4,230.7 L594.5,230.5 L594.5,230.4 L594.6,230.2 L594.7,230.0 L594.7,229.8 L594.8,229.6 L594.9,229.4 L594.9,229.2 L595.0,229.1 L595.1,228.9 L595.1,228.7 L595.2,228.5 L595.3,228.3 L595.3,228.1 L595.4,228.0 L595.5,227.8 L595.6,227.6 L595.6,227.4 L595.7,227.3 L595.8,227.1 L595.8,226.9 L595.9,226.7 L596.0,226.6 L596.0,226.4 L596.1,226.2 L596.2,226.0 L596.2,225.9 L596.3,225.7 L596.4,225.5 L596.4,225.4 L596.5,225.2 L596.6,225.0 L596.6,224.9 L596.7,224.7 L596.8,224.5 L596.8,224.4 L596.9,224.2 L597.0,224.0 L597.0,223.9 L597.1,223.7 L597.2,223.6 L597.2,223.4 L597.3,223.2 L597.4,223.1 L597.4,222.9 L597.5,222.8 L597.6,222.6 L597.6,222.4 L597.7,222.3 L597.8,222.1 L597.8,222.0 L597.9,221.8 L598.0,221.7 L598.1,221.5 L598.1,221.4 L598.2,221.2 L598.3,221.0 L598.3,220.9 L598.4,220.7 L598.5,220.6 L598.5,220.4 L598.6,220.3 L598.7,220.1 L598.7,220.0 L598.8,219.9 L598.9,219.7 L598.9,219.6 L599.0,219.4 L599.1,219.3 L599.1,219.1 L599.2,219.0 L599.3,218.8 L599.3,218.7 L599.4,218.5 L599.5,218.4 L599.5,218.3 L599.6,218.1 L599.7,218.0 L599.7,217.8 L599.8,217.7 L599.9,217.6 L599.9,217.4 L600.0,217.3" fill="none" stroke="var(--accent)" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><circle cx="102.2" cy="203.0" r="4.6" fill="var(--hi)" stroke="none" stroke-width="1.5"/><text x="110.2" y="219.0" text-anchor="start" fill="var(--hi)" style="font-size:11.5px;">125 MHz: X = −50 Ω</text><text x="108.2" y="73.8" text-anchor="start" fill="var(--muted)" style="font-size:10.5px;">capacitive</text><text x="186.6" y="73.8" text-anchor="middle" fill="var(--muted)" style="font-size:10.5px;">inductive</text></svg><figcaption>Input reactance of the open stub against frequency (computed, X = −Z<sub>0</sub> cot βℓ with βℓ = 90° · f/250 MHz). It is capacitive below f<sub>0</sub> = 250 MHz, a short circuit (X = 0) at the odd multiples of f<sub>0</sub>, and an open circuit (X infinite) at the even multiples, where it blocks the series loop of part (f). The dot is the operating point of parts (a)–(d).</figcaption></figure>

**Open circuit at $500\ \mathrm{MHz}$; short circuit at $250\ \mathrm{MHz}$.**

### (f) Where the loop current is zero

The loop is the source, $R$ and the stub's input in series. One current flows through all three:

$$
\tilde I = \frac{\tilde V_0}{R + jX(f)} .
$$

It is zero only where $X$ is infinite, that is where the stub's input is an open circuit. The listed frequencies are the multiples $mf_0$, $m = 1,\ldots,6$, and at $mf_0$ the stub is $m$ quarter waves long:

- $250\ \mathrm{MHz}$ ($\lambda/4$): a short, current $V_0/R$. **Not zero.**
- $500\ \mathrm{MHz}$ ($\lambda/2$): an open. **Zero.**
- $750\ \mathrm{MHz}$ ($3\lambda/4$): a short. **Not zero.**
- $1000\ \mathrm{MHz}$ ($\lambda$): an open. **Zero.**
- $1250\ \mathrm{MHz}$ ($5\lambda/4$): a short. **Not zero.**
- $1500\ \mathrm{MHz}$ ($3\lambda/2$): an open. **Zero.**

For an open stub the current stops at the **even** multiples of $f_0$. (For a shorted stub it would be the odd ones.)

**Select $500$, $1000$ and $1500\ \mathrm{MHz}$.**

### (g) The loop current at 125 MHz, and its largest value

At $125\ \mathrm{MHz}$ the stub is $-j50\ \Omega$, in series with $25\ \Omega$:

$$
\lvert\tilde I\rvert = \frac{V_0}{\lvert R + jX\rvert} = \frac{1\ \mathrm{V}}{\lvert25 - j50\rvert\ \Omega} = \frac{1\ \mathrm{V}}{55.90\ \Omega} = 17.89\ \mathrm{mA}.
$$

The current is largest when the stub adds nothing to the loop, $X = 0$. That happens at $250, 750, 1250\ \mathrm{MHz}, \ldots$, where only $R$ is left:

$$
\lvert\tilde I\rvert_{\max} = \frac{V_0}{R} = \frac{1\ \mathrm{V}}{25\ \Omega} = 40.0\ \mathrm{mA}.
$$

**$17.89\ \mathrm{mA}$ at 125 MHz; largest $40.0\ \mathrm{mA}$.**

### (h) The resonator with both ends open

A source-free standing wave can exist on the line only if it meets both end conditions: $\tilde I = 0$ at each open end ([[4-transmission-lines/31-periodic-oscillations-in-lossless-tl-circuits#5-the-three-resonance-conditions-slides-11-13-14|Lecture 31 §5]]). Current nulls are half a wavelength apart, so two open ends need a whole number of half wavelengths on the line:

$$
\ell = n\,\frac{\lambda}{2} \quad\Rightarrow\quad f_n = n\,\frac{v}{2\ell} = n\times\frac{2\times10^8}{2\times0.2}\ \mathrm{Hz} = n\times500\ \mathrm{MHz},\qquad n = 1, 2, \ldots
$$

The two lowest are $500$ and $1000\ \mathrm{MHz}$. They are the frequencies of part (f) where the open stub's input looks open: with an open far end, the near end can be open too, and nothing needs to drive the wave.

**$500\ \mathrm{MHz}$ and $1000\ \mathrm{MHz}$.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $\lambda$ | $160\ \mathrm{cm}$ |
| (a) | $\beta\ell$ | $45^\circ$ |
| (b) | $X$ | $-50\ \Omega$ |
| (c) | behaves as | a capacitor |
| (d) | $C$ | $25.46\ \mathrm{pF}$ |
| (e) | first open circuit | $500\ \mathrm{MHz}$ |
| (e) | first short circuit | $250\ \mathrm{MHz}$ |
| (f) | zero current at | $500$, $1000$, $1500\ \mathrm{MHz}$ |
| (g) | $\lvert\tilde I\rvert$ at 125 MHz | $17.89\ \mathrm{mA}$ |
| (g) | largest $\lvert\tilde I\rvert$ | $40.0\ \mathrm{mA}$ |
| (h) | lowest resonance | $500\ \mathrm{MHz}$ |
| (h) | next resonance | $1000\ \mathrm{MHz}$ |

## Traps

> [!trap] What this question is built to catch
> - **Using the wrong stub formula.** Open: $-jZ_0\cot\beta\ell$. Shorted: $jZ_0\tan\beta\ell$. Swapping them flips the sign of $X$ and the answer to (c).
> - **Using $c$ instead of $v$.** The wavelength on the stub is $v/f$; here $v = 2\times10^8\ \mathrm{m/s}$.
> - **Mixing up open and short in (e).** An open stub is a short at $\lambda/4$ and an open at $\lambda/2$; a shorted stub is the other way round.
> - **Series loop logic.** The current is zero where the stub is an *open* circuit, not a short. A short gives the largest current, $V_0/R$.
> - **Resonances from the ends.** Like ends (open–open, short–short) need $\ell = n\lambda/2$; unlike ends need $\ell = (2n+1)\lambda/4$. Do not reuse the stub's own end condition from parts (a)–(g): part (h) states new ends.
> - **The lumped equivalent holds at one frequency.** $C = 25.46\ \mathrm{pF}$ matches the stub at 125 MHz only.

## How the variants differ

`server.py` draws:

- the far end: **shorted or open** (half the time each);
- the line from fifteen $(v, \ell)$ pairs, each with $f_0 = v/4\ell$ a round number of MHz (100 to 500 MHz);
- the operating frequency $f_1 = kf_0$ with $k$ from $1/3, 1/2, 2/3, 4/3, 3/2, 5/3$, so $\beta\ell$ is one of $30^\circ, 45^\circ, 60^\circ, 120^\circ, 135^\circ, 150^\circ$, and $X = \pm Z_0/\sqrt3, \pm Z_0, \pm\sqrt3Z_0$;
- $Z_0$ from 50, 75, 100 Ω; $R$ from 25 to 150 Ω (with $\lvert X\rvert \ge 0.4R$); $V_0$ from 1, 2, 5, 10 V;
- the resonator's ends in (h): both shorted, both open, or one of each.

What changes in the method:

- **Shorted end:** $X = Z_0\tan\beta\ell$. Below $\lambda/4$ it is inductive, so (c) is an inductor and (d) asks for $L = X/\omega$ in nH. The first open is at $f_0$ and the first short at $2f_0$; the loop current stops at the odd multiples of $f_0$.
- **Open end** (this variant): $X = -Z_0\cot\beta\ell$, capacitive below $\lambda/4$, $C = 1/\omega\lvert X\rvert$ in pF; first short at $f_0$, first open at $2f_0$; current stops at the even multiples.
- **Above $\lambda/4$** ($\beta\ell$ of $120^\circ$ to $150^\circ$) the kinds swap: a shorted stub turns capacitive and an open one inductive.
- **Resonator:** like ends give $2f_0$ and $4f_0$; unlike ends give $f_0$ and $3f_0$.

## Related

- [[4-transmission-lines/32-input-impedance-and-microwave-resonators#1-input-impedance-of-a-shorted-stub-slides-24|Lecture 32 §1: the shorted stub]] · [[4-transmission-lines/32-input-impedance-and-microwave-resonators#4-input-admittance-of-an-open-stub-slides-79|§4: the open stub]]
- [[4-transmission-lines/32-input-impedance-and-microwave-resonators#2-example-finding-a-short-with-a-generator-and-an-ammeter-slide-5|Lecture 32 §2: a stub in series with a generator and an ammeter]]
- [[4-transmission-lines/31-periodic-oscillations-in-lossless-tl-circuits#5-the-three-resonance-conditions-slides-11-13-14|Lecture 31 §5: the three resonance conditions]]
- [[concepts/stub-input-impedance|Stub input impedance]] · [[concepts/line-resonances|Line resonances]]
- [[practice/31-resonances-of-line-segments|Practice: resonances of line segments]] · [[practice/32-stubs-and-input-impedance|Practice: stubs and input impedance]]
- [[exams/e3-steady-state-lines#s1-an-open-stub-that-blocks-the-source|Past Exam 3 type, S1: an open stub that blocks the source]] · [[exams/e3-steady-state-lines#s4-an-open-stub-at-four-frequencies|S4: an open stub at four frequencies]]
- [[0-toolkit/10-lectures-31-37-summary#1-the-line-from-the-load|Lectures 31–37 summary §1: stubs, resonances, half and quarter waves]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
