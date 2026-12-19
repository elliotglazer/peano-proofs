# P. Five pure plane signs at parameter three

## P1. The result and numerical input

For C over three improve the minimum in [D1](Low.md) to **14**, using
the same $k=3$. One extra input is needed. At the literal indices use
[N1.1](Numerical.md) at every odd prime. Require in addition that
either $3^{16}\cdot41$ or $3^{18}$ can divide the order only at
index 25, that the order there has 3-valuation twenty and that a
perfect central 2-extension of that simple table has trivial kernel.
The order tests are in [the ledger](README.md). The last test is the
index-25 case of [T10, Perfect](../T10/Perfect.md). No maximum on
the component orders is required. The theorem concerns C over three
only. All assertions obtained in D1 at larger dimensions remain
available under the weaker original hypotheses.

Take five disjoint planes and a perpendicular spare of dimension
at least four in $S=\operatorname{PSp}_d(3)$. Use all five signs
as in F2. Here the group $E$ for C1 is **the pure group $\Gamma$
itself**, of rank five. There is no point $t$ included in $E$.
Its completion $W$ has the independence, normalization, displacement
and matched-pair assertions of F1. It is also determined by any four
pure signs, by the even products on the five planes, and by the point
with any three of the five signs. The last assertion needs P5.

For intermediate comparisons allow enlarged blocks of even size
$a_j\ge2$. Require nonzero spare $D$, and

$$
       \dim D+a_i+a_j+a_k\ge10
       \qquad(i,j,k\text{ distinct}).                         \tag{P1}
$$

For example a spare plane is allowed if at least three positions
have size at least four. Reduction in this case first cuts back one
enlarged position, so the spare reaches four. Further reductions
to basic sizes are then always allowed.

## P2. The small negative space

Use a nonzero word $x$ in $\Gamma$ of weight $s$. At $c=x$ the
receiving coordinates in C3 are as in F2. At $s=1$ ignore the
possibly soluble position, leaving at least one nonzero member
of a given three-space entirely on the other four positions.
At $s\ge2$ all positions have perfect witnesses, using the spare
on the positive space if any position remains there.

A coordinate receiving **only negative** signs has rank at most
$s-1$, because $x$ itself is central in $X_c$. A coordinate
receiving **only positive** signs has rank at most $5-s$. In
particular positive receipt is forced at $s=1,2$, with dimension
at least 10 by (P1). Both are forced at $s=3$, giving dimensions
at least 6 and 8. At $s=4,5$ negative receipt is forced, with
dimension at least 8 or 10. All dimensions here supply the mark
of N3 by a proper four-space, so the alternating and projective-line
exclusions apply and the remaining Lie rows satisfy four-intersection.
At a literal index the dimensions at least 10 have defining valuation
at least 25. At $s=3$ the two valuations sum to at least $9+16=25$.
Thus the only remaining case is negative dimension 8 at $s=4$.

That quotient $R=\operatorname{PSp}_8(3)$ has $3$-valuation 16 and
factor $41$ from $3^4+1$. The only possible literal simple host is
index 25. On a paired orbit the receiving coordinate has simple
quotient exactly $R$, which is excluded by the order at 25.
On a singleton let $L$ be the receiving component of $X_c$.
By the central extension input $Z(L)=1$. But $x$ itself belongs
to the supported lift in $L$, by F2 applied to the negative positions,
and is nontrivial central in $X_c$. This contradiction proves C1.
Notice that the entire negative sign product, including its central
lift, occurs here. Its prescribed membership is essential.

## P3. A matched pair

Use two copies with corresponding positions and take their diagonal
products. The same image counts hold with $c=x_1x_2$.
At weight four a putative receiving component $L$ over the literal
index 25 must receive at least one of the negative lifts, say the
first. As before this lift has singleton support. Thus $x_1$ belongs
to $L$ and has nontrivial image there, since $Z(L)=1$ and the kernel
of $H_c\to X_c$ is odd. The action of $x_2$ on $L$ must compensate
that of $x_1$, because $c$ is central. Consequently both negative
lifts occur there, giving valuation at least 32. This proves C1 on
the diagonal.

Compare the diagonal system with the first pure one. At $c=x_1$
choose a three-space in each diagonal hyperplane avoiding the
corresponding word. The other component is untouched and yields
the full quotient if received. Otherwise apply P2. In the other
direction, at $c=x_1x_2$ use any pure three-space on the first list.
For $s\le2$ a positive block is forced as before since only pure
positions act. For $s\ge3$ the first negative block must occur.
The case of simultaneous positive and negative receipt at $s=3$
is excluded by the sum of valuations. At $s=4$ use the same
centerless argument just given. At $s=3$ with **only negative**
receipt in a literal host the first negative dimension can be
6 or 8, with valuation at least nine. Moreover the action of
$x_1$ on the receiving coordinate must be nonidentity to have
rank three. Otherwise that action factors through the three
negative positions modulo their product. Thus the second negative
lift occurs too. A dimension at least eight in either would already
give valuation 25. If both dimensions are six their combined
valuation is 18. This forces index 25 by P1. The two supported
lifts are on a
singleton, because they occur together. Thus both $x_i$ lie in
$L$ and their product is central nontrivial in $X_c$, impossible.
All remaining cases are covered by the previous large tests.
C2 proves equality. Different eligible components, even of different
systems in D1, can be compared by the unaffected full component
as at the end of F4.

## P4. Normalization and displacement

The independent-lift argument requires a small change because
$t\notin E$. Every $u\in C_{U_t}(B)$ for a hyperplane $B\le\Gamma$
normalizes $W$ by C1 on that rank-four space. Hyperplane generation
gives normalization by $U_t$, hence independence by Sylow conjugacy.
Changes on one position or the generator operations of F5 preserve
a four-space in the pure signs. All other parts of F5 apply.

At a block of dimension at least eight we need the actual
quasisimplicity assertion used in (F3), including when $c=tx$.
At dimension at least ten this follows by the preceding large
tests and N3. At dimension eight apply N3 on the nonliteral rows.
On a literal singleton host $J$, for the projected perfect lift
$P$ over $R$ put $I=O(P)$. Its 3-valuation is at most four by
N1.1. A noncentral $I$ would give a nontrivial perfect image on
an elementary abelian chief factor of $I$ as in F6, with section
$R$. At three the dimension is at most four, but
$v_3(|\operatorname{GL}_4(3)|)=6<16$. At another odd prime the
dimension is at most 20 and the section $\operatorname{PSL}_2(81)$
of $R$ requires at least 40 by
[Orders §5](../../HighRank/projective/45-orders.md), using the trace
of the alternating determinant form on a pair over $\mathbf F_{81}$.
This proves the assertion on the simple coordinate. Use the central
2-kernel of LocalTransfer to return to the component, as in F6.
On pairs the lift is already quasisimple.

Take the standard planes after reduction. Use the $l=5$ choice
in F6 of a three-space $A\le\ker\beta$ missing a position $i$
with $\beta_i=1$, avoiding the all-four word if $\beta$ has weight
one. At weight at most three the positive dimension is at least
$d-6\ge8$. At weight four another position in the support can be
used in the negative space of dimension eight. Thus the displacement
of every element of $C_{U_t}(\ker\beta)$ lies in $D(A)\le W$ by
(F3) at $c=x$ alone. Hyperplane and normal generation give (F1).

## P5. Reintroducing the point

Let $P_0=\langle t,e_1,e_2,e_3\rangle$. We prove

$$ W=\left\langle D(A): A\le P_0,\ \dim A=3\right\rangle .       \tag{P2} $$

The right side controls the comparison with an adjacent involution
when only three other positions are common.

The rank-four group $P_0$ normalizes $W$ because it centralizes
$\Gamma$. For $c\in P_0^\#$ it suffices for the forward inclusion
that $C_W(c)\le U_c$. If $c\in\Gamma$ use C1. At $c=t$ apply C3
on pure three-spaces, since the only possible coordinate is the
given simple component. At $c=tx$, with $1\le s\le3$, in each
hyperplane of $\Gamma$ choose a three-space containing a nonzero
word vanishing on the $s$ indicated positions. This exists by
dimension four of the hyperplane. The positive block must be received
since the chosen word lies wholly on that block. At $s=1,2$ this is
enough. At $s=3$ the positive positions alone give rank at most two
on that three-space, so both blocks are required. P2's combined
test applies. By C2 and hyperplane generation this proves the forward
inclusion.

For the reverse, take $A\le P_0$ of rank three and $Q\le\Gamma$
the even products on five positions. The rank-four $Q$ normalizes
$D(A)$. For $c\in Q^\#$ only $s=2,4$ occur. At $s=2$ the rank
of all negative positions together with $t$ is at most two by
the relation $c=x$, forcing the large positive block. At $s=4$
the rank of the positive positions and $t$ is at most two, so
the negative block is required and the centerless argument of
P2 applies. If $c\in A$ the conclusion is immediate. Thus
$C_{D(A)}(c)\le U_c$ throughout, by C3. Generating $D(A)$ by the
fixed groups of hyperplanes of $Q$ gives $D(A)\le W$ by C1 on
$\Gamma$. This proves (P2).

## P6. Overlaps and natural images

When five suitable positions fit, even five in D1 and the pure
system here have the common rank four of even products. For
$\operatorname{PSp}_d(3)$ at $d\ge18$ the four-system of D1 has
four positions of size four and at least a spare plane. Reduce
one position to size two. On these four positions any three still
have size at least ten. Two plus the enlarged spare have size at
least ten as well. D2 and the F5 one-position comparison remain
valid. Use the returned plane as a fifth position. The five
positions satisfy (P1) since the three smallest have sizes
$2,2,4$ and the spare is nonzero even. The common rank four of
the first four signs shows agreement with P1.

Under the natural maps in D5 an incoming C over three in the new
range can be put on the same five positions. When the receiving
row is A over three or C over nine, use the common rank four of
even products with an even-five system permitted there. An incoming
doubled system into C over three from A on dimension at least nine
has ambient dimension at least 18, already handled by D5 and
the preceding comparison. On exchanged pairs use P3. The same
remarks about conditional natural identification and finite searches
as in D5 apply. The extra chief factor calculation uses only a
composition series and a fixed field extension of degree four.
