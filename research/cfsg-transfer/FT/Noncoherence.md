# A strict coefficient bound for the induced family

The [odd-order pilot][plan] asks what excludes a coherent map for the family induced from the derived subgroup of a maximal of type III, IV or V. In the setting below **a single coefficient** of a specified degree-zero difference would have to be too large. This is an individual mathematical argument. General transfer of integral isometries only makes the objects and the proposed map available in arithmetic.

## 1. Statement and hypotheses

We use the four local hypotheses in [Coherence, §1](coherence/README.md), including the additional local character input of §4 in the nonfree case. Here is the content needed to apply the result.

* The ambient group $G$ is of odd order, nonabelian simple with solvable proper subgroups. Inside it $M=K\rtimes A$, $K=M'$, $A,B$ are cyclic, $e=|A|>1$, $p=|B|$ is prime and $(|K|,e)=1$. For every $a\in A^\#$ one has $C_K(a)=B\le K'$. Write $W=AB$ and $W^\circ=A^\# B^\#$. Any conjugator returning even one member of $W^\circ$ to that set belongs to $W$.
* We use the specified Dade data for $K^\#\cup(W^\circ)^M$. On the mixed set the signalizer is trivial. Write $\tau$ for the map copying the value on each class to its packet, $\Delta$ for the union of the packets over $K^\#$. For the precise fusion and cross-coprimality conditions see [Dade, §1](coherence/dade.md).
* The partner is $N=(H\rtimes E)\rtimes B$, with $HE=N'$, $E\ne1$, $B$ normalizing $E$, $(|HE|,p)=1$ and $C_{HE}(b)=A$ for $b\in B^\#$. The subgroup $H$ is normal in $N$, Hall in $G$, contains $A$ and has trivial intersections outside $N$. These are the **same** $A,B$ as for $M$.
* If a nonidentity element of $E$ fixes a nonidentity element of $H$, use the separation and trivial intersections for $X=\{x\in(HE)^\#:C_H(x)\ne1\}$ and the equal-degree pair detecting $H$, as specified in [Coherence, §§1 and 4](coherence/README.md). The required consequence is a class function $T$ supported off $\Delta$ with $[C_0,T]=[C_j,T]\ne0$ in the notation below.

Take a nonprincipal linear character $\gamma$ of $K$, and put $\zeta=\operatorname{Ind}_K^M\gamma$. The orbit is free by [Frobenius partner, §1](FrobeniusPartner.md). For one nonprincipal index $j$ of $B$ take the signed irreducible $\psi_j$ of $M$ constructed in [Three characters, §2](alternative-proof/three-characters.md). It has values $\beta_j(b)$ on $ab$ for $a\in A^\#$ and $b\in B$. Its restriction to $K$ is signed irreducible. Put
$$
 D=\psi_j(1)=1+ek,\quad
 P=\operatorname{Ind}_K^M1_K,\qquad
 \mu_j=\operatorname{Ind}_K^M(\psi_j|_K).
$$
Here $k$ is a nonzero even integer, so $|D|\ge2e-1$. By the twist calculation the three functions $P,\zeta,\mu_j$ are pairwise orthogonal of squared norms $e,1,e$ and degrees $e,e,eD$. The construction and proof below work for any such $\psi_j$. In particular $D$ may be negative.

**Coefficient theorem.** Under the hypotheses just stated, for every irreducible $\lambda$ of $G$,
$$
       \left|[\,\tau(\mu_j-D\zeta),\lambda\,]_G\right|
                         \le |D|-1.                         \tag{1}
$$
Consequently no coherent map on the induced family exists. The implication from the named local types to the displayed hypotheses is a separate part of the [local analysis](local-analysis/README.md), and the equal-degree pair is a separate part of [ordinary characters](ordinary-characters/README.md). The theorem can be used directly whenever those hypotheses have been obtained by another route.

## 2. From one large coordinate to the principal column

Set $L=\tau(\mu_j-D\zeta)$ and $Y=\tau(\mu_j-DP)$. Both are defined on degree-zero inputs supported in $K^\#$. By the [integral Dade formula](coherence/dade.md) they are integral virtual characters supported in $\Delta$. The isometry gives
$$
                    \|L\|^2=e+D^2.
$$
Suppose an ordinary coordinate $a=[L,\lambda]$ satisfies $|a|\ge|D|$. Since $(|D|+1)^2>D^2+e$, we have $|a|=|D|$. Cancel that coordinate by setting
$$
               u=-\frac{a}{D}\lambda,\qquad v=L+Du .
$$
These are integral, $\|u\|^2=1$, $\|v\|^2=e$, and $v-Du=L$. No map on other elements is presumed.

Use the signed array $\eta_{il}$ constructed in [Coherence, §2](coherence/README.md) with $\eta_{00}=1$, and set $C_l=\sum_i\eta_{il}$. The [two-image argument](coverage/two-images.md) applies to exactly the three equations above, with $P$ there denoted by $\rho$. It gives
$$
           \tau(\zeta-P)=u-C_0,\qquad v=C_j,\qquad
                       Y=C_j-D C_0.                       \tag{2}
$$
For clarity, the extra ingredients in that argument are as follows.

1. Induction of $(\alpha_i-1)(\beta_l-1)$ from $W$ gives $\eta_{il}-\eta_{i0}-\eta_{0l}+1$. Thus an integral character supported on $\Delta$ has array coordinates of the form $r_i+s_l$. This uses disjointness of the mixed set and the packets over $K^\#$.
2. Extending $\psi_j-1-kP$ on both parts of the support shows that $Z=(Y-C_j+C_0)/e$ is integral. The difference $Y-\bar Y$ has squared norm $2e$ and is congruent to $C_j-C_{-j}$ modulo $e$. Each of the $2e$ signed units in the latter costs at least one in squared norm, with a unique least representative as $e\ge3$. Thus $Z=\bar Z$. This calculation is independent of $u,v$.
3. With $J=\tau(\zeta-P)$, the vector $J-\bar J$ has norm squared two. Its two opposite coordinates lie off the array by item 1. The difference of the equations for $L$ and $\bar L$ at either of these coordinates, using $4e<D^2$, forces $u-\bar u=J-\bar J$. Consequently $F=u-J$ is real. Its principal coefficient is $1$. Putting $t=[F,u]$, integrality gives $e[Z,u]=-Dt$, and $1+2t^2\le\|F\|^2=e+2t$. Since $(e,D)=1$, this forces $t=0$.
4. If $a_0=[J,\eta_{0j}]$, then $[F,Z]=a_0-ek$. For two real virtual characters only the principal coefficient contributes to this pairing modulo $2$, as the only self-dual irreducible is the principal one. Since $[Z,1]=-k$ is even, $a_0+1\ne0$. Hence columns $0,j$ of $F$ differ in every row. Each row costs at least one, exhausting the squared norm $e$. The principal coefficient forces row zero to be $(1,0,\ldots,0)$. The remaining rows have shape $(b,b-1,\ldots,b-1)$ by item 1 and the absence of $u$ from the array. With $p\ge3$, cost one forces $b=1$. Hence $F=C_0$. Now $v\equiv C_j\bmod e$ and $\|v\|^2=e$, giving (2).

## 3. Two contradictions

**Nonfree action.** By [Coherence, §4](coherence/README.md), the equal-degree pair on $N$ gives a virtual character
$$
             T=\epsilon\sum_l\eta_{il}+\epsilon'\lambda_*
$$
supported in $X^G$, with $\epsilon=\pm1$ and $\lambda_*$ orthogonal to the array. In particular $[C_0,T]=[C_j,T]=\epsilon$. Since $X^G\cap\Delta=\varnothing$, equation (2) gives $0=[Y,T]=(1-D)\epsilon$, impossible.

**Free action.** At each fixed $g\notin\Delta$, (2) gives $C_j(g)=D C_0(g)$. Power changes fix $C_0(g)$ and permute all nonprincipal column indices transitively because $p$ is prime. Thus $C_l(g)=D C_0(g)$ for every $l\ne0$ at this same $g$. For $g$ of order prime to $e$, the integer $C_0(g)$ is odd by [Frobenius partner, §2](FrobeniusPartner.md).

Let $S$ consist of these $g$ outside $\Delta$. The vector $C_0+D\sum_{l\ne0}C_l$ has squared norm $e(1+(p-1)D^2)$ and value $(1+(p-1)D^2)C_0(g)$ on $S$. The rational sum of squares in [Frobenius partner, §3](FrobeniusPartner.md) therefore gives
$$
                \frac{|S|}{|G|}\le\frac{e}{1+(p-1)D^2}
                   <\frac{1}{2p}.
$$
Indeed $(2e-1)^2>3e$ for $e\ge3$ and $3(p-1)\ge2p$. The [opposite count, §§1 and 4](FrobeniusPartner.md) gives $|S|/|G|>11/(21p)$, impossible. Only the group count and the packet size are used from that argument. Its second, independent norm estimate assumes a map on the full family.

This exhausts the actions and proves (1).

## 4. Matching the downstream statement

Let $\Lambda$ be the integer span of the characters induced from nonprincipal irreducibles of $K$. A coherent map $\nu$ as in the [source's definition][def] preserves inner products and agrees with $\tau$ on degree zero. The signed character $\mu_j$ belongs to $\Lambda$, since its restriction before induction has absolute degree greater than one. We have $\zeta\in\Lambda$ and $L=\nu\mu_j-D\nu\zeta$. The unit $\nu\zeta$ is a signed irreducible and is orthogonal to $\nu\mu_j$. Its underlying irreducible therefore has coefficient of absolute value $|D|$ in $L$, contrary to (1).

In particular the use of $P$ in (2) has not extended the domain of $\nu$. Both occurrences of $P$ are in degree-zero inputs to $\tau$. The reasoning takes an arbitrary witnessed configuration. This quantifier is required in the [noncoherence assertion][target] used by all six [assembly consumers][consumers]. No converse from the absence of a map to the strict coefficient bound has been used.

All comparisons after adjoining the ordinary tables are finite integer or rational calculations. A signed coordinate occupies a slot in a list of at most $|G|$ irreducibles. One can even bound the coordinates of $L$ by $|D|$ from the norm before proving (1). The universal ordinary quantifier, the two actions and the order test are bounded scans. The construction of the other tables, the legitimate induction predicates, and the dependencies of the branch are accounted for separately in the linked proofs. In particular this coefficient theorem alone does not prove odd-order solvability.

[plan]: https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R077/research/feit-thompson/README.md
[def]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L113-L160
[target]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L573-L578
[consumers]: coverage/README.md
