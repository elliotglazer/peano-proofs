# Review of the energy near reduced fractions

17 December 2026. This checks both conditional implications of
Theorem 1.1 in the six-page supplement. It also supplies a separate
[analytic variant](analytic.tex) of Lemma 3.2 and Proposition 3.3.
The variant leaves both conclusions and all other parts of the
proof intact. The reviewer supplied the Fourier section of the
underlying article B. The results here concern the new deductions,
including their use of those Fourier inputs. They give no proof
of the numerical exclusion itself.

## TG-WC01. Versions and hypotheses

I read the following sources, with SHA-256 digests.

| Source | SHA-256 |
| --- | --- |
| [First reviewed draft](../windows/drafts/03-proof.tex) | `77763a5864ae0776074424740c77ba0c0abd9b14a2c98a92915fa88b117412ad` |
| [W, revised supplement](../windows/windows.tex) | `177e0ff3eeb0e8274f6ea038bc567a5332d049b001e5de7cc4dfc3ac21cce84a` |
| [B, second article](../../v2/goldbach-isigma1.tex) | `78f534bbadb3bb3aea710efd33730e977102c9d954cd3280e7d5e6fd2d5db25d` |
| [Finite local supplement](../local/local.tex) | `e7efc750dba245f7738d1ffaaa38befcb0b279ecdb2f697961c4bc7b92210ee1` |
| [Earlier finite-record review](../cross/review.md) | `b29bd834250d9c6a2882b4bc5f8cb68e2088e5a76bd43e96d7691f4b88176367` |
| [Earlier count review](../cross/count.md) | `8d8701f1fc6ab31c5e5018dd5d634b5d38e9a1cb8664e7e76b4299471ab6ef7b` |
| [Author record at review](../windows/checks/windows.md) | `367eb358eea804509c7539a8150a69a7fc9c827d872250301bdddd0ef04a1fd3` |

**Finding.** The first reviewed draft imposed $L\le30$ on §3
as a whole at line 256. This could restrict the statement of
Proposition 3.3 even when applying it to the last row $L>30$.
W 256–257, 418–431 limits the assumption to the additional
intervals and explicitly allows all $L$ in the proposition.
These are the only changes to that draft. For $L>30$ use
B's original replacement pointwise with $D=.30$. The major
coefficient $4.5(.042)$ is smaller, and no positive reservation
is needed. Thus this case uses $Y=0$ without evaluating the new
interval table. Both methods apply at $L=30$.
I find the clarification sufficient. Subsequent line numbers
are in W and B.

W 66–96 uses the primitive inequality B (6.2) at the two scales
$T=N/2$ and $T/2$. Under full exclusion at $d^2\le4N$ this
is B Theorem 6.2. For the alternative bounded search every
required wave has $dr\le2.7\sqrt t$, so $d^2\le 729N/200$.
The proof of Corollary 4.1 in the local supplement supplies
the same paired estimate here, as checked in TG-LC02–07.
The real slope is evaluated at $u=1/2+.65r\ge1.15$ even at
modulus one. Both usages are implications from numerical
hypotheses. The strict count is proved directly from the
primitive inequalities. The count with coefficient six in B
does not itself imply W's result.

## TG-WC02. Pointwise bounds and the two tangents

W 101–168 uses the same gamma derivative improvement checked
in TG-LC10. The parity average takes the two arguments $u/2$ and
$(u+1)/2$, including at imprimitive slots. The associated
primitive characters agree on $-1$. Both the real Euler sign
and the exceptional pole contribution in B 1823–1860 use the
same uniform average. The case $q=1,2$ uses $r\ge\sqrt T$,
so no balance of parities at those moduli is assumed.
The drop of $1.12$ in the bracket before normalization becomes
$.64(1.12)P/L$ on the normalized scale.

For W 170–228, $Q\ge L^2$, $L>25$, and
$\varphi(q)\ge q^{.9}/3$ by multiplying the prime powers.
The only possible losses in $\varphi(q)/q^{.9}$ are for the
primes $2,3,5$ and then the worst product is attained at 30.
For minor samples the lattice choice B 1997–2037 gives a
rational twist and $X\le2.7\sqrt T$.
The three principal allowances come from the small-denominator
exclusion or the preceding power bound for the first column,
and $X\ge100L^2,1000L^2$ respectively for the last two.
Thus the low column costs at most $.23$ ($.20$ for $L\ge30$),
the others $.013,.0023$. Squaring the nine entries for $P$
bounds $AX/\sqrt T$. The largest endpoint costs in the first two
rows use the improved slope with $L=26.5,30$ respectively.
Every column is checked with the corresponding common $D$.
A real sample lying at a shared cutoff obeys either bound.
The non-strict estimates needed in the integration follow from
these strict rational allowances.

The energy argument in W 230–251 uses $v=m/T$ and
$\lambda=\log2$. Concavity of $\log$ gives the first tangent
at $v=\lambda$. Convexity of the exponential gives the second
since $e^v/2=\exp(v-\lambda)\ge 1+v-\lambda$.
Multiplying the resulting bound on $\log m$ by
$\Lambda(m)e^{-2v}$ gives
$$
 a_T(m)^2\le (L+\log\lambda-1/\lambda)a_{T/2}(m)
                                +(2\lambda)^{-1}a_T(m).
$$
At $m=1$ this remains valid with both sides zero.
Both coefficients are positive since $\lambda>.693$ and $L>25$.
Applying B 1951–1959 separately to the two masses cancels the
terms containing $1/\lambda$ after the factor $1.001$ has
been applied to each. The resulting upper estimate
$1.001T(L+\log\lambda)/2$ is at most $.495TL$ for $L\le30$,
using $\log\lambda<-.35$. The latter follows from the exponential
series bound with tail ratio $.35/3$ after the quadratic term.
The finite energy identity and convergence needed to pass to
the integral are in B §7.1. For all larger $L$ we retain the
original $.507TL$ bound.

## TG-WC03. The exact common-offset identity

W 256–323. For squarefree $q$, the exponential at a unit
numerator factors into residue exponentials at the distinct primes
of $q$ by the representation used at B 2071–2077. In the
coefficient of $a_T(m)\mathrm e(m\beta)$ the sign $\mu(q)$
turns each local sum into 1 if $p\nmid m$, and $1-p$ otherwise.
Only $m=p^j$ can have a positive von Mangoldt coefficient.
It follows that the signed product is 1 except for those
prime powers with base $p\mid q$, when it is $1-p$.
Thus the correction to the untwisted wave is exactly $-p$
times that prime's subseries. Taking $\beta$ equal for all
numerators is necessary. At $q=1$ the one unit class is zero
and the sum of corrections is empty.

The restrictions are substantive. For $q=4,m=2$ the signed sum
vanishes, whereas $1-2=-1$. For $q=6,m=6$ the correct signed
product is 2, different from $1-2-3=-4$. The latter argument
has zero coefficient in the wave. Thus neither all denominators
nor all arguments can be used in the simplified correction.
Equation (3.1) is exact first at any common finite argument cutoff.
The tails of B (7.2) then apply to all the terms, since the number
of numerators and the total weights of the prime subseries are
bounded numbers.

For each prime, the unweighted sum over $p^j\le k$ is
$\lfloor\log k/\log p\rfloor\log p\le\log k$. The argument in
B 1772–1781 with constant one bounds its weighted mass by $L+1$.
Adjoining a prime $p$ to a nonempty squarefree product $a$ uses
$a+p\le ap$. The initial singleton has equality. Hence dropping
all the corrections costs at most $q(L+1)$.
For these common offsets $r^2\le1+4\pi^2<6.4^2$. The estimate
at modulus one gives normalized error at most
$.321(.00189)\sqrt{6.4}+.0016<.0032$.
Adding the corrections loses at most
$$
       \left(.0032/25+65536(31)/2^{37}\right)T<.001T/6.4.
$$
This proves the lower bound $.999T/r$ for the modulus of the
sum, uniformly in all the signs and phases.

Cauchy's inequality on the $\varphi(q)$ terms now gives
$$
 \sum_{b\in U_q}|S(b/q+\beta)|^2
          \ge \frac{.999^2T^2}{\varphi(q)(1+4\pi^2T^2\beta^2)} .
$$
Integrating over $[-1/T,1/T]$ adds no further totient factor.
The substitution $u=2\pi T\beta$ gives $T\arctan(2\pi)/\pi$
for the integral of the last fraction without $.999^2/\varphi(q)$.
The elementary lower bound gives
$.999^2(1/2-1/(2\pi^2))>.448>.445$.
The two portions at zero combine by periodicity.

## TG-WC04. Partitions, local coefficients and the integral

Since $2(65536)^2<2^{37}\le T$, the distinct reduced fractions
have circular distance greater than $2/T$. For $L\le30$,
$Q\le918$ and $62(918)(65536)<2^{37}$. Hence a center of
an original major arc other than the prescribed center cannot
meet the new interval, even accounting for both radii.
A major arc at the very same center can end inside an interval.
Intersect the two rational partitions and keep both resulting
pieces. The energy lower estimate applied to their union is
valid because the bound $d_0$ on that entire interval accounts
for both kinds of point.

W 325–397. The denominator of a new interval need not minimize
a lattice length. Directly $X\le6.4q\le6.4(65536)<2.7\sqrt T$,
so the original estimate applies to this denominator and all
its character conductors. For each original row with maximum
$q_1$, the normalized error is at most the listed $E$ by
squaring the bound on $\sqrt{6.4 q_1}$. On the major part the
geometric comparison B 2167–2179 costs at most $2L/T<.0002$,
so $|S-M|$ has normalized bound $\min(.042,E+.0002)$.
Factoring the cube and using $2xy\le x^2+y^2$ gives the
coefficient $4.5$ times this bound on $|S|^2$ and the original
$2.5(.042T/L)^3$ as constant allowance. For the minor part,
$M=0$ and the bound is $E+B_0$.

If $q\le32$ the entire interval lies in its major arc.
For $q\le Q$ the minor principal allowance is $1/(4\pi)<.08$
by exclusion of the major part, while $q>Q$ requires $q>625$.
The product of the first seven primes exceeds $65536$, and
$\varphi(30030)/30030=5760/30030>1/6$.
The bound $6L/q\le\min(6/\sqrt q,180/q)$ for the remaining
principal terms follows from $q>Q$ and $L\le30$.
The fourth row can meet either case and uses $.24$.
The first four rows are the only possible major rows.
All inequalities above are included in the checks at TG-WC08.

W 399–442. In the trial division calculation the square root
is taken of the original $q$. After removing a prime once,
its second divisibility test rejects precisely those candidates
where its exponent is at least two. The remaining divisor
at the end, if larger than one, is prime since no factor
at most $\sqrt q$ remains. The successive exact divisions of $f$
remove the untouched prime factors before introducing the
corresponding $p-1$. The empty product at $q=1$ gives one.
The independent tuple enumeration below gives all eight same
integer sums, with floor division before addition.
In particular the last printed lower bound $1.37$ is supported
by the integer $1371952$ in millionths. The earlier $1.38$
threshold recorded in [TG-W01–04](../windows/checks/windows.md)
cannot follow from that integer.

On the first two ranges every $D-d_0$ is nonnegative. Hence
subtracting the lower bound for the energy at those intervals
gives the required upper bound on the total replacement error.
The sums $\sum(D-d_0)H_0$ are exactly $4.49456$ and $3.77710$,
respectively. Their multipliers $.445/L$ use the upper endpoint
for $L$ to bound the savings below. The constant term on the
major part is charged in full, without reservation, and costs
$2.5(.042)^3(4.2)<.00078$ after division by $T^2$.
There is no double counting across intervals, and no need for
a lower bound separately on a proper subset of an interval.
For the third range the sign test would fail on the last row
of the original table. W correctly makes no subtraction there.

## TG-WC05. Count and arithmetic strength

W 445–532. The stronger signed sum is the one checked in TG-LC10.
Both odd cutoffs are at least 312. For the first ten primes
from 11 through 43 all three negative singleton terms for
$3,5,7$ occur at the divided cutoff. The all-negative comparison
uses B 2089–2122 at each fixed cutoff. The omission of a negative
triple costs at most $1/(4\cdot16\cdot36)$, and all larger primes
start with $j\ge23$ in $2j+1$, giving the stated $1/88$ bound.
Thus the finite coefficient exceeds $1.30$ and the real major
term after extension and trimming exceeds
$(2.60/2.71829^2-.0012)T^2$ by B 2203–2249.
This step keeps the old model everywhere. The new intervals
refine only the error estimate.

At most $\sqrt N/3+4\le.34\sqrt N$ prime bases can contribute
proper prime powers, by the two unit classes modulo 6 and
the exceptions 2 and 3. Each base still contributes at most
$\log N$ total von Mangoldt weight. The finite convolution
bound of B 2256–2270, which already sums over the three choices
of the offending position, therefore costs less than
$.34(.0043)T^2<.0015T^2$.

Subtracting all costs gives the three strict weight estimates
$a=.162,.17,.19$ in units of $T^2$. The arithmetic-geometric
mean inequality first on the primes and then on their positive
logarithms bounds each logarithm product by $\log(N/3)^3$.
For $L\le26.5$, $\log N<27.2$ gives
$.04\log N<1.09<\log3$. For $L\le30$ the same holds for
$.03\log N$. Thus each triple contributes less than
$e^{-2}(b\cdot.694\,l(N))^3$ with $b=.96,.97,1$ in order.
The exact comparisons $a>4(b\cdot.694)^3/2.71828^2$ in
[the output](verify.txt) leave positive margins even after
rounding down. The factor four is from $T^2=N^2/4$.
This gives $R(N)l(N)^3>N^2$ for the ordered count.

B §3 and §7.1 give the needed calculus on named reals using
$\mathsf{WKL}_0$. The initial data for the windows are finite
lists of rational centers and the radius $1/T$.
The original cutoffs $K$ and $Q$ are numerical by B 1973–1979.
Thus the common partition, wrapped arcs and meshes are coded
by numbers, and one uses rational sample points off shared
endpoints. The lower estimate first applies on a separate
common offset mesh. Translation and periodicity identify the
integrals on the union, and finite additivity allows the
subdivision. Damping yields common series tails as in B §7.1.
Finite sums of inequalities in the original uniform names use
$\Pi^0_1$ induction on their prefixes. Every choice of column
for the sample in W Lemma 2.2 proves the same weak bound after
fixing one of three cases for $L$. The branch on $L$ itself
can be made once for the given input. There is no induction
on choices of lists of analytic witnesses. The record search
remains first order, including all its additional restrictions
in the finite case. Each conditional implication therefore
transfers by B Lemma 8.1. No assumption about the soundness of
an external calculation of zeros is needed.

## TG-WC06. Replacing the squarefree enumeration

The alternative [proof module](analytic.tex) replaces W 341–442.
There is no need to compute the squarefree sums in this argument.
Using a lower bound on cumulative sums directly with W's original
bands would be invalid, because those coefficients are not monotone.
For example when going from $.30$ to $.25$ a coefficient difference
in partial summation is negative. I changed both the endpoints and
the local allowances, checking them against the individual estimates
rather than against the earlier upper bounds.

The first four columns use the local errors
$E(q)=.001535\sqrt q+.0016$ and on a major arc the geometric
increment $.0002$. For $626\le q\le16384$ one can use
$\varphi(q)/q\ge480/2310>1/5$. On the minor part with $q>Q$,
$L<\sqrt q$ gives the normalized allowance $E(q)+5/\sqrt q$.
At $\sqrt q=25$ its upper bound is $.239975<.24$.
At 128 it is below $.24$ as well, and convexity covers the interval.
For $q\le Q$ the minor allowance is at most $E(918)+.08$ and
the major one at most $4.5(.042)$. On the remaining columns the
original $180/q$ suffices. The seven allowances increase strictly,
and the largest is $.40$, smaller than either of the values of
$D$ for which reservations are needed.

For clarity, the cumulative estimate is a finite partial sieving
identity. Given $P$, in the sums of the module at lines 52–71
put $U=H_P(x/p)/p$ and $V=H_P(x/p^2)/p^2$ when $p\notin P$.
The new value is
$$
 H_P(x)-U+\frac p{p-1}(U-V)
 =H_P(x)+\frac{H_P(x/p)-H_P(x/p^2)}{p(p-1)} .
$$
Thus stopping the addition of primes after $2,3$ gives a lower
bound. Writing $F(x)=\sum_{1\le m\le x}1/m$, we have
$$
 \left|F(x/p)-F(x/p^2)-\log p\right|\le p^2/x.
$$
Indeed for the harmonic gap on $(a,b]$ the first term is at most
$1/a$ and the rest have the integral upper bound. The integral
from $\lfloor a\rfloor+1$ to $\lfloor b\rfloor+1$ gives the
lower bound even when the sum is empty. The original trapezoid
comparison gives $F(x)\ge\log x+1/2$ for integral $x\ge1$.
The errors from applying the two prime operators are bounded by
$4/(2x)$ and $9/(6x)$, and their mixed term by
$(12+36)/(12x)$, giving $7.5/x$ in total. Only rational
arguments for the finite sums are required. Induction when
adjoining a list of primes is induction on rational inequalities.
The logarithms at the final endpoints involve only $2,3,5$,
since $40000=2^6 5^4$, $625=5^4$, and all the others are powers
of two. No approximation to Euler's constant is required.

Partial summation with $d_8=D$ and $H(0)=0$ now gives only
nonnegative coefficients $d_{i+1}-d_i$ on the cumulative
values. The resulting certified sums are $4.49680$ at
$D=.528$ and $3.79442$ at $D=.47$. Thus the original lower
allowances $4.49$ and $3.77$ still apply. The seven columns
in the module use cumulative values throughout, whereas
W's eight $H_0$ entries refer to separate bands. In particular
the two tables cannot be used interchangeably without also
changing Proposition 3.3.

## TG-WC07. Scope of the stronger search

The formula under the smaller premise in W applies as written.
There is an additional consequence of this proof if desired.
As in [TG-LC09](../cross/count.md), require the extra restriction
$16d^2(T_{\rm rec}+2b_{\rm rec})^2<49N l(N)^2$ on the already
restricted records. Since $\tau\le N/2$ at both scales, the
forbidden zeros of the local argument give
$d|t|\le2.457 l(N)\sqrt{N/2}<1.74l(N)\sqrt N$.
The change of center and doubling of the record radius cost
less than $.01l(N)\sqrt N$ in this inequality, so the violating
zero still gives an accepted record in the restricted range.
The resulting paired input is exactly the one in TG-WC01.
This shows that the same count with coefficient one also holds
under this extra restriction, including below $2^{41}$.
This last observation is supplementary and does not alter W.

## TG-WC08. Evidence and reproduction

I reran all three programs listed at
[TG-W01–04](../windows/checks/windows.md) and compared their
outputs. I also used an [independent exact calculation](verify.py)
with [recorded output](verify.txt). The individual checks have
the following roles.

* The independent enumeration first sieves the primes, then recurses
  over strictly increasing tuples of distinct primes with product
  at most $65536$. Each squarefree integer occurs exactly once by
  unique factorization, including 1 from the empty tuple.
  The totient is updated by multiplication by $p-1$. This gives
  39844 such integers, with exactly the printed millionth-rounded
  bounds on all eight bands. The least product of seven primes is
  already too large, so every branch after the root has at most
  six primes. These calculations independently check the integer
  results of W's generator.
* To test the signs in (3.1), for $q\le105$ I computed
  $\Phi_q$ by polynomial division of $X^q-1$ by its lower
  cyclotomic factors. For the indicated prime powers the signed
  root sum, reduced modulo $\Phi_q$, agrees with the predicted
  integer in 1560 comparisons. The two invalid extensions at
  TG-WC03 were rejected. These samples are diagnostics, and the
  factorization proof in TG-WC03 applies at every allowed input.
* The real constants are tested by exact integer and rational
  comparisons, including the sign of every subtraction, the
  possible square-root endpoint losses, and the final margins.
  The alternative proof has separate tests on its seven bands.
  The smallest tested difference between a cumulative estimate
  and its rounded allowance is $11/19200$, at 128.
* Neither program evaluates the numerical exclusions, and neither
  contributes a soundness assumption. The conventional table
  proof uses closed integer equalities with the complete
  generator specified at W 399–406. The alternative proof uses the
  seven elementary endpoint comparisons in place of that computation.

I used CPython 3.9.6 and Tectonic 0.17.0. From this directory the
following commands reproduce the comparisons and the TeX assembly.

```sh
python3 -I -B ../windows/checks/bands.py | diff -u ../windows/checks/bands.txt -
python3 -I -B ../windows/checks/independent.py | diff -u ../windows/checks/independent.txt -
python3 -I -B ../windows/checks/bounds.py | diff -u ../windows/checks/bounds.txt -
python3 -I -B verify.py | diff -u verify.txt -
python3 -I -B assemble.py > merged.tex
tectonic --only-cached --keep-logs merged.tex
```

Use a cache containing the LaTeX packages of W and the Latin
Modern fonts for the last command. Both W and the combined version
compiled without overfull lines or unresolved references using the
same complete cache. An earlier partial cache lacked
`lmmi9.pfb` for both. PDF metadata can vary between compilations.

| File | SHA-256 |
| --- | --- |
| [Verification](verify.py) | `7a00bb667972e3ab63162d63fc1760bca99fd9aac05d90af0d372bcdb28cf29a` |
| [Output](verify.txt) | `505ab1c5c2e07b4dda16ad3945b80e6e77ad158a4a976a5d2218942aefb2e995` |
| [Proof](analytic.tex) | `bf16938e8acf6c02e2dab984dbd4eadb32c2b0fe593286b92972dcf61547a21d` |
| [Assembly](assemble.py) | `0ec6a102cf00f9a4f4a8c36ade7097cd94f424113c1e7def905a05d49217f802` |
| Generated `merged.tex` | `6182759d9ca9a1dfac0326b281ffdbf82b5385de48c5bde53e054cd8a6119640` |

The [earlier proof](drafts/01-analytic.tex),
`aa2ae376923c73795c25daa95748e40eb21ad897defe6f2b386d7c07a92dbbf1`,
and [earlier assembly](drafts/01-assemble.py),
`04210490f430f4de7a08fd0c53dcbfd7e1ea622647b5d96264b1690f1f1d99fb`,
were originally located under the active names in this directory.
The assembled TeX then had digest
`6e050430af7e902c44953694683d5236e1057458241c8770d0b546c0c273dd21`.
The final edits clarify the positive indices and rational arguments
of the cumulative sums, and identify the upper bound from which
to subtract the reservation. I rechecked these points and both
downstream uses of the unchanged numerical savings. The header,
abstract and count statement of W are supported in both versions,
subject to the displayed arithmetic hypotheses. No outstanding
objection remains within this scope.
