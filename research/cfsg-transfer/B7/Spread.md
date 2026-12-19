# The center action and the class-two case in the exceptional odd-prime clause

Use [ClauseB.md](ClauseB.md) with the uniqueness hypothesis of [B7, §4](B7.md). Write $A=\Omega_1(Z(Q))$ and $k=\dim_{\mathbf F_2}A$. We prove

**Theorem.** If $Q$ has nilpotence class at most two, then the plane $U=P\cap L$ acts nontrivially on $A$.

There is no restriction on the order or exponent of $Q$. Noncentral involutions are allowed here. The proof uses the full family of conjugates of $A$.

## 1. A common prime cannot occur

For a conjugate $D=A^g$ put $M_D=M^g$ and $Q_D=Q^g$. This is well-defined since $N_G(A)=M$ by maximality among 2-locals. If $D\ne A$ and $[A,D]=1$, then
$$
                              p\nmid |M\cap M_D|.                       \tag{1}
$$
For this assertion no class-two or centralizer assumption on $Q$ is needed.

Indeed if a common subgroup of order $p$ exists, we can conjugate by $M$ to put it at $P_0$ by the exceptional intersection calculation in [ClauseB.md, §4](ClauseB.md). That calculation also shows that $g$ may then be taken in $N_G(P_0)$, hence in $L$ since $N_G(P_0)=B L$ with $B\le M$. The orbit $A^L$ is the projective line for $L\cong\mathrm{PSL}_2(p^2)$, because $N_L(A)=L\cap M=N_L(U)$ is its point stabilizer. By double transitivity all distinct members commute. Their product is a nontrivial elementary abelian 2-group normalized by $L$. Its normalizer is a 2-local intersecting $M$ in at least the plane $U$, so lies in $M$ by uniqueness. This would put $L\le M$, impossible.

## 2. Consequences of trivial action on the center

Assume now that $Q$ has class at most two and $U$ centralizes $A$. The same is then true of $Z(Q)$ by the odd-order action argument on abelian groups in [Abelian.md, §2](Abelian.md). We have
$$
            C_G(a)\le M\quad(1\ne a\in A),\qquad
            A\cap D=1\quad(D\ne A).                                   \tag{2}
$$
Indeed each centralizer is a 2-local containing $U$. If $a$ were shared with $D$, its centralizer would lie in $M\cap M_D$ and contain $U$, impossible by ClauseB.md, §4. Thus a nonidentity member of any conjugate determines it uniquely. We have $k\ge3$ since $P_0$ acts fixed-point-freely on $A$.

Consider
$$
                       V_1=\Omega_1(Q/Z(Q)).
$$
This is a binary space since $Q$ has class at most two. The action of $M$ on it factors through $M/Q$. The subgroup $U$ acts nontrivially. Otherwise it would act trivially on $Q/Z(Q)$ by odd order, and since it centralizes $Z(Q)$ the central difference $x^{-1}x^u$ would be $u$-fixed for each $x\in Q,u\in U$. Its odd power would be one, so $U$ would centralize $Q$, impossible. Also $P_0$ acts fixed-point-freely on $V_1$ by counting fixed representatives of invariant cosets.

Let $S\in\mathrm{Syl}_2(M)$, $T=S/Q$ and $b=\log_2|T|$. By the weight argument of [Abelian.md, §2](Abelian.md), this time on $V_1$, every involution $\eta$ in the action group $M/Q$ satisfies
$$
          \operatorname{rank}_{V_1}(\eta-1)
                  \ge (p-1)^2 d/4>b+3,\qquad d=\operatorname{ord}_p(2).
                                                                         \tag{3}
$$
Only the plane $U$ and line $P_0$ are needed for this version of the bound. The complement $B$ identifies $M/Q$ with a group acting on $U$ by semilinear field maps with odd kernel. Each nonzero orbit of the square scalars on $U$-weights has size $(p^2-1)/2$ and at least $d$ weight dimensions per member by Frobenius and the fixed-point-free $P_0$-action.

## 3. Commuting conjugates lie in one another's 2-cores

Suppose $D\ne A$ and $[D,A]=1$. Then $D\le M$ and $A\le M_D$ by (2). Put $D_0=D\cap Q$. Since every elementary abelian section of a 2-subgroup of $M/Q$ has rank at most two, $\dim D_0\ge k-2\ge1$. We will prove
$$
                               D\le Q,\qquad A\le Q_D .                 \tag{4}
$$
It suffices to show the first assertion.

For each $1\ne c\in D_0$ we have
$$
                   C_Q(c)=N_Q(D)=C_Q(D_0)=:J,\qquad [Q:J]\le2^k.       \tag{5}
$$
Indeed (2) puts its centralizer in $M_D$. For $x\in N_Q(D)$ and $c'\in D_0$, $[x,c']$ lies in $D$ and also in $A$, since $Q$ has class at most two and $c'$ is an involution. Thus $x$ centralizes $D_0$. The index bound follows by mapping $x\in Q$ to $[x,c]\in A$, a homomorphism.

Suppose $a\in D-D_0$ and denote its image in $M/Q$ by $\eta$. On $D$ the group $J$ fixes $D_0$ pointwise and induces the identity on $D/D_0$, since $[D,J]\le D_0$. Thus its action is elementary abelian, given by maps $D/D_0\to D_0$. The action factors through a subgroup of $M_D/Q_D$ since $Q_D$ centralizes $D$. Its order is at most four by the cyclic subgroup of index at most two in a Sylow 2-subgroup of that quotient. Hence $[J:C_J(a)]\le4$. Projection to $V_1$ gives
$$
            (p-1)^2d/4\ \le\ \operatorname{rank}_{V_1}(\eta-1)
                    \ \le\ \log_2[Q:C_Q(a)]\ \le\ k+2.                 \tag{6}
$$
For the middle inequality use the image of $C_Q(a)$ intersected with the preimage of $V_1$. Its projection lies in the fixed space.

We need the following strict estimate, obtained by using the brackets in $Q$ in addition to the individual weights. Put $E=U\times P_0$. For each line $X$ of $U$, let $V_X$ denote the sum on $V_1$ of the weight spaces for $U$ with kernel exactly $X$. For each plane $F$ of $E$ with $F\cap U=X$ and $P_0\not\le F$, let $V_F$ denote the corresponding sum for $E$ with kernel exactly $F$. These subspaces are defined over the binary field by Frobenius invariance or by the averaging projectors below. We have
$$
             V_X=\bigoplus_F V_F,\qquad
             \dim V_F=\frac{\dim V_X}{p-1}.                             \tag{7}
$$
Indeed fixing an $U$-weight up to scale with kernel $X$, the value on a generator of $P_0$ can be any nonzero scalar, giving $p-1$ possible kernels. Zero is excluded by fixed-point-freeness. All the kernels have equal multiplicity since $\mathbf F_p^\times$ acts by scalars on $U$ through $N_L(U)$ and centralizes $P_0$.

The same decompositions into kernels make sense on the abelian 2-group $Q/Z(Q)$. Here are details to account also for elements of order greater than two. For $D_1\le E$ use the projector averaging over $D_1$, with division by its odd order interpreted as an inverse modulo the exponent of $Q/Z(Q)$. Its image is the fixed subgroup of $D_1$. For a plane $F$ subtract the projector for $E$ from that for $F$. The differences are orthogonal idempotents, since averages for two distinct planes multiply to the average for $E$. Together with the average for $E$ they sum to the identity. This follows by counting the planes containing any given nonidentity element, namely $p+1$ out of $p^2+p+1$. Use the same argument for $U$ with its lines. The average over $P_0$ is zero by fixed-coset lifting. Hence these give the asserted decompositions and restrict to the specified ones on $V_1$.

Commutation in $Q$ gives a biadditive pairing on $Q/Z(Q)$ into $Z(Q)$ with zero radical. A pairing having one entry in $V_1$ takes values in $A$. Different $U$-directions pair trivially, including the trivial part against any nontrivial direction. In fact averaging over a line of $U$ can be moved from one entry to the other since $U$ fixes the values. On the other hand, two entries in the **same** plane component for $E$ pair trivially when its plane $F$ does not contain $P_0$. The result is fixed by $F$, whose projection to $P_0$ is onto. Since $U$ acts trivially on the values and $P_0$ fixes nothing nontrivial in $Z(Q)$, the result is trivial.

Now $D_0$ embeds into $V_1$ by (2). At least one of its projections to some $V_X$ is nonzero. Otherwise $U$ would centralize its image, and then each $c\in D_0$ would itself be fixed, by the central difference argument in §2. This puts $U\le C_G(c)\le M_D$ for $c\ne1$, contrary to (1).

Choose a nonzero such projection. By zero radical and orthogonality of different $U$-directions, some element of the corresponding $X$-component of $Q/Z(Q)$ pairs nontrivially with some $c\in D_0$. By decomposing choose this element in a single plane component $F$ from (7). By (5) its pairing with $D_0$ has trivial kernel. Yet it pairs trivially with $V_F$ and with all directions other than $X$. Thus projection of $D_0$ onto the sum of the $V_{F'}$ in $V_X$ with $F'\ne F$ must be injective. We obtain
$$
                       \dim V_X\ \ge\ \frac{p-1}{p-2}(k-2).             \tag{8}
$$

The orbit of $X$ under the square scalars has $(p+1)/2$ members of the same dimension. This follows from the stabilizer $\mathbf F_p^\times$. If $\eta$ acts on $U$ by a field scalar it is $-1$, since the semilinear image has odd kernel. It exchanges the nonzero weights in opposite pairs on each direction. Thus its difference has rank half the dimension on each of at least three directions, in total at least $\dim V_X$. Otherwise $\eta$ acts by a nonscalar involution on the two-dimensional prime-field space $U$, and fixes at most two lines by its two eigenspaces. It must swap at least one of the indicated directions with another, so again its difference has rank at least $\dim V_X$ on the sum of the two exchanged spaces. Conjugation on $V_1$ may be computed with the lift in $B$, so it indeed permutes the weight components by this action.

But (6) implies $k>4p-6$. For $p=5$ it gives $k\ge14$, and $k$ is divisible by $d=4$ since the nontrivial $P_0$-characters come in Frobenius orbits of that size. For $p\ge7$ the estimate $3(p-1)^2/4-2>4p-6$ suffices. Now (8) gives
$$
          \operatorname{rank}_{V_1}(\eta-1)
             \ \ge\ \frac{p-1}{p-2}(k-2)\ >\ k+2 ,
$$
contradicting (6). This proves (4).

## 4. A full spread would force a common prime

Suppose $D$ and $D'$ are two distinct conjugates of $A$, different from $A$ itself, each commuting with $A$. Both are in $Q$ by (4). We prove that they commute with one another.

If not, their commutator pairing into $A$ is nontrivial. For $x\in D'$ acting nontrivially on $D$, no nonidentity element of $D$ is fixed by $x$ by (5). Hence $d\mapsto[d,x]$ from $D$ to $A$ is an isomorphism of binary spaces of dimension $k$. In particular no nonidentity element of $D$ centralizes $D'$. Reversing roles shows that every nonidentity element of $D'$ gives such an isomorphism.

Consider $V=A\oplus D$ as an elementary subgroup of $Q$. The action of $Q$ there fixes $A$ pointwise and adds to the first coordinate a linear map $X:D\to A$ of the second, by the commutator formula. Every nonzero such map is invertible by (5). The collection $\mathcal X$ of maps obtained is an additive group of order exactly $2^k$. Indeed evaluation at any fixed nonzero vector of $D$ is injective, and the subgroup $D'$ already realizes $2^k$ different maps.

Consequently $A$ and the $2^k$ translates of $D$ under $Q$ form a full spread of $V$. This means that their nonzero vectors partition $V-\{0\}$, by (2) and the count $(2^k+1)(2^k-1)=2^{2k}-1$. In particular these are all the conjugates of $A$ contained in $V$. By (4), $Q_D$ contains $A$ and normalizes $V$ too, acting by adding maps $A\to D$ in the opposite direction.

We check that $Q_D$ does not stabilize $A$. Otherwise $Q_D\le M$. Put $E_0=Q\cap Q_D$. Then $[Q:E_0]=[Q_D:E_0]\le 2^b$. If the image of $Q_D$ in $M/Q$ has an element $\gamma$ of order four, $(\gamma-1)^2$ vanishes on the subspace of $V_1$ obtained by projecting $E_0$ and intersecting with $V_1$. Indeed $Q_D$ has class at most two, so the repeated commutator on $E_0$ with a representative is trivial. This subspace has codimension at most $b$ by the index bound. But $(\gamma-1)^2=\gamma^2-1$ has rank greater than $b$ by (3). Thus the image has exponent at most two, so order at most four by the section bound in §2. Yet $E_0$ centralizes $D$, forcing $[Q:E_0]\ge|\mathcal X|=2^k>4$. This proves the check.

It follows that $\langle Q,Q_D\rangle$ is transitive on the spread, since $Q$ acts transitively on the complement of $A$ there. An element sending $A$ to $D$ conjugates $Q$ to $Q_D$ by the definition of $M_D,Q_D$. Hence there are $2^k$ maps in the opposite direction too. Each nonzero opposite map is invertible and the inverse of a member of $\mathcal X$. Indeed its graph, a translate of $A$, is distinct from $A,D$ and must be a translate of $D$ by the spread property. Equality of the graphs is exactly the inverse relation.

For each $0\ne X\in\mathcal X$ the product of an upper shear with parameter $X$, a lower shear with parameter $X^{-1}$ and the upper shear again acts as
$$
                      w_X:(a,d)\longmapsto (X d,X^{-1}a).
$$
It is realized by an element of $G$ interchanging $A,D$. The products $w_X w_{X_0}$ with $X_0$ fixed and nonzero therefore come from $M\cap M_D$. They act transitively on the nonzero vectors of $A$, since $X X_0^{-1}a$ runs over all nonzero values for fixed $a\ne0$ by the evaluation count. Hence $2^k-1$ divides $|M\cap M_D|$. But $p$ divides $2^k-1$ by the fixed-point-free action of $P_0$ on $A-\{0\}$. This contradicts (1), proving the asserted commutation.

## 5. Exclusion

For each $A$ take the set of its conjugates commuting with it, including $A$. We have proved that all members of this set commute pairwise. Thus two members have the same set, by applying the same result with either as initial member. The group they all generate is a nontrivial elementary abelian 2-group normalized by $M$ and by $M_D$ for any member $D$. Its normalizer must be $M$ by maximality. Therefore $M_D=M$, which contradicts (1) if $D\ne A$. We conclude that no two distinct conjugates commute as groups.

In fact $A\cap M_D=1$ for every $D\ne A$. Suppose $1\ne a$ belongs to this intersection. Then $C_D(a)\le M$ by (2) and has dimension at least $\lceil k/2\rceil$. If $k>4$ some nonidentity $c\in C_D(a)$ belongs to $Q$ by the rank bound on $M/Q$, and hence centralizes $A$. For $k=3,4$ the image of $M$ on $A$ has elementary 2-rank at most one by the irreducible cyclic normalizer argument of [CentralInvolutions.md, §4](CentralInvolutions.md), so again some nonidentity $c\in C_D(a)$ centralizes $A$. This puts $A\le M_D$ by (2), so some nonidentity element of $A$ belongs to $Q_D$ and likewise gives $D\le M$. Now $A,D$ normalize each other, hence commute by $A\cap D=1$, a contradiction.

Since $A\le S$ this forces $N_G(S)\le M$, so $S$ is Sylow in $G$. Every 2-group meeting $A$ nontrivially lies in $M$ by placement in a conjugate of $S$. For an involution $u\in M\cap M_D$, the 2-core $R$ of $C_G(u)$ lies in $M\cap M_D$ using the 2-groups $C_A(u)R$ and $C_D(u)R$ as in [CentralInvolutions.md, §4](CentralInvolutions.md). This gives $[C_A(u),R]\le A\cap M_D=1$. Characteristic two forces $1<C_A(u)\le R$, impossible. Thus $M$ would be strongly 2-embedded, contradicted by the diagonal subgroup of $L$ and its inverting element in [Abelian.md, §3](Abelian.md).

All spaces and transformations in this argument are finite. The averaging denominators on an abelian 2-group are odd and inverted by bounded modular search. The weight and Sylow computations have the same bounds as in Abelian.md. In §4 the spread is a partition of a subgroup of $G$, and all shears are induced by elements of $G$, so its lists and the orbit counts are bounded by powers of the input order. This gives the paper reduction in $I\Sigma_1$.
