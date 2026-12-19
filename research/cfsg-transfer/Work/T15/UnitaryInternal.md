# T15.U. Internal labels and generation failures in the unitary model

## 1. Scope and the unipotent centralizer

Use [Internal §1](Internal.md) with the simple type now $S=\operatorname{PSU}_n(q)$, $q=2^f$, $n\ge10$. Both parities are allowed. We prove the same reciprocal generation conclusion of ranks three and two in the presence of an internal label. We also determine the possible large crossing actions when there are no internal labels.

Let $x=1+N\in S$ be a nonidentity involution in its unique unipotent representative. Use [Roots §7](Roots.md), with coefficient field $l=\mathbf F_{q^2}$ over $k=\mathbf F_q$, image rank $j$, middle dimension $m=n-2j$, unipotent group $U$ and central top block $T_0$. By diagonalization of the nonsingular Hermitian block of $N$ we take that block to be $I_j$. The group $P=C_S(x)$ has radical $U$ in the sense of the kernel of its diagonal block action before projection, and diagonal blocks $(g,h,g)$ with $g,h$ unitary, $\det(g)^2\det(h)=1$, modulo scalars. Omit the middle block in dimension zero. In particular all involutions of rank $j$ are conjugate. The basis change used to match the blocks can be corrected to be special by such a centralizer in the full unitary group, whose determinants fill the norm-one group since squaring is bijective on it. We have
$$
     C_{\operatorname{Aut}(S)}(U)=T_0,\qquad
     O(P)=1,\qquad
     C_{\operatorname{Aut}(S)}(P)=\{1+cN:c\in k\}.             \tag{54}
$$
For $m>0$, centralization of $T_0$ preserves the flag by its common image and kernel. On $U/T_0$ the arbitrary adjacent matrices $A$ in Roots §7 force identical scalar diagonal blocks and no field change, by the matrix units and their multiples. Indeed the diagonal action here is $A\mapsto hA(g')^{-1}$ with $g'$ the last block of the semilinear representative after its field change. Its scalar must have norm one by the nonzero middle space. Thus the centralizer is within $U$. The formula for commutation of adjacent parameters is
$$
                       A^*J A'+A'^*J A ,
$$
where $J$ is the Gram matrix of the middle space. This vanishes for every $A'$ only if $A=0$. For a nonzero vector $v$ in the image of $A^*J$, use $A'$ with $A^*J A'=c vv^*$ and $c+\bar c=1$. When $m=0$, the centralizer computation is the full radical test in [UnitaryEven §2](UnitaryEven.md). The odd core centralizes $U$, so is trivial. Commuting within $T_0$ with $\operatorname{SU}_j(q)$ forces the Hermitian block to be scalar. Indeed it then commutes linearly with the unitary transvections on the $j$-space, fixing every singular line when $j\ge2$. Each pair of orthonormal coordinates has at least three such lines, forcing a common scalar. The case $j=1$ is immediate. Conversely all the displayed scalar multiples commute with $P$, proving (54).

## 2. Perfect normal subgroups

Every nontrivial perfect normal subgroup $B$ of $P$ contains a transvection. First take $m>0$. The subgroup must act nontrivially on the adjacent parameter group $U/T_0$, since the action kernel is soluble by the matrix-unit calculation. Hence $[B,U]$ contains an element with nonzero adjacent parameter, and the rank-one commutator just used in §1 gives a transvection in $B$.

In this case $U\le P^{(\infty)}$. At least one of $j,m$ is at least four. The corresponding special unitary group is perfect by [B5 Generators §5](../../B5/Generators.md) and [EvenFactors §2](../../HighRank/outer/EvenFactors.md). To see the range explicitly, the even-dimensional positive block has at least two positions over $l$ and its special group is perfect since $|l|\ge4$. Conjugate by the hyperbolic exchanges for the short directions and use commutation in a point radical for the long directions. In odd dimension first obtain the point parameters modulo the central long group by scaling one positive coordinate with a compensating inverse on another, as in EvenFactors. The special transformations so obtained generate by B5 Generators. On the adjacent matrices commutation with this perfect group spans every row or column. Indeed the difference span on a natural module is the whole module by irreducibility, using [Unitary §1](../../HighRank/balance/Unitary.md). On each single column or row this span is linear over $l$ since all input parameters are available. Commuting the resulting adjacent blocks gives all $vv^*$ in $T_0$ by the formula of §1, now choosing $A$ as well as $A'$. These span the Hermitian matrices additively. This proves the assertion. When $j=1$ the same conclusion holds for $B$ in place of $P^{(\infty)}$. Its diagonal image contains the projective special group of the middle block, by normality, perfection, nonscalar action and simplicity of that group. Taking commutators with the middle special group gives all the middle special operations with trivial first coordinate in the diagonal projection. Indeed these lie in the special group, are full modulo its center and hence full by perfectness. The same adjacent commutators give $U\le B$.

For $m=0$, $j\ge5$ and the full diagonal group before projection is $\operatorname{SU}_j(q)$. Its projective image is simple. The simplicity arguments just used on dimensions at least five follow from [EvenFactors §2](../../HighRank/outer/EvenFactors.md) in these dimensions as well. There are two hyperbolic pairs, and a perpendicular nonsingular line remains for determinant adjustment when matching ordered perpendicular points. Transitivity on the two other point orbits, primitivity, the normal soluble point radical and the generation and perfection just recalled give simplicity modulo scalars. Thus $B$ projects onto that projective group. Commutation with $T_0$ gives exactly its trace-zero space. To see this, the additive span of differences on the Hermitian matrices is $k$-linear, and its annihilator for $\operatorname{tr}(XY)$ is the scalar line since the action is by conjugation by unitary matrices and the centralizer calculation in §1 applies. The pairing is nondegenerate by the off-diagonal field trace and the ordinary diagonal products. This proves that $B$ contains the trace-zero part, in particular $vv^*$ for any nonzero singular $v$ on the $j$-space. Also $P^{(\infty)}$ contains that trace-zero part by the same calculation.

Consequently $x\in P^{(\infty)}$ except possibly for $n=2j$ with $j$ odd.

## 3. Reducing an internal label to a transvection

Take an internal occurrence $a\in\Delta\cap K_b$ as in [Internal §2](Internal.md). Exactly the deductions there through (25) hold, since the outer automorphism group is soluble by [Unitary (6)](../../HighRank/balance/Unitary.md). If (25) holds, §2 gives an internal transvection by lifting from the perfect normal subgroup, just as in Internal §4. Suppose no internal transvection exists. Then at **every** internal occurrence (26) holds by §2. Thus $n=2j$, $j$ odd, and the image at $a$ of $C_{K_b}(a)^{(\infty)}$ lies in $M_a$.

Lift the elementary top block $T_0$ containing $a=z(I_j)$ as in Internal §4. Every trace-zero Hermitian parameter gives $z(Z)$ in that perfect residual. We supply the two invertible trace-zero Hermitian matrices needed there. They can be taken symmetric with binary entries. Put
$$
 D=\begin{pmatrix}0&1\\1&1\end{pmatrix},\quad
 L_e=\begin{pmatrix}1&1&0\\1&e&1\\0&1&0\end{pmatrix},\quad
 J_2=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$
Take $Z_1$ the direct sum of $L_e$ and $(j-3)/2$ copies of $D$, choosing $e$ to make trace zero. The characteristic polynomials of $L_0,L_1$ are $X^3+X^2+1,X^3+X+1$ and that of $D$ is $X^2+X+1$. None has a root at zero or one. Take $Z_2$ the direct sum of $(1),D$ and $(j-3)/2$ copies of $J_2$. It is invertible of trace zero, and $I+Z_2$ is nonzero singular. Thus $z(Z_i)$ are both conjugate to $a$ in $H_b$ by §1. They are internal labels at $a$ and hence both full rank there by (26). Conjugacy there makes $a z(Z_1)$ conjugate to $a z(Z_2)$. The first is a label by full rank at $b$ and the second would be internal of smaller rank at $b$, a contradiction. We have obtained an internal transvection.

## 4. The two generating groups

For such an occurrence $a\in K_b$ write $\bar a=T_e=1+e h(e,-)$ with $h$ linear in the second variable. By §2 and (25) the group $B=\pi_b(C_{R_a}(b)^{(\infty)})$ contains the whole point radical $U$. The argument of [Internal §5](Internal.md) through (28) now applies by (54). Indeed the odd image of $U_a\cap H_b$ at $b$ centralizes $P$ and is therefore trivial by (54). The perfect group $D'=C_{K_a}(b)^{(\infty)}$ acts at $b$ through the centralizer of $U$, hence trivially. Thus $D'\le R_b$ and $\pi_a(D')=C_{M_a}(b)^{(\infty)}$.

Choose independent mutually perpendicular singular vectors $e,v,w$. In $U$ take $T_e$ together with
$$
        Y_v=1+e h(v,-)+v h(e,-),\qquad
        Y_w=1+e h(w,-)+w h(e,-).
$$
They lie in the point radical since they induce identity on the three flag sections at $e$. Their differences have pairwise zero products and are binary independent, giving an elementary group of rank three. The centralizers of $T_e,Y_v$ generate $S$. Indeed the isometry swapping $e,v$ and their partners in a hyperbolic frame belongs to the special group and centralizes $Y_v$. Conjugating $C_S(T_e)$ by it supplies $C_S(T_v)$. Use [T08 §11.2](../T08/11-Classical.md) for these two perpendicular independent directions. Lift this rank-three group into $C_{R_a}(b)^{(\infty)}\le K_b\cap R_a$, containing $a$ by the odd-index argument of Internal §5. Call it $F$.

For every possible involution acting on $M_a$, the fixed perfect residual contains two transvections on independent perpendicular singular directions. In the inner case with positive middle dimension, use two rank-one top blocks in $U$ if $j\ge2$, and use the perfect middle special group if $j=1$. In the full-rank case take two independent singular vectors on the $j$-space to give trace-zero rank-one top blocks. Their ambient directions are automatically perpendicular in the totally isotropic image space. For an outer involution use the symmetric space in the fixed basis of [UnitaryEven §1](UnitaryEven.md), now allowing odd degree. If the distinguished vector is nonsingular pass to its perpendicular, and if singular remove a nondegenerate plane through it. The remaining symplectic group has at least three pairs and is perfect by [Quadratic §11](Quadratic.md). It contains the two required transvections, which remain unitary transvections on extension of scalars. In all these cases use [T08 §11.2](../T08/11-Classical.md) again for generation.

Lift this last four to $E\le C_{D'}(F)$ by the fixed odd fibers, then replace $b$ by any $b'\in E^\#$ as in [Internal §7](Internal.md). This proves (G1) and (G2) with ranks three and two. [T08 G](../T08/05-Reciprocal.md) and [T08 H](../T08/06-Pairs.md) exclude the occurrence.

## 5. No internal label

Under the singleton hypotheses of [Crossing §1](Crossing.md) with the present simple unitary type and no internal labels, the proof through (19) applies whenever the crossing action is inner, by (54). At a large crossing some nonidentity member of the four acts by an inner involution. Indeed the field projection is cyclic and the diagonal quotient odd. Thus all members act in the single scalar pencil
$$
                         1+cN\quad(c\in k)
$$
by (54). This forces $q\ge4$. Every nonidentity member of a four in that pencil has the same fixed group in $S$, as centralizing its unipotent representative is equivalent to commuting with $N$. Conversely such failures occur on every model here with $q\ge4$, without claiming their realization as ambient crossings.

The proof uses the unitary row with degree $n$, coefficient field of order $q^2$ and the same finite bounds on matrix, fixed-fiber and transport operations as [Internal §8](Internal.md) and [Hermitian §6](Hermitian.md). The displayed three small polynomials follow by determinant expansion, independent of the field degree. The proof does not assume all unitary projected covers simple in odd dimension.

