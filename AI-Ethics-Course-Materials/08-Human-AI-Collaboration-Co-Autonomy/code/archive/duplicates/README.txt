How to compile
--------------
1) Download ICML 2026 style files (icml2026.sty) from the official ICML 2026 author instructions page.
2) Put icml2026.sty in this folder (same directory as main.tex).
3) Compile:
   pdflatex main.tex
   bibtex main
   pdflatex main.tex
   pdflatex main.tex

If you do not have icml2026.sty, comment \usepackage{icml2026} and uncomment the geometry/times fallback lines.
