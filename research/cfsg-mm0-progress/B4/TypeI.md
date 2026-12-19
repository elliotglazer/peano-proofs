# Type I complements and the smallest unresolved prime

This is a partial reduction for B1. It concerns a finite nonabelian simple group $G$ of odd order with every proper subgroup solvable. It applies directly when **all maximal subgroups have Type I**. It also gives local tests usable in a paired argument, with the extra hypotheses in §5. It does not prove that Type I implies split Frobenius in general.

## 1. Data and output

For a maximal subgroup $M$ write $H=H_M$ for the product of its normal Sylow subgroups. This is the largest nilpotent normal Hall subgroup. A nilpotent normal Hall subgroup has its Sylow factors characteristic in it and therefore normal in $M$. In particular the product description agrees with the [source definition](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/HallCoreLargestNilpotentNormalHall.lean).

The [local Type I predicate](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/LocalTypeI.lean) supplies the following [Frobenius-type data](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/TheLocalFrobeniusTypePredicate.lean).

* $M=H\rtimes E$ with both factors nonidentity.
* There is an abelian normal subgroup $A\triangleleft E$ containing $C_E(h)$ for each $h\in H\setminus\{1\}$.
* There is a subgroup $E_0\le E$ of the same exponent as $E$, acting freely on $H\setminus\{1\}$.

Moreover if $H$ has nontrivial intersection with some $H^g$ for $g\notin M$, then either $H$ is abelian of maximum elementary abelian prime rank two or $\exp(E)$ divides $r-1$ for every prime $r\mid |H|$. The additional cyclicity condition in the last alternative is unnecessary here.

Call $r$ a *core prime* if it divides $|H_M|$ for at least one maximal subgroup $M$. Call an occurrence of $r$ in $M$ *external* if $r\mid|M|$ but $r\nmid|H_M|$. Every Sylow factor $S$ of $H_M$ is Sylow in $G$ and has $N_G(S)=M$, by maximality, simplicity and normalizer growth. Thus the normalizer of any global Sylow at a core prime is its unique corresponding maximal. Nonconjugate maximals have core orders relatively prime.

Suppose all maximals are Type I. If all external Sylows are cyclic, every maximal is split Frobenius. Indeed $E_0$ then has the full Sylow orders by equality of exponents, hence equals $E$. This gives the contradiction in [B1, odd-order Theorem 1](../B1/odd-order.md). Let $p$ be the smallest prime divisor of $|G|$ for which either

1. $p$ is not a core prime, or
2. some external Sylow at $p$ is noncyclic.

**Reduction theorem.** For every smaller prime $s\mid |G|$ the global Sylows intersect trivially. The following alternatives apply at $p$.

* If a Type I complement contains a full global Sylow $P$ at $p$, then each smaller prime divisor $s$ of that complement must share a core with $p$. In particular if $p$ is not a core prime there is no such smaller prime.
* If $p$ is not a core prime, then $P$ has a subgroup $B$ with $B/\Phi(B)$ of dimension at least three. Here $\Phi(B)=B'B^p$. In particular the case of an abelian external Sylow of rank at most two cannot account for this failure.
* If $p$ is a core prime, the corresponding maximal $N$ has a nontrivially intersecting core and is split Frobenius. Its complement is cyclic of order $e\ge3$ with $e\mid p-1$ or $e\mid p+1$, so $2e\le p+1$. Its core contains a noncyclic Sylow at $p$, and all its other Sylow factors are cyclic whenever their primes are smaller than $p$.

When $p$ is not a core prime, the source's stronger local bound that all external Sylows are abelian of rank at most two would discharge that case entirely. We have not assumed this bound.

## 2. Sylows which intersect trivially

For $s<p$ the definition gives a core prime and cyclic Sylow subgroups at $s$ in every external occurrence. Suppose two distinct Sylows have a largest nontrivial intersection $L$. Both normalizers of $L$ inside those Sylows are strictly larger than $L$, and they cannot lie in one common $s$-subgroup. Extending such a subgroup to a Sylow would force both original Sylows equal to it. Thus any maximal over $N_G(L)$ has $s$ outside its core and cyclic Sylows at $s$. The normalizer of $L$ in either original Sylow $S$ is cyclic, hence $L$ is characteristic in it. This makes that normalizer self-normalizing in $S$ and therefore equal to $S$. Now $N_G(S)\le N_G(L)$, impossible since $N_G(S)$ is maximal with $s$ in its core.

The following two consequences will also be used at other primes.

1. If $S$ is a global Sylow at any prime $s$ whose distinct conjugates intersect trivially, then every proper subgroup $Y$ containing a noncyclic subgroup of $S$ lies in $N_G(S)$. In fact $Y\cap S$ is Sylow in $Y$ by the intersection property. If $O_s(Y)\ne1$, then $Y$ normalizes this Sylow and therefore $S$. Otherwise take an elementary abelian subgroup of order $s^2$ in $Y\cap S$. For existence use the cyclicity argument for odd $s$-groups without noncyclic abelian subgroups in [B1, odd-order Lemma 2.3](../B1/odd-order.md). By [MaximalIntersections (1)](MaximalIntersections.md) each $O_t(Y)$, $t\ne s$, is generated by centralizers of nonidentity subgroups of that plane. These centralizers lie in $N_G(S)$ and therefore centralize $Y\cap S$ by the normality of $O_t(Y)$ and the trivial intersection of the orders. This contradicts self-centralization of $F(Y)$.
2. Suppose a Type I complement contains a noncyclic $p$-subgroup and $p$ is a core prime. Distinct global Sylows at $p$ cannot then intersect trivially. To see this, place a noncyclic Sylow $P_1$ of $E$ inside a global Sylow $P$ and write $N=N_G(P)$, a maximal. Every nonidentity subgroup $L\le P_1$ would have $C_H(L)\le N$ by trivial intersections. Formula (1) of MaximalIntersections on a plane in $P_1$ would put $H\le N$. But then $[P_1,H]\le P\cap H=1$ since $P\triangleleft N$. The subgroup $P_1$ contains an $E$-conjugate of an element of order $p$ from $E_0$, which acts freely on $H\setminus\{1\}$. This is a contradiction.

In the second consequence the trivial-intersection assumption concerned Sylows. It would suffice as well to assume the same for the core of $N$, since different Sylows of $G$ come from different conjugates of that core.

## 3. A smaller prime fixed by a larger prime subgroup

Let $s<p$, let $S$ be a global Sylow at $s$, and put $N=N_G(S)$ with core $J=H_N$. Suppose $p\nmid |J|$. If $1\ne Z$ is a $p$-subgroup centralizing some $1\ne x\in S$, then
$$
             C_S(Z)\text{ is noncyclic},\qquad N_G(Z)\le N.          \tag{3}
$$

Indeed $Z\le C_G(x)\le N$ by §2. Conjugating within $N$, place $Z$ in a complement $D$ to $J$ supplied by Type I. This is possible by Sylow conjugacy, since $p\nmid |J|$. Conjugate $x$ at the same time, which retains it in $S$. Write $D_1,D_0$ for the abelian normal and equal-exponent subgroups in the Type I data for $D$. We have $Z\le D_1$ by its fixed point $x$. Choose $u\in D_0$ of order $p$. It acts without nonidentity fixed points on $S$.

Use a characteristic series of $S$ with elementary abelian factors by repeatedly taking the subgroup killed by $s$ in the center of the current quotient and lifting. On any factor $W$, the action of $u$ is still fixed-point-free off zero, by the orbit count on each invariant coset of $s$-power size. The action of $D_1$ commutes on this factor with $u$. To verify this, extend scalars to a field splitting $X^{|D_1|}-1$, which is separable since $s\nmid |D|$. The simultaneous weight spaces for $D_1$ are permuted by $u$. An orbit of size $p$ would give a nonzero fixed vector by summing the translates of one nonzero vector, since they lie in distinct summands. Extension does not change the dimension of the fixed space. Thus each weight space is invariant, and $D_1$ acts by scalars on it.

At least one factor $W$ has $C_W(Z)\ne0$, since $x\in C_S(Z)$ has nonzero image on a factor. This fixed space is $u$-invariant by the preceding paragraph, and has dimension at least two because an automorphism of a line over $\mathbf F_s$ cannot have order $p>s$. It is a section of $C_S(Z)$ by fixed-coset lifting for $Z$ acting on $s$-power cosets. Thus $C_S(Z)$ is noncyclic. The proper group $N_G(Z)$ contains it, giving (3) by §2.

## 4. Applying (3) and transfer

Suppose $P\le E$ is a full global Sylow and $s<p$ divides $|E|$. Choose $x\in E_0$ of order $s$ and $t\in E_0$ of order $p$. They commute. Indeed $E_0$ acts freely on $H\setminus\{1\}$, so all prime-order subgroups in $E_0$ are normal by the solvable split-complement argument of [B1, ordered-pair Lemma 3.2](../B1/ordered-pair.md). We may choose $P$ in $E$ containing $t$. Place $x$ in a global Sylow $S$ at $s$, so $N=N_G(S)$ has $S$ in its core $J$.

Assume $p\nmid |J|$. If $P$ is cyclic, choose it inside $E_0$ by equality of exponents. It normalizes $\langle x\rangle$ there and centralizes it since $p>s$. This puts $P\le N$ with $P$ centralizing $x\in J$. But $P$ is then Sylow in $N$ and contains a conjugate of a free element of order $p$ in the Type I data for $N$, a contradiction.

Now suppose $P$ is noncyclic and put $A_p$ equal to the Sylow $p$-subgroup of $A$. This is normal in $E$ and nontrivial. Otherwise every nonidentity $p$-element of $E$ would act freely on $H\setminus\{1\}$, forcing $P$ cyclic by [B1, odd-order Lemma 2.3](../B1/odd-order.md).

Let $W=A_p\langle t\rangle$. This $p$-group is normalized by $x$ and $Z=C_W(x)$ contains $t$. By (3), $N_W(Z)\le N$. Then
$$
                     [N_W(Z),x]\le W\cap J=1,
$$
since $x$ normalizes $W$ and $J$ is normal in $N$. Thus $N_W(Z)\le Z$, forcing $Z=W$ by normalizer growth. In particular $x$ centralizes $A_p$. Applying (3) a second time gives $E\le N_G(A_p)\le N$.

The Sylow $S$ is normal in $N$, so $E\cap S$ is normal and Sylow in $E$, and contains $x$. It is cyclic by the smaller-prime hypothesis since $s\mid |E|$. Its automorphism group has order $s^{a-1}(s-1)$ when its order is $s^a$. Thus $P$ centralizes $E\cap S$. As in the cyclic case $P\le N$ now contradicts the existence of a free element on $J$ in every Sylow at $p$ in $N$. This proves the first assertion.

If $p$ is not a core prime, take $L$ maximal containing $N_G(D(P))$ for the characteristic subgroup in [LocalFusion.md](LocalFusion.md). The preceding argument applies to a complement $E$ of $H_L$ after conjugating $P$ inside $L$. Hence $p$ is the smallest prime of $E$. But $P\le L'$ by LocalFusion, so the Sylow in $E$ lies in $E'$ by projection. In $\bar E=E/O_{p'}(E)$, the Fitting subgroup $B=O_p(\bar E)$ lies in the Sylow $\bar P\cong P$. If $\bar E$ is a $p$-group, projection to $\bar E$ already contradicts $P\le E'$ because a nonidentity $p$-group has nontrivial abelianization. Otherwise some prime $r>p$ divides $|\bar E|$. An element of order $r$ acts nontrivially on $B$ by self-centralization of the Fitting subgroup. The kernel of the action of $\operatorname{Aut}(B)$ on $B/\Phi(B)$ is a $p$-group by the basis-lift argument of [Normalizer §2](Normalizer.md). Thus $r$ divides the order of the corresponding general linear group. In dimensions at most two all primes divide $p(p-1)(p+1)$, and each odd prime divisor of $p+1$ is less than $p$. This proves the dimension assertion, identifying $B$ with a subgroup of $P$.

Now suppose $p$ is a core prime. By the choice of $p$ some external Sylow is noncyclic. By §2 distinct global Sylows at $p$ have a nontrivial intersection, so $J=H_N$ for $N=N_G(P)$ has a nontrivial intersection with a conjugate outside $N$. Write $N=J\rtimes D$. The first alternative in §1 gives $P$ abelian of rank exactly two. The free subgroup $D_0$ of full exponent acts on the plane of elements killed by $p$ in $P$. Thus $|D_0|\mid p^2-1$, so all prime divisors of $D$ are smaller than $p$. In the other alternative, $\exp D\mid p-1$ gives the same conclusion. Each Sylow of $D$ is therefore cyclic by minimality and $D=D_0$ by equality of exponents. In particular $N$ is split Frobenius.

For each prime $s\mid|D|$ take a Sylow $S_0$ of $D$ and its subgroup of order $s$, denoted $U$. This $U$ is normal in $D$ by the odd split-complement argument used above. Extend $S_0$ to a global Sylow $S$. Then $D\le N_G(U)\le N_G(S)$ by §2 because $s<p$. Hence $S_0=S\cap D$ is normal in $D$. Thus all Sylow factors of $D$ are normal cyclic, proving cyclicity. In the plane case a generator has an eigenvalue of order $e=|D|$ in the quadratic field over $\mathbf F_p$, since any smaller order would give a nonzero fixed vector for a nonidentity power after scalar extension and therefore before extension. If it lies in the base field then $e\mid p-1$. Otherwise its conjugate is its $p$th power. The two eigenvalues by themselves yield only $e\mid p^2-1$.

To finish the plane case, suppose the eigenvalue lies outside the base field and some prime $s\mid e$ divides $p-1$. Then the subgroup $U\le D$ of order $s$ acts as scalars on the plane. Indeed the two eigenvalues of a generator of $U$ are $p$th powers of one another and lie in the base field. The action is diagonalizable by coprimality. Choose a nonidentity intersection $P\cap P^g$ with $P^g\ne P$ and a line $Z$ of order $p$ inside it. The group $N_G(Z)$ contains $P,P^g$ by abelianness and $U$ by the scalar action. Any maximal $M$ containing it has $p$ external since it has two different full Sylows there. Also $s$ is external since $U$ normalizes $P$ and acts nontrivially, whereas an $s$-subgroup of $H_M$ normalizing $P$ would centralize it by taking commutators. The first assertion of the theorem requires $s$ to share a core with $p$. This is impossible since $s$ occurs in the complement of $N$ and every maximal having $p$ in its core is conjugate to $N$. Thus $e\mid p+1$ in the nonsplit plane case by oddness of $e$.

In either case $e\ge3$ and $2e\le p+1$. Finally suppose $J$ contains a noncyclic Sylow $S$ at a prime $s<p$. If $1\ne x\in P\cap P^g$ with $P^g\ne P$, the proper subgroup $C_G(x)$ contains both $S$ and $S^g$ by nilpotence of the cores. By the first consequence of §2 it lies in both $N_G(S)=N$ and $N_G(S^g)=N^g$. The same consequence applied to the proper group $N^g$ containing $S$ gives $N^g=N$, a contradiction. Thus the indicated smaller Sylows are cyclic.

## 5. Dependencies and limits

The assertions above assume the local Type I predicate for the indicated maximals. The type of the smaller-prime owner in §3 matters. An arbitrary non-Type-I owner need not have the abelian subgroup containing stabilizers or the free subgroup of equal exponent. The proof there uses those two properties in order to exhibit a noncyclic fixed subgroup. The trivial intersections in §2 require cyclicity in *all* smaller external occurrences. In a paired application both requirements must be checked for the two exceptions or replaced by separate arguments.

For comparison the [source Type I reduction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIMaximalSubgroupFrobenius.lean) uses the [Type I complement and support package](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/SignalizerTypeStatements.lean). In particular its extra rank bound eliminates the case where $p$ has no core. The existence of a smaller cyclic complement at the supporting maximal in the core case still requires an exclusion of the resulting pair of maximal subgroups. The conclusion here is a reduction to that case or the high-rank obstruction. Neither has been excluded in this argument.

The computations are bounded over the original group table. For §3 the splitting-field extension of a field of size $s$ may use at most $n$ successive adjunctions of degree at most $n=|D_1|$, giving a bound $s^{n^n}$. Cosets, Sylows, rank tests, subgroup masks and automorphism actions use finite lists with the bounds of [MaximalIntersections](MaximalIntersections.md) and [LocalFusion](LocalFusion.md). The computation of $\Phi(B)$ uses subgroup closure of the powers and commutators, taking at most $|B|$ strict enlargements. All chosen least primes divide $|G|$ and can be found by a bounded scan. These are paper proofs for the arithmetic manuscript's finite interpretation of $I\Sigma_1$.
