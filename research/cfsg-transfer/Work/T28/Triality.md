# A fixed three-group obstructs triality

## T1. Statement

Let $S=\Omega_8^+(D)$ over a field of even size $D$. No automorphism of $S$ which permutes cyclically the three families of the point and maximal-space cliques in [OrthogonalGeometry §3](../../HighRank/balance/OrthogonalGeometry.md) centralizes an elementary abelian subgroup of rank three at the prime three. This applies also to a product of a triality operation with other automorphisms. No classification of conjugacy classes of outer elements is required.

The precise geometry used here is intrinsic. The centers of Sylow two-subgroups are the singular-plane groups. The largest cliques for commutation on these groups are the sets of planes through a singular point or inside a maximal singular four-space. Joining cliques intersecting in exactly one plane gives three components, one for points and two for maximal spaces distinguished by intersection parity. This is the construction of OrthogonalGeometry §§1–3. In particular the actions on the three families are available on the given table and are equivariant for the isometry action. Inner automorphisms preserve all families by perfection and solvability of the symmetric group of degree three.

## T2. Extending an elementary subgroup

Put $\eta=1$ if $3\mid D-1$ and $\eta=-1$ if $3\mid D+1$. By [O4](OrthogonalFacts.md) every elementary abelian three-group $F$ of rank three acts on an orthogonal sum of nonsingular planes. Each active plane has sign $\eta$. At least three planes are needed since each gives at most one character up to sign. If there are three active planes the remaining plane also has sign $\eta$, by the sign of the full space and the double norm-plane calculation in O1. Thus $F$ is contained in a rank-four elementary group $A$ obtained from all four plane groups of order three.

All rank-four elementary groups containing $F$ are conjugate by $C_S(F)$. If the nontrivial character pairs of $F$ are distinct, each active plane is its own isotypic pair and the optional fixed plane is determined as well. These planes are preserved by the centralizer, and the three-subgroup of the isometry group of each plane is unique. Otherwise exactly one character pair occurs twice, with two other distinct pairs. The only ambiguity is on that four-space. For $\eta=1$, the two dual eigenspaces there have dimension two and the decompositions correspond to a basis of lines and its dual. The linear group on the first with inverse transpose on the second is transitive on these decompositions. It lies in $S$ since $\mathrm{SL}_2(D)$ is perfect here ($D\ge4$), and the determinant quotient of the linear group has odd order whereas the isometry quotient has order at most two.

For $\eta=-1$ the decomposition is an orthogonal decomposition into two unitary lines on a two-dimensional space over the quadratic extension, by the self-reciprocal argument of S2. The unitary group on that space acts by isometries of the original quadratic form. Indeed it preserves the polar form and the fixed-free three-group, so the invariant quadratic form is unique as in O4. It is transitive on the decompositions by orthonormal bases. For $D>2$ the special group is perfect and the determinant quotient is odd, hence this group too belongs to $S$. For $D=2$ the two orthogonal lines of norm-one vectors are unique as an unordered pair, since in orthonormal coordinates over the four-element field a unit vector has precisely one nonzero entry. This proves the conjugacy in every case.

## T3. What can act on $A$

Identify $A$ with $\mathbf F_3^4$ by the four plane generators. For a nonzero vector of support size $j$ the odd part of the order of its centralizer in $S$ is as follows.
$$
 \begin{array}{c|l}
   j&\text{odd part}\\ \hline
   1,4 &(D-\eta)(D^2-1)(D^3-\eta)(D^4-1)\\
   2   &(D-\eta)(D^2-1)^3\\
   3   &(D-\eta)^2(D^2-1)(D^3-\eta).
 \end{array}
$$
Indeed it suffices to work in the full isometry group, whose index over $S$ is a power of two. There is a fixed space of dimension $8-2j$ and sign $\eta^j$, omitted if zero. On the active part, the centralizer is $\mathrm{GL}_j(D)$ for the two dual eigenspaces at $\eta=1$, and $\mathrm U_j(D)$ on the unitary eigenspace for $\eta=-1$. The polar centralizer on this part again preserves the quadratic form by uniqueness. Apply (43), the independent-column count and the unitary count of H2.

The three entries are distinct. The first divided by the last is $(D^4-1)/(D-\eta)>1$, and the first divided by the middle is $(D^3-\eta)(D^2+1)/(D^2-1)>1$. The ratio of the middle to the last is $(D+\eta)^2/(D^2+\eta D+1)$, never one. Thus every automorphism normalizing $A$ preserves the set of vectors of support two. It preserves
$$
                           q_A(v)=\sum_{i=1}^4 v_i^2
                                  \quad\text{over }\mathbf F_3 .
$$
For if $v_i$ now denote the images of the four coordinate vectors, $q_A(v_i+v_j)=q_A(v_i-v_j)=2$ for all distinct $i,j$. Subtracting gives orthogonality, and adding shows the four squared lengths are all one.

An isometry fixing a hyperplane pointwise has square one. In the nonsingular hyperplane case it acts by a sign on the complementary line. Otherwise the perpendicular line lies in the hyperplane. For a vector $v$ outside, its displacement is in that perpendicular line. Preservation of its norm makes this displacement orthogonal to $v$ as well, forcing zero by nonsingularity and odd characteristic. This proves the assertion in both cases.

## T4. The centralizer of $A$ and the three families

No automorphism centralizing $A$ can cycle the families. Consider an element $z$ of support one. In the nonsplit case its fixed six-space is minus type and contains singular points, but no invariant maximal singular four-space exists. In fact the active plane is irreducible and anisotropic. An invariant subspace splits over the fixed and active summands by the relatively prime polynomials, so an invariant singular space must lie wholly in the fixed six-space.

In the split case $z$ has two nontrivial eigenlines on the active plane. The number of fixed singular points is
$$
                        (D^2+1)(D^2+D+1)+2
$$
by O1. An invariant maximal singular four-space is the sum of one of the two eigenlines and a maximal singular three-space of the split fixed six-space. The number of the latter spaces is $2(D+1)(D^2+1)$. Indeed if their number in split dimension $2r$ is $a_r$, count pairs of a point and a maximal space through it. The point quotient gives $a_{r-1}$ choices and each maximal space contains $(D^r-1)/(D-1)$ points, hence $a_r=(D^{r-1}+1)a_{r-1}$ and $a_1=2$. The invariant four-spaces divide equally between the two families since exchanging the active eigenlines takes each such four-space to one meeting it in dimension three. Thus the fixed count in each maximal-space family is $2(D+1)(D^2+1)$, different from the fixed point count. In both signs a cyclic permutation of the families commuting with $z$ is impossible.

Now suppose an automorphism centralizes $F$ and cycles the families. By T2 multiply by an inner automorphism from $C_S(F)$ so as to normalize $A$. It still cycles the families. By T3 its square centralizes $A$ since $F$ is a hyperplane in $A$. Its square also cycles the families, contradicting the preceding paragraph. This proves T1.

## T5. Application to the marked plane

Use (42) with $S=\Omega_8^+(D)$, obtained for this neighbor in [OrthogonalNeighbor](OrthogonalNeighbor.md). If $x$ acts by a cycle on the three families then $p=3$. If $3\nmid k$, the determinant-one diagonal three-subgroup of $K$ has image of rank $k-1\ge3$ in $S$ since $k\ge3$ and the center has order prime to three. This contradicts T1. If $3\mid k$, the scalar $z$ of order three in $K$ lies in $B$ and hence in $C_B(K)=E$. It has nonidentity image in $S$. Indeed it is the commutator of the determinant-one diagonal with entries $1,\lambda,\lambda^2$ repeated on successive triples and the product of the corresponding cyclic shifts, with orientations chosen to give the same scalar. A trivial image would violate the commuting-lift conclusion of O4. But the image of $E=\langle x,y\rangle$ on $S$ is cyclic generated by the triality action and has no nonidentity inner member. This is impossible since $z\in K\le J$.

The calculation uses the finite geometry and enumeration bounds of OrthogonalGeometry §5 and O4, the fixed extension of degree two and four-dimensional linear algebra over $\mathbf F_3$. All counts are integer products and comparisons uniform in $I\Sigma_1$.
