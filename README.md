# DESI public data: EDR and DR1

Plain beamer slides that walk through the DESI public data releases:

- the two releases (EDR / Fuji and DR1 / Iron) and how to access them,
- the [desihub/tutorials](https://github.com/desihub/tutorials) repository,
- every value-added catalog (VAC) of DR1 (30) and EDR (16), one per slide, with documentation and data links,
- the ASTRA-DESI cosmic-web catalogs for EDR ([Zenodo 22694998](https://zenodo.org/records/22694998)) and DR1 ([Zenodo 22003899](https://zenodo.org/records/22003899)), which are non-official VACs,
- an example of environment science with the EDR, with figures from Zapata-Zuluaga et al. 2026 ([arXiv:2604.01456](https://arxiv.org/abs/2604.01456)).

Build:

```
python3 make_slides.py   # writes slides.tex from the VAC tables
tectonic slides.tex      # or xelatex / pdflatex
```

Only public information is used. Data and VAC acknowledgments: https://data.desi.lbl.gov/doc/acknowledgments/
