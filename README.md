# Slides for *A Practical and Computational Introduction to Mathematical Cryptography*

These are slides for teaching from [*A Practical and Computational Introduction to Mathematical Cryptography*](https://luisfinotti.org/pcimc/) by Luís Finotti, the textbook for CYBR 201 ([book source](https://github.com/lrfinotti/pcimc2)). There is one Jupyter notebook for each of chapters 1–17. Each one follows its chapter in a shorter, presentation style. All theorems, definitions, propositions, algorithms and longer code blocks are kept, numbered as in the book.

## Contents

- `NN-*.ipynb`: the slide notebooks, saved without outputs so they can be run live in class.
- `NN-*.md`: the MyST Markdown source of each notebook, paired with it by [jupytext](https://jupytext.readthedocs.io/).
- `make_notebooks.py`: rebuilds a notebook from its source and adds the slide metadata:
  ```bash
  python make_notebooks.py 17-AES.md
  ```
- `images/`, `ref.bib`: figures and references used by the slides.

## Requirements

- [SageMath](https://www.sagemath.org/) (or [passagemath](https://github.com/passagemath/passagemath)) with its Jupyter kernel: the code cells use Sage.
- [jupyterlab-myst](https://github.com/jupyter-book/jupyterlab-myst): JupyterLab needs it to display the theorem, definition and algorithm boxes.
- Optional: [jupyterlab-rise](https://github.com/jupyterlab-contrib/rise) to present the notebooks as slideshows. Each heading starts a new slide.
