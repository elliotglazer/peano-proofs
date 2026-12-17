# Independent reading of the odd-frequency proof

17 December 2026. This checks the two versions of the analytic
argument that start at $2^{29}$. The [arithmetic cover](README.md)
ends at $2^{29}-1$. I checked its proof separately. The extended
Riemann hypothesis is a proposed way to supply the numerical
premise, outside the scope of this reading.

## TG-OFC05. Inputs and result

| Input | SHA-256 |
| --- | --- |
| [First version](../odd/drafts/01-short.tex) | `cbaab62eb0e9e7aa77512f74196c0f3cc12e3c57c0c6d624c87e3bc46e43b2a2` |
| [Five-row version](../odd/drafts/02-short.tex) | `3c433097b1aa675f155b1621e6b577f75de69959adf524ce77251fa9cb39d4cf` |
| [Combined argument reviewed here](../odd/short.tex) | `3c433097b1aa675f155b1621e6b577f75de69959adf524ce77251fa9cb39d4cf` |
| [B, second article](../../v2/goldbach-isigma1.tex) | `78f534bbadb3bb3aea710efd33730e977102c9d954cd3280e7d5e6fd2d5db25d` |
| [V, gamma estimate](../window-review/narrow.tex) | `1f506523cc5a18e9f4d8d28c1f3c18c2124cfc0b4b6b2f47b24d2523cd7a4228` |

The first version proves $24R(N)l(N)^3>N^2$ and the second
$6R(N)l(N)^3>N^2$. I read both texts and compared the changes
in the second. Both use the full numerical exclusion
$\neg\operatorname{Bad}_\Phi(d,w)$ for $d^2\le8N$, for all $w$
and each odd $N\ge2^{29}$. In particular there is no restriction
on ordinate. The only use of V is the estimate on the critical
line, Lemma 2.1. The conductor bound, the smaller number of
samples in this finite cover and the analytic threshold differ
from the [third paper](../../v3/goldbach-isigma1.tex).

Lines below refer to the five-row version.

## TG-OFC06. Primitive scale and odd frequencies

Lines 63–210. At $t=T=N/2$ one has $\log T>19.4$,
$\sqrt T\ge16384$. The first test on the principal mass
uses the smaller scale $t=T/66$ at its limit.
B Theorem 6.2 as stated has stronger size conditions, so I
checked the uses inside its proof. For any fixed scale $t>0$
the absolute Mellin tail and the horizontal estimate have finite
constants for $r\ge1$. The common rectangles for conjugate
characters only require a finite list at a prescribed height.
The mean of their critical-line residues is bounded by
$.595\sqrt{tr} H_\chi$ by V Lemma 2.1 and B Proposition 5.2,
using each ordinate with its multiplicity. The vertical term
$(2\log d+35)r\sqrt{r/t}$ requires no size comparison.
At zero, $d,r\le t$ gives
$2.5\log d+20+\log(t/r)+\pi/2+1\le3.5\log t+23$.
The new primitive estimate thus uses the same steps before
the final enlargements of B. For the lower masses only $d=r=1$
is needed. Here $H_\chi\le15$, $t\ge T/66>2000^2$, and
$15(.595)+35/t+(3.5\log t+23)/\sqrt t<10$ by monotonicity.
The full exclusion at this one conductor suffices.

Removing the even terms leaves an odd wave $S$ satisfying
$S(\alpha+1/2)=-S(\alpha)$ exactly, including at the endpoints.
The adjustment to the full wave is bounded by $L+1$ from
the weights on powers of two. The energy and coefficient
identities of B §7.1 hold after multiplication by the indicator of
odd integers. In the energy upper bound it is permissible to keep
all terms. The zero-frequency masses used for this bound are
those of the full wave.

Every application at $t=T$ with $X=qr\le3.82\sqrt T$
has $d^2\le X^2<(16T)=8N$ for $d\mid q$ and $1\le d,r\le T$.
The extra normalized error in the additive comparison divides
into $L(L+1)/T<.000002$ for removing even terms, and
at most $(4X/T+2.2L/\sqrt T)P<.0036P$ for the remainder,
where $P=L^2\sqrt{X/T}$. The latter includes the two
nonunit allowances using $\log q\le L/2+1.35$,
and the zero residue, with
$$
 3(L/2+1.35)(L+1)+3.5L+23<2.2L^2
$$
already at $L=19.4$ and after division by $L^2$ decreasing.
For the full character list the prime-power sum has nonpositive
Euler sign as in B. The real gamma terms are controlled by parity
and the interlaced reciprocal sums as in
[TG-FC17](../finite-review/compact/v3-read.md).
At $q=1$ the normalized pole costs $16(.595)L/\sqrt{Tr}$.
For all $q$ one has $r\varphi(q)\ge X^{3/4}/2$, so the
pole costs at most $32(.595)LX^{-1/4}/\sqrt T<.023X^{-1/4}$.
The sharper one-modulus bound is needed in the local energy
estimate.

## TG-OFC07. Half the characters and an exceptional progression

Lines 211–263. I checked this step separately since full
orthogonality alone would give a false sign. For $4\mid q$
the unit $h=1+q/2$ is an involution distinct from one.
The additive exponential at a unit is multiplied by $-1$ under
multiplication by $h$, since the numerator and that unit are
odd. Thus the Fourier coefficient vanishes for $\psi(h)=1$.
The other half of the characters, possibly including further
zeros of their coefficients, form a conjugation-stable list.
A factor $1/2$ can be taken outside the mean on this half.
None of these characters are principal and $\mu(q)=0$.
The ordinary deleted-mass allowance is still valid even without
taking a factor of two there.

For a selected character the primitive conductor must be even.
Indeed $h$ is trivial on all odd components. For an odd prime
$p$ put $q=p^am$ with $(p,m)=1$. In the average of
$\chi(p^j)$ the only contributing slots descend to $m$.
Under reduction $h$ maps to $1+m/2$ since $p^a$ is odd.
Weighting the full list by $1-\psi(h)$ is exactly the average
on the selected half. Orthogonality on the descending slots gives
$$
 \frac{\varphi(m)}{\varphi(q)}
 \big([p^j\equiv1\bmod m]-[p^j\equiv1+m/2\bmod m]\big).
$$
For instance at $q=4,p=3,j=1$ this equals $-1$ and at
$q=12,p=3,j=1$ it equals $-1/2$. In the latter case the
characters nontrivial on the component at three contribute
zero. The negative sign contributes positively to the mean
of $2\Re(L'/L)$ in both cases.

The half-list estimate bounds that contribution explicitly.
Within each group of the proof there is at most one occurrence
of a given prime power by unique factorization. Majorize by all
$n=1+m/2+km$ for $k\ge0$. The series for
$(\log n)n^{-1.15}$ is decreasing from $n=3$ onwards.
At $m=4$ its tail may still be bounded by the integral from
$m/2=2$, since extending the lower limit from $1+m/2$ only
adds a positive integral. Including the first summand, use
$$
 \frac{2\log m}{m}
 +\frac{(m/2)^{-.15}}m
    \left(\frac{\log(m/2)}{.15}+\frac1{.15^2}\right)
 \le\frac{9\log m+45}{m}.
$$
Also $n^{-.65(r-1)}\le3/r$ by $n\ge2$. The group with
$p\nmid q$ has $m=q$. For each of at most $\log q$ odd prime
divisors the coefficient is at most $1.5m/q$.
Consequently the total increase in the half-list mean is at most
$6(1+1.5\log X)(9\log X+45)/X$, which decreases for
$\log X\ge9$ and is below one at $X=20000$. Each of these
estimates holds on finite lists with the absolute tail given
in B §7.2. Adding the individual conductor and gamma bounds
$\log X-1$ gives at most $\log X$ on the selected half, as needed.
Only when $X\ge20000$ is this estimate invoked.

## TG-OFC08. Lattice, minor arcs and energy

Lines 265–430. Centers of the two types are all distinct
since a translate by $1/2$ of an odd reduced denominator has
exactly twice that denominator. Their circular separation is
at least $1/(2qq')$. The assigned radii have sum at most
$2K/T<1/(2Q^2)$. At exactly $L=24$ either assignment of $K,Q$
may be used with its own row. The case split is at one fixed
scale, so no simultaneous sign decisions are required.

For a shortest vector of the lattice of determinant $3.142T$,
the reduced companion bound gives squared length
$s\le2(3.142)T/\sqrt3<1.91^2T$. The pair $(k,a)$ is primitive,
and $k$ can be taken positive. Odd $k$ permits the shift that
makes $a+\epsilon k$ even, $q=k$ and $X^2\le s$. For even $k$
the reduced denominator is $q=2k$, since $a$ is odd and
coprime to $k$. Now $4\mid q$, $X^2\le4s$ and there is no
principal term. If $X>1.91\sqrt T$ we necessarily have this
second case and $X>20000$. This explains why the half-list
estimate applies in the full remaining range.

For odd $q$ only $3,5$ can increase $q^{.9}/\varphi(q)$,
and $15^9<12^{10}$. At the larger $q>Q$ the principal term
is bounded by $1.5L/q^{.9}$, at most the bound
$36/216^{.9}$ through $L=24$ and thereafter by monotonicity
using $q\ge3L^2/8$. At $q\le Q$ the excluded radius at the
original center also applies after accounting for the shift.
The bound is then $1/(2\pi)$. Thus $.29$ is valid for all.
For the middle interval in $y=\sqrt{X/\sqrt T}$ the comparison
is convex as a sum of a positive multiple of $y^{-1.8}$, a
linear term and a constant. The last row uses
$\sqrt T>160000$ at $L=24$ and decrease of $Le^{-.45L}$.

I checked the four bounds against the printed entries of every
row in both versions. At $U=19.6$, the endpoint
$y^2=1.91$ gives less than $1.050$ but more than $1.049$.
The next endpoint at $U=20$ is below $1.024$.
The upper bound comparison is non-strict at the displayed
$1.050=1.05$, sufficient in the minor-arc result.

The mean square argument keeps the negative finite sum. For
$v=m/T$ one has $2\sinh(v/2)\ge v$, and
$v/2\le(\log2-1)/2+e^v/4$ by the tangent to the exponential.
Integrating the truncated geometric series bounds
$\log(1-e^{-v})$ above by the indicated negative sum. After
multiplication by $\Lambda(m)e^{-2v}$ the 64 negative terms
give the full zero-frequency masses at $T/(j+2)$.
Obtain the inequality on finite partial sums, then pass to
the full sums and only then replace those masses by their
lower bounds. Each is at least $.995t$, while the two positive
masses are at most $1.001t$. This uses $t\ge T/66$ and
$t\ge T/2$, respectively. The identity
$2\sum_{j=1}^{64}1/(j(j+2))=1.5-1/65-1/66$ follows by
telescoping. It gives the stated $C$, including the close
third-row comparison below $.474$.

On major arcs $X<545$ through $L=24$, since for odd
$q\le215$ one has $q/\varphi(q)\le35/16$.
Above that threshold use $X<3L^2<1.91\sqrt T$.
At the lower scales the wave error is bounded by a linear
function of $\sqrt X$ plus a positive multiple of its inverse
square root. The endpoint comparisons after including the
geometric model discrepancy give less than $.078$ in every
case. Factoring the cubic and integrating its constant
remainder costs less than $.002$, using $2K(Q+1)$ and the
two different choices of $K,Q$.


## TG-OFC09. Local comparisons and integration

Lines 432–586. The two intervals at a fixed denominator and
numerator have identical energy by the exact sign on translating.
The maximum denominator for the inner part is $8100$ and
$4\cdot8100^2<2^{28}$. A different major center cannot meet a
retained interval by $2(1+24)(215)(8100)<2^{28}$. For this step
$L\le24$ and the first choice of $K,Q$ is used. The local wave
and all modulus-one applications satisfy $X<3.82\sqrt T$.
Summing the exponentials over unit numerators gives, after the
Möbius sign, one except for the contributing powers whose
base divides $q$. At such a power the value is $1-p$.
The lost mass is at most $q(L+1)$. The separate bound $.014$
at modulus one yields the two factors $.997,.990$ before
squaring. Cauchy's inequality gives the $1/\varphi(q)$.
Integration of $T^2/r^2$ gives the two arctangent differences,
and translation doubles the resulting energies.

For $s=j\sqrt q$ the small-charge argument uses $E<.014$
when $q=1$ and $E\le.0176+.0042s$ for small $s$ otherwise.
The endpoints $0,14.5$ suffice to compare
$4.5(E+.000001)$ with the affine charge. On a minor part
with $q\le215$ the bound on the omitted major radius forces
$9.7<s<29.4$. This is why the $.16$ principal term never needs
to be used at the smallest charge. At $q>215$,
$q/\varphi(q)\le1155/480$ since $q\le8100$ is odd.
Using $r>1.86$ on the outer part gives the two possible principal
bounds $58/s^2$ and $125/s^2$. Their sums with the logarithmic
estimate $f(s)$ are convex, since the nonlinear terms are
positive multiples of $s\log s$ and $s^{-2}$. Comparing at the
two ends of each linear piece starting at $14.65j$ therefore
suffices. I verified all six printed upper comparisons.

For rational $x\ge4$, let $F$ and $F_o$ denote the harmonic
and odd harmonic sums. One has
$2F_o=F+(F-F(\cdot/2))$. Extending the trapezoids through the
next integer costs $1/(2x)$, and the difference term costs
$2/x$. Adjoining 3 in the weighted harmonic sum gives a further
$(\log 3-36/x)/6$, since
$2\Delta_3 F_o=2\Delta_3 F-\Delta_3 F(\cdot/2)$.
All subsequent prime increments are nonnegative. Thus the
error coefficient is $2.5+36/6=8.5$. The intercept
$.5+\log2+(\log3)/6$ exceeds $1.37$. This argument is on
rational samples and the coefficients are sums of rationals at
those samples. The breakpoints $j\sqrt q$ can be ordered by
squaring. Compare on interior rational samples in each component
using the same finite list. The endpoint named reals have
uniform approximations and the smooth primitive has bounded
derivative on the indicated compact interval. Thus the stated
integration needs no name for the discontinuous cumulative
function. Every factor multiplying the lower mass comparison
is nonnegative, including $D-.81$ in all four shorter rows.
The two denominators use the same function of $s$ with different
breakpoint lists, and no savings are charged in the final row.

## TG-OFC10. Improved singular sum and the counts

Lines 588–697. For odd $N$ the negative sign on cubing the
translated model cancels the sign from the exponential. Thus
the extended sums at the original and translated centers are
equal, giving twice the singular sum on odd squarefree $q$.
The proof inside B Lemma 7.7 applies to any cutoff here, even
though its printed bound was for a different overall sum.
At $Q\ge215$ the first three odd primes give their entire
product, and $\lfloor Q/43\rfloor\ge5$. For the primes 11 through
43 the coefficient of each subtraction is therefore at most
$(3/4)(15/16)<.705$. This remains valid without the positive
pair at 15, since that only lowers the sum. The tail over odd
integers gives $1/88$. This proves the common bound $.65$.

For the sharper bound of the second draft, the argument by
individual replacement is valid also when setting a positive
entry to zero. At every stage the subset of zero entries can
be deleted, and the coefficient of any remaining entry is a
truncated lower sum with nonnegative value by B's induction.
For $L\le24$ one has
$$
 N\le2e^{24}<
 11\cdot13\cdot17\cdot19\cdot23\cdot29\cdot31\cdot37\cdot41
 =1448810778701 .
$$
Thus beyond the first three primes at most eight negative
entries remain. Any one after 43 costs at most
$1/46^2<.705/36^2$. Subtracting the eight largest allowances
leaves more than $.6630349$. Subtracting a ninth would drop
that particular lower estimate below $.663$. The factor count
is therefore material.

The full periodic integral has coefficient
$(N+1)(N+2)e^{-2}/2$ as in B. At each odd $q$ there are
$2\varphi(q)$ centers. The discarded integral through the two
sides of each center costs at most
$(1/(216\delta_q^2)+64)/\varphi(q)^3$. With at most
$(Q+1)/2$ odd denominators this yields the displayed cost
$(Q+1)/(216K^2)+64(Q+1)/T^2<.0018$ in units of $T^2$.
Thus the new model comparison uses $.357$ only through $L=24$,
and $.350$ still suffices in the final row.

The product bound $4^m$ follows by the central binomial
argument. For powers beyond squares only odd bases occur.
After division by $\sqrt N$ the extra upper bound is
$\log N(1/(2N^{1/6})+1/\sqrt N)$, decreasing in this range and
less than $.4$ using $2^{29/6}>28$. Thus $1.8\sqrt N$ bounds
the total mass. The convolution uses the partial square bound
of §3, and the sum over the three possible coordinates costs
less than $.005T^2$.

Combining the model, cubic cost, square estimate, local
integrals and proper powers gives these exact lower comparisons
for the normalized odd-prime triple contribution. The displayed
fractions use the printed rounded constants.

| Version | $D$ | Lower comparison |
| --- | ---: | ---: |
| First | 1.06 | $907/106250$ |
| First | .94 | $34379/2400000$ |
| First | .65 | $347/20000$ |
| Five-row | 1.05 | $25313/980000$ |
| Five-row | 1.025 | $57293/2000000$ |
| Five-row | .975 | $829/25000$ |
| Five-row | .855 | $22259/480000$ |
| Five-row | .61 | $3739/100000$ |

The first version uses the crude $\log N$ bound on each
logarithm and coefficient 24. In the second, for the first
two rows one has $l(N)=30$, since oddness excludes equality
at $2^{29}$ and $20<29\log2$. Thus
$\log(N/3)/l(N)\le\log2-(\log3)/30<.657$.
For the others the coefficient $.6932$ suffices. Applying
the arithmetic and geometric mean inequality to the three
positive logarithms and then to the three primes makes the
larger precision useful. I checked the strict comparisons for
coefficient six. All odd-prime triples counted are among the
ordered triples defining $R(N)$. Allowing even prime terms in
that latter count cannot decrease it.

The estimates are weak inequalities on uniform names before
each variable sum or integral. No zero lists are selected jointly
over a variable set of conductors. Every additional group
computation, the shortest vector search, the 64 dilations and
the negative-entry bound use finite number arguments. The
transfer in B Lemma 8.1 therefore applies to the numerical
implications stated in both versions. I found no remaining
defect in the reviewed steps.

## TG-OFC11. Computational checks of the reading

I independently transcribed the printed arithmetic into
[margins.py](margins.py). This compares each printed upper bound
and lower score. To bound logarithms it finds two rationals
separated by $10^{-7}$ whose exponentials bracket the positive
input. Their order is certified by the positive series through
degree 48 with a geometric remainder. This is a different route
from the series in the manuscript. For comparisons involving
a term $p/v^{.9}$ the test subtracts the other upper bounds
and compares tenth powers. In the integral calculation the
combined coefficient of $\log(90/j)$ is $2D$, since the rising
piece at the right absorbs the $-.81$ in the terminal weight.
These checks require only rational and integer arithmetic.

The associated three diagnostics from the odd-frequency argument
were also rerun. The character computation checks individual
small cases, including the two adverse signs above, in finite
root-of-unity arithmetic. The direct denominator weights are a
diagnostic on the integrated argument. They are unnecessary to
prove the lower bound at all retained denominators. Each output
reproduced byte for byte using Python 3.9.6. From this folder
the commands are

```sh
python3 -I -B margins.py | cmp - margins.txt
python3 -I -B ../odd/checks/bounds.py | cmp - ../odd/checks/bounds.out
python3 -I -B ../odd/checks/slots.py | cmp - ../odd/checks/slots.out
python3 -I -B ../odd/checks/savings.py | cmp - ../odd/checks/savings.out
```

| File | SHA-256 |
| --- | --- |
| [Independent endpoints](margins.py) | `de065ee3c573e355446ecc2237b53aae27e292189009f7f6becec3aef6a18dc1` |
| [Their output](margins.txt) | `93b3bae37ce1b62e5db70bd5737cfe43287f221feb18ed93f3c93771c1e4be81` |
| [Bounds](../odd/checks/bounds.py) | `33c88444348f08fbd89a07f523e502e78ea680679ec54f86d5a08aec4a7e10cd` |
| [Output](../odd/checks/bounds.out) | `cb3fcd319cdd551220834e3a4b89a92864e1481839f47edc0ad9ae0bd37424ca` |
| [Character examples](../odd/checks/slots.py) | `116a81a985854648e5fafcba5090074c0700eeeefe01daa182a63d51a41320d8` |
| [Output](../odd/checks/slots.out) | `5c25c2eb02472b87cf70f7f25bd08078e8c9df7654ae90afe1ea77aaf30d2808` |
| [Direct weights](../odd/checks/savings.py) | `648af0ca8209c7183b683a5c01a98a9757c38affedc93ceab09461de33573137` |
| [Output](../odd/checks/savings.out) | `3e7df44e645277edbe2c46a67aa55c79cf9abc398e3be2dfe8f710847efc648f` |
