# T15.N. The two orientations in odd linear dimension

## 1. Result

Let $G$ be nonabelian simple with $K_C(G)$, $t$ an involution, $H=H_t$, $X=X_t$ as in [Outer](Outer.md), and
$$
     S\lhd X,\quad S=\operatorname{PSL}_{2r+1}(q),\quad
             q=2^f,\quad r\ge28,\qquad C_X(S)=\langle\bar t\rangle .
                                                                    \tag{37}
$$
By [Covers](Covers.md) and [Theorem R](Roots.md) the rank-one projected centralizer hypothesis suffices for a normal component of the indicated quotient type.

**Theorem N.** Under (37), for the elementary group $V$ constructed below and its proper normalizer $M$, every Sylow 2-subgroup $P$ of $M$ containing the lifted shears is properly contained in a 2-subgroup of $G$. In $P$ there is a second normal elementary subgroup $V'$ conjugate to $V$ and of the same order, giving the **opposite** rectangle orientation at $t$. If $O_2(Y/O(Y))\ne1$ in the notation of §3, then a duality must occur in the action of $X$ on $S$. In all cases the outer index $[X:S\langle\bar t\rangle]$ must be even. Its proper-section inputs are exactly those of [Sections §6](Sections.md).

## 2. Finding a moving stabilizer without a transitivity assumption

Use $m=fr(r+1)$. Let $A$ be either kind of maximum rectangle in $S$, and use the same letter in a lift $E=\langle t\rangle\oplus A$ in $H$. The two kinds are distinguished by the dimension $r$ or $r+1$ of the common image space on the natural module. Every involution of $S$ occurs in each kind. The maximal elementary rank in $\operatorname{Aut}(S)$ is $m$, with all groups of that rank rectangles in $S$, by [Crossing §5](Crossing.md). For the binary field the only possible outer involution is a duality and the odd-dimensional symplectic bound in that proof has gap greater than one, so the same assertion holds. In particular equality in the elementary rank bound $m+1$ in $H$ gives a lift of a rectangle times $t$. There may be two $H$-orbits at equality.

By [Outer §2](Outer.md) the set $\mathcal D=E\cap t^G$ contains a member other than $t$. At every $u\in\mathcal D$ the group $E$ is a maximum elementary group through $u$. Hence the subgroup of $N_G(E)$ centralizing $u$ induces a special product on the corresponding rectangle hyperplane $A_u$ and fixes $u$. The fixed space of that product on $E$ is just the line of $u$. Consequently the sum of all vectors in $\mathcal D$, fixed by all these products, is zero. Counting the $t$ coordinate as in [CrossingShears §8](CrossingShears.md) forces $t+X_1\in\mathcal D$ for every rank-one matrix $X_1$ in $A$.

Take $u=t+X_1$. In coordinates with dimensions $r,r+1$, the involutions of minimum difference rank in the special product at $t$ give the family of $(r+1)$-factor lines in (23). Realize all these images in the derived group of the stabilizer of $X_1$ by §9 there, using the fourth coordinate as in [Outer §3](Outer.md) over the binary field. Their actions lie in the special product at $u$ by the same field and determinant argument. Their difference images lie in $A_u$ and span $A$, giving equality. By the one-family argument there, the two tensor structures now induce the same special product on $A$. Here no transporter is required to start with. Indeed the identity from $A_t$ to $A_u$ in their two choices of tensor coordinates is the additive bijection to which the one-family proof applies, ordering the two factors by dimension in both coordinates.

As in [Rectangle §4](Rectangle.md), multiplying lifts fixing different points and taking conjugates gives the full shears moving $t$ through $t+A$. Thus the transporter is now obtained. At $t$ there is no duality preserving this rectangle since the two subspace dimensions differ. Every nonidentity involution in the stabilizer on $A$ has difference rank at least $fr$, by the linear tensor calculation or the semilinear fixed-space bound. A second hyperplane with full shears would contradict this by the binary rank-one construction there. In particular $N_G(E)$ preserves $A$.

The construction of [Outer §4](Outer.md) applies through the elementary lift $Q=V\rtimes\langle t\rangle$ and (34). Specifically the special complement and commutator proofs use a factor of dimension at least three, the modulo-four obstruction uses four coordinates of one factor, and the test on $C_G(E)$ uses the common image and matrix units. We have
$$
 |V|=2^{2m},\qquad C_V(t)=[V,t]=A,\qquad
 M=N_G(V),\quad C=C_G(V)=V\times O(C),\quad Y=M/C.
$$
This step uses neither fusion on $M$ nor a Sylow assertion about it. Also $V$ cannot contain a conjugate of $t$ by the elementary order bound.

## 3. Fusion without first identifying the orientation

Let $b\in M\cap t^G$. We need a common conjugacy calculation **inside $M$**, even if the orientation of $C_V(b)$ in $H_b$ is initially unknown. The elementary bound at $b$ gives
$$
          [V,b]=C_V(b)=A_b,\qquad |A_b|=2^m,\qquad
                E_b=\langle b\rangle\oplus A_b .
$$
The projected rectangle hyperplane of $E_b$ is exactly $A_b$. Indeed the construction of §2 at $b$ gives every element outside its rectangle as a conjugate of $b$, whereas $V$ contains no such conjugate. Now $V\langle b\rangle$ is the full Sylow lift of the shears on $E_b$, by its action and order. The same proof of (34) at $b$ therefore yields
$$
       1\longrightarrow \langle b C\rangle
         \longrightarrow C_Y(b C)
         \longrightarrow W_b\longrightarrow1 ,                 \tag{38}
$$
where $W_b$ contains the two-sided special groups of degrees $r,r+1$, and has only determinant and common field operations beyond them. To see the normalization of $V$ by corrected lifts here, use its uniqueness as an elementary group of order $2^{2m}$ in $V\langle b\rangle$. The kernel in (38) follows by the odd lifting and fixed-space argument of [Normalizer §7](Normalizer.md).

Put $J=Y/O(Y)$. As in [Tensor §1](Tensor.md), for the image $s_b$ of each $b$ the centralizer has two nonabelian composition factors $L_r,L_{r+1}$ with $L_i=\operatorname{PSL}_i(q)$, and every soluble normal subgroup has only possible involution $s_b$. This uses (38) and the centralizer of the special product on $A_b$. Apply [Sections §1](Sections.md) at both dimensions to the proper sections of $M$. If $O_2(J)\ne1$, the fixed points there of every $s_b$ give $O_2(J)=\langle s_b\rangle$ by normalizer growth. All $s_b$ are then equal and $J=C_J(s_t)$. There is a homomorphism from $J$ to an abelian 2-group nonzero on $s_t$. To check this in (38) at $t$, quotient $C_Y(tC)$ by the lifted special product, which meets $\langle tC\rangle$ trivially. The remaining group is a central order-two extension of a group with a normal odd diagonal subgroup and cyclic field quotient. As in [Outer §5](Outer.md), remove the odd complement over the diagonal subgroup. The resulting central extension of a cyclic group is abelian, detecting $tC$ in its 2-primary quotient. This homomorphism factors through $C_J(s_t)$ by odd lifting.

Otherwise $E(J)$ is self-centralizing with trivial center. For every $s_b$, exactly two orbits of simple factors occur as in (35) of [Tensor §1](Tensor.md), now one each for the distinct degrees $r,r+1$. The proof there applies since the two special groups in (38) are perfect and have images inside the layer, using at most four positions. The groups $L_r,L_{r+1},\operatorname{PSL}_r(q^2),\operatorname{PSL}_{r+1}(q^2)$ have strictly increasing orders in this order, by the linear order formula. Hence the simple factors determine which case of (35) occurs at each degree, independently of $b$.

There is a homomorphism of $J$ to an abelian 2-group **taking the same nonzero value on all the $s_b$**, which is enough for transfer and needs no conjugacy of the possibly different outer corrections. Indeed choose a degree at which the action of $s_t$ is nontrivial, possible since $C_J(E(J))=1$. The orbit at that degree is intrinsically determined by the orders. For a pair use the sign on those two positions. For field type take the field projection at that single position followed by its 2-primary quotient. Either gives the required value on all $s_b$.

In both cases this homomorphism inflates to $M$ and gives the same nonzero value on all $M\cap t^G$. Thus $P\in\operatorname{Syl}_2(M)$ containing $Q$ cannot be Sylow in $G$, by transfer to $G$. An abelian image of this kind is weaker than conjugacy of all such elements in $M$.

## 4. A second normal elementary subgroup

Take $g$ normalizing $P$ in a larger 2-group but outside $P$. Then $g\notin M$ and $V'=V^g$ is another normal elementary group of $P$. At $t$ the argument of §3 gives $A'=C_{V'}(t)$ of rank $m$ and a full rectangle in $M_t=S$ upon projection. This applies to $V'$ by transport from $V$, since $t\in P$ normalizes it. The two groups $A,A'$ normalize each other by the normality of $V,V'$ in $P$ and centralization of $t$. Thus the corresponding natural subspaces are comparable by inclusion. Indeed if the radical of a subspace $U$ preserves a subspace $U'$ with a vector outside $U$, the images of that vector under all shear differences span $U$, so $U\le U'$.

If the dimensions agree, the two subspaces and hence the two projected rectangles agree. The two actual rectangles then coincide by injectivity of the odd projection on $P\cap H$. Both $V\langle t\rangle$ and $V'\langle t\rangle$ are Sylow lifts of the shears on this one $E$, and their product group inside $P$ is still a 2-subgroup of the same preimage. Thus they agree, forcing $V=V'$ by the elementary order. This is impossible, so the orientations at $t$ are opposite.

If $O_2(J)\ne1$, the equality $s_b=s_t$ for $b=t^g$ gives $bC$ conjugate to $tC$ by odd lifting, then $b$ conjugate to $t$ in $M$ as in [Normalizer §7](Normalizer.md). Indeed a coset difference in $V$ belongs to $A$ by squaring and is removed by $V$, and an odd difference is removed by the odd kernel. Write $b^h=t$ with $h\in M$. Now $V'{}^h$ still normalizes and is normalized by $V$, is distinct from it, and is normalized by $t$. The two orientation argument above still works. For equality of the actual rectangles in the equal-dimension case use the 2-group $(VV')^h\langle t\rangle$, since the normality relations make it a 2-group. But $gh\in H_t$ carries $V$ to $V'{}^h$, so the opposite orientations force a duality in $X$. This proves Theorem N.

Suppose instead $O_2(J)=1$ and the outer index $[X:S\langle\bar t\rangle]$ is odd. In (38) the two-sided linear group has odd index over its special product and the field image is odd. By (13) the centralizer of $s_t E(J)$ in $J/E(J)$ has 2-part two. Normalizer growth forces the entire Sylow 2-subgroup there to have order two. Since $b=t^g$ belongs to $P$ and $s_b E(J)$ is nonidentity by the orbit descriptions of §3, we have $s_b E(J)=s_t E(J)$. Inner adjustment on each field or exchanged orbit as in [Sections §§4–5](Sections.md) now gives conjugacy by $E(J)$, and the same lifting argument as in the preceding paragraph gives $b^h=t$ for $h\in M$. Thus a duality occurs, contrary to the odd index. This proves the last assertion of Theorem N.

In the remaining layer case with even outer index the position signs distinguish neither the isomorphism twisting an exchange nor the orientation of the ambient natural subspace. No implication from equality of signs to conjugacy is assumed. The arithmetic bounds are those of [Outer](Outer.md), [Sections §7](Sections.md) and the two-species rectangle argument of [Crossing §5](Crossing.md), using $r(r+1)$ in place of $r^2$ matrix positions.

