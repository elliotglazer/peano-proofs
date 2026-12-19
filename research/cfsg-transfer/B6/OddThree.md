# Odd prime fields in dimension three

We exclude the two odd-field cases left in [Classical.md](Classical.md), using the same notation as [OddLinear.md](OddLinear.md). This treats the corresponding [prime linear and unitary interfaces](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/Constrained/Setup/FamilyOddClassical.lean).

**Theorem.** No primitive socle factor is $\mathrm{PSL}_3(p)$ or $\mathrm{PSU}_3(p)$ for any odd prime $p$.

The Sylow groups at $p$ in both groups are noncyclic, as seen in the displayed unipotent subgroups below. Thus by [Socle.md](Socle.md) there is only one factor, denoted $N$. Let $L=D^{(\infty)}$, $R=Z(L)$ and $W=S/P$. The kernel on $X$ lies in $R$. In each case the inner Sylow group at 2 has elementary rank at most two. Indeed the determinant-one group has center of odd order dividing three, so an elementary group lifts isomorphically by taking a Sylow subgroup over it. Its commuting involutions are simultaneously diagonalizable with determinant one. Every nonidentity involution has a two-dimensional $-1$-space and a complementary fixed line. The involutions form one inner conjugacy class by the basis description, using orthonormal bases for the unitary group and adjusting the determinant on one axis. We will show that $W/(W\cap N)$ has order at most two and any nontrivial elementary $E\le W$ violates (41), or that (42) already fails.

## 1. The linear group

The automorphism description in [EvenThree.md](EvenThree.md), §2 applies also here with a small change. One first recovers the transvections intrinsically as the nonidentity elements of the centers of the Sylow $p$-subgroups. This follows by the unitriangular form and conjugation of a rank-one displacement to a matrix unit. Consider the maximal subgroups in which every nonidentity member is a transvection and all members commute. Projective transvections have unique unipotent lifts. Commuting lifts with different directions have their crossed products zero, and if their hyperplanes are different as well the product has displacement of rank two. Thus these maximal subgroups are precisely the two families of projective points and hyperplanes. Recovering incidence and using the coordinate proof of the projective semilinear description gives $\operatorname{Aut}(N)$ induced by projective linear transformations and the inverse transpose. The diagonal outer quotient has odd order dividing three. Hence $r(E)\le3$.

Fix the involution $t$ acting by $-1,-1,1$ in a basis. It inverts the last-column elementary unipotent plane $U$ and centralizes the upper-left $\mathrm{SL}_2(p)$, transitive on nonzero vectors and nonzero linear functionals of $U$. These statements can be used in the perfect central extension $L$. In fact the preimage of $U$ there is abelian. Its commutator pairing is alternating on $U$ with values in $R$. Conjugation by the determinant-one matrix $\operatorname{diag}(-1,1,-1)$ reverses the sign on just one of the two coordinates of $U$, hence the pairing is zero since the values have odd order. In this abelian preimage the displacement by the involutory lift of $t$ maps isomorphically onto $U$. It maps onto $U$ by inversion, and is inverted by that lift, whereas the kernel is central of odd order. Write $U_*$ for this displacement subgroup. Lifts of the indicated $\mathrm{SL}_2(p)$ centralize the lift of $t$ by uniqueness and normalize $U_*$.

The action on $X$ is faithful on $U_*$. Over a field containing the $p$-th roots of unity every nontrivial linear character of $U_*$ therefore occurs, by transitivity. The lift of $t$ interchanges inverse character spaces, giving
$$
                         d_X(t)\ge (p^2-1)/2\ge4.            \tag{45}
$$
Here and below we write $d_X(t)$ for the displacement of the involutory lift, including when $t$ is given initially in the quotient. This excludes every elementary image meeting $N$ nontrivially.

An outside involution is induced by inverse transpose followed by conjugation by a nonsingular symmetric matrix, since squaring the map gives a scalar relation between that matrix and its transpose, and an invertible alternating matrix is impossible in odd dimension. After change of basis and rescaling the form we may take ordinary inverse transpose. Indeed a symmetric form over $\mathbb F_p$ diagonalizes, each entry reduces up to squares to 1 or one fixed nonsquare, and a pair of nonsquares can be replaced by a pair of ones using the two-square formula. A global scalar handles the remaining parity in odd dimension.

For this outside involution $e$ choose $a,b$ with $a^2+b^2=-1$ and put
$$
                   g=\operatorname{diag}
                  \left(\begin{pmatrix}a&b\\-b&a\end{pmatrix},-1\right).
$$
Then $g$ has determinant one and $g^{-1}g^e=t$. A lift of $g$ to $L$ gives a product of $e$ and its conjugate projecting to $t$. Raising this product to an odd power gives the involutory lift of $t$, as its square belongs to the central odd kernel. Thus $2d_X(e)\ge d_X(t)\ge4$, since a power cannot increase displacement rank. This excludes even the remaining rank-one image.

## 2. The unitary automorphisms

Take $k=\mathbb F_{p^2}$ with $\bar x=x^p$ and the antidiagonal Hermitian form. In the lower unitriangular group $U$ the entries in positions $21,32,31$ are $x,-\bar x,z$ with $z+\bar z=-x\bar x$. Write $Z$ for the center, the additive trace-zero line at $x=0$. The commutator on first parameters is $\bar y x-\bar x y$ up to an overall sign, attaining every central parameter. The group is of exponent $p$ by the matrix power and has order $p^3$. It acts regularly on the $p^3$ isotropic lines away from $\langle e_3\rangle$. The two-point stabilizer is diagonal, represented by $h_c=\operatorname{diag}(c,\bar c/c,\bar c^{-1})$ for $c\in k^\times$.

The special unitary group is perfect. The argument with diagonal scalings in Classical.md, §3 gives all of $U$ and its opposite in the derived group, and they generate. For detail take any trace-zero $b\ne0$. On the first and last coordinates the two opposite central groups give the interchange matrix with off-diagonal entries $b,-1/b$ by the ordinary product of three elementary shears, while fixing the middle coordinate. Denote it by $s$. In $s u(x,z)s e_3$ the first coordinate is $b^2z$, taking every nonzero value by norm surjectivity. As in EvenThree.md, §1, left multiplication by a suitable member of $U$ and then $s$ gives any desired nonzero multiple of $e_3$. This gives the full point stabilizer since the kernel of the scalar on the fixed line is $U$, and the group acts transitively. The center is the scalar group by the two diagonal scalings on $U$.

The argument of EvenThree.md, §4 now gives the full automorphism action, with the following details for odd characteristic. The Sylow $p$-subgroups correspond to isotropic lines and the action is faithful on these lines in $N$. An automorphism can be adjusted to preserve the two opposite groups and their diagonal stabilizer. The diagonal action on $U/Z=k$ is the multiplicative group of scalars $c^{p-2}$, faithful modulo the scalar center and of order $(p^2-1)/\gcd(3,p+1)>p-1$. It therefore generates the full $\mathbb F_p$-algebra of field multiplications. A linear map normalizing it is semilinear. Diagonal similitudes $\operatorname{diag}(1,c,c\bar c)$ and Frobenius account for this action. After removing it, the automorphism fixes the diagonal subgroup and, by commutators, $Z$. Its remaining action on $U$ is an additive change $z\mapsto z+f(x)$ with diagonal-equivariant $f:k\to Z$, zero by the irreducible scalar action and the smaller target dimension. Thus it fixes the entire point set. The similitudes modulo $N$ give an odd diagonal quotient of order dividing three, by rescaling to an isometry and taking determinant modulo cubes of norm-one scalars. This proves $r(E)\le3$.

## 3. The unitary group at three

Use an orthonormal basis. The monomial group in the special unitary group has order $4^2\cdot6=96$ and the whole group has order $3^3(3^3+1)(3^2-1)=6048$ by the point action. The scalar center is trivial. A Sylow 2-subgroup in the monomial group can be chosen with just the permutations of the first two coordinates and the full diagonal subgroup, giving order 32. It is normalized by the field involution, so adjoining it gives a Sylow group of the full automorphism group. By conjugacy we can put $W$ in that group.

Two $W$-stable proper subgroups of $N$ containing its inner Sylow group are the full monomial group and the stabilizer of the third coordinate line. Together they generate $N$. Indeed they give all two-coordinate unitary transformations with determinant adjusted on the spare coordinate. On a nonisotropic vector with three nonzero coordinates, some two coordinate norms have nonzero sum since the characteristic is odd. A two-coordinate transformation then eliminates one, by transitivity on vectors of a given nonzero norm from orthonormal bases. With two nonzero coordinates their norm sum is already nonzero, so the same step produces a coordinate line. This proves transitivity on nonisotropic lines, and the generated group contains a full point stabilizer for this action. The two proper subgroups therefore contradict (42) of OddLinear.md.

## 4. The unitary rank bound for $p\ge5$

In the perfect central extension $L$ of $N$ the $p$-part of $R$ vanishes. Take a Sylow subgroup $P_*$ over $U$. Its central kernel $K$ lies in $P_*'$ by transfer as in OddLinear.md, §6. The involution $t=\operatorname{diag}(-1,1,-1)$ acts trivially on $Z$ and by $-1$ on $U/Z$. The commutator between the preimage of $Z$ and $P_*$ takes central values in $K$. It therefore factors through a biadditive pairing $Z\times U/Z\to K$, since the preimage of the cyclic center is abelian. The pairing is inverted and fixed by the lift of $t$, so vanishes. Now $P_*$ has class at most two, and $P_*'$ is generated by the commutator of lifts of a basis of the plane $U/Z$, of order dividing $p$. Since it maps onto $Z$, it misses $K$. This proves the assertion. We can thus identify $U$ with its unique Sylow lift over the central kernel, and all the indicated normalizer actions lift.

Every nontrivial eigencharacter of $Z$ occurs on $X$ over a splitting field, since the lifted diagonal group acts transitively on them by its norm scalars and $Z$ acts faithfully. Each of these character spaces is preserved by $U,t$. Fix $x\ne0$ and take $u$ with this first parameter and $z=-x\bar x/2$. Then $t$ inverts $u$. On each such character space all $p$ possible eigenvalues of $u$ occur. Indeed conjugating by elements of $U$ multiplies them by the character values of all of $Z$ by the commutator formula. Thus $t$ interchanges at least $(p-1)/2$ pairs of eigenspaces on each of $p-1$ spaces, proving
$$
                         d_X(t)\ge(p-1)^2/2>3.
$$
This excludes any elementary image meeting $N$ nontrivially.

For an outside involution $e$, work in an orthonormal basis. Its action is represented by $A\tau$ with $A$ unitary and $\tau$ entrywise conjugation. Its square is scalar. That scalar lies in $\mathbb F_p$ by commuting with $A\tau$, has norm one, and has cube one by the determinant of $A\bar A$. Hence it is one. As in OddLinear.md, §3 there is a basis of fixed vectors for this semilinear involution. On those vectors the Hermitian form restricts to a nonsingular symmetric form over $\mathbb F_p$. By the two-square argument in §1 we can arrange that its matrix is scalar, so the action becomes ordinary conjugation in these coordinates.

Choose a nonzero trace-zero $\lambda\in k$, set $c=\lambda\bar\lambda$ and take $a^2+b^2=c^{-1}$ over $\mathbb F_p$. The block matrix
$$
                  g=\operatorname{diag}
              \left(\lambda\begin{pmatrix}a&b\\-b&a\end{pmatrix},-1\right)
$$
is unitary and has determinant one since $\lambda^2=-c$. Then $g^{-1}g^e$ is $t$ in these coordinates. The rank argument by odd powers in §1 excludes the outside rank-one image as well. This completes the theorem.

The finite field, lifting, trace pairing, order and transfer arguments here are bounded by the orders of the matrix groups and their given central extensions. For the character spaces one may adjoin $p$-th roots of unity in a binary field of degree at most $p-1$ by Fermat's theorem.
