"""
Convert the slide sources (NN-*.md, MyST/jupytext) into notebooks (NN-*.ipynb).

Usage (with myst_env2 active):  python make_notebooks.py [NN-File.md ...]

* Each markdown cell starting with a "#"/"##"/"###" heading begins a new slide
  (RISE / nbconvert slideshow metadata); everything else continues the slide.
* Code cells tagged "hide-input" get their source collapsed in JupyterLab.
* Theorem/definition numbering follows the book ("N.%s").
"""

import re
import sys
from pathlib import Path

import jupytext

here = Path(__file__).parent
files = [Path(f) for f in sys.argv[1:]] or sorted(here.glob("[0-9][0-9]-*.md"))

for md in files:
    nb = jupytext.read(md)
    chap = int(md.name[:2])
    nb.metadata["numbering"] = {"enumerator": f"{chap}.%s"}
    for cell in nb.cells:
        src = cell.source.lstrip()
        if cell.cell_type == "markdown":
            # strip a leading "(label)=" line when looking for the heading
            first = re.sub(r"^\([^)]*\)=\s*\n", "", src)
            slide_type = "slide" if re.match(r"#{1,3} ", first) else "-"
        else:
            slide_type = "-"
            if "hide-input" in cell.metadata.get("tags", []):
                cell.metadata.setdefault("jupyter", {})["source_hidden"] = True
        cell.metadata["slideshow"] = {"slide_type": slide_type}
    out = md.with_suffix(".ipynb")
    jupytext.write(nb, out)
    print(f"wrote {out.name}: {len(nb.cells)} cells")
