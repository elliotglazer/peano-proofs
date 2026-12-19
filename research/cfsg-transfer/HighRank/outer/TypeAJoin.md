# Joining the two actual factors

## 1. The alternative that remains

Combine the hypotheses of [TypeAFusion](TypeAFusion.md), [TypeAPair](TypeAPair.md) and the two proper-section tests of [TypeANormalizer §2](TypeANormalizer.md). We prove that the second alternative of TypeAFusion is impossible. Thus if
$$
 \begin{gathered}
 G\text{ is finite nonabelian simple},\quad
 M_t\triangleleft X_t=H_t/O_t\text{ quasisimple},\quad
 M_t/Z(M_t)\cong A_n^\epsilon(q),\\
 q\text{ odd},\quad n\ge2052,\quad r_2(C_{X_t}(M_t))=1,
 \end{gathered}
$$
then, under the indicated tests, **every other conjugate of $t$ commuting with $t$ acts projectively on the large simple quotient by a sign of support one or two**. A sufficient uniform instance of the tests is maximal simple quotient order on components of the $X_a$ and the proper simple-section data with $B!<|A_{n-4}^\epsilon(q)|$ as in TypeAPair. This result is a fusion reduction. It does not presume that a natural group one dimension larger is the only possible outcome in the remaining case.

Suppose throughout the proof that the second alternative holds. Use [TypeATransfer (2)](TypeATransfer.md). In $H_t$ we now have a quasisimple lift $K$ of $S=M_t=A_n^\epsilon(q)$ with odd center, centralizing $O_t$. Every involution in $M_t$ therefore has a unique involution above it in $H_t$: any two lifts are conjugate by $O_t$ and one may be taken in $K$. Commuting involutions have commuting lifts by Sylow. In particular all the signs used below are actual canonical elements of $K$.

For any such support-four sign $r$, the terminal derived preimage $\Lambda_r$ of $A_rB_r$ centralizes $O_r$. Each of the four components in these two products has an actual quasisimple lift, namely the terminal derived group of its own preimage. These lifts lie in $\Lambda_r$, are perfect with central kernel to the given components, and commute across different members, since a commutator across them lies in the odd kernel centralizing both. More explicitly the displacement by an element of one group on another then gives a homomorphism from a perfect group into the central kernel. These assertions apply also if some component centers intersect. Write the large lifts as $L_r^+,L_r^-$ with the signs at first unordered. They are interchanged by $t$ by their intrinsic definition.

## 2. Restriction to common coordinates

By a coordinate block we mean a subspace with a specified complementary subspace, perpendicular in the unitary case. Disjoint blocks have zero product in both orders as projections onto their subspaces. For compatible blocks all the indicated decompositions are simultaneous. Write $K_U$ for the terminal derived preimage in $K$ of the special group on a block $U$ of dimension at least three. The group on a proper block is faithful even projectively and perfect. If $U$ is within the complement of $r$, use $L_{r,U}^\pm$ for the corresponding terminal derived lifts inside $L_r^\pm$, using the simple quotient identification on the diagonal in [TypeABlocks §2](TypeABlocks.md). Thus for a full complementary block these are $L_r^\pm$. They are perfect central extensions of the relevant special groups. In each occurrence central extension over a quasisimple group suffices here: the preimage of its center in a perfect central extension is central again by the displacement homomorphism. Restriction to a nested block is transitive, since in a perfect central extension a perfect subgroup covering the prescribed subgroup is the terminal derived preimage.

We have
$$
           \{xx^t:x\in L_{r,U}^+\}=K_U .                      \tag{1}
$$
For the whole complementary block both groups are the terminal derived preimage of $\Delta(A_r)$ in $C_G(t,r)$ under $\pi_r$. Indeed the left side is perfect and projects onto that diagonal. Its kernel in the full preimage is central on the left side since it is in $O_r$. Hence it is the terminal derived group there by odd-order solvability. On the other hand the terminal derived lift $D_{r,0}$ in TypeABlocks §2 equals $K_U$ by the same argument at $t$: the lift in $K$ centralizes $r$ by central displacement and centralizes $O_t$. It projects onto $\Delta(A_r)$ at $r$. It therefore agrees with the left side. The assertion for smaller blocks follows by restricting, using the matched simple quotient identifications. On a proper subblock of the complement the map to its natural simple-coordinate subgroup inside $A_{n-4}^\epsilon(q)$ specifies the lift up to central factors, which disappear by perfectness.

Suppose now $r,s$ are disjoint. Let $U$ be the common complement of dimension $n-8$. Then
$$
                     \{L_{r,U}^+,L_{r,U}^-\}
                    =\{L_{s,U}^+,L_{s,U}^-\} .               \tag{2}
$$
Each group on the left centralizes $s$, since the action is trivial on its projective simple coordinate by the sign calculation and any central displacements on the perfect group vanish. More explicitly $s\in K_{r^\perp}$, where $r^\perp$ denotes the stipulated complement even in the linear case. By (1) it acts by conjugation in the two quasisimple factors through the complementary sign there. Modulo the centers the common block operations commute with this sign. Thus the groups lie in $Y=C_G(r,s)$.

In $Y/O(Y)$ the two corresponding pairs of components coincide by [TypeABlocks (7)](TypeABlocks.md). The images of the actual groups in (2) are the full components concerned, since they are perfect lifts of the indicated block operations and the remaining kernel on the simple quotient is central. Each group in (2) is the terminal derived preimage in $Y$ of its own image. To see this for a left-hand group $L_0$, the image of $O(Y)$ at $r$ lies in $O(C_{X_r}(s))$, centralizing the corresponding block component there. Thus $[L_0,O(Y)]\le O_r$. Since $O_r$ centralizes $L_0$ the displacement homomorphism and perfectness give $[L_0,O(Y)]=1$. Now the full preimage is $L_0O(Y)$ with $O(Y)$ solvable. This proves the assertion and (2). It is important that a common image alone would not have identified the subgroups before this step.

After matching the two signs by (2) one has
$$
                         L_{r,T}^\pm=L_{s,T}^\pm              \tag{3}
$$
for every subblock $T$ of $U$ of dimension at least three. Indeed the maps to (1) are both $x\mapsto xx^t$ on the same common group, with central kernel since the two interchanged factors commute. The two prescribed perfect lifts of $K_T$ therefore agree. In particular the matches around a triple of pairwise disjoint support-four signs are consistent, by restricting to their common complement. Its perfect factors are nontrivial and cannot agree across opposite signs since the latter commute.

## 3. Global orientation and commutation

Any list of at most five support-four signs has a common disjoint sign, irrespective of the relative bases. For linear spaces let $U$ be the sum of their supports and $V$ the intersection of their designated complements. The first has dimension at most twenty and the second codimension at most twenty. Take a four-space in $V$ disjoint from $U$ and choose its complement containing $U$. In a unitary space choose a nonsingular four-space in the perpendicular complement of the sum. Its radical can cost at most the dimension of the sum, and diagonalization on the nondegenerate quotient gives the required subspace. The same argument permits two additional prescribed blocks of dimension three.

Orient the two labels at a base sign $r_0$. For any $r$ transport the labels via a sign disjoint from $r_0,r$. Two choices agree by taking one further sign disjoint from $r_0,r$ and both choices and using triangle consistency. This construction agrees with (2) along every edge of the disjointness relation by using one sign disjoint from both endpoints and the base. A consistent orientation is unique up to simultaneous reversal.

Define
$$
                   L^+=\langle L_r^+:r\text{ a sign}\rangle,
                  \qquad L^-=(L^+)^t,\qquad L=L^+ L^- .
$$
The two groups commute. Indeed each $L_r^\pm$ is generated by its subgroups on three-coordinate blocks by elementary generation in the simple quotient and perfectness. For any two such generating blocks with ambient labels $r,s$, choose a sign $u$ disjoint from both signs and both blocks. By (3) the two groups on these blocks, one carrying each label, lie in $L_u^+$ and $L_u^-$ respectively and commute. Thus $L$ is a group and $L^\pm$ are perfect commuting groups. The map
$$
                   L^+\longrightarrow K,\qquad x\longmapsto xx^t
$$
is now a homomorphism with image in $K$ by (1), and it is onto since the complementary blocks generate $K$. Its kernel is central in $L^+$ by commutation of the two groups. Hence $L^\pm$ are quasisimple with simple quotient $S$. Their product has just these two components, with only a possible central intersection. The sets of signs, disjoint pairs and actual lifted groups are transported by $H_t$, so $H_t$ normalizes $L$, allowing reversal of the orientation.

For any sign $s$ take a disjoint sign $r$. Inside $L_r^+$ choose an involution lifting the sign supplied in $A_r^+$ by TypeABlocks §5 for the $s$-space. This exists by the odd central kernel. Its product with its $t$-conjugate is $s$ by (1) and the unique involution lift there, or by the injective involution comparison through $O_r$ since the latter centralizes the lifts. Thus $t$ is conjugate to $ts$ inside $L\langle t\rangle$.

## 4. The last normalizer

Let $N=N_G(L)$. This is proper by simplicity since $L$ is nontrivial and has two commuting nonabelian factors. It satisfies (1) of TypeANormalizer by §3. In $Y=N/O(N)$ the images of $L^\pm$ are components. They are subnormal and quasisimple with nonabelian simple quotient $S$. They cannot coincide since they commute. Hence their images are exactly the two simple factors of $E(Y)$ there. In particular $Z(L)\le O(N)$, so $Z(L)$ has odd order. The kernel in $L$ to $E(Y)$ is central since its two projections modulo the component centers vanish.

If $a\in N\cap t^G$ then $a$ interchanges $L^+,L^-$ by TypeANormalizer. The actual diagonal $\{xx^a:x\in L^+\}$ equals the canonical lift $K^g$ at $a=t^g$. Indeed it is perfect and its image in $X_a$ is all of $M_a$ by TypeANormalizer §5, or directly by its size modulo its center, the odd kernel and the solvable outer quotient. The full preimage of $M_a$ is $K^g O_a$ with $O_a$ centralizing $K^g$, so its terminal derived subgroup is $K^g$. Any perfect subgroup covering $M_a$ lies in this subgroup and equals it by centrality of its kernel there.

Each sign at $a$ thus lies in $L$. In the two coordinates of $E(Y)$ it is a pair of signs of support four. The identifications on the simple quotient may be semilinear or dual but preserve this support. The sign is conjugate under $L$ to an original sign at $t$ since each coordinate can be matched independently and the lift through the odd center of $L$ is unique. At any such sign, the two actual large lifts used in (2) are intrinsic in its own centralizer by TypeABlocks and the terminal derived preimage construction. Hence both belong to $L$. Applying this to every sign at $a$ yields $L^g\le L$, and therefore equality by order.

Now a Sylow 2-subgroup $P$ of $N$ through $t$ has $N_G(P)\le N$, since $t^g\in N$ for every $g$ normalizing $P$. Thus $P$ is Sylow in $G$. The factor permutation in $N$ is nontrivial on every conjugate of $t$ in $N$ by TypeANormalizer. As in [TypeATransfer §5](TypeATransfer.md), transfer gives a nontrivial homomorphism from $G$ to a group of order two. This contradiction proves the assertion of §1.

The joins in §3 are subgroup closures in $G$. To make the orientation choices by bounded tests one may take the first available common sign in the table at each position. Each consistency test uses triangular overlaps and at most five signs, and every coordinate change is inside the finite field bounds of TypeAFactors. No enumeration of unbounded presentations of a covering group is required.
