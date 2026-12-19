# The centralizer of the normal four-space has elementary center exactly that four-space

**Theorem Z.** In the hypotheses of Theorem F with the empty-test assumption and primitive inequality (R) from [Moving](Moving.md), $F=\Omega_1 Z(P)=V$. In particular $P$ is nonabelian by [Kernel K1](Kernel.md).

Assume $F>V$. By K1 the action of $T/P$ on $F$ is binary regular of degree eight. For an elementary subgroup of $T$ of image rank $r>0$ on $F$ the fixed codimension is $8-8/2^r$, at least $3r$ since $r=1$ or $2$. Comparing a largest elementary subgroup $A$ with $C_A(F)F$ forces $A\le P$. Thus $J(T)=J(P)$.

Take any minimal escape $H$ as in Theorem F, $Q=O_2(H)$. The K1 inclusion and commutation proof works verbatim in $H,Q$ since it uses the series test there. Hence $F\le Q$ and
$$
                      X=\langle F^H\rangle\le P\cap Q
                  \quad\text{is elementary abelian}.
$$
The normalizer $N_G(F)$ is in $M$, since it contains $T$ and $N_M(P)$ whose action moves $z$. Therefore $H$ does not preserve $F$. Put $L=O^2(H)$, $W=[X,Q]$, $D=X/W$. The proof of Pairs, §4 gives $[L,\Omega_1 Z(Q)]=1$.

We show $X$ has at least two moving factors, using a simplified scalar argument in the setting of [T17, Orbit §1](../T17/Orbit.md). The module $D$ has a moving factor by the coinvariant argument of Moving, §1 since $H$ does not preserve $F$. Suppose there is only one in $X$. Then $L$ fixes $W$ pointwise. The action of $K=Q\cap L$ on $X$ consists of linear displacements $D\to W$. Denote its image in that space by $K_1$. This is an $H$-module under conjugation. Put $R=[K_1,L]$.

First $R\ne0$. Otherwise $[Q,L]$ acts on $X$ through a subgroup centralized by the action of $L$. For $q\in Q$ and an odd-order $c\in L$, the displacement of the image of $q$ under conjugation by $c$ then has $2$-power order and is fixed by $c$, hence trivial by iteration. Thus the actions of $Q,L$ commute. Since $L$ fixes $[X,Q]$, the group $Q$ then fixes $[X,L]$, by commuting difference operators. But $C_X(Q)\le\Omega_1 Z(Q)$ is fixed by $L$, so again iteration by odd-order elements forces $[X,L]=1$, impossible.

We include the projection argument to account for a possible nontrivial $H/L$-action. For every functional $\lambda$ on $W$ the scalar projection of $R$ lies in $[D^\vee,L]$ since $L$ fixes $W$. Choose a complete $H$-invariant flag in $W^\vee$ using the $2$-group image of $H$, and take a functional $\lambda$ at the first step with nonzero projection of $R$. Earlier steps vanish on $R$, so this projection $R\to [D^\vee,L]$ is $H$-equivariant. Its image equals its commutator with $L$ by $[R,L]=R$. The latter equality holds since for each odd-order element the image of its difference operator equals the image of its square as an operator, by averaging. Therefore the image uses the unique moving factor of $D^\vee$ and $L$ acts trivially on the quotient of $D^\vee$ by that image. Thus the image is exactly $[D^\vee,L]$.

Restrict these displacements to $F$. The restrictions of the scalar projections span the restriction of $[D^\vee,L]$, already attained by the chosen projection. This restriction is nonzero since the $H$-translates of $F$ span $X$. Its dimension is the codimension in $F$ of the common kernel of the displacements, and it is at most the rank of the group of restricted displacements. The latter group is induced by elements of $K$ and acts on $F$ as an elementary subgroup of $T/P$. This contradicts the strict regular-action estimate. We have proved the claim about two moving factors.

Finally some largest elementary $A$ of $T$ lies outside $Q$. Otherwise $J(T)=J(Q)=J(P)$ would be normalized by $H$ and $N_M(P)$, contradicting the two maximal locals. For $B_*=A\cap Q$, $a=\log_2|A:B_*|>0$, $b=\log_2|B_*:C_{B_*}(X)|$, we have
$$
                 2a\le d_X(A)\le a+b,\qquad
                 3b\le d_X(B_*)\le d_X(A).
$$
The first lower bound uses (R) twice. The upper bound is comparison with $C_A(X)X$. For the second lower bound order the translates of $F$ and successively restrict to the subgroup of $B_*$ centralizing the preceding translates as in Moving, §4. Each new image of rank $r$ gives at least $3r$ new dimensions by the regular action. These inequalities imply $a\le b$ and $2b\le a$, a contradiction.

The extra linear spaces are contained in spaces of functions on groups of order at most $|G|$ with values in the same table, or their binary duals. With subgroup masks and binary row reduction as in Moving, all the new operations and inductions have primitive recursive bounds. The proof is conditional only on the previously specified inputs and gives no reason to assume $P=C_G(V)$.
