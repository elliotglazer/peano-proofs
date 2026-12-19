# A noncentral involution is necessary in clause B

**Theorem.** Under the exceptional clause at $p\ge5$ of [B7, §4](B7.md), the 2-group $Q=O_2(M)$ contains a noncentral involution.

This strengthens [Abelian.md](Abelian.md) by allowing $Q$ to be nonabelian with all involutions central. We give the extra argument separately since the two-automorphism count in Abelian.md has a direct replacement by a cycle of transvections. The only estimates used from that file are its weight calculation and the bound on the ranks of the Sylow sections.

## 1. Notation and the two actions

Suppose instead that all involutions of $Q$ are central. Put $A=\Omega_1(Z(Q))$, so every elementary abelian subgroup of $Q$ is contained in $A$. With $S\in\mathrm{Syl}_2(M)$ the quotient $T=S/Q$ has a cyclic subgroup of index at most two by [Abelian.md, §2](Abelian.md), using just $M=Q\rtimes B$ and the action of $B$ on $U$ in [ClauseB.md](ClauseB.md). This part does not require $Q$ abelian. In particular every elementary abelian section of a subgroup of $T$ has rank at most two, by intersecting the cyclic subgroup with the numerator of the section and taking its image. As $M$ is a maximal 2-local and $A$ is characteristic in $Q$,
$$
                           N_G(A)=N_G(Q)=M.
$$

The exceptional line $P_0$ acts fixed-point-freely on $A$. Its group order $p\ge5$ forces $\dim A\ge3$ since the orders of $\mathrm{GL}_1(2)$ and $\mathrm{GL}_2(2)$ are prime to $p$. The plane $U$ either centralizes $A$ or has a nonzero weight on it. In the latter case the proof of [Abelian.md, §2](Abelian.md) gives
$$
 \dim A>4,\quad
 \operatorname{rank}(\eta-1)> \log_2 |T|+3,\quad
 \operatorname{rank}((\eta-1)(\gamma-1))>2                            \tag{1}
$$
for $\eta$ of order two in $T$ and $\gamma\in T-\{1,\eta\}$. Indeed the ranks there are computed using only a weight nonzero on $U$, the fixed-point-free action of $P_0$ and the square scalars. The action on $A$ factors through $M/Q$ since $A$ is central in $Q$.

When $U$ acts nontrivially, $A$ is the unique elementary abelian subgroup of largest order in $S$. For if $D_1\le S$ is elementary abelian and not in $Q$, the subspace $D_1\cap Q\le A$ centralizes an element inducing an involution in $T$. It has codimension greater than two in $A$ by (1), whereas $D_1/(D_1\cap Q)$ has rank at most two. Thus $N_G(S)\le N_G(A)=M$, making $S$ Sylow in $G$ by the normalizer condition. If $A\le S^g$ then $A=A^g$ by uniqueness, so $g\in M$. In particular every 2-subgroup containing $A$ lies in $M$, and $A^g\le M$ implies $g\in M$ by Sylow conjugacy in $M$.

## 2. A characteristic-two overgroup when $U$ acts nontrivially

Assume (1). Let $H$ be of characteristic two with $Q\le H$. Set $R=O_2(H)$. We prove $H\le M$. By §1 the 2-group $QR$ lies in $M$, and we may put it in $S$ by conjugation there. Define
$$
               R_0=R\cap Q,\qquad E=R\cap A .
$$
The group $E$ is the subgroup of $R_0$ consisting of the identity and all involutions. It is central in $R_0$. We have $[A,R]\le E$ and $R/R_0\le T$ by projection.

If $E\lhd H$, all the conjugates of $A$ in $H$ act trivially on $R/E$ and $E$. As in [Abelian.md, §1](Abelian.md), these actions commute since $E$ is abelian, so the conjugates generate a normal 2-subgroup modulo $R$ by $C_H(R)\le R$. It follows that $A\le R$, giving $A=E\lhd H$ and $H\le M$.

Otherwise some $E^h$ for $h\in H$ is different from $E$. It cannot lie in $Q$, since all its involutions in $Q$ would lie in $A$ and hence in $E$. Take $y\in E^h-Q$. The action of $y$ fixes $E\cap Q^h$ pointwise, since $E^h$ is central in $Q^h$. This subspace has codimension at most two in $E$ by projection of $R$ into $M^h/Q^h$. Here $R=R^h\le M^h$. For all $x\in R$ the image of $x-1$ on $A$ is in $E$, so the last inequality in (1) forces
$$
                             [R:R_0]=2.
$$
Indeed if $\eta$ is the image of $y$, every $x$ giving $\gamma\notin\{1,\eta\}$ would have product rank greater than two.

Write $f:R\to\mathbf F_2$ for the homomorphism with kernel $R_0$. An element of $A$ fixes $R_0$ pointwise and sends $y$ to $y w$ for some $w\in E$. As $y$ and $yw$ are involutions and $w^2=1$, we have $[w,y]=1$. Thus $w\in Z(R)$ because it already centralizes $R_0$. The entire image of $A$ on $R$ is consequently
$$
    T(f,w):\quad x\longmapsto x w^{f(x)} \qquad (w\in W_0),
    \qquad W_0=[R,A]\le E\cap Z(R).
$$
The difference $w$ as the acting element ranges over $A$ runs through $W_0$ since these changes add. In particular $d=\dim W_0=\operatorname{rank}(\eta-1)>\log_2|T|+3$ by (1). Also $A$ cannot lie in $R$, since then $A=E$ and $y$ would have rank at most two on it.

## 3. A cycle of transvections

Consider the finite orbit of pairs $(f_i,W_i)$ obtained by conjugating $(f,W_0)$ under $H$ on $R$, with index zero for the original pair. Each $W_i$ lies in $\Omega_1(Z(R))$ and $f_i(W_i)=0$. Draw a directed edge $i\to j$ when $f_i(W_j)\ne0$.

There is an edge. Otherwise every conjugate of $A$ acts trivially on the subgroup generated by all $W_i$ and on the quotient of $R$ by it. Their actions would commute, again forcing $A\le R$. The graph is vertex transitive, so every vertex has an outgoing edge. It therefore has a directed cycle. Choose a shortest cycle and by conjugation and labeling write it as
$$
                       0\to1\to\cdots\to k\to0,\qquad k\ge1.
$$
Then $f_j(W_0)=0$ for $0\le j<k$, by minimality for $j>0$, while $f_k(W_0)\ne0$. Put $W_1^*=W_0\cap\ker f_k$, of dimension $d-1$.

We claim that the action of $H$ on $R$ contains all $T(f_k,w)$ for $w\in W_1^*$. Fix such a $w$. Starting at $T(f_0,w)$, at step $j$ choose $v\in W_j$ with $f_{j-1}(v)=1$. We have $f_j(w)=f_j(v)=f_{j-1}(w)=0$. The two transformations $T(f_{j-1},w)$ and $T(f_j,v)$ are involutory or trivial and their commutator is $T(f_j,w)$. This follows by composition, using that $w,v$ are central and of exponent two. Inducting up to $k$ proves the claim.

Conjugate these last transformations by the action of $Q$ on $R$. Their targets still lie in $W_1^*$ since $Q$ fixes $W_0$ pointwise. The conjugated functionals still vanish on $W_1^*$ and agree with $f_k$ on $W_0$. Thus the transformations and their conjugates generate an elementary abelian 2-group normalized by the image of $Q$. Take its inverse image $D_1$ in $H$ acting on $R$. It is a 2-group since $C_H(R)\le R$, and $QD_1$ is a 2-group since $Q$ normalizes it. Hence $D_1\le M$ by §1.

The induced group of $D_1$ on $W_0$ contains the $2^{d-1}$ distinct transformations adding an arbitrary member of $W_1^*$ to vectors on which $f_k$ is one. It is elementary abelian since the action on $R$ is so. But $W_0\le A$ and $Q$ centralizes $A$, so this is an elementary abelian section of a 2-subgroup of $M/Q$. Its rank is at most two, contradicting $d-1>2$. This proves the overgroup assertion.

## 4. Strong 2-embedding in both actions

For every $1\ne a\in A$ we now have $C_G(a)\le M$. When $U$ acts nontrivially this follows from §§2–3 since the centralizer is of characteristic two and contains $Q$. When $U$ acts trivially the centralizer contains the plane $U$ and the uniqueness condition puts this 2-local in $M$ directly.

For $g\notin M$ we have $A\cap A^g=1$. In the nontrivial action case, any nonidentity element in the intersection would put $A^g$ inside its centralizer in $M$, contrary to §1. For the trivial action, the centralizer would be in $M\cap M^g$ and contain the plane $U$, impossible by [ClauseB.md, §4](ClauseB.md).

In fact $Q\cap M^g=1$. Otherwise choose an involution $x$ there, so $x\in A$. Then $C_{A^g}(x)\le C_G(x)\le M$ has dimension at least $\lceil\dim A/2\rceil$. All involutions of $Q$ lie in $A$, so the fixed space injects into $M/Q$ by $A\cap A^g=1$. This is impossible for $\dim A>4$.

In the remaining dimensions three and four the fixed space has dimension at least two and $U$ acts trivially by (1). The action of $P_0$ on $A$ is irreducible, since its irreducible nontrivial constituents have dimension at least three by $p\ge5$, and there is no trivial constituent. This also follows by grouping Frobenius orbits of characters. The normalizer of this cyclic action on $A$ has elementary 2-rank at most one. Indeed the algebra generated by a generator of $P_0$ is then a field of order $2^{\dim A}$ on whose one-dimensional space the normalizer acts by field automorphisms and scalar multiplications, as in [ClauseB.md, §1](ClauseB.md). The scalar kernel has odd order and the field automorphisms form the cyclic group generated by squaring. The successive powers of squaring are distinct up to the field degree by the polynomial root bound and exhaust the images of a field generator. Since $M=Q B$ with $B$ normalizing $P_0$, the image of $M$ on $A$ is contained in this normalizer. Some nonidentity $y$ in $C_{A^g}(x)$ must therefore fix $A$ pointwise. This gives $A\le C_G(y)\le M^g$, impossible since $A$ would inject into $M^g/Q^g$ and has rank at least three.

Thus $Q\cap M^g=1$ for $g\notin M$ in every case. This also gives $N_G(S)\le M$ immediately, since $Q\le S$ and $Q$ is nontrivial. Hence $S$ is Sylow in $G$ even in the trivial $U$-action case. As in [Abelian.md, §1](Abelian.md), every 2-group meeting $Q$ nontrivially lies in $M$. For an involution $u\in M\cap M^g$ put $R_1=O_2(C_G(u))$. The two 2-groups $C_A(u)R_1$ and $C_{A^g}(u)R_1$ give $R_1\le M\cap M^g$ by nonzero fixed spaces. Hence $[C_A(u),R_1]\le R_1\cap Q=1$ and characteristic two forces $1<C_A(u)\le R_1$, a contradiction.

This would give strong 2-embedding, impossible by the element interchanging zero and infinity in [Abelian.md, §3](Abelian.md). The proof uses only finite group and vector-space lists. In particular the graph in §3 has at most $|H|$ vertices and its shortest cycle has at most that length. This establishes the claimed paper reduction within the same $I\Sigma_1$ bounds. The remaining case in clause B has a noncentral involution of $Q$.
