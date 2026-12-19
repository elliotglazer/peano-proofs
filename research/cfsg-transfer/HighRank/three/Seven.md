# The last strict case at seven

We complete the exclusion under the hypotheses of [TwoLayers](TwoLayers.md). In particular this part of the argument assumes the elementary $\Sigma$ situation and $[Z,P]=1$ with strong 3-embedding and local containment. The other possible actions on $P$ and the construction of such a local are separate questions. Recall
$$
     W=\langle E^P\rangle,\qquad D=UR/R,\qquad
     R=C_T(E)=O_2(X),\qquad E=\langle Z^X\rangle\le U,
$$
where $X$ is minimal escaping over $T$ and $Z=\Omega_1 Z(T)$. Use the groups $\widehat U,\widehat T$ acting on the binary space $W$ as in [Excess](Excess.md), and the projections $\rho_a:\widehat U\to D$ on $E^a$ for $a\in P$ as in [CentralCosts](CentralCosts.md). Put $\rho=\rho_1$. The symbol $d$ with a space as subscript denotes fixed codimension on that space.

**Theorem.** This situation cannot occur.

## 1. The dihedral action

By [ExcessRows](ExcessRows.md) and CentralCosts the last possibility is $X/R=\operatorname{PGL}_2(7)$ with
$$
       T/R=\langle r,b\mid r^8=b^2=1,\ b r b=r^{-1}\rangle,\qquad
                         z=r^4 .
$$
In particular $|T/R|=16$. Here and below a reflection means any element outside $\langle r\rangle$.

By TwoLayers the group $D$ is nonabelian. It is normal in $T/R$, and is either the whole group or dihedral of order eight. In the latter case
$$
       I=C_D(E_2),\qquad E_1=C_E(U),\qquad
             E_2=\{v\in E:[v,U]\le E_1\}
$$
is a proper subgroup of $D$ normal in $T/R$. Indeed $E_1<E$ by faithfulness, and $E_2>E_1$ by the fixed-vector argument. But a reflection in $D$ generates $D$ under conjugation by $r$. Thus $I$ is cyclic, impossible by TwoLayers. Hence
$$
                            D=T/R,\qquad \pi(R)=\Sigma .              \tag{1}
$$

We have $d_E(z)\ge2$ by strict displacement. Moreover
$$
                       d_E(r^2)\ge 4,                                \tag{2}
$$
since $(r-1)^4=z-1$ has rank at least two. A Jordan block of $r-1$ of length at least six already contributes at least four to the rank of $(r-1)^2$. If all lengths are at most five, at least two blocks of length five are required, each contributing three.

## 2. The two levels of central detection

Use any elementary subgroup $L$ of $\widehat T$ with $S=\pi(L)$ of rank $k>0$. Here $L$ need **not** lie in $\widehat R$. Put $B=L\cap\widehat U$ and
$$
  C=\Omega_1 Z(\widehat U),\qquad
  J=\{x\in\widehat U:\rho_a(x)\in\langle r^2\rangle\ 
                         \text{for all }a\in P\},\qquad C'=J^2 .
$$
The use of a prime on $C'$ means this specified subgroup, not a derived group. The subgroup $J$ is abelian of exponent at most four by joint faithfulness, contains $\widehat U'$ and has image $\langle r^2\rangle$ in every projection. The last assertion follows from the derived group of $D$. We have $C'\le C$. The groups $J,C,C'$ are invariant under $P,\widehat T$ since $P$ permutes the projected spaces and $\langle r^2\rangle$ is characteristic in $D$. Set
$$
       K=C_S(C'),\qquad u=r_2(K),\qquad m=k-u,\qquad Q=[P,K] .
$$
These letters $K,Q$ will only have their local meanings in this argument. We have
$$
                         [\widehat U,Q]\le C.                         \tag{3}
$$

Indeed $Q$ centralizes $C'$ and is normal in $P$. The condition
$$
          \rho([x,y]^2)=1\qquad(y\in\widehat U)
$$
on $x\in\widehat U$ is equivalent to $\rho(x)\in\langle r^2\rangle$. In the dihedral group the square of the commutator with a rotation and then with a reflection tests respectively the reflection coordinate and the parity of the rotation coordinate. Each tested square belongs to $C'$, so the kernel of $\widehat U\to D/\langle r^2\rangle$ is $Q$-invariant. Lifts of $K$ in $T_1$ act trivially on this quotient by (1), as their action is by inner automorphisms of $D$. Thus $Q=[Q,K]$ acts trivially there. By normality in $P$ the same holds in every projection. Therefore $[\widehat U,Q]\le J$. Applying commutators with $Q$ again puts $[\widehat U,Q]=[\widehat U,Q,Q]$ inside $[J,Q]$, whose elements have square one since $Q$ fixes $J^2$. In every projection these are central, proving (3).

Write
$$
                    W_Q=\langle E^a:a\in Q\rangle .
$$
The action of $\widehat U$ on $E^a$ for $a\in Q$, in the transported coordinates, agrees modulo $\langle z\rangle$ with that on $E$ by (3). Put
$$
 t=r_2(B|_{W_Q}),\quad h=r_2(C_B(W_Q)),\quad
 e=r_2(\rho(B)\langle z\rangle/\langle z\rangle).
$$
Thus $r_2(B)=t+h$, and $e=0$ or 1 since the elementary subgroups of $D$ lie in $\langle z,b_0\rangle$ for some reflection $b_0$.

## 3. Lower bounds in the two spaces

The separation proof of CentralCosts, §§2–3 works here with arbitrary $L\le\widehat T$. Its lifts still have the required permutations of the $E^a$ since $\widehat U$ normalizes each and $T_1$ normalizes $E,P$. Its faithfulness hypothesis on the center holds for $S$ by (1). In particular, if $d_W(L)\le r_2(L)$, then $d_E(z)\le3$ by the bound (3) of CentralCosts, valid for any such $L$ by the same kernel drops.

We give the details needed for two simultaneous estimates. Define the functionals
$$
        \beta_a:C\to\mathbf F_2,\qquad
                      \rho_a(c)=z^{\beta_a(c)}
$$
and write $\beta'_a$ for their restrictions to $C'$. Choose $m$ sign vectors $a_i$ in $P$ whose $S$-signs form a basis of the dual of $S/K$, and with $\beta'_{a_i}\ne\beta'_1$. This is exactly the series argument of CentralCosts, §2 on the $P$-orbit in $(C')^*$. Each recorded sign here vanishes on $K$. Otherwise an element of $K$ would invert the selected $a_i$ and identify the opposite functionals on $C'$, giving $\beta'_{a_i}=\beta'_1$ by odd order. We may add $u$ sign vectors in $Q$ whose signs restrict to a basis of the dual of $K$, with $\beta_{a_i}\ne\beta_1$. To verify this claim take the series argument on $Q$ with its $S$-action, observing that $K$ acts faithfully on $\{\beta_a:a\in Q\}$. In fact $P=Q C_P(K)$ by coprime action, so pointwise fixation of this set by any $s\in K$ implies fixation of the full orbit, and then $s=1$. In the series argument a sign on a lift moving $\beta_1$ is what is recorded, and the restrictions of all recorded signs therefore span the dual of $K$.

All $k$ signs together are independent. Take the dual basis $s_i$ in $S$ and lifts in $L$. Suppose a sum of vectors $v_i\in E^{a_i}$ is fixed by $L$. By CentralCosts, §3 each $v_i$ must be fixed by $z$ in its own copy. For the last $u$ vectors use complements to $C_{E^{a_i}}(z)$, so these vectors vanish. For each of the first $m$ indices use separation once more, now with $\beta'_a$ on just these indices. This selects a member of $C'$ acting as $z$ on $E^{a_i}$ and trivially on $E^{a_i^{-1}}$ and the other first $m$ spaces. Lift it to a square root in $J$. The square root acts as a generator of $\langle r^2\rangle$ on $E^{a_i}$ and as a central element on all those other spaces. The other terms and the term transported to $E^{a_i^{-1}}$ are already fixed by the central involution, since the transports preserve that involution. Applying this square root minus identity to the difference under the lift of $s_i$ therefore shows that $v_i$ is fixed by $r^2$. Using complements to these fixed spaces for the first $m$ indices proves
$$
                    d_W(L)\ge 4m+u\,d_E(z) .                        \tag{4}
$$

The same argument at just the central level for the last $u$ indices allows **any additional vector from $C_E(z)$** in the putative fixed sum, since each difference of that vector under a lift in $L$ still belongs to $C_E(z)$. Thus
$$
                    d_{W_Q}(L)\ge u\,d_E(z)+d_{C_E(z)}(L).           \tag{5}
$$
Here $E$ is $L$-stable, and $W_Q$ is $L$-stable since $Q$ is $S$-stable. If $e=1$ the last summand in (5) is at least $3-d_E(z)$ by strict displacement on the four generated by $z$ and a reflection in $\rho(B)$.

The kernel drops on $E^a$ inside $W_Q$ give a further bound. With a noncentral first drop take its image in $D$ of rank one or two. It costs at least two or three in fixed codimension respectively by strictness. All later drops have central image of rank one by (3), hence cost at least two each. If $e=0$ all drops are central. In either case
$$
                      d_{W_Q}(L)\ge d_{W_Q}(B)\ge2t-e .             \tag{6}
$$
On the kernel $C_B(W_Q)$, the usual kernel drops on all $E^a$ cost at least three dimensions per two ranks, since elementary rank is at most two and displacement is strict. As this kernel fixes $W_Q$,
$$
                          d_W(L)\ge d_{W_Q}(L)+3h/2 .               \tag{7}
$$

## 4. Equality for every offender

Assume $d_W(L)\le r_2(L)$. Since $h+t\le2k$ by the kernel-drop bound of CentralCosts, (4) leaves $d_E(z)=2$ or 3. If it is three then $m=0$ and (5),(7) force $h=0$, $t=2k$ and $d_W(L)=3k$. By (6) we must have $k=e=1$. In particular there is a rank-two drop costing at most three on some $E^a$, since two successive rank-one drops with the second central would cost at least five. A four-group in $D$ has all involution displacements at least three in this case. Indeed the inner involutions are conjugate to $z$ in $\operatorname{PSL}_2(7)$, and an outside involution inverts the translations of order seven, costing at least three by [OddLinear, §5](../../B6/OddLinear.md). Thus the three fixed spaces coincide with $C_E(z)$, as do the fixed spaces for the four conjugated by $r$. A reflection and its conjugate by $r$ would commute on $E$, impossible.

Hence $d_E(z)=2$. Combining (5)–(7) with the offender bound gives
$$
 \begin{aligned}
       k+t+h&\ge \max(2t-e,\ 2u+e)+3h/2,\\
            h/2&\le m-|t-u-e|,\\
           t+h&\le k+m+e .
 \end{aligned}                                                       \tag{8}
$$
Together with (4) this implies $m\le e$. If $m=e=1$, all estimates at the ends are equalities, so $t=u+1,\ h=2,\ d_{W_Q}(L)=2u+1$ and $d_{C_E(z)}(L)=1$. The image of $L$ on $E$ centralizes a reflection $b_0\in\rho(B)$, so it lies in $\langle z,b_0\rangle$. The difference space $[C_E(z),L]$ is a line invariant under $r^2$, since $b_0$ commutes with $r^2$ modulo $z$. Therefore $r^2$ fixes this line. Now the proof of (4) permits adjoining a vector of $C_E(z)$ modulo its $L$-fixed space to the chosen complements. In the first separation this was already allowed in (5). In the second the extra difference is fixed by every member of $J$ since each has image in $\langle r^2\rangle$. Thus (4) improves by one, impossible.

We have proved
$$
         m=0,\qquad u=k,\qquad t=k+e,\qquad h=0,\qquad
                          d_W(L)=2k+e=r_2(L).                        \tag{9}
$$
In particular the preceding analysis applies to **every** nonzero elementary $L\le\widehat T$ of nonpositive excess. Such a group has $k>0$ by [Excess, §1](Excess.md). We have proved nonnegative excess for all elementary subgroups with the conditions (9) whenever a nonzero one has equality.

## 5. A plane fixed by all of $P$

Retain equality and put
$$
        M_0=[E,z],\quad M_a=M_0^a,\quad
        F=C_W(L),\qquad B_c=\{x\in B:\rho(x)\in\langle z\rangle\}.
$$
Each $M_a$ is a plane on which $U$ acts via a group of order at most two. Hence it is contained in
$$
            V=\{w\in W:[w,U]\le A\},\qquad A=\Omega_1 Z(U).
$$
In speaking of the quotient modulo $A$ of a space in $W$ we mean its image in $WA/A$. This convention avoids any assumption $A\le W$. The group $P$ fixes $A$ by hypothesis.

We record four consequences.

**(i) The kernel on $W_Q$ has disappeared, and $B_c$ has rank $k$.** This is (9) and the definition of $e$. Its projections at the $E^a$ with $a\in Q$ are central by (3), and so
$$
                    d_W(B_c)\ge d_{W_Q}(B_c)\ge 2k .                \tag{10}
$$

**(ii) The sum $M_*=\sum_{a\in P}M_a$ is fixed by $Q$.** Write $F_a$ for the fixed space of the central involution on $E^a$, and $F_*=\sum_{a\in P}F_a$. The central separation in (5) allows the additional vector to lie in **all** of $F_*$ when the bound is taken on $W$. Indeed $F_*$ is $L$-invariant and fixed pointwise by $C$. Thus
$$
                          d_{F_*}(L)\le e .
$$
When $e=0$ this already gives fixation of $M_*$ by $L$. When $e=1$ we have $d_{F_*}(B)=d_{F_*}(L)=1$, by the reflection on $E$. Thus these two groups have identical fixed spaces on $F_*$. In fact
$$
                     [F_*,L]=[F_*,B]=[F_1,b_0]
$$
is a line, where $b_0$ is a reflection from $\rho(B)$. To check this, $F_1$ already supplies a vector spanning the quotient by the common fixed space, and $L$ acts on $E$ through $\langle z,b_0\rangle$. Every member of $B$ moves members of $M_a$ only into $M_a\cap A$, since the action of $U$ on this plane has order at most two. If $B$ fixes $M_*$ then so does $L$ by the common fixed space. Otherwise the displayed line lies in $A$. In either case $[M_*,L]\le A$. The action on $M_* A/A$ is through $P\rtimes\Sigma$ since $U$ acts trivially there. Consequently $Q=[P,S]$ acts trivially on it since $S=K$ by (9). As $Q$ fixes $A$, odd order gives pointwise fixation of $M_*$, proving (ii).

**(iii) We have $[W,B_c]\le M_0$.** By equality in (5),(9), the sum of $F$, $F_1$ and the $k$ selected spaces $E^{a_i}$ with $a_i\in Q$ is all of $W$. In fact the complements in the proof of (5) already account for $2k+e$ dimensions modulo $F$. The group $B_c$ fixes $F$ and $F_1$ and acts on each selected space through $\langle z\rangle$. By (ii) each selected $M_{a_i}$ equals $M_0$, proving (iii).

**(iv) The plane $M_0$ is fixed pointwise by $P$.** First the projection of $B_c$ on any $E^a$ lies in the center. Otherwise some reflection there has displacement space contained in $M_0$ by (iii), hence equal to $M_0$ by strict displacement. As $U$ preserves $M_0$, that reflection and its conjugate by a rotation of order eight have identical displacement spaces. They would commute, since the displacement of each involution is fixed by the involution, contradicting faithfulness on $E^a$. Thus all projections are central. Whenever the projection at $a$ is nontrivial we have $M_a=M_0$ by dimension and (iii).

Take $p\in C_P(S)$. We have $d_{W_Q^p}(L)\ge2k$ by central separation, since the indices $a_i p$ of the last $k$ spaces in §3 have the same independence property. Explicitly $s_i$ sends the index $a_i p$ to $a_i^{-1}p$ and fixes the other indices. The functionals on $C$ are the transports by the same $p$ of the previous ones, so separation still holds. The space $W_Q^p$ is $L$-invariant. If $B_c$ were trivial on it then (10) would imply $d_W(L)\ge 2k+2k$, impossible by (9). Thus some $a\in Q$ has $M_{ap}=M_0$, and $M_0^p=M_0$ by (ii). Since $P=Q C_P(S)$, $P$ preserves $M_0$. It fixes the nonzero subspace $M_0\cap A$ pointwise and has odd order, so fixes the entire plane. This proves (iv).

We need one further detail when $e=1$. In this case
$$
      d_W(B_c)=2k,\qquad [C_W(B_c),L]\le M_0 .                      \tag{11}
$$
Indeed $F_1$ is fixed by $B_c$ but is not fixed by $L$, so (9),(10) give equality and $C_W(B_c)=F+F_1$. It suffices to verify $[F_1,b_0]\le M_0$. This line and its conjugate under $r$ span $[F_1,\langle b_0,b_0^r\rangle]$, since the sum of displacement spaces for generators contains the displacement space for any word by the addition rule for successive differences. The subgroup contains $r^2$. Moreover $r^2$ centralizes the plane $M_0$ since $D$ has 2-group image on this plane. Therefore $(r^2-1)E\le F_1$ by $(r^2-1)^2=z-1$ and $(r^2-1)^3=0$. It follows that
$$
                   M_0\le [F_1,r^2]\le [F_1,\langle b_0,b_0^r\rangle] .
$$
The last space has dimension at most two, proving the desired inclusion. When $e=0$ the same (11) holds since $C_W(B_c)=F$ by (9),(10).

## 6. Returning to the nearest pair

Use the graph and the closest noncommuting pair of [TwoLayers, §2](TwoLayers.md), with $W=\langle E^P\rangle$ here. The proof there works without adjoining $A$ since $E\le W$ and $C_T(W)\le R\cap U$ by Excess. In detail, a commuting join would give a nontrivial normal 2-group of $\langle X,Y\rangle$, impossible since its normalizer contains $P$ and $X$, where $Y=UPT_1$. At each intermediate vertex the centralizer of $W$ in the current edge passes through the local $U$, or that of $E$ through $R$, respectively. This transports the end groups through a shortest path to give
$$
                       W_i\le T_j,\qquad W_j\le T_i .
$$
Use at each end the representatives associated to its end edge. Let $L_i$ be the image of $W_j$ on $W_i$ and $L_j$ the reverse. They are nonzero elementary groups and
$$
                       d_{W_i}(L_i)=r_2(L_j),\qquad
                       d_{W_j}(L_j)=r_2(L_i) .
$$
By (9) and strictness inside $\widehat U$, no elementary subgroup has negative excess. Thus both have excess zero, and the entire equality analysis applies at both ends. Their labels $H_i,H_j$ are distinct, since otherwise $W_j$ would lie in $T_i\cap O_{3'}(H_i)=U_i$, impossible by $k_i>0$.

Write $M_i,M_j$ for the corresponding planes $M_0$. By (iv) each is fixed by the respective $P_i,P_j$. Consequently
$$
                              M_i\cap M_j=0 .
$$
Indeed a nonzero element in the intersection would have centralizer contained in $H_i$ by local containment at the three-plane of $P_i$, and likewise in $H_j$, contradicting strong 3-embedding.

Let $N_i\le W_j$ be the full preimage of $B_{c,i}$ in $W_j$, and define $N_j\le W_i$ in the reverse direction. We have
$$
    \log_2|W_j:N_i|=k_i+e_i,\qquad
    \log_2|W_i:C_{W_i}(N_i)|=2k_i,\qquad [W_i,N_i]\le M_i
$$
by (9)–(11) and (iii), and similarly in reverse. Thus $[N_i,N_j]\le M_i\cap M_j=0$, whence
$$
                      2k_i\le k_j+e_j,\qquad
                      2k_j\le k_i+e_i .
$$
Since $k_i,k_j\ge1$ and $e_i,e_j\le1$, all four integers must be one. In particular $N_j=C_{W_i}(N_i)$. By (11) at $i$ we obtain $[N_j,W_j]\le M_i$. But this commutator lies also in $M_j$ by (iii) at $j$, so vanishes. This contradicts $d_{W_j}(B_{c,j})=2$. The theorem follows.

## 7. Scope and checks

* The strict branch for the elementary action with $[P,Z]=1$ first uses the existence of an offender in $\widehat R$ to reach the one small dihedral quotient via Excess and CentralCosts. At the end of the proof the acting elementary groups $L_i,L_j$ lie only in the images of the two edge groups $\widehat T_i,\widehat T_j$. The proof of (9) and (11) allowed exactly this.
* The first use of the order-four lifts in §3 is on complements of the central fixed spaces in the last $u$ terms. Those terms have vanished before the second separation. In the extra dimension of §4 it is the **difference** of the additional term that must be fixed by the lifted rotation subgroup. The whole additional space need not be fixed by it.
* The two rank-one possibilities in (6) cannot both receive a discount. Only the first noncentral projection can turn a rank-two drop into cost three. All later drops inside $W_Q$ are central by (3). The kernel outside $W_Q$ instead uses the separate three-for-two estimate (7).
* No assumption about the irreducible constituents of $E$ for the degree-seven row was needed. Even a nonsplit binary module with trivial layers satisfies the difference-space estimates. In particular (11) uses the central displacement plane and the dihedral relations alone.
* All sign selections, sums, upper central series and shortest paths use finite groups and finite vector spaces of bounded dimensions. The only action on a general section in §2 is obtained by the explicit commutator criterion there. The basic rank inputs are on elementary subgroups of $D$ itself.
