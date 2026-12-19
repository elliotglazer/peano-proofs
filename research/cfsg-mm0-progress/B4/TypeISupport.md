# Excluding a nonfree Type I complement under local fusion and centralizer hypotheses

This is a paper proof in the arithmetic framework of B1. The local hypotheses below are **inputs**. They are weaker than using the full Type I supporting character package. The proof constructs only the characters needed for one supporting maximal subgroup. It uses a lower bound on the variance of a restricted character and an average over cosets of a commutator subgroup.

## 1. Precise hypotheses

Let $G$ be finite nonabelian simple of odd order with every proper subgroup solvable. For a maximal subgroup $M$ write $K=K_M$ for the product of its normal Sylows, the largest nilpotent normal Hall subgroup. The normalizer of each Sylow factor of $K$ is $M$ by maximality, and normalizer growth makes that factor Sylow in $G$. Thus nonconjugate maximals have relatively prime core orders. We use right conjugation.

Call some conjugacy-invariant collection of maximal subgroups Type I. Assume the following.

1. Each Type I maximal has the [local Type I data](TypeI.md) of §1 there. Thus $M=K\rtimes D$, the complement contains a subgroup $D_0$ of equal exponent acting freely on $K\setminus\{1\}$, and nontrivial intersection of $K$ with a conjugate outside $M$ forces either the abelian rank-two alternative or $\exp D\mid r-1$ at every core prime $r$. Both factors of the semidirect product are nontrivial.
2. If $1\ne y\in D$ and $C_K(y)\ne1$, then $M$ is the unique maximal containing $C_G(y)$. In particular $N_G(\langle y\rangle)\le M$, since it normalizes that centralizer and hence its unique maximal.
3. If $R$ is a global Sylow subgroup at $p$ and $N_G(R)\le N$ for a Type I maximal $N$, then $R\le K_N$.
4. The packet and overgroup conditions of §2 below hold for Type I maximals.
5. For a maximal $N$ outside Type I containing $N_G(R)$ as in item 3, assume $C_G(x)\le N$ for every element $x\in R$ of order $p$ whenever $R$ is noncyclic. In fact one only needs to exclude $C_G(x)$ having a **different unique Type I maximal** as its overgroup for the $x$ selected in §3. If $R$ is in a normal subgroup of $N$ with trivial intersections outside $N$, the displayed sufficient hypothesis follows immediately by centralizing $x$. This item is vacuous in the all-Type-I setting.

**Theorem.** Under these assumptions every Type I maximal subgroup is split Frobenius with its displayed core as kernel.

The source comparisons are [LocalTypeI](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/LocalTypeI.lean), [SignalizerTypeStatements](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/SignalizerTypeStatements.lean), [SigmaPrimesAndSigmaCore](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/SigmaPrimesAndSigmaCore.lean) and [TypeIMaximalSubgroupFrobenius](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIMaximalSubgroupFrobenius.lean). Item 2 is part of the Type I complement structure statement. Item 3 follows from the core and kappa identity there, since $p$ is in $\sigma(N)$ by the normalizer condition and no complement prime belongs to $\sigma(N)$. This implication needs the prime-set assertion. The definition of the normal $\sigma$-core alone would not ensure it is Hall. The local package is not asserted here as a proved arithmetic theorem.

## 2. Packets and the character map

For a Type I maximal $M$ put
$$
         \pi_M=\pi(K),\qquad
         \Pi_M=\bigcup_{1\ne a\in K}\pi(C_M(a)),
$$
where $\pi$ denotes the prime divisors of a group order. We have $\pi_M\subseteq\Pi_M$. Require that fusion on $K\setminus\{1\}$ is controlled by $M$, and for every $1\ne a\in K$ require a normal subgroup $J_a$ of $C_G(a)$ with
$$
              C_G(a)=J_a\rtimes C_M(a),\qquad
              \pi(J_a)\cap\Pi_M=\varnothing .                       \tag{1}
$$
This is the part of [Dade data](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/DadeData.lean) on the punctured core. In the Type I support statement the larger set contains the punctured core, so the restrictions here follow. The kernel $J_a$ is determined within $C_G(a)$ by the elements of $\Pi_M'$-order.

For a **split Frobenius** Type I maximal $N$ with kernel $L$ and $1\ne x\in L$ such that $C_G(x)\nleq N$, we need this further part of that support statement. There is a unique maximal $T$ containing $C_G(x)$, and
$$
            J_x=C_{K_T}(x),\qquad T=K_T\rtimes (T\cap N).           \tag{2}
$$
In (2) $J_x$ uses the packets of $N$. The centralizer equality will only be needed in §4 to separate supports. No character identities are part of (1) or (2).

Let $\Omega_M$ be the union of the $G$-conjugates of $aJ_a$ for $a\in K\setminus\{1\}$. For an element $g$, write $g_\Pi$ for its $\Pi$-part in the cyclic group it generates. Then $g\in\Omega_M$ if and only if $g_{\Pi_M}$ is conjugate to a nonidentity element of $K$. This follows from (1), since the remaining part centralizes $g_{\Pi_M}$ and has $\Pi_M'$-order. For any $M$-class function $f$ supported on the punctured core define $\tau_M f$ on $G$ by extending $f(a)$ to the conjugates of $aJ_a$, with value zero elsewhere. Its well-definedness follows from fusion.

For a $G$-class function $\chi$ put
$$
         (\rho_M\chi)(a)=|J_a|^{-1}\sum_{z\in J_a}\chi(az)
                \quad (1\ne a\in K)
$$
and put zero elsewhere in $M$. These averages are $M$-invariant. If brackets denote the normalized character inner product, then
$$
        [\chi,\tau_M f]_G=[\rho_M\chi,f]_M,\qquad
        [\tau_M f,\tau_M f']_G=[f,f']_M.                            \tag{3}
$$
Indeed each $M$-class representative $a$ contributes $[G:C_G(a)]$ copies of its packet, with no overlaps between different $\Pi_M$-parts. The sizes in (1) give (3). In particular $\tau_M$ is an isometry. The squared norm of $\chi$ on $\Omega_M$ equals the squared norm of $\rho_M\chi$ plus the sum of the squared deviations from these packet averages with the same weights. Throughout, squared absolute values of cyclotomic values can be read as the rational squared norms of [B1, paired-characters §2](../B1/paired-characters.md), by averaging the trace. For a virtual character $\chi$ the averages $\rho_M\chi(a)$ are algebraic integers, since the average is the trace of $a$ on $J_a$-fixed spaces by the averaging projection.

**Integrality of $\tau_M$.** Suppose $f$ is an integral virtual character. By the elementary-subgroup induction of [v2 §27](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4704-L4785), it suffices to see that the restriction of $\tau_M f$ to every elementary subgroup $U$ is virtual. Indeed pairing against inductions from these subgroups then gives integral coefficients on the entire ordinary character list. Each such $U$ is nilpotent. If $U$ has no prime of $\pi_M$, the restriction is zero. Otherwise choose a central element of $U$ of prime order in $\pi_M$ and conjugate it to $a\in K$. The normal Hall $\Pi_M$-subgroup of $U$ lies in $C_G(a)$ and is conjugate into $C_M(a)$ by (1) and solvable Hall conjugacy in this proper centralizer. After this conjugation it lies in $M$. The restriction of $\tau_M f$ to $U$ is now simply the restriction of $f$ to the $\Pi_M$-factor inflated along the direct product projection. Indeed an element of that factor in $M$ is conjugate into $K$ if and only if its order uses only primes in $\pi_M$, by normal Hall membership. This proves integrality. The argument uses the $\Pi_M$-factor, which can be larger than the $\pi_M$-factor.

## 3. The two maximal subgroups

Suppose the theorem false. For a complement with cyclic Sylows, equality of exponents implies $D_0=D$ by comparing all Sylow orders. Choose the smallest prime $p$ at which any Type I complement has a noncyclic Sylow subgroup. Take such $M=K\rtimes D$ and a noncyclic Sylow $P$ of $D$ at $p$. Then $P$ is Sylow in $M$ and contains an elementary abelian subgroup $B$ of rank two, by the odd-prime cyclicity argument of [B1, odd-order Lemma 2.3](../B1/odd-order.md). This does not require $P$ itself to be abelian.

There is an element $x\in P$ of order $p$ and some $g\in K\setminus K'$ centralizing $x$. Indeed the elementary plane $B$ on the nontrivial abelianization $K/K'$ has some order-$p$ subgroup with nontrivial fixed points by [MaximalIntersections (1)](MaximalIntersections.md). Such a fixed coset has a fixed lift by the action on the coset of order prime to $p$. Then $C_G(x)$ has unique maximal overgroup $M$ by item 2.

Extend $P$ to a global Sylow $R$ at $p$ and take $N$ maximal over $N_G(R)$. Item 5 excludes a maximal outside Type I since the unique maximal over $C_G(x)$ is Type I. Thus $N$ has Type I, with $R\le L=K_N$ by item 3. It differs from $M$ since $p\nmid|K|$ and $p\mid|L|$. In particular $C_G(x)\nleq N$, so $L$ does not have trivial intersections outside $N$.

Write $N=L\rtimes E$, $h=|L|$, $e=|E|$. Every prime of $E$ is smaller than $p$. This is immediate in the exponent alternative. In the abelian alternative, $R$ is abelian of rank two, and the free subgroup $E_0$ of equal exponent acts freely on the $p^2-1$ nonzero elements of $\Omega_1(R)$. Every prime of $E$ then divides $p^2-1$ and is odd, hence smaller than $p$. By minimality all Sylows of $E$ are cyclic. Thus $E=E_0$ and $N$ is split Frobenius.

Use (2) at $x$ in $N$. Its given maximal is $M$, so we can now take $D=M\cap N$ and have
$$
           M=K\rtimes D,\qquad D\le L,\qquad d=|D|\le h.             \tag{4}
$$
Here the first equality allows replacing the original complement by $D$, preserving all its properties by solvable Hall conjugacy. To prove $D\le L$, note that $x\in D$ and hence $p\mid d$. If a prime $s\mid e$ divided $d$, then $D_0$ would have elements of orders $p,s$ which commute by the normality of prime-order subgroups in an odd split Frobenius complement. The $p$-element lies in $L$ and the $s$-element lies outside $L$, impossible by the split Frobenius property of $N$. Thus $\gcd(d,e)=1$, proving (4) by projection. We no longer need the original $P$ to lie in the new complement.

We have
$$
              e\ge3,\quad 2e\le p+1,\quad h\ge p^2,
              \qquad |L/L'|\ge p^2.                                \tag{5}
$$
Indeed $e=\exp E$ by cyclicity of all Sylows, giving $e\mid p-1$ in the exponent case. In the abelian rank-two case take the line $\langle x\rangle$ on the plane $\Omega_1(R)$. Its stabilizer in $E$ is trivial because
$$
                   N_G(\langle x\rangle)\cap E
                       \le M\cap N\cap E\le L\cap E=1 .
$$
In this plane case $E$ is cyclic. Indeed it has a normal subgroup $B$ of some prime order by the split-complement lemma. Over the quadratic field the generator of $B$ is diagonalizable. If it is nonscalar, its two eigenlines are preserved by $E$, since a permutation of two objects by an odd-order group is trivial. The action on either line is faithful by freeness, giving cyclicity. If the generator is scalar, it fixes the indicated projective line, impossible by its trivial stabilizer. This proves cyclicity in the plane case. A generator of $E$ has either both eigenvalues in the base field, giving $e\mid p-1$, or two non-base eigenvalues exchanged by the $p$th power. In the latter case $e\mid p^2-1$ and any prime $s\mid\gcd(e,p-1)$ would give a scalar element of order $s$, again impossible. Thus $e\mid p+1$ by oddness. This proves $2e\le p+1$. Finally the Sylow $R$ of $L$ is noncyclic since $P\le R$, so its abelianization has size at least $p^2$ by the basis-lift argument for finite $p$-groups. Nilpotence of $L$ gives the last bound of (5). In particular $p\ge5$.

## 4. Disjoint packets

The sets $\Omega_M,\Omega_N$ are disjoint. In fact $\pi(K)$ and $\pi(L)$ are disjoint since the corresponding maximals are not conjugate. For $N$ we have $\Pi_N=\pi(L)$ by the split Frobenius property. If $w$ were in both sets, its $\pi(L)$-part $z$ would be nonidentity and belong to some conjugate of $L$, and its $\pi(K)$-part $y$ would be nonidentity and belong to a conjugate of $K$. Conjugate to have $z\in L$. Then $y\in J_z$ by (1) for $N$, so $C_G(z)\nleq N$. By (2) the maximal $T$ over this centralizer has $y\in K_T$ and $z\in T$. The common prime in $K_T$ and $K$ forces $T$ conjugate to $M$. Hence all primes dividing $|z|$ belong to $\Pi_M$ because $z$ centralizes the nonidentity $y\in K_T$. But in the packet of $M$ containing $w$ its $\Pi_M$-part was $y$. Since $y,z$ have relatively prime orders, this is impossible.

## 5. A single coherent family

Use one index $a$ per $E$-orbit of nonprincipal irreducible characters $\gamma_a$ of $L$, put $d_a=\gamma_a(1)$ and
$$
      \zeta_a=\operatorname{Ind}_L^N\gamma_a,\qquad
      \alpha_a=\tau_N\operatorname{Ind}_L^N(\gamma_a-d_a).
$$
The orbits have length $e$ by the fixed-point-free class permutation argument of [B1, odd-order §4](../B1/odd-order.md). In the subtraction here $d_a$ denotes $d_a$ copies of the principal character. The $\zeta_a$ are irreducible by restriction and reciprocity. Using (3), the $\alpha_a$ are integral virtual characters of $G$ and
$$
 [\alpha_a,1]=-d_a,\qquad
 [\alpha_a,\alpha_b]=[a=b]+e d_a d_b,\qquad
 \overline{\alpha_a}=\alpha_{a^*}
$$
with distinct dual indices $a^*\ne a$. These are the Gram relations of [B1, support-characters (3)](../B1/support-characters.md). In particular $\alpha_a-\alpha_{a^*}$ has antisymmetric integer coefficients and norm squared two, giving a single pair of dual irreducibles, disjoint from the pairs for other unordered indices.

The proof of [support-characters §3](../B1/support-characters.md) uses only these relations, the assigned pairs and the nilpotent degree count for its large-abelianization conclusion. No external character array is needed there. If $2e\le p-1$, then $|L/L'|>4e^2$ by (5). Otherwise $2e=p+1$ and $L$ must be abelian since the exponent alternative gives $e\mid p-1$. In this case all indices are linear and their number is at least $(p^2-1)/e=4e-4>e+1$. In both cases the cited argument supplies
$$
             \alpha_a=\chi_a-d_a\Xi,\qquad
             [\chi_a,\Xi]=0,\qquad \|\Xi\|^2=e,                      \tag{6}
$$
where the $\chi_a$ are pairwise orthogonal signed irreducibles with $\chi_{a^*}=\overline{\chi_a}$, and $\Xi$ is real integral virtual.

Choose any **linear** index $a$ and abbreviate $\chi=\chi_a,\ \zeta=\zeta_a$. Then
$$
            \rho_N\chi(z)=\zeta(z)\qquad(1\ne z\in L).               \tag{7}
$$
Indeed $[\chi,\alpha_b]=[a=b]$ by (6). By (3) these are the inner products of $\rho_N\chi$ with $\operatorname{Ind}_L^N(\gamma_b-d_b)$. They agree with the inner products of $\zeta$ with the same test functions. The functions form a basis of the space of $N$-invariant functions on $L\setminus\{1\}$ extended by zero. Their restrictions to $L$ are the nonprincipal orbit sums minus their degrees, which give the basis by expansion in the ordinary character list and vanishing at the identity. This proves (7).

The character $\chi$ is real-valued off $\Omega_N$ since $\chi-\bar\chi=\alpha_a-\alpha_{a^*}$. On $\Omega_N$ its packet averages have squared norm
$$
                    \|\rho_N\chi\|^2=1-e/h.                          \tag{8}
$$
In fact $\zeta$ vanishes outside $L$, has norm one and degree $e$, so removing the identity costs $e^2/(eh)$. As $\chi$ has norm one and nonzero degree, both the sum of squared packet deviations on $\Omega_N$ and the squared norm of $\chi$ restricted to $\Omega_M$ are strictly less than $e/h$.

## 6. Exact values on the indicated cosets

Keep $x,g$ from §3 and put $F=C_K(x)$. For $1\le j\le p-1$ the packets of $N$ through $x^j$ are $x^jF$ up to conjugacy. Indeed $C_G(x^j)=C_G(x)\le M$, the $\pi(L)'$-elements in this centralizer are exactly its elements in $K$ by (4), and (1) for $N$ identifies their subgroup with $J_{x^j}$. The $p-1$ representatives belong to distinct $G$-classes. Any fusion between them occurs in $N$ by the packet hypothesis on $L$, hence in $N_G(\langle x\rangle)\cap N\le D\le L$. The normalizer of an order-$p$ subgroup in the nilpotent $L$ centralizes it, since the other Sylow factors commute and a $p$-group acts trivially on a cyclic group of order $p$.

Restrict $\chi$ to $\langle x\rangle\times F$ and write the expansion
$$
               \chi(x^j z)=\sum_{\lambda\in\operatorname{Irr} F}
                            \mu_\lambda(x^j)\lambda(z).
$$
Each $\mu_\lambda$ is integral virtual on $\langle x\rangle$, and for $j\ne0$ the coefficient of the principal character of $F$ is $\zeta(x^j)$ by (7). For any nonprincipal $\lambda$, write the coefficients of $\mu_\lambda$ on the $p$ linear characters as integers $m_i$. Its contribution to the sum of the packet variances, before weighting by centralizers, is
$$
       \sum_{j=1}^{p-1} L_{\rm tr}(\mu_\lambda(x^j))
             =p\sum_i m_i^2-\left(\sum_i m_i\right)^2
             =\sum_{i<j}(m_i-m_j)^2,                                \tag{9}
$$
by orthogonality on $F$ and on the cyclic group. Here $L_{\rm tr}$ denotes the rational squared norm of a cyclotomic number. If the $m_i$ are nonconstant this is at least $p-1$ by separating one nonempty proper subset taking the minimum value. Each variance has weight $1/|C_N(x^j)|\ge1/h$ by the packet count and the split Frobenius property. Thus nonconstancy would cost at least $(p-1)/h>e/h$, contrary to (8). Every such $\mu_\lambda$ therefore vanishes off the identity, giving
$$
                         \chi(x^j z)=\zeta(x^j)
                    \quad(1\le j<p,\ z\in F).                      \tag{10}
$$
This calculation only needs the packet $F=C_K(x)$ and its analogues for the nonzero powers. It avoids any value claim on all of $x^jK$.

## 7. The average on the abelianization of the other core

Put $f=\rho_M\chi$ on $K$, with value zero at the identity. For each nonprincipal linear character $\lambda$ of $K$ let
$$
            Y_\lambda=\tau_M\operatorname{Ind}_K^M(\lambda-1).
$$
It is integral virtual. By (3),
$$
 [\chi,Y_\lambda]=[f,\lambda-1]_K,\qquad
 [Y_\lambda,Y_\mu]=d+\#\{a\in D:\lambda^a=\mu\}.                    \tag{11}
$$
The stabilizer of $\lambda$ in $D$ has order at most $d/p$ since $D_0$ contains an element of order $p$ acting freely on the nonprincipal linear characters. In fact invariance under such an element $u$ would make $\lambda$ trivial on every $z^{-1}z^u$ for $z\in K$, and the difference map is bijective by freeness. Each $D$-orbit is distinct from its dual since $D$ has odd order. Moreover $[\chi,Y_\lambda]=[\chi,Y_{\bar\lambda}]$ by reality of $\chi$ on $\Omega_M$ and integrality of the inner products.

Consider two distinct unordered dual orbit pairs with representatives $\lambda,\mu$. The squared norm of
$$
               Y_\lambda+Y_{\bar\lambda}-Y_\mu-Y_{\bar\mu}
$$
is at most $4d/p$ by (11). The squared norm of $\chi$ on this support is less than $e/h$, so its inner product with the displayed vector has square less than
$$
                         \frac{4de}{ph}\le\frac{4e}{p}<4.
$$
Cauchy–Schwarz here can be applied to the rational trace pairing because the inner product is integral. But this integer is even by the equality on duals. Hence it vanishes. It follows that the integers $[f,\lambda-1]_K$ have one value $-c$ for every nonprincipal linear $\lambda$, including when there is just one dual orbit pair. Thus
$$
             \frac{1}{|K'|}\sum_{z\in kK'} f(z)=c\in\mathbf Z
                           \quad(k\in K\setminus K').                \tag{12}
$$
Indeed the coset average retains only linear characters in the expansion of $f$, and their sum over all nonprincipal indices is $-1$ at each nonidentity point of $K/K'$.

## 8. Congruence and contradiction

We show
$$
                              c\equiv e\pmod p.                       \tag{13}
$$
Use the cyclotomic integer ring of [B1, paired-characters §2](../B1/paired-characters.md) modulo a maximal ideal containing $1-\xi$ for a primitive $p$th root $\xi$. Such an ideal can be found in the finite reduction modulo $p$. Indeed $1-\xi$ becomes nilpotent there by the binomial formula, and the power basis makes the reduced ring nonzero. The residue field has characteristic $p$.

Take $z\in gK'$ fixed by $x$. In particular $z\ne1$ and $z\in F$. The elements $z,x$ commute, so simultaneous diagonalization gives
$$
                   \chi(z)\equiv\chi(xz)=\zeta(x)\equiv e
$$
in the residue field, by (10) and $\zeta(1)=e$. Here all eigenvalues of $x$ reduce to 1. Also $p\in\Pi_M$ since $x$ centralizes $g\in K\setminus K'$. In the packet $zJ_z$ of $M$, conjugation by $x$ preserves $J_z$ by (1). Its only fixed point in $J_z$ is 1, since $C_G(x)\le M$ and $J_z\cap M=1$. All other terms in the average occur in orbits of size $p$, and $|J_z|\equiv1\bmod p$. Hence $f(z)\equiv\chi(z)\equiv e$.

Finally $x$ preserves $gK'$ and $f$ is invariant there. Each fixed entry in the numerator of (12) reduces to $e$, and the number of fixed entries is congruent to $|K'|$ modulo $p$. The other terms occur in orbits of length $p$. Since $p\nmid|K'|$, (12) gives (13).

By (5) and (13), $|c|\ge e-1$. Write $k=|K|$ and $a=|K/K'|$. The free order-$p$ element in $D_0$ also acts freely on the punctured abelianization by fixed-coset lifting, so $a\ge2p+1$ by oddness. The norm of the averages in (12) now gives
$$
 \frac eh
   >\|\chi|_{\Omega_M}\|^2
   \ge \|\rho_M\chi\|^2
   \ge \frac{(k-|K'|)c^2}{kd}
   \ge \frac{(1-1/a)(e-1)^2}{h}.                                    \tag{14}
$$
Here the norm restricted to a subset of $G$ is normalized by $|G|$, and the $\rho_M$ norm by $|M|$. But $1-1/a>3/4$ and $3(e-1)^2/4\ge e$ for $e\ge3$. This contradicts (14) and proves the theorem.

## 9. Scope and arithmetic costs

This argument depends on the stated local packet and overgroup assumptions and on the indicated normalizer conditions. No external Sylow rank bound is required. It gives a conditional replacement for the terminal Type I supporting character argument. No theorem establishing the needed local hypotheses is being imported as already arithmetized. In particular, in the paired case the excluded non-Type-I supporting maximum still requires a separate local proof.

The constructions in §§2–8 use only subgroups of $G$, the ordinary finite character lists and the elementary-subgroup induction proved in [v2 §27](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4704-L4785). The packet projection uses powers modulo $|G|$ and the normal subgroup masks of each centralizer. For the Hall conjugacy in §2, the elementary solvable proof suffices. In a product $V\rtimes B$ with $V$ solvable of order coprime to $|B|$, conjugate a prime-to-$|V|$ subgroup into $B$ by induction on $|V|$, choosing a nonzero characteristic elementary abelian subgroup of $V$ via its last nontrivial derived subgroup. After conjugation in the quotient the subgroup is in the product of this elementary subgroup with $B$. Its affine action on the elementary subgroup has a fixed point by averaging and translation of that point to zero gives the required conjugation. This works in the centralizer as well as for changing complements of $K$.

All scalar calculations in §8 can take place in a ring of at most $p^{4|G|}$ elements modulo $p$, choosing a proper ideal of maximum size by a bounded mask test. Each packet sum, degree induction and character comparison runs over lists of sizes bounded in the original table and its primitive recursive character calculations. The finite trace interpretation of $I\Sigma_1$ applies to these paper arguments. No formal derivation is supplied.
