"""Reproduce distances.tex from the earlier article and two exact coefficient lists."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
import argparse
import re

def load(path,pin):
    data=path.read_bytes().replace(b'\r\n',b'\n')
    if sha256(data).hexdigest()!=pin:raise ValueError(path.name)
    return data.decode("utf8").splitlines()

def article(source,tables):
    def A(i,j):return '\n'.join(source[i-1:j])+'\n'
    def repair(x):return x.replace('2}^5','1}^5').replace('2^{-20}','2^{-25}').replace('2^{20}','2^{25}')
    t=A(1,6)+r"""\hypersetup{pdftitle={A bound on unit distances in sets of at most 86 points}}
"""+A(8,16)+r"""\title{A bound on unit distances in sets of at most 86 points}
\author{}\date{}
\begin{document}
\maketitle
\begin{abstract}
We prove that a set of $n\le86$ points in the Euclidean plane
determines at most $5n+39$ unit pairs. The proof combines
a drawing by circular arcs with inequalities involving the
distances from a point to the ends of a unit segment.
We select arcs in pairs and estimate the number of arcs with
unique support by summing a quadratic potential. A second
certificate gives $5n+40$ with a weaker crossing inequality
and independent sampling. Both computations use rational
interval bounds.
\end{abstract}

\section{Introduction}
Let $P$ be a set of $n$ distinct points in the Euclidean plane,
and let $G$ be the graph on $P$ joining every two points at
distance one. Put $m=|E(G)|$.
\begin{theorem}\label{limit}
If $n\le86$ then $m\le5n+39$.
\end{theorem}
In particular $86$ points determine at most $469$ unit pairs.
Together with the lower bound of $468$ pairs in \cite{five},
this leaves only the counts $468$ and $469$ for the number
of unit pairs on a set of order $86$ requiring six colours.

Our starting point is the arc drawing of Ágoston and Pálvölgyi
\cite[Proposition~12]{AP} and the distance inequalities of
\cite{earlier}. We use an ordinary Euclidean embedding, a
circular Fourier embedding and five angular frequencies.
The estimate $m\le5n+40$ follows from these ingredients and
the conference crossing inequality \cite[Theorem~6(a)]{GD}.
To prove Theorem~\ref{limit} we also exploit a gain in the
selection of the arcs. The stronger conclusion uses
\cite[Theorem~4(a)]{BK}. We include both arguments and
their coefficients.

Write $N(x)$ for the neighbours of $x$ and $d_x=|N(x)|$.
"""
    t+=A(84,92)
    t+=r"""For an unordered pair $\{x,z\}$ of distinct points write
"""
    t+=A(1244,1250)
    t+=r"""
\section{Choice of arcs}
We use two linear lower bounds for the crossing number. The
journal and conference versions, respectively, assert for
each simple graph $\Gamma$ on $n>2$ vertices that
\[
 \crn(\Gamma)\ge a|E(\Gamma)|-b(n-2),\qquad
 (a,b)=\left(\frac{37}9,\frac{155}9\right)
 \quad\text{or}\quad
 \left(\frac{73}{18},\frac{305}{18}\right).
\]
We draw the arcs under the assumption that $G$ has minimum
degree at least three.
"""
    t+=A(1703,1718)
    t+=r"""Fix such a perturbation. An arc has \emph{single support}
if its pair of endpoints occurs only once. Let $s$ be the
number of these arcs. Each remaining support has two arcs.

\begin{lemma}\label{choose}
With the journal constants one has
\[
 S+2F+\tfrac29s\le n(n-1)-4\{am-b(n-2)\}.
\]
With the conference constants the same inequality holds
without the term $2s/9$.
\end{lemma}
\begin{proof}
The baseline rule chooses one of the two arcs on each double
support uniformly, and keeps each single arc with probability
$1/2$. All support choices are independent. This gives a
simple graph of expected size $m$. Each crossing survives
with probability at most $1/4$, so the expected value of
\[
       a\,(\text{number of retained arcs})-
           (\text{number of surviving crossings})
\]
is at least $am-C/4$. Every outcome has value at most
$b(n-2)$. This proves the conference assertion.

For the journal estimate choose a maximal matching in the
graph on the single arcs in which adjacency means crossing in
the fixed drawing. For each matched pair keep exactly one arc,
chosen uniformly. Keep different pairs independent and use
the baseline rule elsewhere. Each matched pair increases the
expectation by at least $1/4$, since the crossing between its
members cannot survive and all other crossing probabilities
are unchanged.

The unmatched single arcs have no crossings with one another.
Having made the other choices, optimize each of these arcs
separately. If it has $j$ crossings with retained arcs,
the gain over its previous conditional expectation is
$|a-j|/2\ge1/18$, since $j$ is an integer. A matched pair
gained more than $2/18$. Thus the expected value increases
by at least $s/18$, proving the assertion.
\end{proof}

\subsection{An estimate for the number of single arcs}
Put $N=86$ and assume $n\le N$. Define
\[
 E(r,s)=\frac{(|r^2-s^2|-2)_+}{1161},\qquad
 \mathcal E=\sum_{\{x,y\}\in E(G)}
       \sum_{z\in P\setminus\{x,y\}}E(|x-z|,|y-z|),
 \qquad \kappa=\frac{29}{40}.
\]
Here and below $v_+=\max(v,0)$.
\begin{lemma}\label{single}
One has
\[
 \tfrac29 s\ge
       \frac{4n}{27N}\left(m-\frac{22}{7}\kappa n\right)
       -\mathcal E.
\]
\end{lemma}
\begin{proof}
Fix $w\in P$ and assign to each directed incidence at a
unit edge $xy$ the number
\[
       p(y,x)=(y-w)\cdot(y-x)
              =\frac{1+|y-w|^2-|x-w|^2}{2}.
\]
On an arc about $x$ with endpoints $y,z$ take the sum
$p(y,x)+p(z,x)$. The sum over all arcs is $2m$, since
each incidence occurs twice and $p(y,x)+p(x,y)=1$.

The two arcs of a double support $\{y,z\}$ have centres
$x,x'$ with $x+x'=y+z$. Their joint contribution is exactly
\[
       (y-w)\cdot(y-z)+(z-w)\cdot(z-y)=|y-z|^2 .
\]
If the arc angles at their respective centres are
$\theta,\theta'$, this equals
$(1-\cos\theta)+(1-\cos\theta')\le\kappa(\theta+\theta')$.
For completeness, $1-\cos u\le\kappa u$ follows on $[0,\pi/2]$
by convexity and on $[\pi,\infty)$ by the bound two. On
$[\pi/2,\pi]$ use the tangent lower bound for the convex
function $\kappa u-1+\cos u$ at $u=233/100$. Its value there
exceeds $0.0009$ and the absolute derivative is below $0.0004$,
by the alternating expansions for sine and cosine through
terms of indices six and seven, starting at zero.
Every point of the interval lies within distance one of $233/100$.
Thus double supports contribute at most $2\pi\kappa n$.

For the single arcs bound each incidence by
$3/2+(p(y,x)-3/2)_+$. A directed incidence occurs in at most
two of them. For a fixed unit edge $xy$, adding the two
positive parts for its orientations gives
$(\bigl||y-w|^2-|x-w|^2\bigr|-2)_+/2$. This vanishes for $w=x,y$.
Averaging over $w$ therefore yields
\[
       2m\le 2\pi\kappa n+3s+\frac{1161}{n}\mathcal E.
\]
Multiply the rearranged bound for $s$ by $2n/(9N)$ and use
$1161=27N/2$, $n\le N$ and $\pi<22/7$.
\end{proof}

\section{A distance inequality}
Use $\delta=1$ for the journal estimate and $\delta=0$ for
the conference estimate. Write $\gamma,\beta,\eta$ and the
other coefficients below for the corresponding data set.
"""
    t+=A(1259,1272)
    t+=r"""We also put $\phi_0(r)=r^2$.
"""
    t+=A(1274,1286).replace('For $t>0$','For $t\\ge0$')
    t+=A(1287,1294).replace('To prove this take','For $t>0$ take').replace('one. Set','one. For $t=0$ the choice $f_x=x$ gives the same identity. Set')
    t+=A(1295,1371).replace('N-1=84','N-1=85').replace('N/2=85/2','N/2=43')
    t+=r"""\subsection{Two finite certificates}
Use frequencies $t_1=0$ and $t_2=191/50$ and constants
$(\lambda_1,\lambda_2)=(31/5,16)$. The following lists give
the remaining parameters multiplied by $10^7$.
\[
\begin{array}{c|rr}
 &\delta=0&\delta=1\\\hline
"""
    pars=['\\gamma','\\beta','\\eta','A_1','A_2']+['B_'+str(j)for j in range(1,6)]
    weights=[list(map(int,' '.join(v[1:4]).split()))for v in tables]
    for title,u,v in zip(pars,*weights):t+=f' {title}&{u}&{v}'+r'\\'+'\n'
    t+=r"""\end{array}
\]
The seven piecewise affine coefficient functions
$a_1,a_2,b_1,\ldots,b_5$ are defined in the Appendix.
Write $\phi_j=\phi_{t_j}$ with the subscript $j$ now denoting
the index of a frequency. Set
"""
    t+=repair(A(1390,1403)).replace('H(r,s)+H(s,r),',r'H(r,s)+H(s,r)-\delta E(r,s),')
    t+=r"""last row of the corresponding certificate. For $\delta=0,1$
respectively, put $q=16,32$. The five angular coefficients
vanish on $[0,1/q]$. Set $g_k(0,1)=0$
"""
    t+=A(1410,1415)+A(1466,1476)
    t+=r"""\begin{proposition}\label{estimate}
For a set of $n\le86$ points of diameter at most six,
\[
 S+2F-\delta\mathcal E\ge\beta\binom n2+mD(n),
\]
where
\[
 D(n)=\eta+2H(1,0)+(n-2)\gamma
    +2\sum_{j=1}^2 A_j(\lambda_j n/N-1)-\sum_{k=1}^5B_k .
\]
\end{proposition}
\begin{proof}
"""
    t+=repair(A(1478,1486))
    t+=r"""with a third point. They sum to $\delta\mathcal E$ plus the sum
of $m(n-2)$ values $K(r,s)$. Count
"""
    t+=A(1488,1502).replace(r'We conclude that','Rearrangement proves the claim.')
    t+=r"""\end{proof}
For reference, the exact affine functions for $\delta=0,1$ are
\begin{align*}
 D_0(n)&=\frac{275700829}{537500000}n
                 -\frac{853602214203}{182750000000},\\
 D_1(n)&=\frac{219495283}{430000000}n
                 -\frac{17110886078826413}{3655000000000000}.
\end{align*}

\section{Conclusion of the proof}
In the two cases $\delta=0,1$ we claim that
$m\le5n+40-\delta$. Suppose otherwise and take a counterexample
of smallest order. Write $m_0=5n+41-\delta$, so $m\ge m_0$
and $n>2$. Deleting a vertex of degree at most five would
leave a smaller counterexample. Every degree is therefore
at least six. Put
\[
 U(n)=n(n-1)-4(am_0-b(n-2)),\qquad
 A(n)=\frac{4n}{27N}\left(m_0-\frac{22}{7}\kappa n\right).
\]
Here the crossing constants are the conference pair when
$\delta=0$, the journal pair when $\delta=1$. Lemma~\ref{choose}
gives $S+2F\le U(n)$. Also $\binom d2\ge10d-55$ for integral
$d$, so $S\ge20m_0-55n$. This exceeds $U(n)$ when
$3\le n\le79$, as is seen by checking the endpoints and using
convexity of $U$.

"""
    t+=A(1744,1752).replace('a,b\\ge6','a,b\\ge7').replace('\\ge6(n-6)','\\ge7(n-7)')
    t+=r"""Here $a,b$ are temporary names for the two neighbourhood sizes
and $7\le\min(a,b)\le n/2$. This gives
$S+2F\ge20m_0-55n+14(n-7)>U(n)$ throughout $80\le n\le86$,
again by checking the endpoints. Thus the diameter is at most
six. In the two cases respectively, the minimum margins for
orders $3$ to $79$ are $67,377/9$, and those with diameter
greater than six for orders $80$ to $86$ are $1300/3,3674/9$.

Combine Lemmas~\ref{choose} and \ref{single} with
Proposition~\ref{estimate}. Since both $D_\delta(n)$ are
positive in the remaining range, we get
\[
 U(n)\ge S+2F+\delta\bigl(A(n)-\mathcal E\bigr)
  \ge\beta\binom n2+m_0D_\delta(n)+\delta A(n).
\]
The rightmost expression minus $U(n)$ is a concave quadratic.
Indeed both slopes of $D_\delta$ are below $0.514$, both
values of $\beta$ are less than $-3.58$, and the coefficient of
$n^2$ in $A$ is less than $0.005$. Substitution gives the
following strict lower bounds for the difference.
\[
 \begin{array}{c|rr}
 \delta& n=80&n=86\\\hline
 0&162&3\\
 1&157&1
 \end{array}
\]
For example at $\delta=1$, $n=86$ the two terms on the right
from the distance calculation and the gain from single arcs
are respectively
\[
 \frac{1947726031170158589}{365500000000000}
 \quad\text{and}\quad \frac{38366}{945}.
\]
Their sum exceeds $48310/9$ by
$121369491159973321/69079500000000000$.
Thus both claims follow by contradiction. This proves
Theorem~\ref{limit}.

\section{Rational verification}\label{sec:verifydist}
The programs \texttt{linecap.py} and \texttt{biased.py} check
Lemma~\ref{lem:certificate} for $\delta=0,1$, respectively.
We describe their grids and stopping tests.
\subsection{The functions of one distance}
Use grid spacing $2^{-22}$ for $\delta=0$ and $2^{-25}$ for
$\delta=1$. At grid points enclose the two radial functions
on the grid of spacing $10^{-9}$. For the first use the square
of the argument. For the second use
"""
    t+=A(1531,1543).replace('both positive denominators','the positive denominator')
    t+=r"""
A prime denotes differentiation with respect to the argument $r$.
For $j=2$, differentiation under the integral gives
"""
    t+=A(1546,1549)
    t+=r"""with $(D^\prime_2,E^\prime_2)=(3,6)$, as follows by the
same rational estimates. For $j=1$ take
$(D^\prime_1,E^\prime_1)=(12,2)$.
"""
    t+=A(1552,1564)
    t+=r"""Check the first assertion of Lemma~\ref{lem:certificate} with
"""
    t+=repair(A(1568,1605)).replace('1/8','1/q').replace('all four','all five')
    t+=r"""Add these bounds for the two orientations. To include the
subtraction $\delta E$, add $2\delta/1161$ to get $M$.
Indeed $K$ is the minimum of three smooth functions on each
polygon, obtained by using in place of $1161E$ the expressions
$0,r^2-s^2-2,s^2-r^2-2$. Each of the three has second derivative
bounded in absolute value by $M$ on the segments in question.

For a square of side $h$, check that $K$ at all feasible corners
exceeds $\gamma+Mh^2/4$. To justify this test, take a point $p$
of the polygon and a random feasible corner $X$ of mean $p$,
using any convex representation. Choose one of the three
functions $f$ attaining the minimum at $p$. Taylor's formula
on the segments from $p$ to $X$ gives
\[
 \mathbb E K(X)-K(p)\le \mathbb E f(X)-f(p)
 \le\frac{M}{2}\mathbb E\|X-p\|_\infty^2\le Mh^2/4,
\]
"""
    t+=A(1617,1621)
    t+=r"""The two verifications accept respectively $69883$ and $170820$
polygons, including degenerate ones, at maximum depth five.

"""
    t+=A(1625,1649)
    t+=r"""For the penalty $E(r,1)=(r^2-3)_+/1161$ take the value at the
right endpoint before subtracting it.
"""
    t+=A(1650,1651)
    t+=r"""$[0,\epsilon(1+\lfloor\sqrt2/\epsilon\rfloor)]$, where
$\epsilon$ is the grid spacing.
"""
    t+=A(1653,1668)
    t+=r"""The terminal counts and maximum depths for each certificate
are as follows.
\[
\begin{array}{l|rr|rr}
 &\multicolumn{2}{c|}{\delta=0}&\multicolumn{2}{c}{\delta=1}\\
 \text{range and test}&\text{count}&\text{depth}&\text{count}&\text{depth}\\\hline
 {[0,2]},\ c=0&779&15&1850&17\\
 {[0,2]},\ c=1&27581&16&100580&18\\
 \text{shorter diagonal},\ c=2&28181&16&106209&18\\
 {[2,6]},\ c=0,\ \text{right extension}&3843&18&38504&20
\end{array}
\]
All intervals passed, proving Lemma~\ref{lem:certificate}.

\appendix
\section{Coefficients}
Each row after the initial column gives the seven coefficients
multiplied by $10^7$. Interpolate linearly in each block, using
the near block at $r=2$ and the special unit row at $r=1$.
The near and far blocks have spacings $1/q$ and $2/q$,
respectively. The interpolation across the ordinary knot at one
uses its ordinary row. Only the value at one is replaced.
"""
    for d,rows in enumerate(tables):
        q=int(rows[0])
        assert q==16*(d+1) and len(rows)==4*q+7
        for far,name in enumerate(["Near","Far"]):
            Y=rows[4+far*(2*q+1):4+(far+1)*(2*q+1)]
            rows2=[(i, v)for i,v in enumerate(Y)]
            if far:rows2.append((None,rows[-1]))
            for j in range(0,len(rows2),34):
                t+=r"""\begin{table}[p]
\centering
\scriptsize
\setlength{\tabcolsep}{3pt}
"""
                block=rows2[j:j+34]
                m=block[0][0]
                M=max(i for i,x in block if i is not None)
                expr="2+2i/q" if far else "i/q"
                t+=f"\\caption{{{name} block for $\\delta={d}$, $q={q}$. Rows $ {m}\\le i\\le {M}$ have $r={expr}$.}}\n"
                t+=r"""\begin{tabular}{r|rrrrrrr}
 $i$&$a_1$&$a_2$&$b_1$&$b_2$&$b_3$&$b_4$&$b_5$\\\hline
"""
                for i,x in block:
                    t+=('unit' if i is None else str(i))+'&'+'&'.join(x.split())+r'\\'+'\n'
                t+="\\end{tabular}\n\\end{table}\n"
    t+='\\clearpage\n'+A(1760,1773)
    t+=r"""\bibitem{earlier} \emph{Five-colourings of planar point sets with at most 465 unit pairs},
Peano Proofs, version 1.48.0 (2026),
\href{https://github.com/elliotglazer/peano-proofs/blob/public-v1.48.0/releases/v1.48.0/lower.pdf}{article}.
\bibitem{five} \emph{Five-colourings of planar point sets with at most 467 unit pairs},
Peano Proofs, working draft (2026),
\href{https://github.com/elliotglazer/peano-proofs/blob/public-v1.49.0/research/hn-459/lower/eighty-six/five/edition149/lower.tex}{working source}.
"""
    t+=A(1793,1794)
    return t

def verify(t):
    refs=set(re.findall(r'\\(?:eqref|ref)\{([^}]+)\}',t))
    labels=re.findall(r'\\label\{([^}]+)\}',t)
    assert len(labels)==len(set(labels)) and refs<=set(labels)
    cites=set(re.findall(r'\\cite(?:\[[^]]+\])?\{([^}]+)\}',t))
    bib=set(re.findall(r'\\bibitem\{([^}]+)\}',t))
    assert cites==bib
    stack=[]
    for cmd,name in re.findall(r'\\(begin|end)\{([^}]+)\}',t):
        if cmd=='begin':stack.append(name)
        else:assert stack.pop()==name
    assert not stack and t.count(r'\[')==t.count(r'\]') and t.count('$')%2==0
    assert t.count('{')==t.count('}') and t.count(r'\begin{table}')==6
    assert not re.search(r'\b[A-Z]:[\\/]',t)
    assert all(v not in t for v in ('N-1=84','N/2=85/2','k=2}^5','1/8$'))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('lower148',type=Path)
    p.add_argument('--check',action='store_true')
    args=p.parse_args()
    here=Path(__file__).resolve().parent
    a=load(args.lower148,'d674accf18dc059ae9b50c0c93cabdcbc319a51de45a0468bb282601897a2c26')
    b=load(here/'../limit470/line.txt','74c60d74442a2ac1968d44b5206a0aa1f468ff38267dc7fc239fe05f6e51b3a5')
    c=load(here/'biased.txt','0ca1128049f2fbcaef64293f8dcf014f7f1a7818be965c6d37102e1d76c25c6f')
    t=article(a,[b,c])
    verify(t)
    f=here/'distances.tex'
    raw=t.encode('utf8')
    if args.check:
        if raw!=f.read_bytes().replace(b'\r\n',b'\n'):raise ValueError(f.name)
    else:f.write_bytes(raw)
    print(f.name,sha256(raw).hexdigest())

if __name__=='__main__':main()
