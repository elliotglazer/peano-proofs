# The Frattini subgroup must support a nontrivial plane action

Use [Frattini.md](Frattini.md) with the same exceptional uniqueness configuration. We prove
$$
                       [\Phi(Q),U]\ne1 .                                \tag{1}
$$
Thus the doubled lower bound of that note holds in both cases for the center action. The point of this argument is to use the orbit of a commuting conjugate of $A$ to recover a normalizer containing $U$, even when most of $Q$ has large nilpotence class.

## 1. The part of $Q$ acted on by the plane

Assume otherwise. By [Frattini.md, (1)](Frattini.md) we may take $[U,A]=1$. Continue to write $X=[Q,U]$, $C=C_Q(U)$. From its §1,
$$
 Q=XC,\quad [X,C]=1,\quad X'=X\cap C=X\cap\Phi(Q)\le A,\quad
 Z(X)=X',\quad C_Q(X)=C .                                               \tag{2}
$$
Indeed $Z(X)\le AC$ and $A\le C$. The quotient $V_1=X/X'\cong Q/C$ is elementary abelian. It is a module for $M/Q$ by (2), with no nonzero $U$-fixed vector by averaging. It is nontrivial since $U$ cannot centralize $Q$ by characteristic two. Also $P_0$ acts fixed-point-freely on $V_1$ by fixed-coset lifting.

Recall the notation $D=A^g$, $Q_D=Q^g$, $M_D=M^g$ for conjugates and write $X_D=X^g$. These groups depend only on $D$. Put $k=\dim A$ and $d=\operatorname{ord}_p(2)$. We have $k\ge d\ge3$. The following facts needed here have no class restriction.

* Distinct conjugates $A,D$ intersect trivially and $C_G(a)\le M$ for all $1\ne a\in A$, by the proof of [Spread.md, (2)](Spread.md) using the plane $U$. More generally $C_G(c)\le M$ for $1\ne c\in C$ by [Frattini.md, §1](Frattini.md).
* If $A,D$ are distinct and commute, $M\cap M_D$ has order prime to $p$ by [Spread.md, §1](Spread.md). In particular $D\cap C=1$, since otherwise a nonidentity element there has centralizer containing $U$ and lying in $M_D$.
* For such a pair, $Q\cap Q_D$ is elementary abelian by [Frattini.md, (4)](Frattini.md).

A distinct commuting pair must exist. Otherwise the last two paragraphs of [Spread.md, §5](Spread.md) give strong 2-embedding and a contradiction. They require only the centralizer and trivial-intersection assertions above, the rank bound on elementary sections of a Sylow 2-subgroup of $M/Q$, and the small-dimensional action bound there.

## 2. Mutual containment and a strict rank inequality

Fix any distinct commuting pair $A,D$ and put $D_0=D\cap Q$. Then $D\le M$, and $D_0$ has dimension at least $k-2$. For each $1\ne c\in D_0$,
$$
                C_X(c)=N_X(D)=C_X(D_0),\qquad
                [X:C_X(c)]\le 2^k.                                     \tag{3}
$$
In fact the first centralizer lies in $M_D$. If $x\in X$ normalizes $D$, it centralizes $D_0$ since $[D_0,x]\le D\cap A=1$ by $[Q,X]\le A$. The index follows from the homomorphism $x\mapsto[c,x]\in A$.

We record the rank inequalities with the contribution of $D_0$ kept explicit. Write $t=\dim D_0$. Every involution $\eta\in M/Q$ satisfies
$$
           \operatorname{rank}_{V_1}(\eta-1)\ \ge\
           \max\left\{\frac{(p-1)^2d}{4},\frac{p-1}{p-2}t\right\}.       \tag{4}
$$
The first bound is the square-scalar weight count in [Abelian.md, §2](Abelian.md). For the second, $D_0$ embeds into $V_1=Q/C$ by §1. Commutation on $X$ gives a biadditive pairing $V_1\times V_1\to A$ with zero radical by (2). Pairing against the image of $D_0$ computes actual commutators with $D_0$ since $C$ centralizes $X$.

Apply the decomposition of [Spread.md, (7)–(8)](Spread.md) to this pairing. Explicitly choose a nonzero projection of $D_0$ on a component indexed by a kernel line of $U$, possible since $V_1$ has no trivial part. Distinct such components pair trivially by averaging over the line. Inside the chosen component the $p-1$ subspaces indexed by the kernel planes of $U\times P_0$ have equal dimension by the prime-field scalars. Each pairs trivially with itself because its kernel projects onto $P_0$, which fixes no nonzero value in $A$. By zero radical one vector in one such subspace pairs nontrivially with $D_0$, and then by (3) injectively on $D_0$. Thus the sum of the other $p-2$ subspaces has dimension at least $t$. This proves a lower bound $(p-1)t/(p-2)$ on the whole component. Its orbit of lines under square scalars has size $(p+1)/2\ge3$. The involution on $U$ either interchanges opposite weights in every line or swaps at least two of these line components with one another, exactly as in Spread.md. This proves (4).

If $a\in D-D_0$, take its image as $\eta$. The group $J=C_X(D_0)$ acts on $D$ by shears $D/D_0\to D_0$, since $J\le M_D$ and $J\le Q$. This elementary action factors through a subgroup of $M_D/Q_D$ and has order at most four. Thus
$$
        \operatorname{rank}_{V_1}(\eta-1)
        \le\log_2[X:C_X(a)]\le k+2
$$
by (3). As in [Spread.md, §3](Spread.md), the first bound of (4) forces $k>4p-6$. For $p=5$ use $4\mid k$ and $k\ge14$, and for $p\ge7$ use $d\ge3$. The second bound of (4) with $t\ge k-2$ now exceeds $k+2$. Thus $D\le Q$, and by symmetry $A\le Q_D$.

We can now put $t=k$ in (4) and deduce the strict inequality
$$
                  \operatorname{rank}_{V_1}(\eta-1)>k+3                 \tag{5}
$$
for **every** involution in $M/Q$. Indeed if $k>3(p-2)$ use the second bound. Otherwise the first bound exceeds $3(p-2)+3$ for $p=5$ by $d=4$, and for $p\ge7$ by $d\ge3$. The corresponding inequality on $X_D/X_D'$ holds as well.

## 3. A proper subgroup of shears

By $C_Q(X)=C$ and $D\cap C=1$ the action of $X$ on $AD=A\oplus D$ is nontrivial. Its maps $D\to A$ have values in $X'$ by (2). Every nonzero map is injective by (3), so $X'=A$. Write $2^m$ for the number of these shears and $2^{m_D}$ for the opposite shears of $X_D$. We get
$$
                         1\le m,m_D\le k-1.                            \tag{6}
$$
Indeed evaluation at a nonzero vector gives the weak upper bound $k$. Equality gives the full spread contradiction in [Spread.md, §4](Spread.md), this time with $X,X_D$. Here is why its hypotheses apply. The $2^k$ translates of $D$ by $X$ and $A$ would partition the nonzero vectors of $AD$ by trivial intersection. These would be all conjugates of $A$ in $AD$. The opposite shear group is nontrivial as already proved. Thus $\langle X,X_D\rangle$ would be transitive on this set, and a member carrying $A$ to $D$ would conjugate $X$ to $X_D$. The opposite shears therefore realize all inverse parameters by equality of graphs. The products of the two swaps of Spread.md would give transitivity on the nonzero vectors of $A$ by $M\cap M_D$, contrary to $p\mid 2^k-1$ and §1. This proves (6).

For $u\in U$ we have $[D,D^u]\le A$, since $e^u=e[e,u]$ for $e\in D$ and $[e,u]\in X$. If this pairing is nonzero, it is nonsingular in both variables. Namely an element of either group centralizing a nonidentity member of the other must normalize the other by §1, hence centralize it since the commutators are in $A$ and both groups meet $A$ trivially. A single nonzero map is then an isomorphism, eliminating the radical on the opposite side as well. For each $e\in D$, the map induced on $D$ by $e^u$ is already induced by $[e,u]\in X$. We would obtain $2^k$ different shears, contradicting (6).

Consequently all conjugates $D^u$ for $u\in U$ commute pairwise. By mutual containment applied at $D$, and also at $A$, we have
$$
                  W=\langle D^u:u\in U\rangle\le E_0:=Q\cap Q_D .      \tag{7}
$$

## 4. The orbit centralizer

Set
$$
                       T=C_X(W),\qquad S_0=X\cap Q_D .
$$
Then $S_0\le T$ since $E_0$ is elementary by §1. Since $T\le C_G(D)\le M_D$, the group $T/S_0$ injects into $M_D/Q_D$. This quotient of $T$ is elementary abelian because $X^2 X'\le A\le S_0$. Thus
$$
                              [T:S_0]\le4 .                            \tag{8}
$$
Also $T$ is $U$-invariant. For each $e\in E_0$ write $e=xc$ with $x\in X,c\in C$. We claim $x\in T$. In fact $W$ is $U$-invariant and elementary, so by averaging it is generated by $[W,U]\le X$ and $C_W(U)\le C$. Now $e$ centralizes $W$ and $c$ centralizes $X$, so $x$ centralizes $[W,U]$. It also centralizes $C_W(U)$, proving the claim. Hence
$$
                                E_0\le T C.                            \tag{9}
$$

Suppose $S_0<T$. If $S_0$ were $U$-invariant, the quotient $T/S_0$ would have no nonzero $U$-fixed vector by averaging on $X/A$. But $U$ acts trivially on every binary space of dimension at most two since $p\ge5$. Thus there are $u\in U$ and $y\in S_0^u-S_0$. Then $y$ is an involution in $T$ whose image in $M_D/Q_D$ is nontrivial. On $T$ the homomorphism $t\mapsto [t,y]\in A$ kills $S_0^u$ since this group is elementary abelian. Its image has dimension at most two by (8). By (9) the same bound holds for $[E_0,y]$.

On the other side,
$$
               [X_D:X_D\cap Q]\le 2^{m_D+2}.                          \tag{10}
$$
Indeed $C_{X_D}(A)$ has index $2^{m_D}$ and lies in $M$. Its quotient by $X_D\cap Q$ is elementary abelian since squares and commutators lie in $D\le Q$. Again the elementary section has order at most four. The image of $X_D\cap Q\le E_0$ in $X_D/X_D'$ therefore has codimension at most $m_D+2$, and the difference induced by $y$ has rank at most two on that image. The full rank is at most $m_D+4\le k+3$, contradicting (5) for $D$.

We have proved $T=S_0$. By (9), $[E_0,U]\le T$, since $U$ normalizes $T$ and fixes $C$ pointwise. Thus $U$ normalizes $E_0$. Also $X_D$ normalizes $E_0$ by $[Q_D,X_D]\le D\le E_0$. This is a nontrivial 2-subgroup, so uniqueness applied to $N_G(E_0)$ puts $X_D$ in $M$. But $X_D$ acts by nontrivial opposite shears, which cannot preserve $A$. This contradiction proves (1).

## 5. Consequence for the Sylow index

On $Q/\Phi(Q)$ and $\Phi(Q)/\Phi(\Phi(Q))$ the action of $U$ is nontrivial, by (1) and generation modulo the Frattini subgroup for odd-order automorphisms. Both are $B$-invariant, so applying [Frattini.md, §4](Frattini.md) gives
$$
              v_2([G:N_G(P)])\ge\log_2|Q|
                            \ge(p^2-1)\operatorname{ord}_{p^a}(2).
$$
In particular the bounds at $5,7,11$ are now at least $96,144,1200$. The proof applies only under the exceptional clause with uniqueness and does not rule out actions nontrivial on both sections.

All subgroups above, including the orbit in (7), are generated from finite lists by table closure. The indices, ranks, fixed spaces and commutator maps have the same bounds as in Spread.md. Thus the new steps use only bounded searches and finite induction in the paper interpretation in $I\Sigma_1$.
