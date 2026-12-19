# A normalizer test for alternating overgroups

**Theorem O.** Suppose $G$ is a finite nonabelian simple group, $H\cong A_b$ for $b\ge12$, $J=C_G(H)$ is odd, and the centralizer in $G$ of one double transposition in $H$ lies in $M=N_G(H)$. Then $G=H$.

We prove a stronger statement useful also for [lifting](../lifting/Alternating.md).

**Theorem O′.** Suppose $G$ is a finite nonabelian simple group and $M\le G$ has an odd normal subgroup $J$ with $M/J=A_b$ or $S_b$ on $b\ge12$ letters. If some involution of $M$ above a double transposition has centralizer in $G$ contained in $M$, then $M=G$, $J=1$ and $G=A_b$.

The alternating-image proof starts with the finite flip argument of [B5, Alternating §4](../../B5/Alternating.md#4-an-overgroup-lemma). The argument at two points in §4 below allows a nonsplit odd kernel and works also at degree twelve.

## 1. The action on letters

Theorem O follows from O′ by the action of $M$ on $H$, since the automorphisms of $A_b$ are induced by $S_b$ by [B5, Alternating §1](../../B5/Alternating.md#1-elementary-facts-used-in-recognition). The nonidentity normal subgroup $H$ of $M=G$ must then be $G$.

For O′ write $H$ for the full inverse image of $A_b$ in $M$. Refer to an involution in $M$ by its permutation shape, in particular calling a lift of order two of a double transposition a double. Every $2$-subgroup of $M$ acts faithfully on the letters since $J$ is odd. Involutions of $M$ of the same shape are conjugate by $H$. Indeed permutations of that shape are conjugate under $A_b$, correcting parity by a transposition of the target, and two involutions with the same image are Sylow-conjugate over that order-two group, with the conjugator taken in $J$.

All doubles of $H$ have centralizer in $M$ by conjugacy in $H$. In particular if $g$ carries one double of $H$ to another double of $H$, then $g\in M$, by adjusting the target with an element of $H$. We will prove the stronger assertion
$$
             x\text{ a double of }H,\quad x^g\in M
                  \quad\Longrightarrow\quad g\in M.            \tag{T}
$$
We do this with an elementary abelian group $E$ inside $M$, chosen so every involution of $M$ belongs to an $M$-conjugate of $E$. It suffices to prove
$$
                          E^g\le M\ \Longrightarrow\ g\in M.     \tag{E}
$$
Indeed choose $h\in M$ with $x^g\in E^h$. Then $E^{hg^{-1}}\le C_G(x)\le M$.

When an elementary abelian $2$-subgroup downstairs in $M/J$ is specified, Sylow $2$-subgroups of its full preimage map bijectively onto it. They are conjugate in the preimage. In particular an element downstairs normalizing the specified subgroup can be lifted to an element normalizing a given Sylow lift. Take any lift and adjust by the preimage, with the adjustment taken in $J$ by deleting the final Sylow factor of a conjugator. The same Sylow argument lifts a containment of an involution image to membership in a conjugate of the Sylow lift. These observations will allow us to use letter permutations even if $M$ has no chosen complement to $J$.

## 2. The symmetric image

Here $M/J=S_b$. Put $d=\lfloor b/2\rfloor$ and take $E$ above the independent flips on $d$ disjoint pairs. Every involution of $M$ is in some $M$-conjugate by its permutation shape and the adjustment just proved. Identify $E$ with the binary space on $d$ coordinates. The elements of weight two are precisely its doubles. The action of $N_M(E)$ on $E$ is all of $S_d$ on the coordinates, since the pairs are the nontrivial letter orbits and all coordinate permutations lift.

In fact $N_G(E)\le M$. For $g\in N_G(E)$ and a double $x$ in $E$, some transposition of coordinates fixes the vector $x^g$, since two entries agree. Lift it in $N_M(E)$ and conjugate back by $g^{-1}$. The conjugate centralizes $x$ and hence lies in $N_M(E)$. Its difference from the identity has rank one, so it too induces a transposition of coordinates. This follows since a permutation has fixed space dimension its number of cycles. The unique nonzero vector of the image of each difference has weight two. Hence $g$ carries a double to a double and lies in $M$.

Suppose now $F=E^g\le M$. Its faithful action on $b$ letters has rank $d$. An orbit of size $2^l$ contributes at most $l$ to the rank since a transitive abelian permutation group acts regularly after factoring out the kernel. Half the number of letters minus this upper bound is at least one for each orbit of size at least eight, and $b/2\le d+1/2$. Hence the only orbit sizes are one, two and four, with at most one singleton. Equality of dimensions makes $F$ a full product of its pair flips and regular fours.

If there is a four-orbit, a rotation of its three nonzero translations is induced by a three-cycle of letters and lifts to $N_M(F)$. Its difference from the identity on $F$ has rank two, with image a plane of doubles. Conjugated back it acts in $N_G(E)\le M$ as a permutation of order three and difference rank two, hence a single coordinate three-cycle. Its difference image is the even space on these three coordinates, also a plane of doubles. Again $g$ takes a double to a double. If there is no four-orbit, $F$ is conjugate to $E$ in $M$ by relabelling and Sylow conjugacy. Thus (E) follows in both cases.

## 3. The alternating image

Here $M=H$ and $M/J=A_b$. Take $k=\lfloor b/4\rfloor\ge3$. Let $E$ be a Sylow lift of the product of the normal fours on $k$ disjoint four-sets of letters, as a direct sum of $k$ planes over the binary field. All involutions of $H$ are in conjugates of $E$, by pairing their transpositions and adjusting parity by a commuting transposition. Weight counts nonzero plane coordinates, so weight one now gives precisely the doubles.

The action of $N_M(E)$ permutes the planes and acts linearly within them. It includes all block permutations and independent rotations of individual planes, so is transitive on vectors of each weight. An element of order three whose difference from the identity has rank two is a rotation on one plane, since a nontrivial three-cycle of planes already contributes rank at least four. A difference of rank one can only come from one internal plane, since a pair of exchanged planes contributes rank at least two.

Suppose $g\in N_G(E)\setminus M$. Every weight-one vector maps to full weight. Otherwise a rotation in one zero block of the image, conjugated back, centralizes a double and hence lies in $N_M(E)$. By the rank test just given it rotates a single plane. Comparing the image planes of the two differences from the identity shows $g$ takes a double to a double, a contradiction.

The $N_G(E)$-orbit of a fixed weight-one vector has size at most $3k+3^k$, while its orbit under $N_M(E)$ has size $3k$. The stabilizer of this vector in $N_G(E)$ belongs to $N_M(E)$. Consequently the index of the latter is at most $(3k+3^k)/(3k)$. The orbit of a coordinate plane under $N_G(E)$ therefore has size at most
$$
                             k+3^{k-1}.
$$
But it contains all $k$ coordinate planes and the orbit under $N_M(E)$ of a plane with every nonzero vector of full weight. Such a plane is the graph of $k-1$ invertible maps from the first plane to the others. Using the identity on the first plane and arbitrary maps of **even total sign** on the remaining planes gives at least $6^{k-1}/2$ distinct graphs. Indeed each of the six linear maps on a plane is induced by a permutation of the four letters of the same sign, using a point stabilizer acting on the other three. Different choices give different graphs since projection to the first plane is bijective. For $k\ge3$ we have $6^{k-1}/2>3^{k-1}$, a contradiction. Thus $N_G(E)\le M$.

For $F=E^g\le M$, consider the letter orbits again. Write $r,t$ for the counts of two- and four-orbits. The upper bound from the orbit dimensions loses one additional dimension by even parity if $r>0$, since translations on orbits of size at least four are even. The rank is $2k$ and $b/2\le2k+3/2$. A sixteen-orbit or larger is impossible, as are two eight-orbits or an eight together with a pair. With one eight and no pair, the dimension bound $3+2t$ is odd and at most $2k$ by the loss of one from half the letters, again impossible.

If $r=0$, there are exactly $k$ independent fours and they are conjugate to $E$ in $H$ by relabelling with parity correction on a block. This gives (E). Otherwise $r+2t=2k+1$ and the full available even space occurs by dimension. If $t>0$ the rotation on a four-orbit works as in §2, using the rank-two rotation test here on $E$. If $t=0$, all $2k+1$ pairs can be permuted in $H$, acting faithfully on their even-flip space since the action on two-subsets is faithful. Adjacent interchanges have difference rank one there. Conjugating back puts all of them in the action of $N_M(E)$, each on just one plane. Consecutive ones must act on the same plane since they do not commute. This would embed $S_{2k+1}$ in the six-element linear group on one plane, impossible. This proves (E) and hence (T) also for the alternating image.

## 4. Products at different cosets

Use right multiplication on the right cosets of $M$. Each point stabilizer $M_i$ has the conjugate normal subgroups $H_i,J_i$ and the corresponding letter action with kernel $J_i$. Write $\mathcal X$ for the class of the doubles of $H$. By (T) each member fixes exactly one point, and $\mathcal X\cap M_i$ consists precisely of the doubles in $H_i$.

Suppose $x,y\in\mathcal X$ have distinct fixed points $i,j$ and $|xy|=2e$. Put $z=(xy)^e$. It commutes with $x,y$, hence fixes $i,j$ by uniqueness of their fixed points. Both $xz$ and $yz$ lie in $\mathcal X$ by dihedral conjugacy. They are doubles at $i,j$ respectively. A product of distinct commuting doubles is a double or a quadruple transposition. Indeed their common action has orbits of lengths one, two and four. On a common four-orbit the product is a double, and on two-orbits it cancels any common flip. The quadruple case requires disjoint supports. Since $z$ fixes two points and equals $x(xz)=y(yz)$, only the quadruple is possible on both sides.

At $i$ choose a double $p$ off the eight letters of $z$, so $pz$ has six transpositions. At $j$ choose a double $q$ made from two pairs of $z$, so $qz$ is a double. We may insist that $p,q$ commute with $z$ in the actual group. On either side take a Sylow lift through the given $z$ over the elementary group of permutations in question. If $pq$ had odd order, $p$ and $q$ would be conjugate within $C_G(z)$, impossible since $qz\in\mathcal X$ but $pz\notin\mathcal X$. Thus $|pq|=2d$. Its central involution $w=(pq)^d$ is a quadruple at $i,j$ by the argument just given. It commutes with $z$ and differs from $z$ because $pw$ is a double.

At $j$ the two doubles $qz,qw$ commute and have supports disjoint from $q$. Their product $zw$ fixes two points and is nonidentity, so cannot be a double. Thus their supports are disjoint from each other too. In particular $qzw$ has six transpositions and $w$ acts on the eight letters of $z$ just as $q$ does. Now $(pqz)^d=wz^d$ is a nonidentity involution. If $d$ were even, this would be $w$ and the dihedral calculation on $p,qz$ would give $qzw\in\mathcal X$, a contradiction. Consequently $d$ is odd, the involution is $wz$ and $pwz$ is a double. Here we used that a nonidentity involution power of a rotation is its unique central involution power. At $i$ the commuting doubles $pw,pwz$ have product $z$, so $pw$ consists of two of the four pairs of $z$.

Keep $p$ fixed and make **two** choices $q_1,q_2$ at $j$ sharing exactly one pair of $z$. Use the corresponding $w_1,w_2$. At $i$ the permutation of
$$
                  w_1w_2=(pw_1)(pw_2)
$$
is a product of two choices of half the pairs of $z$. It is not a double. Otherwise an odd power of $w_1w_2$ would be a double fixing $i,j$, since $J_i$ is odd. Thus it is the identity or the permutation of $z$. For some $\epsilon\in\{0,1\}$ the element $w_1w_2z^\epsilon$ therefore belongs to the odd group $J_i$. But this same element at $j$ preserves the eight letters of $z$ and acts there as $q_1q_2z^\epsilon$, a double in either case. This is impossible for an element of odd order. We have proved
$$
           |xy|\text{ odd for doubles at different points}.       \tag{P}
$$

## 5. Disposing of the sign

Every involution of $M$ commutes with a double of $H$. On the letters take two transpositions of its permutation if possible, and otherwise a double on spare letters. Lift the resulting elementary subgroup using §1 through the specified involution. If two involutions of $M$ are conjugate by $g\notin M$, choose commuting doubles for the respective involutions. The first double transported by $g$ and the second have distinct fixed points, so by (P) are conjugate within the centralizer of the second involution. Adjusting $g$ by that conjugator and applying (T) proves fusion control of involutions by $M$.

Any Sylow $2$-group $S$ of $M$ contains a double by normality of $H$ and Sylow conjugacy in $H$. Hence $N_G(S)\le M$ by (T), and the normalizer condition makes $S$ Sylow in $G$. If $M/J=S_b$, the sign map on $M$ has an involution $a$ of negative sign. In fact lift the order-two group generated by a transposition using a Sylow group of its preimage. Transfer the sign to $G$ by the right cosets of $M$, as in [I.2, theorem c02:transfer](../../OddOrder/02-solvable.tex). In the cycles of $a$, the two-cycles contribute one, and each fixed coset contributes minus one by fusion control. The number of fixed cosets is odd by the odd index. This contradicts perfectness of $G$. Thus only $M=H$ with $M/J=A_b$ remains.

## 6. The last two points

All involutions of $M_i$ now belong to $H_i$. If some involution $z$ fixes two distinct points $i,j$, choose it and $i$ with the number of constituent transpositions at $i$ as small as possible. The number is even and at least four by (T). Choose a double $x$ from two of these pairs and $x'$ the double on those letters using a different pairing. They commute with $z$ by lifting the elementary group of permutations through $z$. At $j$ also choose a double commuting with $z$ by the same procedure. By (P), $x,x'$ are each conjugate to this last double within $C_G(z)$. Thus $zx$ is conjugate to $zx'$, which has the same shape as $z$ at $i$ and hence is conjugate to $z$ there. Now $zx$ fixes at least two points and has two fewer transpositions at $i$, impossible.

If there were two points, a quadruple at the first and a double at the second would have odd product, since otherwise the central involution of their dihedral group fixes both points. Their conjugacy contradicts (T). Hence $M=G$. Simplicity gives $J=1$, proving O′.

## 7. Finite scope and boundary check

The normalizer, Sylow lifts, cosets and orbits are all in a table of size $n=|G|$, with $b\le n$. The elementary spaces are existing subgroups with at most $n$ elements. The cycle and rank tests can equivalently be made by counting fixed-point sets there. All relabellings and the coset transfer use lists bounded by $n^n$. The graph count uses at most $6^n$ maps. This count is useful at $k=3$, where the earlier vector-cancellation inequality gives only equality. At degree twelve the new count gives at least eighteen full-weight planes plus three coordinate planes against an upper bound of twelve. The two-point calculation needs four spare letters at $i$, available even for $b=12$. It uses a single double on those spare letters. Their doubles in this boundary case generate only a four-group, so generation of the alternating group by spare doubles would give an invalid argument. The comparison of two choices at $j$ also avoids any need to identify involutions with a given permutation through a noncentral odd kernel.
