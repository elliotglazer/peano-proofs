# Third combined paper, an application check

17 December 2026. I checked the first two saved assemblies and
the ensuing text below. This is an author check on the analytic
sections, with the earlier checks on the two-sieve cover and the
shifted lattice retained. My scope here is §§1–2, 6–8 and the
applications to §7 of the supplied results in §§3–5. In particular
this record does not verify the separate proposed proof of the
extended Riemann hypothesis. The implication in the main theorem
has a numerical hypothesis. The corollary states the further
dependence explicitly.

| Version | SHA-256 |
| --- | --- |
| [First assembly](../../../v3/drafts/01/goldbach-isigma1.tex) | `ef3b82c92078d64c649d8cbe1c77deea26da5e13f7bec38fcd0d10da562d3b4c` |
| [Character correction](../../../v3/drafts/02/goldbach-isigma1.tex) | `ecd1a532b9244437096c765e97b2dd5d4d03976a9b88db291e590051c933e4be` |
| [Clarified assembly](../../../v3/goldbach-isigma1.tex) | `be0cba255ec706d162f4f30f9fcf2934e5c9aec0ee6d4b74c2be0abc19e8894f` |

The underlying computations and earlier versions appear in
[TG-FC01–08](../review.md), [TG-FC09–10](../../../v3/finite/second/README.md)
and [TG-FC11–15](README.md).

## TG-FC16. Statement, finite overlap and paired estimates

Lines 74–241, 1337–1661. The tested input is the original
$\operatorname{Bad}_\Phi(d,w)$ of B with no height or record-size
cutoff. This matters because the residue argument in §6 uses
the full critical-line conclusion for a single primitive conductor.
The smaller numerical search in Y gives a separate strengthening
of the implication. It is unnecessary for this assembly.

The two original tables have $500000$ and $143023$ positions.
The bit for index one corresponds to the prime three in the
first list. The shifted positions start at index two, so the
smallest shifted target is six. The added representation of four
is used in the intervals through $2^{32}-1$. The larger bound
begins at $2^{32}$ and uses the two scales $n/2,n/4$,
of which the smaller still has logarithm at least $30\log 2>20$.
I matched the two-sieve assertions of lines 189–241 against the
independent calculation in TG-FC09–10.

I read the inserted quartic proof in §6, including the expansion,
both angular branches, and the comparison at $x=.56$, against
TG-FC11 and the last tests in [credits.py](credits.py).
The off-axis terms in TG-FC11 are unnecessary here. The secant
step uses $\log 2\ge2/3+2/81+2/1215>.693$. The paired primitive
bound follows with $.595$ from the opposite ordinates of the two
characters. The displayed $.607$ follows because the real slope
is nonnegative by the finite Poisson inequality. In the moved
integral $d,r\le\tau$ follows from $dr\le2.7\sqrt\tau$ and
$\log\tau\ge20$. Thus the zero residue contributes at most
$2.5\log d+20+\log\tau+\pi/2+1\le3.5\log\tau+23$.
The vertical integral, powers of $r$ and the horizontal error
in lines 1528–1555 require no larger scale cutoff. Only a
finite zero list for the chosen primitive character and its
conjugate is used. Taking the accuracy limit leaves inequalities
of the uniform names used in §7.

## TG-FC17. Assembly defect and correction

Lines 1803 and 1806 in the first assembly used
$\psi_0(u)$ under the sum over $\psi$ and in the conjugate
appearing in its coefficients. That would assign one common
function to the different Fourier characters. The symbol
$\psi_0$ is the digamma function in the subsequent inserted
estimate. In particular the displayed expansion could not
hold as a character expansion on the units.

The second version confines the renaming to the digamma insert.
I checked the two corrected formulas
$$
 \mathrm e(bu/q)=\sum_{\psi\bmod q} c_\psi\psi(u),\qquad
 \varphi(q)c_\psi=\sum_{u\in(\mathbb Z/q\mathbb Z)^\times}
                      \mathrm e(bu/q)\overline{\psi(u)} .
$$
Restoring the two incorrect subscripts in memory reproduced the
first reviewed digest. The next assembly changed only lines 1401
and 1901. The former now specifies evaluation at $x=0,.56$ after
taking the derivative with respect to $x^2$. The latter specifies
that the implication $q=1,2\Rightarrow r\ge100$ is used when
$g=2.12$. Both clarifications agree with the calculations.

I rechecked the consumers at lines 1807–1947. The coefficient
estimate is uniform in the character since the twists by units
have identical modulus, and the squared sum over all frequencies
is $q\varphi(q)$. For $p^a\Vert q$, the slots with nonzero
primitive value at a power of $p$ descend precisely to $q/p^a$.
Their orthogonality shows nonpositive mean of the logarithmic
derivative of the Euler series. Both primitive parities at
$q\ge3$ occur equally often. With $u=1/2+.65r$, the derivative
of $\log(u/r)-1/(2u)$ is $-1/(4ru^2)$, so the estimate giving
$g=2.12$ can be checked at $r=1$. The cases $q=1,2$ with
smaller $r$ keep $g=1$. The common coefficient bound permits
pairing before applying the primitive estimate. In particular
no equality of individual absolute errors is being used.
For $\ell=\log t\ge20$ the nonunit bound
$1.5(\ell/2+1)(\ell+1)<.867\ell^2$ and
$2(.867)\ell^2+3.5\ell+23\le2.2\ell^2$ both hold.
The pole comparison is
$.607(16)\sqrt{tX}/(r\varphi(q))\le19.424\sqrt t X^{-1/4}$.
Keeping that factor is used on the short-range minor arcs.

## TG-FC18. Conductor, averaging and harmonic comparison

Lines 1952–2183. The mass at $T/2$ uses only modulus one at zero
offset. At $T$ one has $4d^2\le4X^2\le26T=13N$ and
$dr\le X<2.7\sqrt T$ whenever $X^2\le6.5T$ and $d\mid q$.
The extent argument establishes those inequalities independently
of any wave estimate. The rational lattice is exactly that of
TG-FC04. In the doubling branch the integer numerator is odd.
In the shifted branch the original reduced denominator $q_0=2q$
satisfies $\varphi(q_0)=\varphi(q)$. Its only use is in bounding
the principal term on the original minor interval. No wave
at $q_0$ is needed. Thus a shift is compatible with the conductor
restriction. For the uniform mass at zero the tangent inequalities
sum to $1.001T(L+\log\log2)/2$, giving each selected $C$.
The shift itself contributes only $2L(L+1)/T<.000001$ to the
minor bound.

I checked the three short rows using TG-FC07, with
$U=21.7,22.5,26$. The last endpoint of the middle row leaves
$529921/1125000000$ below $.91$. The large range at lines
2151–2157 uses the split at $.2$ and the direct bound of
TG-FC14. I verified the principal estimate at both endpoints
and $D=.56$. Lines 2188–2332 use only bounded induction on
finite sets of primes in the singular sum. For $Q\ge460$ both
odd sums include the whole product at $3,5,7$, and for
$p\le43$ the lower cutoff is at least five. The additional
subtraction is bounded by $.705(.031)+1/88$. The extended
periodic integral counts weak compositions, with factor
$(N+1)(N+2)e^{-2}/2$ because $T=N/2$. The error through the
two omitted sides of the unit interval is
$QT^2/(864K^2)+64Q<.0012T^2$. This gives the stated $.3506$.

For lines 2335–2593 the bounds $X<4L^2$ in the shorter
range and $X<7L^2$ in the larger range give $X<2.5\sqrt T$.
The additional intervals use $X\le6.4(16384)$ in the shorter
range and no waves on such intervals in the larger range.
The model discrepancy is below $.078$ in units of $T/L$ in
both cases. The extra cubic term has normalized integral at
most $2.5(.078)^3(4.2)<.005$. At the unshifted centers the
Ramanujan sum over all numerators gives $1-p$ on an exceptional
prime power $p^j$ and one on the unit powers. This gives a
lower bound on the common-offset modulus, then on the energy
by Cauchy. The resulting numbers $.3177,.1277$ match the
two intervals in TG-FC13. I checked both the disjointness test
and the proof that intersections with major intervals involve
only the same center. The inclusion of zero uses both pieces
of the period.

The combined harmonic calculation has the same two denominators
and cutoffs as [the fragment](smooth.tex). Lines 2455–2486
give the estimate at integer cutoffs. For the new real
breakpoints the comparison in lines 2544–2574 needs only
rational samples, as the proof states. The interval subdivision
is finite and ordered by comparing squares. At every rational
sample the finite cutoff is obtained by ordinary division, and
the trapezoids extend to the next integer with the extra
$1/(2x)$ cost. The integral on each interval uses constant
rational mass and the explicit smooth primitive. The charge
$d(s)$ is continuous, including at 27 and 90. No contribution
from individual jump endpoints enters that integral. I reproduced
both credits in each row with [the rational checker](credits.py)
and the lower estimates in TG-FC13 apply.

## TG-FC19. Prime triples and first-order conclusion

Lines 2596–2653 and 2741–2786. The prime product induction is
at integer arguments. The even case uses the central coefficient
and the odd case uses the two equal middle coefficients, giving
the upper bound $4^m$. The cost of all proper powers uses
$C=.501$ as a simultaneous upper bound, with the partial square
sum estimate for a fixed term. The total is still below $.002$
as checked in TG-FC14. The remaining lower bounds for the
weighted ordered count are the three numbers in TG-FC13 and
the large-range bound $.3506-.56(.501)-.005-.002>.06$.
For odd $n\ge2^{32}$ one has $l(n)\ge33$, and in rows two
and three one has $l(n)\le34,38$ respectively. Thus
$\log(n/3)<v l(n)$ for the four displayed $v$. The product
of the three logarithms is at most $(\log(n/3))^3$, with
the exponential factor $e^{-2}$ common to every triple.
The four inequalities $a(2.71828)^2>v^3$ now give
$4R(n)l(n)^3>n^2$. This step uses no finite-cover hypothesis.

The first-order witness to failure of the numerical exclusion
consists of a conductor, an input and a trace of a bounded
test at that input. The conclusion at each scale compares
uniformly named series and slopes. Prefix induction on weak
inequalities suffices even though new analytic contours may
have been used for each estimate separately. Thus the stated
return from weak second-order arithmetic applies to both number
sentences. The problem in TG-FC17 is resolved in the last two
assemblies. I found no remaining issue in the checked steps.

