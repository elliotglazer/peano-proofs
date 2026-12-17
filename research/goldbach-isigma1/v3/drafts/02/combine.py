"""Build the complete third paper from one directory of this research collection.

Run python3 -I -B combine.py DEST from v3/. The optional second argument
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

B = read('extras/range/large.tex')
G = read('extras/range/gamma.tex')
R = read('extras/local/primitive-v2.tex')
W = read('extras/windows/windows.tex')
P = read('extras/windows/threshold.tex')
Y = read('extras/lattice/lattice.tex')
U = read('extras/finite-review/compact/smooth.tex')

place('preamble',read('v2/components/preamble.tex')+r"""
\newcommand{\fx}{\varphi}
\newcommand{\ee}{\mathrm e}
""")
intro = read('v2/components/intro.tex')
intro = intro.replace('Second draft','Third draft')
intro = change(intro,section(intro,'We pair conjugate', 'throughout the analytic range.'),r"""We use cancellation
between the waves at frequencies a half-period apart, a bound
on the gamma factors of a conjugate pair, and the energy near
rational points to start the analytic proof at $2^{32}$. Below
this threshold two tables with $643023$ entries in all and
$98$ shifts verify every odd target. A counterexample $n$ would
require an accepted record for a cyclotomic polynomial of index
$d$ with $4d^2\le13n$. We give a lower bound for the number
of ordered representations
""")
intro = intro.replace(r'd^2\le4n',r'4d^2\le13n').replace('2^{38}', '2^{32}').replace('6R(n)', '4R(n)')
intro = change(intro,section(intro,'The smaller integers admit','The concluding section'),r"""For smaller integers it suffices to add primes in a single
progression to the same interval of sums of two primes, starting
with an extra prime at the left endpoint. Section~\ref{tg:cover}
gives the complete calculation.
""")
place('introduction',intro)
place('two_tables',read('v3/components/finite.tex'))
place('analytic_foundations', R.split('% ---- gamma.tex ----')[0])

g = change(G, section(G,'For $0\\le x\\le1/3$', 'For the other ordinates'),read('v3/components/quartic.tex')+'\n')
g = g.replace('.62', '.595').replace('1.55','1.5544')
g = g.replace(r'x\ge1/3',r'x\ge.56').replace(r'(\lambda^2+1/9)e^{-31/60}',r'(\lambda^2+.56^2)e^{-1.5544(.56)}')
g = g.replace('2/3+2/81','2/3+2/81+2/1215')
place('paired_gamma',g)
r = R.split('% ---- gamma.tex ----')[1]
r = r.replace(r'L\ge24',r'L\ge20').replace('2^{38}', '2^{32}').replace(r'36\log2>24',r'30\log2>20')
r = change(r,r'and $3.5L$ to $3.6L$.','.')
r = r.replace(r'poisson} .','poisson}.').replace('.62','.595').replace('.64','.607').replace('3.6L','3.5L')
place('paired_wave',r)

s = change(B,section(B, r'\begin{theorem}\label{cf:large}', 'We adapt the exponentially'),read('v3/components/large.tex')+'\n')
place('series',s[:s.index('Define\n\\begin{equation}\\label{cf:error}')])
wave = take(B,123,230)
wave = wave.replace('Define\n',r"""Put $g=1$, allowing $g=2.12$ if $q\ge3$ or $r\ge100$.
Define
""")
wave = wave.replace('20.48\\sqrt t',r'19.424\sqrt t\,X^{-1/4}').replace('.64','.607').replace('3.5\\ell','4\\ell').replace('X-1','X-g').replace(r'\ell\ge24',r'\ell\ge20').replace(r'D<\ell^2',r'D<.867\ell^2')
wave = change(wave, r'<\log X-g',r'<\log X-1')
wave += r"""
For the stronger choice of $g$ we average the gamma terms.
Write $\psi_0=\Gamma'/\Gamma$.
"""
digamma = section(W, 'If $q\\ge3$, character orthogonality', 'The Euler average')
wave += digamma.replace(r'\psi(',r'\psi_0(').replace(r'in \B, \S4.1',r'in \S\ref{gr:series}').replace(r'If $q=1,2$, then $r\ge\sqrt T>100$',r'If $q=1,2$ and $g=2.12$, then $r\ge100$').replace(r'in \B\ suffices','above suffices')
wave += take(B,231,274).replace('.64','.607').replace('X-1','X-g').replace('3.6\\ell','3.5\\ell').replace('3.5\\ell$, $\\sqrt','4\\ell$, $\\sqrt').replace('20.48\\sqrt t',r'19.424\sqrt t\,X^{-1/4}')
assert wave.count(r'\psi_0(') == 3
assert wave.count(r'\psi(u)') == 2
assert wave.count(r'\psi_0(') == wave[wave.index('Write $\\psi_0='):].count(r'\psi_0(')
place('additive_wave',wave.replace(r'Including the conductors as in \B,','Including the conductors,'))


place('energy',read('v3/components/energy.tex'))
arcs = take(B,347,372).replace(r'1.18\cdot .000076',r'4.61\cdot .000465')
arcs += take(Y,109,171).replace(r'\B, (7.2)',r'\eqref{cf:tails}').replace(r'\B, Lemma 7.2',r'Lemma~\ref{cf:wave}')
arcs += '\nFor the principal term we use the sharper bound\n'
arcs += section(W,'\\[\n                  \\fx(q)\\ge q^{9/10}/3.', 'If $X\\le .2\\sqrt T$')
arcs += take(Y,173,190).replace('By the totient bound of \\W,\nLemma 2.2, the two cases give','Thus the two cases give')
arcs += take(Y,269,270)+r"""with $D$ from \eqref{cf:rows}.
\end{lemma}
\begin{proof}
"""
arcs += take(Y,287,287)
arcs += r"""By \eqref{pointT} and \eqref{half} this gives
"""
arcs += take(Y,293,300)
arcs += r"""Here $2L(L+1)/T<.000001$ by \eqref{cf:log}.

First suppose $N\ge2^{38}$. Then $P^2=Ax\le1.18x$.
For $x\le.2$ the right side of \eqref{new} is at most
$.26+.3048\sqrt{.2(1.18)}+.0093<.42$ by \eqref{principal}.
Otherwise $X>100L^2$ by \eqref{cf:long}, so
$L/(\fx(q)r)\le2L/X^{3/4}<.013$ by \eqref{cf:totient}.
Then \eqref{new} is at most
$.013+.3048\sqrt{2.55(1.18)}+.0093<.56$.

Now take the first three rows of \eqref{cf:rows}. Use
$(A_0,P_0)=(4.61,3.43),(4.31,3.317),(3.34,2.92)$ respectively.
"""
arcs += take(Y,288,289)
arcs += r"""Indeed $A$ decreases, and the extra comparisons at
$21.7$ and $22.5$ follow by the exponential series.
"""
arcs += take(Y,312,330)
place('lattice',arcs)
singular = take(B,436,505).replace('105','230').replace('210','460').replace('1.26','1.30')
singular += 'When a prime $11\\le p\\le43$\n'
singular += take(P,462,471).replace(r'\B, (7.10)',r'\eqref{cf:recur}')
singular += '\\end{proof}\n\n'
singular += take(B,517,528)
singular += take(B,575,626).replace('2^{38}', '2^{32}').replace('1.26J','1.30J').replace('2.52/','2.60/').replace('>.3398$','>.3506$').replace('$.3398T^2$', '$.3506T^2$').replace('L^2>210', 'L^2>460')
place('model',singular)

place('cubic',read('v3/components/cubic.tex'))
iv = r"""\subsection{Energy of the rational intervals}

Assume $2^{32}\le N\le2^{38}$ throughout this subsection
and the next. Write $z$ for $1-2\pi\ii T\beta$ when used
in a wave estimate.
"""
iv += take(P,286,307).replace('2.7\\sqrt T','2.5\\sqrt T').replace('.315T','.3177T').replace('.125T','.1277T')
iv += 'Sum over the unit numerators at a common offset. '
iv += take(P,309,319).replace('of \\W, Lemma 3.1',r'in the proof of Lemma~\ref{cf:wave}')
iv += r"""
The normalized error is at most $.011$. With
\[
       B_0=.011/21.48+16384\cdot27/2^{31}
\]
the signed sum has modulus at least $(1-rB_0)T/r$.
Indeed $L+1\le27$, and $\sum_{p\mid q}p\le q$ follows by
multiplying the distinct prime factors. We have $2B_0<.002$
and $6.4B_0<.005$. Thus by Cauchy's inequality the sum of
squared moduli at the common offset is at least
$(cT/r)^2/\fx(q)$, with $c=.998$ on the inner interval
and $.995$ on the outer one.
"""
iv += take(P,327,369).replace('$.319$ and $.449-.32$ by $.995^2$', '$.319$ by $.998^2$ and $.449-.32$ by $.995^2$')
place('windows',iv)
smooth = U[U.index(r'\subsection'):]
smooth = smooth.replace(r'\ \ge\ 2\log(y/u)+1.02-\frac{8.5u^2}{y^2}',r'\ge 2\log(y/u)+1.02-\frac{8.5u^2}{y^2}')
smooth = smooth.replace("= F_u'(y),\\qquad\n F_u(y)","= F_u'(y),\n\\]\nwhere\n\\[\n F_u(y)")
smooth = smooth.replace('Take the inner and outer intervals as above.',r'Take the inner and outer intervals as above and use $z$ here for an upper limit.')
smooth = smooth.replace('Sum the decreasing weights', 'Sum the nonincreasing weights')
place('energy_saving',smooth)
pw = take(Y,333,361).replace(r'\B, (7.4),',r'\eqref{cf:cubeid}').replace(r'As in \PP, \S4, the remaining',r'By Lemma~\ref{cf:energy} the remaining').replace('3(.494)','3(.501)')
place('powers',r"""\subsection{Removal of higher powers and the ordered count}

We now include the last row of \eqref{cf:rows} again.
"""+pw)

place('deduction',r"""\begin{proof}[Proof of Theorem~\ref{cf:large}]
By \eqref{cf:cubeid}, take the real part of the coefficient
of the model at $N$ from Lemma~\ref{cf:model}. Subtract the
integrated cost \eqref{cubic} and the bound of Lemma~\ref{powers}.
In units of $T^2$ the result for the last row exceeds
$.3506-.56(.501)-.005-.002>.06$. In the first three rows
we have the additional saving just proved. These are the
four lower bounds of \eqref{cf:survival}.

All rational sample inequalities here concern the uniform
names of \S\ref{cf:series}. The half-period shift is chosen
by a bounded rational search and affects only the estimate
at a single sample. The energy comparisons at common offsets
and the model coefficient use the original partition. The
cases for real parameters give common weak bounds before
variable sums are taken, as in \S\ref{gr:names}. The new
breakpoints $u\sqrt q$ have decidable order by squaring.
On an interval with these endpoints take interior rational
samples and pass to the endpoint limit using the displayed
bounds and the uniform names of the endpoints. The list of
necessary primes and the products in the last two estimates
are bounded number calculations. In particular the argument
uses no induction over arbitrary sets of analytic witnesses.
\end{proof}
""")
ret=read('v2/components/return.tex')
ret=ret.replace('n>2^{38}+1','n\\ge2^{32}').replace('2^{38}','2^{32}').replace(r'd^2\le4n', r'4d^2\le13n')
ret=ret.replace(r'36\log2>24',r'30\log2>20')
ret=change(ret, section(ret, r'By \eqref{cf:survival}', 'Lemma~\\ref{tg:conservation} again.'),r"""By \eqref{cf:survival}, the ordered prime triples
contribute more than $a(n/2)^2$ for the appropriate row
of \eqref{cf:rows}. Applying the arithmetic and geometric
mean inequality first to the three logarithms and then
to the primes shows that each weight is at most
$e^{-2}(\log(n/3))^3$. We have
$\log(n/3)<v l(n)$ in that row. In the first, $n$ is odd,
so $l(n)\ge33$, and $(21.7+.6932-1.09)/33<.646$.
In the second $\log n\le22.5+.6932<34(.693)$ gives $l(n)\le34$,
so the ratio is below $.6932-1.09/34<.6612$. In the third
use $l(n)\le38$ and $.6932-1.09/38<.665$. In the last,
$\log n\le l(n)\log 2$ suffices. In every row
$a(2.71828)^2>v^3$, proving $4R(n)l(n)^3>n^2$.
Its universal closure is first order, so apply
""")
place('return',ret)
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

