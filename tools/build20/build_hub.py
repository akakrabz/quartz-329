#!/usr/bin/env python3
"""Build 20: hub pages for content/prairielearn/ and links to them from existing pages.

    python3 tools/build20/build_hub.py          # writes the hub and folder indexes, patches the guide and entry pages

Idempotent: the patches look for a marker before inserting.
"""
import os, re, yaml

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
C = os.path.join(ROOT, "content")
PL = os.path.join(C, "prairielearn")

FOLDERS = [  # (site folder, PL folder, heading, blurb, lectures)
    ("7-final", "final", "Final review: lines in steady state and the Smith chart",
     "The nine exam-style questions of Practice 9 and the Lecture 31–37 pools of Practice Exam 3.", "31–37"),
    ("6-midterm-3", "midterm3", "Midterm 3 exam-style",
     "The ten questions of Practice 8 and the pools of Practice Exam 2; also the Exam 3 pool of Practice Exam 3.", "21–30"),
    ("5-midterm-2", "midterm2", "Midterm 2 exam-style",
     "The nine questions of Practice 6 and the pools of Practice Exam 1; also the Exam 2 pool of Practice Exam 3.", "11–19"),
    ("1-electrostatics", "electrostatics", "Electrostatics",
     "Practice 1 (Exam 1 problems), Practice 2 (dielectrics and lossy capacitors) and the Lecture 1–11 concept checks of Practice 4.", "1–11"),
    ("2-magnetostatics", "magnetostatics", "Magnetostatics",
     "Practice 3 and the Lecture 12–15 concept checks of Practice 5.", "12–15"),
    ("3-waves", "waves", "Maxwell's equations and waves",
     "The Lecture 16–26 concept checks of Practices 5 and 7.", "16–26"),
    ("4-transmission-lines", "transmission-lines", "Transmission lines (transients)",
     "The Lecture 27–30 concept checks of Practice 7.", "27–30"),
]

# the 71 bullets of the guide's section 4, in order
GUIDE_ORDER = """conservative-field-analysis nonuniform-slab dielectric-interface coax-two-layer flux-through-plane
two-layer-parallel-plates sheet-between-grounded-plates dielectric-insertion lossy-capacitor-relaxation
ampere-coax-fields current-sheets-superposition solenoid-inductance-energy faraday-loop-emf
lorentz-force-work coulomb-null-point gauss-symmetry div-curl-classification potential-work-superposition
magnetic-boundary-conditions pn-junction-poisson conductor-shell-relaxation polarization-bound-charge
capacitor-plate-separation drude-lorentz-models
biot-savart-arcs ampere-symmetry-toroid rotating-rod-emf mutual-inductance-rl displacement-current-pec
magnetization-materials plane-wave-reading sheet-radiation-poynting
quickfire-mc current-slabs-ampere vector-potential-sheet nested-solenoids-lenz moving-loop-gradient
voltmeters-changing-flux parallel-plate-line-inductance pulse-on-the-move sheet-launches-waves
poynting-power-ledger phasor-conversion-power damped-wave-decoding good-conductor-skin-depth
polarization-handedness reflection-interface standing-wave-mirror line-parameters-waves
bounce-step-response pulse-snapshot-record two-line-junction
quickfire-mc-3 damped-wave-magnetic-medium power-against-depth two-component-wave transmitted-wave-work-back
parallel-plate-line-fields two-pulses-at-a-probe bounce-diagram-both-ends matched-source-pulse-echo
three-line-sections
quickfire-mc-final smith-chart-reading impedance-along-the-line vswr-slotted-line quarter-wave-complex-load
shunt-stub-admittance driven-line-power stub-resonances quarter-wave-section-source""".split()


def front(path):
    t = open(path).read()
    m = re.match(r"---\n(.*?)\n---\n", t, re.S)
    return yaml.safe_load(m.group(1))


pages = {}  # name -> (site folder, title, seed)
for sf, plf, *_ in FOLDERS:
    d = os.path.join(PL, sf)
    for fn in sorted(os.listdir(d)):
        if fn.endswith(".md") and fn != "index.md":
            fm = front(os.path.join(d, fn))
            m = re.search(r"seed (\d+)", fm.get("description", ""))
            pages[fn[:-3]] = (sf, fm["title"], m.group(1) if m else "?")
assert sorted(pages) == sorted(GUIDE_ORDER), set(GUIDE_ORDER) ^ set(pages)
N = len(pages)


def link(name, text=None):
    sf, title, _ = pages[name]
    return f"[[prairielearn/{sf}/{name}|{text or title}]]"


# ------------------------------------------------------------------ hub
hub = [
    "---",
    'title: "PrairieLearn worked variants"',
    f'description: "One randomly generated variant of each of the {N} PrairieLearn questions, solved step by step: the statement, the plan, every part worked, the answers, the traps and how the variants differ."',
    "tags: [prairielearn, worked-variant, practice]",
    'aliases: ["PL worked variants", "PrairieLearn solutions"]',
    "---",
    "",
    f"The [[0-toolkit/06-prairielearn-guide|PrairieLearn course]] on [pl.vops.ch](https://pl.vops.ch) has {N} randomized questions. "
    "Each page here takes **one variant** of one question (the seed is in the page's heading), writes the statement out in full and solves it the way you would on paper. "
    "Your own variant will have other numbers and sometimes another case; each page ends with a section on what changes between variants.",
    "",
    "> [!tip] How to use these pages",
    "> 1. Open the question on PrairieLearn and try your own variant first.",
    "> 2. Stuck, or wrong after a try? Read the matching page here up to the step you were missing, then go back to your numbers.",
    "> 3. After **Save & Grade**, compare your route with the page's *Traps* section, then ask for a **New variant** and do it without the page.",
    "",
    "Every number on these pages was recomputed by a separate script (`tools/build20/checks/`) and compared with PrairieLearn's own answer for that seed.",
    "",
]
for sf, plf, head, blurb, lec in FOLDERS:
    names = [n for n in GUIDE_ORDER if pages[n][0] == sf]
    hub.append(f"## [[prairielearn/{sf}/index|{head}]] (Lectures {lec})")
    hub.append("")
    hub.append(blurb)
    hub.append("")
    for n in names:
        hub.append(f"- {link(n)}")
    hub.append("")
open(os.path.join(PL, "index.md"), "w").write("\n".join(hub))

for sf, plf, head, blurb, lec in FOLDERS:
    names = [n for n in GUIDE_ORDER if pages[n][0] == sf]
    out = [
        "---",
        f'title: "{head}"',
        f'description: "Worked variants of the {len(names)} PrairieLearn questions in questions/{plf}/ (Lectures {lec})."',
        "tags: [prairielearn, worked-variant]",
        "---",
        "",
        f"{blurb} One worked variant per question; the hub is [[prairielearn/index|PrairieLearn worked variants]].",
        "",
        "| question | PrairieLearn name | seed |",
        "|---|---|---|",
    ]
    for n in names:
        out.append(f"| {link(n).replace('|', chr(92) + '|')} | `{n}` | {pages[n][2]} |")
    out.append("")
    open(os.path.join(PL, sf, "index.md"), "w").write("\n".join(out))

# ------------------------------------------------------------------ the guide: one link per question note
gp = os.path.join(C, "0-toolkit", "06-prairielearn-guide.md")
g = open(gp).read()
if "prairielearn/index" not in g:
    lines = g.split("\n")
    s4 = lines.index("## 4. The questions, and how to approach them")
    s5 = lines.index("## 5. A way to use it for a review")
    k = 0
    for i in range(s4, s5):
        if lines[i].startswith("- **"):
            lines[i] = lines[i].rstrip() + f" *Worked variant:* {link(GUIDE_ORDER[k], 'seed ' + pages[GUIDE_ORDER[k]][2])}."
            k += 1
    assert k == N, k
    # the sentence after the section heading
    j = s4 + 2
    lines.insert(j + 1, "")
    lines.insert(j + 2, f"Each note ends with a link to a **worked variant**: one variant of that question solved step by step on this site. All {N} are listed on [[prairielearn/index|PrairieLearn worked variants]].")
    g = "\n".join(lines)
    g = g.replace("and a short note on how to approach each of the 71 questions.",
                  "a short note on how to approach each of the 71 questions, and a link to a worked variant of each.")
    open(gp, "w").write(g)

# ------------------------------------------------------------------ final's entry, home page, toolkit index
fp = os.path.join(C, "exams", "final.md")
f = open(fp).read()
if "prairielearn/7-final" not in f:
    old = "For more on the three midterm questions: **Practice 1** (Exam 1 problems), **Practice Exam 1** (Midterm 2) and **Practice Exam 2** (Midterm 3)."
    assert old in f
    f = f.replace(old, old + " One variant of each of the nine Lecture 31–37 questions is worked step by step under [[prairielearn/7-final/index|Final review: worked variants]].")
    open(fp, "w").write(f)

hp = os.path.join(C, "index.md")
h = open(hp).read()
if "prairielearn/index" not in h:
    anchor = "\n### Cross-cutting\n"
    assert anchor in h
    h = h.replace(anchor, f"\n### [[prairielearn/index|PrairieLearn worked variants]] — one per question\nOne randomly generated variant of each of the {N} [[0-toolkit/06-prairielearn-guide|PrairieLearn]] questions, solved step by step, with the traps and what changes between variants: [[prairielearn/7-final/index|final review]] · [[prairielearn/6-midterm-3/index|Midterm 3 exam-style]] · [[prairielearn/5-midterm-2/index|Midterm 2 exam-style]] · [[prairielearn/1-electrostatics/index|electrostatics]] · [[prairielearn/2-magnetostatics/index|magnetostatics]] · [[prairielearn/3-waves/index|waves]] · [[prairielearn/4-transmission-lines/index|transmission lines]].\n" + anchor)
    open(hp, "w").write(h)

tp = os.path.join(C, "0-toolkit", "index.md")
t = open(tp).read()
if "prairielearn/index" not in t:
    old = "and how to approach each question."
    assert old in t
    t = t.replace(old, "and how to approach each question; every question has a [[prairielearn/index|worked variant]].", 1)
    open(tp, "w").write(t)
print("hub written:", N, "pages")
