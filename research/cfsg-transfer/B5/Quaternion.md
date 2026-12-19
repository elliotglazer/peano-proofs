# B5 · What a quaternion component can cover

**Paper result.** Suppose $J$ is a quasisimple component of $C_G(z)$, $z\in J$ has order two and a Sylow 2-subgroup of $J$ is generalized quaternion. This is the precise local configuration in [the pinned recognition target](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/CT_quaternion_component_recognition_frontier.lean). Write $S=J/Z(J)$. Under $K_C(G)$ we have a catalogue witness for $S$, because $J\le C_G(z)<G$.

The following analysis identifies the possible **local central covers** for all four tags, using the actual finite models of [v2 §§3, 23–24](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). The cyclic tag is excluded by nonabelian simplicity.

* For a Lie witness only $A_1(q)$ in odd characteristic can remain. Then $J\cong\operatorname{SL}_2(q)$.
* For an alternating witness only $A_5,A_6,A_7$ can remain. The $A_5$ case gives $\operatorname{SL}_2(5)$. For $A_6,A_7$ the centre has order 2 or 6. Modulo its odd part the group is respectively $\operatorname{SL}_2(9)$ or the explicitly constructed double cover of $A_7$ below. In each case at most one perfect sixfold cover occurs up to isomorphism over the given simple quotient.
* All 26 sporadic tags are excluded by [the finite presentation checks](Sporadic.md). Independently, the native $M_{11}$ has 2-rank two, ruling it out as the ambient $G$ in B5.

In particular, **every nonabelian simple table with a catalogue witness and dihedral Sylow 2-subgroup is either $\operatorname{PSL}_2(q)$ for odd $q\ge5$ or $A_7$**. The exclusions in §§3–6 and [Sporadic.md](Sporadic.md) use just this Sylow condition on the table, independently of existence of $J$. For the cover conclusions we additionally use the given quaternion component. The local description does not identify the ambient simple group. In particular the source theorem that $G$ is of odd Lie type or the native $M_{11}$ is not assumed or proved here. No Schur multiplier table, low-rank classification theorem or general identification theorem for Lie type groups is used.

## 1. Dihedral quotient and a transfer calculation

Write $P$ for the given quaternion Sylow subgroup of $J$. Its centre is $\langle z\rangle$ since $z$ is central in $J$. In the usual presentation with $|P|=2^{a+1}$, $a\ge2$, a rotation $r$ has order $2^a$ and a generator $s$ satisfies $s^2=r^{2^{a-1}}=z$, $r^s=r^{-1}$. The 2-part of $Z(J)$ is exactly $\langle z\rangle$ and $P/\langle z\rangle$ is dihedral, allowing order four. This is Sylow in $S$. Thus $S$ cannot contain a quaternion eight, an elementary abelian eight, or a nonabelian 2-group with a central four-group. Indeed any subgroup of a dihedral 2-group is contained in the cyclic rotations or consists of its rotation subgroup and a single reflection coset. A nonabelian such subgroup has centre of order two.

Use the following elementary transfer twice. Given $B\le X$ and a homomorphism $f:B\to A$ into a finite abelian group, write $rg=b_r r'$ for representatives of right cosets $B\backslash X$. Multiplying $f(b_r)$ over all representatives defines a homomorphism on $X$ since right multiplication permutes the cosets. At $c\in B\cap Z(X)$ its value is $f(c)^{[X:B]}$. Hence:

1. If $X$ is perfect, $B$ Sylow for a prime $\ell$, then the $\ell$-part of $Z(X)$ lies in $B'$. Apply transfer to $B/B'$ and use that the index is prime to $\ell$.
2. Two central extensions of a common finite group $Y$ by the same abelian $\ell$-group $A$ are isomorphic over $Y$ and $A$ if their preimages of a Sylow $\ell$-subgroup are so isomorphic. To see this form $X=E_1\times_Y E_2$, the subgroup of pairs with matching images, and let $B$ be its preimage of that Sylow subgroup. Given the local isomorphism $\phi$, the map $(x,y)\mapsto\phi(x)y^{-1}$ on $B$ lands in $A$ and is a homomorphism. Transfer it to $X$ and raise the result to an inverse of $[X:B]$ modulo $|A|$. On $A\times A$ this is $(u,v)\mapsto uv^{-1}$. Its kernel projects bijectively onto either $E_i$, by adjusting the other coordinate by $A$ uniquely. The kernel is the graph of the desired isomorphism.

If the common kernel is cyclic of order two and the Sylow preimages are generalized quaternion, the local isomorphism in (2) always exists. Pick a rotation and reflection generating the dihedral Sylow in $Y$, choosing any two independent involutions in order four. Lifts $r,s$ in either preimage project to these elements. Each lift of an involution has square the kernel generator $z$, by uniqueness of the quaternion involution. Thus $r^{2^{a-1}}=z$, $s^2=(rs)^2=z$ and $r^s=r^{-1}$. The same normal forms $r^i s^j$ give the isomorphism, with $0\le i<2^a$, $0\le j<2$. This also works for any comparison cover for which every involution lifts to order four. It shows that a model for $J$ modulo its odd centre is determined solely by a model for $S$ in this situation.

## 2. Odd centre over the projective line

Suppose $S=\operatorname{PSL}_2(q)$ for $q=p^f$ odd, $q\ge5$. The central extension $\operatorname{SL}_2(q)$ by $\{\pm I\}$ has no other involutions, by diagonalizing them in odd characteristic and using determinant one. Consequently §1 identifies $J$ modulo its odd centre with this group.

Here are details controlling that odd centre. We have $|S|=q(q-1)(q+1)/2$, by choosing a nonzero first column and then a second of determinant one. For odd $\ell\ne p$ a Sylow $\ell$-subgroup of $S$ is cyclic. The two factors $q\pm1$ have no common odd prime. The diagonal determinant-one torus has order $q-1$ before projectivizing. In the quadratic extension, multiplication by elements of norm one gives determinant-one matrices forming a cyclic group of order $q+1$. Indeed the determinant of multiplication by $x$ is $x^{q+1}$, by the quadratic polynomial with roots $x,x^q$ if $x$ is outside the base field and by direct computation otherwise. Existence of the extension follows by adjoining the square root of a nonsquare. Cyclicity of field units and surjectivity of the norm follow as in [B3 §2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/B3.md). These subgroups give all required odd prime powers. A Sylow $\ell$-subgroup of $J$ is then abelian since it is central over a cyclic group. Part (1) of §1 rules out $\ell$ in $Z(J)$. The same argument covers odd $\ell$ absent from $|S|$.

For $\ell=p$ take $B$ Sylow in $J$ mapping onto the additive upper unipotents $V=\mathbb F_q$. Its kernel $A$ is central. Thus $B'\le A$ and $A=B'$ by §1. Commutators of lifts define an alternating biadditive pairing $V\times V\to A$ whose values generate $A$. They have exponent dividing $p$, so this is an $\mathbb F_p$-bilinear map between elementary abelian groups. The normalizer of $V$ lifts to normalize $B$, since in the preimage of $V$ we have $B Z(J)$ with $B$ the unique Sylow $p$-subgroup. In particular the pairing is invariant under multiplication of both arguments by $\alpha^2$ for a generator $\alpha$ of $\mathbb F_q^\times$.

To see the consequence with no representation theory, compose with an arbitrary linear functional $A\to\mathbb F_p$ and regard its values in $\mathbb F_q$. Every $\mathbb F_p$-linear map from $\mathbb F_q$ to itself has a unique expression $\sum_{i<f}c_i x^{p^i}$. These polynomials are linear maps, distinct by the root bound, and there are $q^f$ of them, the number of maps by a basis count. Applying this argument to one argument and then the other gives a unique expression
$$
                 \sum_{i,j<f} c_{ij}x^{p^i}y^{p^j}.
$$
Alternation in odd characteristic kills diagonal coefficients and scaling invariance requires $(q-1)\mid 2(p^i+p^j)$ for a nonzero coefficient. For $i<j$ this requires $(q-1)\mid 2(1+p^{j-i})$. For $f\ge2$ we have
$$
             p^f-1-2(1+p^{f-1})=(p-2)p^{f-1}-3,
$$
positive except at $p=3,f=2$. No off-diagonal indices exist for $f=1$. Consequently $A=1$ except possibly for $q=9$, when its order is at most three by the single pair of basis vectors. The index $q=9$ is omitted in the Lie catalogue and is treated via $A_6$.

## 3. Alternating quotients

The product of disjoint fours in $A_8$ has rank four, excluding $A_m$ for $m\ge8$. For $A_5,A_6$ use the [explicit B3 isomorphisms](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/psl2-alternating.mjs) with $\operatorname{PSL}_2(5),\operatorname{PSL}_2(9)$ and §2. For $A_7$ the only noncyclic odd Sylow is the elementary abelian group of order nine generated by two disjoint three-cycles. This follows by counting $7!/2$. As above the 3-part of $Z(J)$ has order at most three.

An explicit comparison double cover of $A_7$ is useful. Over $\mathbb F_7$ use the algebra with basis $e_U$ for subsets $U$ of the seven letters and product
$$
e_U e_V=(-1)^{|\{(i,j)\in U\times V:i>j\}|}e_{U\triangle V}.
$$
Associativity follows by bilinearity of the sign exponent modulo two. Write $e_i$ for a singleton basis vector. These vectors have square one and anticommute for different indices. Reversal of the order of the factors in an ordered monomial gives an anti-involution, since the relations are unchanged by reversal. For $v_{ij}=(e_i-e_j)/3$ we have $v_{ij}^2=1$ and $x\mapsto -v_{ij}x v_{ij}$ interchanges $e_i,e_j$ and fixes the other basis vectors of their linear span. Thus the group of even products acts by conjugation onto $A_7$.

An even element commuting with all $e_i$ has only its scalar coefficient, since conjugation by $e_i$ negates precisely the even monomials containing $i$. The reversal of a product of the vectors $v_{ij}$ is its inverse, so a scalar in the kernel has square one. Disjoint $v_{ij},v_{kl}$ anticommute, making $(v_{ij}v_{kl})^2=-1$. The kernel is exactly $\{\pm1\}$, and all involutions in $A_7$ are doubles, so §1 identifies the double cover. It is perfect as well. Its derived subgroup surjects onto $A_7$ and cannot miss the kernel, as otherwise the extension would split and lift an involution to order two.

Finally, for $A_6,A_7$ consider perfect central extensions with kernel of order three. On the Sylow preimage $B$ the commutator pairing is nonzero, by §1 and $\langle(1\,2\,3),(4\,5\,6)\rangle$ being Sylow. Cubes of lifts give a linear map into the kernel because the cube of a product in this group of class two differs from the product of cubes by a commutator cubed. Inverting the two three-cycles simultaneously by $(2\,3)(5\,6)$ forces this map to be zero. Lifts of an ordered basis therefore give unique normal forms $x^i y^j [x,y]^k$ for $0\le i,j,k<3$, with multiplication determined by the two cubes and the central commutator. Identify the two kernels via the commutator of these basis lifts. Part (2) of §1 proves uniqueness up to isomorphism over the simple quotient. A central cover of order six in the kernel is the fibre product of its double and triple quotients, since the map to that product is injective and the orders agree. This proves the asserted uniqueness without positing existence of a sixfold cover.

## 4. Classical indices of the catalogue

Throughout §§4–6, $H$ is the fixed matrix group of v2 §23 and the candidate is $H'/Z(H')$. Membership in $H'$ and survival modulo its centre are separate checks. All products of the prescribed root letters satisfy the prescribed equations by construction. For the twisted cases we also check the fixed-point condition.

**Two small matrix facts.** Over an odd field choose $a,b$ with $a^2+b^2=-1$, possible since the sets of squares and of minus one minus squares have size $(q+1)/2$ each. Then
$$
 i=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
 j=\begin{pmatrix}a&b\\ b&-a\end{pmatrix},\qquad k=ij
$$
generate a quaternion eight in $\operatorname{SL}_2(q)$, with $i^2=j^2=-I$ and $ji=-ij$. It lies in the derived group even for $q=3$. The element $(1+i+j+k)/2$ has determinant one, since its adjugate is $(1-i-j-k)/2$ by the traces, and multiplication gives inverse matrices. It cycles $i,j,k$ by conjugation. Commutators with these generators therefore give the quaternion group. Over any field of size $q>3$, all upper and lower elementary matrices in $\operatorname{SL}_2(q)$ are commutators, by conjugating with $\operatorname{diag}(s,s^{-1})$ for $s^2\ne1$. The two directions generate $\operatorname{SL}_2(q)$ by row operations and the torus word of v2 §24.

**The long linear chains.** Use exactly the chain lengths $\ell$ of v2 §24, first treating $A_r,B_r,C_r,D_r,{}^2D_r$. The corresponding representations of elementary matrices on $d=\ell+1$ coordinates are injective by the natural or singleton coordinates. For $d\ge3$ the chain contains every elementary transvection $x_{ij}(t)$ in $H'$, by the third-coordinate commutator identity there. In odd characteristic use the quaternion group on two coordinates. Its central $-I$ negates just these coordinates in the linear group and fails to commute with $x_{13}(1)$, numbering coordinates from one. Thus no nonidentity member of this quaternion group dies modulo $Z(H')$, since each generates a subgroup containing that involution. In even characteristic take the row subgroup generated by all $x_{1j}(t)$ for $j\ne1$. It has rank $(d-1)\log_2 q$. Any nonzero row fails to commute with $x_{j1}(1)$ for a nonzero entry at $j$, by the diagonal entries. The rank is at least three except when $d=3,q=2$.

In untwisted $A$ the exceptional $d=3,q=2$ is omitted. The case $d=2$ gives the actual projective line. Row reduction and the diagonal torus give all determinant-one matrices, the determinant equation is part of the integral identities, the elementary generators are commutators, and commuting with both directions forces a scalar. For even $q$ the allowed values here are at least eight, giving rank at least three on the upper subgroup. For odd $q$ use §2. In the other types the remaining short chains are exactly $B_2$, $B_3(2)$ and $\,{}^2D_4(2)$, by the rank and prime restrictions of v2 §23.

**Exterior coordinates for the short chains.** In $B_2$ the allowed $q$ are at least four. For odd $q$, the linear $\operatorname{SL}_2(q)$ contains the quaternion eight. Its central involution distinguishes even from odd exterior degrees. The positive last-node letter inserts the final coordinate and is in $H'$ by its torus with exponent two. It does not commute with this involution.

For even $q$ in $B_2$ let $a_i$ be insertion of coordinate $i$ with value zero if already present. These are commuting square-zero operators in characteristic two. The group of products $(1+s a_0)(1+t a_1)$ is elementary abelian of order $q^2$ in $H'$, by the last-node torus and conjugation by the linear swap. Its action on the empty subset recovers $(s,t)$ in degree one. A nonzero vector there is moved by a linear transvection in $H'$, and the linear action fixes the empty subset. The products therefore survive centrally.

For $B_3(2)$ and $\,{}^2D_4(2)$ use the three linear coordinates $0,1,2$. Set $T=1$ for the former and let $T$ toggle coordinate 3 for the latter. Then $T^2=1$ and $T$ commutes with all three insertions. For $v\in\mathbb F_2^3$ write $a(v)=\sum v_i a_i$ and $R(v)=1+a(v)T$. The element $R(e_2)$ lies in $H$. In the first case it is the final node. In the second it is the product of the two interchanged fork letters, which commute since both insert coordinate 2. All $R(v)$ for $v\ne0$ are conjugate under the linear group generated by the chain, by the exterior action on insertions.

They belong to $H'$ as follows. Their common image $t$ in the abelianization has square one. For independent $v,w$,
$$
 R(v)R(w)R(v+w)=1+a(v)a(w)
$$
also has image $t$. For a basis $v,w,u$, multiply the two right sides for $(v,w)$ and $(v,u)$ to get that for $(v,w+u)$. Hence $t^2=t$ and $t=1$. Now take the three commuting involutions $R(e_i)$. Apply a product to the empty subset and inspect the coefficients with exactly one of the three linear coordinates present. They recover the sum of the chosen $e_i$, with the fourth coordinate present in the twisted case. Once more the linear group in $H'$ moves any nonzero such sum. This proves rank three after central quotient.

**The unitary row.** Put $d=r+1$. The type-A integral comparison and Hermitian change of basis of [B3 §2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/B3.md) work in this dimension as well. Indeed the same row operations use the adjacent elementary charts, with longer intervals supplied by commutators. Thus the determinant equation and generation give equality over any field. The square of graph-Frobenius forces entries in $\mathbb F_{q^2}$. Its fixed relation gives the unitary form $J^{-1}$ for the antidiagonal matrix of v2 §23. If this is skew-Hermitian multiply by a nonzero $c$ with $c^q=-c$ to make it Hermitian, obtained by taking a nonzero difference $a-a^q$. Such scalar changes preserve the group. Orthogonalization and the surjective norm identify all nonsingular Hermitian forms in each dimension.

For odd $q$, use an orthogonal plane with form $c\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$. Its determinant-one linear group over $\mathbb F_q$ lies in $H$ and the quaternion eight of that plane lies in $H'$. Its involution is minus one on the plane. In orthonormal coordinates, signed permutation matrices of determinant one realize all permutations, hence their commutators realize a three-cycle moving one of the two distinguished coordinates outside the plane. This acts nontrivially on the involution, proving survival. For even $q\ge8$ use the same plane with $c=1$, obtaining rank $\log_2 q$ by upper transvections, which survive by the lower ones.

For $q=4$ take a three-space with unit antidiagonal Hermitian form. Put
$$
 U(a,b)=\begin{pmatrix}1&a&b\\0&1&a^q\\0&0&1\end{pmatrix},
 \qquad b+b^q=a^{q+1}.
$$
These form a subgroup of $H$ of order $q^3$. Multiplication adds $a$ and adds $b$ with a correction $a(a')^q$. Its centre is precisely the four $U(0,b)$ with $b\in\mathbb F_q$, since for $a\ne0$ one can take $a'/a$ outside $\mathbb F_q$ to violate commutativity. Conjugation by $\operatorname{diag}(s,1,s^{-1})$ for $1\ne s\in\mathbb F_q^\times$ scales the first parameter by $s$ and the central parameter by $s^2$. Thus commutators give the centre and cover the quotient, putting $U$ in $H'$. The opposite lower group lies in $H'$ as well, by interchanging the end coordinates. Every nontrivial central $U(0,b)$ fails to commute with the opposite $U(0,1)$, so $U\cap Z(H')=1$. This is a nonabelian 2-group with a central four.

For $q=2$ we have $d\ge4$. Use a four-space with off-diagonal identity blocks as Hermitian form. Block upper unitriangular matrices $u(B)$ with upper block a Hermitian two-by-two matrix $B$ over $\mathbb F_4$ lie in $H$. The linear blocks $\operatorname{diag}(g,g^{-T})$ for $g\in\operatorname{GL}_2(2)$ act by $B\mapsto gBg^T$. Write $g=1+E_{12}$, $B=\left(\begin{smallmatrix}0&\omega\\\omega^2&0\end{smallmatrix}\right)$ with $\omega+\omega^2=1$. The difference is $E_{11}$. Swapping the indices gives $E_{22}$, and now conjugating the latter by $g$ supplies $E_{12}+E_{21}$ after addition of diagonal matrices. Thus the binary symmetric upper-block subgroup of rank three lies in $H'$. So does the opposite subgroup by interchange of the two planes. Its lower identity block tests every nonzero upper block for noncommutation, proving survival. This finishes the six classical indices.

## 5. Seven integral exceptional indices

The following checks use only the Cartan rows, weight records and explicit root operators of v2 §23. The finite arithmetic for this section is in [exceptional.mjs](exceptional.mjs), with [matrices.mjs](matrices.mjs). Write $x_i(t)$ and $y_i(t)$ for the positive and negative letters, writing a set of node indices for the product on those commuting nodes at the same parameter. The following selected nodes $i$ are fixed by the graph operation. The set $D$ is an orbit of pairwise nonadjacent nodes, each adjacent to $i$.

| Type | $i$ | $D$ |
|---|---:|---|
| $G_2$ | 1 | 0 |
| $F_4$ | 0 | 1 |
| $E_6,E_7,E_8$ | 0 | 2 |
| $\,{}^2E_6$ | 1 | 3 |
| $\,{}^3D_4$ | 2 | 3, 1, 0 |

**Odd fields.** On these nodes the two letters are the images of the upper and lower elementary matrices in a representation of $\operatorname{SL}_2(q)$. For the minuscule tables the $i$-coordinate of each weight is $-1,0,1$. The moving vectors come in pairs, with both arrows of coefficient 1 or both of coefficient $-1$ on a pair. Change sign on one basis vector in the latter case. All other vectors are fixed.

For $G_2,F_4,E_8$, delete the two roots $\pm e_i$ temporarily. Each remaining string in direction $i$ is a singleton of $i$-weight zero or a pair of weights $-1,1$ with unit coefficients. This finite check is made by listing the 12, 48 and 240 roots by the reflection closure of §23. At each remaining $x$ mark the presence of $x-e_i,x+e_i$ by $a,b$. The test is $ab=0$ and $(x^t C)_i=a-b$. For the two deleted roots and $u_i$, the letters are the symmetric-square representation in basis $X^2,2XY,Y^2$, with $X,Y$ the natural pair. Indeed on the positive letter $Y$ goes to $Y+tX$, giving coefficients $1,2$ on the upward steps and the term $t^2 X^2$ on $Y^2$. The other $u_j$ can be replaced by $u_j-|C_{ij}|u_i/2$, fixed by both letters. This argument uses division by two only for odd $q$.

In every case a moving pair occurs, so the representation is faithful. Its $-I$ acts by $(-1)^{w_i}$ in weight $w$. It conjugates $x_D(1)$ to $x_D(-1)$ since $C_{ji}=-1$ for $j\in D$. These elements are distinct. For a singleton node this follows from an arrow of unit coefficient or the step from $u_j$ of coefficient 2. For the three outer nodes of triality their letters commute directly on weight vectors, since each move leaves the other two coordinates unchanged. On a vector moved by one of them, the coefficient with that single weight shift is nonzero and cannot be cancelled by the other shifts. Such a vector occurs by the three unit starting weights and their reflections. The signs therefore still distinguish the two products.

The matrices used are fixed by graph-Frobenius, including the orbit product. Its parameters add. Thus $x_D(1)$ itself belongs to $H'$ by taking a commutator of $-I$ on node $i$ with $x_D(t)$ and solving $\pm2t=1$. The quaternion subgroup of §4 in the rank-one representation lies in $H'$, and its central involution fails to centralize $x_D(1)$. Hence the quaternion eight survives in the candidate.

**Even fields.** Here is a finite certificate for the smaller cases, with uniform proofs for all larger fields. In each test there are three commuting matrices in $H'$ of square one. For each of the seven nonempty products a noncommuting witness in $H'$ proves the image nonidentity. This simultaneously proves linear independence in the quotient. In all formulas $[a,b]=a^{-1}b^{-1}ab$, $x^g=g^{-1}xg$.

Use the following four index sets on the indicated five rows at parameter one. Concatenated digits within a column denote a set of nodes.

| Type | $A$ | $B$ | $C$ | $D$ |
|---|---|---|---|---|
| $E_6,E_7,E_8$ | 0 | 2 | 1 | 3 |
| $F_4$ | 0 | 1 | 3 | 2 |
| $\,{}^2E_6$ | 1 | 3 | 05 | 24 |

Write $X_P=x_P(1)$, $Y_P=y_P(1)$, $w_P=X_PY_PX_P$. For each of $(P,Q)=(A,B),(C,D)$, the calculation gives
$$
 [X_P,X_Q]^{w_Q}=X_P,\qquad [Y_P,Y_Q]^{w_Q}=Y_P .
$$
Every word used as a commutator argument, and $w_Q$, is fixed under the graph action. Thus the triple
$$
      X_A,\quad [X_A,X_B],\quad X_C
$$
lies in $H'$. For masks $1,\ldots,7$ with the first entry of the triple the low bit, the opposite commutator $[Y_A,Y_B]$ witnesses all masks except 4, where $[Y_C,Y_D]$ works. These equalities over the binary field hold for every even $q$.

For $G_2$ and $\,{}^3D_4$ with $q\ge8$ use the additive node $i$ of the first table. Section 24 of v2 gives $q$ distinct elements after central quotient by the torus scaling and the opposite plane, hence rank at least three. For $q=4$ take $\omega^2=\omega+1$, $g=w_i w_D$ in the first table's notation. The triple is
$$
             x_i(1),\quad x_i(\omega),\quad x_D(1)^g .
$$
All the signed letters for $i$ or the product on $D$ are in $H'$ by scaling the corresponding torus coordinates simultaneously by $\omega$. The internal Cartan exponents are 2 with no cross terms among the members of $D$, so both scales $\omega^{\pm2}$ are nontrivial. For mask 4 use $y_D(1)$, and for the other masks $y_i(1)$.

The row $G_2(2)$ is omitted by definition. For $\,{}^3D_4(2)$ use $\mathbb F_8=\mathbb F_2[a]/(a^3+a+1)$. Put
$$
 X(t)=x_3(t)x_1(t^2)x_0(t^4),\qquad
 Y(t)=y_3(t)y_1(t^2)y_0(t^4).
$$
These are fixed by the graph cycle $3\to1\to0\to3$ combined with squaring. Set $w(t)=X(t)Y(t^{-1})X(t)$ and $T=w(a)w(1)$. The triple is $[X(t),T]$ for $t=1,a,a^2$. A common witness is $[Y(1),T]$.

The script reconstructs each matrix, rather than assuming commutator relations from a group identification. In even characteristic the binomial coefficients along an ordinary string of length $a$ behind the current position give $\binom{a+b}b$ after $b$ forward moves. Through $u_i$ the two-step divided coefficient is one. The signed permutation in the twisted 54-dimensional case reduces to a permutation. The script tests fixed matrices by the actual permutation of weights and the field power. Products, inverses and commutators are evaluated by finite matrix arithmetic.

## 6. Four half-Frobenius indices

For Suzuki $q\ge8$ use exactly the additive subgroup $U_+(t)\le H'$ and noncommutation test of v2 §24. Its $q$ distinct central cosets give rank at least three.

For both Ree families and the Tits row there is a particularly small test. On the prime field, the endomorphism $\tau$ sends the letter on each signed node at 1 to the letter on the reversed node with the same sign and parameter. Thus any word fixed by node reversal as a matrix is fixed by $\tau^{2a+1}$ for every allowed $a$. Write $A,B,C,D$ for the positive letters in node order, and $a,b,c,d$ for the negative ones, all at parameter 1. In this table the lower-case notation changes the sign of the root, without changing the parameter. Denote the two words in the middle by digits 0 and 1, and exchange case to obtain digits 2 and 3 in order. For a digit word $ui$ with final digit $i$ let $D(ui)=[u,i]$, evaluating the prefix $u$ by ordinary product.

| Index | 0 | 1 | Triple |
|---|---|---|---|
| Ree $G_2$ | ABAAaaABAAaAAB | AABAaaABAAaAABAB | $D(032),D(0302),D(00003)$ |
| Ree $F_4$ and Tits | BCBbBCBbB | AD | $D(01)^2,D(001)^2,D(100)^2$ |

The [check](special.mjs) uses the [actual letter coefficients](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-isigma1/lie/half/half-certificate.json) linked by v2 §23. The entries of each signed matrix are the sum of the three coefficient matrices at degrees 0, 1 and 2. The compressed constants in [matrices.mjs](matrices.mjs) store just the nonidentity entries after this evaluation. For each digit the test multiplies the word and its node reversal and compares the two resulting matrices, proving membership in $H$. Hence the three commutator powers belong to $H'$. Each triple is checked to commute and have square one. For the first row $D(01)$ witnesses noncommutation with all seven products. For the second row $D(02)$ works on masks 1, 4 and 5, and $D(01)$ on all others. These witnesses again lie in $H'$. This gives rank three in the central quotient even for the smallest parameter.

## 7. The Mathieu alternative and resources

In the zero-based native $M_{11}$ permutation model of the [B3 comparison](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/B3.md), a quaternion eight is generated by the permutations with hexadecimal image lists **3472586019a**, **8345076129a**. Their common square is central of order two, and reversing their order multiplies the product by that square. Adjoining **052871a4396** gives order 16 and exactly five involutions. The [finite check](covers.mjs) starts with the two native generators, enumerates the group of order 7,920, and constructs these subgroups within it. The order-16 subgroup is Sylow and its five involutions include a commuting pair. Thus the 2-rank is exactly two. It follows separately that a native $M_{11}$ cannot be the dihedral quotient $S$ or the rank-at-least-three ambient $G$. For the first assertion about a presentation witness use B3's verification that the specified presentation gives this native model.

The same check constructs the three spin groups of degrees 5, 6 and 7 by the subset algebra, verifying the orders, projections and the squares of all involution lifts. For degree five it takes the projective comparison pair in B3 and builds the transfer of §1 between the quaternion Sylow preimages in the spin and linear models. It constructs the kernel on the 240 pairs and checks all 14,400 transported products. This exercises the gluing calculation independently of the general argument.

For the arithmetic interpretation, sections and Sylow subgroups of the input table use only subgroup masks and coset calculations. The fibre products in §1 use at most $|E_1||E_2|$ entries and the transfer uses at most this many representatives. The fields, linear maps, commutators and order tests use finite arrays. The power bound for the field pairing argument is the degree of the supplied field and the only extension needed for the two-dimensional torus is quadratic. The subset algebra for the degree-seven cover has exactly $7^{128}$ possible vectors, with the much smaller generated subgroup obtained by closure. All fixed root checks have constant bounds, at most 248 matrix coordinates per side, with field elements represented by the indicated monic polynomial bases. The variable-rank checks use only the bounds and constructions of §§23–24 of v2. All induction can be on positive traces of these primitive recursive procedures and elementary integer comparisons. No induction on existence of a witness for a moving sporadic presentation is involved. This is a paper argument with computational subchecks and has not been compiled into MM0.
