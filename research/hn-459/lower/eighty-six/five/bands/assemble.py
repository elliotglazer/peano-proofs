"""Produce a single research article with the order-86 argument and all prior lemmas."""
from pathlib import Path
from hashlib import sha256
import re
root=Path(__file__).resolve().parent
def pin(p):return sha256(p.read_bytes().replace(b'\r\n',b'\n')).hexdigest()
def req(v,key):
 if not v:raise ArithmeticError(key)
def source(file):
 t=(root/file).read_text(encoding='utf8').splitlines()
 def part(a,b):
  return '\n'.join(t[a-1:b])+'\n'
 return part
def combined():
 L=source('../../../lower.tex')
 N=source('../../../continuation/narrow.tex')
 T=source('../active/triangles.tex')
 G=source('../fivesets/arcs.tex')
 B=source('order86.tex')
 text=L(1,10)+r"""\title{Five colours suffice for eighty-five planar points}
\author{}\date{}
\begin{document}
\maketitle
\begin{abstract}
Every set of at most $85$ points in the Euclidean plane
admits a five-colouring with no monochromatic pair at distance
one. A set requiring at least six colours determines at least
$459$ unit pairs. The proof starts with a four-colouring by
hexagons. If there are just four monochromatic unit segments,
at least two of them have an equilateral completion among the
endpoints of those segments. We estimate the probability of
such a completion by grouping unit directions at each point
into chains spaced at $60^\circ$ and bounding the contributions
of four chains at a time. A crossing estimate and a Fourier
inequality for triples give the complementary upper bound
on the number of unit pairs. The finite estimates are verified
by integer and rational arithmetic.
\end{abstract}

"""+L(31,53).replace(r'|P|\ge85',r'|P|\ge86').replace('most 84 vertices','most 85 vertices')
 text+=L(54,62)+r"""
The final step concerns $85$ points. For a graph requiring
at least six colours, Section~\ref{limit85} gives an upper
bound of $464$ unit pairs. In Section~\ref{fewforced}
we strengthen the four-edge argument. The last sections
use the directions of unit neighbours to contradict the
upper bound. The calculations at order $85$ and for the
last averaging argument are given separately so that the
numerical inequalities can be checked independently.

"""
 text+=L(67,846)+r"""Either inequality suffices for the next proposition.
For the upper bound at order $85$ we will use \eqref{eq:cross}.

\begin{proposition}\label{initial}
If $\chi(G(P))\ge6$ then $|P|\ge85$.
\end{proposition}
\begin{proof}
"""+L(849,1227)
 text+=r"""\section{The upper bound at order 85}\label{limit85}
\begin{proposition}\label{range85}
Suppose $|P|=85$ and $\chi(G(P))\ge6$. Then $459\le m\le464$.
\end{proposition}
\begin{proof}
By Lemma~\ref{lem:hex} and Proposition~\ref{weighted} we have
$m\ge459$, and Proposition~\ref{initial} gives a five-colouring
of every proper subset. In particular every degree is at
least five. With $S,F$ as in Section~\ref{sec:distances},
the circle construction gives
"""+N(41,51).replace('of the same section',r'of Section~\ref{sec:crossing}')+r"""We now use the certificate of Sections~\ref{sec:distances}
and~\ref{sec:verifydist} at $N=n=85$. We record explicitly
the changes to the proof of Proposition~\ref{prop:distances}.
"""
 seg=N(55,130)
 for k,v in [(r'\cite[\S5]{L}',r'Section~\ref{sec:distances}'),(r'\cite[\S6]{L}',r'Section~\ref{sec:verifydist}'),(r'\cite{V}',r'\cite{prior}')]:seg=seg.replace(k,v)
 text+=seg+r"""\end{proof}

\section{Bad edges with active equilateral completions}\label{fewforced}
Use the colouring of Section~\ref{sec:hex}, with the additional
hypothesis that the points of $P$ are in cell interiors.
As in Section~\ref{sec:check}, a bad edge is forced when
it has an active equilateral completion in $P$.
"""+T(68,74)+r"""
\begin{proof}
Suppose there is at most one forced edge. By
Proposition~\ref{weighted} we need only consider $2\le B\le4$.
We use the programs \texttt{forcing.py} and \texttt{relative.py}
with the active graph tests of Section~\ref{sec:check}.
"""
 seg=T(131,178)
 seg=seg.replace(r'\cite[\S2]{L}',r'Lemma~\ref{lem:recolour}').replace(r'\cite[\S8]{L}',r'Section~\ref{sec:check}').replace(r'\cite{L}',r'Section~\ref{sec:check}')
 text+=seg+G(17,23)+r"""The midpoint condition defining $Q$ is not imposed.

"""
 text+=G(24,88).replace(r'\subsection*',r'\paragraph').replace(r'\cite[\S8]{L}',r'Section~\ref{sec:check}')
 text+=T(187,218)+r"""Apply these requirements to each list of reflected points.
"""+T(222,238)
 text+=r"""\subsection{An edge bound using triangles}\label{triangle_bound}
The strengthened four-edge lemma has a consequence without
any restriction on the size of $P$.
"""+T(23,30)+r"""\begin{corollary}\label{rich}
"""+T(32,36)+r"""\end{corollary}
\begin{proof}
"""
 text+=T(78,116).replace(r'\cite[\S2]{L}',r'Proposition~\ref{prop:bad}').replace(r'\cite[\S4]{L}',r'Section~4')
 text+=r"""The program \texttt{active/area.py} checks these comparisons
with rational arithmetic.
\end{proof}

\section{The final averaging argument}
Here $F$ will denote the number of forced bad edges,
independently of its earlier uses. Put $X=A+B$.
Assume $\chi(G(P))\ge6$ and all points are in cell interiors.
Then
"""+B(46,50).replace(r'\cite[\S2]{L}',r'Proposition~\ref{prop:bad}').replace(r'\cite[Lemma 2]{T}',r'Lemma~\ref{four}')
 seg=B(52,422)
 seg=seg.replace(r'\cite[\S7]{L}',r'Section~\ref{sec:crossing}').replace(r'\cite{N}',r'Proposition~\ref{range85}').replace(r'\ref{order}',r'\ref{thm:main}')
 seg=seg.replace(r'\cite[\S3]{L}',r'Section~\ref{sec:hex}').replace(r'\cite[\S2]{T}',r'Section~\ref{triangle_bound}')
 seg=seg.replace(r'\texttt{verify.py}',r'\texttt{bands/verify.py}')
 seg=seg.replace('Boundary points occur with probability zero. Set','Boundary points occur with probability zero. Round the earlier\ncoefficient $p$ up slightly for this calculation and set')
 text+=seg+L(1228,1259)
 return text
def audit(t):
 labels=re.findall(r'\\label\{([^}]+)\}',t)
 refs=re.findall(r'\\(?:eqref|ref)\{([^}]+)\}',t)
 cites={k for x in re.findall(r'\\cite(?:\[[^]]*\])?\{([^}]+)\}',t)for k in x.split(',')}
 bib=set(re.findall(r'\\bibitem\{([^}]+)\}',t))
 req(len(labels)==len(set(labels)),'duplicate labels')
 req(set(refs)<=set(labels),('references',set(refs)-set(labels)))
 req(cites==bib,('citations',cites^bib))
 stack=[]
 for k,x in re.findall(r'\\(begin|end)\{([^}]+)\}',t):
  if k=='begin':stack.append(x)
  else:req(stack.pop()==x,'environment '+x)
 req(not stack and t.count('{')==t.count('}'),'nesting')
 print(len(labels),'labels',len(refs),'references',len(cites),'bibliography entries')
def run(write=False):
 t=combined()
 audit(t)
 file=root/'lower86.tex'
 if write:file.write_text(t,encoding='utf8',newline='\n')
 req(t==file.read_text(encoding='utf8'),'combined paper')
 print('combined paper',pin(file))
if __name__=='__main__':
 import sys
 run('--write' in sys.argv[1:])
