# Working notes on the Elkies series calculation

## Normalizations and the two signs

For $w=2\pi i z$ use the actual period lattice
$\Lambda=2\pi i\langle1,\tau\rangle$. Then
$G_k=\sum_{\lambda\ne0}\lambda^{-k}$. The coefficient of
$w^r$ in the regular part of the pole expansion is
$(r+1)G_{r+2}$ for even $r\ge2$. The horizontal row contributes
the finite Laurent coefficient of
$f(w)=1/(e^w-2+e^{-w})$, namely $1/240$ at degree two and
$-1/6048$ at degree four. This fixes both signs. Each positive
row contributes $\sum l^{r+1}q^{nl}/r!$. The negative row
doubles it for the even degrees. In particular
$3G_4=E_4/240$ and $5G_6=-E_6/6048$.

The cubic comparison with $Y=X'/2$ has the following elementary
check. If $X=w^{-2}+a w^2+b w^4+\cdots$, then
$Y=-w^{-3}+a w+2b w^3+\cdots$.
The first two regular corrections to $Y^2-X^3$ are
$-5a w^{-2}-7b$. Hence $A=-E_4/48$ and $B=E_6/864$.
It follows that $4A^3+27B^2=-\Delta/16$.
Multiplying all periods by $c$ adds the factors $c^{-4}$ and
$c^{-6}$ to the two coefficients. These formulas agree with the
lattice evaluation using a rational input $z=w/(2\pi i)$.

## Finite partial fractions

A first approach was to invoke partial fraction expansions on
the cylinder, then differentiate the limiting functions. The
interchange would have required a separate uniform estimate.
The finite root of unity calculation avoids it. Apply
$X\,d/dX$ to the finite geometric identity for $1/(1-X)$
summed over all rotations of $X$. Choose $L=2M+1$ and then
take the degree $r$ coefficient of the resulting identity with
$X=\exp((2\pi i v+w)/L)$. The exponent of $L$ in the
denominator is $r+2$.

The normalization of the representative of $v$ is important.
After reducing $\Re v$ into $[-1/2,1/2]$, every centered
integer $m$ satisfies $|\Re(m+v)|\le L/2$. Consequently
$L|1-\exp(2\pi i(m+v)/L)|\ge |m+v|/128$ if $L\ge\Im v$.
The reduction is per row. A bound on the original real part
of $\tau$ alone would not center every multiple $n\tau$.
The lower bound also applies near the ends of the box, which
would be false for a box from zero to $L-1$ compared directly
with uncentered integers.

The central row at $v=0$ needs different bookkeeping. The
summand with $m=0$ has a Laurent pole and contributes
$L^{-r-2}[w^r]f(w)$. Dropping the entire summand before
comparing coefficients would miss this finite error. For the
other summands the polynomial $P_r$ has positive coefficients
with sum $(r+1)!$. On a fixed interval $|m|\le B$ use
$L(1-\exp(u/L))=-u+O(U^2/L)$ with $u=2\pi i(m+v)$,
$|u|\le U$. Both inverse factors have explicit bounds.
The two tails use the common lower bound on the denominator.
The order of choices is a lattice cutoff, a row cutoff with
a divided error allowance, then an odd finite-sine length
large enough for all retained terms. This remains valid when
the numerator of $\tau$, its denominator or the precision is
nonstandard.

## Discriminant and strip bounds

Write $E_4=1+240U$ and $E_6=1-504V$. All nonlinear terms in
$(E_4^3-E_6^2)/1728$ are integral by their displayed integer
multipliers. The linear term is $(5U+7V)/12$, and each divisor
$d$ contributes $d^3(5+7d^2)$ to its numerator. Check divisibility
modulo three and four separately. Formal inversion for $qj$ only
uses the constant one of $\Delta/q$.

The gross estimate at $1/40$ is intentionally applied to $\Delta$.
The corresponding norm of $\Delta/q$ costs another factor forty.
Using just the first five coefficients at $1/160$ gives the
remainder bound
$24r+252r^2+1472r^3+4830r^4+80(40r)^5<1/4$ there.
Working at $1/160$ leaves room for a difference-of-powers
estimate at $1/200$. A norm right on the evaluation radius
would not by itself give a derivative bound. The extra factor
$n$ is absorbed by $n(4/5)^{n-1}\le5$.

To get a positive bound away from the cusp, shortest-vector
selection minimizes a rational squared norm and then uses Bezout.
In particular $y'=y/|c\tau+d|^2\le\max(y,1/y)$, so a single
strip has a common positive lower bound on the denominator.
The operation need only be performed at rational pairs.
Continuity from the explicit strip bound supplies the named
boundary cases and avoids comparing nearly tied lengths at
a nonrational parameter.

The two vertical lines start at the same value because $i$ and
$(1+i)/2$ are in the same orbit. At large height their Fourier
parameters have opposite signs. The mesh argument on either
line approximates a prescribed real rational invariant to a
specified precision. No exact inverse for a transcendental
function and no selection of an infinite sequence of compatible
mesh points are used.

## Protocol A author check

The component is `teams/03/elkies-series.tex`.
The source application is `rank.tex`
lines 1150–1151, which invokes Elkies for unbounded supersingular
primes. Line 61874 identifies the cited paper. The source is
pinned in `SOURCES.md` to revision
`82134501e62799757b9ca899d24403885c3dd1bf` of OpenAI's math
repository. The content below proves the stated series inputs
directly. It does not assume the supersingular-prime theorem.

| ID | Article lines | Verification and application |
| --- | --- | --- |
| ES1 | 1–90 | Primitive recursive enclosures and finite series prove the exponential period and the sine lower bound. The 64-term alternating approximation fixes a usable lower bound on $\pi$. |
| ES2 | 91–121 | The box estimate is summable from degree three. The basis change and its inverse map rational boxes to boxes of bounded enlarged height. |
| ES3 | 122–229 | The finite geometric identity, formal derivative, zero-row pole and both cutoff estimates imply the row identities. No cotangent theorem is needed. |
| ES4 | 230–316 | Pairing rows gives the normalized $E_4,E_6$. Opposite lattice vectors cancel the odd pole coefficients. The derivative remainder is controlled by the summable fourth-power tail. |
| ES5 | 317–389 | Divisibility, the first five coefficients, inverse norm and Laurent tail estimates are rational. The bound at $1/2000$ gives the stronger lower bound $1/(2|q|)$. |
| ES6 | 390–434 | Shortest-vector selection, the transformation weight and the positive cusp bound supply a lower bound on every rational upper-half-plane input. The two values at the lower endpoints are exactly 1728. |
| ES7 | 435–506 | The compact strip calculation proves Lipschitz bounds for both the parameter and its exponential. It also covers the unit arc and the level-scaled functions. |
| ES8 | 507–end | The vertical mesh gives primitive recursive rational approximants even at the endpoints. It uses no monotonicity assertion. |

The finite check script (`teams/03/elkies-series-check.py`) passed 2,028
coefficient projection tests for the odd lengths through 25,
the Laurent and Euler polynomial computations, the displayed
rational majorants, 100 discriminant and inverse coefficients,
and 168 exact rational reductions to the fundamental region.
All 13 labels are local and all 12 internal references resolve.
These are author checks with Python's standard library. No
proof assistant or typesetter was run. The argument for the
global cubic and its quotient polynomial is separate. This
component supplies the pole, trigonometric and discriminant
inputs used by the lattice evaluation (`teams/02/elkies-lattice.tex`)
at its lines 23–25 and 32–61. The diagonal sign argument,
congruence and reduction modulo a prime are separate applications.

| File | SHA-256 |
| --- | --- |
| `elkies-series.tex` | `b6e4cc76d673b5add230b5030e4a049b2e404adbec708ea7e22803786249f076` |
| `elkies-series-check.py` | `9e716ada9836be828503e240c151713db9317d7f76217eb39d6f5c7cbd947121` |
