# Centralization of the Sylow center and the residual kernel

Assume [E](Even.md) throughout and use the notation of
[C](Cost.md), in particular $A=\Omega_1 Z(U)$, $Z=\Omega_1 Z(T)$.

**Theorem K.** One has
$$
       C_G(Z)\le H,\qquad J(T)\nleq U .
$$
Every simple binary $D'$-submodule of $A$ has a Sylow-three
kernel of rank at least two. In particular the action of $D'$
on $A$ cannot be faithful if [M1](Markers.md) is used.

## 1. Unequal tensor parameters

We exclude the first possibility of [B](Modules.md).
Use the polynomial model and notation of [T](Tensor.md), §1
with $d=\ell$. The first group is the full $\operatorname{SL}_2(F)$,
and the second translation parameter runs over a subfield,
including $\mathbf F_2$ in the dihedral case. We call the latter
parameter field $F_0$. In the dihedral case an involution in
the image can indeed be put in the unit translation coordinate
over $F$ by choosing a Jordan basis. Both determinant-one actions
are retained under this change of basis.

The centralizer tests of T §1 are valid even for a proper
parameter subfield.

* In the two linear case a three of the remaining inactive
  coordinate together with a three in the appropriate factor
  normalizes each full axis $F+Fx$ or $F+Fy$. For an invertible
  tensor matrix the stabilizer in the product contains the
  graph from the smaller linear factor into the full one by
  conjugating its inverse transpose via the matrix. This supplies
  the second three for the pointwise stabilizer.
* In the dihedral case the remaining factors besides the full
  linear group have 3-rank two with cyclic image on the second
  two-space. A plane there normalizes $F+Fy$, the second natural
  space with the first coordinate fixed on its highest line.
  A three of the plane killing the cyclic image and a three in
  the full linear group normalize $F+Fx$. For an invertible
  matrix use the graph **on the whole plane** of the same
  inverse-transpose construction applied to its image.
  This works even without any order-three lift of a generator
  of the cyclic image.

Thus every displacement of a nonzero translation in $F^2$
has centralizer in $H$ by T §1, including formal translations
outside $F\times F_0$. Here such a formal displacement denotes
a binary subspace of $D_0$, not a claimed subgroup action
arising from $T$. Sections 1 and 2 of T now apply up to (T1).
Indeed $D_2$ is inside $R$ by triangularity, the two transported
images have dimension $>d$ if $D_0$ crosses $R$, and so span
$F^2$ over $F$ as required there. This forces the equality
of (T1), hence $F_0=F$. The case of equality is excluded
by T since a full second group then has degree at least two.
In the dihedral case equality is impossible by $|F|\ge4$.

If $D_0\le R$, use T §§3–4. The affine displacement bound
depends only on the $F$-span of the parameters, and the test
of a line containing $\sigma(R)$ uses the formal displacements
just proved controlled. If $L R=T$ then $\sigma(R)=F\times F_0$,
which spans $F^2$ as required. For the transport in §4,
$M=N_X(T)$ preserves the projection kernel. Indeed in $D$
the two linear factors are normal and in the dihedral case
the kernel on the zero coordinate is defined by projection
to the abelian quotient of $R_D\rtimes\Sigma_0$ followed by
projection to the effective involution group. Thus the
distinct-radical contradiction of T §4 applies without change.
These arguments exclude both equal and unequal parameters.

## 2. A single regular four-space

Suppose $C_G(Z)\not\le H$. If $U'\ne1$ choose a simple
$D'$-submodule $D_0$ inside $A\cap U'$, nonzero by the
normal subgroup intersection with the center of $U$.
If $U'=1$ choose any simple submodule inside $A$.
A plane in the kernel at three would centralize $D_0$
and thus normalize the nonzero space $C_{D_0}(T)\le Z$,
impossible by escape. Thus B and §1 give the regular
four-space case. Retain its $\sigma:T\to C_2^2$, projection
onto coordinate zero. Take $X$ and $L_0$ as in C §2,
with $D_0\le L_0\le U_*$, $L_0\nleq R=O_2(X)$.

First suppose $U'\ne1$. Then $D_0\le T'$.
Realize the regular four-space as all binary functions on the
translation plane. Put $D_2$ equal to the affine functions and
$Z_0$ to the constants. We have $Z_0\le Z$, and $D_2\le R$
as in T §1. If $D_0\nleq R$, an element of $D_0$ outside $R$
induces a central involution of $(T/R)'$ lying in $Z(T/R)$
by the affine first differences. Here $\sigma(R)\ne1$ by
$C_X(R)\le R$, so $[D_2,R]=Z_0\le\Phi(R)$.
On $R/\Phi(R)$ the involution has displacement in the
image of $D_2$, of dimension at most two and fixed by $T/R$.
The module is faithful by the Frattini test. This contradicts
[FourSpace, §1](../../HighRank/three/FourSpace.md)
for the given primitive escape. Therefore $D_0\le R$.

Now T §§3–4 apply with field of order two. The only
centralizer tests needed there are for displacements of
nonzero translations, precisely (C2). The affine and
full displacement formulas hold for all functions on
the binary plane using $1,x,y,xy$. The projection
kernel is preserved at the stabilizer by the abelian
quotient in coordinate zero. Thus these sections give
the same contradiction. Equivalently one can use
FourSpace §§3–5, with $Z_0$ in place of the constants
there. The whole $Z$ need not be one-dimensional.

## 3. The abelian kernel and the two reflection types

It remains to exclude $U'=1$. The faithful action on the
binary four-space gives $R_D=C_3^2$ since the 3-part of
$|\operatorname{GL}_4(2)|$ is nine and the 3-rank is two.
The action of $\Sigma_0=C_2^2$ gives independent signs by
simultaneous diagonalization and faithfulness. Hence E gives
an epimorphism
$$
                  H\longrightarrow R_D\rtimes\Sigma_0
                      \simeq S_3\times S_3 .
$$
Apply [Ratios](../../HighRank/three/Ratios.md) for this
epimorphism. The hypotheses there are strong 3-embedding,
simplicity and rank at least three, all on the original
groups. In particular both single reflection types occur
for actual involutions in $H$, and at most one nonidentity
type has an involution with 3-divisible centralizer in $H$.

Take a representative $y$ of each single type in $T$
by Sylow conjugacy. Its image in the lifted product of E
modulo $U$ commutes with the opposite cyclic three of
$R_D$. Lift that three to a three-group $B$ of order
three in $N_H(U)$ by Sylow projection. Then $B$ stabilizes
the coset $yU$. The set of involutions in that coset has
order a power of two. Indeed, since $U$ is abelian,
$(yu)^2=1$ is the kernel equation $u^y u=1$ for the
endomorphism $u\mapsto u^y u$, and $1\notin yU$.
Thus $B$ fixes an involution in that coset. Its type is the
original one. This gives 3-divisible centralizers for
both types, a contradiction. The count uses no assertion
that the entire preimage of an abstract reflection
contains an involution before invoking Ratios.

This proves $C_G(Z)\le H$. Now [W](Weights.md) gives
$J(T)\nleq U$. If any simple submodule had kernel of rank
at most one, B would already give the excluded escape.
Finally M1 contradicts $J(T)\nleq U$ under its faithfulness
assumption. This proves K.

The use of Ratios here is conditional on its class count
calculation and the preceding grid arguments in that note.
The only new counting step is a kernel size in an abelian
2-group, by enumerating at most $|U|$ entries per coset.
All projection choices are on the actual subgroup and quotient
tables, with the bounds of [Checks](Checks.md).

