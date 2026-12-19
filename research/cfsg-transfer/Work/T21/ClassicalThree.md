# Classical indices opposite a constrained escape at three

We finish the cases in [Three](Three.md) for the first six Lie indices. Use the matrix identifications of [Nine §2](Nine.md), the [v2 rank and omission table](../../../../releases/cfsg-v2.0.0/cfsg.tex#L4145-L4156), and the point-recovery proofs listed in [Classical §2](Classical.md). The notation is $n$ for natural dimension, $q$ for field parameter, and $\epsilon=1$ in linear type or $-1$ in unitary type. The dimension argument of Classical §1 works here with the actual rank bound $r_3(F)\le3$. Thus
$$
      n\le7\ \text{in linear or unitary type},\qquad
      n\le6\ \text{in symplectic type},\qquad
      n=7,8\ \text{in the remaining orthogonal cases}.
$$
We give the reductions and then the final matrix tests in [ShortModules](ShortModules.md).

## 1. Characteristic three

The rectangular elementary groups in [Classical §4](Classical.md) exclude linear and unitary dimension at least four, symplectic dimension six and both remaining orthogonal dimensions. The symmetric rectangle in symplectic dimension four has rank $3f$ at $q=3^f$, so forces $q=3$. This is precisely the omitted $B_2$ index at three. The rank-two unipotent parameters in dimension three there have rank $2f$ and again $q=3$. Thus even the automorphism group has 3-part just 27 by the order in Nine §2 and the field and determinant labels. This cannot contain $T$.

Linear dimension two requires $f\le3$ by the additive rank and hence $q=27$ by the omissions. Here $T$ is Sylow of order 81 in the full automorphism group, with $T\cap F$ a full group of upper translations $U$ of order 27 after conjugation. The 2-part of $|F|=q(q^2-1)/2$ is four. Thus $T'$ centralizes $V_1$ since the automorphism group of any group of order at most four has abelian Sylow 3-subgroups. In particular $V_1$ centralizes the nonidentity line $Z\le U$. But the projective determinant-one centralizer of a nonidentity unipotent is $U$. Indeed scalar displacement must be trivial by the unipotent eigenvalues and a commuting matrix has equal diagonal entries and zero lower left entry. Hence $V_1=1$. Now $V$ centralizes $U$ by the commutator intersection. In the projective semilinear group its centralizer is again $U$, since preserving the common fixed line forces triangular form and conjugation on the translation parameter is $t\mapsto c t^{3^i}$. Fixing all parameters forces $c=1$ and the field label trivial. This contradicts $V\ne1$.

## 2. Reductions outside characteristic three

In linear dimension two $r_3(W)\le2$ by the cyclic inner Sylow and cyclic field projection, the diagonal index dividing two. Linear and unitary dimension three are settled by [DimensionThree](DimensionThree.md). Consider the larger dimensions.

First $q$ must be even. In odd characteristic $r\ge5$ the [central lift test](Three.md) applies to three independent additive parameters in the following elementary groups. It is enough that suitable determinant-one or elementary torus elements scale their parameters by a value different from one, since every parameter then occurs as a difference.

* Use the upper two-by-two rectangle in linear type and the skew-Hermitian rectangle on two hyperbolic pairs in unitary type. On both take the diagonal scaling the two first directions by $t$ and the last two by $t^{-1}$, with $t\in\mathbf F_q^\times$ a generator. It scales the whole rectangle by $t^2\ne1$.
* In the symplectic case use the symmetric two-by-two rectangle and the same scaling.
* In the orthogonal case use $R_e$ of [OrthogonalGeometry §1](../../HighRank/balance/OrthogonalGeometry.md), with parameter in the full perpendicular complement of the pair on $e$. A square scaling $c\ne1$ of $e$, with reciprocal scaling of its partner, is in the elementary group by [B5 Orthogonal §1](../../B5/Orthogonal.md). It multiplies this additive parameter by $c$.

All these rectangles have rank at least three even over the prime field and remain independent projectively. Thus the odd characteristics are excluded.

We will repeatedly use the following two observations in the even-field cases.

1. A torus of three independent commuting prime-order rotations at an odd $r\ge5$, each individually inverted in $F$, violates the same lift test. On determinant-one diagonal tori use differences of pairs of exponents, inverted by the pair transposition. These span the determinant-one group of $r$-torsion, surviving modulo the scalar line with a loss of at most one dimension. The unitary coordinates here are orthonormal and a permutation has determinant one in characteristic two.
2. If a Sylow 3-subgroup of $F$ is abelian of rank at most two and the 3-subgroups of the outer group are cyclic, the index cannot occur. Indeed $T\cap F$ is abelian and contains $A=T'$, hence lies in $C_T(A)$. The order-three element outside that centralizer maps outside the maximal subgroup of the cyclic quotient and thus generates it. As in [SmallExceptional §3](SmallExceptional.md) this puts the triple $E$ in $F$.

## 3. Linear and unitary dimensions four to seven

Suppose first $3\mid q-\epsilon$. The determinant-one diagonal threes have projective rank $n-1-[3\mid n]$, leaving only $n=4$. Any prime $r\ge5$ in $q-\epsilon$ gives rank three here with the inversion test in §2. Hence $q-\epsilon$ is a power of three. With $q=2^f$ the possibilities are
$$
                \operatorname{PSL}_4(4),\quad
                \operatorname{PSU}_4(2),\quad
                \operatorname{PSU}_4(8).                              \tag{1}
$$
Indeed $2^f-1=3^a$ requires $f$ even and the odd factors $2^{f/2}\pm1$ are coprime, forcing the smaller to be one. If $2^f+1=3^a$, then $f$ is odd. For $f>1$ reduction modulo eight forces $a$ even, and $3^{a/2}\pm1$ must be two powers of two differing by two, necessarily two and four.

In the last case of (1), $T\le F$ since otherwise the field quotient would put the order-three coefficient automorphism in $W$, with no diagonal ambiguity since $\gcd(4,q+1)=1$. It centralizes the elementary diagonal triple on cube roots already defined over $\mathbf F_4$, giving rank four. In both other cases the outer quotient has order prime to three. The full Sylow 3-subgroup in (1) is the diagonal group $B$ on the $3^a$-th roots of determinant one, extended by the three-cycle $s$ on the first three coordinates. This follows from the order products of [Classical §5](Classical.md), here with four valuations $a,a,a+1,a$ and one determinant factor removed. In the first two groups $T$ equals this Sylow subgroup up to conjugation, by its order. In the last case, $a=2$, $T$ cannot be Sylow since $[B,s]$ has order $3^{2a}$ on the three free coordinates and $|T'|=9$.

Now suppose $3\nmid q-\epsilon$, so $3\mid q+\epsilon$. In dimensions four and five the Sylow 3-subgroup is abelian of rank two. Two independent determinant-one plane groups give the two cyclic factors of order $(q+\epsilon)_3$ by [Nine §2](Nine.md), accounting for the valuations at indices two and four in the order products. No other factors occur, and the diagonal outer degree is prime to three. The field projection thus gives observation 2 of §2.

In dimensions six and seven every prime $r\mid q-\epsilon$ is at least five and gives projective elementary rank at least four by observation 1. Thus $q-\epsilon=1$ and we are left with
$$
                      \operatorname{SL}_6(2),\quad
                      \operatorname{SL}_7(2).                        \tag{2}
$$
In both $T$ is Sylow of order 81, since the nonzero order-product valuations are $1,1,2$ at indices $2,4,6$ and the outer group has order dividing two. Use the three independent rotations on three binary planes and their cyclic permutation.

## 4. Symplectic and orthogonal dimensions

For even-field symplectic dimension four the Sylow 3-subgroup is the direct product of the Sylow groups on two symplectic planes. Its order is $(q^2-1)_3^2$ by the basis count of [Symplectic §1](../../HighRank/balance/Symplectic.md). Each factor is cyclic. The 3-subgroups in the outer group are cyclic by the field projection, since the possible exchange of root lengths costs at most two. This is observation 2 in §2. For dimension six one may take three independent rotations for a prime $r\ge5$ dividing either $q-1$ or $q+1$, each inverted on its own plane. Use the hyperbolic diagonal or the norm-one multiplication on the quadratic field, inverted by the pair exchange or field conjugation, which have determinant one in characteristic two. Thus both $q\pm1$ have no prime factors other than three, forcing $q=2$ by coprimality. The remaining symplectic group is
$$
                            \operatorname{Sp}_6(2).                     \tag{3}
$$
Its outer group is trivial by the same point-recovery calculation and $T$ is Sylow of order 81 by the symplectic basis count. The three plane rotations and their cyclic permutation again realize it.

For the orthogonal groups only dimension eight remains, since the odd-dimensional even-field index was put into symplectic form in [Nine §2](Nine.md). The split space gives elementary 3-rank four using four hyperbolic planes if $3\mid q-1$, or four norm planes if $3\mid q+1$. In the nonsplit case we may take either three hyperbolic and one norm plane, or three norm and one hyperbolic plane. Indeed two norm planes are a split four-space by their totally singular diagonal. Rotations of odd prime order on the three planes of the same type lie in the derived isometry group by inversion. They are individually inverted there too, since the inverters on two isometric planes may be chosen conjugate involutions and their product belongs to the derived group. The scalar center is trivial at even $q$. Hence observation 1 of §2 again forces $q=2$. We have just
$$
                           \Omega_8^-(2).                             \tag{4}
$$

Here $W$ lies in the full isometry group, by [OrthogonalGeometry](../../HighRank/balance/OrthogonalGeometry.md). For detail on the order, count nonzero singular vectors in the nonsplit space on $m$ hyperbolic pairs and a binary norm plane. There are $(2^m-1)(2^{m+1}+1)$ of them. Indeed for zero first coordinate vector in the two $m$-blocks the norm coordinate must vanish, giving $2^m-1$. For nonzero first coordinate vector the second has $2^{m-1}$ choices for each of the four norm coordinates. Each nonzero singular vector has $2^{2m}$ singular partners of pairing one, by fixing one such partner and adding any perpendicular-complement vector with the coefficient along the first vector then forced. Splitting off the pair and repeating down to the norm plane with six isometries counts the group, by extension of hyperbolic frames. For $m=3$ the 3-valuation is $0+3+0+1=4$, using $7\cdot17$, $3\cdot9$, $1\cdot5$ and six respectively. Thus $T$ is Sylow and can be taken as the three rotations on the three norm planes and their cyclic permutation. The rotations are derived as above, and the cycle is a commutator of plane permutations.

## 5. Scope

The linked notes [DimensionThree](DimensionThree.md) and [ShortModules](ShortModules.md) complete the reductions. The only tests of the other odd primes use [Three §1](Three.md) in a central lift inside the proper 2-local quotient. Orders and field parameters come from the actual indexed witness. The small degree bounds and finite basis counts above involve only tests bounded by powers of that order and the indicated fields. Together with the given matrix, lift and point-recovery arguments this is uniform in $I\Sigma_1$.
