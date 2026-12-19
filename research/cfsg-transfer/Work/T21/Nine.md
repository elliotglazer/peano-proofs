# A section test at Sylow order nine

We use the following case of strong embedding. The hypotheses include a test on the normalizer action and on the quotient by the $3'$-core. This avoids any appeal to a general classification of groups with a strongly embedded subgroup.

**Proposition.** Let $F$ be a nonabelian simple group with a supplied [v2 indexed witness](../../../../releases/cfsg-v2.0.0/cfsg.tex#L453-L505). Suppose $P\in\operatorname{Syl}_3(F)$ is elementary of order nine and $J<F$ is strongly 3-embedded, with $P\le J$. Assume

1. $J/O_{3'}(J)$ is solvable.
2. $N_F(P)$ is intransitive on $P-\{1\}$.

Then $F\cong A_6$ and $J=N_F(P)$. Moreover $C_{\operatorname{Aut}(F)}(P)=P$ with $F$ identified with the inner group.

**Tests.** An order divisible by 27, a cyclic Sylow 3-subgroup or an explicitly transitive plane normalizer suffices to exclude a row. So does a pair of commuting subgroups, one of order three and the other perfect of order divisible by three. Indeed conjugate the first into $P$. Its centralizer must be in $J$ by strong embedding. A perfect subgroup of $J$ lies in $O_{3'}(J)$ by hypothesis 1. This last test will avoid generation arguments with several overlapping large rank-one groups.

## 1. Permutations

The cyclic row is impossible. An alternating row must have degree six, seven or eight by the order test. Use the two disjoint three-cycles on the first six letters. With a spare letter, alternating groups on each support with that spare letter lie in $J$, since each centralizes the other cycle. Their three-cycles generate the full alternating group as one uses all spare letters, by the connected-support argument of [Alternating §3](Alternating.md). At degree six the partition into two triples is determined by $P$, whose normalizer is the even block stabilizer. This subgroup is maximal since adjoining any element not preserving the partition gives a crossing three-cycle, again giving connected supports.

We include details of the centralizer assertion for degree six. Three-cycles and double three-cycles form the two conjugacy classes of order three, as each type has an odd centralizer element in $S_6$. Thus an automorphism centralizing $P$ preserves the class of three-cycles. It permutes the cyclic subgroups on triples of letters. The four triples in a fixed four-set generate $A_4$ on that set, whereas the four triples through a fixed pair generate $A_6$. Consequently these two classes of largest cliques, in the graph joining triples with two letters in common, cannot be interchanged. Here the graph and the clique description are recovered as in [Alternating §3](Alternating.md), by commutation, order five, and the intersection and union of adjacent triples. Recover the pairs by their cliques and the letters by the size-five stars of pairs. An automorphism fixing this data fixes the action by conjugation on the supports, hence is trivial. Thus the automorphism comes from $S_6$, where the centralizer of the independent rotations is exactly $P$.

## 2. The first six Lie rows

We use only the input direction of the matrix comparisons, for the specified $H'/Z(H')$ of [v2](../../../../releases/cfsg-v2.0.0/cfsg.tex#L4145-L4156). For $A,{}^2A,C$ take [Generators §§2–5](../../B5/Generators.md) and [Quaternion §4](../../B5/Quaternion.md). In particular the determinant-one unitary group is over $\mathbf F_{q^2}$, with an orthonormal basis available by norm surjectivity, and perfect in the allowed range. For the subset rows $B,D,{}^2D$ take [Orthogonal §§1–2](../../B5/Orthogonal.md) and [Symplectic §5](../../HighRank/balance/Symplectic.md). These identify the quotient for $B_2$ and even-field $B_r$ with projective symplectic groups. For odd-field $B_r$ with $r\ge3$ and both $D$ rows we use the elementary isometry group, modulo its scalar center, containing the derived isometry group on the indicated space of Witt index at least three. In all these comparisons scalar projection is faithful on the indicated unipotent subgroups.

The elementary matrices give a perfect $\operatorname{SL}_2(q)$ for $q>3$, by conjugating upper and lower unipotents by a diagonal matrix with eigenvalues $a,a^{-1}$ and $a^2\ne1$. This group has a nonscalar element of order three, for example the matrix with rows $(0,-1),(1,-1)$. The same pair of properties holds on a unitary plane, by taking a hyperbolic basis with pairing a nonzero trace-zero scalar. Indeed preservation of the resulting multiple of the alternating matrix, with Frobenius on the first argument and determinant one, says precisely that all entries are in $\mathbf F_q$.

For $q>3$ use two independent two-dimensional blocks in linear and unitary dimension at least four or symplectic dimension at least four. In the last two families use perpendicular nondegenerate blocks. Their determinant-one groups commute and the order-three elements survive scalar projection. In the orthogonal comparison use the split four-space on two hyperbolic pairs. Write its quadratic form as the determinant of a two-by-two matrix by rearranging entries with one sign. Left multiplication and right inverse multiplication by the two groups $\operatorname{SL}_2(q)$ commute and preserve this form. They lie in the elementary group by perfectness and the abelian isometry quotient. Acting trivially on the perpendicular complement, their order-three elements survive as well. This proves the commuting subgroup test in all these cases.

In characteristic three, linear dimension at least three contains the upper unitriangular group of order $q^3$ on three coordinates. Unitary dimension at least three contains the group of order $q^3$ on a hyperbolic pair with one perpendicular norm-one vector, using $x\in\mathbf F_{q^2}$ and $z+\bar z=-x\bar x$ as in [Unitary (1)](../../HighRank/balance/Unitary.md). In symplectic dimension at least six and the remaining orthogonal cases, use $\operatorname{SL}_3(q)$ on three hyperbolic pairs by the natural and contragredient actions, and again take the upper unitriangular group. The rank-two $B$ row at three is omitted.

At $q=2$ the linear rows start in dimension five. The first two coordinates give an order-three element and three others carry the perfect $\operatorname{SL}_3(2)$ by elementary commutators. In the unitary rows at two use diagonal norm-one cube roots on four coordinates with product one. The resulting order 27 survives scalar projection since a scalar cube root on four coordinates of product one is trivial. Symplectic dimension at least six gives three disjoint order-three blocks. For even-dimensional orthogonal spaces of dimension at least eight use three anisotropic binary planes and a remaining space of the required sign. Indeed a sum of two anisotropic planes is split, by the totally singular diagonal after identifying both forms with the norm on $\mathbf F_4$. Thus four pairs permit four anisotropic planes in the split case and three such planes with one hyperbolic pair in the nonsplit case, adjoining more hyperbolic pairs as needed. Each anisotropic plane has a rotation of order three inverted by its field involution, so these rotations lie in the derived isometry group and give order 27.

It remains to check linear dimension two and linear or unitary dimension three away from the cases just covered. In linear dimension two, defining characteristic three gives a Sylow subgroup of order $q$ by the ordered basis count. The only $q$ giving order nine is omitted. Otherwise the whole 3-part of $q(q^2-1)$ occurs in one cyclic torus, using the diagonal torus of order $q-1$ or the norm-one torus of order $q+1$.

In dimension three take $\epsilon=1$ for linear, $-1$ for unitary. The determinant-one order is
$$
                       q^3(q^2-1)(q^3-\epsilon).
$$
In the linear case count bases and divide by $q-1$. In the unitary case let $a_j$ be the number of vectors of norm one in dimension $j$. Each nonzero norm occurs equally often. Separating the last coordinate, and counting the $q+1$ choices for each nonzero required norm on this coordinate, gives $a_j=(q+1)q^{2j-2}-q a_{j-1}$ with $a_1=q+1$. Multiply $a_3a_2a_1$ and divide by $q+1$ for determinant. If $q\equiv-\epsilon\bmod3$, all of the 3-part occurs in a cyclic torus of the two-dimensional determinant-one group. Its image is still a cyclic Sylow subgroup.

Suppose $q\equiv\epsilon\bmod3$ and choose a primitive cube root $\omega$ in the coefficient field, of norm one in the unitary case. On a basis $e_i$, indices modulo three, use
$$
         D e_i=\omega^i e_i,\qquad T e_i=e_{i+1}.
$$
The matrices have determinant one and commute projectively, giving a plane in the simple quotient by independence modulo scalars. Use the Fourier matrix $A=(\omega^{ij})_{0\le i,j\le2}$. In the unitary case rescale by a scalar of norm $1/3$, since $A^* A=3I$. In either case the resulting matrix has fourth power scalar by $A^2 e_i=3e_{-i}$ before rescaling. Its determinant modulo cubes in the multiplicative group, respectively the norm-one group, therefore has order dividing four as well as three. A further scalar makes the determinant one. There is a second matrix in the same determinant-one group obtained by conjugating this representative by the diagonal $B e_i=\omega^{i(i-1)/2}e_i$.

Conjugation $x\mapsto A x A^{-1}$ sends $(D,T)$ to $(T^{-1},D)$, and conjugation by $B$ fixes $D$ and sends $T$ to $TD$. Thus the two available actions on exponent columns are $J_0$ and $U J_0 U^{-1}$, where
$$
          J_0=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
          \qquad U=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
$$
The first cycles the four signed basis vectors. The second sends the first basis vector to $(-1,-1)$, whose four translates under $J_0$ are the four vectors with both entries nonzero. Hence the normalizer is transitive on the eight nonidentity elements, a contradiction.

## 3. The other eleven Lie rows

Use [RootMatrices §§1–3](../../HighRank/outer/RootMatrices.md) and [FixedCells §§1–4,6](../../HighRank/outer/FixedCells.md) on the specified letters and fixed groups. We detail where the derived group enters.

In untwisted $E_6,E_7,E_8,F_4$ take three commuting rank-one groups. In the $E$ diagrams use nodes $0,1,5$, pairwise nonadjacent. In $F_4$ use long roots
$$
                       e_1+e_2,\ e_1-e_2,\ e_3-e_4 .
$$
These have no sum or difference among the roots, so all signed letters across pairs commute by the grading of the brackets in RootMatrices §3, first over the rationals and then by the integral polynomial identities. The same reasoning applies to the selected $E$ nodes. These root groups lie in $H'$ by FixedCells §4 and conjugating with reflection words in $H$. Each rank-one image has a noncentral element of order three. To see this, for $q>3$ use the elementary simplicity of $\operatorname{PSL}_2(q)$ from [Overgroups §5](../../B7/Overgroups.md), by its doubly transitive action, solvable stabilizer and perfectness. Any nontrivial representation of $\operatorname{SL}_2(q)$ has central kernel, since otherwise the kernel covers the projective group and the image is abelian. The same reasoning applied modulo the center of the nonabelian image shows that the chosen nonscalar order-three matrix is noncentral there. At $q=3$ take a positive letter and its noncommuting opposite. At $q=2$ the two order-two letters are distinct because opposite triangular groups intersect trivially. Their product has order three and is inverted by either one. In each case use the rank-one matrices in RootMatrices §2 and the distinction of the upper and lower directions. The three elements are independent even modulo $Z(H')$, since commuting with each rank-one group tests its own exponent separately.

In $\,{}^2 E_6$ use the orbit $\{0,5\}$ and the singleton $1$. They give commuting groups from $\operatorname{SL}_2(q^2)$ and $\operatorname{SL}_2(q)$ respectively. For the former use the two commuting simple copies with parameters $t,t^q$ and the corresponding opposite letters. The images are nontrivial by triangular uniqueness, and all these letters lie in $H'$ by FixedCells §4. The first image is perfect even at $q=2$. The preceding noncentrality argument now gives the commuting subgroup test.

In $G_2,{}^3 D_4$ and the two half $F_4$ rows use the following cell counts. The respective two step sizes are $a,b$ and there are $2d$ steps to the longest cell.

| Rows | $a$ | $b$ | $d$ |
|---|---:|---:|---:|
| $G_2$ | $q$ | $q$ | 3 |
| $\,{}^3 D_4$ | $q$ | $q^3$ | 3 |
| $\,{}^2 F_4$ and Tits | $q$ | $q^2$ | 4 |

These are the dihedral reflection calculations in RootMatrices §1 and FixedCells §§2–3,6. The step counts depend only on the diagram permutation, also for $q>2$. Summing the two alternating words at each interior length and the endpoint terms gives the degree
$$
                        (1+a)(1+b)\sum_{j=0}^{d-1}(ab)^j.
$$
This divides $|F|$ by transitivity on the same chamber set after passing to $H'/Z(H')$, including both reserved cases at two by FixedCells §6. If $q\equiv-1\bmod3$ the first two rows give three factors divisible by three. In the last row the sum has factor $1+q^3=(1+q)(1-q+q^2)$, divisible by nine, in addition to $1+a$. These cover all half $F_4$ indices. In characteristic three the first two rows have $U_0$ embedded of order $(ab)^d$, divisible by 27. The half $G_2$ row is also in characteristic three, with unipotent order $q^3$ by its parameter layers in FixedCells §3.

For $q\equiv1\bmod3$ in the first two rows the degree is divisible by three. A plane in the stabilizer is supplied by cube roots on the two orbit tori, which lie in $H'$ by FixedCells §4. Indeed on the two positive simple directions the exponents of these torus actions have matrix with diagonal entries $2,2$ and off-diagonal entries $-1,-3$ in some order. For triality use the same cube root on the three outer nodes, which is fixed under field powering. The determinant is one, so no nontrivial member of this plane is central in $H'$. This gives order divisible by 27 again.

The half $B_2$ row has order $q^2(q^2+1)(q-1)$ prime to three, by the explicit comparison and perfectness in [ThreePrime §2](../../HighRank/three/ThreePrime.md).

## 4. The signed lists

Use [SporadicRank §§1–3](../../B6/SporadicRank.md) on the supplied tag-3 witness. The four diagram arguments give elementary 27 in entries $19,20,24,25$. The ten matrix arguments give elementary 81 at $10,13,14,15,16,17,18,21,22,23$, and the three commuting registers in §3 give elementary 27 at entry $7$. In each matrix calculation, evaluation of the supplied transition derivations yields a homomorphism onto the generated image by induction along the signed words. A nontrivial image thus identifies the supplied simple table with that image. This is only the input direction of [Table L](../T29/Catalogue.md).

Here are the order tests needed in seven other entries. In the fifth row a subgroup already suffices.

| Index | Order used | Source of finite check |
|---:|---:|---|
| 1 | 95040 | [SmallActors §1](../../B6/SmallActors.md) |
| 4 | 244823040 | same |
| 5 | 175560 | [SmallActors §2](../../B6/SmallActors.md) |
| 6 | 604800 | [SmallActors §1](../../B6/SmallActors.md) |
| 8 | 501397585920 | [J4 §2](../../HighRank/quasithin/J4.md), subgroup $K$ |
| 11 | 4030387200 | [Held §§1–2](../../B6/Held.md) |
| 12 | 145926144000 | [BinaryActors §1](../../B6/BinaryActors.md) |

All are multiples of 27 except index five, where nine does not divide the full order. The checks are by the orbit lengths in stabilizer chains, or full enumeration at index five. In the subgroup test one needs only the paired orbit computation for the twelve basis rows, not the index of $K$.

For the four remaining rows [Nine.mjs](Nine.mjs) gives short words exhibiting a transitive action, using [the literal signed lists](../../Shared/catalogue_data/words.json) and [the B5 tuples](../../B5/eights.json), with index zero from [SmallActors §2](../../B6/SmallActors.md). The two generators are $a,b$ in order with capitals denoting inversion. The following entries $u,v,h$ are words, with $h$ absent except at index two.

| Index | $u$ | $v$ | $m$ | $h$ | Images in order |
|---:|---|---|---:|---|---|
| 0 | baaBBBabA | ABAB | 1 | | $(1,4)$ |
| 2 | BabAba | BABABABAbA | 1 | abbbabAABBAA | $(1,6),(8,7)$ |
| 3 | bbaba | abab | 2 | | $(1,5)$ |
| 9 | abbaBababbab | Babbababa | 2 | | $(1,5)$ |

After checking the generator inverses, noncommutation and all relators by [the tuple routine](../../B5/tuple.mjs), put $t=u^4$, except $t=u^2$ at index two. Use $z^g=g^{-1}zg$. Verify that $t$ is an involution and that
$$
                       x=(t t^v)^m,\qquad y=x^u
$$
commute and have cube one. The nine products $x^i y^j$ for $0\le i,j\le2$ are distinct. Give them labels $3i+j$. The final column records the labels of the images of $x,y$ under conjugation by $u$, and by $h$ when present. In particular the actions preserve this plane. Closing label 3 under these one or two permutations yields all eight nonzero labels in every row. This contradicts hypothesis 2 by Sylow conjugacy. The script also rejects the zero-length replacement for $v$, the replacement of $h$ by $u$ at index two, and adjoining the relator $a$ to each list.

## 5. Transfer

The argument uses a supplied index and a relabelling, or the actual representative words and transitions in the last case. The models and fixed groups have the uniform finite constructions of the linked comparisons with the bounds of [v2](../../../../releases/cfsg-v2.0.0/cfsg.tex#L483-L497). The new tests use finite vector and matrix lists over fields of size at most $q^2$ beyond the bounded constructions there, subgroups and normalizers of the given table, and fixed rank-two orbit, cell and exponent calculations. For index zero in §4 the two permutations are explicitly encoded, for the others the given finite arrays and all products are checked on the literal relations. The finite calculations are closed tests, and transport along the supplied transitions is by bounded iteration on their lengths. Thus all deductions have primitive recursive traces in $I\Sigma_1$ under the arithmetic conventions of [Part I, Chapter 1](../../OddOrder/01-arithmetic.tex). The proposition uses the indexed input for $F$ alone.
