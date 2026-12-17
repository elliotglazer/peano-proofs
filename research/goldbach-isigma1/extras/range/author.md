# Lower transition and paired Gamma factors

Author verification supplement, 17 December 2026. This checks the
[second assembled paper](../../v2/goldbach-isigma1.tex) at TeX
SHA-256 `78f534bbadb3bb3aea710efd33730e977102c9d954cd3280e7d5e6fd2d5db25d`
and PDF SHA-256 `726da057c004a61746b5cf3016a561c03b7564882c105296dce33a169a17280d`.
The [component map](../../v2/components.json) has SHA-256
`a08a47761817a29422ff37e27ed2f8ae26eb8f5043f9c4b68d275872570b831f`.
I reproduced the TeX file and map byte for byte by the assembly
script and checked the changes in §§5–6, §7, the finite interface
and the first-order conclusions. Line references below are to the
assembled second paper.

The [earlier ledger](../../cloud/checks/author.md) and
[primitive checks](../../cloud/checks/primitive-review.md)
retain the earlier versions and unaffected reasoning. In particular
the [reference project and digest list](../../cloud/checks/palomar.tsv)
supply source provenance. The use of a finite Poisson sum, two
damping scales, major arcs and an energy estimate is adapted from
that reference. The paper supplies its own proofs. The only use of
the proposed proof of the numerical extended Riemann hypothesis is
the explicitly qualified corollary at lines 139–150. This review
does not verify that proposed proof. Neither the planning ratios in
[the working note](bottleneck.md) nor finite test examples enter the
analytic estimates as assumptions.

## TG-X01. Gamma factors

[Working proof](gamma.md), [paper module](gamma.tex), lines 1368–1463.
The identity at line 604 gives a factor
$\sqrt{\pi/\cosh(\pi t)}$ at either ordinate sign. Both powers use
the same $z$, so taking the mean of the two moduli gives
$r^{-1/2}\cosh(t\arg z)$. Division by $\sqrt r P_R(t)$ gives
exactly the $H$ at lines 1383–1386 with $\lambda=.65$.
All real calculus is supplied at lines 347–431. In particular
$\tanh v$ is defined by the ratio of hyperbolic sine and cosine
and its derivative is $1-\tanh^2 v$. These are elementary
combinations of exponentials, with positive denominators.

For $x=|t|/r\le1/3$ the addition formula for $\cosh$ applies at
$2v+2ax=\pi|t|$. In bounding $\tanh v$ from below it is the
smaller argument $sx$ that is at most $.2$. The squared comparison
on this range follows at $1/3$ by monotonicity, including at zero.
For $x\ge1/3$ the controlling comparison at $5/4$ uses both angle
ranges. If $y=\pi/2-\theta\ge1$, the cosine inequalities give
$\pi\cos\theta(1-\cos\theta)\ge5\theta^2/4$, exactly what is
needed to absorb the $\log\cosh$ term. If $0<y\le1$, multiply
the desired sum inequality by $\exp((5/4)(b-1))$. The resulting
lower bound is the decreasing expression at lines 1431–1438 with
value above one at $y=1$. Logarithmic convexity toward zero and
monotonicity after multiplication by $e^x$ past $5/4$ now give
the two envelopes. I checked the endpoint inequalities using
positive Taylor terms through degree six. No extremum at an
unselected irrational angle is needed.

A test in [the working note](bottleneck.md) shows that replacing
the two terms by an arbitrary single term would fail. This
distinction is used at lines 1563–1580 and 1874–1877.

## TG-X02. The two radius ranges and the paired contour

Input [primitive 04](../local/drafts/04-primitive-v2.tex),
SHA-256 `6bf3e84985119e5400f758dfd36af998babbf6adb4bdd0b97e8cbadc3f683a88`,
inserted at lines 261–1366 and 1465–1622. The record, function
and character table through line 1141 and the disk estimate
at 1151–1215 have the same proofs as in the first paper.
Exclusion at $d$ gives real part $1/2$ for all zeros of
$F_\chi$ there, for the given primitive character. It also covers
$\bar\chi$ with its unchanged conductor. In this step the other
factors of the cyclotomic product require only continuation. No
hypothesis at a larger index enters the primitive estimate.

At lines 1217–1251 the first inequality for the Poisson sum
holds for all $R>1/2$. Indeed $u=1/2+R>1$, the completed
functions at $u$ and $1-u$ are nonzero, the difference of the two
logarithmic derivatives is twice the real part at $u$ by the
functional equation, and
$$
            (R-it)^{-1}-(-R-it)^{-1}=P_R(t).
$$
The disk calculation bounds the difference error by
$5400dR/\sqrt D$ for arbitrary sufficiently large integer $D$.
One fixes the requested error and a finite sublist first.
The other zeros in that disk contribute nonnegative terms and may
be discarded. The empty sublist proves nonnegativity. The
individual slope bound at lines 1253–1281 really does require
$R\ge1$. For the bound at zero in lines 1283–1298 the only
radius used there is $R=1$.

At lines 1301–1352 and 1487–1558 the two signs of every ordinate
are avoided at the chosen height. The disk centered at 2 and the
rectangle are invariant under conjugation. Thus the conjugate
list is legitimate for the same rectangle, without requiring
symmetry of the ordinates for one complex character. The constants
for the common tails, gamma-ray rotation and horizontal errors
are as checked in TG-CR08. They require $r\ge1$ and the chosen
height, independently of the earlier lower limit on $\log\tau$.
The unrounded left-line cost is
$(2\log d+35)r\sqrt{r/\tau}$, since the integral of
$\exp(-|t|/r)$ is $2r$. By lines 1560–1601 the residue at
one is exactly the pole term subtracted in `gr:end`. At zero the
regular part of $L'/L$ is bounded by $2.5\log d+20$ and
the possible double pole contributes the additional
$-m_0(\log\tau-\log z-\gamma)$. Here $1\le d,r\le\tau$
follows from the new range. The cost is at most $3.5L+23$.
The nontrivial zeros match with multiplicities, and TG-X01
then gives $.62\sqrt{\tau r}$ times the positive-kernel sum.
A fixed zero at ordinate zero and a real character still have
their original weights in this average. The resulting bound can
be enlarged to $.64$ by the empty-sublist comparison above.

At lines 1603–1622 arbitrary accuracy suffices to deduce the
closed inequality from the two finite contour calculations.
When varying the character, the contour need not be provided as
part of a joint table. The logarithmic derivatives at $u\ge1.15$
can be evaluated on the Euler side with a common absolutely
convergent tail bounded by $\sum 20n^{-1.10}$. This is an
important feature of the new inequality, whose right side now
retains the character.

## TG-X03. From character pairs to additive frequencies

Lines 1625–1897. The partial-series estimates and rational sampling
of TG-C01 apply with $T=N/2$ and frequency $N$. In particular
the integral extracting triples still stabilizes at cutoff $N$.
For the finite group of units, the Gauss sum giving
$\varphi(q)c_\psi$ has constant modulus on the unit frequencies.
All frequencies have total squared modulus $q\varphi(q)$.
This gives the individual coefficient bound even for imprimitive
characters and even for $q=1$. The principal coefficient is exactly
$\mu(q)/\varphi(q)$ by inclusion-exclusion.

The subtle sign in the average at lines 1817–1860 concerns
primitive characters inducing the **whole** character group of
the modulus. For $q=p^a m$, $p\nmid m$, the characters on the
product group restrict independently. On the $p$-component the
least exponent through which the character factors is zero exactly
for the trivial restriction. Every other slot contributes zero on
$p^j$. In the surviving slots, evaluating at $p^j$ on the
primitive conductor agrees with evaluating at $p^j$ on $m$.
All characters of the latter group occur once, including the
one character when $m=1$. Thus the sum is nonnegative and the
sum of the logarithmic derivatives of the Dirichlet functions
has nonpositive real part. The minus sign comes from $-L'/L$.
The bound on the gamma term uses $(u+1)/2\le1.075r$ and
$1.075e<\pi$. The two pole-clearing factors occur once and
their total contribution times $r$ is at most
$2.6/(.65^2-.25)<16$. This proves the exact additive constant
in `cf:average`.

The common upper bound for the absolute coefficients is used
*before* averaging, so the sign calculation sees no unequal
weights. Conjugation permutes the full list and preserves the
minimal conductor by constancy on reduction fibers. Therefore
the sums of the single absolute errors and their pair averages
are identical. The nonunit losses cost at most $(1+\sqrt q)D$
by finite partial summation. From $q^3\le16\varphi(q)^4$ one
has $\sqrt X/(r\varphi(q))\le2X^{-1/4}\le2$. Hence the
pole-clearing contribution is at most $20.48\sqrt t$.
The other two allowances are valid for all $\ell=\log t\ge24$.
Summing the closed inequalities uses induction on prefixes of
uniform named sums, as in TG-C01 and TG-X02.

## TG-X04. Choice of scale, lattice and pointwise bounds

Lines 1899–2058. The two actual scales are $T=N/2$ and $T/2=N/4$,
both rational, with logarithms at least $37\log2>25$ and
$36\log2>24.9$. At the smaller scale the only call is at
$d=r=1$. The two masses use the same estimate at $X=1$, and
both satisfy $\sqrt t\ge2^{18}$. For the pointwise square
inequality use $u=n/T$ and $a_{T/2}(n)=\Lambda(n)e^{-2u}$.
The product $1.001(1/2+.14/25)$ is below $.507$.
This applies to the full period by `cf:energyid` and to every
finite partial sum, including the one at $H=N$.

At $T=2^{37}$ the log bounds use the series through $v^5$
with $v=1/3$, and $(37\cdot.694)^8<1.18^2 2^{37}$.
The monotone extension to larger $T$ has the correct sign because
$\log T>8$. Normalizing the error of TG-X03 by $L/T$, with
$L=\log T$ and $P=L^2\sqrt{X/T}$, gives at most
$.321P+.0016$. This uses $\log X-1\le L/2$ and keeps the
$20.48L/\sqrt T$ term separately. The three upper bounds
for $P$ cover the full major range, the small minor range,
and the whole lattice range.

For `cf:lattice` the comparison is over rational squared lengths.
A vector of length at most $B=6.284T$ has $|k|\le B$ and
$|k\alpha-a|\le1$, giving the stated finite rectangle.
The pair $(0,1)$ certifies that the shortest vector is in it.
Dividing out a common divisor would shorten the vector, so an
integer determinant-one completion exists by the Euclidean
identity. Subtracting the nearest multiple preserves area $B$
and gives the inner product bound. Thus the squared shortest
length is at most $2B/\sqrt3<2.7^2T$. The vertical vector
is too long. Changing sign to take $k>0$ preserves the norm,
and replacing $B$ by $2\pi T$ decreases it.
The resulting fraction gives $X\le2.7\sqrt T$ and
$d^2\le q^2\le2.7^2T<4N$. No ordering or floor on an
irrational quantity was used to find this fraction.

For small $X$ the principal allowance is $.4T/L$ by exclusion
from the indicated arc or $q>Q$. For large $X$,
$.3\sqrt T\ge150L^2$ gives the allowance $.01T/L$.
The weak conclusion $.60T/L$ holds in both cases and can be
summed at rational samples without identifying the cases
simultaneously. The radius test at the end of TG-X05 on the
major arcs is the only other nontrivial use of the paired bound.

## TG-X05. Major arcs and final inequalities

Lines 2060–2276. TG-C06 applies verbatim to the finite sum,
whose frequency is the odd integer $N$, since $Q\ge L^2>210$.
The sign and lower bound do not use the damping scale. The
geometric series in the principal model now has ratio
$\exp(-1/T)\mathrm e(\beta)$. Its cubed coefficient at frequency
$N$ is $(N+1)(N+2)e^{-2}/2$, by counting nonnegative ordered
triples. The bound for discarded arcs in TG-C07 now costs at
most $QT^2/(864K^2)+64Q<.0012T^2$. Thus the major model
exceeds $.3398T^2$. This keeps the coefficient at frequency
$N$ while scaling the arc lengths, denominators and integral
costs with $T$.

On every major arc $d\mid q\le Q<\sqrt T$ and
$X\le7L^2<2.7\sqrt T$. This verifies the remaining scope of
`gr:end` and covers $d^2\le4N$. The exponential Taylor
remainder for $z/T$ makes the extra model cost at most 2,
absorbed by $.042T/L$. In `cf:replace` the two quadratic
costs are compared to $.60T/L$ on disjoint pieces of a rational
partition. One then integrates against the single energy bound.
The cubic cost $2.5E_0^3$ applies only on the major arcs.
This proves the strict cost below $.305T^2$.
At a fixed bad coordinate the remaining convolution totals at most
$.507TL$ by Cauchy's elementary product inequality, exactly
as in TG-C08. Prime powers through $N$ of exponent at least two
have mass at most $\sqrt N\log N$, and $\log N\le L+.7$.
The three choices of bad coordinate together cost less than
$.0043T^2$, so the remaining ordered prime weight exceeds
$(.3398-.305-.0043)T^2=.0305T^2$.

At lines 119–150 and 2364–2405 the hypotheses of both analytic
scales come from exclusion of the indicated individual indices
by TG-X02. The surviving weights are
$e^{-2}\log p_1\log p_2\log p_3$, even for repeated primes.
Each is bounded by $e^{-2}l(N)^3(\log2)^3$. Since
$6\cdot.0305\cdot2.71828^2>4\cdot.694^3$, the result is
$6R(N)l(N)^3>N^2$ at every requested odd $N$ under the same
local exclusions, including the first odd integer above $2^{38}$.
The finite cover supplies the earlier existence assertions.
The first-order transfer of TG-C14 applies without change.
Thus the abstract, title, theorem and qualified corollary have
the advertised scope.

## TG-X06. Finite interface and computations

The adopted finite calculation at lines 181–258 uses the same
three cases as [the local program](cover.py), byte-identical to
[the second paper's copy](../../v2/checks/cover.py). A marked
index in row $h$ denotes a prime $1+hi$. For odd $d$ the inverse
of $h$ exists, and the first cleared index is the least integer
at least $\lceil(d^2-1)/h\rceil$ satisfying $hi=-1\bmod d$.
Every odd composite greater than one has a proper factor at most
its square root. Thus all such composites are removed while no
prime is. Bit zero is zero at initialization.

For $a=1+2i$ with $0\le i<h/2$ the $128$ entries in the
representative slice have indices $i+(h/2)s$ for $0\le s<128$.
Even in the last row the largest index is at most $64h-1<W$.
A missing representative would raise an exception. In a row the
reversed byte string becomes the big integer with coefficient
$A_h(i)$ at bit $i$. Initially $2^W-2^t$ has set bits exactly
$t,\ldots,W-1$. Each operation with `~(S << c)` clears the hits
$i+c$ with both bits certified. Higher bits and the unbounded
complement do not affect that finite set. The counts of shifts
$132,207,254$ sum to $593$. The three intervals from the program's
$h(t+K)+3$ and $hW+1$ agree with the table, overlap, and extend
through $274877906945$. Together with $7=2+2+3$ these suffice for
the proof at lines 2364–2376. The explicit loop and invariant
argument at lines 250–257 permits closed finite evaluation using
primitive recursive defining equations. No inference from
software soundness is used. The second implementation by
explicit addition has a separate check outside this pass.

From the directory containing this ledger, the following commands
replayed with CPython 3.9.6 and the standard library on 17 December
2026. All three comparisons matched byte for byte.

```sh
python3 -I -B cover.py | cmp - cover.txt
python3 -I -B trials.py | cmp - trials.txt
python3 -I -B checks/range.py | cmp - checks/range.txt
```

The first is the finite proof computation. The second preserves a
preliminary parameter scan. The third is supplemental only. It
checks the Gamma envelopes and all new scalar budgets by exact
fractions, including the strict count comparison. The example
families include the following.

* For each modulus through 128, enumerate all characters on the
  finite exponent grid and descend by testing reduction fibers.
  For the Gauss squares group the double sum on $(u,v)$ by
  $h=uv^{-1}$, obtaining the Ramanujan sum at $h-1$ times
  $\overline{\psi(h)}$. Compute that sum by inclusion-exclusion
  and reduce the character polynomial modulo the monic cyclotomic
  polynomial. The 5022 remainders were constant in the required
  range, including the 128 principal squares.
* For every such modulus, each prime through 131 and exponents
  one through four, the full histogram of nonzero primitive
  descendant values has each root of order dividing
  $\operatorname{ord}_m(p^j)$ with equal multiplicity. The
  complementary prime-to-$p$ modulus $m$ includes one. This
  tests the distribution used in TG-X03 on 16384 examples.
* With $2T=3,11,79,331$ and all fractions $p/d\in[0,1]$ through
  denominator 48, search the short vector by integer squared
  lengths at the nearest numerator for each $k$. Complete and
  reduce the basis to test the determinant argument on 4896
  examples. This checks the arithmetic of TG-X04 at small inputs.

Negative controls reject use of the paired constant on arbitrary
single ordinates, positivity for the subset of characters of exact
conductor, a uniform lattice allowance $2.69\sqrt T$, adding two
separate full energy budgets, and replacing $.0305$ by $.03$ in
the final comparison for 6. The first four are explained in
[the development note](bottleneck.md). The last fails with
the same $.694$ upper bound for $\log2$. None of these controls
rules out different estimates with different intermediate constants.
The tests use no floating-point inputs. The planning ratios in
the development note can be obtained directly from its stated
expression and play no part in the proof.

## TG-X07. History and digests

For the initial Gamma proof the only change after SHA-256
`264d2c473d6b11829a45599c42b567041e0169e6774c9e9e950d821ed8c8b9f0`
was to replace the development address for the first paper by
the relative handoff link. The mathematical content of that note
is preserved. The inserted TeX module is unchanged from its first
snapshot. Draft 01 of §7 proved the weighted bound with $.03$.
Draft 02 clarifies descent, uses the notation of `gr:end`, gives
the exact pole-factor sum directly and specifies the gcd in the
lattice argument. It has the same constants. Draft 03 uses the
available strict margin $.0305$ in both statement and proof, which
also improves the integer count from 7 to 6, as checked above.
The earlier tests of 7 are retained and the augmented script
verifies both comparisons. The proof at 6 is the one checked in
the assembled second paper. The separate finite-height
[extension, draft 05](../local/drafts/05-explicit.tex) is
unneeded for this proof. Its paired estimate, when used under
its own hypotheses, has the same $.64$ and the smaller
$3.5L+23$, so it also fits the scale interface here.

| File | SHA-256 |
|---|---|
| [Gamma note](gamma.md) | `c13d406c178ccd70a91f97c86254a14a5d00521bbd65422321aab58b5b5b5286` |
| [Bottleneck and adverse examples](bottleneck.md) | `ee37ba5dca8c3da9796312c05b5c52e48ffb4871095c04b484a23b58bbbdf1c7` |
| [Gamma snapshot](drafts/01-gamma.tex), [module](gamma.tex) | `8bbd9da574ea9594c6b1d517e498e2b3b85f2f6b8fe9839635fd8e76d310c8a9` |
| [Fourier 01](drafts/01-large.tex) | `e178ea5b9a613013845fa6eb9bfcd049121d5852f20bc9eff27a934689713a28` |
| [Fourier 02](drafts/02-large.tex) | `66a1fe7f1da568859cfd6752552e210151ac4a22e8919a1635db73a382ef73f1` |
| [Fourier 03](drafts/03-large.tex), [module](large.tex) | `7f8edf6ad3e6035613ce1abcee57f05402f5de94b329527738f9d9cd1fae732f` |
| [Scan](trials.py) | `12674c11b58e0d8e4dbc14906f354ed4592ed79becd1d0ccf24d2f3eeb913ebc` |
| [Scan results](trials.txt) | `05ee675353461e5d2b608193b26053db79199e9249a6da30cc816393e7567359` |
| [Cover](cover.py) | `1ac5e88c18fb3cd88f75563f26683aab4446ef1739f7439e9770716c0efb1bda` |
| [Cover results](cover.txt) | `1d0ca20c2a8c128e0be907377556f46c802928b5392250b74f28678555769c21` |
| [Controls 02](drafts/02-range.py) | `2341aff69adebd17037dc7486fb80bb937fa6c39c14ae81f918c5c9211a9a67a` |
| [Output 02](drafts/02-range.txt) | `fbbaa3976427d0a1073fe953a2ca1e8fd5a99f9f110db19dc29ca7c7abed645e` |
| [Controls 03](checks/range.py) | `54ada057fc79b48d453c50c15b4f999fe3c6635e61b1bc25991305fa2a92b6d5` |
| [Output 03](checks/range.txt) | `ab9f1b29d6bcea284ae5cdc6b843a359806518680abe71f21441020f578234ba` |
| [Finite-height 05](../local/drafts/05-explicit.tex) | `45b2d70b6a34c4ce88f898276caaeec1d4b8d12a4f1e33d50adcc4efc5525415` |

I found no unresolved mathematical objection in this scoped author
verification of the conditional implications. The above checks
leave the separate numerical hypothesis explicitly qualified.
