# Arithmetic of components in variable dimension

**Verdict.** The argument in [the manuscript](../transfer.tex), from `closed-group` through
`component-general` and its two corollaries, works in $I\Sigma_1$. No step requires stronger induction.
Here are details of the uniformity checks. All tuples, tests, lists and permutations in this argument are
**coded**, including in a nonstandard model. Finiteness means existence of a covering list. For a set in a matrix group
include the determinant inequation when computing its affine dimension and its bound $B$. The degree bound at a node is computed
on that node's test.

## Elimination and induction

Use the ground field construction and `qe`. A constructible test is a quantifier-free Boolean combination
of polynomial tests with coefficient labels in the coded field. On fixing all but $t$, the generic truth
value is obtained by replacing each equation by the test that all its coefficients in $t$ vanish. Off the
roots of the product of the specialized nonzero polynomials this is the actual truth value. A finite
fibre therefore has size at most the sum $D$ of the $t$-degrees. Its elements can be listed by splitting
these univariate polynomials, deleting duplicates and testing membership. In the cofinite case the same
procedure lists the exceptions. An internal list of cofinite conditions has a simultaneous solution by
testing one more distinct label than the sum of the exception bounds. This also proves that a cofinite
fibre cannot be finite, by avoiding any proposed covering list.

For existence in the fibre use one elimination of $t$. All the resulting tests are again quantifier-free.
The Euclidean algorithm branches on polynomial coefficients, with the number of remainder steps bounded
before each division chain. To process many coordinates, iterate **this fixed operation on codes**. Given
a coded satisfying assignment, induction records forward evaluations. Conversely one records successive
lifts, again by existential induction. No truth predicate for ring sentences of varying
alternation depth occurs.

For a weight $w$ use disjoint tests for its finite levels with default $-\infty$. Let $E_t w$ be the
maximum of the highest attained value and one plus the generic value, with missing values interpreted as
$-\infty$. The first uses the existential projection of each level and the second uses the coefficient
tests above. These operations and the construction of a new disjoint level list are primitive recursive.
Empty level lists represent the constant $-\infty$. Equality of two represented functions is a primitive
recursive test by eliminating one tuple witnessing disagreement. This applies also when their lists of
levels differ.

Here is a precise induction for specialization. Fix an arbitrary tuple of parameters $u$. After $j$
eliminations compare the list constructed with free parameters and then evaluated at $u$ to the list
constructed starting with the specialized test. Assert **absence of a disagreement on the remaining
coordinates**, tested as above. At $j=0$ this is substitution. The next comparison follows since
identical fibres have identical attained and generic values. This proves compatibility at all $j$ by
induction on a decidable test. Generalize over $u$ afterwards. The same comparison proves independence of
the description. It also transports equalities through any suffix of eliminations.

## Dimension and overlap

Write $I_S$ for weight zero on $S$ and $-\infty$ elsewhere. The operator $E_t$ commutes with adding a
constant and with maximum over any coded family. For finite attained maxima take a witnessing coordinate
and list position, and for generic values use simultaneous avoidance. In particular
$$
 E_t I_X=\max\{I_{X_0},1+I_{X_1}\}.
$$
Eliminating the other coordinates gives the displayed dimension recurrence. This can also be checked on
the binary projection tree, by first expanding all levels and then checking from the leaves up. On
eliminating the last $b$ coordinates of $X\subseteq k^a\times k^b$, specialization proves that the
resulting weight at $x$ is $\delta X_x$. With $S_i=\{x\mid\delta X_x=i\}$ it is
$\max_{0\le i\le b}(i+I_{S_i})$. Eliminating the first $a$ coordinates gives the fibre formula,
including empty fibres.

For a swap it suffices by the maximum rule to consider one level set on a plane. Value zero requires a
nonempty finite projection with only finite nonempty fibres over that projection, hence a finite nonempty
set by the degree bound. Conversely a finite nonempty set gives zero. Value two means a cofinite base
with cofinite fibres there. Avoid the finitely many base exceptions and the zeros of a nonzero
coefficient of each nonzero atom, then avoid the roots in the remaining coordinate. This realizes the
generic pattern inside the set. The nonvanishing of the product of the nonzero atoms therefore defines a
nonempty principal open contained in it. Conversely any such open has cofinite fibres over a cofinite
base in either order. Thus the two orders agree, also for the remaining values $1,-\infty$. For a
variable permutation take a list of adjacent exchanges bounded by the square of the arity. The induction
compares outputs of the two orders by the decidable equality test. It never quantifies inductively over
all sets or potential principal opens.

For the overlap assertion of `dimension` start with the **given** list of full-dimensional subsets. Each
expansion sends a first-case member to $Y_0\cap X_0$ and a second-case member to $Y_1$, breaking ties
once. Here $d=\delta X$. The first projection loses only a subset of $X_1$ of lower dimension. The second is
full-dimensional in $X_1$ since it has dimension $d-1$ and $\delta X_1\le d-1$. The child overlap bounds
are $rD$ by counting points and $r$ by simultaneous avoidance. Each inclusion, dimension and overlap
check is decidable, the last by testing a tuple lying in too many listed sets. An empty child receives no
members. Thus a primitive recursive tree of at most $2^{m+1}-1$ nodes for arity $m$ suffices. Verify the
hypotheses level by level, then the numerical inequalities in reverse order. Dimension zero and $D=0$
need no extra induction.

## Maximality and the component

For fixed $H$, the predicate that a proposed list has $j$ members, each contained in $H$ with dimension
$\delta H$, pairwise disjoint, is primitive recursive. Code length is unrestricted. Existence of such a
list is $\Sigma_1$ and downward closed. Without a greatest attainable $j$, induction on this existence
predicate alone would reach $B(H)+1$. Thus `scores` applies, with maximality used only **after**
induction. Fix a member $X$ of a longest list. Any two disjoint full-dimensional constructible
subsets of $X$ could replace it in the list, contradicting maximality.

Once $X$ is supplied, the test for $K$ in `component-general` is computed by projecting the equation
$z=gy$ with $y\in X$ and applying the parameter calculation to the symmetric difference. The
disjointification argument uses only a given list of translates and finite union. One can test for $j$
inequivalent representatives in one existential tuple for each $j\le B(H)$ and recover a longest tuple by
lifting. Its inverses give representatives on the other side. For $Y=(X\cap Ka)a^{-1}$, the incidence set
$\{(g,x)\in K\times Y:gx\notin Y\}$ has fibres $Y\setminus g^{-1}Y$ over $g$. Each is small, giving
dimension at most $2d-1$ if $d>0$ and the empty set if $d=0$. If $K\setminus Y$ had dimension $d$, the
bijection with $Y\times(K\setminus Y)$ would instead give $2d$. In particular a coset cannot contain
full-dimensional intersections with two disjoint members. This verifies the asserted equality of the
maximal score and the index.

For both the closedness and product arguments there are at most $(s+1)^{n^2}$ monomials of degree at most
$s$. Independent evaluation or coefficient rows can be chosen in a single field tuple by testing minors.
In `closed-group`, left substitution by an invertible matrix preserves the degree filtration and has
inverse given by the inverse matrix. The minimum vanishing pattern uses a finite mask, and the product of
the nonvanishing atoms has degree at most the sum in the original test. Product nonvanishing for an
arbitrary list follows by induction on the prefix with a witness of nonvanishing. These arguments use the
chosen codes as parameters, without retesting maximality in the induction formula. Given a homomorphism
with constructible graph, a component preimage is obtained by one projection, and the induced map of
coset sets is injective. Thus the corollary on maps uses only finite-index minimality.

For a preassigned finite list of groups maximize the **total** of the scores. Failure of maximality in a
single position would improve the total. The component test is computed from the selected member in each
position, so the whole list of tests exists without an induction asserting that earlier choices are
maximal. This maximization does not supply a primitive recursive bound on auxiliary descriptions, a
uniform decision procedure for the product property, or induction along a chain depending on such
choices. The [degree bound](../transfer.tex) and [projection proof](../T15/Projection.md) give a separate primitive recursive procedure for computing the component. [The centralizer section](../T03/section.tex) uses the uniform formula for it.
