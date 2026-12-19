# B4 · From odd spans of seven subgroups to odd-core elimination

**Paper proof, conditional on the local odd-span assertion below.** We work at the interface of [§5](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0/parts/05-local.tex) of the paper. We give the finite group argument, including fusion and the isolated-four case. The proof uses no classification of groups with a specified Sylow subgroup. It does not use $K_C(G)$. The [source assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/ComponentFreeOddCoresTrivial.lean) motivates the decomposition.

## Statement

Let $G$ be finite nonabelian simple, $r_2(G)\ge3$, with no strongly embedded subgroup and no component in any $C_G(t)/O_{2'}(C_G(t))$ for $t$ an involution. Use right conjugation $x^g=g^{-1}xg$. Write
$$
D_t=C_G(t),\qquad \theta(t)=O_{2'}(D_t),\qquad
W(A)=\langle\theta(a):a\in A-\{1\}\rangle
$$
for elementary abelian 2-subgroups $A$. Call groups of type $C_2^2$ fours, and groups of type $C_2^3$ eights. We prove the following implication in the finite-table interpretation of $I\Sigma_1$.

> **OS.** For every eight $E\le G$, $W(E)$ has odd order.
>
> **Conclusion.** For every involution $t$, $\theta(t)=1$.

Only oddness occurs in OS. No equality of fixed-point groups, completion on larger elementary abelian groups or solvability of $G$ is assumed. The proof below actually needs OS only on eights in one Sylow subgroup, by conjugacy. OS is a substantive mathematical assumption. Calling a property testable does not prove it for all inputs.

## 1. Local facts

Put $H_t=D_t/\theta(t)$, with quotient map $\pi_t$. It has trivial odd core by lifting and multiplying orders. By the no-component assumption and §5 of the paper, $H_t$ has characteristic two, meaning that $Q_t=O_2(H_t)$ contains its centralizer in $H_t$.

**Balance.** For commuting involutions $a,b$ we have
$$
C_{\theta(a)}(b)=C_{\theta(b)}(a).
$$
Indeed $\theta(a)\cap D_b$ is odd and normal in $D_a\cap D_b$. Its image is normal in the entire $C_{H_b}(\pi_b(a))$. To see surjectivity onto that centralizer, a fiber over a fixed point is odd and is permuted by conjugation by $a$, hence contains a fixed point. The centralizer in question is the normalizer of an order-two subgroup, so inherits characteristic two by §5. Its normal odd subgroup is trivial. This proves one inclusion, and exchange gives the other.

**Four generation.** If a four $V$ acts on an odd group $Y$, then $Y=\langle C_Y(v):v\in V^\#\rangle$, where a superscript $\#$ deletes the identity. For each prime divisor $q$ of $|Y|$, the set of Sylow $q$-subgroups has odd size, so some such $P$ is $V$-invariant. For a nontrivial $P$, take its center $Z$. In $Z$ use additive notation and write $V^\#=\{a,b,c\}$. Then
$$
2x=(x+ax)+(x+bx)+(x+cx)-(x+ax+bx+cx).
$$
Each summand belongs to a fixed subgroup and multiplication by 2 is onto. If $P$ is nonabelian, apply induction to $P/Z$. Every coset fixed by one involution has a fixed representative by oddness. These representatives together with $Z$ generate $P$. Thus the generated subgroup contains a full Sylow subgroup for each prime and has order $|Y|$. No odd-order solvability is used here.

For every $V\le E$ of order four, $W(V)=W(E)$ **even before using OS**. For each $a\in E^\#$ apply four generation to $\theta(a)$ under $V$ and use balance. Also $W(A)^g=W(A^g)$, so $A$ normalizes its span.

## 2. Normal fours and coverage

Let $S$ be a Sylow 2-subgroup of $G$. We record two short 2-group arguments for later use.

Take an abelian normal subgroup $A$ of maximum order in a nontrivial 2-group $P$. Then $C_P(A)=A$. Otherwise the nontrivial normal subgroup $C_P(A)/A$ of $P/A$ intersects its center nontrivially, by counting conjugacy orbits, and lifting a central order-two subgroup gives a larger normal abelian subgroup. When $A$ has just one involution it is cyclic. Indeed the squaring map has kernel of size two, and induction on the smaller image shows that a square root of a generator of the nontrivial image generates $A$.

* If $P$ has rank at least three, it has a normal four. When $A$ is noncyclic, take the subgroup of elements killed by 2 in $A$ and use the fixed-point count for $P$ first there and then modulo a fixed line. This gives an invariant plane. Otherwise write $A=\langle a\rangle$ of order $2^k$. An eight maps under conjugation to a subgroup of $\operatorname{Aut}(A)$ of size at least four and exponent two. Thus $k\ge3$ and the image contains the automorphism with exponent $1+2^{k-1}$. Indeed the only solutions to $s^2=1$ modulo $2^k$ are $\pm1,\pm1+2^{k-1}$, since one of $s-1,s+1$ has exactly one factor of two for odd $s$. Take an involution $x$ in the eight inducing this automorphism. As $P/A$ embeds in the abelian unit group, $x^g=xa^j$ for $g\in P$. Squaring gives $(2+2^{k-1})j=0$ modulo $2^k$, forcing $2^{k-1}\mid j$. Hence $\langle x,a^{2^{k-1}}\rangle$ is normal.
* If $P$ has rank one then it has just one involution, since any involution commutes with a central one. Again $A$ is cyclic. Now $[P:A]\le2$. Otherwise $k\ge3$ and the subgroup $P/A$ of units contains $1+2^{k-1}$. For an elementary abelian subgroup of size at least four this follows as above. An element of order at least four has a power that is an involution and a square, and among nonidentity involutions only $1+2^{k-1}$ can be a square, by reduction modulo four. For a lift $x$ of this automorphism, $x^2=a^m$ is fixed by $x$, so $m$ is even. Choose $j$ so $m+(2+2^{k-1})j=0$ modulo $2^k$. Then $xa^j$ is an involution outside $A$, a contradiction. In particular $P$ is generated by at most two elements.

Choose a normal four $U$ in $S$, choosing a central one whenever possible. Let $z\in U^\#\cap Z(S)$ and $T=C_S(U)$. Then $[S:T]\le2$ since a 2-subgroup of the permutation group of three letters has size at most two. For any eight $E\le S$, $E\cap T$ contains a four $V$. If $V=U$ then $E$ already contains $U$. Otherwise $VU$ is elementary abelian of order at least eight, and it contains an eight through $U$. Thus $U$ extends to an eight and every involution in $T$ lies in an eight, by adjoining it to $U$ if necessary.

Every involution in $G$ is conjugate into $T$. When $T=S$ this is Sylow conjugacy. Otherwise consider the sign of the action on the cosets of $T$. A fixed-point-free involution would have sign $(-1)^{[G:S]}=-1$. This is impossible because $G$ is perfect. A fixed coset supplies the required conjugate. In particular **every involution is covered by an eight**.

## 3. A common span in the Sylow subgroup

Set $W=W(U)$ and $M=N_G(W)$. Then $S\le M$. The span of every eight $E$ in $S$ is $W$. Indeed take $V\le E\cap T$ as above. For $V\ne U$, the common span of the fours in $UV$ follows by joining $U$ to $V$ by planes meeting in a line. If they are disjoint, take a plane generated by one line from each. Each adjacent pair lies in an eight. Section 1 applies at each step.

Say a four in $S$ is extendible if contained in an eight in $S$. Thus $W$ is odd by OS, and $M$ contains the normalizer of every extendible four. It also contains $N_G(D)$ for each $D\le S$ of rank at least three, since an eight in $D$ and its image under any such normalizer element have the same span.

## 4. The central involution

We prove $D_z\le M$. First, for $u\in U^\#$ take a Sylow 2-subgroup $P$ of $D_u$ containing $T$. Then $[P,U]\le\langle u\rangle$. Indeed if $P>T$, then $P$ is Sylow in $G$ and $T$ has index two in both $S$ and $P$. In particular $S$ has no central four by the choice of $U$. For $x\in P-T$ and $a\in U$, both $a,a^x$ are involutions or identity central in $T$, and $x$ interchanges them because $x^2\in T$. Their product is central in $P$ and killed by 2. It must be $1$ or $u$, as $P$ has no central four. The case $P=T$ is immediate.

Consequently $\pi_u(U)\le Q_u$. In fact $Q_u\le\pi_u(P)$, so $\pi_u(U)$ acts trivially on $Q_u/\langle\pi_u(u)\rangle$. The kernel in $H_u$ of this action on the quotient is a normal 2-subgroup. An odd-order element in it multiplies each $q\in Q_u$ by a central factor fixed under the action and killed by 2. Iteration through the odd order kills the factor, so the element centralizes $Q_u$ and is trivial by characteristic two. Cauchy's theorem proves the kernel assertion.

If $Y$ is any odd group in $G$ normalized by $U$, then
$$
[C_Y(u),U]\le Y\cap\theta(u).
$$
The commutators belong to $Y$ and map into $Q_u$, giving this inclusion. Now let $F=\pi_z^{-1}(Q_z)$ inside $D_z$ and $R=S\cap F$. Then $U\le R$, $R$ is Sylow in $F$, $\pi_z(R)=Q_z$ and $F=\theta(z)R\le M$. By Sylow conjugacy inside $F$, $D_z=F N_{D_z}(R)$.

For $g\in N_{D_z}(R)$ take $Y=W^g$. It is odd and normalized by $R$. If $y\in C_Y(z)$ then $[y,R]$ lies in $Y$ and maps into $Q_z$, so $\pi_z(y)$ centralizes $Q_z$ and is trivial. Hence $C_Y(z)\le\theta(z)\le W$. For $u\in U^\#$ and $y\in C_Y(u)$, the coset $y(Y\cap\theta(u))$ is invariant under $z$ by the previous commutator inclusion. Its odd size gives a fixed representative in $C_Y(z)\le W$. As $\theta(u)\le W$, $y\in W$. Four generation gives $Y\le W$ and equal orders give equality. This proves $D_z\le M$.

## 5. Isolated fours and fusion

A four $V$ in $S$ that is not extendible is called isolated here. It contains $z$, since $z$ is central. It cannot be contained in $T$, since otherwise $VU$ or an eight through $U=V$ would extend it. Thus $[S:T]=2$, $V=\langle z,v\rangle$ for $v\notin T$, and
$$
C_S(V)=C_S(v)=\langle v\rangle\times R_v,\qquad R_v=C_T(v).
$$
The only involution of $R_v$ is $z$ by isolation. Also $|R_v|\ge4$. To see this, $T>U$ since $T$ contains an eight through $U$. The involution $v$ has a nonidentity fixed coset $xU$ in $T/U$ by parity. Write $x^v=xa$. Then $a\in U$ is fixed by $v$ and is $1$ or $z$. Since conjugation by $v$ acts nontrivially on the four $U$, multiplication of $x$ by a suitable member of $U$ gives a fixed element outside $U$. Thus some $r\in R_v$ squares to $z$ by taking powers. The only involution in $C_S(v)$ that is a square there is $z$.

For every $D\le S$ with $C_S(D)\le D$ one has $N_G(D)\le M$. Rank at least three has already been treated. Otherwise the characteristic subgroup of elements killed by 2 in $Z(D)$ contains $z$, so is either $\langle z\rangle$ or a four $V$. In the first case apply §4. For an extendible four use §3. For an isolated four $D\le C_S(V)$. If all its elements square to 1, then $D=V$ but $C_S(V)>V$, impossible. Therefore an element of order four in $D$ gives a square equal to $z$, and $z$ is the unique involution square in $D$. Again use §4.

Here is a finite proof that $M$ controls fusion. Given $P,P^g\le S$, we need $m\in M$ acting on $P$ as $g$ does. Induct downwards on $|P|$, the case $P=S$ following from $N_G(S)\le M$. Among the conjugates in $S$ choose $D$ maximizing $|N_S(D)|$. Then $N_S(D)$ is Sylow in $N_G(D)$, since a larger Sylow containing it could be moved into $S$ together with $D$. For each endpoint $B=P,P^g$, choose a conjugation carrying $B$ to $D$ and adjust it by $N_G(D)$ to carry $N_S(B)$ into $N_S(D)$. As $N_S(B)>B$, induction realizes this adjusted map on $B$ in $M$. It remains to realize the intervening automorphism from $N_G(D)$. If $C_S(D)\le D$ this is proved above. Otherwise $C_S(D)$ is Sylow in $C_G(D)$ by normality inside $N_G(D)$. Adjust the automorphism representative by $C_G(D)$ to normalize $C_S(D)$. It now normalizes the larger subgroup $D C_S(D)$ of $S$ and induction applies. Composing the three maps proves the claim. For endpoints in $M$ first move both into $S$ using Sylow conjugacy within $M$.

Every isolated four $V=\langle z,v\rangle$ has an extendible conjugate in $S$. Move a Sylow subgroup of $D_v$ containing $C_S(v)$ into $S$ by $g$. The image $C_S(v^g)$ has rank at least three by the coverage in §2. If $V^g$ were isolated, then $z^g=(r^g)^2$ lies in $T$ since $[S:T]=2$. Consequently $v^g\notin T$ and the isolated-four decomposition applied to $V^g$ forces $C_S(v^g)$ to have rank two. This contradiction proves extendibility. Fusion control realizes this conjugation on $V$ inside $M$, so $W(V)=W$ for **every** four in $S$.

## 6. The final normalizer

For any $t$ with a Sylow 2-subgroup $P$ of $D_t$ inside $S$, we claim $D_t\le M$. Clearly $t\in P$, so $\theta(t)\le W$ by a four of $S$ containing $t$ (adjoin a central involution if possible, and otherwise use $U$). The group $H_t$ has rank at least three by coverage and the odd kernel.

We need $r_2(Q_t)\ge2$. If $Q_t=1$, characteristic two forces $H_t=1$. If it has rank one, it is generated by at most two elements by §2. Write $Q=Q_t$ and $B=Q^2[Q,Q]$ for the subgroup generated by squares and commutators. A generating tuple modulo $B$ generates $Q$ after arbitrary lifting, since a maximal proper subgroup of a finite 2-group is normal of index two by the normalizer condition. The automorphisms acting trivially on $Q/B$ act freely on the set of lifts of one fixed generating tuple. That set has 2-power size. Thus the kernel in $H_t$ of the action on $Q/B$ is a normal 2-subgroup, using $C_{H_t}(Q)\le Q$. It lies in $Q$. An eight in $H_t$ could then have kernel of size at most two and image of size at most two in the permutation group on at most three nonzero vectors. Impossible.

As in §4 put $F=\pi_t^{-1}(Q_t)$ and $R=P\cap F$. Now $R$ contains a four since it maps isomorphically to $Q_t$. Every element of $N_{D_t}(R)$ sends that four to a four in $S$, hence normalizes $W$ by §5. Again $F=\theta(t)R\le M$ and $D_t=F N_{D_t}(R)\le M$.

For any involution $t$ of $M$, move a Sylow subgroup of $D_t$ into $S$ by $g$. Fusion gives $m\in M$ with $t^m=t^g$. Applying the preceding result to this image and conjugating back by $m$ gives $D_t\le M$. If $t,t^g\in M$ then $gm^{-1}\in D_t\le M$ for the corresponding $m$. Thus if $M<G$ it would be strongly embedded, since any even intersection would supply such an involution by Cauchy. Hence $M=G$, and simplicity and oddness force $W=1$. Coverage and Sylow conjugacy now give $\theta(t)=1$ for every involution, as claimed.

## 7. Induction and dependencies

Under the finite-table convention of §2 of the manuscript, all choices above can use the least successful label, mask or permutation. Use at most $2^n$ masks for a subgroup of an $n$-element table, $n^n$ maps for a permutation test, and at most $n$ strict increases for generated subgroups. Automorphisms can be represented by lists and multiplication by composition. The fixed number of nested table constructions gives primitive recursive bounds, including automorphism tables. Downward fusion induction tests all masks and all conjugators of the fixed group. Four generation can be proved simultaneously for all tables of order at most a supplied bound and all actions by four permutations, using the smaller quotient by the center. For the cyclicity argument use the same bounded table induction on the order of the image. The restriction of a table test to sizes at most $n$ ranges over at most $\sum_{j=1}^n j^{j^2}$ tables. These are fixed primitive recursive predicates with existential traces, including negative tests by returning a Boolean. The finite facts used from §§4–5 are Sylow, characteristic-two inheritance and the odd-core/component criterion. No induction has a universal assertion about arbitrary codes for the classification as its invariant.

The [source interfaces](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/OddCoreEliminationStatements.lean) separate coverage, span preparation, centralizer containment, fusion, equalization and strong embedding. Sections 2–6 above supply the uses needed here. The [source completion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/BalancedOddCoreCompletion.lean) invokes odd-order solvability and the solvable signalizer functor theorem. B1 would supply solvability by induction in the bounded list of smaller tables, but balance alone has not been treated as a proof of OS. This note does not constitute an MM0 derivation.
