# Centralizers of the first two layers in the Sylow quotient

Use the setting of [FirstLayer](FirstLayer.md). We have $[Z,P]=1$ and hence $[A,P]=1$, with $Z=\Omega_1 Z(T)$, $A=\Omega_1 Z(U)$. Let $X$ be any minimal escape over $T$ in an escaping 2-local, with $R=O_2(X)$ and $E=\langle Z^X\rangle$. We already know
$$
 E\le U,\qquad C_T(E)=R,\qquad
 d_E(B)>r_2(B)\quad(1\ne B\le T/R\text{ elementary})
$$
by [CrossingAll](CrossingAll.md), [ClosePair](ClosePair.md) and [Gap](Gap.md). Put
$$
 D=UR/R,\quad E_0=0,\quad
 E_{\nu+1}=\{e\in E:[e,U]\le E_\nu\},\qquad L=E_2,\quad I=C_D(L).
$$
Thus $E_1=C_E(U)=E\cap A$, $L$ consists of the members of $E$ displaced by $U$ into $A$, and $D$ is the faithful image of $U$ on $E$.

**Theorem.** It is impossible to have both of the following properties.

1. Every involution in $I$ lies in $Z(D)$.
2. Every $F\triangleleft D$ with $F\le I$ satisfies $[F,D]\le\Phi(F)$.

In particular $I$ cannot be central or cyclic, and $D$ cannot be abelian. For the cyclic assertion use that each subgroup is cyclic, has at most one involution and has trivial automorphism action on its Frattini quotient. No restriction on $E\cap O_2(H)$ is needed.

## 1. A faithful module closer to the centre

Put
$$
    W=A\langle E^P\rangle,\qquad
    V=\{w\in W:[w,U]\le A\}.
$$
Both are normal in $Y=UPT_1$, as $A$ is $Y$-invariant, $U$ normalizes each $E^p$ and $T_1$ normalizes $E,P$. The reciprocal strict comparison of FirstLayer, §1 gives $W$ elementary, since adjoining $A$ preserves commutation. We have $L^p\le V$ for all $p\in P$. Also $C_P(W)=1$ by the $3'$-centralizer of $E$.

We claim
$$
                 C_P(V)=1 \quad\text{under property 2}.              \tag{1}
$$
If $1\ne x\in C_P(V)$, then $x$ moves a member of $E$. Choose the least $r$ at which $x$ fails to fix $E_r$ pointwise, using the fixed-vector argument in successive quotients of $E$ to see these layers exhaust $E$. Here $r\ge3$. Take $e\in E_r$ moved by $x$. We do not assume $E^x=E$.

Let $B=[U,x]$. Then $B$ is normal in $U$ and normalized by $x$. It centralizes $E_{r-1}$ since this subgroup is normalized by $U$ and fixed pointwise by $x$. The image $F$ of $B$ in $D$ is thus normal in $D$ and lies in $I$. The commutator with $e$ gives a homomorphism
$$
                    F\longrightarrow E_{r-1},\quad
                  \bar b\longmapsto [e,b].
$$
It is well defined since the kernel on $E$ is $U\cap R$ and is a homomorphism since $B$ centralizes $E_{r-1}$. For any $u\in U$, $e^u$ gives the same homomorphism because $e^u e^{-1}\in E_{r-1}$. Thus it is equivariant for $U$ acting on $F$ by conjugation and on $E_{r-1}$ by the original action. By property 2, $U$ acts trivially on its image. We conclude
$$
                              [e,B]\le A .
$$
For $w=e^{-1}e^x$ this gives $[w,B]\le A$ by normality of $B$ under $x$ and the fixed action on $A$. Also $[w,C_U(x)]=1$ because $[e,C_U(x)]\le E_{r-1}$ is fixed by $x$. Since $U=B C_U(x)$ by coprime action, $w\in V$. But $x$ fixes $V$, so odd order forces $e^x=e$, impossible. This proves (1). Notice that property 2 is used only on an image in one copy of $D$, avoiding any assertion on Frattini subgroups of subdirect products.

The action through $P\rtimes\Sigma$ on $V/A$ is faithful on $P$ by (1), since $P$ fixes $A$ and the kernel fixing both layers has 2-power order. Consequently
$$
                C_T(V)\le U,\qquad C_T(W)\le U\cap R .              \tag{2}
$$
For the first use faithfulness of $\Sigma$ on $P$ and the induced action on $V/A$. For the second use also $E\le W$.

## 2. A nearest pair of the full groups

As in [ClosePair, §3](ClosePair.md) take the graph on cosets of $X,Y$ in $\langle X,Y\rangle$, with edges given by cosets of $T$. There is no need to have $X\cap Y=T$ for this construction. Multiple edges are allowed, with stabilizers the corresponding conjugates of $T$. All incident edge stabilizers at the given vertex contain respectively its normal $R$ or its normal $U$. The graph is connected since $X,Y$ generate. Transport $E,R$ at the first type and $H,Y,W,V,U,P,A$ at the second type, taking an arbitrary local lift of $P$ via an incident edge whenever needed. In particular $H,W,V,U,A$ at the second type are independent of representative.

Choose closest vertices $i,j$ of the second type with $[W_i,W_j]\ne1$. Such vertices exist by the normal elementary join argument of ClosePair, §3. Exactly as there, by (2) at intermediate second-type vertices and $C_T(E)=R$ at first-type vertices we obtain
$$
                         W_i\le T_j,\qquad W_j\le T_i ,
$$
where $T_i,T_j$ come from the end edges on a shortest path. The use of full $W$ in this step matters. There is no need for $C_T(L)=R$, which can fail for a nonabelian $D$.

Let $u_i=\log_2|W_j:C_{W_j}(W_i)|$ and let $u_j$ be the reversed quantity. If $W_j\le U_i$, then
$$
                            u_j>u_i .                                \tag{3}
$$
In fact $W_j$ acts on $W_i$ preserving each $E_i^p$ and fixing $A_i$. Pass from $W_j$ to the kernel on one more $E_i^p$ with nontrivial current image until the common kernel on $W_i$ is reached. Each kernel drop of rank $k>0$ increases the common fixed space on $W_i$ by more than $k$, by strict displacement on that $E_i^p$ and the inclusion $W_j\le U_i\le T_i^p$. More explicitly the intersections with $E_i^p$ increase by that amount, and the ambient fixed spaces by at least as much. Summing gives (3). Thus the two containments in each other's $U$ are impossible. In particular $H_i\ne H_j$, since otherwise each group lies in the same $K$ and in the opposite $T$, hence in the opposite $U$.

## 3. The comparison on the smaller groups

Apply [ClosePair, §2](ClosePair.md) to $V_i,V_j$ with $A_i,A_j$ in place of the two central lines $Z_i,Z_j$. All that comparison needs of its line at each label is an elementary subgroup fixed by the local $P$, containing the displacements by the local $U$ and itself contained in the compared group. The disjointness and centralizer control there hold for $A_i,A_j$ since $P$ fixes $A$. Thus, using (1),
$$
              V_i\le U_j,\qquad V_j\le U_i,\qquad [V_i,V_j]=1 .       \tag{4}
$$

Fix $v\in V_i$. Its action on $W_j$ commutes with that of $U_j$. Indeed on each $E_j^p$ its image is an element of order at most two in the corresponding $I^p$, since $v\in U_j$ and $L_j^p\le V_j$. By property 1 this image is central in the copy of $D$ acting there. Also $U_j$ centralizes $A_j$. As these subspaces generate $W_j$, the commutation follows.

Hence $[v,W_j]$ is a $U_j$-invariant subspace of $W_j$. If nonzero, it contains a nonzero member of $A_j$ by taking fixed vectors. But it is also contained in $V_i$ by $W_j\le T_i$. To rule this out it suffices to choose $v$ from a generating set as follows.

On $V_i/A_i$ take the action of $S=\pi_i(W_j)\le\Sigma$ and an $S$-invariant elementary triple $D_0\le P_i$ as in ClosePair, §1. This is a quadratic action of $S$ because
$$
                [V_i,W_j]\le V_i\cap W_j,\qquad [W_j,W_j]=1 .
$$
Thus on individual $D_0$-weights every $S$-orbit has length at most two, by (3) of ClosePair. Generate $V_i$ by $A_i$ and lifts of individual binary weight-pair spaces for $D_0$, including its fixed part. For such a generator $v$, the projection of $[v,W_j]$ to $V_i/A_i$ is supported on at most two opposite pairs, or on the fixed part. Therefore some nonidentity member of the triple fixes every member of this projected space. It fixes every lift as well by odd order and the trivial action on $A_i$. This is impossible if $[v,W_j]$ contains a nonzero member $a\in A_j$, since $C_G(a)\le H_j$ and $H_i\cap H_j$ is prime to three. We conclude $[V_i,W_j]=1$ and hence $W_j\le U_i$ by (2). The reversed argument puts $W_i\le U_j$, contradicting (3).

This proves the theorem.

### Checks and scope

* Only the first two layers enter the nearest-pair comparison of §3. The longer series at a single label in §1 is used to detect all of $P$, including elements acting trivially on $L$.
* In §2 the ranks $u_i,u_j$ include all the acting images. There is no assertion that these ranks or the ranks of the projections to $\Sigma$ are equal before comparison.
* The proof gives a test in $D=UR/R$, a normal subgroup of $T/R$ with elementary abelian quotient. Centrality or cyclicity of $I$ suffices even if $T/R$ is not elementary, so the first-layer argument here subsumes the binary size estimates of FirstLayer in the abelian case.
