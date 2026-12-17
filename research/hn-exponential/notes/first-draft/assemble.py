"""Build the revision from the public release text and the new sections."""
from hashlib import sha256
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
def local(name):
    return (here/name).read_text(encoding='utf8')
base=Path(sys.argv[1]) if len(sys.argv)>1 else here/'../../peano-public/releases/v1.28.0/double.tex'
assert sha256(base.read_bytes()).hexdigest()=='ac8b319df99f136882983a63651b7dcb23bd495e44fad0cbc4e9689b593ababc'
s=base.read_text(encoding='utf8')
def change(needle,new):
    global s
    assert s.count(needle)==1,needle
    s=s.replace(needle,new)
change(r'\usepackage[utf8]{inputenc}'+'\n','')
assert r'\mathscr' not in s and r'\begin{tabularx}' not in s
change(',mathrsfs}','}')
change(',tabularx}','}')
change(r'\title{Finite six-chromatic unit-distance graphs in the plane}',r'''\title[Finite unit-distance graphs]{Finite six-chromatic unit-distance graphs in the plane\\ and exponential bounds in higher dimensions}''')
change('Together with earlier results in higher dimensions, this gives a uniform construction from colour-labelled Fourier certificates.',r'''Together with earlier results in higher dimensions, this gives a uniform construction from colour-labelled Fourier certificates. For every $d\ge64$ we also construct a unit-distance graph on fewer than $2^{2^{7d^2}}$ rational points in $\mathbb R^d$ with chromatic number greater than $2^d/(256d^9)$. The proof gives a quantitative form of Davies's derivative argument by interpolating the spherical average along lines through a single colour class.''')
change(r'Corollary~\ref{dimension} gives a bound depending only on dimension and recovers Corollary~\ref{five} in the plane.',r'''Corollary~\ref{dimension} includes the planar bound and gives a finite construction attaining the exponential rate in Davies's lower bound \cite[Theorem~1.4]{JD}. The rate concerns the dependence on $d$ as $d$ tends to infinity. The estimate on the number of vertices is uniform in $d$.

For the high-dimensional estimate the difficulty is that a class contributing very little to agreement need not avoid any interval of distances. Interpolation gives bounds on spatial derivatives directly from agreement at one distance. We also replace the limiting root distribution of \cite[\S8]{JD} by a count with bounded error. This gives a polynomial loss in the chromatic bound.''')
change(r'''\begin{corollary}\label{dimension}
For each integer $d\ge2$ there is an induced unit-distance graph $G$ in $\mathbb R^d$ with''',r'''\subsection{The dimension bounds}

\begin{corollary}\label{dimension}
For each integer $d\ge64$ there is a finite induced unit-distance graph $G$ in $\QQ^d$ with
\[
              \chi(G)>\frac{2^d}{256d^9},\qquad
              |V(G)|<2^{2^{7d^2}}.
\]
The same upper bound holds for the absolute numerators and a common denominator of its coordinates.

For every integer $d\ge2$ there is also an induced unit-distance graph $G$ in $\mathbb R^d$ with''')
change(r'''\begin{proof}
Set $r=19/14$''',r'''\begin{proof}[Proof of the second assertion]
Set $r=19/14$''')
change('by interpolating the spherical average along lines through a single colour class.',r'''by interpolating the spherical average along lines through a single colour class. We give separate bounds on the orders of graphs attaining twenty specific chromatic thresholds in dimensions 5 through 24.''')
change(r'''The estimate on the number of vertices is uniform in $d$.''',r'''The estimate on the number of vertices is uniform in $d$. For specific dimensions, Theorem~\ref{thm:twenty} and Table~\ref{tab:orders} give separate finite bounds, including $110$ colours in dimension seven, $1\,501$ in dimension eleven and $10\,515\,016$ in dimension twenty-four.''')
change(r'''\begin{thebibliography}{99}''','\n'.join(local(name+'.tex') for name in ['interpolation','phase','conclusion','finite','interval'])+r'''
\begin{thebibliography}{99}
\bibitem{Crocker}
Carson Crocker, \emph{Improved density bounds for sets avoiding distance 1 in $\mathbb R^d$, $d=6$ to $23$: certificates and checkers}, \href{https://doi.org/10.5281/zenodo.23452776}{Zenodo 23452776}, 2026.
\bibitem{Tanaka}
Toru Tanaka, \emph{Unconditional measurable unit-distance density and chromatic number bounds in $\mathbb R^7$ and $\mathbb R^{11}$}, \href{https://github.com/truth-mines/unit-distance-density-7d-11d/tree/b39fdf6adcd03b2c96525b4c21dcafe558f2bea7}{coefficient data at \texttt{b39fdf6}}, 2026.
\bibitem{JD}
James Davies, \emph{Measurable obstructions for unmeasurable colourings},
\href{https://arxiv.org/abs/2610.12301v1}{arXiv:2610.12301v1}, 2026.
\bibitem{IS}
\href{https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/releases/v1.17.0/lattice.pdf}{\emph{Finite rational distance graphs from averages over integer spheres}}, 2026.''')
(here/'build').mkdir(exist_ok=True)
(here/'build/double.tex').write_bytes(s.encode('utf8'))
print(len(s.encode('utf8')),sha256(s.encode('utf8')).hexdigest())
