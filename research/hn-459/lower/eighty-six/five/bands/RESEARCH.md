# Working notes on the angular estimate

## From five equal-colour pairs to four

[The order-85 distance argument](../../../continuation/NOTES.md) left a fairly narrow range, at most 464 unit pairs. The first plan was to exploit the fact that more than 40.88 percent of rigid motions would give five bad edges, all in single cells. The [five-pair calculations](../fivesets/RESEARCH.md) reduced that case to a matching. The matching admits many possible cross-edge configurations, and the cut tests for disconnected components need care. Even a complete elimination of the configurations containing a path leaves the matching unresolved. The angular argument below makes no further assumption on those five edges.

The useful part of the five-edge calculation was the interval argument for a unit vector on any one of the six arcs cut out by the facet normals. I applied that argument to four bad edges with at most one active completion. A unit-circle intersection test using differences obtained by telescoping along paths was especially effective. This gave the [two active completions](../active/RESEARCH.md) and hence $X+F/2\ge5$. The count of edges in triangles by itself gives too little extra weight. Intercell bad pairs can belong to triangles even when no completion is active.

## How much improvement is needed?

For $m=464$ the absolute allowance for the extra term is
\[
 \frac{2(5-464\cdot0.010270161)}{0.001779531}.
\]
This is about 264 in units of the one-edge intercell bound. Simply counting every edge in a triangle could charge all 464 edges. What matters is the probability that one of its two apices has another incident bad edge, given the position of the base. In searching for an upper bound I distinguished the following three costs.

* Count all base positions near which the apex might lie in a different cell or have a same-colour neighbour in some other cell.
* For the remaining base positions pay for each permitted additional unit ray at the apex.
* If two apices are available, combine the first costs by a union of position sets before summing the two lists of rays.

The second cost depends on the angle of the ray relative to the oriented base. The individual probabilities tend to be small but the maximum over a star of many rays is sensitive to how the triangle bases fit together. A direct upper bound by single-ray maxima and pair counts is too expensive. Pairwise discounts for simultaneous rays can fail when many rays contribute at once. The number of pairs grows quadratically in the multiplicity while the overcount grows only linearly. Positive semidefinite relaxations and additional five-edge tests were explored but neither supplies a premise for this proof.

## Selecting a smaller region for the ray sum

Write the apex offset as $(U,V/\sqrt3)$ about a candidate centre. The facet conditions $U<3w/2-1$ and $U+|V|<3w-2$ guarantee the desired same-cell conclusion. One can further restrict these conditions arbitrarily if the omitted positions are paid in full. This suggests removing positions where many rays could stay in the cell. The curve
\[
  |V|=\sqrt{3(1-(U+w/2)^2)}-w/2
\]
marks contact at distance one with a vertex of the opposite facet for a range of $U$. An initial choice was to increase the right side by a small constant. Near this curve only a narrow range of ray directions contributes. Exploratory calculations with triples of chains were close to the target, but the useful margin first appeared when four chains were treated together. A bound on the number of antipodal rays was tried during the search. It is unnecessary for the final inequality.

For a verifiable calculation the simpler cut $|V|\le1/25+11\tan(\theta/2)$ worked well. It is a choice of subset rather than an approximation requiring a comparison with the preceding curve. The two costs outside the strips are roughly 0.3555 for a single apex and 0.3839 for two. Handling the second apex by a separate full charge of 0.3555 would lose most of the gain. For two apices the central reflection of the base variables lets the common part be computed by one extra intersection of intervals.

## Why use four chains?

Consecutive unit directions at angular distance $60^\circ$ determine triangle bases. In a long chain the base directions differ by $60^\circ$, and the rays in each other chain have the same pattern. This yields only 21 two-chain functions, including equal lengths. Taking the separate maxima of all these functions permits inconsistent differences of initial angles. For instance the maxima for the pairs $(1,2)$, $(2,3)$ and $(1,3)$ in a collection of chains need not satisfy the additive constraint on their arguments. Keeping all six differences of four chains together gives a stronger estimate without optimizing over all 42 rays at once.

There are two scales in the angular computation. Making the integral bounds uniform on whole degrees loses too much. Performing the full quartet search on intervals of width $1/60$ degree would cost a factor $60^3$ more. The continuous affine majorants at integer degrees, followed by shared random rounding, allow a fine integration mesh and a coarse maximization mesh at the same time. Each pair appears equally often among four-element subfamilies. This last identity is essential when there are more than four chains.

## Final comparisons

The calculation suggested a quadratic function of the degree because the crossing argument controls the sum of squared degrees, while the total degree and number of vertices are fixed for each candidate $m$. The coefficients $0.0106,0.1421,0.116$ were selected by search and then verified for every partition with parts at most six. There is no need for a proof of optimality. The smallest slack occurs at degree seven with lengths $(2,2,3)$. Reducing the leading coefficient alone to $0.0105$ already invalidates this particular comparison. The final margin at 464 edges is less than $0.001$, so the separate computations in [the review](REVIEW.md) were made with exact arithmetic.

This is a reconstruction of the search rationale from the working calculations, with the original mathematical arguments preserved in [the short paper](order86.tex), [the active-completion proof](../active/triangles.tex), [the five-edge paper](../fivesets/matching.tex), and their associated programs. Exploratory meshes, optimization runs and unfinished matching cases are outside the verification. None is cited to supply a missing inequality.
