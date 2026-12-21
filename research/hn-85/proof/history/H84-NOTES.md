# Research notes and findings

## Research record

**R01. Random placement.** The inverse uncovered area in the six-colour
construction is useful for seven-chromatic graphs. Its proof concerns the
event that a translate misses every deleted point. Merely discarding a
sixth colour in that construction would leave a much larger hole. The
earlier five-colour covering by Parts, [arXiv:2010.12668v1](https://arxiv.org/abs/2010.12668v1),
gives an area argument through 24 vertices. Averaging monochromatic unit
pairs rather than missed vertices is the more productive starting point
for the present problem.

An independent-set variant illustrates the loss. A six-chromatic graph
minus any independent set needs at least five colours. Even using the
reported \(v_5\ge28\) and a simple triangular packing of open discs of
radius \(1/2\) with centres two apart, the expected remainder has size
\((1-\pi/(8\sqrt3))n\), giving only \(n\ge37\). More generally, if a
three-colourable partial pattern has a remainder with unit-pair
probability \(p\), every placement of a six-chromatic input leaves a
nonbipartite remainder. It must contain at least three edges, hence
\(mp\ge3\). The special case with four old colours is much more useful.

For a partial five-colouring with holes, let \(b(x)\) be the smallest of
the five fractions of the circle about an uncoloured point \(x\) already
covered by one old colour. Give a hole that colour and count residual
conflicts. The probability of an oriented edge meeting such a blocker is
the integral of \(b\) over the holes divided by the period area. Allowing
either endpoint to be the hole doubles this quantity. The probability
that both ends are holes must also be included unless independently
controlled. This procedure amounts to an upper estimate on the
monochromatic-pair probability of a fixed five-colouring. Instead, the
successful argument chooses the fifth class after placing all vertices.
It may move vertices initially outside the exceptional edges.

**R02. The repair with three bad pairs.** For two bad edges, moving one
endpoint of each to an independent fifth class suffices unless the four
ends form a \(K_4\). Three disjoint bad edges lead to a subtler issue.
An independent transversal may fail even for a triangular prism. The
stronger move first places an independent set \(S\) in the fifth class.
To free colour \(i\) at another vertex, all its remaining \(i\)-neighbours
can join that class if no common neighbour with \(S\) has colour \(i\).
At two vertices of \(S\) the two-common-neighbour inequality has no
slack. It forces the third-edge obstruction to be two triangles with a
joining edge. Repeating the move at a fixed end of that edge translates
the opposite edge into a new monochromatic unit pair. This gives a
short proof without a graph enumeration.

**R03. The first numerical bound.** Use hexagons of width \(99/101\)
and rotate and translate uniformly. With \(t=2\arctan(1/10)\),
\(u=20/101\), \(w=99/101\), the unweighted probability is bounded by

\[
 \frac4{\pi w^2}\left(
 2wu-2w^2t+(2w^2+1/2)\frac\pi6-
 \sqrt3(w^2-w+3/4)\right)<4/393.
\]

The bound follows from the two slice integrals in the article with
weight one on each interval. The alternating arctangent series to its
fourth term, \(1.73205<\sqrt3\) and \(333/106<\pi<355/113\) suffice.
Hence \(m\ge394\). At \(n\le73\), the crossing cap is at most 1391
and the journal crossing lower bound gives at least 1588. Thus the
argument without the four-edge enumeration proves \(n\ge74\).

**R04. The four-edge calculation.** It matters whether the edge is
inside one hexagon or crosses between two same-colour translates. The
integral for the second type before multiplying by \(4/(\pi w^2)\) is
\(\tfrac12(t-wu)-\tfrac{\sqrt3}2(1-w)^2\). Consequently a moderate
increase in width makes it inexpensive to charge the second type
extra. For a same-cell bad edge, an equilateral completion lies too
deep inside a neighbouring hexagon to have another same-cell bad edge.
This removes many obstruction patterns.

The initial graph search enumerated the possible adjacencies between
the ends of four disjoint bad edges. A two-colour interchange condition
in that search simplified to the independent-partition lemma in the
manuscript. A repeated test of the common-neighbour requirements reduced
the possible graphs to four, each with a matching whose colours are all
different. A new integer program constructs these graphs without a
preselected list, checks the two path cases as well and excludes every
remaining placement. The exploratory search is not an input to the
integer checker.

**R05. Direction identified at H79.** If a graph with exactly four bad edges
requires at least \(b\) inter-cell bad edges, the weighted inequality
\(A+(1+1/b)B\ge5\) follows. The next direct step is to keep the
constraints on previously ignored common-neighbour pairs and to track
which triangular completions can actually have specified colours. An
unresolved enclosure gives neither a counterexample nor a proof.

**R06. A geometric restriction.** The first apex estimate puts the
third vertex of an equilateral triangle on a same-cell bad edge too
deep inside its own cell to take part in another same-cell edge.
For the new test it must also be excluded from a bad edge going to a
different hexagon. The circular bound on the apex region alone is
too weak for some widths. Projecting the midpoint parallelogram on
each facet normal gives a strict gap to the six nearest cells of
the same colour. Thus a triangle on an active bad edge of type A
is impossible even with type B edges elsewhere.

**R07. Recovering previously omitted cut requirements.** A common
neighbour of two adjacent points can only be one of two equilateral
completions. In the coordinates of the paper these are linear
functions of the endpoints and their difference. Intersecting the
three expressions for each choice discards boxes close to the
cell boundaries. For nonadjacent centres the two possible points
can be enclosed by a single square root, provided the centres
are certified distinct. An enclosure containing zero distance
leaves the option open.

**R08. Result at H82.** These tests suffice to exclude four bad
edges with at most one inter-cell edge. This changes the weight
in R05 to \(3/2\). With \(w=1591/1609\) the expected weighted
proportion is below \(5/450\). Therefore 451 unit pairs are
necessary. The crossing argument with that count excludes 81
vertices. The proof does not settle the case of two inter-cell
edges. Exploratory calculations for the latter case leave
unresolved boxes, so no stronger weight is assumed.

**R09. Why another method was useful.** The weighted regular-hexagon
slice calculation was near its numerical optimum already. A more
accurate angular integral gave a quotient near 450.18 in a numerical
search, while a direct use of degree convexity at 82 vertices would
need at least 457 pairs. An exploratory extension of the marking
method to five bad edges in individual cells left unresolved cases
when the active vertices split into different components. Neither
experiment is used to establish a bound.

**R10. The role of the distances.** The arc drawing loses two
intersections for each pair with distance greater than two. In
addition, a pair with two common neighbours accounts for a unit
rhombus. Its other diagonal has complementary squared length.
It is therefore useful to keep the three possible numbers of
common neighbours separate. For comparison, substituting the
original planar coordinates in the Laplacian test and optimizing
over the scalar gives

\[
 \sum_{c=0}(d^2-2)\ge
 X+\frac{m^2n}{X}-n(n-1)-2m,\qquad
 X=\sum_{\{x,y\}}d^2.
\]

Indeed the weighted sum \(\sum c\,d^2\) is \(X-\sum_{c=0}d^2\)
plus twice the number of pairs with two common neighbours.
That number is \(S-\binom n2+\#\{c=0\}\). The unbounded quantity
on the left can be large even with few distant pairs.

**R11. A bounded substitute.** A plane wave in a uniformly chosen
direction sends squared distances to
\((1-J(td))/(1-J(t))\). This is bounded at every fixed positive
frequency and preserves unit edges. The same Laplacian calculation
works for these vectors. Nonnegative squared angular sums around
each vertex add constraints that distinguish the three possible
numbers of common neighbours. A numerical linear program suggested
two frequencies and three harmonics. The final proof rounds all
parameters to small rationals and proves the required inequalities
on the continuum by power series, polynomial positivity and an
energy estimate. The discovery program and its finite sampling
grid supply no premise of the proof.

**R12. Testing at a third point.** The scalar comparison in H83
replaces a vertex Laplacian by a multiple of the centred vector
attached to that vertex. Translation invariance admits a different
comparison. Subtract the Laplacians at two points and test the
difference against the corresponding vector difference. The multiplier
can now vary with the distance \(r\) between the points. Its linear
contribution from an edge incident to the first point depends on
both \(r\) and the distance \(s\) from the other endpoint to the
second point. The same idea applies to the angular sum around a
vertex. Its comparison phase may be chosen in the direction of
any other point. This yields two families of functions of an
oriented unit edge and an arbitrary third point.

The main gain comes from keeping the contribution of the triples
with two unit edges. Once the two orientations are added, a triple
with only one unit edge has cost bounded below by \(\gamma\).
The remaining triples can be counted exactly from the number \(c\)
of common neighbours. The unit row can therefore be treated
separately, both in the coefficient functions and in the final
pair inequality. This procedure also uses the rhombus identity
from H83. It would waste part of the gain to require a bound
on each diagonal of a rhombus separately.

**R13. From a numerical search to exact inequalities.** For a fixed
diameter cap, piecewise affine functions give a finite list of
parameters for both families of tests. We searched for inequalities
at sampled distances and triples, bounding the quadratic terms by
successive linear approximations. A large collection of possible
frequencies was unnecessary. Two frequencies and four angular
harmonics sufficed. The amplitudes were rounded to multiples of
\(1/1000\). The final checker starts from these rational amplitudes.
Neither the optimizer nor the sampled constraints supply an
assumption to the verification. The possible discontinuities
at one and two have explicit rules.

A diameter bound is available directly from the crossing argument.
Two distant closed neighbourhoods force many pairs of disjoint
unit circles. This makes the power series sufficient on the entire
domain. For the triples, the first derivative test used for pairs
was costly near the boundary. A second derivative estimate after
linear interpolation at the feasible corners keeps the subdivision
small. The grid was chosen dyadic so that the three triangle
inequalities always cut through grid vertices.

## Findings ledger

| ID | Version and issue | Evidence and resolution |
|---|---|---|
| F01 | Early three-edge proof. A translated unit pair need not be an edge of a non-induced graph. | The point-set graph includes every unit pair. The theorem and abstract give a pair count for that graph and a vertex bound for arbitrary subgraphs. |
| F02 | Early angular search. The trial width \(195/197\) did not give the strict margin needed by the active-triangle estimate. | H79 uses \(836/845\). The midpoint estimate is strict by \(2w<\sqrt3(1+123/845)\). The controls check the comparison with rational bounds. |
| F03 | Exploratory floating-point enclosure. A signed interval update initially used both old endpoints instead of the appropriate one. | Discarded the preliminary results. The new integer implementation solves each signed linear equation by isolating the variable. Feasible vectors and an intentionally impossible zero-length edge are regression controls. |
| F04 | Crossing estimate. An abstract describes a density range that need not hold for a random simple sample. | The displayed published theorem has only the \(n>2\) restriction. S01 identifies both published versions and computes the fallback bound. |
| F05 | Checking coverage of the four matching patterns. Selecting only graphs with at most 14 modelled edges would require another external theorem. | The submitted enumeration uses no edge-count cutoff. It uses the proved codegree and \(K_4\) exclusions, all partitions, and forced rhombi. |
| F06 | Source access. Local raw-byte retrieval of the journal paper timed out. | The published 32-page PDF was read directly at the journal URL. File ID, DOI, page, statement and comparison with the proceedings version are recorded at S01. No fabricated local checksum is used. |
| F07 | Early mixed-edge calculation. A coarse adjacent-pair interval test left unresolved boxes. | Tightened the enclosures by using three linear expressions for each sign of the rotation. An initial experimental expression interchanged the cyclic indices in one representation. That run was discarded. The identity in §6.5 fixes the order, and C07 checks both signs. The corrected checker completed C06. |
| F08 | Mixed-edge calculation. Translating disconnected active components independently could invalidate a later test involving points in different components. | Omitted the deferred tests entirely on disconnected active graphs. Every surviving selected witness with a known common point uses only its own component. This relaxation was used in C05–C06. |
| F09 | H82 parameter update. The first estimate at H79 only excluded additional same-cell edges at a triangular apex. | R06 proves the stronger exclusion in Lemma 4. H12, H19 and H20 record the new width, the new angular coefficients and the updated crossing cap. Both published crossing inequalities suffice at the new count. |
| F10 | An exploratory frequency search briefly used an unnormalised squared distance without changing the edge contribution in the norm identity. | Discarded that trial. Equation (3) divides by \(1-J(t)\), so the unit-edge contribution is exactly one. The rational checker uses the same normalization, and H22 records the inner product calculation. |
| F11 | A numerical grid and a preliminary bound on distances would not establish the universal pair inequalities. | Lemma 8 proves them on the full continuum. C09–C10 check the compact ranges with exact fractions and the energy bound for the infinite tail. |
| F12 | A lower bound on an average of two terms \(W_2\) does not imply a lower bound on each term. | H25 identifies the involution on the full set of pairs with two common neighbours. The sum therefore uses both terms with exactly equal multiplicities. |
| F13 | H84. Sharing a certificate at 82 and 83 points risks substituting the larger number into a term with the wrong sign. | Use \(N=83\) only on the upper sides of the two norm estimates. The exact linear term in (2) uses \(n\). C13 reports the two separate slopes and bounds. |
| F14 | H84. Counting each common neighbour twice overcounts equilateral triangles. | H29 counts two choices of distinguished unit edge for a nonunit opposite pair and one correction per unit pair in each triangle. C14 tests the identity on every labelled five-vertex graph. |
| F15 | H84. The coefficient table has jumps at one and two. A continuous interpolation test alone would miss those values. | The fixed argument one of \(K(r,1)\) always uses the unit row. Direct tests at one include the companion \(\sqrt3\). At two the first block is used, and both one-sided limits are tested. C14 compares every label and entry with Table 1. |
| F16 | H84. An initial supplementary spot test supplied \((r,1/2)\) when \(r<1/2\), outside the triangle domain. | The Chebyshev argument guard rejected the test. The corrected test takes the third comparison value \(\max(r,1-r)\), which lies in the domain. The certificate checker was unchanged. |
