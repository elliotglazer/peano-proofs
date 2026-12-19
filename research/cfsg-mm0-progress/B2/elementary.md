# A recognition theorem when the regular subgroup is elementary abelian

**Claim.** Let $G$ be nonabelian simple, $M$ strongly embedded and $\Omega=G/M$ as in [the reduction](reduction.md). Assume $Q\triangleleft M$ acts regularly off the base point and is elementary abelian of order $q=2^k$. Suppose the stabilizer $D$ of two distinct points is solvable. Then $k\ge2$ and the input has an explicit isomorphism to $\mathrm{PSL}_2(2^k)$. Consequently it has the tag and index in [models.md](models.md). Solvability here follows from B1 if that assertion is available, since $D$ has odd order. It is an explicit hypothesis throughout this proof.

The strategy is related to [De Medts and Segev, §§3–4](https://cage.ugent.be/geometry/Files/176/ystd06.pdf) and [Peterfalvi, Appendix X](https://www.numdam.org/item/AST_1986__142-143__235_0.pdf#page=48). We use the odd order of $D$ already provided by strong embedding. We give the group generation and the linear argument explicitly to track their arithmetic cost.

## 1. Coordinates and interchanging involutions

The action is faithful by simplicity. Identify $\Omega$ with $V\cup\{\infty\}$, where $V$ is the additive group of $Q$ and $\infty$ is the base point. Choose a point $0\ne\infty$. Write $u_a$ for translation by $a\in V$ and let $D=G_{\infty,0}$ be the pointwise stabilizer. Then $M=Q\rtimes D$. The action of $D$ on $V$ is faithful and linear over $\mathbf F_2$, since $D$ normalizes $Q$ and fixes $0$. The quotient $M/Q$ has odd order, so the involutions in $M$ are exactly $u_a$ for $a\ne0$. The conjugacy in §2 of [the reduction](reduction.md) implies that $D$ is transitive on $V^*=V\setminus\{0\}$, since $Q$ is abelian. If $q=2$ then $D=1$ and $G$ has order six with a normal subgroup of order three, impossible.

Choose an involution $t$ swapping $0$ and $\infty$, which exists by the coset calculation. It normalizes $D$. Let $\mathcal T$ be all involutions swapping those two points. Every $s\in\mathcal T$ fixes a unique point of $V^*$ by strong embedding. There are $q-1$ such involutions by the sharply transitive set calculation in §2 of the reduction. The map to their fixed points is $D$-equivariant, hence onto by transitivity and bijective by cardinality.

In fact
$$
D=\langle s t:s\in\mathcal T\rangle .
$$
For a direct proof set $D_0$ equal to this generated subgroup, $M_0=Q D_0$. Conjugation by $t$ inverts each displayed generator, so it normalizes $D_0$. For $a\ne0$, the involution $t u_a t$ swaps $\infty$ and $y=t(a)$. Then $u_y t u_a t u_y\in\mathcal T$, since $u_y$ swaps $0$ and $y$. Consequently $t u_a t\in M_0 t M_0$. For $a=0$ it belongs to $M_0$.

Now $G=\langle Q,t\rangle$. Indeed this subgroup is transitive, and $Q$ is normal in $M$, so the conjugates of $Q$ by this subgroup include all its $G$-conjugates. They generate $G$ by simplicity. The union $M_0\cup M_0tM_0$ is closed under right multiplication by $Q$ and by $t$, using $t D_0 t=D_0$ and the preceding calculation of $t u_a t$. Thus it is all of $G$. No element of $M_0 t M_0$ fixes $\infty$, so $M=M_0$ and $D=D_0$.

## 2. A linear lemma with finite projectors

Let $P$ be any normal $p$-subgroup of $D$, $p$ odd. We prove that $P$ is cyclic and that no nonidentity element of $P$ fixes a nonzero vector. The sizes of all $P_v$ for $v\in V^*$ agree by transitivity of $D$ and normality of $P$.

Suppose $V$ admits a direct sum of at least two nonzero summands permuted by $P$. For nonzero vectors $v,w$ in different summands an element fixing $v+w$ must preserve the two occupied summands individually. Interchanging them is impossible for an odd-order element. Therefore $P_{v+w}=P_v\cap P_w$, and equality of sizes implies $P_v=P_w$. Vary $v,w$, using a second summand to compare vectors in the same summand. The common stabilizer fixes every summand pointwise, hence is trivial by faithfulness. Equality of sizes gives $P_v=1$ for **all** nonzero vectors.

If $P$ contained a normal subgroup $R\cong C_p^2$, consider the $p+1$ subgroups $T\le R$ of order $p$. For $U=R$ or $T$ put $\pi_U=\sum_{u\in U}u$ in the ring of binary linear maps. The order of each $U$ is odd, so these are projections onto their fixed subspaces. Two different lines satisfy $\pi_T\pi_{T'}=\pi_R$ by unique factorization of each element of $R$ in $TT'$. Also $\pi_T\pi_R=\pi_R$ and $\sum_T\pi_T=1+\pi_R$ by counting the identity and the nonidentity elements. Consequently
$$
\pi_R,\quad \pi_T-\pi_R\quad (|T|=p)
$$
are pairwise orthogonal idempotents summing to the identity. Their images are permuted by $P$, and every image is fixed pointwise by a nontrivial subgroup of $R$. A single nonzero summand would contradict faithfulness. Two or more contradict the preceding paragraph. Thus there is no such normal $R$.

### Why a noncyclic odd $p$-group has such an $R$

For clarity we supply this step. Pick an abelian normal subgroup $A$ of maximum order in $P$. If $C_P(A)/A$ were nontrivial it would meet $Z(P/A)$ nontrivially, since a nontrivial normal subgroup of a finite $p$-group has a nonidentity fixed point under conjugation by the orbit count. Lifting such a central coset to $b$ gives a larger abelian normal subgroup $\langle A,b\rangle$. Thus $C_P(A)=A$.

If $A$ is noncyclic, the subgroup $A[p]$ killed by $p$ has dimension at least two. Indeed if the kernel had order $p$, successive power maps on the nontrivial images would each drop the size by precisely $p$ by Cauchy's theorem. An element of largest order would have order $|A|$. The conjugation action of $P$ on $A[p]$ has a nonzero fixed vector by orbit counting and another modulo its span. The preimage of that second line is the desired normal plane.

If $P$ is noncyclic but $A=\langle a\rangle$ is cyclic of order $p^h$, then $P/A$ is a nontrivial $p$-subgroup of the abelian unit group modulo $p^h$. Choose a subgroup of order $p$ there, in the image of $P/A$. Its inverse image $B=\langle A,b\rangle$ is normal in $P$, with $a^b=a^r$ where $r$ has order $p$ modulo $p^h$. Necessarily $h\ge2$ and
$$
r=1+j p^{h-1}\pmod {p^h},\qquad p\nmid j .
$$
Indeed $r=1$ modulo $p$, and if $r=1+c p^s$ with $1\le s<h$ and $p\nmid c$, expansion of $r^p-1$ has first term of valuation $s+1$ and every other term of larger valuation since $p$ is odd. Further, $b^p\in A$ is fixed by $b$, so $b^p=a^{p i}$ for some $i$. Since $1+r+\cdots+r^{p-1}=p$ modulo $p^h$, replacing $b$ by $b a^{-i}$ makes $b^p=1$. For $0\le l<p$ the same sum with ratio $r^l$ is $p$ modulo $p^h$, and thus
$$
(b^l a^v)^p=a^{pv}.
$$
The elements of $B$ killed by $p$ form $\langle b,a^{p^{h-1}}\rangle\cong C_p^2$, a characteristic subgroup of $B$ and hence normal in $P$. This finishes the proof.

Thus the normal $p$-subgroup $P$ in our linear action is cyclic. If $P\ne1$, its order-$p$ subgroup is characteristic in $P$ and normal in $D$. Its fixed space must be either zero or all of $V$ by transitivity of $D$ on $V^*$. Faithfulness excludes the latter. Every nonidentity element of $P$ generates a subgroup containing that order-$p$ subgroup, so it fixes no nonzero vector.

## 3. Recovering the field

For each prime $p\mid |D|$ apply §2 to $P=O_p(D)$. Every $s\in\mathcal T$ normalizes $P$ since it normalizes $D$. An element of $P$ commuting with $s$ fixes the unique fixed point of $s$, hence is trivial. The map $x\mapsto x^{-1}x^s$ on $P$ is injective, therefore onto. Conjugation by $s$ inverts each element in its image, so $s$ inverts $P$. This applies also to $t$. Since $D$ is generated by the $st$, every $O_p(D)$ is central in $D$.

Here is the precise use of solvability. Put $F=\prod_p O_p(D)$, now a central subgroup. If $D/F\ne1$, its last nontrivial derived subgroup is abelian and normal. In that subgroup choose a prime $p$ dividing its order and take the nontrivial characteristic subgroup killed by $p$. Write $B$ for the preimage in $D$ of this normal $p$-subgroup of $D/F$. If $S$ is a Sylow $p$-subgroup of $B$, then $B=SF$ by counting $p$-parts and using $F\le Z(B)$. Hence $S$ is normal in $B$, so unique and characteristic. It is normal in $D$ and lies in $O_p(D)\le F$, contradicting $B>F$. Thus $D=F$ is abelian.

An abelian faithful transitive action on $V^*$ is regular. Let $e\in V^*$ be the unique fixed point of $t$, and let $d_a$ be the unique element of $D$ taking $e$ to $a$ for $a\ne0$. Define
$$
a\cdot b=d_a(b)\quad(a\ne0),\qquad 0\cdot b=0.
$$
The map $a\mapsto d_a$ identifies multiplication of nonzero elements with composition in $D$, giving a commutative group with identity $e$. Linearity gives distributivity, so this is a field of size $q$. Conjugation by $t$ inverts each $O_p(D)$ and hence all of $D$. Thus $t(d_a(e))=d_a^{-1}(e)$, so $t$ acts by inversion on $V^*$ and swaps $0,\infty$.

On the projective line of this field $u_a$ and $t$ are exactly the actions of the upper elementary shear of parameter $a$ and the coordinate swap. These generate the full special linear group by conjugation to the opposite shears and row elimination. Its action has trivial kernel, since a matrix fixing every line is scalar and a scalar of determinant one in characteristic two is one. The original action is faithful as well. Identifying equal permutations yields $G\cong\mathrm{PSL}_2(q)$ as claimed.

## 4. Arithmetic bounds

All subgroups, conjugation actions and permutation lists use the original table or at most $|G|$ points. Every map on $V$ can be tested by a list of $q$ labels. The projector proof uses at most $|P|$ summands in an average and $p+1$ lines, all given by masks. One may certify direct sums by recording the component values of each vector and summing the projections. A maximum abelian normal subgroup is chosen by scanning subgroup masks. The projected powers, binomial expansions and valuations are bounded by primitive recursive expressions in $|G|$. Solvability is tested on at most $|D|$ strict derived changes. Computing products in the recovered field uses the finite regular action, and comparing permutations needs no choices beyond searches over those lists. The finite arguments carry over by bounded induction on traces using the coding convention of v2.
