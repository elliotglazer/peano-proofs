# Fusion in the centralizer of the neighboring subgroups

Work under the active-center hypotheses of [CenterAction.md, §§1–2](CenterAction.md), without a class assumption. Let $\mathcal A=A^G$. Write
$$
      B_A=\langle T\in\mathcal A:[A,T]=1\rangle,\qquad
      N_A=C_G(B_A)=C_Q(B_A).
$$
Thus $B_A=P_A^*$ in [FixedKernel.md](FixedKernel.md). Here $A\le B_A\le Q$ by the conjugate-containment test, and $C_G(A)=Q$. Both $B_A$ and $N_A$ are normal in $M$. Use subscripts to transport all these groups to other vertices. We count a vertex as its own neighbor.

## 1. Unique placement of a 2-subgroup

If $B_A\le M_D$ then $A=D$. Indeed $A$ commutes with $D$ by the containment test, and every neighbor of $A$ commutes with $D$ by the same test. If $A\ne D$ this contradicts the neighbor argument in [Shears.md, §1](Shears.md).

Every 2-subgroup of $G$ containing $B_A$ lies in $M$. In fact a Sylow 2-subgroup of $M$ is Sylow in $G$ by CenterAction.md, §1, so the 2-subgroup lies in some $M_D$, to which the preceding paragraph applies. In particular
$$
       B_A,B_D\ \text{in a common 2-subgroup}\quad\Longrightarrow
                         \quad A=D.                                    \tag{1}
$$

For any subgroup $H$ of characteristic two containing $B_A$, we have
$$
                      A\le R=O_2(H)\le M .                             \tag{2}
$$
This strengthens [CenterAction.md, (5)](CenterAction.md) by replacing $Q$ in the hypothesis with $B_A$. We specify the changes in that proof. First $R\le M$ because $B_A R$ is a 2-subgroup. Hence $R\le M^h$ for every $h\in H$, and $R_0=R\cap Q$ still has $R/R_0$ inside $M/Q$. Set $E=R\cap A$. If all $E^h\le Q$ then $A$ fixes $\langle E^h:h\in H\rangle$ pointwise and acts trivially modulo it on $R$, exactly as there. This gives $A\le R$. Otherwise the product-of-differences estimate on $A$ in that proof gives $[R:R_0]=2$ and the transvections with a common functional. In the last paragraph of the [cycle calculation](CentralInvolutions.md), conjugate the transported transvections by the image of $B_A$ in place of that of $Q$. This suffices because $B_A$ fixes the target subspace pointwise as a subgroup of $Q$. Their inverse image $D_1$ is a 2-subgroup normalized by $B_A$, so $B_A D_1\le M$ by the preceding placement argument. Their image on the original target still has elementary rank greater than two, contradicting the bound for sections of 2-subgroups of $M/Q$. No other step in the calculation needs $Q\le H$.

## 2. Pointwise transport

Let $I\le N_A$ be nontrivial. Put
$$
                 H=C_G(I),\qquad
                 \mathcal A_I=\{T\in\mathcal A:I\le N_T\}.
$$
Then
$$
              \mathcal A_I=A^H,\qquad
              \langle\mathcal A_I\rangle\ \text{is elementary abelian}.
                                                                         \tag{3}
$$
Indeed, for $D\in\mathcal A_I$ both $B_A$ and $B_D$ lie in $H$. By Sylow conjugacy in $H$ there is $h\in H$ such that $B_A^h$ and $B_D$ lie in one 2-subgroup. By (1), $A^h=D$. Conversely conjugating by a member of $H$ preserves the defining condition. Since $I$ is a 2-group, $H$ is normal in the 2-local $N_G(I)$ and has characteristic two by the normal-subgroup argument in [FixedKernel.md, §2](FixedKernel.md). By (2), $A^H\subseteq O_2(H)\le M$. Hence its members commute with $A$ by the containment test and with one another by transitivity. This proves (3).

In particular $N_A\cap N_D\ne1$ implies that $A,D$ commute. In this case one element of $C_G(N_A\cap N_D)$ carries $A$ to $D$, by (3). That transport fixes the entire intersection pointwise. For any $M$-normal subgroup $Y\le N_A$ we obtain
$$
                      Y\cap N_D = Y\cap Y_D .                           \tag{4}
$$
The forward containment follows by applying that transport to any element in $Y\cap N_D$. The reverse follows from $Y_D\le N_D$. The equality also holds for trivial intersection. In particular $A\cap N_D=A\cap D$.

More generally $M$ controls conjugation between subgroups of $N_A$ in the following precise sense. If $I\le N_A$ and $I^g\le N_A$, there is $m\in M$ with $i^m=i^g$ for every $i\in I$. For $I=1$ this is automatic. Otherwise both $A$ and $A^g$ belong to $\mathcal A_{I^g}$. Choose $h\in C_G(I^g)$ carrying $A^g$ to $A$. Then $m=gh$ normalizes $A$ as required. In particular a member of $A$ which is conjugated into $N_A$ remains in $A$.

## 3. Further restrictions

If $D$ is a distinct neighbor, a nonidentity $z\in N_A\cap N_D$ cannot have a centralizer containing an elementary $p$-plane in $M$. Otherwise uniqueness puts $C_G(z)$ in $M$, using the characteristic involution of $z$ if necessary. This puts $B_D$ in $M$ and forces $D=A$. The same proof excludes $z$ fixed by a $p$-plane whenever $z\in N_D$, even without $z\in N_A$. In particular
$$
                C_{N_A}(U)\cap N_D=1,\qquad
                [N_A:N_A\cap N_D]\ge |C_{N_A}(U)|.                    \tag{5}
$$
The index follows by injecting coset representatives from the fixed subgroup.

Let $X$ be any $M$-normal subgroup with $A\le X\le N_A$. Its normalizer is $M$ by maximality of the 2-local. Distinct intersecting conjugates of $X$ therefore occur only at adjacent vertices of $\mathcal A$, by (3). For such a pair $X,X_D$ the full intersection is fixed by a conjugator carrying $X$ to $X_D$, by (4) and pointwise transport. If $X$ is abelian, the conjugates of $X$ containing any nonidentity $I\le X$ form a single orbit under $C_G(I)$ as well. Indeed the same orbit argument works since $I\le X_D$ implies $I\le N_D$, and $I\le X$ guarantees the converse by (4). No claim that arbitrary abelian $X,X_D$ commute follows from this alone.

The arguments depend on the active-center case through the containment and rank tests. They supply a fusion restriction on $N_A$ but do not show that $N_A=Q$.
