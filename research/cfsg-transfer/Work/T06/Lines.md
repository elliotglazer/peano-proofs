# I. Pure even signs on eight lines in the linear group over three

## I1. Statement

For the linear group $\operatorname{PSL}_d(3)$ at $d\ge9$ use
eight lines of a basis, with a nonzero remaining summand. On these
lines use **all even products of sign changes**, a group of rank
seven. Use $k=3$ without the point $t$. Then the conclusions of
F1 hold, including the matched diagonal comparison, independence and
displacement. This uses the [literal multiples](README.md) and
the perfect central 2-kernel result at 25. There is no maximum
hypothesis.

Any four independent pure signs determine the resulting group.
In particular the four ordinary plane signs on the eight lines
suffice. Whenever S1 or D1 also gives a four-position system on
planes, including with a maximum at nine, it yields the same $W$.
This comparison does not require using $t$ in the present system.

## I2. Signs and preliminary tests

For each two positions $i,j$ take the supported
$\operatorname{SL}_2(3)$ on them. Use the quaternion commutator
$z_{ij}$ of F2. On three positions use $\operatorname{SL}_3(3)$
supported on their sum. These groups are faithful in the simple
coordinate by the spare. Exactly [Q2](Seven.md) applies, omitting
the inverse transpose action on a partner space throughout.
Thus $z_{ij}z_{jh}=z_{ih}$, disjoint signs commute and every even
word on any subset is a product of two-position signs there.
This provides the required pure elementary group in the actual
cover. Use a simultaneous lift through $U_t$ as in F2.

First test (C1) at all weight-two rows. Any three-space $A$ of
the sign space meets the even space on the six complementary
positions nontrivially since that space has rank five. The
positive block is therefore required by C3. It has dimension at
least seven, 3-valuation at least 21 and the mark of N3. The same
holds on two matched copies. At a pure two-position sign on one
copy against a diagonal three-space, apply the same dimension
bound to get a word supported on the large complementary block
and the untouched opposite component. At a diagonal weight-two
row against a pure three-space use the large complement on the
pure copy alone. As in [S2](Singles.md) the individual signs on
either copy are available in a simultaneous lift for use in C5.

## I3. Remaining rows

At weight $s=4,6,8$ the negative and positive even subspaces
together have rank at least six. Their product meets $A$
nontrivially and gives a member lying in the layer by F2 and
I2. In fact a weight-two word on the negative side was already
tested at I2. Thus [C5](Completion.md) forces negative receipt.
At weight four use also a weight-two word on the positive side,
forcing positive receipt. For a diagonal row against a pure
three-space make these tests on the pure copy. At a pure row
against a diagonal three-space the untouched component suffices
if received, otherwise the same tests on the affected copy
apply. At all these weights the required marks exist, on the
positive block at weight four and the negative block otherwise.

At weight eight the negative valuation is 28. At weight four
the positive dimension is at least five, and at weight six the
negative dimension is six. Each of these orders has 3-valuation
at least ten and factor $11^2$ from $3^5-1$, unaffected by
the scalar divisor. Thus the only literal possibility is 25.
At a pure row $x$ a receiving component $L$ over 25 has to be
a singleton for the point action. Indeed on a pair the entire
simple quotient would be the negative label, which has valuation
six, fifteen or twenty-eight. The product of the supported
negative signs is $x$ itself, in $L$ by F2 and I2. This contradicts
the trivial center at 25 since $x$ is a nonidentity central
involution of $X_x$.

At a matched row $c=x_1x_2$ the first negative product acts
nontrivially on $L$ since it belongs to $L$ and $Z(L)=1$.
Thus the second must do so as well. At weight six this gives
valuation at least thirty. At weight four the two negative
receipts and the positive one together give valuation at least
$6+6+10=22$. This proves C1 and both inclusions in C2. As before,
cross-comparisons of distinct eligible components use their
untouched full labels.

## I4. Normalization and displacement

Use the argument of F5 and P4. In the pure space each hyperplane
has rank six and therefore suffices for normalizing $W$.
An elementary root generator fixes all rows having the same sign
on the two affected coordinates, taking a sign outside the eight
to be positive. This loses at most one dimension. It still fixes
those rows in the central cover by uniqueness of odd-order lifts.
The conjugate systems therefore determine the same completion.
The usual changes of basis, duality and lift choices preserve
the systems. The size and spare assumptions allow correction
of the basis determinant. These facts give independence and
normalization as in F5.

Let $\beta$ be a nonzero functional on the even seven-space,
represented by a nonempty proper subset of the eight positions
up to complementation. Take $u\in C_{U_t}(\ker\beta)$ and fix
$i$ inside and $j$ outside the subset. Put $w=[u,z_{ij}]$.
Inside $\ker\beta$ choose a three-space $A$ vanishing at $i,j$
and avoiding the word on all six remaining positions. Indeed
the space before avoiding that word has dimension at least four
and a basis can be started with that word if present. Thus the
weights in $A^\#$ are two and four.

For every weight-two word $e$ in $\ker\beta$ missing $i,j$,
we have $w\in U_e$ by F6 on its positive space of dimension
at least seven. Now take $x$ of weight four in $A$. Its positive
block has dimension at least five and contains $z_{ij}$. At all
nonliteral or paired supports its lift is quasisimple by N3
and LocalTransfer, so $w\in U_x$ by F6. At a literal singleton
support $L$ the factor $11^2$ and valuation force 25. Negative
receipt there is impossible by the central product $x$ as in
I3. Among the four negative positions choose two on which
$\beta$ has the same coefficient. Their sign $e$ is of the
previously tested kind and centralizes $L$. As in
[V3](Twelve.md), the image of $w$ in $X_x$ is in $L$ by the
commutator and centralizes $L$ by membership in $U_e$. It is
therefore trivial. This proves $w\in D(A)$.

Every two-position sign of $\beta$-value one gives the same
displacement of $u$, and those of value zero give none.
Hyperplane and normal generation as in F6 give the required
displacement for $K$. The computations of I2–I4 involve at most
eight binary positions on each copy, the fixed three-dimensional
groups at three and the bounds of C4, F7 and Q2.
