# Commutator tensors in the Thompson subgroup

Keep [Pairing](Pairing.md), with $U=\langle V^H\rangle$, $U_0=C_U(L)$, $V_0=V\cap U_0$, $J=J(T)$ and $E=\Omega_1 Z(J)$. We prove
$$
                    [U,U^m]=1\qquad(m\in M_0=N_M(P)).
                                                                  \tag{T1}
$$
This assertion concerns the same $H$ throughout. The transported subgroups are inside $P$, whose largest elementary subgroups are exactly those of $T$.

## 1. Removing displacements arising from a choice of lifts

Use $H_*=\langle J,L\rangle$ and $X=U/U_0$. Its image on $X$ is the product $G_*$ of the separate $S_3$ or $S_5$ actions, by (B2). The image of $H_*$ on $U$ fixes $U_0$ pointwise. We prove that its extension by the displacement maps splits in coordinates. We may enlarge this image by $R$ from Pairing §1. This is a subgroup of the action of $H$, since the maps in $R$ are induced by elements of $Q$. It still fixes $U_0$. Its kernel on $X$ consists of maps $X\to U_0$ and is exactly $R$. Indeed take the preimage $K_*$ of this kernel in the subgroup of $H$ inducing the enlarged action. Every member of $K_*$ fixes $X$, hence fixes a moving composition factor. Its image in $H/Q$ therefore lies in $H_0/Q$ by [Primitive §1](Primitive.md), so $K_* /(K_*\cap Q)$ is odd. The image of $K_*$ on $U$ is an elementary $2$-group of displacements and is consequently already induced by $K_*\cap Q$. This whole image acts quadratically, and the dimension estimate of Pairing §1 using the spaces $V^h$ bounds its rank by $d=\dim R$. This gives equality.

Choose a linear complement to $U_0$ in $U$. In block coordinates, modulo $R$ the upper-right displacements of lifts of $G_*$ give a crossed homomorphism to
$$
               \operatorname{Hom}(X,U_0)/R .
$$
For instance for left actions with blocks $(1,f_g;0,g)$ take the class of $f_g g^{-1}$. The coefficient module is a direct sum of the same dual coordinate modules $R_i$ as in Pairing §2, by the complement argument there. Each crossed homomorphism is principal. In the binary plane case restrict to the normal product of order-three rotations and average, then use absence of fixed vectors. In the five-letter case use [Operators §5](Operators.md) on the normal alternating factors and again absence of fixed vectors. In either case, after subtracting the displacement giving the restriction, the cocycle vanishes on a normal subgroup with no nonzero fixed vectors. Comparing its values on $gn$ and $(gng^{-1})g$ proves it is zero. Changing the linear complement thus gives the enlarged action as
$$
                            R\rtimes G_* .                        \tag{T2}
$$
This statement is about induced automorphisms, and does not require a complement in the original subgroup of $G$.

## 2. The planes

In each coordinate $i$, index the individual signs by $k$, one in the binary plane case and two disjoint transpositions in the deleted case. In $R_i^\vee$, using the identification of (B2), let $e_k$ be the fixed sign vector, or the two-letter vector of the transposition. Each action is the transvection with displacement $x\mapsto (x,e_k)e_k$ for the indicated bilinear form. Within a coordinate the $e_k$ span a totally isotropic subspace of half the dimension. Write $D_i\le V_0$ as in (B2). Then
$$
       U\cap E=C_U(J)
           =U_0\oplus\bigoplus_k (e_k\otimes D_i).
                                                                  \tag{T3}
$$
Indeed for each largest elementary $A\le T$ equality in (O1) gives that $C_U(A)$ is the entire preimage of $C_X(A)$. Intersect over $A$ and use $U\le J$.

In (T2) each member of $J$ acts by a product of signs with a displacement from $R$. That displacement must annihilate the sum in (T3), so it belongs to the span of the separate $e_k$ in $R$. All of these displacements occur independently in the image. In detail, if $A$ projects to the signs on a subset, then its subgroup $B_0=A\cap Q$ has displacement rank $a$ in $R$, where $a$ is the size of this subset. Its displacements vanish on $C_X(A)$ by equality of fixed spaces. Formula (B2) forces them to belong to the span of the selected $e_k$, hence they fill this span. The displacement component of each element of $A$ vanishes on the same $C_X(A)$, since the entire preimage of that space is $A$-fixed. Hence multiplying by a member of $B_0$ realizes any prescribed sign from this subset in $A$ with zero displacement component. The subsets together cover all signs. Thus both the pure signs and the individual displacement maps occur in the image of $J$.

Choose $f_k$ in the relevant $R_i^\vee$ dual to $e_k$ under the form, with $(f_k,e_\ell)=0$ for all other indices of the coordinate. Put
$$
       Y_k= E\cdot(f_k\otimes D_i),\qquad
       C_k=[Y_k,J]=D_i\oplus(e_k\otimes D_i)\le E
                                                                  \tag{T4}
$$
in the chosen complement. Here $Y_k$ is an elementary subgroup of $J$ containing $E$, normal in $J$, and $Y_k/E$ has dimension two. The choice of dual vector does not change $Y_k$. The commutator pairing
$$
       (Y_k/E)\times (J/C_J(Y_k))\longrightarrow C_k
                                                                  \tag{T5}
$$
identifies $C_k$ with the tensor product of the two binary planes. On a vector indexed by $w\in D_i$, the sign gives $e_k\otimes w$ and the displacement gives $w\in D_i$. The actions at different indices are independent. In particular the planes $Y_k/E$ are permuted transitively by $T$. To check this last assertion directly, $T$ permutes the indices via conjugation on the sign groups and is transitive there. In $X$ the sum of the spaces $[X,a_k]$ on the individual signs $a_k$ gives the fixed subspace and $Y_k/E$ corresponds to the subspace of $X/C_X(J)$ killed by all projected displacements except the $k$-th. Both descriptions are equivariant. The $C_k$ for different indices are distinct by (T4).

## 3. Opposite tensor factors

Consider all $M_0$-transports of these groups $Y_k$. They still have common $J,E$ because $J=J(P)$ and $P\triangleleft M_0$. For two such groups $Y,Y'$ with $[Y,Y']\ne1$, (T5) gives
$$
        [Y,Y']=[Y,J]=[Y',J]=:C_* .
$$
A nonzero image of $Y'/E$ in $J/C_J(Y)$ has trivial common centralizer in $Y$ modulo $E$, since the tensor of two nonzero vectors is nonzero. Thus $Y/E$ injects into $J/C_J(Y')$. It is an isomorphism by dimension, and so is the opposite map. The displayed equality follows.

For each $Y$ the three planes $[y,J]$ for the three nonzero cosets $yE\in Y/E$ form one family of planes in $[Y,J]$. They have pairwise zero intersections and span the four-space. For a noncommuting pair as above these families are the two rulings of the same tensor product, the planes obtained by fixing respectively the first and second nonzero vector in a pure tensor. In particular the opposite family is determined uniquely by the first. Indeed in coordinates the first family is the two axes and the diagonal in the sum of two copies of a binary plane. A plane meeting all three in nonzero vectors must be the sum of the same line on both axes. This describes exactly the three planes in the other family. Thus each connected component of the noncommutation graph having an edge is bipartite.

There is also a restriction from the action on $V$. Each transported $C_k$ contains a distinguished two-space $D_i$ transported as well, in $V$. This is one of the three planes obtained by fixing the **second** tensor factor in (T5). For the two endpoints these distinguished planes, denoted $D,D'$, therefore meet in a line, being in opposite rulings. Thus $\dim(C_*\cap V)\ge3$. This excludes the deleted case and the case of a diagonal initial subspace in (B2), since then $C_k\cap V=D_i$ by (T3), (T4) and Pairing §4.

We are left with natural binary coordinates, with $V$ projecting onto the sum of all the fixed pairs of lines independently. There is an involution $a$ in the action of $M$ on $V$ with displacement image $D$ whose lift acts on $C_*$ as a shear on the second factor in (T5). Indeed take the element of $R_i$ evaluating nontrivially on $e_k$ in (B2) and transport by the given member of $M_0$. Its lift in $Q$ acts on $C_k$ by $e_k\otimes w\mapsto e_k\otimes w+w$ and fixes $D_i$ pointwise. Likewise the other endpoint gives $a'$ with image $D'$ and shear on the other factor.

Put $s=a-1$ and $t=a'-1$ on $V$. Both $st$ and $ts$ have image the nonzero line $D\cap D'$ by the tensor calculation. Thus $aa'-a'a$ has rank at most one, so the commutator has displacement rank at most one. Since there is no transvection it is trivial. Now $st=ts\ne0$, so the row spaces of $s$ and $t$ have a common nonzero functional. Consequently $d_V(\langle a,a'\rangle)\le3$. The involutions are distinct and commute, so [Displacement §4](Displacement.md) gives $\dim V=4$. By (B1) and (D4) the two independent-coordinate case is impossible.

Only a single natural binary coordinate remains. The orbit of $Y$ under $M_0$ has odd size since $T$ fixes the sole initial group. This group acts transitively on the graph by construction. If any edge exists all connected components have edges. Each has even size because the stabilizer of the component is transitive on it and must interchange the two parts of the connected bipartite graph. This contradicts the odd orbit size. Thus every pair of transported groups commutes. Their products contain $U$ and all its transports by (T3)–(T4), proving (T1).

