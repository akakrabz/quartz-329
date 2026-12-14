"""Replace each line 'FIG:<name>' of a page by the figure block figs/<name>.html (used once per page build)."""
import os
import sys

page = sys.argv[1]
figdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figs")
out = []
for ln in open(page).read().split("\n"):
    if ln.startswith("FIG:"):
        out.append(open(os.path.join(figdir, ln[4:].strip() + ".html")).read().rstrip("\n"))
    else:
        out.append(ln)
open(page, "w").write("\n".join(out))
