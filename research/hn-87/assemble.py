"""Reproduce the joint manuscript from the three reviewed sources.

Use Python 3.11 or later, from the root of the public checkout.
No files are written. The source ranges are one-based and inclusive.
"""
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIVE = ROOT/'research/hn-459/lower/eighty-six/five'
UPPER = ROOT/'releases/v1.47.0/double.tex'
PAIRS = FIVE/'edition149/lower.tex'
TRIPLES = FIVE/'after466/eightyseven/ready/order87.tex'
PAPER = ROOT/'releases/v1.49.0/double.tex'


def read(p):
    return p.read_text(encoding='utf8')


def excerpt(s, start, finish):
    return '\n'.join(s.splitlines()[start-1:finish])+'\n'


def compose(a, b, c):
    def upper(i,j):
        return excerpt(a,i,j)
    def angular(i,j):
        return excerpt(b,i,j).replace('{previous}', '{four}')
    def distance(i,j):
        return excerpt(c,i,j).replace('{main}', '{distmain}')

    src = upper(1,24)+angular(9,9)+angular(14,18)+distance(14,14)+distance(17,17)
    src += upper(25,33)+r"""                     87\le n_6<2^{2^{2^{42}}}.
\]
Every finite planar set determining at most $467$ unit pairs
admits a five-colouring at unit distance. We prove this by
recolouring a random placement of a hexagonal pattern. A crossing
inequality and a sum of squares over triples of points show that
$n\le86$ points determine at most $5n+37$ unit pairs.
"""
    src += upper(37,58)+r"""                      87\le n_6<2^{2^{2^{42}}}.
\end{equation}
The two estimates for $n_6$ use different properties of unit
distances. For the lower bound we count all the unit pairs in $P$.
A random placement of a periodic four-colouring, together with a
recolouring argument, gives a lower bound on this count whenever
$\chi(G(P))\ge6$. We obtain an upper bound on the same count in
terms of $|P|$ by comparing distances in triangles
with the number of crossings of circular arcs. For the upper bound
we use a quantitative obstruction to five-colourings of a square.
"""
    src += upper(66,76) + upper(78,105)
    src += r"""By Proposition~\ref{pairresult}, a point set requiring six or more
colours determines at least $468$ unit pairs. If it has at most $86$
points, Theorem~\ref{distmain} bounds this number by
$5\cdot86+37=467$. This proves the lower bound.

For the upper bound, apply the rectangular five-colour
"""
    src += upper(108,199)
    src += r"""
Sections~\ref{recolour}--\ref{checks} prove the estimate of
$468$ unit pairs. They use no bound on the number of points.
Sections~\ref{pointcount}--\ref{integer} prove the estimate in
the other direction, independently of the colouring argument.
These two proofs can be read directly after the introduction.

"""
    src += upper(201,2422)
    src += r"""\section{Five-colourings and the number of unit pairs}\label{recolour}

We return to the plane. For a finite set $P\subset\R^2$ put
$m(P)=|E(G(P))|$. Our aim is to prove that $m(P)\le467$ implies
$\chi(G(P))\le5$.
"""
    src += angular(48,50)
    src += r"""Consequently the bound concerns pairs in the completed
graph $G(P)$, even when we start with a subgraph.
The
\href{https://github.com/elliotglazer/peano-proofs/blob/public-v1.49.0/research/hn-87/CHECKS.md}{supplementary material}
contains the data and verification programs used here and in
Sections~\ref{pointcount}--\ref{integer}.

"""
    src += angular(59,83)
    src += r"""restriction on the order.

\subsection{Recolouring}
"""
    src += angular(88,1338)
    src += r"""\subsection{Sums of the largest degrees}
"""
    src += angular(1340,1394)
    src += r"""\section{Verification of the colouring estimates}\label{checks}
"""
    src += angular(1396,1565)
    src += r"""\section{Unit distances on at most 86 points}\label{pointcount}

We now drop the colouring hypothesis. For any finite set $P$ of
distinct points in the Euclidean plane write $G=G(P)$, $n=|P|$
and $m=m(P)$.

"""
    src += distance(40,43)
    src += r"""We use the method of circular arcs of Ágoston and Pálvölgyi
\cite{AP} and the crossing estimate of Büngener and Kaufmann
\cite{BK}. To exploit this estimate we use all triples,
"""
    src += distance(62,73)
    src += r"""\subsection{Drawing the arcs}
"""
    src += distance(75,248)
    src += r"""\subsection{Proof of Theorem~\ref{distmain}}
"""
    src += distance(250,289)
    src += r"""\subsection{The rational data}\label{data}
"""
    src += distance(291,528)
    src += r"""\section{Integer verification of the three-point inequalities}\label{integer}
"""
    src += distance(530,757)
    src += upper(2423,2427)+upper(2433,2466)
    src += distance(759,770)+angular(2117,2134)
    src += upper(2467,2468)
    return src


def main():
    a, b, c = map(read,(UPPER, PAIRS, TRIPLES))
    out = compose(a,b,c)
    if out != read(PAPER):
        raise ValueError('joint article')
    print('Reassembled',len(out.splitlines()),'lines of the joint article.')


if __name__ == '__main__':
    main()
