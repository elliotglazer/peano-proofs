# Short cycles in the binary square-flip graph

Follow-up to the [0.47 finite certificate](ordered-square-047-2026-12-17.md). A vertex is a binary matrix, with loops (diagonal bits) included, and an edge flips every entry on a nonempty square from all zero to all one or conversely. Everything below holds for ordered arrays as well as symmetric ones.

**Proved.** There are no odd closed walks of length less than seven. Every four-cycle uses two disjoint blocks and commutes their flips. Every seven-cycle, after ignoring sites that never change, is a blow-up of a symmetric three-site cycle: there are exactly three nonempty disjoint site classes, and the seven flipped blocks are precisely the seven nonempty unions of these classes. All nine class rectangles are constant throughout each vertex of the cycle (including each diagonal class square); the exterior is unchanged. Thus there is no other shortest-cycle geometry to look for. This is an elementary structural result, not a new density bound or progress on the full PDHJ theorem.

## Rank-one identities

If successive flips use block indicators b_1,...,b_l in F_2^N, closing the walk gives sum_i b_i b_i^T=0. After canceling pairs of repeated masks, the matrix M with remaining indicators as columns satisfies M M^T=0. Its row space is self-orthogonal for the nondegenerate dot product on F_2^k, where k is the number of remaining masks. Hence rank(M) <= floor(k/2). The k columns are distinct and nonzero, so k <= 2^rank(M)-1. This excludes k=1,3,5. In a seven-cycle all seven masks are distinct, the rank is exactly three, and the masks are the seven nonzero vectors in their three-dimensional span.

For a simple four-cycle, four distinct masks would give rank <= 2, which provides at most three distinct nonzero masks. Consecutive repeats would return to the previous vertex, so its masks appear in order A,B,A,B. At a vertex incident to both moves, overlapping blocks must have the same bit. After flipping A, B can remain flippable only if B is disjoint from A or contained in A. The other ordering gives the opposite containment if they overlap, forcing equality. Thus the blocks are disjoint.

## Excluding a fourth active site type on a seven-cycle

Choose coordinates on the three-dimensional span of the seven masks. Each physical site has a type u in F_2^3: it lies in the block indexed by v exactly when u dot v=1. Zero-type sites never move. Choose three independent nonzero types and take them as the coordinate forms e1,e2,e3. Define s(v) to be the common bit before the flip at v. On a diagonal site of type u, the four signs at u dot v=1 alternate in cyclic order, so split two and two. For two distinct nonzero site types u,w, the off-diagonal cell of such a pair changes on exactly the two events where u dot v=w dot v=1. Their signs are opposite, regardless of their order.

A fourth type is, after a permutation, either e1+e2 or e1+e2+e3.

- If it is e1+e2, use the type pairs (e1,e3), (e2,e3), and (e1+e2,e3). Writing the mask labels as triples, they respectively force opposite signs along 101–111, 011–111, and 101–011. This is impossible.
- If it is e1+e2+e3, the six unordered pairs of the four types force every other event sign to be opposite to the sign at 111. Along the four events of the e1 diagonal this gives a one-to-three split, not a two-to-two split. Impossible.

Therefore only the three independent types occur. The cells between any two of the three types have the same itinerary of flips; at their first flip they all have the same prescribed bit, hence their initial bits were also equal. This proves the block-constant assertion, including the cells inside a single class. Conversely, any legal compressed cycle lifts to any three nonempty classes with arbitrary fixed exterior.

## Consequences for the next proof attempt

Pairwise commuting diagrams of four-cycles cannot implement a mixed-block density increment: every such square is already a Cartesian one. Seven-cycles can involve mixed unions but only via three whole blocks and constant rectangles, so treating them as arbitrary local correlations would be unsound. A route through this certificate has to exploit how many overlapping three-block charts a dense family meets, or move to longer circuits / genuinely joint mixed-cell constraints. This is a structural constraint on a proposed proof technique, not an impossibility theorem for all-density recurrence.
