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
lift is free at the test prime. No assertion about a prescribed
lift or a new abc bound is made here.
\end{abstract}
\maketitle
""" + body + read(root/"lang.tex")
s += base[base.index(r"\begin{thebibliography}"):]
(root/"variable.tex").write_text(s)
inputs.append(("arrays-next/variable.tex",sha256(s.encode()).hexdigest()))
(root/"manifest.txt").write_text("\n".join(h+"  "+f for f,h in inputs)+"\n")
