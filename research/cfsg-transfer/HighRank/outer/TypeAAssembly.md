# Assembly of the large special group

## 1. A finite relation lemma

We first work exclusively with ordinary matrices. Let $W$ be a linear or a Hermitian space of dimension $h\ge3$, over the respective fields of [TypeACharts](TypeACharts.md), $q$ odd. Use $T(W)$ for its special group. A block includes its chosen complement, perpendicular in the formed case. To say $P$ is inside $B$ means that its space is contained in $B$ and its designated complement contains $B^\perp$.

Use as letters the elements of $T(P)$, for all three-dimensional blocks $P$, acting by identity on their complements. Include the block in the label. These generate $T(W)$. In linear coordinates use elementary elimination. In unitary coordinates clear a unit column by special plane operations as in [FixedGeneration §6](FixedGeneration.md). When there are at least three nonzero entries, some two have norms of nonzero sum since the characteristic is odd. With just two the total norm suffices. Each such pair can be cleared to one entry, and a final plane adjusts position and phase. These arguments give generation even with respect to a fixed basis, orthonormal in the unitary case.

**Lemma.** Assign group elements to the letters, in any finite target group. Suppose all identity words in the ordinary matrices whose letters are inside one block of dimension at most $40$ evaluate to identity in the target. Then the assignment induces a homomorphism on $T(W)$. In the hypothesis it suffices to test words of length at most $4D+4$, where
$$
                           D=q^{2\cdot40^2}.
$$

For any fixed block of dimension at most $40$, every element generated inside has a word of length at most $D$ there by subgroup growth in its matrix table, including inverse letters as ordinary letters. The empty word represents identity. Testing a representative followed by one letter against the representative of the product uses at most $2D+1$ letters with the inverse convention. The latter convention holds by the length-two tests. This proves the bounded assertion about the local tests.

We use two elementary dimension estimates. A list of blocks of total dimension $j$ is inside a single block of dimension at most $2j$. In the linear case take the sum $P$ of the spaces and the intersection $Q$ of the complements. A complement to $P\cap Q$ in $Q$ is disjoint from $P$ and has codimension at most $2j$. Choose a complementary block containing $P$. In the unitary case complete a basis of the radical of the sum by dual partners orthogonal to its nondegenerate part. The resulting space is nondegenerate and has dimension at most $2j$. Either containing block can be enlarged to any available dimension by shrinking its complement.

To prove the lemma use induction in $h$, with the assertion immediate for $h\le40$. In the linear case let a state be a vector and covector $(v,\lambda)$ with $\lambda(v)=1$, taking the dual action on the covector. In the unitary case take a vector of norm one. Each state specifies a one-dimensional block including its complement. Use right actions, and fix a base state $o$. For each state $y$ choose an element $s_y$ carrying $o$ to $y$, supported on a block of dimension at most four containing both state blocks. Indeed apply the dimension estimate and enlarge to at least three if needed. Map adapted bases and correct the determinant on the remaining coordinates in that block. Express $s_y$ by letters in that block, taking the empty word at $o$.

For a letter $g$ consider
$$
                       s_y g s_{yg}^{-1}.                    \tag{1}
$$
This fixes $o$. Its displayed letters and the state block of $o$ lie in a common block of dimension at most $2(4+3+4+1)=24$, enlarged to at least four. On that block the stabilizer of $o$ acts by the identity on the first line and the full special group on its chosen complement. This uses the covector as well as the vector in the linear case. Thus (1) can be replaced by a word on that complement of length at most $D$, by the local tests. For an identity word track the successive states starting at $o$, inserting (1) for each letter. The intermediate sections cancel and the final state is $o$. The result is an identity word on the whole complement of the base state. All its local tests hold by restriction, so induction completes the proof.

For the arithmetic use only words needed to check the homomorphism table. Choose representatives of length at most $D_h=q^{2h^2}$ and test multiplication by one letter. The reductions just given have at most $h$ successive levels and each level multiplies word length by at most $4D+4$, counting sections and replacements. Lists of length $(2D_h+1)(4D+4)^h$ suffice, or one may check all starting words through length $2D_h+1$ by this same descent. There is no induction on a statement quantifying over unbounded presentations.

## 2. Applying the relation lemma

Retain $V,\widehat V,V_r,m=n+a,L_r$ and the compatible identifications of [TypeACharts §§3–5](TypeACharts.md). Put
$$
                   J=\langle L_r: r\text{ a support-four sign at }t\rangle .
$$
In particular $J$ is perfect. For any prescribed list of blocks in $\widehat V$ of total dimension at most $60$, one can find a support-four block $R$ in $V$ disjoint from all of them, with $V_r$ containing the listed blocks. In the linear case choose $R$ in the intersection of $V$ with their stipulated complements, disjoint from the sum of their projections to $V$ along $E$. Choose its complement in $V$ containing that sum. Each of the codimension and the forbidden dimension is at most $60$. In the formed case take a nonsingular four-space perpendicular in $V$ to that sum. Its radical loss is at most $60$, leaving ample dimension.

For a three-block $P$ in $\widehat V$ choose any such $r$ disjoint from $P$ and take the terminal derived lift in $L_r$ of its special group. Write it $J_P$. This actual subgroup and its homomorphism onto $T(P)$ are independent of the sign. For disjoint choices this is (7) and the last assertion of TypeACharts §5. For two arbitrary choices take a third sign disjoint from both and $P$. Thus for a letter on $P$ we can take one representative in $J_P$ to be used in every chart containing $P$.

The kernel of $J_P\to T(P)$ lies in $Z(J)$. Its image in any containing projective chart is trivial since the group on a proper block is faithful projectively. For any other three-block $P'$ choose a single chart containing both. The kernel therefore commutes with $J_{P'}$. These groups generate $J$, since the three-block groups inside $L_r$ generate that group modulo its center by §1, hence generate all of it by perfectness. The same argument applies to the product representing any identity relation inside a block of dimension at most $40$. For each $P'$ use one chart containing that whole block and $P'$, in which the relation is an ordinary matrix identity modulo the center. The product is central in $J$.

Consequently §1 gives a surjective homomorphism
$$
                    T(\widehat V)\longrightarrow J/Z(J).       \tag{2}
$$
The image is nontrivial since $L_r$ is nonabelian. The kernel is central by simplicity of the projective group and perfectness of the special group. The target is centerless since a central displacement on a perfect group is trivial. Thus the kernel is exactly the scalar center and
$$
                  J/Z(J)\cong A_m^\epsilon(q).                \tag{3}
$$
Under (3) each $L_r$ induces precisely the special group on $V_r$ acting by identity on $R$. In detail, its image is that group by the three-block generators. The quotient of that image on its projective simple space agrees with the chosen projective chart on the generators and hence on $L_r$. This consistency applies also to $K$ on $V$, since the old three-block groups are covered by (4) of TypeACharts. In particular $K\le J$.

## 3. The central kernel

Write $N=N_G(J)$. Since $H_t$ preserves the old support-four signs and transports the intrinsically specified $L_r$, it normalizes $J$. On (3) the involution $t$ acts by the sign on $E$. Indeed it acts this way on each projective chart, and its action on the ordinary special subgroup on $V_r$ is determined by that projective action since this subgroup is perfect. These subgroups generate. In particular $t$ does not centralize $J$.

We have
$$
                   |C_G(J)|\text{ odd},\qquad |Z(J)|\text{ odd}.       \tag{4}
$$
Otherwise the action of $t$ on the even centralizer has an even number of fixed points by counting pairs. Its fixed group contains an involution $z$. Since $z$ centralizes $K$ it maps into $C_{X_t}(M_t)$, where the image of $t$ is central and the 2-rank is one. Thus $z\in tO_t$. In the direct product $\langle t\rangle O_t$ the only involution is $t$, contrary to its action.

The old signs are support-four signs on $\widehat V$. For example for $r$ on $R$ use both the subgroup on $V$ and that on $V_s$ for an old sign $s$ disjoint from $r$. The projective restrictions of $r$ are the prescribed signs in both by TypeACharts §2 and (4) there. Hence the scalars off $R$ agree on their large common complement and the full projective matrix is the required sign. By (4) every support-four involution on $\widehat V$ has a unique involution lift in $J$. We call all of them signs in $J$. They form one conjugacy class in $J$ by the usual basis change with determinant correction.

## 4. The normalizers of signs

For any sign $r$ in $J$, transport $L_r$ by $J$-conjugation from the original construction. This is well defined and is intrinsic in $H_r$, since $X_r$ has a unique component of the label $A_{m-4}^\epsilon(q)$ by TypeACharts §3. Thus $L_r$ is normal in $H_r$. It is the perfect lift in $J$ of the special subgroup on the complementary $(m-4)$-space under (3). This follows from (3) on the original charts and transitivity of the terminal derived lift. In particular all signs in $J$ disjoint from $r$ belong to $L_r$. For this last assertion lift the ordinary sign matrix through the odd kernel in $L_r$ using (4).

For any two disjoint signs $r,s$ in $J$,
$$
                            J=\langle L_r,L_s\rangle .         \tag{5}
$$
Indeed take coordinates adapted to both blocks and their common complement, orthonormal if necessary. The corresponding special subgroups generate all the two-coordinate special groups in (3). For a pair separated across the two removed blocks, move one coordinate through a spare position in the common complement by a signed exchange in one subgroup and use the other for the new pair. This proves generation modulo $Z(J)$ and hence equality by perfectness.

For $g\in H_r$ the involution $s^g\in L_r$ has the same support on the projective simple quotient of $L_r$ as $s$ by the semilinear and dual descriptions. For precision the actual action on the ordinary special subgroup on $V_r$ also preserves the small sign, with no insertion of a scalar on the whole block. Indeed the action on that matrix group induced by a semilinear or dual map lifting the projective action agrees on the perfect $L_r$ with the projection after conjugation by $g$, since both maps have the same projective image on each element and differ by a scalar homomorphism. This argument only needs the two maps from $L_r$ to the special matrix group and does not assume $g$ preserves $Z(J)$. It follows that $s^g$ is a sign in $J$ disjoint from $r$. Adjust $g$ by an element of $L_r$ to fix $s$, using (4) and determinant correction on the complement. It now normalizes $L_r$ and $L_s$, giving
$$
                  H_r\le N\quad\text{for every sign }r\text{ in }J.
                                                                    \tag{6}
$$
As all the signs are conjugate under $J$, (6) has the further consequence
$$
 r,\ r^g\text{ both signs in }J\quad\Longrightarrow\quad g\in N.
                                                                    \tag{7}
$$

All choices in §§2–4 are finite-table choices. In addition to the word bounds of §1 one uses at most the matrices on $\widehat V$, the projections to their blocks and the subgroups and quotients of the ambient finite table. The proof produces the homomorphism (2) by images of bounded representatives, so it does not require a table for an unknown abstract group defined by generators and relations.
