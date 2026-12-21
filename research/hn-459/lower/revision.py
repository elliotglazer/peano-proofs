"""Reproduce the proposed complete revisions from the v1.46.0 TeX sources."""
from pathlib import Path
from hashlib import sha256
import re
import sys

here=Path(__file__).resolve().parent
pins={
    'double':'d0a13fe58c7021e5973eb1a6b723e50f877d312ae15f333215de27aa5b11952d',
    'lower':'e848dfae143495614558d9a3b046be32436d0370e6f69b427b9dd70d46f3c27f'
}

def need(v,s):
    if not v:
        raise ArithmeticError(s)

def text(path):
    return path.read_text(encoding='utf8')

def sub(s,x,y):
    need(s.count(x)==1,'pattern count '+x[:40])
    return s.replace(x,y)

def upper(s):
    c=text(here/'rotations.tex')
    s=s.replace('2^{63}','2^{54}').replace('2^{64}','2^{55}')
    s=sub(s,r'J=2^{62}+2^{43}h',r'J=63\cdot2^{48}+2^{42}h')
    s=sub(s,r'\newtheorem{lemma}[theorem]{Lemma}',r"""\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{selection}{Claim}
\renewcommand{\theselection}{\Alph{selection}}""")
    s=sub(s,r'Suppose $t_0\le t\le 2^{-52}\log L$',r'Suppose $t_0\le t\le 2^{-47}\log L$')
    s=s.replace('1/500','1/180')
    s=sub(s,r'In fact $72w\,2^{-52}<1/6000$ and',r'In fact $\rho+(72w+36B)2^{-47}+2^{-20}<1/180$ and')
    s=sub(s,'list to a rare event on one of its halves. Two scalar polynomial',r"""list to a rare event on a smaller one. On large lists we move
the mass between the two halves in steps of $1/256$. Convexity lets
us move to one of the halves while keeping a large empirical mean.
This reduces the ratio of consecutive scales entering the estimate
of transition probabilities. Two scalar polynomial""")
    s=sub(s,'generators grows only logarithmically.',r"""generators grows only logarithmically. An earlier version
\cite{previous} obtained $2^{2^{2^{63}}}$ vertices with
$2^{62}+2^{43}h$ generators. The savings here come from varying the
weights on the angular lists and using a different moment order
for large lists.""")
    s=sub(s,r'\bibitem{Lower}',r"""\bibitem{previous}
\emph{The order of six-chromatic unit-distance graphs in the plane and
exponential bounds in higher dimensions}, Peano Proofs,
\href{https://github.com/elliotglazer/peano-proofs/blob/public-v1.46.0/releases/v1.46.0/double.tex}{release 1.46.0}, 2026.
\bibitem{Lower}""")
    s=sub(s,'companion paper in this volume, 2026.','Peano Proofs, release 1.46.0, 2026.')
    s=sub(s,'The lower bound is proved in the companion paper','The lower bound was proved in')
    start=s.index(r'\subsection*{Counting the grid tests}')
    end=s.index(r'\section{Cancellation and rounding}')
    part=c[c.index(r'Put $a=2^{-26}R$'):c.index(r'\section{Small lists}')]
    part=sub(part,'Put $a=2^{-26}R$.',r"""For the remainder of this section write $a=2^{-26}R$
for the change of scale and use $r$ for a moment order, reserving
$P,D$ for a fixed polynomial and degree.""")
    part+=c[c.index('For a probability $'):c.index(r'\section{Selecting the cosines}')]
    section=c[c.index(r'\section{Selecting the cosines}'):]
    part+=r'\subsection*{Sampling}'+'\n'+section[section.index(r'\begin{proof}'):section.index(r'\section{Application to the graph}')]
    part=part.replace(r'\cite[Section 4]{D}',r'Section~\ref{lists}')
    part=part.replace(r'as in \cite[Section 5]{D}',r'as above')
    part=part.replace(r'The smallest-block argument of \cite[Section 5]{D}',r'The smallest-block argument above')
    part=part.replace(r'\section{Varying the two half weights}',r'\subsection*{Varying the two half weights}')
    part=part.replace(r'\eqref{scalar}',r'\eqref{scalarcount}')
    part=part.replace(r'\begin{lemma}',r'\begin{selection}').replace(r'\end{lemma}',r'\end{selection}')
    for label in ('small','high','line','ratio','Lbounds'):
        part=part.replace('{'+label+'}','{sel-'+label+'}')
    part=part.replace('Lemma~\\ref{sel-', 'Claim~\\ref{sel-')
    part=sub(part,r'\subsection*{Sampling}'+'\n'+r'\begin{proof}',r'\subsection*{Sampling}'+'\n'+r'\begin{proof}[Proof of Lemma~\ref{sampler}]')
    part=sub(part,r'For a probability $\pi$',r'\subsection*{Small lists}'+'\n'+r'For a probability $\pi$')
    part=sub(part,'bound we use $2^{-Tt/6}$ as above.','bound we use $2^{-Tt/6}$.')
    need(r'\cite' not in part,'external section reference')
    return s[:start]+part+s[end:]

def lower(s):
    s=sub(s,'at least 458 unit pairs.','at least 459 unit pairs.')
    s=sub(s,r'$m(P)\ge458$ and $|P|',r'$m(P)\ge459$ and $|P|')
    s=sub(s,r'458$. Every degree',r'459$. We shall use $m\ge458$ below. Every degree')
    s=sub(s,r'proves $m(P)\ge458$',r'proves $m(P)\ge459$')
    s=sub(s,r'$S_0=4096$',r'$S_0=8192$')
    s=s.replace(r'\frac{1093}{100000}<\frac5{457}',r'\frac{10917}{1000000}<\frac5{458}')
    s=sub(s,'into 512 and 16 equal pieces.','into 2048 and 64 equal pieces.')
    s=sub(s,'finds 5356 positive contributions.','finds 93\\,588 positive contributions.')
    s=sub(s,r'\frac{1449982783789}{4096000000000000}',r'\frac{195079346632099}{524288000000000000}')
    s=sub(s,r'\texttt{area85.py}',r'\texttt{area.py} using \texttt{area85.py} from \cite{prior}')
    s=sub(s,'We give the complete argument.',r"""In \cite{prior} a first version of
these changes gave 85 vertices and 458 unit pairs. We improve the
pair bound by lowering an angular cutoff and increasing the
precision of two finite tests. We give the complete argument.""")
    s=sub(s,r'The program \texttt{geometry85.py} uses the modules',r'The programs \texttt{refine.py} and \texttt{geometry85.py} use the modules')
    s=sub(s,r'Use closed intervals with endpoints in $2^{-12}\mathbb Z$.',r"""Use closed intervals with endpoints in $2^{-13}\mathbb Z$ when
$B\ge2$. For $B=0,1$ retain $2^{-12}\mathbb Z$ as in \cite{prior}.
In these two cases $B-Q\le1$ is automatic and an unforced
type $B$ edge can occur only with $f=0$ or together with another
type $B$ edge. Thus the midpoint cutoff cannot affect a rejection
when $B\le1$.""")
    s=sub(s,'at a billion boxes per case.','at $10^8$ boxes per case for $B\\ge2$ and $10^9$ for $B\\le1$.')
    for a,b in [('97534 & 23','98642 & 27'),('142756 & 35','141034 & 35'),('24940 & 2','24924 & 2'),('397028 & 38','396398 & 38')]:
        s=sub(s,a,b)
    s=sub(s,r"""Running \texttt{python3 -B geometry85.py} gives
Table~\ref{tbl:boxes}.""",r"""The first two rows of Table~\ref{tbl:boxes}
are those of \texttt{geometry85.py} in \cite{prior}. For the remaining
rows run \texttt{refine.py} with the source directory of that
calculation and the mesh denominator $8192$ as arguments.""")
    s=sub(s,r'\bibitem{H}',r"""\bibitem{prior} \emph{Five-colourings of planar point sets with few unit distances},
Peano Proofs, version 1.46.0 (2026),
\href{https://github.com/elliotglazer/peano-proofs/tree/public-v1.46.0/research/hn-85/proof}{source and verification programs}.
\bibitem{H}""")
    return s

def validate(s):
    lab=re.findall(r'\\label\{(.*?)\}',s)
    ref=re.findall(r'\\(?:eq)?ref\{(.*?)\}',s)
    cite=re.findall(r'\\cite(?:\[.*?\])?\{(.*?)\}',s)
    bib=re.findall(r'\\bibitem\{(.*?)\}',s)
    need(len(lab)==len(set(lab)),'multiple labels')
    need(not set(ref)-set(lab),('references',set(ref)-set(lab)))
    need(not {b for a in cite for b in a.split(',')}-set(bib),'citations')
    stack=[]
    for a,k in re.findall(r'\\(begin|end)\{(.*?)\}',s):
        if a=='begin':stack.append(k)
        else:need(stack.pop()==k,k)
    need(not stack,'unclosed structure')
    print('References resolved, environments paired.',len(lab),'labels,',len(bib),'bibliography items.')

def main(root,write):
    for nm,f in [('double',upper),('lower',lower)]:
        path=root/'releases'/'v1.46.0'/(nm+'.tex')
        raw=text(path)
        need(sha256(raw.encode('utf8')).hexdigest()==pins[nm],nm)
        rev=f(raw)
        if nm=='double':
            from intervals import improve
            print('Intermediate upper',sha256(rev.encode('utf8')).hexdigest())
            rev=improve(rev)
        validate(rev)
        out=here/(nm+'.tex')
        if write:
            out.write_text(rev,encoding='utf8',newline='\n')
        else:
            need(text(out)==rev,nm+' differs')
        print(nm,sha256(rev.encode('utf8')).hexdigest())
    for nm in ('pairs','rotations'):
        validate(text(here/(nm+'.tex')))

if __name__=='__main__':
    main(Path(sys.argv[1]).resolve(),sys.argv[2:]==['--write'])
