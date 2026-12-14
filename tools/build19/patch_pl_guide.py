"""Build 19 of quartz-329: the PrairieLearn guide and the final's entry learn about the final set added to pl-ece329."""
import io
import sys

ROOT = sys.argv[1]


def ed(path, pairs):
    p = f"{ROOT}/{path}"
    s = io.open(p, encoding="utf-8").read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:70], s.count(a))
        s = s.replace(a, b)
    io.open(p, "w", encoding="utf-8", newline="\n").write(s)


P9 = r"""### Practice 9 · Final review (also the pools of Practice Exam 3)

Nine exam-style questions on lines in sinusoidal steady state and the Smith chart, followed by three or four questions from each midterm block (their notes are under Practices 1, 6 and 8 above). Have a printed Smith chart next to you: do each problem on the chart first, then check by formula. Answers worked on the chart are accepted within about 3%.

- **Final quick-fire: six short multiple-choice items** (Lectures 31–37). Six one-relation items drawn from sixteen: $\Gamma$ at a distance, a quarter-wave and a half-wave line, $y$ from $z$, a VSWR, the absorbed fraction, the nearest maximum, a matching section, a stub of $\lambda/8$ or $3\lambda/8$, a resonance, a turn on the chart, a landmark of the chart, the spacing of the pattern, the wave launched by a matched source, the impedance at an extreme, and the power. Write the relation down before reading the choices.
- **Reading a Smith chart** (Lectures 34–36). The question draws the chart. Read $r$ on the circle through the point and $x$ on the arc through it, then multiply by $Z_0$. The dashed circle crosses the right-hand axis at the VSWR. Draw the radius out to the rim for the two scales. The admittance is straight across the centre; a move toward the generator is clockwise by $720^\circ\cdot d/\lambda$. The nearest voltage maximum is the clockwise distance to the right-hand axis.
- **Carrying an impedance along a line** (Lectures 34–35). The question goes either way, so read first which end is known. Normalize, find $\Gamma$, keep its magnitude and change its angle by $720^\circ\cdot\ell/\lambda$: down (clockwise) toward the generator, up (counter-clockwise) back to the load. Fold the angle into $-180^\circ$ to $180^\circ$, turn it back into $z$, un-normalize. If the length is in centimetres, find $\lambda = v/f$ first. A line longer than $\lambda/2$ just goes round more than once.
- **An unknown load from a standing-wave measurement** (Lectures 36–37). Two minima give $\lambda$; the ratio of the two readings is the VSWR and gives $\lvert\Gamma_L\rvert$. The first minimum fixes the angle, $\theta = 720^\circ\cdot d_{\min}/\lambda - 180^\circ$; a minimum nearer than $\lambda/4$ means a capacitive load. The nearest maximum is a quarter wave from the minimum, on the side that stays between 0 and $\lambda/2$. $\lvert V^+\rvert$ is the average of the two readings, and the power is $V_{\max}V_{\min}/2Z_0$.
- **Matching a complex load with a quarter-wave section** (Lectures 36–37). Find $\Gamma_L$, then $d_{\max}$ from its angle taken between $0^\circ$ and $360^\circ$, and $d_{\min}$ a quarter wave away. The line impedance there is $Z_0S$ or $Z_0/S$, and $Z_q$ is the geometric mean of that and $Z_0$. An inductive load meets a maximum first. In the statements keep three pieces of line apart: the load side (still mismatched), the section (VSWR $\sqrt S$), the generator side (flat).
- **A loaded line and a stub in parallel** (Lectures 32, 35). Work in admittances from the start: the input admittance of line 1 is one over its input impedance (the opposite point on the chart); the stub's is $-j\cot\beta\ell$ if shorted and $j\tan\beta\ell$ if open. Add, invert, multiply by $Z_0$. To make the input real the stub must supply $-b_1$; take the smallest positive length.
- **A driven line and its power** (Lectures 35, 37). Replace the line and its load by $Z_{\text{in}}$ and solve the series circuit at the source. The power is $\tfrac12\lvert\tilde I_{\text{in}}\rvert^2\,\text{Re}\,Z_{\text{in}}$ (peak phasors), and the lossless line passes all of it to the load. Compare it with the available power $\lvert\tilde V_g\rvert^2/8R_g$. Then $\lvert V^+\rvert$ from the power formula, and the load's voltage and current from $\lvert1+\Gamma_L\rvert$ and $\lvert Z_L\rvert$.
- **A stub as a circuit element** (Lectures 31–32). $\beta\ell = 360^\circ\cdot\ell f/v$, then $jZ_0\tan\beta\ell$ (shorted) or $-jZ_0\cot\beta\ell$ (open); the sign of $X$ says inductor or capacitor. Find $f_0 = v/4\ell$ first: every special frequency is a multiple of it. In series with a resistor, the stub stops the current where its input is an open circuit. For the resonator, like ends need half wavelengths and unlike ends odd quarter wavelengths.
- **A quarter-wave section between a source and a resistor** (Lectures 33, 37). $Z_{\text{in}} = Z_q^2/R_L$, then a divider. Across the section $\lvert\tilde V_L\rvert = Z_q\lvert\tilde I_{\text{in}}\rvert$ and $\lvert\tilde I_L\rvert = \lvert\tilde V_{\text{in}}\rvert/Z_q$, with the load voltage a quarter cycle behind. The most power flows when $Z_{\text{in}} = R_g$. At twice the frequency the section is a half wave, so $Z_{\text{in}} = R_L$.
- *Pools in Practice Exam 3:* six zones on Lectures 31–37 (chart reading or carrying an impedance; the standing-wave measurement; one of the two quarter-wave problems; the stub in parallel or the stub as an element; the driven line; the quick-fire set), then one problem from each of an Exam 1 pool (the four FA26 Exam 1 families and the charge sheet between plates), an Exam 2 pool (current slabs, nested solenoids, the voltmeters, the moving loop, the pulsed sheet) and an Exam 3 pool (the damped wave, the two-component wave, the transmitted wave, the bounce diagram, the three sections).

## 5. A way to use it for a review
"""

ed("content/0-toolkit/06-prairielearn-guide.md", [
    ("the ten assessments and the exam each belongs to, and a short note on how to approach each of the 62 questions.",
     "the twelve assessments and the exam each belongs to, and a short note on how to approach each of the 71 questions."),
    ("| Practice Exam 1 · Midterm 2 practice exam | five problems drawn from pools, **75-minute timer** |",
     "| Practice 9 · Final review | nine exam-style problems on lines in sinusoidal steady state and the Smith chart, then three or four problems from each midterm block | 31–37, then 1–30 | [[exams/final\\|Final exam]], untimed |\n"
     "| Practice Exam 1 · Midterm 2 practice exam | five problems drawn from pools, **75-minute timer** |"),
    ("| Practice Exam 2 · Midterm 3 practice exam | five problems drawn from pools, **75-minute timer** | 21–30 | [[exams/midterm-3\\|Midterm 3]], timed, last |\n",
     "| Practice Exam 2 · Midterm 3 practice exam | five problems drawn from pools, **75-minute timer** | 21–30 | [[exams/midterm-3\\|Midterm 3]], timed, last |\n"
     "| Practice Exam 3 · Final practice exam | nine problems drawn from pools: six on Lectures 31–37 and one from each midterm block; **180-minute timer** | 1–37 | [[exams/final\\|Final exam]], timed, last |\n"),
    ("**The two practice exams** are set up like a real exam:", "**The two midterm practice exams** are set up like a real exam:"),
    ("Afterwards compare its draws with the [[0-toolkit/09-midterm-3-summary#10-the-traps-that-cost-the-most-points|Midterm 3 traps list]].\n",
     "Afterwards compare its draws with the [[0-toolkit/09-midterm-3-summary#10-the-traps-that-cost-the-most-points|Midterm 3 traps list]].\n"
     "- **Practice Exam 3** (final). Nine problems in the split of the student's note: six from the Lecture 31–37 questions of Practice 9 and one from each of an Exam 1, an Exam 2 and an Exam 3 pool, with the same 20, 14 and 8 points. The 180-minute timer is an assumption, because the length of the real final is not in the course folder. Take it with a printed Smith chart, a ruler and a compass. Afterwards compare its draws with the [[0-toolkit/10-final-summary#5-the-traps|traps for Lectures 31–37]].\n"),
    ("## 5. A way to use it for a review\n", P9),
    ("**For the final** ([[exams/final#where-to-practise|Final exam]]): nothing on the server covers Lectures 31–37, which the student's note gives six of the nine questions. For the three questions from the midterms, one timed run of each is enough: Practice 1 (the Exam 1 problems), Practice Exam 1 (Midterm 2) and Practice Exam 2 (Midterm 3). The Smith-chart practice is on the site: practice sets 34–37 and the [[exams/final-practice|practice final]].",
     "**For the final** ([[exams/final#where-to-practise|Final exam]]): work **Practice 9** untimed, one variant of each of its nine Lecture 31–37 questions with a printed Smith chart, and redo the ones you missed with **New variant** until one is right first try. Its last three zones are the midterm blocks; for more of those, Practice 1 (the Exam 1 problems), Practice Exam 1 (Midterm 2) and Practice Exam 2 (Midterm 3). Then **Practice Exam 3**, timed, last. The printed Smith-chart practice is on the site: practice sets 34–37 and the [[exams/final-practice|practice final]]."),
])
ed("content/exams/final.md", [
    ("- **PrairieLearn** ([[0-toolkit/06-prairielearn-guide#5-a-way-to-use-it-for-a-review|guide]]): the server has nothing for Lectures 31 onward. For the three midterm questions: **Practice 1** (Exam 1 problems), **Practice Exam 1** (Midterm 2) and **Practice Exam 2** (Midterm 3), one timed run each at most.",
     "- **PrairieLearn** ([[0-toolkit/06-prairielearn-guide#practice-9--final-review-also-the-pools-of-practice-exam-3|guide]]): **Practice 9 · Final review** has nine randomized exam-style questions on Lectures 31–37, one for each of the types A to F above and for the stub and quarter-wave types of past Exam 3 papers, followed by a few questions from each midterm block; **Practice Exam 3** is a timed practice final of nine problems in the note's split (its 180-minute timer is an assumption). Both were added on December 12. For more on the three midterm questions: **Practice 1** (Exam 1 problems), **Practice Exam 1** (Midterm 2) and **Practice Exam 2** (Midterm 3)."),
])
ed("HOWTO-ece329.md", [
    ("## 6. What's here (build 18, 2026-12-05 —", "## 6. What's here (build 19, 2026-12-12 — the PrairieLearn guide and the final's entry describe the final set added to the PrairieLearn course; build 18, 2026-12-05 —"),
    ("- **Build 18 (December 5; review pages for the final):**",
     "- **Build 19 (December 12; PrairieLearn final set):** no new pages. The PrairieLearn course (`pl-ece329`) gained nine exam-style questions on Lectures 31–37 (`questions/final/`), "
     "Practice 9 (final review) and Practice Exam 3 (timed practice final, nine problems in the 6-and-3 split; the 180-minute timer is an assumption). "
     "`0-toolkit/06-prairielearn-guide.md` now lists the twelve assessments, has a section for Practice 9 with a note on each of the nine questions and the pools of Practice Exam 3, "
     "and its review recipe for the final uses them; `exams/final.md` (Where to practise) no longer says the server has nothing for Lectures 31 onward. "
     "The questions' own checks are in the PrairieLearn course (`tools/checks/`, built on `_ssline.py`).\n"
     "- **Build 18 (December 5; review pages for the final):**"),
])
print("patched")
