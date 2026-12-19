# T15.C. Completing the odd values on and off the rectangle

Use [Crossing](Crossing.md) and [CrossingShears](CrossingShears.md), with $E=T\oplus A$, $|A|=2^m$, $m=fsl$, $|T|=2^h$, $2\le h\le f$, $2\le s\le l$, $l\ge3$, $q=2^f$. The nonzero elements of $T$ will be written $t$, and we keep the same notation $H_t,U_t,M_t,Q_t,R_t$ for every $t\in E\setminus A$.

**Theorem O.** The group
$$
                   W=\langle U_t:t\in E\setminus A\rangle
$$
is odd, and $C_W(t)=U_t$ for all these $t$. It is normalized by $N_G(E)$ and by every $H_t$ with $t\in E\setminus A$. This includes $h=2$, when completion on $T$ alone would not be justified.

## 1. The common odd subgroups

For every $t\in E\setminus A$, $Q_t$ is elementary of order $2^h$, the group $T_t=E\cap R_t$ maps onto it, and $A$ maps to a full rectangle in $M_t$. To check this first take $t\in T^\#$ and $u=t+\lambda(t)X\in (T')^\#$ from (15). The pair is a crossing since $R_d\cap R_a$ is odd and matching passes along commuting triples by (C1). We have $A\le K_t\cap K_u$ by (C1) at the two matched pairs with $d,a$, respectively. Since $u$ acts at $t$ by $\lambda(t)X$ in that rectangle and $t$ acts at $u$ by the same actual element in $A$, the argument of [Crossing §4](Crossing.md) gives both projected centralizers elementary of order at most $q$. The equality $C_{R_d}(t)=C_{R_t}(d)$ gives $|Q_d|=|Q_t|$ by comparing 2-parts. Both projections are onto by odd fibers because the projected centralizers are abelian. The equality is immediate if $t=d$. Now (16) transports these conclusions to every $t\in E\setminus A$.

For $t,u\in E\setminus A$,
$$
                           C_{U_t}(u)=C_{U_u}(t).               \tag{29}
$$
Indeed $C_{X_t}(\bar u)$ has trivial odd core. The action of $u$ on $M_t$ is identity or an inner unipotent since $E$ projects onto $Q_t\times\bar A$. The normal subgroup $C_{M_t}(\bar u)$ of this fixed group has trivial odd core by simplicity or (17). An odd normal subgroup must centralize it. Its action on $M_t$ is trivial by (17) or centralization of the inner group, and $Q_t$ is elementary. This proves the assertion. Project $H_t\cap H_u$ onto the fixed group by odd fibers to see that $C_{U_t}(u)$ is the odd core of the intersection. This proves (29).

## 2. The lifted shears in the full centralizer of $A$

Write $I=O(C_G(E))$, so $C_G(E)=E\times I$. Put $B=N_G(E)$ and lift the preimage in $B/I$ of the full shear kernel (16) to a Sylow 2-group $Q$ in its preimage in $B$. It contains $E$, has order $2^{2m+h}$, and lies in $H=C_G(A)$. The lift is unique up to $I$-conjugacy by Sylow conjugacy in the preimage. The action of $N_B(Q)$ on $E$ is the whole action of $B$, and $I\cap N_B(Q)$ centralizes $Q$.

The subgroup $A$ is central in $Q$ and $Q/E$ identifies with $A$ via $[d,-]$ by (16). For $u\in Q\setminus E$, its square lies in $E$ and is fixed by the nonidentity shear, hence lies in $A$ by injectivity of $\lambda$. Thus $Q/A$ is elementary.

Use the special product $W_d$ on $A$ fixing $T$ pointwise. On $Q/A$ it acts via lifts, well defined since the kernel on $E$ acts trivially on this quotient. As in [Rectangle §5](Rectangle.md), the line $E/A$ of that proof can here be replaced by the trivial module $T$ of rank $h$. Explicitly, sum three operations of the right special group which sum to zero on $A$, using the identity, $b$ and $1+b$ built from binary companion blocks of sizes two and three with no zero or one eigenvalue. Their sum on $Q/A$ has image $E/A$ and restricts there to the identity. The kernel is a complement invariant under the commuting left special action. It is the unique left-invariant complement since left transvection differences span $A$ and so there is no nonzero left-invariant map from $A$ to a trivial module. Hence this complement is $W_d$-invariant.

Let $V$ be its preimage. Then $Q=V\rtimes T$ and $V/A$ is identified with $A$ by $[d,-]$. The commutator on $V$ vanishes by the bilinear argument of [Rectangle §5](Rectangle.md), using the factor of dimension $l\ge3$ for its independent inputs. In detail an equivariant binary bilinear map on $A\times A$ to $A$ on inputs $v\otimes z,w\otimes z'$ with $v,w$ independent in that larger factor has output in their two-space tensored with the other factor, by the pointwise stabilizer. Its coefficient of $v$ is independent of $w$ outside the line of $v$ by transitivity fixing $v$. Using two $w$ independent modulo that line and their sum forces the coefficient zero by additivity. The other coefficient vanishes the same way and the dependent case follows by addition. Thus $V$ is abelian. Its square map on $V/A$ into $A$ is a scalar by the two special groups acting transitively on nonzero rank-one matrices, with each such stabilizer fixing just its scalar line.

## 3. An obstruction using the additive field

In fact $V$ is elementary. If its square scalar were nonzero, $2V=A$ and $V$ would be free over $\mathbf Z/4$ of rank $m$, by lifting a basis modulo $A$ and observing that its doubles are a basis of $A$.

The action of $W_d$ lifts to an actual action on $V$. More precisely use those representatives normalizing $Q$ which lie in $H_d$ and project to $M_d$. They induce the full special product on $E$ after restriction to the preimage of that product, by the block lifts of [CrossingShears §8](CrossingShears.md) and adjustment by $I$. This adjustment is allowed because $I\le U_d$ by [Crossing §7](Crossing.md). The kernel in $E\times I$ has $E$ part in $A$ and $I$ part centralizing $Q$, so acts trivially on $V$.

On the larger natural factor take one root group with parameter $a\in k$. On the binary space $V/A$ this action contains a direct summand of the form
$$
                      \begin{pmatrix}I&M_a\\0&I\end{pmatrix},
$$
where $M_a$ is multiplication by $a$ on the binary space $k$. Take one coordinate of the other tensor factor and the two coordinates of this root, choosing the dual convention if needed. In a lifted basis the corresponding diagonal block in the action on $V$ gives a homomorphic lift of this summand modulo four. The cross products of the two off-diagonal blocks vanish modulo four since both are even.

Write its matrices as
$$
        \begin{pmatrix}I+2P_a&B_a\\2R_a&I+2S_a\end{pmatrix},
                          \qquad B_a\bmod 2=M_a .
$$
Squaring gives $M_a R_a=0$ modulo two, hence $R_a=0$ modulo two for every $a$, including zero by the identity matrix. Multiplication now gives additivity of $P_a,S_a$ modulo two. Squaring in the upper-right corner gives, for $a\ne0$,
$$
                   P_a+M_a S_a M_a^{-1}=I
                    \quad\text{over }\mathbf F_2 .
$$
For an additive map $k\to k$ take the coefficient of $X$ in its unique expression $\sum_{i=0}^{f-1}c_i X^{2^i}$. Uniqueness follows by the polynomial degree and existence by counting. This is an additive functional fixed by conjugation by every $M_a$, $a\ne0$, and is one on the identity. Thus an additive function of $a$ would be one at every nonzero $a$, impossible for $q\ge4$. This proves the assertion without assuming either factor has dimension four.

In particular $[v,t]=\lambda(t)[v,d]$ in $A$ for $t\in T$, $v\in V$, and $C_V(t)=A$ for $t\ne1$. Here the identity of $T$ is written $1$ in multiplicative expressions. Every involution off $V$ in $Q$ lies in $E$, by squaring $vt$. Any elementary subgroup meeting $Q\setminus V$ has order at most $2^{m+h}$ since its intersection with $V$ centralizes a member of $Q\setminus V$. As $m>h$, $V$ is characteristic in $Q$ by its order $2^{2m}$. So too is $E$, generated by the involutions outside $V$.

## 4. The bottom of the completion argument

We work in $H=C_G(A)$. The group $Q$ is Sylow in $H$. Indeed $N_H(Q)\le B$ by characteristicity of $E$. By (16) and (24) the 2-part of its action on $E$ is at most $2^m$, since its action on $A$ is trivial and the residual scalar group on $T$ is odd. The kernel has 2-part at most $|E|$, so the claim follows by normalizer growth.

Since $A$ is central in $H$, a Sylow subgroup of $H/A$ is the elementary group $Q/A=(E/A)\oplus(V/A)$. Each summand is strongly closed in that Sylow subgroup. Indeed its normalizer as a whole preserves both summands, since it lifts to $N_H(Q)$. The normalizer of an abelian Sylow subgroup controls its element fusion by the Sylow argument in the centralizer of a target element. Apply [T08 Theorem S](../T08/02-Separation.md) to the two nontrivial disjoint summands in $H/A$. Their normal closures commute modulo $O(H/A)$. We have $O(H/A)=O(H)A/A$ by central Sylow transfer in the preimage of the odd core. Put
$$
                    H'=H/O(H),\qquad J=H'/A,
$$
identifying 2-subgroups through odd quotients when the map is injective.

For $t\in T^\#$, $C_H(t)$ has normal odd subgroup $C_{U_t}(A)$ with quotient $E$. This follows from the full image of $E$ and the centralizer of a rectangle in [Crossing §7](Crossing.md). The preimage of $C_{H/A}(tA)$ in $H$ contains $C_H(t)$ normally with elementary 2-quotient, by the displacement into the central subgroup $A$. Thus this preimage is odd-by-2, since the indicated odd subgroup is characteristic in $C_H(t)$. Centralization lifts through the remaining odd quotient by parity on fibers, so $C_J(tA)$ is odd-by-2 as well.

The normal closure of $V/A$ in $J$ lies inside this last centralizer by Theorem S. Its odd core is trivial by normality in $J$, so it is a normal 2-group. It lies in the indicated Sylow group, and equals $V/A$ by strong closure. For the last assertion, conjugacy of elements in that Sylow group through the odd quotient lifts by Sylow conjugacy over the target cyclic group. Thus $V$ is normal in $H'$.

The action kernel $D=C_{H'}(V/A)$ contains $Q$, and centralizes $A$. Its action on $V$ is therefore by binary shears. The kernel $C_{H'}(V)$ is normal in $H'$ and has Sylow subgroup $V$, since $C_Q(V)=V$. This Sylow subgroup is central there. Its normal odd complement is characteristic and so trivial. Therefore $D$ is a normal 2-group and $Q=D$.

It follows that every $C_{U_t}(A)$ for $t\in T^\#$ lies in $O(H)$. Indeed its odd image in $H'$ is normal in $C_{H'}(t)$ by odd lifting, hence centralizes $C_Q(t)=E$. It acts trivially on $Q/E$ as well by the identification $[t,-]:Q/E\to A$. On $V$ such an odd action is trivial, since it is trivial on $A$ and $V/A$. Thus the image belongs to $C_{H'}(V)=V$ and is trivial. The same assertion for every $t\in E\setminus A$ follows by the shears (16), represented by elements of $H$.

For $B_0\le A$ define
$$
                 W_{B_0}=\langle C_{U_t}(B_0):t\in E\setminus A\rangle .
$$
We have proved $W_A\le O(H)$ and $C_{W_A}(t)=C_{U_t}(A)$ for all these $t$. For the inclusion from left to right use $C_{O(H)}(t)\le O(C_H(t))=C_{U_t}(A)$.

## 5. Descending the subspaces

For each $B_0\le A$ we claim that $W_{B_0}$ is odd and
$$
 \begin{aligned}
 C_{W_{B_0}}(t)&=C_{U_t}(B_0) &&(t\in E\setminus A),\\
 C_{W_{B_0}}(x)&=W_{B_0+\langle x\rangle} &&(x\in A\setminus B_0).
 \end{aligned}                                                   \tag{30}
$$
The base case is §4. Suppose $B_0<A$ and the assertion holds at all larger subspaces. Work in $C_G(B_0)/B_0$, where $E/B_0$ has rank at least $h+1\ge3$. To its nonzero vectors assign the images of the following odd groups, centralized by $B_0$ and normalized by $E$:
$$
      t+B_0\longmapsto C_{U_t}(B_0)\quad(t\notin A),\qquad
      x+B_0\longmapsto W_{B_0+\langle x\rangle}\quad(x\in A\setminus B_0).
$$
For a change of $t$ by $b\in B_0$, (29) identifies the same group, since its elements already centralize $t,b$. Each value centralizes its own line. For odd elements here centralizing a representative modulo $B_0$ is the same as centralizing it exactly. Indeed a commutator in the central 2-group $B_0$ raised to the odd order of that element is one.

The balance inequalities for two vectors outside $A$ follow from (29). For an outside and an inside vector use the first equality of (30) at the larger subspace. For two inside vectors use the second equality there or equality of the two lines. Consequently [I.11.3](../../OddOrder/11-conclusion.tex#L64) gives an odd completion with the indicated centralizers in the quotient. It is the image of $W_{B_0}$ since the inside groups are already generated by subgroups of the outside values. The full preimage of this odd completion has central Sylow subgroup $B_0$ and a normal odd complement by transfer. All generators of $W_{B_0}$ lie in that complement, so the completion lifts isomorphically to $W_{B_0}$ and (30) holds. This proves the claim by descending dimension.

## 6. Normalization and scope

At $B_0=0$ we have $W=W_0$ and $C_W(t)=U_t$. The normalizer of $E$ preserves $E\setminus A$ and thus $W$. For any $t\in E\setminus A$, the group $T_t$ has rank at least two and all its nonidentity members belong to $E\setminus A$. The coprime generation on a four gives $W=\langle U_v:v\in T_t^\#\rangle$ by (30). Now $T_t$ is Sylow in $R_t\lhd H_t$. Each member of $H_t$ normalizes $T_t$ after adjustment by $U_t$ by Sylow conjugacy. This adjusted element normalizes $W$, and $U_t\le W$. Hence $H_t$ normalizes $W$ as asserted.

All the subgroup operations are masks, coset lists and normalizer tests in the original finite table or its sections. The actions on $Q/A$ and $V$ are on groups of order at most that table size, and the proof of §3 uses only $f$ coefficients of field elements for each additive operator. The subspace induction in §5 ranges over masks in $A$ and has at most $m$ strict dimension changes. The cited [T08 separation theorem](../T08/02-Separation.md) is used for a general finite group and the elementary summands, precisely its involution-generated conclusion. [I.11.3](../../OddOrder/11-conclusion.tex#L64) is applied in the stated centralizer quotient with the actual normalized odd groups, including the previously constructed values on the inside lines. No assertion of completion for a four alone is used.

