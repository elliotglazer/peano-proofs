# Selection at a projected centralizer

## 1. Statement

Write $H_A=C_G(A)$, $U_A=O(H_A)$, $X_A=H_A/U_A$ and
$\pi_A:H_A\to X_A$, with $O=O_{2'}$. Use one letter for a
cyclic group of order two. A canonical lift of a component $M$ of
$X_A$ is $K_A(M)=(\pi_A^{-1}M)^{(\infty)}$. Here the superscript
means the last derived subgroup. It is perfect, maps onto $M$,
is subnormal in $H_A$, and has odd kernel $O(K_A(M))=K_A(M)\cap U_A$.
The full preimage modulo this lift is odd. Each component of $X_A$
has centre of 2-power order by odd subnormality. For a pair
$(t,M)$ at an involution define
$$
 Q_t(M)=C_{X_t}(M),\qquad R_t(M)=\pi_t^{-1}Q_t(M).
$$
In particular $t\in Z(R_t(M))$, and $R_t(M)$ normalizes $K_t(M)$.
Do not assume that it centralizes this lift.

Take any finite group with a component at an involution as above.
Let $m$ be the largest simple quotient order of such components.
Fix **any** simple isomorphism type $S$ of order $m$ occurring here.
Among components over this $S$ choose any isomorphism type $M$
of the largest order. Write $s=r_2(M)$. Assume $s\ge 2$. Among
occurrences $(t,M)$ of this cover type maximize
$$
              d=r_2(Q_t(M)).
$$
Conjugate copies count as the same type, but occurrences at a
given involution count separately. One can further maximize
$|Q_t(M)|_2$ after this choice.

**Theorem P.** Write $K=K_t(M)$ and $R=R_t(M)$.

1. For every involution $b\in R$, putting $D_b=C_K(b)^{(\infty)}$,
   its image $M_b=\pi_b(D_b)$ is a **single component**
   isomorphic to $M$. In particular $t\in R_b(M_b)$. Write
   $K_b=K_b(M_b)$ and $R_b=R_b(M_b)$. Then
   $$
       D_b=C_{K_b}(t)^{(\infty)},\qquad
       C_R(b)=C_{R_b}(t),\qquad
       D_b\cap U_t=D_b\cap U_b=O(D_b).                 \tag{P1}
   $$
   The same equality of intersections with $H_t\cap H_b$
   holds for the preimages of the normalizers of the two
   components. Conjugation on $M,M_b$ by this common stabilizer
   agrees under the isomorphism induced by $D_b$.
2. For commuting involutions $b,c$ of $R$, transport of $M_b$
   from $b$ to $c$ gives exactly $M_c$. The identifications on
   this triangle compose to the identity. More generally for
   every nonidentity 2-subgroup $A\le R$ the group
   $D_A=C_K(A)^{(\infty)}$ is a canonical lift in
   $H_{\langle A,t\rangle}$ with $D_A/O(D_A)\simeq M$.
   A unique canonical lift in $H_A$ contains it and maps
   to $M_a$ at every involution $a\in A$. The two lifts
   have isomorphic quotients modulo their respective odd cores.
3. Under the extra maximum on $|Q_t(M)|_2$, for every Sylow
   2-subgroup $P$ of $R$ and involution $b\in Z(P)$ one has
   $P\in\operatorname{Syl}_2(R_b)$ and $r_2(Q_b(M_b))=d$.
   For this conclusion one may instead maximize $|Q_t(M)|_2$
   **first**, breaking ties by rank, provided (P1) holds
   throughout that Sylow subgroup.
4. If $d\ge2$ then
   $$
      K=\langle D_b:b\in F^\#\rangle
   $$
   for **each** four $F\le R$. Each term is an actual subgroup of
   the corresponding lift $K_b$. All elementwise fusion on a
   Sylow 2-subgroup of $D_b$ induced by $K,K_b,D_b$ agrees.

This is a projected version of the universality comparison.
The rank and all involutions quantified in the theorem are on
the **larger** centralizer modulo the odd core. In particular no
condition on the rank of $C_G(K)$ or the size of $O(K)$ is used.
Theorem P identifies the common restriction of the lifts. It
does not in general make them equal.

## 2. The transfer on one edge

We use [LocalTransfer §§1–4](../../HighRank/outer/LocalTransfer.md),
whose entry into the layer uses
[FixedAction §§7–8](../../HighRank/outer/FixedAction.md).
Here is the exact input. For a finite group $Y$ with $O(Y)=1$
and a 2-group $T$ acting on it, a perfect canonical lift in $C_Y(T)$
lies in $E(Y)$. On each nonzero simple coordinate of that layer
its simple quotient order is bounded by the coordinate order.
In equality the support is exactly one $T$-orbit of components
and the group is the image of a full diagonal, with the point
stabilizer acting trivially on the component. For an odd kernel
the argument is applied after projection. In particular if
$1\ne A\le P$ are 2-groups, the largest simple quotient order
at $P$ is at most that at $A$. For a lift of order $m$ on the
simple quotient, the supports at $A$ of distinct such lifts
at $P$ are disjoint, the supporting components map onto the
selected cover, and the kernel on projection to $X_A$ is the
odd core of the lift. The assertion for nonnormal inclusion is
by a chain of normal inclusions in the 2-group, as in §4 there.
These statements concern simple quotient order before either
cover order or projected rank is compared.

For $b\in R$ an involution distinct from $t$, let $B=\langle t,b\rangle$.
The fixed group of $b$ on $K$ maps onto $M$ by counting in each
odd fibre, and $D_b$ still does so by perfectness. Its kernel is
$O(D_b)$, since the kernel is odd and $O(M)=1$. Subnormality in
$H_B$ follows by intersecting a chain for $K$ with $H_B$ and
using characteristicity inside $C_K(b)$. Thus $O(D_b)\le U_B$
and $D_b\cap U_B=O(D_b)$. This gives a component of $X_B$.
The lift there is $D_b$ itself. Indeed it is perfect and normal
up a subnormal chain in $D_bU_B$ whose successive steps are
solvable, as each is a quotient of a subgroup of $U_B$.
The last derived group of this product is precisely $D_b$.

Apply the transfer at $b\le B$. Since $B$ acts on $X_b$ by $t$,
the image of $D_b$ there is a single component $M_b$ fixed
pointwise by $t$, or a diagonal on two components $L,L^{\pi_b(t)}$.
In the second case the component $L$ has simple quotient
isomorphic to $S$ and admits a central epimorphism onto the
diagonal isomorphic to $M$. Hence $L\simeq M$ by the second
maximum. The diagonal homomorphism is injective, and the two
components intersect trivially. Indeed an even central
intersection would contain an involution fixed by $\pi_b(t)$,
by parity on the involutions in it, and that involution would
die under the diagonal. There is no odd part in a component
centre in $X_b$.

Call $b$ *single* when the former alternative holds, and include
$t$ among the single involutions. For a single $b$, $D_b$ is
also the canonical lift at $B$ obtained from $K_b$ by restricting
to $t$. To see the match explicitly, $H_B$ maps onto
$C_{X_b}(\pi_b(t))$ with odd kernel, so induces an isomorphism
modulo odd cores. Its component from $D_b$ corresponds to $M_b$
under this isomorphism. The same construction from $K_b$ gives
that very component, hence the identical canonical lift. In
particular (P1)'s first and last identities hold.

In $H_B$ the normalizer of $D_b$ is the intersection with
the preimage of $N_{X_t}(M)$, by projecting $D_b$ in one
direction and using its construction from $K$ in the other.
The same holds at $b$. Both projections identify $D_b/O(D_b)$
with their full component equivariantly. Taking the kernels
of these actions gives the remaining identity in (P1).

## 3. A triangle before excluding pairs

Let $c$ be single, and $b\in R$ any involution commuting with $c$.
By (P1) at $c$, $b\in R_c$. For any nonidentity 2-subgroup $A\le R$,
$C_K(A)$ maps onto $M$ since a 2-group acting on each odd fibre
has a fixed point. Thus $D_A$ maps onto $M$. When $b\in A$,
$D_A\le D_b$ by inclusion of derived series, and it maps onto
the **whole** image of $D_b$ in $X_b$ since $D_b$ has the same
kernel on projection to $X_b$ as to $X_t$. This reasoning works
even for a pair at $b$.

Apply this with $A=\langle b,c\rangle$. Since $D_A\le D_c\le K_c$,
we have $D_A\le C_{K_c}(b)^{(\infty)}$. Both groups map onto
$M_c$ in $X_c$. The edge calculation from $c$ to $b$ identifies
the kernels on the latter group in $X_c,X_b$. Consequently
$$
    \pi_b\big(C_{K_c}(b)^{(\infty)}\big)=\pi_b(D_A)=\pi_b(D_b). \tag{P2}
$$
If $b$ is paired, $c$ therefore interchanges its very same
supporting pair. Indeed those components are intrinsic, the
ones with nonzero simple-coordinate projection of the displayed
image. In particular a paired $b$ cannot commute with all
members of any four in $R$ consisting of single involutions
and the identity. If $b$ is single, (P2) gives the required
triangle identities, since all the maps are induced by $D_A$
with the same kernel.

## 4. Removing every pair in $R$

The rank $d$ is also $r_2(R)$ by lifting Sylow groups through
$U_t$. Take an elementary abelian group $F\le R$ of rank $d$,
necessarily containing $t$. Suppose $b\in F^\#$ is paired.
In $X_b$ the image of $F$ still has rank $d$ and centralizes
the diagonal pointwise. Indeed $F$ normalizes $D_b$ and acts
trivially on its quotient $M$. Its subgroup $F_0$ fixing
both factors individually has rank $d-1$, since $t$ interchanges
them. It centralizes both by projection in the direct product
of §2. It meets the second factor trivially since $\pi_b(t)$
fixes $F_0$ pointwise and interchanges disjoint factors.
Consequently $Q_b(L)$ contains an elementary group of rank
$d-1+s>d$ by adjoining a rank $s$ elementary subgroup in the
second factor. This contradicts the choice of $d$ for the
cover type $M$. Every member of $F^\#$ is single.

If $d\le s$ the same contradiction works for *any* paired $b$:
adjoin $\pi_b(b)$ to the rank $s$ group in the second factor.
It centralizes everything there and does not belong to that
factor since it is fixed by $\pi_b(t)$. We may suppose $d>s$,
hence $d\ge3$.

Take $P\in\operatorname{Syl}_2(R)$ through $F$. There is a
normal four $V$ in $P$ by
[OddCores §2, the elementary 2-group calculation](../../B4/OddCores.md).
Put $T=C_P(V)$ of index at most two. The intersection $F\cap T$
contains a four of single involutions with the identity.
Consequently all involutions of $V$ are single by §3 and then
so are all those of $T$.

For an involution $b\in P-T$, $C_V(b)=\langle z\rangle$ of
order two. We have $T>V$ since otherwise $V\le F\le T$, an
order contradiction. By parity there is a $b$-fixed nonidentity
coset $xV$ in $T/V$. Write $x^b=xe$ with $e\in V$. Applying
$b$ again gives $e\in C_V(b)$. Both elements of $C_V(b)$ are
displacements on $V$, so this coset has a fixed representative.
Hence $C_T(b)$ has order at least four. The element $z$ is
central in $T$. A second involution there commuting with $b$
would give a four of single involutions centralized by $b$,
as required. Otherwise $z$ is a square in $C_T(b)$ by taking
a power of any element of order at least four. For paired $b$,
the whole $C_T(b)$ would stabilize its supporting pair since
it normalizes $D_b$. But $z$ must interchange that pair by
(P2) and cannot do so as a square. This contradiction proves
that all involutions of $P$ are single. Since $R$ normalizes
$K$ and centralizes $t$, the assertion passes to every Sylow
subgroup of $R$ by conjugacy.

## 5. Consequences and checks

For arbitrary $1\ne A\le R$, the perfect $D_A$ of §3 is
subnormal in $H_A$ **if $t\in A$**, by intersection. In
general choose $a\in Z(A)$ an involution. Then $A\le R_a$
by (P1), so $C_{K_a}(A)^{(\infty)}$ is a canonical lift
in $H_A$ with quotient $M_a$ as in §2. To account precisely
for the case $t\notin A$, the group $D_A$ is always the
canonical lift in $H_{\langle A,t\rangle}$, and
$$
             D_A=C_{C_{K_a}(A)^{(\infty)}}(t)^{(\infty)}.
                                                               \tag{P3}
$$
Indeed $D_A\le D_a\le K_a$ and the subgroups on both sides
are the last derived groups in $C_{K_a}(\langle A,t\rangle)$.
For equality one can use the two inclusions directly, since
$C_{K_a}(t)^{(\infty)}=D_a\le K$ and a perfect subgroup of
a group lies in its last derived group. The lift in $H_A$
may be larger when $t\notin A$. Its image at any involution
of $A$ is $M_b$ since it contains $D_A$, and projection
preserves cover order by LocalTransfer §4 at $b\le A$.
It is therefore independent of the central involution $a$
chosen, by disjointness of supports.

For $b\in Z(P)$ as in assertion 3, (P1) gives $P\le R_b$.
This first gives rank $d$ by maximality, and then equality
of Sylow orders by the further maximum. The alternate order
of maximization only needs $P\le R_b$ when maximizing the
Sylow orders. For the stated rank assertion in that variant
one must maximize rank as a tie-break among these equal
Sylow orders.

The generation assertion follows from
[FourGeneration §1](../../HighRank/outer/FourGeneration.md)
for $K$ perfect, the odd group $O(K)$ and the action of $F$
trivial on $K/O(K)$. For fusion, take a Sylow 2-subgroup
$P_0$ of $D_b$, also Sylow in both $K,K_b$ by surjectivity.
If $A\le P_0$ and $A^k\le P_0$ for $k\in K$, write $k=du$
with $d\in D_b$, $u\in O(K)$. In $D_b$ the two subgroups
$A^d,A^k$ map to the same group modulo $O(D_b)$, so they
are Sylow in the preimage of that group. They are conjugate
by a member of $O(D_b)$ by removing a final $A^k$-factor.
The resulting map on $A$ agrees pointwise with the one by
$k$ since projection is injective on $A^k$. The same proof
works for $K_b$.

The essential distinction here is that the single-support
statement is proved simultaneously for all of $R$, including
noncentral involutions of its Sylow subgroups. It uses no
comparison of $|K|$ with $|K_b|$. All hypotheses on the
fixed-action and order calculations are listed in §2.
The bounds for all sections, ranks and witnesses are in
[the common transfer record](03-Transfer.md).
