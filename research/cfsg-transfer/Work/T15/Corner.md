# T15.N+. The common corner of the two elementary subgroups

Use the notation of [Unequal](Unequal.md) under (37). In particular $P$ is Sylow in $M=N_G(V)$, $V,V'$ are two different normal elementary subgroups of $P$ of rank $2m$, and $t$ normalizes them. Put
$$
 d=fr^2,\quad u=fr,\quad m=d+u,\quad
 K=V\cap V',\quad P_0=VV',\quad
 A=C_V(t),\quad A'=C_{V'}(t),\quad B=A\cap A'.
$$
The central groups $C_G(V),C_G(V')$ have Sylow groups $V,V'$ respectively by Unequal §§2–3 and conjugacy. In $H=C_G(t)$ we use the projection to $X=H/O(H)$. In that projection $A,A'$ are full rectangular radicals of nested spaces of dimensions $r,r+1$ in $k^{2r+1}$, $k=\mathbf F_q$. Use this ordering by taking the first rectangle to have smaller image, or by reversing the basis and dualizing the original marking. Since the projection is injective on $P\cap H$, we have the following actual group description.

* $U=AA'$ is the group of upper block unitriangular matrices on blocks $r,1,r$.
* $B$ is its rectangular corner, of binary dimension $d$. Write $W_1=A/B$ and $W_2=A'/B$, both natural $r$-spaces, using the dual marking on the last block. Commutation is the map $W_1\times W_2\to B$, $(x,y)\mapsto x\otimes y$ over $k$.

## 1. Equality in the quadratic bound

We claim
$$
 \dim K=2d,\qquad [K,t]=C_K(t)=B,\qquad
       C_V(A')=K=C_{V'}(A).                                    \tag{39}
$$
Let $F$ be the image of $V'$ on $V$, of rank $h=\operatorname{codim}_V K$ since $P\cap C_G(V)=V$. The group $F$ acts quadratically since $[V,V']\le K$ by normality, and $P_0$ centralizes $K$. With $\tau=t C_G(V)$ one has $\tau\notin F$. Otherwise $A=[V,\tau]\le K\le C_V(\tau)=A$, forcing $K=A$ while $K\cap A=B$.

Now $F_0=C_F(\tau)$ has rank at least $h/2$ and acts faithfully on $A$ by (38) in [Unequal §3](Unequal.md). This action is quadratic, and the same action occurs on $V/A$. Put $c=\operatorname{codim}_A C_A(F_0)$. Since $K$ is fixed,
$$
                   2c\le\operatorname{codim}_V C_V(F_0)\le h .
$$
The following precise variant of [Normalizer §9](Normalizer.md) holds for this $r$ by $r+1$ rectangle. Every nontrivial elementary quadratic group in the two-sided action with common field changes has rank at most its fixed codimension. Equality is possible only in the larger single factor, acting by the whole group of differences into a fixed hyperplane from its one-dimensional quotient. In that case rank and codimension both equal $u$.

Indeed without field changes use the same odd lift and pure tensor calculation as there. If both factors are active, the rank is at most $f$ and the fixed codimension at least $fr$. In one factor of dimension $l$ and other dimension $j$, fixed codimension $a>0$ on the active factor gives rank at most $fa(l-a)$ against codimension $faj$. Equality requires $l=r+1$, $a=1$ and the full additive space of these maps. With a field change the rank is at most $f\lfloor(r+1)^2/4\rfloor+1$ by the pure calculation on the kernel of the cyclic projection. This is below $m/2$, a lower bound for the codimension by the fixed-vector argument of [Crossing §5](Crossing.md). Duality cannot preserve this rectangle.

Consequently every inequality is an equality, $h=2u$ and $\dim K=2d$. The fixed group of $t$ on $K$ is $B$, so its difference maps onto $B$. The image of $A'$ in $F_0$ has rank $u$, since its kernel is $B$, and thus equals $F_0$. This gives $C_V(A')=K$, and the identical dimension argument with $V,V'$ exchanged gives the last equality in (39).

We will also use this argument in the following form. Suppose $D$ is a 2-group containing a normal elementary $V_1$ of rank $2m$ with $C_D(V_1)=V_1$. Suppose $D/V_1$ is elementary of rank $2u$, $D$ centralizes a space $K_1\le V_1$ of rank $2d$ and $[V_1,D]\le K_1$. Let an involution $b$ normalize all three groups and have the action and normalizer data of (38) on $V_1$ with $A_1=C_{V_1}(b)$ of rank $m$. Then $b$ does not act through $D/V_1$. Otherwise $A_1=[V_1,b]\le K_1\le A_1$, impossible by rank. The preceding inequality with $F=D/V_1$ shows $C_{V_1}(C_F(b))=K_1$ and $C_{K_1}(b)$ has rank $d$, given by the common fixed rectangle of the hyperplane action. Here $C_{V_1}(C_F(b))$ uses the induced action. This argument does not presume that $D$ has a second distinguished elementary group normalized by $b$.

## 2. The Sylow group over the corner

On $P_0/K=X_1\oplus X_2$, $X_1=V/K$, $X_2=V'/K$, the difference of $t$ has image equal to kernel on each summand. Indeed on $X_1$ the image is $W_1$ by the image $A$ on $V$ and (39), hence has half the dimension. Similarly on $X_2$. In particular $C_{P_0}(t)=U$ by counting in the quotient and kernel. Every involution of $tP_0$ is conjugate to $t$ by $P_0$. First correct the difference modulo $K$ by $P_0$ and then use (39) in $K$.

Put
$$
             C_0=C_G(K),\qquad M_0=N_G(K),\qquad
             Y_0=M_0/C_0,\qquad \tau_0=t C_0 .
$$
We have
$$
                    P_0\in\operatorname{Syl}_2(C_0).           \tag{40}
$$
First $U$ is Sylow in $C_H(K)$. The centralizer of the projected $B$ in $\operatorname{Aut}(S)$ lies in the flag stabilizer, has no field change by scalar multiples and has no duality by the two families of rank-one spaces. In detail the common image and common kernel give the flag, and a duality exchanges the families of matrices with fixed image line or fixed row line on the corner. Linear centralization forces equal scalar first and last blocks, by testing matrix units. The middle block may have a different scalar. Hence its normal unipotent group is the displayed $U$ and its remaining order is odd. In $X$ one has also the central involution $\bar t$. The preimage of the unipotent group inside $X$ is exactly $\langle\bar t\rangle\times\bar U$. No element of $C_H(K)$ can project to $\bar t\bar v$ for $v\in U$, since removing $v$ would give $to$ with $o\in O(H)$ acting trivially on $K$. This would make an odd-order element normalizing $K$ act by the nonidentity involution induced by $t$. Thus $U$ is Sylow as asserted.

Take a Sylow 2-group of $C_0\langle t\rangle$ containing $P_0\langle t\rangle$ and intersect with $C_0$, obtaining a $t$-invariant Sylow group $D$ of $C_0$ containing $P_0$. If larger, $N_D(P_0)/P_0$ is nontrivial and has a nonidentity $t$-fixed element. Its representative conjugates $t$ into $tP_0$. Correct by $P_0$ as above to centralize $t$, contradicting the Sylow assertion in $C_H(K)$. This proves (40).

In particular $M_0=C_0 N_{M_0}(P_0)$ by Sylow conjugacy. The group $C_{Y_0}(\tau_0)$ is the image of $H\cap M_0$. For if $g\in M_0$ centralizes $\tau_0$ modulo $C_0$, then $t^g$ lies in $tC_0$. Conjugate by $C_0$ into $tP_0$ by Sylow conjugacy in $C_0\langle t\rangle$, then by $P_0$ to $t$. Thus on restriction to $B=C_K(t)$ there is an exact sequence
$$
       1\longrightarrow\langle\tau_0\rangle\longrightarrow
          C_{Y_0}(\tau_0)\longrightarrow W_0\longrightarrow1 , \tag{41}
$$
where $W_0$ is two-sided semilinear with common field change and possible transpose on the $r$ by $r$ square. To check the kernel, the preceding flag calculation bounds its 2-part in the action by two after allowing for $U$, which centralizes $K$. Every element of the kernel acts trivially on both $B$ and $K/B$ by the identification via $t-1$, so the kernel in the action is a 2-group. It contains $\tau_0$.

## 3. Simultaneous lifts of the two special groups

In (41) the two special images occur, and their product lifts isomorphically just as in (34). We need somewhat more, namely the simultaneous actions of the two $\operatorname{SL}_r(k)$ groups on $X_1,X_2,K$ through elements normalizing $V,V',t$.

Take a member of $H$ projecting in $S$ to a block diagonal with special first and last blocks and middle entry one. First adjust by the odd kernel to normalize $E=\langle t\rangle A$. This is Sylow conjugacy in the preimage of its projection, with the conjugator chosen in the odd kernel. Next adjust by $I=O(C_G(E))\le O(H)$ to normalize $Q=V\langle t\rangle$, using [Rectangle §5](Rectangle.md). So it normalizes $V$ by its unique elementary order in $Q$. The group $A'$ lies in $N_H(E)\cap N_H(V)$ since it normalizes $V$, centralizes $t$ and preserves $C_V(t)=A$. Inside this intersection the transporter already chosen takes $A'$ to a lift of the same projected group. Correct by the odd projection kernel there to preserve $A'$ as well. This now normalizes $K=C_V(A')$.

Finally we may adjust to preserve $P_0$, too. If $P_0$ and $P_0^h$ are the two $t$-stable Sylow groups of $C_0$ so obtained, adjoin $t$ and use Sylow conjugacy in $C_0\langle t\rangle$ by $C_0$. The conjugator then takes $t$ into $tP_0$ and can be corrected by $P_0$ to centralize $t$. In this step an element of $C_H(K)$ acts on the projected flag through $\bar U$, the possible odd diagonal ratio of the middle to the outside blocks, and possibly $\bar t$. It preserves the two projected rectangles separately. As $C_{P_0}(t)=U$ projects injectively, the resulting transporter normalizes both actual rectangles. It therefore preserves $V,V'$ individually, since $C_{P_0}(A)=V$ and $C_{P_0}(A')=V'$ by (39).

For clarity the lifts can finally be chosen with **trivial diagonal ratio**. Before it both Sylow groups have fixed group $U$ at $t$ since the previous transporter already normalized $A,A'$. Any conjugator taking the second Sylow group back to the first and centralizing $t$ therefore normalizes $U$ and its two actual rectangles, as just seen. The preceding transporter already preserved $V$ and the corrected one does also, so the adjustment itself preserves $V$. It centralizes $K$ and normalizes $A'$ and $U$. A residual diagonal ratio is possible at this point. To remove it uniformly, take the subgroup of $N_H(V)\cap N_H(V')$ whose projections in $X$ belong to the product of $\langle\bar t\rangle$, the unipotent flag radical, and the diagonal blocks given by outside specials with an additional scalar on the middle block, taken projectively. The construction above gives every outside special pair up to this additional scalar and central involution. The commutator subgroup then projects onto **every** outside special pair with no scalar discrepancy or central involution, modulo the unipotent radical. Indeed the middle scalar ratios form a cyclic group, so their preimage under the action on $S$ is abelian with kernel $\langle\bar t\rangle$. It centralizes the pure special pairs by normality of $S$ and faithfulness on $S$ of its own inner action. The outside special pairs form a perfect group. Equivalently take the commutators of the individual lifts of outside pairs, whose scalar discrepancies cancel, and multiply using elementary generation. The unipotent discrepancies are removed using $U$. This explanation uses only projections that occur in $X$, without requiring every middle scalar to be available.

We obtain lifts of each pure special pair in the indicated simultaneous normalizer. The kernel of projection to the pure block group is odd and acts trivially on $K,X_1,X_2$, by its action on the fixed spaces $B,W_1,W_2$ and the identical quotients via $t-1$. Thus on these spaces there are genuine actions of the direct product of the two specials, inducing the indicated tensor, first natural and second natural actions on the fixed spaces. In the action on $K$ any kernel on $B$ is central in the special product and of odd order, hence acts trivially as well. The special image in (41) lifts isomorphically and normally, as the derived group of its preimage. In particular (41) has all the representation data of (34).

## 4. The size of the group on the corner

Write $J=Y/O(Y)$ for the original group acting on $V$ as in [Unequal §3](Unequal.md), and $J_0=Y_0/O(Y_0)$. We claim
$$
                       O_2(J_0)=1.                             \tag{42}
$$
In $Y$ the subgroup $F$ from §1 has $[F,\tau]=F_0$ of rank $u$, and $F_0$ lies in the product of the larger lifted special group of (38) with $\langle\tau\rangle$. In detail its action on $A$ belongs to the larger special group by the equality case. In (38) a lift could differ by $\tau$, but its projection to that special group is still faithful. Thus $O_2(J)=1$, since otherwise $\tau$ is central modulo the odd core by Unequal §3 and the nontrivial 2-group $[F,\tau]$ would lie in that odd core.

In the layer description of Unequal §3, the orbit of degree $r+1$ must be of field or pair type. Otherwise $s=\tau O(Y)$ acts trivially on that simple position. Conjugation in $J$ preserves the position because its order singles it out, and every commutator with $s$ then induces the trivial automorphism there. But the image of $F_0$ there acts nontrivially by the faithful hyperplane action in the larger special group, unaffected by the possible extra $\tau$. This contradiction proves the assertion. The order formula for the simple positions now gives
$$
              |P|\ \ge\ 2 q^{2r(r+1)+r(r+1)+r(r-1)/2},
$$
including $V$, the enlarged and the other orbit, and the nonidentity outer action of $s$.

On the other hand $P$ normalizes $K$. If $O_2(J_0)\ne1$, (41) and [Tensor §1](Tensor.md) give $J_0=C_{J_0}(\tau_0O(Y_0))$. By odd lifting, (40) and (41) this implies
$$
             |M_0|_2\le 4f q^{2r^2+4r+r(r-1)} .
$$
Here the unipotent parts of the two outside specials have combined order $q^{r(r-1)}$, with only the field, exchange and central involution contributing beyond them at two. Since $q^{r(r-1)/2}>2f$ these inequalities are incompatible. This proves (42).

Consequently the **layer case** of [Tensor §§1–5](Tensor.md), using the comparison of [Sections §6](Sections.md) for the proper section $Y_0$ of $M_0<G$, gives a homomorphism of $Y_0$ to an abelian 2-group nonzero at $\tau_0$. Indeed the layer case of that argument does not use $\bar t\notin X'$. It constructs the homomorphism before using transfer. To use it here we still have to verify an ambient Sylow group and sufficient fusion control.

