# A kernel of 3-rank one on the entire center

Use [E](Even.md), [K](Kernel.md) and the notation of [C](Cost.md).
This proof distinguishes the kernel on $A$ from the kernel on
one of its submodules.

**Theorem K1.** We have $r_3(C_P(A))\ge2$.

The rank-zero case would give faithfulness of $D'$ on $A$ by
simplicity of the $L_i$, faithfulness of the complement on
$R_D$ and trivial centers of the simple factors. This is excluded
by [M1](Markers.md) and K. Assume then that $P_0=C_P(A)$ has
rank one. By K we have $C_G(Z)\le H$, and $P_0$ gives a
three in $C_G(Z)$ after lifting through $U$. Thus $N_G(Z)\le H$
by strong embedding. In particular $T$ is Sylow in $G$.

## 1. The effective coordinates

Write $N=C_{R_D}(A)$ and $I=C_{\Sigma_0}(R_D/N)$.
Either one simple factor is trivial on $A$ and $N=1$, or
all simple factors are active and $N$ is nontrivial cyclic.
Write $S_h$ for the Sylow group of the inactive factor in
the first case, and set $S_h=1$ otherwise. By C §1
$|I|\le2$. Define
$$
 U_1/U=I\times S_h,\qquad A_1=Z_{U_1}=C_A(I),\qquad
 R_1=R_D/N,\qquad S_0=\Sigma_0/I .
$$
In particular $S_h$ acts trivially on $A$.
The actions of $R_D$ and $I$ commute on $A$, so $A_1$
is invariant under $D'$. For any odd-order operator moving
$A$, its moving part contains an $I$-fixed nonzero vector
when the operator commutes with $I$ on $A$, by the fixed
vector argument. Such a vector is moved by that operator.
For the active simple factors the same statement holds
since $I$ commutes with them. Thus $A_1$ carries a faithful
action of
$$
               (R_1\rtimes S_0)\times\prod_{\text{active }i} L_i ,
               \qquad T/U_1=S_0\times\prod_{\text{active }i}\Sigma_i .
                                                                    \tag{K1}
$$
Indeed $S_0$ acts faithfully on $R_1$ by its definition, and
an inner automorphism there has odd order. The rank of $S_0$
is at most two, and $[R_1,S_0]=R_1$. The product in (K1)
has 3-rank at least two by projecting a triple.

For the normalizing group upstairs use the preimage $Y_1$
in $N_H(U)$ of
$$
  (C_{R_D}(I)\rtimes\Sigma_0)\times S_h
                       \times\prod_{\text{active }i} L_i
$$
in the lifted group of E. This normalizes $U_1$.
If $I\ne1$, the group $C_{R_D}(I)$ maps isomorphically
onto $R_1$, by fixed lifting and inversion on $N$.
Otherwise it is $R_D$. Thus $Y_1/U_1$ maps onto (K1),
with at most the kernel $N$ in the case $I=1$.
The preimage in $Y_1$ of any simple coordinate alone in
$Y_1/U_1$ has precisely that simple quotient modulo $U_1$.
The Sylow group $T$ is the full preimage of its image in
$Y_1/U_1$. A plane in $Y_1$ normalizes $U_1$ by the lower
rank bound in C §1, using $I$ in place of $I_0$ in its
fixed-lifting argument.

Apply [P](Projection.md) with the faithful action (K1) on
$A_1$ in place of the action on $A$. This application uses
the following details of the proof. The flag estimates use
only the product action and the rank bound two on $S_0$.
The argument in P §1 for coordinate zero uses a maximal
invariant abelian normal subgroup of $R_1$ with no restriction
on its rank. P §2 separates coordinates using the bound on
$S_0$. The number of distinct used transvections is at most
two by their independence in $S_0$. For P §3 take $U_1$
in place of $U$. Thus, writing $J=J(T)$,
$$
  J(U_1)\le J,\qquad
  Z_J\le A'_1=\Omega_1 Z(J(U_1)),\qquad
  [A'_1,F]=[A_1,F]
$$
for any largest elementary $F$ of $T$, with the corresponding
equality of fixed codimensions. As in P, a coordinate is used
if it occurs in such a projection. Each used coordinate is
a full natural group of translations or a transvection
inverting a direct $C_3$ factor of $R_1$.

There is at least one used coordinate. Otherwise $J\le U_1$
has normalizer in $H$ by the plane above. Then
[I](Intersection.md) at $U_1$ contradicts (C2) for
$D_0=A_1$, since $C_P(A_1)=P_0$.

## 2. The coordinate spaces in $Z_J$

For each used coordinate take $M_i,Z_i,K_i$ as in
[M1, §1](Markers.md) with $A_1,A'_1,U_1,Y_1$ in place
of $A,A',U,Y$. The conclusions needed are
$$
 \begin{gathered}
 Z_i\le M_i\le Z,\qquad Z_J=Z_i\oplus K_i,\qquad
             v\in K_i\ \Longrightarrow\ 3\mid|C_H(v)|,              \tag{K2}\\
 1\ne v\in M_i\ \Longrightarrow\ C_G(v)\le H.
 \end{gathered}
$$
Each $M_i$ is invariant under $N_H(J)$ and $Z_i$ under
$N_H(T)$. We detail the checks on lifts.

For a simple coordinate the other factors of (K1) again
centralize its displacement since their abelianizations
are 2-groups and the natural scalar group is odd. Every
three of the opposite coordinates in the original $D'$
acts accordingly on $A_1$, giving an actual centralizing
plane. The normal closure used for the torus in M1 lies
in the preimage of the simple factor modulo $U_1$.
All its differences on $A'_1$ lie in $[A_1,L_i]$ by
the equality for largest subgroups and conjugation.
The lift of a diagonal generator normalizes $T$ since its
image modulo $U_1$ does so on the indicated Sylow group.
The affine-space argument of M1 gives (K2), since the
preimage in this construction has 2-kernel. Invariance of
$Z_i$ under $N_H(T)$ follows also from the original copy of
$L_i$ in $N_H(U)/U$, normal there by E. Its diagonal torus
acts on $A_1$ as the chosen lift does, since $I$ fixes
$A_1$ and the inactive coordinate acts trivially.

For a transvection use an actual involution $e$ in a largest
elementary subgroup mapping to that sign alone in (K1).
The product of $e$ with its conjugate by a lift of the
inverted three maps to a nontrivial three of the corresponding
direct factor. Its odd part $p$ is inverted by $e$ and
has 3-power order, since the possible kernel in $Y_1/U_1$
is a 3-group. Its displacement on $A'_1$ has dimension
at most two, by the two transvection displacements there.
It contains the moving plane in $A_1$, so is exactly that
plane. The projection along $C_{A'_1}(p)$ gives $K_i$
as in M1, since $e$ fixes $Z_J$. No order-three lift of the
specified generator is required. Each sign line is centralized
by a plane. Indeed if a simple factor is active, take a
three of that factor and a three of $P_0$. If none is active,
the single inactive factor contributes a three, and $R_D=R_1$
has rank two, so the fixed direct factor of the transvection
contributes another. The sign line is preserved by $N_H(T)$
using the quotient $\Sigma_0/I$ as in M1. Finally every vector
in the sum of two coordinate spaces has a centralizing three
from $P_0$.

For the invariance under $N_H(J)$ the condition of membership
in $U_1$ for an element of $J$ is intrinsic in $H$. In the
quotient $D$ it means trivial active simple coordinates and
trivial abelian projection to $\Sigma_0/I$, since the element
belongs to $T$. Conjugation preserving $J$ preserves these
conditions by E. Hence $J(U_1)$ is invariant as the join of
all largest elementary subgroups of $J$ satisfying these
conditions, using equality of the two maximum ranks in P.
The description of $M_i$ by differences on $A'_1$ now
applies exactly as in M1, since support on one coordinate
is preserved by the same test.

## 3. The full normalizer of $J$

We prove $N_G(J)\le H$. Suppose otherwise.
At distinct labels $H,H^g$ with $g\in N_G(J)$,
the projection from each $M_j^g$ to each $Z_i$ along
$K_i$ is injective. Indeed the full centralizer of a
nonzero vector in $M_j^g$ is inside $H^g$, and by strong
embedding it cannot contain a three in $H$. Thus by
reversing the argument all $M_i=Z_i$ and their dimensions
are equal, say $d$. In particular these spaces are fixed
as subspaces by $N_H(J)$.

If $d\ge3$, choose one coordinate and its torus lift of §2.
On $Z_J$ it fixes $K_i$ pointwise and acts by a multiplicative
generator on $Z_i$. Its transported images at distinct labels
are disjoint off zero by (K2), and all project isomorphically
by the preceding paragraph. The group $T$ is Sylow in $N_G(J)$
and fixes $Z_i$ pointwise. Apply [S1](Singer.md) to the action
of $N_G(J)$ on $Z_J$. This makes $Z_i$ invariant, impossible
at distinct labels.

If $d=2$ only one coordinate is used, by
[OddNormalizer](../../HighRank/three/OddNormalizer.md)
since two simple normalizers would supply independent threes.
The normalizer of $J$ then contains a plane in $H$.
Indeed $J$ is the join of all largest subgroups of the
preimage of that single coordinate over $U_1$ in $T$.
In (K1) the split torus at this coordinate contains a three,
and an opposite active three exists by the rank bound in §1.
Both normalize that preimage, and lift a plane there in
its normalizer in $Y_1$ using the direct simple factor and
the opposite group before quotienting by $N$.
This contradicts escape of the normalizer.

Suppose $d=1$ and two signs occur. The sum of their two
nonzero transported vectors lies in both original $K_i$
by (K2), since each vector projects nontrivially to both
lines. This sum is nonzero since the sign planes are
independent. It is centralized by the two elements $p$
from §2. Their images generate the product of two cyclic
threes in $R_1$. Hence the group they generate maps onto
that product and a Sylow three maps onto it too. This Sylow
group is noncyclic and thus has rank at least two. So the full
centralizer of the sum lies in $H$, but it contains a three
from the transported $P_0$, impossible.

Finally suppose only one sign occurs. Sum the orbit of its
nonzero vector under $N_G(J)$ in $Z_J$. The orbit size is
odd since $T$ fixes the vector and is Sylow. All summands
project to the same nonzero vector along $K_i$ by (K2) and
the invariance at the original label. Thus the sum $v$ is
nonzero and fixed by $N_G(J)$, in particular $v\in Z$.
The opposite three used for the sign in §2, other than the
one in $P_0$, can be chosen normalizing $J$. In fact the
opposite simple factor, or the fixed direct factor of $R_D$
when there is no active simple factor, normalizes the
preimage of the single used sign over $U_1$ and hence its
characteristic join. That opposite three therefore centralizes
$v$. A three of $P_0$ also centralizes $v$ since $v\in A$.
These give an actual plane in $C_H(v)$ by lifting the
commuting threes in the original product modulo $U$,
so $N_G(J)\le C_G(v)\le H$. This completes §3.

## 4. After normalizer containment

Apply I at $U_2=U_1 J$, with $A_2=Z_{U_2}=C_{A_1}(J)$.
It gives a natural action as there and excludes any nonzero
subspace of $[A_2,T]$ normalized by a plane.

All active simple coordinates are used. Indeed for an
unused one $L_j$ the action on $A_2$ remains faithful by
the odd-element argument of P §1. Its displacement by
$\Sigma_j$ is centralized by all used simple factors
since they have natural quotient with trivial opposite
action. It is also centralized by the direct threes
inverted by used signs since the binary sign planes split
off. All remaining opposite actors normalize that displacement.
Thus the original opposite plane normalizes it on $A_1$,
contradicting I. Here the action of $R_D$ on $A_1$ factors
through $R_1$, so the full original opposite plane can be
used even when it does not normalize $U_1$.

If just one coordinate is used and is simple, the opposite
active rank comes from $R_1$. On $F=C_{A_1}(L_i)\le A_2$
the group $R_1$ acts faithfully, since its action on $A_1/F$
is trivial and it has odd order. The displacement of $S_0$
on $F$ is therefore nonzero by $R_1=[R_1,S_0]$, and centralized
by $P_0$ and a three of $L_i$, again impossible.
If only one sign is used there is no active simple factor,
so $R_D=R_1$ of rank two has a direct factor of order three
inverted by the sign and a nontrivial fixed direct factor.
The fixed space in $A_1$ of the inverted three lies in $A_2$
by the transvection decomposition. The complementary direct
factor acts faithfully there since it acts trivially on the
transvection plane. Its commutators with $\Sigma_0$ generate
it by projecting $[R_D,\Sigma_0]=R_D$. Thus $\Sigma_0$ has
nonzero displacement on that space, centralized by the
inverted three and the inactive simple factor, impossible.

For at least two coordinates including a simple one,
[M1, §4](Markers.md) gives a contradiction. Indeed the
inputs there are exactly the natural action and replacement
of I, the spaces $Z_i$ invariant under $N_H(T)$ and controlled
pointwise as in (K2), and the torus of any used simple
coordinate having displacement precisely $Z_i$ on $Z_J$
and centralizing the other $Z_j$. By I the spaces project
isomorphically onto the natural fixed line modulo the
fixed summand. They have a common odd dimension at least
three, excluding a sign. The same torus cannot act
transitively off zero and trivially on that line.
The normalizer and odd-core arguments justifying its action
on the fixed summand in M1 use the escaping local and do
not use $U$ or the kernel on $A$.

## 5. Two signs with an inactive simple factor

There remain two used signs and no active simple factor.
Thus $k=1$, $R_D$ has rank two, $N=1$, $A_1=A$, and
$R_D=C_3^2$ with independent inversions. Indeed (P2) splits
off both inverted threes, and a remaining factor would
increase the 3-rank. The two signs exhaust $\Sigma_0$.
On $A$ we have the two binary planes $D_1,D_2$ with
coordinate actions of $S_3\times S_3$, and a trivial
complement, by coprime splitting and the transvection
description. Every nonzero vector of either plane has a
centralizing plane at three from the other cyclic three and
the inactive simple group. Call such vectors controlled.

We give the reversed shear argument of
[OtherShear, §§1–3](../../HighRank/three/OtherShear.md)
with the inactive simple factor retained. Put
$Q=O_2(H)$, $V=\Omega_1 Z(Q)$, so $A=C_V(U)$.
If an involution $x\in H$ acts by a transvection on $V$
moving a member of $A$, its displacement line belongs
to one of $D_1,D_2$. Indeed the actions on $V$ of all
$K$-conjugates of $x$ generate a 2-group by the directed
cycle argument of [TransferLine, §1](../../HighRank/three/TransferLine.md).
Their pair products lie in the image of $K$ of order prime
to three. Their differences from one another are in the
normal 2-subgroup of that image, hence in the image of $U$,
which fixes $A$. Some $K$-conjugate of $x$ belongs to the
preimage of $D'$ in $N_H(U)$. To see this, $H=K N_H(U)$
and Sylow conjugacy puts $x$ into $T$, so a $K$-conjugate
belongs to $N_H(U)$. Modulo $U$ its image projects into
$D'$ since $D/D'$ is odd. In the preimage there of the
order-two image, Sylow conjugacy by the odd kernel gives
a conjugate inside the chosen copy of $D'$. If the image is
trivial the involution lies in $U$. Thus this conjugate
preserves $A$, so $x$ induces the very same operator there.
A nontrivial transvection on $A$ from the copy moves only
one of the two planes, proving the assertion.

Write $z$ for the nonzero fixed vector in $D_1$ of $T$.
By [Ratios](../../HighRank/three/Ratios.md) at the actual
epimorphism $H\to S_3\times S_3$, the class of $z$ contains
an involution $y=z^g\in T$ reflecting on $D_1$ and with
trivial sign on $D_2$. Choose it with $C_T(y)$ Sylow at
two in $C_H(y)$ by conjugation in $H$. We have $g\notin H$
since $z\in Q$. As $C_G(y)\le H^g$ and $z\in C_G(y)$,
we can arrange $z\in T^g$ by changing $g$ on the left
by an element of $C_H(z)$, since $T$ is Sylow there.

There is no binary plane of controlled vectors at the
transported label in $V^g$ fixed by $z$. Otherwise it lies
in $C_H(y)$ since $C_G(z)\le H$. Conjugate it into $C_T(y)$
by $C_H(y)\le H^g$, preserving control at that label.
One nonzero member has trivial first sign and therefore
centralizes $D_1$. By its control, $D_1\le H^g$.
Thus $\langle z\rangle=[D_1,y]\le V^g$ by normality in
$H^g$. This places all of $V^g$ inside $C_H(y)$ by
commuting with $z$, and hence inside $C_T(y)$ by normality.
A member of $D_1$ moving $y$ now acts as a transvection
on $V^g$ since its differences with $T$ lie in $\langle z\rangle$.
It moves $y\in A^g$. The preceding paragraph forces $z$
to be controlled at the transported label, contradicting
strong embedding since it is controlled at the original one.

In particular $z$ reflects on $D_1^g$. The two planes
$D_1,D_1^g$ therefore supply the two opposite shears on
$\langle y,z\rangle$, giving an element $b$ interchanging
$y,z$. Then $b g^{-1}\in C_G(z)\le H$. The two signs of
$z^{g^{-1}}$ coincide with those of $y$ since $z^b=y$
and signs are homomorphisms on $H$. Thus $z$ centralizes
$D_2^g$, the forbidden controlled plane. This proves K1.

All conjugacy choices here take place on the original tables
and their indicated subgroups. In particular the use of Ratios
in §5 controls signs of actual involutions only. The inactive
simple Sylow component of $y$ is unrestricted. The orbit sum
in §3 has length at most $|G|$, and the single-coordinate
linear argument uses the explicit bounds in S1.

