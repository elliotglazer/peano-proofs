# A necessary noncommuting conjugate in the index-two case

Assume the setting of [Natural](Natural.md). The groups are $X$ minimal outside $H$ over $T$ inside an escaping 2-local, $Y=UP\langle t\rangle$, $T=X\cap Y$, $R=O_2(X)$, $Q=O_2(H)$, $U=O_2(Y)$, $A=\Omega_1 Z(T)=\Omega_1 Z(U)$ and $E=\langle A^X\rangle$. We have $X/R=\operatorname{SL}_2(q)$ acting naturally on $E$, $q=|A|=2^n$, $n$ odd, $A=C_E(T)$ and $R=C_T(E)$. Also $E\le Q$.

**Theorem.** There is $h\in H$ with
$$
                [E,E^h]\ne1,\qquad A^h=A,\qquad U^h\ne U.             \tag{1}
$$
In particular the index-two case is impossible if $O_{3'}(H)$ has a normal Sylow 2-subgroup.

## 1. A pair of vertices

Put $W=\langle E^P\rangle$. By [Conjugates](Conjugates.md) this is elementary abelian and
$$
       W\triangleleft Y,\qquad W\le Q,\qquad [W,U]\le A,\qquad
                 d_{W/A}(s)\ge n+2\qquad(s\in T\setminus U).          \tag{2}
$$
Also
$$
                           C_T(W)\le R\cap U.                        \tag{3}
$$
The first inclusion in (3) follows by centralizing $E$, and the second by the displacement bound.

Use the connected graph of cosets of $X,Y$ in $\langle X,Y\rangle$ with edges the cosets of $T$, as in [OneLine, §3](OneLine.md). At the $X$-type vertex $Xg$ attach $E^g,R^g$. At the $Y$-type vertex $Yg$ attach $A^g,W^g,U^g,H^g,Q^g$, independent of representative by normalization. At each edge, $E$ at the $X$-endpoint is contained in $W$ at the $Y$-endpoint, in the transported notation.

Some two $Y$-type vertices have noncommuting $W$'s. Otherwise the join of all these groups is a nontrivial normal 2-subgroup of $\langle X,Y\rangle$, contained in $T$ by the Sylow property. It is normalized by $P$ and $X$, so the local containment hypothesis gives $X\le H$, a contradiction. Choose a closest such pair $\alpha,\beta$ and a shortest path between them.

The group $W_\alpha$ lies in the final edge stabilizer at $\beta$. To verify this, at each intermediate $Y$-type vertex $\gamma$ on the path it centralizes $W_\gamma$ by minimality, so if present in the incoming edge stabilizer it lies in $U_\gamma$ by (3), hence in the outgoing one. At each $X$-type vertex the plane group $E$ lies in $W$ at the preceding $Y$-vertex and is therefore centralized by $W_\alpha$, including at the first step since $W_\alpha$ is abelian. Thus $W_\alpha$ lies in the corresponding $R$ and can again pass to the outgoing edge. This proves the assertion. The reverse assertion holds for $W_\beta$.

In fact
$$
                       W_\alpha\le U_\beta,\qquad W_\beta\le U_\alpha .
                                                                         \tag{4}
$$
If $s\in W_\alpha\setminus U_\beta$, the codimension of its fixed space on $W_\beta/A_\beta$ is at least $n+2$ by (2). But $W_\beta\cap U_\alpha$ has index at most two in $W_\beta$, and $[W_\beta\cap U_\alpha,s]\le A_\alpha$. The displacement on the quotient therefore has dimension at most $1+n$, impossible. This proves (4) by symmetry.

## 2. Returning to the same maximal 2-local

From (2) and (4),
$$
                   1\ne[W_\alpha,W_\beta]\le A_\alpha\cap A_\beta .
$$
The centralizer of a common nontrivial element belongs to both $H_\alpha,H_\beta$ and contains a 3-plane, by [Natural](Natural.md) and local containment. Thus $H_\alpha=H_\beta$ by strong 3-embedding, and their 2-cores agree. Moreover each copy of $H$ is self-normalizing by strong embedding. Conjugate back and use generation of $W$ by $P$-conjugates. There is then $h\in H$ with $[E,E^h]\ne1$. In detail, two labels giving the same copy of $H$ differ on the left by a member of $N_G(H)=H$, and conjugating one of the two noncommuting $P$-translates back to $E$ only changes that member of $H$.

Since $E^h\le Q\le U$, any nontrivial action of $E^h$ on $E$ gives the whole displacement line $A$ by the natural translations. The symmetric argument gives $A^h$, so $A=A^h$. By [Conjugates, (1)](Conjugates.md) we have $U^h\ne U$. This proves the theorem.

## 3. Remaining issue

This reduction does not identify the two copies of $U$ from the coincidence of $H$ or $A$. It does yield $[E,Q]=[E^h,Q]=A$, $E\cap E^h=A$, and $EE^h$ of order $q^3$ with two elementary subgroups of order $q^2$, by the calculation in [IndexTwo, §5](IndexTwo.md). In particular $A\le\Phi(Q)$. It remains to exploit these restrictions for an $h$ that can change $U$. The graph minimization is over at most $2|G|$ vertices, as in OneLine.
