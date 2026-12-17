from pathlib import Path
import hashlib
base = Path(__file__).resolve().parents[1]
old = (base / "../../four/modules").resolve()
new = base / "cyclotomic"
out = base / "checks"
files = []
def take(path):
    bits = path.read_bytes()
    files.append((path.name, hashlib.sha256(bits).hexdigest()))
    return bits.decode().strip() + '\n'
head = take(old / "preamble.tex").replace("An explicit abc inequality in Peano arithmetic with four exponentiations","Cyclotomic labels for rational abc").replace("An explicit abc inequality","Cyclotomic labels")
s = head + r"""
\begin{document}
\title{Cyclotomic labels for rational abc}
\begin{abstract}\normalsize
We give two arithmetic constructions at a hypothetical triple
above a three-exponential threshold. They give helper arrays and
a common family of polynomial certificates. The missing parts
of a proof of the threshold include transport and the price
comparison for the resulting arrays.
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
sections of the four-level article. In the array observations
a stack at $M$ means adjoining a disjoint sum of the blocks
along a single index at $M$ and retaining the common shapes
of the other indices.
"""
s += take(old / "witt.tex") + take(base / "modules" / "fields.tex")
s += take(old / "vanishing.tex") + take(new / "gluing.tex") + take(new / "probes.tex")
s += take(new / "records.tex") + take(new / "certificate.tex")
s += take(new / "projection.tex")
s += take(old / "bibliog.tex") + "\\end{document}\n"
(out / "cyclotomic.tex").write_text(s)
files.append(("cyclotomic.tex",hashlib.sha256(s.encode()).hexdigest()))
(out / "cyclotomic-hashes.txt").write_text("\n".join(h+"  "+p for p,h in files)+"\n")
