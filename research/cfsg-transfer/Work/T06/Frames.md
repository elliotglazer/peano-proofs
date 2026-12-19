# F. Four, five and six disjoint signs

Use C1–C3 of [Completion](Completion.md), and the proper-section
catalogue on $G$ as in [PROJECT](PROJECT.md). In this note $M$ is a
component of $X_t$ over an odd classical simple group $S$ on a space
of dimension $d$ and parameter $q=p^f$. Its center has 2-power order
since $O(X_t)=1$. In the unitary case the matrix field has order $q^2$.
Write $K$ for the canonical lift in $H_t$.

## F1. The assertions

Choose a row of the following table, $l$ disjoint blocks of size $a$
and a residual summand $D$ of at least the indicated dimension.
A, C and O denote respectively linear or unitary, symplectic and
orthogonal. For a symplectic residual summand round up to even dimension.
In formed spaces take perpendicular nonsingular summands, the chosen
blocks hyperbolic. We use the numerical restrictions [N1](Numerical.md).
Rows M and M5 will be used on a maximum. In particular the $d=10$
case at C over five has the additional N1.3 condition.

| Row | Applicability | $l$ | $a$ in A,C | $a$ in O | minimum $\dim D$ |
| --- | --- | ---: | ---: | ---: | ---: |
| M | $q\ge5$, except C over five with $d\ge12$ | 4 | 2 | 4 | 1 |
| M | $q=3$ | 4 | 4 | 8 | 1 |
| M5 | C over five, $d\ge12$ | 5 | 2 | — | 2 |
| H | all odd fields | 6 | 2 | 4 | 1 |
| U | all odd fields | 4 | 4 | 4 | 3 |

For H and U allow any individual block to have twice the indicated
size provided the residual bound holds. In H one may also use blocks
of any larger even dimension in A,C or any larger multiple of four
in O, with the same proof below. In allowing these larger blocks we
require each to be a sum of the indicated small blocks, split in the
quadratic case. Choices can always be made for the standard sizes:
in a quadratic space the anisotropic part fits in the remainder by
parity and its dimension at most two.

Each chosen block supplies a sign, the involution negating it, with
specific lifts in F2. Write $\Gamma$ for their rank-$l$ group and
$E=\langle t,\Gamma\rangle$ for a simultaneous lift in $H_t$,
of rank $l+1$. In each row put $k=l-1$.

**Conclusion.** The group $W(E,k)$ of C1 is defined. For a fixed
component $M$ and row it is independent of all the displayed choices
and is normalized by the inverse image in $H_t$ of $N_{X_t}(M)$.
Call it $W(t,M)$. Components at the same $t$ eligible for the same
row give the same group. In particular $H_t$ normalizes it when the
set of components used is invariant under $H_t$. If matched systems
of signs are used in two components, the diagonal system gives this
same group. The precise matching condition is in F4.

Furthermore

$$[K,U_t]\le W(t,M) \tag{F1}$$

in M, M5, U, and in H at dimensions $d\ge17,18,33$ in A,C,O respectively.
H always gives the preceding conclusions already at $d\ge13,14,25$.
U gives all conclusions in every family for $d\ge19$.
No maximum or centralizer rank is used in H or U.

## F2. Signs in a cover and at one row

On a plane use the quaternion group in $\operatorname{SL}_2(q)$ of
[MarkedClassical §1](../../HighRank/lifting/MarkedClassical.md).
The matrices
$\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ and
$\left(\begin{smallmatrix}b&c\\c&-b\end{smallmatrix}\right)$
with $b^2+c^2=-1$ square to $-I$ and anticommute. Existence follows
by intersecting the two translates of the sets of squares, each of
size $(q+1)/2$. For a unitary plane multiply the alternating Gram
matrix by a nonzero trace-zero scalar. A split quadratic four-space
uses the determinant model and one special linear factor. Its plane
operations lie in the derived isometry group even at three, since
the elementary generators have odd order and the abelianized
orthogonal group has exponent two. Repeat the action on disjoint
pieces for larger blocks.

Use the commutator of lifts of the two quaternion generators to $M$.
More generally a supported sign may use any such quaternion with the
specified central sign and lying in the special group of its block.
For lifts $u,v$ the elements $u^2,v^2,[u,v]$ agree modulo the central
kernel. Hence $[u,v]$ commutes with both and its square equals
$[u^2,v]=1$. This involution is independent of choices over the same
generators. Conjugation by a lift from another block changes both
generators only by central elements, so fixes this commutator. The signs
are independent even on the simple coordinate by the residual summand.
This proves the rank assertion, including independence from $t$ since
$tU_t$ is central in $X_t$. The elementary group lifts through $U_t$ by
a Sylow subgroup, containing $t$ since $t$ is central in $H_t$. Different
lifts are conjugate by $U_t$.

We record the transport at one row carefully. Write $x\ne0$ for a
binary word of length $l$, let $s$ be its weight and take $c=t^b x$
in $E$, using $x$ also for its sign product. At $X_t$ the action of
$c$ on the simple coordinate is the projective sign on the sum $V_-$
of the $s$ indicated blocks. Its complement $V_+$ contains $D$.
For either space $V_\epsilon$ the special group on it embeds into
$S$ by fixing the nonzero other space. It is subnormal in the projective
centralizer, since only interchange of the two eigenspaces is possible
in addition to their stabilizer. When this special group is quasisimple
it is an actual component there. For a split quadratic four-space use
the two factors separately at $q\ge5$, each subnormal. The small facts
used here are [TypeAFactors §2](../../HighRank/outer/TypeAFactors.md)
and [SeveralTests §4](../../HighRank/outer/SeveralTests.md).
In particular a positive space with at least one unused sign block
has dimension at least three in A, four in C and five in O. If it has
no unused sign block it supplies no sign that we need. The only
negative space carrying signs but lacking the indicated perfect factors
is one plane or one split quadratic four-space over the field of three,
in either case $s=1$.

Take the perfect terminal preimage of an indicated component in $M$.
It is quasisimple, centralizes the chosen lift of $x$ by central
displacement, and is subnormal in $C_{X_t}(c)$ by intersecting the
subnormal chain of $M$ with that centralizer. Each chosen sign on the
space is in this preimage by the quaternion commutator prescription.
In a split four-space use the product of the two factors, so a
quaternion need not be confined to the left factor. Components here
remain components modulo the odd core since their intersection with
it is central. Subnormality of the components, including the possible
interchanged pairs, is sufficient.

The map from $H_t\cap H_c$ to either fixed group in

$$
 C_{X_t}(c)/O(C_{X_t}(c))
       \ \cong\ C_{X_c}(t)/O(C_{X_c}(t)) \tag{F2}
$$

is onto before factoring by odd cores by odd fibers. Both composite maps
therefore have kernel $O(H_t\cap H_c)$. Each indicated component on the
left gives on the right a canonical lift in $C_{X_c}(t)$. By
[LocalTransfer §§1–3](../../HighRank/outer/LocalTransfer.md) this lift
lies in $E(X_c)$, has a single orbit of supporting components, and has
the same simple quotient on each supporting coordinate. For any one
coordinate $J$ the projected lift is either all of $J$ (paired orbit)
or a canonical lift for the induced action of $t$ on $J$. In particular
the indicated simple order divides $|J|$. For several such distinct
lifts supported on one coordinate the **product** of their simple
orders divides $|J|$. In a paired orbit no second lift occupies it.
In a singleton this follows by (3) of LocalTransfer and the product
of distinct components of the simple fixed group modulo its odd core.

The original signs belong in $X_c$ to the respective lifted groups
or their product: they lie in this product times the odd core by (F2)
and that quotient is odd. Here the product is normal in that extension,
since the odd core normalizes the full preimages and their terminal
derived groups. We never need to assert that such a lift is already
quasisimple for the balance test. In case of two matched systems one
can lift *both* full sets simultaneously through $U_t$ containing the
designated row. All pure signs commute with $c$ and the same reasoning
then applies to each system separately.

## F3. Balance in one component

Let $A\le E$ have rank $k$ and take $c\in E\setminus A$. If $c=t$,
all pure signs are already in $M$ at $X_c$. Otherwise use F2. When
$s=1$ and the small negative block is soluble, the pure signs except
that position still map into the layer of $X_c$. In all other cases
all pure signs do. Hence some nonzero member of $A$ maps into the
layer: we lose at most the $t$ direction and one sign direction,
and $k\ge3$. Apply C3.

For $c=t$ the only active coordinate could be $S$ itself. It satisfies
the four-intersection theorem of
[the balance table](../../HighRank/balance/README.md#1-what-is-proved-uniformly).
For other $c$, a coordinate $J$ in C3 must receive a canonical lift
from F2. Otherwise the member just constructed acts trivially.
For $s=1$ it must receive the large **positive** block: the subgroup
on the other $l-1$ positions alone meets $A$ nontrivially. More
generally the following rank bounds hold.

* If only the positive block acts, the possible image rank is at
  most $l-s+1$ including $t$, hence $s\le2$.
* If only the negative block acts, the possible image rank is at most
  $s$. Indeed the product of the $s$ negative signs acts as $t^b$
  on the coordinate since $c$ is central in $X_c$. Thus $s\ge l-1$.
* If both blocks act, one of $s\le2$ or $s\ge3$ holds. In M, M5, H, U
  the respective lower bounds for the dimensions of the two blocks
  are the sums of their actual constituent dimensions and the
  positive space includes $D$.

For these rank counts one can use only the stabilizer of $L$ in $E$
if $t$ interchanges components. When $t$ acts and is in the stabilizer
the count includes its one dimension. When it moves $L$, all pure
signs in the layer stabilize $L$, so $A$ is pure and the rank bound
does not increase. The $s=1$ argument above needs no action from any
soluble block on the chosen coordinate.

In the first two bullets we have the respective large block in
[N2, first table](Numerical.md), except that M5 has first threshold
$2(l-2)+2=8$ in C, as listed. In the third bullet one can use either
large block if present. For clarity, at H with $s=3,4$ the negative
dimension can be only $6,8$ in A,C or $12,16$ in O. But then **both**
simple quotients occur. Their defining-prime valuations add to at
least 21: in C take the minima at $(6,8)$ or $(8,6)$ giving 25,
in A at $(6,7)$ or $(8,5)$ giving 36 or 38, and in O each of the
two terms is at least 16. In M5 with $s=3$ the two dimensions are
at least $(6,6)$, giving $v_5\ge18$. In all such intermediate cases
the negative block alone has a mark as in N3. At H for a negative
quadratic block of dimension at least 12 in characteristic three take
a split eight-space. The nonquadratic groups in dimensions at least six
have a mark also at three using a four-space. Consequently the
alternating and projective-line exceptions are excluded as in N3,
and the other Lie rows have trivial four-intersection. The numerical
tests exclude every presentation host. This proves (C1).

The rank bounds when only one block acts use only projections of
members of $A$ to the coordinate. More explicitly the products on
the other block act trivially on $L$ if none of its lifts is received,
and otherwise we are entitled to use the order of that block.
The exact rank loss for $c$ in the negative-only case was used
above even when $t^b$ is the identity.

## F4. A matched pair and the pure systems

Suppose the signs have been chosen on two components. For the matched
case require the **same** source label and the same sizes in corresponding
positions, up to common natural identification, or sizes satisfying the
same lower bounds in each component, with the same defining prime.
For H and U the two families can differ. In these cases the individual
bounds of their rows must hold. In the matched case with different
families use the same natural dimensions of the negative and positive
spaces as given separately in each family, never identify them merely
because some orders are equal. Take simultaneous pure lifts $\Gamma_i$
through $U_t$ and the diagonal $\Delta$ using products at corresponding
positions. The two systems project independently on the two simple
coordinates so that the elementary groups have exactly the asserted
ranks.

For $E_\Delta=\langle t,\Delta\rangle$ repeat F3. At $c=t$ all positions
are in the two given odd classical components. At $c=t^b x_1x_2$,
the signs outside a possible single soluble negative position in both
systems give the required layer member. If $s=1$ the positive block
on at least one component must occur. If only negative blocks are
received the action of the matched rows has rank at most $s$, using
the relation of $x_1x_2$ with $t$. If only positive blocks are received
the rank is at most $l-s+1$. When both signs of block occur they need
not come from the same component. The same sum bounds in F3 apply
since both use the same prime. In H with different families the minimum
of the two exponents over all families at $s=3$ is nine and sixteen,
and at $s=4$ it is sixteen and nine. This proves (C1) also on the
diagonal. For U the size estimates start at 11 in all positive blocks
with $s\le2$, and at 12 in negative blocks with $s\ge3$.
In applications where two distinct odd parameters occur, the
same-prime requirement here only refers to their common characteristic.

We compare this group with $W(E_1,k)$, $E_1=\langle t,\Gamma_1\rangle$.
For C2 one can test every $c$ of the other system, since the two
systems commute. In a hyperplane of the source system choose a
$k$-space $A$ avoiding the preimage of $c$ under the label isomorphism
between $E_1,E_\Delta$ (send $t$ to $t$ and each position to the
corresponding position). This is possible since the hyperplane has
dimension $k+1$. If $c=t$ use C1 directly.

First let $c=t^b x_1$ and use $A$ in $E_\Delta$. The second component
is completely unaffected by $c$, so F2 transports its full simple
quotient. Any receiving coordinate for it satisfies the exclusions
of N3 and the large-block valuations. On any other coordinate ignore
the second positions and use precisely the image of $A$ in $E_1$.
The layer test of C3 is valid since at most one pure position was
omitted. The avoidance just specified permits F3. This proves one
inclusion.

Conversely let $c=t^b x_1x_2$ with $s\ge1$ and choose $A$ **entirely
in $\Gamma_1$**. Every hyperplane of $E_1$ contains such a $k$-space,
since $\dim\Gamma_1=k+1$. The nonzero $x_2$ makes $c\notin E_1$, so
this time no avoidance condition is needed. At $s=1$ the large positive
block of the first component is forced. For $s\ge2$, only the received
blocks of the first component matter to the action of $A$. If both
are received, the preceding sum argument applies. If only the positive
block is received the rank is at most $l-s$, and if only the negative
block is received it is at most $s$. There is no additional $t$ in
$A$. Thus a single large block is forced even if the second system
also acts on the receiving coordinate. This proves the reverse
inclusion without a double test for two small negative blocks.

Finally two pure systems on different components give the same
completion **without matching**. To see this use C2 with $c$ a
nontrivial sign product from the second and $A$ a hyperplane of
the first pure group. F2 transports the whole first component
unaffected by $c$. C3 and the individual large-block argument apply.
Reverse the comparison. Here one does not need equal characteristics,
provided the tests hold at each characteristic. All comparisons just
proved are for a common value of $k$.

## F5. Independence and normalization

C1 first gives normalization by $U_t$, so Sylow conjugacy proves
independence of the lift through this kernel. For a fixed decomposition
change the quaternion choices one position at a time. The other $l-1$
signs, with $t$, give a common $(k+1)$-space. If the signs first
agree only in $X_t$, adjust through $U_t$ to match this subspace by
Sylow conjugacy in its preimage. The same comparison permits cutting
down any enlarged block to the standard size, returning its remaining
coordinates to $D$.

For fixed sizes the natural special or derived group acts transitively
on ordered decompositions. Use ordinary bases or cancellation of
nondegenerate summands. In the unitary and linear groups correct the
determinant on one summand. In the orthogonal groups correct the
determinant and spinor signs by reflections of both norm classes in
a split summand. This argument does not require any pair in $D$.

This special or derived group is generated by $p$-elements supported
on at most two summands, counting $D$. In the linear case use elementary
matrices. In the unitary case use orthonormal bases and the special
plane groups. In the symplectic and orthogonal cases take hyperbolic
bases on each block and the hyperbolic part of $D$, leaving the
anisotropic part there. The one- and two-pair operations and the
line radicals with a residual parameter have the required supports.
These are the generation arguments of
[FixedGeneration §§3,6](../../HighRank/outer/FixedGeneration.md),
[B5 Generators §§3–4](../../B5/Generators.md) and
[B5 Orthogonal §1](../../B5/Orthogonal.md).

For a generator on two chosen blocks $i,j$, the sign rows with
$x_i=x_j$ commute with it projectively. The unique lift of the generator
of $p$-power order through a central 2-kernel still commutes with the
lifts of these rows. This gives a common rank $l-1$ in the pure signs,
hence a common rank $k+1$ including $t$. For a generator on $B_i+D$
use $x_i=0$. These comparisons give independence under all the
generators: apply each comparison to the initial system and transport
the common subspace under the successive products, or express the
change in the currently transported bases. This avoids assuming
connectivity by operations through $D$ alone when $\dim D=1$.
Finally every automorphism of the large simple label preserves the
class of decompositions with their possible quaternion choices by
[FixedInvolutions §1](../../HighRank/outer/FixedInvolutions.md),
using the dual decomposition for a linear duality. The dimensions
exclude triality. We have proved the normalization in F1.

## F6. Displacement

All the choices for this step can be standard ones. At each nonzero
word $x$ of $\Gamma$, if a coordinate sign $e_i$ lies in a large
block of the first table of N2 for the eigenspaces of $x$, then

$$ [C_{U_t}(x),e_i]\le U_x\cap U_{tx}. \tag{F3} $$

Indeed use F2 at both $c=x,tx$. The indicated component on the
right lifts to an actual component of $C_{X_c}(t)$. This follows on
a pair by LocalTransfer, and on a singleton by N3 and the central
2-kernel in (3) of LocalTransfer. The image of $C_{U_t}(x)$ is
normal odd in that same fixed group, hence centralizes the component.
This proves (F3). In particular (F3) only uses actual quasisimplicity
on the chosen large block.

Let $B=\ker\beta$ be a hyperplane of $\Gamma$. For individual
elements $u\in C_{U_t}(B)$ the displacements $[u,e_i]$ are
the same for **all** $i$ with $\beta_i=1$ because their pair products
belong to $B$. We give an $(l-2)$-space $A\le B$ such that for each
$x\in A^\#$ we may choose one such $i$ in a large block. The choice
of $i$ may depend on $x$.

* For $l=4$, if $\beta$ has weight one, take two coordinate vectors
  outside its support. For weight two take both coordinates outside
  it. For weight four choose an $i$ and take the even subspace on the
  remaining three. Each time use a missed position $i$ in the support
  of $\beta$ and the large positive block. At weight three write
  the support as $i,j,h$ with spare $r$. Use the words on
  $\{i,j,r\},\{i,h,r\}$. Both have large negative space containing
  $i$ and their sum has large positive space containing $i$.
* For $l=5$ in M5, fix $i$ in the support and choose any three-space in
  $B\cap\{x_i=0\}$, avoiding the weight-four word on the remaining
  positions if $\beta$ has weight one. At weight at most three use
  $i$ in the positive block, of dimension at least six. In the
  remaining weight-four case choose another position of the support
  of $\beta$ in the negative block, of dimension eight. The separate
  argument below handles dimension six.
* For $l=6$ choose $i$ in the support and take any four-space inside
  $B\cap\{x_i=0\}$, avoiding the all-five word if $\beta$ has weight
  one. At weight at most four the positive block containing $i$ has
  dimension at least $d-4a$, hence at least $9,10,17$ in the stated
  displacement range. For the all-five word there is another $j$ in
  the support and its negative block has dimension $5a$.

Thus by (F3) each displacement lies in
$D(\langle t,A\rangle)\le W(t,M)$, since it belongs to $U_t$
as well. Hyperplane generation of the odd group $U_t$ under $\Gamma$
and its normalization of $W$ give $[U_t,\Gamma]\le W$.
The signs belong to $K$ by odd index in the preimage of $M$.
A sign normally generates $K$ because its image normally generates
$M$ and the leftover odd perfect quotient is trivial by Part I.
The normalization under $K$ from F5 proves (F1).

For M5 the remaining dimension-six input in this paragraph is the
quasisimplicity conclusion for $\operatorname{PSp}_6(5)$, not the
exclusion of its section. In an actual canonical lift $P$ in $J$
over this label, N1 gives $5\nmid |O(P)|$. If its odd core is
noncentral, some elementary abelian chief factor inside it admits a
nontrivial $P$-action. Indeed automorphisms trivial on a full invariant
series with abelian factors form a soluble group, by induction using
the abelian group of displacements into the first term. A nontrivial
perfect image here has the indicated simple section, so this elementary
factor in characteristic different from five has dimension at least
$(5^3-1)/2=62$ by [Orders §5](../../HighRank/projective/45-orders.md)
using the section $\operatorname{PSL}_2(125)$ from tracing the
alternating determinant form to the base field in dimension six.
This contradicts the all-odd-primes bound of N1 in M5. On alternating
and Lie rows the argument of N3 itself applies at dimension six and
parameter five.

## F7. Uniformity

Only subgroups and projected canonical lifts in finite tables enter.
A frame requires at most six pairs of quaternion generators or their
products on at most $d$ blocks, and at most twelve simultaneous signs
in the diagonal comparison. $D$ denotes the residual natural summand
except in the notation $D(A)$ of C1. Subspace products, the special
group operations and the nontrivial scalar tests use the model bounds
of [I.1](../../OddOrder/01-arithmetic.tex) and the pinned catalogue
definition. Membership in the derived series and subnormality use
chains of length at most the group order. Connectivity under the
displayed generators is finite closure by multiplication, with at most
the order of the target group many steps. The calculations to choose
$A$ use at most six binary coordinates. All these arguments are
uniform over the witnessed odd prime powers.

