from pathlib import Path
from hashlib import sha256
root = Path(__file__).resolve().parent
inputs = []
def read(p):
    b = p.read_bytes()
    inputs.append((str(p.relative_to(root.parent)),sha256(b).hexdigest()))
    return b.decode()
base = read(root / "../arrays/checks/cyclotomic.tex")
prefix = base[:base.index(r"\begin{document}")].replace("Cyclotomic labels for rational abc","Multiplicity and variable lifts").replace("Cyclotomic labels","Multiplicity and variable lifts")
body = base[base.index(r"\section{Conventions}"):base.index(r"\section{The two target matrices}")]
s = prefix + r"""
\begin{document}
\title{Multiplicity and variable lifts in the rational abc construction}
\begin{abstract}\normalsize
A simple polynomial argument using the difference of Frobenius
and the identity yields nonvanishing at a lift of a prescribed
regular base. This permits a shorter list of records if the
lift is free at the test prime. We also give a test-prime argument under the earlier five-level
bound and show how to use non-split residue fields in the
local calculations. A height and differentiation argument
limits the use of common zero-base perturbations to realize
the free choice of lift. A new abc bound remains open.
\end{abstract}
\maketitle
""" + body + read(root/"lang.tex") + read(root/"testprimes.tex") + read(root/"rigidity.tex")
s += base[base.index(r"\begin{thebibliography}"):]
s=s.replace(r"\end{thebibliography}", r"""\bibitem{ABC}
Peano proofs,
\href{https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/releases/v1.25.0/abc.tex}{\emph{An explicit abc inequality in Peano arithmetic}},
version 1.25.0, 2026.
\end{thebibliography}""")
(root/"variable.tex").write_text(s)
inputs.append(("arrays-next/variable.tex",sha256(s.encode()).hexdigest()))
(root/"manifest.txt").write_text("\n".join(h+"  "+f for f,h in inputs)+"\n")
