"""Build the complete fourth paper from one directory of this research collection.

Run python3 -I -B combine.py DEST from v4/. The optional second argument
is the path to extras/. No input is downloaded and no input file is edited.
"""
from hashlib import sha256
from pathlib import Path
import json
import sys

base = Path(__file__).resolve().parent
dest = Path(sys.argv[1])
extra = Path(sys.argv[2]) if len(sys.argv) > 2 else base.parent/'extras'
sources = {}
parts = {}

def read(name):
    root = extra if name.startswith('extras/') else base.parent
    p = root / (name[7:] if name.startswith('extras/') else name)
    raw = p.read_bytes()
    sources[name] = sha256(raw).hexdigest()
    return raw.decode()

def section(s, left, right=None):
    assert s.count(left) == 1, left
    i = s.index(left)
    return s[i:] if right is None else s[i:s.index(right, i+1)]

def take(s, a, b):
    return ''.join(s.splitlines(keepends=True)[a-1:b])

def change(s, old, new):
    assert s.count(old) == 1, old
    return s.replace(old, new)

def place(name, s):
    assert name not in parts
    parts[name] = s.rstrip()+'\n'

V = read('v3/goldbach-isigma1.tex')
O = read('extras/odd/short.tex')
D = read('extras/lower/lower.tex')
read('extras/lower/notes/common.md')
def v(a,b):
    return take(V,a,b)
def o(a,b):
    return take(O,a,b)
def d(a,b):
    return take(D,a,b)

place('preamble',v(2,69)+r'\newcommand{\odd}{\mathrm{odd}}')
intro = v(71,77)+r"""We isolate the odd prime powers and approximate
twice the frequency with a reduced lattice pair. At the
larger even denominators only half the characters contribute.
An estimate for these characters, together with the energy
near rational points, starts the analytic proof at $2^{28}$.
Below this cutoff one $15500$-bit sieve, $39$ shifts and $30915$
greatest common divisor tests cover the entire range.
A counterexample $n$ would require an accepted record for
a cyclotomic polynomial of index $d$ with $d^2\le13n$.
We give a lower bound for the number of ordered representations
"""+v(87,154)+r"""We adapt the exponentially weighted circle method of
\cite{Palomar}. We first derive the properties of primitive
Dirichlet functions needed here from the numerical exclusion.
The implication from a zero to an accepted record uses local
analytic continuation in $\Re s>0$ and applies to zeros of
arbitrary multiplicity. The method only needs a finite list of
zeros at each accuracy. Pairing conjugate characters leads to a
useful bound for their combined errors. At an even denominator
selected by the lattice argument, a decrease in the average
logarithmic conductor pays for the primes dividing the modulus.
Finally the two kinds of arcs share a bound for the square
integral. No proof assistant's soundness enters this deduction.

For smaller integers one short interval of sums of two primes
suffices. We choose one prime in each of $8938$ short lists
to translate the interval, starting with an additional translate
by three. Section~\ref{tg:cover} gives the calculation.
Appendix~\ref{n27:appendix} reduces the sieve to $8192$ bits
and the greatest common divisor count to $29914$. Its weaker
representation bound starts at $2^{27}$.
"""+v(176,179)
intro = intro.replace('Third draft','Fourth draft').replace('4d^2','d^2')
intro = intro.replace('4R(n)','6R(n)').replace('2^{32}','2^{28}')
place('introduction',intro)
place('finite',read('extras/odd-finite/next/finite28.tex').replace('tgol:', 'tg:').replace('An elementary cover through $2^{28}-1$', 'An elementary cover of the finite range'))
place('analytic_foundations',v(244,1349))
place('paired_gamma',v(1351,1459))
wave = v(1463,1477)+r"""The estimate applies at every rational $\beta$ in this range,
including zero.
"""+v(1482,1602)+'take the mean.\n'+v(1605,1619)
wave = change(wave,r'$L\ge20$ and $dr\le2.7\sqrt\tau$',r'$1\le d,r\le\tau$')
wave = change(wave,'.607','.595')
place('paired_wave',wave)

place('ranges',read('v4/components/ranges.tex'))
s = v(1663,1723)+r"""Use the odd part
\[
 S(\alpha)=\sum_{\substack{m\ge1\\m\ \odd}}a_T(m)\ee(m\alpha),
               \qquad S(\alpha+1/2)=-S(\alpha).
\]
"""+v(1724,1738).replace('S_T(','S(').replace(
    r'\sum_{n=1}^H',r'\sum_{\substack{1\le n\le H\\n\ \odd}}').replace(
    r'i+j+k=N',r'i+j+k=N\\ i,j,k\ \odd')
s+= '\n'+v(1740,1759)
place('series',s)
a = r"""
For a reduced $b/q$ with $q\ge1$, use the notation
\[
 c=.595,\qquad
 g=1\quad\text{or, if }q\ge3\text{ or }r\ge100,\quad g=2.12 .
\]
"""+v(1801,1910)+r"""
At $q=d=r=1$ the individual slope is at most $15$.
Hence for all rational $t\ge T/66$, by Theorem~\ref{gr:primitive},
\begin{equation}\label{mass}
        |S_t(0)-t|\le 10\sqrt t .
\end{equation}
In fact $t>1400^2$ and
$15c+35/t+(3.5\log t+23)/\sqrt t<10$ by monotonicity.

From now on take $t=T$. Thus $\ell=L$. Put
\[
 P=L^2\sqrt{X/T},\quad P^2=AX/\sqrt T,\quad
 E=\frac LT\left|S(b/q+\beta)-\frac{\mu(q)}{\fx(q)}\,\frac Tz\right|.
\]

\begin{lemma}\label{wave}
For $X\le5.06\sqrt T$ one has
\begin{equation}\label{plain}
 E\le \left(\frac cL(\log X-g)+.0054\right)P+.032X^{-1/4}+.000004.
\end{equation}
One can replace $.032X^{-1/4}$ by $16c(L/\sqrt T)\sqrt q/(\fx(q)\sqrt r)$.
In particular $E<.019$ if $q=1$, $r\le6.4$.
If $4\mid q$ and $X\ge18500$,
\begin{equation}\label{even}
 E\le\left(\frac c{2L}(\log X-2.10)+.0028\right)P+.000004 .
\end{equation}
\end{lemma}
\begin{proof}
We have $d^2\le X^2\le5.06^2 T<13N$ and $1\le d,r\le T$
for every conductor $d\mid q$. To bound the mass of powers of
one prime $p$, set $B(k)=\sum_{p^a\le k,a\ge1}\log p$.
Then $B(0)=0$ and $B(k)\le\log k\le L+k/T$ for $k\ge1$.
With $\rho=\rho_T$ the mass through $m$ is at most
\[
 (1-\rho)\sum_{k=0}^{m-1}B(k)\rho^k+B(m)\rho^m
       \le L+T^{-1}\sum_{k=1}^m\rho^k\le L+1 .
\]
This passes to full sums by \eqref{cf:tails}. Thus $|S-S_T|\le L+1$
and the nonunit mass for $q$ is at most
$D'=1.5(L/2+1.63)(L+1)$ since $\log q\le L/2+1.63$
and $1/\log 2<1.5$.

Removing nonunits in $S_T$ and restoring them in every primitive
series costs at most $(1+\sqrt q)D'$ by the coefficient bound.
Pair conjugates in \eqref{gr:end}. After the main pole $T/z$
and the slope terms, the remaining normalized error is at most
\[
 \frac LT\left(L+1+\sqrt q
       \left(2D'+3.5L+23+(2\log q+35)r\sqrt{r/T}\right)\right)
         \le .000004+.0054P .
\]
Indeed $2D'+3.5L+23<2.2L^2$, $2\log q+35<4L$ and
$4X/T+2.2L/\sqrt T<.0054$. The slope terms cost
at most $(c/L)P$ times the average in \eqref{cf:average}.
The pole allowance in that average contributes
$16c(L/\sqrt T)\sqrt q/(\fx(q)\sqrt r)\le .032X^{-1/4}$
by \eqref{cf:totient}. This proves \eqref{plain}. At $q=1$
and $r\le6.4$ use $\log(6.4)<2$ and
\[
  E\le(c/18.7+.0054)(.0303)\sqrt{6.4}+16c(.00162)+.000004<.019.
\]

"""+o(211,215).replace('20000','18500')+r"""so the same pairing works. The principal character is absent
and $\mu(q)=0$.
"""+d(112,121)+r"""by the computation preceding \eqref{cf:average}.
The slope contribution now uses $cP/(2L)$ times the average
on this half, and there is no pole cost.

"""+o(222,238).replace(r'in \B, Lemma 7.2.',r'above.')+d(124,135)+r"""For the remaining, unramified powers, take $m=q$. Their
contribution is bounded above by the sum of $2\log n/n^u$
over $n=1+m/2+km$, $k\ge0$. For $m\ge4$ we have
"""+o(246,253)+r"""Also $n\ge3$, so
"""+d(138,140)+r"""\[
       2.2(9\log X+45)/X<.02
\]
by monotonicity from $X=18500$. The mean slope on this half
is therefore at most $\log X-2.10$. Since $.0054/2\le.0028$,
this proves \eqref{even}. As in the full average the common
absolutely convergent series suffice for every finite list.
\end{proof}
"""
place('additive_wave',a)

arcs = r"""\subsection{The rational approximation and the mean square}
"""+o(266,284).replace('row below','row of \\eqref{cf:rows}')+r"""
\begin{proposition}\label{bounds}
Use the constants in \eqref{cf:rows}. On the minor arcs
$|S|\le DT/L$ and on the major arcs $|S-M|\le.08T/L$.
Moreover $\int_0^1|S|^2\dd\alpha\le CTL$ and
$\sum_{m\le H}a_T(m)^2\le CTL$ for all $H$.
\end{proposition}
\begin{proof}
"""+o(306,316)+r"""Denote this shortest vector by $v$ and the companion by $w$.
If the first coordinate of $v$ is
"""+d(148,156)+r"""Indeed a nonzero vertical vector has length at least $B$.
Write $(k,B(2k\alpha-a))$ for the selected vector, oriented
with $k>0$, and $s'$ for its squared length.

"""+o(319,325).replace(r'\le s$',r"\le s'$").replace(r'\le4s$',r"\le4s'$")+r"""
Consequently
"""+d(158,163)+'\n'+o(327,335)+r"""
Write $y^2=X/\sqrt T$, so $P=\sqrt A\,y$.
For the first four rows, the resulting bounds on $L|S|/T$ are
"""+d(181,191)+r"""In the first case use \eqref{plain} with $g=1$.
In the middle case $X>.2(11585)$ allows $g=2.12$,
and $\log(1.62)<.49$. Here the pole and odd adjustment
cost below $.0048$. In the last case $4\mid q$,
$X>1.62\sqrt T>18500$, and $\log(5.06)<1.63$,
so \eqref{even} applies. For the row $L\ge24$ replace
the middle fraction by $36/(160000y^2)^{.9}$ using decrease
of $Le^{-.45L}$ and $e^{12}>160000$, and omit both subtractions
involving $U$. The middle bound is convex in $y$. Checking
its two endpoints and the other cases gives the following
upper bounds by substitution and integer powers.
\[
\begin{array}{c|rrrr}
D& y^2\le.2&y^2=.2&y^2=1.62&y^2>1.62\\\hline
1.057&.764&.398&1.052&1.056\\
1.032&.752&.391&1.030&1.030\\
.970 &.722&.371&.969&.960\\
.850 &.661&.332&.846&.820\\
.60  &.517&.202&.558&.489
\end{array}
\]

"""+o(371,387)+r"""In \eqref{mass} we may use $1.0013t$ for the positive
terms since $t\ge T/2$ and $.992t$ for all the subtracted
terms since $t\ge T/66$.
"""+o(389,395).replace('and $.995t$ for all lower bounds. Now','Now').replace('1.001(', '1.0013(').replace('.995(','.992(')+r"""Indeed the fraction increases with $L$ and its limit is
$1.0013/2$. Apply \eqref{cf:energyid} to get the integral bound.

\emph{Major arcs.} The sign of the translate is exact. In the
first four rows $q/\fx(q)\le35/16$ for odd $q\le215$ by
$3\cdot5\cdot7\cdot11>215$, so
\[
 X^2\le215^2+(48\pi\cdot35/16)^2<400^2 .
\]
For $q=1$, $r\le6.4$ use Lemma~\ref{wave}. For $q=1$ and
$6.4<r<100$, we have
"""+d(207,211)+r"""$q/\fx(q)\le1155/480<2.41$ by
$3\cdot5\cdot7\cdot11\cdot13>5800$. Retaining the pole bound
$16c(L/\sqrt T)(q/\fx(q))/\sqrt X$ in \eqref{plain} gives
"""+d(213,218)+r"""$.022,.0799$ respectively, so $E\le.0799$ throughout
the required interval. In the last row of \eqref{cf:rows},
$\fx(q)\ge q^{3/4}/2$ gives
$X\le.381L^2+4\pi(1.003)L(.381L^2)^{1/4}<3L^2<1.62\sqrt T$.
The periodic replacement costs at most two in absolute value.
Indeed, putting $v=z/T$ we have $0<|v|<1/2$, so
$|1-\exp(-v)-v|\le |v|^2$ by the exponential series,
$|1-\exp(-v)|\ge |v|/2$ and
$|1/(1-\exp(-v))-T/z|\le2$.
The normalized cost is at most $2L/T<.000001$.
In the last row the normalized error including replacement
is at most $.3029\sqrt3\,L^3/\sqrt T+.0321<.08$ by
\eqref{plain} and monotonicity from 24.
\end{proof}

"""+v(2376,2380)+r"""It follows that
"""+o(422,430).replace('.078','.08').replace('.002T^2','.0021T^2')
place('approximation',arcs)


s = r"""\subsection{Energy near rational points}
"""+o(433,438)+r"""Retain just the parts with $s\le76$. Thus $q\le76^2<5800$.
Different whole intervals are disjoint since $4\cdot76^4<T$.
The only possible intersection with a major arc is at the same
center since $2(1+24)\cdot215\cdot76^2<T$. We have
$r<2$ and $1.86<r<6.4$ on the respective parts, allowing
weak inequalities at endpoints. Hence $X\le m_j s^2<5.06\sqrt T$
for $m_1=2$, $m_2=1.6$.

"""+o(446,454).replace('.317','.316')+r"""    .08+.02s,&0\le s\le14,\\
    .36,&14\le s\le34,\\
    .36s/34,&34\le s\le76 .
"""+o(458,461)+r"""At a common offset, by factoring the finite exponential sum
as in Lemma~\ref{cf:singular} below, the sum of
$\mu(q)\ee(bm/q)$ over unit numerators
"""+o(464,476).replace('.014}{19.4','.019}{18.7').replace(r'8192\cdot25}{2^{28}',r'5800\cdot25}{2^{27}')+r"""By Cauchy's inequality we may square this positive lower
bound and divide by $\fx(q)$ for a lower bound on the sum
of squared moduli. The translates contribute equally.

"""+o(482,487)+r"""For the outer part use $.449-.32=.129$.
Multiplying $.319,.129$ by the squares of the displayed
parenthesis at $r=2,6.4$ respectively gives lower bounds
$.316,.125$.

For the local charge, first take $q=1$. Both pieces are
major, so $4.5(.019+.000001)<d(1)$ suffices. When $q\ge3$,
\eqref{plain} and the convex function $f$ from the major-arc
bound give
\[
   E\le\max\{.022,f(\sqrt{m_j}\,s)\}
\]
by the endpoint tests at $\sqrt3$ and $\sqrt{m_j}\,s$.
On a major part, use $4.5(.0221)<d(1)$ and
$4.5(f(\sqrt2\,s)+.000001)\le d(s)$ on $[\sqrt3,14]$
by convexity and the endpoint tests. For $s\ge14$ the bound
$4.5(.08)=.36$ suffices.

On a minor part with $q\le215$ the principal term costs
less than $.16$ in units $T/L$. Exclusion of the major
interval forces $\fx(q)\ge96$ on the inner part or
$\fx(q)\ge24$ on the outer. Thus $9.7<s<14.7j$.
Through 14 use $.08+.16<d(9.7)$, since the previous error
estimate gives $E\le.08$ there. From 14 to $14.7j$
the bound on $E$ plus $.16$ is less than $.36$ by convexity
and testing the endpoints for each $j$.
If $q>215$, use $q/\fx(q)<2.41$ and $r\ge1,1.86$
on the two respective parts. The principal costs at most
$a_j/s^2$ with $a_1=58$ and $a_2=125$.
The sum of this and the error bound is convex in $s$.
At $14.65j,34,76$, upper bounds are respectively
$.355,.320,.778$ for $j=1$ and $.336,.341,.688$ for $j=2$.
All lie below $d(s)$ at those endpoints. Since $s\ge14.65j$,
linearity of $d$ on each subinterval proves the assertion.
\end{proof}

"""+o(525,554)+r""" (D-d(76)) F_j'(76)+.02\big(2j+F_j(14)-F_j(2j)\big)
       +\frac{.36}{34}\big(F_j(76)-F_j(34)\big).
\end{equation}
Indeed write $D-d(s)=D-d(76)+\int_s^{76}d'(y)\dd y$.
After summing, the density is $H_j(y)d'(y)$. On $[j,2j]$
retain only mass two from $q=1$. Above $2j$ use \eqref{cum}.
The four values of $D$ exceed $d(76)$. This uses only a
"""+o(562,569).replace(r'\B, \S3',r'\S\ref{gr:calculus}').replace('2j,90','2j,76')+r"""
The two lower bounds $G_1,G_2$ of \eqref{cf:rows} follow by
substitution in \eqref{smooth} and the logarithm bounds after
\eqref{scale}. By Lemma~\ref{local}, disjointness and $L\le U$,
the saving in the integral of \eqref{cubic}, in units of $T^2$,
is at least
\[
                      (.316G_1+.125G_2)/U .
\]
No saving is used in the last row.
"""
place('local_energy',s)

s = v(2186,2188)+r"""For odd $N$ and the cutoff $Q$ above, the sum
\[
   \sum_{\substack{q\le Q\\q\ \odd}}
           \frac{\mu(q)^3}{\varphi(q)^3}
               \sum_{\substack{b\bmod q\\(b,q)=1}}\mathrm e(-Nb/q)
\]
is real. It exceeds $.664$ in the first two rows of
\eqref{cf:rows}, $.663$ in the next two and $.65$ in the last.
"""+v(2195,2209)+r"""Nonsquarefree $q$ contribute zero.

"""+v(2215,2248).replace('the two\nentries','the three\nentries, including zero,').replace('two-entry','three-entry')+r"""
Take $P$ to be the odd primes through $Q$ and $Y=Q$.
With every entry negative, the sums decrease on adjoining
another prime by \eqref{cf:recur}.
"""+o(604,617)+r"""by the same one-coordinate monotonicity.
"""+o(620,628)+r"""In the first two rows
\[
 N\le 2e^{19.41}\le2(2.71829)^{19}/.59
             <11\cdot13\cdot17\cdot19\cdot23\cdot29\cdot31 .
\]
Hence there are at most six such negative entries.
Stopping the last displayed prime sum at $29$ gives a
lower bound greater than $.664$.
\end{proof}
"""
place('odd_sum',s)

s = v(2269,2281)+r"""With $J$ from \eqref{cf:rows},
\[
       \Re\int_0^1 M(\alpha)^3\ee(-N\alpha)\dd\alpha>J T^2 .
\]
\end{lemma}
\begin{proof}
"""+v(2286,2322).replace('J=','').replace(r'\eqref{cf:log}',r'\eqref{scale} and the bound on $K$')+r"""At a translated center the two signs from cubing and the odd
frequency cancel, giving the same contribution again. For each
odd $q$ there are $2\fx(q)$ centers and the coefficient
has modulus at most $1/\fx(q)^3$. The total tail cost in units
of $T^2$ is at most
\[
 \frac{Q+1}{216K^2}+\frac{64(Q+1)}{T^2}<.0018
\]
using $Q=215$, $K=24$ or $Q+1\le.381L^2$, $K\ge L$.
As $N^2=4T^2$, Lemma~\ref{cf:singular} gives the result by
$4x/2.71829^2-.0018>J$ with $x=.664,.663,.65$ respectively.
\end{proof}
"""
place('periodic',s)

s = r"""\subsection{The ordered representations}

\begin{proof}[Proof of Theorem~\ref{cf:large}]
"""+o(644,657).replace('2^{29/6}>28','2^{28/6}>25')+r"""Allowing three positions, the normalized proper-power cost
is at most $3C(1.8)\sqrt2\,L/\sqrt T<.006$. For the first
four rows use $C\le.478$ and \eqref{scale}. In the last row
use $C=.501$ and $L/\sqrt T\le24e^{-12}$.

By \eqref{cf:cubeid}, Lemma~\ref{cf:model}, \eqref{cubic},
Proposition~\ref{bounds} and the local savings, the contribution
from triples of odd primes satisfies
\begin{equation}\label{cf:survival}
 \frac{e^{-2}}{T^2}\sum_{\substack{p_1+p_2+p_3=N\\p_i\ \odd\text{ prime}}}
                  \prod_i\log p_i >
 J-.0021-DC-.006+\frac{.316G_1+.125G_2}U ,
\end{equation}
with the final term omitted in the last row. The five lower
bounds exceed $.0258$, $.0266$, $.0327$, $.0441$ and $.0412$ respectively.
By the arithmetic and geometric mean inequality applied first
to the three logarithms and then to the primes, each triple
contributes at most $e^{-2}(\log(N/3))^3$ before normalization.
In the first two rows $l(N)\le30$ by $19.41+\log2<30\log2$.
There $\log(N/3)\le(.6932-(\log3)/30)l(N)<.657\,l(N)$.
In the others use $\log(N/3)<.6932\,l(N)$. The inequalities
\[
  6(2.71828)^2(.0258)>4(.657)^3,\qquad
  6(2.71828)^2(.031)>4(.6932)^3
\]
give the claimed count.

All analytic estimates use the uniform names and finite
arithmetic in \S\S\ref{gr:names} and \ref{cf:series}. In each
row the intervals in the Fourier integrals are rational with uniform
mesh bounds. The arguments at individual samples or characters
give common weak inequalities. Prefix induction sums them without
a simultaneous choice of auxiliary contours or of outcomes of
real comparisons over the sample list. The harmonic calculation
uses rational sums and the finite subdivision after \eqref{smooth}.
\end{proof}
"""
place('survival',s)
s = v(2656,2748)+r"""therefore supplies the paired estimates in the ranges required
for the odd sum and the auxiliary sums at zero.
Theorem~\ref{cf:large} gives a triple,
"""+v(2751,2765)+r"""finite lemma. The universal closure of the resulting numerical
implication is first order, so apply
"""+v(2780,2786)
place('return',s.replace('4d^2','d^2').replace('2^{32}','2^{28}'))
place('alternative_8192',read('extras/odd-finite/smaller/appendix.tex').split('\n',1)[1])
place('references',read('v2/components/bib.tex'))

dest.mkdir(exist_ok=True,parents=True)
lines = []
spans = {}
for key, part in parts.items():
    lines.append('% ---- '+key+' ----')
    first = len(lines)+1
    lines.extend(part.splitlines())
    spans[key] = [first,len(lines)]
    lines.append('')
source = '\n'.join(lines).encode()
(dest/'goldbach-isigma1.tex').write_bytes(source)
rec = {'sha256':sha256(source).hexdigest(),'components':spans,'sources':sources}
(dest/'components.json').write_text(json.dumps(rec,indent=2)+'\n')
print(len(lines)-1,'lines',rec['sha256'])

