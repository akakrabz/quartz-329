#!/usr/bin/env python3
"""Build 15 bookkeeping edits (run once from the repo root): navigation, labels, concept pages, errata.
Every replacement asserts that its target text is present exactly as expected."""
import re, io, sys

def load(p):
    return open(p, encoding="utf-8").read()

def save(p, s):
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)

class Page:
    def __init__(self, p):
        self.p = p; self.s = load(p); self.n = 0
    def rep(self, a, b, count=1):
        c = self.s.count(a)
        assert c == count, f"{self.p}: expected {count} of {a[:70]!r}, found {c}"
        self.s = self.s.replace(a, b); self.n += 1
    def sub(self, pat, b, count=1, flags=0):
        self.s, k = re.subn(pat, lambda m: b, self.s, flags=flags)
        assert k == count, f"{self.p}: regex {pat[:60]!r} matched {k}, expected {count}"
        self.n += 1
    def done(self):
        save(self.p, self.s); print(f"patched {self.p}: {self.n} edits")

L31 = "4-transmission-lines/31-periodic-oscillations-in-lossless-tl-circuits"
L32 = "4-transmission-lines/32-input-impedance-and-microwave-resonators"
L33 = "4-transmission-lines/33-half-wave-and-quarter-wave-transformers"
L34 = "4-transmission-lines/34-line-termination"
AFTER = "*After Midterm 3 (November 16), which stopped at multi-line circuits: final-exam material.*"

# ------------------------------------------------------------------ home page
P = Page("content/index.md")
P.rep("75 topic pages in 10 themes that carry the content", "77 topic pages in 10 themes that carry the content")
P.rep("the lecture slides with their in-class annotations", "the lecture slides with their handwritten annotations")
P.sub(r"- \*\*\[\[exams/index\|Midterm 3 review\]\]\*\* \(exam Monday, November 16;[^\n]*",
      "- **[[exams/index|Midterm 3 review]]** (the exam was on Monday, November 16, and stopped at multi-line circuits, Lecture 30): the past Exam 3 papers problem by problem, the ten problem types that recur, the earlier tools they use, and the [[0-toolkit/09-midterm-3-summary|Midterm 3 equation summary]]. Lectures 31–34 came after it and are final-exam material.")
P.rep("368 problems for Lectures 2–33, tagged easy, medium or hard", "376 problems for Lectures 2–34, tagged easy, medium or hard")
P.rep("[[concepts/quarter-wave-transformer|Quarter- and half-wave transformers]]\n\n### [[0-toolkit/index|Toolkit]]",
      "[[concepts/quarter-wave-transformer|Quarter- and half-wave transformers]] · [[concepts/line-impedance-and-reflection-coefficient|Line impedance and Γ(d)]] · [[concepts/smith-chart|Smith chart]]\n\n### [[0-toolkit/index|Toolkit]]")
P.rep("### [[practice/index|Practice problems]] — Lectures 2–33", "### [[practice/index|Practice problems]] — Lectures 2–34")
P.rep("(eight for Lectures 11 and 31–33)", "(eight for Lectures 11 and 31–34)")
P.rep("the Lecture 31–33 problem type on one page (not on FA26 Midterm 3, which stops at Lecture 30).", "the Lecture 31–33 problem type on one page (those lectures came after Midterm 3).")
P.rep("Lectures 27–33 (transmission lines) are still full lecture pages.", "Lectures 27–34 (transmission lines) are still full lecture pages; 31–34 follow their slide decks slide by slide.")
P.rep(f"31. [[{L31}|Periodic oscillations in lossless TL circuits]]", f"31. [[{L31}|Oscillations in short and open stubs]]")
P.rep(f"33. [[{L33}|TL circuits with half- and quarter-wave transformers]]",
      f"33. [[{L33}|Half-wave and quarter-wave transformers]]\n34. [[{L34}|Line termination: line impedance and the generalized reflection coefficient]]")
P.sub(r"Lectures 31–33 come after the Midterm 3 scope \(Lectures 1–30\)\.[^\n]*",
      "Lectures 31–34 came after Midterm 3, which stopped at multi-line circuits (Lecture 30); they are final-exam material. Not on the site yet: VSWR, impedance matching on the Smith chart, and distribution networks.")
P.sub(r"\*Status: Lectures 1–33 are written \(.*?\); Lectures 1–26 are maps onto the topic pages \(75 in 10 themes\), with 24 worked problems and 368 practice problems; Lectures 34–38 are outlined\.",
      "*Status: Lectures 1–34 are written (Toolkit, Units 1–3, Lectures 27–34 of Unit 4). Lectures 20–30 were written from the course notes, with the slide decks and their ink added in builds 13 and 14; Lectures 31–34 follow their slide decks slide by slide, with what only the course notes have in a closing section (build 15). Lectures 1–26 are maps onto the topic pages (77 in 10 themes), with 24 worked problems and 376 practice problems; the lectures after 34 are outlined.",
      flags=re.S)
P.done()

# ------------------------------------------------------------------ Unit 4 index
P = Page("content/4-transmission-lines/index.md")
P.sub(r"> \[!tip\] Studying for Midterm 3\?\n> [^\n]*",
      "> [!tip] Where this unit stands\n> Midterm 3 (November 16) covered this unit through Lecture 30, multi-line circuits; the [[exams/index|Midterm 3 review]] and the [[0-toolkit/09-midterm-3-summary#8-bounce-diagrams-lectures-2830|equation summary, §8]] remain the reference for bounce diagrams. Lectures 31–34 came after it and are final-exam material. The student's own note about the final reads \"6 of 9 final exam questions will be smith chart related (Complex impedence)\" and \"Other 3 will be exam 1, exam 2, exam 3 problems.\" The Smith chart starts in Lectures 31–34.")
P.sub(r"\| 31 \| \[\[" + re.escape(L31) + r"\\\|[^\n]*",
      f"| 31 | [[{L31}\\|Oscillations in short and open stubs]] | phasors measured from the load, $\\tilde V(d) = V^+e^{{j\\beta d}}+V^-e^{{-j\\beta d}}$; standing waves on shorted and open lines, $Z(d) = jZ_0\\tan\\beta d$, $Y(d) = jY_0\\tan\\beta d$; stub resonances $\\ell = (2n+1)\\lambda/4$ or $n\\lambda/2$; first look at the Smith chart | [[practice/31-resonances-of-line-segments\\|8 problems]] |")
P.sub(r"\| 32 \| \[\[" + re.escape(L32) + r"\\\|[^\n]*",
      f"| 32 | [[{L32}\\|Input impedance and microwave resonators]] | shorted stub $Z_{{in}} = jZ_0\\tan\\beta\\ell$, open stub $Y_{{in}} = jY_0\\tan\\beta\\ell$; reading $z$ and $\\Gamma$ on the Smith chart; $y(d) = z(d\\pm\\lambda/4)$; series and parallel resonance; stubs in circuits | [[practice/32-stubs-and-input-impedance\\|8 problems]] |")
P.sub(r"\| 33 \| \[\[" + re.escape(L33) + r"\\\|[^\n]*",
      f"| 33 | [[{L33}\\|Half-wave and quarter-wave transformers]] | $\\lambda/2$: $Z_{{in}} = Z_L$, signs flip; $\\lambda/4$: $Z_{{in}}Z_L = Z_0^2$, $\\tilde I_L = -j\\tilde V_{{in}}/Z_0$ (current forcing); a half wave as two quarter waves | [[practice/33-half-and-quarter-wave-transformers\\|8 problems]] |")
P.rep("| 34 | Line impedance, generalized reflection coefficient, Smith chart | *coming* | — |",
      f"| 34 | [[{L34}\\|Line termination: line impedance and the generalized reflection coefficient]] | $\\Gamma_L = (Z_L-Z_0)/(Z_L+Z_0)$, $\\Gamma(d) = \\Gamma_Le^{{-2j\\beta d}}$, $Z(d) = Z_0(1+\\Gamma(d))/(1-\\Gamma(d))$; normalized $z$ and $y$; the Smith chart as a map, worked in five steps | [[practice/34-line-impedance-and-reflection-coefficient\\|8 problems]] |")
P.sub(r"> \[!note\] Lectures 27–33 follow the course notes\n> [^\n]*",
      "> [!note] Sources of the lecture pages\n> Lectures 27–30 were written from the course notes (Kudeki) and carry the slide decks (Shao) as *Slides, Lecture …* boxes, with the ink of the annotated copies (builds 13 and 14). Lectures 31–34 are organized the other way round (build 15): each page walks through its slide deck slide by slide, in the deck's notation, with every example worked from the ink, and keeps what only the course notes have in a closing section, *Beyond the slides (course notes)*. Every bounce-diagram and steady-state number was checked against an independent simulation of the line.")
P.rep("for Lectures 31–33, the five worked twins on", "for Lectures 31–34, the five worked twins on")
P.rep("[[concepts/quarter-wave-transformer]] · [[concepts/inductance]]", "[[concepts/quarter-wave-transformer]] · [[concepts/line-impedance-and-reflection-coefficient]] · [[concepts/smith-chart]] · [[concepts/inductance]]")
P.done()

# ------------------------------------------------------------------ topics index, toolkit index
P = Page("content/concepts/index.md")
P.rep("- [[concepts/quarter-wave-transformer|Quarter- and half-wave transformers]] — Z_in Z_L = Z₀², current forcing; a half wave repeats the load\n",
      "- [[concepts/quarter-wave-transformer|Quarter- and half-wave transformers]] — Z_in Z_L = Z₀², current forcing; a half wave repeats the load\n"
      "- [[concepts/line-impedance-and-reflection-coefficient|Line impedance and the generalized reflection coefficient]] — Γ(d) = Γ_L e^(−2jβd) turns clockwise toward the generator; Z(d) = Z₀(1 + Γ)/(1 − Γ)\n"
      "- [[concepts/smith-chart|Smith chart]] — the Γ plane ruled in r and x: read z or Γ, rotate along the line, opposite point for y\n")
P.done()
P = Page("content/0-toolkit/index.md")
P.rep("Planned addition as the course reaches it: the Smith chart as a coordinate transformation (Lecture 34).",
      "The Smith chart as a coordinate transformation is on the [[concepts/smith-chart]] page (Lecture 34).")
P.done()

# ------------------------------------------------------------------ the three existing concept pages
P = Page("content/concepts/line-resonances.md")
P.rep("**Examples.**\n- Notes, Lecture 31: 600 m,",
      "**Examples.**\n- Slides, Lecture 31 (slide 12): an open–short stub holding one, three and five quarter cycles has $\\lambda = 4\\ell$, $4\\ell/3$, $4\\ell/5$ and $f = v_p/4\\ell$, $3v_p/4\\ell$, $5v_p/4\\ell$.\n- Slides, Lecture 32 (slide 17): a 10 m line open at both ends with $v = \\tfrac23c$ resonates at 10, 20, 30 MHz; a 3 m shorted line with $v = c$ looks like an open circuit at 25, 75, 125 MHz.\n- Notes, Lecture 31: 600 m,")
P.rep("Past papers only: Lectures 31–33 are **not on FA26 Midterm 3** (Lectures 1–30). Two steady-state measurements",
      "After Midterm 3 in Fall 2026: final-exam material. On past Exam 3 papers: two steady-state measurements")
P.sub(r"\*\*Where it appears\.\*\* \[\[" + re.escape(L31) + r"\|Lecture 31\]\] \(derivation, modes, the notes' example\); \[\[" + re.escape(L32) + r"\|Lecture 32\]\], where",
      f"**Where it appears.** [[{L31}#5-the-three-resonance-conditions-slides-11-13-14|Lecture 31]] (the three resonance conditions and the slide-12 example; the time-domain derivation and the notes' 600 m example in its closing section); [[{L32}#7-parallel-and-series-resonances-four-simple-cases-slides-1516|Lecture 32]], where")
P.done()

P = Page("content/concepts/stub-input-impedance.md")
P.rep("**Physics.** A stub is a line segment used as a two-terminal element at one frequency.",
      "**Notation.** The slides write the open stub as an admittance, $Y_{in} = jY_0\\tan\\beta\\ell$ with $Y_0 = 1/Z_0$; it is the same statement as $Z(\\ell) = -jZ_0\\cot\\beta\\ell$.\n\n**Physics.** A stub is a line segment used as a two-terminal element at one frequency.")
P.rep("**Examples.**\n- Notes, Lecture 32: a 3 m shorted air stub in series with 50 Ω passes everything at 0, 50, 100 MHz (series resonances) and nothing at 25, 75, 125 MHz (parallel resonances).",
      "**Examples.**\n- Slides, Lecture 32 (Example 2): a 3 m shorted air stub ($Z_0 = 50\\ \\Omega$) in series with 10 pF and a 50 Ω load passes nothing at 25, 75, 125 MHz, where the stub is an open circuit, and everything at 23.8, 71.5, 119.3 MHz, where its reactance cancels the capacitor's.\n- Slides, Lecture 32 (Example 4): an open-ended line across a 50 Ω resistor and a 2 A source, with $\\lambda = 2$ m. All the current stays in the resistor if $\\ell = \\lambda/2 = 1$ m (the line is an open); none of it if $\\ell = \\lambda/4 = 0.5$ m (the line is a short).\n- Notes, Lecture 32: the 3 m stub in series with 50 Ω and no capacitor passes everything at 0, 50, 100 MHz (series resonances) and nothing at 25, 75, 125 MHz (parallel resonances).")
P.rep("Past papers only: Lectures 31–33 are **not on FA26 Midterm 3** (Lectures 1–30). A stub in series",
      "After Midterm 3 in Fall 2026: final-exam material. On past Exam 3 papers: a stub in series")
P.sub(r"\*\*Where it appears\.\*\* \[\[" + re.escape(L32) + r"\|Lecture 32\]\] \(derivation, the reactance curve, four examples\); \[\[" + re.escape(L33) + r"\|Lecture 33\]\] generalizes to any load\.",
      f"**Where it appears.** [[{L31}#2-standing-waves-on-a-short-circuited-line-slides-46|Lecture 31]] (the standing waves, $Z(d)$ and $Y(d)$); [[{L32}|Lecture 32]] (input impedance and admittance, the reactance curve, the stub on the Smith chart, four examples); [[{L33}|Lecture 33]] and [[{L34}|Lecture 34]] generalize to any load.")
P.done()

P = Page("content/concepts/quarter-wave-transformer.md")
P.rep("- Notes, Lecture 33: $Z_L = 50+j50\\ \\Omega$ behind a 50 Ω quarter-wave line looks like $25-j25\\ \\Omega$. With 100 V at the input, $\\tilde I_L = -j2$ A and the load takes 100 W.\n- Notes: 100 Ω behind $0.75\\lambda$ of 50 Ω line looks like 25 Ω.",
      "- Slides, Lecture 33 (Example 1): $Z_L = 50+j50\\ \\Omega$ behind a 50 Ω quarter-wave line looks like $25-j25\\ \\Omega$. Driven by 100 V behind $j25\\ \\Omega$: $\\tilde V_{\\text{in}} = 100-j100$ V, $\\tilde I_L = -2-j2$ A, and the load takes 200 W. (The notes put 100 V directly at the input: $\\tilde I_L = -j2$ A, 100 W.)\n- Slides (Example 2) and notes: 100 Ω behind $0.75\\lambda$ of 50 Ω line looks like 25 Ω.\n- Slides (Example 3): from one input at $j10$ V, a half-wave line to 50 Ω and a quarter-wave line to 100 Ω take 1 W and 2 W; $Z_{\\text{in}} = 50\\parallel25 = 16.7\\ \\Omega$.")
P.rep("Past papers only: Lectures 31–33 are **not on FA26 Midterm 3** (Lectures 1–30). SP18 Exam 3 #4(b)",
      "After Midterm 3 in Fall 2026: final-exam material. On past Exam 3 papers: SP18 Exam 3 #4(b)")
P.sub(r"\*\*Where it appears\.\*\* \[\[" + re.escape(L33) + r"\|Lecture 33\]\] \(derivation and four examples\)\. The general length is Lecture 34\.",
      f"**Where it appears.** [[{L33}|Lecture 33]] (the two proofs, the two challenge questions, three examples; the notes' examples in its closing section). The general length is [[{L34}|Lecture 34]].")
P.done()

# ------------------------------------------------------------------ practice pages 31-33: the label
OLD = "*After the scope of FA26 Midterm 3, which covers Lectures 1–30 ([[exams/index#the-scope|scope]]).*"
P = Page("content/practice/31-resonances-of-line-segments.md")
P.rep(OLD, AFTER)
P.rep("The page runs on three rules:\n", "The page runs on three rules. Positions are written $z$, measured from one end of the segment, as in the course notes; the slides measure $d$ from the load end, and the standing-wave shapes are the same either way:\n")
P.done()
P = Page("content/practice/32-stubs-and-input-impedance.md")
P.rep(OLD, AFTER)
P.rep("- Series resonance: $Z(\\ell) = 0$ (a short). Parallel resonance: $Z(\\ell) = \\infty$ (an open).",
      "- Series resonance: $Z(\\ell) = 0$ (a short). Parallel resonance: $Z(\\ell) = \\infty$ (an open).\n\nThe slides write the open stub as an admittance, $Y_{in} = jY_0\\tan\\beta\\ell$; that is the same as $Z(\\ell) = -jZ_0\\cot\\beta\\ell$.")
P.done()
P = Page("content/practice/33-half-and-quarter-wave-transformers.md")
P.rep(OLD, AFTER)
P.done()

# ------------------------------------------------------------------ Lectures 27-30: small audit fixes
P = Page("content/4-transmission-lines/30-multi-line-circuits.md")
P.sub(r"- Next, \[\[" + re.escape(L31) + r"\|Lecture 31\]\]: source-free oscillations and periodic steady state on lossless lines\.",
      f"- Next, [[{L31}|Lecture 31]]: sinusoidal steady state, with the standing waves on shorted and open lines and the resonances of stubs.")
P.done()
for p in ("27-guided-tem-waves-on-transmission-lines", "28-distributed-circuits-and-bounce-diagrams", "29-bounce-diagram-examples", "30-multi-line-circuits"):
    P = Page(f"content/4-transmission-lines/{p}.md")
    before = len(re.findall(r"in-class|in class", P.s, flags=re.I))
    for a, b in (("The in-class method", "The method in the ink"), ("The in-class ink", "The ink"), ("In-class ink", "Ink"), ("in-class ink", "ink"),
                 ("circled in class", "circled in ink"), ("In class it was built", "The ink builds it"), ("corrected in class", "corrected in ink")):
        if a in P.s:
            P.s = P.s.replace(a, b); P.n += 1
    left = re.findall(r".{0,50}(?:in-class|in class).{0,50}", P.s, flags=re.I)
    print(f"  {p}: {before} class attributions, left: {left}")
    P.done()

# ------------------------------------------------------------------ errata
P = Page("content/0-toolkit/04-errata-in-the-course-materials.md")
P.rep("Slips found in the lecture slides (Lectures 1–32), the course notes (Lectures 1–33)", "Slips found in the lecture slides (Lectures 1–34), the course notes (Lectures 1–34)")
P.rep("the sources for Lectures 1–33 (the Lecture 20–29 slides were added in build 13; the Lecture 30–32 decks and the annotated Lecture 27 and 29 decks in build 14)",
      "the sources for Lectures 1–34 (the Lecture 20–29 slides were added in build 13; the Lecture 30–32 decks and the annotated Lecture 27 and 29 decks in build 14; the annotated Lecture 31–34 decks in build 15)")
P.rep(f"[[{L31}#5-example-1-notes-a-600-m-segment-open-at-z--0-and-shorted-at-z--ℓ\\|Lecture 31 §5]]",
      f"[[{L31}#notes-example-1-a-600-m-segment-open-at-z--0-and-shorted-at-z--ℓ\\|Lecture 31, closing section]]")
rows = [
    ("L31 slide 7", r"$\tilde V(d) = V^+(e^{j\beta d}+e^{j\beta d})$ and $\tilde I(d) = \frac{V^+}{Z_0}(e^{j\beta d}-e^{j\beta d})$ for the open-circuited line",
     r"the second exponential is $e^{-j\beta d}$ in both: $V^+(e^{j\beta d}+e^{-j\beta d}) = 2V^+\cos\beta d$, $\frac{V^+}{Z_0}(e^{j\beta d}-e^{-j\beta d}) = 2jY_0V^+\sin\beta d$",
     r"as printed the current would vanish everywhere; the results after the equal signs are right"),
    ("L31 slide 8", r"$I(d,t) = 2Y_0\lvert V^+\rvert\sin(\beta d)\sin(\omega t+\theta)$ on the open-circuited line",
     r"$I(d,t) = -2Y_0\lvert V^+\rvert\sin(\beta d)\sin(\omega t+\theta)$",
     r"$\text{Re}[2jY_0V^+\sin(\beta d)e^{j\omega t}]$ carries $j = e^{j\pi/2}$, the step that gives the minus sign in $V(d,t)$ on slide 5; amplitudes and nulls are unaffected, the direction of the instantaneous power flow is"),
    ("L31 slide 12 (figure labels and ink)", r"the three wavelengths are $\lambda_1, \lambda_2, \lambda_3$ in the figure and $\lambda_0, \lambda_2, \lambda_3$ in the ink, and the last two frequencies are both labelled $f_2$",
     r"with the slide's own formula $f_n = (2n+1)v_p/4\ell$, patterns (a), (b), (c) are $n = 0, 1, 2$",
     r"labels only: the inked values $4\ell$, $4\ell/3$, $4\ell/5$ and $v_p/4\ell$, $3v_p/4\ell$, $5v_p/4\ell$ are right"),
    ("L32 slide 2", r"\"At $z = l$, $Z_{in} = Z(l)$\"", r"at $d = \ell$ (corrected in ink)", r"the input is at $z = -\ell$; the formula is written in $d$"),
    ("L32 slide 8", r"\"If $\tan(\beta l)\lt0$, shorted TL is inductive; if $\tan(\beta l)\gt0$, shorted TL is capacitive\" on the open-stub slide",
     r"open TL in both lines", r"copied from slide 3; for a shorted line the signs are the other way round"),
    ("L32 slide 11 (ink)", r"$y(d) = 0.17+0.05j$ read off the chart for $z(d) = 7-0.5j$", r"$y = 1/(7-j0.5) = 0.142+j0.010$",
     r"a rough reading in the crowded corner of the chart: the inked point lies on $\lvert\Gamma\rvert = 0.71$, the circle through $z$ is $\lvert\Gamma\rvert = 0.751$"),
    ("L32 slide 15", r"\"$n = 0, 1, 2, \ldots$\" under $f_n = nv_p/2l$", r"$n = 1, 2, \ldots$ for a resonance; $n = 0$ is DC",
     r"at DC a shorted line is a short and an open line an open for any length, with no standing wave; the Lecture 31 deck (slides 13–14) has $n\ge1$"),
    ("L32 slide 20", r"\"An open TL stub of length $l$ is connected in series with C and $R_L$\", under the title \"Parallel network\"",
     r"the stub is in parallel with $C$, and that pair is in series with $R_L$ (the figure and the ink)",
     r"read as printed it is a different circuit, $R_L+1/j\omega C-jZ_0\cot\beta\ell$"),
    ("L33 slide 14", r"\"Determine $V_{L1}, V_{L2}, I_{L1}, I_{L2}, \langle P_{L1}\rangle, \langle P_{L1}\rangle$, and $Z_{in}$\"", r"$\langle P_{L1}\rangle, \langle P_{L2}\rangle$",
     r"a repeated subscript; the ink finds both, 1 W and 2 W"),
]
new_rows = "".join(f"| {a} | {b} | {c} | {d} |\n" for a, b, c, d in rows).replace('\\"', '"')
m = re.search(r"^\| L30 slide 8 \(in-class ink\)[^\n]*\n", P.s, flags=re.M)
assert m, "L30 slide 8 row not found"
row30 = m.group(0).replace("| L30 slide 8 (in-class ink) |", "| L30 slide 8 (ink) |")
P.s = P.s[:m.start()] + row30 + new_rows + P.s[m.end():]; P.n += 1
if "corrected in class (struck out and rewritten in the annotated deck)" in P.s:
    P.rep("corrected in class (struck out and rewritten in the annotated deck)", "corrected in ink (struck out and rewritten in the annotated deck)")
P.done()
print("all bookkeeping edits applied")
