"""Produce a local editorial option with a linear headline and an exponential proof."""
from pathlib import Path
import hashlib
from difflib import unified_diff
import sys

p=Path(sys.argv[1]) if len(sys.argv)==2 else Path("../../sources/astra/hadwiger-nelson/releases/v1.21.0/double.tex")
src=p.read_bytes()
if hashlib.sha256(src).hexdigest() != "78e76bcd5abf9360fadc55a80f6eea899f4b11fc46824b24aed4689a7ab6918c":
    raise ValueError("Wrong version of the planar paper")
old=src.decode()
start=r"Section~\ref{all} treats colour-labelled certificates in arbitrary dimension."
new=old.replace(start,start+r" Corollary~\ref{dimension} gives a bound depending only on dimension and recovers Corollary~\ref{five} in the plane.")
new=new.replace(r"\begin{thebibliography}{9}",Path("cor18.tex").read_text()+"\n"+r"\begin{thebibliography}{99}")
new=new.replace(r"\end{thebibliography}",r"""\bibitem{HL}
\href{https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/releases/v1.22.0/hopflight.pdf}{\emph{Rotations with squarefree norms and finite distance graphs in three dimensions}}, 2026.
\bibitem{OV}
F.\ M.\ de Oliveira Filho and F.\ Vallentin,
\href{https://doi.org/10.4171/JEMS/236}{\emph{Fourier analysis, linear programming, and densities of distance avoiding sets in $\mathbb R^n$}}, J.\ Eur.\ Math.\ Soc.\ 12 (2010), 1417--1428.
\bibitem{W}
K.\ T.\ Wong, \href{https://arxiv.org/abs/2612.19123v2}{\emph{The measurable chromatic number of three-dimensional Euclidean space is at least eight}}, arXiv:2612.19123v2, 2026.
\end{thebibliography}""")
Path("double.tex").write_text(new)
Path("cor18.patch").write_text("".join(unified_diff(old.splitlines(True),new.splitlines(True),"a/double.tex","b/double.tex")))
print("TeX",hashlib.sha256(new.encode()).hexdigest())
