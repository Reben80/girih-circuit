# Girih Circuit

A self-study textbook that leads from high-school geometry to the paper *When short-span girih circuits fail to tile* by Dr. Rebin Muhammad (Montgomery College), written in [PreTeXt](https://pretextbook.org).

**Read it online:** https://reben80.github.io/girih-study-guide/

Seven foundation chapters (polygons, the golden ratio, vectors, complex numbers, groups, rings, tilings) come first, with definitions, proofs, examples, and problems with hints and solutions. Then the paper is explained section by section.

## What is here

| Path | Contents |
| --- | --- |
| `source/` | The text, one PreTeXt file per chapter |
| `assets/figures/` | Figures, SVG for the website and PDF for print |
| `assets/downloads/` | The PDF, and a zip with its LaTeX source and figures |
| `scripts/` | Python that computes and draws every figure |
| `publication/` | Settings for the website and the PDF |

## Build it yourself

    pip install -r requirements.txt
    pretext build web      # website, in output/web
    pretext build print    # PDF, in output/print (needs a LaTeX installation)
    pretext build latex    # LaTeX source, in output/latex

To redraw the figures: `pip install numpy shapely matplotlib`, then `python scripts/figs.py`.

## Publishing

Each push to `main` rebuilds the website and publishes it with GitHub Pages. The files in `assets/downloads/` are not rebuilt automatically. After changing the text, build `print` and `latex` again and replace them.
