# B5 · Stabilizing a second pair when the component has odd centre

**Theorem.** Assume the universal maximal component setup of [Paired](Paired.md) with $|Z(J)|$ odd. The block size cannot be two. Sections 1–7 show that a factor involution stabilizing a second block forces a dihedral Sylow 2-subgroup, including order four. Section 9 proves such a stabilization must occur. Section 10 eliminates the resulting two local families. With the larger-block exclusion this proves standardness in the odd-centre case, leaving the separate recognition of the ambient group.

We call the hypothesis a crossing and continue with blocks $i=\{A,B\}$ and $j=\{K,L\}$. Throughout this note nonidentity 2-elements of a factor are noncentral. The argument is specific to the maximal universal component from Components. It does not use a theorem on strongly closed abelian subgroups or a classification of groups with small Sylow class.

## 1. The four intersections

Put
$$
 U_A=A\cap N_j^\circ,\quad U_B=B\cap N_j^\circ,\qquad
 U_K=K\cap N_i^\circ,\quad U_L=L\cap N_i^\circ.
$$
Here $N_j^\circ$ preserves each factor individually. All four groups have even order. Indeed an involution $x$ of $A$ stabilizing $j$ preserves each factor individually by [Paired §1](Paired.md), hence fixes an involution in each of $K,L$ by parity. These involutions stabilize $i$ by attachment of $x$, so preserve its factors individually and fix involutions there in turn.

All four $U$ groups are normal in $N_i^\circ\cap N_j^\circ$. We may choose Sylow 2-subgroups $P_A,P_B,P_K,P_L$ of the corresponding $U$ groups by intersecting with a single Sylow subgroup of this common normalizer. They commute across blocks because each commutator lies in an intersection of factors from distinct blocks, of odd order by attachment. They commute inside blocks by definition.

Choose a Sylow 2-subgroup $S_K$ of $K$ containing $P_K$ and normalized by $P_A P_B$, using the semidirect product as in Blocks §3. Do this for each factor. If $p\in P_A-\{1\}$, then
$$
                           C_{S_K}(p)=P_K.                    \tag{1}
$$
Indeed elements of the left side fix $i$ by attachment of the involution power of $p$, and preserve each factor since $p\notin B$. This proves (1), also with either of the opposite factors in either role.

We first exclude 2-elements of $K\cap N_i$ interchanging $A,B$, and likewise in all four directions. Suppose the interchange occurs. The product $P_A P_B$ normalizes $K\cap N_i$ since it preserves $K$ and lies in $N_i$. Choose a Sylow subgroup of $K\cap N_i$ containing $P_K$ invariant under that product, by the semidirect product argument. Its intersection with $U_K$ is $P_K$. Choose $w$ outside $U_K$ in this Sylow subgroup. For each $a\in P_A$ the difference $a^{-1}a^w$ belongs to this Sylow subgroup by invariance and lies in $AB$, so preserves both factors of $i$. Hence $a^{-1}a^w\in P_K$.

Thus $P_A^w\le P_A P_K$ and $P_A^w\le B$. It centralizes $P_A$ and the differences do too, proving $P_A$ abelian. For each nonidentity $a\in P_A$ we have $v=a^{-1}a^w\ne1$ and $C_A(a)=C_A(v)$. The latter is in $U_A$ since $v\in K$ is a 2-element not in $L$. Therefore $P_A$ is already Sylow in $A$. Otherwise the strictly larger normalizer of $P_A$ in a Sylow of $A$ containing it would fix an involution $a$ of $P_A$ by parity and lie in $U_A$. This contradicts the Sylow choice in $U_A$.

All factors are conjugate, so every Sylow of $K$ is now abelian. As $w^2\in P_K$, it centralizes $a$. It follows that $w$ inverts $a^{-1}a^w$, but also centralizes it by abelianness of its Sylow. Hence $a^{-1}a^w$ has order at most two. The map from $P_A$ to $P_K$ so obtained is injective, since $P_A$ is abelian and $A\cap B$ odd. Thus the full Sylow subgroup $P_A$ is elementary abelian. Now $w$ is an involution, contrary to Paired §1. This proves the exclusion. In particular the $P$ groups above are Sylow also in the intersections with the full stabilizers.

## 2. Equal orders and a family of homomorphisms

The $P$ groups cannot all be full Sylow subgroups of their factors by [Paired §§2–5](Paired.md). Suppose $P_K<S_K$. In $N_{S_K}(P_K)/P_K$ choose a nontrivial coset $wP_K$ of order two fixed by $P_A P_B$, again by parity. Then
$$
 P_A P_B\longrightarrow Z(P_K),\qquad a\longmapsto w^{-1}w^a
                                                             \tag{2}
$$
is a homomorphism. The range is central since $a$ centralizes $P_K$ and $w$ normalizes it. The restrictions to $P_A,P_B$ are injective by (1). Thus $|P_K|$ bounds both opposite orders from above, and so both are strictly below the full Sylow order as well. Applying this in turn to each factor proves that all four subgroups are proper and of the same order, each is abelian, and both restrictions in (2) are isomorphisms onto $P_K$. They are therefore all isomorphic.

Every $w$ chosen in this manner inverts $P_K$. Indeed $w^2\in P_K$ is fixed by $P_A$ and the values in (2) exhaust $P_K$. For $p=w^{-1}w^a$ we obtain $w^2=(wp)^2=w^2p^wp$.

In the remainder take a crossing for which the common order of the $P$ groups is largest. This is a maximum over the finite set of pairs of blocks. The conclusion about the Sylow subgroups of $J$ is independent of which pair is chosen.

## 3. Non-elementary intersections

Write $S=S_K$, $P=P_K$, $Y=P_A$. Suppose $P$ is not elementary abelian. Then $C_S(P)=P$, since otherwise the choice in §2 could be made in $C_S(P)/P$ and inversion of $P$ would be trivial. Thus $N_S(P)/P$ embeds in $\operatorname{Aut}(P)$, and $Y$ centralizes its image since $Y$ fixes $P$ pointwise. For each $w\in N_S(P)-P$ formula (2) is therefore available without the condition on $w^2$. If $w^2\notin P$, the same formula for $w^2$ factors through the map $p\mapsto p^wp$ of $P$ and cannot be onto. Indeed an involution of $P$ fixed by $w$ lies in the kernel. Thus $w^2\in P$, so all such $w$ invert $P$ and
$$
                         D=N_S(P)=P\langle w\rangle,\qquad [D:P]=2.
$$
Every member of $D-P$ has the same square $z=w^2$.

We show $D=S$. If $P$ is characteristic in $D$, this follows from normalizer growth. Otherwise an automorphism of $D$ takes $P$ to a different abelian subgroup $P'$ of index two. Then $P\cap P'$ has index two in $P$ and is inverted and fixed by a member outside $P$. It is therefore elementary abelian, so $|P^2|=2$ and $\Omega=\{p\in P:p^2=1\}=P\cap P'$. We have $D'=P^2$, hence $(P')^2=P^2$ by characteristicity of the derived group. Thus $z$ generates $P^2$. In $D/\Omega$ of order four the three lines correspond to the three inverse images of order $|P|$. Here $\Omega=Z(D)$ since inversion is nontrivial. The action of $Y$ interchanges two lines fixing $P/\Omega$, by (2) using a value outside $\Omega$. If $N_S(D)>D$ its induced permutation 2-group moves $P/\Omega$ by definition of $D$. But it is normalized by $Y$ since $Y$ preserves both $D,S$, impossible for a subgroup of the symmetric group on three lines. This proves $D=S$.

If $z\ne1$, every involution of $S$ lies in $P$ and is central in $S$. The involution $z$ is characteristic in $S$ by the common square description when $P$ is characteristic, and by $S'=\langle z\rangle$ otherwise. Fusion between central elements of a Sylow subgroup takes place in its normalizer, by adjusting in the target centralizer. Thus $z$ is isolated in $K$, impossible by [B3.4](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md) and odd centre, since centralization modulo $O(K)\le Z(K)$ is exact by perfectness.

Hence $z=1$ and $P$ is characteristic in $S$. Every member of $N_K(S)$ fixes the involutions of $P$ pointwise. Here are details. In the induced automorphism group on $S$, the inner group of $S$ is Sylow by the Sylow property of $S$ in $N_K(S)$. Each $a\in Y$ induces the identity on $P$ and on $S/P$, sending $w$ to $wp$ with $p$ ranging over $P$. For $n\in N_K(S)$ the commutator of these two induced actions belongs to the group induced by $N_K(S)$, since $a$ normalizes that normalizer. It also belongs to the normal 2-group of maps fixing $P$ pointwise and $S/P$ trivially, parametrized by $w\mapsto wp$. Thus it is inner. An inner map fixing $P$ pointwise has conjugator in $P$, hence its parameter belongs to $P^2$. Conjugating the map with parameter $p$ by $n$ replaces the parameter by $p^n$. Consequently $n$ acts trivially on $P/P^2$. An odd-order automorphism of an abelian 2-group acting trivially there is trivial. It fixes the successive power quotients by taking powers, and, inductively, an element fixed modulo a fixed subgroup is fixed exactly by iteration around the odd order. Inner automorphisms of $S$ fix the involutions of $P$, proving the assertion.

Thus distinct involutions of $P$ are not conjugate in $K$, by control of central fusion. All involutions outside $P$ in $S$ are permuted transitively by $Y$, which fixes $P$ pointwise. At most one involution in $P$ can be conjugate in $K$ to any of them, since applying $Y$ preserves $K$-conjugacy. Every other involution in $P$ would be isolated, again impossible by B3.4. So $P$ is abelian with a unique involution and therefore cyclic. We have obtained dihedral $S$.

## 4. Elementary intersections and a common diagonal

Suppose the four $P$ groups are elementary abelian of rank $e\ge1$. Write
$$
                         V=P_A+P_B+P_K+P_L
$$
additively. This sum is internal within each block since the centres are odd. We do not yet assume any independence of the two block sums. For each of the four factors, here illustrated by $K$, put
$$
 D_K=\{w\in C_{S_K}(P_K):[w,P_A P_B]\le P_K\}.
$$
This is a subgroup. For every $w\in D_K-P_K$ formula (2) gives isomorphisms on both opposite factors. They are additive in $w$ modulo $P_K$, and the kernel is $P_K$ by (1). Thus $D_K/P_K$ is elementary abelian of some rank $r_K\ge1$. Positivity uses §2, since inversion on $P_K$ is now trivial. Every such $w$ normalizes $V$. It fixes $P_K+P_L$ pointwise and adds an isomorphism into $P_K$ on each of $P_A,P_B$.

We record two observations.

* For any one of the four factors, say $K$, we have $V\cap K=P_K$. Indeed $V$ centralizes a nonidentity member of $P_A$, so preserves both factors of $i$ individually. The intersection with $K$ is therefore a 2-subgroup of $U_K$ containing $P_K$.
* Every factor involution lying in $P_K+P_L$ lies in one of $P_K,P_L$. Otherwise its attached block $h$ is distinct from $j$. But $D_K$ centralizes $P_K+P_L$, so $D_K\le K\cap N_h$. This gives a crossing with a larger 2-subgroup than $P_K$, contrary to §2 and maximality. The same holds for $P_A+P_B$.

We next prove that
$$
                   T=(P_A+P_B)\cap(P_K+P_L)
$$
is a diagonal of rank $e$, projecting isomorphically to each of the four coordinates.

Take $w_K\in D_K-P_K$, $w_A\in D_A-P_A$. On $W=P_A+P_K$ the two induced linear maps $u,v$ are involutions with fixed spaces $P_K,P_A$ respectively. These coordinates have zero intersection by attachment. Their product $h=uv$ has odd order on a nonzero common invariant subspace of $W$. Indeed for the odd part $m$ of its order, $h^m$ is of 2-power order and has nonzero fixed space $W_0$ by parity. This space is invariant under both maps since they invert $h$. On it $u,v$ are conjugate by a power of $h$ by the odd-product formula. There is a nonzero vector in $C_{W_0}(v)$, so a conjugation $g$ by a word in $w_A,w_K$ takes a nonzero element of $P_A$ to one of $P_K$.

Consequently $A^g=K$ and $B^g=L$ by attachment and the odd intersections of mates. Since $g$ preserves $V$, it takes $P_A,P_B$ onto $P_K,P_L$ by the first observation. The kernel on $P_A+P_B$ of the map in (2) for $w_K$ has dimension $e$ and projects bijectively onto both summands. It is fixed pointwise by $w_K$ and by $w_A$. Therefore it lies in $T$. On the other hand $T$ is fixed by $w_K$, so equality holds. The images by $g$ give the two other projections, proving the assertion. In particular $V$ has dimension $3e$.

Use $T$ to identify each of the four coordinates with the same vector space $E$ of dimension $e$. Denote their vectors by $a(x),b(x),k(x),l(x)$, $x\in E$, so
$$
                 t(x)=a(x)+b(x)=k(x)+l(x)\in T .
$$
Every element of every $D$ group fixes $T$ pointwise. Thus, for example, $w_A\in D_A$ acts by
$$
 k(x)\longmapsto k(x)+a(fx),\qquad
 l(x)\longmapsto l(x)+a(fx)
$$
for a linear map $f:E\to E$. Such $f$ form a vector space $\mathcal F_A$ of dimension $r_A$, with every nonzero member invertible. Define $\mathcal F_B,\mathcal F_K,\mathcal F_L$ in the same way.

For $0\ne x\in E$, if $fx=gx\ne0$ for $f\in\mathcal F_A,g\in\mathcal F_B$, their product action takes $k(x)$ to $k(x)+t(fx)$. This is a factor involution in $P_K+P_L$. By the second observation it must be $l(x)$, so the product interchanges $K,L$. Applying the same reasoning to all $k(y)$ proves $f=g=1_E$, the identity map.

In this situation there is therefore a transformation $\delta$ fixing $P_A+P_B$ pointwise and adding $t(x)$ to each $k(x),l(x)$. Its commutator with a transformation from $D_K$ of parameter $h\ne0$ fixes $P_K+P_L$ pointwise and adds $t(hx)$ to $a(x),b(x)$. This follows by multiplying the four maps, all fixing $T$. The second observation on $P_A+P_B$ forces $h=1_E$. This works also for $D_L$. Using the resulting transformation adding $t(x)$ to $a(x),b(x)$ gives the same conclusion for $\mathcal F_A,\mathcal F_B$. Thus either all four ranks are one, or, by evaluating at any nonzero $x$ and counting dimensions of disjoint subspaces,
$$
                          r_A+r_B\le e,\qquad r_K+r_L\le e.   \tag{3}
$$

If $e=1$, then $P_K$ has order two. We defer this case to §7. Suppose henceforth $e\ge2$. In every case all four $r$ are strictly below $e$.

## 5. The complete Sylow group in the elementary case

Write $S=S_K$, $P=P_K$, $D=D_K$, $Y=P_A$. We claim $S=D$. In checking membership in $D$ it suffices to use $Y$ in place of $P_A P_B$ for elements of $C_S(P)$. Indeed the diagonal $T$ lies in $P_K+P_L$ and is centralized by $C_S(P)$, while $P_A+P_B=Y+T$. The group $Y$ normalizes $D$ since it fixes $P$ pointwise.

Otherwise choose $wD$ of order two in $N_S(D)/D$ fixed by $Y$. The map
$$
               Y\to D/P,\qquad y\mapsto w^{-1}w^y\bmod P
$$
is a homomorphism, since $Y$ acts trivially on $D/P$. Its kernel contains a nonidentity $y$ because $r_K<e$. Put $c=w^{-1}w^y\in P$. For any $z\in Y$ put $d=w^{-1}w^z\in D$. Comparing $w^{yz}$ with $w^{zy}$ gives $dc=cd^y$. Since $D$ centralizes $P$, we obtain $d^y=d$ and $d\in P$ by (1). Thus $z\mapsto w^{-1}w^z$ is a homomorphism $Y\to P$, injective by (1) and therefore onto.

For every $p\in P$ we now have $p^w p\in P$, by applying the commutator to $w^2\in D$. In particular $w$ normalizes $P$. The map $p\mapsto p^w p$ is not onto since $w$ fixes a nonidentity element of $P$. Thus $w^2$ cannot be in $D-P$ by the surjectivity of (2). Hence $w^2\in P$, so $p^w p=1$ for all $p$. This puts $w$ in $D$, a contradiction.

Consequently each $S_X=D_X$ has central elementary subgroup $P_X$ and elementary quotient by it. Their orders agree, so the ranks $r_X$ are all a single $r$ with $1\le r<e$. Every $w\in S-P$ gives an isomorphism $Y\to P$, $y\mapsto[w,y]$. In particular $Y$ centralizes $P$ and $S/P$ and every nonidentity $y$ fixes exactly $P$ in $S$.

## 6. Excluding $e\ge2$ by fusion and the odd cores of centralizers

We keep $S,P,Y$ as in §5. In particular $P\le Z(S)$, $W=S/P$ is elementary abelian and $2r\le e$ by (3), also when all ranks are one. For $w\in W$ define
$$
                     f_w(y)=[s,y],\qquad sP=w,\quad y\in Y.
$$
This pairing is bilinear into $P$ since $P$ is central in $S\rtimes Y$. For each $w\ne0$, $f_w:Y\to P$ is bijective.

### 6.1. The normalizer of $P$ controls fusion

Take any $P\le D\le S$. Then $D$ is normal in $S$ and invariant under $Y$. Let $X$ be the group induced on $D$ by $N_K(D)$, and $B$ its Sylow 2-subgroup induced by $S$. This $B$ is elementary abelian of order at most $2^r$ since $P$ centralizes $D$. The group $Y$ acts on $X$, centralizing $B$ since $[S,Y]\le P$.

There exists $1\ne y\in Y$ acting trivially on $X/O(X)$. Indeed the argument for an abelian Sylow subgroup in [Paired §3](Paired.md), up to the use of quasisimplicity, says each involutory automorphism fixing $B$ pointwise acts modulo $O(X)$ as a member of $B$. For a trivial action use identity. Thus the image of $Y$ on this quotient has order at most $2^r<2^e$.

The group $O(X)$ preserves $P$. For every odd prime dividing its order choose a $Y$-invariant Sylow subgroup by parity. A four in $Y$ generates this Sylow subgroup by its three fixed subgroups, by the odd-prime calculation of [Blocks §4](Blocks.md). Each element fixed by a nonidentity $a\in Y$ preserves $C_D(a)=P$. This proves the assertion by counting Sylow orders.

For any $n\in X$, the action on $D$ of $y^n$ differs from that of $y$ by a member of $O(X)$. It therefore preserves $P$ and has odd order there, since $y$ fixes $P$. As its square is one, it fixes $P$ pointwise. Its full fixed subgroup on $D$ is $P^n$, so $P^n=P$. Thus $N_K(D)\le N_K(P)$.

We spell out why this proves fusion control on $S$. The normalizer decomposition in [Paired §2](Paired.md) applies to arbitrary conjugations between subgroups of $S$, taking fully normalized domains $D$ with $N_S(D)$ Sylow in $N_K(D)$. If $D$ does not contain $P$, then $C_S(D)$ is Sylow in $C_K(D)$ by normality in the normalizer. Every automorphism on $D$ induced by its normalizer can be adjusted in $C_K(D)$ to normalize $C_S(D)$. It then extends to $D C_S(D)$ containing $P$. Thus the descending induction on domain size needs only the normalizers of subgroups containing $P$. All are in $N_K(P)$.

### 6.2. The odd automorphisms of $S$

For $n\in N_K(D)$ let $\tau$ denote its action on $P$ and $\sigma$ its action on $D/P$, for $D$ as above. On $D$ the actions of $Y$ belong to the elementary abelian group of transformations fixing $P$ pointwise and $D/P$ pointwise. This group consists of additions by maps $D/P\to P$ and is normalized by $X$. Thus the commutators between $Y$ and $X$ on $D$ belong to its intersection with $X$, a normal 2-subgroup of $X$, hence lie in $B$. In particular, for a representative $s$ of $w\in D/P$,
$$
              \tau f_w(y)-f_{\sigma w}(y)\in [s^n,S].        \tag{4}
$$
Indeed the two terms compare the action of $y^n$ and $y$ at $s^n$, whose difference is induced by an element of $S$. All these commutators are in $P$. For $w\ne0$ the right side has rank at most $r-1$ by the map $S/P\to P$, $uP\mapsto[s^n,u]$, whose kernel contains $\sigma w$.

If $\tau=1$, (4) forces $\sigma=1$, as otherwise $f_{w+\sigma w}$ would surject onto $P$. Thus any automorphism in $X$ fixing $P$ pointwise belongs to the indicated elementary abelian group of additions and therefore to $B$.

Now take $D=S$ and $n$ of odd order. Suppose $\sigma$ has a nonzero fixed vector $w$. Then $(\tau-1)P$ has rank at most $r-1$ by (4). If some $v$ is moved, the image of $f_{v+\sigma v}$ is contained in the sum of $(\tau-1)P$ and the commutator subgroup on the right side of (4) for $v$. This has rank at most $2r-2<e$, impossible. Hence $\sigma=1$. In that case (4) gives $(\tau-1)P\le S'$, fixed pointwise by $n$ since commutation factors through $S/P$. Odd order then gives $\tau=1$, and $n$ acts trivially on $S$. Thus any nontrivial such action is fixed-point-free on $W$.

It is fixed-point-free on $P$ as well. For the proof work in the external semidirect product of $K$ by $Y$. Put $R=O(C_K(S))$, so $C_K(S)=Z(S)\times R$ by central Sylow transfer. Both $Y$ and $N_K(S)$ normalize $R$. By the commutator calculation preceding (4) we have $[Y,n]\le S R$. Modulo $R$, $n$ therefore acts on $S\rtimes Y$ and trivially on its quotient by $S$. We identify this product with its image, since it is a 2-group.

Modulo $P$ this is a direct sum $W\oplus Y$ and $\sigma-1$ on $W$ is invertible. Thus for every $y\in Y$ there is a unique $v_y\in W$ for which $v_y+y$ is fixed by $n$. This assignment is linear, with kernel of dimension at least $e-r>0$. Take a nonzero $y_0$ in the kernel. The map $w\mapsto f_w(y_0)$ intertwines $\sigma$ and $\tau$, since $y_0$ is fixed modulo the central $P$. As $\sigma-1$ is onto, its image lies in $(\tau-1)P$. But $f_{v_y}(y_0)$ is fixed by $n$, being the commutator of representatives of $v_y+y$ and $y_0$, both fixed modulo $P$. For an odd-order map on a binary space the fixed subspace meets the image of its difference from identity trivially, by summing its powers. Hence $f_{v_y}(y_0)=0$ and $v_y=0$ for every $y$. Consequently all $f_w(y)$ belong to $(\tau-1)P$ by the same intertwining argument. These values exhaust $P$, proving the claim.

The group
$$
                         F=N_K(S)/S C_K(S)
$$
has odd order. Each of its elements has an odd-order representative, by taking the odd component of any representative. Thus $F$ acts freely on the nonzero vectors of both $W$ and $P$. In particular
$$
                             |F|\le 2^r-1 .                  \tag{5}
$$
The action on $P$ induced by $N_K(P)$ is the same as that of $N_K(S)$, since $S$ is Sylow in $C_K(P)$ and conjugations can be adjusted there.

### 6.3. Normal odd complements

We use the following elementary consequence of fusion. If in a group $H$ all conjugations between subgroups of a Sylow 2-subgroup $Q$ are induced by $Q$, then $H$ has a normal subgroup of odd order and 2-power index. Indeed every induced automorphism group on a 2-subgroup is then a 2-group. Conversely if all these automorphism groups are 2-groups, each fully normalized domain in the normalizer decomposition has its whole automorphism group induced by the Sylow normalizer in $Q$, giving fusion control by $Q$. This latter criterion passes to subgroups. When $Q\ne1$ transfer a nontrivial homomorphism $Q\to C_2$ to $H$. On each $x\in Q$ a coset cycle of length $m$ contributes the value at a conjugate of $x^m$ in $Q$, hence at $x^m$ by fusion control. The product agrees with the original value since $[H:Q]$ is odd. Its kernel has index two and inherits the automorphism criterion. Induction gives the normal odd complement in the kernel, characteristic there as its odd core and hence normal in $H$. The base $Q=1$ is immediate.

Fix $1\ne z\in P$. In $C_K(z)$, $S$ is Sylow. For every $P\le D\le S$ its normalizer in $C_K(z)$ preserves $P$ by §6.1 and acts trivially there by §6.2, since $z$ is fixed. Thus it induces only 2-automorphisms on $D$ by (4). Using the enlargement to $D C_S(D)$ from §6.1 for any smaller fully normalized domain proves fusion control by $S$ in $C_K(z)$. Consequently
$$
                 C_K(z)=S O_z,\qquad O_z=O(C_K(z)).
$$
Also $C_K(P)$ has a normal odd complement by intersection. Therefore the fusion control by $N_K(P)$ in §6.1 is in fact control by $N_K(S)$. Indeed if $R_0=O(C_K(P))$, the Sylow adjustment gives $N_K(P)=R_0 N_K(S)$. A conjugation by $R_0$ between subgroups of $S$ is trivial by the odd intersection $R_0\cap S=1$.

If $w\in S-P$ is an involution, then $C_S(w)$ is Sylow in $C_K(w)$. Any larger 2-subgroup containing it could be conjugated into $S$ and the image of $w$ transported back by $N_K(S)$, a contradiction. Any conjugation in $C_K(w)$ between subgroups of $C_S(w)$ extends over $w$ and is induced there by a member of $N_K(S)$ fixing $w$. By §6.2 this action is inner on $S$, since the nonzero vector $wP$ is fixed. Its inner conjugator then belongs to $C_S(w)$. We have proved
$$
                 C_K(w)=C_S(w) O_w,\qquad O_w=O(C_K(w)).
$$

Finally $r\ne1$. If $r=1$ then (5) forces $F=1$, so $K$ has fusion control by $S$ and a normal odd complement, impossible for a perfect group of even order.

### 6.4. Centralizing the odd complements

We show $P$ centralizes $O_z$ for every $1\ne z\in P$. The group $O_z$ is normalized by $P_A,P_B,S$ and $P_L$. Since $e\ge2$, apply the four-group generation argument as in §6.1 to the action of $P_A$ on $O_z$. For each $1\ne a\in P_A$ we have $C_{O_z}(a)\le N_i^\circ$ by attachment, as $a\notin B$. Hence $O_z\le N_i^\circ$, and
$$
                   [O_z,P_A]\le A,\qquad [O_z,P_B]\le B .
$$
In particular both iterated commutators with the other acting factor are trivial.

Take a series of $O_z$ with elementary abelian factors invariant under $O_z$ and all the indicated actions, by taking minimal normal sections successively and using solvability of the odd subgroup. On each layer the commuting involutions of $V$ split the space into simultaneous sign spaces over its odd prime field. This uses the projections $(1\pm x)/2$. Describe a sign by a linear functional $\lambda:V\to\mathbb F_2$. The two iterated commutator identities prohibit a sign nonzero on both $P_A$ and $P_B$, since on a common negative space the two successive differences multiply by four. Also $\lambda$ vanishes on $P_L$ since $L$ centralizes $K$. The equation $t(x)=a(x)+b(x)=k(x)+l(x)$ thus implies that if $\lambda$ is nontrivial, it is nonzero on $P$ and on just one of $P_A,P_B$.

Suppose it is nonzero on $P_A$ alone of these two. Conjugate the sign by an element of $S-P$ of parameter $f\in\mathcal F_K$. Both restrictions to $P_A,P_B$ then change by addition of the same nonzero functional $\lambda|_P\circ f$ in the identified coordinates. Thus this functional must cancel the initial restriction to $P_A$. Two different nonzero parameters are available since $r\ge2$. They cannot both give that cancellation because their sum is invertible. The same reasoning applies with $P_A,P_B$ interchanged. Hence every sign is trivial.

This proves trivial action of $P$ on all layers and therefore on $O_z$. For the latter implication, induct up the series. Once an involution fixes the lower subgroup and acts trivially on the quotient, the difference $x^{-1}x^a$ for $x$ in the upper subgroup is fixed by $a$ and has square one, so is trivial by odd order. We have proved $C_K(z)=C_K(P)$.

For an involution $w\in S-P$, the group $P$ acts on $O_w$. The centralizers in $O_w$ of its nonidentity elements generate $O_w$ by the same four-group argument and all lie in $C_K(P)$ by the preceding paragraph. Thus $C_K(w)\le C_K(P)$ as well.

### 6.5. Contradiction

Put $M=N_K(P)$, a proper subgroup as $P$ cannot be normal in the quasisimple $K$ of odd centre. It contains $S$ and contains the centralizers of all involutions of $S$. All fusion on $S$ in $K$ takes place in $N_K(S)\le M$. The argument of [Paired §4](Paired.md) now gives $|M\cap M^g|$ odd for $g\notin M$, and then all involutions in $S$ are conjugate by members of $N_K(S)$. In particular $F$ is transitive on the $2^e-1$ nonzero elements of $P$, contrary to (5) and $r<e$. This finishes the exclusion.

## 7. The intersection of order two

Here $S=S_K$ has rank at least two, and the nonidentity element $y\in P_A$ acts on $S$ with fixed subgroup of order two by (1). We give the short 2-group argument explicitly.

Choose an abelian subgroup $M$ of $S$ normal in $S\rtimes\langle y\rangle$ with largest order among such subgroups. It is self-centralizing in $S$. Otherwise $C_S(M)/M$ has a central subgroup of order two in the acting 2-group modulo $M$ by the class equation, allowing a larger abelian normal subgroup. In particular $M\ne1$, and its fixed subgroup under $y$ has order two by parity.

If $M$ is noncyclic, write it additively and put $f(m)=m+m^y$. This is a homomorphism with range contained in the fixed subgroup $\langle z\rangle$ of order two. On the subgroup $E$ of elements killed by two its kernel has size two, so $|E|=4$ and $f(E)=\langle z\rangle$. If $2M\ne0$, it contains $z$ by parity and invariance. Pick $u$ with $2u=z$, adjusting by an element of $E$ to give $f(u)=z$. Then $u^y=u$, impossible. Thus $M=E$ is a four. Self-centralization bounds $|S:M|$ by the 2-part of $|\operatorname{Aut}(M)|=6$. This gives the four or the nonabelian group of order eight with a four, which is dihedral.

If $M$ is cyclic then $S/M$ embeds in $\operatorname{Aut}(M)$ and $y$ acts trivially on it, since the latter group is abelian. Each coset has a representative $s$ with $s^y=sc$ for some $c\in M$. The coset of $c$ modulo $\{m^{-1}m^y:m\in M\}$ is independent of the choice and distinguishes the cosets of $M$ in $S$. Indeed equal differences after adjustment give $s t^{-1}$ fixed and thus in $M$. There are just two possibilities by the size of the kernel on $M$. Hence $[S:M]=2$ by noncyclicity of $S$. Pick an involution $s$ outside $M$ by rank. Its difference $c$ must be outside the index-two subgroup just described, hence generates $M$. Since $s^y=sc$ is also an involution, $s$ inverts $c$. This gives dihedral $S$ and finishes the theorem.

## 8. Scope and arithmetic

Every finite-group operation uses only tables of bounded subgroups, automorphisms, quotients or semidirect products as in [Paired](Paired.md). The maximum in §2 is tested on pairs of conjugacy blocks of the input. The map spaces in §§4–6 have dimension at most the square of the ambient group order. Coprime generation on the odd subgroups uses the finite Sylow argument in Blocks. Solvability in §6.4 follows from solvability of odd sections of the input, for which [B4 catalogue parity](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/CatalogueParity.md) suffices under $K_C(G)$. The fusion and complement inductions concern bounded tables and their subgroup lists. No step calls the classification for a new ambient simple group. The [finite replay](paired.mjs) checks the odd-part conjugator on binary spaces through rank three, the exponent bound on 416 prime-power parameters, the seven-letter centralizers and the incompatible torus pairs at six prime fields.

## 9. A crossing must occur when the centre is odd

Here is the complementary argument, independent of §§1–7. Suppose no factor involution fixes a second block. Then any two commuting factor involutions belong to the same block. If any conjugate of a factor involution lies in $N_i$, it belongs to a factor of $i$ by the same uniqueness of the fixed block.

Call $w=xy$ with $x\in A,y\in B$ both involutions a full product in $i$. The displayed pair is unique, by the odd central intersection and projection onto the simple coordinates. Indeed two involutions with the same simple coordinate differ by a central element of square one. A full product cannot be a factor involution since it lies in $N_i$ and has both simple coordinates nontrivial.

First, involutions $a\in A,b\in K$ from different blocks have product of odd order. Otherwise if $|ab|=2d$ put $w=(ab)^d$. It commutes with both and $aw,bw$ are factor involutions by the dihedral calculation of Blocks §6. Since $w$ fixes both blocks, $aw,bw$ belong to $i,j$ respectively. Thus $w$ is a full product in both blocks. Indeed any product of two involutions in one factor that is an involution would fix just one block.

Choose another involution $c\ne a$ in $A$ commuting with $a$. To see existence, in a Sylow 2-subgroup containing $a$ use a central involution different from $a$ if available, otherwise use the rank hypothesis and centrality of $a$. Then $c$ commutes with $w$ but $cw$ is a full product in $i$. The involutions $c,b$ are not conjugate inside $C_G(w)$, since $bw$ is a factor involution whereas $cw$ is not. Thus $cb$ has even order and its midpoint involution $v$ is again a full product in both $i,j$, now with $c,b$ as the corresponding first entries. It commutes with $w$. As both products in $j$ have first entry $b$, the involution $vw$ would lie in $L$ and fix $i$ unless $v=w$. Equality is impossible by the different entries in $A$. This proves oddness.

No full product can belong to two blocks. Otherwise repeat the choice of $c$ with the first entry from one block and use the first entry from the other. Their odd product conjugates one to the other in the centralizer of the full product, giving the same contradiction.

It follows that the full centralizer of each full product $w=xy$ of $i$ lies in $N_i$. Indeed if a factor involution $b$ of another block $j$ centralizes $w$, the odd product $xb$ shows that $wb$ is a factor involution, conjugate to $wx$. It commutes with $b$, so belongs to $j$. Hence $w$ would be either a factor involution or a full product in $j$, both impossible. Consequently every conjugation centralizing $w$ takes $x$ to a factor involution of $i$, proving the assertion.

In fact $w$ fixes just $i$. If it fixes $j$ it cannot preserve a factor there, since that would supply a commuting factor involution by parity. Thus it swaps $K,L$ and the diagonal $\{kk^w:k\in K\}$ lies in $C_G(w)\le N_i$. By perfectness this diagonal preserves $A,B$ individually. For any involution $b\in K$ the element $bb^w$ is a full product of $j$ preserving $A$, impossible by the same fixed involution argument.

Finally take a full product $w$ of $i$ and a factor involution $b$ of another block $j$. They are not conjugate, so $wb$ has even order. Its midpoint involution $v$ fixes both blocks by the centralizer properties. If $bv$ is conjugate to $b$ then $bv$ is a factor involution in $j$ and $v$ is a factor involution or a full product of $j$, impossible. Otherwise $wv$ is a factor involution of $i$. In the expression $v=w(wv)$ it commutes with $w$, so multiplying it into the corresponding coordinate of $w$ shows that $v$ is a factor involution or full product of $i$. This is equally impossible.

Thus for odd centre a crossing exists. In combination with §§1–7 the dihedral conclusion is unconditional within the two-factor hypotheses of this note.

## 10. Eliminating the dihedral possibilities

We now finish the odd-centre case. By §§1–9 a crossing occurs and the quotient of each factor by its odd centre is a simple table with dihedral Sylow 2-subgroups. By the catalogue calculation in [Quaternion §§3–6](Quaternion.md) and [Sporadic](Sporadic.md), including the small alternating isomorphisms in [B3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/psl2-alternating.mjs), this quotient is $A_7$ or $\operatorname{PSL}_2(q)$ for odd $q\ge5$.

Retain the crossing with the largest intersections. In the non-elementary case $P_A$ is cyclic of index two in a dihedral Sylow of $A$ by §3. In the elementary case $|P_A|=2$ by §§4–6. In both cases its action on $K$ embeds $P_A$ into the **outer** automorphism group of $K/Z(K)$. Otherwise its unique involution $a$ would act as an inner automorphism on that quotient. Its action is nontrivial by attachment and perfectness. Lift the inducing involution to an involution $v\in K$, possible by odd centre. It induces the same action on $K$ by perfectness. Thus $v$ normalizes $S_K$, so belongs to $S_K$. It is fixed by $a$, hence lies in $P_K$ by (1). But the unique involution of $P_K$ is central in $S_K$. Indeed it is fixed by $a$, and there is a nonidentity central involution fixed by $a$ by parity. This contradicts (1) since $P_K<S_K$.

We give the automorphism details needed here.

**Degree seven.** Every automorphism of $A_7$ is induced by a permutation of its letters. Single and double three-cycles have centralizer orders 36 and 9 in $A_7$, by direct counting. Thus the cyclic groups supported on three letters are permuted. Two different supports are disjoint exactly when the cyclic groups commute, and intersect in two letters exactly when they have a common disjoint triple. In the graph joining triples meeting in two letters, the cliques of size five are precisely the triples containing a given pair. Indeed starting with two triples on four letters, any other triple adjacent to both contains the common pair or is inside those four letters. In the latter case no triple extending the common pair by a new fifth letter is adjacent to it. Thus the only larger cliques come from a common pair. Intersections of these five-element families detect when two pairs share a letter. Among such pairwise intersecting pairs the six-element families are precisely the stars at one letter, since without a common letter the family lies in a triangle. This reconstructs the permutation on seven letters and hence on the original triples. The action of $A_7$ on triples is faithful, so the automorphism agrees everywhere with that conjugation. In particular the outer group has order at most two.

This excludes non-elementary $P_A$. If $|P_A|=2$, the involution $a$ induces conjugation by an odd permutation of order two since the action by the full symmetric group is faithful. This permutation is either a transposition or three disjoint transpositions. Its centralizer in $A_7$ contains a four, using the other five letters or the even products of the three transpositions, respectively. This is impossible. The fixed group in $K$ maps onto the fixed group modulo $Z(K)$ by parity in each odd fibre. Yet $C_K(a)\le U_K$ by attachment and its 2-part is only two.

**Projective line.** For $q=p^f$ the automorphism group of $\operatorname{PSL}_2(q)$ is induced by projective semilinear transformations. Indeed a Sylow $p$-subgroup is the translation group by the order $q(q^2-1)/2$. It fixes just the point at infinity on the projective line. Its normalizer is the point stabilizer since the latter acts by affine maps. Thus the Sylow subgroups themselves give this faithful permutation representation on the line, and any automorphism is induced by a normalizing permutation. Projective linear transformations normalize the group by the determinant-square description. They are transitive on ordered triples of different points, by choosing two basis lines and scaling their vectors to make the third their sum. After their use a normalizing permutation fixes infinity, zero and one. It normalizes the translations, so is additive. It normalizes the two-point stabilizer, the maps $x\mapsto s^2x$, hence preserves multiplication by every square, by evaluating first at one. Every field element is a sum of two squares by the size $(q+1)/2$ of the square set. Additivity now gives multiplication on the whole field. The field automorphisms are the powers of Frobenius since a generator of the multiplicative group generates the field and has the $f$ distinct Frobenius conjugates as roots of its minimal polynomial. The projective semilinear action is faithful by fixing the three distinguished points. In particular the outer group has exponent dividing $\operatorname{lcm}(2,f)$ since the field maps preserve the determinant square class.

If $P_A$ is non-elementary its order is the 2-part of $q(q^2-1)/4$, at least four. When $f$ is odd this contradicts the exponent bound. When $f=2^h f_0$ with $h\ge1$ and $f_0$ odd, successive squaring from the odd number $p^{f_0}$ gives $2^{h+2}\mid q-1$, since the first square is one modulo eight and each further square supplies another factor two. Thus $2^{h+1}$ divides $|P_A|$, again impossible.

It remains to exclude $|P_A|=2$. Write $a,b,k,l$ for the unique involutions in $P_A,P_B,P_K,P_L$. The common diagonal of §4 gives
$$
                               ab=kl .                       \tag{6}
$$
The actions of $a,b$ on the simple quotient of $K$ are outer involutions, each with fixed subgroup of 2-part at most two by the preceding fixed-fibre argument.

Neither action can have a field part. Otherwise $q=t^2$, the field part is $\sigma:x\mapsto x^t$, and its semilinear representative $M\sigma$ satisfies $M M^\sigma=\lambda I$ with $\lambda^\sigma=\lambda$. Scale $M$ using the surjective norm to arrange $\lambda=1$. This semilinear involution has a basis of fixed vectors. Indeed for any vector $v$, both $v+(M\sigma)v$ and $c(v-(M\sigma)v)$ are fixed for a nonzero $c$ with $c^\sigma=-c$, so the fixed vectors span over the large field. Thus the automorphism is projectively conjugate to the field map, and its fixed group contains $\operatorname{PSL}_2(t)$. This has a four for every odd $t\ge3$ by the quaternion matrices of [Quaternion §4](Quaternion.md) and central projection. This is the required contradiction.

Represent the action of $a$ by a projective involution with matrix $M$ of nonsquare determinant. Then $M$ is nonscalar with $M^2=\lambda I$ and determinant $-\lambda$ by the quadratic matrix identity. Consider the cyclic projective torus
$$
                T=\mathbb F_q[M]^\times/\mathbb F_q^\times .
$$
If $\lambda$ is square it is the split torus of order $q-1$, and $-1$ is nonsquare. Otherwise it has order $q+1$ by the quadratic extension and $-1$ is square. In both cases the torus has 2-part exactly two. It contains the nonsquare class of $M$, so $D_a=T\cap\operatorname{PSL}_2(q)$ has odd order $(q-1)/2$ or $(q+1)/2$, at least three in these cases. The action of $a$ fixes $D_a$ pointwise.

The involution $\bar k$ in the simple quotient commutes projectively with $M$. Any representative must send $M$ to $M$ or $-M$ under conjugation by comparing squares. The first case would put $\bar k$ in $D_a$, since the commuting algebra of a nonscalar quadratic matrix is the span of $1,M$ by a cyclic vector basis. The second case acts by inversion on the projective torus, since $(u+vM)(u-vM)$ is scalar. Thus $\bar k$ inverts $D_a$. By (6) the action of $b$ on $D_a$ is inversion as well.

Lift $D_a$ to its preimage inside $C_K(a)$, which maps onto it by odd fibres. Since $C_K(a)$ preserves $B$ and $b$ normalizes $K$, the commutators of these lifts with $b$ lie in $K\cap B$. Their images cover $D_a$ by odd order. Exchanging $a,b$ gives a nontrivial odd torus subgroup $D_b$ inverted by $a$, covered by images from $K\cap A$. Thus $D_a,D_b$ commute in the simple quotient. But $C_{\operatorname{PSL}_2(q)}(D_a)=D_a$. Indeed a representative of a nonidentity odd projective element there has nonzero trace, as trace zero would give square scalar. A projectively commuting representative therefore commutes literally, by the trace, so belongs to the same quadratic algebra. This implies $D_b\le D_a$, impossible since $a$ fixes $D_a$ and inverts $D_b$.

**Conclusion.** Under the component selection hypotheses, a universal component of rank at least two and odd centre cannot have a commuting conjugate. Larger blocks were excluded in [SharedCentres](SharedCentres.md), and §§1–10 exclude pairs. The argument uses no classification of automorphisms beyond the elementary calculations just given. The automorphism comparison, finite field actions, conjugators and signed matrices are all bounded finite-table calculations as in §8.
