# Natural coordinates in the centre of the Thompson subgroup

Use [P](Projection.md), including its faithfulness hypothesis.
We prove

**Theorem M1.** If $D'$ acts faithfully on $A$, then
$$
                     J(T)\le U,\qquad C_G(Z)\not\le H .
$$
The assertion is a conditional elimination of all other cases
with this faithful action. The second conclusion is by
[W](Weights.md) once the first is known.

Suppose $J(T)\nleq U$. Write $J=J(T)$, with $A',Z_J$ as in P.
A used coordinate will mean a used simple factor or one used
transvection in the sense of P. Its dimension is $d_i$ in
the simple case and one in the transvection case.

## 1. Subspaces associated with a coordinate

For a used simple factor set
$$
         D_i=[A,L_i],\quad M_i=[A,\Sigma_i],\quad
         F_i=C_A(L_i).
$$
The space $D_i$ maps onto the natural quotient $A/F_i$, but
the kernel need not be zero. All other factors of $D'$ centralize
$D_i$. Indeed they act on the natural quotient in its scalar
centralizer, the multiplicative field group. The centralizer
description follows by commuting with the two root groups,
as in Return, §4. The other simple factors are perfect and the
abelianization at coordinate zero is a 2-group since
$R_D=[R_D,\Sigma_0]$. Thus all other factors act trivially
modulo $F_i$, giving the assertion on $D_i$ by commutation
with $L_i$. The whole $M_i$ lies in $Z$. Indeed all nonzero
translations have the same fixed space on $A$ by P and the
involution displacement bound, so their displacements lie
in that common fixed space. They map onto the fixed line
in $A/F_i$.

Choose a largest elementary subgroup of $T$ projecting onto
$\Sigma_i$ and take an elementary subgroup inside it projecting
isomorphically onto this one coordinate by P. Let $Y_i$ be the
normal closure of this subgroup in the preimage of $L_i$ in $Y$.
Then $Y_i$ maps onto $L_i$, and $[A',Y_i]\le D_i$ by (P1)
and $Y$-invariance of $A',D_i$. Choose $\tau_i\in Y_i$
over a generator of the diagonal torus, of odd order by taking
an appropriate power through $U$. It normalizes $T$, since
on the lifted copy modulo $U$ its image normalizes $\Sigma$.
It acts on $Z_J$ with displacement
$$
                Z_i=[Z_J,\tau_i]=[M_i,\tau_i]\le Z .
$$
To check this, project into $A'/F_i$. The differences lie
in $D_i F_i/F_i=A/F_i$, and are fixed by the chosen lifts of
$\Sigma_i$, since both input and output of $\tau_i$ are in
$Z_J$. Thus their images are in the natural fixed line.
They include that line by $M_i\le Z\le Z_J$. The intersection
of the displacement with $F_i$ is zero by odd order since
$\tau_i$ fixes $F_i$ pointwise. This proves the formula.
The torus generator acts transitively on $Z_i^\#$, and
$$
                 Z_J=Z_i\oplus K_i,\qquad K_i=C_{Z_J}(\tau_i).
$$
The space $Z_i$ is invariant under $N_H(T)$. In $Y/U$ the
simple copy $L_i$ is normal by E, §3, including preservation of
individual factors since the map to $D$ gives their labels.
The translations are preserved and a generator of the torus
goes to another generator modulo translations in this copy.
On $M_i$ the translations are trivial. The displayed formula
therefore gives invariance.

We need the pointwise fact
$$
              v\in K_i\quad\Longrightarrow\quad
                         3\mid |C_H(v)| .                         \tag{1}
$$
In $A'/F_i$ take the affine space through the image of $v$
parallel to $A/F_i$. The action of $Y_i$ is defined on it and
its kernel over $L_i$ acts by translations. By irreducibility
of the natural module these translations are either all or zero.
In the first case the stabilizer of the point surjects onto
$L_i$. In the second the action is through $L_i$ and the point
is fixed by the upper translations since $v\in Z_J$. The sum
of its distinct orbit points is a fixed point in the affine
space, as the orbit size is odd. The torus has no nonzero
fixed vector in the direction space, so this fixed point is
the original one. In either case a three in $Y_i$ fixes the
image of $v$. It fixes $v$ itself by odd order, since $Y_i$
fixes $F_i$ pointwise. This proves (1).

For a used transvection $t$ take $Z_i=M_i=[A,t]$, a line.
By (P2) the three it inverts acts on a binary plane $D_i$
with fixed complement. Indeed this follows from the three
conjugate transvections calculation of VisibleSquare cited
in P. The centralizer of $t$ in $R_D$ centralizes this plane
since it commutes with both the reflection and the three.
The other simple factors do so for the same reason. The rest
of $\Sigma_0$ preserves that plane and its reflection line,
so $Z_i\le Z$. The line is invariant under $N_H(T)$ because
in $D$ conjugation normalizing $\Sigma$ fixes its coordinate
in $\Sigma_0$ by the abelian complement quotient.

There is a subspace $K_i$ complementary to this line in $Z_J$
satisfying (1). Take an actual involution $e$ in a largest
subgroup over the transvection and its conjugate by a lift
of the inverted three in $Y$. The product maps to a nontrivial
three in the indicated direct factor. Its odd part $p$ has
order three and is inverted by $e$. On $A'$ each involution
has displacement one by (P1), so $[A',p]$ has dimension at
most two, hence is exactly the plane $D_i$. Since $e$ fixes
$Z_J$ and normalizes $p$, the projection of $Z_J$ onto this
plane along $C_{A'}(p)$ is the single reflection line.
Take $K_i=C_{Z_J}(p)$.

For every coordinate, each nonzero member of $M_i$ has
centralizer contained in $H$. Indeed an opposite plane in
the copy centralizes the space, and lifts through $U$.
Every member of the sum of any two $M_i$ has a centralizing
three in $H$, taking the remaining rank outside the two chosen
coordinates. This uses the independent direct factors in
(P2) also for two transvections. Furthermore each $M_i$ is
invariant under $N_H(J)$, even though $U$ need not be invariant
there. For this last assertion $J(U)$ is generated by all
largest elementary subgroups of $J$ contained in $K$, since
$J\cap K=J\cap U$ and the ranks agree by P. Thus $A'$ is
invariant. Use the intrinsic description of $M_i$ as the sum
of $[A',e]$ over members of largest elementary subgroups
of $J$ projecting to the one indicated coordinate. The
description holds by (P1), and the coordinate condition is
preserved on the image of $J$ in $D$. For a simple coordinate
it means membership in $L_i$. For a transvection use also
the abelian complement quotient and the trivial simple
coordinates. This proves the invariance.

## 2. Controlling the normalizer of $J$

We claim $N_G(J)\le H$. For just one used coordinate, $J$
is the join of the largest subgroups of the preimage of that
coordinate in $T$. An opposite plane in the copy normalizes
that preimage, hence its characteristic join. This proves
the claim in that case.

Suppose $g\in N_G(J)\setminus H$. Call $H^g$ the label of
the transported spaces. At the same label any two choices
of the transport differ on the original side by $N_H(J)$,
so the $M_i$ at that label are well defined by §1.
Between distinct labels the projection of **each** $Z_j^g$
into **every** $Z_i$ along $K_i$ is injective by (1) and
strong embedding. Indeed a nonzero vector there has centralizer
in its own label, so cannot have a centralizing three in
the other label. Reversing the comparison proves all used
dimensions are equal.

If they are one, there are two distinct used transvections.
Both transported nonzero vectors project to the nonzero
member of each original line. Their nonzero sum therefore
lies in both original $K_i$. Its centralizer in $H$ contains
the two threes constructed in §1, projecting to independent
direct factors of $R_D$. They generate a group mapping onto
a plane with 2-kernel, giving an actual plane by Sylow lifting.
This puts the full centralizer of the sum in $H$, yet it
contains a three in $H^g$ by §1, impossible.

There remain at least two simple coordinates of a common
dimension $d$. We cannot have $d=2$, since then two simple
normalizers of Sylow fours supply independent threes in
$N_D(\Sigma)$, excluded by the first assertion of
[OddNormalizer](../../HighRank/three/OddNormalizer.md).
Thus $d\ge3$. Use the projections of $Z_J$ onto the various
$Z_i$ along the $K_i$, and all their transports under $N_G(J)$.
For projections $P,Q$ belonging to distinct coordinates at
the same transport we have $PQ=QP=0$ since each torus fixes
the other coordinate. We show that projections $P,R$ from
distinct labels satisfy
$$
                         PRP=P,\qquad RPR=R.                       \tag{2}
$$
Write $D=\operatorname{im}P$, $F=\operatorname{im}R$ in
this paragraph and use the torus generator $a$ at $P$.
We work with linear operators acting on the left.
In $D+F$ we have $\dim D=\dim F=d$ and $D\cap F=0$
by the centralizer test. The spaces $a^j F$, $0\le j<2^d-1$,
are disjoint in pairs since each is the graph over the same
subspace of $\ker P$ and $a$ acts regularly on $D^\#$.
Together with $D$ their nonzero vectors cover all nonzero
members of $D+F$ except those in
$K_0=(D+F)\cap\ker P$. No transported coordinate space
can meet $K_0$ nontrivially. At a different label this is
(1). At the original label such a vector would be in some
$M_j$, and adding the matching element of $D$ gives a nonzero
member of $F$. That member would have a centralizing three in
the original label by §1, impossible.
Thus $K_0$ is intrinsic in $D+F$ as the uncovered set
together with zero. The torus at $R$ also preserves $D+F$
and permutes all transported coordinate spaces, hence preserves
$K_0$. Its displacement lies in $F$, disjoint from $K_0$,
so $K_0\le\ker R$. The two kernels on $D+F$ now coincide,
which is (2).

Take $R,S$ from two distinct coordinates at the second
transport, so $RS=SR=0$. The torus generator $a$ at $P$
moves their label. Otherwise for a nonzero member $v$ of
$\operatorname{im}R$ we have $av-v$ nonzero in $D$ by
injectivity, but also in the same $M_j$ of the second label
by its invariance. This violates the centralizer test.
Apply (2) first to $S,aRa^{-1}$ and then to $P,R$.
Since $a-1$ and $a^{-1}-1$ factor through $P$ and land
in $D$, we get
$$
        S=S a R a^{-1}S
         =S(a-1)P R P(a^{-1}-1)S=S(a+a^{-1})P S .
$$
Here $a+a^{-1}$ vanishes on $\ker P$. By (2) the maps
$P,S$ on the two image spaces are mutually inverse.
It follows that $a+a^{-1}=1$ on $D$, contradicting
$|a|=2^d-1>3$ there. This proves $N_G(J)\le H$.

## 3. Every simple coordinate must be used

Put $U_*=U J\triangleleft T$, the preimage of all used
coordinates, and $A_*=\Omega_1 Z(U_*)=C_A(\pi J)$.
There is a controlled vector in $Z$ from §1, whence
$C_G(Z)\le H$. Apply [I](Intersection.md) to $U_*$.
Its normalizer assumption holds by §2 and $C_T(U_*)\le U_*$
since $Q\le U_*$. It follows that $[A_*,T]$ contains no
nonzero subgroup normalized by a plane at three of $H$.

If a simple coordinate $j$ is unused, the space $A_*$
is invariant under $L_j$ and the
action is faithful, by the odd-element argument of P, §1.
Choose a nonzero displacement of $\Sigma_j$ on it.
For each used simple $L_i$ the action of $\Sigma_i$ has
fixed space $C_A(\Sigma_i)$ with quotient over $C_A(L_i)$
the natural upper line. All displacements by the other factors
are in $C_A(L_i)$ by their trivial action on that quotient.
For a used transvection the corresponding plane splits
off by its normal order-three factor, and the other simple
factors act trivially on that plane. Therefore
$[A_*,\Sigma_j]$ is centralized by every used simple factor
and by each inverted order-three direct factor. It is also
normalized by the unused factors opposite $L_j$, including
the remaining direct factor of $R_D$ centralizing all the used
transvections. These give an opposite plane, a contradiction.
Thus all simple coordinates are used.

If only a single coordinate is used it is now the sole
simple factor. Then $r_3(R_D)=2$ and $A_*=C_A(\Sigma_1)$.
The space $[A_*,\Sigma_0]$ lies in $C_A(L_1)$ by the same
trivial action on the natural quotient. In fact it suffices
to work on $A_0=C_A(L_1)\le A_*$. The calculation of
[I, application](Intersection.md) at $k=1$ works here on
$A_0$, since the simple factor fixes that space pointwise
and it is $R_D,\Sigma_0$-invariant. For an involution $s$
in $\Sigma_0$ either a three centralizes $s$ in $R_D$,
or $s$ inverts the abelian $R_D$ and preserves each binary
weight pair. In either case a nonzero displacement on $A_0$
has a subspace normalized by a three of $R_D$, in addition
to the three in $L_1$. Thus $s$ acts trivially there.
The kernel of $R_D$ on $A_0$ contains $[R_D,s]\ne1$ for
such an $s$, which exists by (P2)'s underlying faithful
complement and $R_D=[R_D,\Sigma_0]$. This kills also the
displacements of the rest of $\Sigma_0$ as in I, and hence
the $R_D$-action. Since $R_D$ acts trivially on $A/A_0$
and has odd order, it acts trivially on $A$, impossible.

## 4. The remaining two or more coordinates

Apply the natural conclusion of I at $U_*$, writing
$X/R=\operatorname{SL}_2(2^n)$ with $R=O_2(X)$,
$V=\Omega_1 Z(R)$ and $F=C_V(X)$. Here $V/F$ is natural,
$Z=C_V(T)$, $M=X\cap H=N_X(T)$, and $Z/F$ is a line on which
$M$ is transitive off zero. Each $Z_i$ of §1 is invariant
under $M$ and disjoint from $F$ by control.
Thus every used coordinate has dimension $n$.
Since a simple coordinate occurs, $n\ge3$ by oddness.
All used coordinates are simple, and there are at least two.

Choose $\tau_i$ as in §1. It normalizes $V$. To verify this
use [OddNormalizer, §§2–4](../../HighRank/three/OddNormalizer.md)
through (7) and the surjectivity just after it on the family
of $N_H(T)$-translates of $V$. These steps have the natural
actions and replacement equality supplied by I and use only
the centralizer of $Z$ in the initial containment. Omit the
calculation with a three in (6), which is not used in (7).
If $\tau_i$ moves $V$, a cycle of odd length at least three
of distinct modules gives a surjection from $Z$ onto the
direct sum of the corresponding $n$-dimensional quotients
of $Z$, using the transported $F$'s. The last transport
around the cycle may change the choice of fixed summand
for the original module. Even without identifying those two
summands, the first three successive maps already force
displacement at least $2n$. Indeed on three successive
quotients one may prescribe the first coordinate to be zero
and the next two arbitrarily. The first two coordinates of
the difference under backward transport then determine both
prescribed coordinates. But $\tau_i$ has displacement only
$n$ on $Z_J$, which contains $Z$. This proves the assertion.

We supply the argument that $\tau_i$ also normalizes $F$.
Let $I_0$ be the image of $\langle X,\tau_i\rangle$ on $V$.
This group before projection lies in the escaping 2-local
$N_G(V)$ through $T$, so all odd elementary ranks there are
at most two, and at three at most one by Primitive, §4.
The image $S$ of $X$ is the simple $\operatorname{SL}_2(2^n)$
and its translations form a Sylow 2-subgroup of $I_0$.
By [OddNormalizer, §5](../../HighRank/three/OddNormalizer.md)
from the trivial-intersection argument up to the identification
by Volume II, $S$ maps isomorphically onto a normal subgroup of
$I_0/O_{2'}(I_0)$. Here the only needed assumptions are the
Sylow assertion, equality of the natural fixed spaces of the
nonidentity translations and the copy $S$ containing them.
In detail two Sylows meeting nontrivially have the same fixed
space and act by shears into it, so coincide. This persists
modulo the odd core by Sylow conjugacy in a preimage. A minimal
normal subgroup there contains the translations by the diagonal
torus and hence contains the simple copy. It is simple by the
trivial intersections and has a strongly embedded Sylow
normalizer, giving the same order by Volume II.

The odd core centralizes $S$. Indeed apply the characteristic
abelian layer argument of E, §3 with one precaution. The odd
core is in an **image** of a group of odd elementary ranks at
most two. For each elementary layer at $p$ use a Sylow
$p$-subgroup of the preimage of the numerator in
$\langle X,\tau_i\rangle$. It maps onto the layer, with
Frattini rank at most three by B6, Lemma 2. Any nontrivial
simple action on the layer would be irreducible in dimension
three by the two-dimensional argument of E. The induced action
would then be irreducible on this Frattini quotient by Sylow
conjugacy, since the numerator acts trivially on the layer.
Descent as in E is impossible. Thus the action on the odd
core is trivial by the soluble series argument. Consequently
$S$ is characteristic in its product with the odd core as the
last derived subgroup. It is normal in $I_0$ as claimed.

It follows that $F=C_V(S)$ is $\tau_i$-invariant. Now $Z_i$
and any other $Z_j$ each project isomorphically onto $Z/F$.
The same $\tau_i$ acts transitively off zero on the former
and trivially on the latter, a contradiction. This proves M1.

The auxiliary subspaces in §2 are subspaces of $\Omega_1 Z(J)$.
The transports can all be listed from $N_G(J)$, and the affine
fixed point in §1 is a sum over a finite orbit of odd size.
All simple-section tests in §4 are on proper 2-local sections.
This proof does not assume that an involution in $H/K$ lifts
to an involution in $H$ unless an actual largest elementary
subgroup supplies it.
