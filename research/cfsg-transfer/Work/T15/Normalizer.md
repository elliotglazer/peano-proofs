# T15.L. The elementary subgroup and its ambient normalizer

Continue [Rectangle.md](Rectangle.md) with $r\ge4$. Set $B=N_G(E)$, $I=O(C_G(E))$ and $D=N_B(Q)\cap H$ as there.

## 6. An obstruction modulo four

There is a homomorphism $\chi:H\to C_2$ with $\chi(t)\ne0$, killing the preimage of $S$. Indeed use transfer in $X$ to the sign on $\langle\bar t\rangle\times S$. Centrality and odd index give the asserted value. Perfectness of $S$ and the odd kernel give the assertion on the preimage. Throughout, a sign with values in $C_2$ can be transferred on right cosets by multiplying its values on the correcting factors for any right transversal. Reindexing proves multiplicativity. A fixed coset of an involution contributes its conjugate in the subgroup and a two-cycle contributes the identity.

By §5 the group $D$ normalizes $V$ and induces $W$ on $A$. The group $D\cap\ker\chi$ still induces $W$, since the value of $\chi$ can be corrected by $t$. Its kernel on $A$ centralizes $V$. Indeed it belongs to $(E\times I)\cap N_B(Q)\cap\ker\chi$, where the $E$ part lies in $A$ and the $I$ part centralizes $Q$. Hence there is an actual action of $W$ on $V$, inducing the stated action on $V/A$.

Suppose $\lambda\ne0$ in (7). Then $2V=A$ in additive notation and $V$ is free of rank $d$ over $\mathbf Z/4$. For example lift a basis modulo $A$. Its doubles are a basis of $A$ by (7), proving the assertion. In the left special factor use $\operatorname{GL}_4(2)$ on the first four rows, fixing the remaining rows. Its action on $V/A$ admits the natural binary four-space as a direct summand, using the entries of one column and one coefficient in a binary field basis. Lift a basis respecting this decomposition. The top left four-by-four block now gives a homomorphism
$$
      \operatorname{GL}_4(2)\longrightarrow\operatorname{GL}_4(\mathbf Z/4)
$$
reducing to the identity. Both off-diagonal blocks are even so the cross terms in multiplication vanish.

This is impossible. The binary group is perfect by elementary generation and $[1+E_{ik},1+E_{kj}]=1+E_{ij}$ for distinct indices. Thus the determinant of each lift is one. Write the lift of $1+E_{12}$ as $1+E_{12}+2M$. Squaring gives $M_{21}=0$ and $M_{11}+M_{22}=1$ modulo two. Commuting it with the lift of $1+E_{34}$ gives $M_{33}=M_{44}$ modulo two by comparing position $(3,4)$. But then
$$
 \det(1+E_{12}+2M)\equiv1+2\operatorname{tr}((1-E_{12})M)
                         \equiv3\pmod4,
$$
by the determinant expansion. Thus $V$ is elementary abelian, and $Q=V\rtimes\langle t\rangle$.

## 7. The centralizer of the induced involution

Take $M=N_G(V)$, $C=C_G(V)$, $Y=M/C$, and let $\tau=tC$. Then $M<G$ by simplicity. In the action of $t$ on $V$ the image and kernel of $t-1$ both equal $A$ by (7).

First, $C=V\times O(C)$. Indeed take a $t$-invariant Sylow 2-subgroup $P_0$ of $C$ by parity of their number. It contains $V$. If larger, take a nonidentity fixed coset $gV$ of $t$ in $P_0/V$ by parity. Then $[t,g]\in V$ is fixed by $t$, hence belongs to $A=[V,t]$. Correcting by $V$ gives a member of the same coset centralizing $t$. It centralizes $E$ as well, so belongs to $E$ by (4). But elements of $E$ centralizing $V$ belong to $A$, a contradiction. Now $V$ is a central Sylow group of $C$ and transfer directly to $V$ is the identity there, proving the product assertion.

Second, $C_Y(\tau)$ is the image of $M\cap H$. Indeed for $g\in M$ centralizing $\tau$ modulo $C$, write $t^g=tvo$, $v\in V$, $o\in O(C)$. Squaring modulo $O(C)$ gives $v\in A$. Correct by $V$ to have $t^g\in tO(C)$, then by $O(C)$ by Sylow conjugacy in $\langle t\rangle O(C)$. The new representative belongs to $H$.

The group $M\cap H$ preserves $A=C_V(t)$, hence $E$, and contains $D$. It induces precisely $W$ on $A$. Its kernel on $A$ belongs to $E\times I$ by (4). Such an $I$ part normalizes $V$, centralizes $t$, and acts trivially on both $A$ and $V/A$ by (7). Since the kernel of the actions on both spaces is a binary shear group, this odd part acts trivially on $V$. Thus the action kernel on $A$ in $C_Y(\tau)$ is $\langle\tau\rangle$. Finally $\chi$ kills $C\cap H$, whose Sylow 2-subgroup is $A$. It descends to a sign nonzero on the central involution $\tau$ in $C_Y(\tau)$. This proves
$$
              C_Y(\tau)=\langle\tau\rangle\times W .          \tag{8}
$$
The modules on $A$ and $V/A$ are identified by $\tau-1$.

## 8. Fusion in $M$

There is no member of $t^G$ in $V$. Otherwise its centralizer would contain $V$ of order $2^{2d}$, whereas every abelian 2-subgroup of $H$ has order at most $2^{d+1}$ by (1) and §2.

Let $b\in M\cap t^G$. Write $F=C_V(b)$. The square-zero difference of $b$ on $V$ gives $\dim F\ge d$. Now $F\langle b\rangle\le C_G(b)$ is abelian of order at least $2^{d+1}$, so equality holds. Carry $b$ to $t$ and adjust within $H$ to carry $F\langle b\rangle$ to $E$ by §2 and the odd-kernel adjustment. For the resulting element $g$ we have actually $F^g=A$, since $F$ avoids $t^G$ and $t^G\cap E=t+A$ by (6).

Thus $V^g$ centralizes $A$ and has $[V^g,t]=A$ by dimension. In particular it normalizes $E$ and acts by shears. So $V^g\langle t\rangle$ is a Sylow group in the preimage from §5, and we can adjust $g$ by $I$ centralizing $E$ to carry this group to $Q$. In $Q$ the only elementary group of order $2^{2d}$ is $V$. Indeed any such group meeting $Q\setminus V$ intersects $V$ in at most $C_V(t)=A$ and has order at most $2^{d+1}$. It follows that the adjusted $g$ belongs to $M$. This proves
$$
                        M\cap t^G=t^M .                       \tag{9}
$$

## 9. A quadratic action bound

Say a subgroup $U$ acts quadratically on a binary vector space if $(u-1)(v-1)=0$ there for all $u,v\in U$. We claim that every nontrivial elementary abelian 2-subgroup $U\le W$ acting quadratically on $A$ satisfies
$$
             \operatorname{rank} U<\operatorname{codim}_A C_A(U)
             \quad\text{over }\mathbf F_2.                   \tag{10}
$$
It lies in the product of the two special images and lifts isomorphically to an elementary group on the two tensor factors over $k$, by the odd scalar kernel. Regard the second factor as the dual natural space. Each factor has a nonzero common fixed vector by parity. Using these vectors in the tensor product shows that both factor actions are quadratic.

Write two members as $(1+B,1+D_1)$ and $(1+B',1+D_1')$. The relations $BB'=D_1D_1'=0$ and quadraticity on the tensor product imply
$$
                     B\otimes D_1'+B'\otimes D_1=0 .
$$
If some member has both entries of its difference nonzero, every pair of entries is a common scalar multiple of that pair by the equality of pure tensors. So $\operatorname{rank} U\le f$, whereas a nonzero difference has binary rank at least $rf$ by §4. If all members have only one active factor, it is the same one by multiplication. Let the common fixed space in it have $k$-codimension $a>0$. The differences factor from the quotient of dimension $a$ to that fixed space of dimension $r-a$, giving
$$
         \operatorname{rank}U\le fa(r-a)<far
                          =\operatorname{codim}_A C_A(U).
$$
This proves (10).

## 10. An ambient Sylow group and transfer

Let $P$ be a Sylow 2-subgroup of $M$ containing $Q$. Suppose $P$ is properly contained in a 2-subgroup of $G$. Normalizer growth there gives a 2-element $g$ normalizing $P$ outside $P$ and generating with $P$ a 2-group. Then $g\notin M$, so $V'=V^g$ is a distinct normal elementary subgroup of $P$. Its image $F$ on $V$ has positive rank
$$
 h=\operatorname{codim}_V(V\cap V'),
$$
since $P\cap C=V$. It is normalized by $\tau$. Since $[V,V']\le V\cap V'\le C_V(F)$, the action of $F$ is quadratic and $\operatorname{codim}_V C_V(F)\le h$.

If $\tau\in F$ then $A=[V,\tau]\le V\cap V'\le C_V(\tau)=A$. Thus $h=d$ and $F$ centralizes $A$. By (8) this gives $F\le\langle\tau\rangle$, impossible. Otherwise $F_0=C_F(\tau)$ has rank at least $h/2$ and maps injectively to an elementary subgroup $U$ of $W$. It acts as $U$ on $A$ and on $V/A$. Consequently, with $c=\operatorname{codim}_A C_A(U)$,
$$
             2c\le\operatorname{codim}_V C_V(F_0)\le h ,
$$
contrary to (10). We conclude that $P$ is a Sylow group of $G$.

If a sign of $Y$ is nonzero at $\tau$, inflate it to $M$ and restrict to $P$. By (9) the sign is nonzero on every conjugate of $t$ in $P$. Transfer to $G$ is nonzero at $t$, since the number of fixed cosets of $P$ is odd and two-cycles contribute zero. This contradicts perfectness of $G$ and proves Theorem L.

## 11. Arithmetic scope

The proof uses actual subgroups and normalizers of the input table of size $n$, and sections given by coset lists. Masks of length $n$ suffice for subgroups and tables of at most $n^2$ entries for actions from sections. Matrix entries and pairs of entries lie in the given field or in $\mathbf Z/4$. Here $q^{r^2}\le n$ and $2r,d\le n$. The largest weight in §2 is below $2^{2r}$ and all spaces used for matrix spans, tensor maps and lifted bases can be searched within lists of at most $n^6$ coordinates over alphabets of size at most $4n$, with padding. Enumeration of subspaces by row matrices avoids a power set of a space of maps. Row reduction, weight ordering, counting images and kernels, and construction of conjugating bases and transfers use bounded lists with bounded induction. Sylow and normalizer arguments and their uses in sections are those of [Part I](../../OddOrder/01-arithmetic.tex). The sole isolation implication invoked in §3 is [III.1](../../RankTwo/01-isolation.tex). No recognition theorem about the new section $Y$ enters this proof.

