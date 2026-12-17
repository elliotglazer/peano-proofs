# The lower threshold and a bounded cyclotomic hypothesis

17 December 2026. The first part is a mathematical review of
[P](../windows/threshold.tex), including both drafts. Its shorter
finite calculation and its bound with coefficient ten check out.
The second part documents a separate
[extension with coefficient six](narrow.tex) and a bounded test.
The distinction matters for the proofs. P starts from the original
unrestricted exclusion at each conductor. The extension derives its
primitive error bound from an exclusion with explicit bounds on every
field of an input.

## TG-WC09. Scope and evidence

SHA-256 identifies the text used for each step.

| Source | SHA-256 |
| --- | --- |
| [P before clarification](../windows/drafts/06-threshold.tex) | `28b38f8a85e84628e271d908ec4afeb436007c933cf6a9d9d688d8b0b4cc8bbd` |
| [P](../windows/threshold.tex) | `82f3e847cdeb7fb569503ddf57061b9d5c217e755c6610ccb591c957a68b5d70` |
| [W](../windows/windows.tex) | `177e0ff3eeb0e8274f6ea038bc567a5332d049b001e5de7cc4dfc3ac21cce84a` |
| [B](../../v2/goldbach-isigma1.tex) | `78f534bbadb3bb3aea710efd33730e977102c9d954cd3280e7d5e6fd2d5db25d` |
| [S](../local/local.tex) | `e7efc750dba245f7738d1ffaaa38befcb0b279ecdb2f697961c4bc7b92210ee1` |
| [W review, including the harmonic proof](review.md) | `f9360cdf4a43be67fc98197ed258a50eb5de8edde6e502461b09d52243d21ecb` |
| [S review](../cross/review.md) | `b29bd834250d9c6a2882b4bc5f8cb68e2088e5a76bd43e96d7691f4b88176367` |
| [Exponent tests in the S review](../cross/margins.py) | `5f257c5dbc6b94f7a11682f3b728b7a93527a5e4367f1bafe1814533c13d104b` |

The only changes to P are the lead-in to its cumulative estimate at
line 338 and parentheses in $(\log(N/3))^3$ at 504. Both state the
intended comparisons explicitly. The scope is the logical implication
in P 65–86 and the consequences of its proof. The finite input is
B 183–258. I checked the coverage argument, ranges, dependency on the
first row and the primitive recursion on bit words. This review uses
the existing closed calculation in B. It does not claim to have rerun
its two sieve implementations. No proof of any ERH assertion enters
below. I supplied B's Fourier section and critical gamma lemma.
All references to the primitive and analytic facts use the proof
components in B and S, including B's conservation argument.

## TG-WC10. Waves on the extended range

P 89–168. With $2^{32}\le N\le2^{38}$ put $T=N/2$, $t=T$ or $T/2$,
$L=\log T$ and $u=\log t$. Then $u\ge30\log2>20$,
$21.48<L<26$ and $\sqrt T>46340$. In each use below $qr\le2.7\sqrt t$
with $r=|1-2\pi i t\beta|$. Thus a required primitive conductor
$d\mid q$ satisfies $d^2\le7.29t<4N$ and $1\le d,r\le t$.

**Cutoff check.** B Theorem 6.2 starts at $u\ge24$ and states a bound
with factors $.64$ and $3.6u$. Its proof at B 1487–1619 yields the
bound P needs with factors $.62$ and $3.5u$. More precisely, the
inversion uses only $t>0$ and $\Re z=1$. The height choice in B §5.1
uses the character and a prescribed accuracy, with a positive gap
$1/(2r)$ for the exponential tail. The pair uses the same height,
because both signs are avoided. The shifted integral costs
$(2\log d+35)r\sqrt{r/t}$ at any such $t,r$. At the critical zeros
B 1563–1580 uses exactly $.62$ with the nonnegative slope at
$1/2+.65r$. For the residue at zero the regular term of $L'/L$
has modulus at most $2.5\log d+20$. The other terms cost at most
$\log t+\pi/2+1$ since $1\le r\le t$. This proves the asserted
$3.5u+23$ allowance, also at $d=1$ and at the even characters.
The two enlargements in B 1606–1607 are optional.

B 1766–1896 expands the finite character table. The bound for the
absolute coefficients is common to all slots. One can therefore
pair conjugates before inserting the primitive inequalities, even
at self-conjugate slots. Prime powers at which the modulus is not
a unit cause two distinct terms. Deleting and then restoring them
costs at most twice $\sqrt q$ times $1.5(u/2+1)(u+1)$ by the
geometric partial sums. In the Euler average, for any fixed $p^j$,
the slots whose primitive values are nonzero are exactly the full
character group of the part of $q$ prime to $p$, inflated back.
The sum is real and nonnegative, so the logarithmic derivative has
nonpositive real average. The two mechanisms are compatible.

The bound $g=1$ is B 1848–1859. For $g=2.12$, W 129–160 needs
only $q\ge3$ or $r\ge100$ as stated in P 118–119. At $q\ge3$,
$-1$ is a nonidentity unit of order two. Orthogonality gives equal
parities. Their averaged digamma term equals
$\psi(v)-\log2\le\log(v/2)-1/(2v)$ at $v=1/2+.65r$ by the
interlaced reciprocal sums and the trapezoid bound. The derivative
of $\log(v/r)-1/(2v)$ is $-1/(4rv^2)$.
At $q=1,2$ with $r\ge100$ use $(v+1)/r\le.665$.
The principal pole occurs just once. Its error is at most
$16(.62)\sqrt{tX}/(r\varphi(q))\le19.84\sqrt t$ by B (7.5).
Here $X=qr$ and $X\ge1$. The nonunit expression divided by $u^2$
has maximum at $20$ and is less than $.867$. Thus twice this ratio
plus $3.5/u+23/u^2$ is below $2.2$, and $2\log q+35\le4u$.
At $t=T$, the two small coefficients of P (1.2) follow from
$$
  4X/T+2.2L/\sqrt T<.0013,\qquad
                    19.84 L/\sqrt T<.0093.
$$
Their normalization is $P=L^2\sqrt{X/T}$ on the first, and a
constant on the second. In particular the residue of the pole at
one is precisely the principal term already subtracted.

## TG-WC11. The full partition

P 171–281. The rational shift of $L$ before forming $Q$ gives
$L\le K\le L+1/16$ and $L^2\le Q\le1.02L^2\le690$ in the entire
range. The estimate $4KQ^2<T$ follows directly from $K\le1.005(26)$.
B 1997–2025 needs only the rational bound $6.284T$ for vertical
length. The shortest vector has length squared below $7.29T$,
is primitive and has nonzero first component by this same comparison.
Rounding by an integer multiple of that vector preserves a nearest
unimodular companion. These are bounded searches on integers and
rationals.

For $q>Q$, the prime-power calculation giving $\varphi(q)\ge
q^{.9}/3$ needs only the three small primes $2,3,5$ and
$6^{10}>7^9$, since $p(1-1/p)^{10}$ increases. Thus the principal
term normalized by $T/L$ costs at most $3/L^{.8}<.26$.
For a minor offset with $q\le Q$ the radius gives $1/(4\pi)<.08$.
For $X\ge.2\sqrt T$ use $78/X^{.9}$ independently of $q$.
This yields $.022$ and then $.003$ on the last two regions.
The stronger gamma average applies throughout $X\ge2\sqrt T$
since a denominator at most two would force $r\ge\sqrt T$.
Only that last region uses $g=2.12$ in the global bound.
With $P^2\le A_0 X/\sqrt T$ these costs reproduce the three
comparisons P 227–238, including strict headroom at $D=1$.

For the integral mass bound at zero twist,
$19.84/\sqrt t+7 L^2/t<.001$ even at the smaller scale, using
$t\ge2^{30}$ and $L<26$. Apply W 230–251 to every term before
summing. The coefficient of the mass at $T/2$ is positive.
As $1.001(1-.35/U)/2<C$ for each upper endpoint $U$, the same
$CTL$ bounds the integral and all partial sums of squared weights.
This avoids any selection of cutoffs for variable complements in
the proper-power subtraction.

On a major interval, $\varphi(q)\ge q/5$ by at most five prime
factors. The bound $X<4 L^2$ permits the same wave. When either
condition for $g=2.12$ holds, the increasing argument $4L^2$
bounds the logarithm and $(\log(4L^2)-2.12)/L$ decreases. The
upper coefficient $.158$ multiplies $P<.429$. When neither
condition holds, $X<200$ allows $g=1$ and $P<.01\sqrt{200}$.
Both calculations leave room for $2L/T<.0001$, the replacement
of $T/z$ by the periodic geometric series. The contribution
$2.5(.078)^3(4.2)$ is strictly below $.005$. This term belongs
only on the major part, while the quadratic cost uses the
energy integral over all intervals once.

## TG-WC12. The 22 interval estimates

P 284–423. The separation of denominators through $16384$ is
checked against $2/T$. A distinct major center has distance at
least $1/(690\cdot16384)$, greater than the combined radii.
On the inner and outer parts, respectively, $r<2$ and
$1.86<r<6.4$. In particular all estimates lie in the range of
P Lemma 1.2. The zero center is covered with periodic continuation.

At a common rational offset, the signed Ramanujan identity W (3.1)
uses squarefree $q$. The multiplier on the coefficients is one at
units and $1-p$ at $p^j$ with $p\mid q$, including the sign
$\mu(q)$. Only prime powers retain nonzero von Mangoldt weights.
Thus passing to the untwisted center costs at most
$\sum_{p\mid q}p(L+1)\le q(L+1)$. At that center
$\log X-1<1$ and $P<.01\sqrt{6.4}$, which give normalized error
below $.011$. If
$$
 b={.011\over21.48}+{16384\cdot27\over 2^{31}},
$$
the modulus of the signed sum is therefore at least $(1-rb)T/r$.
Cauchy's inequality divides the square by exactly $\varphi(q)$.
Integration over $[-1/(4T),1/(4T)]$ yields the fraction
$\arctan(\pi/2)/\pi$ of $T$ before that factor. I verified the
stated interval $(.319,.320)$ by integrating the finite geometric
bounds at $(\pi-2)/(\pi+2)$. The full interval yields a fraction
above $.449$ using $1/(2\pi^2)$ to bound the missing part.
This proves P Lemma 3.1. Keeping $2b<.002$ on the inner part
and $6.4b<.005$ on the outer gives the stronger coefficients
$.3177$ and $.1277$ used below.

For P 338–369 use the harmonic replacement in TG-WC05–07.
Adjoining a fresh prime adds
$(H_J(y/p)-H_J(y/p^2))/(p(p-1))$ by splitting multiples.
This is nonnegative. After the first two primes the mixed
correction costs at most $(18+36)/(12x)$. Including the two
single corrections gives $2+9/6+54/12=8$, in units $1/x$.
The constant $.5+(\log2)/2+(\log3)/6$ exceeds $1.02$.
P does not use the printed numerical squarefree enumeration in W.

I read each of the eleven rows from P's source and checked the
following implications for both parts, also by exact arithmetic.

* The lower bound $h$ follows from $\log x+1.02-8/x$ for the
  printed endpoint $x$. The logarithm bound $a_j$ is above
  $\log(m_j x)$ with $m_i=2,m_o=6.4$. Thus for $q\ge3$ the
  positive coefficient obtained with $g=2.12$ bounds the wave
  via $P\le.01\sqrt{m_j x}$. A negative original logarithmic
  coefficient causes no problem since it is increased before
  replacing $P$. At $q=1,2$ use $X\le12.8$ and $g=1$.
* On any band reaching $q\le690$, $4.5\min(.078,E_j+.0001)$
  is bounded by its printed $d_j$. This step uses both upper
  bounds before choosing the coefficient.
* A zero $B_i$ at $x\le128$ is justified by $q<8K$ and a zero
  $B_o$ at $x\le32$ by $q<2K$. Thus those positions can have
  no minor samples. Otherwise allow $.08$ anywhere $q\le690$
  is possible. When $q>Q$ is possible include
  $\min(.233,130/(x_{\rm prev}+1))/r_{\min}$ with
  $r_{\min}=1$ or $1.86$. The two estimates are alternatives,
  so $B_j$ must bound the larger one. In every possible minor
  cell $E_j+B_j\le d_j$.

## TG-WC13. Subtraction and count

P 426–521. The positive parts of $D-d_j$ form nonincreasing lists.
The sum against the differences of cumulative lower bounds is
therefore valid by summation by parts. In particular for $D=.87$
the final outer cell has zero credit. The resulting
$(G_i,G_o)$ are exactly $(8.64,7.5972)$, $(8.372,7.3292)$ and
$(7.2464,6.2316)$. The integral saved is at least
$(.315G_i+.125G_o)T^2/U$ by the common-offset integration
and $L\le U$. The cubic remainder stays unchanged.

Both odd cutoffs in B 2085–2087 are at least $230$ here.
At the all-negative minimum, B (7.10) with the first three odd
primes gives $.68359375$. At a later prime through $43$ the
coefficient of the subtraction is at most $(3/4)(15/16)$.
Indeed the earlier cutoff is at least five, enough for both
negative singletons, and including their positive pair only raises
the sum. Any subsequent negative assignments can only decrease it
by B 2102–2117. The finite costs $.705(.031)+1/88$ leave
a lower bound above $.65$ per odd sum. The geometric tails of
B 2223–2246 apply since the radii are all below $1/10$ and
$Q/K^2\le1.02$. This gives the printed model bound $.3506T^2$.

Every base of a proper prime power is at most $\sqrt N$.
The four exceptional primes and 48 reduced classes modulo 210
give at most $(48/210)\sqrt N+52\le.23\sqrt N$ candidates.
For each prime, the total of the unweighted $\Lambda$ values of
its powers through $N$ is at most $\log N$. The exponential
weights only decrease this. With one coordinate fixed the other
two contribute at most $CTL$ by the partial sum estimate and
$2xy\le x^2+y^2$. The three positions, including possible
overcounts, therefore cost below $.0051T^2$. The normalized
logarithmic weights on the prime triples exceed, in order,
$$
 {181\over10850},\qquad {159757\over9000000},\qquad
                       {370143\over13000000}.
$$
All three exceed $.0166$. Since $\log(N/3)/l(N)<.665$, both
arithmetic and geometric mean comparisons give P's count.
The arithmetic $\ 10(.0166)(2.71828)^2>4(.665)^3$ passes
strictly. Changing the ten to nine with only the same rounded
data fails.

P needs no zero list uniform in a variable character or sample.
The wave conclusion has uniform names by B 1611–1619 and 1890–1896.
Every interval endpoint is rational and both sides of each
integral inequality come from the same tagged subdivisions.
For a fixed range the subcases on real quantities give the same
weak comparison before induction on a list of samples. Across
ranges the conclusion itself is a common strict integer inequality.
Thus $\Pi_1$ induction on comparisons of prefixes with set
parameters is enough. B Lemma 8.1 applies to the resulting
first-order implication. The finite rows $h=2,1024$ give overlapping
ranges $9$ through $2^{23}+1$ and $1\,069\,059$ through $2^{32}+1$,
and $7=2+2+3$. The second row uses the first row's primality bits,
but neither uses the third row. I have no unresolved objection
to P at either digest above.

## TG-WC14. Coefficient eight using the original primitive estimate

One can keep P's $(D,C)$ table and use the slightly stronger
energy coefficients of TG-WC12. The normalized lower bounds become
$$
 {10146011\over542500000},\qquad {22089287\over1125000000},
            \qquad {3883383\over130000000}.
$$
Round down to $a=.0186,.01962,.029$ respectively. Bound
$\log(N/3)/l(N)$ by $v=.646,.6612,.665$. In the first row
$l(N)\ge33$ by oddness, so use $(21.7+.6932-1.09)/33$.
In the next row $l(N)\le34$ since $\log N\le22.5+.6932<34(.693)$,
and $.6932-1.09/34<.6612$. The last row is as in P.
Now $8a(2.71828)^2>4v^3$ in every row. Together with B above
$2^{38}$ this proves $8R(N)l(N)^3>N^2$ on the whole extended
range under P's original premise. The argument with coefficient
six below uses an improved primitive estimate.

## TG-WC15. Bounded-search versions and the critical estimate

[Narrow supplement](narrow.pdf) and [source](narrow.tex), abbreviated
NAR below. Line numbers are for the final source. The argument in
NAR 64–103 uses the same $\mathrm{Bad}_\Phi$ as B 869–920, all
of S 68–86, and the two extra inequalities of NAR (1.1). The
height coordinate called $T$ in S is $H$ in NAR. In particular
$d$ remains the actual conductor of a primitive character. An
accepted record at any multiple of $d$ need not be available.
The search is only on $\Phi_d$ and has a primitive recursive code
bound. The existence implication follows by joining the count to
B's two lower rows. It requires ruling out the bounded input records
at the chosen integer, separately from the count argument itself.

| NAR source or evidence | SHA-256 |
| --- | --- |
| [Initial comparison script](drafts/02-threshold_check.py) | `5cc11e88844fc575d39421371cb889d226112c8c9dfa38d5732a5ffc92618df0` |
| [First complete text](drafts/03-narrow.tex) | `8d520603e00c4dcfd1de09b68ccfe7bb3a82e78652e44171eff1704f17ff91ca` |
| [First complete PDF](drafts/03-narrow.pdf) | `97244c8661dfb620e2f830243b4235ab6d5004539e3875aa70742557eb0f0c53` |
| [Full comparison before the smaller-height addition](drafts/04-threshold_check.py) | `c58802df74da8b14928a0d6528fac9ed380287dcde0cf554f1160aa9cedc19a7` |
| [Its output](drafts/04-threshold_check.txt) | `7db6cbcd7e4f643c712083b49b4b3b5d8e3ea5cb2fac9e9ee66af130e35f469a` |
| [Final source](narrow.tex) | `1f506523cc5a18e9f4d8d28c1f3c18c2124cfc0b4b6b2f47b24d2523cd7a4228` |
| [Final PDF](narrow.pdf) | `285d53b04c78dfd3be87d2ccda6587da66e5fc85dfc772c39009ad2a476f8ff9` |
| [Final comparisons](threshold_check.py) | `bf7d6fc7448dc8fa6df00957e41fb38006eec6f389767fe6c01553e84244f4c9` |
| [Final comparison output](threshold_check.txt) | `31a717dd21ef401805ec61cde23c274eff00aa1e8a000a753be8a326bc10667a` |
| [Exponent checks at the earlier cutoff](margins32.py) | `6d613bb63a5a61cb9d2f9cfe8cb36aa7ec664bec22fddf8b31a534ce8784d1ce` |
| [Exponent output](margins32.txt) | `baa79b82d5302677179f804cd2a3f14a541adc75b036396ff5944aa1e28908b4` |

NAR 106–174. A first approach to the critical gamma comparison
split at $x=.4$ and used a denominator squared of $1+4.5x^2$
through there. This gives a constant $.606$. After the strip
loss this suffices for $.62$ but the same argument cannot give
$.607$. The proof keeps one more term and uses a larger split.
I rechecked the algebra as follows.

Write $p=.93\min(\theta,.8)$ and $v=\theta r x$. For $x\le.56$
we have $(.8x)^2/3<.07$, so $\tanh v\ge px$.
After extracting the constant and quadratic terms in the identity
for $\cosh(\pi r x)/\cosh^2 v$, the coefficient available at $x^4$
is at least
$$
    \tfrac23 a^4+\tfrac83a^3p+2a^2p^2
                      =\tfrac23a^2(a+p)(a+3p).
$$
Every dropped higher term is nonnegative. At $\theta\ge.8$ direct
substitution at $a=1$ works. On $[0,.8]$ use $a\ge1$,
$\cos\theta\le1-.47\theta^2$ and $a\cos\theta=\pi/2-\theta$
to get $a\ge A=1.57-\theta+.47\theta^2$.
Both lower quadratics have the stated minima by completing squares.
The coefficients of $10^6 A^2(A+3p)$ in ascending order are
$$
  3869893,\ -517629,\ -575091,\ 1480082,\ -172161,\ -46389,\ 103823 .
$$
The factor multiplying $\theta^3$ is above $1.31$ since
$1.480082-.172161(.8)-.046389(.8)^2>1.31$. The lower cubic
has tangent of slope $-.1175$ at $1/2$, whose value at $.8$
is above $3.5$. The final text writes this as a polynomial product,
which works directly also at $\theta=0$, and states the tangent
difference without a strict inequality at the tangency point.
Now $2(1.56)(3.5)/3>3.6$, as needed.

For $y=x^2$ the derivative numerator after clearing positive factors
is $2-4.8\lambda^2+(4.8-7.2\lambda^2)y$. The only interior critical
point is a minimum. Squaring at the two endpoints gives the bound
with $.595$. The medium range uses the secant estimate already
proved in B 1411–1447 with $\log2>.693$. Its slope constant is
$1.5544$, so the majorant decreases by $1.5544\lambda>1$.
For the final range, the maximum of $(\lambda^2+x^2)e^{-x}$
on the positive half-line is attained at zero or
$1+\sqrt{1-\lambda^2}\in(1.75,1.76)$ by differentiating.
The bound $3.52e^{-1.75}$ is valid at this second candidate.
All resulting comparisons with $.595$ pass using
$\pi<3.1416$ and the first seven terms of the exponential.

## TG-WC16. The record construction and its optional height clause

NAR 176–261, 272–283. The exclusion for the wave estimate is local
to one given $d$. If the fixed-conductor low-zero condition fails,
functional equation and conjugation keep the conductor and give
a zero in the upper half-plane, allowing ordinate zero. For its
ordinate $t$, $dt\le1.4(2.7)(.7)\ell\sqrt{N/2}<1.88\ell\sqrt N$.
The cyclotomic factorization in B §4.5 makes the cleared ideal
series vanish there. The equality of the two vanishing orders
is never used. The proof of S §3 with the input inequalities
checked in NAR applies to the cleared series.

I checked the edge, varying trial, dyadic and actual acceptance
estimates of TG-LC04–06. The exponent tests in `margins32.py`
are the part through acceptance of TG-LC08's `margins.py`,
with $2^{32}$ and its binary logarithm replacing $2^{38}$ and
$38$. The upper bound $\log_2 N\le N/1000$ is valid at the
new cutoff. The tests certify the power comparisons by translating
each exponent difference to a polynomial in $N-2^{32}$. The
constant coefficient is positive and the others nonnegative.
The recentering and the trial selected from the finite array
still have all numerical margins. In particular
$$
 d(2\mu+2b)\le 4N 2^{-N^{11}}\le4/N<.0004,\qquad
              2\mu+2b<.01/\ell .
$$
Also $2\mu+2b<2^{-N^{10}}$.
Thus the center and disk lie inside the strict strip even when
the original zero was real. With $5\ell(a-2b-1/2)>1$ the
restriction $\ell^3(a-2b-1/2)^2>1$ is automatic from
$\ell\ge32$. The coefficient array has length $\varphi(d)+1$
and the record bound uses the pairing estimate in S 87–101.
All components of the new predicate are arithmetical, with
square-root notation eliminated by squaring nonnegative sides.

**Optional refinement.** The first complete text assumed the
entire exclusion of Theorem 1.1 at the start of §3. The final
text states the exact requirement on the single conductor $d$.
It further allows the smaller search with $4d(H+2b)<7\ell\sqrt N$
when $4(dr)^2\le13N$. Neither condition on $dr$ nor on the
records is automatically true for all waves used in Theorem 1.1.
This is a separate clause for applications with the additional
bound. Here $\log\tau<.6932\ell$ yields
$$
  (1.4)^2(.6932)^2\,13/4 < (1.7496)^2.
$$
The preceding rounding estimate leaves a strict height margin.
The coarser $ .7\ell$ estimate in the main argument would fail
this comparison. The strip, all contour bounds and the primitive
conclusion are otherwise identical. These are the only logical
changes to §3. The theorem also repeats oddness in its last
count statement.

## TG-WC17. Primitive estimates and the new count

NAR 263–352, S 167–347, TG-LC02–03. At the scale
$L_\tau=\log\tau$ let $R=.65r$. The positive Poisson weights
$Q_R(\rho)$ are bounded in sum over any finite sublist by the
real logarithmic derivative at $1/2+R$, using the expanding
disk difference at $1/2\pm R$. This does not apply a slope
upper bound for $R\ge1$ at $R=.65$. The separate invocation
of the latter upper bound for the zero residue uses $R=1$.
In that invocation $|\delta|\le.21/\ell<.01$ for the low
ordinates while the others have $|t|>28$. The estimates for
$F_\chi'/F_\chi(0)$ and for the constant term of $L'/L$ in S
remain valid. At $\log d\le L_\tau/2+1$ the resulting residue
has modulus at most $3.5 L_\tau+23$.

On the low range use the comparison with the integral of each
reciprocal term of the digamma sum. The total error is bounded by
$\int_0^\infty(1/2+x)^{-2}\,dx=2$. Since
$\log(1+1.4L_\tau)+2\le.27L_\tau$ from $L_\tau=20$
onward, $|U_t|\le1.27L_\tau$. Averaging at the two reflected
real parts gives the factor $e^{10\delta^2}\cosh(\delta U_t)$
by the trigamma bound of S. Conjugate the character to average at
opposite ordinates. The critical gamma estimate then applies with
the additional cost $e^{16\delta^2}$ for passing to $Q_R$.
The loss exponent is at most $376623261/20000000000<.01884$.
Thus the resulting factor is below $.607$. On the high range,
$10(1.4L_\tau)^3 e^{-.65L_\tau}$ decreases from $L_\tau=20$
with endpoint below $.607$ using $2.7^{13}$.
This check uses both $r\le2.7\sqrt\tau$ and
$|\arg z|\le\pi/2-1/r$ as in S. The two averaging symmetries
preserve multiplicities even when they have fixed points.
All comparisons are for the finite zero lists in the common
rectangles chosen at the specified accuracy.

NAR 354–471. The nonnegative slope permits increasing $.607$
at the primitive stage to $.64$ for W, or to $.62$ for P.
This establishes the larger-range claim from the proof of
W Theorem 1.1 including the mode of use at W 78–87. At smaller
integers keep $.607$ through the character average only on the
last global minor region. The positive coefficient for $P$ there
is bounded by $.3048-.607(1.12)/U$. This gives the improved
$D'=.978,.9515,.87$, while both other regions pass with their
original formulas. In the first two rows even the highest local
coefficient $.91$ is smaller than $D'$. The cumulative savings
in each part therefore decrease by exactly $(D-D')10.72$.
In the third range the original clipping at zero is retained.
Re-evaluation with the lower coefficients in TG-WC12 gives
the strict normalized lower comparisons
$$
 {33509719\over1356250000}>.0246,\qquad
 {295127161\over11250000000}>.0262,\qquad
 {3883383\over130000000}>.029 .
$$
With the same logarithmic ratios as TG-WC14,
$6a(2.71828)^2>4v^3$ in each case. The indication at the end
of NAR covers the required induction. The extra narrow-strip
conditions refer to a single accepted record. Character slots,
slope names and final inequalities can be summed on prescribed
numerical indices. No induction on the existence of sets or
choice of infinite tables of auxiliary zero lists is introduced.

## TG-WC18. Replay and limitations

With Python 3.9 or later, run the comparisons from this directory.

```sh
python3 -I -B threshold_check.py
python3 -I -B margins32.py
```

Compare the outputs to [the endpoint record](threshold_check.txt)
and [the exponent record](margins32.txt). The first reads exactly
the eleven bands in the identified P source and rejects unknown
source hashes. It uses rational arithmetic throughout, bounds
square roots by integer square roots with upward rounding, and
computes logarithm intervals after extracting powers of two by
the odd series in $(x-1)/(x+1)$. The remaining constants are
specified in the script. The second uses no external input.
Checks include altered coefficient, strip-loss and height targets
that are not implied by their respective rounded estimates, as
well as a polynomial that violates positivity beyond its endpoint.
No proof uses the correctness of a host arithmetic implementation.

Tectonic 0.17.0 with the cached resources produced six pages with
no unresolved references or overflow, using the command
`tectonic --only-cached --keep-logs narrow.tex`. The PDF hash
identifies the copy supplied here. Build dates may vary.
I find no unresolved issue in these proof steps. The results are
paper proofs of first-order implications. They are conditional
on the stated numerical exclusions, independently of the separate
proposal for proving those exclusions.

