# S. Four signs via individual fixed groups

## S1. Result

In [D1](Low.md) one may use **four ordinary positions** with the
point, of rank five and $k=3$, in these extra rows. They have all
conclusions of F1, including displacement and the paired comparison.

| Family | Parameter | Minimum dimension | Position | Additional hypothesis |
| --- | --- | ---: | ---: | --- |
| A | 3 | 10 | 2 | none |
| unitary A | 3 | 9 | 2 | none |
| linear A | 3 | 9 | 2 | maximum |
| C | 5 | 10 | 2 | none |
| C | 3 | 12 | 2 | maximum at 12 only |
| O | 3 | 17 | 4 | none |

Use the numerical upper multiples of the [ledger](README.md).
The order at 25 need only be exact for the two maximum rows.
There, assume the selected simple source order is maximal among
all component orders modulo center at involutions, as in T1.
One may replace this maximum by the exclusion of 25 at the
coordinates actually tested. The rows apply to every occurrence
of the given type with those hypotheses. For C at three without
a maximum see [Twelve](Twelve.md) for a pure comparison.

We first prove the statement with the basic sizes. A position may
also have any larger multiple of the given size as in D1, with the
residual still nonzero, provided the stated minimum dimensions
of each side in S2 and S3 still hold. In C at three above twelve
use also the spare condition of S5. Use the same requirements
along a chain of reductions to the basic sizes. An orthogonal position
is split as in F1.

## S2. Forcing the two sides

Consider first one list. For each three-space $A\le E$ test (C1)
at $t$ and at each individual position $e_i$ first. At $t$
use F3. At $e_i$ a nonidentity member of $A$ is supported entirely
on the other three positions. Indeed their space and $A$ are
three-spaces of a five-space. Thus any active coordinate must
receive the complementary block by C3 and F2. This test works
also at $te_i$. The complement has dimension at least $7,8,13$
in A,C,O respectively, and at least 10 in C at three. Its mark
and order tests hold by N3 and by defining valuations at least
$21,16,36$ respectively, at least 25 in C at three.

Now let $c=t^b x$ with $x$ of weight two or three. The perfect
lifts on both sides contain the signs on those sides by F2. In
particular every sign is in the layer. Apply
[Completion C5](Completion.md). Each sign centralizes every
component outside the support of its own lift. Consequently
an active coordinate must receive **both** lifts. Their simple
orders multiply for the divisibility test. At weight four
the negative block is received, by C3 and F2 directly.

Here are the full comparison details for a matched pair and
for the two directions of C2. Use $e_{i,j}$ for position $j$
on copy $i$, and $\gamma_j=e_{1,j}e_{2,j}$.

* With $A$ in the diagonal system, establish (C3) of Completion
  at every individual $e_{i,j}$ on either copy. The three-space
  of diagonal signs avoiding position $j$ meets $A$ nontrivially.
  The indicated word uses only the large complementary block
  of copy $i$ and the untouched opposite component. Either one
  suffices by the preceding large tests. Likewise a diagonal row
  of weight one, with or without the point, uses one of the two
  large complements. At weight two or three C5 now forces the
  lifts on both sides of **each** copy, whenever the row under
  test is diagonal. At weight four use one negative block.
* At a pure row tested against a diagonal three-space, the other
  component, if received, suffices. Otherwise the very same
  individual tests and C5 force both sides of the pure list at
  weights two and three. The weight-one and weight-four tests
  are as before. The case of the point uses F3.
* At a diagonal row tested against a pure three-space on the
  first copy, first establish (C3) at its four individual signs
  as in the single-list argument. This forces both lifts on the
  first copy at weights two and three. The other weights again
  use only the large block.

All individual signs here commute with the testing group and the
row. Lift the full configuration through the common odd kernel
as in F2. C5 concerns a fixed $A$ even when some of the auxiliary
signs do not belong to its system. The checks give (C1) in the
two systems and both fixed-group inclusions of C2. The comparison
across distinct components uses their untouched full quotients
as in F4.

## S3. The numerical tests

For weights two and three the minimum pairs of dimensions in
the basic lists and their minimum sums of defining valuations
are as follows.

| Source | Weight two | Sum | Weight three | Sum |
| --- | --- | ---: | --- | ---: |
| A at three, $d\ge10$ | 4,6 | 21 | 6,4 | 21 |
| A at three, $d=9$ | 4,5 | 16 | 6,3 | 18 |
| C at five, $d\ge10$ | 4,6 | 13 | 6,4 | 13 |
| C at three, $d\ge12$ | 4,8 | 20 | 6,6 | 18 |
| O at three, $d\ge17$ | 8,9 | 28 | 12,5 | 34 |

For O the dimension-five group has valuation four. The larger
block in each pair admits the required mark in N3. In particular
weight two in O uses a split eight-space in the positive block.
At weight four the negative dimension is at least eight in A,C
and sixteen in O. In C at three the negative order has valuation
16 and factor 41. At every other weight-four test the valuation
already exceeds the literal bound.

At A nine the larger block contains $11^2$ in the linear case
and 61 in the unitary case. In the latter case both products
are thus excluded on all literal rows. For linear A nine and
C twelve at three the only remaining row is 25. It is larger
than the selected order by [B2](Endpoints.md). This checks all
balance and comparison assertions. At C at three above twelve
the two sums exceed twenty but the weight-four test might still
need that exclusion using only its negative block. Apply S5 to
that test without a maximum.

## S4. Displacement

Use F5 and F6. In C at five dimension six the final paragraph
of F6 already proves the needed quasisimplicity. In O at three
dimensions nine and ten use [Q5](Seven.md). In A at three,
dimension at least seven has valuation at least 21. For A
in dimension six use N3 and the chief-factor proof in F6.
At a literal singleton the remaining 3-valuation is at most
$20-15=5$, whereas $v_3(|\mathrm{GL}_5(3)|)=10<15$.
In a different odd characteristic the remaining dimension
is at most nine. For linear A the section
$\operatorname{PSL}_2(27)$ on six dimensions forces at least
thirteen by [Orders §5](../../HighRank/projective/45-orders.md),
using restriction of scalars. For unitary A the prime 61
already excludes every literal with valuation at least fifteen
by the ledger. At dimension five use the same linear maximum
or unitary prime exclusion as in B2. These checks concern
quasisimplicity of the projected canonical lift, with the central
2-kernel handled by F6.

In C at three dimension eight use [P4](Three.md).
The only other dimension to consider in the standard
four-position displacement is six on the negative side at
a weight-three word. For an individual hyperplane of weight
three use the even subspace on its three supported positions. Each row has weight two and misses one such position,
so F6 uses a positive block of dimension at least eight.
At all other hyperplanes in the four-position proof the words
already have weight at most two. This proves displacement.

## S5. Spare position at C over three

For $d\ge14$ choose a fifth plane in the spare, leaving a
nonzero spare. For standard positions it is fixed independently
of the four. At a weight-four row $c$ of S2 it lies on the
positive side, whose dimension is now at least six. Its individual
test against the same $A$ works because the entire first list
lies in its positive block. In the paired comparisons choose the
fifth plane on the tested pure copy. Thus C5 forces positive as
well as negative receipt. Their valuations sum to at least 25.
At weights two and three for $d\ge14$ the sums are already at
least 29 and 25. Hence at $d\ge14$ standard four positions work
**without a maximum**. The same proof works with enlargements
retaining the minimum dimensions in S2 and S3 and at least
six-dimensional spare, with reductions as in S1.

Every new propagation step is a single odd-fiber calculation in
a subgroup of a supplied centralizer. At most one further plane
on each copy and the degree-three restriction of scalars enter.
All bounds are those of C4, F7 and D5.
