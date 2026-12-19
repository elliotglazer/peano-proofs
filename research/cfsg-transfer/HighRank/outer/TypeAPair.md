# The two components forced by a support-four translation

## 1. Result and hypotheses

Retain (1) of [TypeAFusion](TypeAFusion.md) at $t$. Write $n=b+4$, $b\ge2048$, and $J=A_b^\epsilon(q)$. Suppose the **second** alternative there holds. For the following step impose two local assumptions.

1. For every canonical support-four sign $v$ in that alternative, the simple quotient $S$ of each component of $X_v$ has $|S|\le |S_t|$.
2. Each such $S$ is alternating, is an indexed Lie model, or has order at most $B$ with $B!<|J|$.

The first holds under the maximum simple order in [Universal](../lifting/Universal.md). The second is the indicated use of proper-section data with a bounded residual list, as in [LargeAlternating §1](../lifting/LargeAlternating.md). If a presentation is used in place of a finite table, its name alone is not a proof of the bound. The actual tests on a residual $S$ needed here are that $J$ is not a section of $\operatorname{Out}(S)$ and that no $C_S(\theta)$ for $\theta^2=1$ has composition factor $J$.

At each $v$ write $X=X_v$ and $C=C_X(t)$. We prove that there are exactly two components on which the large complementary block of $C$ acts nontrivially. Both have simple quotient $J$, the involution $t$ interchanges them and $C$ preserves the pair. The actual large block in $C$ is their diagonal in the sense of §4. Moreover
$$
             Q_t=\langle t\rangle,\qquad Z(M_t)=1.                \tag{1}
$$
In particular $\langle t,M_t\rangle=\langle t\rangle\times S_t$ in $X_t$. This conclusion does not identify the part of $X_t$ acting by outer automorphisms, or remove $O_t$.

## 2. The complementary block in the fixed group

Fix $v$ and put $F=H_t\cap H_v$. It maps onto $C$ and onto $C_{X_t}(v)$, in each case with odd kernel. The projective action of $v$ on $S_t$ has block sizes $4,b$. In $C_{M_t}(v)$ take the terminal derived lift $L$ of the special group on the $b$-block as in [TypeAFusion §3](TypeAFusion.md). This is a normal quasisimple subgroup of $C_{X_t}(v)$ with simple quotient $J$. Normality holds since the two block sizes differ. Its center may have odd part. Let $D_0$ be the terminal derived group of its preimage in $F$, and $D$ the image of $D_0$ in $C$. Then
$$
 D\triangleleft C,\qquad D=D',\qquad
 D/\operatorname{Rad}(D)=J,\qquad D/O(D)\text{ is quasisimple}, \tag{2}
$$
where $\operatorname{Rad}$ denotes the largest solvable normal subgroup and $O$ the largest odd normal subgroup. Indeed $D_0$ maps onto $L$ with odd kernel and onto $D$ with odd kernel. The odd cores of both images pull back to the odd core of $D_0$. In particular a nontrivial image of $D$ has $J$ as a composition factor. Consequently the quotient of $D$ by the normal closure of any element nonidentity in $J$ is trivial.

Choose $w$ a sign of support four on the $b$-block in a common basis, lifting $v,w$ simultaneously through $O_t$. Keep $t$ in the elementary group by taking the preimage with $t$. If $t$ is in $M_t$, its projective action is trivial, while the two disjoint signs generate a four projectively, so this convention introduces no dependence. The element $w$ lies in $D_0$. Indeed its image belongs to $L$ by the two-coordinate construction and the preimage modulo $D_0$ is odd. Thus in $X$,
$$
                w\in D,\qquad t\sim_X tw .                      \tag{3}
$$
The $J$-image of $w$ is the natural support-four sign. The conjugacy is (2) of TypeAFusion.

There are at most three nonabelian composition factors of $C$. The two special blocks give two such factors, the outer quotient on $S_t$ is solvable, and subgroups of $Q_t$ have at most one nonabelian composition factor. For the latter assertion, in a composition series intersect its terms with a Sylow 2-subgroup. The resulting series has consecutive quotients the Sylow subgroups of the factors. A nonabelian simple group has a four by [II.1](../../Embedding/01-reduction.tex). In the rotation subgroup of index at most two of a cyclic or generalized quaternion group all sections are cyclic. Hence at most one consecutive quotient in the series can be noncyclic, namely at the first term having nontrivial image modulo the rotations. The same argument applies inside any subgroup. This proves the bound.

## 3. Localizing the action of the perfect group

Let $P=O_2(X)$, and $E$ the product of the components of $X$. We have $O(X)=1$. First $D$ centralizes $P$. Indeed in $C/O(C)$ its image is a normal quasisimple subgroup by (2), so centralizes the normal 2-subgroup coming from $C_P(t)$ by the component rules of [Components](../../B5/Components.md). Since a commutator there already lies in $C_P(t)$, it vanishes before taking the odd quotient. Every odd-order element of $D$ centralizes $P$ by the commuting-automorphism argument of [Toral §1](Toral.md), applied to the actions of that element and $t$. The odd-order elements generate $D$ since their quotient has 2-power order and is perfect.

Each $t$-interchanged pair $A,A^t$ of components contributes the diagonal
$$
               \{aa^t:a\in A\}
$$
in $C_E(t)$, quasisimple with simple quotient $A/Z(A)$. It is normal in $C_E(t)$ since conjugation by an element there induces the same conjugation on both arguments under the identification by $t$. The diagonals of different pairs commute with only central intersections, and $C_E(t)\triangleleft C$. There are therefore at most three pairs by §2. The action of $D$ permutes these pairs and their members, giving a solvable permutation image since there are at most three pairs. Hence it fixes every component in them. On these pairs $tw$ still interchanges the members. By conjugacy in (3) it cannot interchange any further pair, so $w$ preserves every component of $X$. The same holds for $D$ since $w$ normally generates $D$ by (2).

The action on a component factors faithfully through the action on its simple quotient $S$ in the sense that an automorphism trivial there is trivial by perfectness. Every action of $D$ on such a quotient is inner. In fact for the indexed Lie rows one may use solvability of the outer group by [FullOuter](FullOuter.md) for exceptional and half rows and the classical automorphism arguments in [balance](../balance/README.md) for the remaining rows. In the latter arguments the permutation on the two directions of a polarity or on the three families is solvable, the field quotient cyclic, and the linear quotient over the simple group is solvable by multiplier, determinant and the abelian quotient of the full isometry group by its derived group. This includes the two root lengths of a symplectic four-space in even characteristic by [Symplectic §1](../balance/Symplectic.md). For alternating groups use the permutation action in [Alternating §1](../balance/Alternating.md) outside degree six and the order bound at six. For an order-bounded residual group $|\operatorname{Aut}(S)|\le B!$. In all these tests an outer action would have $J$ as a composition factor by (2).

There is at least one $t$-orbit of components on which $D$ acts nontrivially. Otherwise it centralizes $PE$, whose centralizer is a 2-group by [Frames §4](../lifting/Frames.md), since $O(X)=1$.

Fix such an orbit. On a singleton $A$, let $\theta$ be the automorphism induced by $t$ on $S=A/Z(A)$ and put $Y=C_A(t)$. Its image $F_0$ in $S$ contains $C_S(\theta)'$ and is normal in $C_S(\theta)$ by the central displacement argument in [FixedGeneration §1](FixedGeneration.md). On a pair take $Y$ the diagonal, identify the coordinates by $t$, and put $F_0=S$. In either case write $U\le S$ for the image of $D$ by inner automorphisms on the chosen coordinate. Then
$$
             U\le F_0,\qquad U\triangleleft F_0,\qquad
             D\cap Y\longrightarrow U\text{ onto}.              \tag{4}
$$
Indeed $D$ centralizes $t$ and is perfect, $Y$ normalizes $D$, and $D$ normalizes $Y$. The commutator $[D,Y]$ lies in both and maps onto $[U,F_0]=U$ by perfectness.

There is **only one** such orbit. For two orbits the respective subgroups $D\cap Y$ commute, and each maps onto $J$ in (2) because of its nonsolvable image in (4) and normality in $D$. This is impossible. In particular the orbit is preserved by $C$, which normalizes $D$ and commutes with $t$.

## 4. The orbit cannot have length one

Suppose $A$ is a singleton in (4). Then $J$ is a composition factor of $U$ by (2) and hence of $C_S(\theta)$ by (4). Apply [TypeAFactors](TypeAFactors.md), using §1. We obtain $S=A_d^\epsilon(q)$, $b\le d\le b+4$, and the identity or a sign with large block of size $b$. The projection of $U$ to the projective linear or unitary group on this block is its natural simple subgroup $J$. Indeed the part outside that group on the block is solvable, the projection is normal in the large special group by (4), and the subgroup acting just on at most four complementary coordinates with scalars has order less than $|J|$. For the last estimate bound its order by $q^{34}$ using the matrix field of order at most $q^2$ and compare (2) of TypeAFactors. A complementary projective action of $D$ is trivial by this same size bound. A perfect subgroup in a split centralizer of unequal blocks has no scalar-ratio or determinant quotient, so $U$ lies in the image of the large special group. Explicitly on the linear representatives the subgroup acting by scalars on the small block has commutators acting trivially there and by determinant one on the large block. This also proves the assertion in the identity case omitting the small block.

Thus $w$ acts by an inner automorphism induced by a sign of support four on this large block. Here the isomorphism on $J$ preserves support by semilinearity and duality. To see there is no central scalar error when a small block is present, one may use [TypeAFusion §4](TypeAFusion.md) verbatim. Each pair sign in $L$ is a commutator from a lifted quaternion subgroup. Lift the two such commutators into $D_0$, map to $U$, and take the commutators there. Any scalar discrepancies disappear. An involution obtained by taking the 2-part of their product has the prescribed image in $L$, so is conjugate to the chosen $w$ inside the odd kernel in $F$. Its action, and hence the action of $w$, has the claimed support. This argument uses the actual block and also works if the scalar center of the special group there is even.

Now (3) is impossible. On all components except $A$ the actions of $t$ and $tw$ agree, and both stabilize $A$. On each stabilized component record the isomorphism class of its simple quotient equipped with the induced automorphism. This multiset is invariant under conjugation in $X$. Cancelling all other terms gives conjugacy of the two indicated automorphisms on $S$, contradicting [TypeAFactors (1)](TypeAFactors.md).

We therefore have a pair. In (4), $U=S$ by simplicity and $S\cong J$ by (2). In fact $D=Y$. Its intersection with the diagonal $Y$ surjects on the simple quotient, hence equals $Y$ by perfectness of $Y$. There is just one nonabelian composition factor in $D$, so $D/Y$ is solvable and perfect. This proves all the pair assertions, including that $C$ preserves the pair. Write
$$
                \chi:C\longrightarrow\mathbf F_2
$$
for its permutation action, with $\chi(t)=1$. Composing with $F\to C$ and factoring out the odd kernel of $F\to C_{X_t}(v)$ gives a homomorphism
$$
           \lambda:C_{X_t}(v)\longrightarrow\mathbf F_2,
                 \qquad \lambda(t)=1.                       \tag{5}
$$
It kills $Q_t$-squares and the perfect subgroups on both blocks.

## 5. A central-kernel calculation on coordinate subgroups

We show that **every** homomorphism of $C_{M_t}(v)$ to $\mathbf F_2$ is trivial on $Z(M_t)$. This does not use a multiplier theorem.

Put $T=\operatorname{SL}_n(q)$ or $\operatorname{SU}_n(q)$ as appropriate and $M=M_t$. In the pullback of $M$ and $T$ over $S_t$ take the terminal derived group $N$. It projects onto both perfect groups. Its kernel $R$ to $T$ is a central 2-group. For a subset $I$ of the coordinate positions write $N_I$ for the group generated by the unique $p$-lifts in $N$ of the $p$-elements in the special group on $I$, identity off $I$. Thus $N_I$ maps onto that group. This also holds in dimension two by [TypeAFusion §2](TypeAFusion.md). For dimension at least three $N_I$ is perfect. Indeed its terminal derived group maps onto the whole perfect special group and its quotient is an abelian 2-group as the kernel is central, whereas the generators have odd order.

Take $I_0$ the $b$ complementary coordinates of $v$ and set $R_0=R\cap N_{I_0}$. In $N/R_0$ every $N_I$ on at most $b$ positions maps isomorphically to its special group. To see this, extend $I$ to a $b$-set, and use conjugation by a lift of a signed permutation of determinant one to move the set to $I_0$. The central kernel is unchanged elementwise. Moreover the isomorphisms agree on smaller coordinate groups by construction. We claim
$$
                              R=R_0.                         \tag{6}
$$

Divide the coordinates into planes and at most one spare line. In $T$ let $W$ be the subgroup preserving the resulting decomposition, permuting planes. It has odd index. For either sign write $a=q$ or $a=-q$, respectively. In the corresponding general group the order at two is the product of the 2-parts of $a^j-1$, $1\le j\le n$, from the order formulas. Odd $j$ give the factor $(a-1)_2$ and even $j=2i$ give $(a^2-1)_2\, i_2$ by the squaring calculation $a^2\equiv1\bmod 8$. This is precisely the order at two of the full plane subgroup with permutations and possible spare line. The determinant maps of both general groups are onto the same unit group, proving the assertion in $T$.

There is a section of $W$ in $N/R_0$. Here are the relations verifying that claim. First omit the plane permutations. On each plane or spare line except the first plane use the whole general group of that block, compensating its determinant by its inverse on the first coordinate of the first plane. Each such assignment is a homomorphism, any two for different blocks commute, and the groups so obtained normalize the special group of the first plane with the indicated conjugations. These relations present the subgroup preserving each block since projecting to all but the first block leaves just the special group on the first. The lifts obey all these relations by the coordinate isomorphisms already proved, using at most three blocks.

Use ordinary plane exchanges for adjacent transpositions. They have determinant one, preserve both forms of the coordinate prescription, and their involution, braid and disjoint commutation relations involve at most four planes. These relations present the permutation group. For example on $m$ letters move the letter $m$ by a descending consecutive string of adjacent exchanges. Multiplication of any such string on the right by one exchange either lengthens or shortens the string, or commutes past it using at most one braid to give an exchange on the first $m-1$ on the left. This bounds the number of words modulo the relations by $m!$ inductively. Finally the conjugation of a compensated block element or first-plane element by one exchange is expressed by its actual block coordinates and first-plane compensation. This involves at most the original two blocks and the two interchanged blocks. These identities hold in the same coordinate isomorphisms since $8\le b$. Thus the lifts satisfy the complete semidirect product relations and give the section.

A Sylow 2-subgroup of $N/R_0$ is therefore the direct product of $R/R_0$ and the lift of a Sylow 2-subgroup of $W$. By transfer from the perfect group $N/R_0$ its central 2-elements are in the derived group of this Sylow subgroup. Indeed they transfer to their odd-index powers in the abelianization. The direct factor $R/R_0$ meets the derived group trivially, proving (6).

Now let $z\in Z(M)$. Lift it into $N$. Its image in $T$ is scalar, say $\zeta I$. Such a scalar is a square times a product of special elements on the two blocks of $v$. Indeed take the diagonal matrix with entries $\zeta^2,\zeta^{-2}$ on one coordinate of each block respectively, and identity elsewhere. Its square has determinant $\zeta^4$ on the four-block and $\zeta^{-4}=\zeta^b$ on the complement. The given diagonal matrix has a lift on its two coordinates commuting with the canonical $v$ in $M$, by the exact pair lift. The two special blocks lift into perfect groups centralizing $v$ by uniqueness of the $p$-lifts. The only remaining discrepancy lies in $R$, which comes from the perfect complementary group by (6). All three parts vanish under the proposed homomorphism to $\mathbf F_2$. This proves the central-kernel assertion.

## 6. Consequences for the rank-one centralizer

Every member of $Q_t$ centralizes $v\in M_t$, so lies in the domain of (5). If a Sylow 2-subgroup of $Q_t$ had order greater than two, its unique involution $t$ would be a square, by taking a power of any element of order at least four. This contradicts (5). The central Sylow subgroup $\langle t\rangle$ of $Q_t$ now has a normal odd complement by transfer. It equals $O(Q_t)$ and is characteristic, hence trivial since $Q_t\triangleleft X_t$ and $O(X_t)=1$. Thus $Q_t=\langle t\rangle$. If $Z(M_t)\ne1$, this center, a 2-group contained in $Q_t$, contains $t$. Section 5 contradicts (5) again. This proves (1).

All calculations use actual subgroups of the indicated centralizers, their quotients, and the pullback inside $M_t\times T$. The last has size at most $|X_t|q^{2n^2}$. Coordinate sets require at most $2^n$ entries and permutations at most $n!$. The induction for the adjacent exchanges may be performed by sorting finite permutations or via the displayed normal forms of length at most $n(n-1)/2$. A word reduction by those relations processes one letter at a time, with only the shorter initial strings sent to the next lower stage. Thus the finite closure and proof bounds use only the operations of [I.1](../../OddOrder/01-arithmetic.tex) and [TypeAFactors §6](TypeAFactors.md).
