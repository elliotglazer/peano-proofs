# The single natural plane without field action in the kernel

Use [H](Field.md) at $p\ge5$, with the normalized odd group $P$ of elementary rank at least four on which $\Sigma$ acts faithfully. Thus $D_0=UR/R$ consists of all translations, with $E\le Q=O_2(H)$ by [22.13](../T22/Radical.md). The Sylow quotient $T/R$ is still allowed a field group.

**Theorem P4.** Under the [project hypotheses](PROJECT.md), at $p\ge5$ there is no $p$-subgroup of $H/O_{p'}(H)$ of elementary rank at least four normalized by a Sylow 2-subgroup of that quotient with faithful action by the latter. This is conditional on the internal catalogue and earlier local calculations in [Verification](Verification.md).

By [V](Visible.md), [I](Cubic.md), [Z](Signs.md), [C2](Coordinates.md), [D2](DoubleDrop.md) and H only the present case remains. We give the same-label centralizer argument suggested by T22 in full to specify its rank requirements.

## 1. The two endpoints

The first line $\Delta$ lies in $A=\Omega_1 Z(U)$ and is therefore controlled by $P_0=C_P(A)$ of elementary rank at least three. As in H §1, each element of $E\setminus\Delta$ has centralizer meeting $H$ in order prime to $p$. Set
$$
                       V=A\langle E^P\rangle\le Q .
$$
By C2 this is elementary and normal in $Y=UPT_1$. We have $[V,U]\le A$ by the translation action on each $E^a$. On the sum of simple $Y$-factors of $V$, $U$ acts trivially and $P$ acts faithfully by the opposite-line test and triangularity. Thus $C_T(V)\le U\cap R$, since $V$ contains $E$ and $\Sigma$ acts faithfully on $P$.

Use the same nearest noncommuting endpoint groups as in H §2, now with $Y,U,V,E$ in place of $Y_0,U_0,V_0,E_0$. Their groups pass to both end edges as before. The labels $H_i,H_j$ cannot differ. In fact the two-group comparison of [22.10 §§2–3](../T22/Layers.md) only requires $A\le V$, $[V,U]\le A$, the two centralizer assertions, the cost on the sum of simple factors and the rank of the centralizing subgroup. It does not use strictness in those sections. The detailed extension to the present elementary rank is [Z §3](Signs.md). Thus different labels would force commutation.

With the same $H$ the two copies of $A$ centralize the common $Q$ since $A\le Z(Q)$. Some two conjugates of $E$ must therefore fail to commute. All the assertions in H §3 through the field coordinates of $R^+/J$ follow, after simultaneous conjugacy setting the first copy to $E$. In particular put
$$
      L_s=R\cap Q_s,\quad J=\bigcap_s L_s,\quad
          R^+=\langle L_s:s\rangle,\quad O=\langle B^X\rangle ,
$$
where $s$ ranges over the projective points and $B$ is the second, noncommuting copy. Then $L_s/J$ are the axes of a sum of natural modules, $E\le J$, $J$ is elementary,
$$
      [R,O]\le R^+,\qquad [J,O]\le E,\qquad [J,R^+]\le E,
       \qquad [L_s,B_s]\le\Delta_s .
\tag{1}
$$
These are [22.12 §§2–4](../T22/Opposite.md), with $L_s$ in place of the groups there. For the third containment, $R^+=[R,O]J$ by generation on the axes, $R$ centralizes $E$, and $J$ is elementary. Also $Q'=\Delta$ since $L_\infty'\le\Delta$ by the alternating pairing on the axes in 22.12 §4, $Q=L_\infty B$ and $[E,B]=\Delta$. Hence $\Delta$ is normal in $H$.

## 2. All vectors of $J$ outside the first line have an escaping centralizer

We claim
$$
                     C_X(v)\not\le M\qquad(v\in J\setminus\Delta).
\tag{2}
$$
Put $J_0=C_J(R^+)$. If $v\notin J_0$, the map $R^+/J\to E$ by commutation with $v$ is nonzero, linear and $O$-equivariant by (1), since $[v,O]\le E$ is centralized by $R$. The image is all of the natural module by transitivity on nonzero vectors. Thus the difference of $v$ by any member of $O$ outside $M$ can be canceled by a member of $R^+$, proving (2).

On $J_0$ the action of $O$ factors through $\mathrm{SL}_2(q)$, as in 22.12 §4. To recall the kernel check, $R$ centralizes $J_0$ since $[R,O]\le R^+$ makes the actions of $R,O$ commute on $J_0$ and $[J_0,O]\le E$. Thus $[J_0,R]$ is $T$-normal and fixed by $O$, forcing it trivial by control. The remaining odd kernel acts trivially on $E$ and $J_0/E$, hence trivially. At $q=2$ we have $J_0=E$ by the normal three and absence of $O$-fixed vectors in $J_0$. All elements of $E\setminus\Delta$ have a centralizer escaping $M$, for instance the nontrivial translations at their own point.

Suppose $q>2$ and $v\in J_0\setminus E$. As in 22.12 §4 there is a unique diagonal-torus-fixed vector $v_0$ in $v+E$. Use column vectors for the two natural coordinates. The reversing matrix fixes $v_0$ by uniqueness, since $O$ acts trivially on $J_0/E$. Upper translations $u(t)$ change $v_0$ by $(g(t),0)$, where $g(c^2t)=c g(t)$ for every $c\ne0$. If $g=0$ then $v_0$ is fixed by the upper translations and their reversals, hence by $O$, impossible. Thus $g(t)=d\sqrt t$ for a fixed nonzero $d\in\mathbf F_q$.

Write $v=v_0+(x,y)$. For a lower translation of parameter $s$, the difference is $(0,d\sqrt s+s x)$. If $x\ne0$ take $s=(d/x)^2$, giving a nonidentity element fixing $v$ and outside the upper stabilizer as required. If $x=0$, first apply an upper translation of parameter $t$ such that $d\sqrt t+t y\ne0$. There is at most one nonzero root and $q>2$. This replaces $x$ by a nonzero value, and conjugating the resulting lower translation back by that upper element still gives an element outside $M$. This proves (2) in all cases.

## 3. Differences centralized by planes

At the base point, $V\le Q\cap R=L_\infty$ by C2. For any other point $s$,
$$
                         [V,L_s]\le J
$$
since the axes commute modulo $J$. We prove that this subgroup lies in $\Delta$.

Write $B_1$ for the image of $L_s$ in $T/U$. It is elementary since $J\le Q\le U$ and $L_s/J$ is elementary. Let $F\le P$ be a $B_1$-invariant normal elementary subgroup of rank at least four by [F](Four.md), and $\Xi=F\cap C_P(A)$, of rank at least three. Generate $V$ by vectors in the binary summands for individual $F$-weights, grouping each weight with all its Frobenius conjugates. For such a vector $v$ and $x\in L_s$, the difference $[v,x]$ is centralized by a $p$-plane in $H$. This strengthens [22.10 §2](../T22/Layers.md) by one rank.

Indeed write $x=tu$ with $t\in T_1,\ u\in U$, and let $\lambda,\lambda'$ be the weights of $v$ and $v^t$, up to corresponding Frobenius conjugates. Additively
$$
                       [v,x]=[v,t]+[v^t,u].
$$
If the restrictions of the two weights to $\Xi$ are dependent, their common kernel there has rank at least two, and fixes both terms since $\Xi$ fixes $A$. Otherwise the image of $U$ in $\operatorname{Hom}(V/A,A)$ is an $\Xi$-invariant binary space of differences. The projection onto the Frobenius orbit of the weight $-\lambda'|_\Xi$ acts on the domain by precomposition since $\Xi$ fixes the target. Project the map of $u$ to this summand. The resulting map agrees with that of $u$ on $v^t$ and vanishes on $v$ by independence. It is induced by some $u'\in U$, as the projection preserves invariant subspaces. Thus $[v,x]=[v,t]^{u'}$. The common kernel of $\lambda,\lambda'$ on $F$ has rank at least two and fixes $[v,t]$. Its $u'$-conjugate is the required plane.

By containment the centralizer of every such nonzero difference lies in $H$, contradicting (2) unless the difference lies in $\Delta$. This proves $[V,L_s]\le\Delta$. Since $L_s\le R$ centralizes $\Delta$, each element of $L_s$ acts trivially on $\Delta$ and $V/\Delta$. These are $Y$-modules by normality of $\Delta=Q'$. The sum of simple $Y$-factors refining the two spaces is faithful on $P$ and trivial on $U$ by §1. Thus its action detects the full quotient $T/U$, and $L_s\le U$. This holds for every $s$, so $R^+\le U$. By (1) and $X=OT$ we have $R\cap U\triangleleft X$, contrary to [H §4](Field.md). This proves P4. $\square$

All new computations are coordinate operations on the projective line and two simultaneous linear equations on an elementary subgroup. The square root in §2 is the inverse Frobenius of a finite binary field. The projection in §3 is defined over the binary field because the selected orbit is Frobenius stable. The bounded choices and the proper-section inputs are as in H and D2.

