"""Assemble the complete Hadwiger--Nelson article and check its source.

Place blocks.tex and the preceding release named v1.40.0-double.tex
beside this script. A checkout containing releases/v1.40.0/double.tex
also suffices for the latter. The hashes use UTF-8 text with LF endings.
"""
from hashlib import sha256
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parent
previous = Path("releases/v1.40.0/double.tex")
pin = "9557ef23b3fc7bc37b60a0481875fe29c58fc27fe847e11dca5993790bf9256c"
block_pin = "cff1047c652333e0fd2dcdfdb2b3f896a4488213750b9a139ee7e2aa5e28116a"


def load_source(paths, digest):
    for path in paths:
        if path.is_file():
            source = path.read_text(encoding="utf-8-sig")
            if sha256(source.encode()).hexdigest() == digest:
                return source
    raise SystemExit("Missing source with SHA-256 " + digest)


blocks = load_source(
    [root/"blocks.tex", root.parent/"blocks.tex"], block_pin
)
old = load_source(
    [root/"v1.40.0-double.tex",
     *(p/previous for p in (root, *root.parents)),
     ], pin
)
lines = old.splitlines()


def sub(data, *pairs):
    for before, after in pairs:
        if before not in data:
            raise ValueError("Missing text " + before)
        data = data.replace(before, after)
    return data


def part(a, b, *pairs):
    return sub("\n".join(lines[a-1:b])+"\n", *pairs)


def extract(a, b):
    return blocks[blocks.index(a):blocks.index(b, blocks.index(a)+len(a))]


paper = sub(
    blocks[:blocks.index(r"\title")],
    (r"\newtheorem{proposition}[theorem]{Proposition}",
     r"""\newtheorem{proposition}[theorem]{Proposition}
\newtheorem*{proposition*}{Proposition}"""),
    (r"\usepackage[unicode,hidelinks]{hyperref}",
     r"""\usepackage[unicode,hidelinks,pdfdisplaydoctitle]{hyperref}
\hypersetup{pdftitle={The order of six-chromatic unit-distance graphs in the plane and exponential bounds in higher dimensions}}""")
)
paper += r"""\title{The order of six-chromatic unit-distance graphs in the plane
and exponential bounds in higher dimensions}
\date{}
\begin{document}
\maketitle
\begin{abstract}
Let $n_6$ be the least number of vertices of a six-chromatic
unit-distance graph in the plane. We obtain
\[
                     84\le n_6<2^{2^{2^{63}}}.
\]
The lower bound is proved in the companion paper \cite{Lower}.
For the upper bound we transfer the five-colour inequality
of \cite{BA} to a finite graph using nested lists of rational
rotations. If the probability of colour agreement at a random
unit step is at least $2^{-e}$ in every periodic grid colouring
with five labels, the construction needs only $O(\log(e+2))$
square roots. The degree of a common field for the coordinates
is therefore polynomial in $e+2$.

""" + part(42,43)
paper += r"""
\section{Introduction}

For a finite set $P\subset\mathbb R^d$ let $G(P)$ be the graph
whose edges are all the pairs at distance one. We consider the minimum
\[
 n_6=\min\{|P|:P\subset\mathbb R^2\text{ finite},\ \chi(G(P))\ge6\}.
\]
Deleting a vertex decreases chromatic number by at most one.
It follows that this minimum is unchanged if we require chromatic
number exactly six. We prove
\begin{equation}\label{orders}
                      84\le n_6<2^{2^{2^{63}}}.
\end{equation}
The lower bound is the companion result \cite[Theorem~1]{Lower}.
It also shows that every planar point set requiring six colours
determines at least $451$ unit pairs. The upper bound uses a
quantitative obstruction to five-colourings of a square.
The issue is how much of the continuous argument can be retained
with very few algebraic generators.

"""
paper += sub(extract("Write $\\mu_k$",r"\begin{corollary}"),
             (r"\begin{theorem}",r"\newpage"+"\n"+r"\begin{theorem}"))
paper += r"""\begin{corollary}\label{five}
The bounds \eqref{orders} hold. The graph giving the upper bound
can be taken induced, with chromatic number exactly six. Its
coordinates have defining polynomials of degree and height below
the same upper bound.
\end{corollary}
\begin{proof}
For the lower bound apply \cite[Theorem~1]{Lower} to a minimizing
point set. For the upper bound, apply the rectangular five-colour
inequality of \cite[Theorem~1]{BA}
"""
paper += sub(extract("to the square of area",r"\subsection*{The choice"),
    (r"Take a minimal induced subgraph requiring more than five colours.",
     r"""By Theorem~\ref{main} the graph on $W$ has no proper five-colouring.
Take a minimal induced subgraph requiring more than five colours."""),
    (r"""Two other contributions,
the denominators of the grids and the lengths of the progressions
used to compare them, still have exponential bit cost in $e$.""",
     r"""The factor $Q^{2NJ}$ in the common
denominator \eqref{denom} still has exponential bit length in $e$."""))
paper += r"""For $1\le k\le5$ the logarithm of the order in
Theorem~\ref{main} is bounded by a polynomial in $1/\delta_0$
when $\mu_k\ge\delta_0>0$. Indeed take
$e=\lceil\log(1/\delta_0)\rceil$, so $2^e<2/\delta_0$.
The exponent $J+1400m+4$ is $O(e+1)$.
Corollary~\ref{cartesian} gives a Cartesian square of sums of square
roots that can be enumerated without finding the rotations.
For $k\ge2$ a colour-labelled Fourier certificate can furnish the premise
by \cite[Proposition~5]{RG}. Section~\ref{all} gives the precise
normalization, including the bounds in arbitrary dimension.

"""
paper += part(52,55)
paper += extract(r"\subsection*{The choice",r"We give the planar argument")
paper += part(91,92,(r"0.161",r"0.1972"))
paper += part(95,96)
paper += r"""We introduce a second common rotation before comparing the grids.
For each additive character the chance of having a small frequency
at one orientation and a substantially different frequency at the
other becomes much smaller than $2^{-e}$. This estimate applies
also to characters discontinuous on the plane.

We include the planar proof to specify the dependence on the new
parameters. The reflection, interpolation and comparison of
colourings in Sections~6--9 follow \cite[\S\S6--9]{FT} with
changed thresholds for five colours. The new estimates are in
Sections~\ref{scalar}--\ref{select}. The higher-dimensional
arguments of \cite[\S10]{FT} are included here in full.

"""
paper += extract(r"\section{Parameters",r"\begin{thebibliography}")
paper += part(793,810,
    (r"Under the assumptions of Theorem~\ref{main}",
     r"For $1\le k\le5$ and $\mu_k\ge2^{-e}$"),
    (r"e+27",r"e+30"),(r"-e-22",r"-e-25"),
    (r"$B_u$",r"$\mathcal R_u$"),
    (r"e+24",r"e+27"),(r"2^{-18}\epsilon",r"2^{-21}\epsilon"),
    (r"six available labels",r"five available labels"),
    (r"6^{M_W}",r"5^{M_W}"),
    (r"The conclusion follows, and an exhaustive search using just the rational tests finds a graph.",
     r"""The fraction is at least $31/(4K_0)>2^{-e-25}$. An exhaustive
search using just the rational tests finds such a graph."""))
paper += part(811,875,
    (r"The unit-distance graph on $C_e^2$ requires more than $k$ colours if $\mu_k\ge2^{-e}$.",
     r"For $1\le k\le5$ with $\mu_k\ge2^{-e}$, the unit-distance graph on $C_e^2$ requires more than $k$ colours."),
    (r"For the boxes \eqref{vertices} one has",
     r"For the planar boxes \eqref{vertices} of Theorem~\ref{main}, used for $1\le k\le5$, one has"),
    (r"<4\cdot10^{27}<2^{92}",r"<2^{63}"),
    (r"2^{92}",r"2^{63}"),(r"2^{93}",r"2^{64}"))
paper += part(876,902)
paper += r"""Suppose \eqref{matrix} holds with $g/a\ge 2^{-e}$ for an
integer $e\ge0$. Put $u=2^e$ and take $m,J$ from Theorem~\ref{main}.
For the other rows write $J_0=2^{72}(3e+1184)$ and
$h_3=\max(2^{664},e+10)$. A finite search produces an induced
unit-distance graph of chromatic number $k+1$ in $\mathbb R^d$.
The middle column bounds its order, the heights of its coordinate
polynomials and the absolute numerators and denominators of dyadic
isolating endpoints. The last column bounds the degree of a common
real field and the degrees of the polynomials.
\[
\begin{array}{ccl}
\toprule
 \text{Dimension and labels}&\text{Order and heights}&\text{Degree}\\
\midrule
  2,\ 1\le k\le5 & 2^{2^{J+1400m+4}} & 2^J\\
  2,\ k\ge6 & 2^{2^{2J_0}} & 2^{J_0}\\
  3 & 2^{2^{53000h_3}} & 2\\
  4 & 2^{96\cdot 2^{14}u(16+e)} & 2\\
  d\ge5 & 2^{d(2^{26}u+32\lceil\log d\rceil)} & 1\\
\bottomrule
\end{array}
\]
"""
paper += part(916,925)
paper += r"""For $d=2$ and $1\le k\le5$ apply Theorem~\ref{main}.
For $d=2$ and $k\ge6$ apply \cite[Theorem~1]{FT}, whose proof
allows all positive integers $k$ and has parameter $J_0$.
In each case take a minimal induced subgraph as in
Corollary~\ref{five}. The second planar bound also holds for
the smaller palettes since $J+1400m+4<2J_0$. Indeed
$m\le512(3e+1184)$ and $h\le3e+1184$.
In dimensions $d\ge3$ the bounds are those of
\cite[Theorem~15]{HX} at $u=2^e$. Algebraic input sites can be
given by integer polynomials and isolating intervals. After the
reduction the searches use only the dimension, the number of labels
and the gap bound. The finite interpretations in
Section~\ref{finite}, \cite[\S9]{FT} and \cite{HX} give the last
assertion.
\end{proof}

"""
paper += part(930,1453,(r"E\setminus B",r"E\cap B^c"),
    (r"Let $t$ tend to infinity.",
     r"""Take $t=\max(s,1024\nu^2)$. Since
$\exp(1/512)\le512/511$ by the geometric series, we obtain
\[
 E_\nu(s)\le \frac{512}{511}\frac{12261}{16384}<\frac34.
\]"""),
    (r"The energy estimate in Lemma~\ref{lem:product} is finite for each $t\ge s$ and uses only $\exp(2\nu^2/t)$ tending to one with an elementary modulus.",
     r"The energy estimate in Lemma~\ref{lem:product} uses one comparison point $t=\max(s,1024\nu^2)$."))
paper += part(1455,1498,(r"2^{92}",r"2^{63}"))
paper += r"""\bibitem{Lower}
\href{https://github.com/elliotglazer/peano-proofs/blob/public-v1.44.0/releases/v1.44.0/lower.pdf}{\emph{Five-colouring finite point sets with few unit distances}}, companion paper in this volume, 2026.
"""
paper += extract(r"\bibitem{FT}",r"\end{thebibliography}")
paper += part(1499,1533,
    (r"""James Davies, \emph{Measurable obstructions for unmeasurable colourings},
\href{https://arxiv.org/abs/2610.12301v1}{arXiv:2610.12301v1}, 2026.""",
     r"""James Davies, \href{https://arxiv.org/abs/2610.12301v1}{\emph{Measurable obstructions for unmeasurable colourings}}, arXiv:2610.12301v1, 2026."""))
paper = sub(paper,(r"\toprule",r"\hline"),(r"\midrule",r"\hline"),(r"\bottomrule",r"\hline"),
    (r"\begin{thebibliography}{99}",r"\begin{thebibliography}{99}\raggedright\setlength{\parskip}{0pt}\setlength{\itemsep}{1pt}"),
    (r"\begin{array}{ccl}",r"\renewcommand{\arraystretch}{1.45}\begin{array}{ccl}"),
    (r"\begin{tabular}",r"\renewcommand{\arraystretch}{1.10}\begin{tabular}"))
labels = re.findall(r"\\label\{([^}]+)\}",paper)
bib = re.findall(r"\\bibitem\{([^}]+)\}",paper)
if len(set(labels)) != len(labels) or len(set(bib)) != len(bib):
    raise SystemExit("Duplicate label or bibliography key")
for k in re.findall(r"\\(?:eq)?ref\{([^}]+)\}",paper):
    if k not in labels:
        raise SystemExit("Undefined reference "+k)
used = re.findall(r"\\cite(?:\[[^]]*\])?\{([^}]+)\}",paper)
if set(bib) != set(used):
    raise SystemExit("Unmatched citations "+repr(set(bib)^set(used)))
target = root.parents[3]/"releases/v1.44.0/double.tex"
if sys.argv[1:] == ["--check"]:
    if target.read_bytes() != paper.encode("utf-8"):
        raise SystemExit("Source mismatch in double.tex")
elif not sys.argv[1:]:
    target.write_bytes(paper.encode("utf-8"))
else:
    raise SystemExit("Usage: python derive.py [--check]")
print("double.tex",sha256(paper.encode("utf-8")).hexdigest())
