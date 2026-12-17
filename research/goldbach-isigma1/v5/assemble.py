"""Reproduce the fifth manuscript from the preserved fourth text and the new arguments.
Pass the path to the extras folder when assembling outside the research tree.
"""
import argparse
from hashlib import sha256
from pathlib import Path

root = Path(__file__).resolve().parent.parent
args = argparse.ArgumentParser()
args.add_argument('--extras', type=Path, default=root / 'extras')
args.add_argument('--output', type=Path, required=True)
a=args.parse_args()

def source(path, expected=None):
    raw=path.read_bytes()
    if expected and sha256(raw).hexdigest()!=expected:
        raise ValueError('unexpected source: '+str(path))
    return raw.decode('utf-8')

def sub(s, start, stop, repl):
    if s.count(start) != 1 or s.count(stop) != 1:
        raise ValueError((start,stop,s.count(start),s.count(stop)))
    i=s.index(start)
    j=s.index(stop,i+len(start))
    return s[:i]+repl+s[j:]

def change(s, pairs):
    for old,new in pairs:
        if s.count(old)!=1:
            raise ValueError((old,s.count(old)))
        s=s.replace(old,new)
    return s

v4=source(root/'v4'/'goldbach-isigma1.tex','2addd64df5085ad439dbe1dadf8b9e05b09f23cb0dcf291d54a047cb7e9f49cc')
intro, body=v4.split('% ---- finite ----')
body='% ---- analytic_foundations ----'+body.split('% ---- analytic_foundations ----')[1]
body, back=body.split('% ---- return ----')
back, appendix=back.split('% ---- alternative_8192 ----')
appendix, refs=appendix.split('% ---- references ----')
intro=change(intro,[
 (r'\newcommand{\IS}',r'''\newcommand{\PRA}{\mathsf{PRA}}
\newcommand{\dotminus}{\mathbin{\dot{-}}}
\newcommand{\IS}'''),
 (r'\quad Fourth draft',r'\quad v1.28.0'),
])
intro=sub(intro,'An estimate for these characters,','The proposed',r'''We estimate their waves and use the mean square near
rational points to start the analytic proof at $2^{26}$.
For smaller inputs we give one $4096$-bit sieve and a
$3152$-bit certificate verified by shifts, table lookups and
one greatest common divisor with a prime product.
A counterexample $n$ would require an accepted record for
a cyclotomic polynomial of index $d$ with $d^2\le12n$.
We bound the number of ordered representations in the
analytic range and obtain a primitive recursive bound for
the record search. ''')
intro=intro.replace(r'd^2\le13n', r'd^2\le12n')
intro=sub(intro,r'Moreover $\IS$ proves',r'Consequently',r'''Write $c(n)=100$ for $n<2^{28}$ and $c(n)=6$ otherwise.
Moreover $\IS$ proves that for every odd $n\ge2^{26}$,
\begin{equation}\label{tg:count}
 (\forall d\ge1\ \forall w\,\bigl(d^2\le12n\to
        \neg\operatorname{Bad}_\Phi(d,w)\bigr))
       \ \longrightarrow\quad c(n)R(n)\,l(n)^3>n^2.
\end{equation}
''')
intro=sub(intro,'For smaller integers one short interval',r'\tableofcontents',r'''For smaller integers we translate a single interval of sums
of two primes. Section~\ref{tg:cover} gives the complete
calculation. Sections~\ref{n27:appendix} and~\ref{n26:appendix}
refine the estimates on two shorter ranges. In the last of
these we average the cubic error over all reduced numerators
at each fixed offset. Section~\ref{tg:return} returns from
real analysis in weak second-order arithmetic to the displayed
first-order theorem. Appendix~\ref{pra:section} gives the
primitive recursive consequence. The bound there comes from
the proof. We do not posit a cutoff on the heights of zeros.

''')
finite=source(a.extras/'protocol-cloud'/'primary.tex','8c9302706d7bf48ae2ae45eac34c75438b3abb5c901b90183dcdbaf47940eee8')

body=change(body,[
 (r'd^2\le13N',r'd^2\le12N'),
 ('quad g=2.12 .','quad g=2.17 .'),
])
body=sub(body,'Including the conductors, the average','The two pole-clearing',r'''Shift this estimate by one using
$\psi_0(u)=\psi_0(u+1)-1/u$. Including the conductors, the
mean is at most
\[
  \log X-\operatorname{avg}\log(q/d)
        +\log\frac{u+1}{2\pi r}-\frac1{2(u+1)}-\frac1u .
\]
The last three terms together are below $-2.17$ at $u=1.15$
and their derivative in $u$ is
$-(u^2+2)/(4u^2(u-.5)(u+1)^2)$.
If $q=1,2$ and $g=2.17$, then $r\ge100$. Already
$(u+1)/r\le.665$ and $.665e^{2.17}<2\pi$,
so the individual gamma comparison above suffices, keeping
the conductor saving $\log(q/d)$.

''')
body=change(body,[
 (r'For $X\le5.06\sqrt T$ one has',r'For $X\le5.19\sqrt T$ with $q^2\le24T$ one has'),
 (r'(\log X-g)+.0054',r'(\log X-g)+.0043'),
 (r'(\log X-2.10)+.0028',r'(\log X-2.15)+.0015'),
 (r'd^2\le X^2\le5.06^2 T<13N',r'd^2\le q^2\le24T=12N'),
])
body=sub(body,r"$D'=1.5",r'Removing nonunits',r'''$D'=(L/2+2.06)(L+1)$. Indeed $\log q\le L/2+1.65$,
and if $\omega(q)$ denotes the number of prime divisors,
$3^{\omega(q)}\le(3/2)q$ since only two can be below three.
Thus $\omega(q)\le\log q+\log(3/2)$ and $\log(3/2)<.41$.

''')
body=sub(body,r'\le .000004+.0054P',r'The slope terms cost',r'''\le .000004+.0043P .
\]
Indeed $2D'+3.5L+23<1.54L^2$ and $2\log q+35<4L$.
Using $X=qr$ and $r\ge1$ gives a coefficient of $P$ at most
\[
    4X/(qT)+1.54L/\sqrt T < .0043.
\]
''')
body=sub(body,r"Thus the coefficient"+'\n'+r'$.0054$ can be halved.',r'Parities are balanced on this half',r'''Apart from the odd adjustment, all remaining terms
in that calculation occur half as often. Here $q\ge4$, so
the corresponding coefficient is at most
$2X/(qT)+.77L/\sqrt T<.0015$.
''')
body=change(body,[
 (r'\log X-2.12-\operatorname{avg}',r'\log X-2.17-\operatorname{avg}'),
 (r'by the computation preceding \eqref{cf:average}.',r'by the proof of \eqref{cf:average}.'),
 (r'is therefore at most $\log X-2.10$. Since $.0054/2\le.0028$,',r'is therefore at most $\log X-2.15$. Together with the preceding costs'),
])


body=sub(body,r'Denote this shortest vector',r'Indeed a nonzero vertical vector',r'''Write $v,w$ for the first vector and its reduced companion,
both divided by $\sqrt T$. Write $b_0=3.142$, $s_0=s/T$.
Then
\[
  |\det(v,w)|=b_0,\qquad |\langle v,w\rangle|\le s_0/2,
        \qquad |v|^2=s_0\le2b_0/\sqrt3.
\]
Parity always means the parity of the original first integer.
If $v$ is even or $s_0\le1.65^2$ keep $v$. Otherwise $v$ is
odd. Use $w$ if even. In the remaining case both $w\pm v$
are even with primitive pairs. Try the shorter one $w_0$,
switching to the other $w_1$ if the first coordinate of
$w_0$ has square greater than six.

We verify the two bounds in this choice. In the switching
range $1.65^2\le s_0\le2b_0/\sqrt3$ we have
$|w|^2\le b_0^2/s_0+s_0/4<6$ by convexity.
Since $|v|^2<6$ too, at least one of $w\pm v$ meets the
first-coordinate bound by
$\min(|x+y|,|x-y|)\le\max(|x|,|y|)$. The shorter choice has
$|w_0|^2\le b_0^2/s_0+s_0$. If a switch occurs write
$a_0=|\langle w_0,v\rangle|/s_0$, so $1/2\le a_0\le1$.
Then
\begin{align*}
 |w_0|^2&=b_0^2/s_0+a_0^2s_0>6,\\
 |w_1|^2&=b_0^2/s_0+(2-a_0)^2s_0
           < 6+4s_0-4\sqrt{6s_0-b_0^2}.
\end{align*}
Here $a_0s_0>\sqrt{6s_0-b_0^2}$. The two upper bounds for
the shorter and the switched choice are convex on this
interval and below $5.19^2/4$ at both endpoints.
The selected vector in the original lattice is nonvertical.
''')
body=sub(body,r'  q\text{ odd},\quad X\le1.62',r'The normalized principal term',r'''  q\text{ odd},\quad X\le1.65\sqrt T,\qquad\text{or}\qquad
  4\mid q,\quad X\le5.19\sqrt T,\quad q^2\le24T .
\]
For even $k$ the last bound uses $k^2\le6T$ before doubling.
It includes the case $v$ even. For odd $k$ the bound on $X$
suffices for $q^2\le24T$. All comparisons used in the choice
are rational in the original scale after clearing $T$.
This construction applies also on the two smaller ranges below.

''')
body=sub(body,r' .2\le y^2\le1.62:',r'so \eqref{even} applies.',r''' .2\le y^2\le1.65:
  &\displaystyle\frac{1.5U}{(11585y^2)^{.9}}+
        \big(c(.5-1.66/U)+.0043\big)\sqrt{A_0}y+.0048,\\[4pt]
 y^2>1.65:
  &\big((c/2)(.5-.50/U)+.0015\big)\sqrt{5.19 A_0}+.000004.
\end{array}
\]
In the first case use \eqref{plain} with $g=1$.
In the middle case $X>.2(11585)$ allows $g=2.17$,
and $\log(1.65)<.51$. Here the pole and odd adjustment
cost below $.0048$. In the last case $4\mid q$,
$X>1.65\sqrt T>18500$, and $\log(5.19)<1.65$,
''')
body=sub(body,r'D& y^2\le.2&y^2=.2',r'\emph{Mean square.}',r'''D& y^2\le.2&y^2=.2&y^2=1.65&y^2>1.65\\\hline
1.057&.764&.395&1.053&1.057\\
1.032&.752&.388&1.031&1.030\\
.970 &.722&.368&.970&.961\\
.850 &.661&.330&.847&.821\\
.60  &.517&.202&.561&.491
\end{array}
\]

''')
body=change(body,[
 (r'X\le m_j s^2<5.06\sqrt T',r'X\le m_j s^2\le2\cdot76^2<1.65\sqrt T'),
 (r'.29+(.5c+.0054)',r'.29+(.5c+.0043)'),
 (r'E\le(c/18.7+.0054)',r'E\le(c/18.7+.0043)'),
 ('since only two can be below three.',r'since only the prime $2$ is below three.'),
 (r'\emph{Major arcs.} The sign of the translate is exact.',r'''\emph{Major arcs.} The sign of the translate is exact.
For convenience we weaken $.0043$ to $.0054$ and $2.17$ to
$2.12$ in the bounds on this region and in the local savings.'''),
])
body=sub(body,'To sum the savings, for rational',r'Sum $D-d(s)$',r'''To sum the savings let $j\ge1$ be integral and $y>0$ rational.
Put $x=(y/j)^2$. We claim
\begin{equation}\label{cum}
 H_j(y)=2\sum_{\substack{q\le x\\q\ \odd}}\frac{\mu(q)^2}{\fx(q)}
          \ge 2\log(y/j)+1.51-\frac{8.7j^2}{y^2}.
\end{equation}
First, the doubled odd harmonic sum $J(x)$ satisfies
\begin{equation}\label{tg:harmonic}
 \log x+1.26-1.3/x\le
   J(x)=2\sum_{\substack{m\le x\\m\ \odd}}\frac1m
         \le\log x+1.31+1/x .
\end{equation}
In fact for $k\ge1$ set $a(k)=J(2k)-\log(2k)$ and $z=1/(2k+1)$.
The positive series for $\log((1+z)/(1-z))$ gives
\begin{align*}
0\le a(k)-a(k+1)
 &=\log(1+1/k)-2z
  \le\frac{2z^3}{3(1-z^2)}
 =\frac1{6k(k+1)(2k+1)}\\
 &\le\frac1{24k^2}-\frac1{24(k+1)^2}.
\end{align*}
The last inequality uses $4k(k+1)\le(2k+1)^2$.
Thus $a(k)\le2-\log2<1.31$ and
$a(k)\ge8/3-\log4-1/96>1.26$ by telescoping from 2,
with $k=1$ immediate. For $2k-1\le x<2k+1$ we have
$J(x)=J(2k)$, $\log(2k/x)\le1/x$ and
$\log(x/(2k))\le 1.3/x$. The last follows from $1/(2k)$
for $k\ge2$ and $\log(3/2)<1.3/3$ for $k=1$.
For $x<1$ the empty sum meets both bounds directly.

Adjoin odd primes successively starting at $3$, including
$3,5$ even at small $x$, through $\max(5,\lfloor x\rfloor)$.
At $p$ omit terms divisible by $p^2$ and multiply the
remaining multiples of $p$ by $p/(p-1)$. Scaling multiples
of $p$ and $p^2$ shows that this replaces the current
cutoff sum $J$ by
\[
           J(x)+\frac{J(x/p)-J(x/p^2)}{p(p-1)} .
\]
Indeed earlier prime factors are unaffected by such scaling.
The addition is nonnegative. The final sum equals $H_j(y)$.
With bounds $\log x+a-b/x,\log x+A+B/x$ on the current
sum one can take the new constants
\[
\begin{array}{ll}
 a'=a+(a-A+\log p)/(p(p-1)), & b'=b+(b+pB)/(p-1),\\
 A'=A+(A-a+\log p)/(p(p-1)), & B'=B+(B+pb)/(p-1).
\end{array}
\]
From \eqref{tg:harmonic} the first step gives $b'=B'=3.45$.
At $5$ we get $b''=8.625$, $a''>1.51$ by
$\log3>1.098$ and $\log5>1.609$. This proves \eqref{cum}.
Write
\begin{equation}\label{tg:Fj}
       F_j(y)=2y\log(y/j)-.49y+8.7j^2/y
\end{equation}
so $F_j'$ is the right side of \eqref{cum}.
''')


body=body.replace(r'\label{tg:harmonic}',r'\label{tg:oddharmonic}').replace(r'\eqref{tg:harmonic}',r'\eqref{tg:oddharmonic}').replace(r'{cum}',r'{tg:harmonic}')
middle=r'''% ---- middle_range ----
\section{The range between the two larger cutoffs}\label{n27:appendix}

\begin{theorem}\label{n27:main}
In $\WKL$, let $2^{27}<N<2^{28}$ be odd. Under exclusion of
the records of \S\ref{gr:record} at every $d\ge1$ with
$d^2\le12N$, one has $100R(N)l(N)^3>N^2$.
\end{theorem}

\paragraph{New scales.}
We retain the notation of \S\ref{cf:section}.
'''+'As in '+appendix.split('As in ',1)[1]
middle=middle.split(r' Lemma~\ref{tg:conservation}')[0].rstrip()+'\n'
middle=sub(middle,'Every $d\\mid q$ for',r'so \eqref{gr:end} applies.',r'''For
$X=qr\le5.19\sqrt T$ with $q^2\le24T$ we have
$d^2\le12N$ for every $d\mid q$, and $1\le d,r\le T$,
''')
middle=middle.replace('1.62','1.65').replace('5.06','5.19').replace('2.145','2.148').replace('13200','13500')
middle=change(middle,[
 (r'In place of \eqref{plain} and \eqref{even} use',r'In place of \eqref{plain} and \eqref{even} use, with $q^2\le24T$,'),
 (r'Since $q<60000$ there',r'Since $q\le\sqrt{24T}<60000$ there'),
 (r'below $.025$ from $13500$',r'below $.022$ from $13500$'),
 (r'1.138&.471&8.41&6.90',r'1.155&.4705&8.724&7.179'),
 (r'1.112&.472&8.16&6.68',r'1.128&.4714&8.459&6.952'),
 (r'$4\mid q$. These bounds still exclude verticality.',r'''$4\mid q$, in each case with $q^2\le24T$.
These bounds still exclude verticality.'''),
 (r'1.68/U',r'1.66/U'),
 (r'.52/U',r'.50/U'),
 (r'\log1.65<.49',r'\log1.65<.51'),
 (r'\log5.19<1.655',r'\log5.19<1.648'),
 (r'$(.812,.434,1.127,1.138)$ and $(.800,.428,1.106,1.112)$',r'$(.812,.435,1.140,1.155)$ and $(.800,.429,1.119,1.128)$'),
 (r'\eqref{cum}',r'\eqref{tg:harmonic}'),
 (r'.124G_2}{U}>.002.',r'.124G_2}{U}>.0019.'),
 (r'The two values are $11777/5687500$ and $4931/2250000$.',r'The two values are $71951/36400000$ and $5029397/2340000000$.'),
 (r'$100(2.71828)^2(.002)>4(.7)^3$',r'$100(2.71828)^2(.0019)>4(.7)^3$'),
])
lower=source(a.extras/'protocol-cloud'/'lower.tex','b7eb3bfb60afbb3c3f7f54d47ab7c88331009fd71a1141f9829a532635bf42fe')
back=back.replace(r'd^2\le13n', r'd^2\le12n').replace(r'n\ge2^{28}',r'n\ge2^{26}')
back=change(back,[
 (r'Theorem~\ref{cf:large} gives a triple,',r'''Theorems~\ref{cf:large}, \ref{n27:main} and~\ref{n26:main}
give a triple in their respective ranges since $R(n)>0$,'''.rstrip()),
 (r'Apply Theorem~\ref{cf:large} directly, with no appeal to the',r'''Apply the corresponding one of those three theorems directly.
The joining powers of two are even. There is no appeal to the'''),
])
pra=source(a.extras/'protocol-grid'/'pra.tex','07a076991ebaa7102dcdd6b2d8e95db5cc2c9b0d77d808a10a3c0a6e0ef3ed05')
out='\n\n'.join(part.strip() for part in (intro,finite,body,middle,lower,'% ---- return ----\n'+back.strip(),r'\appendix'+'\n'+pra,'% ---- references ----\n'+refs.strip()))+'\n'
a.output.write_bytes(out.encode('utf-8'))
print(sha256(a.output.read_bytes()).hexdigest(),a.output.name)

