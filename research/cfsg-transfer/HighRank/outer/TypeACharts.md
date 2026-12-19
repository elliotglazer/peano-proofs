# Large type A through complementary blocks

## 1. Recognition statement

Let $G$ be finite nonabelian simple. For an involution $u$ write
$$
 H_u=C_G(u),\quad O_u=O_{2'}(H_u),\quad
 \pi_u:H_u\longrightarrow X_u=H_u/O_u .
$$
As before, the same letter can denote an involution in a subgroup of $H_u$ and its image in $X_u$. A component is a subnormal quasisimple subgroup. Write $A_d^\epsilon(q)$ for the simple linear or unitary group of natural dimension $d$ according as $\epsilon=+$ or $-$.

Fix a multiple $\ell$ of four, $\ell\ge4096$, and put $d_0=128\ell$. Use the following hypotheses.

1. Every nonabelian simple section of a proper subgroup is alternating, has an indexed Lie model, or has order at most $2^{\ell/8}$. On the residual rows one may instead use exactly the two tests of [NaturalSections §5](../lifting/NaturalSections.md).
2. At one involution $t$ there is a normal quasisimple subgroup $M_t$ of $X_t$ such that
$$
 S_t=M_t/Z(M_t)\cong A_n^\epsilon(q),\qquad
 q=p^f\text{ odd},\qquad n\ge2d_0+12,\qquad
 r_2(C_{X_t}(M_t))=1.                                      \tag{1}
$$
3. The order of the simple quotient of each component of each $X_u$ is at most $|S_t|$. It suffices to have this bound at the canonical support-four signs at $t$ defined below.

**Theorem.** For $x\ne t$ in $H_t\cap t^G$ take its support as a projective sign on $S_t$, using the smaller of the two eigenspace dimensions. Such elements exist, have this description and have support one or two. Let $a$ be the greatest of these supports. Then
$$
                         G\cong A_{n+a}^\epsilon(q).           \tag{2}
$$
Under the isomorphism $t$ acts by the sign on the $a$ extra coordinates. In particular the resulting projective sign belongs to the simple group. This last condition need not be assumed in advance.

The hypotheses specify where a maximum and a rank-one condition enter. Neither the solvability of $H_t$ modulo its large component nor the structure of the odd kernel of a centralizer is assumed. In the proof use [TypeAAssembly](TypeAAssembly.md) and [TypeARecognition](TypeARecognition.md) after this note. The index conversion for the conclusion is [III.15](../../RankTwo/15-indices.tex).

The existence and support assertion is [TypeAJoin §1](TypeAJoin.md) with [TypeAFusion §1](TypeAFusion.md). To check the slight change of numerical hypotheses, the residual order condition $B!<|A_{n-4}^\epsilon(q)|$ in the sufficient version of TypeAJoin is used only to exclude an outer section and a fixed-group factor of dimensions $n-4,n$, as specified in [TypeAPair §1](TypeAPair.md) and [TypeANormalizer §2](TypeANormalizer.md). These exclusions follow from hypothesis 1 by NaturalSections §§1,5 since $n-4\ge\ell$. For example with the order bound, a list of at most $\ell/8$ generators gives the automorphism group bound $2^{(\ell/8)^2}$, strictly less than $2^{(n-4)^2/16}$. The order comparison of [TypeAFactors §1](TypeAFactors.md) uses the same exclusion for residual rows and otherwise applies verbatim. In particular hypothesis 3 applies to the second alternative of TypeAFusion if it arises. No maximum on the simple quotients of arbitrary proper overgroups is required.

## 2. Conventions on actual lifts

Use a natural space $V$ for $S_t$. A block $U$ is a summand with a specified complement, perpendicular for a unitary form. Disjointness means each summand lies in the other's specified complement. Denote the complement by $U^\perp$ also for linear spaces, with that convention. Put $T(U)=\operatorname{SL}(U)$ in the linear case and $\operatorname{SU}(U)$ in the unitary case, acting as the identity off $U$.

By [ClassicalLift §1](../lifting/ClassicalLift.md), the terminal derived subgroup $K$ of $\pi_t^{-1}(M_t)$ is quasisimple, centralizes $O_t$ and is normal in $H_t$. Its kernel over $M_t$ is central odd. In particular an involution in $M_t$ has a unique involution above it in $H_t$. There is one in $K$ by Sylow and the conjugacy correction from the odd kernel centralizes $K$. Commuting families of such involutions lift as commuting families. For any block $U$ of dimension at least three let $K_U$ be the terminal derived preimage in $K$ of the natural special group on $U$ inside $S_t$. In a perfect central extension a perfect subgroup covering a prescribed perfect subgroup is this terminal derived preimage, by adjoining the central kernel. Thus restriction to nested blocks is transitive. The same conventions apply to other quasisimple groups with specified projective action.

The pair signs of [TypeAFusion §2](TypeAFusion.md) in $M_t$ are actual involutions, obtained as commutators in the faithfully lifted two-coordinate groups, including $q=3$. Even sign products satisfy the symmetric difference rule, independent of basis in a prescribed block and its complement. Use their unique involution lifts to $K$. In particular the sign $r$ on a four-block $R$ determines $R$ and $U=R^\perp$ by the two eigenspaces, since $n>8$. These signs form a single $K$-class preserved by $H_t$. In all occurrences of a semilinear or dual change of coordinates the whole decomposition is transported, taking the dual decomposition in the dual case.

We will compare special subgroups through projective simple identifications. For clarity, a sign on an even proper summand inside a larger special block can be tested by expressing it as a product of commutators of quaternion pairs on coordinate planes, as in TypeAFusion §4. Take the two arguments in the larger perfect lift. In the simple quotient an isomorphism acts naturally up to semilinearity and duality. Any discrepancies between lifts of the same projective arguments are central in that perfect lift, so they disappear in the commutator. The product yields exactly the corresponding canonical sign in each of the odd-core-free images. In the original groups take the 2-part of this product, which has order two if its image is an involution with odd kernel. This justifies comparisons without an assertion about universal covering groups or unique $p$-lifts through an odd kernel.

## 3. A single large component at a four-block

Fix $r$ as in §2. Put $U=R^\perp$, $b=n-4$, $F=H_t\cap H_r$. Both maps
$$
                  F\to C_{X_t}(r),\qquad F\to C_{X_r}(t)       \tag{3}
$$
are onto with odd kernels by Sylow conjugacy in the inverse image of the relevant cyclic group. The subgroup $K_U$ centralizes $r$ by central displacement on the perfect group. It is normal in $F$, since the dimensions $4,b$ differ and every automorphism at $t$ respects the two blocks or their duals. Its image $D=\pi_r(K_U)$ is normal quasisimple in $C_{X_r}(t)$, with simple quotient $A_b^\epsilon(q)$. Its image after dividing that centralizer by the odd core is still a component. Conversely $D$ is the terminal derived preimage of the latter component, since the odd core centralizes $D$ by the component rules and is solvable by I.

Apply [NaturalSections §3](../lifting/NaturalSections.md) in $X_r$. The group $D$ is on a single $t$-orbit of components. If this is an interchanged pair $A,A^t$, then $D=\{zz^t:z\in A\}$ with both simple quotients $A_b^\epsilon(q)$. Choose a support-four sign $w$ on a block in $U$. Then in $X_r$
$$
                         \pi_r(w)=zz^t
$$
for the corresponding canonical support-four involution $z$ in $A$. Indeed $Z(A)$ is a 2-group since $O(X_r)=1$. Apply §2 to the commutators on the two planes of $w$, in the diagonal using the images of the commutators in $A$. This matches the involutions through the common perfect group $K_U$ and kills any scalar ambiguity in the diagonal. Thus $t^z=t\pi_r(w)$ in $X_r$, giving $t\sim_{H_r}tw$ by odd lifting. But $tw$ acts on $S_t$ as a sign of support four, contrary to §1.

There is therefore a single supporting component $M_r$. By hypothesis 3 and TypeAFactors §1 its projective simple space has dimension $b+c$, type $\epsilon$ and parameter $q$, with $0\le c\le4$. The action of $t$ on that space is a sign on a complementary $c$-block, allowing the identity at $c=0$. The group $D$ is the terminal derived lift of the large $b$-block.

The component $M_r$ is the unique component in $X_r$ with this simple quotient and hence is normal. To verify uniqueness, recall the factor test of TypeAFusion §3. By (3), apart from the natural $b$-block the only possible composition factor of $C_{X_r}(t)$ containing both a quaternion group of order eight and a four is the simple quotient of the four-block. Indeed the outside action on $S_t$ is solvable, and sections of subgroups of $C_{X_t}(M_t)$ cannot have both. Any further $t$-orbit with the same large simple quotient as $M_r$ would contribute a second large such factor, either on a diagonal or on a fixed classical block of dimension at least $(b+c)/2$ by NaturalSections §4. These components of $C_{X_r}(t)$ are distinct and commuting because the orbits are disjoint. The new factor is too large to be the four-block. Explicitly for the linear and unitary ambient rows with field $q=p^f$ in TypeAFusion §4, the defining-prime exponent of one fixed factor is at least $f(b-2)^2/16$, while the four-block gives $6f$. In a split case take the larger block. All these large factors contain the two required subgroups by TypeAFusion §3.

Since $b\ge2d_0+8$, the terminal derived preimage $L_r$ of $M_r$ in $H_r$ is quasisimple, normal in $H_r$ and centralizes $O_r$ by ClassicalLift. The preceding characterization determines $L_r$ at $r$ intrinsically by the label $A_{b+c}^\epsilon(q)$. Its projective simple coordinates may be chosen so that the $b$-block is the given $U$ and
$$
                    (L_r)_U=K_U                              \tag{4}
$$
as actual subgroups of $G$, with agreement on the simple quotient of this subgroup.

Indeed the terminal derived preimage of $D$ in $L_r$ centralizes $t$. Its image is fixed there, so displacement lies in the central kernel and vanishes on the perfect preimage. This group centralizes $O_r$, and is therefore also the terminal derived group over $D$ in $F$ by (3) and odd-order solvability. The group $K_U$ is perfect and covers $D$, so is contained in this terminal group. As the kernel there is central it must equal it. The simple identification can be chosen as claimed because any isomorphism of the two large type-A quotients is semilinear projective, allowing duality for the linear group. Extend the coordinate adjustment over the extra $c$ dimensions with the same field automorphism, the same dual convention and, in the unitary case, the same multiplier by surjectivity of norm. Formula (4) applies also on every subblock of $U$ of dimension at least three by restriction. All support-four signs on these subblocks agree as actual involutions by §2.

## 4. Exactly $a$ extra dimensions

Take $x$ as in §1 of largest support $a$. Conjugating by $K$ arrange the support inside $U$, with $R$ in its specified complement. The induced sign fixes $r$ at $t$ by the canonical construction, so $x$ centralizes the actual involution $r$. At the commuting conjugates $t,x$, [TypeAFusion §§3–4](TypeAFusion.md) gives matching large special blocks of dimension $n-a$ and exact comparison of their canonical signs. The sign $r$ is in the large block at $t$. It follows that it is a canonical support-four sign at $x$ as well. In detail the commutator product in the common perfect subgroup gives an involution with the given image at $t$ and a canonical image at $x$. At $t$ the lift is unique by §2, so that involution is $r$. Applying a conjugation from $t$ to $x$ and correcting its effect on $r$ by $K^g$ at $x=t^g$ gives
$$
                             t\sim_{H_r}x.                    \tag{5}
$$

On $L_r/Z(L_r)$, therefore, $x$ acts as a sign of support $c$, since $H_r$ preserves $L_r$. It acts on the $b$-block by the sign of support $a$ by (4). In the identity case this is impossible. Otherwise $x$ preserves the two unequal eigenspaces of $t$, and a sign of support $c$ on the full space has smaller support at most $c$ on such a restriction. Hence $a\le c$.

Conversely take in $M_r$ the product $h$ of signed exchanges pairing the $c$ extra coordinates with $c$ different coordinates in $U$. Use the special two-dimensional lifts of TypeAFusion §2 in $M_r$. The action of $t$ inverts each signed exchange there because it changes sign on just one of the two coordinates. Thus
$$
                      t^h=t h^2,\qquad [t,t^h]=1
                              \quad\text{in }X_r .
$$
The square $h^2$ is the product of disjoint pair signs. In particular $t^h$ has order two and its action on the $b$-block is the sign on the $c$ selected coordinates in $U$. Lift $t^h$ using the second map in (3) to an involution $y$ in $F$. It is conjugate to $t$ in $H_r$ by the odd kernel, and differs from $t$ by its action on $K_U/Z(K_U)$ in (4). In $H_t$ its sign on $S_t$ has support at most $a$ and preserves the decomposition at $r$. Restriction to $U$ gives $c\le a$. This proves
$$
                   c=a,\qquad L_r/Z(L_r)\cong A_{n+a-4}^\epsilon(q).
                                                                    \tag{6}
$$
In particular at every support-four sign the intrinsic label specifying $L_r$ is the same.

## 5. Agreement on overlaps

Set $m=n+a$ and take one fixed additional space $E$ of dimension $a$, with a nondegenerate Hermitian form for the unitary case. Put $\widehat V=V\oplus E$, using perpendicular sum in the formed case. For a sign $r$ on $R$, put
$$
                         V_r=R^\perp\oplus E.
$$
Here $R^\perp$ is taken inside $V$. Choose a projective simple identification of $L_r$ with the special projective group on $V_r$ as in (4). In all these identifications the action of $t$ is the sign on $E$.

Suppose $r,s$ are disjoint signs with blocks $R,S$, and write $V_{rs}=V_r\cap V_s$. In $L_r$ the involution $s$ is the canonical sign on $S$ by (4). The perfect lifted special group on $V_{rs}$ in $L_r$ is a component of $C_{L_r}(s)$ by the unequal block description and central displacement. Since $L_r\triangleleft H_r$, this is a component of $H_r\cap H_s$. The construction from $L_s$ gives another such component. Both contain the same nonabelian perfect lift $K_{V_{rs}\cap V}$ by (4) and restriction. Distinct components commute, so
$$
                      (L_r)_{V_{rs}}=(L_s)_{V_{rs}} .         \tag{7}
$$

The two identifications in (7), on the simple quotient of the common group, differ by a projective automorphism fixing the old projective block on $V_{rs}\cap V$ pointwise. It has a unique representative of the form
$$
                           I_{V_{rs}\cap V}\oplus b,
                 \qquad b\in \operatorname{GL}(E)
                     \ \text{or}\ \operatorname U(E).         \tag{8}
$$
Here are details. An automorphism normalizing the old special block preserves the old decomposition or takes its dual decomposition to it. The moving subspace is spanned by the images of $g-I$ for the natural special operations $g$ there, and its complement is their common fixed space. These are intrinsic on the prescribed matrix representatives, since a lift ambiguity to scalars vanishes on the perfect old block. The restriction to the old space cannot involve duality in the linear case, since duality interchanges line and hyperplane stabilizers there. A nontrivial field automorphism cannot induce the identity on this projective block by the faithful semilinear description in [Linear](../balance/Linear.md) and [Unitary](../balance/Unitary.md). Equivalently a map centralizing all special elements must fix all lines in the linear case, or all isotropic lines in the unitary case, by root groups. In the latter case vary the parameter on a totally isotropic plane to see that the field automorphism on the matrix field is trivial. A linear centralizer is scalar on the old space by the elementary special operations there. After normalizing that scalar to one the multiplier in the unitary case is one. This proves (8).

For three pairwise disjoint signs, restrict the transitions to the further common summand. Restriction makes sense as actual subgroups by (7), since each transition (8) preserves all the remaining old summands and the extra space. The further common subgroups are equal by transitivity of restriction. Thus the three transitions compose to identity on that smaller projective space. Uniqueness in (8) says the three $b$'s compose to identity. This includes any possible scalar on $E$.

We may now adjust the extra coordinates so that all the transitions are identity. Choose the adjustment at a base sign. To transport it to any sign go by one sign disjoint from both. Two choices give the same result by using a further sign disjoint from the base, the destination and both intermediate signs, and applying the triangle equality just proved. On any edge use one common intermediate sign for the endpoints and the base. The disjoint signs exist by [TypeAJoin §3](TypeAJoin.md). We obtain compatible projective charts on all the $V_r$. In particular for any block $P$ of dimension at least three inside $V_{rs}$ with the indicated complementary decomposition, its perfect lifts agree in $L_r,L_s$ and give the same projective coordinates on that block. If $P$ is proper in $V_{rs}$, they even induce the same homomorphism to $T(P)$, the ordinary special matrix group on $P$. Indeed these are the lifts of the same projective action, and their scalar ratio vanishes by perfectness.

## 6. Finite scope

All component comparisons use the original group and sections of centralizers. The extra coordinates cost a matrix field of order at most $q^2$ and tables of size at most $q^{2(n+2)^2}$ for full matrix spaces. Decompositions are specified by projections, and all overlap equalities are checked on at most five original signs. Choice of a connecting sign, coordinate map, conjugator or inverse image can always use the first available in the corresponding table. Terminal derived subgroups require at most the order of their ambient group in strict decreases. With the bounds of the linked proofs these are finite choices of the kind in [I.1](../../OddOrder/01-arithmetic.tex). No unbounded choice of a simple cover occurs.
