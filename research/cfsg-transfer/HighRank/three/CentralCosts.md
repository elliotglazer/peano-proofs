# Simultaneous separation of central involutions

Use [Excess](Excess.md), returning to its notation
$$
    W=\langle E^P\rangle,\quad \widehat U,\widehat R,\widehat T
        \le\operatorname{GL}(W),\quad D=UR/R,\quad R=C_T(E).
$$
For each $a\in P$ we have the projection $\rho_a:\widehat U\to D$ from the action on $E^a$, identifying this action with $D$ by conjugation. The kernels have trivial intersection. Write $\rho=\rho_1$.

**Theorem.** For any elementary $L\le\widehat R$ with $S=\pi(L)\le\Sigma$ of rank $k$, if $Z(D)$ is cyclic with involution $z$, then
$$
                           d_W(L)\ge k\,d_E(z).                      \tag{1}
$$
In particular none of the solvable cases in [ExcessRows](ExcessRows.md) is possible.

## 1. Detecting the sign action on the center

Put $C=\Omega_1 Z(\widehat U)$ and $S_0=\pi(R)$. The conjugation action of $P\rtimes\Sigma$ on $C$ is well defined since inner automorphisms of $\widehat U$ act trivially on it. We claim
$$
                           C_{S_0}(C)=1 .                            \tag{2}
$$
This does not assert that $P$ itself acts faithfully on the center.

Put $K=C_{S_0}(C)$ and $Q=[P,K]$. Thus $Q$ is normal in $P$, $[Q,K]=Q$ by coprime action, and $Q$ fixes $C$ pointwise. It fixes all of $Z(\widehat U)$ since an odd operator fixing the order-two layer of an abelian 2-group is trivial. For example induct on the order of an element, first fixing its square and then observing that its difference under the operator has order at most two and is fixed.

Let $Z_i$ be the upper central series of $\widehat U$. Suppose $Q$ fixes $Z_i$ pointwise. We prove that it fixes $Z_{i+1}$. The kernel of the map
$$
       Z_{i+1}\longrightarrow D/Z(D),\qquad u\longmapsto \rho(u)Z(D)
$$
is $Q$-invariant. Indeed membership means $\rho([u,v])=1$ for all $v\in\widehat U$. Each such commutator lies in $Z_i$ and is fixed by $Q$. Replacing $u,v$ by their conjugates under $q\in Q$ therefore preserves membership. The kernel is also preserved by $\widehat U$ and by the lifts of $K$ in $T_1$, since $T_1$ normalizes $E$.

On this quotient of $Z_{i+1}$, lifts of $K$ in $T_1$ act by operators from $\widehat U$. Indeed they differ by members of $\widehat U$ from lifts in $\widehat R$ centralizing $E$. The operator group from $\widehat U$ is normalized by $Q$ and is a 2-group. Hence $[Q,K]=Q$ acts through this 2-group, so trivially. Here the equality $[Q,K]=Q$ is used for the conjugation by $T_1$ on $P$, which induces exactly the stipulated action on $P$.

Consequently $\rho([Z_{i+1},Q])\le Z(D)$. By normality of $Q$ in $P$ this holds at every $\rho_a$. It follows that $[Z_{i+1},Q]\le Z(\widehat U)$ by the joint faithfulness. Since $Q$ fixes the center, the commutator vanishes by coprime action. This proves the induction. The action of $P$ on $\widehat U$ is faithful by [Excess, §2](Excess.md), so $Q=1$. Faithfulness of $\Sigma$ on $P$ now gives $K=1$, as required.

## 2. Enough individual signs

Assume $Z(D)$ cyclic. For $a\in P$ define $\beta_a\in C^*$ by
$$
                      \rho_a(c)=z^{\beta_a(c)}\quad(c\in C).
$$
They form the $P$-orbit of $\beta=\beta_1$, allowing repetitions, and span $C^*$ by the joint faithfulness. Conjugation conventions may give the inverse index on an orbit of functionals. What matters here is that $\Sigma$ fixes $\beta$ and sends the index $a$ to its conjugate. This follows since $T_1$ normalizes $E,P$ and $Z(D)$ has just one involution. For $a$ inverted by a member of $S$, the equality $\beta_a=\beta_{a^{-1}}$ would give $\beta_a=\beta$ by odd order.

We can choose $a_1,\ldots,a_k\in P$ such that $S$ acts on each cyclic subgroup by the respective sign in a basis of its dual and $\beta_{a_i}\ne\beta$ for every $i$. To see this, take an $S$-stable series of $P$ with factors of order three, each normal in the following term. For instance refine the successive central elementary layers by simultaneous signs. Lift a generator of each factor with its given $S$-sign. For a trivial sign use fixed-point lifting. For a nontrivial sign first lift fixed under its kernel, then take a difference under an operator of negative sign. This is inverted by that operator and still generates the factor.

If $s\in S$ is positive on all signs of those lifts moving $\beta$, it fixes the orbit of $\beta$ under each successive group pointwise. Indeed if the next lift fixes $\beta$, using its powers as coset representatives acting first adds no new orbit points. If it moves $\beta$ then $s$ centralizes the lift, and using its powers acting last preserves the pointwise assertion by induction. Thus $s$ acts trivially on $C$, forcing $s=1$ by (2). This proves the choice.

## 3. The fixed-codimension bound

Write $s_i\in S$ for the dual basis, so $s_i$ inverts $a_i$ and centralizes $a_j$ for $j\ne i$. Then
$$
           \beta_{a_i}\notin
            \langle\beta_{a_i^{-1}},\ \beta_{a_j}\ (j\ne i)\rangle .
$$
Indeed applying $s_j-1$ for $j\ne i$ to a putative relation kills every term except the coefficient on $\beta_{a_j}$ multiplied by the nonzero difference of the opposite functionals. Once these coefficients vanish the two opposite functionals at $i$ are distinct nonzero functionals.

Choose $c_i\in C$ acting as $z$ on $E^{a_i}$ and trivially on $E^{a_i^{-1}}$ and $E^{a_j}$ for $j\ne i$. If
$$
                    \sum_i v_i\in C_W(L),\qquad v_i\in E^{a_i},
$$
take the difference under a lift of $s_i$ in $L$, then the difference under $c_i$. The lift sends $E^{a_i}$ to $E^{a_i^{-1}}$ and preserves each other space in the sum since it differs from a $T_1$ lift by an element of $\widehat U$. Hence only the difference of $v_i$ under $z$ remains, and it vanishes. Taking a complement of the $z$-fixed space in every $E^{a_i}$, their direct sum therefore injects into $W/C_W(L)$. This gives (1) without assuming independence of the original spaces.

## 4. Solvable exclusion

Now take the nontrivial offender $L$ of [Excess, §§1–2](Excess.md) with $B_0=L\cap\widehat U$ and $k>0$. By ExcessRows every elementary subgroup of $D$ has rank at most two. Each nonzero kernel drop on the $E^a$ in the fixed-space comparison there consumes at least one unit of excess, and at most $k$ are available. Thus
$$
          r_2(B_0)\le2k,\qquad d_W(L)\le r_2(B_0)+k\le3k .           \tag{3}
$$

In the solvable case $X/R=J\rtimes(T/R)$ from ExcessRows we have $p=5,7$ and $D$ nonabelian acting faithfully on the Frattini plane of $J$. A central involution of $D$ acts as $-1$ there. Otherwise its two invariant lines would make $D$ abelian. Thus $Z(D)$ has a unique involution $z$ and is cyclic.

We show $d_E(z)\ge4$. Over a finite splitting field restrict $E$ to the odd $p$-group $J$. If a constituent has nonabelian image, its dimension $h$ is at least $p$ and there is a maximal subgroup of $J$ such that each element outside it cycles $p$ equal blocks on that constituent. This is the weight-space proof of [Square, §1](Square.md), taking a noncentral element central modulo the center of the image and grouping its abelian weight spaces by cosets of a maximal subgroup over one weight stabilizer. Choose such an outside element $x$ inverted by $z$, using a difference on the Frattini plane. Its displacement is at least $(p-1)h/p$ there. The same is true on all Frobenius conjugate constituents. There are at least $\operatorname{ord}_p(2)$ of them by a nontrivial central scalar of order $p$ in the image. Since $z$ inverts $x$, conjugate inverse eigenspaces of $x$ are exchanged, giving
$$
             d_E(z)\ge (p-1)\operatorname{ord}_p(2)/2\ge 8 .
$$

In the remaining case the image of $J$ is abelian with Frattini quotient still of rank two since the kernel on $E$ lies in $\Phi(J)$. The action of $z$ on this abelian image is inversion, since it inverts the Frattini quotient and its differences generate the whole image. The occurring characters generate the dual by faithfulness on the image. At least two orbits under squaring and inversion occur among nontrivial characters, since one orbit generates a cyclic group. Each costs at least two in displacement, proving $d_E(z)\ge4$ also here. This contradicts (1) and (3). Hence only $\operatorname{PGL}_2(7)$ remains.

### Checks

* The center in (2) is the center of the **image** of $U$ on the sum of all conjugate spaces. The kernel of its map to one $Z(D)$ may be large.
* In §2 an element moving $\beta$ need not have order three. Its cyclic group has odd order, and this suffices for the distinction between opposite functionals.
* Neither a lift of $B_0$ to an elementary group of $U$ nor a bound on the elementary rank of an arbitrary section of $D$ was used. The kernel-drop argument uses only elementary subgroups of $D$ itself.
