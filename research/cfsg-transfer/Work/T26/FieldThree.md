# Rank three and a field operation on the first line

Use the [project hypotheses](PROJECT.md) with $p\ge5$, allowing $r_p(H)\ge3$, and suppose that $\Sigma\in\operatorname{Syl}_2(H/O_{p'}(H))$ normalizes and acts faithfully on a $p$-subgroup $P$ of elementary rank three. Use the lift notation of [22.7](../T22/Kernel.md) and its conclusion $r_p(C_P(A))\ge2$. The proof concerns the single natural plane after [22.4](../T22/Inactive.md), [I](Cubic.md) and [22.12](../T22/Opposite.md), with $E$ lying in $Q$ by [22.13](../T22/Radical.md). It also applies with a larger odd group as in [H](Field.md).

**Proposition H3.** A nonidentity field component in the action of $U$ on $E$ is impossible.

## 1. The odd group on the lines

The group $A\langle E^P\rangle$ is elementary and lies in $R=C_T(E)$ by 22.12. The translations are all present in $D_0=UR/R$, since a nontrivial field component moves a translation, normality gives a nonidentity translation in $D_0$, and the normal subgroup of $M/C$ in D2 §2 supplies all the torus conjugates. Write
$$
               A'=\langle\Delta^P\rangle,\quad P_*=C_P(A').
$$
By [D2 §§1,3–5](DoubleDrop.md) we have
$$
                     P/P_*\text{ cyclic},\qquad r_p(P_*)\ge2.
\tag{1}
$$
Here are the hypotheses for that use at rank three. Section 1 there only requires the plane in $C_P(A)$, the commuting translates, and a plane in $C_P(I)$ if that subgroup is noncyclic. Sections 3–5 use the translations just established and the sign weight bound at $m\ge2$, with no lower bound on rank in that calculation. They force $r_p(C_P(I))\le1$, so its image $P/P_*$ is cyclic. Restrict to an elementary triple for the displayed rank conclusion. This argument makes no assumption about the rank of the fixed subgroup of a 2-group beyond the explicit plane hypothesis in §1 of D2.

Use the **full** group $P$ and put
$$
     E_0=\{v\in E:[v,U]\le\Delta\},\qquad
     V_0=\langle E_0^P\rangle,\qquad Y=UPT_1 .
$$
We have $\Delta\le E_0$, and $E_0$ contains a vector with nonzero second entry by the fixed subfield. Thus $C_T(E_0)=R$. We have $A'\le V_0\le Q$ elementary, both spaces normal in $Y$, and $[V_0,U]\le A'$. Every nonzero member of $A'$ has centralizer in $H$ by (1). A nonzero vector in $E$ outside $\Delta$ lies on a different controlled line and has centralizer in $H$ prime to $p$. Thus $P$ acts faithfully on $V_0$ and on the sum of its simple $Y$-factors. In particular $C_T(V_0)\le U\cap R$ and for elementary $B\le T/U$ any elementary subgroup over $B$ has displacement cost at least $m\,r_2(B)$ on $V_0$ by the graded argument of [Z §2](Signs.md).

## 2. Correcting a difference with a moving target

Let $B$ be an elementary subgroup of $T/U$ and take a $B$-invariant elementary triple $F$ in $P$ with faithful $B$-action by [22.1](../T22/Sectional.md). Put $\Xi=F\cap P_*$, of rank at least two. We prove that if $v$ belongs to a single binary $F$-weight summand of $V_0$, including the zero-weight one, and $x=tu$ with $u\in U$, $t\in T_1$ projecting into $B$, then $[v,x]$ is centralized by an element of order $p$ in $H$.

Let $\lambda,\lambda'$ denote the weights of $v,v^t$, up to Frobenius. If their restrictions to $\Xi$ are dependent, their common kernel there fixes both vectors and all of $A'$. This suffices since
$$
                        [v,x]=[v,t]+[v^t,u].
$$
Otherwise we need the correction in [22.10 §2](../T22/Layers.md) although $U$ may act nontrivially on $A'$.

Put $M=C_U(A')$. The image of $M$ is a binary $\Xi$-invariant space of maps $V_0/A'\to A'$ by differences. Write $D_u:V_0\to A'$ for the linear map $w\mapsto[w,u]$. This map need not vanish on $A'$. For $a\in\Xi$ one has $u^a u^{-1}\in M$ and
$$
           D_{u^a u^{-1}}(w)=(D_u(w^{a^{-1}})-D_u(w))^{u^{-1}}.
$$
Indeed $a$ fixes $A'$ and normalizes $U$. Conjugating the operator $u^a u^{-1}$ by $u$ removes the postcomposition with $u^{-1}$ on the right. To see this, $u$ acts trivially on $V_0/A'$ and the difference of a member of $M$ vanishes on $A'$. Thus **each** difference $D_u\circ a^{-1}-D_u$ belongs to the image of $M$ as a map $V_0\to A'$. In particular every nonzero $\Xi$-weight component of $D_u$ grouped with its Frobenius conjugates belongs to that image. Indeed subtract the average of $D_u$ on $\Xi$ to remove its fixed component, and project within the invariant image by the ordinary weight projections. Their sums on Frobenius orbits descend to the binary field.

Take the component of weight $-\lambda'|_\Xi$ and its Frobenius conjugates. Since $\Xi$ acts trivially on $A'$, this is the part of the map on the domain summand of $\lambda'|_\Xi$. It equals $D_u$ on $v^t$ and is zero on $v$ by independence. Choose $u'\in M$ inducing it. We now have exactly
$$
                              [v,x]=[v,t]^{u'} .
$$
The common kernel of $\lambda,\lambda'$ on $F$ contains a line and its $u'$-conjugate proves the assertion.

## 3. The two endpoints and the return

Use the nearest noncommuting pair in the graph of $Y,X$ as in H §2, placing $V_0$ at the $Y$-vertices. The centralizer conditions of §1 give passage to both end edges. At different $H$-labels argue as follows, using subscripts $i,j$ for the copies. By §2 and the control of $A'_i$, every commutator of a weight generator of $V_j$ with an element of $A'_i$ vanishes, since it belongs to $A'_i$. Thus $[A'_i,V_j]=1$, and symmetrically. Also $A'_i\cap A'_j=1$ by the control and the centralizing planes. Write $B_i$ for the image of $V_j$ in $T_i/U_i$ and $k_i$ for its rank. It acts trivially on $P_i/P_{*i}$: take the simple $Y_i$-factors on $A'_i$, where $U_i$ acts trivially and the odd image is faithful by triangularity. Therefore all nontrivial signs of $B_i$ on $F_i$ occur on $\Xi_i$, which has cyclic quotient in $F_i$.

The rest of [Z §3](Signs.md) applies with $V_i/A'_i$ and $\Xi_i$. Explicitly if $k_i\ge k_j>0$ or $k_i>0=k_j$, then $V_i^0=V_i\cap U_j$ has codimension $k_j$. When $k_i=1$ a moved weight of $F_i$ on $V_i$ must occur on the quotient, since the action on $A'_i$ fixes all weights there. Such a moved weight exists by faithfulness on $F_i$ and of $F_i$ on $V_i$. On that binary summand the cost on the quotient is at least $m>k_j$. Therefore a lifted vector in $V_i^0$ from that summand has a nonzero difference in $A'_j$, impossible by §2. At $k_i\ge2$ choose two independent nontrivial signs on $\Xi_i$. In the quadratic action on $V_i/A'_i$ the positive kernel of either sign fixes the weight spaces meeting its axis nontrivially. Its differences on $V_i^0$ are fixed by the axis modulo $A'_i$, hence actually fixed by oddness because the axis centralizes $A'_i$. They belong to $A'_j$, so they vanish. The two kernels give $[V_i^0,V_j]=1$, contradicting the cost at least $m k_i>k_j$. Thus $k_i=k_j=0$ and the endpoint groups commute, impossible.

At equal $H$-labels take two noncommuting generating copies of $E_0$ and enlarge them to the respective full copies of $E$. They are inside the same $Q$ and normalized by it, since each is a conjugate under the corresponding $H$ of a group normalized by its Sylow 2-subgroup containing $Q$. Relabel by simultaneous conjugacy so that one copy is $E$ at the original point. The field argument in [H §§3–4](Field.md) now gives $R\cap U\triangleleft X$ and the return contradiction. It uses no original agreement of the two first lines, since the equal lines follow from the reciprocal full shear actions. This proves H3. $\square$

The correction in §2 uses linear maps on binary spaces of dimension at most the table order, averaging over at most $|P|$ elements and the weight projections of 22.10. In particular the argument does not require a lift centralizing $A'$ in an arbitrary coset. All other bounds are those of D2 and H.

