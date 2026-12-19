# Displacement above the kernel of a constituent

Work with [E](Even.md), $A=Z_U=\Omega_1 Z(U)$, $Z=Z_T$,
$D'=(R_D\rtimes\Sigma_0)\times L$ in $N_H(U)/U$, $R_D=O_3(D)$.
For a nonzero binary $D'$-submodule $D_0\le A$ put
$$
 S=\operatorname{im}(\Sigma\to\operatorname{GL}(D_0)),\quad
 s=r_2(S),\quad \sigma:T\to S,\quad U_*=\ker\sigma .
$$
Write $P$ for a Sylow three in $D'$, chosen as a product.
Call a nontrivial 2-subgroup **controlled** if its full normalizer
in $G$ lies in $H$. A plane in $H$ normalizing the subgroup suffices.
When invoking such a plane in $D'$ on a subspace of $A$, lift its
full preimage through $U$ and take a Sylow three in that preimage.

**Proposition C.** Suppose $r_3(C_P(D_0))\le1$.
One cannot have
$$
 d_{D_0}(B)\ge s+r_2(B)                                      \tag{C1}
$$
for every nontrivial elementary $B\le S$, with
$C_G(C_{D_0}(B))\le H$ whenever equality holds.

There is no hypothesis on $J(T)$ in this statement. Its proof
also isolates the effect of the weaker strict inequality
$d_{D_0}(B)>r_2(B)$ for use in [T](Tensor.md).

## 1. The projection and the planes

A simple factor $L_i$ either acts faithfully or acts trivially.
In the first case its image intersects that of all other coordinates
trivially by its center. In coordinate zero put
$N=C_{R_D}(D_0)$ and $I=C_{\Sigma_0}(R_D/N)$.
The subgroup $N$ is trivial or cyclic by hypothesis. We have
$I=1$ or $I=C_2$, since $I$ acts faithfully on $N$ by
fixed lifting in odd cosets, and the 2-part of the unit group of
a cyclic 3-group has order two. Write $I_0$ for the kernel of
$\Sigma_0$ on $D_0$. Then $I_0\le I$, since conjugation on the
image of $R_D$ is trivial. Every involution in $\Sigma_0/I_0$
lifts to an involution in $\Sigma_0$. Indeed the square of a
representative is in $I_0$, but its action on $N$ is trivial
by the unit group calculation. These observations apply without
any lifting of an involution to an involution in $T$.

In particular $S$ is the direct product of the active simple Sylow
groups and $\Sigma_0/I_0$. Its rank is positive. Otherwise all
simple factors and $[R_D,\Sigma_0]=R_D$ act trivially, contrary
to the kernel bound. The equality for $R_D$ follows from the
absence of a three-quotient and averaging on the Frattini layer
as in [I](Intersection.md).

A plane normalizes $U_*$. Indeed the active simple factors and
$C_{R_D}(I_0)$ centralize the kernel in $\Sigma$ modulo $U$.
If $I_0=1$ they have 3-rank at least two by the kernel bound.
Otherwise $N$ has rank one, no simple factor is inactive, and
$R_D=N C_{R_D}(I_0)$ by fixed lifting with trivial intersection
since the involution inverts $N$. Thus projection of an elementary
subgroup of maximum rank gives the required lower bound.
We have $C_T(U_*)\le U\le U_*$ since $O_2(H)\le U$,
and $D_0\le Z_{U_*}$.

For every involution $t$ in $S$,
$$
                         C_G([D_0,t])\le H .                        \tag{C2}
$$
Select its involution representative in $\Sigma$ as above.
It normalizes a triple at three in $D'$. In each linear group
use an involution normalizing a torus divisible by three and
conjugacy of involutions. In even characteristic this uses
the split torus and the interchange, or the norm-one torus
and field conjugation. In odd prime parameter use the split
interchange with one negative sign or the nonsplit conjugation
adjusted by a multiplier of norm $-1$. These give projective
involutions and are conjugate to any given one by the common
trace-zero characteristic polynomial with determinant one,
since the centralizers in the general linear group realize all
determinants. At index five use the single involution class with
centralizer $C_2\times A_5$ in
[VI](../../Abelian/16-janko.tex). If a component is trivial,
any three there suffices.

For $R_D$ of rank two and an involution acting, take an invariant
maximal abelian normal subgroup $B$ by
[Elementary, §1](../../HighRank/three/Elementary.md).
If it is cyclic, the involution inverts it and acts trivially
on $R_D/B$ since $C_{R_D}(B)=B$. A three in its fixed group
exists by lifting, and gives a plane with the central line
$\Omega_1 B$. Otherwise $\Omega_1 B$ already suffices.
Rank one in $R_D$ is immediate by cyclicity. The product of
these choices proves the triple assertion. On the triple use
the paired weights of [NormalPlane, §1](../../HighRank/three/NormalPlane.md).
A moved individual weight and its transport agree on a plane
so the differences on the binary pair give a nonzero invariant
subspace for the plane. If all occurring weights are fixed,
take a nonzero displacement on a binary summand centralized by
a plane. This proves (C2).

## 2. Strictness and the first crossing

Assume only $d_{D_0}(B)>r_2(B)$ on each nonzero elementary image.
Then every largest elementary $F$ of $T$ lies in $U_*$,
by comparison with $(F\cap U_*)D_0$. Hence $J=J(T)=J(U_*)$
has normalizer in $H$ by the plane in §1. In particular $T$
is Sylow at two in $G$. If $C_G(Z)\le H$ then
[I](Intersection.md) with $U_*$ contradicts (C2), since
$[D_0,t]\le[Z_{U_*},T]$ for any involution $t$ of $S$.
Therefore $C_G(Z)\not\le H$. Choose a minimal escaping
$X$ over $T$ in that centralizer by
[Primitive, §4](../../HighRank/three/Primitive.md).
Put $R=O_2(X)$, $M=X\cap H$. Some largest elementary $L_0$
of $T$ leaves $R$, since otherwise $J=J(R)$ would be normal
in $X$. In particular
$$
          D_0\le L_0\le U_*,\qquad j=r_2(L_0R/R)>0.                 \tag{C3}
$$

Now impose (C1) and the condition in equality. We prove $D_0\le R$.
Suppose otherwise. On $R/\Phi(R)$ the action of $X/R$ is faithful
by the Frattini kernel test and $C_X(R)\le R$. Also $D_0$
centralizes $R\cap U_*$, whose image has codimension at most $s$,
since $\sigma R$ is abelian of rank at most $s$.
By [RegularSigns, §1](../../HighRank/three/RegularSigns.md),
$$
               0<a=\dim D_0/(D_0\cap R)\le s .
$$
Here one uses the primitive bound on an active factor,
which exists since $O_2(X/R)=1$ and $R<T$.

Put $D_1=D_0\cap R$. It has centralizer in $H$ since $\sigma R$
is nontrivial by $C_X(R)\le R$ and $D_1$ contains $[D_0,t]$
for any involution $t$ there. By the elementary pair lemma
[III](../../RankTwo/06-fusion.tex#L215) take $g\in X$ with
$\langle D_0,D_0^g\rangle$ not a 2-group. As $D_0\le O_2(H)$
by characteristic two, $D_0^g\nleq H$ and $D_0\nleq H^g$.
Write $\sigma_g$ for the transported projection.
Both $b=r_2(\sigma D_1^g)$ and $c=r_2(\sigma_g D_1)$ are
positive since otherwise $D_0$ centralizes $D_1^g$ or conversely.
We obtain
$$
     s+b\le d_{D_0}(\sigma D_1^g)\le a+c,\qquad s+c\le a+b .
$$
Indeed $D_1\cap\ker\sigma_g$ centralizes $D_1^g$.
All inequalities are equalities, giving
$C_{D_0}(\sigma D_1^g)=D_1\cap\ker\sigma_g$. But $D_0^g$
centralizes this space, contrary to the equality hypothesis.
This proves the claim.

## 3. The span inside $R$

The reciprocal comparison on $D_0,D_0^g\le R$ now has $a=0$
for all $g$. Even strictness alone forces both projections zero.
Thus $V=\langle D_0^X\rangle$ is elementary. Put
$B_0=L_0\cap R$, $k=r_2(B_0/C_{B_0}(V))$. We have
$$
                  2k\le d_V(B_0)\le d_V(L_0)\le j+k .
$$
For the first bound kill the actions on the translates one after
another. At a drop of rank $b$ the common fixed space increases
by at least the displacement of the preceding kernel on that
translate, at least $2b$ by (C1). The last bound compares with
$C_{L_0}(V)V$. In case $k=j$, $C_V(L_0)=C_V(B_0)$ and
each translate can be placed first, giving equality $2b$
there. For $b>0$ this forces $b=s$ and equality in (C1).
For $b=0$ use $C_G(D_0)\le H$. In either case $L_0$
centralizes $C_{D_0^g}(B_0)$, hence lies in $M^g$ at every
translate, contradicting $T\cap\operatorname{core}_X M=R$.

Thus $k<j$. Apply [Twice, §4](../../HighRank/three/Twice.md)
to $D_0$ in place of the center there. Indeed $C_X(V)\le M$,
so there is an active factor and by $d_V(L_0)<2j$ just one.
The identities through (5) there require only that $T$
normalizes $D_0$ and $[R,L_0]$ centralizes $D_0$, both true
by (C3). Hence $O^2(X)$ centralizes $[V,R]$. If $\sigma R$
is nontrivial this contradicts (C2). If trivial, all transported
projections of $R$ vanish also, $k=0$, and $d_V(L_0)=j$
by the lower bound on the active factor. Then $L_0R=T$
by RegularSigns, §1, contradicting (C3) and $S\ne1$.

The projections, intersection ranks and selection of the
opposite conjugate use only finite lists of tables, subspaces
and elements. There is no assumption of $S$ acting faithfully
on an actual normal three-subgroup of $H$.

