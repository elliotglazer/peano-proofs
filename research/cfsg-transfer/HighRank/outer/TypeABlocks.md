# Both block pairs at a support-four sign

## 1. Setting and assertion

Assume the hypotheses of [TypeAPair §1](TypeAPair.md), including the second alternative of TypeAFusion. In particular
$$
                \langle t,M_t\rangle=\langle t\rangle\times
                    A_n^\epsilon(q)\triangleleft X_t,\qquad
                C_{X_t}(M_t)=\langle t\rangle.                 \tag{1}
$$
Here $q=p^f$ is odd, $n=b+4\ge2052$, and $X_a=H_a/O_a$ for $H_a=C_G(a)$, $O_a=O_{2'}(H_a)$. Use $\pi_a$ for this projection.

Let $r$ range over involutions of $H_t$ projecting to a four-coordinate sign in $M_t$. When several signs are used we require commuting lifts of signs in a common basis, orthonormal in the unitary case. Distinct supports in this note are either disjoint or meet in precisely two coordinates. These relations are preserved by the semilinear or dual action at (1). All lifts with a given simultaneous image are conjugate via the odd kernel, by Sylow. If one lift $r$ is prescribed, make this choice inside $F_r=C_G(t,r)$ using its surjection onto $C_{X_t}(r)$ with odd kernel.

By TypeAPair, $X_r$ has two components over $A_b^\epsilon(q)$ interchanged by $t$. Write $A_r$ for their product. We prove that it also has two components over $A_4^\epsilon(q)$ interchanged by $t$, with product $B_r$, and
$$
                    A_r,\ B_r\ \triangleleft X_r .             \tag{2}
$$
We use $A_r,B_r$ only for these products, reserving a field and sign argument for the simple group notation. Write $A_r^+,A_r^-$ and $B_r^+,B_r^-$ for the members, with no choice of ordering required. The two special blocks of the fixed group at $t$ act diagonally on the corresponding pairs. Exact sign assertions are given in §5.

For a component here or below, an element **centralizes** it if it acts trivially on its simple quotient. This is equivalent to ordinary centralization whenever the component is preserved, by perfectness. All quotient comparisons first check preservation. We use the component and subnormality facts in [Components](../../B5/Components.md), in particular that distinct components commute and are centralized by a solvable normal subgroup. A component of an odd-core-free group has center of 2-power order.

## 2. The large pair and the two blocks of the fixed group

Write $C_r=C_{X_r}(t)$, and in $F_r$ take the perfect terminal lifts $D_{r,0}$ and $D_{r,1}$ of the special groups in $M_t$ on the $b$-block and the four-block, respectively. Each is obtained by taking the terminal derived group of the full preimage. The special groups are perfect, and their simple quotients have different orders. The two lifts are normal in $F_r$, since the corresponding subgroups at $t$ are normal in $C_{X_t}(r)$. They commute modulo $O(F_r)$. This last odd group maps onto $O(C_r)$ and onto $O(C_{X_t}(r))$ since both projections have odd kernel.

The nonabelian composition factors of $C_r$ are exactly
$$
                   A_b^\epsilon(q),\qquad A_4^\epsilon(q),
                     \quad\text{each once}.                   \tag{3}
$$
This follows at $t$ using (1), the scalar block description and solvable outer quotient. The image of $D_{r,0}$ in $X_r$ equals the diagonal
$$
          \Delta(A_r)=\{aa^t:a\in A_r^+\}
$$
by TypeAPair §4. On the simple quotient the identification with the complementary block is natural up to a semilinear or dual coordinate change. An odd normal subgroup of $C_r$ centralizes the diagonal since it is a component of $C_r$. Indeed the diagonal is normal in $C_{E(X_r)}(t)$ and this fixed subgroup is normal in $C_r$.

There are no other components of $X_r$ over $A_b^\epsilon(q)$. Another switched pair would contribute an additional copy to (3). On a $t$-stable such component, the fixed group maps onto a subgroup containing the derived group of the fixed simple quotient, by the central displacement test of [FixedGeneration §1](FixedGeneration.md). Each possible action, including the identity, supplies a simple factor of order strictly above $|A_4^\epsilon(q)|$. This follows from the linear and unitary rows in [TypeAFactors §3](TypeAFactors.md). A split block has dimension at least $b/2$, and each other large factor has defining-prime exponent at least $fb(b-2)/4$, whereas $|A_4^\epsilon(q)|\le q^{16}$. In the split case use $f\lfloor b/2\rfloor(\lfloor b/2\rfloor-1)/2$ instead. This factor occurs in $C_r$ because the fixed group in that component is normal in $C_{E(X_r)}(t)$, and it is additional to the switched diagonal since they commute with only central intersection. This contradicts (3), proving normality of $A_r$.

Every odd normal subgroup of $C_r$ therefore centralizes both members of $A_r$. It preserves them by odd order and centralizes their diagonal, which surjects projectively on each. The same holds for $\pi_r(D_{r,1})$. It cannot exchange the two members by perfectness and it centralizes the diagonal since its commutator with the diagonal lies in $O(C_r)$ and in the diagonal, whose odd core is trivial. In particular
$$
       \pi_r(D_{r,1})\le N_r:=C_{X_r}(A_r)\triangleleft X_r,
                        \qquad O(N_r)=1.                     \tag{4}
$$

## 3. The comparison across disjoint signs

Let $r,s$ have disjoint supports. Then $\pi_r(s)\in\Delta(A_r)$ by the complementary-block construction. On each simple quotient of $A_r$ it is the prescribed sign on four coordinates in that block. This follows by the simple quotient comparison or exactly by [TypeAFusion §4](TypeAFusion.md) using the pair commutators. Put
$$
        Y=H_r\cap H_s,\qquad Y_r=C_{X_r}(s),\qquad
        Y_s=C_{X_s}(r),\qquad \widehat Y=Y/O(Y).
$$
There are canonical identifications $Y_i/O(Y_i)=\widehat Y$ for $i=r,s$ since the maps are onto with odd kernel.

In each member of $A_s$ the centralizer of $r$ contains the two perfect natural blocks on the $r$-space and on the space of dimension $n-8$ outside both supports. These are components of $Y_s$. More precisely take the terminal derived group over each special block in that component. It lies in the fixed group by the unique $p$-lifts, and is perfect central over the projective simple group of the block. The centrality follows by commutation with the generating $p$-elements exactly as in TypeAFusion §3. Each such group is normal in $C_{A_s}(r)$, since inner actions from $A_s$ cannot exchange the unequal blocks or the two component coordinates. This centralizer is normal in $Y_s$ by (2) for $A_s$. Thus the components persist after quotient by $O(Y_s)$, losing at most central odd subgroups. Each of the two block pairs is switched by $t$.

Here is the detailed comparison of the block on the $r$-space. Put $F=H_t\cap Y$ and let $D_r^*$ be the terminal derived lift in $F$ of the special group in $M_t$ on that space. The map $F\to C_{X_t}(r,s)$ is onto by simultaneous lifting. Consequently $D_r^*$ maps onto the indicated special group with odd kernel, lies in $D_{s,0}$ and also in $D_{r,1}$. For either inclusion, use its image and the solvable quotient of the full preimage by the terminal derived group. In $X_s$ it is contained in the product of the two $r$-space components just found and reaches the simple quotient in each. Indeed $\pi_s(D_{s,0})$ is the diagonal, and its action on the two simple coordinates, identified by $t$, is that of the complementary special group at $t$ modulo its scalar center. A subgroup acting projectively in the indicated block lies in the lifted block times the scalar center of the whole component. For $D_r^*$ the central discrepancies disappear by perfectness. In $X_r$ the same $D_r^*$ centralizes $A_r$ by (4).

In $Y$ let $P$ be the terminal derived group of the preimage of the product of these two $r$-space components of $Y_s$. Then $P$ contains $D_r^*$, and $D_r^*$ normally generates $P$ inside $P$. For the second assertion, its image projects onto both simple quotients and commutation with the separate factors fills their product modulo the center. The remaining quotient would be solvable, since the kernel of $P\to Y_s$ is odd. Apply perfectness. Consequently $\pi_r(P)\le N_r$ by (4) and normality of $N_r$.

Since $s$ at $X_r$ lies in $A_r$, one has $N_r\le Y_r$ and
$$
                     O(Y_r)\cap N_r=1                         \tag{5}
$$
by $O(N_r)=1$. Thus $\pi_r(P)$ maps isomorphically into $\widehat Y$, where its image is the product of the two indicated components. They give actual components of $X_r$. Indeed the two factors are subnormal in $\widehat Y$. They lie in the isomorphic image of $N_r$ there, so they are subnormal in that image by intersecting the chains. Now use $N_r\triangleleft X_r$. These are the desired $B_r^+,B_r^-$. The action of $t$ switches them.

Their diagonal is precisely $\pi_r(D_{r,1})$. First $D_r^*$ maps projectively onto both coordinates in the diagonal identification, and is fixed by $t$. The fixed subgroup in a product of two interchanged components lies over the projective diagonal with central kernel, and its terminal derived group is $\Delta(B_r)=\{aa^t:a\in B_r^+\}$ by the same argument as for $A_r$. This gives $\pi_r(D_r^*)=\Delta(B_r)$. Finally $D_r^*\le D_{r,1}$ and $D_{r,1}$ is perfect normal with just one nonabelian composition factor. More explicitly $D_{r,1}=D_r^*(D_{r,1}\cap O_t)$ since $D_r^*$ has full image on the special block. The second factor maps to an odd normal subgroup of $C_r$. That subgroup preserves the diagonal just obtained and centralizes it, since the diagonal is a component of $C_r$. Consequently $\pi_r(D_{r,1})=\Delta(B_r)$ by perfectness and odd-order solvability.

## 4. Uniqueness of the small pair

By (3) no further pair can be switched by $t$. We check that no $t$-fixed component of $X_r$ over $A_4^\epsilon(q)$ can occur. In $C_r$ the common centralizer of the four components of $A_r B_r$ has cyclic Sylow 2-subgroups. Indeed lift such a Sylow subgroup through $F_r$ and project at $t$. Its action on both natural simple blocks is trivial, by the common identifications through $D_{r,0},D_{r,1}$. On $S_t$ the only such automorphisms are block scalars. To see this, the field action is detected by ratios of elementary parameters and the duality in the linear case cannot be inner on the block of dimension $b$, by the different actions on points and hyperplanes. In the unitary case use the faithful semilinear action on the simple block as in [Unitary §§1–3](../balance/Unitary.md). An ordinary projective transformation commuting with both blocks has scalar restrictions, by commutation with their elementary groups. This gives a cyclic group of ratios, with kernel at most $\langle t\rangle$ by (1). In the common centralizer **of both pairs memberwise** the kernel is trivial since $t$ interchanges both pairs and the projection kernel from $F_r$ at $t$ has odd image centralizing both pairs in $X_r$. The centralizer of just the diagonals can also contain $t$.

On the other hand if an extra component were fixed, its fixed group would centralize both pairs and have noncyclic Sylow 2-subgroups. For the last assertion take the simple quotient and use the fixed $p$-elements, which lift uniquely even if $p=3$. For identity or split action take the special group on a two-space in a block of size at least two, giving a faithful $\operatorname{SL}_2(q)$. In the nonsplit or dual case the fixed special group on two extension coordinates has at least the quotient $\operatorname{PSL}_2(q^2)$. For a fixed linear or unitary subfield group take a special two-space over that parameter. For an alternating form take a symplectic plane. For the symmetric form take a nondegenerate three-space. Up to scalar its form is the negative determinant on trace-zero two-by-two matrices, since both split off a hyperbolic plane and have one remaining line, with scalar adjustable. Conjugation by $\operatorname{SL}_2(q)$ supplies a $\operatorname{PSL}_2(q)$ there, fixing the remaining line, also after scalar extension to the unitary space in the symmetric fixed case. The conjugation kernel is scalar, the action is generated by unipotents and it lies in the required special group. All these rank-one groups have noncyclic Sylow 2-subgroups by the quaternion calculation in [FourAxes §1](FourAxes.md), including the quotient at $q=3$. This proves (2) and the independence of $B_r$ from the auxiliary $s$.

## 5. Exact actions and overlapping blocks

The comparison through $D_{r,0},D_{r,1}$ has two consequences.

First any even support sign on the complementary coordinates at $t$ projects in $X_r$ to a diagonal sign in $A_r$, and any even support sign within the four-block projects to one in $B_r$. Here and below the signs being compared are in $F_r$. Moreover either diagonal sign is $aa^t$ for a sign $a$ of order dividing two in the first component of its pair. This includes the full four-block sign $r$. Indeed the maps from each perfect lift to the natural block at $t$ and to the diagonal have odd kernels, and the simple coordinates are matched by a semilinear or dual change of basis. Repeat the two-quaternion-generator commutator of TypeAFusion §4 on each chosen pair. In a diagonal, representatives of the two generators can be taken as $xx^t$ with $x$ in the actual lifted rank-one group in the first component, since the component center is a 2-group. The resulting commutator has exactly the stated form. Taking the 2-part and correcting through the odd kernel at $t$ does not alter the image at $r$, because that kernel maps into $O(C_r)$, centralizing both pairs. This proves the assertion, with commuting pair signs in the same basis. In particular for supports meeting in two coordinates the sign at the other endpoint is the product of a two-coordinate sign in each diagonal. For any of the even intersections used here,
$$
                     \pi_r(s)\in A_r B_r.                     \tag{6}
$$
Both components of a sign, split into its part within $r$ and its part outside, may be lifted simultaneously through $F_r$ with the product equal to the prescribed $s$ by Sylow conjugacy.

Second, for distinct $s,w$ meeting in $j=0$ or $2$ positions, use the two large groups $A_s$ and $A_w$. The two natural components on the common complementary space of dimension $n-8+j$ in $C_{A_s}(w)$ and the corresponding two in $C_{A_w}(s)$ give **the same pair** in
$$
                        C_G(s,w)/O(C_G(s,w)).                 \tag{7}
$$
Indeed the subgroups on that common space are components as in §3, since the action in the large pair is a split sign on precisely $4-j$ positions. Take the terminal derived lift over the common natural special group inside $C_G(t,s,w)$. Its image lies in both paired products, projecting onto both simple coordinates on either side, by the same simple quotient and central correction argument as for $D_r^*$ in §3. Products of different components meet only centrally after removing their common factors. Thus the two pairs in (7) agree. When $s,w$ are disjoint, §3 also identifies the entire small pair $B_s$ with the corresponding smaller blocks of $A_w$ in (7).

In particular an element of $C_G(s,w)$ acting trivially on $A_w$ acts trivially on the common complementary components of $A_s$, and also on the whole of $B_s$ in the disjoint case. Here action means the action after the respective odd quotients. Indeed quotient by a normal odd subgroup removes at most central odd subgroups of these components and does not merge distinct simple coordinates. Thus preservation of the components and identity on their simple quotients both follow before that last quotient, and central displacements on a perfect group vanish.

These operations use the subgroups and coordinate spaces of TypeAPair and at most three simultaneous sign lifts at a time. All normal chains, terminal derived groups and component products are finite-table operations bounded as in [I.1](../../OddOrder/01-arithmetic.tex).
