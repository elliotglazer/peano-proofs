# Three rank-one factors in an action with separated fours

## 1. The impossibility theorem

Let a finite group $H$ act faithfully and transitively on a set $F$ with at least two points. At each point $i$ suppose given a four-group $V_i\triangleleft H_i$, where $H_i$ is the point stabilizer. The assignments are equivariant under $H$. Assume

1. Each $v\in V_i^\#$ fixes only $i$. Every $v\in V_i^\#$ and $w\in V_j^\#$ with $i\ne j$ have product of odd order.
2. The action of $H_i$ on $V_i$ is cyclic of order dividing three.
3. Put $R=O(H_i)$, the odd core, $U=H_i/R$, and identify $V=V_i$ with its image in $U$. At one point $i$, hence at every point, $U$ contains three pairwise commuting subgroups $B_1,B_2,B_3$ isomorphic to $\operatorname{SL}_2(q)$ for the same odd $q\ge3$. Their three central involutions are the three $z_1,z_2,z_3\in V^\#$. The group $U$ permutes these subgroups by its action on their central involutions. Every member of $C_U(V)$ induces projective semilinear conjugations with one common field exponent on the three groups, under fixed matrix identifications.

Then these assumptions are inconsistent.

No simplicity or order assumption on $H$ is needed. In particular we do not assume that there are only three factors over $i$, that the displayed groups lift through $R$, or that $H$ is the ambient group of [Separation](Separation.md). The last transfer in §§5–7 adapts [quaternion/06-three](../quaternion/06-three.md) to these exact hypotheses.

## 2. Interchangers and a twist

The map $H_i\to U$ identifies $V$ isomorphically with its image. Also $[R,V]=1$ by normality and coprime orders. Write $\mathcal D=\bigcup V_j^\#$, the attached involutions. For $v\in V_i^\#$ and $w\in V_j^\#$ at different points, the dihedral group on $v,w$ has an involution interchanging them by conjugation, because $|vw|$ is odd. This interchanger is conjugate to $v$, so is attached. It interchanges $i,j$ as well, by unique fixed points.

For fixed $i,j$ and $v$ there are therefore at least three attached involutions interchanging the points, one carrying $v$ to each possible $w$. But over all unordered pairs the total count is
$$
             |\mathcal D|(|F|-1)/2=3\binom{|F|}{2}.
$$
Thus there are exactly three, and the one interchanging any specified $v,w$ is unique. For every two of the three interchangers the product induces a $3$-cycle on $V_i^\#$, since the individual bijections from $V_i^\#$ to $V_j^\#$ disagree on every vector. The three are permuted by their conjugations on one another, each transposing the other two. Indeed two commuting interchangers would have product of order at most two. Hence their products have order three: for distinct interchangers $r,s$, both $rsr$ and $srs$ are the third. Any element centralizing $V_i,V_j$ pointwise centralizes each interchanger by uniqueness. In particular it centralizes a member of $H_i$ cycling the three labels.

We will use the following consequence even when working with involutions only known modulo $R$. If $b\in H_i$ is an involution outside $V$, some involution of $bV$ fixes a second point. Indeed $b$ centralizes $V$ by assumption 2. If it fixes only $i$, take $y\in V_j^\#$ with $j\ne i$. The element $b$ is not attached. Thus $|by|=2e$, and $w=(by)^e$ centralizes both. If $e$ is even, $yw$ is conjugate to $y$ in the dihedral group, so is attached. It commutes with $y$, hence lies in $V_j$ by assumption 1. Therefore $w\in V_j^\#$, and $b$ fixes $j$, a contradiction. For odd $e$, $bw$ is conjugate to $y$. This attached involution commutes with $b$, so its point is fixed by $b$ and must be $i$. Hence $w\in bV$ and $w$ fixes $j$, proving the claim. A member of $bV$ fixing $j$ centralizes both fours pointwise by assumption 2.

## 3. Descent to a small centralizer

Choose a counterexample with $|F|$ minimal. Write $D_0=B_1B_2B_3$. We claim
$$
                   V\in\operatorname{Syl}_2(C_U(D_0)).             \tag{1}
$$
First suppose a different involution $\bar b\notin V$ centralizes $D_0$ in $U$. It lifts to an involution $b\in H_i$ since $R$ is odd. By §2, after twisting by $V$, assume $b$ fixes at least two points. Since $H$ is faithful its fixed set $F'$ is strictly smaller. Use the faithful permutation image of $C_H(b)$ on $F'$. At each fixed point $j$ the four $V_j$ belongs to $C_H(b)$ by assumption 2 and remains faithful on $F'$. The action is transitive there by the odd-product conjugations of §2. The first two hypotheses persist.

At $i$ the image stabilizer is the image of $C_{H_i}(b)$. The map $C_{H_i}(b)\to C_U(\bar b)$ is onto by parity on fibers. Take full preimages in that fixed subgroup of the three $B_l$. The common kernel $C_R(b)$ has odd order and is normal in $C_{H_i}(b)$, so its image vanishes on passing to the new stabilizer modulo its odd core. The three groups thus descend by homomorphisms, with their central involutions still nontrivial on $F'$ and hence also after this odd quotient. A homomorphism on $\operatorname{SL}_2(q)$ retaining its central involution is injective: every nontrivial normal subgroup meets the center, by the projective simple quotient and perfectness at $q\ge5$, and by $O(A_4)=1$ and the unique involution at three. The three actions and permutation of labels are inherited from the original ones, since $V$ still embeds. This gives a smaller counterexample. We have proved that $V$ contains every involution of $C_U(D_0)$.

If that centralizer has larger Sylow group, some $r$ in it has square $z_l$. Indeed a $2$-group of exponent two is elementary, and otherwise a suitable power has order four. Take $t_l\in B_l$ with $t_l^2=z_l$, for instance a signed exchange. Now $r t_l$ is an involution acting nontrivially on just $B_l$ among the three factors. Lift it to an involution in $H_i$ and apply §2. A twist fixes another point and therefore centralizes a member of $H_i$ cycling the three labels. Its action in $U$ still has the same single nontrivial coordinate. This is impossible, proving (1).

## 4. A simple group and its normalizer

Let $Y=\langle\mathcal D\rangle\triangleleft H$. It is nonabelian simple. All attached involutions are conjugate in $Y$, by using a vector at a second point when both are at the same one. A proper normal subgroup $K$ of $Y$ therefore meets every $V_j$ trivially. If $k\in K$ moves $j$, choose distinct $v,w\in V_j^\#$. The product $v w^k$ has odd order, whereas its image in $Y/K$ is the nontrivial involution $vwK$, impossible. Thus $K$ fixes every point and is trivial. The group $Y$ is transitive by §2 and is nonabelian since involutions at distinct points do not commute.

Put $B=Y_i=N_Y(V)$ and write bars for the map $H_i\to U$. Then $\bar B\triangleleft U$, and $\bar B$ contains an element cycling the three labels by §2. In particular
$$
                         B_l'\le\bar B\qquad(1\le l\le3).          \tag{2}
$$
Indeed the commutators of $B_l$ with this cycling element belong to $\bar B$ and have one component in $B_l$ equal to the inverse of the chosen member, the other in a different commuting group. Commuting again with $B_l$ gives (2). Each $B_l'$ contains a Sylow $2$-subgroup of $B_l$, since the abelianization is generated by the images of odd-order generators. Thus (2) suffices also at $q=3$.

The group $B$ controls $2$-fusion in $Y$ and has odd index. For the latter, $V$ acts freely off $i$. If $P\le B$ is a $2$-group and $P^g\le B$ with $g\in Y$, then $P^g$ centralizes $V$ and $V^g$ by assumption 2. If different, an odd-product conjugation between involutions of these two groups transports $V^g$ to $V$ in $C_Y(P^g)$. This adjusts $g$ to a member of $B$. Transfer as in [Separation §1](Separation.md) forbids any homomorphism from $B$ onto a group of order two.

Record the semilinear actions on the three factors of $U$. Any isomorphism between two such factors is projective semilinear in their chosen coordinates. At $q\ge5$ use the projective-line calculation of [01-crossings §1](../quaternion/01-crossings.md), or that of [Linear §1](../balance/Linear.md), for $\operatorname{PSL}_2(q)$. At three the projective group $A_4$ acts faithfully on its four Sylow $3$-subgroups. An automorphism is determined by the permutation it induces on them by conjugation equivariance. The projective linear group of order $24$ realizes all those permutations, since it is faithful on the four directions. In every case the lift is unique: an automorphism trivial on the projective quotient has displacements in the center of order two and the group has no quotient of order two.

The field exponent and determinant square class of a projective semilinear automorphism are homomorphisms into cyclic groups. For the determinant this uses preservation of square classes by field changes. Taking the product over the three coordinate maps gives two homomorphisms on $\bar B$, even when the coordinates are permuted. Thus on a $2$-subgroup both products are trivial by transfer. Such a subgroup fixes $V$ pointwise, so all three field exponents are the same by hypothesis and equal to zero since their triple is zero. We have proved
$$
   \text{on every $2$-subgroup of $\bar B$, all three actions are
   projective linear and the determinant signs multiply to one}.    \tag{3}
$$

## 5. The second point calculation

Choose quaternion Sylow subgroups of the $B_l$ and in each choose roots $\bar t_l^2=z_l$ of order four inverted by another member of this Sylow subgroup. The split and nonsplit torus construction of [FourAxes §1](FourAxes.md) supplies both elements even at three. Their three Sylow groups commute in $U$. By (2) lift their product isomorphically through the odd kernel in $B$, using a Sylow subgroup of its preimage. This lift contains the original $V$, since $V$ is normal in $B$. Use $t_l$ for the lifted roots and put
$$
                         t=t_1t_2t_3,\qquad D=C_Y(t).
$$
This is an involution outside $V$, since its three projections on the projective factors are nontrivial. Each $t z$ with $z\in V$ is $B$-conjugate to $t$ by inverting a chosen root. Hence §2 gives at least two points fixed by $t$. For each such point $j$, $V_j\le D$ by assumption 2.

Take $T$ Sylow at two in $D$ containing the three roots. It lies in $B$ since it acts on the odd set $F$, so fixes a point, which must be $i$ since $V\le T$. Write $M_0=D\cap B$. This group controls fusion in $D$ on subgroups of $T$. The transporter adjustment in §4 works in $D$ itself since the two fours centralize $t$. Also $[D:M_0]$ is odd.

The action of $M_0$ on the $\bar t_l$ permutes the roots up to **common** inversion. Indeed each is determined up to the sign in its factor by the projection of $\bar t$ on the corresponding simple or centerless quotient. A product of factor elements can be one only if each is central in its own factor, by conjugation on that factor. The centers have just the one relation $z_1z_2z_3=1$. Thus either none or all of the signs are changed. This gives a homomorphism $\sigma:M_0\to C_2$. Its transfer to $D$ agrees with $\sigma$ on $T$ by the same odd-index fusion calculation as before. It kills $O(D)$.

## 6. The projected subgroup generated by the four

Use hats for passage to $X=D/O(D)$, with no relation presumed between this quotient and $U$. The conjugates of $\widehat V$ in $X$ include two distinct fours. Indeed all the $V_j$ at the points fixed by $t$ are conjugate in $D$ by the odd-product transport, and two different ones cannot have the same image, by the odd product between representatives with different involution images. Different image fours have disjoint nonidentity sets and all cross products of odd order. For the first assertion, if they had one nonidentity element in common its product with a different member of the other four would have order two, impossible.

Let $L=\langle\widehat V^X\rangle$. It is quasisimple. All its indicated generators are conjugate inside $L$ by the odd products, and the product relation in one four forces their common abelian image to be trivial. If $K\lhd L$ is proper, it misses every image four by conjugacy. For any indicated generator $v$ a $K$-conjugate commuting with $v$ lies in the same four and is equal to $v$ since its image modulo $K$ is the same. Hence $v$ is isolated in $K\langle v\rangle$. By [III.1, the isolated-involution theorem](../../RankTwo/01-isolation.tex) the commutator $[K,v]$ is contained in the odd core there, which lies in $O(K)$ because the quotient by $K$ is a $2$-group. But $O(K)\le O(L)\le O(X)=1$. Hence $K$ is central. This proves the assertion, with $Z(L)$ a $2$-group.

Take $P=\widehat T\cap L$, Sylow at two in $L$ by normality. The maps $T\to\widehat T$ and $T\to\bar T$ are injective. When working with an element of $P$ below we first take its unique representative in $T$ and then use that representative in $U$. We make no claim that the whole of $L$ maps into $U$. The transferred sign of §5 vanishes on $L$ by perfectness, so the representatives for $P$ fix the **actual** three $\bar t_l$ in $U$. They do not permute the factors by assumption 2.

In the $l$th projective linear group the stabilizer of the actual root under conjugation is cyclic of order $q-\epsilon$, where $\epsilon=\pm1$ and $q\equiv\epsilon\bmod4$. Indeed the root has square $-1$ and distinct eigenvalues. Its commuting matrices are the units of its split or quadratic scalar algebra, taken modulo the scalar group. The unique involution in that torus is represented by the root itself. By (3) all the actions here are linear. Consequently each element of $P$ squaring into $\widehat V$ lies in $\langle\widehat t_1,\widehat t_2,\widehat t_3\rangle$. To see this, correct its three torus actions by those roots. The remaining element of the $2$-group $\bar T$ centralizes all three factors, and so lies in $V$ by (1) and centrality of $V$ in that centralizer. Mapping back inside $T$ proves the assertion. Squaring products gives
$$
             \{\text{involutions in }P\}\subseteq
                        \widehat V\langle\widehat t\rangle .        \tag{4}
$$

No element of $P$ squares into $\widehat t\,\widehat V$. Otherwise such an element $g$ has order four, with $\widehat t\in P$ central in $X$. Use one torus action, of $2$-part order $m=(q-\epsilon)_2\ge4$, and read the exponent of its $2$-component modulo $m/2$. This homomorphism on $P$ kills its involutions by (4). A root of $\widehat t\,\widehat V$ has exponent $m/4$ modulo $m/2$, the same nonidentity value of order two for every root. Every $L$-conjugate of $g$ in $P$ also squares into $\widehat t\,\widehat V$. Indeed a nonidentity element of $\widehat V$ transported into $\widehat T$ must belong to $\widehat V$, since a cross product of odd order cannot occur between distinct involutions of the same $2$-group. Transfer from $P$ to $L$ on $g$ is now nontrivial. The cycles of length two and four contribute zero and an odd number of fixed cosets all contribute $m/4$. This contradicts perfectness.

## 7. The last Sylow test

By (4) and the absence of roots of $\widehat t\,\widehat V$, one has $Z(L)\le\langle\widehat t\rangle$. Indeed $\widehat V^\#$ misses the center, since its three members are conjugate. An element $\widehat t v$ with $1\ne v\in\widehat V$ is likewise noncentral, and there is no root of $\widehat t$ in $P$. In the simple group $J=L/Z(L)$ every involution of the indicated Sylow subgroup belongs to the image of $\widehat V$. No element of order four becomes an involution by this projection. Also if $\widehat t\in P$, it is central in $L$ and vanishes. All these involutions are central in that Sylow subgroup by assumption 2.

Use the Sylow alternatives of [III.2](../../RankTwo/02-shapes.tex) for a simple group of $2$-rank two. The dihedral groups larger than four, semidihedral groups and wreathed groups have noncentral involutions. The exceptional unitary Sylow group is nonabelian of exponent four by the model calculations there. In the latter case each element of $P$ would square into $\widehat V Z(L)$, hence into $\widehat V$ by §6. This would put $P$ in the abelian group generated by the three roots, a contradiction.

There remains a Sylow four. By [III.8](../../RankTwo/08-four-recognition.tex) the simple group $J$ is $\operatorname{PSL}_2(s)$ with $s\ge5$ and $s\equiv3,5\bmod8$. Its field degree is odd. Any $2$-element of its automorphism group belongs to the projective linear group, where the centralizer of the four is just that four, by the same chapter or [Linear §4](../balance/Linear.md). But $\widehat t_1$ normalizes $L$, centralizes $\widehat V$, and its action on $J$ squares to the nontrivial inner automorphism given by $\widehat z_1$. This is impossible.

The proof covers every $q\ge3$ odd. In particular it uses the quaternion Sylow subgroup in $B_l'$ at $q=3$, without assuming that $B_l$ itself is perfect. No assertion about an ambient simple group reconstructed from a centralizer table is used.

## 8. Bounds

For an initial action with $n$ the larger of its group order and degree, the descent in §3 uses at most $n$ strictly decreasing degrees, with successive groups images of subgroups. Every subgroup and action kernel can be tested by masks of length at most $n$, with at most $n^n$ permutations of a section to check. Odd fibers, transfer and fixed-set constructions use lists of length at most $n$. The matrix calculations use the specified fields with a quadratic extension for the nonsplit torus. The Sylow tests apply to sections of these tables with the [arithmetic scope of I.1](../../OddOrder/01-arithmetic.tex) and III. The indices in the odd products, exponents and cyclic homomorphisms are bounded by $n$.
