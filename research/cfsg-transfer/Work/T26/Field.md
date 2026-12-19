# A field operation in the kernel of the odd quotient

Keep [D2](DoubleDrop.md) at $p\ge5$ in the single natural case, with $\Sigma$ acting faithfully on $P$ of rank at least four. We may use [22.13](../T22/Radical.md) to obtain $E\le Q=O_2(H)$. Its odd rank estimate for an arbitrary elementary image on the graded module is the weight estimate of [Z §2](Signs.md), without any upper bound on the rank. The remaining steps of 22.13 are independent of the rank of $P$. Put $q=2^f$ and use $\Delta$ for the first line, $R_U=R\cap U$ and $D_0=UR/R$.

**Theorem H.** $D_0$ has no field operation, so is the group of translations.

We give the comparison at distinct maximal locals and then at one maximal local, since the latter can have different choices of Sylow subgroups in its $p'$-core.

## 1. A smaller group of odd order

Put
$$
   P_*=C_P(\langle\Delta^P\rangle),\quad
   S_0=C_\Sigma(P_*),\quad U_0=\pi^{-1}(S_0),\quad
   Y_0=U_0P_*T_1 .
$$
Then $P_*$ has elementary rank at least three by D2, $U_0$ is normal in $Y_0$ by the semidirect product modulo $U$, and $T/U_0$ acts faithfully on $P_*$. The group $P_*$ fixes $\Delta$ pointwise. Its nonzero vectors therefore have centralizer contained in $H$. Every nonzero element of $E$ outside $\Delta$ belongs to an opposite line $\Delta^x$ with $x\in X\setminus M$, so its centralizer in $H$ has order prime to $p$ by strong embedding.

Define
$$
               E_0=\{v\in E:[v,U_0]\le\Delta\},\qquad
               V_0=\langle E_0^{P_*}\rangle .
$$
The second entries of $E_0$ form the fixed subfield of the field projection of $U_0$, in standard Sylow coordinates. In particular $E_0$ contains $\Delta$ and some vector with nonzero second entry. Therefore $C_T(E_0)=R$, since a centralizing field operation is trivial on $\Delta$ and a nonidentity translation moves that vector. The elementary group $V_0\le Q$ is normal in $Y_0$, and
$$
               [V_0,U_0]\le\Delta,\qquad
                    C_T(V_0)\le U_0\cap R .
\tag{1}
$$
Indeed $E_0$ is $T$-invariant and $P_*$ normalizes $U_0$ and centralizes $\Delta$. Also $P_*$ acts faithfully on $V_0/\Delta$: an element fixing the quotient fixes every vector of $V_0$ by oddness and the fixed action on $\Delta$, impossible for a nonidentity member by the opposite-line test. This gives the centralizer assertion through the compatible actions of $P_*$ and $T/U_0$ on $V_0/\Delta$.

## 2. Different labels

Use the graph of $X,Y_0$ with edge group $T$ inside $\langle X,Y_0\rangle$ as in [22.10 §4](../T22/Layers.md). The copies of $V_0$ at the $Y_0$-vertices cannot all commute, since their join would be a nontrivial 2-group normalized by $X$ and $P_*$. For a nearest noncommuting pair $i,j$, each endpoint group lies in the final edge at the opposite end. At an intermediate $X$-vertex commutation with the preceding $V_0$ gives membership in $R$ by $C_T(E_0)=R$. At an intermediate $Y_0$-vertex use (1). The two normal subgroups belong to every incident edge at their respective vertices, giving the transport. Use subscripts $i,j$ for the data at the two end edges, writing $V_i,U_i$ here for the copies of $V_0,U_0$.

We claim $H_i=H_j$. Suppose otherwise. The two groups normalize each other since each is normal in its own edge. Every nonzero vector of $\Delta_i$ has centralizer in $H_i$ and none is centralized by an element of order $p$ from $H_j$. Thus $\Delta_i\cap\Delta_j=1$. Denote the projections of $V_j$ in $T_i/U_i$ by $B_i$, of rank $k_i$, and use the reversed notation at $j$. Put $V_i^0=V_i\cap U_j$, of codimension $k_j$.

We detail the weight comparison to allow $P_*$ of rank exactly three or higher. For the action of $B_i$ on the group $P_{*i}$ choose an invariant elementary $F_i$ of rank at least three with faithful $B_i$-action. At rank three this is [22.1](../T22/Sectional.md), and above it is [F](Four.md). On $V_i/\Delta_i$ use the individual $F_i$-weights and their Frobenius orbits. The cost of $B_i$ on that quotient is at least $m k_i$ by the weight bound, with $m\ge2$. A vector lifted from any one binary summand, including the zero-weight one, has its difference by any $v_j\in V_j$ centralized by some nonidentity member of $F_i$. Indeed the projected difference is supported on at most the two binary orbits of the original weight and its transform, with a common order-$p$ kernel on $F_i$. This fixes the actual difference by oddness because $F_i$ fixes $\Delta_i$ pointwise.

Suppose $k_i\ge k_j$ and $k_i>0$. The action of $B_i$ on $V_i/\Delta_i$ is quadratic as $[V_i,V_j]\le V_j$ and $V_j$ is abelian. Furthermore $[V_i^0,V_j]\le\Delta_j$. If $k_i=1$, some weight is moved by the generator, by the faithful actions on $F_i$ and of $F_i$ on the quotient. On the corresponding binary summand its displacement costs at least $m$ as in 22.10 §3. Thus a lift in $V_i^0$ has a nonzero difference since $k_j\le1$. This contradicts its order-$p$ centralizer just obtained.

For $k_i\ge2$, choose axes on $F_i$ with two distinct nontrivial signs of $B_i$. On the weight spaces meeting one such axis the positive kernel acts trivially. Indeed a quadratic action gives weight orbits of size at most two, and the stabilizer of an exchanged weight fixes its space pointwise by taking a second difference under the exchange. Thus every difference by the preimage of that kernel has projection fixed by the indicated axis, and so is itself fixed by oddness. On $V_i^0$ such differences lie in $\Delta_j$, so must vanish. The two sign kernels generate $B_i$ and their preimages generate $V_j$. Consequently $[V_i^0,V_j]=1$, contradicting the cost at least $m k_i>k_j$. We conclude $k_i=k_j=0$. Now $[V_i,V_j]\le\Delta_i\cap\Delta_j=1$, a contradiction. This proves the claim.

## 3. The common radical

We now have $H_i=H_j$, hence $Q_i=Q_j$. Since the endpoint groups do not commute, some pair of their generating subgroups does not commute. Enlarge those two groups to the corresponding full conjugates of $E$. These are both contained in the common $Q$ and normalized by it, since their original copies are $T$-normal and $Q$ is normal in $H$. After conjugating the data use the original $E$ for one and call the other $B$. The actions on each other have fixed codimensions equal to the opposite effective ranks. M1 and the single natural plane comparison of [22.12 §1](../T22/Opposite.md) force full translations on both sides. Thus
$$
                   [E,B]=\Delta,\qquad
             Q=L_\infty B,\qquad [L_\infty,B]\le\Delta ,
             \qquad L_\infty=Q\cap R .
\tag{2}
$$
Here the image of $Q$ on $E$ consists of translations since it is a normal 2-group in the image of $M$, as in 22.13 §1. For the last assertion write $L'=C_Q(B)$. The reciprocal full translations give $Q=L'E$ as well. Hence $L_\infty=E(L_\infty\cap L')$, proving (2).

Use the projective points of $X/C$ and write $L_s=Q_s\cap R$, $Q_s$ the corresponding conjugate of $Q$, $B_s$ the transported choices of $B$, and
$$
               J=\bigcap_s L_s,\qquad
           R^+=\langle L_s:s\rangle,\qquad O=\langle B^X\rangle .
$$
The $L_s$ are well defined since $M$ normalizes $Q$. We have $E\le J$, $[R,B_s]\le L_s$, $[L_s,B_s]\le\Delta_s$, and $O$ projects onto $\mathrm{SL}_2(q)$. The proof of 22.12 §§2–3 through the field coordinates now applies, with $L_s$ in place of its $R_s$. Specifically the groups $L_s/J$ are pairwise disjoint elementary axes. Any two distinct ones span $R^+/J$ and the lifted translations act by the two block shears there. The common axis dimension is a multiple of $f$, with the zero case allowed. Also $[R,O]\le R^+$, directly by the commutator inclusion. No rank estimate on an axis modulo $Q_s$ is used.

Assume now that $D_0$ contains a nontrivial field operation. Then $R^+\le U$. Indeed choose $0,\infty$ as opposite points. Using $B$ to adjust the translation, take $u\in U$ acting as a pure nontrivial field operation fixing those points. Choose a diagonal torus element moved by this operation, and lift it to $h\in O$. Both $u,h\in M$. The commutator $[u,h]\in O\cap O_{p'}(H)$ induces a nonidentity torus element, so on $L_0/J$ acts as a nonidentity scalar by the block calculation. Its differences fill that axis. These differences are in $R\cap O_{p'}(H)\le U$, and $J\le Q\le U$. Thus $L_0\le U$. The other axis $L_\infty$ is in $Q$, proving the assertion.

It follows that $R_U\triangleleft X$: it is already $T$-normal, $[R,O]\le R^+\le R_U$, and $X=OT$ by the core argument. We finish with the following return, also useful without the field hypothesis.

## 4. Return from a normal intersection

If $R_U\triangleleft X$ the single natural case of C2 is impossible. Every largest elementary subgroup $L$ of $U$ satisfies
$$
                      |L|=|(L\cap R_U)E|
$$
by the fixed codimension bound and maximality inside $U$, since $E\le R_U$. Thus $R_U$ and $U$ have the same maximum elementary order. If $J(U)=J(R_U)$ then this nontrivial subgroup is normalized by $X$ and $P$, impossible. Otherwise $J(U)$ has full shear image by a largest subgroup crossing $R_U$ and the single-plane equality calculation.

Use the argument of [D §1](FirstLines.md), now inside $U$, with $J(U)$, $J(R_U)$ in place of $J(U_*)$, $J(R)$ and the full odd group $P$ as normalizer. To verify the smaller core, $E\le\Omega_1 Z(R_U)$ and its centralizer in $U$ is precisely $R_U$. Every element of a largest subgroup of $U$ belonging to $R_U$ lies in $J(R_U)$ by the displayed replacement. The characteristic subgroup $J(R_U)$ is normal in $X$. Thus the centralizer tests on individual transported coordinates, which lie in $J(U)$, put them in $R_U$ whenever their shear vanishes. The transported largest-subgroup argument and the commutator comparison in [T §1](Transport.md) apply to these subgroups by exactly the same replacements. The rank-three coset step gives normalization of the first line by the chosen triple. The first part of T §3 then requires noncommuting translates, contrary to C2. This proves the return, hence Theorem H. $\square$

The additional operations compared with 22.12 and 22.13 are the fixed subfield and the fixed kernel of the given action on $P_*$. Both are determined by bounded table comparisons. The graph uses no more than $2|G|$ vertices, with one edge for each coset of $T$ in the generated subgroup. The different-label comparison takes ordinary weights of an elementary group inside the indicated odd subgroup, with binary descent by a union of Frobenius orbits.

