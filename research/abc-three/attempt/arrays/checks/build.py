from pathlib import Path
import hashlib
base = Path(__file__).resolve().parents[1]
old = (base / "../../four/modules").resolve()
new = base / "modules"
out = base / "checks"
files = []
def take(path):
    bits = path.read_bytes()
    files.append((path.name, hashlib.sha256(bits).hexdigest()))
    return bits.decode().strip() + '\n'
head = take(old / "preamble.tex").replace("An explicit abc inequality in Peano arithmetic with four exponentiations","A conditional three-level reduction for rational abc").replace("An explicit abc inequality","A conditional reduction for abc")
s = head + r"""
\begin{document}
\title{A conditional three-level reduction for rational abc}
\begin{abstract}\normalsize
An explicit integer triple above a three-level threshold
violating the sharp power inequality gives two integral
matrices and a list of rational integer simulations at places
of a field of real radicals. The obstruction to this list
in Definition~\ref{ar3:obs} is an open hypothesis in this draft.
\end{abstract}
\maketitle
\section{Conventions}\label{sec:arithmetic}
This is a working reduction, in the arithmetic interpretation
of \cite[\S2]{E} and the four-level Peano abc article.
We use that article's conventions on elementary estimates
and on comparisons of arithmetically supplied real numbers.
Write $\tow_0(x)=x$ and $\tow_{j+1}(x)=2^{\tow_j(x)}$,
and write $\rad(v)$ for the product of distinct rational primes
in a positive integer. For convenience the Witt formulas and
the auxiliary polynomial proof below are the corresponding
sections of the four-level article.
"""
s += take(old / "witt.tex") + take(new / "fields.tex")
s += take(base / "modules" / "clearing.tex")
s += take(base / "../price/modules/primes.tex")
s += take(new / "target.tex") + take(old / "vanishing.tex")
s += take(new / "gluing.tex") + take(new / "application.tex")
s += take(new / "finite.tex")
s += take(old / "bibliog.tex") + "\\end{document}\n"
(out / "partial.tex").write_text(s)
files.append(("partial.tex",hashlib.sha256(s.encode()).hexdigest()))
(out / "partial-hashes.txt").write_text("\n".join(h+"  "+p for p,h in files)+"\n")
