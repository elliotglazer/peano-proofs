# Hall subgroups with a moving ambient group

We use the [finite-description and descent rules](README.md) and the Sylow proof in [§4 of the arithmetic manuscript](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0/parts/04-finite.tex). This supplies the group arguments needed in [B1, Foundations §2](../../B1/foundations.md) and the following interfaces in the pinned Feit–Thompson development.

## HA1. Orders, ambient labels and Hall images

Write $\pi(m)$ for the prime divisors of a positive integer $m$. A $\pi$-number is a positive integer all of whose prime divisors belong to $\pi$. For $T\le X$ write
$$
           \operatorname{Hall}_\pi(T,X)
           \iff \pi(|T|)\subseteq\pi
             \ \land\ \pi([X:T])\cap\pi=\varnothing .
$$
For the group $X$ of order $n$, all uses of $\pi$ in this definition, and at any subgroup or quotient, depend only on its intersection with $\pi(n)$. The complement of a supplied mask is taken relative to the primes in the current finite support. When enlarging to $X\rtimes A$, specify the mask on the enlarged support. For the invariant extension below it suffices to put all primes of $|A|$ into the enlarged mask. Factorization consists of choosing a least divisor above one and dividing until one remains. Every prime divisor of a product divides one factor by cancellation modulo the prime. These facts justify the support and multiplicity computations, with at most the initial integer many strict reductions. The order one has empty support.

For $N\triangleleft X$ and quotient map $q$,
$$
     |q(T)|=|T|/|T\cap N|,\quad
     [X/N:q(T)]=[X:TN],\quad q(T)=q(TN).
$$
The first identity counts fibers, the next two follow from $q^{-1}q(T)=TN$. Hence the image of a Hall subgroup is Hall since its order divides $|T|$ and its index divides $[X:T]$. The intersection of a Hall subgroup with a normal subgroup is Hall in that normal subgroup, since $[N:T\cap N]=[TN:T]$ divides $[X:T]$. If $N$ is a $\pi$-group and $T$ Hall, then $N\le T$ by this same index. A Hall subgroup normal in $X$ contains every $\pi$-subgroup since the latter has trivial image in the quotient. A Hall subgroup of $X$ is Hall in every subgroup between it and $X$, since the intermediate index divides the original one.

These are the maps and identities of [HallImageQuotient, lines 44–69](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Foundations/HallImageQuotient.lean#L44-L69). For example the normal subgroup of $TN$ used in writing $(TN)/N$ uses the label set $N$ included into $TN$, retaining its original order. Its index there is $|q(T)|$.

## HA2. A single extension argument

Let $L\triangleleft E$ be a finite abelian group, written additively inside $E$. Suppose $\gcd(|L|,[E:L])=1$. Let $C=E/L$ and choose a member $t_x$ in each fiber over $x\in C$, taking $t_1=1$. The conjugation $x\cdot l=t_xlt_x^{-1}$ is independent of the representative by abelianness, and defines an action. Write
$$
     t_xt_y=f(x,y)t_{xy},\qquad f(x,y)\in L .
$$
Associativity gives $f(x,y)+f(xy,z)=x\cdot f(y,z)+f(x,yz)$. When $|L|>1$ take the inverse of $|C|$ modulo $|L|$ by a finite scan. With that interpretation of division, set $u(x)=|C|^{-1}\sum_z f(x,z)$. Summing the identity gives
$$
             f(x,y)=u(x)+x\cdot u(y)-u(xy).
$$
Consequently $s_x=(-u(x))t_x$ satisfies $s_xs_y=s_{xy}$ and $s_1=1$. Its image $B$ is a complement to $L$. When $|L|=1$ use the inverse quotient bijection. This proves existence of a homomorphic section and gives the inverse of the isomorphism $B\to C$. In particular $LB=E$, $L\cap B=1$, and each product has a unique decomposition in these two factors. The same holds in the reverse order by normality.

Suppose now a complement $B$ is given, and $U\le E$ with $\gcd(|U|,|L|)=1$. Here no hypothesis on $[E:L]$ is needed. Identify $E=L\rtimes B$. The action $(l,b):v\mapsto l+b\cdot v$ on $L$ has stabilizer $B$ at zero. The point
$$
                          a=|U|^{-1}\sum_{u\in U}u(0)
$$
is fixed by $U$. Indeed each affine transformation in $U$ takes this average to the average of the permuted list, because the coefficients sum to the identity endomorphism of $L$. Thus $U\le aBa^{-1}$. If $U$ is itself a complement and the order of $L$ is prime to its index, equal orders give equality. This proves conjugacy by an element of $L$. The trivial-kernel case is immediate. In the convention $S^g=g^{-1}Sg$ this is $U\le B^{a^{-1}}$, or $U^a\le B$.

For a solvable kernel $L$ of coprime order and index, existence and conjugacy of complements still hold without assuming $E$ solvable. If $L\ne1$ take its last nonidentity derived term and within this abelian term the elements killed by a prime $s$ dividing its order. They form a nonzero characteristic elementary abelian subgroup $D$ of $L$, hence normal in $E$. Apply induction to $E/D$ with kernel $L/D$. The inverse image of a complement there intersects $L$ in $D$ and has quotient by $D$ of order $[E:L]$. Apply the abelian result inside this inverse image. Its complement to $D$ is a complement to $L$ in $E$ by the intersection and order formula. For two given complements to $L$, first conjugate their images by an element of $L/D$, lifted to $L$. In the common preimage they are now complements to $D$, so a second conjugation by $D$ suffices. This induction has rank $|L|$ and needs only the quotient $E/D$ before its answer. The inverse image depending on the answer uses only the already proved abelian lemma. The case $D=L$ is included.

The formulas above give the actual section in [CoprimeAbelianNormalComplements, lines 32–63](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Foundations/CoprimeAbelianNormalComplements.lean#L32-L63), the conjugator in [CoprimeAbelianComplementsConjugate, lines 24–76](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Foundations/CoprimeAbelianComplementsConjugate.lean#L24-L76), and the containment in [CoprimeSubgroupInConjugateComplement, lines 31–84](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Foundations/CoprimeSubgroupInConjugateComplement.lean#L31-L84). We use the first only for finite ambient groups. Its source statement allows a more general ambient type with a finite quotient. Such a type is outside this application.

## HA3. The simultaneous Hall assertion

Fix a solvable $X$ and a prime mask $\pi$. We prove existence of a Hall subgroup $T$, together with a function assigning to **every** $\pi$-subgroup $U$ a label $g_U\in X$ with $U^{g_U}\le T$. This implies containment in $T^{g_U^{-1}}$ and conjugacy of every Hall subgroup to $T$ since a Hall subgroup has the full $\pi$-part of $|X|$. For two Hall subgroups $H,K$ the element $g_H g_K^{-1}$ sends $H$ to $K$ in our right-conjugation convention. Its inverse gives the source's left-conjugation witness.

The assertion is immediate for $X=1$. Otherwise choose a minimal nonidentity normal subgroup $L$ by the subgroup masks. Solvability passes to subgroups and quotients by intersection or image of the derived series. In particular $L'$ is a proper characteristic subgroup of $L$, hence trivial by minimality. For a prime $s$ dividing $|L|$ the subgroup killed by $s$ in the abelian $L$ is nontrivial by Cauchy's theorem and characteristic. It is all of $L$, so $L$ is elementary abelian of $s$-power order.

Apply the simultaneous assertion to $X/L$, with the restricted prime mask. Write $\bar T$ for its Hall subgroup and $E$ for its preimage. For each $U$, its image is a $\pi$-subgroup, so the child answer supplies a conjugator into $\bar T$. Lift it to $x_U\in X$ by the least representative in that quotient fiber. Thus $U^{x_U}\le E$ and $[X:E]$ has no prime in $\pi$.

* If $s\in\pi$, take $T=E$ and $g_U=x_U$.
* Otherwise $|L|$ is prime to $|E/L|=|\bar T|$. Apply HA2 to choose one complement $T$ to $L$ in $E$. This $T$ is Hall in $X$ since $[X:T]=[X:E]|L|$. For each $U$ apply HA2 again to $U^{x_U}\le E$ to obtain $a_U\in L$ with $(U^{x_U})^{a_U}\le T$. Set $g_U=x_U a_U$.

All conjugators are now available together by FR2. The one complement was fixed before the individual conjugators were selected. No compatibility across unrelated choices is required.

**Induction record.** The root is the table $X$ of order $n$ with the mask. The output is the mask of $T$ and one label below $n$ per qualifying subgroup, in enumeration order. In a child of order $m$, the mask is below $2^m$ and the function has at most $2^m$ entries below $m$. Its verification uses inclusion and conjugation in the child table. The sole recursive call is to the quotient by a chosen nontrivial $L$, with strictly smaller order. FR3 applies even if quotient representatives are supplied with noncanonical array codes. Equivalently store answers for all quotient groups of the fixed table, using preimages for subsequent normal subgroups. The order $|E|$ may equal $|X|$. There is **no induction call at $E$** in either branch. This is the relevant depth check for the post-answer ambient group.

Here are the three pinned inductions compressed by the single assertion.

| Source interface | Recovered witness |
|---|---|
| [SolvableHallExistence, lines 27–106](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Foundations/SolvableHallExistence.lean#L27-L106) | $T$ and, for normal $\pi$-subgroups, containment in every $T$ by HA1. The order and index are coprime by disjoint prime supports. |
| [PiSubgroupInHallSolvable, lines 51–131](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Foundations/PiSubgroupInHallSolvable.lean#L51-L131) | $U\le T^{g_U^{-1}}$. Subgroup inclusion into the original ambient table preserves the product and inverse equations in HA2. |
| [SolvableHallConjugacy, lines 49–150](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Foundations/SolvableHallConjugacy.lean#L49-L150) | With $g=g_K g_H^{-1}$, $gHg^{-1}=K$ and $y\in K\iff g^{-1}yg\in H$. This gives equality of orders and the same conjugation as the image of a subgroup under the automorphism. |

No simplicity, odd-order theorem, or theorem about arbitrary non-solvable Hall subgroups is used. In particular the application of HA3 in [SigmaCoreNormalHallDerived](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/SigmaCoreNormalHallDerived.lean) supplies the Hall choice in a solvable group. The conclusion that a particular core is Hall requires further local information.
