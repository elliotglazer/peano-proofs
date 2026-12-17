"""Build the revision from the public release text and the new sections."""
if not __debug__:
    raise RuntimeError('Run with Python assertions enabled')
from hashlib import sha256
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
def local(name):
    fragment=(here/name).read_text(encoding='utf8')
    # Restore the extra paragraph break of the reviewed manuscript.
    return fragment+'\n' if name=='finite.tex' else fragment
base=Path(sys.argv[1]) if len(sys.argv)>1 else here/'../../../releases/v1.28.0/double.tex'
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
a=s.index(r'\begin{abstract}')
b=s.index(r'\end{abstract}',a)
s=s[:a]+r'''\begin{abstract}
We construct a six-chromatic unit-distance graph in the plane on fewer than $2^{2^{2^{92}}}$ vertices. More generally, if every periodic grid colouring of the plane with $k$ colours has probability at least $\delta>0$ of agreement at a random unit step, then a finite unit-distance graph $G$ in the plane has $\chi(G)>k$ and $\log |V(G)|\le P(1/\delta)$ for an absolute polynomial $P$. The coordinates lie in a single real multiquadratic field.

For every $d\ge16$ we construct a unit-distance graph on fewer than $2^{2^{7d^2}}$ rational points in $\mathbb R^d$ with chromatic number greater than $2^{d-9}$. We obtain a quantitative form of Davies's derivative argument by interpolating the spherical average along lines through a colour class. A midpoint estimate for logarithmic potentials bounds the loss relative to $2^d$ by an absolute constant. We also give bounds on the orders of graphs attaining twenty specific chromatic thresholds in dimensions 5 through 24.
'''+s[b:]
change(r'Corollary~\ref{dimension} gives a bound depending only on dimension and recovers Corollary~\ref{five} in the plane.',r'''

Davies \cite[Theorem~1.4]{JD} proved $\chi(\mathbb R^d)\ge 2^{d-o(d)}$. How many vertices suffice to attain this exponential rate? Corollary~\ref{dimension} gives a uniform bound on the number of vertices and a constant loss in the chromatic number. When $4\mid d$ and $d\ge16$ it gives more than $2^{d-6}$ colours. Proposition~\ref{prop:derivative} also gives an order bound for general derivative certificates in dimensions at least five. The proof of Corollary~\ref{dimension} uses a one-sided count of Bessel zeros and a symmetric discretization of the root distribution of \cite[\S8]{JD}. A colour class contributing very little to agreement need not avoid any interval of distances. We estimate spatial derivatives using agreement at one distance.

In dimension three a separate argument gives nine colours on at most $2^{2^{2044}}$ points \cite[Theorem~1]{Nine}. Theorem~\ref{thm:twenty} and Table~\ref{tab:orders} give finite bounds for specific dimensions, including $110$ colours in dimension seven, $1\,501$ in dimension eleven and $10\,515\,016$ in dimension twenty-four.''')
a=s.index(r'\begin{corollary}\label{dimension}')
b=s.index(r'\begin{thebibliography}',a)
old=s[a:b]
proof=old[old.index(r'\begin{proof}'):]
s=s[:a]+r'''\newpage
\subsection{The number of vertices in high dimension}

\begin{corollary}\label{dimension}
For every integer $d\ge16$ there is an induced unit-distance graph $G$ on rational points of $\mathbb R^d$ such that
\[
              \chi(G)>2^{d-9},\qquad |V(G)|<2^{2^{7d^2}} .
\]
The same upper bound holds for the absolute numerators and a common denominator of its coordinates. More precisely, $G$ may be taken to have chromatic number $2^{4\lfloor d/4\rfloor-6}+1$.
\end{corollary}

We prove Corollary~\ref{dimension} in Sections~\ref{sec:occ}--\ref{sec:count}. The argument has two parts. First we estimate agreement at a unit displacement from a polynomial inequality for the Fourier transform of surface measure. We then choose the polynomial by placing its roots. The final step uses the finite lattice construction of \cite[Theorem~1]{IS}.

'''+s[b:]
lower=r'''\newpage
\subsection{Smaller graphs at lower chromatic thresholds}

The following construction uses fewer vertices for large $d$. It uses only the unmodified spherical average from dimension five on.

\begin{proposition*}
For every integer $d\ge2$ there is an induced unit-distance graph $G$ in $\mathbb R^d$ with
\[
          \chi(G)=\lceil9(19/14)^{(d-2)/2}\rceil-3,\qquad
          |V(G)|<\max\big\{2^{2^{2^{92}}},\,2^{2^d}\big\}.
\]
Its coordinates admit integer defining polynomials of degree and height below this bound. The same bounds hold for a graph of chromatic number exactly $2d+2$.
\end{proposition*}
'''+proof
change(r'''\begin{thebibliography}{99}''','\n'.join(local(name+'.tex') for name in ['interpolation','quantiles','conclusion','finite','transfer','interval'])+'\n'+lower+r'''
\begin{thebibliography}{99}
\bibitem{Conservation}
\href{https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/verification/conservation.md}{\emph{Why the arithmetic conclusions descend to PA}}, 2026.
\bibitem{Nine}
\href{https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/releases/v1.28.0/nine.pdf}{\emph{A quantitative eight-colour obstruction in three dimensions}}, 2026.
\bibitem{Crocker}
Carson Crocker, \emph{Improved density bounds for sets avoiding distance 1 in $\mathbb R^d$, $d=6$ to $23$: certificates and checkers}, \href{https://doi.org/10.5281/zenodo.23452776}{Zenodo 23452776}, 2026.
\bibitem{Tanaka}
Toru Tanaka, \emph{Unconditional measurable unit-distance density and chromatic number bounds in $\mathbb R^7$ and $\mathbb R^{11}$}, \href{https://github.com/truth-mines/unit-distance-density-7d-11d/tree/b39fdf6adcd03b2c96525b4c21dcafe558f2bea7}{coefficient data at \texttt{b39fdf6}}, 2026.
\bibitem{JD}
James Davies, \emph{Measurable obstructions for unmeasurable colourings},
\href{https://arxiv.org/abs/2610.12301v1}{arXiv:2610.12301v1}, 2026.
\bibitem{IS}
\href{https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/releases/v1.17.0/lattice.pdf}{\emph{Finite rational distance graphs from averages over integer spheres}}, 2026.''')
s='\n'.join(line.rstrip() for line in s.splitlines())+'\n'
if len(sys.argv)>2:
    Path(sys.argv[2]).write_bytes(s.encode('utf8'))
else:
    assert s.encode('utf8')==(here/'../../../releases/v1.40.0/double.tex').read_bytes()
print(len(s.encode('utf8')),sha256(s.encode('utf8')).hexdigest())
