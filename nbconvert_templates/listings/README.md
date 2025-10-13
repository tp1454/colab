Custom nbconvert LaTeX template that renders code cells using the LaTeX `listings` package instead of Pygments/fancyvrb.

Usage:

jupyter nbconvert \
  --to latex \
  --template /home/tp_ubuntu/colab/nbconvert_templates/listings \
  /path/to/notebook.ipynb

Notes:
- Ensure your TeX has `listings` and `xcolor` packages.
- If you need line breaking or specific styling, edit `index.tex.j2`.
