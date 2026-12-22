# Statements and applications

[One paper](../../releases/v1.49.0/double.pdf) · [Assembly](assemble.py) · [Computations](CHECKS.md) · [Findings and research](RESEARCH.md)

The public tags are `public-v1.49.0` and `hn-bounds-v1.4.0` in `elliotglazer/peano-proofs`. The argument is informal. The checks, including the independent implementations, are author-team checks. This record concerns finite mathematical results and the arithmetic interpretations specified below.

## HN87.1. Statements and the two comparisons

The vertices are distinct Euclidean points. For any finite set $P$ in the plane let $G(P)$ join every pair at distance one, write $n$ for its order and $m$ for its size. Adding the missing unit edges to a subgraph cannot lower its chromatic number. A minimal induced subgraph of chromatic number at least six has chromatic number exactly six, by deleting and restoring one vertex. These facts identify the two definitions of $n_6$ in the title and introduction.

[Corollary 2](../../releases/v1.49.0/double.pdf#page=2) uses HN87.3 on $G(P)$ and HN87.4–6 on the same points. For $n\le86$ the upper limit is $5n+37\le467$, whereas six colours require at least 468 unit pairs. This counts distances on the vertex set. It gives no 468-edge bound on an arbitrary sparse subgraph. The opposite inequality uses HN87.2 alone. Neither comparison assumes the other.

## HN87.2. Construction and higher dimensions

The [source comparison](assemble.py) retains §§2–10 of [the reviewed text](../../releases/v1.47.0/double.tex) verbatim. The numbering of Theorem 1, Corollary 2, Corollary 15, Corollary 18 and Theorem 25 is unchanged. In the introduction the lower bound and its proof have changed. The choice of $e$, modulus, algebraic parameters and upper-bound calculation in Corollary 2 are unchanged.

For each integer $e\ge0$ the weighted graph is common to the eligible $k=1,\ldots,5$. The periodic agreement bound is the hypothesis of Theorem 1. For $k=5$ the rectangular inequality, averaged over a random translate, gives the needed bound after division by $2^{26}$ and enlargement to all second endpoints. Thus $e=259025$, $m=2^{21}$ in the notation of Theorem 1, and $J+1400m+4=4366622785540<2^{42}$. The [construction record](../hn-459/PROJECT.md) covers the translation, fields, selection and [generator](../hn-459/generate.py). The [five-colour proof](../../releases/v1.16.0/bands.pdf) and [source history](../../verification/public/rotations.md) distinguish the proven inputs from attribution to Przybocki. The full graph was not enumerated.

For [Corollary 18](../../releases/v1.49.0/double.pdf#page=32) the dimension is an integer at least 16. The construction in $D=4\lfloor d/4\rfloor$ dimensions is embedded by zero padding. The loss in $D$ is at most three. The [higher-dimensional inventory](../hn-exponential/PROJECT.md), [sources](../hn-exponential/SOURCES.md), [Bessel and derivative checks](../hn-exponential/VERIFICATION.md) and [reviews](../hn-exponential/review/README.md) cover the analytic and integer arguments and the twenty separate thresholds of Theorem 25. The arithmetic classification follows the paper's finite interpretation in ACA₀ and [conservation for first-order consequences](../../verification/conservation.md). The planar lower estimate is a finite geometric and computational argument.

## HN87.3. The colouring bound

Sections 11–18 use entries HN468.1–4 of the [colouring record](../hn-468/PROJECT.md). [Proposition 38](../../releases/v1.49.0/double.pdf#page=62) starts with a minimal induced obstruction. Minimum degree at least five and codegrees at most two imply $11\le n\le186$ if $m\le467$. The event of exactly four monochromatic edges has to be charged with its actual configurations. The one-ray and ordered estimates bound the cost at each vertex.

The [degree recurrence](../hn-468/CHECKS.md) maximizes over a relaxation of every such nonincreasing degree sequence and gives 228807. Consequently the mean score is at most $9999499523517/2000000000000<5$, while every placement outside a null set scores at least five. In the earlier working text a separate calculation bounded the number of pairs at order 86 by 472. No step here uses that calculation.

## HN87.4. The crossing estimate

[Theorem 39](../../releases/v1.49.0/double.pdf#page=65) concerns arbitrary finite planar sets with $n\le86$. A least counterexample has $n>2$ and minimum degree at least six, since deletion would otherwise preserve the strict violation. Lemma 40 needs only three marks per circle. The endpoints of the $2m$ circular arcs therefore occur singly or in pairs. For each repeated pair keep just one arc uniformly and for each singleton keep its arc with probability $1/2$. Each arc has marginal probability $1/2$, so the expected size is $m$. Two crossing arcs survive together with probability at most $1/4$, including zero for arcs of the same pair. The local perturbation bounds the crossings by circle intersections away from marked vertices. Each common mark consumes an intersection and each pair of centres more than two apart has no intersections.

The required external result is Büngener and Kaufmann, [Graph Drawing 2024, LIPIcs 320, Theorem 6(a), p. 29:4](https://doi.org/10.4230/LIPIcs.GD.2024.29). The sampled graph is simple with $n>2$ vertices even if some are isolated. Apply the linear lower bound $(73m'-305(n-2))/18$ to its crossing number **before** taking expectation over $m'$. Compare [the published versions](../hn-468/PROJECT.md) and [source checks S01–S02](../hn-85/proof/INVENTORY.md). The separate journal inequality is unnecessary. The paper proves the arc count directly.

## HN87.5. The distance estimate

Every unit pair gets the symbol $\ast$. The ordinary value 1 remains available for interpolation. In Lemma 41 a square at a vertex counts each diagonal term twice in the global sum and each mixed term twice at that vertex, accounting for the factor $1/2$. In Lemma 42 the [rational data](../hn-459/lower/eighty-six/five/after466/eightyseven/witness.txt) and [integer checks](CHECKS.md) cover ordinary triangles and triangles with one special side, including degenerate faces. Triangles with two unit sides are counted by the common neighbours of the remaining pair. An equilateral triangle occurs three times, giving the divisor three in $h(\ast)$.

For a pair with two common neighbours the opposite pair has those two original endpoints as common neighbours. The resulting involution pairs the two diagonals of a unit rhombus. Their squared lengths sum to four, also when one length equals one. This accounts for the separate test at $(\ast,\sqrt3)$. For an ordinary side $r$, evaluating the triangle bound at $(0,r,r)$ and completing a square gives $f(r)<1/1000$. An actual unit side instead uses $f(\ast)<55/100$. Each side belongs to $n-2$ triples, so the deficit from 84 is $86-n$. These are exactly the losses in [Proposition 43](../../releases/v1.49.0/double.pdf#page=67).

## HN87.6. Endpoints and strictness

For $m\ge5n+38$, the degree estimate alone rules out $3\le n\le78$. In the remaining range two points farther than six apart give disjoint closed neighbourhoods, each of size at least seven. This yields $F\ge7(n-7)$ and a contradiction with margin at least $974/3$. Otherwise apply Proposition 43. Its lower bound increases with $m$ and the crossing upper bound decreases. The least difference at $m=5n+38$, $79\le n\le86$, is $14137/15000$ at 86. This proves Theorem 39. The [two implementations and array calculation](CHECKS.md) include tests of the adjacent integer thresholds.
