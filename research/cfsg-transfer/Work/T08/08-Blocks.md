# Proper support and exclusion of the common block

## 1. Data

Assume a block $i$ as constructed in [J §6](07-Multiple.md)
and all its conjugates. Write $D_i/O_i\simeq M^d$ with
$O_i=O(D_i)$. A position $A$ will also denote its preimage
in $D_i$. Thus $O(A)=O_i$. Write $N_i$ for the stabilizer
of $i$ and $N_i^\circ$ for its kernel on the positions.
We have $D_i\le N_i^\circ$. A **member** is an involution
in a single position. The members are exactly the vertices
of $i$ and each belongs to a unique block and position.
For a member $x$ in $A$, $H_x$ preserves $i,A$. Its
selected components correspond precisely to the $d-1$
remaining positions, by J §6. For a position $B\ne A$
write $K_x[B]$ for the corresponding canonical lift, and
$M_x[B]$ for its component. Thus
$$
                K_x[B]\le B,\qquad K_x[B]O_i=B.               \tag{J5}
$$
An element of $H_x$ preserving $B$ acts on $M_x[B]$
as it does on $B/O_i$. In particular $H_x\cap D_i$
preserves every such component.

For $d=2$ use [H §§1–7](06-Pairs.md). Here are the checks
as that result was originally stated for a singleton hypothesis.
Each member has just one selected component at its own
centralizer and supplies exactly the opposite position by
(J5). A member $x$ from another block cannot stabilize $B$
and act trivially on $B/O_i$. Otherwise take a member $y$
in the mate fixed by $x$. Then $x$ centralizes $M_y[B]$.
The single comparison to $x$ holds because there is only
one selected component at $x$, so it cannot be a pair.
The common perfect lift lies in positions of two different
blocks and has even order, impossible. Thus the second
property of H §1 holds and the first is (J1). All the rest
of H uses only the family, these two properties and the
general finite group arguments indicated there. This
excludes $d=2$, irrespective of higher multiplicities at
involutions which are not vertices of these blocks.

Assume $d\ge3$ in the remainder. We work in actual Sylow
subgroups of the $D_i$. Each is an internal direct product
of its intersections with the positions, since $O_i$ is
odd. For any element of $D_i$ its support means the set
of nonidentity coordinates in $D_i/O_i$.

## 2. A component at every omitted position

Let $u\in D_i$ be an involution of proper support.
For each position $A$ omitted by $u$ there is a selected
component at $u$ with canonical lift
$$
                   K_u[A]\le A,\qquad K_u[A]O_i=A.           \tag{J6}
$$
It is unique with these properties. This was proved in (J5)
for a member. Otherwise take a Sylow subgroup of $D_i$
through $u$ and a position $B\ne A$ in its support. In
the $B$-coordinate choose a four $F$ through the entry of
$u$. The rank at least two guarantees such a four, and
$F$ centralizes $u$. Each $f\in F^\#$ supplies $K_f[A]$
by (J5). In $H_f\cap D_i$ the whole of $F$ and $u$ act
trivially on $M_f[A]$ since their $A$-coordinates are
trivial.

The transport of $M_f[A]$ to any $c\in F^\#$ is single
with image $M_c[A]$. Indeed the common perfect restriction
from $f$ is contained in $H_c\cap A$, and this group modulo
$K_c[A]$ is odd by (J5). Here $K_c[A]$ is normal in this
intersection since $H_c\cap D_i$ preserves every position.
The restriction therefore lies in $K_c[A]$, proving the
assertion by the support comparison. Consequently the
triangle argument [P §3](01-ProjectedSelection.md) applies
to all of $F^\#$ and $u$. The image at $u$ is single
since otherwise all three members of $F^\#$ would exchange
the same pair. Let $K_u[A]$ be its canonical lift. Then
$F$ acts trivially on the corresponding component and
$$
       C_{K_u[A]}(f)^{(\infty)}
                   = C_{K_f[A]}(u)^{(\infty)}\le A .
$$
By [FourGeneration §1](../../HighRank/outer/FourGeneration.md)
these three restrictions generate $K_u[A]$. Each restriction
projects onto $A/O_i$ by (P1), proving (J6). Two distinct
canonical lifts satisfying (J6) would have odd commutator
by projecting at $u$, impossible on projection to $A/O_i$.
This proves uniqueness, in particular equivariance under
elements preserving $u$ and the block.

**Uniqueness of attachment.** An involution cannot have
proper support in two different blocks. Suppose $u$ does
so in $D_i,D_j$. Choose omitted positions $A,K$ respectively.
Their components at $u$ from (J6) are distinct since
$A\cap K$ has odd order by unique membership. Take an
involution $x\in K_u[A]$. Its projection at $u$ centralizes
the other component. Transport the latter to $x$. The
image must be single because $u\in H_x\cap D_i$ preserves
all selected components there. Hence the common perfect
lift belongs both to $K$ and to one of the positions of
$i$ other than $A$, contradicting odd intersection.
It follows that
$$
  H_u\le N_i\quad\text{whenever }u\text{ has proper support in }D_i.
                                                               \tag{J7}
$$
Also any two proper subproducts of positions from different
blocks have odd intersection.

## 3. Exchanges and individual actions

No member $x$ in position $A$ of $i$ can exchange two
positions $K,L$ of a different $j$ while stabilizing $j$.
If it did, choose a commuting involution $u$ of $D_j$
with both $K,L$ omitted, in a remaining fixed position by
parity if one exists. If none is fixed, take an $x$-invariant
Sylow subgroup of $D_j$ and the product $v v^x$ from
another interchanged pair there. The two entries commute
in that Sylow group, so this gives the required $u$.
By (J6) the positions $K,L$ supply distinct components
at $u$ exchanged by $x$.

In $H_u\cap H_x$ modulo its odd core the diagonal of
this exchanged pair gives a selected component. Indeed
the common centralizer maps onto $C_{X_u}(\pi_u(x))$
with odd kernel, and the product of the two components
has fixed group a full diagonal, subnormal by intersecting
its subnormal chain. Its simple image survives the odd
core, giving the claim. The corresponding canonical lift
in the common centralizer lies in $K_u[K]K_u[L]\le KL$
by the support inclusion of
[LocalTransfer §4](../../HighRank/outer/LocalTransfer.md).
Transport to $X_x$ places this same lift in one or two
position preimages of $i$ by (J5). Both products have
proper support since $d\ge3$. Their intersection is odd
by (J7), a contradiction to this perfect lift of $M$.
Thus every member stabilizing a different block preserves
all its positions individually, since the induced permutation
has order dividing two.

Further, such a member $x$ cannot act trivially on any
$K/O_j$. Choose an involution $y$ in a different position
of $j$ fixed by $x$, by parity. Then $x$ centralizes
$M_y[K]$ by (J5). As in the preceding paragraph, transport
from $y$ to $x$ gives an even perfect group in $K$ and
in at most two positions of $i$. This contradicts (J7).

## 4. No commuting members in different blocks

Suppose a member of $i$ commutes with one of $j\ne i$.
By §3 each preserves all the opposite positions. For
each position $A$ of $i$ put $U_A=A\cap N_j^\circ$ and
for each position $K$ of $j$ put $U_K=K\cap N_i^\circ$.
All these groups have even order. Indeed a chosen member
of $j$ fixes an involution in each position of $i$ by
parity, and each such involution preserves $j$ by the
point centralizer assertion, hence all its positions by
§3. Use symmetry. Intersect all $U$ groups with one Sylow
2-subgroup of $N_i^\circ\cap N_j^\circ$ to give their Sylow
subgroups $P_A,P_K$. These groups are nontrivial and commute
pairwise by normality in that common stabilizer and odd
intersection. Put $Y=\prod_A P_A$, a direct product.

Choose $S_K$ Sylow in $K$ through $P_K$, invariant under
$Y$ by intersecting with a Sylow subgroup of $KY$ through
$P_K Y$. For a nonidentity $v\in Y$ with proper support,
$$
                       C_{S_K}(v)=P_K.                        \tag{J8}
$$
Indeed $w\in C_{S_K}(v)$ lies in $N_i$ by (J7) applied
to the involution power. For $p\in P_A$ the commutator
$[p,w]$ belongs to both $S_K$ and $A A^w$. These have
trivial intersection by proper support. Hence $w$ fixes
all $P_A$ pointwise, so preserves every position individually
since each $P_A$ contains a member. This gives (J8).

If $P_K<S_K$, take an involution in $N_{S_K}(P_K)/P_K$
fixed by $Y$, by parity. For a representative $w$ the
displacement map $Y\to Z(P_K)$, $p\mapsto w^{-1}w^p$ is a
homomorphism. Indeed $Y$ fixes $P_K$ pointwise, so $w^p$
and $w$ act there identically and the displacements are
central in $P_K$ as in (H2). This map is injective
on any two positions of $Y$ by (J8), because a product of
two positions has proper support. Choose $P_K$ of smallest
order among both sides, interchanging blocks if needed.
If smaller than the common Sylow order of $M$, the injection
of two opposite positions is impossible. Thus every $P$
is a full Sylow subgroup.

For a position $A$ and $a\in I(P_A)$ we have $C_K(a)$
contained in the stabilizer of $A$ by membership. Thus
$[P_A,C_K(a)]\le A\cap K$ of odd order. For nonabelian
$P_A$ apply [Paired §2](../../B5/Paired.md) exactly as
in H §3. We obtain trivial action of $P_A$ on $K/O_j$,
contrary to §3. In the abelian case each involution in
$P_A$ acts on $K/O_j$ as an inner involution of the
projected $P_K$ by the abelian argument of H §3. They
all occur by faithfulness from §3 and the Sylow orders.
Consequently $K\cap N_i(A)$ surjects onto $K/O_j$ by
(J1) and odd fixed lifting, where $N_i(A)$ stabilizes
position $A$ in $i$. But $a$ normalizes this intersection,
and its commutators with it lie in the intersection with
$A$, normal odd in $K\cap N_i(A)$. On the full image
this forces the action trivial, again impossible.

## 5. The final two supports

A member fixes only its own block, since by §3 it would
otherwise preserve an opposite position and fix a member
there by parity. If members $a,b$ of different blocks have
even product order, its midpoint involution $v$ commutes
with both. The involutions $av,bv$ are members by dihedral
conjugacy, so they belong to the blocks of $a,b$ respectively
by §4. Thus $v$ has support at most two in both blocks,
contrary to (J7). Hence members across blocks have odd
product order.

Take an involution $w$ of support two in $D_i$, the
product of two commuting members in different positions.
It cannot fix any other block $j$. Indeed no member in
$j$ can commute with it by (J7) and uniqueness of the
fixed block of that member. So $w$ would have to swap
all the positions of $j$. Take a $w$-invariant Sylow
subgroup of $D_j$ and a four $F$ in one position. The
products $f f^w$, $f\in F^\#$, form a four with the
identity and are of support two in $D_j$. They centralize
$w$, hence preserve $i$ by (J7) and preserve the two
positions of $w$ as a set. Thus one of them fixes both
positions individually, so commutes with some member of
$i$ by parity. But this would put that member in $N_j$
by (J7), impossible.

Finally take such a $w$ in $D_i$ and a member $b$ of a
different $j$. They cannot be conjugate since a member
fixes only its own block and has support one there. Thus
their product has even order. Its midpoint involution
$v$ fixes both blocks by (J7). If $bv$ is conjugate to
$b$, it is a member in $j$ and $v$ has support at most
two there, impossible by the unique fixed block for each
of these two support sizes. Otherwise $t=wv$ is conjugate
to $b$ and is a member of $i$ while $bv$ is conjugate
to $w$. The expression $v=tw$ rules out either position
of $w$ for $t$ by the same support argument.

Thus $t$ lies in a third position. In a Sylow subgroup
of $D_i$ through $t,w$ choose $c\ne t$ in a four through
$t$ in this third position. It commutes with $v$.
Since $b,c$ have odd product order, they are conjugate
in $C_G(v)$, so $cv$ is conjugate to $bv$. Yet $cv$
has three nontrivial coordinates in $D_i$ and cannot
have support two anywhere: if it did, its unique fixed
block would have to be $i$ since $cv\in D_i\le N_i$.
This proves the contradiction and completes Theorem J.

The support calculations in §§2–5 are on the given
finite group. Each use of odd intersection of two
subproducts is after proving (J7); each use of exact
commutation within a block is inside a common Sylow subgroup.
The arguments are adapted from [Blocks §§2–6](../../B5/Blocks.md)
and [StrongCliques §§2–5](../../HighRank/lifting/StrongCliques.md)
with the new omitted-position comparison in §2.
