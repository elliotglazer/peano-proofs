# A quadrangle forced by a torus in dimension five

This lemma belongs between P3 and P4 of [Polar.md](Polar.md). All its
hypotheses are those of P1 with $K=\mathrm{PSU}_5(q)$. In particular the
one-point charts and the description of the class $D$ in them are already
proved. We use uppercase $X,Z,Y$ for points (root subgroups) and $P_Z$
for the stabilizer of $Z$. An element of $D$ belongs to a unique point.

**Claim.** If $X,Y$ are at distance two and $Z$ is a common neighbor, they
have another common neighbor.

## U1. Two independent eigenvalues

In the chart of $P_Z$, the axes of $X,Y$ form a hyperbolic pair. Choose a
second pair through the axis of $Z$ perpendicular to the first. Write
$\mu=\{a\in\mathbf F_{q^2}^\times:a^{q+1}=1\}$. Let $E$ be the projective
image of the matrices with eigenvalues
$$
           (\alpha,\alpha;\ \beta,\beta;\ (\alpha\beta)^{-2})
                     \qquad(\alpha,\beta\in\mu)
$$
on these two pairs and the residual nonsingular line. This group centralizes
$X,Y,Z$ pointwise. Its order is $(q+1)^2/d$ where $d=\gcd(5,q+1)$,
since exactly the scalar matrices with fifth power one disappear.
The three characters before taking the quotient are distinct, since
$q+1\ge3$ is odd and each variable ranges independently. The induced
action on the line $L=XZ$ has exactly the two fixed points $X,Z$,
as the ratios $\alpha/\beta$ cover $\mu$.

We need the structure of this **same** group in the chart of $P_X$.
There it preserves both singular lines $X,Z$. Any two lifts to
$\mathrm{SU}_5(q)$ commute, since their commutator is scalar and fixes each
vector on the first of these lines. A lift $a$ has $a^{q+1}$ scalar.
Its value on that line belongs to $\mathbf F_q^\times$ and also has norm one,
so $a^{q+1}=1$. The full preimage is thus simultaneously diagonalizable
over $\mathbf F_{q^2}$, with mutually orthogonal nondegenerate character
spaces because all eigenvalues have norm one. The two specified lines have
different characters since the action on $L$ is nontrivial. Each therefore
lies in a different summand of dimension at least two. Split off hyperbolic
pairs through them in these summands. The determinant fixes the residual
eigenvalue in terms of the first two. The preimage has order
$d|E|=(q+1)^2$, so **every** such choice occurs. This recovers the displayed
description in the $P_X$ chart, with no assertion that the two charts induce
identical parameters.

Set $M=C_G(E)$ and $V=XZ$ as a subgroup product (distinguished from the
point set $L$). In $P_X$ the centralizer of $E$ is exactly the projective
block centralizer preserving the first singular line. Indeed any commuting
projective element in that chart commutes on lifting by the same scalar test
on $X$. In the block of $X$ we get a singular-line stabilizer in a unitary
two-space, in the block of $Z$ a full unitary two-space, with determinant
corrected on the last line. The groups of transvections $X,Z$ give a
Sylow 2-subgroup $V$ of $M\cap P_X$. To see the orders, a singular line
in a unitary two-space has $q$ other singular lines, forming the affine
orbit of its order-$q$ group of transvections. Its stabilizer is that group
times a diagonal group of odd order, and the total line count $q+1$ is odd.
Passing through the odd projective kernel does not change these 2-parts.
The identical conclusions hold at $Z$.

## U2. The two classes in the torus centralizer

No element of $M$ preserving $L$ setwise exchanges $X,Z$. Such an element
permutes their two-element set by the fixed point calculation in U1.
If one exchanges them, its 2-part (a suitable odd power of it) still exchanges
them. A 2-element on the odd-sized set $L$ has a fixed point $W$. In the
chart of $P_W$ its action on the projective line $L$ is affine on
$L\setminus\{W\}$. A nontrivial affine permutation in one variable of
2-power order in characteristic two is a nonzero translation, so $W$ is its
only fixed point on $L$. Since $E$ commutes with it, $E$ fixes $W$, contrary
to the exchange and U1.

The members of $D$ in $V$ are exactly $X^\#\cup Z^\#$, since a product
with both coordinates nontrivial has difference of rank two in the
$P_X$ chart. Thus $N_M(V)$ permutes these two points and preserves $L$
by the intrinsic line rule of P3. By the preceding paragraph it lies in
$P_X$. As $V$ is Sylow in $M\cap P_X$, the normalizer condition gives
$V\in\operatorname{Syl}_2(M)$.

No $X^\#$-member is $M$-conjugate to a $Z^\#$-member. For if a conjugator
sent one to the other, the two resulting Sylow subgroups through the target
would both lie in its centralizer by abelianness of $V$. Conjugating them
together there would give a conjugator in $N_M(V)$, which fixes both
points. In particular the two $M$-invariant sets
$$
           D_X=\bigcup_{g\in M}gX^\#g^{-1},\qquad
           D_Z=\bigcup_{g\in M}gZ^\#g^{-1}
$$
are disjoint. There is no need to assume transitivity within either set.

## U3. Involution centralizers and the even product

For $u\in V^\#$ mixed, so $u=xz$ with $x\in X^\#$ and $z\in Z^\#$,
the points represented by $D\cap C_G(u)$ are exactly $L$. First $L$
is represented, since the directions on that line are mutually
perpendicular. In the chart at **any** $W\in L$, the two factors of $u$
are transvections with distinct axes spanning that line. A transvection
commuting with $u$ has its axis fixed by $u$, hence perpendicular to both
axes, by the two independent vector coefficients in $u-1$. The singular
points in this perpendicular space are just $L$, as the quotient by its
radical is anisotropic of dimension one. This proves that a neighbor in
the class graph of an element represented on $L$, if it centralizes $u$,
is again represented on $L$. Now $D\cap C_G(u)$ is connected by
[T28, N1](../T28/Normalizer.md), so the assertion follows. In particular
$C_M(u)$ stabilizes $L$ and thus fixes both $X,Z$ by U2. For an unmixed
$u$ its centralizer lies in the corresponding point stabilizer already by
P2. Thus for every $u\in V^\#$,
$$
              C_M(u)\le M\cap P_X\quad\text{or}\quad C_M(u)\le M\cap P_Z .
$$

Inside either displayed overgroup a member of $D_X$ commutes with every
member of $D_Z$. Indeed in $M\cap P_X$ the first lies in $X$ by Sylow
conjugacy there, the description of $D\cap V$, and disjointness. The
second is conjugate there into $Z$, which centralizes $X$. The argument
in $M\cap P_Z$ interchanges the roles. For arbitrary $a\in D_X,b\in D_Z$,
their product has even order. If its order were odd the two involutions
would be conjugate by a power of their product, since conjugation by a
reflection inverts that product and doubling is invertible modulo odd order.
The involution in $\langle ab\rangle$ centralizes both. Conjugate it into
$V$ by an element of $M$. The preceding centralizer argument now gives
$[a,b]=1$ in every case.

In $M\cap P_Z$, the unitary two-space of the first pair allows an exchange
of $X,Y$, so $Y^\#\subseteq D_X$. In $M\cap P_X$, the other unitary
two-space moves $Z$ to a different singular axis $Z'$. Its nonidentity
transvections belong to $D_Z$. Therefore $Z'$ commutes with $X$ and $Y$,
as required. $\square$

This proof includes $q=2$ and does not restrict the selected prime of B7.
It uses the whole norm-one torus, of size at most $(q+1)^2$, only inside
proper point charts. Centralizers in $M$ are taken on the actual table.
Every conjugacy choice, normalizer and order bound is covered by P9 of
[Polar.md](Polar.md). No simple-group identification of a section of $M$
is used.
