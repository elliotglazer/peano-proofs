# Reduction to a sieve of 8192 bits

17 December 2026. [Statement](PROJECT.md), [paper](smaller.tex),
[PDF](smaller.pdf), [appendix](appendix.tex) and
[optional refinement](twelve.md).

## TG-S01. Scope and sources

The target in [PROJECT.md](PROJECT.md) is the one stated in
[the paper](smaller.tex), Theorem 1.1 and Lemma 6.1.
The conditional argument uses the numerical exclusion at all heights.
The unconditional calculation covers the odd integers below the
analytic threshold. The 8192 bits refer to the sieve word. The
products used for the gcd tests and the shifted words can be larger.

| Input or component | SHA-256 |
| --- | --- |
| [Six-page proof S](smaller.tex) | `679976611a83e9f72e38e3664573a8d8f08df4222f59a3189ec2734458febc06` |
| [Rendering](smaller.pdf) | `870327d687ed62c6a6b5e327425c65e977b79479b100d22b695eba093f18c94a` |
| [Appendix A](appendix.tex) | `95ed06b3b41f0e512c5144438a9c590603af8eb491f882f519bec90978773482` |
| [Odd frequencies O](../../odd/short.tex) | `3c433097b1aa675f155b1621e6b577f75de69959adf524ce77251fa9cb39d4cf` |
| [Earlier reading](../odd-read.md) | `b25534ad5ca1f95e625ce7069bc1b05103013205a1bf79302164dcaf19012927` |
| [Even companion D](../../lower/lower.tex) | `4a83f84dcc924fe304c0fc9f317520aee0a8a3d051b8f1f5915af85182192f62` |
| [Earlier reading](../next/lower-read.md) | `7e10154300a0dbff05f4d696b53ff81993b235e7b903f7fc0c0198aa9c652f98` |
| [Earlier finite lemma](../next/finite28.tex) | `b1fa4a3a3c1339d2ae7d3e6d3ee785e15f9a04ed8c809455e7656c444f294a23` |
| [Separate 12N argument E](../../twelve/twelve.md) | `edcff242aa4cb79cbfe960419c2826caa504fcccbad8a1044b41e6fb267827d7` |

O §§1–5 supplies the coefficient identities, the primitive
error bound for conjugate characters, the expansion on units,
the paired arcs, the energy and harmonic arguments, the singular
sum and periodic tail, the binomial estimate and the arithmetic
transfer. The proof depends on the second article and the
critical-line gamma estimate identified in the earlier reading
TG-OFC05–06. D §§1–3 supplies the conductor saving and active
character comparison, the even companion, the mass to retain
from $q=1$, and the count already available above the shorter
range. TG-NF05–09 gives the mathematical checks of those uses.
The fixed principal estimate in D, the cutoff $Q=215$ and the
dimension of its finite calculation all need changes at the
smaller scale. These are detailed below. Above $2^{28}$
D gives coefficient six, which implies the weaker count with
100. Both powers of two at the adjoining endpoints are even.

The A version uses only internal references to the fourth
article. It does not require E. E is needed in [TG-S11](twelve.md)
to change the conductor range. The relevant prime count and
the meaning of all arithmetic predicates are the same in these
comparisons.

## TG-S02. Scale and primitive estimates

S lines 54–118. The first new range is $2^{27}<N<2^{28}$.
Here $T=N/2$, $L=\log T$, $A=L^4/\sqrt T$ and the wave $S$
has only odd indices. Since $26\log 2>18.02$ and
$27\log 2<18.72$, the elementary monotonicity bounds give
$\sqrt T>8192$, $L/\sqrt T<.00221$, $L^2/\sqrt T<.0397$.
In particular, $X=qr\le5.06\sqrt T$ implies $1\le d,r\le T$
and $d^2\le X^2<13N$ for each $d\mid q$. These are precisely
the size requirements for the principal-scale use of the paired
estimate from the proof of O (2.1). Only $d=r=1$ occurs at
$t=T/(j+2)$, $1\le j\le64$, and $t\ge T/66>1000^2$.
At $1000^2$ already
$15(.595)+35/t+(3.5\log t+23)/\sqrt t<10$, and both remaining
terms decrease. This verifies the full-wave mass bound before
passing to the odd sum by positivity in the square estimate.

## TG-S03. Restoring the primitive sums

S lines 120–203. The estimate for a wave at $b/q+\beta$ uses
either the entire list of characters on the units or those
taking value $-1$ at $h=1+q/2$ when $4\mid q$. Their fractions
are $\eta=1,1/2$, respectively. Multiplication by $h$ negates
the additive character at each unit in the second case. The
retained list is closed under conjugation, as required for the
primitive error bound. The coefficient estimate from finite
orthogonality gives, for the errors $e_\psi$ in the retained
slots,
$$
 \sum_\psi |c_\psi|\,|e_\psi|
   \le \eta\sqrt q\ \operatorname{avg}_\psi |e_\psi|.
$$
The average is the ordinary unweighted mean on the retained
list. One must first use this common bound, since the individual
moduli of the Fourier coefficients need not be equal.

As $q\le X\le5.06\sqrt T<60000$, at most six distinct primes
and at most five odd primes divide it. The direct deletion of
nonunits, together with the change from the odd to the full
sum, costs at most $7(L+1)$ before normalization. Its normalized
cost $7L(L+1)/T$ is less than $.00004$. This cost is separate
from restoring one primitive series per character. Powers
of $p$ for $p^a\Vert q$, $a\ge1$, occur in a primitive
series only when $p\nmid d$, equivalently only when the
character descends to $q/p^a$. The equivalence follows from
separate minimization of the conductor at each prime in the
unit group decomposition. Such characters occupy
$1/\varphi(p^a)$ of the full list. On the selected half, an
odd $p$ gives the same proportion since $h$ reduces to the
corresponding involution modulo $q/p^a$, while no selected
character descends past 2. The $2$-fraction on the full list
is at most $1/2$ whenever even slots are used, since the
modulus is then divisible by four. Thus the sum of all the
eligible proportions is at most
$1/2+1/2+1/4+1/6+1/10+1/12<1.7$.
Allowing simultaneous restorations is valid by the triangle
inequality in each separate slot, then summation over the list.
Each eligible prime costs at most $L+1$ by the one-prime
summation by parts of O Lemma 2.1.

With $P=L^2\sqrt{X/T}$, the primitive terms besides the slope,
including restoration and with normalized coefficient divided by
$\eta P$, cost at most
$$
 \frac{1.7(L+1)+3.5L+23}{L\sqrt{Tr}}
       +\frac{(2\log q+35)r}{LT}.
$$
For the vertical integral keep $r=X/q$. On $X\le1.62\sqrt T$
the numerator $(2\log q+35)r$ is at most $35(1.62)\sqrt T$.
For $4\mid q$ on the larger range use $(2\log4+35)(5.06)/4$
in place of $35(1.62)$, which only lowers this bound. It follows
that the display is less than $.0012$. Omitting the division
by $q$ in this step would not justify that constant.

The slope comparison uses the recurrence for $\psi_0$
before the trapezoidal bound, giving
$\psi_0(u)\le\log(u+1)-1/(2(u+1))-1/u$.
In the balanced list the mean gamma term is
$\psi_0(u)-\log2$ by the interlaced reciprocal sums in O.
Subtracting $\log(2\pi r)$ from the new digamma bound gives
a value below $-2.17$ at $u=1.15$ and derivative
$-(u^2+2)/(4u^2(u-.5)(u+1)^2)$. At $r\ge100$ the individual
comparison suffices by $(u+1)/r\le.665$. This includes the
selected list at $q=4$, which has only odd characters.
For the full list keep $g=1$ at $q=1,r<100$.

The Euler increase on the full list is nonpositive. On the
selected half it can be positive. For odd $p^a\Vert q$
the conductor saving at the descending slots still absorbs
all terms for that prime, as shown in TG-NF06. The restoration
cost just estimated is an independent error in the wave.
The exceptional unramified progression contributes at most
$2.2(9\log X+45)/X<.025$ from $13200$ onward, leaving the
subtraction $2.145$. Only $X>1.62\sqrt T>13200$ needs that
bound in the lattice application. Finally the full-list pole
allowance is at most $32(.595)(.00221)X^{-1/4}<.0421X^{-1/4}$.
The exact pole term remains available for the local estimates.

## TG-S04. Global and local inequalities

S lines 205–391. The shortest-vector comparison of D §2 is
purely rational before the estimates on lengths. Its two outputs
remain valid since $5.06\sqrt T<3.142T$. In either case a minor
sample with odd approximating denominator $q\le Q=191$ is
outside the arc at the corresponding unshifted center. Hence
its principal term is at most $U/(2\pi K)$, $K=19$.
For $q>Q$ the bound $1.5U/192^{.9}$ suffices.
Even denominators here are multiples of four, with no
principal term. In the middle range
$.2\le X/\sqrt T\le1.62$ the term $.0421X^{-1/4}+.00004$
is below $.007$. We may use $g=2.17$ since $X>1600$.
The logarithm subtractions $1.68$ and $.52$ in the two
larger ranges follow from the upper comparisons
$\log1.62<.49$ and $\log5.06<1.625$. I checked every
printed minor endpoint after bounding the resulting convex
middle expression at its two extremes. For the square sum the
upper scale $T/2$ gives $10/\sqrt{T/2}<.0018$, and the
smallest negative scale $T/66$ gives $10/\sqrt{T/66}<.01$.
Thus the 64 negative terms from O supply the energy constants
in S (3.1). The inequality applies first to the full series,
then to partial sums or the odd square sum by positivity.

For the major estimate one needs $X^2\le191^2+(38\pi\cdot35/16)^2$
using the sum of squares. At $q=1$, $r<100$ the two tests use
the original $g=1$ and the retained pole. On the remaining
local and major estimates use $q/\varphi(q)<2.41$ for odd
$q\le4100$ and the convex bound $f$ of S §3 on $\sqrt X$.
Its endpoint tests at $\sqrt3,18$ give the uniform major
bound after adding less than $.000001$ for periodic
replacement. For the cubic inequality use
$3ab^2\le .6a^2b+3.75b^3$ with $b=|S-M|$.
The effective coefficient of $a^2b$ is then $3.6$, and of $b^3$
it is $4.75$. This explains both the increased cubic allowance
$.0044$ and the small-interval comparisons with $d(s)$.

The extra intervals use $s=j\sqrt q\le64$, $j=1,2$.
The criterion $4\cdot64^4=2^{26}<T$ uses the oddness
of $N$, which excludes the left endpoint. The separation
from any major interval at a different center uses
$2(1+K)Q\cdot64^2<T$. Both parts satisfy $X\le8192$
and $q<4100$. The signed sum over unit numerators at a fixed
offset differs from the modulus-one sum by at most
$q(L+1)$ by O Lemma 4.1. Thus the retained fraction of
$T/r$ is at least $1-r(.025/18+4100\cdot20/2^{26})>0$.
The inner and outer integral constants $.315,.124$ follow
after squaring and applying the Cauchy estimate with the
two arctangent differences. The paired translated intervals
have identical energy by the odd-frequency sign.

I verified all cases for the local charge in S §4.
At $q=1$ both pieces are major. Otherwise
$E\le\max(.03,f(\sqrt{m_j}\,s))$ with $m_1=2,m_2=1.6$.
The constant term controls the small end of the convexity
interval. Test the larger common comparison through $12.25$
on a major arc and then use the global major bound.
For a minor piece with $q\le191$, the omitted radius forces
$s^2\ge4K$, hence $s>8.7$. Through $X=324$ the sum of
principal and error allowances is below $.247<d(8.7)$.
After this use $f(\sqrt X)+46/X$ at $324,1223$,
with $s>12$. At $q>191$, $s\ge j\sqrt{192}>13.7j$,
and the $46/s^2,98/s^2$ allowances follow from
$U(2.41)$ and $4U(2.41)/1.86$. The six printed endpoints
bound the convex sums on each piece. At $j=2$ using the
sharper $m_2=1.6$ is important at $s=27$.

## TG-S05. Integrated savings, count and transfer

S lines 378–459. The upper energy constant $C$ and minor
constant $D$ give the cost $DC$. The reduction from the
extra intervals has nonnegative weights since $d(64)=.84<D$.
The integral estimate for the retained mass is O (4.1).
Use also the mass 2 of $q=1$ on $[j,2j]$ as in D.
The slope of the last charge piece is $.48/37$.
The resulting exact expression to bound below is
$$
 (D-.84)F_j'(64)+.02(2j+F_j(14)-F_j(2j))
                      +(.48/37)(F_j(64)-F_j(27)).
$$
The four lower comparisons rounded down to millionths are
$8.417064,6.902603,8.165236,6.686980$ in table order.

The model sum uses the first three negative prime factors
in full since $191\ge105$. There are at most six further
negative factors. Through 37 the coefficient of a loss is at
most $.705$ since $\lfloor191/37\rfloor=5$. The same
justification would fail at $41$. Instead all later losses
are bounded by $1/40^2<.705/28^2$, hence below the sixth
allowance. The odd sum therefore exceeds $.664$.
With paired translated arcs the two signs cancel under
translation. The periodic tail argument of O applies with
$K=19,Q=191$ since $e^{-1/(2T)}>.99$ and all radii are below
$.1$. Its cost is at most $(Q+1)/(216K^2)+64(Q+1)/T^2$,
leaving more than $.3569$ in units of $T^2$.

The weighted square contribution uses primes through
$\sqrt N$ and the split at $\sqrt N/2$. The binomial bound
in O gives $\vartheta(x)\le x\log4$. Each square above
that split has weight factor at most $e^{-1/2}<.607$.
Thus $1.607(\log 2)\sqrt N$ bounds the weighted square
mass. Higher powers need only the bound $\log N$ per
odd base through $N^{1/3}$. Their mass divided by $\sqrt N$
is below $.43$, using $27(\log 2)(1/44+1/11000)<.43$ and
decrease in $N$. The sum of both allowances is below
$1.55\sqrt N$, so fixing each of the three positions
and using the partial square bound gives less than $.007T^2$.

The two exact lower scores from the stated rounded constants
are $11777/5687500$ and $4931/2250000$. Both exceed $.002$.
An ordered triple contributes at most $e^{-2}(\log N)^3$
before normalization. The coefficient 100 follows from
$100(2.71828)^2(.002)>4(.7)^3$. No estimate on the number
of triples below $2^{27}$ is needed beyond positivity.

The comparison at a fixed character is on names with
uniform absolute tails. The conductor counts, shifts and
lattice tests are finite arithmetic. All primitive inputs
are used at rational parameters or at individual finite
accuracies. The sums of weak inequalities use prefix
induction as in O and the fourth article, without choosing
a family of heights. The cumulative harmonic estimate is
integrated on the separate open subintervals cut by
$j\sqrt q$, ordered by squaring. Thus every new comparison
is available in the same proof over $\mathsf{WKL}_0$.
The statement has the same first-order form as the earlier
count, with a different constant and starting point. The
transfer used at the end of O and in the fourth article,
§8, applies to it.

## TG-S06. Finite proof and adversarial tests

S lines 461–516. This is the [preceding calculation](../next/README.md)
with new integer inputs. Set $B=16384$, $h=16170=2\cdot3\cdot5\cdot7^2\cdot11$
and $X=134217727$. The odd prime table is indexed by
$2j+1$ for $0\le j\le8191$. Clearing odd multiples beginning
at $d^2$ removes all odd composites by the least-divisor
argument. The zeroth bit is cleared initially. There are
$1899$ set bits. The target word $2^{8192}-4$ has precisely
the positions $2,\dots,8191$. Their even targets are
$2k+2$, so a shift by the index $j$ of an odd prime gives a
representation exactly when the other index $k-j$ is also set.
The first 39 shifts, through 173, suffice. Adding four gives
the full even interval. These arithmetic operations can be
bounded using words of length $16384$ for shifts.

For the row calculation let $M$ be the product of the odd
primes through $11585=\lfloor\sqrt X\rfloor$. The 1392 factors
all occur in that same prime table. Each candidate $ih+a$ for
$1\le i\le8300$, $1\le a\le127$ and $(a,h)=1$ is odd and
greater than $11585$. It is at most $X=8300h+6727$.
Hence the gcd test detects primality exactly. It succeeds
in every row after a total of $29914$ trials, with at most
27 offsets per row. The elementary product bound
$M<2^{14\cdot1392}$ suffices to evaluate these gcds.
Prepending three begins the odd coverage at seven.
Each gap is at most $h+126<B-2$ and the final remainder
is inside $[4,B]$, giving all the required odds.
The closed finite checks are evaluations of bounded loops,
with the interval assertion following by bounded induction
on rows.

I checked [the first calculation](checks/cover.py) using
[trial division and direct prime complements](checks/confirm.py).
The second program never uses the shifted bit word or the
small-prime product. Its adverse cases are the following.

* Stopping after 38 shifts misses $7426$ and $12886$.
* Offsets at most 126 miss row 4819.
* The first candidate in row 48 is $776161=881^2$. A strict
  test $p^2<n$ would lose the only prime divisor of that square.
  Its first successful offset is 13.
* The largest actual gap is $16280$, from $77907077$ to
  $77923357$. An interval ending at $16280$ would miss
  $77923359$. The first and last primes after three are
  $16183,134211001$. Removing the initial prime three or the
  final row loses an endpoint.

The [initial search](drafts/01-cover.py) allowed offsets
through 213, the largest range covered by the gap bound.
It found the largest used offset 127. I reran the final
calculation with that cutoff and checked the first failure
below it. Both operations give the same selected primes.

## TG-S07. Fourth article and appendix

I tested the [appendix](appendix.tex) by inserting its full text
and one blank line before `% ---- references ----` in the
[first fourth-article text](../../../v4/drafts/first/goldbach-isigma1.tex)
of digest `a2cacd01a232436e5d860094fe80ad3950c9ff75647601f3cdb66494a65f6c86`.
This gives `41ef678e6f58499223c6be14048bdcb92ea3b3682d1e68929d4d2d1bcb918d52`.
Tectonic 0.17.0 built a 36-page article with the appendix on
pages 33–35. The [fourth article with the appendix](../../../v4/goldbach-isigma1.tex)
read here has digest
`2addd64df5085ad439dbe1dadf8b9e05b09f23cb0dcf291d54a047cb7e9f49cc`.
The exact changes from the test assembly were the introduction
to the appendix at 175–177, deletion of a repeated definition of
$u$ at 1777 and clarification of which integration intervals are
rational at 2593. These keep the internal references and
hypotheses used below intact.

| A lines | Fourth article lines | Application in the fourth article |
| --- | --- | --- |
| 1–19 | 2723–2741 | Use the same predicate, count and implication as at 105–154. The coefficient 100 gives the additional bound from $2^{27}$. The coefficient six at $2^{28}$ or above is unchanged. |
| 20–35 | 2742–2757 | Substitute the smaller word and progression in `tg:finite` at 186–238. |
| 36–50 | 2758–2772 | Keep `cf:large` at 1616–1623 above the new rows. Use the rational scales at 1625–1667, `gr:end` at 1458–1475 and `mass` at 1891–1897 with the new lower bounds. |
| 51–105 | 2773–2827 | Use the proof of `cf:average` at 1775–1889. Replace `plain` and `even` in `wave` at 1905–2024 by the sharper restoration and slope estimates in TG-S03. |
| 106–163 | 2828–2885 | Replace `cf:rows` at 1627, the estimates of `bounds` at 2048–2207 and the cubic coefficients at 2209–2223. Keep the lattice construction and shared energy argument. |
| 164–204 | 2886–2926 | Apply the shorter interval table of TG-S04 in `local` at 2241–2317. Use `cum` at 2321 with the modified final slope in `smooth` at 2348. |
| 205–235 | 2927–2957 | Use `cf:singular` at 2378–2474 with $Q=191$, `cf:model` at 2489–2544 and `cf:survival` at 2572 with TG-S05. Use `tg:conservation` at 2610 and the same return to arithmetic at 2686–2721. |

The large-input theorem `cf:large` is independent of the
calculation in `tg:finite`. The count above $2^{27}$ and the
finite proof through $2^{27}-1$ therefore give the implication
for all odd inputs, without using the larger finite test.
The prefix induction in the fourth article handles the same
finite rational comparisons as in S. The integration in the
harmonic argument uses the finitely many real breakpoints
specified in TG-S05.

## TG-S08. Correction in the numerical checks

An independent reading found an overestimate in the
[first diagnostic](drafts/01-margins.py). Its
[output](drafts/01-margins.out) is retained to identify the
failure. The script combined the logarithms in the expression
for the retained mass, giving $2D\log(64/j)$ at the upper
endpoint. In O and D the last affine segment extended to a
line through zero. Here its intercept is
$.84-.48\cdot64/37>0$. The coefficient of $\log(64/j)$ in
the combined terms is $2(D-.84+.48\cdot64/37)$. Dropping
that intercept inflated both retained terms in each row.

I replaced the shortcut by the unexpanded expression of
TG-S05 in [the current check](checks/margins.py). It gives
the four corrected lower comparisons stated there, so
$8.41,6.90,8.16,6.68$ still hold. The formulas and roundings
in S and A were already those of the direct calculation.
I rechecked the deductions through the two scores, the
ordered count and the cutoff, and repeated the check with
the separate conductor substitution below. The wrong script
is excluded from the active calculation.

The rational checks bracket positive logarithms on a
$10^{-7}$ grid by comparing exponentials with their degree
48 sums and a geometric majorant on the remaining positive
tail. The ratio after term 49 is at most $x/50$. Square-root
brackets use integer squaring. The decimal rational
comparisons and the tests for the exponent $.9$ reduce to
integers. These calculations replay inequalities used in
the paper. They supply no additional number-theoretic premise.

## TG-S09. Version record and replay

[The manifest](files.sha256) includes the source versions,
all four scripts and the expected outputs. The files in
`drafts` preserve the successive versions.

* [S1](drafts/01-smaller.tex), [S2](drafts/02-smaller.tex)
  and [S3](drafts/03-smaller.tex) track the rendering changes,
  the statement of scope and the explicit common coefficient
  bound before averaging, the principal term wording and the
  range through $N$ in the power estimate. S3 equals S.
* [A1](drafts/01-appendix.tex) and [A2](drafts/02-appendix.tex)
  record the internal form. A2 makes the universal implication,
  the lower bound $s>13.7j$ when $q>Q$, and the odd-base
  restriction in the power estimate explicit. A2 equals A.
* [The two independent finite tests](checks/confirm.out)
  check the endpoints and negative controls of TG-S06.
  [The main comparisons](checks/margins.out) and
  [the substitution](checks/twelve.out) use the corrected
  calculation. The latter script also checks the digest
  of the former before using its comparison routines.

The following commands were tested with CPython 3.9.6, using
only the standard library, and with the indicated fourth
article. Run them from this directory.

```sh
LC_ALL=C shasum -a 256 -c files.sha256
python3 -I -B checks/cover.py   | cmp - checks/cover.out
python3 -I -B checks/confirm.py | cmp - checks/confirm.out
python3 -I -B checks/margins.py | cmp - checks/margins.out
python3 -I -B checks/twelve.py  | cmp - checks/twelve.out
cmp drafts/03-smaller.tex smaller.tex
cmp drafts/02-appendix.tex appendix.tex
sed -n '2723,2957p' ../../../v4/goldbach-isigma1.tex | cmp - appendix.tex
```

## TG-S10. Cross-check and remaining scope

[TG-S11–13](twelve.md) gives the conditional result with
$12N$ and the revised lattice and harmonic bounds. It uses
E as specified there. [TG-RF09–10](../../four-review/supplement.md)
contains an independent reading, including a separate
numerical treatment of the integral and both conductor
ranges. I checked the resolution of the lost intercept
against the paper formula and both sets of margins.
No issue remains in the estimates or finite deductions
reviewed here. A proof of the premise excluding the
numerical witnesses and a machine formalization are
outside this review.
