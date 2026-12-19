# Central covers of alternating components

## 1. Result

**Theorem AC.** Let $G$ be finite nonabelian simple, $L$ a standard component with $L/Z(L)\cong A_m$, $m\ge8$. If $r_2(C_G(L))\ge2$ then $L\cong A_m$ and $G\cong A_{m+4}$.

Here the hypotheses of [Theorem F](Four.md) spell out standardness and the centralizer rank. We first give an elementary calculation on the kernel of a perfect cover. It only concerns alternating quotients of degree at least eight. In particular it makes no use of a uniform theorem about Schur multipliers.

## 2. Lifts of the cycles through two letters

Write $Z=Z(L)$. For a three-cycle $x$ and a lift $\hat x$, the map on $C_{A_m}(x)$ taking a commuting element to the commutator of lifts with $\hat x$ is a homomorphism to $Z$. It is well-defined by centrality. It vanishes on $\langle x\rangle$ and on the alternating group on the other $m-3$ letters, which is perfect. These two groups generate the full centralizer by the description of commuting permutations. Hence every lift of a centralizing element commutes with $\hat x$.

It follows that all lifts $h$ of permutations inverting $x$ give the same value of $\hat x^h$. Such permutations exist, for example a transposition on the support times one on two spare letters. Since $x^{-2}=x$, take
$$
                         p(x)=\hat x^{-1}\hat x^h
$$
itself. It is independent of the original lift and is inverted by $h$, since $h^2$ centralizes $\hat x$. The element $p(x)^3$ is central, hence has order dividing two. Replacing $p(x)$ by $p(x)p(x)^3=p(x)^4$ gives a lift of order three. Denote this corrected lift by $P(x)$. The construction commutes with conjugation, and any permutation inverting the cycle acts on the lift by inversion.

Let $p_v=P((1\,2\,v))$ for $v$ off the two distinguished letters. The subgroup they generate surjects onto $A_m$, and hence equals $L$ since its product with the center is $L$ and $L$ is perfect. For $v\ne w$, the product $p_v p_w$ lifts a double transposition. Its square belongs to $Z$. Take a lift of $(1\,2)(r\,s)$ with $r,s$ distinct spare letters off $1,2,v,w$. It acts on the product by sending it to $p_v^{-1}p_w^{-1}$, conjugate to the inverse product. Hence the central square is its own inverse. It has the same value $z$ for every ordered pair $v,w$ by conjugacy fixing the initial two letters.

In $L/\langle z\rangle$ the generators now satisfy exactly the cubic and pair relations of [Alternating §5](Alternating.md#5-constructing-a-larger-alternating-group), giving order at most $m!/2$. Projection to $A_m$ gives equality. Consequently $Z=\langle z\rangle$ has order at most two.

Suppose $Z$ is nontrivial. Every lift of a double transposition has square $z$ by conjugacy and centrality. If $d,e$ are two different doubles on the same four-set, the product is another such double. The lifts of $d,e$ therefore have commutator $z$, since if they commuted the square of their product would be $z^2=1$. Any automorphism inducing the identity on the alternating group of a four-set pointwise acts trivially on its full preimage. Indeed its displacement on this preimage is central, vanishes on $Z$ since $|Z|=2$, and factors through a homomorphism from $A_4$ to a group of order two. This is trivial by generation by three-cycles. The same argument works for any set of at least three letters.

The subgroup $L$ has a noncentral involution. For example lifts of doubles on disjoint four-sets commute by the preceding observation applied to conjugation. Their product squares to one and has nonidentity image. When $Z=1$ use any double itself.

## 3. Excluding the double cover

Apply [Theorem F](Four.md). Its separation alternative requires a central four, impossible by §2. We have distinct points $i,j$ and a four $U\le C_i\cap N_j$. The action on the quotient of $L_j$ by its center is faithful, by odd intersection and the perfect-group displacement argument. Thus $U$ acts as a four of letter permutations. For $a,b\in U$ independent, the inclusion
$$
             [b,C_{L_j}(a)]\le C_i\cap L_j                         \tag{6}
$$
holds, since $C_{L_j}(a)\le N_i$. The intersection on the right does not contain the central involution $z_j$ of $L_j$, by $z_j\in C_j$. Its image in the alternating quotient consequently contains no double, by the square calculation.

If $U$ has a regular four-orbit, put $d$ equal to the restriction of $a$ on it, extended by the identity. This is a double. On the full preimage of that four-set alternating group, $a$ acts as conjugation by a lift $\hat d$. Indeed composing with the inverse of that conjugation induces the identity on the four-set alternating group, so the last observation of §2 applies. Likewise $b$ acts there as a lift of a different double on the same four letters. Thus $\hat d\in C_{L_j}(a)$ but $[\hat d,b]=z_j$, contradicting (6).

If $U$ has no regular four-orbit, there is a two-orbit since the action is faithful. Some kernel $\langle a\rangle$ of a two-orbit fixes at least four letters, for otherwise there is at most one pair per possible kernel and at most one singleton, giving at most seven letters. Let $F$ be the fixed set of $a$. Its alternating group lifts pointwise into $C_{L_j}(a)$ as above. The action of $b$ on $F$ is nontrivial. Hence the image of $C_i\cap L_j$ contains nonidentity commutators with $A_F$ by (6), and its intersection with $A_F$ is normal in $A_F$ since the preimage of $A_F$ normalizes $C_i$. Every nonidentity normal subgroup of $A_F$ contains a double. This is the final contradiction.

It follows that the standard component is simple, and [Theorem A](Alternating.md) proves the ambient recognition and supplies the catalogue witness.

## 4. Finite scope and qualification

The kernel calculation uses only products in the given table, central corrections and the finite coset bound on a list of $m-2$ generators. In particular it does not use a universal central extension or an unbounded presentation argument. The estimate $m-3\ge5$ is essential for the three-cycle centralizer used here. No claim is made here for degrees six or seven. This proof also needs $L$ itself to be quasisimple. With a noncentral odd kernel an involution of the lift projecting to the central involution need not centralize its own lift, so the last contradiction in (6) requires additional work.
