# No plane centralizes the binary center

Under the elementary strong hypotheses of [ControlledCenter](ControlledCenter.md),
$$
                      r_3(C_P(A))\le1 .                              \tag{1}
$$
In particular $C_A(P)=0$ and the binary center has dimension at least four. We give the strict case, completing the controlled-plane exclusion. All uses of earlier calculations below are identified also where their original hypothesis that $P$ fixes $A$ has to change.

Suppose the rank is at least two. By ControlledCenter we have $A$ a plane with $P$ transitive on $A^\#$ and $Z=\langle z\rangle$ the line fixed by $T$ on $A$. Use [MovingNatural](MovingNatural.md) and [MovingLayers](MovingLayers.md) with
$$
 \begin{gathered}
       R=O_2(X),\quad E=\langle Z^X\rangle\le U,\quad C_T(E)=R,
             \quad D=UR/R,\quad W=\langle E^P\rangle,\\
       A\le W,\qquad C_P(W)=1,\qquad C_T(W)\le R\cap U .
 \end{gathered}
$$
Here $D$ is nonabelian and the strict displacement inequality holds on $E$ for every nonzero elementary subgroup of $T/R$. In particular $\dim E\ge4$, since a nonidentity involution in $D$ has displacement at least two. The inclusion $C_T(W)\le R\cap U$ follows directly from $E\le W$, faithfulness of $P$ on $W$ and the composition-series observation of [MovingPair, §1](MovingPair.md).

## 1. An offender in the image of $R$

Use hats for images on $W$. The map $\pi:\widehat T\to\Sigma$ has kernel $\widehat U$. Each $\widehat U$-action on $E^a$ for $a\in P$ gives a map $\rho_a:\widehat U\to D$, identifying the action by transport. Put $\rho=\rho_1$. The intersection of the kernels is trivial.

By the argument of [Excess, §1](Excess.md), every nonzero elementary $B\le\widehat U$ has $d_W(B)>r_2(B)$, at a cost of at least one unit of excess per kernel drop on the $E^a$. Further some nonzero elementary $L\le\widehat R$ has
$$
           d_W(L)\le r_2(L),\qquad B=L\cap\widehat U,\quad
                     S=\pi(L),\quad k=r_2(S)>0 .                    \tag{2}
$$
Indeed strictness on $E$ puts every largest elementary subgroup of $T$ inside $R$ by replacement. Their join is thus normal in $X$, so they cannot all lie in $U$ since then the join would also be normalized by $P$. The image of any one leaving $U$ gives (2) by the replacement using $W$. This argument uses only faithfulness of $P$ on $W$, not on an individual layer.

Set
$$
                          N=C_P(\widehat U).
$$
This subgroup is invariant under $\Sigma$ and normal in $P$. Its action on $A$ is faithful. Indeed if $p\in N$ fixes $A$, then $[W,p]$ is $U$-invariant and if nonzero contains a nonzero $U$-fixed vector. Such a vector belongs to $A$, contradicting the coprime direct sum. Thus $p$ fixes $W$ and is trivial. So $|N|\le3$.

We claim that $S$ centralizes $N$. Suppose otherwise and take $N=\langle p\rangle$ of order three and $l\in L$ with negative sign on $N$. The operator $p$ is fixed-point-free on $W$ since its fixed space is $U$-invariant and $C_A(p)=0$. Thus $1+p+p^2=0$ on $W$. Since $p$ centralizes $\widehat U$, the operator $l$ inverts $p$ on $W$. But $L$ fixes $E$ pointwise. Therefore $B$ fixes $E^p$ pointwise, and $l$ has no nonzero fixed vector on $E^p$. Indeed it sends $v^p$ to $v^{p^{-1}}$ for $v\in E$, giving difference $v$. Hence
$$
             d_W(L)\ \ge\ d_W(B)+\dim E\ >\ r_2(B)+k
$$
using $\dim E\ge4$ and $k\le3$, even if $B=1$. This proves the claim.

## 2. The bound for the primitive quotient

Choose $L$ as in (2) minimizing $d_W(L)-r_2(L)$ among elementary subgroups of $\widehat R$ and then maximizing order. If $B=1$, [Excess, §2](Excess.md) through the upper central series argument shows $L$ centralizes $\widehat U$. It follows that $S$ fixes $P/N$ by passage to the outer automorphism group of $\widehat U$. In detail the image of $P$ on $\widehat U$ meets the inner group trivially, and the lifts of $S$ from $T_1$ act by inner automorphisms if $L$ centralizes $\widehat U$. But $S$ also fixes $N$ by §1, so it fixes $P$ by coprime lifting, contrary to faithfulness. Thus $B\ne1$.

Put $s=r_2(\Sigma)$. Some elementary subgroup of $D$ of positive rank $b$ satisfies
$$
                           b<d_E\le b+s-1.                           \tag{3}
$$
Otherwise the first kernel drop on $B$ costs at least $s$ units of excess, giving $d_W(L)\ge d_W(B)\ge r_2(B)+s$. Then $k=s$ and $C_W(B)=C_W(L)$. This is impossible since $B$ fixes $A$ and $S=\Sigma$ moves it.

Now [ExcessRows](ExcessRows.md) applies in full. Its inputs are the primitive hypotheses on $X$, the action on $E$ with kernel in the core, nonabelian $D$, strictness and (3). Its displacement and catalogue arguments do not use fixation of $A$. We obtain the solvable row at five or seven, or $X/R=\operatorname{PGL}_2(7)$. The elementary rank of $D$ is at most two. In particular the kernel drops on $B$ in (2) give
$$
                      r_2(B)\le 2k,\qquad d_W(L)\le3k .              \tag{4}
$$

## 3. Detecting the signs on central elements

Put $C=\Omega_1 Z(\widehat U)$. We need
$$
                             C_S(C)=1 .                              \tag{5}
$$
The proof of [CentralCosts, §1](CentralCosts.md) up to the final use of faithfulness gives
$$
                     [P,C_S(C)]\le C_P(\widehat U)=N .
$$
Indeed $S\le\pi(R)$, so lifts of each of its elements act on the projection at $E$ by inner operators from $\widehat U$. The induction there fixes successively all upper central terms of $\widehat U$ under $[P,C_S(C)]$, using the joint faithfulness of $\rho_a$. By §1 $S$ centralizes $N$, so $[P,C_S(C),C_S(C)]=1$. Coprime action gives (5).

This supplies exactly the faithful action used in CentralCosts, §§2–4 for our particular $L$. The functionals on $C$ and the separation of the individual projections use only this faithfulness for $S$, and the same lift permutations of the $E^a$. Consequently the solvable rows give $d_W(L)\ge4k$ just as there, contradicting (4).

## 4. The dihedral row

We are left with $X/R=\operatorname{PGL}_2(7)$. In the dihedral notation of [Seven, §1](Seven.md) use $z_0=r^4$ for the central involution of $T/R$ to distinguish it from $z\in Z$. We have $D=T/R$ by the argument there excluding a cyclic $I$ for an index-two dihedral subgroup, using MovingLayers here. In particular
$$
                      E\cap A=C_E(U)=Z .                            \tag{6}
$$

Apply the two-level separation estimates of Seven, §§2–4 to the **one** offender $L\le\widehat R$ in (2). Their hypotheses on the central functionals are (5) and $D=T/R$. We do not need them for offenders outside $\widehat R$. Here $\rho(B)=1$ because $L$ fixes $E$, so $e=0$ in those estimates. To spell out the specialization, let $K_1=C_S(C')$ with $C'$ the square subgroup of the simultaneous even-rotation group in Seven, §2. Put
$$
         u=r_2(K_1),\quad m=k-u,\quad Q_1=[P,K_1],\quad
          W_1=\langle E^a:a\in Q_1\rangle,\quad
          h=r_2(C_B(W_1)),\quad t=r_2(B)-h .
$$
Writing $d=d_E(z_0)$, the inequalities (4)–(7) there give
$$
             k+t+h\ \ge\ d_W(L)\ \ge\
                 \max\bigl(4m+u d,\ \max(u d,2t)+3h/2\bigr).
                                                                    \tag{7}
$$
For $d\ge3$, (4) and the first term force $m=0$, $d=3$ and $t+h=2k$. The other terms then force $h=0$ and $3k\ge4k$, impossible. Thus $d=2$. The second term gives $h/2\le m-|t-u|$ and $t+h\le k+m$. The first gives $t+h\ge k+2m$, so
$$
         m=h=0,\quad u=t=k,\quad K_1=S,\quad
                          d_W(L)=2k.                                 \tag{8}
$$

Let $F_a$ be the fixed space of the transported central involution in $E^a$, and put $F_*=\sum F_a$. By the separation in Seven, §5(ii), $d_{F_*}(L)=0$. Indeed adding an arbitrary summand of $F_*$ to the selected $k$ central displacements in (7) leaves all the separating differences unchanged, since $F_*$ is invariant under $L$ and fixed by $C$. Those selected complements already account for all $2k$ dimensions. Now $A\le F_*$ by $Z\le F_1$ and $A=\langle Z^P\rangle$, where $F_1$ denotes the space at the identity index. Thus $S$ fixes $A$, and $Q_1=[P,S]$ fixes $A$.

Put $M_a=[E^a,z_0]$ in the respective transported coordinates and $M_*=\sum M_a$. Each $M_a$ is a plane, and $[M_a,U]\le A$ since a 2-group acts on a binary plane through a group of order at most two. Since $M_*\le F_*$, the subgroup $S$ acts trivially on $M_*A/A$. Thus $Q_1$ fixes $M_*A/A$, and also $A$ as just proved. By odd order $Q_1$ fixes $M_*$ pointwise.

We finish with the argument of Seven, §5(iii)–(iv) in the central case. The selected spaces $E^{a_i}$ for $a_i\in Q_1$ together with $C_W(L)$ span $W$ by (8). On each selected space $B$ acts through the center by Seven, (3) and $\rho(B)=1$. Therefore $[W,B]\le M_1$, since $M_{a_i}=M_1$. Every nontrivial projection of $B$ at any $E^a$ is central. Otherwise a reflection would have displacement space $M_1$ by strictness, as would its conjugate by a rotation of order eight because $M_1$ is $U$-invariant. These involutions would commute on $E^a$, contrary to faithfulness of the dihedral action. Hence any nontrivial projection at $a$ gives $M_a=M_1$.

For $p\in C_P(S)$ central separation at the translated indices $a_i p$ gives $d_{W_1^p}(L)\ge2k$ as in Seven, §5(iv). If $B$ fixed this whole space then $d_W(L)\ge d_W(B)+2k>2k$, impossible. Thus some $a\in Q_1$ satisfies $M_{ap}=M_1$, whence $M_1^p=M_1$. By $P=Q_1 C_P(S)$ this plane is invariant under $P$. But $M_1\cap A=Z$ by (6) and the nonzero fixed space of $U$ on $M_1$. This makes $Z$ invariant under $P$, contradicting transitivity on $A^\#$. The proof of (1) is complete.

### Consequences and checks

By [LocalPlane](LocalPlane.md) and [Seven](Seven.md) we already have $C_A(P)=0$. If $\dim A\le3$, its automorphism group has 3-part at most three by the binary general linear order formula, so the kernel in $P$ contains a plane by intersecting with a triple, contrary to (1). Thus $\dim A\ge4$.

The use of (5) is restricted to $S=\pi(L)$, and the equality argument uses $L\le\widehat R$. In particular this proof does not assert (5) on all of $\Sigma$. The assertion $S$ fixes $A$ in §4 follows from capacity in the central projection comparison. It is not assumed at the outset. All subgroup, orbit and displacement computations use the same bounded finite choices as the indicated preceding results.
