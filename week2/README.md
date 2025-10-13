# JOT LaTeX Template — Human‑Readable Guide

This folder contains a working example of the Journal of Object Technology (JOT) LaTeX template using `jot.cls`.

Use this guide to set up, compile, and customize your manuscript quickly.

## What’s here

- `main.tex` — Example manuscript showing how to use the template
- `jot.cls` — JOT document class (place this next to your main `.tex`)
- `bibliography.bib` — Sample BibTeX database
- `figures/` — Example images referenced in the document
- `logo/` — JOT logo assets (used by the template)

## Requirements

- A recent LaTeX distribution (TeX Live 2023+ or MiKTeX)
- Common packages (usually included): `graphicx`, `xcolor`, `hyperref`, `listings`, `multirow`
- Recommended: `latexmk` (automates compile steps)

## Compile

Minimal compile sequence (BibTeX):

```bash
pdflatex main
bibtex main
pdflatex main
pdflatex main
```

Or with latexmk:

```bash
latexmk -pdf -interaction=nonstopmode main.tex
```

Output: `main.pdf`

## Start a new paper

- Copy `jot.cls` and use it in your main file:

```tex
\documentclass[lineno]{jot} % remove [lineno] for camera-ready
```

- Set metadata that JOT provides after acceptance (fill at camera‑ready time):

```tex
\jotdetails{
  volume=vv,
  number=nn,
  articleno=aa,  % a1, a2, ... for regular; e1 for editorials
  year=yyyy,
  license=ccbyncnd % ccby | ccbynd | ccbyncnd
}
```

- Choose article type:

```tex
\articletype{regular} % or {editorial}
```

## Title, authors, affiliations

- Title:

```tex
\title{Your Title}
```

- Authors (use matching superscript symbols for affiliations; omit if all share the same affiliation):

```tex
\author[$\ast$]{First Author}
\author[$\dagger$]{Second Author}
```

- Affiliations (symbols must match authors):

```tex
\affil[$\ast$]{University, City, Country}
\affil[$\dagger$]{Institute, City, Country}
```

- Running head (required, not auto-generated):

```tex
\runningtitle{Short Title}
% one author
% \runningauthor{Lastname}
% two authors
% \runningauthor{Lastname1 and Lastname2}
% more than two authors
\runningauthor{Lastname1 \textit{et al.}}
```

- Produce heading:

```tex
\maketitle
\urlstyle{rm}
```

## Abstract and keywords

```tex
\begin{abstract}
Your abstract text.
\end{abstract}

\keywords{First Keyword, Second Keyword, Another Keyword}
```

- Capitalize each keyword; separate with commas.

## Acknowledgments

In the preamble (after abstract) add:

```tex
\acknowledgment{We thank ...}
% aliases also supported:
% \acknowledgments, \acknowledgement, \acknowledgements
```

## Sections

Standard sectioning from `article.cls` is available:

- `\section{...}`
- `\subsection{...}`
- `\subsubsection{...}`
- `\paragraph{...}`

## Figures

Single-column figure:

```tex
\begin{figure}[t]
  \centering
  \includegraphics[width=0.95\columnwidth]{figures/jot.png}
  \caption{Caption here}\label{fig:example}
\end{figure}
```

Two-column figure: use `figure*` and width like `\textwidth`.

Tips:
- Keep images in a `figures/` subfolder and reference with relative paths.
- Prefer vector formats (PDF) for line art; high‑res PNG/JPG for photos.

## Tables

Template supports `table`, `table*`, and `tabular`.

JOT table style guidelines:
- Header uses bold (`\textbf{}`)
- Body uses normal font
- No external left/right borders
- Single internal rules; header bottom uses a double rule

Example two‑column table:

```tex
\begin{table*}
  \centering\footnotesize
  \begin{tabular}{p{0.12\linewidth}|p{0.2\linewidth}|p{0.62\linewidth}}\hline
    \textbf{Year} & \textbf{Recipient} & \textbf{Rationale} \\\hline\hline
    2019 & Pat Hanrahan & For fundamental contributions... \\\hline
  \end{tabular}
  \caption{Recent recipients of the Turing Award.}\label{tab:turing}
\end{table*}
```

For multirow cells, load once in preamble:

```tex
\usepackage{multirow}
```

## Code listings

`listings` is pre‑configured by `jot.cls`. Minimal example:

```tex
\begin{lstlisting}[language=Python, caption=Fibonacci]
# Python program to display the Fibonacci sequence
...code...
\end{lstlisting}
```

Two‑column listing: add `float=*` to options.

## Bibliography

- Add your entries to `bibliography.bib`
- Include at the end of the document:

```tex
\bibliography{bibliography}
```

- Compile with BibTeX (see compile sequence).

## Author short bios

Place after references:

```tex
\section*{About the authors}
\shortbio{First Author}{Short bio. \authorcontact[https://homepage]{email@example.com}}
\shortbio{Second Author}{Short bio. \authorcontact[]{email2@example.com}}
```

Note: `\authorcontact[homepage]{email}` — homepage is optional.

## Convert notebooks (ipynb) to JOT LaTeX

A custom nbconvert template is provided at `nbconvert_templates/jot/` that targets `jot.cls`.

1) Optional: add notebook metadata to improve the title page and headers. In Jupyter, edit `Edit > Edit Notebook Metadata` and add e.g.:

```json
{
  "title": "My Experiment Notebook",
  "authors": [{"name": "Alice Doe", "affiliation": "Example University, City, Country"}],
  "abstract": "Short abstract about this notebook/paper.",
  "jot": {
    "articletype": "regular",
    "runningtitle": "My Experiment",
    "runningauthor": "Doe et al.",
    "details": {"volume": "vv", "number": "nn", "articleno": "aa", "year": "yyyy", "license": "ccbyncnd"},
    "bib": "bibliography"  // without .bib extension
  }
}
```

2) Convert to LaTeX using the template (from the `3/` folder where `jot.cls` exists):

```bash
jupyter nbconvert \
  --to latex \
  --template /home/TP/latex/nbconvert_templates/jot \
  /path/to/notebook.ipynb
```

This generates a `.tex` file using `\documentclass{jot}`. Then compile:

```bash
pdflatex notebook
bibtex notebook || true
pdflatex notebook
pdflatex notebook
```

Notes:
- Ensure `jot.cls` is discoverable by LaTeX (keep it next to the generated `.tex` or in your TEXINPUTS path).
- To remove line numbers in the final PDF, open the generated `.tex` and remove `[lineno]` from `\\documentclass`.

## Camera‑ready checklist

- Remove `[lineno]` from `\\documentclass`
- Fill all fields in `\\jotdetails{}` (volume, number, articleno, year, license)
- Verify `\\runningtitle` and `\\runningauthor`
- Check figure quality and permissions
- Resolve all `Overfull/Underfull \hbox` warnings where possible

## Troubleshooting

- Missing package errors: install TeX Live full or the named package (`tlmgr install <pkg>` or use your TeX package manager)
- Figures not found: confirm relative path (e.g., `figures/name.png`) and case sensitivity
- BibTeX warnings: check `.bib` entry keys and required fields; re‑run compile sequence
- Float placement: try `[t]`, `[b]`, `[!ht]`, or two‑column environments (`figure*`, `table*`)

## License

This template adapts the JOT LaTeX class and examples. The JOT class is licensed under Creative Commons Attribution 4.0 (and variants). See `jot.cls` header and JOT site for details.