# B5 · A noncentral involution excludes larger blocks even with shared centres

**Result.** Keep the hypotheses of [Blocks.md](Blocks.md) concerning universality, maximal simple quotient order and centralizer transfer, with $s=r_2(J)\ge2$. If $J$ contains a noncentral involution, a block of size $k\ge3$ is impossible, **without any restriction on factor intersections**. In combination with the preceding result, a remaining larger block would have every involution of every factor central and every two factors intersecting in even order.

This paper argument has two ingredients. First a 2-group kernel estimate replaces the direct product assumption in the Sylow orbit argument. Then a maximal tuple containing a noncentral element rules out degenerate growth of the ranks. We continue the notation of Blocks.

## 1. A kernel estimate for a central product

Suppose $P$ is a finite 2-group of rank at least two and order $p_0$. Let
$$
                        Y=P_1\cdots P_k
$$
be a product of $k\ge3$ pairwise commuting copies of $P$. Allow central identifications. Assume
$$
          P_i\cap P_j\le P_i'\cap P_j'\quad(i\ne j).
$$
Let $f:Y\to H$ be any homomorphism where $H$ is a quotient of a subgroup of $P$. Then $\ker f$ contains a four-group inside the product of two of the factors.

If one pair has trivial intersection, restrict to it. If each restriction has nontrivial kernel take one involution in each. If one restriction is injective, its image is the whole image by the order bound, and the kernel on the pair projects bijectively onto the other factor, which has rank at least two.

Otherwise all pairwise intersections are nontrivial. Suppose for contradiction that there is no such four and put $U_i=P_i\cap\ker f$. No $U_i$ is trivial. Indeed if the restriction to $P_i$ is injective, $f(P_i)=H$ and $f(P_j)$ is central for $j\ne i$. Hence $P_j'$ is killed, contradicting the injectivity on the nontrivial intersection. Thus every $U_i$ and every kernel on a pair has a unique involution. Indeed in a 2-group any second involution besides a central one supplies a four. These groups are cyclic or generalized quaternion by [the rank-one 2-group argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/RankOne.md). Their unique involutions agree since the $U_i$ commute with one another.

We may select two factors $P_1,P_2$ such that each $U_i$ for $i=1,2$ is cyclic and is contained in another factor. To see this, if some $U_j$ is generalized quaternion, every other $U_i$ has order two. In the rank-one kernel on that pair the centralizer of the nonabelian subgroup $U_j$ has order two. This follows from the quaternion presentation because a nonabelian subgroup contains a rotation of order at least four and an element outside the rotations. Otherwise all $U_i$ are cyclic, and every pair generates an abelian group of rank one, hence cyclic. The subgroups are then comparable by inclusion. Take the two of smallest orders, both contained in a third. This proves the selection. In particular $U_1,U_2$ are central in $P_1P_2$, each contained in the derived group of its own factor by the intersection assumption.

Set
$$
 W=P_1\cap P_2,\quad w=|W|,\quad u_i=|U_i|,\qquad
 U=P_1P_2\cap\ker f .
$$
The order bound on the image gives $|U|\ge p_0/w$. For $i=1,2$ and the opposite index $j$, put $D_i=P_i\cap U P_j$. The image of $U$ in $P_1P_2/P_j=P_i/W$ gives
$$
             D_i/W\cong U/U_j,\qquad |D_i|=w|U|/u_j.
$$
When $D_i$ is abelian, transfer in $P_i$ from $D_i$ to itself as target shows
$$
                    u_i \ \mid\ [P_i:D_i].
$$
Indeed on a generator of $U_i$ transfer takes the index power by centrality, and the transfer homomorphism kills $P_i'$ containing this generator. This uses the calculation of [Quaternion §1](Quaternion.md).

* If $U$ is cyclic, both $D_i$ are abelian since each is cyclic modulo the central $W$. Thus
  $$ u_1\le p_0u_2/(w|U|)\le u_2 $$
  and conversely. Equality gives $u_1=u_2$ and $|U|=p_0/w$.
* If $U$ is generalized quaternion, both $U_i$ are central in it and hence each equals its centre of order two, contained in $W$. Since $f(D_i)\le f(P_j)$ commutes with $f(P_i)$, we have $D_i'\le U_i$. Thus $D_i/W$ is abelian. The quotient of $U$ by its central involution is abelian only when $|U|=8$. At least one $D_i$ must be abelian. Otherwise take generators $x,y$ of $U$ and write $x=x_1x_2$, $y=y_1y_2$ with entries in the respective factors. For each $i$, $x_i,y_i$ generate $D_i$ modulo $W$, so $[x_i,y_i]$ is the common involution. Multiplying these commutators gives $[x,y]=1$, impossible. Transfer with the abelian $D_i$ now gives $2\le 2p_0/(w|U|)\le2$, again proving $|U|=p_0/w$.

Consequently in both cases $u=u_1=u_2$ and $|f(P_1P_2)|=p_0$. Thus $H=f(P_1P_2)$ is isomorphic to $P$, since $H$ is a section of $P$. It is nonabelian by the intersection assumption.

If $u=2$, the two commuting images have index two in $H$. Their intersection is central in their product, so $[H:Z(H)]\le4$. A nonabelian group with centre of index at most four has derived subgroup of order two. In fact its central quotient is a four, and the commutator of lifts of a basis generates the derived subgroup and has square one. Thus $P_i'=U_i$ for $i=1,2$ by the orders, making both images abelian, a contradiction.

If $u>2$, a third $U_j$ must be cyclic by the selection argument. Also $f(P_j)$ centralizes $H$ since the first two images generate $H$. Hence $P_j'\le U_j$ is cyclic. Therefore $H'$ is nontrivial cyclic of 2-power order. But it is generated by $f(P_1')$ and $f(P_2')$, both proper because each loses its nontrivial $U_i$. Two proper subgroups of a cyclic 2-group cannot generate it. This contradiction proves the kernel estimate.

## 2. Consequence for Sylow orbits

Let $K$ have Sylow 2-subgroup $P$, and let $Y$ as in §1 act on $K$ fixing $P$ pointwise. Then
$$
 K=\langle C_K(y):1\ne y\in P_iP_j\text{ for some }i\ne j\rangle .
$$
Indeed follow [Blocks §4](Blocks.md) on the Sylow $r$-subgroups for each odd prime $r$. There is a $Y$-invariant transitive $P$-orbit. Its group of permutations commuting with $P$ is isomorphic to a section of $P$. In the transitive action on cosets of a stabilizer $T$ such a permutation is determined by the image of the initial coset, which must itself have stabilizer $T$, so the possibilities are the cosets in $N_P(T)/T$. Conversely each such coset gives a commuting translation, using inverses if needed for the homomorphism convention. The kernel estimate supplies a four inside a two-factor product fixing a Sylow $r$-subgroup. The three centralizers generate that subgroup by the odd-prime argument there. The displayed equality follows by the same Sylow order count.

For application to a block take the $P_i$ to be Sylow subgroups of its factors. The intersection condition holds because a pairwise intersection is central in both corresponding quasisimple groups. The central 2-part of a perfect group belongs to the derived subgroup of a Sylow 2-subgroup by transfer as in Quaternion §1.

## 3. A noncentral commuting pair is impossible

Assume $k\ge3$ and $J$ has a noncentral involution. The argument of [Blocks §§1–2](Blocks.md) showing that a factor involution normalizing a different block fixes all its factors works without any intersection assumption inside a block. It uses only that the support of an involution on two factors leaves a spare factor, and uses an involution in the image of a diagonal for a swapped pair.

Suppose commuting factor involutions $x,y$ from different blocks $i,j$ exist with at least one of them noncentral in its factor. Form the tuple of nontrivial elementary abelian groups $E_B\le B$ ($B\in i$) and $E_K\le K$ ($K\in j$) in Blocks §3, their two products centralizing one another. We can retain the given $x,y$ in this initial choice. Take $y$ itself in its factor among the involutions fixed by $x$ and then $x$ in its factor when making the other choices. Maximize the sum of the individual ranks **subject to at least one coordinate containing a noncentral element of its factor**. Write $e_B,e_K$ for these ranks.

For a Sylow subgroup $P$ of a factor $K\in j$ containing $E_K$ and normalized by $E_i$, put $F=C_P(E_i)$. The fixed-subgroup and fixed-coset proofs of Blocks §3 give, for any distinct $B,B'\in i$,
$$
 F<P\quad\Longrightarrow\quad r_2(F)\ge r_2(E_BE_{B'}).
$$
No independence is assumed here. The map into $F$ is on the actual group $E_B E_{B'}$. If the opposite block $i$ has a coordinate containing a noncentral element, or some other coordinate of $j$ does, then we may replace $E_K$ freely by a maximal elementary abelian subgroup of $F$. Hence $e_K=r_2(F)$ in this situation.

There must be a noncentral coordinate on each side. Otherwise suppose just $i$ has any, say $E_B$. Every $E_K$ on the other side is central in its factor and therefore has rank less than $s$. Indeed any noncentral involution of that factor can be adjoined to a central elementary abelian group. Thus $F<P$ for $K$ and, for any $B'\ne B$,
$$
                   e_K\ge r_2(E_BE_{B'})>e_{B'} .
$$
The strict inequality uses $E_B\not\le B'$ since an element of $B\cap B'$ is central in $B$. For $B'$ we can replace its coordinate freely since $E_B$ remains. Its rank is strictly below $s$ by this inequality. Applying the same bound with the two blocks interchanged gives $e_{B'}\ge e_K$, impossible.

Thus both sides have noncentral coordinates and every individual replacement is free. If a coordinate of least rank has rank below $s$, take a noncentral coordinate $E_B$ of the opposite block and any other $E_{B'}$ there. The same strict inequality contradicts minimality. Every rank is consequently $s$, and the strict inequality rules out $F<P$ for every eligible Sylow choice.

The final paragraph of Blocks §3 now gives opposing systems of Sylow subgroups centralizing each other. Its commutator argument uses intersections of products of at most two factors from **different** blocks, always odd by uniqueness of attachment. The full Sylow product of $i$ normalizes each $K\in j$ and fixes the chosen $P_K$ pointwise. Apply §2 to this product. For any nonidentity 2-element in a two-factor product the involution power centralizes a spare factor of $i$. Thus each centralizer in the generating formula lies in $N_i$. This gives $K\le N_i$, impossible by the factor containment proof of Blocks §4.

## 4. From absence of such pairs to the result

Odd centre was covered already by Blocks. Suppose now the centre is even. Choose a central involution $b$ in a factor of block $j$. For **every** different block $i$, take a noncentral involution $a$ of one of its factors. These are not conjugate. Indeed their unique attached blocks would have to correspond, whereas one involution is central in the block product and the other has nontrivial simple projection.

Thus $|ab|=2d$ is even. The involution $w=(ab)^d$ centralizes both. The factor involution $aw$ commutes with the noncentral factor involution $a$, so by §3 its block is $i$. Consequently $w=a(aw)$ is an involution on at most two factors of $i$, attached to $i$. Now $b$ centralizes $w$ and therefore belongs to $N_i$. This holds for every block, including $j$ since $b$ belongs to its product. It puts $b$ in the intersection of the conjugate stabilizers, a normal subgroup of $G$ contained in a proper stabilizer. Simplicity excludes this.

All group choices in this argument are subgroups, sections and homomorphism images of finite tables with the same bounds as Blocks. In the kernel estimate the domain can be taken to be the actual product in $G$ and all pairwise intersections are fixed-mask computations. The proof uses the rank-one classification only for 2-groups, and transfer and orbit counts on finite lists. The remaining all-central case is not covered by the noncentral tuple maximization.
