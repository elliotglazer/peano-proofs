# The remaining even classical modules at three

We treat exactly (1)–(4) of [ClassicalThree](ClassicalThree.md) under [Three](Three.md). In all these cases $T\le F$, $V\ne1$ normalizes $V_1=V\cap F$ and $T$ normalizes $V$. Hence $[V,T]\le V_1$. The normalizer $N_W(V)$ admits no perfect subgroup of order divisible by three.

## 1. A radical condition and fixed spaces

We have
$$
             O_2(N_W(V))=V,\qquad O_2(N_F(V_1))=V_1 .                 \tag{1}
$$
For the first, the image in $B_0$ has no normal 2-subgroup by $O_{3'}(B_0)=1$ in [Constrained §1](Constrained.md), and the kernel has odd order modulo $V$. For the second put $D=O_2(N_F(V_1))$. This is normalized by $N_W(V)$, so $DV$ is a 2-group normalized by $N_W(V)$. If $DV>V$, normalizer growth gives $N_{DV}(V)>V$, a normal 2-subgroup of $N_W(V)$, impossible. Hence $D\le V\cap F$ and equality follows.

The scalar centers in these natural matrix realizations are trivial. If $V_1\ne1$, its common fixed space $C$ is nonzero by the fixed vector count and proper by faithfulness. It is $T$-invariant. The same fixed vector count applies to the induced action on any nonzero invariant quotient.

In the linear cases below the action of $T$ on the natural module is the sum of a single irreducible nontrivial block and at most a one-dimensional block. Assume the large block has codimension one. The only possibilities for $C$ are the line or the large block, by complete reducibility and distinct constituents. Then $V_1$ acts trivially on the quotient by $C$. In the line case the fixed space of the quotient action is nonzero and $T$-invariant in an irreducible module, and in the hyperplane case the quotient has dimension one. Hence $V_1$ lies in the group $U$ of identity maps plus arbitrary maps from the quotient into $C$. This abelian group normalizes $V_1$, and it is normal in the stabilizer of $C$, which contains $N_F(V_1)$. By (1) we obtain $V_1=U$. An inverse-transpose operation, even combined with field and linear changes, sends the fixed dimension of this group from 1 to $n-1$ or conversely, by the block formula. It therefore cannot normalize $V_1$.

## 2. Dimension four

In the three groups in (1) of ClassicalThree, the extraspecial $J\le T$ acts on the natural space in characteristic two. The action is faithful so a nonabelian irreducible constituent is necessary. Its dimension is three, leaving one other dimension. Indeed over a splitting field the nonabelian constituent has at least three weight spaces of equal dimension permuted transitively by a 3-group, by [Commutator §1](Commutator.md). Their number is a power of three. The decomposition also holds over the coefficient field. For example the unique large isotypic component is invariant under its Frobenius, as is the remaining line. A Frobenius-stable subspace is defined over the coefficient field by uniqueness of its reduced echelon matrix.

In unitary type $V_1\ne1$ is impossible. The only possible common fixed spaces are the line and the three-space just obtained. They are nondegenerate, since the perpendicular to either is an invariant space of complementary dimension, necessarily the other one. But then $V_1$ acts on the orthogonal complement of $C$, fixing an additional nonzero vector, a contradiction. Thus $V_1=1$. In $\operatorname{PSU}_4(8)$ this forces $T$ Sylow by [Three](Three.md), already contradicted in ClassicalThree §3.

In $\operatorname{PSL}_4(4)$ suppose $V_1\ne1$. Here $T$ is the full three-coordinate diagonal group of determinant-one threes, with its cycle, as in ClassicalThree. The three permuted coordinates give a single irreducible block since the diagonal weights are distinct. Apply §1, getting $V_1=U$ and excluding the inverse-transpose label in $V$. A nontrivial field label in $V$ is impossible as well. On the three-dimensional section, either $C$ or the quotient by it, the diagonal with a common primitive cube root on the first three coordinates and one on the fourth acts as a nontrivial scalar. Every nontrivial field operation inverts it, whereas $[V,T]\le V_1$ acts trivially on that section. Hence $V=V_1$. Its normalizer contains $\operatorname{SL}_3(4)$ on the three-space, perfect by the elementary commutators and of order divisible by three, impossible.

We are left with $\operatorname{PSL}_4(4),\operatorname{PSU}_4(2)$ and $V_1=1$. Thus $V$ centralizes $T$. In both cases the coefficient field has order four. The projective diagonal and similitude ambiguities in the linear or unitary group vanish since $\gcd(4,3)=1$. An automorphism centralizing the diagonal threes has monomial linear part since the four common weight lines are distinct. The induced action in exponent coordinates is the permutation of those four letters times a common sign. The field involution and inverse transpose each give sign minus, the latter only needed in linear type. To induce identity on the sum-zero tuples over $\mathbf F_3$ the permutation must preserve every pair by testing differences of two unit vectors. It is therefore identity and the common sign is plus.

In unitary type all that remains is a diagonal group of odd order, impossible. In linear type the possible additional operation is the product of inverse transpose and field involution, call it $\tau$. It centralizes the diagonal group over $\mathbf F_4$. Thus the only possible nonidentity 2-element in this centralizer is $\tau$ itself. But its centralizer in $F$ contains a perfect group of order divisible by three, namely an $A_5$ preserving the identity Hermitian form. To see this take the sum-zero subspace of $\mathbf F_4^5$ for the standard Hermitian form. It is nondegenerate since five is odd. The alternating letter permutations preserve the form and have determinant one by perfection. Their action is faithful by the pair differences. Choosing an orthonormal basis exhibits the desired group. This excludes dimension four.

## 3. The linear binary and symplectic cases

Use the three binary planes with their independent rotations and cyclic permutation. Their sum $D$ is irreducible for $T$, since the rotation group acts by distinct simple modules on those planes and the cycle is transitive. In $\operatorname{Sp}_6(2)$ the entire module is $D$ and $W=F$, immediately impossible by the fixed space test. In $\operatorname{SL}_6(2)$ we have $V_1=1$ for the same reason. In $\operatorname{SL}_7(2)$ the remaining coordinate is a trivial line. If $V_1\ne1$, §1 gives $V_1=U$, and no inverse-transpose label in $V$. There are no field or diagonal labels, so $V=U$ and its normalizer contains $\operatorname{SL}_6(2)$ acting on $D$, impossible.

If $V_1=1$ in either linear case, $V$ has order two and centralizes $T$. Its generator is inverse transpose followed by a linear conjugation. It therefore has form
$$
                          g\mapsto H^{-1}g^{-\mathsf T}H
$$
for an invertible matrix $H$, symmetric because the automorphism squares to identity and a scalar over $\mathbf F_2$ must be one. More explicitly a matrix centralizing all elementary matrices is scalar by comparing entries. The corresponding nondegenerate symmetric bilinear form is preserved by $T$. Its restriction to $D$ is nondegenerate, since any spare line is orthogonal to $D$ by irreducibility. It is alternating there, since its diagonal function is an invariant linear functional over $\mathbf F_2$. In the three hyperbolic pairs of $D$ the maps on one half by $\operatorname{GL}_3(2)$ and on the other by the contragredient preserve this form, fixing any spare line. They give a perfect subgroup of order 168 in $C_F(V)$, again impossible.

## 4. The minus eight-space over two

Use the space $D\perp H$ where $D$ is the sum of three norm planes and $H$ is one hyperbolic pair, as in ClassicalThree (4). The same $T$ is irreducible on $D$ and fixes $H$ pointwise. The centralizer of $T$ in the full isometry group acts on $D$ by the same order-dividing-three rotation on all three planes. Indeed each individual rotation group separates its plane by taking the moved space, its centralizer on that binary plane is cyclic of order three, and the cyclic permutation identifies the three actions. The centralizer preserves $H$ as well.

If $V_1=1$ or acts trivially on $D$, it centralizes $T$. In fact in the latter case it preserves $H$ and acts there with order at most two, and $[V,T]\le V_1$ is fixed pointwise by $T$. Iteration of each odd-order element shows $[V,T]=1$. Consequently $V$ is identity on $D$ by the centralizer calculation. Its normalizer then contains a perfect $A_5$ on $D$. For an explicit model use the even-weight binary subspace on five coordinates with quadratic form
$$
                  Q(x)=\sum_{i<j}x_ix_j .
$$
The polar form there is the dot product, nondegenerate. The five nonzero singular vectors have weight four, with no two different ones perpendicular. Hence on splitting off one hyperbolic pair the complement is a norm plane. Adding one more hyperbolic pair therefore gives $D$, since two norm planes are split. The faithful alternating letter action preserving $Q$ belongs to the derived isometry group by perfection. This gives the contradiction in these cases.

Otherwise the common fixed space $C$ of $V_1$ is inside $H$, by the inequivalent simple constituents and irreducibility on $D$. It cannot be all of $H$, since the perpendicular $D$ would then supply an additional fixed vector. It is a singular line. Indeed the number of nonzero singular vectors in the eight-space is $7\cdot17$ by ClassicalThree §4, so the 2-group fixes one. Write the nonzero vector on this line as $e$ and take its partner $f$ in $H$.

In the stabilizer of $e$, the kernel on $e^\perp/\langle e\rangle$ is
$$
 U=\{t_e(z):z\in D\},\qquad
       t_e(z)x=x+B(e,x)z-B(z,x)e-Q(z)B(e,x)e
$$
with $B$ the polar form on the eight-space. This is the additive group of [OrthogonalGeometry §1](../../HighRank/balance/OrthogonalGeometry.md), inside $F$. To verify the kernel, the image of $f$ must be $f+z+Q(z)e$ and the action on $D$ into the $e$-coordinate is forced by the pairing with that image. On the indicated quotient $T$ is irreducible, so $V_1$ acts trivially there by the nonzero fixed vector count. Thus $V_1\le U$. The abelian $U$ normalizes $V_1$ and is normal in $N_F(V_1)$ since the latter stabilizes $C$. Equation (1) forces $V_1=U$.

Finally $V$ normalizes $V_1$, hence stabilizes $e$. Its induced 2-group on $e^\perp/\langle e\rangle$ centralizes $T$ since $[V,T]\le V_1$. That centralizer has odd order on $D$ by the calculation above. Therefore $V=U$ and its normalizer contains the same $A_5$ on $D$, impossible.

## 5. Conclusion

The arguments use matrices in dimensions at most eight, invariant subspace counts, and the displayed Sylow actions on the actual finite modules. If splitting a 3-group representation, the field bound in [Classical §6](Classical.md) suffices. All other bounds are on the supplied finite carriers and their subgroups, so the constructions are available in $I\Sigma_1$.

Combining [Three](Three.md), [EvenThree](EvenThree.md), [ClassicalThree](ClassicalThree.md), [DimensionThree](DimensionThree.md), this note and [Sporadic](Sporadic.md) excludes every v2 index for $F$ under the maximizing constrained triple escape at $p=3$. The other selected primes were handled in [SmallExceptional §5](SmallExceptional.md). Hence under the local assumption on $A_G(P)$, if a 2-local containing one of the relevant triples escapes $M$, the maximizing choice in [Constrained](Constrained.md) has $X/O_{p'}(X)$ **nonconstrained**.
