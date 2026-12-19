# Centralizer packets from normal Hall subgroups

Let $G$ be a finite nonabelian simple group of odd order, with every proper subgroup solvable. Write $\pi(H)$ for the prime divisors of a group order and $H^\#=H\setminus\{1\}$. For a set of primes $\sigma$, $O_{\sigma'}(H)$ is the largest normal subgroup of order prime to the primes of $\sigma$. All the groups used below are finite.

## 1. Fusion on a nilpotent normal Hall subgroup

Let $M$ be a maximal subgroup, and $K\ne1$ a nilpotent normal Hall subgroup of $M$. For each $r\in\pi(K)$ its Sylow $K_r$ is normal in $M$ and hence has normalizer exactly $M$ by simplicity and maximality. It is Sylow in $G$ by normalizer growth. Every nonidentity characteristic subgroup of $K_r$ also has normalizer $M$.

We use the following consequence of [LocalFusion](LocalFusion.md). For $H\le G$ containing $K_r$, all conjugations by $H$ from subgroups of $K_r$ into $K_r$ are realized by $H\cap M$. For $H=G$ this is [LocalFusion §2](LocalFusion.md). For $H<G$ it is the solvable normalizer formula and its fusion consequence in §1 there, applied in $H$.

In particular the following facts hold.

* Two elements of $K$ conjugate in $G$ are conjugate in $M$. Match their primary parts successively. Once some components have been matched, the remaining conjugation fixes the matched parts. Their common centralizer contains $K_r$ at the next prime $r$ by nilpotence, so the preceding consequence matches that part inside $M$ while fixing the earlier ones.
* Fix $a\in K^\#$, put $C=C_G(a)$ and $U=C_M(a)$. For every $r\in\pi(K)$, $P=C_{K_r}(a)$ is Sylow in $C$, and all $C$-fusion on subgroups of $P$ is realized by $U$.

For the second fact, write $a=a_r b$ with $b$ its $r'$-part, and use $H=C_G(b)$, which contains $K_r$. Take a Sylow $r$-subgroup of $C$ containing $P$. Transport it inside $H$ into $K_r$. It contains $a_r$, so its image centralizes the transported $a_r$. The action on $a_r$ is realized by $H\cap M$, which normalizes $K_r$. Thus the transported centralizer inside $K_r$ has exactly $|P|$ elements, proving the Sylow assertion. For a conjugation by $C$ from a subgroup of $P$ into $P$, adjoin $a_r$ to the domain. Realizing this conjugation inside $H\cap M$ then fixes $a_r$ as well, giving $U$.

## 2. Combining several prime projections

For a solvable group $C$ and $U\le C$, suppose $U$ contains a Sylow $r$-subgroup $P$ of $C$ and controls all $C$-fusion on that subgroup. Then
$$
                         C=O_{r'}(C)\,U.                             \tag{1}
$$
This is automatic if $r\nmid |C|$. Otherwise put $J=O_{r'}(C)$. The Fitting subgroup of $C/J$ is its $r$-core, since any normal $r'$-subgroup lifts to one in $C$. It is self-centralizing by solvability, as proved in [B1, core reduction §3](../B1/core-reduction.md). Let $V$ be its preimage and $X=P\cap V$. Thus $V=JX$ and $C_C(X)\le V$. The Frattini argument gives $C=V N_C(X)$ by conjugating Sylow subgroups in $V$. Each action on $X$ from $N_C(X)$ is realized inside $U$, so (1) follows. This is also the argument for one prime in [B1, centralizer packets §1](../B1/centralizer-packets.md).

Suppose now that all primes of $U$ belong to $\sigma$ and the stated Sylow and fusion conditions hold at every prime of $\sigma$. Then
$$
                         C=O_{\sigma'}(C)\rtimes U.                  \tag{2}
$$
Indeed the intersection of the $O_{r'}(C)$ over $r\in\sigma$ is $J_0=O_{\sigma'}(C)$. Thus $C/J_0$ embeds into the product of the quotients $C/O_{r'}(C)$, each an image of $U$ by (1). All primes of $C/J_0$ belong to $\sigma$. The projection is injective on $U$ and its image has the full Sylow orders in $C/J_0$ at every prime by hypothesis. This proves (2).

In particular suppose $M=N$ is a split Frobenius maximal with kernel $K=L$, and put $\pi=\pi(L)$. Since $C_N(b)=C_L(b)$ for $b\in L^\#$, §§1–2 give
$$
       C_G(b)=O_{\pi'}(C_G(b))\rtimes C_L(b)
                                      \qquad(1\ne b\in L).          \tag{3}
$$
This is the hypothesis used in [OddPrimeSignalizer §2](OddPrimeSignalizer.md). No higher-rank signalizer assertion has been used in proving (3).

## 3. Lifting a smaller prime through a centralizer

Keep the split maximal $N$ of §2. Suppose a different maximal $M$ has a nilpotent normal Hall subgroup $K\ne1$ with $\pi(K)\cap\pi=\varnothing$. Suppose further
$$
                         r>p\qquad(r\in\pi(K),\ p\in\pi).             \tag{4}
$$
Fix $p\in\pi$ and $r\in\pi(K)$. For every $r$-element $a\in K^\#$ we have
$$
                    p\mid |C_G(a)|\ \Longrightarrow\
                    p\mid |C_M(a)| .                                \tag{5}
$$

Suppose instead that $C=C_G(a)$ has order divisible by $p$ and $C_M(a)$ does not. Set $P=C_{K_r}(a)$. By (1) and §1 every $p$-subgroup of $C$ lies in $J=O_{r'}(C)$. The $r$-group $P$ normalizes $J$, and the number of Sylow $p$-subgroups in $J$ divides $|J|$. Hence there exists a nontrivial $P$-invariant Sylow $p$-subgroup $Q$ of $J$. This $Q$ centralizes the order-$r$ subgroup of $\langle a\rangle$. By (3) and [OddPrimeSignalizer §3](OddPrimeSignalizer.md), no nontrivial $r$-group can act on $Q$ by automorphisms, since $r>p$. Thus $Q$ centralizes $P$.

We climb to $K_r$. For $P\le X\le K_r$ we have $C_{K_r}(X)=Z(X)$, because $a\in X$ and $C_{K_r}(a)=P\le X$. In fact $Z(X)$ is Sylow in $C_G(X)$. If an $r$-subgroup $Y$ of that centralizer contains $Z(X)$, conjugate $XY$ into $K_r$. The conjugation on $X$ is realized by $M$ by §1, so the centralizer in $K_r$ of the transported $X$ still has order $|Z(X)|$. It contains the transported $Y$, proving the assertion.

Suppose $p\mid |C_G(X)|$, as holds initially at $X=P$. The Sylow $Z(X)$ is central in $C_G(X)$ and the identity action realizes all fusion on it. Applying (1) with $U=Z(X)$ gives a characteristic normal $r$-complement in $C_G(X)$. If $X<K_r$, the larger $r$-group $X_1=N_{K_r}(X)$ normalizes this complement. As before it stabilizes a nonidentity Sylow $p$-subgroup of the complement. That subgroup centralizes $a$, so [the same automorphism test](OddPrimeSignalizer.md) makes $X_1$ centralize it. Thus $p\mid |C_G(X_1)|$.

After finitely many strict enlargements, $p\mid |C_G(K_r)|$. But $C_G(K_r)\le N_G(K_r)=M$, and it centralizes $a$. This contradicts the assumed absence of $p$ in $C_M(a)$ and proves (5).

## 4. Packets at the supporting maximal

Suppose the maximal $M$ of §3 is Type I, $M=K\rtimes D$, and
$$
        \pi(D)=\pi(L),\qquad
        C_K(y)\ne1,\ 1\ne y\in D
                 \ \Longrightarrow\
        M\text{ is the unique maximal containing }C_G(y).          \tag{6}
$$
Use the local Type I alternatives of [TypeI §1](TypeI.md), including the free subgroup $D_0$ of equal exponent. Then for all $a\in K^\#$,
$$
                  C_G(a)=O_{\pi(M)'}(C_G(a))\rtimes C_M(a).          \tag{7}
$$

If $K$ has trivial intersections outside $M$, then $C_G(a)\le M$ and (7) follows at once. Otherwise (4) holds. Indeed in the exponent alternative $\exp D\mid r-1$ at every $r\in\pi(K)$. In the other alternative $K$ is abelian of rank at most two at each prime, and the order-$p$ subgroup of $D_0$ for $p\in\pi(L)$ acts freely on the nonzero elements killed by $r$ in $K_r$. Thus $p\mid r^i-1$ with $i=1$ or $2$, which also implies $p<r$ since $p$ is odd.

For $p\in\pi$ and any $b\in K^\#$, a nonidentity $p$-element $y\in C_M(b)$ has $M$ as unique maximal over $C_G(y)$. Indeed conjugate $y$ inside $M$ into $D$ by Sylow conjugacy and use (6) with the transported $b$. Consequently if $V$ is any nontrivial $p$-subgroup of $C_M(b)$, every transporter in $G$ taking it into $C_M(b)$ belongs to $M$. A nonidentity element and its image have the same unique maximal over their respective centralizers, so the transporter normalizes $M$ and belongs to $M$ by maximality and simplicity. It follows that whenever $p\mid |C_M(b)|$, a Sylow $p$-subgroup there is Sylow in $C_G(b)$ by normalizer growth. All fusion in $C_G(b)$ on that Sylow is induced by $C_M(b)$.

Now let $a$ have several primary components and suppose $p\in\pi$ divides $|C_G(a)|$. Choose any nonidentity component $b$ of $a$. Then $p\mid|C_G(b)|$, so (5) and the preceding paragraph place a Sylow $p$-subgroup of $C_G(b)$ in $C_M(b)$. Choose an order-$p$ element $y\in C_G(a)$ and take $g\in C_G(b)$ carrying $y$ into that Sylow. By uniqueness, $C_G(y^g)\le M$, so $a^g\in M$, hence $a^g\in K$ by its order and the normal Hall property. Fusion on $K$ by §1 now gives $m\in M$ carrying $a^g$ back to $a$. The element $y^{gm}$ belongs to $C_M(a)$ and has order $p$. Thus every prime of $\pi$ occurring in $C_G(a)$ occurs in $C_M(a)$ also. The preceding paragraph supplies the Sylow and fusion conditions for each such prime. For primes of $\pi(K)$ these conditions hold by §1. Apply (2) with $\sigma=\pi(M)$ to obtain (7).

For [TypeISupport §2](TypeISupport.md), (7) supplies the required kernels with the stronger coprimality to $|M|$. The packet unions of $M$ and $N$ are automatically disjoint. Indeed a packet at $a\in K^\#$ in (7) consists only of $\pi(L)'$-elements, whereas a packet at $b\in L^\#$ in (3) consists only of elements with nontrivial $\pi(L)$-part. This argument works with $\pi(M)$ as the projection set for $M$. In particular no separate assertion about maximal overgroups of $C_G(b)$ at arbitrary $b\in L^\#$ is required.

## 5. Arithmetic costs

All fusion adjustments, normalizer and commutator tests, fixed Sylow selections and subgroup decompositions here involve lists of elements or subgroups of the original finite table. The climb in §3 has fewer than $|G|$ strict steps. In §2 the number of prime quotients is at most $|G|$, each of size at most $|G|$. Their direct product can be represented by lists with at most $|G|^{|G|}$ possible entries. The induction in [OddPrimeSignalizer](OddPrimeSignalizer.md) uses (3) only after §§1–2 have proved it independently. These are paper arguments with the same existential trace convention as [LocalFusion](LocalFusion.md).
