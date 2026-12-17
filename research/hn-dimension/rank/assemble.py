"""Apply the dimension-only supplement to the unmodified Astra manuscript."""
from difflib import unified_diff
from hashlib import sha256
from pathlib import Path
from sys import argv

source = Path(argv[1]) if len(argv) == 2 else Path("../../sources/astra/hadwiger-nelson/releases/v1.21.0/double.tex")
raw = source.read_bytes()
if sha256(raw).hexdigest() != "78e76bcd5abf9360fadc55a80f6eea899f4b11fc46824b24aed4689a7ab6918c":
    raise ValueError("Expected the original Astra v1.21.0 double.tex")
original = raw.decode()
intro = r"Section~\ref{all} treats colour-labelled certificates in arbitrary dimension."
bib = r"\begin{thebibliography}{9}"
end = r"\end{thebibliography}"
for text in (intro,bib,end):
    if original.count(text) != 1:
        raise ValueError(text)
out = original.replace(intro, intro + r" Corollary~\ref{dimension} gives an unconditional bound in terms of the dimension alone, recovering Corollary~\ref{five} in the plane.")
out = out.replace(bib,Path("cor18.tex").read_text().rstrip()+"\n\n"+r"\begin{thebibliography}{99}")
out = out.replace(end,r"""\bibitem{HL}
\href{https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/releases/v1.22.0/hopflight.pdf}{\emph{Rotations with squarefree norms and finite distance graphs in three dimensions}}, 2026.
\bibitem{OV}
F.~M.~de Oliveira Filho and F.~Vallentin, \href{https://doi.org/10.4171/JEMS/236}{\emph{Fourier analysis, linear programming, and densities of distance avoiding sets in $\mathbb R^n$}}, J.~Eur.~Math.~Soc.~\textbf{12} (2010), 1417--1428.
"""+end)
Path("double.tex").write_text(out)
Path("cor18.patch").write_text("".join(unified_diff(original.splitlines(True),out.splitlines(True),"a/double.tex","b/double.tex")))
print("double.tex",sha256(out.encode()).hexdigest())
