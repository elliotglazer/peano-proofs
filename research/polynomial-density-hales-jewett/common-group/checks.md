# Author checks for the finite common group

The component [return.tex](return.tex) is checked here at D2
`8374c7c23ae158731de5f7910a00d47700fa7c18b1e7bd223bb5ac1ec7cad2fe`.
This is the implication in [PROJECT.md](PROJECT.md), part of a larger
argument with the interfaces below. It is not a release claim for
the surrounding proof. See the [original mathematical notes](development.md).
The source identification is in the project brief. The source version
read is 2612.02600v1, whose relevant printed pages correspond to
PDF pages 29, 32–34 and 82–86. No external theorem is invoked.
Labels here refer to the arity paper.

## CG-01. Normalization and simultaneous exponent tests

Lines 12–54 use the input as in the preprint's Corollary 12.4 and
Lemma 13.1. The only observation needed in addition to the incoming
chart is a finite tuple of unit phases on its probability space.
For every projection pattern of the random subset having positive
mass, the monomial condition is measured in the original probability
law. This avoids treating conditional moments in the selection event
as unconditional ones. The construction does not require the selected
subset to be sampled jointly with a fresh copy of that chart.
An orthonormal list is more than needed. The three-sign example in
CG-D1 rules out silently extending the condition to all coordinates.

The phase normalization is simultaneous over the finite relation
tests. One positive box at each scale suffices, since all the finitely
many almost sure equations hold together. With any two unit vectors
in the same small box the product error for a relation is at most
$2b$ times the largest component discrepancy. One can use this bound
on the positive-box event directly against the limiting deterministic
point. There is no extraction of arbitrary sample paths. The needed
events and expectations are covered by [probability.tex](../arithmetic/probability.tex)
`4520286f0928d8eebed0343a035ec6b186003668b8c2a7194db0e148225f91d7`,
`pa:pointwise` and the integral discussion following its proof.
These are number predicates on the same incoming probability table.

## CG-02. Separation by a finite group

Lines 52–87. The elementary determinant argument replaces the closed
torus construction of §13.1. A maximum nonzero minor exists after finite
enumeration, allowing the order-zero minor $1$. Expansion by the last
row and the cofactor identities imply the rational span test and the
integer inclusion $\Delta v\in\Gamma$. More explicitly, if $P$ is the
chosen square matrix and $w$ the coordinates on the selected rows,
then $P\operatorname{adj}(P)w=\det(P)w$ by expansion along a row
(the mixed terms have repeated rows). The augmented determinants
force the same solution on every remaining row. The determinant
bound for $h<b$ is $2^{h+1}(h+1)!\le2^b b!$. For $h=b$ only the
integer inclusion is needed. Both the lower bound on the modulus
and divisibility by the minor are important, as the diagnostic
negative examples illustrate. This argument uses no classification
of compact or finitely generated groups. The exact tests of a
primitive root and character orthogonality are supplied by
`ram:characters` at lines 142–188 of
[translations.tex](../ramsey/translations.tex), read at
`d47425a612eb0dec2238f47c8dbdfa260ac5ed2510db6cc1d686dae9b26d0bc5`.
In particular the dot product modulo $M$ is nondegenerate by testing
on coordinate units even for composite $M$.

## CG-03. Coupling and mass loss

Lines 89–120. In the group average with multiplier $\chi_i$ the
surviving frequencies satisfy $m-e_i\in\Gamma$ because the density
uses $\overline{\chi^m}$. These are all inside the larger box used
in CG-02. The scalar has no adverse contribution when $i$ was
omitted from $S$. For an included coordinate the shifted exponents
$r+e_i$ indexed by distinct $r$ are distinct. The sum over the
eligible $r$ therefore contributes at least half the normalizer by
pairing with $-r$, including the single fixed point $r=0$. Nonnegative
coefficients prevent cancellation when averaging over subsets.
The factor $1/2$ is attained for a single uniform third root and
this kernel. The preprint's larger coefficient is unnecessary.
Both averages of the kernel are exactly normalized, and its density
is at most $2^b$ because the normalizer contains the term one.
Support is retained for all group elements simultaneously.

## CG-04. One list and uniformity in its group

Lines 124–169. The inputs are the finite character lemma above,
`ram:translations` at line 190 of the same source, and
`ram:ordered` at lines 251–259 of
[ordered.tex](../ramsey/ordered.tex), read at
`a8ca69843728bf91e24ad51703656788a84272517df6255e1b463009a345e72c`.
The latter covers word colorings by taking dimension zero, including
any common exterior. All restrictions used are plain and ordered.
Products with auxiliary singleton letters admit the same projection
to edge bits. The former input allows the number of translations to
be chosen before the target of the first thinning. Its weighted
sum bound is applied to the average of the squared Fourier coefficients
of the tests at one word. Summing the individual mean square bounds
costs $b_0^2|W_{s'}|$, where $s'$ was already fixed before choosing
$\eta$. At first coloring all the translation phases must be compared
as a list. A single basepoint then succeeds for all tests.
Circle phases multiply, so the two discrepancies add on the final
support. This proves the needed finite version of §13.2.

## CG-05. Extremality and the order of limits

Lines 173–292 implement §13.3 with the conventions in
[the D1 interface snapshot](drafts/d1/TEAM.md). The detected label
must lie in a fixed finite test list. The chart dimension may grow,
and the number of phases and size of the finite common group may
depend on it. The lower bound depends only on detection and inclusion,
since the color rotation costs at most a factor of two. The signed
difference of the unnormalized tilts equals the single weighted
expectation. The changes of normalization cost at most $\epsilon$
in the difference. Both tilting factors lie in $[1/2,3/2]$. The
small error in the midpoint and the estimate for the separation
therefore survive simultaneous rational approximation. The last
coloring is uniform in the incoming law because there are just
$|B_q|+1$ tests in each list and all are bounded.

The compactness check uses the finite-slice case of
[compact.tex](../arity/compact.tex) read at
`0dd30e72a4075c7ffcf91e7d438f35effce2524df98e15cee65cda8bcf1ee479`.
Coded rational laws supported on legal liftable charts exist
with the stated relaxed bounds by rounding on the same finite sets.
Least witnesses for all dimensions come from this fixed number
predicate. Bounded-vector extraction for the two sign laws uses
the same subsequence and one label. Restricting to each fixed size
and taking the finite law limit for that size can be done in
parallel. Prefix restriction fixes prefix sites singly and zero
crossings of prefix and tail, including crossings with omitted
tail sites. It realizes all the new slices with a common lift.
The limiting midpoint equality holds on every atom of $B_q$.
The strict inequality uses the chosen real test. Thus even if
the final laws are not themselves extreme, they contradict extremality
of $\mu$.

The inputs `leaf:common`, `am:incident` and `am:prefix` at this stage
are the declared internal interfaces, whose proofs are separate.
Under those interfaces the implication has no further unresolved
mathematical premise. A check of the final joined versions remains
necessary. In particular changing the detection tests as a function
of chart size would require rechecking CG-05.

## CG-06. Versions and diagnostics

[D1](drafts/d1/return.tex), SHA-256
`7aa35640508bbf8df28ade2c23c78084ab6a4292f37532375d5e8330bb16057f`,
used an arbitrary sufficiently large multiple of $\Delta$. D2 fixes
one value and spells out the minor enumeration. It also cites the
shared elementary character lemma and states explicitly the fixed
test-list condition. I rechecked the normalizations and use of the
translation and final coloring arguments after these changes.
The standalone tests used Tectonic 0.17.0 with
`tectonic -C --keep-logs test.tex` in the respective
[d1](drafts/d1/) and [d2](drafts/d2/) directories. These use the
copied preamble from [the arity module](../arity/preamble.tex)
and intentionally leave cross-module references and bibliography
to the main assembly. No overfull box was reported. The PDFs and
logs are layout aids only.

Run `python3 diagnostics/check_finite.py` with assertions enabled
from this directory. The [program](diagnostics/check_finite.py)
uses standard Python 3.9.6 and integers or fractions. Its
[observed output](diagnostics/observed.txt) records the sizes
checked. It enumerates all independent lists up to permutation
in the two-coordinate box, tests the annihilator rule against
direct small integer combination, and runs both coupling identities
and all one-coordinate retention tests on every nonconstant
three-sign uniform support and admissible subset. A third-root
case gives equality at the proposed retention constant. Four
negative controls omit phase normalization, divisibility or a
strict size bound on the modulus, or the joint-list hypothesis.
The [earlier version](diagnostics/pre39.py) stopped in Python 3.9.6
after the lattice test because `int.bit_count` was unavailable.
I replaced that popcount with a count in the binary expansion,
then reran all tests. None of these examples or implementations
is an input to a theorem.

## CG-07. Random incoming laws and current D3

A reviewer of the preceding list step asked whether choosing a
typical incoming law introduces a point outside the number predicates.
D3 [return.tex](return.tex), SHA-256
`43133f91049a2c8dde96483d0ba6119a77a0414a5a18c49d7db05e64399bd841`,
retains [D2](drafts/d2/return.tex) and adds lines 178–180 and
261–268. The proof can be made internally on an incoming law
given as a random parameter. Up through the rational bounds, the
operations are elementary table tests and integrations of bounded
finite products. Every selection in this calculation is by a
numerical predicate, with the nesting of boxes numerical recursion in
the earlier mass table. Thus the almost sure proof rule of
`pa:pointwise` applies. The existence of two rational laws on a
fixed chart space with these inequalities no longer mentions any
random parameter. It holds outright. This answers the concern
without needing a representative of a random equivalence class
in the original model. Subsequent subsequences use only those
number witnesses. I checked the later proof after this addition.
The same diagnostic typesetting command in [d3](drafts/d3/)
gave no overfull boxes. The first complete Ramsey
[translation module](../ramsey/drafts/01/translations.tex)
`0497ce8a99cdb683a1cb08cb569c24d930d36ec29dfe0ee00b5f2b6e291efbf9`
has as its first 324 lines exactly the hash used in CG-02 and CG-04.
The newly available [prefix module](../arity/prefix.tex), read at
`0eb023e1c3e18d2b324381c78851868cba5b6d2883f4b35159c404a96366448a`,
states and proves the exact heredity and uniform limiting assertions
used in CG-05 at lines 87–112. The remaining consumer checks against
`leaf:common` and `am:incident` await their actual formulations.
