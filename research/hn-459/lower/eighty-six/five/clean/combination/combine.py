"""Assemble the standalone argument from two preserved research texts. Standard library."""
from pathlib import Path
import re
import sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'../../bands'))
import assemble

def part(name,digest):
 p=root/name
 if assemble.pin(p)!=digest:raise ArithmeticError(name)
 t=p.read_text(encoding="utf8").splitlines()
 return lambda a,b:"\n".join(t[a-1:b])+"\n"
def paper():
 L=part("../../bands/lower86.tex","c637ba91e70c03ce4dd121b64ff216d9c871074102a6773fa38b6b4b84cffced")
 P=part("../pairs466.tex","011f75852010e68599b717fad61fce6509014b72c0168f4e98c63142776045f2")
 t=L(1,10)+P(10,12)+r"""\title{Five-colourings of planar point sets with at most 465 unit pairs}
\author{}\date{}
\begin{document}
\maketitle
\begin{abstract}
A finite set of points in the Euclidean plane requiring at least six
colours at unit distance determines at least $466$ unit pairs and
has at least $86$ points. We use a periodic four-colouring by
hexagons. On such a set placed off the cell boundaries, if exactly
four unit segments are monochromatic, they form a matching or a
triangle and a disjoint segment. At least two of the four have
equilateral completions among their endpoints. We bound the
probability of these events by studying the unit directions at
the ends of each segment and at its possible completions. An
estimate on the sums of the largest degrees gives the bound on
unit pairs. We then use a distance inequality for triples and
the crossing number of a graph drawn with circular arcs to bound
the order. The finite calculations use integer and rational arithmetic.
\end{abstract}

"""+L(31,53).replace("459","466")+r"""Earlier versions gave $84$ vertices and $451$ unit pairs
\cite{H}, then $85$ and $458$ \cite{prior}, and finally
$85$ and $459$ \cite{previous}. The last paper left six
possible edge counts at order $85$. An earlier draft of the
present paper, included in the accompanying material as
\texttt{bands/lower86.tex}, excluded those cases separately.
Here the bound on unit pairs applies without any restriction
on the order. The main new observation concerns a monochromatic
segment with an equilateral completion. In the extremal four-edge
case, a second monochromatic segment at an endpoint must lie
in the same chain of directions spaced at $60^\circ$. This
allows a subtraction in the integral estimating the probability
of an exceptional segment. We then bound sums over the largest
degrees by counting common neighbours. The proof below includes
the local geometric and distance arguments from the earlier
versions, with their finite verifications.

"""
 t+=L(73,211).replace(r"$\rho=\sqrt3$, $S_0=8192$ and put",r"and $\rho=\sqrt3$. Put")
 t+=L(212,236).replace(r"a=w-L/2 .",r"t=\arccos w .")
 t+=r"""
\section{The four-edge configurations}\label{matching-section}
"""+L(1342,1343)+L(929,933).replace(" with $B-Q\\le1$","")+r"""of $F$ \emph{forced}. Equivalently it has an active equilateral
completion. By Lemma~\ref{lem:apex} a forced edge has type $B$.

"""+L(1346,1349)+r"""
We prove the lemma by a finite exclusion, first on the active
graph and then on possible positions of the vertices. We give
the tests and the enumeration counts. All steps through the
exclusion use integer and rational arithmetic.

\subsection{Active graphs}
Suppose at most one bad edge is forced. Then $J$
"""+L(937,959)+L(965,1009)+r"""The program \texttt{allcentres.py} uses the active graph enumeration
of \texttt{verify.py} in \cite{prior}. The numbers of coloured
graphs remaining, each with a nonempty collection of possible
lists of reflected witnesses, are
"""+L(1380,1386)+r"""For each graph mark any subset of its bad edges containing
all the forced edges. These are the proposed edges of type $B$.
Up to path automorphisms preserving $F$ and the equality pattern
of the colours there are $307$ markings. By increasing number
of marks the counts are $4,46,110,105,42$.

"""
 t+=L(1010,1046).replace("Try every assignment","Consider every assignment")
 t+=r"""Interchanging coordinates two and three gives a reflection
preserving the origin and the displacement $(4,-2,-2)$. For
connected $F$ keep the lexicographically smaller centre list,
allowing equality. For disconnected $F$ apply no reflection test.
"""+L(1398,1401)+r"""
"""+L(1047,1055)
 t+=r"""\subsection{Interval enclosures}
The program \texttt{solver.py} uses scale $S=143\cdot64$ so that
"""+L(1409,1413)+r"""Start each point in the box of radius $S$ about its cell
centre and each displacement in $[-2R,2R]^3$. Each interval
update is rounded outwards.

"""+L(1416,1457).replace(r"equations of Section~\ref{sec:check}.",r"equations \eqref{eq:rhombus}.")+r"""point is at unit distance from $i$. The additional colour
tests are described below. For consistency of forced choices
"""+L(1461,1480).replace("For the latter test use","use")
 t+=L(1130,1151).replace(r"\subsection{Deferred tests}",r"""\subsection{Deferred tests}
For clarity we first give the cell tests in unscaled coordinates.
Here the letter $R$ denotes a cyclic permutation in the
equilateral formula only.""")
 t+=r"""For nonadjacent pairs with no known common neighbour we give
the circle test below. If every option fails for any one
requirement, discard the box.

"""+L(1169,1197)
 t+=r"""Return to the scale $S=143\cdot64$, $R=S/w$. Write $P_i$
for the scaled coordinates of the vertex $i$.
"""+L(1481,1512).replace("We add the following bound for the possible colours in a\n" + "deferred requirement. ","")
 t+=r"""\begin{proof}[Conclusion of the proof of Lemma~\ref{four}]
"""+L(1513,1530).replace("111398","112901").replace("4487","4723").replace("1614","1833").replace("13598","16718").replace("17370","26890").replace("&13","&14")
 t+=r"""\subsection{The possible components of the four bad edges}
"""+P(80,85)+r"""By the cover restriction a triangle must have the remaining
edge disjoint from it. If $J$ contains no triangle the path
enumeration above applies. After excluding a matching there
remain the lists $(3,2,2)$ and $(4,2)$. By Lemma~\ref{four}
we may now restrict the graph test to at least two forced
edges. Number the vertices from zero in the indicated path
orders. Repeat the enumeration through the reflected-witness
step, without using any deferred test or cell positions.

"""+P(136,170).replace(r"\cite{V}",r"\cite{prior}")+r"""
\subsection{Counting isolated forced edges}
We now use $F$ for a count in place of the earlier graph. The following definitions apply to any number
of bad edges.
"""+P(172,185).replace(r"case. Consequently,",r"case. By Proposition~\ref{prop:bad} and Lemma~\ref{four},")
 t+=L(304,309)+r"""Put
"""+P(191,194)+r"""\begin{lemma}\label{baseamount}
For a fixed unit pair write $p_A,p_B$ for the probabilities
of bad edges of the two types. Then
\[
       p_A+p_B < p,\qquad p_B\le 4B_*/(\pi w^2)<p_*.
\]
In particular $\E X\le pm(P)$.
\end{lemma}
"""+L(317,346)+r"""\[
 p_A\le\frac4{\pi w^2}\int_t^{\pi/6} f(\theta)\,d\theta,\qquad
 p_B\le\frac4{\pi w^2}\int_0^t f(\theta)\,d\theta .
\]
"""+L(356,358).replace(" Denote the parenthesis in the last line by $I$.","")+r"""Integration gives
\begin{align*}
 I_B&=\int_0^t f(\theta)\,d\theta
       =\tfrac12(t-wu-\rho(1-w)^2),\\
 I_0&=\int_0^{\pi/6}f(\theta)\,d\theta\\
 &=\tfrac74wu+(\tfrac14-2w^2)t+(2w^2+\tfrac12)\pi/6
    -\rho(\tfrac54w^2-\tfrac32w+1)-I_B/2 .
\end{align*}
Then $I_B<B_*$ and $4I_0/(\pi w^2)<p$. To check these strict
inequalities and $4B_*/(\pi w^2)<p_*$ use
$173205080756887<10^{14}\sqrt3<173205080756888$.
For the alternating series for $\arctan$ use ten and eleven
terms at $1/12$ and $1/239$, twelve and thirteen at $1/5$.
Here $\pi=16\arctan(1/5)-4\arctan(1/239)$.
\end{proof}

\subsection{The base and its completions}
For a type $B$ segment directed from $y$ to $z$ take the
coordinates of Section~\ref{sec:hex}, with $y$ in the origin
cell. For the nonnegative inclination write $\B$ for the
domain in \eqref{cell}, with $0\le\theta\le t$.
"""+P(213,218).replace("below\n$B_*$","at most\n$I_B<B_*$ by the preceding slice bound")+r"""
"""+P(220,246).replace(r" of \cite[\S12]{L}","").replace(r"\cite[\S14]{L}",r"by Section~\ref{checks}")
 t+=r"""Let $\beta$ be the angle of an additional unit ray at $x$
relative to the directed base. Put
\[
"""+L(1727,1743)+r"""Thus $g$ bounds the cost of this ray in units of $B_*$,
averaged over the two signs.
"""+P(258,354).replace("The left side is the squared distance to the farthest vertex\nof the cell, by checking the six vertices.",r"""The farthest vertex is one of
$(-w/2,\pm w/(2\rho))$. The comparison with $(0,\pm w/\rho)$
reduces to $3U\ge|V|$. Hence the left side bounds the squared
distance to every point of the cell.""").replace("since $U>1/3$ and $|V|<1$ on $\\B$.","since $U\\ge w/2-\\rho u/2-(1-w)/2>1/3$ and\n$|V|\\le 1/2+2(1-w)<1$ on $\\B$.").replace("on the left. Let","Let")
 t+=P(355,454).replace(r"of \cite[\S14]{L}",r"in Section~\ref{checks}")
 t+=P(455,455)+r"""\begin{proposition}\label{pairresult}
If $\chi(G(P))\ge6$, then $m(P)\ge466$.
\end{proposition}
\begin{proof}
Suppose $P$ is a counterexample and
"""+P(457,518)+r"""This proves the proposition subject to the finite checks below.
\end{proof}

"""
 t+=P(521,526)+r"""Use the subdivision in the program
"""+P(528,541).replace(r"\eqref{base}",r"\eqref{cell}")
 t+=r"""For $I(\beta)$ apply the horizontal test $|U_\beta|\le w/2$
and intersect the interval for $\A$ with
"""+L(1872,1875)+P(542,546).replace(' For inner intervals retain only horizontal','')+r"""Enclose $\rho$ by integer square roots and require the same
outward rounding in all products and quotients.
For inner intervals retain only horizontal
"""+P(547,554)
 t+=r"""Round $1-|\A|/B_*$ and $1-|R_2|/B_*$ up from lower volume
bounds to units of $1/H$, giving $b_1$ and $b_2$. For
\eqref{g} sum the two upper volumes before dividing and
round each of the $21600$ values up in units of $1/H$.
The largest numerator is $5560917$. These are the values
in \texttt{profile.dat}. The six same-chain values
$U_{ii}(0)$ vanish by direct substitution in these bounds.

"""+P(555,569)
 t+=r"""For both \eqref{g} and \eqref{discount} use $21600$ closed
angular intervals of width $1/60$ degree in $\beta$.
"""+L(1896,1906)+r"""For \eqref{discount} and
"""+P(577,592).replace(" For $g$ use the upper estimates","")+r"""
"""+P(595,630).replace(r"as in \cite[\S14]{L}",r"as follows")
 t+=L(1952,1959).replace(" The direct check in","")+r"""These upper bounds use no positivity assumption. The direct
check in \texttt{checks.py} also performs the
$5\cdot126\cdot360^3$ four-chain evaluations without skipping any.

"""+P(636,647)+r"""For the signed 64-bit volume arrays the numerators in
the rational formulas for $s,c$ are at most $2S(12\cdot2048)^2$,
and the intermediate products are bounded by $100S^2$.
Each sum of products of scaled widths
"""+P(650,662)
 t+=L(435,436)+r"""We have finished with the hexagonal colouring. In the rest
of the paper $F$ counts distant pairs and $H$ denotes a kernel.
"""+L(437,566).replace("83\\le n\\le84","84\\le n\\le85").replace("m\\ge458","m\\ge466").replace(">5100",">5206").replace("N=84","N=85").replace("N-1=83","N-1=84").replace("N/2=42","N/2=85/2")
 t+=L(567,567)+r"""Take $t_1=7/10$, $t_2=19/5$ and put
\[
 \tau=\frac{9893}{10000},\qquad
 (u_1,u_2)=\frac1{10000}(64690,159215),
 \qquad (R_1,R_2)=\frac{(9326,9160)}{840000},
\]
\[
 (U_2,U_3,U_4,U_5)=
 \frac1{10000}\left(\frac{1217}{83},\frac{6529}{42},
                       \frac{100}{83},\frac{332}{42}\right).
\]
Let $a^0_j,b^0_k$ be the functions of Table~\ref{coeff}. Use
\begin{align*}
 A_j&=85\tau R_j,& a_j&=a^0_j/\tau,& \lambda_j&=u_j/\tau,\\
 B_k&=D_k\tau U_k,& b_k&=b^0_k/\tau .
\end{align*}
"""+L(574,604).replace("-35137/10^4","-1757/500").replace("-33/1000","-346/10000")
 t+=L(605,605).replace("a_","a^0_").replace("b_","b^0_")+L(606,694)
 t+=r""" D(84)=\frac{8759693446543}{232400000000},\qquad
 D(85)=\frac{3804238486867}{99600000000}.
\]
Both coefficients are positive. Since $m\ge466$, the respective
lower bounds for $S+2F$ are
\[
  \frac{617581348244519}{116200000000}>5206,\qquad
  \frac{261647563440011}{49800000000}>5206 .
\]
\end{proof}

"""+L(706,707)+r"""The programs \texttt{dual85.py} in \cite{prior} and
\texttt{cert.py} in the accompanying material verify
"""+L(709,806).replace("Check the first assertion",r"""In evaluating $H$ the products $A_j a_j/N=R_j a^0_j$
and $B_k b_k/D_k=U_k b^0_k$ allow direct use of the table
without any factor of $\tau$. Check the first assertion""")
 t+=L(807,807)+r"""For the ordinary interpolated rows start with $[0,2]$ for
$c=0,1$, using the shorter diagonal for $c=2$ as explained
below.
"""+L(809,823).replace("three values of $c$. Also","Also")
 t+=r"""For a radial term in $P_c$ use the lower bound on $\phi_j$
in the first summand and the upper bound in the second.
Bound the squared expressions by the larger value at the
endpoints of the coefficient interval. Use the upper bound
on the Chebyshev polynomial in the negative term.

"""+L(1304,1308)+L(824,836)+r"""explicit.
"""+L(1310,1321)+r"""All intervals were accepted. This proves
Lemma~\ref{lem:certificate}.

"""
 t+=L(843,852)+r"""Either inequality suffices here.

\begin{proof}[Conclusion of the proof of Theorem~\ref{thm:main}]
"""+L(860,861)+r"""so $m\ge466$ by Proposition~\ref{pairresult}. Every $d_v$
is at least five, since any
"""+L(863,886)+r"""both crossing inequalities therefore gives
\[
 \frac C4\ge
 \max\left(\frac{37m-155(n-2)}9,\frac{73m-305(n-2)}{18}\right).
\]
"""+L(891,896).replace("458","466")+r""" 83 & 42506/9 & 42628/9\\
 84 & 44620/9 & 44732/9\\
 85 & 15584/3 & 5206
\end{array}
\]
If $n\le83$, using $\binom d2\ge11d-66$ for integral $d$ gives
$S+2F\ge22m-66n\ge4774>42628/9$, a contradiction.
Suppose now $n=84$ or $85$, so $S+2F\le5206$.
"""+L(905,920).replace("5476>5100","5593>5206")
 t+=L(1975,2004)+r"""\bibitem{previous} \emph{Five-colourings of planar point sets with few unit distances},
Peano Proofs, version 1.47.0 (2026),
\href{https://github.com/elliotglazer/peano-proofs/blob/public-v1.47.0/releases/v1.47.0/lower.pdf}{article}.
\end{thebibliography}
\end{document}
"""
 before,t=t.split(r"\subsection{The base and its completions}")
 before=re.sub(r"(?<![a-zA-Z{])H(?![a-zA-Z]|=1)",lambda m:r"\mathcal H",before)
 t=before+r"\subsection{The base and its completions}"+t
 return t

def run(write=False):
 t=paper()
 assemble.audit(t)
 p=root/"lower.tex"
 if write:p.write_text(t,encoding="utf8",newline="\n")
 if p.read_text(encoding="utf8")!=t:raise ArithmeticError("article drift")
 print("lower.tex",assemble.pin(p))
if __name__=="__main__":run("--write" in sys.argv[1:])
