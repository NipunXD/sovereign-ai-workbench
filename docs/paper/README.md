# Research paper

`paper.tex` is an IEEEtran conference paper; `refs.bib` holds the references.

Build locally with [tectonic](https://tectonic-typesetting.github.io):

    tectonic -X compile paper.tex

or upload this folder (`paper.tex`, `refs.bib`, `figs/`) to Overleaf.

`make_figures.py` regenerates the two charts in `figs/` from the measured values.
