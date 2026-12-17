# Large integers in ternary Goldbach

Tracked author verification of the Fourier module, 17 December 2026.
The locations and digests here refer to the named source snapshots.
The integrated author check and any later amendments belong below
this first record.

## Scope and trust boundary

[Current module](../large.tex), section `cf:section`.
[Snapshot 04](../drafts/04-large.tex) has SHA-256
`1a4365fb5d0e521c55a57e1d0455b9529b2c039adc463031aa0f172f65b3353f`.
Its Theorem `cf:large` concerns each odd integer $N\ge132000000000000$
separately. It needs the primitive inequality `gr:end` only at
$t=N,N/2$, rational twist $\beta$, and conductors $d$ satisfying both
$4d^2\le25N$ and $d|1-2\pi i t\beta|\le3.55\sqrt t$. Repeated primes
are allowed. The proof uses the coded analytic argument of
[primitive, snapshot 03](../../grid/drafts/03-conductor.tex),
SHA-256 `1ccab87e49aadfa869051bf93e9f17d6c2486c7dc9a14b4ce135b0b24b19e1cb`.
In that theorem the estimate follows under exclusion of accepted
cyclotomic records at $d$ itself. The verification of that implication
is separate from the proof conditional on the estimate here.
The passage from the analytic theory to the first-order consequence
and the small integers lie outside this module.

[Palomar source list](palomar.tsv) binds inspected sources in
[the reference project](https://github.com/elliotglazer/ternary-goldbach/tree/bfc85f92f9b4bb369dd488316342444b3da4a666)
to individual digests and immutable paths. In particular
[the analytic outline](https://github.com/elliotglazer/ternary-goldbach/blob/bfc85f92f9b4bb369dd488316342444b3da4a666/research/analytic.md)
describes the two-scale energy method and the need to couple the
two minor-arc estimates. The reference supplies approach, conventions
and target constants. All applications are proved in the integrated
paper. There is no invocation of a result on the authority of an
unpublished proof or a formal checker, and no external theorem in
the passage from `gr:end` to `cf:large`.

## Claim and application ledger

**TG-C01. Names and Fourier extraction.** Snapshot 04 lines 25–99,
`cf:series`, `cf:tails`, `cf:energyid` and `cf:cubeid`. Inputs are
`gr:names` and `gr:calculus` on names, elementary functions,
subdivision and the fundamental theorem of calculus.
The estimates $\sum_{n=0}^H n^j\rho^n\le j!(1+t)^{j+1}$ for
$j=0,1,2$ use tuples with the sum first fixed and then relaxed.
For terms through a common cutoff the tails are controlled by
$2(1+t)^3/H$ for the weighted wave and $(1+t)^2/H$ for the geometric
wave. Multiplying by characters or indicators leaves the bounds
unchanged. The Lipschitz estimate is $4\pi(1+t)^3<13(1+t)^3$.
For the periodic principal model its denominator has lower bound
$1/(1+N)$ and its Lipschitz bound can use $2\pi(1+N)^2$.
Hence rational sample points suffice for every integral inequality,
including on open interiors of the complementary intervals.
The two coefficient identities reduce to the finite integral of
$\mathrm e(k\alpha)$, using integer $k$ and intervals of length one.
In the cube, three positive indices adding to $N$ are each at most
$N$, so the coefficient stabilizes at that cutoff. Compare Palomar
`Coefficient.coefficient` by file and declaration name. Uses include
TG-C02, C04, C05, C07 and C08. No dominated convergence is invoked.

The arithmetic applications in this module use positive integer
factorization by bounded trial division, Euclidean cancellation,
unit group tables, finite subsets, elementary recurrence on prefixes
and rational arithmetic. Bounds on real errors are inequalities of
names given by uniform rules using these data. Such weak comparisons
are $\Pi^0_1$, so one can add the inequalities or multiply identities
of the names by prefix induction in $\mathsf{RCA}_0$. For example a
length $m$ product with terms of norm at most $B\ge1$ needs individual
absolute errors at most $\varepsilon/(m(B+1)^m)$ when $m>0$ and
$0<\varepsilon\le1$. All required indexing and precision requests
are numbers. No induction predicate quantifies over a new sequence
of arbitrary analytic witnesses.

**TG-C02. Character transfer.** Lines 101–185, `cf:error` and
`cf:wave`. The unit group in `gr:characters` has normalized
counting inner product. In the expansion of $\mathrm e(bu/q)$
the coefficient is the average against $\overline{\psi(u)}$.
This puts $\psi$, hence the corresponding primitive $\chi$,
in `gr:end` with its original sign of $\beta$. The squared norm
is one. The $\ell^1$ bound follows by expanding the square and
summing $2xy\le x^2+y^2$. The principal coefficient is
$\mu(q)/\varphi(q)$ by inclusion-exclusion even when $q=1$.
The minimization in `gr:characters` factors through one exactly
for the principal character. For each slot $d\mid q$ implies
$dr\le X$ before invoking `gr:end`. The upper bound for the
discarded mass follows by grouping powers of each $p\mid q$,
then taking the finite first difference against the majorant
$C(\ell+k/t)$. In that calculation
$(1-\rho)\sum_{k<m}k\rho^k+m\rho^m=\sum_{j=1}^m\rho^j$.
The cost is $D+\sqrt q(U+D)$, with both the removal from the original
sum and the extension for each primitive counted. The $580$ term
becomes $580qr$, the main term gets $\sqrt q$, and
$5.25+2(.87)<7$. Compare Palomar `BadPrimes.bad_mass`,
`FullWaveComparison.wave_from_primitive_characters`,
`SharpContour.char_allowance`, `SharpWaveAt.SharpWaveAt` and
`SharpWave.sharp_wave_error`. A finite arithmetic enumeration of
primitive descents and a common tail for the critical inequalities
avoid gathering any analytic zero lists over $d$ or $\chi$.
Used at TG-C04, C05, C07.

**TG-C03. Endpoint and budgets.** Lines 187–236, `cf:log` and
`cf:budgets`. Inputs are the log and exponential laws and
`gr:numbers`. The lower endpoint check uses $N_*^2>2.719^{65}$.
The tangent inequality extends $A^4<.098\exp(A/2)$ from $A=32.5$
to $L=\log N$ with no calculation of a real maximum. Substitution
in the normalized error gives exactly $1.045P D'+580P^2/L^3+
7PL/\sqrt N$. All three upper bounds have been checked at the
stated rational majorants. In particular the true first claim
is below $.003091$, leaving room to replace $N/z$ by a geometric sum.
The weak bounds and strict headroom are independent of all rounding.
Compare Palomar `SharpCutoff.log_132e12` and
`SharpNumerics.sharper_log_fourth`, `sharper_major_budget` and the
two `sharper_minor_*_budget` declarations. Used throughout C04–C08.

**TG-C04. Both masses, partial and integral energy.** Lines
238–264, `cf:energy`. At $\beta=0$, $q=1$, $b=0$ the needed conductor
is one. Here $(0,1)=1$, $X=1$, $M=t$ and either scale has log above
31. Both positive mass bounds therefore dominate their finite prefixes.
The inequalities $\Lambda(n)\le L+u-1$ and
$u-1\le\exp(u-2)$ at $u=n/N$ give the stated pointwise inequality
after multiplication by $\Lambda(n)\exp(-2u)$. Damping at $N/2$
accounts for the factor $1/2$ in $1.001(1/2+.14/A)<.505$.
The integral uses C01. Compare `SharpEnergy.mass_weight_point`,
`SharpEnergy.partial_fourier_energy` and `SharpMass.energy_of_uniform`.
Uses include the minor arcs, cubic replacement, and the fixed-coordinate
convolution at C08.

**TG-C05. Partition and minor arcs.** Lines 266–347, `cf:arcs`,
`cf:length`, `cf:totient` and `cf:minor`. Rational $L_0$ is queried
once. The upward shift gives $L\le K\le1.005L$,
$L^2\le Q\le1.02L^2$, including equality of a rational square
with an integer. Distinct centers have distance at least $1/Q^2$
also across zero. Each sum of two radii is at most $4K/N$,
strictly smaller by the $L^5/N$ bound. The two half intervals
at zero give one full radius on each side. For a rational point
outside, the least circular gap among $m+1$ residues is at most
$1/(m+1)$. Coincident residues give exact approximations, and a
gap across zero changes the subtracted integer. Upon division
and reduction $q\le m$, $q|\beta|\le1/(m+1)$ still hold, with
$m=\lfloor2.5\sqrt N\rfloor$ taken by integer arithmetic.
Thus $X^2\le(2.5^2+(2\pi/2.5)^2)N<3.55^2N$.
For $X\le.1\sqrt N$, either $q>Q$ or the sample is outside the
arc of that fraction. These alternatives give the same principal
allowance $.36N/L$. The large case uses $\varphi(q)r\ge
X^{3/4}r^{1/4}/2$, hence the allowance $.01N/L$. The product of
the exceptional prime factors bounding $q^3/\varphi(q)^4$ is at
most $8(27/16)<16$. Both cases give the same closed conclusion
$.43N/L$ for the actual wave. No uniform sign choice in $X$ is
used. The integral pays $.43\cdot.505=.21715$.
Compare `ArcsTotient.totient_cube_le`, `SharpArcs.sharper_minor`,
`SharpAtoms.indexed_atoms_disjoint_sharp` and
`SharpIntegral.uniform_minor_integral`. Used at C07 and C08.

**TG-C06. Signed denominator sum.** Lines 349–428, `cf:singular`
and `cf:recur`. Reduction of $(q/p)b_p$ modulo $p$ gives a
bijection since $q$ is squarefree, leaving the phase $-Nb_p/p$.
The corresponding local sum is $p-1$ or $-1$ before the Möbius
factor. At $q=1$ the product is empty. At $2$ the oddness makes
the factor $1$. For squarefree odd subsets, the all-negative
bound starts with $F(P,0)=0$ and $1/2\le F(P,Y)\le1$ for
$Y\ge1$, by the one-prime recurrence. For arbitrary assignments,
the change at one prime is a nonnegative multiple of a smaller
truncated sum. The induction over subset sizes is on finite
rational lists, including all lower cutoffs, and licenses taking
the all-negative minimum. Every subproduct of $3,5,7$ is included
even at $Y=105$. The worst remaining subtraction is bounded
by the three explicit primes and the sum over all odd numbers
starting at $19$. This yields $>.63$ twice, as needed at C07.
Compare Palomar `Ramanujan.coef_eq` and
`SingularWindow.truncated_lower`. The new inequality and smaller
cutoff use neither the enumeration to 200 in `SingularBase` nor a
limit of a singular series.

**TG-C07. Cubic replacement and geometric term.** Lines 430–534,
`cf:geometric`, `cf:replace` and `cf:model`. From C05,
$X\le q+4\pi Kq/\varphi(q)\le6L^2$ and $d\mid q\le Q$.
For $v=z/N$, $\exp(-v)=\rho_N\mathrm e(\beta)$ and
$0<|v|\le1/2$. Summing the exponential remainder gives
$|1-\exp(-v)-v|\le |v|^2$ and hence the cost at most 2.
The prefactor has modulus at most one. The pointwise budget
$.0031N/L$ covers C03 and this extra 2.
Factoring the cubic and applying $2xy\le x^2+y^2$ gives the same
$4.5,2.5$ coefficients as `SharpIntegral.cube_difference`.
With C04 and the rational length bound the cost is $<.0071N^2$.

The new geometric period argument replaces
`PrincipalTransform.central_integral` and
`SharpPrincipal.restricted_model_lower_sharp`. The unweighted
geometric series begins at zero, so the surviving indices have
$\binom{N+2}{2}$ choices and weight $\exp(-1)$ each. There is
no rescaling of the period and no extra factor of $N$. Inside
a tenth of zero the reciprocal is at most $1/(6|\beta|)$ away
from zero. Outside it is bounded by 4. Integration on both sides
from $\delta_q$ gives the factor $1/(216\delta_q^2)$ and the
remaining length costs at most 64. The absolute sum over centers
multiplies this by at most $1/\varphi(q)^2$, so the full cost is
$\le QN^2/(864K^2)+64Q<.0012N^2$.
The phase at each center is $\mathrm e(-Nb/q)$. The real lower bound
from C06 and the full coefficient is strictly greater than
$.2305N^2$ even after that truncation. Used in C08.

**TG-C08. Proper powers and conclusion.** Lines 536–561 and
3–15, `cf:large`. The real part bound from C04, C05 and C07
survives subtraction because the total coefficient in C01
is nonnegative real. A fixed proper power in any one coordinate
leaves a sum over distinct indices on either remaining side.
The half-sum of squares controls the pair, so C04 suffices. Group
powers by prime bases up to $\sqrt N$ to get total bad mass
$\le\sqrt N L$. The three choices of position account for every
bad triple, possibly more than once. The strict survival margin is
$.2305-.0071-.21715-.00015=.0061$. Thus a bounded search for a
prime triple cannot fail. Compare Palomar
`SharpIntegral.primes_of_uniform_integrals` and
`SharpFourier.ternary_of_uniform_fourier`.
The finite-cover interval of `tg:finite` overlaps $N_*$. In a
first-order failure implication for odd $N\ge7$, smaller $N$
are therefore impossible already by the integer cover. For larger
$N$, $d=1$ suffices in C04, $d\le m$ in C05, and
$d\le Q\le1.02L^2<2.5\sqrt N$ in C07. These are all the uses of
C02. Accordingly the contrapositive with the localized
`gr:primitive` requires only the existence of an accepted record at
some $d$ with $4d^2\le25N$. This names the cyclotomic polynomial
$\Phi_d$ irrespective of coincident cyclotomic fields.

## Arithmetic cross-checks and the historical findings

The checks are auxiliary to the proofs above. The paper contains
the finite scalar comparisons and their justifications. No statement
in the argument is imported from these test outputs. From the parent
of this directory use

```sh
python3 -I -B checks/fourier.py | cmp - checks/fourier.txt
```

The checks were run twice with CPython 3.9.6 and its standard library,
once saving [the output](fourier.txt) and again comparing exactly.
The [program](fourier.py) has no input files. All fractions are built
from integers or decimal strings. The [Palomar list](palomar.tsv) is
a provenance index. Digests of these three files are

| File | SHA-256 |
|---|---|
| `fourier.py` | `cfa416d982832732bd62cf0d3af04dff975c105d8b99f784797a9dc34603832d` |
| `fourier.txt` | `75de0a881837469e418b165a87b53dcab1144bb84265e833ad1f14fff8436d70` |
| `palomar.tsv` | `1f3fac13653c08feff09eb6f5ca7cd94f27e7bf31860258a4774835cabc5038b` |

**TG-C09. Rational bounds.** The 47 groups use the rational envelopes
for $\pi,\exp(1),\log2$ from `gr:numbers` as numerical inputs.
They check the endpoint, derivative slope, log consequences, mass
and energy constants, the three scaled errors, the separation and
angular comparisons, geometric truncation and proper-power costs,
and the surviving margin. The script checks the constants once
their analytic reductions have been made on paper. It also rejects
four false comparisons involving an increased kernel constant, the
two independent worst minor-arc allowances, a larger model loss, and
a weaker second moment. Failure of an individual budget under those
changes does not exclude other proofs with different constants.

**TG-C10. Finite examples.** For $1\le q\le214$ and thirteen target
values, count the exponents $-Nb\bmod q$ over the units and reduce
the resulting integer polynomial modulo the monic cyclotomic
polynomial. This is independent of the signed product computation.
Every remainder was constant and the weighted coefficient agreed in
all 2782 cases. Separate tests ran through all subsets of
$\{3,5,7,11,13,17,19\}$, both possible assignments at each selected
prime and every cutoff where a product enters. All 78125 changes had
the stated positivity and monotonicity properties. There are also
5934 rational circle examples with exact hits, reductions and wrap
gaps, and 160 finite cubic counts. Four deliberately incorrect
coefficient values (including $q=1$, even $N$ at $q=2$, an inverted
sign at $3$ and a square modulus) and early truncation of a geometric
cube were all rejected. These are bounded examples. The general
proofs are TG-C01 and C05–C07.

**TG-C11. Findings, resolutions and snapshots.** The following
files are original working notes and drafts of this argument.
The initial versions are preserved for the history.

| File | SHA-256 |
|---|---|
| [Design](../notes/01-design.md) | `9a0730e35fca5724dc4161f44f028c383e23eaa2f8feaaafdbfd16d88464646e` |
| [Discrete model](../notes/02-discrete-model.md) | `40e910d4f0770955a912255aa8383f72d44b118c03693b9079d55a78a0d389ee` |
| [Draft 01](../drafts/01-large.tex) | `f4970bed3da0d42d1e0cbcc4d171684bf7b50fe4b4a37039ffe6d0a35fcf7cce` |
| [Draft 02](../drafts/02-large.tex) | `2d4fca5e05e3c0b47daeec0878a4a28a057c911ca1eada4362add46079538c6f` |
| [Draft 03](../drafts/03-large.tex) | `b3e01acda9889fe3cd67714c640537d490794a24d31f8d564c1d1b228b88a757` |
| [Draft 04](../drafts/04-large.tex) | `1a4365fb5d0e521c55a57e1d0455b9529b2c039adc463031aa0f172f65b3353f` |
| [First checker](../drafts/01-fourier.py) | `fe3fd9735ca9b37af47188311ec9f7ff4a9af8bb28eef585bf6c6ace2075de97` |

* The initial design considered a separate large period and a buffer
  for the principal integral. The second note records the direct period
  with a slightly larger tail and unchanged strict conclusion. The
  direct model is the one in every paper draft.
* In draft 01, the obsolete TeX command `\cal` failed in the common
  preamble. Draft 02 uses `\mathcal`. Draft 01 also described a
  square comparison at the sample. Squaring alone does not remove
  $\pi$ there. Draft 02 uses the same closed conclusion in both
  cases, which suffices without deciding a sign table.
* The first checker passed its scalar and coefficient checks but
  failed its requested coverage of a nontrivial denominator reduction.
  Sorting equal residues by increasing index made them consecutive at
  the reduced period. In the active test, order ties at zero with
  index zero first and the greatest tied index second. This stays
  within the circle proof and exercises the reduction. The independent
  counts and all nine deliberate mutations then passed on replay.
* Draft 03 marks the exact primitive inequality, spells out the
  integer in the small-gap argument and strengthens the printed final
  lower bound from $.006$ to $.0061$ using the same strict arithmetic.
  Its assertion for all $N$ has a uniform analytic premise. The local implication for one conductor
  range was requested afterwards. Draft 04 states and proves that
  version, rechecking the three calls to `cf:wave` in C04, C05 and
  C07 as above. The corresponding primitive statement was localized
  between [its draft 02](../../grid/drafts/02-complete.tex) and
  [its draft 03](../../grid/drafts/03-conductor.tex). The analytic
  inequality stayed the same.
* A local wrapper compiled draft 04 under Tectonic 0.17.0 with the
  revised common preamble and placeholder cross-references. A former
  compact header had requested an uncached subscript font. The
  revised text header avoided this request. The wrapper checks TeX
  layout only. It does not supply external dependencies.

No unresolved mathematical objection to the conditional Fourier
deduction was found in this pass. The underlying primitive estimate,
the integer cover and the first-order transfer require their own
verification.

## TG-C12. Weighted gaps, 17 December 2026

The ledger through TG-C11 has SHA-256
`d469c81f768635b3eb8878b57159c6d3b1c2462b59edf97a8fd321b606e932d3`.
[Assembly 02](../../drafts/assembled-02/goldbach-isigma1.tex)
has SHA-256 `0c170165988b051e5fa07b2d46d0615e595957f9d7c7226c7ea2ce72b0afbbeb`.
Its lines 1538–2098 carry the 04 version of this component.
I checked its application in lines 2185–2211 under the historical
bound $4d^2\le25N$. Its primitive component is the 04 version
also checked in [the primitive review](primitive-review.md).
The subsequent uniformity supplement in TG-CR08 leaves the
primitive inequality and both scales unchanged.

[Snapshot 05](../drafts/05-large.tex)
has SHA-256 `2eab3ee68328555aa1ce0f77543b2f2ad27deb377cedf4f331cac240e79255f2`.
This sharpens the local hypothesis in `cf:large` and its consequence
in TG-C08 to $d^2\le4N$. It changes the denominator choices of
TG-C05 and the corresponding local checks at TG-C07. The following
records cover this revision.

* At lines 266–303 the major-arc bound
  $Q\le1.02L^2<2\sqrt N$ follows by `cf:log`.
  The two masses remain conductor one.
* At lines 304–347 the radius of the character estimate remains
  $3.55\sqrt N$ but one uses only $0\le j<h$ with
  $h=1+\lfloor2\sqrt N\rfloor$. Every sorted residue keeps its
  original index. All index differences are positive, even in ties.
  Their absolute values sum to at most
  $2\sum_{j<h}|j-(h-1)/2|=2\lfloor h^2/4\rfloor$ since each
  index is used twice. Summing the desired right sides
  $1.1-.2\Delta_i/h$ gives at least $h$, which is the sum of
  the left sides $h g_i$. The chosen inequality is weak, so no
  all-equalities exception occurs. An integer shift accounts for
  the wrap. Subtracting in the reverse order may change the sign
  of the offset and does not affect any modulus. Reduction gives
  $q\mid k$ with $1\le k=\Delta_i<h$ and $q|\beta|\le g_i$.
  The gap choice is a finite rational test at each sample.
* For $u=k/h$ the squared parameter divided by $N$ is at most
  $4.001u^2+\pi^2(1.1-.2u)^2$. This uses $4N<h^2<4.001N$
  without replacing $h$ by $m=h-1$ in the gap-sum argument.
  The maximum over $[0,1]$ is below 12. Thus both the wave
  allowance and the stricter conductor restriction hold.
  At lines 348–370 the previous split into two $X$ ranges
  applies unchanged. The principal contribution depends on
  actual exclusion from the arc, not on a lower bound for the
  selected gap.
* TG-C06, C07 and C08 now start at lines 372, 453 and 559.
  The check $d\le Q<2\sqrt N$ in C07 and the gap bound
  $d\le q\le k\le2\sqrt N$ exhaust all nontrivial conductors.
  Rechecking the integrations, signs and survival coefficient
  gives the same strict $.0061N^2$ margin. The conclusion
  uses no common set of witnesses for the chosen denominators.

A direct substitution of the smaller $m$ in the earlier *shortest*
gap argument would fail. [The working note](../notes/03-weighted-gap.md)
gives a genuine minor-arc sample at the odd target
$144000024000001$ where that particular approximation violates
the needed wave range. The weighted selection succeeds there.
The note also gives a quadratic-weight variant outside the stated
theorem, using $2d^2\le7N$.

## TG-C13. Supplementary replay for TG-C12

From the same working directory as in TG-C09, run

```sh
python3 -I -B checks/gaps.py | cmp - checks/gaps.txt
```

This was executed with CPython 3.9.6 after saving the initial output.
The [exact comparisons](gaps.py) use integer and rational arithmetic
with no external input files. They give the upper endpoint of the
linear envelope as $1874283899/156250000<12$ and also check the
constants of the optional variant. Across 16632 small sorted
residue lists, all have eligible weighted gaps, including cases
of coincident residues, a gap above the average, a wrap, and a
nontrivial reduction. The deliberately adverse shortest-gap
example uses the lower bound for $\pi$ to reject that choice
and the upper bound to check the interior gaps. The finite cases
do not prove the general approximation claim.
The TG-C09–10 script retains the older unweighted comparison
for the historical version. The new argument is proved directly
at lines 309–347 of draft 05.

| File | SHA-256 |
|---|---|
| [Weighted note](../notes/03-weighted-gap.md) | `0947e65a6a303ed5d25f31214ac88df0c1d1f2949280a274bda299818e9e2b38` |
| [Supplementary check](gaps.py) | `4433c7d7215a07adf833f7af624ac149a6948704a2454833f756479da50a92d6` |
| [Output](gaps.txt) | `53df81ee5370650d0f7f87c94181a7b065ae2aea93016647f17e16d37aa587d0` |
| [Primitive review](primitive-review.md) through TG-CR08 | `3270756a2fdfda8fb989151da7b8773df6bdabaff26aed6526f3dd9343724832` |

## TG-C14. Integrated check and quantitative consequence, 17 December 2026

The ledger through TG-C13 has SHA-256
`0013379a2de55e0b0e5796c72f974bed4c34f9c81fecdb5fdb9a919f722031d9`.
The following table identifies the two integrated versions checked.

| Version | SHA-256 of TeX | SHA-256 of PDF |
|---|---|---|
| [Assembly 03](../../drafts/assembled-03/goldbach-isigma1.tex) | `ec5f83371dee4d9c1067ad12ff3ad0c0eb92b9bccdd1fada10a4b5bd61c41539` | `d88d30d24fe621ff68b0eec4adad755d1b1d19554331899b75e3fc122f15c7f6` |
| [Paper](../../article/goldbach-isigma1.tex) | `10aa75dfe52fe24827e4082ed952fbd07fc75ed042d124e390c6c53d3cad8a43` | `3ce929a3887f1b43b380f75bf6dc26cab97554911b8ca375e9f452821b633596` |

I compared the hashes and included text for all seven components
against each assembly's own index at the time of the check. The
references below are to the last paper. Its lines 316–1605 carry
[primitive 05](../../grid/drafts/05-uniform.tex), SHA-256
`848f4789394f9ea562aea0bb9a8dbd49348fe0df68a6915ba018a34942c4a181`,
as in TG-CR08. Lines 1608–2191 carry [large 05](../drafts/05-large.tex)
as in TG-C12. In assembly 03 those ranges are 317–1606 and 1609–2192,
respectively. The three changes after assembly 03 are the scope of
the table size at line 80, the explicit qualification of both
implications at lines 147–148, and the name $D(n,v)$ for the
trace test at lines 2297–2298, distinct from the count $R(n)$.
These agree with the proofs below. The latter distinction was a
notation concern in assembly 03, with no mathematical change.

**Analytic scope.** At lines 1610–1622 the required input matches
lines 1474–1487 and their quantifiers. The regularized conductor-one
case supplies both masses, including the scale $n/2$ when $n$ is
odd. Its logarithm is at least $32.5-\log 2>31$. All other calls
use scale $n$ on rational samples. The conductors divide the selected
denominator, so lines 1875–1881, 1916–1954 and 2078–2085 verify
$d^2\le4n$ and the wave range, with the factor $|1-2\pi i n\beta|$
present in the latter. Thus lines 2279–2299 need only exclusion at
each of these indices. Lines 1595–1605, 1661–1691 and 1780–1786
allow summing the resulting comparisons on the names supplied by the
series. Each instance may use auxiliary contours. The sums use no
simultaneous table of contours over samples or characters.

**Ordered representations.** Lines 113–116 and 125–130 define and
bound a count with order and repetitions. Lines 1693–1706 show
that the coefficient counts precisely ordered triples of positive
indices, weighted by $a_n$. The signed-sum and principal-model
arguments at lines 1981–2058 and 2113–2164 and the two errors
at lines 1911–1977 and 2072–2111 give the strict coefficient
bound used at lines 2166–2172. After removing proper powers the
surviving weight $W$ satisfies $W>.0061n^2$ by lines 2173–2190.
The remaining nonzero terms have three prime indices. Each such
triple contributes exactly $e^{-1}\log p\log q\log r$ since
$p+q+r=n$. It appears once in $R(n)$ by choosing its first
two entries, even with a repeated prime. At lines 2301–2314,
\[
   .0061e\,n^2 < eW\le R(n)(\log n)^3
             \le R(n)l(n)^3(\log2)^3 .
\]
The least $l(n)$ with $2^{l(n)}\ge n$ is available by a search up
to $n$. Lines 464–469 give $e>2.7$ and $\log2<.7$.
Since $21\cdot.0061\cdot2.7=.34587>.343=.7^3$, the displayed
integer inequality follows with its strict sign. This argument
uses every odd $n\ge132\cdot10^{12}$ under the local exclusions,
including the overlap with the finite computation. The finite
computation alone does not prove the representation count.

**Return to arithmetic.** At lines 2194–2277 I checked the path
construction for the first-order return. The finite path traces
are persistent on extensions. If the no-success tree $U_0$ has
an empty level, the largest successful empty-level index $j$ is
at most $m$ since $U_{m+1}$ is infinite. Paths in $U_{j+1}$ then
have a witness at $j$ and none above $j$ through $m$. The maximum
uses a bounded range and an enumerable test. Closure under relative
recursive definitions again gives joint bounded traces. Both the
count and the local failure implication are first order, and the
trace relation includes the index bound. The abstract and
Theorem `tg:main` follow at this conditional strength. The
corollary at lines 138–148 uses the proposed separate proof of
the numerical hypothesis. This review does not certify that proof.

## TG-C15. Finite overlap and final replay

I checked the transfer from the calculation at lines 178–313 to
lines 2280–2289. For $n-2=a+hv$ in the stated range one has
$t+K\le v<BW$, so every permitted witness $s$ leaves
$t\le v-s<BW$. For $b>0$ a removal at bit $x$ uses $i=x+c$
in the short sieve and $j=bW-c$. Their sum is $bW+x$.
For the prime test, the order modulo each prime divisor of $1+hj$
must contain the whole power of two dividing $hj$ and in particular
$h$. Thus testing divisors congruent to one modulo $h$ through
the square root suffices. For the largest possible $j=480W$ the
trial count is $87$. The table of $64h$ bits has $2^{23}$ entries
in the largest row. The interval endpoints overlap and the last
one is $132216273240065>132000000000000$. The separate representation
of $7$ starts the cover. These facts justify using the analytic
theorem at every potential failure.

From the parent of this `checks` directory I replayed the following
under CPython 3.9.6, obtaining exact agreement in each comparison.

```sh
python3 -I -B ../finite/sparse.py | cmp - ../finite/receipts/standalone.txt
python3 -I -B checks/gaps.py | cmp - checks/gaps.txt
python3 -I -B checks/fourier.py | cmp - checks/fourier.txt
```

The [sparse computation](../../finite/sparse.py) has SHA-256
`ffb37a0ddb957ff2c9d36cdc63bfec1327265ed82cdd4c0ded9f3a785423eb32`
and [its output](../../finite/receipts/standalone.txt) has
`9ed455257f67e4d378f3e119de240c3a3200f511a9f2a1872de6fdc45561bd45`.
This replays the primary algorithm. The independent certificate
check lies outside this pass. The other two programs are the
supplementary tests of TG-C09–10 and TG-C13.

I found no remaining mathematical objection within this review
of the conditional result. The checks are paper-level author
verification and the listed computational replays.
