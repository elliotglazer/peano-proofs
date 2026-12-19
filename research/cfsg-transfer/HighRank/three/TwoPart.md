# The Sylow 2-subgroup of the odd-prime quotient is not of order two

**Theorem.** Let $G$ be finite nonabelian simple of characteristic two type with $K_C(G)$ and $r_2(G)\ge3$. Suppose $e(G)=3$ and three is the only odd prime of elementary rank three in a 2-local. Let $H$ be a strongly 3-embedded maximal 2-local containing a Sylow 3-subgroup of $G$, and assume that every 2-local meeting $H$ in 3-rank at least two lies in $H$. Then
$$
                              |H/O_{3'}(H)|_2\ge4 .                  \tag{1}
$$
There is no assumption of abelianness of a Sylow 3-subgroup.

Write $D=H/O_{3'}(H)$. The odd case is excluded by [OddQuotient](OddQuotient.md). Suppose $|D|_2=2$. It suffices by [Generating](Generating.md) to produce an involution $t\in D$ and a $t$-invariant subgroup $P$ of 3-rank three and 3-power order with $[P,t]=P$, such that either $P$ is abelian or $C_P(t)$ contains a nonreal three in $D$. The subgroup $P$ need not be Sylow.

## 1. The odd primes

By the regular permutation sign, $D$ has a normal odd-order subgroup of index two. In fact a fixed-point-free involution there in the regular action is a product of an odd number of transpositions. Thus $D$ is solvable by Odd Order. It has trivial $3'$-core and no quotient of order three by [Three, §1](Three.md). Its Fitting subgroup $R=O_3(D)$ is self-centralizing by [Volume I, Chapter 2](../../OddOrder/02-solvable.tex). The Sylow 3-subgroups of $D$ are isomorphic to those of $H$ and have 3-rank exactly three by strong embedding and the local hypotheses.

If the primes of $D$ are just two and three then $D=R\langle t\rangle$ and [Generating](Generating.md) applies directly with $P=R$. Otherwise choose an odd prime $r\ne3$ dividing $|D|$, and $\alpha\in D$ of order $r$. It acts nontrivially on $R$ by self-centralization. The proof of [Three, §2](Three.md) applies in full. Its use of parity concerns the prime $r$ alone. For a minimal $\alpha$-invariant subgroup $U\le R$ moved by $\alpha$, there are two possibilities.
* $r=13$, $U$ is elementary abelian of rank three with irreducible action.
* $r=5$, $U$ is extraspecial of order $3^5$ and exponent three with irreducible action on $U/Z(U)$.

In the first case [Three, §3](Three.md) up to the computation of the action kernel gives $R$ homocyclic abelian of rank three, $U=\Omega_1(R)$ and $D/R\le\operatorname{GL}_3(3)$. In the second, the normalizer argument of [Three, §4](Three.md) gives $R=U C$ with $C=Z(R)$ cyclic, and $U$ characteristic in $R$. In particular $U$ is normal in $D$ in either case.

For the second case the kernel on $U/Z(U)$ is still exactly $R$. Indeed an element in that kernel acts on $U$ by an inner automorphism, so fixes $Z(U)$ pointwise. This is the subgroup of order three of $C$. Thus the action of the kernel on the cyclic $C$ is by a 3-group, since the reduction from the units modulo $3^b$ to the units modulo three has 3-power kernel. As the common kernel on $U$ and $C$ lies in $R$, the entire action kernel is a normal 3-subgroup. Conversely $R$ centralizes $U/Z(U)$. Thus
$$
                               D/R\le\operatorname{GSp}_4(3),
$$
with the multiplier given by the action on $Z(U)$. This retains the possibility of multiplier $-1$.

In either case the odd part of the order of the indicated linear group has the form $3^j r$ by the basis or symplectic-basis counts in Three. Write $B$ for the normal odd-order subgroup of index two in $D/R$. The 3-core of $B$ is normal in $D/R$ and thus trivial. A minimal nontrivial normal subgroup of the solvable $B$ is therefore its Sylow $r$-subgroup of order $r$. It is characteristic in $B$ and normal in $D/R$. In particular an involution $t$ in $D$ normalizes the image of $\langle\alpha\rangle$ on the specified space.

## 2. The involution on the irreducible space

The centralizer of the irreducible prime-order matrix consists of the nonzero field multiplications. Indeed its polynomial algebra is the field of dimension the degree of its irreducible polynomial, which is the whole dimension, and the centralizer acts linearly on that one-dimensional vector space.

For $r=13$ the eigenvalues of $\alpha$ have exponents $1,3,9$ relative to one of them. Thus $t$ cannot invert its image. It centralizes it and must be the nonidentity involution of the field multiplications, namely $-1$. Take $P=U$.

For $r=5$, if $t$ centralizes the image then again its action is $-1$ on the four-space. Its multiplier is one. The whole group $D$ fixes $Z(U)$ since the normal odd-order subgroup and $t$ do. Taking $P=U$ now gives $[U,t]=U$ by the Frattini test since $\Phi(U)=Z(U)$. The central three in $U$ is fixed by $t$ and nonreal in $D$.

In the remaining case $r=5$ the involution interchanges the inverse eigenlines for $\alpha$ in two pairs. Since the order-five element has multiplier one, the alternating form pairs only inverse eigenlines and is nondegenerate on each pair. The matrix of $t$ on such a plane has determinant $-1$ since it interchanges the lines and squares to one. Thus the multiplier is $-1$. Both signs of $t$ have dimension two on $U/Z(U)$ by these pairs, and the negative eigenspace is totally isotropic since the form has multiplier $-1$. Its inverse image $P$ in $U$ is therefore abelian of order $27$, hence elementary abelian by exponent three. The involution inverts the centre and the quotient there, so it inverts $P$ by coprime splitting. This is the last application of Generating and proves (1).

## 3. Scope and tests

The proof uses only the odd-order subgroup of index two to force the normalized group of order five or thirteen. It does not claim that such a subgroup remains normal when the 2-part is larger. The two signs at five genuinely differ. On a pair of inverse eigenlines the interchange with off-diagonal entries $a,a^{-1}$ has determinant $-1$, whereas the matrix $-I$ has determinant one. Omitting the former case would miss the elementary subgroup used in the last paragraph.

The argument controls the strong-embedding alternative of [B7, §4](../../B7/B7.md) once the uniqueness containment is available. It has not established that containment or excluded the larger 2-parts. By [NoReal](NoReal.md) the residual quotient must also contain a real three. All minima, finite fields, kernels and reductions here are within the tables and modules of the linked proofs.
