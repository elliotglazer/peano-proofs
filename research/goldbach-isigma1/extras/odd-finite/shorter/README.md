# Reading and arithmetic checks for the 4096-bit alternative

17 December 2026. The [target](PROJECT.md) uses $I\Sigma_1$
and the exact cyclotomic predicate of the fourth article.

## TG-B01. Versions and scope

* The [fourth article](../../../v4/goldbach-isigma1.tex) used here
  is the text with digest
  `2addd64df5085ad439dbe1dadf8b9e05b09f23cb0dcf291d54a047cb7e9f49cc`.
  All article lines in this record refer to those bytes. Appendix A
  at lines 2723–2957 is [the 8192-bit extension](../smaller/appendix.tex)
  of digest `95ed06b3b41f0e512c5144438a9c590603af8eb491f882f519bec90978773482`.
  [TG-S01–10](../smaller/README.md) gives its source comparison,
  preceding inputs and checks.
* [Appendix B](appendix.tex), digest
  `4edfd4988ba915993fc9fc13f2cc8f085ac7e4b24dc77595b51fe4024d4a25bf`,
  uses the same analytic proof up to the explicitly changed
  comparisons. The [first version](drafts/01-appendix.tex) has
  digest `315d6e8f2d6098b9af7349d4a2d9603eb6f86c2190a9d59dbf4c65ddcec1a794`.
  [The next version](drafts/02-appendix.tex) spells out the indices
  of the struck bits, the changing factor $L$ in a small error and
  the triangle inequality in the numerator average.
* The [finite-only variant](higher.tex) has digest
  `776a3e1a02be5f49670a26d85d29bf70a6be29ae244b05dad62c3bbc63ae75ff`.
  It retains the first count in the fourth article with its
  original starting point and coefficient six.
* [The manifest](files.sha256) includes the proof sources, retained
  versions, scripts, recorded outputs and these notes.

The scope is the numerical implication and the finite proof.
The reduction uses all heights at the relevant conductors.
It does not test the proposed proof excluding the numerical
records. The arithmetic checks below supplement the paper proof.

## TG-B02. Two directions of translation

B lines 20–62. Compare the original finite argument at article
186–237. A bit at position $j$ records $2j+1$. Indices start at
zero. The struck progressions remove every odd composite by
its least prime divisor, including squares at equality. The
same indicators suffice for $A$, the product through $347$,
and $M$, the product through $8191$. Indeed
$347^2\le120960<348^2$ and $8191^2\le67108863<8192^2$.

For $k=2,\ldots,3779$, target $2k+2$ and shift $(p-1)/2$,
the second prime in a successful left shift has index
$k-(p-1)/2$. Negative indices cannot contribute. This covers
the first even interval, with four included separately.
For $i=1,\ldots,15$, use instead $k=1,\ldots,3780$ and
target $iW+2k$. Bit $k-1$ in the right shift by $(a+1)/2$
comes from bit $k+(a-1)/2$, recording $2k+a$. This number
is at least three and at most $7560+463=8023$. The other
prime $iW-a$ is odd, above $347$, and below $B=16W$. Its
gcd one with $A$ proves primality. Using the smaller product
is important here. Several candidates at $i=1$ are primes
already included in $M$, so a gcd with $M$ would reject them.

The final $558$ rows have odd candidates larger than $8191$,
bounded by $X=558H+81903$. With $H=120120$, the maximum
difference between offsets is $102$, and $H+102\le B-2$.
The initial translate by three starts at seven. The last
prime found is $67026961$, leaving $81902$ to the endpoint.
These are the two hypotheses needed to propagate interval
coverage in bounded induction.

The first [calculation](checks/cover.py) and [output](checks/cover.out)
record $39$ left shifts, $526$ right shifts, $1321$ gcd tests
against $A$ and $1831$ against $M$. The counts refer to
testing primality against a product. The small offset lists
of lengths $107$ and $22$ are fixed once by trial divisibility
by the prime factors of $W$ and $H$. The 4096 bits describe
the sieve word. The prime products and the left-shifted
integers may be larger. These loops, shifts, quotients and
products are bounded primitive recursive calculations on
numerals. The deductions on indices and on the covered odd
interval are bounded number inductions.

[The second calculation](checks/confirm.py) independently
tries ordinary divisors and then direct prime complements.
It tries every even target on each piece and records the
largest necessary offset index. It checks the end of each odd
interval by successive differences. The [negative controls](checks/confirm.out)
give the following sensitive cases.

* With only 38 left shifts the first interval misses $7426$.
* Deleting the last offset $463$ from the right shifts loses
  $44788$.
* Deleting $103$ from the final offsets loses row $302$.
* The maximum prime gap is $120222$, from $36156121$ to
  $36276343$. Truncating the even interval at the gap itself
  would lose $36276345$.
* Without the initial three one loses seven. Without the last
  row the endpoint exceeds the preceding translate.

## TG-B03. The shorter analytic scale

B lines 64–153. The analytic part of Appendix A supplies coefficient
100 above $2^{27}$ independently of its own finite lemma.
The new range has $2^{25}<T=N/2<2^{26}$ and
$17.32<L=\log T<18.03$. Both power-of-two endpoints for
$N$ are even. The scale inequalities use the decrease of
$u^je^{-u/2}$ above $2j$ and $.6931<\log2<.6932$.
All uses at $T$ have $d\mid q$, $q\le X\le5.06\sqrt T$
and hence $d^2<13N$. The primitive result at article
1458–1475 applies with $1\le d,r\le T$. Auxiliary
masses need only $d=r=1$ at $t\ge T/66>700^2$. This
verifies the hypotheses at every comparison with a scale.

At $u=1.15$ article 1883–1897 gives mean slope at most 15
for the last application. Thus $15(.595)+35/t+
(3.5\log t+23)/\sqrt t<10$. The positive terms in the
64-term mean-square proof have relative error below $.0025$
and the negative ones below $.015$. Inserting these
comparisons in article 2140–2162 gives the $C$ values
using $2\sum_{j=1}^{64}1/(j(j+2))>1.469$. The upper
comparison increases in $L$, so substitute $U$.

For the full and selected character lists use article
1775–1889, 1920–2024 and 2773–2827. In the new range
$q<60000$ still holds. Thus the same finite prime count
bounds the direct cost $7(L+1)$ before normalization.
After multiplication by $L/T$ use
$7(.003)^2(1+1/17.32)<.00007$. Separately, the bound
$1.7(L+1)$ for the mean restoration of prime powers still
applies, by descent at each $p^a\Vert q$. The coefficient
bound gives the correct common multiplier $\eta\sqrt q$
before applying the paired estimate on a conjugation-stable
list. The upper endpoint for the vertical numerator in units
of $\sqrt T$ is $35(1.62)$ by decrease of
$(2\log q+35)/q$, using $(2\log4+35)5.06/4<35(1.62)$
in the second case. The residual cost is below $.00172$
in units of $\eta P$.

For $4\mid q$ the half-list is used at $X\ge9300$.
This forces $r>100$ if $q=4$. The ramified Euler
increases are paid by the logarithmic conductor saving
of article 1970–2005. The unramified progression contributes
at most $2.2(9\log X+45)/X<.032$ here, leaving the new
subtraction $2.138$. On the full list the pole term can
use $15.1$ by direct comparison of the two clearing terms.
The ordinary $32c(L/\sqrt T)X^{-1/4}$ bound still holds.

The rational lattice construction at article 2056–2095
uses the same constants and excludes a vertical vector
already by $5.06\sqrt T<3.142T$. For $q$ odd, if the
approximating center is a major center, the omitted radius
gives principal term below $U/(2\pi K)$. Otherwise
$q\ge156$ gives $1.5U/156^{.9}<.29$. An even denominator
has vanishing principal term. The middle estimate is convex
in $y$ because it is the sum of a positive multiple of
$y^{-1.8}$ and an affine function. Its upper comparisons
are taken at $\sqrt{.2},\sqrt{1.62}$. The last range uses
$2.138-1.625>.51$. The resulting $D$ values are valid on
the full minor region, without any local choice of window
or averaging.

On major arcs $X^2\le155^2+(28\pi\cdot35/16)^2<248^2$
because $q/\varphi(q)\le35/16$ there. At $q=1$ the retained
pole gives $.027/\sqrt X$. Everywhere else needed here
$X\le1.62\sqrt T$ and $q/\varphi(q)\le1155/480<2.41$
for odd $q\le4096$. Thus one may use $.069/\sqrt X$.
The convexity used for $f$ follows by taking the maximum of
zero and $y(2\log y-g)$, adding the reciprocal term and
an affine function. The exact upper test gives
$f(\sqrt{248})<.099917$. The periodic replacement costs
less than $.000002$. With the coefficient $3.6$ in
article 2880–2885 this gives $.36$ on the major region.
The cubic remainder divided by $T^2$ costs at most
$4.75(.10)^3\cdot2K(Q+1)/17.32^3<.0041$.

## TG-B04. Numerator averages and the cubic error

B lines 154–238. The signed Ramanujan sum in article
2256–2270 applies to each squarefree odd denominator at
every common rational offset. It controls the mean over all
unit numerators, without requiring the same error for each
numerator. The local family has three radial parts, labeled
by $j=1,2,4$, cut at $T|\beta|=1/4,1,4$.
Since $q\le4096/j^2$, the outer radius of each retained
part is at most $1024/(qT)$. This gives separation by
$4\cdot1024\cdot4096<T$. Using radius $4/T$ for
all denominators would fail this check. Distinct major
centers are avoided by $2(4+K)Q\cdot4096<T$.
For a given $q,j,\beta$ either the whole list of unit
numerators lies on major arcs or the whole list lies on
minor arcs, accounting for the two translations. This is
essential in applying a comparison to the mean.

In all three parts $X\le1.87s^2<7660<1.62\sqrt T$.
Write $t=L|S|/T$. Subtract $q(L+1)$ in the unnormalized
signed sum, and use the $q=1$ wave error $.0275T/L$.
The triangle inequality gives the positive lower bound
$\operatorname{avg}t\ge a$ in B. Its parenthesis is
positive even at each upper radius. On a major portion
the error estimate at $q=1$ suffices. For $3\le X<7$
and $q\ge3$, only $3,5$ occur and one has
$q/\varphi(q)\le1.5$. For $X\ge7$ the general bound
at $\sqrt7$ works. A useful adverse test is $X=3$.
Using the general pole coefficient $.069$ here would
give $f(\sqrt3)>.04$, too large for the charge $.10$
after multiplication by $3.6$. The special coefficient
$.043$ is needed at this step.

At $s=4,11$, after the small periodic adjustment, the
charge has upper bounds $.099008,.336176$. On $[4,11]$
the bound by $d(s)$ follows by convexity and linearity.
On $[11,64]$ the identity $3.6(.10)=.36$ is exact.
Hence the normalized saving on a major portion is at least
$(D-d(s))\operatorname{avg}t^2\ge(D-d(s))a^2$ by Cauchy.

On a minor portion, $a\le d(s)$ follows by the omitted
radius for $q\le155$ and by $q>155$ otherwise. In the
first case $s^2\ge4K=56$, giving $d(s)>.205$.
The upper bounds on $t+2a$ are below $1.1$ by the stated
comparisons on $[3,156]$ and $[156,7660]$. In the second
interval $44/X$ works for each of the three principal
allowances. Its endpoint tests, including the error, give
$.917121$ and $1.084971$ as upper bounds on the sum.
The polynomial $h(t)=Dt^2-t^3$ satisfies
$$
 h(t)-h(a)-h'(a)(t-a)=(t-a)^2(D-2a-t).
$$
Every right side is nonnegative, and $h'(a)\ge0$ by
$0<a\le d(s)\le.36<D/2$. Summing before taking the mean
now proves (B.1). This avoids the invalid alternative of
claiming $h$ convex on the entire interval $[0,D]$.
Indeed $h''(t)=2D-6t$ changes sign inside it.
The pointwise restriction $t\le D-2a$ cannot simply be
removed from this comparison.

## TG-B05. Credits, tails and powers

B lines 240–293. Restore the factor $(T/L)^3$ and multiply
by $2\varphi(q)$ for the two centers and all numerators.
Using $d\beta=d(T\beta)/T$ gives the normalized saving
$2b_j(D-d(s))/(L\varphi(q))$. The coefficients of
$1/r^2$ are at least $.319,.129,.0374$, the last by
$\arctan z\ge z-z^3/3$ at $z=1/(2\pi)$ and the upper
linear comparison at $1/(8\pi)$. The lower bounds after
losses, rounded down to millionths, are
$.314211,.125396,.034191$.

The cumulative estimate at article 2319–2346 uses only
$x=(y/j)^2$, so it also holds for the new $j=4$ at
$y\ge2j$. The only nonzero slope of $d$ is $.26/7$ on
$[4,11]$. Retain the mass two at $q=1$ throughout
$[4,k_j]$, valid because $j\le4$. Then use $F_j'$ from
$k_j\ge2j$ to 11 and at 64 for the endpoint term.
This gives exactly
$$
 (D-.36)F_j'(64)+\frac{.26}7
        \big(2(k_j-4)+F_j(11)-F_j(k_j)\big).
$$
I evaluated this expression directly. The lower comparisons
in millionths are $(10002161,8271193,6681708)$ and
$(9663162,7980932,6440839)$.

For the singular sum, article 2390–2474 applies with at most
six losses after $3,5,7$ since $2^{27}$ is below the product
of the next seven primes. The first three form a full product
since $155\ge105$. Through 31, the truncated coefficient
through $\lfloor155/p\rfloor$ includes 3 and 5 and therefore
is bounded by $.705$. Beyond 31 use
$1/36^2<.705/28^2$. Thus the six largest allowed losses still
occur at $11,13,17,19,23,29$. The odd sum exceeds $.664$.
In the model extension at 2489–2544 every $\delta_q<.1$
and $\sqrt{\rho_T}>.99$. Retain the exact upper estimate
$(Q+1)/(216K^2)+64(Q+1)/T^2$ for the tail. Its former
rounding $.0018$ would be insufficient at the new $K$.

The weighted prime squares through $N$ cost at most
$1.12\sqrt N$ by Appendix A and the binomial estimate at
2549–2556. The other proper powers cost at most
$(N^{1/3}/2+1)\log N<.46\sqrt N$ using $20^6<2^{26}$.
After Cauchy for the remaining two positions the total cost
is less than $.0095T^2$. Combining the model, cubic,
power and square estimates gives the two exact normalized
scores $21143/7020000$ and $143411/45075000$. Both exceed
$.0029$. Since $100(2.71828)^2(.0029)>4(.7)^3$, the
ordered count follows with the same exponential weight and
$4T^2=N^2$.

## TG-B06. Weak induction and dependencies

In the fourth article §§3–6 all analytical functions needed
for the sums have uniform names and comparison bounds on
tails. Here the conductor-dependent statements are used
only singly, or at the finite accuracies for a prescribed
height. For each numerator comparison the sample and the
list of characters are finite numerical data. After bounding
each individual name there is no need for a choice of
auxiliary zeros, heights or contours indexed by all the
samples. The rational major boundaries, their translations
and the three new radial boundaries can be compared before
forming the sample sums. The new tangent identity uses
polynomial operations on those names. Finite addition of
the weak inequalities uses the same induction on prefixes
as at article 2589–2607. Integration of the cumulative
comparison uses the finite ordering of breakpoints by
squaring and the bounded-interval argument at 2351–2368.
There is no induction on a sequence of newly constructed
functions. Lemma `tg:conservation` at 2610 and the transfer
at 2686–2721 apply with precisely the new integer count
and the earlier threshold. This yields the numerical
implication in $I\Sigma_1$ independently of any argument
for the premise.

## TG-B07. A separate version of the original finite lemma

[The alternate section](higher.tex), lines 1–63, proves
the original finite conclusion through $2^{28}-1$ with
$W,B,H$ and the number of prime bits all doubled relative
to B. It is independent of both new analytic cutoffs. The
same shift proof uses $7560$ low bits in each auxiliary
row and $1899$ primes through $16383$ in $M$. The smaller
product now contains $93$ primes through $491$.
The [separate test](checks/high.py) replays the bit arithmetic
and also tries direct divisors and prime complements.
The [output](checks/high.out) gives $1660$ product gcds to
extend the even interval and $3992$ for the final rows.
The high product is used only on candidates greater than
$16383$. The maximum gap is $240342<241920-2$ and the
final remainder is $87358$.

Omitting the last initial prime loses $7426$ and $12886$.
Omitting offset $593$ from the auxiliary lists loses
$194858$. Omitting offset $103$ from the last lists loses
rows $151$ and $310$. In particular this second calculation
cannot use the earlier bound of $463$ on the auxiliary
offsets without further changes.

## TG-B08. Builds and replays

I inserted Appendix B and one blank line immediately before
`% ---- references ----` in the article of TG-B01.
The resulting digest was
`6eeaf4bdbe6619ba5d577d9b57525fc69656b32342c3c0661f6c478f0e066460`.
Appendix B began at page 36, with Theorem B.1 and equation
(B.1) resolved. Tectonic 0.17.0 built 39 pages without a
missing reference or overfull box. The analogous digest
using the first version of B was
`60a961184f8d49631ff56d35a510b358a4c367e7c5e23d863883c2ed86aad5b5`.

As a second test use the original fourth article, replace
the section beginning `% ---- finite ----` up to
`% ---- analytic_foundations ----` by [higher.tex](higher.tex)
and one blank line, and omit everything between
`% ---- alternative_8192 ----` and `% ---- references ----`.
In the abstract use the counts 8192, 667, 5652. Use 1117
lists in the introductory text and remove the lines beginning
with the reference to Appendix A through the end of its
description. This gives
`7fdf78feaf74282d415ddb12e0e43ea11a522264d45602ca415620c2f4fe2bd1`,
a clean 33-page build with unchanged theorem and
cross-references.

[The first comparison](drafts/01-margins.py) used the
stronger cumulative estimate of [TG-S12](../smaller/twelve.md)
with $1.51,8.7$. [The second](drafts/02-margins.py)
uses just the main article estimate $1.37,8.5$, after
reducing the local maximum from $.37$ to $.36$.
At the plateau the equality $3.6(.10)=.36$ is essential.
A strict comparison of these two rounded values would fail.
[The active comparisons](checks/margins.py) add explicit tests
of the printed intermediate endpoints, including $.09992$
and the radial integrals. They produce the same [output](checks/margins.out)
as the second version. The logarithm and root bracketing
routines are those of [TG-S08](../smaller/README.md).
The tests use exact fractions. The numerical calculations
are reproducible on CPython 3.9.6 from this directory.

```sh
LC_ALL=C shasum -a 256 -c files.sha256
python3 -I -B checks/cover.py   | cmp - checks/cover.out
python3 -I -B checks/confirm.py | cmp - checks/confirm.out
python3 -I -B checks/margins.py | cmp - checks/margins.out
python3 -I -B checks/high.py    | cmp - checks/high.out
cmp drafts/02-appendix.tex appendix.tex
cmp drafts/01-higher.tex higher.tex
```

All cited proof sources and the test calculations were
rechecked at the versions given in this record. I found no
remaining discrepancy affecting the two statements.
This judgment concerns the displayed conditional results and
their finite components.
