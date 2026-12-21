---
title: "Ampère's law: magnetic field of a coaxial cable"
description: "Worked variant (seed 9308) of the PrairieLearn question `ampere-coax-fields`: H_phi of a coax with a uniform core current and a uniform return in a thick shell, at one radius in each of the four regions, plus the same-direction case and the circulation sense."
tags: [prairielearn, worked-variant, magnetostatics, amperes-law]
aliases: ["ampere-coax-fields"]
---

This is the PrairieLearn question `magnetostatics/ampere-coax-fields`. It is the first question of **Practice 5 · Magnetostatics — Ampère, Faraday and inductance (Lectures 12–15)** (zone "Ampère's law"). It draws on [[2-magnetostatics/12-magnetic-force-biot-savart-and-amperes-law#4-ampères-law-the-circulation-of-b|Lecture 12 §4]] (Ampère's law) and [[2-magnetostatics/12-magnetic-force-biot-savart-and-amperes-law#6-ampère-at-work-the-coaxial-cable|Lecture 12 §6]] (the coax), and it is the magnetic twin of the Gauss's-law cylinders of [[1-electrostatics/03-gauss-law-at-work|Lecture 3]]. This page solves one variant (seed 9308). The variants on [pl.vops.ch](https://pl.vops.ch) have different radii and currents. The case never changes: the return current is always opposite in parts (a)–(d), and part (e) always asks for the same-direction case.

## The variant (seed 9308)

An infinitely long coaxial cable along the $z$ axis has a solid inner conductor of radius $a = 1\ \mathrm{mm}$ and a hollow outer conductor occupying $b < r < c$ with $b = 3\ \mathrm{mm}$ and $c = 5\ \mathrm{mm}$. The inner conductor carries a total current $I = 5\ \mathrm{A}$ in the $+\hat z$ direction, distributed uniformly over its cross-section. The outer conductor carries the return current $-I$, also uniformly distributed over its cross-section. The medium is non-magnetic everywhere ($\mu = \mu_0$).

Give the $\hat\phi$ component of $\mathbf{H}$ (right-hand sense about $+\hat z$) at the following radii.

- **(a)** Inside the inner conductor, at $r = 0.5\ \mathrm{mm}$: $H_\phi =$ ___ A/m
- **(b)** In the gap, at $r = 2\ \mathrm{mm}$: $H_\phi =$ ___ A/m
- **(c)** Inside the outer conductor, at $r = 4\ \mathrm{mm}$: $H_\phi =$ ___ A/m
- **(d)** Outside the cable, at $r = 10\ \mathrm{mm}$: $H_\phi =$ ___ A/m
- **(e)** Suppose instead that the outer conductor carried $+I$ (the *same* direction as the inner one). Then $H_\phi$ at $r = 10\ \mathrm{mm}$ would be: ___ A/m
- **(f)** In the gap ($a < r < b$), looking down the $+z$ axis from above (current coming toward you), the field lines of $\mathbf{H}$ circulate
  - counterclockwise, closing on themselves around the inner conductor
  - clockwise, closing on themselves around the inner conductor
  - radially outward, from the inner conductor to the outer one
  - along $+\hat z$, parallel to the current

  (PrairieLearn may show these four options in a different order.)

Each number box accepts answers within 1 % of the correct value.

<figure class="ece-fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 330" width="660" height="330" role="img" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:14px"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><circle cx="150.0" cy="160.0" r="65.0" fill="currentColor" stroke="none" stroke-width="1.5" opacity="0.16"/><circle cx="150.0" cy="160.0" r="39.0" fill="var(--paper)" stroke="none" stroke-width="1.5"/><circle cx="150.0" cy="160.0" r="13.0" fill="var(--hi)" stroke="none" stroke-width="1.5" opacity="0.35"/><circle cx="150.0" cy="160.0" r="13.0" fill="none" stroke="currentColor" stroke-width="1.1"/><circle cx="150.0" cy="160.0" r="39.0" fill="none" stroke="currentColor" stroke-width="1.1"/><circle cx="150.0" cy="160.0" r="65.0" fill="none" stroke="currentColor" stroke-width="1.1"/><circle cx="150.0" cy="160.0" r="1.6" fill="currentColor" stroke="none" stroke-width="1.5"/><line x1="197.5" y1="173.2" x2="201.9" y2="177.6" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><line x1="197.5" y1="177.6" x2="201.9" y2="173.2" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><line x1="172.1" y1="203.8" x2="176.5" y2="208.2" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><line x1="172.1" y1="208.2" x2="176.5" y2="203.8" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><line x1="132.4" y1="207.5" x2="136.8" y2="211.9" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><line x1="132.4" y1="211.9" x2="136.8" y2="207.5" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><line x1="101.8" y1="182.1" x2="106.2" y2="186.5" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><line x1="101.8" y1="186.5" x2="106.2" y2="182.1" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><line x1="98.1" y1="142.4" x2="102.5" y2="146.8" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><line x1="98.1" y1="146.8" x2="102.5" y2="142.4" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><line x1="123.5" y1="111.8" x2="127.9" y2="116.2" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><line x1="123.5" y1="116.2" x2="127.9" y2="111.8" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><line x1="163.2" y1="108.1" x2="167.6" y2="112.5" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><line x1="163.2" y1="112.5" x2="167.6" y2="108.1" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><line x1="193.8" y1="133.5" x2="198.2" y2="137.9" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><line x1="193.8" y1="137.9" x2="198.2" y2="133.5" stroke="currentColor" stroke-width="1.0" stroke-linecap="round"/><circle cx="150.0" cy="160.0" r="6.5" fill="none" stroke="var(--accent)" stroke-width="1.6" stroke-dasharray="4 3"/><circle cx="150.0" cy="160.0" r="26.0" fill="none" stroke="var(--accent2)" stroke-width="1.6" stroke-dasharray="4 3"/><line x1="169.0" y1="142.3" x2="162.9" y2="135.7" stroke="var(--accent2)" stroke-width="1.6" marker-end="url(#ahs)" stroke-linecap="round"/><circle cx="150.0" cy="160.0" r="52.0" fill="none" stroke="var(--hi)" stroke-width="1.6" stroke-dasharray="4 3"/><line x1="194.3" y1="187.2" x2="199.0" y2="179.5" stroke="var(--hi)" stroke-width="1.6" marker-end="url(#ahs)" stroke-linecap="round"/><circle cx="150.0" cy="160.0" r="130.0" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="4 3"/><line x1="272.1" y1="115.4" x2="269.0" y2="107.0" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#ahs)" stroke-linecap="round"/><text x="142.0" y="147.5" text-anchor="end" fill="var(--accent)" style="font-size:10.5px;">(a)</text><text x="175.0" y="138.3" text-anchor="start" fill="var(--accent2)" style="font-size:11px;">(b)</text><text x="200.3" y="197.2" text-anchor="start" fill="var(--hi)" style="font-size:11px;">(c)</text><text x="276.1" y="109.4" text-anchor="start" fill="var(--muted)" style="font-size:11px;">(d), (e)</text><text x="150.0" y="312.0" text-anchor="middle" fill="currentColor" style="font-size:11px;">core: 5 A out of the page;  shell (3–5 mm): 5 A into the page</text><line x1="390.0" y1="270.0" x2="622.0" y2="270.0" stroke="currentColor" stroke-width="1.4" marker-end="url(#ah)" stroke-linecap="round"/><line x1="390.0" y1="270.0" x2="390.0" y2="32.0" stroke="currentColor" stroke-width="1.4" marker-end="url(#ah)" stroke-linecap="round"/><text x="614.0" y="300.0" text-anchor="end" fill="currentColor" style="font-size:12px;">r (mm)</text><text x="398.0" y="38.0" text-anchor="start" fill="currentColor" style="font-size:12px;">H<tspan baseline-shift="sub" style="font-size:9px">φ</tspan> (A/m)</text><path d="M390.4,265.7 L390.8,261.4 L391.2,257.1 L391.6,252.8 L392.0,248.5 L392.4,244.2 L392.8,239.9 L393.2,235.5 L393.6,231.2 L394.0,226.9 L394.4,222.6 L394.8,218.3 L395.2,214.0 L395.6,209.7 L396.0,205.4 L396.4,201.1 L396.8,196.8 L397.2,192.5 L397.6,188.2 L398.0,183.9 L398.4,179.6 L398.8,175.3 L399.2,170.9 L399.6,166.6 L400.0,162.3 L400.4,158.0 L400.8,153.7 L401.2,149.4 L401.6,145.1 L402.0,140.8 L402.4,136.5 L402.8,132.2 L403.2,127.9 L403.6,123.6 L404.0,119.3 L404.4,115.0 L404.8,110.7 L405.2,106.4 L405.6,102.0 L406.0,97.7 L406.4,93.4 L406.8,89.1 L407.2,84.8 L407.6,80.5 L408.0,76.2 L408.4,71.9 L408.8,67.6 L409.2,63.3 L409.6,59.0 L410.0,54.7 L410.4,58.9 L410.8,63.0 L411.2,66.9 L411.6,70.6 L412.0,74.2 L412.4,77.7 L412.8,81.1 L413.2,84.4 L413.6,87.5 L414.0,90.6 L414.4,93.5 L414.8,96.3 L415.2,99.1 L415.6,101.8 L416.0,104.4 L416.4,106.9 L416.8,109.3 L417.2,111.7 L417.6,114.0 L418.0,116.2 L418.4,118.4 L418.8,120.5 L419.2,122.5 L419.6,124.5 L420.0,126.4 L420.4,128.3 L420.8,130.2 L421.2,132.0 L421.6,133.7 L422.0,135.4 L422.4,137.1 L422.8,138.7 L423.2,140.3 L423.6,141.8 L424.0,143.3 L424.4,144.8 L424.8,146.2 L425.2,147.7 L425.6,149.0 L426.0,150.4 L426.4,151.7 L426.8,153.0 L427.2,154.2 L427.6,155.5 L428.0,156.7 L428.4,157.9 L428.8,159.0 L429.2,160.1 L429.6,161.2 L430.0,162.3 L430.4,163.4 L430.8,164.4 L431.2,165.5 L431.6,166.5 L432.0,167.5 L432.4,168.4 L432.8,169.4 L433.2,170.3 L433.6,171.2 L434.0,172.1 L434.4,173.0 L434.8,173.9 L435.2,174.7 L435.6,175.6 L436.0,176.4 L436.4,177.2 L436.8,178.0 L437.2,178.8 L437.6,179.5 L438.0,180.3 L438.4,181.0 L438.8,181.8 L439.2,182.5 L439.6,183.2 L440.0,183.9 L440.4,184.6 L440.8,185.2 L441.2,185.9 L441.6,186.5 L442.0,187.2 L442.4,187.8 L442.8,188.4 L443.2,189.0 L443.6,189.7 L444.0,190.2 L444.4,190.8 L444.8,191.4 L445.2,192.0 L445.6,192.5 L446.0,193.1 L446.4,193.6 L446.8,194.2 L447.2,194.7 L447.6,195.2 L448.0,195.7 L448.4,196.3 L448.8,196.8 L449.2,197.3 L449.6,197.7 L450.0,198.2 L450.4,199.2 L450.8,200.2 L451.2,201.2 L451.6,202.2 L452.0,203.2 L452.4,204.2 L452.8,205.1 L453.2,206.1 L453.6,207.0 L454.0,207.9 L454.4,208.8 L454.8,209.8 L455.2,210.7 L455.6,211.6 L456.0,212.5 L456.4,213.3 L456.8,214.2 L457.2,215.1 L457.6,215.9 L458.0,216.8 L458.4,217.6 L458.8,218.5 L459.2,219.3 L459.6,220.2 L460.0,221.0 L460.4,221.8 L460.8,222.6 L461.2,223.4 L461.6,224.2 L462.0,225.0 L462.4,225.8 L462.8,226.6 L463.2,227.3 L463.6,228.1 L464.0,228.9 L464.4,229.6 L464.8,230.4 L465.2,231.1 L465.6,231.9 L466.0,232.6 L466.4,233.3 L466.8,234.1 L467.2,234.8 L467.6,235.5 L468.0,236.2 L468.4,236.9 L468.8,237.6 L469.2,238.3 L469.6,239.0 L470.0,239.7 L470.4,240.4 L470.8,241.1 L471.2,241.8 L471.6,242.4 L472.0,243.1 L472.4,243.8 L472.8,244.4 L473.2,245.1 L473.6,245.8 L474.0,246.4 L474.4,247.1 L474.8,247.7 L475.2,248.4 L475.6,249.0 L476.0,249.6 L476.4,250.3 L476.8,250.9 L477.2,251.5 L477.6,252.1 L478.0,252.7 L478.4,253.4 L478.8,254.0 L479.2,254.6 L479.6,255.2 L480.0,255.8 L480.4,256.4 L480.8,257.0 L481.2,257.6 L481.6,258.2 L482.0,258.8 L482.4,259.4 L482.8,259.9 L483.2,260.5 L483.6,261.1 L484.0,261.7 L484.4,262.2 L484.8,262.8 L485.2,263.4 L485.6,263.9 L486.0,264.5 L486.4,265.1 L486.8,265.6 L487.2,266.2 L487.6,266.7 L488.0,267.3 L488.4,267.8 L488.8,268.4 L489.2,268.9 L489.6,269.5 L490.0,270.0 L490.4,270.0 L490.8,270.0 L491.2,270.0 L491.6,270.0 L492.0,270.0 L492.4,270.0 L492.8,270.0 L493.2,270.0 L493.6,270.0 L494.0,270.0 L494.4,270.0 L494.8,270.0 L495.2,270.0 L495.6,270.0 L496.0,270.0 L496.4,270.0 L496.8,270.0 L497.2,270.0 L497.6,270.0 L498.0,270.0 L498.4,270.0 L498.8,270.0 L499.2,270.0 L499.6,270.0 L500.0,270.0 L500.4,270.0 L500.8,270.0 L501.2,270.0 L501.6,270.0 L502.0,270.0 L502.4,270.0 L502.8,270.0 L503.2,270.0 L503.6,270.0 L504.0,270.0 L504.4,270.0 L504.8,270.0 L505.2,270.0 L505.6,270.0 L506.0,270.0 L506.4,270.0 L506.8,270.0 L507.2,270.0 L507.6,270.0 L508.0,270.0 L508.4,270.0 L508.8,270.0 L509.2,270.0 L509.6,270.0 L510.0,270.0 L510.4,270.0 L510.8,270.0 L511.2,270.0 L511.6,270.0 L512.0,270.0 L512.4,270.0 L512.8,270.0 L513.2,270.0 L513.6,270.0 L514.0,270.0 L514.4,270.0 L514.8,270.0 L515.2,270.0 L515.6,270.0 L516.0,270.0 L516.4,270.0 L516.8,270.0 L517.2,270.0 L517.6,270.0 L518.0,270.0 L518.4,270.0 L518.8,270.0 L519.2,270.0 L519.6,270.0 L520.0,270.0 L520.4,270.0 L520.8,270.0 L521.2,270.0 L521.6,270.0 L522.0,270.0 L522.4,270.0 L522.8,270.0 L523.2,270.0 L523.6,270.0 L524.0,270.0 L524.4,270.0 L524.8,270.0 L525.2,270.0 L525.6,270.0 L526.0,270.0 L526.4,270.0 L526.8,270.0 L527.2,270.0 L527.6,270.0 L528.0,270.0 L528.4,270.0 L528.8,270.0 L529.2,270.0 L529.6,270.0 L530.0,270.0 L530.4,270.0 L530.8,270.0 L531.2,270.0 L531.6,270.0 L532.0,270.0 L532.4,270.0 L532.8,270.0 L533.2,270.0 L533.6,270.0 L534.0,270.0 L534.4,270.0 L534.8,270.0 L535.2,270.0 L535.6,270.0 L536.0,270.0 L536.4,270.0 L536.8,270.0 L537.2,270.0 L537.6,270.0 L538.0,270.0 L538.4,270.0 L538.8,270.0 L539.2,270.0 L539.6,270.0 L540.0,270.0 L540.4,270.0 L540.8,270.0 L541.2,270.0 L541.6,270.0 L542.0,270.0 L542.4,270.0 L542.8,270.0 L543.2,270.0 L543.6,270.0 L544.0,270.0 L544.4,270.0 L544.8,270.0 L545.2,270.0 L545.6,270.0 L546.0,270.0 L546.4,270.0 L546.8,270.0 L547.2,270.0 L547.6,270.0 L548.0,270.0 L548.4,270.0 L548.8,270.0 L549.2,270.0 L549.6,270.0 L550.0,270.0 L550.4,270.0 L550.8,270.0 L551.2,270.0 L551.6,270.0 L552.0,270.0 L552.4,270.0 L552.8,270.0 L553.2,270.0 L553.6,270.0 L554.0,270.0 L554.4,270.0 L554.8,270.0 L555.2,270.0 L555.6,270.0 L556.0,270.0 L556.4,270.0 L556.8,270.0 L557.2,270.0 L557.6,270.0 L558.0,270.0 L558.4,270.0 L558.8,270.0 L559.2,270.0 L559.6,270.0 L560.0,270.0 L560.4,270.0 L560.8,270.0 L561.2,270.0 L561.6,270.0 L562.0,270.0 L562.4,270.0 L562.8,270.0 L563.2,270.0 L563.6,270.0 L564.0,270.0 L564.4,270.0 L564.8,270.0 L565.2,270.0 L565.6,270.0 L566.0,270.0 L566.4,270.0 L566.8,270.0 L567.2,270.0 L567.6,270.0 L568.0,270.0 L568.4,270.0 L568.8,270.0 L569.2,270.0 L569.6,270.0 L570.0,270.0 L570.4,270.0 L570.8,270.0 L571.2,270.0 L571.6,270.0 L572.0,270.0 L572.4,270.0 L572.8,270.0 L573.2,270.0 L573.6,270.0 L574.0,270.0 L574.4,270.0 L574.8,270.0 L575.2,270.0 L575.6,270.0 L576.0,270.0 L576.4,270.0 L576.8,270.0 L577.2,270.0 L577.6,270.0 L578.0,270.0 L578.4,270.0 L578.8,270.0 L579.2,270.0 L579.6,270.0 L580.0,270.0 L580.4,270.0 L580.8,270.0 L581.2,270.0 L581.6,270.0 L582.0,270.0 L582.4,270.0 L582.8,270.0 L583.2,270.0 L583.6,270.0 L584.0,270.0 L584.4,270.0 L584.8,270.0 L585.2,270.0 L585.6,270.0 L586.0,270.0 L586.4,270.0 L586.8,270.0 L587.2,270.0 L587.6,270.0 L588.0,270.0 L588.4,270.0 L588.8,270.0 L589.2,270.0 L589.6,270.0 L590.0,270.0 L590.4,270.0 L590.8,270.0 L591.2,270.0 L591.6,270.0 L592.0,270.0 L592.4,270.0 L592.8,270.0 L593.2,270.0 L593.6,270.0 L594.0,270.0 L594.4,270.0 L594.8,270.0 L595.2,270.0 L595.6,270.0 L596.0,270.0 L596.4,270.0 L596.8,270.0 L597.2,270.0 L597.6,270.0 L598.0,270.0 L598.4,270.0 L598.8,270.0 L599.2,270.0 L599.6,270.0 L600.0,270.0 L600.4,270.0 L600.8,270.0 L601.2,270.0 L601.6,270.0 L602.0,270.0 L602.4,270.0 L602.8,270.0 L603.2,270.0 L603.6,270.0 L604.0,270.0 L604.4,270.0 L604.8,270.0 L605.2,270.0 L605.6,270.0 L606.0,270.0 L606.4,270.0 L606.8,270.0 L607.2,270.0 L607.6,270.0 L608.0,270.0 L608.4,270.0 L608.8,270.0 L609.2,270.0 L609.6,270.0 L610.0,270.0" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><line x1="410.0" y1="270.0" x2="410.0" y2="46.0" stroke="var(--muted)" stroke-width="0.8" stroke-dasharray="2 3" stroke-linecap="round"/><text x="410.0" y="286.0" text-anchor="middle" fill="currentColor" style="font-size:11px;">1</text><line x1="450.0" y1="270.0" x2="450.0" y2="46.0" stroke="var(--muted)" stroke-width="0.8" stroke-dasharray="2 3" stroke-linecap="round"/><text x="450.0" y="286.0" text-anchor="middle" fill="currentColor" style="font-size:11px;">3</text><line x1="490.0" y1="270.0" x2="490.0" y2="46.0" stroke="var(--muted)" stroke-width="0.8" stroke-dasharray="2 3" stroke-linecap="round"/><text x="490.0" y="286.0" text-anchor="middle" fill="currentColor" style="font-size:11px;">5</text><text x="590.0" y="286.0" text-anchor="middle" fill="currentColor" style="font-size:11px;">10</text><line x1="386.0" y1="215.9" x2="390.0" y2="215.9" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="383.0" y="219.9" text-anchor="end" fill="currentColor" style="font-size:10px;">200</text><line x1="386.0" y1="161.8" x2="390.0" y2="161.8" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="383.0" y="165.8" text-anchor="end" fill="currentColor" style="font-size:10px;">400</text><line x1="386.0" y1="107.6" x2="390.0" y2="107.6" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="383.0" y="111.6" text-anchor="end" fill="currentColor" style="font-size:10px;">600</text><line x1="386.0" y1="53.5" x2="390.0" y2="53.5" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="383.0" y="57.5" text-anchor="end" fill="currentColor" style="font-size:10px;">800</text><circle cx="400.0" cy="162.3" r="4.2" fill="var(--accent)" stroke="none" stroke-width="1.5"/><circle cx="430.0" cy="162.3" r="4.2" fill="var(--accent2)" stroke="none" stroke-width="1.5"/><circle cx="470.0" cy="239.7" r="4.2" fill="var(--hi)" stroke="none" stroke-width="1.5"/><circle cx="590.0" cy="270.0" r="4.2" fill="var(--muted)" stroke="none" stroke-width="1.5"/><text x="394.0" y="156.3" text-anchor="end" fill="var(--accent)" style="font-size:10.5px;">397.9</text><text x="437.0" y="160.3" text-anchor="start" fill="var(--accent2)" style="font-size:10.5px;">397.9</text><text x="478.0" y="233.7" text-anchor="start" fill="var(--hi)" style="font-size:10.5px;">111.9</text><text x="590.0" y="260.0" text-anchor="middle" fill="var(--muted)" style="font-size:10.5px;">0</text><circle cx="590.0" cy="226.9" r="4.2" fill="none" stroke="var(--muted)" stroke-width="1.6"/><text x="584.0" y="217.9" text-anchor="end" fill="var(--muted)" style="font-size:10.5px;">(e) 159.2</text></svg><figcaption><strong>Seed 9308: the cable and the four Amperian circles.</strong> Left: the cross-section to scale (core 1 mm, shell 3–5 mm), with a dashed circle at each radius asked for; arrows show the +φ sense (counterclockwise with the current coming out of the page). Right: H<sub>φ</sub>(r) for this cable. It rises linearly in the core, falls as 1/r in the gap, drops to zero across the shell and stays zero outside. Points (a) and (b) land at the same height. That is a coincidence of this seed, not a mistake (see part (b)). The open circle is part (e): the field outside if the shell carried +I instead.</figcaption></figure>

Try it yourself before reading on.

## The plan

> [!recipe] Route
> 1. Symmetry: $\mathbf{H} = \hat\phi\,H_\phi(r)$, so Ampère's law on a circle of radius $r$ gives $2\pi r\,H_\phi = I_{\text{enc}}(r)$.
> 2. For each radius, count the enclosed current. Inside a uniform conductor, the enclosed share is the enclosed share of its **area**.
> 3. Give the return current its sign: it is $-I$ in (a)–(d), $+I$ in (e).
> 4. Divide: $H_\phi = I_{\text{enc}}/(2\pi r)$, with $r$ in metres.
> 5. Direction: right-hand rule about $+\hat z$.

## Solution

Why one formula does all the work: the cable is infinitely long and round, so $\mathbf{H}$ cannot depend on $z$ or $\phi$, and by symmetry it points along $\hat\phi$ (the question tells you so too: it asks only for $H_\phi$). On a circle of radius $r$ centred on the axis, $d\mathbf{l} = \hat\phi\,r\,d\phi$, and $H_\phi$ is constant on the circle, so

$$
\oint\mathbf{H}\cdot d\mathbf{l} = H_\phi\cdot2\pi r = I_{\text{enc}}(r)
\qquad\Longrightarrow\qquad
H_\phi(r) = \frac{I_{\text{enc}}(r)}{2\pi r}.
$$

The only work left is $I_{\text{enc}}(r)$, the signed current through the disc of radius $r$. Radii must go in in metres: $0.5\ \mathrm{mm} = 5\times10^{-4}\ \mathrm{m}$.

### (a) Inside the core, r = 0.5 mm

The core current is spread uniformly over the area $\pi a^2$. The circle encloses the area $\pi r^2$, so it encloses the fraction $r^2/a^2$ of $I$:

$$
I_{\text{enc}} = I\,\frac{r^2}{a^2} = 5\times\frac{0.5^2}{1^2} = 1.25\ \mathrm{A}.
$$

(The ratio $r^2/a^2$ has no units, so millimetres are fine inside it.) Then

$$
H_\phi = \frac{1.25\ \mathrm{A}}{2\pi\,(5\times10^{-4}\ \mathrm{m})} = \frac{1.25}{3.1416\times10^{-3}}\ \mathrm{A/m} = 397.9\ \mathrm{A/m}.
$$

Same thing in closed form: $H_\phi = Ir/(2\pi a^2)$, rising linearly from zero on the axis.

**$H_\phi = 397.9\ \mathrm{A/m}$**

### (b) In the gap, r = 2 mm

The circle now encloses the whole core and none of the shell, so $I_{\text{enc}} = I = 5\ \mathrm{A}$:

$$
H_\phi = \frac{I}{2\pi r} = \frac{5}{2\pi\,(2\times10^{-3})}\ \mathrm{A/m} = \frac{5}{1.2566\times10^{-2}}\ \mathrm{A/m} = 397.9\ \mathrm{A/m}.
$$

This is the field of a line current $I$ on the axis. It is the same number as in (a), and that is not a typo. The generator puts (a) at $r = a/2$ and (b) at $r = (a+b)/2$. With $b = 3a$, (b) sits at $2a$, and $I(a/2)/(2\pi a^2) = I/(2\pi\cdot2a)$. Any variant with $b = 3a$ shows the same coincidence.

**$H_\phi = 397.9\ \mathrm{A/m}$**

### (c) Inside the outer conductor, r = 4 mm

The circle encloses all of the core current, $+I$, and part of the return current. The return current $-I$ is spread uniformly over the ring area $\pi(c^2 - b^2)$. The part of the ring inside radius $r$ has area $\pi(r^2 - b^2)$, so

$$
I_{\text{enc}} = I - I\,\frac{r^2 - b^2}{c^2 - b^2} = I\,\frac{c^2 - r^2}{c^2 - b^2} = 5\times\frac{25 - 16}{25 - 9} = 5\times\frac{9}{16} = 2.8125\ \mathrm{A}.
$$

Check the ends: at $r = b$ this gives $I$, at $r = c$ it gives $0$. Then

$$
H_\phi = \frac{2.8125\ \mathrm{A}}{2\pi\,(4\times10^{-3}\ \mathrm{m})} = \frac{2.8125}{2.5133\times10^{-2}}\ \mathrm{A/m} = 111.9\ \mathrm{A/m}.
$$

**$H_\phi = 111.9\ \mathrm{A/m}$**

### (d) Outside the cable, r = 10 mm

The circle encloses $+I$ in the core and $-I$ in the shell: $I_{\text{enc}} = 5 - 5 = 0$. So $H_\phi\cdot2\pi r = 0$ and

**$H_\phi = 0\ \mathrm{A/m}$**

Type `0`. The box accepts an absolute error of $10^{-6}$, so zero is graded correctly. A coax with equal and opposite currents keeps its magnetic field inside, just as it keeps its electric field inside.

### (e) Same-direction return, r = 10 mm

Now both conductors carry $+5\ \mathrm{A}$ along $+\hat z$, so the circle encloses $I_{\text{enc}} = 2I = 10\ \mathrm{A}$:

$$
H_\phi = \frac{2I}{2\pi r} = \frac{10}{2\pi\,(10^{-2})}\ \mathrm{A/m} = \frac{10}{6.2832\times10^{-2}}\ \mathrm{A/m} = 159.2\ \mathrm{A/m}.
$$

Outside, Ampère's law only sees the total current. How it is shared between core and shell does not matter.

**$H_\phi = 159.2\ \mathrm{A/m}$**

### (f) Sense of circulation in the gap

Point your right thumb along $+\hat z$, toward you. Your fingers curl counterclockwise. In the gap $I_{\text{enc}} = +I > 0$, so $H_\phi > 0$, and $+\hat\phi$ is counterclockwise when $\hat z$ points at the viewer.

- *Counterclockwise, closing on themselves*: **correct**. Positive $H_\phi$, and magnetic field lines are closed loops ($\nabla\cdot\mathbf{B} = 0$, so they have no start or end).
- *Clockwise*: wrong. That would be the left-hand rule, or $\hat z$ pointing away from you.
- *Radially outward*: wrong. That is the picture for $\mathbf{E}$ of a charged core (Gauss's law). $\mathbf{H}$ of a line current has no radial component.
- *Along $+\hat z$*: wrong. $\mathbf{H}$ circles the current. It is never parallel to a straight current.

**Counterclockwise, closing on themselves around the inner conductor.**

## Answers for this variant

| part | quantity | answer |
|---|---|---|
| (a) | $H_\phi$ at $r = 0.5$ mm | $397.9\ \mathrm{A/m}$ |
| (b) | $H_\phi$ at $r = 2$ mm | $397.9\ \mathrm{A/m}$ |
| (c) | $H_\phi$ at $r = 4$ mm ($I_{\text{enc}} = 2.8125$ A) | $111.9\ \mathrm{A/m}$ |
| (d) | $H_\phi$ at $r = 10$ mm | $0\ \mathrm{A/m}$ |
| (e) | $H_\phi$ at $r = 10$ mm, return $+I$ | $159.2\ \mathrm{A/m}$ |
| (f) | sense in the gap | counterclockwise, closed loops around the core |

## Traps

> [!trap] What this question is built to catch
> - **Using the whole current inside a conductor.** Inside the core only $r^2/a^2$ of $I$ is enclosed. Using all of $I$ gives $I/(2\pi r) = 1592\ \mathrm{A/m}$ in (a), four times too big.
> - **Scaling with radius instead of area.** The shell fraction is $(r^2 - b^2)/(c^2 - b^2)$, not $(r - b)/(c - b)$. The linear version gives $I_{\text{enc}} = 2.5\ \mathrm{A}$ and $99.5\ \mathrm{A/m}$ in (c), which is outside the 1 % tolerance.
> - **Getting the shell fraction backwards.** $(r^2 - b^2)/(c^2 - b^2)$ is the share of the *return* current that is enclosed. The net enclosed current is $I$ minus that share. Check: $I_{\text{enc}}$ must fall from $I$ at $r = b$ to $0$ at $r = c$.
> - **Millimetres in $2\pi r$.** Ratios like $r^2/a^2$ can stay in mm, but $2\pi r$ must be in metres for A/m. Leaving mm in makes every answer 1000 times too small.
> - **Forgetting the sign of the return current.** Outside the cable the answer is $0$ for opposite currents and $2I/(2\pi r)$ for equal ones. Only the net current counts.

## How the variants differ

`server.py` draws:

- $a \in \{1, 2\}$ mm; $b = a\times\{2, 3, 4\}$; $c = b + a\times\{1, 2\}$; $I \in \{2, 5, 10, 20\}$ A (48 combinations).
- The radii are always $r = a/2$, $(a+b)/2$, $(b+c)/2$ and $2c$: one point per region, with (e) at the same $2c$ as (d).

What stays fixed is the method. Some consequences worth knowing:

- (a) is always $I/(4\pi a)$, and (d) is always $0$.
- (b) equals (a) whenever $b = 3a$ (see part (b)).
- (e) is always $2I/(2\pi\cdot2c) = I/(2\pi c)$.
- (f) is the same in every variant: counterclockwise.

In (c) the midpoint of the shell is not the midpoint of its area, so the enclosed current is never simply $I/2$. With $b = 2a$, $c = 3a$, for example, $r = 2.5a$ encloses $I(9 - 6.25)/(9 - 4) = 0.55\,I$.

## Related

- [[2-magnetostatics/12-magnetic-force-biot-savart-and-amperes-law#4-ampères-law-the-circulation-of-b|Lecture 12 §4: Ampère's law]] and [[2-magnetostatics/12-magnetic-force-biot-savart-and-amperes-law#6-ampère-at-work-the-coaxial-cable|§6: the coaxial cable]]
- [[concepts/amperes-law|Ampère's law]] (coax example and the signed-$I_{\text{enc}}$ trap)
- [[concepts/current-distributions|Current distributions: J, J_s, I]]
- [[1-electrostatics/03-gauss-law-at-work|Lecture 3]]: the same counting with charge and $\mathbf{D}$
- [[practice/12-magnetic-force-biot-savart-and-ampere#1211-a-coax-with-unequal-currents|Practice 12.11: a coax with unequal currents]]
- [[0-toolkit/05-lectures-11-20-summary#3-magnetostatics-lectures-1213|Lectures 11–20 summary §3: magnetostatics]] and [[0-toolkit/05-lectures-11-20-summary#11-the-traps-that-cost-the-most-points|§11: the traps]]
- [[exams/exam-2#problem-types-and-traps|Exam 2: problem types and traps]]
- [[0-toolkit/06-prairielearn-guide|PrairieLearn guide]]
