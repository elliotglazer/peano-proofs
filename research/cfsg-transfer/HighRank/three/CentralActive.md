# A central involution forces a fixed centre

Use the full hypotheses of [CentralStrict](CentralStrict.md) through the definition of $Z$, with no initial displacement condition. In particular $P$ is a 3-group of elementary rank three, $T=UT_1$, and $A=\Omega_1 Z(U)$ is a binary $P\rtimes\Sigma$-module. The 3-group need not be abelian, $K$ need not be a 2-group and $U$ can have arbitrary class.

**Theorem.** If $\Omega_1 Z(H)\ne1$, then $[A,P]=1$.

Take a central involution $z$ of $H$. Local containment gives $C_G(z)=H$, and $z\in Z\le A$. Suppose $[A,P]\ne1$ and write
$$
                 N=C_P(A),\qquad \bar P=P/N,\qquad
                 I=C_\Sigma(\bar P),\qquad
                 \bar\Sigma=\Sigma/I .
$$
Thus $P$ and $\Sigma$ refer to the action from $UPT_1/U$. We do not assume $A$ normal in $H$. We first prove a restriction on the ternary weights of every invariant elementary triple. This extends the argument of [CentralPlane](CentralPlane.md) beyond elementary $P$.

## 1. A sign acting nontrivially on the image of $P$

Call $b\in H$ active here if $\pi(b)\notin I$, where $\pi:H\to\Sigma$. This is constant on $H$-conjugacy classes. Some $y\in z^G\cap T$ is active. Indeed $\bar P/\Phi(\bar P)$ is a nonzero quotient of $P/\Phi(P)$, so it has a nontrivial top sign by [Lifts, §1](Lifts.md). Apply the same section to the class of $z$ and this sign.

For commuting involutions $b,c$ of $T$, with $b$ active, it is impossible that
$$
                   C_A(c),\ C_A(bc)\ \le C_A(b).                     \tag{1}
$$
To verify this for nonabelian $P$, choose a simultaneous sign vector in $\bar P/\Phi(\bar P)$ negative for $b$. It exists by the Frattini action test. One of $c,bc$ acts positively on this vector. Lift to an element $u$ of $\bar P$ fixed by that operator, using coprime lifting. Then $u^{-1}u^b$ has nonzero image on the top, is inverted by $b$ and is fixed by the chosen operator since it commutes with $b$. Hence its cyclic subgroup is invariant under both $b$ and $c$.

On scalar extension splitting that cyclic 3-group take a nontrivial occurring weight space. Such a space exists by faithfulness of $\bar P$. The operator $b$ takes it to the distinct opposite weight space. The chosen operator preserves the space and fixes a nonzero vector there, since its square is one. This contradicts (1), which is preserved by scalar extension. Only a splitting field of an odd cyclic group is used, obtainable by the finite field construction of Volume I.

Let $y=z^g\in H$ be active and put $b=z^{g^{-1}}$. We have $b\in H$ since $z$ commutes with $y$. Call an involution $a$ of $H$ controlled if $C_G(a)\le H$. In particular any involution centralized by an elementary plane of a Sylow 3-subgroup of $H$ is controlled, by local containment. There is no plane
$$
       \langle z,d\rangle\le C_H(b)
                     \quad\text{with }d,zd\text{ controlled}.         \tag{2}
$$
In fact $c=d^g$ commutes with $z$, hence lies in $H$, and $y,c$ are commuting involutions. The two centralizers $C_G(c)$ and $C_G(yc)$ lie in $H^g=C_G(y)$. Conjugate $y,c$ together inside $H$ into $T$. Activity is unchanged, so intersecting these inclusions with $A$ now contradicts (1). This simultaneous conjugation is needed since $A$ is not assumed $H$-invariant.

## 2. The ternary weights

Fix an elementary triple $D\le P$ invariant under $\Sigma$ and containing the order-three layer $D_0$ of a $\Sigma$-invariant maximal abelian normal subgroup of $P$, chosen as in [Code, §1](Code.md). The action of $\Sigma$ on $D_0$ is faithful by [Elementary, §1](Elementary.md).

Take the active $y$ of §1. After conjugating $b$ in $H$ we may use $b\in T$ in (2), since $z$ is central and control is preserved. The nonzero submodule $[A,P]$ is disjoint from $C_A(P)$ by coprime decomposition. Thus a nonzero $b$-fixed vector in it is independent of $z$. If $r_3(N)\ge2$, that vector and its sum with $z$ are both controlled, contrary to (2). In particular
$$
              r_3(N)\le1,\qquad D\text{ acts nontrivially on }A .
                                                                    \tag{3}
$$
The element $b$ must also be active. Otherwise its action on $A$ centralizes the action of $D$ and preserves each binary opposite-weight-pair space for $D$. On a nontrivial one it fixes a nonzero vector $d$. The plane in $D$ killing that pair fixes both $d$ and $d+z$, again contradicting (2). Therefore the original $b$ is active as well, by invariance under $H$-conjugacy. Applying (2) in the reverse direction shows that **no** plane as in (2) exists in $C_H(y)$.

It follows, for the fixed active $y\in T$, that
$$
 \begin{gathered}
  y\text{ moves every occurring nonzero opposite pair of }D
                    \text{ on }A\text{ to a different pair},\\
                C_{C_A(D)}(y)=\langle z\rangle,\qquad
                          \dim C_A(D)\le2 .                           \tag{4}
 \end{gathered}
$$
Indeed on a preserved pair take the same fixed vector as before. An extra fixed vector in $C_A(D)$ also gives a forbidden plane. The last inequality follows because $y-1$ has square zero.

## 3. Removing a possible kernel

The action kernel of $\Sigma$ on $D/(D\cap N)$ has rank at most one. Indeed choose a simultaneous sign basis for $D$ adapted to $D\cap N$. The signs on all three axes span the dual of $\Sigma$ by faithfulness on $D_0$, and at most one axis is omitted by (3). In particular $r_2(I)\le1$. Let
$$
     U_*=\pi^{-1}(I)\cap T,\qquad A_*=C_A(I)=\Omega_1 Z(U_*).
$$
As $I$ commutes with $\bar P$ on $A$, the group $P$ preserves $A_*$ and has exactly the same kernel on it as on $A$. Indeed if $L=C_P(A_*)$ then $[A,L]$ is $I$-stable. A nonzero member of $[A,L]$ fixed by $I$ would belong to $A_*$ and be fixed by $L$, contrary to coprime decomposition. Thus $[A,L]=0$. In particular $D$ still acts nontrivially, $\dim A_*\ge2$, and every nonzero pair occurring on $A_*$ satisfies (4).

We have $r_3(N_H(U_*))\ge2$. This is immediate if $I=1$. Otherwise $B=[P,I]\le N$ is nontrivial and cyclic by (3) and the odd rank-one lemma of [Graph, §3](../../B7/Graph.md). Coprime action gives $B=[B,I]$ and $P=B C_P(I)$. The involution in $I$ inverts $B$, so
$$
                     P=B\rtimes C_P(I).
$$
Projecting a triple shows $r_3(C_P(I))\ge2$. This subgroup normalizes $U$ and centralizes a lift of the generator of $I$ in $T_1$, since that lift normalizes $P$ and induces the given operator there. It thus normalizes $U_*$. These are the requirements of [CentralStrict, §5](CentralStrict.md).

## 4. Strictness on the smaller quotient

We claim that for every nonzero subgroup $S$ of $\bar\Sigma$,
$$
                         d_{A_*}(S)>r_2(S).                           \tag{5}
$$
The action of $\bar\Sigma$ on $A_*$ is faithful. An element acting trivially would centralize the faithful image of $\bar P$. It acts also on the occurring individual weights of $D$ because $I$ acts trivially on $D/(D\cap N)$. The kernel on all those weights has rank at most one by §3, since their common kernel in $D$ is exactly $D\cap N$.

First take a nonidentity element $s$. If $s$ moves an individual nonzero weight $\lambda$, it moves every member of the orbit of $\lambda$ under $\bar\Sigma$ and negation. This uses commutativity, and the orbit has at least four members by (4). Thus at least two disjoint exchanges of individual spaces occur over $\mathbf F_4$, costing at least two in codimension. If $s$ moves no weight and has displacement one, its displacement must be on $C_{A_*}(D)$, since displacements on individual nonzero spaces occur in opposite pairs of equal dimension by binary descent. By (4) this fixed summand has dimension at most two and contains $z$, fixed by $s$. Thus the displacement is precisely the line of $z$. Every $P$-conjugate of this transvection has the same displacement line, since $P$ fixes $z$. Such transvections lie in an elementary abelian group, being shears to a common fixed line. But the product of $s$ with any one of these conjugates is in the odd image of $P$, and hence trivial. This contradicts $s\ne1$ in $\bar\Sigma$.

At rank two, some $s\in S$ moves a weight $\lambda$ by the kernel bound. If its $S$-orbit has size four, the fixed codimension on this orbit is at least three, since the projection to any one of the four spaces determines a fixed vector there. Otherwise some nonzero $t\in S$ preserves $\lambda$. On that individual space take a nonzero $t$-fixed vector. It is moved by $s$, so the common fixed space is strictly smaller than the fixed space of $t$. The rank-one result proves (5).

At rank three $S=\bar\Sigma$. For a nonzero weight $\lambda$ consider its full $S$-orbit, together with the opposite orbit if different. No orbit has size one by (4), and an orbit of size two is disjoint from its opposite by the same condition. If all orbits have size two, at least two distinct pairs of orbits are needed because a single pair would give an image of rank one on all the weights, contrary to the kernel bound. Thus the cost is at least four. If an orbit has at least four members, a cost of at most three forces a single orbit of four, with individual multiplicity one, and trivial action on $C_{A_*}(D)$. Indeed an orbit of size $a$ with multiplicity $m$ costs at least $(a-1)m$. The stabilizer of an individual weight has order two, preserves every weight by commutation, and is trivial on each of the one-dimensional spaces since the scalar group has odd order. This contradicts faithfulness on $A_*$. The proof of (5) is complete.

Now (5) contradicts CentralStrict, §5, proving the theorem.

### Checks

The active sign used in (4) comes from one conjugate of $z$. There is no requirement that every element of $\Sigma$ have an involutory lift or occur on this class. In particular (5) is proved by the module argument also for nonrealized subgroups. The joint kernel reduction used (3) on the original group $P$, without any rank assertion for a general quotient. In rank two and rank three the counts are made on scalar extension and charge both members of each distinct binary pair.
