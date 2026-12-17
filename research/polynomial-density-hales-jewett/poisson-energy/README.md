# Second review of the Poisson argument

17 December 2026. Protocol A, Hales–Jewett arity project.
This independent read uses [the indicator proposition](../poisson/poisson.tex)
at SHA-256 `f9f4876d68391987d709837ad807ce02dc7560dd4ad3b5d0bec5a42e2b1d4905`.
[Input digests](INPUTS.sha256) specify the versions, including
the companion [label lemma](../pair-root/labels.tex) and the
[application](../pair-root/counts.tex). Line numbers below refer
to those files. The review concerns the indicator implication and
its interface with the count argument. It assumes the earlier Ramsey,
compactness, arithmetic probability and induction results as proved
in this project. No result is inferred from the preprint that suggested
the construction. The Ramsey use is identified below. This record
does not certify the other alternatives in the density argument.

## PE-01. What is coupled

I first tested the assumption at Poisson lines 9–70. At a chosen
physical size the point types are deterministic measurable subsets
of a fixed intensity space. They are given by all site labels and
all bits. Equivalently the input is the finite table and one joint
law of all its cell counts with the chart, as specified at lines
36–42. The chart can depend on all those counts and additional
randomness arbitrarily. If labels were assigned adaptively to the
actual points after sampling the counts, this equivalence would
fail. The deterministic table is precisely what is used in
[the application](../pair-root/counts.tex), lines 26–98 and 286–416,
after conditioning on the table. There is no need for independent
couplings of the different responses.

For each size we may forget all types with *every* bit zero there
by taking the joint marginal. Among the remaining types those with
a specified bit zero must still be kept. The total intensity is at
most $b |W_n|$, including the case of empty cells of zero intensity.
Compactifying each cell count by the single end at infinity, the
finite count vector probabilities specify closed tests and leave zero
end mass by normalization. Truncating $\{Z_w>T\}$ loses at most
$b/T$ times the product of the sup norms of the tests. Thus the choice
of a size and coupling for each tolerance uses
[am:compact](../arity/compact.tex), lines 31–168, with specified
continuous tests. No uniform algorithm taking an arbitrary description
of a Poisson space as input is needed.

## PE-02. Predicting with invisible cells

At Poisson lines 75–118, the tests are physical unions of the
original types. Choice of the unions uses the coupling law, and
never the realized counts. For a failure at stage $k$, appending
the at most $k$ indicators makes the particular event measurable
even when its sets overlap or contain points previously invisible
at this word. Every newly tested count is a sum of new *nonzero*
code counts. The earlier visible counts are sums too. For the
failed monomial $U$ the change of the squared norm of its
prediction is therefore strictly greater than $k^{-2}$, by
orthogonal projection and Cauchy–Schwarz tested against that event.
There are $k$ bounded monomials. At most $k^3$ updates are needed,
hence at most $k^4$ bits and $k^5$ new intensity at that stage.
With padding this is a global alphabet bound across the chart.
Testing an inequality on conditional means only requires summation
over finite count vectors. The discarded tail is bounded by the
sum of the relevant means divided by the cutoff. Each conditional
test can be reevaluated from the original compact law and the bit
list. Thus variable many steps here are number recursion with one
fixed test predicate in the earlier table.

Here is a negative control distinct from a single-cell test.
Let two types invisible at a word have independent counts $U,V$
of mean $\log 2$. Include a separate independent positive-bit count
at this word. The two types can be visible at other words.
Let the response be one precisely when exactly one of $U,V$ is
zero. It is independent of either count individually, with mean
$1/2$. Doubling the first mean and deleting the second changes the
response mean to $3/4$ while preserving the joint law of $U+V$ and
the positive-bit count. Thus individual singleton queries and even
retaining only the sum could both miss a change. Before revealing
the sum the event $\{U+V=0\}$ gives absolute residual $1/8$. With
the sum revealed, the event $\{U=0,V=2\}$ gives residual
$(\log 2)^2/16$ since the prediction at sum two is $1/2$.
This exceeds $1/34$ by taking the first eight terms of
$\sum_{j\ge1}2^{-j}/j$. Both queries are allowed at large fixed
stages. The example tests the prediction mechanism only.

## PE-03. Order of the limits

For Poisson lines 120–207, the codes must be frozen before
restricting. A lower stage after restriction discards exactly
the invisible prefixes, and all finite restrictions and downward
stage maps compose. At fixed stage $l$ and logical size $m$ the
remaining mass is at most $|W_m| B_l$. The simultaneous selection
uses [ram:ordered](../ramsey/ordered.tex), lines 251 ff., on the
finite list of quantized intensities and joint-law tests through
the target size. These observations give color bounds independent
of the larger physical size. The case of zero logical sites is
essential for a common marginal. On the successive differences of
the increasing visible sets, later refinements also describe
probability tables after division by the piece masses. This
constructs the canonical intensity family. It also supplies the
joint law of the finite stage counts and responses at a fixed
logical size.

For one fixed cylinder $Q$ of the *joint* stage-$l$ counts its
preimage may vary arbitrarily with the physical size, still using
only physical type sets of intensity at most $|W_m| B_l$. Take $k$
larger than that bound and the stage, monomial, number of cell
queries and specified counts. Thus the same residual bound holds
before the limit for every sufficiently large size. At fixed $k$
the contribution for one local count list $u$ in the ratio of
lines 192–195 is bounded by its cell probability, including as
that probability tends to zero. The omitted tail costs at most
$B_k/T$ for total count cutoff $T$. This verifies passage to the
limit first at this $k$, with no uniform tail assumption as $k$
then grows. Increasing $k$ gives the conditional mean given the
whole local list by [pa:kernel](../arithmetic/probability.tex),
lines 134–220. Testing against all $Q$ proves `po:local` by
uniqueness. The shared kernel for each response follows by the
common one-word law and the determining monomials. The argument
does not assert any joint conditional product for the responses.

## PE-04. Zero labels and zero marks

I tested [pr:labels](../pair-root/labels.tex) separately, in
particular its use when two words give different site letters.

1. At lines 34–114 every deletion test under a single finite
   positive anchor keeps a word with a visible mark. Thus the
   conditional label law on a specified sublist can be read by
   deleting its complement. The two-list positive-square test
   removes dependence of the equal-letter pair moment on the
   intervening edge. For any two lists the remaining diagonal
   error is bounded by a constant times the sum of reciprocal
   lengths. To obtain the conditional product, first approximate
   each empirical polynomial by a test on fixed disjoint lists.
   Each designated position is replaced by long lists preserving
   all contacts to those fixed tests. Deleting all but a
   transversal gives its required original joint law, even
   for distinct letters. Averaging over transversals and using
   the same diagonal estimate yields the conditional product.
   A separate adjacent merge test preserving auxiliary contacts
   gives idempotence of each conditional single-letter law.
   The argument that its support is a subgroup and all masses
   are equal uses only finite addition and a maximum.
2. At lines 115–165 the common empirical observations can be
   realized on a disjoint cover by differences of anchors. For
   two auxiliary choices, interleaving the lists and prescribing
   cross contacts arbitrarily gives the same empirical limits
   in $L^2$ on each anchor. At a position on an overlap expand
   into $k$ consecutive copies in the full chart. Both
   observations still have their prescribed joint law by the
   restriction rule. On either anchor the copy frequency has
   squared error $O(|E|/k)$ relative to that anchor's vector.
   On their intersection bound each error by its own full
   anchor mass times this estimate. Sending $k$ to infinity
   proves agreement. The conditional mean of the density is
   one also after refining a single anchor to any finite positive
   test of its mark, giving the same one-word measure off zero.
3. For lines 166–219 it would be wrong to assert independence
   of the retained observations from every prefix sum. In the
   omitted-position check use one list of physical copies with
   the omitted letter and all its contacts prescribed. Crossing
   contacts separating the first $j$ and the later copies are
   chosen as the interior bit for that fixed omitted letter.
   Thus after omission every retained observation is identical
   for the different choices of $j$. In a merge the same is
   true with the two blocks covering the same whole list.
   The positive prefix sums of independent uniform increments
   on the subgroup are pairwise independent uniform. For a
   merge condition on the whole sum and take only proper
   nonempty prefixes, using the three resulting segments.
   Consequently the average of the pre-restriction densities
   has $L^2$ distance tending to zero from the post-restriction
   density. Pairing against the one bounded retained test
   suffices. This proves the exact identities for omission and
   adjacent merge, hence all the required plain ordered maps.
4. In the application an all-zero mark is the entirely invisible
   code, regardless of its label. A visible point can have a
   zero bit, and a whole point with all bits zero can be visible
   in later prediction coordinates. This is why the finite
   region $D$ is smaller in general than the visible carrier.

## PE-05. A finite check of the density

[controls.py](controls.py) uses a hidden choice between two pairs
of subgroups of $\mathbb Z/4$. The pairs for original letters
$0,1$ are $(\{0\},\mathbb Z/4)$ and $(2\mathbb Z/4,2\mathbb Z/4)$
with equal prior weight. Each original-letter pattern has unit
mass. Sample independent labels $\chi_i$ uniformly on its
subgroups and a uniform seed $s$ in $\mathbb Z/4$. Marks are
invisible at all words of other patterns. At a matching word
with binary auxiliaries $a_i$ and pair bits $x_{ij}$ the mark is
\[
          s+\sum_i a_i\chi_i+\sum_{i<j}x_{ij}\chi_i\chi_j
                           \pmod 4 .
\]
All four possible residues are visible. A bit can be taken to
test residue one. Under a restriction only the patterns agreeing
within blocks and matching the omitted sites survive. They
correspond bijectively to the logical patterns. Interior and
omitted-site terms add a constant to the uniform seed on
matching words. The surviving coefficients are exactly the
block sums and their products. This proves canonicity directly.
The edit multiplies the zero-label mass by the product of the
actual subgroup sizes before forgetting the hidden choice.

The script exhausts all 1,052 plain ordered maps from size $m$
to $n$ with $0\le m\le n\le3$. It compares the full restricted
label and mark tables before and after the edit against the
corresponding lower dimensional laws, with integer weights.
It also checks 73,140 retained zero-label cases for invariance
of the mark under all pair-bit changes. Simply multiplying
zero-label masses by $4^n$ would give total mass $189/2$ in
dimension three in place of $8$. Both this check and the
predictor test in PE-02 were run with `python3 controls.py` and
`python3 -O controls.py` under Python 3.9.6 with the same
[output](observed.txt). They are diagnostics only.

## PE-06. The finite carrier

At Poisson lines 209–245 it suffices to obtain the likelihood
ratio $t$ on $D$. That set is measurable already at stage one,
has finite mass and contains every contributor to every $Z_w$.
All partition ratios lie in $[0,|E|^m]$ by domination. The
conditional averaging relation gives the squared norm increment
identity. Refining the finite partitions therefore gives $t$
in $L^2(D)$ and the integral identity on all tests by density.
The operator $A_w$ on the whole measure space is an orthogonal
projection onto an isometric copy of $L^2(\sigma)$, identified
back with that space. Its finite approximants only use nonzero
prefixes, whose measures are finite. Density follows by
truncating first to a fixed visible prefix set, then refining
there. Thus $\|A\|\le\sqrt{|W_m|}$ with the manuscript's norm.

For lines 246–315 the admissible values of $b_0$ use exactly
$1-t$ on $D$ and bounded finite-carrier functions at most one
off $D$. Their images form a convex set whose distance to zero
is a numerical cut on rational finite-stage data off $D$. A
near-minimizing sequence has Cauchy images since the squared
distance of two images is at most twice the sum of their
squared norms minus four times the squared infimum. If the
infimum $\delta$ is positive, differentiation along a rational
segment from the limiting image yields
$\int b_0 G\ge\delta^2$. The sign on $D^c$ is crucial. Testing
with $-M$ on a positive finite piece of $\{G>0\}\setminus D$
and zero on its remaining complement off $D$ would make this
arbitrarily negative. Tests with $+1$ on $S_k\setminus D$
then bound $\int_{D^c}|G|$ by
$\int_D(1-t)G-\delta^2$. These trials are justified by
finite-piece approximation and clipping from above. Domination
now gives $G\in L^1(\Lambda')$ as well.

The balance at lines 284–299 needs canonicity at larger sizes.
I checked [ram:psigned](../ramsey/translations.tex), lines 19–140.
Its hierarchy identity uses exactly the maps retained here,
without offsets. The scalar functions are finite versions of
$q_w(z_v)$ extended by zero at the invisible mark. For each
map the *whole* sum on its image is integrable because this is
the pullback of $G$, with zero value if the point is discarded.
The integer identity therefore proves integrability of the
diagonal sum before integrating it. The latter integral depends
only on the one-word measure, which is common. Individual terms
of $G$ need not be in $L^1$. I checked also the three-coordinate
example in [PO-N3](../poisson/notes/obstructions.md). At level
$n\ge1$ the sum of the three terms is
$(-1/2)^{n-1}+2(-1/2)^n=0$, leaving only the root contribution,
changed by a factor two despite unchanged marginals. This
distinguishes the signed identity from a formal cancellation
using individual marginal integrals.

Passing to the limit in the $+1$ trial now bounds $\delta^2$
by $\int_{D^c}G\,d\Lambda'\le0$. Thus arbitrarily small image
norms occur. The finite approximation of $t$ on $D$ can be
made with the same error allowance because of the operator
bound. Every cell whose label is nonzero has ratio zero, since
labels were retained in the finite partitions. Null cells may
also be assigned ratio zero. This gives the asserted *exact*
zero on forbidden positive-bit cells and a finite likelihood.

## PE-07. Likelihood and attained law

For Poisson lines 318–400 use $0^0=1$. Each multiplier of the
likelihood transforms a Poisson mass of mean $s$ to one of mean
$us$, also at $u=0$. The identity on finer cells follows by
adding their intensities and counts. Outside the edited carrier
the multiplier is one. The count vector obeys the enlarged
equalities because each contributing point does. At a fixed
word the finite prefix counts have independent Poisson laws
with means $s_J$ and $s_J(1-c_J)$, where $c_J\le1$ and
$\sum s_J c_J^2<\epsilon^2$. Indeed the latter is bounded by
the squared norm of $A_w(1-u)$ by projection. The affinity is
at least $\exp(-\epsilon^2/2)$, so Cauchy–Schwarz gives total
variation at most $\sqrt{1-\exp(-\epsilon^2)}\le\epsilon$.
This estimate passes to the full local list by approximation
under the mean of both laws. No total variation estimate is
needed on the full joint chart.

The likelihood is a nonnegative integrable function of all
counts. Testing PE-03 against that likelihood times a bounded
test of the local counts, first truncating, preserves the same
conditional response kernel at each word. Thus adjoining the
response preserves the variation bound there. Sending
$\epsilon$ to zero at fixed logical size recovers exactly the
common law of the old response and its integer count. The old
closed constraints and equality constraints are retained by
compactness. No condition involving the actual real intensity
parameter need be included in the hereditary code. The common
Poisson marginal is controlled by the exponential moment as
claimed. The use of [pr:lower](../pair-root/induction.tex),
lines 78–146, therefore requires only $P(1)$ and the specified
extremality. The infinite intensity has throughout been
handled by differences of the finite carriers. The approximation,
projection and minimization steps form a fixed list of
arithmetic constructions. The unbounded indices are numbers,
including those for the words, counts, carrier levels and
Ramsey bounds.

## PE-08. Reading the actual input

I compared [the rate proof](../pair-root/intensity.tex), lines
17–164, and [the count proof](../pair-root/counts.tex), lines
26–417, against the proposition. These points were particularly
sensitive.

* At each exterior and before sampling unmarked bits and added
  letters, each retained $(r,z)$ receives one fixed type. A
  conflict is removed at the point itself. The discarded
  *observed* counts are negligible by [ap:rigid](../atom-pair/atom.tex),
  lines 399 ff., and the uniform second moment bound. It is the
  observed counts that need this approximation. The retained
  *point* types satisfy the block-sum implication exactly.
  For a new switch at $\beta$, choosing an entry of the present
  list, the change in the matrix acting on $s$ vanishes by the
  two block sums. The reverse assertion starts at the other
  word. An old switch keeps the entire projection table by
  its earlier equality. These operations commute with fixed
  auxiliary offsets. Hence after the allowed window selection,
  even if it uses offsets, every subsequent plain ordered
  restriction is covered.
* The full marked counts are bounded by the sum of counts on
  finitely many shorter readings because a hit in an extension
  forces a hit at some shifted setting of the other marked
  letters, by orthogonality. At this fixed number of marks all
  moments used for passage to the limit are bounded uniformly.
  For a minimal deficient tuple the factor
  $N^j/|L_0|^n=|F|^n$ in the convolution estimate agrees
  with the stated counting convention. Distinct hits exclude
  the two-isomorphism obstruction. For full span the diagonal
  quotient leaves the skew phases, including possible
  order-two terms. Every nonzero skew form vanishing on the
  diagonal subgroup uses two different slots, so the
  [cross estimate](../atom-pair/atom.tex) applies. These checks
  explain the passage from joint factorial moments to the
  count law in the consumer. That passage conditions only on
  $\nu$ and uses the exponential bound from the fixed truncation
  $L$ for the sum of counts. It asserts no independence from the
  old response.
* The rate vector has the enlarged equalities off the marks and
  is invariant under permutations of the first $n$ physical
  unmarked positions. All active sites in that prefix lie in
  the first $n$ active sites. The disjoint prescription argument
  applies, so [pr:lower](../pair-root/induction.tex) yields the
  old marginal $\rho$ given the limiting vector, simultaneously
  for each word. The joint response law still need not equal
  its original unconditioned law. In the tail test the counts
  are invariant only under the unmarked $C$ shifts needed
  there. Averaging squared modulus over the whole active list
  costs $o(1)$ by [ap:remove](../atom-pair/atom.tex), lines
  10–28, before forcing. The resulting pointwise lower bound
  $k\tau$ on the count event survives clipping and testing
  against the limiting intensity.
* On the window every Poisson tail at threshold $k$ is at
  least $\exp(-b_0)a^k/k!$. The strict gap $k\tau-\kappa$
  is fixed before the number of marks. Clipping the finitely
  many scalar components of the response has uniform marginal
  error by the conditional marginal laws and
  [pr:extreme](../pair-root/extreme.tex). A fixed centered
  continuous bounded test therefore works at every required
  word. Selecting one admissible conditional intensity with
  [am:event](../arity/compact.tex), lines 231 ff., gives
  precisely a deterministic finite type table and its Poisson
  coupling. Combining equal restricted types sums independent
  Poisson variables. This verifies PE-01 at the point of use.

No unresolved objection arose to this implication or its
input match in these versions. The diagnostics do not test the
asymptotic estimates. A change to the law of point types, the
query class, the admissible restrictions or the equality
conditions would require a new check.
