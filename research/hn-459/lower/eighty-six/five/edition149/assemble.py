"""Reproduce the article from the frozen 1.48.0 source and ordered.tex."""
from pathlib import Path
import argparse
import re
import hashlib

def pinned(path,pin):
    data=path.read_bytes().replace(b'\r\n',b'\n')
    if hashlib.sha256(data).hexdigest()!=pin:
        raise ValueError("wrong archive source "+path.name)
    return data.decode('utf8').splitlines()

def section(lines,start,end):
    if not 1<=start<=end<=len(lines):
        raise ValueError('line range')
    return '\n'.join(lines[start-1:end])+'\n'

def edit(s,*replacements):
    for old,new in replacements:
        if old not in s:
            raise ValueError('missing source text '+old)
        s=s.replace(old,new)
    return s

def number(s,label):
    return edit(s,(r'\[',r'\begin{equation}\label{'+label+'}'),(r'\]',r'\end{equation}'))

def table(rows):
    data={}
    for row in rows:
        k,I,val=row.split()
        data.setdefault(I,{})[int(k)]=int(val)
    triples=sorted(i for i in data if len(i)==3)
    fours=sorted(i for i in data if len(i)==4)
    if len(triples)!=6 or len(fours)!=21:
        raise ValueError("angular table")
    t=r"""\begin{table}[tbp]
\centering\small
\setlength{\tabcolsep}{4pt}
\caption{Upper bounds for $H B(I)$ in Lemma~\ref{angular}.
The lengths are given in nondecreasing order.}\label{tab:ordered}
\begin{tabular}{c|rrrrrr}
"""
    def line(vals):return ' & '.join('$'+str(z)+'$' for z in vals)+r'\\'+'\n'
    t+=line(['I']+triples)+r'\hline'+'\n'
    t+=line(['k=3']+[data[i][3] for i in triples])
    t+=r"""\end{tabular}

\medskip
\begin{tabular}{c|rrrrrr}
$I\backslash k$&4&5&6&8&12&15\\\hline
"""
    for i in fours:
        t+=line([i]+[data[i][k] for k in (4,5,6,8,12,15)])
    return t+r"""\end{tabular}
\end{table}

"""

def article(parent,supplement,rows):
    def A(i,j): return section(parent,i,j)
    def B(i,j): return section(supplement,i,j)
    t=edit(A(1,33),('465 unit pairs','467 unit pairs'),('466','468'))
    t+=r"""unit pairs. For $n\le86$, a distance inequality for triples and
the crossing number of a graph drawn with circular arcs give
an upper bound of $5n+42$ on the number of unit pairs. The
finite calculations use integer and rational arithmetic.
"""
    t+=edit(A(37,49),('466','468'))
    t+=r"""
\begin{theorem}\label{thm:cap}
Every set of $n\le86$ points in the plane determines at most
$5n+42$ unit pairs.
\end{theorem}
In particular a set of order $86$ requiring six colours would
have between $468$ and $472$ unit pairs.
"""
    t+=A(50,61)
    t+=r"""Earlier versions gave $84$ vertices and $451$ unit pairs
\cite{H}, then $85$ and $458$ \cite{prior}, $85$ and $459$
\cite{previous}, and $86$ and $466$ \cite{earlier}. We give
the full argument here. The key event is a placement with
exactly four monochromatic edges. At a vertex completing one
of these edges, certain placements require \emph{exactly one}
monochromatic incident edge. We bound the measure of this
event by studying a list of angular intervals. At an endpoint
of the base, we may exclude placements with a second
monochromatic edge in a different chain of unit directions
spaced at $60^\circ$. We choose the competing chain separately
for each base and use a packing argument to estimate the
resulting savings. Bounds on sums of the largest degrees then
give the lower bound on the number of unit pairs without any
restriction on the order. The second theorem uses a separate
distance calculation.

"""
    t+=A(79,654)
    t+=r"""case. Put $F_4=F\mathbf1_{\{X=4\}}$. By Proposition~\ref{prop:bad}
and Lemma~\ref{four}, for every placement off the boundaries,
"""
    t+=edit(A(656,793),(r'\tfrac12F\ge5',r'\tfrac12F_4\ge5'))
    t+=r"""triangles at $x$ and all unit rays at $x$.

\subsection{A single incident edge}
Suppose $\chi(G(P))\ge6$ and $X=4$. If $x$ is active in
$\A$, its incident bad edges have type $A$. The only active
vertices of bad degree greater than one lie in the triangle
of Lemma~\ref{matching}, but Lemma~\ref{lem:apex} rules out
type $A$ there. Hence $x$ has exactly one incident bad edge.

"""
    t+=B(90,146)
    t+=number(B(147,150).split(r'\tag{1}')[0].rstrip()+'\n\\]\n','eq:hit')
    t+=edit(B(151,192),('volume of (1)',r'volume of \eqref{eq:hit}'),
            (r'intervals of \cite{base}',r'intervals of Section~\ref{checks}'))
    t+=number(B(193,197).split(r'\tag{2}')[0].rstrip()+'\n\\]\n','eq:weight')
    t+=edit(B(198,220),('Sum (2)',r'Sum \eqref{eq:weight}'),
            (r'as in \cite{base}',r'as in \eqref{g}'))
    t+=r"""In estimates involving $F_4$ we assume throughout that
$\chi(G(P))\ge6$. Let $t_x$ be the number of unit triangles at $x$. For the
contribution from $\A$ to $F_4$, sum the bound of
Lemma~\ref{volume} over the triangles with apex $x$, or bound
the union for each triangle by the sum of its individual
ray volumes without imposing $X=4$. In units of $B_*$ this
gives the upper bound
\begin{equation}\label{clamp}
               C'_x=\min\{C_x,0.235t_x\}.
\end{equation}

"""
    t+=A(815,859)
    t+=r"""For each vertex $x$ consider its maximal chains. Every
ray in a chain of length at least two gives a triangular base
starting at $x$. Its mark $\sigma$ is $+$ if only the next
ray at $+60^\circ$ is present, $-$ if only the previous one
"""

    t+=r"""is present, and $2$ if both are present.
"""
    t+=edit(B(229,244),('chains by $p$','chains at an endpoint $x$ by $p$'),
            (r'of \cite{base}',r'of \eqref{discount}'))
    t+=edit(A(870,878),(r'\E F\le',r'\E F_4\le'),('Z_x/2','Z_x^*/2'),
            ('counted in $F$','counted in $F_4$'))
    t+=r"""At each end choose the competing chain giving the largest
subtraction for that base ray. The events within that chain
are disjoint by Lemma~\ref{disjoint}. Average the two valid
subtractions over the two ends, using zero if no competitor
exists. This gives the term $Z_x^*/2$ in the sum.
"""
    t+=A(884,909)
    t+=r"""Write $v=2u_x=d-n_1$. Consequently
\begin{equation}\label{eq:price}
 \E F_4\le p_*\sum_x Q_x,\qquad
 Q_x=b_1(v-t_x)+b_2(t_x-v/2)+C'_x-Z_x^*/2.
\end{equation}
Here $d,v,k,n_i$ refer to the vertex in the summand.

"""
    t+=edit(B(263,284),(r'of \cite{base}',r'of Section~\ref{checks}'))
    t+=number(B(285,288).split(r'\tag{3}')[0].rstrip()+'\n\\]\n','eq:packing')
    t+=B(289,292)
    t+=A(942,961)
    t+=edit(A(965,978),('For $r=\\min(k,4)$','For $2\\le r\\le4$'),
            ('is convex. Write','is convex.'))
    t+=edit(B(293,303),(r'of \cite{base}','as defined above'))
    t+=number(B(304,307).split(r'\tag{4}')[0].rstrip()+'\n\\]\n','eq:subsets')
    t+=edit(B(308,409),(r'\texttt{bounds.txt}',r'Table~\ref{tab:ordered}'),(r'in \cite{base}',r'for \eqref{maximum}'),
            (r'of \cite{base}',r'of Section~\ref{checks}'))
    t+=table(rows)
    t+=edit(B(410,462),('(4)',r'\eqref{eq:subsets}'),
            ('original\ntable',r'table for \eqref{maximum}'+'\n'),
            ('the mean in','the average in'),('\n and Lemma', '\nand Lemma'))
    t+=edit(A(993,1023),('466','468'),('465','467'))
    t+=r"""Since $\sum_i d_i=2m\le934$, we obtain
"""
    t+=B(469,474)+'\n'
    t+=B(479,487)
    t+=B(488,492)
    t+=r"""This contradiction proves the proposition.
\end{proof}

"""
    t+=A(1064,1114)+A(1130,1208)
    t+=r"""For the single-ray bound, \texttt{one.py} uses the coarser
rectangles of Lemma~\ref{volume}. For the competing chains,
\texttt{angles.py} gives the additional bounds in
Lemma~\ref{angular}, with \texttt{bounds.txt} recording the
values for triples and quartets. For each of the $41011$
tuples, \texttt{vertex.py} uses these estimates and the packing
bounds \eqref{eq:packing}, then evaluates the degree recurrence
by suffix maxima. It records $169$ values of $N_h$,
the resulting bounds $q_d$ and the largest of the $176$ final
maxima. The checks in \texttt{controls.py} include a reverse
interval recurrence and direct aggregation of the bounds on
five-chain subsets.

"""
    t+=A(1221,1230)
    t+=r"""and sums of at most ten knots fit in a signed 64-bit word.
For the single-ray recurrence each partial sum in a prefix
table is bounded by $1024\cdot32(S/35)(6S/5)$. With $M$ one
more than the largest upper prefix for $j_0$, the program
checks $10M<2^{63}$ before the recurrence and the bound $2M$
on each completed row. A transition adds a weight bounded by
$2M$.
In the ordered sums of Lemma~\ref{angular} there are at most ten
pair terms with coefficients at most $28$, and at most $30$
ray losses, each at most $6H$, with coefficients at most four.
Even doubling to clear the halves in the pruning bounds,
the magnitudes are below $10^{15}$.
The binomial sums use unbounded integer or rational operations.
The degree recurrence uses signed 64-bit integers, with
$-10^9$ for unattainable entries. Even adding $186$ times
$430\cdot92$, an upper bound on a price, to this value
leaves it negative, so such entries cannot affect the answer.

"""
    t+=A(1238,1251)
    t+=r"""Put
\[
 U(n)=n(n-1)-\frac{2}{9}\bigl(73(5n+43)-305(n-2)\bigr).
\]
\begin{proposition}\label{prop:distances}
Suppose $81\le n\le86$, $m\ge5n+43$ and the diameter of $P$ is
at most six. Then $S+2F>U(n)$.
"""
    t+=edit(A(1255,1508),('N=85','N=86'),('N-1=84','N-1=85'),('N/2=85/2','N/2=43'),
            ('9893','9775'),('64690,159215','64257,158205'),
            (r'A_j&=85\tau',r'A_j&=86\tau'),('-346/10000','-337/10000'))
    t+=r"""\[
 D(81)=\frac{4175031568287}{116200000000},\qquad
 D(86)=\frac{4465350708797}{116200000000}.
\]
Thus $D(n)$ is positive and affine on this interval with
slope less than $1/2$. Since $m\ge5n+43$, it suffices to
show that
\[
 \beta\binom n2+(5n+43)D(n)-U(n)>0 .
\]
The left side is a concave quadratic since its leading
coefficient is less than $\beta/2+5/2-1<0$. Its values
at the two endpoints are respectively
\[
 \frac{336753114583}{2334375000}>144,\qquad
 \frac{2741481348829}{1045800000000}>2 .
\]
"""
    t+=edit(A(1519,1674),('cert.py','cap86.py'))
    t+=r"""{[0,2]},\ c=0&335&13\\
{[0,2]},\ c=1&5993&14\\
\text{shorter diagonal},\ c=2&9466&14\\
{[2,6]},\ c=0,\ \text{right extension}&683&13
"""
    t+=A(1679,1695)
    t+=r"""\begin{proof}[Proof of Theorem~\ref{thm:cap}]
Suppose there is a counterexample, and choose one of smallest
order $n$. Write $m=m(P)\ge5n+43$. Clearly $n\ge3$.
Deleting any vertex of degree at most five would leave a
smaller counterexample, so every degree is at least six.

"""
    t+=A(1703,1729)
    t+=r"""Using the second bound and $m\ge5n+43$ gives $S+2F\le U(n)$.
On the other hand $\binom{d}{2}\ge10d-55$ for integral $d$,
so that
\[
 S\ge20m-55n\ge45n+860.
\]
For $3\le n\le80$ this already exceeds $U(n)$, by checking
the two endpoints and using convexity of $U$. Hence $81\le n\le86$.

"""
    t+=edit(A(1744,1752),(r'a,b\ge6',r'a,b\ge7'),(r'\ge6(n-6)',r'\ge7(n-7)'))
    t+=r"""The last inequality uses $7\le\min(a,b)\le n/2$. We obtain
$S+2F\ge59n+762>U(n)$, again by checking the endpoints.
Therefore the diameter is at most six, contradicting
Proposition~\ref{prop:distances}.
\end{proof}

\begin{proof}[Conclusion of the proof of Theorem~\ref{thm:main}]
By Proposition~\ref{pairresult} a set requiring at least
six colours determines at least $468$ unit pairs. A set on
at most $85$ vertices determines at most $5\cdot85+42=467$
by Theorem~\ref{thm:cap}. This proves both assertions.
\end{proof}

"""
    t+=edit(A(1760,1792),('{thebibliography}{9}','{thebibliography}{10}'))
    t+=r"""\bibitem{earlier} \emph{Five-colourings of planar point sets with at most 465 unit pairs},
Peano Proofs, version 1.48.0 (2026),
\href{https://github.com/elliotglazer/peano-proofs/blob/public-v1.48.0/releases/v1.48.0/lower.pdf}{article}.
"""
    t+=A(1793,1794)
    return '\n'.join(line.rstrip() for line in t.splitlines())+'\n'

def checks(t):
    labels=re.findall(r'\\label\{([^}]+)\}',t)
    refs=set(re.findall(r'\\(?:eq)?ref\{([^}]+)\}',t))
    bib=set(re.findall(r'\\bibitem\{([^}]+)\}',t))
    cited=set(re.findall(r'\\cite(?:\[[^]]+\])?\{([^}]+)\}',t))
    if len(labels)!=len(set(labels)) or refs-set(labels) or bib!=cited:
        raise ValueError((labels,refs-set(labels),cited^bib))
    stack=[]
    for name,where in re.findall(r'\\(begin|end)\{([^}]+)\}',t):
        if name=='begin': stack.append(where)
        elif not stack or stack.pop()!=where: raise ValueError(where)
    if stack or t.count(r'\[')!=t.count(r'\]') or t.count('$')%2:
        raise ValueError('unclosed delimiter')
    for word in ['cert.py','0.345','5206','465$ for','{inactive}', 'cite{base}',
                 'D(85)','\\tag{']:
        if word in t: raise ValueError(word)
    if re.search(r'(?i)\b[a-z]:[\\/]',t):raise ValueError('local path')
    print(len(t.splitlines()),'lines,',len(labels),'labels,',len(bib),'references')

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('parent',type=Path,help='public-v1.48.0 article lower.tex')
    ap.add_argument('--supplement',type=Path)
    ap.add_argument('--check',action='store_true')
    args=ap.parse_args()
    folder=Path(__file__).resolve().parent
    source=args.supplement or folder.parent/'ordered/ordered.tex'
    a=pinned(args.parent,'d674accf18dc059ae9b50c0c93cabdcbc319a51de45a0468bb282601897a2c26')
    b=pinned(source,'2acbeaf920d65194b88d92c0ed991b758fbc66e98668346b94b7c32608be136e')
    rows=pinned(source.with_name("bounds.txt"),'c051075a335d49b41af4ac8f3cf1e99355ae637ba253cd2715916db88cca6e45')
    t=article(a,b,rows)
    checks(t)
    data=t.encode('utf8')
    out=folder/'lower.tex'
    if args.check:
        if out.read_bytes().replace(b'\r\n',b'\n')!=data:
            raise ValueError('reassembly failed')
    else:
        out.write_bytes(data)
    print(hashlib.sha256(data).hexdigest(),' lower.tex')
    print('PASS')
if __name__=='__main__': main()
