"""Reconstruct second manuscript from first in the same directory."""
from pathlib import Path
P = Path(__file__).parent
s = (P/"01-short.tex").read_text()
def subst(a,b):
    global s
    assert a in s
    s = s.replace(a,b)
for cmd in [r"\newcommand{\loc}{\operatorname{Local}}",r"\newcommand{\W}{\textup{W}}",r"\newcommand{\sgn}{\operatorname{sgn}}"]:
    subst(cmd+"\n","")
subst("24 R(N)","6R(N)")
subst("In the case\nof an even denominator only half the characters contribute.","For an even\ndenominator of that approximation only half the characters can contribute.")
subst("the original unrestricted range of heights.","the original unrestricted range of heights.")
subst("first two rows","first four rows")
subst("three ranges","five ranges")
subst("by the indicated gamma estimate","by the indicated gamma estimate")
subst("The\nexclusion at this $d$ alone supplies all the zeros used on the","The\nexclusion at this $d$ alone locates the zeros needed on the")
subst(r"u=1/2+.65r,\qquad c=.595.",r"u=1/2+.65r,\qquad c=.595.")
subst("at $20.4,24$.","at $19.6,20,21,24$.")
subst("the first\ntwo rows","the first\nfour rows")
subst("if $q\\ge3$ or","if $q\\ge3$ or")
subst(r"$U=20.4,24$ respectively.",r"$U=19.6,20,21,24$ respectively.")
subst(r""" L\le20.4          &8.67&1.06&.474\\
 20.4\le L\le24    &6.45&.94&.478\\
 24\le L           &2.05&.65&.501""",r""" L\le19.6          &8.67&1.05&.473\\
 19.6\le L\le20    &8.19&1.025&.473\\
 20\le L\le21      &7.27&.975&.474\\
 21\le L\le24      &5.36&.855&.478\\
 24\le L           &2.05&.61&.501""")
subst(r""" 1.06&.710&.365&1.057&.996\\
 .94 &.656&.329&.936&.859\\
 .65 &.506&.200&.600&.485""",r""" 1.05&.710&.362&1.050&.996\\
 1.025&.699&.354&1.024&.968\\
 .975&.677&.338&.973&.912\\
 .855&.625&.302&.854&.784\\
 .61&.506&.200&.600&.485""")
subst(r""" 1.06&20.4&8.16&6.72\\
 .94&24&6.91&5.64""",r""" 1.05&19.6&8.05&6.63\\
 1.025&20&7.79&6.40\\
 .975&21&7.28&5.95\\
 .855&24&6.03&4.88""")
subst(r"\section{The coefficient at $N$}",r"\section{The desired coefficient}")
subst("Return to all five ranges for $L$. We first check",r"""Return to all five ranges for $L$. Let $J=.357$ in the
first four rows and $.350$ in the last. We first check""")
subst(r"\dd\alpha>.350 T^2 .",r"\dd\alpha>J T^2 .")
subst(r"$.68359375-.705(.031)-1/88>.65$.",r"""$.68359375-.705(.031)-1/88>.65$.

In the first four rows improve this to $.663$.
Keep $3,5,7$ at their negative values and replace all positive
entries at larger primes by zero. This still gives a lower bound
by the same one-coordinate argument in \B, Lemma 7.7, since any
sum with zero entries is just the sum omitting those primes.
There are at most eight remaining negative entries since
$N\le2e^{24}<11\cdot13\cdot17\cdot19\cdot23\cdot29\cdot31\cdot37\cdot41$.
Adjoin them after the first three primes. Through $43$ each
costs at most $.705/(p-1)^2$, as above. Beyond $43$ each costs
at most $1/46^2<.705/36^2$. Thus the eight largest possible
cost bounds are at $11,13,17,19,23,29,31,37$, and
\[
   .68359375-.705\sum_{11\le p\le37,\ p\ {\rm prime}}(p-1)^{-2}>.663 .
\]""")
subst("since $2.60/2.71829^2-.0018>.350$.","since $2.60/2.71829^2-.0018>.350$\nand $4(.663)/2.71829^2-.0018>.357$.")
subst("  .350-.002-DC-.005+","  J-.002-DC-.005+")
subst(r"""The respective lower bounds are $.0085,.0143,.0173$.
Each ordered triple contributes at most
$e^{-2}(\log N)^3\le e^{-2}(.6932\,l(N))^3$.
Since $24(2.71828)^2(.008)>4(.6932)^3$ and $4T^2=N^2$,
this proves the numerical count.""",r"""The respective lower bounds are
$.0258,.0286,.0331,.0463,.0373$.
Each ordered triple contributes at most $e^{-2}(\log(N/3))^3$
by the arithmetic and geometric mean inequality, first on the
logarithms then on the primes. In the first two rows $l(N)=30$
by oddness and $20+\log2<30\log2$. Consequently
$\log(N/3)\le(.6932-(\log3)/30)l(N)<.657\,l(N)$ there.
In all other rows use $\log(N/3)<.6932\,l(N)$. Since
\[
 6(2.71828)^2(.0258)>4(.657)^3,\qquad
 6(2.71828)^2(.033)>4(.6932)^3
\]
and $4T^2=N^2$, this proves the numerical count.""")
subst("when $q=1$, $r<100$, when use","when $q=1$, $r<100$, where we use")
subst("at $1,545$ or $1,100$","at $1$ and $545$, or $1$ and $100$,")
subst(r" at $1$ and $545$, or $1$ and $100$, suffice,",r" at $1$ and $545$ or at $1$ and $100$ suffice,")
subst("Now suppose $4\\mid q$.","Now suppose $4\\mid q$ and $X\\ge20000$.")
subst("at $m=p^a$, $p\\mid q$.", "at $m=p^a$, $p\\mid q$.")
subst(r"\sum_{p\mid q}p(L+1)\le q(L+1)",r"\sum_{p\mid q}p(L+1)\le q(L+1)")
subst("where $b$ ranges over residues.",r"""where $b$ ranges over residues and the sum of distinct prime
factors of $q$ is at most $q$ by induction.""")
s = s.replace("\n\n\n","\n\n")
(P/"02-short.tex").write_text(s)

