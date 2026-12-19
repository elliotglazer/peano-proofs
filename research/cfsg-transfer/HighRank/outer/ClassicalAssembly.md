# Assembling a larger classical group

## 1. Coordinate compatibility

By [ClassicalCharts §§4–5](ClassicalCharts.md) and [ClassicalPairs](ClassicalPairs.md) only the single supporting component remains, with $1\le c\le16$. Keep
$$
             \widehat V=V\oplus D,\quad m=n+c,\qquad
             W_r=V_R\oplus D
$$
for a prescribed sign $r$ on $R$ at $t$. There is an actual quasisimple $L_r\triangleleft H_r$ with projective quotient $S(W_r)$, matching the old $K_{V_R}$ as in (6) of ClassicalCharts. The action of $t$ is the sign on $D$ on this quotient. The perfect lifts on all blocks of dimension at least eight inside $V_R$ match as actual subgroups.

If $r,s$ are disjoint signs, then $s$ belongs to $L_r$ and is its prescribed sign on $S$, with $S$ denoting its sixteen-block. Indeed it is in $K_{V_R}$ and the comparison on ordinary subblocks of ClassicalCharts §2 applies. Put $W_{rs}=W_r\cap W_s$. We claim
$$
                       (L_r)_{W_{rs}}=(L_s)_{W_{rs}}.         \tag{1}
$$
Each is a component in $H_r\cap H_s$, by taking the fixed group on the complementary block in the normal $L_r$ or $L_s$. Both contain the nonabelian perfect $K_{W_{rs}\cap V}$, so distinctness would contradict commutation of components.

The transition on the projective simple quotient of (1) fixes pointwise the old special block on $P=W_{rs}\cap V$. Its matrix has the unique normalized form
$$
                              I_P\oplus h,\quad h\in I(D),     \tag{2}
$$
where $I(D)$ denotes the full isometry group of the chosen form on $D$, or the general linear group if unformed. For linear and unitary spaces this is exactly the argument of [TypeACharts §5](TypeACharts.md). In the remaining cases the automorphisms in these dimensions are projective semilinear similitudes, by the natural automorphism descriptions in [NaturalSections §2](../lifting/NaturalSections.md). A representative centralizes the ordinary special operations on $P$, since scalar displacement on their perfect group vanishes. Thus it preserves the moving subspace $P$ and its perpendicular complement $D$. Indeed the common fixed space on $P$ is zero and the images of differences from identity span $P$, by the elementary generators. On $P$ the restriction is scalar by faithfulness of the natural semilinear action modulo scalars. For example in the symplectic case it preserves every transvection line, and in the orthogonal case every singular line. A totally isotropic plane already detects a nontrivial field exponent by its line parameters. The linear centralizer is scalar by hyperbolic coordinate operations, including the operations through residual vectors of [FixedGeneration §3](FixedGeneration.md) in the orthogonal case. Dividing by the common scalar leaves multiplier one and gives (2).

For three disjoint signs restrict (1) further to the common complement in $\widehat V$. The transition preserves this complement and its prescribed removed blocks by (2). Transitivity of perfect restriction, followed by uniqueness of the normalization on the old space, shows that the three maps $h$ compose to identity. We may therefore choose extra coordinates to make every transition identity. Use one base sign and intermediate disjoint signs as in [ClassicalPairs §1](ClassicalPairs.md), now transporting isometries instead of labels. This uses only triangles and the existence of a common sign disjoint from at most four signs. Even if the same sixteen-block should initially have different lift labels, the comparison works through such intermediate signs.

Consequently on any block $B$ inside $W_{rs}$ of dimension at least eight, the two lifts agree as actual subgroups and induce the same projective coordinates. If $B$ is proper in $W_{rs}$ their homomorphisms onto the ordinary special group on $B$ agree as well. They are the same up to a map to block scalars which vanishes on the perfect subgroup.

## 2. Relations in dimension at most 56

We record the matrix argument uniformly. In an ordinary classical special group $T(W)$ of dimension $d\ge8$, use the elements on nondegenerate eight-blocks as letters, using arbitrary direct decompositions in the unformed case. Each letter belongs to the special group of its own block. These generate by the elementary operations in ClassicalPairs §1. A relation can be tested in a block whenever all its letter blocks are inside that block, including compatibility of their specified complements.

Every map to a finite group taking all identity relations in blocks of dimension at most $56$ to identity induces a homomorphism on $T(W)$. It suffices to take these local relations of length at most $4A+4$, where $A=q^{2\cdot56^2}$. As in [TypeAAssembly §1](TypeAAssembly.md), all elements of any such local matrix group have representatives of length at most $A$, and testing multiplication by one letter on these representatives suffices.

To prove the assertion by dimension descent, the base covers $d\le56$. A list of blocks of total dimension $j$ lies in a block of dimension at most $2j$, by taking the sum and completing its radical by dual partners, or in the linear case taking a complement to the intersection of the sum with the common complementary subspace as in TypeAAssembly. Use the following states and their associated blocks.

* For linear spaces take a vector and covector paired to one, specifying the line and its complement.
* For unitary spaces take a unit vector.
* For symplectic spaces take an ordered hyperbolic pair.
* For orthogonal spaces take a vector of a fixed nonzero norm, choosing the norm of a base vector.

Map the base state $o$ to each state $y$ by an element $s_y$ supported on an eight-block containing the two state blocks. The dimension estimate gives such a block, extending by a nondegenerate space of the required dimension using a diagonal or hyperbolic basis. Extend adapted frames in the block and correct determinants on spare coordinates. In orthogonal type match by reflections as in FixedGeneration §3, and adjust both determinant and spinor sign by the two norm classes of reflections perpendicular to the destination vector. Its complement in the eight-block has dimension seven. This gives special group membership by [TypeAFactors §2](TypeAFactors.md). Take $s_o=1$.

For a letter $g$ with right actions replace
$$
                            s_y g s_{yg}^{-1}                  \tag{3}
$$
by a word fixing the base state through operations on its complement. Indeed the three letter blocks and the base state block lie in a common block of dimension at most $2(8+8+8+2)=52$, enlarged to at least twelve if needed. The stabilizer of the base state in the special group there is the full special group on its complement. In orthogonal type the restriction has the same determinant and spinor sign, by decomposing the restriction into reflections in the complement. In linear type the covector eliminates the shear part of the stabilizer. Thus the replacement uses only local relations, with the complement of dimension at least eight. Tracking states along an identity word cancels the inserted transports. It gives an identity word in one or two fewer dimensions, where the local tests hold by restriction. This proves the assertion.

To apply the argument arithmetically take only tests on representatives of length at most $q^{2d^2}$ and products by one letter, as for the local bound. During descent one can use the length bound $(2q^{2d^2}+1)(4A+4)^d$, since there are at most $d$ descent levels and each replacement has length at most $A$ in its local complement. This argument requires no decision procedure for relations in an abstract presentation.

## 3. The larger group

Set $J=\langle L_r:r\rangle$, a perfect group. Every list of blocks in $\widehat V$ of total dimension at most $64$ belongs to a chart $W_r$, with $R$ disjoint from the list and lying in $V$. In a formed space take the projections to $V$ along $D$, and then a hyperbolic sixteen-space perpendicular to their sum in $V$, possible by $n-128\ge32$. In a linear space take a sixteen-space in $V$ and in all the specified complements disjoint from the sum of the projections. Take its complement in $V$ containing that sum.

Thus every eight-block $B$ in $\widehat V$ has a well-defined perfect lift $J_B$ in $J$ with a compatible surjection onto $T(B)$, by taking any chart containing $B$. Indeed for disjoint sign choices use (1) with the coordinate agreement at the end of §1. For any two choices take a third sign disjoint from both and from $B$. The $J_B$ generate $J$, since the ones in each chart generate that group modulo its center and hence fill it by perfectness.

Take a representative of each letter in $J_B$ for its specified block. The kernel of $J_B\to T(B)$ is central in $J$: to see it commutes with any $J_{B'}$ take a chart containing both, where that kernel projects trivially. More generally every identity word in a block of dimension at most $56$ represents a central element of $J$. Compare with each generating eight-block in a chart containing that block and the whole local relation, using $56+8=64$. The word projects to identity there. Consequently §2 supplies a surjection
$$
                            T(\widehat V)\to J/Z(J).
$$
The kernel is central since the projective group is simple, the source is perfect and the image is nontrivial. The kernel is the full scalar center because $J/Z(J)$ is centerless by perfectness. Thus
$$
                            J/Z(J)=S(\widehat V).              \tag{4}
$$
In this identification, each $L_r$ has image the ordinary special group on $W_r$, and the further projection on its projective space gives exactly the specified chart. These assertions hold on its generating eight-blocks and hence on the group. Likewise $K$ is contained in $J$, with this same compatibility on $V$, by using the old generating eight-blocks and (6) of ClassicalCharts.

Let $N=N_G(J)$. Then $H_t\le N$ since it transports the intrinsic groups $L_r$ among themselves. On (4) the involution $t$ acts by the sign on $D$. This holds on the projective charts. Hence on each ordinary special subgroup it holds by central displacement, and these generate. In particular $t$ does not centralize $J$ since $c>0$. As in [ClassicalPairs §2](ClassicalPairs.md), any involution of $C_G(J)$ fixed by $t$ would equal $t$. Therefore
$$
                     |C_G(J)|\text{ odd},\qquad |Z(J)|\text{ odd}.
                                                                  \tag{5}
$$

The prescribed original signs project in (4) to the ordinary support-sixteen signs on their blocks. This follows from their membership in the old perfect lifts on their own sixteen-blocks, using the commuting quaternion products on those blocks and the matrix comparison on eight-block generators. Equivalently, restrict simultaneously to $V$ and to $W_s$ for a disjoint $s$. These restrictions give the specified projective signs on both by §1. Ordinary representatives preserve the decompositions, and their scalars off the sign agree on the common residual space. Thus their projective matrix on $\widehat V$ is the required sign. In (4) all signs on hyperbolic or ordinary sixteen-blocks are conjugate, by moving ordered bases with the corrections in ClassicalCharts §2. By (5) their unique involution lifts in $J$ therefore form one $J$-class. Call these the signs of $J$.

## 4. Whole centralizers of signs

Transport $L_r$ from the old signs to all the signs of $J$ by $J$-conjugacy. Each $L_r$ remains normal in $H_r$ and intrinsically characterized by the label of its projective quotient by ClassicalCharts §4. It is exactly the perfect lift in $J$ of the special group on the complement of the sign, by (4) and perfectness. Disjoint signs of $J$ lie in this subgroup by (5).

If $r,s$ are disjoint signs in $J$, then
$$
                         J=\langle L_r,L_s\rangle.            \tag{6}
$$
For linear and unitary spaces use two-coordinate operations and move a missing pair into a complementary block by a signed exchange through a spare coordinate. For symplectic and orthogonal spaces one may use a singular pair $e,f$ in the common residual space. In the orthogonal case both groups supply the transformations with axis $e$ or $f$ and vector parameters in their respective complements of this pair. Their parameters add to every possible parameter, so [FixedGeneration §3](FixedGeneration.md) gives generation on the projective group. In the symplectic case use hyperbolic bases with signed exchanges on the positive coordinates and inverse transpose on their partners. The two complementary blocks supply full special operations on each pair and, by moving a pair through a spare pair, all operations on two pairs. These generate by [B5 Generators §4](../../B5/Generators.md). Perfectness now gives (6).

For $g\in H_r$ take a disjoint sign $s$ in $J$. Its image $s^g$ lies in $L_r$ and is again a sign in $J$ disjoint from $r$. To verify this on the ordinary special block, compare the map from $L_r$ to that block after conjugation by $g$ with the original map followed by the semilinear or dual map lifting the induced projective automorphism. The two maps agree projectively, so their scalar discrepancy vanishes by perfectness. This comparison does not require $g$ to preserve the center of $J$. Hyperbolic sixteen-spaces are preserved by the coordinate descriptions, and by (5) there is no further ambiguity in lifting. By the corresponding comparison in $L_r$, adjust $g$ by an element of $L_r$ to fix $s$, using transitivity on these spaces by its special group. Now $g$ after adjustment normalizes both intrinsic groups and hence $J$ by (6). We have proved
$$
       H_r\le N,\qquad
       r,\ r^g\text{ signs in }J\quad\Longrightarrow\quad g\in N .    \tag{7}
$$
The second conclusion uses conjugacy by $J$.

All tables used in this construction are bounded by the original group, the matrix fields of ClassicalCharts and the new matrix space of size at most $q^{2(n+16)^2}$. Besides the explicit word bounds of §2 one uses only finitely many block choices at once, with the consistency tests of §1 involving triangles and one common auxiliary sign.
