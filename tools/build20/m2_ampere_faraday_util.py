"""Shared helpers for the build-20 check scripts of five Midterm 2 questions
(current-slabs-ampere, nested-solenoids-lenz, vector-potential-sheet, parallel-plate-line-inductance,
moving-loop-gradient).

- load(topic, name, seed): run the question's server.py generate() exactly as tools/render_question.py does.
- question_svgs(topic, name, data): the <svg> blocks of the rendered question.html for that variant.
- site_svg(svg): make an SVG fit the site's figure rules (one line, text in currentColor).
- preview_png(svg, path): render a copy with real colours substituted for the CSS variables.
- Checker: PASS/FAIL bookkeeping with PrairieLearn's relabs rule |a - b| <= atol + rtol |b|.
"""
import importlib.util
import os
import random
import re
import sys

import numpy as np

PL = "/home/claude/akakrabz/pl-ece329"


def load(topic, name, seed):
    path = os.path.join(PL, "questions", topic, name, "server.py")
    spec = importlib.util.spec_from_file_location("server_" + name.replace("-", "_"), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(seed)
    np.random.seed(seed % (2**32 - 1))
    data = {"params": {}, "correct_answers": {}, "variant_seed": seed, "options": {}}
    mod.generate(data)
    return data


def rendered_html(topic, name, data):
    sys.path.insert(0, os.path.join(PL, "tools"))
    from mustache_lite import render  # noqa: E402
    html, _missing = render(open(os.path.join(PL, "questions", topic, name, "question.html")).read(), data)
    return html


def question_svgs(topic, name, data):
    html = rendered_html(topic, name, data)
    return re.findall(r"<svg\b.*?</svg>", html, flags=re.S)


def site_svg(svg):
    """One line, no blank lines; every <text> without a fill gets fill="currentColor"."""
    svg = re.sub(r"\s*\n\s*", " ", svg).strip()
    svg = re.sub(r"<text(?![^>]*\bfill=)", '<text fill="currentColor"', svg)
    return svg


COLOURS = {"currentColor": "#222222", "var(--accent)": "#284b63", "var(--accent2)": "#84a59d",
           "var(--hi)": "#d1495b", "var(--muted)": "#808080"}


def preview_png(svg, path, width=800):
    import subprocess
    s = svg
    for k, v in COLOURS.items():
        s = s.replace(k, v)
    if "xmlns=" not in s:
        s = s.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"', 1)
    subprocess.run(["rsvg-convert", "-w", str(width), "-b", "white", "-o", path], input=s.encode(), check=True)


def figure_block(svg, caption):
    block = f'<figure class="ece-fig">\n{site_svg(svg)}\n<figcaption>{caption}</figcaption>\n</figure>'
    assert "\n\n" not in block
    return block


class Checker:
    def __init__(self, name, seed):
        self.name, self.seed = name, seed
        self.n_pass = self.n_fail = 0
        print(f"check {name}, seed {seed}")

    def num(self, label, mine, pl, rtol, atol, ref="PrairieLearn"):
        ok = abs(mine - pl) <= atol + rtol * abs(pl)
        self._line(ok, f"{label}: mine = {mine:.6g}, {ref} = {pl:.6g} (rtol {rtol}, atol {atol})")

    def mc(self, label, mine_correct, pl_correct):
        ok = sorted(mine_correct) == sorted(pl_correct)
        self._line(ok, f"{label}: mine = {sorted(mine_correct)}, PrairieLearn = {sorted(pl_correct)}")

    def true(self, label, cond):
        self._line(bool(cond), label)

    def _line(self, ok, text):
        if ok:
            self.n_pass += 1
        else:
            self.n_fail += 1
        print(("PASS " if ok else "FAIL ") + text)

    def done(self):
        print(f"{self.n_pass} PASS, {self.n_fail} FAIL")
        sys.exit(1 if self.n_fail else 0)
