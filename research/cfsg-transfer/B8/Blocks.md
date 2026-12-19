# Elimination of the other blocks at full elementary 3-rank

**Theorem.** Assume the hypotheses of [Saturated](Saturated.md), in particular an extraspecial $\mathrm{GF}(2)$ witness of width $w=e_3\ge5$. Then
$$

## 3. Weak closure and the possible block orbits

Use (1). The isolated-involution result of [B3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md) gives a commuting pair of distinct class members. Some such pair has product outside $\mathcal X$. Otherwise, for each pair $x,y$ the nonidentity action $\tau=\pi_x(y)$ would have moved space $W$ with no nonzero singular vector. Such a vector would give a noncentral involution $y^{-1}y^a$ in $Q_x$ with $a\in Q_x$, hence a second class member there by the product condition. The norm on $W$ is linear, so $W$ would be a line of norm one. The argument of [Fusion §4](Fusion.md) would then give an abelian subgroup of $Q_x$ projecting to dimension $2w-2>w$. The sign required in both directions there is nonzero by the norm on the moved line.

Fix now $x,y$ with $xy\notin\mathcal X$. Use the notation of §1, $W=(\tau-I)V$, $F=W^\perp$, $r=\dim W$, and $r'$ in reverse. By the dimension-independent sign and intersection arguments of [Unitary §1](Unitary.md),
$$
 \begin{gathered}
     q|_W=0,\qquad A_x/\langle x\rangle=F,\qquad
     P=C_\Gamma(\tau),\\
     |K|\le4,\qquad K\hookrightarrow W,\qquad
     \tau\in D,\qquad |D|=2^{1+2w-r'}/|K|,\qquad
     [D,D]\le\langle\tau\rangle .
 \end{gathered}                                                          \tag{2}
$$
The injection of $K$ is by projection and its image $X$ is $P$-invariant. The bound $|K|\le4$ follows because the discrepancy from the commutator lift on $W$ is a binary quadratic function equal to one on every nonzero vector of $X$.

The involution $\tau$ permutes the blocks. We first restrict these orbits.

* No fixed block has trivial action. Otherwise the independent factor there fixes $W$ pointwise and its product over such blocks is normal in $P$ with trivial 2-core, contradicting §1. In particular no singleton is fixed, since the moved space of a nontrivial involution there contains a norm-one vector.
* For a pair exchanged by $\tau$ the product of the independent factors contains the diagonal copy of one factor, transported via $\tau$. It centralizes $\tau$. The product of such diagonal groups over exchanged pairs is normal in $P$ with trivial 2-core. Each acts irreducibly on the corresponding part of $W$, the graph of the interchanging isometry. Thus $D$ centralizes all these factors, and $X$ must project onto each such moved summand to avoid §1. By its dimension and the independent actions, there is at most one exchanged pair, necessarily of singletons, and if present $X$ has dimension two on it.
* On a fixed unitary block of size $k$ a nontrivial field part would make the fixed and moved space a nonsingular binary alternating space of dimension $k$ as in UnitRanks §3. Here $k$ is even and at least four. Its full symplectic group extended linearly is the centralizer inside the independent factor. These groups over the indicated blocks form a normal product in $P$ with trivial 2-core. Their irreducible moved spaces have dimension above two, so $X$ projects to zero there. Section 1 again gives a contradiction.

All other blocks are fixed with nonidentity action, linear in the unitary case. For one such block write $W_i,F_i$ for its moved and fixed spaces, and $L_i=F_i/W_i$. Use the binary orthogonal or four-element unitary field respectively. In the orthogonal case write $s=\dim W_i$, even, so $\dim L_i=2(k-s)$. In the unitary case write $s=\dim_{\mathbf F_4} W_i$, so $\dim_{\mathbf F_4} L_i=k-2s$. On the first factor the centralizer contains independently the symplectic group of the alternating form $d$ or the full unitary group of the Hermitian form $d_4$ induced by $\tau-I$ as in [Fusion §2](Fusion.md). On the second it contains independently $\Omega(L_i)$ or $U(L_i)$ respectively. These extensions act contragrediently on a chosen dual to $W_i$ in the first case, or on the complement alone in the second. The orthogonal contragredient extensions are even by doubling the difference rank. The orthogonal complement is a sum of $k-s$ anisotropic planes by the sign rule, so when nonzero its indicated group acts irreducibly by independent rotations and swaps. All other nonzero actions indicated here are irreducible by symplectic bases or coordinate rotations and permutations.

It follows from §1 applied to $W$ and $F/W$ that $D$ acts trivially on both. Since every fixed block has nonzero moved space, $D$ preserves each fixed block and has no unitary field part there. On an exchanged singleton pair its restriction is trivial or the interchange $\tau$ there. Indeed the centralizer in the full monomial group of this pair, identifying the coordinates via $\tau$, is the diagonal $S_3$ times the interchange, and the action on the moved diagonal plane detects the $S_3$.

## 4. The centralizer radicals

At a fixed block use the splitting $W_i,L_i,W_i^\vee$ by a totally singular or totally isotropic dual. The action of $D$ on the block lies in the group of upper unitriangular matrices in these three blocks, with identities on the diagonal. There is a homomorphism from this group to the additive matrix space $\operatorname{Hom}(L_i,W_i)$ given by the upper middle entry $A$. Its kernel $Z_i$ consists of the top-right shears, alternating binary matrices in the orthogonal case and Hermitian matrices in the unitary case. In the orthogonal case the middle-right entry is the adjoint $A^\dagger$ defined by the polar form of $L_i$ and duality between the outer blocks. In the unitary case it is the conjugate transpose in orthonormal coordinates as in UnitRanks §4. In either case the commutator on two parameters has top-right block
$$
                        AB^\dagger+BA^\dagger.                             \tag{3}
$$
These assertions follow by multiplying the block matrices and imposing preservation of the form. In particular for $A=0$ the binary shear $T$ must satisfy $u^{\mathsf T}Tu=0$ for every dual vector $u$, exactly the alternating condition.

Suppose $L_i\ne0$. The image of $D$ in this matrix space is invariant under the independent groups above and hence zero or everything. In the binary case the transvections in the first factor, minus the identity, isolate each row in its symplectic partner position. Transitivity on nonzero first-factor vectors and irreducibility on $L_i^*$ give the full matrix space from one nonzero row. In the unitary case independent rotations on rows and columns isolate a nonzero entry and allow every scalar there, and permutations give the rest.

If the image is full, the subgroup of $D$ supported on this block alone also has full image. Indeed commuting an element with a member of an independent centralizer factor gives an element of $D$ supported there, since $D$ preserves the block. Some such commutator has nonzero matrix parameter by the nontrivial irreducible action. The supported image is invariant under the same factors. Formula (3) then gives a nontrivial commutator supported on this block alone. For the binary case take two rows in different positions with a pair of dual vectors in $L_i$, giving an elementary alternating shear of rank two. For the unitary case use one row with two scalars having nonzero alternating trace pairing in a fixed column. By (2) the sole possible nonidentity commutator is $\tau$, which acts nontrivially on every orbit of blocks. Thus this requires just one block.

One unitary block is the claimed reduction. For one orthogonal block the rank-two commutator forces $s=2$, and then the full matrix image has size $2^{4w-8}$. Since its kernel contains $\tau$, this gives $|D|\ge2^{4w-7}>2^{2w-1}$, impossible by (2) and the positive even reversed rank. The reversed rank is even by the nonsingular alternating form induced on its totally singular moved space.

We may therefore suppose the matrix image is zero on every fixed block, so $D$ is contained in the product of the $Z_i$ and the possible singleton interchange. Any nonzero $L_i$ now supplies an odd rotation on that complement alone, fixing $W$ and centralizing $D$, contrary to §1. Thus every $L_i$ vanishes. A fixed unitary block is also impossible. Here $k=2s\ge4$, and its scalar rotation centralizes every linear shear on it. The projection of $X$ to $W_i$ vanishes by irreducibility and dimension, so this rotation contradicts §1 as well.

## 5. Full moved dimensions in the orthogonal blocks

Only fixed orthogonal blocks with $k=s$ even and at least four, and possibly one exchanged singleton pair, can remain. The group $D$ is elementary abelian, since each $Z_i$ is and the possible interchange commutes with them. In particular $A_y$ is abelian, since its commutators are in $\langle y\rangle$ and map injectively there by weak closure. The full reversed fixed space $F'$ is therefore totally polar-isotropic. It has dimension $2w-r'\ge w$, forcing $r'=w$. Thus
$$
                        \dim D=1+w-\dim X .                               \tag{4}
$$

For each fixed block take $J$ the nonsingular alternating matrix of the form $d$ on $W_i$. Its $\tau$-shear is $J^{-1}$ in dual bases. Some matrix $T$ in the projection of $D$ to $Z_i$ is not scalar times $J^{-1}$. Otherwise an odd-order member of the independent symplectic group would fix $X$ pointwise and centralize $D$. Here $X$ has zero projection on that irreducible moved space by dimension. For $h\in W_i$ apply the independent symplectic transvection $I+hh^{\mathsf T}J$ by congruence to $T$ and add $T$. The result in $D$, supported on this block alone, is
$$
                             h\wedge TJh .
$$
The quadratic term vanishes by alternation. There is an $h$ for which these two vectors are independent, since a binary linear map preserving every line or killing it is scalar, as seen by testing sums of basis vectors. They are perpendicular under $J$, again by alternation. The symplectic group carries such a pair to every independent perpendicular pair by extending symplectic bases.

Their wedges span a subspace of dimension at least $\binom{k}{2}-1$. In a symplectic basis $e_i,f_i$ all basis wedges except $e_i\wedge f_i$ occur directly. Sums of two of the missing wedges follow by expanding $(e_i+e_j)\wedge(f_i+f_j)$ and subtracting the cross terms. Thus the contribution supported on each block is at least $k+1$ dimensions, with strict inequality for $k\ge6$.

Without an exchanged pair these independent contributions exceed $w+1$ unless there is a single block of size four, excluded by $w\ge5$. With such a pair, $\dim X=2$ and $\tau$ contributes at least one more dimension outside the supported orthogonal contributions. If $b$ denotes the number of fixed orthogonal blocks, now positive since $w\ge5$, the total is at least $(w-2)+b+1>w-1$. Both bounds contradict (4).

The only remaining case is a single unitary block. The table in Saturated gives $U_w(2)\le\Gamma\le\Gamma U_w(2)$. Applying [UnitGraph](UnitGraph.md) yields the claimed group and forces $3\nmid w+2$ by its exact determinant condition. This proves the theorem.

The block steps use finite-dimensional kernels, invariant subspaces and explicit commutators. In particular independent subgroup products are only taken on disjoint support blocks of a finite vector space. The rank estimates in §5 are direct wedge-basis counts, also checked for small sizes in [saturated_checks.py](saturated_checks.py).
                      3\nmid w+2,\qquad G\simeq PSU_{w+2}(2).
$$
The result gives $C(G)$ with tag 2 and index $(1,w+1,2,1)$ by [UnitGraph](UnitGraph.md). Here the action assumption of that recognition theorem will be **derived**. The proof uses [Mutual](Mutual.md), [Orthogonal](Orthogonal.md), and the independent factors and block bounds of Saturated.

Write $\mathcal X=x^G$ where $M=C_G(x)$, $Q=Q_x$, $V=V_x$, $\Gamma=\Gamma_x$. All local notation transports to other points of the class. A block of size $k$ has binary dimension $2k$. We call its independent subgroup from the middle column of the table in Saturated its factor.

## 1. Two elementary observations for block arguments

In a direct sum of subspaces permuted by a group, suppose an independent subgroup on each subspace acts irreducibly and nontrivially there. Any invariant subspace is a sum of the indicated subspaces. Indeed a nonzero projection gives, by subtracting a suitable transform, a nonzero vector supported on that summand alone. Its translates span the summand. In particular the sum on each orbit of summands is irreducible. A normal 2-subgroup of a group acting this way fixes the entire sum pointwise by parity on fixed vectors in each irreducible summand of the action. We will apply this also to subquotients of a flag.

The following obstruction will be used twice. For distinct commuting $x,y\in\mathcal X$ put
$$
 C=C_G(x,y),\quad A_x=C_{Q_x}(y),\quad A_y=C_{Q_y}(x),\quad
 K=Q_x\cap Q_y,\quad D=\pi_x(A_y),\quad P=\pi_x(C).
$$
Then $K=A_x\cap A_y$ is elementary by the different centers, $D$ is a normal 2-subgroup of $P$, and $K$ is normal in $C$. Suppose $P$ contains a nonidentity odd-order element centralizing $D$ and fixing the image of $K$ in $V_x$ pointwise. Replacing it by a prime-order power, choose an odd-order lift in $C$ by the Sylow theorem in the inverse image. This lift fixes $K$ pointwise, since any kernel in $K$ on projection is in $\langle x\rangle$ and a fixed vector has at most two lifts. It fixes $A_y/K$ pointwise by its action on $D$. Thus it acts trivially on $A_y$ since on each coset it acts by translation by an element of $K$ and has odd order. At $y$ its action fixes the image of $A_y$ pointwise. In the membership case $x\in Q_y$ this is a hyperplane in $V_y$. Otherwise it is a subspace of codimension at most one in the fixed space $F'$ of $\pi_y(x)$ by [Fusion §1](Fusion.md). In the latter case the odd-order action preserves $F'$ and hence fixes all of $F'$ pointwise by the codimension bound. Since $(F')^\perp\le F'$, it is trivial on $V_y/F'$ by duality, hence trivial everywhere by odd order. The hyperplane case follows at once by the same codimension argument. This contradicts the 2-group kernel $Q_y$. We conclude that **no such odd-order element exists**.

Whenever a product of independent groups is normal in $P$ and has trivial 2-core, $D$ centralizes it. Indeed the commutator lies in the intersection, a normal 2-subgroup of that product. In using this observation it suffices that conjugation in $P$ permute the indicated groups, even when it permutes their support blocks.

## 2. A second class member inside the core

Suppose $y\in Q_x\cap\mathcal X-\{x\}$. Then $x\in Q_y$ by Mutual. Put $v=y\langle x\rangle\ne0$, $X=K/\langle x\rangle$, $k_0=\log_2|K|$. The group $P$ is $\Gamma_v$, $X$ is totally singular and invariant under $P$, and $D$ is elementary of rank $2w-k_0$ acting on $X$ by **all** additions of multiples of $v$ as in Mutual (1)–(2).

No block projection $v_i$ can vanish. Otherwise the corresponding factor fixes $X$ pointwise. Indeed a nonzero projection of $X$ to this block would give a nonzero invariant part supported there by subtracting a transform and using irreducibility, hence the whole nonsingular block. Each factor is irreducible by independent coordinate rotations and permutations, including the singleton case. The product of factors on zero projections is normal in $P$ with trivial 2-core, so is centralized by $D$. An odd rotation contradicts §1.

Next consider a nonsingular projection $v_i$ in a block of size $k\ge3$.

* In the unitary row, the full $U_{k-1}(2)$ on its Hermitian perpendicular fixes $X$ pointwise by the same invariant-subspace argument. It is an independent subgroup and its product over such blocks is normal in $P$, with trivial 2-core.
* In the orthogonal row, $\Omega(V_i)_{v_i}$ induces the whole symplectic group on the binary space $v_i^\perp/\langle v_i\rangle$ with trivial kernel. Indeed each nonzero vector there has a unique norm-one lift $a$, and $s_a s_{v_i}$ induces the corresponding symplectic transvection. The possible kernel in the full orthogonal group has order two generated by the odd symmetry $s_{v_i}$, as in [Tori §4](Tori.md). The symplectic group is irreducible, giving trivial 2-core. This subgroup also fixes $X$ pointwise. Every difference of a vector of $X$ from a transform is in $X\cap V_i$ and in $v_i^\perp$. A nonzero such difference projects nontrivially since $v_i$ is nonsingular. The resulting invariant totally polar-isotropic subspace downstairs cannot be the whole nonsingular space. Again the product of these independent groups is normal in $P$.

In each case an odd-order member gives the forbidden element of §1. Thus all nonsingleton blocks have nonzero singular projection.

For such a projection take a hyperbolic pair through $v_i$ and its complement $L_i$. Use Hermitian coordinates in the unitary case and binary coordinates otherwise. The group induced on $L_i$ as the quotient of the perpendicular by the indicated line contains independently $U_{k-2}(2)$ or $\Omega(L_i)$ respectively. Each acts irreducibly over the binary field. For the orthogonal complement, of dimension $2k-2\ge4$, the elementary kernels at nonzero singular vectors have fixed spaces equal to their respective lines. The fixed-line and spanning argument of [Orthogonal §1](Orthogonal.md) applies since even a minus four-space has a hyperbolic pair. The unitary complement has positive dimension and admits independent phases and permutations. Thus $D$ acts trivially on the direct sums of these residual spaces by §1. In particular it preserves each corresponding block since these spaces are nonzero. Its restriction is in the stabilizer kernel, as it fixes $v_i$, and any unitary field part is excluded by its trivial action on $L_i$.

In the unitary case the kernel is the group $R$ of [UnitRanks §2](UnitRanks.md) with parameter $b\in L_i$ and a central bit. The projection of $D$ to the $b$ parameters is invariant under the whole independent $U_{k-2}(2)$, so it is zero or full. Full is impossible by the nonsingular trace commutator, since $D$ is elementary. Thus $D$ acts on this block in the order-two central subgroup of $R$. Also $X$ has zero component along $L_i$ in the chosen hyperbolic splitting, by subtracting transforms under the independent unitary group as above. A nonidentity odd rotation on $L_i$ now centralizes $D$ and fixes $X$, contradicting §1.

In an orthogonal block $D$ acts by the elementary kernel $n_b$ of Width §2. The projection of $X$ lies in $\langle v_i\rangle$. Indeed the independent action on $L_i$ rules out any component there as above, and a nonzero coefficient at the dual of $v_i$ would introduce such a component under $n_b$ with $b\ne0$. Since $D$ fixes this projection pointwise and $v_i\ne0$, no nontrivial addition by $v$ on $X$ can occur. Thus if there is even one orthogonal block, $X=\langle v\rangle$ and $k_0=2$ by Mutual (2).

Let $m$ be the number of singletons and $b$ the number of orthogonal blocks. On the singletons the stabilizer of the nonzero coordinates of $v$ embeds in $C_2^m\rtimes S_m$ by choosing bases beginning with those coordinates. An elementary subgroup of this group has rank at most $m$. Indeed if the permutation image has $o$ orbits, its rank is at most the sum of the binary logarithms of the orbit sizes, since a transitive elementary abelian permutation group is regular on passing to its faithful image. This sum is at most $m-o$, and the kernel consists of flips constant on each orbit, of rank at most $o$. Thus
$$
                    2w-k_0=\operatorname{rank}D
                      \le m+\sum_i (2k_i-2)=2w-m-2b ,
$$
where the sum is over orthogonal blocks. If $b>0$ we get $m+2b\le2$, giving a single orthogonal block with no others. This is excluded by Orthogonal, since at $w=5$ the sign is minus.

If $b=0$, all positions are singletons. Then $w$ is even since $v$ is singular with every coordinate nonzero, so $w\ge6$. The preceding rank bound gives $k_0\ge w$, while total singularity gives $k_0\le w+1$. The permutation rank of $D$ is at most $w/2$, since $\log_2 s\le s/2$ on orbit sizes $s$ which are powers of two. The kernel of flips therefore has rank at least $w/2-1\ge2$. Every flip on a proper subset acts trivially on $X$, because any nonzero difference would equal $v$ with full support. A binary subspace of flips of rank at least two is generated by the flips of proper support, since only the single all-position flip could be missing. Consequently $D$ induces rank at most $w/2$ on $X$, contrary to $k_0-2\ge w-2$ in Mutual (2). This proves
$$
                              \mathcal X\cap Q_x=\{x\}.                    \tag{1}
$$
