# 22.10. Two central layers with a cyclic odd image on the center

Keep the hypotheses of [22.8](OneMore.md), in particular strictness (1) there. Thus $P$ has elementary rank three, $r_p(P_0)\ge2$ for $P_0=C_P(A)$, and $S=T/U$ acts faithfully on $P$. We shall use only the plane in $P_0$, without requiring irreducibility or a bound on the dimension of $A$. Set
$$
 E_0=0,\quad E_{i+1}=\{e\in E:[e,U]\le E_i\},\quad
                 D=UR/R,\quad I=C_D(E_2).
$$

**Theorem 22.10.** The following assertions cannot both hold.

1. Every involution in $I$ lies in $Z(D)$.
2. For every $F\triangleleft D$ contained in $I$ one has $[F,D]\le\Phi(F)$.

Consequently $D$ cannot be abelian, and $I$ cannot be central or cyclic. In particular the affine case of [22.9](Rotations.md) is excluded.

The proof extends [TwoLayers](../../HighRank/three/TwoLayers.md) and [MovingLayers](../../HighRank/three/MovingLayers.md). The change at a moving center is a direct calculation with the weight restrictions of a commutator in §2. It does not require a fixed lift in an arbitrary coset modulo $A$.

## 1. The full group and the smaller group

Write
$$
      Y=UPT_1,\qquad W=A\langle E^P\rangle,\qquad
                   V=\{w\in W:[w,U]\le A\}.
$$
Thus $W$ is the elementary group called $V$ in 22.8. Both groups are normal in $Y$ and $V$ contains $A$ and all $E_2^a$, $a\in P$.

Under condition 2, $C_P(V)=1$. Otherwise for $1\ne x\in C_P(V)$ choose the least $i$ with $x$ moving a member $e$ of $E_i$, possible by $p\nmid|C_G(E)|$. Then $i\ge3$. The group $B=[U,x]$ centralizes $E_{i-1}$, since $U$ normalizes that subgroup and $x$ fixes it. Thus $F=BR/R$ is normal in $D$ and contained in $I$. The map
$$
                    F\to E_{i-1},\qquad bR\mapsto[e,b]
$$
is well defined since $R=C_T(E)$, a homomorphism by centralization, and $U$-equivariant since $[e,U]\le E_{i-1}$. Hence condition 2 implies $[e,B]\le A$ since the image is elementary. Now $w=e^{-1}e^x$ satisfies $[w,B]\le A$ by $x$-invariance and $[w,C_U(x)]=1$ since $x$ fixes $E_{i-1}$. Thus $w\in V$ by $U=B C_U(x)$, so $x$ fixes $w$. This contradicts odd order since $e^x\ne e$.

By passing to simple $Y$-factors of $V$, faithfulness on $P$ and the faithful action of $S$ on $P$ therefore give
$$
           C_T(V)\le U,\qquad C_T(W)\le U\cap R.                    \tag{1}
$$
Moreover for any elementary $L\le T$,
$$
                     d_V(L)\ge m\,r_2(\pi L),                       \tag{2}
$$
where $\pi:T\to T/U$ and $m=\min\{j>0:2^j=\pm1\bmod p\}\ge2$. Use the argument of (3) in 22.8 on the same sum of simple factors.

## 2. A commutator of a weight vector

Let $B\le S$ be elementary. Choose a $B$-invariant elementary triple $F\le P$ with faithful $B$-action by [22.1](Sectional.md) and put $\Xi=F\cap P_0$. Since $P/P_0$ is cyclic, $\dim\Xi\ge2$. Decompose $V$ for $F$ into binary summands obtained from individual weights over a splitting field by including all their Frobenius translates. Use also the zero-weight summand. If $v$ belongs to a single such summand and $x\in T$ projects into $B$, then
$$
                      [v,x]\text{ is centralized by some }
                      1\ne a\in H\text{ of order }p .               \tag{3}
$$

To see this, write $x=tu$, $t\in T_1$, $u\in U$, and let $\lambda,\lambda'$ be the weights of $v$ and $v^t$, up to simultaneous Frobenius powers. In additive notation
$$
                          [v,x]=[v,t]+[v^t,u].
$$
If the restrictions of the two weights to $\Xi$ are linearly dependent, a nonidentity element of their common kernel in $\Xi$ fixes $v,v^t$ and all of $A$. This proves (3) since $[v^t,u]\in A$.

Otherwise use the image of $U$ in $\operatorname{Hom}(V/A,A)$ via the differences $w+A\mapsto[w,u]$. This image is a binary subspace stable under $\Xi$, since $[V,U]\le A$ and $U$ fixes $A$. The group $\Xi$ also fixes $A$ by its definition. Thus its action on these homomorphisms is by precomposition alone. The projection to the summand for the Frobenius orbit of $-\lambda'|_\Xi$ therefore gives a member of the image which agrees with the map of $u$ on $v^t$ and is zero on $v$. Indeed these character projections preserve every invariant subspace, by the direct sum of weight spaces after scalar extension and descent by Frobenius. The two binary orbits are disjoint by independence. Choose a representative $u'\in U$. Then
$$
               [v,x]=[v,t]^{u'} .
$$
But $[v,t]$ is centralized by a common line of the kernels of $\lambda,\lambda'$ on the triple $F$. Its $u'$-conjugate proves (3). This argument uses the actual lift $x$ and does not replace it by $t$ in the resulting commutator.

## 3. Comparing two different labels

Consider two conjugate copies of the data, indexed by $i,j$, such that
$$
          H_i\ne H_j,\qquad V_i\le T_j,\qquad V_j\le T_i.
$$
If $1\ne z\in A_i$, its centralizer lies in $H_i$ by the plane in $P_{0i}$. Thus no member of order $p$ of $H_j$ centralizes $z$ by strong embedding. In particular $A_i\cap A_j=1$. Apply (3) to generators of $V_j$ and any $x\in A_i$. Their commutators lie in $A_i$, so are all trivial. By (1) we obtain $A_i\le U_j$, and likewise $A_j\le U_i$.

Write
$$
     B_i=\pi_i(V_j),\quad k_i=r_2(B_i),\qquad V_i^0=V_i\cap U_j.
$$
Thus $\operatorname{codim}_{V_i}V_i^0=k_j$. We prove $k_i=k_j=0$. Otherwise take $k=k_i\ge k_j$ after interchanging, with $k>0$. Every member of
$$
                        [V_i^0,V_j]\le A_j                          \tag{4}
$$
centralized by an element of order $p$ in $H_i$ must be trivial.

Use $F,\Xi$ of §2 at $i$ for $B_i$. On $\bar V_i=V_i/A_i$ the group $B_i$ acts quadratically, since $[V_i,V_j]\le V_j$ by $V_i\le T_j$, and $V_j$ is abelian. Hence each $B_i$-orbit of individual $F$-weights on $\bar V_i$ has length at most two. Indeed two independent switches give a nonzero product of differences with four distinct components. On an orbit of length two its stabilizer acts trivially on each weight space by the same argument with one switch and one stabilizer element.

First suppose $k=1$. A generator of $B_i$ moves a weight of $F$ on $V_i$ since $F$ acts faithfully on $V_i$ and $B_i$ acts faithfully on $F$. It cannot move a weight occurring on $A_i$, since $V_j$ centralizes $A_i$. On a single corresponding binary summand of $V_i$, the difference of a lift $x\in V_j$ of this generator has rank at least $m$. Indeed on $\bar V_i$ disjoint binary summands exchanged give full rank on the first, and if the opposite weights are in the same binary orbit the exchange costs at least half the dimension there. Here $\operatorname{ord}_p(2)\ge m$, and an orbit containing the opposite has length $2m$. As $k_j\le1$, a member $v$ of this summand in $V_i^0$ has $[v,x]\ne1$, contradicting (3) and (4).

Thus $2\le k\le3$. Take a sign basis for $\Xi$ under $B_i$. For each nontrivial sign $\alpha$ on one axis, the preimage in $V_j$ of $\ker\alpha$ centralizes $V_i^0$. Indeed if a weight has nonzero coefficient on this axis, it has orbit of length two and stabilizer exactly $\ker\alpha$. Therefore an operator from the preimage has displacement on $\bar V_i$ supported away from the axis. Its differences on $V_i^0$ are fixed modulo $A_i$ by that order-$p$ axis. They are fixed in $V_i$ itself by odd order, since the axis fixes $A_i$. Now use (4).

Two distinct nontrivial signs on $\Xi$ are impossible. Otherwise their kernels generate $B_i$ and $[V_i^0,V_j]=1$, contradicting (2) as $k_j\le k$. Since the full action on the triple is faithful and $\Xi$ has codimension at most one, the only remaining possibility is $k=2$, with just one nontrivial sign on $\Xi$. Let $s_i$ be the nonidentity element of its kernel. Take $v_j\in V_j$ projecting to $s_i$. The preceding argument and (2) give
$$
               2\le d_{V_i}(v_j)\le k_j\le2,\qquad
                     C_{V_i}(v_j)=V_i^0 .
$$
Every member of $[V_i,v_j]$ is centralized by $\Xi$. In fact the action on $\bar V_i$ commutes with $\Xi$. Any nonzero displacement on a nonzero $\Xi$-weight there would therefore cost at least $\operatorname{ord}_p(2)\ge3$ dimensions by Frobenius. The resulting fixed action on displacements lifts by odd order as above.

Since $k_j=2$ the same argument applies in reverse. Choose $v_i\in V_i$ projecting to $s_j$ at the other label. The commutator $[v_i,v_j]$ is nonidentity since $v_i\notin V_i^0$, and it is centralized by planes at **both** labels. This contradicts control and strong embedding. This proves
$$
                       V_i\le U_j,\qquad V_j\le U_i,\qquad
                               [V_i,V_j]=1 ,                        \tag{5}
$$
where commutation follows from $A_i\cap A_j=1$.

## 4. The nearest pair of full groups

Use the incidence graph of cosets of $X$ and $Y$ in $\langle X,Y\rangle$, with edges the cosets of $T$, allowing repeated endpoints. It is connected by generation. At each $X$-vertex put the transported $R,E$, independent of the incident edge by normality. At each $Y$-vertex put the transported $U,V,W,H$, likewise well defined. Choose nearest $Y$-vertices $i,j$ with $[W_i,W_j]\ne1$. They exist, since otherwise the elementary join of all the conjugates is normalized by $X$ and $P$, impossible by containment.

Along a shortest path each end group passes to the last edge of the other. At an intermediate $X$-vertex it commutes with the $E$ of that vertex by containment of $E$ in the preceding $W$, and hence lies in $R$ by $C_T(E)=R$. At an intermediate $Y$-vertex it commutes with that $W$ by minimality, so lies in $U$ by (1). These two normal subgroups lie in all incident edge groups. Thus $W_i\le T_j$ and $W_j\le T_i$ at the end edges.

If $W_j\le U_i$, strictness and the successive kernel argument of (4) of 22.8 give
$$
                    d_{W_i}(W_j)>d_{W_j}(W_i),
$$
since the right side is the effective rank of $W_j$ acting on $W_i$. The two containments in the opposite $U$'s are therefore impossible. In particular $H_i\ne H_j$ since otherwise both groups would be in the same $p'$-core and in the opposite edge group.

Thus (5) applies. Fix $v\in V_i$. Its action on $W_j$ commutes with that of $U_j$. Indeed it belongs to $U_j$ and fixes $V_j$, so its image on each $E_j^a$ belongs to the transported $I$ and has order at most two. Use condition 1 there and that $U_j$ acts trivially on $A_j$. Hence a nonzero $[v,W_j]$ would be $U_j$-invariant and would contain a nonzero member of $A_j$. As $W_j$ is abelian and $[v,W_j]\le W_j$, every element of this displacement is $[v,w]$ for a single $w\in W_j$. Take generators $v$ in the binary summands of §2 at $i$ for the elementary projection of $W_j$. By (3) no nonzero $[v,w]$ can be in $A_j$. Thus $[V_i,W_j]=1$, giving $W_j\le U_i$ by (1). Reversal gives the other containment, the final contradiction.

## Scope and transfer

The proof of (3) only requires a plane in $\Xi$, binary descent for individual weights, and the two displayed central layers of $U$ on $V$. The graph has at most $2|G|$ vertices and $|G|$ edges. Shortest paths, normalizer tests, upper central series and kernel comparisons are bounded by these carrier sizes. The projection in (3) can be found by row reduction on the binary operator space after the same finite scalar extension used in 22.4. The only inherited catalogue dependencies are those for the inputs to 22.8.
