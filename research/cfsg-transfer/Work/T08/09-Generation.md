# Removing the Sylow generation test in Theorem J

## 1. Statement

**Theorem J$^+$.** Let $G$ be finite nonabelian simple and
use the notation of [J §1](07-Multiple.md). Choose any maximum
simple quotient type $M$ for which the largest occurring cover
is simple. If $r_2(M)\ge3$, then every $X_t$ has at most one
component isomorphic to $M$.

The same conclusion holds at rank two if, under the supposition
of repetition, the initial pair $P,Q$ of J §2 can be chosen
with condition 2 there. In this clause one retains the initial
$t$ and its simultaneous choices as in that section.

Only the first clause dispenses with an oddness check. The
proof extends [J](07-Multiple.md) and [its block argument](08-Blocks.md).
We give the replacements explicitly. We continue to write $I(P)$
for the involutions of $P$.

## 2. The three possible exceptions to generation

Let $M$ be any nonabelian simple group with $P$ Sylow at two.
Put $D=\langle C_M(x):x\in I(P)\rangle$ and
$H=D N_M(P)$. This is a subgroup since $N_M(P)$ preserves
$D$. It contains $P$. If $D\ne M$, then $H\ne M$ since
$1\ne D\triangleleft H$. In this case $H$ is strongly embedded.

Indeed, we claim $N_M(B)\le H$ for every nontrivial $B\le P$.
Descend on the order of $B$, starting with $P$. Every
2-element of $N=N_M(B)$ fixes some involution of $B$ by
parity, so belongs to $D$. Their generated subgroup $R$
is normal in $N$ and contains a Sylow 2-subgroup $T$ of $N$
through $N_P(B)$. When $B<P$ this $T$ is larger than $B$
and lies in $H$. Conjugate $T$ into $P$ within $H$ and apply
induction there. Thus $N_N(T)\le H$, and $N=R N_N(T)$
by Sylow conjugacy in $R$. This proves the claim. It holds
also for all nontrivial 2-subgroups of $H$ by Sylow conjugacy.
If $H\cap H^g$ is even, take $B$ Sylow at two in the
intersection. Then $N_M(B)\le H\cap H^g$. Normalizer growth
forces $B$ Sylow at two on both sides. After adjusting $g$
on the left and right by elements of $H$ we obtain a member of
$N_M(P)\le H$, proving strong embedding.

Consequently either the generation in (J1) holds or
[II.12.1](../../Embedding/12-recognition.tex#L12) applies to
$M$. In the latter case $M$ is one of
$$
              \operatorname{PSL}_2(q),\quad
              \operatorname{Sz}(q),\quad
              \operatorname{PSU}_3(q),\qquad q=2^h\ge4,          \tag{J9}
$$
with $h$ odd in the Suzuki case. We use the following conclusions
of [II.2.8](../../Embedding/02-models.tex#L709). The Sylow
2-subgroups correspond to points, with distinct Sylow groups
intersecting trivially. Each $P$ is regular on the other points,
and its involutions are central in $P$. The action on points
is faithful. The Sylow group is abelian only in the first
row, where it is elementary of order $q$ and its normalizer
acts transitively on $P^\#$ by the diagonal squares in
[II.2.3](../../Embedding/02-models.tex#L122).

An automorphism of odd order centralizing $P$ pointwise
is trivial. Indeed it acts on the set of Sylow 2-subgroups
fixing the point of $P$. On the other points it centralizes
the regular $P$-action, so acts trivially there: a permutation
commuting with the left translations in a regular action is a
right translation, of 2-power order here. The action of $M$
on the points is faithful, so an automorphism inducing this
identity permutation fixes each element of $M$.

## 3. Odd cores at a reciprocal pair

For a component $D\simeq M$ of an odd-core-free finite group $X$,
with $M$ as in (J9), and $x\in I(D)$,
$$
                            O(C_X(x))=1.                      \tag{J10}
$$
In fact $C_X(x)$ normalizes $D$ by uniqueness of the component
containing the involution, since $D$ has trivial centre. It
normalizes the unique Sylow 2-subgroup of $D$ through $x$,
which is contained in $C_X(x)$ by §2. The odd core centralizes
this normal 2-subgroup, hence acts trivially on $D$ by §2.
It is therefore in $C_X(D)\le C_X(x)$, which has trivial odd
core by J §3. This proves (J10).

For any reciprocal pair $f,e$ the image of $C_{U_f}(e)$
in $X_e$ lies in $O(C_{X_e}(\pi_e(f)))$ by odd lifting.
Apply (J10) and reverse the roles to obtain
$$
                  C_{U_f}(e)=U_f\cap U_e=C_{U_e}(f).           \tag{J11}
$$
Hence on any admissible $F,E$ in J §3 we have
$\theta(f)=U_f$ and $\theta(e)=U_e$ by coprime generation
on a four, and
$$
        W(F,E)=\langle U_f:f\in F^\#\rangle
              =\langle U_e:e\in E^\#\rangle .                 \tag{J12}
$$
The arguments of J §3 require no generation test on $M$.
In particular $W$ is odd by I.11.3 if a rank reaches three.
Alternatively at a pair of Sylow groups $P,Q$ use the stated
condition 2. The common $W$ is then independent of all the
fours in those two groups as there.

## 4. Forming the block without the generation test

Suppose we are in (J9), with repetition. J §§1–2 produce the
initial $t,P,Q$. Retain its notation for $K_x(B_x)$ at
$x\in I(P)$. Take a four $F$ through $x$ in $P$ and a four
$E\le Q$. Since $F\le R_x(B_x)$ the fixed group
$C_{K_x(B_x)}(F)$ maps onto $B_x$ by parity. It normalizes
$W$ by the **first** expression of (J12), as it centralizes
every $f$. The kernel in $K_x(B_x)$ is contained in $U_x\le W$.
Thus $K_x(B_x)$ normalizes $W$ and has **simple** image
$\widehat B$ in $N_G(W)/W$, since its intersection with
$W$ is normal of odd order. The identification in (P1)
makes the image independent of $x$ along the commuting graph
of $P$. Likewise obtain $\widehat A$ from the other side.
These assertions hold at any pair satisfying conditions 1
and 2 of J §2. At this stage they do not assert commutation.

For the initial $t$, the group $K_t(M_2)$ is generated by
$C_{K_t(M_2)}(f)^{(\infty)}$ for $f\in F^\#$ by
[FourGeneration §1](../../HighRank/outer/FourGeneration.md),
since $F$ centralizes $M_2$ in projection. Each restriction
lies in $K_f(B_f)$ and maps onto $\widehat B$ by (P1).
Thus $K_t(M_2)$ normalizes $W$ with image $\widehat B$.
Similarly $K_t(M_1)$ gives $\widehat A$. These two canonical
lifts at $t$ normalize one another and have commutator in
$U_t$. Hence their two images commute. Indeed the images
normalize one another and cannot coincide since the
commutator would then map onto a nonabelian simple group.
This establishes (J2) including commutation at the first pair.

Here are details that ensure commutation propagates in J §§4–6.
At a pair with commutation, conjugation by one lift preserves
$W$ and both images. Hence the last paragraph of J §4 holds.
In adjoining $C_x,C_y$ and the Sylow group $R$ as in J §5,
all constructions through (J3) and the choice of $P'$ use
only the comparisons, independence and conjugacy at the
old pair. For $Q,R$ and $P',R$ use the first paragraph
of this section to obtain simple images before proving
commutation. At $Q,R$ the images coming from the $B_z$ at
$z\in I(R)$ equal $\widehat B$ by (P1) at $x,z$. At $P',R$
the analogous images equal $\widehat A$ by (P1) at $y,z$.
The image from the $C_e$ at $e\in I(Q)$ is $\widehat C$.
As in J §5, generate $K_x(C_x)$ by its perfect restrictions
to $E$ to see that it normalizes $W$ with this image. Likewise
the perfect restrictions of $K_y(C_y)$ to $F$ give the
image from the $C_f$ at $f\in I(P')$. These two images
agree by (P1) at $x,y$.

Now $K_x(C_x)$ and $K_x(B_x)$ normalize each other with
odd commutator, so $\widehat C$ commutes with $\widehat B$
by the same argument as at the initial $t$. Use $y$ in
place of $x$ for commutation with $\widehat A$. This
supplies commutation at the new pairs, allowing the same
conjugacy step again. No assumption of commutation in the
original group has been made. This completes the replacements
in J §§4–5. Section 6 there gives the same block with (J4),
(J5) and all the stated vertex properties.

## 5. The full abelian Sylow case

The proof of [08-Blocks](08-Blocks.md) uses Sylow generation
only in excluding the full abelian Sylow case of §4 and of
[H §3](06-Pairs.md) for $d=2$. In the latter use of H,
a four is available from the rank bound or from the initial
conditions. All other steps of H need only the family and
the second property of H §1 after this case is excluded.
By §2 it remains to exclude the following configuration
for $M=\operatorname{PSL}_2(q)$, $q=2^h$.

There are two different blocks $i,j$ and for each position
$A$ of $i$ a full Sylow 2-subgroup $P_A$ of its preimage
lying in $N_j^\circ$, with analogous $P_K$ for positions
of $j$. These groups commute pairwise by the common Sylow
choice in 08 §4 or H §3. Write $V$ for their product. It is
elementary abelian of rank at least $d h$, since the groups
of one block are in direct product. All of $V$ preserves each
position in both blocks. Its action on $A/O_i$ centralizes
the corresponding Sylow group pointwise. Consequently the
image of $V$ on $A/O_i$ has rank at most $h$. Indeed by
the action on Sylow groups in §2, the image acts faithfully
on the remaining points inside the centralizer of a regular
group of order $q$. The same holds on $K/O_j$.

We claim that the joint action on $A/O_i$ and $K/O_j$ is
faithful for every choice of $A,K$. Suppose $1\ne u\in V$
is trivial on both. Choose a second position $B$ of $i$
and a four $F$ of $P_B$. For every $f\in F^\#$ the
component $M_f[A]$ contains $\pi_f(P_A)$ by (J5), since
$P_A$ centralizes $f$ and $H_f\cap A$ has odd index
over the canonical lift. Also $u$ centralizes $M_f[A]$
in projection. The transport between the $f$ is single
with the prescribed $A$-position by the proof of 08 §2:
the perfect restriction lies in $H_c\cap A$ at a second
$c\in F^\#$ and hence in $K_c[A]$. Thus (P2) at $u$
excludes a diagonal, since the three $f$ cannot all
interchange the same pair. If $u\in F$ this is already
the member assertion. As in (J6), the three perfect
restrictions generate $K_u[A]\le A$ and it maps onto
$A/O_i$. Moreover $P_A\le K_u[A]$ by the single comparison
at $f,u$ and odd index. The proof does not require $u\in D_i$.
Analogously obtain $K_u[K]\le K$ with $P_K\le K_u[K]$.
Their components at $u$ are distinct by odd intersection
of $A,K$.

Take $x\in I(P_A)$. It centralizes the component of $K_u[K]$
in projection at $u$. Transport to $x$ is single since
$u\in N_i^\circ\cap H_x$ preserves all the selected
components there. This gives an even common perfect lift
in $K$ and one of the positions of $i$, impossible.
This proves the claim.

Hence $\dim V\le2h$, so $d=2$. With positions $A,B$ in
$i$ and $K,L$ in $j$, we have
$$
                  V=P_A\times P_B=P_K\times P_L .
$$
Every nonidentity element of $P_K$ has both coordinates
nontrivial in the first product, by unique membership.
The normalizer of $V$ in $D_i$ acts transitively on the
elements with both coordinates nontrivial. In fact it
induces the full action of the normalizer of the projected
Sylow group in $D_i/O_i$ by Sylow conjugacy in $V O_i$,
and in each factor transitivity follows from §2. Thus
every nonidentity vector of $V$ is a member of some block.

For precision, any block $\ell$ obtained here from $i$ or
$j$ by this normalizer has $V$ as a Sylow 2-subgroup in
$D_\ell$. Exactly $2(q-1)$ nonidentity vectors of $V$ are
its members, by the two positions. The subsets for distinct
blocks are disjoint by unique membership and together
exhaust $V^\#$. This would give $2(q-1)\mid(q^2-1)$,
contradicting oddness of $q+1$. This excludes the configuration,
and finishes Theorem J$^+$.

The initial rank-three requirement in J was used only to
obtain condition 2 by I.11.3. The same is true after these
replacements. All four choices through a prescribed
involution only use rank at least two in a Sylow group:
adjoin a different central involution if possible, and if
the point is itself central adjoin any other involution.
The proof therefore gives the rank-two clause stated in §1.
