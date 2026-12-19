# Components seen through a normal kernel

## 1. The comparison

Let $H\triangleleft N$ be arbitrary finite groups, let $P\in\operatorname{Syl}_2(H)$, and write
$$
 \begin{gathered}
    W=O(N),\quad X=N/W,\quad \bar H=HW/W,\quad
    C=C_N(P),\quad \widehat C=C/O(C),\\
    Q=N/H,\quad J=CH/H,\quad Q_0=Q/O(Q),\quad J_0=JO(Q)/O(Q).
 \end{gathered}
$$
Here $O$ is the odd core. No maximality, catalogue or simplicity hypotheses are used. Then $J\triangleleft Q$, and the following three sets correspond bijectively:
$$
 \begin{array}{ll}
   \mathrm{I}&\text{components of }X\text{ outside }\bar H,\\
   \mathrm{II}&\text{all components of }\widehat C,\\
   \mathrm{III}&\text{components of }Q_0\text{ contained in }J_0.
 \end{array}                                                     \tag{1}
$$
In I, outside means not contained in $\bar H$. Projection from a canonical lift in $C$ to $X$ gives exactly the component of I including its center, inducing an **isomorphism** on the component of II. The projection from II to III is a central quotient with $2$-kernel. It agrees with the natural projection from I. In particular the simple quotients are unchanged.

The quotient $Q/J$ is the image of $N_N(P)$ on $P$ modulo the image of $N_H(P)$, hence a section of $\operatorname{Out}(P)$. More precisely a component of $Q_0$ belongs to III exactly when its image in $(Q/J)/O(Q/J)$ is trivial. Thus if the action quotient is solvable every component of $Q_0$ occurs. This applies when $P$ has rank at most one, including generalized quaternion $P$.

## 2. Fixed groups in the ambient quotient

The map $C\to C_X(P)$ is onto with odd kernel, by parity on invariant fibers in $N$. It identifies the two fixed groups modulo their odd cores, with corresponding canonical lifts mapping onto each other. Also $\bar P$ is Sylow in $\bar H$. The centralizer $C_{\bar H}(\bar P)$ has central Sylow subgroup $Z(\bar P)$. Indeed any $2$-subgroup of that centralizer forms a $2$-subgroup of $\bar H$ with $\bar P$, hence lies in $\bar P$. By transfer and Part I this centralizer is solvable.

Take a canonical lift $K$ in $C$. By [LocalTransfer §§1–2](LocalTransfer.md) its image in $X$ lies in $E(X)$, and is a canonical lift in $C_X(P)$ with one orbit of supporting components under $P$. The orbit cannot be contained in $\bar H$, for that would put the nontrivial perfect image in $C_{\bar H}(\bar P)$. So it contains a component $L$ outside $\bar H$. The component dichotomy gives $[L,\bar H]=1$, since $\bar H$ is normal in $X$. In particular $P$ centralizes $L$ and the orbit is a singleton. The entire simple coordinate is fixed, so the image of $K$ is exactly $L$ by LocalTransfer (5). Its odd kernel is $O(K)$ by $O(L)=1$.

Conversely each component $L$ outside $\bar H$ is fixed by $P$ and is a component of $C_X(P)$ by intersection of subnormal chains. A normal odd subgroup there centralizes $L$ and has trivial intersection since $L$ has $2$-group center. Thus $L$ is a canonical lift contributing to II. If $\widetilde K_L$ is the canonical lift of $L$ in $N$, the corresponding lift in $C$ is exactly
$$
                         C_{\widetilde K_L}(P)^{(\infty)}.        \tag{2}
$$
Indeed the full preimage of $L$ in $C$ surjects onto $L$, and its terminal derived group is contained in $\widetilde K_L$ by perfectness. Conversely $C_{\widetilde K_L}(P)$ lies in that preimage. The derived groups at termination are therefore equal. This proves the bijection I–II.

Notice that the same argument works for a $2$-subgroup $P\le H$ which is not Sylow as long as $C_{\bar H}(\bar P)$ is solvable. Even without solvability, the correspondence holds on the side of II restricted to canonical lifts having image outside $\bar H$.

## 3. Projection to the action quotient

Sylow conjugacy gives $N=H N_N(P)$, so $C\triangleleft N_N(P)$ gives $J\triangleleft Q$. The map of $C$ onto $J$ has kernel $C_H(P)$. This kernel has central Sylow $Z(P)$ and normal odd complement by transfer. Since $Z(P)$ is central in $C$, after removing $O(C)$ the image of the kernel is the central $2$-group induced by $Z(P)$. In fact $O(C)$ maps onto $O(J)$. To see this, the preimage of $O(J)$ in $C$ has central Sylow $2$-subgroup $Z(P)$ and a characteristic normal odd complement, which is normal in $C$ and maps onto $O(J)$. The other inclusion is immediate. Thus
$$
         1\longrightarrow Z(P)\longrightarrow\widehat C
                  \longrightarrow J_0\longrightarrow 1          \tag{3}
$$
is central exact, using $O(J)=J\cap O(Q)$.

A central surjection with $2$-kernel between odd-core-free groups maps components bijectively to components. Indeed a component has central kernel and subnormal quasisimple image. Conversely take the last derived group of the preimage of a component. It is perfect and subnormal, surjects onto the component, and is quasisimple by central displacement over the center of the image. Uniqueness holds by the central kernel. The components of $J_0\triangleleft Q_0$ are exactly the components of $Q_0$ it contains, by intersection and lifting of subnormal chains. This proves II–III. The maps agree on the lift $K$ of §2 since $W$ has odd normal image in $Q$, so both projections to $Q_0$ factor the same homomorphism from $N$.

Finally
$$
              Q/J\simeq N_N(P)/(C N_H(P)).
$$
In terms of the conjugation action on $P$, the denominator removes the image of $N_H(P)$, including the inner automorphisms. The map $Q_0\to(Q/J)/O(Q/J)$ has kernel equal to $J_0$ extended by an odd group, so no additional nontrivial perfect subgroup can map trivially unless already contained in $J_0$. This gives the exact test in §1. If $P$ is cyclic its automorphism group is abelian. For generalized quaternion $P$ of order at least $16$ its unique cyclic subgroup of index two is characteristic, and the action on a generator there and on the other coset gives a $2$-group of automorphisms. For order eight the action permutes three cyclic subgroups with $2$-group kernel. This verifies the rank-one case using [Part II, Chapter 1, the noncyclic possibility](../../Embedding/01-reduction.tex). More generally $Q/J$ is solvable whenever $P$ has at most two generators, by the Frattini automorphism test and $\mathrm{GL}_2(2)\simeq S_3$.

## 4. Limits and finite interpretation

The rank restriction in the sufficient condition cannot simply be erased. Let $H$ be the even-sum subspace in the permutation space of dimension five over $\mathbf F_2$ and put $N=H\rtimes A_5$ in the faithful letter action. Then $P=H$, $C=H$ and $Q=A_5$, so there is no component in II although $Q$ is simple. All of $Q$ occurs in the action quotient $Q/J$.

In (1)–(3) each normal, centralizer, quotient or preimage test uses subgroup masks and least representatives on the supplied table. Strict subnormal and derived chains have length at most its size. Images in the automorphisms of $P$ can be taken as permutations of at most that many elements. This is a finite transfer subject to the inputs of LocalTransfer, Part I transfer for central Sylow subgroups and the indicated rank-one $2$-group calculation. The general comparison (1) does not need the last calculation.
