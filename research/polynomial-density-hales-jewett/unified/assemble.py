"""Prepare the single, standalone LaTeX submission from versioned research inputs.

The old texts serve as source material only.  No TeX input, external label
database or other project PDF is needed to read or typeset the result.
"""
import argparse
import hashlib
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
DATA = {
    1: ('sz', 'f4b50db4df8e79fbf00769fb8157620d702a01e083ef5b7228783b6c68b2ab7d'),
    34: ('ordered-squares', 'c0105b925134ed052505a503a6a88586e72cecd24755b114a33ba9f1b9fdf642'),
    35: ('four-fillings', '8f6216225ad515392dae48e69d5dce573ed923c9dad8a4558015c0a3e31db2f4'),
    36: ('quadratic', '00e2d06a08ccfa8924894123f167271b4f1b951984e431a1f9cbbd0f4fd1d12d'),
    37: ('polynomial', '43d984b542f3778d34b249e689a32696f4406c620e4f577bcd1397be5b08dee9'),
    42: ('regressive', 'f75154adefd5de1e9679fab015c95232d99affca518cebe35f97f83f8c326502'),
}
HJ=Path('research/polynomial-density-hales-jewett')
PREDECESSORS={
    1:Path('verification/r43/previous/releases/v1.0.0/sz.tex.txt'),
    34:HJ/'join/drafts/02/ordered-squares.tex',
    35:HJ/'four/drafts/06/four-fillings.tex',
    36:HJ/'letters-root/drafts/03/quadratic.tex',
    37:HJ/'higher-root/drafts/08/polynomial.tex',
    42:HJ/'finite-uniform/regressive.tex'
}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def replace_once(s, a, b):
    if s.count(a) != 1:
        raise ValueError(('expected one match', a, s.count(a)))
    return s.replace(a, b)


def assemble(root):
    src, manifest, body = {}, [], []
    for i,(stem,digest) in DATA.items():
        file = root / PREDECESSORS[i]
        if not file.exists() and i == 1:
            file = root / 'releases/v1.0.0/sz.tex'
        if not file.exists() and i == 42:
            file = HERE.parent / 'finite-uniform/regressive.tex'
        raw = file.read_bytes()
        if sha(raw) != digest:
            raise ValueError('changed input ' + file.name)
        src[i] = raw.decode('utf8').splitlines()
        manifest.append(digest + '  ' + PREDECESSORS[i].as_posix())
    if src[34][1490:1801]!=src[35][190:501]:
        raise ValueError('probability section')

    sections = ['start\tend\torigin\tlines\tmode\tsha256']
    def part(name, lines, s, mode):
        start = len(body)+1
        ls = [v.rstrip() for v in s.strip('\n').splitlines()]
        if not ls:
            raise ValueError(name)
        body.extend(ls)
        sections.append('\t'.join(map(str,(start,len(body),name,lines,mode,
                            sha(('\n'.join(ls)+'\n').encode())))))
        if (not name in ('plan.tex','opening.tex','triangular','provenance') and
            not (name=='polynomial' and lines in ('84-105','212-282','283-1275'))):
            body.append('')

    def use(i,a,b,edits=(),rename=(),modify=None):
        assert 1 <= a <= b <= len(src[i])
        text = '\n'.join(src[i][a-1:b])
        out = text
        for x,y in edits:
            out=replace_once(out,x,y)
        for x,y in rename:
            out=out.replace('{'+x+'}', '{'+y+'}')
        # Keep TeX's page write with the heading when an amsart theorem
        # starts at the top of a page. The PDF targets are checked separately.
        for key in ('hg:20.2','hg:28.2','hg:28.5','hg:31.3','arb:companion'):
            token=r'\label{'+key+'}'
            out=out.replace(token,r'\leavevmode'+token)
        if modify:
            out=modify(out)
        part(DATA[i][0],f'{a}-{b}',out,'adapted' if out!=text else 'source')

    def new(title, s):
        part(title,'-',s,'new')

    def module(name):
        b=(HERE/name).read_bytes()
        manifest.append(sha(b)+'  '+name)
        part(name,'1-'+str(len(b.splitlines())),b.decode('utf8'),'new')

    use(37,1,43,[(r'\newtheorem{corollary}[theorem]{Corollary}',
        r"""\newtheorem{corollary}[theorem]{Corollary}
\newtheorem{definition}[theorem]{Definition}"""),
        (r'\date{17 December 2026}',
        r"""\hypersetup{pdftitle={Polynomial density Hales--Jewett in Peano arithmetic},
  bookmarksnumbered=true,pdfdisplaydoctitle=true}
\date{17 December 2026}""")])
    # No paragraph break between the opening and the prose which follows it.
    module('opening.tex')
    use(37,84,105)
    new('provenance',r"""result and equation numbers can differ. The preprint
supplies the strategy. We give the arguments needed for
the density theorem here, without invoking its conclusion
or assuming a recurrence theorem.""")
    use(37,113,210)
    new('reading',r"""Section~\ref{co:applications} gives the specializations
to squares, finite groups and integer boxes.""")
    module('plan.tex')
    use(37,212,282)
    use(37,283,1275,[
      (r'\cite[\S\S2--3]{R35}',r'Appendices~\ref{pa:probability} and~\ref{am:compactsection}'),
      (r'\cite[Lemma~2.1]{R35}',r'Lemma~\ref{pa:pointwise}'),
      (r'\cite[Lemma~2.2]{R35}',r'Lemma~\ref{pa:kernel}'),
      (r'\cite[Lemma~2.3]{R35}',r'Lemma~\ref{pa:round}'),
      (r'\cite[Lemma~3.1]{R35}',r'Lemma~\ref{am:compact}'),
      (r'\cite[Lemma~3.2]{R35}',r'Lemma~\ref{am:select}'),
      (r'\cite[Lemma~3.3]{R35}',r'Lemma~\ref{am:event}'),
      (r'ordinary density theorem \cite[Theorem 6.2]{R35}',r'ordinary density theorem (Theorem~\ref{am:unary})'),
      (r'\cite[Lemma 6.1]{R35}',r'Lemma~\ref{am:bessel}'),
      (r'\cite[Lemma 3.2]{R35}',r'Lemma~\ref{am:select}'),
      (r'As in \cite[Lemma 7.2]{R35}, the','The')
      ])
    use(37,1276,1915,[
      (r'\cite[\S\S4--5]{R35} were given in arbitrary height, with',
       r'Appendices~\ref{ram:section} and~\ref{ram:averaging} work at arbitrary height, with'),
      (r'\cite[Lemma 4.1]{R35}',r'Lemma~\ref{ram:line}'),
      (r'\cite[Theorem 4.3]{R35}',r'Theorem~\ref{ram:ordered}'),
      (r'\cite[Lemma 5.1]{R35}',r'Lemma~\ref{ram:signed}'),
      (r'\cite[Lemma 5.3]{R35}',r'Lemma~\ref{ram:translations}'),
      (r'\cite[Lemma 5.4]{R35}',r'Lemma~\ref{ram:polysampling}'),
      ('squared projection estimate of the quadratic case\n'+r'\cite{R36}. We detail the two operations where the height',
       'squared projection estimate proved below.\nWe detail the two operations where the height')
      ])
    new('strings',r"""No separation condition is needed in this implication.
Proposition~\ref{hg:3.4} uses it with the family of all
nonempty separated lists. After the construction of the
markers, each observation will carry an entire earlier
chart. Its index set enters the argument only as a finite
set until the return to words in \S\ref{hg:13}.""")
    use(37,1926,2103,[
      (r'Apply the extraction of \cite[Lemma 9.1]{R35}. Its',
       'We construct the random law by finite sampling. Its'),
      (r'\cite[Lemma 4.2]{R35}',r'Lemma~\ref{ram:finiteunions}'),
      ('To\nrecall the finite control, fix a list', 'To\nbound the error, fix a list'),
      (r"""These are the tests (M1)--(M4) of
\cite[\S9.3]{R35}. In comparing two averages the common""",
       'In comparing two averages the common')])
    use(35,2642,2844,[
       (r"""On the order without $b$ take the following new pair:
\[""",r"""On the order without $b$ take the new pair
\begin{equation}\label{co:replacement}"""),
       ('                            '+r'\tag{M5}'+'\n'+r'\]', '\n'+r'\end{equation}')],
       rename=[('am:environment','hg:4.3'),('am:markers','hg:4.2')],
       modify=lambda t:t.replace('(M5)',r'\eqref{co:replacement}'))
    use(37,2135,2162,[(r'As in \cite[Proposition 9.3]{R35}, for each $w$',r'For each $w$ we have')])
    use(35,2902,2927,[
        (r'The marker arrays $\theta_n$',r'The marker arrays of length $n$'),
        ('(M5)',r'\eqref{co:replacement}'),
        ('sufficient pool size by the displayed second moment'+'\n'+'argument.',
         r"""sufficient pool size. Indeed, if the absolute integral
exceeds $\rho>0$ and both products in Cauchy--Schwarz
are bounded by $C$, then the second moment is at least
$\rho^2/C^2$. A pool of length $P>C^4/\rho^2$ makes the
diagonal contribution at most $C^2/P<\rho^2/C^2$.""")],
         rename=[('am:markers','hg:4.2'),('am:environment','hg:4.3')])
    use(37,2164,2164)
    new('string-frame',r"""The next eight sections prove Corollary~\ref{hg:12.4}.
The extra axes used to compare positions are markers,
independent of the height of the rooted alphabet. We first
record the data which will be used.""")
    use(37,2175,2191)
    new('string-hypotheses',r"""The string argument follows \cite[Chapters 5--12]{H}.
In particular we order all auxiliary positions jointly
with the old ones. The law on a set of markers may
be restricted by fixing a common exterior. We will
never need to permute the positions.""")
    shift = [('dg:projection','hg:5'),('dg:section','hg:6'),('mt:start','hg:7'),
             ('mt:graph','hg:8'),('ul:law','hg:9'),('ul:extract','hg:10'),
             ('leaf:start','hg:11'),('leaf:amplify','hg:12'),
             ('am:environment','hg:4.3'),('leaf:common','hg:12.4')]
    use(35,2931,6445,[(r'Use \ref{am:incident}.',r'Use \eqref{hg:incidence}.')],rename=shift)
    use(37,2523,2524)
    new('coupling-frame',r"""We use the conclusion of Corollary~\ref{hg:12.4}
to split the extreme law $\mu$. The following coupling
retains a fixed fraction of each first character coefficient.
It uses only a finite group, regardless of the distribution
of the unit complex variables.""")
    use(35,6455,6567,rename=[('cg:coupling','hg:13.1')])
    use(37,2555,9828,[
      (r'Here is the calculation of \cite[Lemma 18.2]{R35}'+'\nwith the present hierarchy. Color',
       'Color'),
      (r'\cite[Lemma 5.2]{R35}',r'(Lemma~\ref{ram:characters})'),
      (r'insertion in \cite[\S12]{R36} is important at all heights.',
       'insertion is important at all heights.')])
    new('gaussian-frame',r"""We use the elementary Gaussian constructions of
Appendix~\ref{ga:tables}. To retain the conditional law at
each word, first record enough directions to control
the tests involving other words.""")
    use(35,9734,9820,[
      ('Gaussian continuity above',r'Gaussian continuity from Appendix~\ref{ga:tables}'),
      ('use the continuity just proved',r'use the continuity in Appendix~\ref{ga:tables}')],
      rename=[('ga:kernel','hg:eq32.1')])
    use(37,9870,9889,[
      ('Here is the covariance input replacing the two-level one\n'+r'in \cite{R35}. On a fixed size',
       'To compare the covariances at a fixed size')])
    new('triangular',r"""Take a triangular factorization""")
    use(35,9825,9874,[
      (r'covariances of the $Z_a$. Write $E_j(r,s)=\sum_d',
       r'$E_j(r,s)=\sum_d'),
      (r'\eqref{ga:sectors}',r'$M_j\ge c_j\mathbf J$'),
      (r'\eqref{ga:kernel}',r'\eqref{hg:eq32.1}')])
    use(35,9876,9887,[
      (r'The measurements in \ref{ga:covariance}',
       r"""Lemma~\ref{hg:17.1} applies to the covariance
of the extended lists in the row construction above.""")])
    use(35,9892,9896,[('evaluated on these tables. In the final change of law one',
                      'In the final change of law one')])
    use(37,9914,10726,[
      (r'As in \cite[\S25.2]{R35}, take at each cell','Take at each cell'),
      (r'axis conclusions in \cite[\S44.3]{R35} apply unchanged.',
       'axis conclusions follow by the same pivot test.'),
      (r'Here we give the extension of \cite[\S45]{R35} required for',
       'We prove the field comparison needed for'),
      (r'\cite[Lemma~41.1]{R35}',r'Lemma~\ref{ff:fields}'),
      (r"""at each charge separately. On characters the multipliers
$m_{ij}$ take values in a fixed finite group of roots
of unity, and $m_{ii}=1$, $m_{ij}m_{jh}=m_{ih}$.""",
       r"""at each charge separately. Our convention is
\[
 Z_i(u)=\sum_v k_{ij}(v)Z_j(u-v),\qquad
 m_{ij}(\chi)=\sum_v k_{ij}(v)\chi(v).
\]
The multipliers on characters take values in a fixed
finite group of roots of unity and satisfy
\begin{equation}\label{co:transition}
        m_{ii}=1,\qquad m_{ij}m_{jh}=m_{ih}.
\end{equation}"""),
      ('the principal labels and the binary padding as specified\nabove. Suppose in each sort',
       r"""the principal labels. In each binary sign class require
$\dim(S_C/\Gamma_C)=l$, allowing up to $l$ extra independent
labels from one slot for the padding. Suppose in each sort"""),
      (r'Choose the quotients as in \cite[\S45.5]{R35}, using',
       'Choose the quotients using')])
    use(37,10728,10864,[
      (r'We state the consequences of \cite[\S41]{R35} used here,',
       r'We give the forms of Appendix~\ref{ff:section} needed here,'),
      (r'These are \cite[Lemmas~41.2, 41.4--41.7]{R35}. The',
       r"""Apply Lemmas~\ref{ff:nullity} and
\ref{ff:rectangular}--\ref{ff:joint}. The"""),
      (r'\cite[Lemma~41.5]{R35}',r'Lemma~\ref{ff:planes}'),
      (r'\cite[Lemma~41.3]{R35}',r'Lemma~\ref{ff:interpolate}')])
    new('count-intro',r"""The count comparison of \cite[Chapter~35]{H} involves
two distinct uniformity requirements. We bound the number of
principal evaluations per word throughout the sequence of
charts. The ranks describing the transition between two
frames need a bound only for each fixed pair pattern.
We first calculate the joint law on a fixed list. In
particular, two slots involving the same matrix must be
compared before any assertion of independence.""")
    fields = [('fr:count','hg:eq33.1'), ('fr:law','hg:33'),
              ('fr:transition','co:transition'), ('ag:one','hg:35.1'),
              ('ag:split','hg:35.2'),('fr:pivot','hg:32.pivot'),
              ('fr:geometry','hg:32'),('fr:alignment','hg:33.1'),
              ('fr:distinct','hg:33.2'),('ag:criterion','hg:35.3')]
    use(35,16686,16915,rename=fields)
    new('criteria',r"""\subsection{Three types of counts}""")
    use(37,10911,10951)
    new('count-proof',r"""\begin{proof}[Proof of Theorem~\ref{hg:35.3}]
The attainable laws here retain all the stated closed
constraints. When we pass to charts with the finest
alphabet as in \S\ref{hg:32}, impose the fiber equalities
there as well. Only plain ordered restrictions are
needed in the extractions. Distances between subspaces
satisfy the triangle inequality, since intersecting a
subspace with a second one costs at most the codimension
of the second inside the ambient space. More explicitly,
for $U,V,W$ intersect $U\cap V$ with $V\cap W$ inside
$V$ to bound $\dim U-\dim(U\cap W)$ by
$\dim U-\dim(U\cap V)+\dim V-\dim(V\cap W)$, and use
the same inequality in reverse order.""")
    use(35,16633,16649)
    use(35,16920,16992,rename=fields)
    use(35,17022,17108,[
      (r"""every moment. For (d) the nullity changes by at most
$\operatorname{rank}J_i$ from that of $A+D_i$, by
intersecting either kernel with $\ker J_i$.""",'every moment.')],rename=fields)
    use(35,17111,17315,[
      (r"""of the directions in (b),(c), and twice the rank of
$D_i-D_j$ in (d). Use infinity between blocks. The
triangle inequality holds by Lemma~\ref{fr:pivot} or
subadditivity of rank. Record these distances compactified""",
       r"""and of the directions in (b) and (c). Use infinity
between blocks. Record these distances compactified"""),
      ("""law in the limit and retains all distances. In (d) the
claim was proved above. For (a) and (b) we initially""",
       """law in the limit and retains all distances.
For (a) and (b) we initially"""),
      (r"""discreteness. In (d) use the limiting description by (a):
the distance between two comparison graphs is exactly
twice the rank of $D_i-D_j$, since subtracting a common
reference and supporting on initial coordinates preserves
this rank. Thus the same exact finite distances are
available here too. The approximation for each class can""",
       'discreteness. The approximation for each class can'),
      (r"""with linked axes paired in reverse order as in
\S\ref{fr:geometry}. Apply Lemma~\ref{fr:pivot}""",
       r"""with linked axes paired in reverse order in a split
basis, with singular axes in quadratic type. Apply
Lemma~\ref{fr:pivot}""")],rename=fields)
    use(35,17317,17340,[
      ("""number selection from the given tables. In (d), for
example, one may seek a common large rank cutoff for
the diverging pairs while enforcing all finite ranks,
the finite recipes and the required accuracy at once.""",
       """number selection from the given tables."""),
      (r'and color data in \S\ref{fr:geometry}. All uses of',
       r'of Theorem~\ref{hg:2.2} with the color data of \S\ref{hg:32}. All uses of')],rename=fields)
    use(37,11016,14377,[
       (r'We use the finite tests of \cite[\S34]{R35}, in the',
        r'We give the finite tests in the'),
       (r'Use \cite[\S34.1]{R35}: if a test fails, append the',
        'If a test fails, append the'),
       (r"""This is the infimum assertion in the proof of
\cite[Lemma~34.2]{R35}, before the final approximation
on its prescribed set. We recall why the proof applies.""",
        'To prove this, minimize the norm on the specified convex set.')])
    new('energy',r"""We first prove a finite additive lemma. The exponent
bound in the lemma is essential for the last covering
step. There is no bound on the rank of the group.""")
    use(34,3019,3067)
    use(37,14379,31389,[
       (r'\cite[Lemma~15.1]{R34}',r'Lemma~\ref{ar:bsg}'),
       (r"""field by the elementary argument of
\cite[proof of the density lemma for irreducible modules]{R35}: if the center""",
        'field by the following class equation argument. If the center'),
       (r'horizontal space by \cite[Lemma~41.5]{R35}',r'horizontal space by Lemma~\ref{ff:planes}'),
       (r'and \cite[Lemma~41.5]{R35},',r'and Lemma~\ref{ff:planes},')])
    new('counting',r"""We derive two finite consequences and give a search
procedure for the constants. We count the exterior
assignments for each size list separately.""")
    use(37,31396,31540)
    module('applications.tex')
    # The rank calculation needs the particular proof of the binary case.
    # Read that proof in Appendix H, with its two shared pieces in A and §42.
    binary_sections={i: 'sq:'+str(i) for i in range(1,6)}
    binary_sections.update({6:'sec:coding',7:'sq:7',8:'rj:cubes',
                            9:'sw:section',10:'pa:probability'})
    for i,l in enumerate([l for l in src[34][1801:7198]
                          if l.startswith(r'\section{')],11):
        binary_sections[i]=re.search(r'\\label\{([^{}]+)\}',l)[1]
    assert set(binary_sections)==set(range(1,27))

    def meter(t):
        t=t.replace(r'\cite[\S6]{R34}',r'\S\ref{sec:coding}')
        t=t.replace(r'\cite[\S10]{R34}',r'Appendix~\ref{pa:probability}')
        for numbers in ('16--19 and 21','2,9,11--14','22,25',
                        '15,20 and 26','23--24','25--26'):
            linked=re.sub(r'\d+',lambda m: r'\ref{'+binary_sections[int(m[0])]+'}',numbers)
            if r'\S\S'+numbers in t:
                t=replace_once(t,r'\S\S'+numbers,r'\S\S'+linked)
        t=re.sub(r'\\S(\d+)\b',lambda m:r'\S\ref{'+binary_sections[int(m[1])]+'}',t)
        t=re.sub(r'(^| )\(([678JG])\)',r'\1\\eqref{sq:eq\2}',t,flags=re.M)
        return t
    use(42,59,586,[
        ('The bound}', 'An explicit dimension for binary squares}'),
        (r"""can take $h=1$. The problem is treated in \cite{R34}.
Its proof in arithmetic supplies the estimates we use.
We obtain the particular numerical bound by reading
that proof with finite quantifier ranges selected by""",
         r"""can take $h=1$. For this result we need the proof
of the binary case in Appendix~\ref{sq:comparison}. We
read it with finite quantifier ranges selected by"""),
        ('Thus the size of a coded input or program\nis not charged to the expression for its graph.',
         r"""A numerical input to an interpreter may have
arbitrary size. The fixed description of the interpreter
and the identifying conditions on its inputs must still
be accounted for."""),
        ('The extra $20B+100$ entries suffice, including the tails',
         r"""The last chosen index is $4T+2$. Since
$4T+2+r+4=8B+5r+38<20B+100$, the extra entries suffice,
including the tails"""),
        ('larger range. This argument establishes validity at later',
         r"""larger range. When reading a formula of rank at most $r$
with just $r$ cutoffs after the closure slot, append one
unused final cutoff from the available tail to compare
with the definition of $[A]_i$. This argument establishes validity at later"""),
        ],modify=meter)
    module('descriptions.tex')
    use(42,588,685,[
       ('Suppose the numerical tests used in an arithmetic argument,',
        r"""Use the fixed description convention above for all
constructions in a local implication, including any earlier
constructions that it names. Suppose the numerical tests,""")],modify=meter)
    module('prefix.tex')
    use(42,715,1102,[
        (r"""In particular an arbitrary finite Boolean expression may
be assembled by repeated binary comparisons.""",
         r"""In particular a fixed Boolean expression within the
description bound may be assembled by repeated binary
comparisons. A Boolean formula on given truth values
supplied as numerical input uses an evaluation loop."""),
        (r"""branches. This gives the same variable bound. These are
bounds for the local rules themselves, independent of
program lengths and of the number of applications.""",
         r"""branches. This gives the same variable bound.
The term of height below $2^{23}$ for the fixed description
fits as one more subtree. The bounded checks of the record
use the same list and trace tests, with the row and path
indices bounded by the supplied records. The number of
repetitions of these rules does not enter the estimate."""),
        (r"""section all section numbers attached to named steps or
equations are those of \cite{R34}. We use the arguments there
for the estimates. We check the proof of each needed implication""",
         r"""section we use the argument of Appendix~\ref{sq:comparison},
including its probability lemmas in Appendix~\ref{pa:probability}
and the finite Lemma~\ref{ar:bsg}. Labels such as (P1) refer
to displays in Appendix~\ref{sq:comparison}. We check each needed implication""")
        ],modify=meter)
    module('inventory.tex')
    use(42,1104,2228,[
        ('Allow two entries. Use the finite versions of (T1)--(T6),',
         r"""Allow two entries. Use the hypotheses of
\S\ref{fg:edits} and the finite estimates (T2), (T3),
(T5) and (T6), including the error estimate (T7),"""),
        ('at most $464$.',
         r"""at most $464$. For clarity the three bounds in this proof
are obtained as follows. A row records the number of successive
groups of eight levels, the number of passages to random
parameters and the resulting upper bound including the
assertion allowance.
\[
\begin{array}{lrrr}
 &\text{groups}&\text{passages}&\text{levels}\\ \hline
\text{sampler}&18&0&240\\
\text{edit rule}&30&4&464\\
\text{system and alternatives}&30&1&368
\end{array}
\]
The first two rows deliver numerical implications with finite
search procedures. Only these implications are used in the
third row, so the maximum controls the rank. With the reserve
of $32$ the largest total is $496\le512$.""")
        ],modify=meter)
    module('consequences.tex')
    new('appendices',r"""\clearpage
\appendix""")
    use(35,191,1678,[
       ('For\n'+r'$d=2$ the map we use is $b:L\to\{0,1\}$.',
        r"""One example for
$d=2$ is any surjection $b:L\to\{0,1\}$."""),
       ('Probability tables for the binary argument','Arithmetic of probability tables')])
    new('normal',r"""\section{Gaussian integrals and countable lists}\label{ga:tables}""")
    use(35,9591,9607,[('and collinearity arguments above','and collinearity arguments in this article')])
    use(35,9618,9691,[(r'triangular construction after \ref{ga:covariance}',
                       'triangular construction just given')])
    use(35,14742,15342)
    new('binary',r"""\section{A proof of the binary case with bounded arithmetic rank}\label{sq:comparison}

The argument below supplies the proof used to derive the
dimension bound in Theorem~\ref{fu:bound}. It is independent
of the induction on the degree. We first give the signed
two-point estimate and the comparison on several squares.
We then construct a binary system from putative counterexamples
and exclude each possible spectral component. The constants
and notation of this appendix are local.

\subsection{The square problem}\label{sq:1}""")
    use(34,62,87)
    new('sq:opening',r"""For the numerical bound we need just the symmetric case
with $M=K_0=1$. We retain the general form to indicate
where the preliminary restriction of the set of sizes
can be omitted. We use the binary methods of \cite{Al}
and \cite{H}, proving the estimates here.

\subsubsection{The two-point estimate}""")
    def square(s):
        s=s.replace(r'\subsection{',r'\subsubsection{')
        s=s.replace(r'\section{',r'\subsection{')
        count = iter(range(2,10))
        def heading(m):
            i=next(count)
            return m[0]+(r'\label{sq:'+str(i)+'}' if i<6 or i==7 else '')
        s=re.sub(r'\\subsection\{[^}\n]*\}',heading,s)
        assert next(count,None) is None
        s=re.sub(r'(?<!\\S)\\S([1245])\b',r'\\S\\ref{sq:\1}',s)
        def display(m):
            pos=re.search(r'\\tag\{(\w+)\}\s*$',m[1])
            if not pos:
                return m[0]
            return (r'\begin{equation}\label{sq:eq'+pos[1]+'}'+
                    m[1][:pos.start()].rstrip()+'\n'+r'\end{equation}')
        s=re.sub(r'\\\[(.*?)\\\]',display,s,flags=re.S)
        s=re.sub(r'(^| )\(([1-9]|10|[CSJGHI])\)',
                 r'\1\\eqref{sq:eq\2}',s,flags=re.M)
        assert s.count(r'\label{sq:eq')==16 and r'\tag{' not in s
        return s
    use(34,134,1489,modify=square)
    new('binary-tables',r"""\subsection{Probability tables}\label{sq:10}

We use the probability tables of Appendix~\ref{pa:probability}.
In particular we use its proofs of pointwise approximation,
the conditional kernel rule and rounding. The accounting in
\S\ref{fu:prob} refers to these proofs.""")
    def binary(t):
        t=t.replace('of (J),',r'of \eqref{sq:eqJ},').replace('for (J) with',r'for \eqref{sq:eqJ} with')
        t=t.replace(r'\subsubsection{',r'\paragraph{')
        t=t.replace(r'\subsection{',r'\subsubsection{')
        t=t.replace(r'\section{',r'\subsection{')
        t=re.sub(r'\\S5\b',r'\\S\\ref{sq:5}',t)
        t=t.replace(r'\S9',r'\S\ref{sw:section}')
        t=t.replace('{Reduction}','{H}')
        return t
    use(34,1802,3018,modify=binary)
    new('shared-energy',r"""We will also use Lemma~\ref{ar:bsg}. Its proof is a
finite calculation in groups of bounded exponent, and is
the only additive energy estimate needed here.""")
    use(34,3069,7197,modify=binary)
    module('directions.tex')

    def cube(t):
        t=t.replace(r'\subsection{',r'\subsubsection{')
        t=t.replace(r'\section{',r'\subsection{')
        t=re.sub(r'\\begin\{equation\*\}\\tag\{\d+\}',r'\\begin{equation}',t)
        t=t.replace(r'\end{equation*}',r'\end{equation}')
        t=re.sub(r'\\hyperref\[f(\d+)\]\{\(\1\)\}',r'\\eqref{f\1}',t)
        return t.replace('Section~7',r'\S\ref{cu:lists}').replace(
            'Section~5',r'\S\ref{cu:kernels}').replace(
            'Appendix~A.2',r'\S\ref{cu:cauchy}')

    use(1,176,192,[('Section~7',r'Proposition~\ref{prop:jumps}')],modify=cube)
    use(1,202,430,modify=cube)
    use(1,431,546,[
        ('Throughout the recurrence argument','For the rest of this appendix'),
        ('The induction will use direct summands,\nalthough intermediate sums of subgroups need not be primitive.',
         'We will need both direct summands and sums of subgroups, which need not be primitive.'),
        ('In the case used below','In the direct summand case')],modify=cube)
    new('cu:join',r"""\begin{lemma}\label{lem:join}
Fix a decomposition $\Lambda=D\oplus\Delta$. Form the join
\[
 Z=\bigvee_U Z_{V,U}(A)
\]
over all finite words $U$ in $\Delta$, including the empty word.
Then $Z$ is the increasing join of a sequence of factors
$Z_{W_j}(A)$ in which every $W_j$ extends $V$.
\end{lemma}

\begin{proof}""")
    use(1,796,804,[('we have $Z=Y$.','take $W_j=V$ for every $j$.')])
    new('cu:kernel-title',r"""\end{proof}

\subsection{Conditional approximation by invariant kernels}\label{cu:kernels}""")
    use(1,870,1033,[('as above.',r'as in Lemma~\ref{lem:join}.')],modify=cube)
    new('cu:lists',r"""\subsection{Uniform computations}\label{cu:lists}""")
    use(1,1182,1603,[
      (r"""projections and invariant kernels used in Sections~1--6 are
computable uniformly in $\xi''$. For the kernels on $A\times_Z A$
we assume $K(A,D,V)$ as in Section~5 and compute the kernels
$L_b$ on the indicated bounded inputs. The input names and
supremum bounds are supplied to the procedures.""",
       r"""projections onto the directional factors $Z_V(X)$, their finite
intersections $A$, the joins of Lemma~\ref{lem:join} and the
diagonal invariant projections on absolute cubes are computable
uniformly in $\xi''$. On $A\times_Z A$ one can also compute the
relative law and the two conditional maps. Under $K(A,D,V)$
one can compute the invariant kernels $L_b$ of
Lemma~\ref{lem:kernels} at the same level. Here the input names
and supremum bounds are supplied to the procedures."""),
      ('the shift and probability axioms of Section~1.',
       r'the shift and probability axioms of \S\ref{cu:law}.'),
      ('the list. This applies in particular under the counterexample\nhypothesis of Section~1.', 'the list.'),
      ('Section~1 gives an infinite computable tree even for this general\nlist.',
       r'\S\ref{cu:law} gives an infinite computable tree.')],modify=cube)
    use(1,1664,1767,modify=cube)
    new('cu:scope',r"""Thus the second jump is necessary in general even for a fixed
word of length two and a single projected input. This concerns a
law supplied as data. It gives no lower bound for finding a law
subject to constraints, or for the finite search in
\S\ref{hg:count}.

\subsection{A finite Cauchy criterion for joint averages}\label{cu:cauchy}""")
    use(1,1848,2027,modify=cube)
    use(37,31541,31546)
    use(34,7309,7317)
    use(1,2146,2164)
    use(1,2172,2176)
    use(37,31559,31560)
    # Report the exact final source ranges, including labeled adaptations.
    out='\n'.join(body).rstrip()+'\n'
    labels=re.findall(r'\\label\{([^{}]+)\}',out)
    refs=re.findall(r'\\(?:eq|auto|page)?ref\{([^{}]+)\}',out)
    citations=re.findall(r'\\cite(?:\[[^\]]*\])?\{([^{}]+)\}',out)
    keys=re.findall(r'\\bibitem\{([^{}]+)\}',out)
    if len(labels)!=len(set(labels)) or set(refs)-set(labels) or set(citations)!=set(keys):
        raise ValueError(('labels or citations',set(refs)-set(labels),
                          {x for x in labels if labels.count(x)>1},set(citations),keys))
    if re.search(r'\\(?:input|include|externaldocument)\b|\{R3[4-7]\}',out):
        raise ValueError('outside dependency')
    manifest.append(sha(Path(__file__).read_bytes())+'  assemble.py')
    return {'density.tex':out.encode(), 'ranges.tsv':('\n'.join(sections)+'\n').encode(),
            'sources.sha256':('\n'.join(manifest)+'\n').encode()}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=HERE.parents[2])
    g=p.add_mutually_exclusive_group(required=True)
    g.add_argument('--out',type=Path)
    g.add_argument('--check',type=Path)
    opt=p.parse_args()
    for f,b in assemble(opt.root.resolve()).items():
        if opt.out:
            opt.out.mkdir(exist_ok=True,parents=True)
            (opt.out/f).write_bytes(b)
        else:
            t=opt.check if f.endswith('.tex') else HERE/f
            if b!=t.read_bytes():
                raise ValueError('assembly mismatch: '+f)
        print(f,sha(b),len(b))

if __name__=='__main__':
    main()
