"""Shared helpers for the four transmission-line worked-variant checks (line-parameters-waves, bounce-step-response,
pulse-snapshot-record, two-line-junction).

- load(): run the question's generate() exactly as pl-ece329/tools/render_question.py does.
- shown(): which options PrairieLearn displays for the variant (pl-checkbox / pl-multiple-choice sample and shuffle),
  emulated with the real PrairieLearn element code through pl-ece310/tools/plsim.py, if it is available.
- check / check_bool: one PASS/FAIL line per quantity, PrairieLearn "relabs" rule |a - b| <= atol + rtol |b|.
- SVG helpers for the bounce diagrams and snapshot plots (currentColor and the site's CSS variables only),
  and render_png() to look at a figure with real colours substituted.
"""
import html
import importlib.util
import os
import random
import re
import subprocess
import sys

import numpy as np

PL = "/home/claude/akakrabz/pl-ece329"
FIGDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figs")
os.makedirs(FIGDIR, exist_ok=True)

FAILS = [0]


def load(topic_name, seed):
    qdir = f"{PL}/questions/{topic_name}"
    spec = importlib.util.spec_from_file_location("server_" + topic_name.replace("/", "_").replace("-", "_"),
                                                  f"{qdir}/server.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(seed)
    np.random.seed(seed % (2**32 - 1))
    data = {"params": {}, "correct_answers": {}, "variant_seed": seed, "options": {}}
    mod.generate(data)
    return data["params"], data["correct_answers"]


def shown(topic_name, seed):
    """{answers-name: [(key, correct, text)]} as PrairieLearn's elements would display them, or None."""
    try:
        sys.path.insert(0, "/home/claude/akakrabz/pl-ece310/tools")
        import plsim  # noqa: E402
        q = plsim.Question(topic_name, course_dir=PL)
        v = q.generate(seed=seed)
    except Exception as exc:                       # pragma: no cover
        print("note: PrairieLearn element emulation not available:", exc)
        return None
    out = {}
    for k, val in v.params.items():
        if isinstance(val, list) and val and isinstance(val[0], dict) and "key" in val[0]:
            ta = v.true_answer.get(k)
            corr = {a["key"] for a in ta} if isinstance(ta, list) else {ta.get("key")}
            out[k] = [(a["key"], a["key"] in corr, html.unescape(re.sub(r"\s+", " ", a["html"]).strip())) for a in val]
    return out


def check(label, mine, pl, rtol=0.01, atol=1e-6):
    ok = abs(mine - pl) <= atol + rtol * abs(pl)
    FAILS[0] += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {label}: mine = {mine:.6g}, PrairieLearn = {pl:.6g}")
    return ok


def check_bool(label, ok):
    FAILS[0] += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {label}")
    return ok


def finish():
    print(f"\n{'ALL PASS' if FAILS[0] == 0 else str(FAILS[0]) + ' FAIL(S)'}")
    sys.exit(1 if FAILS[0] else 0)


# ------------------------------------------------------------------------------------------- SVG helpers
FONT = "font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif"
MATHF = "font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic"


def svg_open(w, h, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-label="{label}" style="{FONT};font-size:13px;max-width:100%;height:auto">'
            '<defs><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" '
            'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>')


def line(x1, y1, x2, y2, stroke="currentColor", w=1.4, dash=None, arrow=False, opacity=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = ' marker-end="url(#ahs)"' if arrow else ""
    o = f' opacity="{opacity}"' if opacity is not None else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{w}"'
            f'{d}{m}{o} stroke-linecap="round"/>')


def text(x, y, s, size=12, anchor="middle", fill="currentColor", math=False, weight=None):
    st = f"font-size:{size}px;" + (MATHF + ";" if math else "") + (f"font-weight:{weight};" if weight else "")
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{fill}" style="{st}">{s}</text>'


def circle(cx, cy, r, fill="var(--hi)"):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="none"/>'


def poly(xs, ys, stroke="currentColor", w=2.0, fill="none", opacity=None):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys))
    o = f' opacity="{opacity}"' if opacity is not None else ""
    return (f'<polyline points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"{o} '
            'stroke-linejoin="round" stroke-linecap="round"/>')


def sub(a, b):
    return f'{a}<tspan baseline-shift="sub" style="font-size:9px">{b}</tspan>'


def figure(name, svg, caption):
    block = f'<figure class="ece-fig">\n{svg}\n<figcaption>{caption}</figcaption>\n</figure>'
    block = "\n".join(l for l in block.splitlines() if l.strip())
    path = os.path.join(FIGDIR, name + ".html")
    with open(path, "w") as f:
        f.write(block + "\n")
    render_png(svg, os.path.join(FIGDIR, name + ".png"))
    return block


COLOURS = {"var(--accent)": "#2b6cb0", "var(--accent2)": "#2f855a", "var(--hi)": "#c53030",
           "var(--muted)": "#718096", "var(--paper)": "#ffffff", "currentColor": "#1a202c", "context-stroke": "#1a202c"}


def render_png(svg, png):
    s = svg
    for k, v in COLOURS.items():
        s = s.replace(k, v)
    s = s.replace('fill="#1a202c"/></marker>', 'fill="#1a202c"/></marker>')
    tmp = png[:-4] + ".tmp.svg"
    with open(tmp, "w") as f:
        f.write(s)
    subprocess.run(["rsvg-convert", "-b", "white", "-z", "1.6", "-o", png, tmp], check=True)
    os.remove(tmp)


# ------------------------------------------------------------------------------------------- line simulation
def moc_cascade(Zs, Ns, Rg, RL, vs, nsteps):
    """My own exact time-stepping of lossless lines in cascade (method of characteristics).

    Section i has impedance Zs[i] and Ns[i] cells; one cell per time step. On each section F[i][k] is the forward
    wave at node k and B[i][k] the backward wave there; V = F + B and Z I = F - B. Every step the waves shift one
    node, then the terminal and junction nodes are solved from the circuit laws alone:
        z = 0:      V + Rg I = vs(n)   (KVL through the source resistance)
        junction:   V and I the same on both sides
        load:       V = RL I, or I = 0 (RL None, open), or V = 0 (RL 0, short)
    No reflection or transmission coefficient is used. Returns a function V_I(section, node, step) over the history.
    """
    M = len(Zs)
    F = [np.zeros(N + 1) for N in Ns]
    B = [np.zeros(N + 1) for N in Ns]
    histV = np.zeros((nsteps + 1, M, max(Ns) + 1))
    histI = np.zeros_like(histV)
    for n in range(nsteps + 1):
        if n > 0:
            for i in range(M):
                F[i][1:] = F[i][:-1].copy()
                B[i][:-1] = B[i][1:].copy()
        # generator node: unknown F[0][0]; V = F + B, I = (F - B)/Z ; V + Rg I = vs
        Z = Zs[0]
        b = B[0][0]
        # (F + b) + Rg (F - b)/Z = vs  ->  F (1 + Rg/Z) = vs - b + Rg b / Z
        F[0][0] = (vs(n) - b + Rg * b / Z) / (1 + Rg / Z)
        # junction nodes: unknowns B[i][N_i] (back on left section) and F[i+1][0]
        for i in range(M - 1):
            a, c = F[i][-1], B[i + 1][0]
            Za, Zb = Zs[i], Zs[i + 1]
            # a + x = y + c ;  (a - x)/Za = (y - c)/Zb
            A = np.array([[1.0, -1.0], [-1.0 / Za, -1.0 / Zb]])
            rhs = np.array([c - a, -a / Za - c / Zb])
            B[i][-1], F[i + 1][0] = np.linalg.solve(A, rhs)
        # load node: unknown B[-1][-1]
        a, Z = F[-1][-1], Zs[-1]
        if RL is None:            # I = 0 -> a - x = 0
            B[-1][-1] = a
        elif RL == 0:             # V = 0
            B[-1][-1] = -a
        else:                     # a + x = RL (a - x)/Z
            B[-1][-1] = a * (RL / Z - 1) / (RL / Z + 1)
        for i in range(M):
            histV[n, i, :Ns[i] + 1] = F[i] + B[i]
            histI[n, i, :Ns[i] + 1] = (F[i] - B[i]) / Zs[i]
    return histV, histI
