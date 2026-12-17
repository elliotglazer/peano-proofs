# A finite Fourier argument at 132 trillion

Working design for the large endpoint, adapted from the analytic route
in [Palomar, analytic notes](https://github.com/elliotglazer/ternary-goldbach/blob/bfc85f92f9b4bb369dd488316342444b3da4a666/research/analytic.md)
and the source files there. This is a design note. The lemma statements,
proofs and final numbers in [large.tex](../large.tex) will control.

## What must enter

Take a primitive character modulo $d$, including $d=1$, a rational
scale $t\ge1$ with $\ell=\log t\ge31$, and rational twist $\beta$.
Put $z=1-2\pi it\beta$ and $r=|z|$. The primitive Mangoldt series minus
$[d=1]t/z$ needs error at most

$$1.045\sqrt{tr}(\log(dr)+4)+580\sqrt d\,r+5.25\ell^2
\qquad(dr\le3.55\sqrt t).$$

All dependence on the zero hypothesis is through this bound. Only
$t=N,N/2$ are needed. Half-integral scales matter for odd $N$.
Besides the basic exponential and finite character calculus, the
downstream argument needs no contour or simultaneous choice of zero lists.

## Arithmetic design

* Use coefficients $\Lambda(n)\exp(-n/t)$, $n\ge1$. The finite moments
  $\sum n^j\exp(-n/t)\le j!(1+t)^{j+1}$ for $j=0,1,2$ give both
  absolute tails and a Lipschitz bound. They follow by counting weak
  compositions with $j+1$ parts. Compute integrals at rational samples.
  Only closed inequalities on such samples are needed.
* For real inequalities along an internal list use names with known
  precision and prefix induction on closed comparisons. This is
  $\Pi^0_1$ induction over the set parameters coding arithmetic tables.
  At the primitive input, fix $q,\beta$ first, including the bound for
  $qr$, and choose each primitive conductor by finite arithmetic.
  Then every slot has the requisite numerical inequality. Its proof can
  depend on local analytic witnesses. None of these witnesses crosses
  the induction.
* The normalized unit-group Fourier coefficients of $u\mapsto e(bu/q)$
  have squared norms summing to one and $\ell^1$ norm at most $\sqrt q$.
  The principal coefficient is $\mu(q)/\varphi(q)$ by inclusion-exclusion.
  This suffices without evaluating individual induced Gauss sums.
  In discarding the bad primes the exact losses are at most
  $(1+\sqrt q)D$, $D=(\log q/\log 2)(1+\ell)$. The partial sums up to
  $k$ of $\Lambda$ there are at most $(\log q/\log2)\log k$.
  Replace $\log k$ by $\ell+k/t$ and sum by finite Abel. Since
  $\log2>2/3$ and $\log q\le .55\ell$, $D\le.87\ell^2$.
  This leaves $5.25+2(.87)<7$.
* Write $L=\log N\ge32.5$, $K$ a rational upper approximation with
  $K-L\le1/16$. Define $Q=\lceil K^2\rceil$ and windows
  $|N\beta|\le2K/\varphi(q)$, $q\le Q$, counting both halves at zero.
  No decision procedure for integer parts of Cauchy names is needed.
  For a rational outside, sort the residues $j\alpha$ for
  $0\le j\le\lfloor2.5\sqrt N\rfloor$. The circular gap bound fits
  $X=qr\le3.55\sqrt N$, including the case of a repeated residue.
* For $P=L^2\sqrt X/\sqrt N$ and $D'=(\log X+4)/L$, the normalized
  error equals
  $1.045PD'+580P^2/L^3+7PL/\sqrt N$.
  Use $L^4\le.098\sqrt N$, by the tangent inequality for $\log$
  at $32.5$ and rational powers of $2.71828$. For $X\le6L^2$,
  $(P,D')\le(.00739,.4)$. At $.1\sqrt N$ and $3.55\sqrt N$ the
  respective bounds are $(.1,.665)$ and $(.59,.665)$.
  These pay $.0031$, $.07$, $.42$ in units of $N/L$.
  The principal allowance on the complement splits $.36$ and $.01$
  at $.1\sqrt N$. Combining the two maxima without their conditions
  would be too expensive.
* The energy is bounded from the masses at $N$ and $N/2$ because
  $(u-1)e^{-2u}\le e^{-2}e^{-u}$. This gives $.505NL$ and the minor
  cost $.21715N^2$. The same energy estimates the cost of a single
  proper prime power in a triple by bounding the pair convolution.
  Grouping powers $\le N$ by their prime bases gives total bad mass
  at most $\sqrt N L$, hence the loss for three positions is at most
  $.00015N^2$.
* On the compact principal interval $[-b,b]$, compare the cubic
  reciprocal with
  $[m(1-\exp(-(1-2\pi it)/m))]^{-3}$. The coefficient at frequency
  $1$ on $[-m/2,m/2]$ is exactly
  $(m+1)(m+2)/(2m^2\mathrm e)$ by the finite geometric sum and
  counting weak compositions of $m$. The sine lower bound controls its
  tail beyond a buffer $B\ge b$. The true reciprocal has tail
  $\le1/(8\pi^3 b^2)$ between $b$ and $B$. Choose $B$ first, then
  $m$ for the comparison on $[-B,B]$. This yields the compact bound
  directly, with explicit error and no inversion theorem.
* At squarefree odd moduli the signed coefficient factors are
  $x_p=-1/(p-1)^2$ or $1/(p-1)^3$. For a truncation by the product
  of a prime subset, the partial sum with all lower endpoints lies in
  $[1-\sum(p-1)^{-2},1]$, by adjoining one prime and subtracting
  the reduced truncation. The crude lower bound is positive. Therefore
  changing one parameter upwards has nonnegative effect by induction
  on fewer primes. The minimum has all lower endpoints. For a cutoff
  $\ge105$ the core $3,5,7$ contributes exactly $.68359375$ there.
  The tail from $11,13,17$ and all odd numbers from $19$ costs less
  than $.053$. Splitting off $2$ gives more than $1.26$ for odd $N$.
  This proof is finite rational arithmetic, avoiding enumeration up
  to the larger source cutoff.

## Preliminary ledger

The major model pays a tail less than $.0011N^2$ and gives
$>.2305N^2$. The cubic replacement costs $<.0071N^2$. With the
minor and power costs above there is more than $.006N^2$ left.
All decimals in this note stand for rationals. Exact cross-products
and negative controls are to be recorded in the checks directory.
