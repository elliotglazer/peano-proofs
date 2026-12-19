# Checks on the eleven-letter recognition papers

## 1. Statements under test

The common hypothesis is a finite nonabelian simple group
with one specified involution centralizer $2.A_{11}$.
[LyFive](LyFive.md) displays its additional hypothesis
(A) separately, discharged by applying [C8](../transfer/Seventeen.md)
to the simple section from [D11](DoubleEleven.md).
[LyClasses](LyClasses.md), [LyProducts](LyProducts.md)
and [LyPowers](LyPowers.md) furnish the local inputs of
[C11](../transfer/FortyTwo.md). The geometry needs the order
conclusion of C11 and the McLaughlin result of
[McLShort](../balance/McLShort.md). It does not use the
remaining large prime classes or the completed character
table as an assumption.

The [geometry](LyGeometry.md), [edge transport](LyTransport.md)
and [triangle closure](LyTriangles.md) prove a uniqueness
statement. In contrast [LyGenerators](LyGenerators.md) gives
two lemmas about an image of a specific presentation.
Those lemmas require finite checks in the proposed image.
The existence of that image is not a premise of uniqueness.
The matrices described in LyGenerators §2 serve to discover
words. No claim of order or generation for the matrix group
is needed for the permutation test.

## 2. Specific challenges and repairs

* In LyClasses §2 the pair exchanged within the support
  of $r$ varies. The spare eight letters cannot move that
  pair. We have made explicit the initial conjugation by
  $\langle r\rangle$, followed by the action on the spare
  eight letters and the interchange of the two lifts.
  The number and type of classes do not change. The
  class splitting in §5 concerns permutations of odd order.
  In LyPowers the rationality declaration applies to
  (1) and §§1–5. The mixed sections with order $24$ or
  $40$ in §6 have the indicated quadratic coordinates.
  These clarifications concern the live papers only.
* In LG (2), the character of degree $22$ distinguished
  by trace six on the involution suffices. The proof
  does not require a count of all characters of this
  degree. Its two restrictions are inequivalent and
  nondegenerate for the invariant form because they are
  the opposite eigenspaces of the involution. This
  rules out an extra automorphism fixing the entire
  smaller involution centralizer pointwise.
* Passing to a quotient by the three-line does not
  identify all points above a line with one another.
  LG §3 uses the distinction between a single and a
  double in D11 to select exactly one other point in
  the plane. LT §3 characterizes this one by the
  perfect factor of the smaller involution centralizer.
* In LG §5 the point pair generating an odd group has
  a characteristic five-line, so counting first by
  five-lines introduces no multiplicity. The two
  perpendicular planes have distinct fixed groups
  upstairs. The one centralizing the first point
  centralizes the whole generated group, and acts
  transitively on the common neighbors. This is the
  precise equivariance used in LT §6.
* In LT §3 the transfer needs a splitting over a
  Sylow three-group of the quotient. The sign on the
  missing alternating form is resolved before this
  transfer, using an involution action on the two
  lines of forms. The residual sign in LT §4 has a
  different source. It is a scalar on the four-space
  preserving the forms, removed by switching the lift
  of the interchanging permutation. Both lifts of that
  permutation have the required projection.
* The ordered ninety-set in LU §3 is transported by
  genuine elements of the smaller automorphism group
  lifted to the ambient point normalizer. A reversal
  is one permutation for the entire row, since the
  reversing representatives do not depend on a third
  vertex. Testing entries one at a time without this
  common permutation would enlarge the search.
  The rows use full stabilizer orders before projecting
  through the three-line, particularly for $j=0,1$.
* The primary search uses a stopping bound on a generated
  action only when its order has reached a separately
  justified upper bound. To test the implementation
  we repeated the search without stopping at equality.
  We reversed the order of the generators of each
  $K_j$, the initial list of ninety entries, and the
  order of equal-length rows within each $j$. We also
  reversed the scan for forced rows and the traversal
  of choices, keeping the smallest remaining list
  rule and using the last row in a tie. This gave
  $757$ nodes rather than $629$. The four successful
  leaves appeared at $51,293,538,670$. Each again gave
  the successive sizes $9,31,47,66,68,68$. The negative
  checks all rejected. This is a consistency test,
  not a second independent implementation. The
  published [replay](ly_closure.py) and
  [trace](ly_closure.txt) are for the primary order.
* In LGW the two literal strings of relators 11 and
  22, numbering from one, are $AgaGG$ and $ggggg$
  with $g=CACacAca$. They show $[t,g]=1$.
  Relator 27 reads $dgdGdgAA$ with a middle inverse,
  so it cannot be read as $(dg)^3=a^2$. The argument in
  LGS uses relator 28, which is exactly $(dg)^5$.
  In the order-$11!$ recognition of LGW the kernel
  $\langle t\rangle$ is proved before inferring the
  square $t$ from a check on one moved letter.

## 3. Digests of the checked texts

The replay inputs and code are listed in LU §6. The
following are the SHA-256 digests of the local papers at
the end of this check.

~~~text
d505393ab366a62aa622ed670fe6554cad3f6b2255b8df83a3fba64d5cd24b4b LyClasses.md
7424e6f3ed6a22bfdfc2e191655e0c61ad9e39cf727e3881aef9e2f508a07f59 LyFive.md
6916f8376d7192099d334c3f44587cc000e66ef8c4ba6f06c3d71d988328665d LyGenerators.md
9dfccdfe8495a13ca7d3c19ff4fba908df2a92e6394e84dc9389af1ab93b5c43 LyGeometry.md
41a091a1fc27ba5a271c3beca79e8846f89165a4492ad1422a4495d9b1d0afb3 LyPowers.md
16002e206457cbcef1f378fdcc5d039c9300309589ab50c790ca77b803e3f9a2 LyProducts.md
d4450d0e4df73ce35a32843b6b187c20804947e6e7efaf2a6a926d7f7d127989 LyTransport.md
bbae41813a3d7425b458001d84049f437b627e5e93a9b4cbdd9b7558b7aefc07 LyTriangles.md
fa0a9b2c54de8e7bfde03dedfa2e93840b59428f793b7949692869c271c2e416 ly_closure.txt
~~~
