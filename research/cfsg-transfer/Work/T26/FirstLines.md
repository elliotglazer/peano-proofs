# Testing largest subgroups on the first lines

We continue [C2](Coordinates.md) at $p\ge5$ with $\Sigma$ acting faithfully on the normalized $P$ of elementary rank $r\ge4$. Thus the elementary group $V=A\langle E^P\rangle$ lies in $R$ since it centralizes $E$. Write $F$ for the shear product, $\Delta$ for the sum of the $n$ first lines of size $2^f$, and
$$
         V'=\langle\Delta^P\rangle,\qquad
         P_* = C_P(V'),\qquad I=C_\Sigma(P/P_*),\qquad
         U_*=\pi^{-1}(I),\quad \pi:T\to T/U=\Sigma .
$$
The space $\Delta$ is $T$-invariant. Therefore $V'$ is normal in $Y=UPT_1$, and $P_*$ is normal in $P$ and invariant under $\Sigma$.

**Proposition D.** Suppose $r_p(C_P(I))\ge3$. Then there is a largest elementary subgroup $L$ of $R$ outside $U_*$. On $V'$ write
$$
  k=r_2(LU_*/U_*),\qquad b=r_2\big((L\cap U_*)/C_L(V')\big).
$$
Then $k>0$ and
$$
         \max\{m k,\tfrac12 f b\}\ \le\ d_{V'}(L)\ \le\ k+b ,
\tag{1}
$$
where $m=\min\{j>0:2^j\equiv\pm1\bmod p\}$. Replace $f/2$ by $f$ if all coordinates in the action of $U$ on $\Delta$ are permuted without field twists in some coordinate system.

In particular for $n>1$ the hypothesis on $C_P(I)$ always holds. Thus the several-coordinate case can occur only at $f\le4$, and only at $f\le2$ in the absence of field twists. For one coordinate the same bounds hold when $r_p(C_P(I))\ge3$, in particular if $P_*$ is cyclic. In that case $U$ must have nontrivial field action and $f=2$ or $4$.

## 1. A variant of transport

Every largest elementary subgroup $B$ of $T$ has the same order as $(B\cap R)E$ by M1 and maximality. Thus the maximum orders in $R$ and $T$ agree. Suppose every largest subgroup of $R$ lies in $U_*$. Then the maximum orders also agree in $U_*$. Put
$$
                J=J(U_*),\qquad J_R=J(R)\le J .
$$
The subgroup $C_P(I)$ normalizes $U_*$ by the semidirect product modulo $U$. If $J=J_R$ then $X$ and an odd plane normalize the same nonidentity 2-subgroup, contradicting containment. So some largest subgroup of $U_*$ has nontrivial shear image. The image of $J$ is the full shear product, since the individual nontrivial images are subproducts by C2, $J$ is $T$-normal and the coordinates are transitive under $T$. Its normal closure $L_0$ in $X$ satisfies $X=T L_0$ by the core argument.

Apply [T §§1–2](Transport.md) with $J(U_*)$ in place of $J(T)$, the simple space $E$ of C2 in place of the central module there, and any elementary triple in $C_P(I)$ as the odd group. Here are the required replacements. Every largest $B$ of $U_*$ is largest in $T$, and $(B\cap R)E$ is largest in $R$. Each largest subgroup of $R$ is largest in $U_*$ by assumption. Thus $E\le\Omega_1 Z(J_R)$, and for $x$ in a largest $B$,
$$
                [\Omega_1 Z(J_R),x]\le [E,x]\le E ,
$$
by comparison with $(B\cap R)E$. This gives (1) of T for $L_0$. All the shear lifts here are simply the actual coordinate planes in $E$, without a fixed radical. Every transported coordinate belongs to $J$, and its elements occur in largest subgroups of $U_*$ by transport from a largest subgroup of $R$. Every element of a largest subgroup of $U_*$ lying in $R$ lies in $J_R$ by replacement. These are precisely the largest-subgroup assertions of T §1. Consequently the single-coordinate comparison and the coset count there apply and force the odd triple to normalize each first line. As in C2 §2 the centralizer of an individual first line escapes $H$ if $n>1$, impossible.

For $n=1$ apply T §3 up to the first use of $R\le T_0$ there. The argument gives a noncommuting translate of $E$ under that same odd triple, contradicting C2. In detail, if a plane of that triple normalizes $J_R$, the join of the translates of $E$ under the plane is normalized by $L_0$ by the displayed comparison and gives containment. Otherwise some $s$ of the triple moves $J_R$. Since $E^s$ centralizes $E$ by C2, it lies in $R$ and in $J_R$ by the elementwise replacement. A nonzero transported parameter on $J_R$ gives centralization by $L_0$ of the transported first line by the calculation in T §1. That line is unchanged by $s$, impossible since $X=T L_0$ moves it. A zero parameter gives $J_R\le R^s$, hence $J_R\le J_R^s$ by its generating largest subgroups, also impossible. This proves the first assertion of D.

## 2. The two costs

Let $L$ be as in D. On the sum of simple $Y$-factors of $V'$, the action of $P/P_*$ is faithful by triangularity, and $U$ acts trivially. Consequently $C_T(V')\le U_*$. The action of $\pi L$ on the odd image on that graded module has rank $k$ as a group of automorphisms. The sign-weight bound in [Z §2](Signs.md) gives cost at least $m k$. Since $V'\le R$ is elementary and $L$ is largest in $R$, replacement by $C_L(V') V'$ gives the upper bound $k+b$.

Each element $x\in L\cap U_*$ preserves every $\Delta^a$, $a\in P$. To see this write $x=u t$ with $u\in U$ and $t\in T_1$. The element $t$ commutes with $P$ on $V'$ by the definition of $I$. It acts on $\Delta$ as $u^{-1}$ since $x\in R$ fixes $E$. As $U$ is normalized by $P$, the transported action of $x$ on any $\Delta^a$ therefore belongs to the group of operators induced by $U$ on $\Delta$. Moreover these actions jointly detect the full image of $L\cap U_*$ on $V'$.

On $\Delta$ a nonidentity elementary group of semilinear permutations with 2-power field parts and no scalar multipliers costs at least $f/2$ times its rank. The same holds in the presence of scalar multipliers. Indeed take a permutation orbit of $2^a$ coordinates. The permutation kernel in the induced group on this orbit embeds into the stabilizer action on one coordinate and has rank at most one by the cyclic field group and odd scalar group. If the kernel is trivial then fixed vectors are determined by $f$ binary entries, giving cost at least $(2^a-1)f\ge af$. Otherwise their initial entry must be fixed by a nonidentity semilinear involution, giving at most $f/2$ entries by the fixed-subfield test after dividing by a nonzero fixed vector. The cost is then at least $(2^a-1/2)f\ge(a+1)f/2$. Add over the orbits, whose combined projections are faithful. Without field parts only the first estimate occurs.

Use successive kernels for the actions on the spaces $\Delta^a$. Each nonzero drop increases the common fixed space by at least the cost on that particular space, as in [S §2](Strict.md). The drops sum to $b$, proving (1).

## 3. Consequences

By (1), $b\ge(m-1)k\ge k>0$, hence $f/2\le1+k/b\le2$ or $f\le2$ without field twists. In a single coordinate the absence of field action would imply trivial action of $U$ on $\Delta$ by the odd scalar group, forcing $b=0$. A nontrivial field 2-group makes $f$ even.

If $P_*$ is cyclic, $C_P(I)$ has rank at least three. Indeed if $I$ centralizes $P_*$ then $I=1$ by faithfulness on $P$ and fixed-coset lifting. Otherwise $C_P(I)$ maps isomorphically onto $P/P_*$ and a rank-four elementary subgroup loses at most one rank. When $n>1$, $P_*$ cannot contain a plane by the escaping centralizer of an individual first line in C2 §2. It is therefore cyclic, possibly trivial. For $n=1$ the bound (1) uses the stated premise on the **actual fixed subgroup** $C_P(I)$.

All action groups in the proof are finite images of subgroups of $T$ or $Y$. The transport and coset arguments use the same finite masks as T and V. The elementary rank comparisons are on the induced actions with their explicit kernels.

