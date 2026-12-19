# The strong alternative at three forces a real three

**Theorem.** Assume $G$ is finite nonabelian simple of characteristic two type with the proper-section hypothesis $K_C(G)$ of B7. Suppose $H<G$ is a strongly 3-embedded 2-local, $2\le r_3(H)\le3$, and every 2-local $X$ with $r_3(X\cap H)\ge2$ lies in $H$. Then $D=H/O_{3'}(H)$ contains a real element of order three. In particular there is a real three in $G$.

The point of the theorem is the quotient statement. Under the hypotheses, the absence of real threes cannot be the reason that the involutions in $H$ do not interact with the Sylow 3-subgroups. No involution on a specified chief factor is assumed in this result.

## 1. The quotient seen by a strongly embedded subgroup

Put $K=O_{3'}(H)$. We have $O_{3'}(D)=1$, by taking preimages. The map of a Sylow 3-subgroup of $H$ into $D$ is an isomorphism onto a Sylow 3-subgroup of $D$, and it is Sylow in $G$ by strong embedding. In particular $r_3(D)=r_3(G)$. There is no quotient of $D$ of order three, by the transfer calculation in [Three, §1](Three.md), which uses only perfectness of $G$ and strong embedding, before the odd-order assumption is invoked. A three in $G$ is conjugate into $H$ and any inverter of that three there belongs to $H$. Its image in $D$ is still an inverter of a three. Conversely the absence of real threes passes to all sections by [OddQuotient, §1](OddQuotient.md). Thus $D$ has a real three if and only if $G$ has one.

By [OddQuotient](OddQuotient.md) $D$ has even order. Suppose that $D$ has no real three. We show that $D\simeq\operatorname{PSL}_2(27)$, contradicting [LargeCenter](LargeCenter.md).

## 2. Passing the central 3-kernel

Write $R=O_3(D)$, $C=C_D(R)$ and $Z=Z(R)$. Every involution of $D$ centralizes $R$. Indeed an involution $s$ acting nontrivially there inverts $r^{-1}r^s\ne1$ for some $r\in R$, and hence a three. Thus $C/Z$ has even order. The Fitting subgroup of $C$ is $Z$, as every normal prime core of $C$ is normal in $D$, while $C\cap R=Z$. Consequently $C/Z$ has no nontrivial abelian normal subgroup. The preimage of any such subgroup would be nilpotent of class at most two and normal in $C$.

The socle of $C/Z$ is a product of nonabelian simple factors $S_i$, permuted by $D$ and with trivial common centralizer in $C/Z$, by the minimal normal argument in [Descent, §4](Descent.md). Let $L_i$ be the last derived subgroup of the preimage of $S_i$ in $C$. It is perfect, maps onto $S_i$ and has central kernel contained in $Z$. The $L_i$ commute pairwise, since for different factors the commutators lie in $Z$ and perfection makes such central commutators trivial.

Each $|S_i|$ is divisible by three. Otherwise the preimage of $S_i$ in $C$ is a direct product of $Z$ and a complement by Schur–Zassenhaus and centrality. Thus $L_i$ has order prime to three, and its $D$-conjugates have a nontrivial normal $3'$-product, impossible. Every $S_i$ has its catalogue witness from $K_C(G)$, since it is a section of $H<G$. Each has no real three. By [RealThree](RealThree.md) and the divisibility just proved, $S_i\simeq\operatorname{PSL}_2(3^f)$ for an odd $f\ge3$.

We detail the central extension argument. Put $L=L_i$, $Z_0=Z(L)$ and $q=3^f$. The order of the quotient is $q(q^2-1)/2$ by counting determinant-one bases. Its translation group $T$ of order $q$ is elementary abelian Sylow at three. Its preimage $U$ in $L$ is a Sylow 3-subgroup, with central kernel $Z_0$. The commutator thus induces an alternating bilinear map
$$
              T\times T\longrightarrow\Omega_1(Z_0),
$$
fixed by the square multipliers because they lift to the normalizer of $U$ and centralize $Z_0$. These multipliers act irreducibly on the additive $f$-space. A generator has order $(3^f-1)/2>3^{f-1}-1$, so generates the field over $\mathbf F_3$. A nonzero scalar projection of the alternating map would be nondegenerate by irreducibility, impossible since $f$ is odd. Hence $U$ is abelian.

Transfer from $L$ to $U$ now takes $z\in Z_0$ to $z^{[L:U]}$ by centrality. Since $L$ is perfect and the index is prime to three, $Z_0=1$. This also proves explicitly why in this instance the elementary rank computed on the simple quotient is a valid lower bound in the extension. Such rank monotonicity under arbitrary quotients would be false.

## 3. Rank and the last automorphisms

We have obtained in $D$ an actual subgroup isomorphic to $\operatorname{PSL}_2(3^f)$. By the rank bound, $f=3$. The subgroup centralizes $R$ and has trivial intersection with it, since $L_i\cap R\le Z$. Thus $R=1$, since otherwise a three in $R$ could be adjoined to the translation group. Likewise no two distinct factors are possible. It follows that $C=D$ and $S=\operatorname{PSL}_2(27)$ is its unique minimal normal subgroup with $C_D(S)=1$.

By [TwentySeven, §2](TwentySeven.md) we have $S\le D\le\operatorname{Aut}(S)$ and the possible diagonal outer component has order two, the field component order three. A Sylow 2-subgroup of $D$ induces only inner automorphisms by absence of real threes. Hence $D/S$ has order at most three and is odd. The transfer in §1 excludes order three, so $D=S$ as claimed. Theorem [LargeCenter](LargeCenter.md) gives the contradiction.

## 4. Application and remaining case

For Part II of [B7, §4](../../B7/B7.md), once the uniqueness condition has been obtained the third alternative implies the first by [Isolation](../../B7/Isolation.md). The 3-rank of a 2-local containing the chosen Sylow 3-subgroup is exactly three. The theorem therefore eliminates both alternatives when $G$ has no real three. It does not establish preuniqueness, nor does it yet exclude strong 3-embedding with a real three.

The rank argument in §2 uses the centrality of the kernel in the perfect lift. A simple quotient of a 2-local need not have rank bounded by the full group without this or a comparable lifting argument. The normalizer test in LargeCenter uses the hypothesis about every 2-local with intersection of rank at least two. Strong embedding alone is not being used as a substitute for that hypothesis.
