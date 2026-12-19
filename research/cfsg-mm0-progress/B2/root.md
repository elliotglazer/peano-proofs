# The regular subgroup and the odd two-point stabilizer

We continue the simple-section induction used for [N](normal.md). Thus the Suzuki recognition argument here is allowed $P(G)$, the same proper-subgroup premise available for N. We assume the odd-order solvability of sections of the input, and the double-transitivity, centralization and normal-complement conclusions already established. We keep the independent [elementary special case](elementary.md).

Write $\Omega$ for the point set, $a,b$ for the first two points, $H=G_a$ and $D=G_{a,b}$ for their pointwise stabilizer. Choose an involution $t$ interchanging $a,b$. By N we have
$$
H=Q\rtimes D,\qquad Q\text{ acts regularly on }\Omega\setminus\{a\}.
$$
Keep $V=C_D(t)$ and $K=J(D,t)$, and put $W=C_V(K)$. The earlier temporary variables $W,E,P$ in the transfer obstruction have been discharged. By [transfer.md](transfer.md) this new $W$ is $C_D(I_a)$. We will use some of the initial reductions in [Peterfalvi, Part II, Chapter V](https://www.numdam.org/item/AST_1986__142-143__235_0.pdf#page=7), deriving the group and field facts directly.

## 1. Nilpotence and the field on the involutions

The action of $D$ on $Q$ by conjugation is faithful. An element of $D$ centralizing $Q$ fixes every translate of $b$ and hence every point. For each $x\in K\setminus\{1\}$ we have $C_Q(x)=1$, since $x$ fixes just $a,b$ by [centralization.md §5](centralization.md) and a commuting element of $Q$ must then fix $b$. The set $K$ has more than one element and is closed under powers. Taking an element of prime order there and applying [thompson.md](thompson.md) shows that $Q$ is nilpotent. Write
$$
Q=S\times A
$$
for its Sylow 2-subgroup and its odd part, both characteristic. The involutions of $H$ are in $S$ by the odd order of $D$. They lie in $Z(Q)$ since a central involution exists there and $D$ acts transitively on $I_a$. Thus
$$
U=\{1\}\cup I_a\le Z(Q),\quad U\cong C_2^n,\quad
q=2^n\ge4,\qquad |K|=q-1 .
$$

We claim that $K$ is a normal cyclic subgroup of $D$. Pass to $\bar D=D/W$, acting faithfully and transitively on $U\setminus\{1\}$. The automorphism by $t$ descends since $W\le V$. The fixed subgroup in this quotient is $\bar V$ by lifting a fixed coset of odd size. By the linear lemma [elementary.md §2](elementary.md) each $O_r(\bar D)$ is cyclic and acts freely on the nonzero vectors by every nonidentity element. Their direct product $F=F(\bar D)$ is cyclic and acts freely there, since any nontrivial stabilizer contains an element of prime order. The fixed subgroup $\bar V$ stabilizes a nonzero vector by [centralization.md §5](centralization.md), so $F\cap\bar V=1$. Hence $t$ inverts $F$ by the bijective difference map. The solvable Fitting centralizer bound [B4, Normalizer §2](../B4/Normalizer.md) gives that $\bar D/F$ embeds in $\mathrm{Aut}(F)$, an abelian group.

The elements inverted by $t$ in $\bar D/F$ therefore form a normal subgroup. Its inverse image $B$ in $\bar D$ has no nonidentity $t$-fixed element, since a fixed coset that is inverted has order dividing two and $F$ has no nonidentity fixed element. Thus $B$ is inverted by $t$ and abelian, so $B=F$. All images of $K$ lie in $F$, and they are distinct since they conjugate a chosen involution of $I_a$ to distinct elements. Freeness gives $|F|\le q-1$, so the image of $K$ is all of $F$. Lift a generator to $x\in K$. Then $x$ has order at least $q-1$ and all its powers lie in $K$, proving $K=\langle x\rangle$. It is normal in $D$ since $K=[D,t]$ by the difference formula. Thus
$$
D=K\rtimes V,\qquad W\triangleleft V,\qquad [W,K]=1.
\tag{S1}
$$
Every nonidentity member of $K$ acts freely on $Q\setminus\{1\}$ as observed above, so $q-1$ divides $|Q|-1$.

Choose a $V$-fixed involution as the multiplicative identity on the additive group $U$. As in [transfer.md §1.3](transfer.md) the abelian regular group $K$ then acts as all multiplications by nonzero elements of a field of $q$ elements. Conjugation by $V$ acts by field automorphisms, with kernel $W$. In particular $V/W$ is cyclic of odd order dividing $n$. We specify the choice of identity next.

## 2. The distinguished involution

The action gives a unique decomposition
$$
G=H\ \sqcup\ HtQ .
$$
Indeed double transitivity gives $G\setminus H=HtH=HtQ$ since $t$ normalizes $D$, and $Q\cap H^t=1$ gives uniqueness. There is a unique pair
$$
s\in I_a,\quad c\in Q,\qquad tst=c^{-1}tc .
\tag{S2}
$$
To prove this start with $s_0\in I_a$, and write $ts_0t=x t y$ with $x\in H$, $y\in Q$. This involution does not fix $a$, as its unique fixed point is $b$. The involution equation gives $t(yx)t=(yx)^{-1}$, so $d=yx\in D$ and $d\in K$. For $k\in K$ we have
$$
t s_0^k t = k t s_0 t k^{-1}
=(k y^{-1} k^{-1})(k d k)t(k y k^{-1}).
$$
The middle factor $k d k$ is one for precisely one $k\in K$ since the order is odd. Uniqueness of the decomposition and regularity of $K$ on $I_a$ prove (S2). Every element of $V$ preserves the identity (S2), hence centralizes $s,c$. Thus $V=C_D(s)$ by the orbit size and we may use $s$ as multiplicative identity in §1.

## 3. The fixed sets of subgroups of $V$

For $1\ne X\le V$, put $T_X=\mathrm{Fix}(X)$. It contains $a,b$ and the unique fixed point of $t$. The subgroup $C_Q(X)$ is regular on $T_X\setminus\{a\}$, since a member of $Q$ carries $b$ to an $X$-fixed point exactly when it centralizes $X$. As $t\in C_G(X)$ this proves double transitivity of $C_G(X)$ on $T_X$. Adjusting on an ordered pair and applying (S1) yields
$$
N_G(X)=C_G(X)N_V(X).
\tag{S3}
$$
Indeed $N_D(X)=K_X N_V(X)$ with $K_X=C_K(X)$ by [transfer.md §1](transfer.md). The action kernel in $C_G(X)$ is $C_{C_D(X)}(C_Q(X))$, since it fixes $a,b$ and the action of the pair stabilizer on the remaining points is its conjugation action on the regular group.

Write $\ell=|C_U(X)|=1+|K_X|$. If $\ell>2$, [transfer.md §1.1](transfer.md) applies. Its group $F_X=O^{2'}(C_G(X))$ has simple model quotient with parameter $\ell$ and odd central kernel. Its regular Sylow 2-subgroup $S_X$ in $H$ is contained in $C_Q(X)$ since all 2-elements of $H$ lie in $Q$. The two groups have the same order by regularity, so
$$
C_Q(X)=S_X,\qquad C_A(X)=1.
$$
In this situation the involution and element in (S2) lie in $C_Q(X)$ and $t$ lies in $F_X$. Thus (S2) projects to the same distinguished relation in the model. After taking the two points to the standard ones, $t$ may be taken to the reversing matrix by conjugacy in the odd torus. In that normalization the following data hold.

| Model | $\lvert C_Q(X)\rvert$ | Order of $st$ |
|---|---|---|
| $\mathrm{PSL}_2(\ell)$ | $\ell$ | $3$ |
| $\mathrm{Sz}(\ell)$ | $\ell^2$ | $5$ |
| $\mathrm{PSU}_3(\ell)$ | $\ell^3$ | $3$ |

For verification take the matrices in [models.md](models.md). In the linear model take $s=c$ the shear of parameter one. In the unitary model take $s=c=U(0,1)$. In the Suzuki model take $s=U(0,1)$ and $c=U(1,0)$. In each case multiplying the three displayed matrices verifies (S2), and the product with the reversing matrix has the indicated order. For the last order-five calculation the characteristic polynomial is $T^4+T^3+T^2+T+1$ in the binary matrices. The image determines the order of $st$ because the action kernel is central of odd order and $s$ inverts $st$. The root group sizes, exponents dividing four and central involutions follow from the matrices.

If $\ell=2$, the point stabilizer in $C_G(X)$ has $s$ as its only involution, so [residual.md §2](residual.md) gives a faithful affine image on $T_X$. The regular group $C_Q(X)$ acts faithfully and regularly on the nonzero vectors of the elementary abelian translation space, in coordinates with origin $a$. Its order is the size of that space minus one. These assertions are available even in the presence of an odd part in $Q$.

## 4. A transfer restriction from the field action

Let $\lambda$ be a homomorphism from $V$ onto a cyclic group of prime order $p$. Extend it to $H$ via $H/QK\cong V$. On $D$ it is invariant under $t$ by (S1). It is constant on intersections of $G$-classes with $H$. Indeed, if $h\in H$ and $h^g\in H$, use $g\in H$ or write $g=x t y$ with $x,y\in H$. In the latter case $h^x\in D$ since $(h^x)^t\in H$. This gives $\lambda(h^g)=\lambda(h)$.

Transfer from $G$ to this quotient of $H$ restricts on $H$ to $\lambda^{[G:H]}$ by the cycle calculation of [transfer.md §3](transfer.md), using this invariance for all powers. A nontrivial map from the simple group $G$ to a cyclic group is impossible. Thus
$$
p\mid |Q|+1 .
\tag{S4}
$$
This conclusion applies in particular to each prime divisor of $|V/W|$ since that group is cyclic.

## 5. The odd part

Suppose $A\ne1$. If $V=1$ then $D=K$ acts freely on $A\setminus\{1\}$. More generally this freeness holds unless some subgroup $P\le V$ of prime order has $|C_U(P)|=2$. Indeed otherwise any nonidentity prime-order element of $D$ fixing a nonidentity member of $A$ would fix $a,b$ and a third point in $\Omega$, so be conjugate into $V$ by [centralization.md §5](centralization.md), contradicting §3. This gives the cases for the subsequent elimination of $A$.

## 6. Bounds

The field on $U$ and all invariant subgroup choices are made on at most $|G|$ labels. The decompositions in §2 are verified on all products in $H\times\{t\}\times Q$. Every subgroup $X$ of §3 is in the original table, and its model quotient is supplied by the smaller-section hypothesis as proved in [transfer.md](transfer.md). Transfer in §4 is a product over the finite cosets. These bounds and the bounds of [thompson.md](thompson.md) permit the same finite trace induction as in the reduction.
