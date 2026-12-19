# Local hypotheses and a common odd subgroup

## 1. Recognition theorem

Work in the common B5 domain of [PROJECT](PROJECT.md). Write $G$ for the nonabelian simple table, $H_i=C_G(i)$, $U_i=O_{2'}(H_i)$, $X_i=H_i/U_i$ and $\pi_i:H_i\to X_i$ for its involutions $i$. Let $S(V)=T(V)/Z(T(V))$ be as in [Blocks](Blocks.md), with $q=p^f$ odd. Assume

$$
 M_t\lhd X_t\ \text{quasisimple},\qquad M_t/Z(M_t)\simeq S(V),
 \qquad r_2(C_{X_t}(M_t))=1,                                 \tag{1}
$$

and the following dimensions.

| Natural space | Dimension $n$ |
|---|---:|
| Linear or Hermitian | $n\ge28$ |
| Alternating | $n\ge28$ even |
| Quadratic, either type | $n\ge37$ |

At each support-four sign $r$ at $t$ as in [Signs §1](Signs.md), require

$$
       |M/Z(M)|\le |S(V)|\quad
          \text{for every component }M\text{ of }X_r.          \tag{2}
$$

A maximum among simple component quotient orders at involutions suffices. No uniqueness among ties is needed. The proper-section witnesses in $K_C(G)$ are used only on simple sections of proper centralizers. We isolate the following further **sufficient** residual hypothesis.

**P.** For every simple quotient $J$ of a component of any $X_i$, at least one of the following alternatives holds.

* It has an alternating or Lie index.
* It has $v_p(|J|)<30$ at the indicated prime $p$.
* It embeds in a general linear group of degree at most 248 in characteristic two.

One may instead use the individual exclusions in the proof. No other prime test on a presentation is used here. See [README](README.md) for their status.

**Conclusion.** Under these hypotheses there is a space $D$ of the same kind, of dimension one or two, always two for alternating forms, such that

$$
                  G\simeq S(V\oplus D),
$$

preserving the field parameter. The sum is perpendicular in the formed cases, with $D$ nonsingular. The involution $t$ acts as the projective sign on $D$. The result includes the accepting catalogue list described in [Indices](Indices.md).

The proof starts here, continues in [Pairs](Pairs.md) and [Assembly](Assembly.md), and finishes in [Return](Return.md). We do **not** require an initial quasisimple lift at $t$ or at its neighboring signs. The group used for the matrix assembly is a quotient by one **common odd subgroup**. In particular it need not be simple. All returns to ambient centralizers below refer to $G$ itself.

## 2. The projective comparison at a sign

Throughout use the two homomorphisms

$$
 H_i\cap H_j\longrightarrow C_{X_i}(j),\qquad
 H_i\cap H_j\longrightarrow C_{X_j}(i)                         \tag{3}
$$

for commuting involutions, both onto with odd kernel by conjugacy of involution lifts. Dividing both targets by their odd cores gives the same quotient of the intersection by its odd core. Canonical lifts, namely terminal derived subgroups of preimages of components modulo odd cores, map onto corresponding canonical lifts. A lift is perfect, has odd kernel to the component by odd-order solvability, and is normalized by the odd core. Membership of a 2-element in the component modulo the odd core gives membership in the canonical lift, by odd index in that preimage. We use [LocalTransfer §§1–3](../../HighRank/outer/LocalTransfer.md), including its central 2-kernel on passage to a supporting simple coordinate in a group of odd core one.

For a sign $r$ at $t$ remove its four-space $R$ from $V$ to give $P=V_R$ of dimension $b=n-4$. In $M_t$ the perfect lift of the ordinary special group on $P$ is a component normal in $C_{X_t}(r)$. Indeed the two dimensions differ, the automorphisms preserve the two blocks or their corresponding dual decomposition, and central displacement on the perfect lift vanishes. It is still a component modulo the odd core there. By (3) the corresponding canonical image in $C_{X_r}(t)$ lies on one orbit of components under $t$ in $X_r$.

On a pair the canonical image is the perfect diagonal with both simple coordinates $S(P)$. On a singleton [Blocks](Blocks.md) and [T07, Exceptional §§1,6](../T07/Exceptional.md) give an ordinary natural block in an odd classical group. Indeed this test is at a **component modulo the odd core** of a fixed group, exactly the conclusion of T07 there. All source labels have $b\ge24$, so even the weaker exceptional rank exclusion in Blocks §5 suffices. The residual clauses of P exclude the label by Blocks §§2,5. The fixed-block image is an actual quasisimple subgroup of $C_{X_r}(t)$ by the terminal derived preimage through the central kernel. Its supporting orbit is unique by LocalTransfer. This conclusion is in the quotient $X_r$, before any lift across $U_r$.

In the singleton case the ambient coordinate must have the same family and parameter as $P$, with $t$ acting as a split sign or the identity. Here is the numerical check adapting [ClassicalCharts §3](../../HighRank/outer/ClassicalCharts.md) to $n=b+4$. The order of a linear or unitary projective simple group of degree $j$ at parameter $v$ lies between $v^{j^2-1}/(2j)$ and $v^{j^2}$. In symplectic and quadratic type the corresponding bounds are $v^u/16$ and $4v^u$, where $u=j(j+1)/2$ and $j(j-1)/2$ respectively. Use the products in [TypeAFactors §2](../../HighRank/outer/TypeAFactors.md). For a linear or Hermitian source the other rows of its §3 table would require type A of degree $b$ at $q^2$, type A of degree $2b$ at $\sqrt q$, or an alternating or quadratic host of degree $2b$ at $q$. Their orders are at least $q^{2b^2-b-2}/(16b)$. For a symplectic or quadratic source the other rows would require type A of degree $b$ at $q$, a formed host of degree $b$ at $q^2$, or one of degree $2b$ at $\sqrt q$. Their orders are at least $q^{b(b-1)-2}/(16b)$. Against the upper bounds $q^{(b+4)^2}$ and $4q^{(b+4)(b+5)/2}$ the respective exponent differences are

$$
             b^2-9b-18,\qquad (b^2-11b-24)/2.
$$

Both exceed $2b$ from $b=24$, and $3^{2b}>64b$. This contradicts (2). In the split row a larger ambient dimension than $n$ also violates (2), since even one step in the relevant exponent gains at least $n$ and the scalar divisors are covered by the same bounds. Thus the coordinate space is $P\oplus D$, $0\le c=\dim D\le4$. Choose this description by extending the semilinear comparison on $P$, pulling back the complementary form with the same field change and multiplier. In linear duality use the dual of the whole decomposition.

The supporting component or unordered pair is **intrinsic in $X_r$ by its simple label**. To see this, another orbit of that label under $t$ would supply an independent fixed component with a simple block of degree at least $b/2\ge12$ and parameter at least $\sqrt q$. For a singleton this follows from TypeAFactors §3 and perfect lifting through a central kernel. For a pair take the diagonal. The factor has a four and a quaternion eight by disjoint pair or positive-pair operations with spare coordinates. It also has order greater than $q^{32}$, by the least bound $q^{12\cdot11/4}/16$ if strengthened as follows at the smallest degree. For linear and unitary groups the degree at the lower endpoint $12$ occurs only at parameter at least $q$, in a split or doubled row from a host of degree at least $24$. For **every** family a parameter below $q$ can occur only on field descent, with the full host degree at least $24$. Thus the actual lower bounds are $q^{66}/16$ at degree at least 12 and parameter at least $q$, or $q^{138}/16$ on descent. At the other end of (3) the old four-block has ordinary order at most $q^{32}$. The quotient acting by outer automorphisms on the old simple group is solvable by the semilinear descriptions. Sections of the centralizer in (1) cannot have both a quaternion eight and a four, as in [Signs §3](Signs.md). Therefore the only possible such factor on that end is the single old large block. Distinct supporting orbits give different component factors modulo the odd core by LocalTransfer (3), a contradiction.

For three disjoint further four-signs $s_1,s_2,s_3$ on $P$ with simultaneous lifts at $t$ commuting with $r$, the images at $X_r$ are prescribed signs in the large block or diagonal products of matched prescribed signs in a pair. Here is the verification with the two odd kernels still present. In $H_t\cap H_r$ use the canonical subgroup over the common component of (3). It contains each lifted $s_j$ by the odd-index rule above. Its two images in (3) are the actual perfect lifts of the large block on the respective sides, using the diagonal in the paired case. Compute the quaternion commutators in this common subgroup. On both sides the simple block comparisons are natural up to duality and field changes, so central discrepancies disappear by [Signs §1](Signs.md). The 2-part of a commutator product is an involution with the stipulated images. To compare with the particular $s_j$, conjugate over its first image in the odd kernel. That kernel intersects the common subgroup in a normal odd subgroup. Its second image is central in the second quasisimple image, so no change occurs there. This proves the assertion including the chosen lifts. Conversely such simultaneous choices over any prescribed disjoint signs exist by Sylow lifting, keeping $r$ fixed by conjugacy in its odd fiber.

## 3. The odd subgroup at one occurrence

We give the argument also for the paired case. It uses [T06, C1–C3](../T06/Completion.md) and the four-intersection tests of [RootFrame §§2,4](../../HighRank/lifting/RootFrame.md) only in the alternating-free, non-line Lie cases specified below. The rank-five choice is the U construction of [T06, Frames](../T06/Frames.md). At the present dimensions we can avoid comparisons of a diagonal with a pure system and can treat the smaller binary witnesses separately.

Use an involution $a$ and one component of $X_a$ or a prescribed unordered pair, with the same natural label in dimension $h\ge24$ in the first three families, $h\ge33$ in quadratic type. The collection is invariant in $X_a$. In each coordinate choose four disjoint prescribed signs. In a pair take the products of corresponding signs. Denote the four resulting positions by $z_1,\ldots,z_4$. Lift them simultaneously to $H_a$ and put

$$
               E=\langle a,z_1,z_2,z_3,z_4\rangle .
$$

This group has rank five since every nonempty product of positions acts nontrivially on a simple coordinate, with unused space. In a pair we can lift the eight pure positions simultaneously, with $z_i$ the products, since they form an elementary group in $X_a$. After projecting to the direct simple coordinates independence is immediate. A first prescribed lift of the diagonal system can be retained by conjugacy in the odd kernel.

For a rank-three subgroup $A\le E$ put $D(A)=\bigcap_{f\in A^\#}U_f$. We prove the condition

$$
                  C_{D(A)}(b)\le U_b\qquad(b\in E-A).           \tag{4}
$$

Write $b=a^\epsilon\prod_{i\in I}z_i$. In a single coordinate use the sum of the four-spaces indexed by $I$ and its complement, calling them the negative and positive blocks. In a pair use this decomposition in each coordinate. A block of sufficient size supplies its perfect special lift in the corresponding component of $X_a$, centralizing $b$ by displacement. It is subnormal in $C_{X_a}(b)$ by restriction of a subnormal chain, allowing interchange of equal blocks. By (3) and LocalTransfer the corresponding canonical image lies in $E(X_b)$ and is on one orbit of components of $X_b$ under $a$. Each sign supported inside that block lies in this image by the odd-index rule. Any simple coordinate of $X_b$ receiving noncentral projection from the block thus has the block simple group as a **section**, and in the singleton case as the simple quotient of a canonical lift in the fixed group of an automorphism of order dividing two. The paired case gives the full simple group there. These facts do not require the odd kernel of the canonical image to be central.

There is a nonidentity $f\in A$ supported, up to the central element $b$ of $X_b$, just on blocks of the following dimensions.

* At $b=a$ take a nonidentity product of pure positions in $A$. The entire old coordinates are available.
* At $1\le |I|\le2$, intersect $A$ with the space generated by $b$ and the positions outside $I$. Its dimension is at least $3-|I|$. Since $b\notin A$, a nonidentity member uses at least one outside position. The corresponding positive blocks have dimension at least $h-8$.
* At $3\le |I|\le4$ take a nonidentity member of $A\cap\langle z_1,\ldots,z_4\rangle$. All used negative blocks have dimension at least 12, and a used positive block has dimension at least $h-12$.

Thus all contributing nonquadratic blocks have dimension at least 12. A quadratic block is either a split twelve-space, a split sixteen-space or has dimension at least 21. A split twelve-space has $p$-valuation $30f$ in its simple order. It cannot occur as a section in binary degree at most 248 by [Binary](Binary.md) at three, and by [Blocks §2](Blocks.md) and Orders §5 at $q\ge5$. The same binary exclusion for the other blocks follows from the exponent-six construction in Blocks. Their defining valuations are at least 36. This is where the strict bound in P is used.

Suppose the image $y$ of an element of $C_{D(A)}(b)$ in $X_b$ is nontrivial. It lies in every odd core $O(C_{X_b}(v))$ for $v\in A^\#$ by (3). The member $f$ just obtained lies in $Z(X_b)E(X_b)$ after projection. By T06 C3 some component not centralized by $y$ has faithful $A$-action on its simple quotient $J$. The allowance of a central factor in $f$ does not affect the proof. It centralizes $O_2(X_b)$ and its nontrivial action on any faithful coordinate is inner from a member of the layer. The central-kernel argument in RootFrame §2 puts the induced odd element in the intersection of the odd cores of the centralizers of a four containing $f$, in an intermediate group $J\le J^*\le\operatorname{Aut}(J)$.

Some contributing block projects noncentrally to $J$ by the nontrivial action of $f$. The alternating and projective-line alternatives are impossible by [Blocks §§2–4](Blocks.md) applied to the fixed-group factor just described, including identity action for a paired orbit. Alternatively for the line use the dihedral Sylow 2-subgroup in odd characteristic and the nondefining characteristic degree bound in characteristic two. P and the just-checked exclusions leave only the other Lie indices. For those the four-intersection conclusion of RootFrame §4 gives $y^*=1$ on $J$, a contradiction. Thus (4) holds. No sporadic automorphism or four-centralizer test is used.

By T06 C1 with $k=3$,

$$
 W(E)=\langle D(A): A\le E,\ \dim A=3\rangle
$$

is odd and **any rank-four subspace of $E$ suffices** in its generating formula. For clarity the argument descends from dimension three by assigning to each smaller $B$ the group generated by its already defined one-dimensional enlargements. On $E/B$ their fixed-group inclusions hold first by (4), then by the preceding level's fixed-group equalities. The complement to $B$ acts, and [OddSpan §1](../../B4/OddSpan.md) applies on eights, adjoining adjacent eights by equality on a common four. Hyperplane generation of odd groups gives the rank-four assertion. It also gives normalization by $U_a$, since that group is generated by its fixed subgroups for hyperplanes through $a$, each normalizing all corresponding generators.

## 4. Independence, normalization and displacement

For the fixed component or pair this is one group $W_a$, normalized by $H_a$. Here are the details needed when both coordinates are active. Changes of lift of $E$ in an odd fiber do not matter by the preceding normalization. Any change retaining three positions on both coordinates gives a common rank-four subgroup with $a$, after the same odd correction. Ordered decompositions are conjugate in each special group, with determinant and spinor corrections in the spare subspace. The group is generated by $p$-elements supported on at most one of the four small blocks and the spare subspace. In linear or unitary type move a missing coordinate through a spare coordinate using signed exchanges and use elementary or special plane operations. In symplectic type do this with hyperbolic pairs. In quadratic type take a hyperbolic pair $e,f$ in the spare subspace. The line radical operations $T_e(v),T_f(v)$ in [FixedGeneration §3](../../HighRank/outer/FixedGeneration.md) add their vector parameters, so the available subspaces supply all of them. These generate the special group by that argument, or by the elementary generators in [B5, Orthogonal §1](../../B5/Orthogonal.md). Each supported generator has a unique $p$-lift in the quasisimple coordinate and fixes the three remaining signs. Thus the resulting group is invariant under conjugation in either coordinate separately. Choices of sign on one block can also be changed retaining the other three positions. This proves independence. The normalizer sends such configurations to such configurations by [Signs §1](Signs.md), including a possible interchange, so $H_a$ normalizes $W_a$.

Let $K_i$ be the canonical lift in $H_a$ over one chosen coordinate. For a pure sign $e$ in that coordinate in position $j$ use a simultaneous lift with the system as above. We claim

$$
                          [U_a,K_i]\le W_a.                    \tag{5}
$$

Take a hyperplane $B\le E$ containing $a$ and let $A$ be any three-space in $B$ on which the $j$th position vanishes. For each $b\in A^\#$ different from $a$, use (3) at $a,b$. The sign $e$ lies in the canonical image over the positive block in $C_{X_b}(a)$, of dimension at least $h-12$, since at most three positions were used. This image is **quasisimple**. Indeed on one supporting coordinate its fixed component has a natural classical block by [Blocks](Blocks.md), [T07, Exceptional](../T07/Exceptional.md) and P at source dimension at least 12 or 21 respectively. The quasisimple lift through a central 2-kernel follows from LocalTransfer (3). A swapped pair gives an actual diagonal directly. Thus the image of $C_{U_a}(b)$, normal odd in the fixed group in $X_b$, centralizes this image. We obtain

$$
                  [C_{U_a}(B),e]\le D(A)\le W_a .
$$

The condition at $a$ is automatic because $U_a\lhd H_a$. Hyperplane generation now gives $[U_a,e]\le W_a$ by normalization. The pure sign belongs to $K_i$ by odd index and normally generates $K_i$, since its image in the quasisimple coordinate is noncentral and the remaining odd perfect quotient is trivial. Conjugating by $K_i$ proves (5). No comparison between diagonal and pure completions is needed.

## 5. The group for assembly

Use §§3–4 at $t$ and at every sign $r$ of §2 with the indicated single coordinate or pair at $r$. In the latter case use the **diagonal** positions. In $H_t$ use $r$ and three disjoint further positions $s_1,s_2,s_3$. Their common rank-four subgroup maps in $X_r$ to $r$ and the three matched positions by §2. Complete to a system at $r$ by choosing one more disjoint four-space, separately in each coordinate if necessary. The spare dimensions suffice. By odd conjugacy retain the prescribed common lift. Consequently $W_t=W_r$ by the rank-four generating formula. Write

$$
              W=W_t,\quad N=N_G(W),\quad Q=O_{2'}(N),\quad Y=N/Q.
$$

Allow $W=1$ and $N=G$. The groups $H_t,H_r$ all lie in $N$. At each of these involutions $i$ there is a canonical identification

$$
                  X_i=C_Y(iQ)/O_{2'}(C_Y(iQ))                 \tag{6}
$$

since $C_N(i)=H_i$ maps onto $C_Y(iQ)$ with odd kernel. The image in $Y$ of each selected canonical lift at these involutions is now quasisimple and centralizes the odd core in (6), by (5) and $W\le Q$. The kernel over its component in $X_i$ is central odd, since it is the intersection with the image of $U_i$. A 2-subgroup at such a component lifts through this kernel, and each involution over a specified one in the component is unique in $C_Y(iQ)$ since the conjugacy correction from that odd core centralizes the lift. Two involutions in $N$ with the same image in $Y$ are conjugate by $Q$.

Use $K$ for the actual quasisimple group at $tQ$ in $Y$ and $L_r$ or $L_r^\pm$ for those at $rQ$. In $Y$ suppress the bars on these involutions only when the ambient group is stated. The quasisimple groups at an image of $r$ are intrinsic by their labels in (6). The identifications in §2 now yield actual equalities in $Y$,

$$
            K_{V_R}=(L_r)_{V_R}\qquad\text{or}\qquad
            K_{V_R}=\{zz^t:z\in L_r^+\}.                       \tag{7}
$$

Here a subscript on a block means the perfect terminal derived lift. To verify the equalities take the two projections (3) in $Y$. The block lift or diagonal on the right is fixed by $t$, covers the component identified on the left in §2 and centralizes the odd kernel of that projection. Both are therefore the terminal derived subgroup of the same preimage. Explicitly a perfect subgroup covering the component and centralizing the kernel, with their product the whole preimage, is its terminal derived group since the kernel is solvable. This argument allows intersections of centers in the diagonal case. Natural projective coordinates in (7) agree on the old block, so restrictions to smaller perfect subblocks and the prescribed signs agree by perfectness and the commutator comparison of Signs §1.

The singleton alternative has $c>0$. Otherwise $t$ centralizes $L_r=K_{V_R}$. Take the common sign from Signs §3 at a commuting conjugate $x$. The conjugator carrying $t$ to $x$ belongs to $H_r\le N$. Thus in $Y$ it preserves the intrinsic $L_r$, forcing $x$ to centralize $K_{V_R}$, contrary to the nontrivial restriction in Signs §3. The case and extra dimension are constant for the signs by $H_t$-conjugacy. This proves the stated restriction before any assumption of simplicity of $Y$.

## 6. Transfer bounds

A frame uses the anchor and at most eight pure signs at one time, their products, and hyperplanes in a binary five-space. The two odd-core identifications use the actual subgroup tables of the given $G$. For $g=|G|$ all masks are below $2^g$, chains have at most $g$ strict steps and automorphisms of a section can be listed among at most $g!$ permutations. The support trees in (3) here have only a single orbit identification at a time. The larger auxiliary fields and matrices are those of Blocks, Signs, Binary and the cited finite-table arguments. These calculations use [I.1](../../OddOrder/01-arithmetic.tex). Even when $N=G$ no witness for $Y$ or for $G$ is used. The only catalogue applications throughout this note concern $J$ with upper term inside an $H_i<G$.
