#!/usr/bin/env python3
"""Shared plumbing for the build-20 check scripts of the five Smith-chart pages in content/prairielearn/7-final/
(smith-chart-reading, impedance-along-the-line, vswr-slotted-line, quarter-wave-complex-load, shunt-stub-admittance).

- load_variant(): run the question's server.py generate() exactly as pl-ece329/tools/render_question.py does.
- tolerances(): the rtol/atol of every <pl-number-input> in the question's question.html (comparison="relabs":
  a value passes if it is within atol absolutely or within rtol relatively).
- Checker: one PASS/FAIL line per quantity, exit code 1 on any FAIL.
- put_figures(): with --write-figs, put each figure on the line after its "<!-- fig: key -->" marker in the page;
  without it, assert that the page already holds exactly the figure the script builds.
Nothing here solves a question: the solving is in each check script, by its own route.
"""
import importlib.util
import os
import random
import re
import sys

import numpy as np

PL = "/home/claude/akakrabz/pl-ece329"
SITE = "/home/claude/akakrabz/quartz-329"


def load_variant(topic, name, seed):
    qpath = os.path.join(PL, "questions", topic, name)
    spec = importlib.util.spec_from_file_location(f"server_{name.replace('-', '_')}", os.path.join(qpath, "server.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(seed)
    np.random.seed(seed % (2**32 - 1))
    data = {"params": {}, "correct_answers": {}, "variant_seed": seed, "options": {}}
    mod.generate(data)
    return data["params"], data["correct_answers"]


def tolerances(topic, name, params):
    html = open(os.path.join(PL, "questions", topic, name, "question.html")).read()
    html = re.sub(r"\{\{params\.(\w+)\}\}", lambda m: str(params[m.group(1)]), html)
    tol = {}
    for m in re.finditer(r"<pl-number-input([^>]*)>", html):
        a = dict(re.findall(r'([\w-]+)="([^"]*)"', m.group(1)))
        tol[a["answers-name"]] = (float(a.get("rtol", "0.01")), float(a.get("atol", "1e-8")))
    return tol


class Checker:
    def __init__(self, name, seed, ca, tol):
        self.name, self.seed, self.ca, self.tol = name, seed, ca, tol
        self.n_pass = self.n_fail = 0
        print(f"# {name}, seed {seed}")

    def _line(self, ok, msg):
        print(("PASS " if ok else "FAIL ") + msg)
        if ok:
            self.n_pass += 1
        else:
            self.n_fail += 1

    def num(self, key, mine, label=""):
        """compare my value with PrairieLearn's answer `key` within the question's own tolerance"""
        pl = float(self.ca[key])
        rtol, atol = self.tol[key]
        ok = abs(mine - pl) <= atol or abs(mine - pl) <= rtol * abs(pl)
        self._line(ok, f"{key:6s} mine = {mine:.6g}  PL = {pl:.6g}  (rtol {rtol:g}, atol {atol:g}) {label}")

    def page(self, label, mine, shown, tol):
        """a number printed on the page (rounded) against the exact value"""
        ok = abs(mine - shown) <= tol
        self._line(ok, f"page   {label}: exact {mine:.6g}, page shows {shown:g} (within {tol:g})")

    def mc(self, key, choices, mine_key, label=""):
        right = [c["key"] for c in choices if c["correct"] == "true"]
        self._line(right == [mine_key], f"{key:6s} my choice = {mine_key!r}, PL marks {right!r} {label}")

    def truth(self, key, facts, mine):
        """select-all pool: my verdict for every statement id against PL's"""
        for f in facts:
            ok = (f["correct"] == "true") == mine[f["id"]]
            self._line(ok, f"{key} [{f['id']}] mine = {mine[f['id']]}, PL = {f['correct']}")

    def ok(self, cond, msg):
        self._line(bool(cond), msg)

    def finish(self):
        print(f"# {self.n_pass} PASS, {self.n_fail} FAIL")
        sys.exit(1 if self.n_fail else 0)


def put_figures(chk, page, figs):
    """figs: {key: figure_html}. The page has '<!-- fig: key -->' on the line before each figure."""
    write = "--write-figs" in sys.argv
    lines = open(page).read().split("\n")
    for key, html in figs.items():
        mark = f"<!-- fig: {key} -->"
        idx = [i for i, l in enumerate(lines) if l.strip() == mark]
        if len(idx) != 1:
            chk.ok(False, f"figure {key}: marker found {len(idx)} times in {os.path.basename(page)}")
            continue
        i = idx[0]
        has = i + 1 < len(lines) and lines[i + 1].startswith('<figure class="ece-fig">')
        if write:
            if has:
                lines[i + 1] = html
            else:
                lines.insert(i + 1, html)
        else:
            chk.ok(has and lines[i + 1] == html, f"figure {key}: the page holds the figure this script builds")
    if write:
        open(page, "w").write("\n".join(lines))
        print(f"# wrote {len(figs)} figure(s) into {page}")
