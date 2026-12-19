# Reversing a shear at an arbitrary controlled vector

Assume the strong elementary quotient setting after [MovingExclusion](MovingExclusion.md), so
$$
  C_A(P)=0,\qquad r_3(C_P(A))\le1,\qquad \dim A\ge4,\qquad
  V=\Omega_1 Z(Q),\quad A=C_V(U),\quad Z=C_A(T).
$$
In this note a controlled vector means a nonzero member of $V$ centralized by a plane of $H$ at three. Its entire centralizer lies in $H$ by local containment. We call a binary plane controlled if all three of its nonzero members are controlled. It is enough that a common plane at three fixes it pointwise.

Put $N=C_P(A)$, $I=C_\Sigma(P/N)$ and $A_*=C_A(I)$. Thus $A_*$ is $P,T$-invariant with the same kernel $N$ on $P$ by the coprime splitting argument of [LocalPlane, §3](LocalPlane.md).

**Theorem.** No operator of $\Sigma$ is an active transvection on $A_*$, meaning a transvection acting nontrivially by conjugation on the image of $P$ there. Consequently for every nontrivial subgroup $S\le\Sigma/I$,
$$
              d_{A_*}(S)>r_2(S)                                    \tag{1}
$$
At rank three the proof also excludes any $P,T$-invariant plane $L\le A$ on which $P$ is transitive off the origin whenever the normal triple in §5 acts nontrivially on $L$.

## 1. A displacement in the original center

If $x\in H$ is an involution with $d_V(x)=1$ and $x$ moves a member of $A$, then the nonzero member of $[V,x]$ belongs to $A$ and is controlled.

Indeed the argument of [ControlledCenter, §1](ControlledCenter.md), using [TransferLine, §1](TransferLine.md), gives the same action on $A$ for $x$ as for a member of $Y=UPT_1$. To recall the point, a transvection on $V$ and its $K$-conjugates generate a 2-group since their pairwise products cannot have order three and the directed cycle argument there gives triangularity. Their differences lie in the normal 2-subgroup of the image of $K$, hence in the image of $U$, which fixes $A$ pointwise. Some $K$-conjugate belongs to $Y$ since $H=KY$. The indicated action thus preserves $A$ and normalizes the image of $P$ there. The transvection cannot commute with that image since its displacement line would be fixed by $P$. So its displacement has orbit three under $P$ by [KernelLine, §3](KernelLine.md). Its stabilizer meets an elementary triple in a plane. This proves the claim.

## 2. Two directions of a shear

Suppose $L\le A$ is $P,T$-invariant and $P$ is transitive on $L^\#$, allowing either rank of $\Sigma$. Its three nonzero vectors are controlled by a common subgroup $P_0=C_P(L)$ of index three in $P$. The action of $T$ is nontrivial since $[P,\Sigma]=P$, and is by a single sign $\alpha$, with unique nonzero fixed vector $z\in L\cap Z$. This sign is a top sign on $P/\Phi(P)$ from the nontrivial cyclic image of $P$ on $L$. In particular $\alpha$ defines a sign on $H$, so conjugation in $H$ preserves its value.

Take **any** controlled $c\in A$. By [Lifts, §1](Lifts.md) choose
$$
           y=c^g\in T,\qquad \alpha(y)=-1,\qquad
                    C_T(y)\in\operatorname{Syl}_2(C_H(y)).
$$
The last condition comes by conjugating a Sylow subgroup of $C_H(y)$ containing $y$ into $T$ inside $H$. We have $g\notin H$ because $c\in Q$ and $y\notin Q$. Now $z\in C_G(y)\le H^g$ and $C_G(z)\le H$.

We claim there is no controlled plane at the transported label in $V^g$ fixed pointwise by $z$. Suppose $D$ were such a plane. Then $D\le H$ by commutation with $z$, and $D$ commutes with $y$ since $V^g$ is abelian. Conjugate $D$ into $C_T(y)$ by $C_H(y)\le H^g$. Every nonzero member is still controlled at the transported label. At least one has positive sign at $\alpha$ and thus centralizes $L$. This puts $L$ inside $H^g$. Consequently
$$
                   \langle z\rangle=[L,y]\le V^g ,
              \qquad V^g\le C_G(z)\cap C_G(y)\le C_H(y).
$$
By normality in $H^g$, $V^g$ is normal in $C_H(y)$ and hence contained in $C_T(y)$. An element $v\in L$ moving $y$ now acts on $V^g$ as a transvection, since $[v,T]\le\langle z\rangle$. It moves $y\in A^g$. Thus §1 at that label makes $z$ controlled there, impossible since it is controlled also at $H$ and $H^g\ne H$. This proves the claim.

Another consequence will be used repeatedly. If
$$
                               y\in[V^g,z],
$$
then $y$ and $z$ are conjugate in $G$. Indeed the commutator map on the abelian $V^g$ is linear, so some $w\in V^g$ has $z^w=zy$ and fixes $y$. The opposite shear comes from $v\in L$ with $y^v=yz$, $z^v=z$. They induce the full symmetric group on the three nonzero members of $\langle y,z\rangle$. In that event $c$ and $z$ are conjugate in $H$ as well. For clarity, the Sylow threes of $C_H(c)$ are nontrivial and Sylow in $C_G(c)$ by control, and likewise at $z$. Adjust a conjugator by centralizer conjugation to match these Sylow groups. The adjusted element lies in $H$ by strong embedding.

## 3. When the source vector is $z$

Take $c=z$. Since $z\in C_G(y)$, adjust $g$ on the left by $C_H(z)$ so that $z\in T^g$. This is possible since $T$ is Sylow at two in $C_H(z)$, and $C_G(y)=C_{H^g}(y)$. The element $z$ has negative sign at the transported $\alpha$ since otherwise $L^g$ would be the forbidden controlled plane of §2. Thus $z,y$ induce nontrivial actions on the opposite planes, yielding the two shears from those planes. In particular
$$
                           \pi^g(z)=\pi(y) .                         \tag{2}
$$
To check this take an element $b$ from the two shears interchanging $z,y$. We have $b g^{-1}\in C_G(z)\le H$, so the transport of $z$ back by $g^{-1}$ has the same projection as its transport back by $b^{-1}$ since the target is abelian.

Consequently, whenever an involution in the class of $z$ occurs in $T$ with projection $t\in\Sigma$ negative at $\alpha$, there is **no controlled plane in $C_A(t)$**. Indeed the Sylow adjustment for the representative $y$ keeps its projection $t$, and such a plane transported by $g$ would contradict §2 by (2).

Let $B$ be any $\Sigma$-invariant elementary triple in $P$. For $B_0=B\cap P_0$ we have $C_A(B_0)=L$. Indeed $B_0$ has rank at least two and is invariant under $\Sigma$, so a fixed space of dimension at least three would give a controlled plane in $C_A(t)$ for $t$ as in (2), by the fixed-space bound for an involutory operator. Hence
$$
 C_A(B)=
   \begin{cases}0& B\not\le P_0,\\ L& B\le P_0 .\end{cases}          \tag{3}
$$

## 4. An active transvection and the case of two signs

Suppose $t\in\Sigma$ induces an active transvection on $A_*$. By the three-vector calculation of [KernelLine, §3](KernelLine.md) its displacement and the $P$-translates give exactly the three nonzero members of a plane $L$ as in §2, normalized also by $T$ since $\Sigma$ is abelian. Moreover
$$
       A_*=L\oplus L',\qquad L'=C_{A_*}([P,t]),\qquad [L',t]=0 .
                                                                    \tag{4}
$$
Indeed the action on $A_*/L$ of $t$ is trivial, so $[P,t]$ acts trivially there. On $L$ it induces the cyclic group of order three, since $t$ is a transposition. The subgroup $[P,t]$ is normal in $P$ and stable under $\Sigma$, and coprime splitting gives (4) since $[A_*,t]\le L$. Here $L'\ne0$ as $P$ on $A_*$ has kernel of rank at most one. Also $[P,t]\ne P$ as $C_A(P)=0$.

If $\Sigma$ has rank two, its action on the top of $P$ has exactly two distinct signs, both nontrivial by [Lifts](Lifts.md), [ThreeSigns](ThreeSigns.md). One is $\alpha$. The other must be positive on $t$, since otherwise $[P,t]$ would project onto the entire top and equal $P$. Thus $t$ occurs as projection of an involution in the class of $z$ by Lifts, §1. But $C_A(t)$ contains $L'$. This contains a controlled plane by taking any elementary triple of $P$ and its binary weight pairs on $L'$. A nontrivial pair gives a subspace of dimension at least two fixed by the plane killing that weight. If the triple acts trivially, use $\dim L'\ge2$, which follows from $C_A(P)=0$ and $P$-invariance. This contradicts §3.

## 5. The normal triple in rank three

Suppose now $s=3$. By [Elementary, §1](Elementary.md) there is a $\Sigma$-invariant normal elementary triple $B$ in $P$, the order-three layer of an invariant self-centralizing abelian normal subgroup. In particular $\Sigma$ acts faithfully on $B$. We use
$$
                  F=N_H(U)/U=D_0\rtimes(P\rtimes\Sigma),\qquad
                         D_0=N_K(U)/U ,
$$
with subgroups identified by the chosen lifts modulo $U$. Here $D_0$ is odd and prime to three. The action on $A$ is defined on all of $F$. Write a bar for projection to $P\rtimes\Sigma=H/K$.

We claim that for every $c\in A\setminus C_A(B)$,
$$
                          B\not\le\overline{C_F(c)}.                 \tag{5}
$$
If $B\not\le P_0$, this follows from $C_A(B)=0$ in (3). Indeed if the projection covered $B$, the preimage of $B$ in $C_F(c)$ would contain a Sylow three mapping isomorphically onto $B$. Conjugating by a member of $D_0$ makes this subgroup $B$ by Sylow conjugacy inside $D_0B$ and the factorization by $D_0,B$. This gives a $D_0$-translate of $c$ fixed by $B$.

For $B\le P_0$ we use (4). The operator $t$ acts trivially by conjugation on the image of $B$ acting on $A_*$. In fact $B$ fixes $L$ and $t$ fixes $L'$. Thus the subgroup $\langle I,t\rangle$ of $\Sigma$ acts trivially on $B/(B\cap N)$. Since it acts faithfully on $B$ itself and $\dim_{\mathbf F_3}(B\cap N)\le1$, its rank is at most one by simultaneous signs. As $t\notin I$, we have $I=1$ and $A_*=A$.

In this case $D_0$ fixes $L$ pointwise. Indeed the transvection of $t$ on $A$ and any $D_0$-conjugate have product in the image of $D_0$. This is impossible for distinct transvections by the product test of [MovingPair, §1](MovingPair.md), since that image has order prime to six. Thus $D_0$ fixes the displacement line, and by normality fixes its $P$-translates. Since $C_A(B)=L$ by (3), the same conjugacy argument proves (5) in this case also.

## 6. A controlled vector on any weight pair

Take a nonzero weight of $B$ on $A$, and any nonzero binary vector $c$ on the corresponding opposite pair, grouping all copies. Its stabilizer $J=C_B(c)$ is a plane. The pair space has dimension at least two and is fixed by $J$, so $c$ is controlled. By (5)
$$
                           \overline{C_F(c)}\cap B=J.                \tag{6}
$$
This is normal in $\overline{C_F(c)}$ since $B\triangleleft P\rtimes\Sigma$. We claim every involution in $C_H(c)$ is conjugate there to one acting on $A$ and preserving $C_A(J)$.

First $U$ is Sylow at two in $K\cap C_H(c)$, since $c\in A$. Thus the involution normalizes some Sylow of this normal subgroup by oddness of their number. Adjust it by conjugation there so it normalizes $U$. Its image in $C_F(c)$ normalizes the preimage of $J$ inside $C_F(c)$ by (6). This preimage is odd with Sylow three $J$ itself. Again the image of the involution normalizes a Sylow three by oddness. Conjugate inside the preimage to make this Sylow $J$, lifting the conjugator to $N_H(U)\cap C_H(c)$ since $U$ fixes $A$. This proves the claim. Only normalization modulo $U$ is needed for the action on $A$.

Now take $y=c^g$ and $z\in C_G(y)$ from §2. By the claim, adjust $g$ on the left by $C_H(c)$ so that $z$ acts on $A^g$ preserving $C_A(J)^g$. This latter binary space has dimension at least two and every nonzero member is controlled at $H^g$. Its fixed space for $z$ contains $y$ and can have dimension only one by §2. Hence it is a two-space on which $z$ acts by a transvection with displacement $y$. In particular $y\in[V^g,z]$, so §2 shows $c$ and $z$ conjugate in $H$.

Finally for any $w\in A^\#$,
$$
                  \overline{C_H(w)}=\overline{C_F(w)}
$$
by the Frattini argument on $K\cap C_H(w)$ with Sylow subgroup $U$. For $w=z$ the intersection of this projection with $P$ contains $P_0$ and cannot be all of $P$, since that would yield a $D_0$-translate of $z$ fixed by $P$ as in §5, contrary to $C_A(P)=0$. The intersection is therefore exactly $P_0$, normal in $P\rtimes\Sigma$. Conjugacy of $c,z$ in $H$ now gives
$$
                             J=P_0\cap B .
$$
If $B\le P_0$ this is impossible since $J$ is a plane. Otherwise every nonzero weight of $B$ on $A$ has the same plane as its kernel. This puts the whole plane inside $N=C_P(A)$, again impossible. Nonzero weights do occur by the same rank bound. This excludes the active transvection. For $B\not\le P_0$ the argument needed only §§2–3 and the first case of §5, without the transvection premise (4).

To obtain (1) use the weight-orbit proof of [LocalPlane, §2](LocalPlane.md) with $A_*$ and $P/N$. The action of $\Sigma/I$ on that image is faithful. Each nontrivial weight orbit of length $2^h$ costs at least $2^h-1$, and the sum of the $h$ is at least the rank of the acting subgroup. Equality requires independent switches of pairs of individual weights with multiplicity one, and no displacement on fixed weight spaces, so produces an active transvection, now impossible.

### Checks

* The source $c$ of §6 need not be central in $T$. Replacing its conjugator on the left by members of $C_H(c)$ uses two invariant Sylow subgroups of groups of odd Sylow count. No assertion that $C_T(c)$ is Sylow in $C_H(c)$ is needed.
* The necessity of (5) is real. A vector fixed by a subgroup of an odd normal extension can have translates with different stabilizers in the chosen complement. In the case $B\le P_0$ we used the transvection on the full $A$ to keep $C_A(B)=L$ invariant under $D_0$.
* In §2, even after the adjustment of the tested plane by $C_H(y)$, both controlled centralizers used are at $H^g$. No invariance of the tested plane or of $A^g$ under this adjustment is needed.
