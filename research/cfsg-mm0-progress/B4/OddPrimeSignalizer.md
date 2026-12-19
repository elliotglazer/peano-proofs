# Odd-prime completion and centralizers for a split maximal

This paper extends the finite argument of [OddSpan](OddSpan.md) to the odd primes needed in B1. Its hypothesis is a finite nonabelian simple group $G$ of odd order with every proper subgroup solvable. No global odd-order theorem is assumed.

## 1. Completion at a prime $p$

Let $A\le G$ be elementary abelian of order $p^3$. For each $a\in A^\#=A\setminus\{1\}$ let $Y_a\le C_G(a)$ be an $A$-invariant $p'$-group. Suppose
$$
                   C_{Y_a}(b)\le Y_b\qquad (a,b\in A^\#).
$$
Then $W=\langle Y_a:a\in A^\#\rangle$ is a $p'$-group and $C_W(a)=Y_a$ for all $a\ne1$ in $A$.

Here are the details for applying [OddSpan §§1–7](OddSpan.md) in this domain. They specify the changes to its proof, including where solvability is available. A **line** and a **plane** of $A$ mean subgroups of order $p$ and $p^2$. The value $Y_a$ is constant on the nonidentity elements of a line, by applying the two balance inclusions to two generators. Keep compatibility as defined there, replacing odd order by order prime to $p$. In particular $C=C_{Y_a}(A)$ is still the common intersection.

1. Restrict the ambient list for the minimal counterexample to sections of the given $G$. This list is closed under taking subgroups and quotients up to isomorphism, by preimages. Every proper section is solvable. This follows from the hypothesis on proper subgroups and simplicity in the quotient case. In particular **every** $p'$-subgroup of an ambient section containing $A$ is solvable, since it is proper by orders. All the compatible groups and the subgroups of the individual values used below are therefore solvable. Even when a product of compatible groups is first shown to be a subgroup, it is a $p'$-group by the product formula, so the same observation applies. This avoids invoking B1 in its own proof.
2. In §2 the fixed-representative argument uses that a $p$-group acting on a set of size prime to $p$ has a fixed point. This applies to cosets, the sets of factorizations, conjugacy classes of Sylows in $p'$-groups and cosets of their normalizers. The invariant Sylow arguments are unchanged. Replace each four by a plane $F$. For an $F$-invariant solvable $p'$-group $H$ the order formula is
   $$
         |H|\,|C_H(F)|^p
                    =\prod_{\text{lines }D\le F}|C_H(D)|.
   $$
   On an elementary abelian section split the commuting operators over a field splitting $X^p-1$. The trivial weight contributes $p+1$ times on the right. Each other weight contributes once, at its kernel line. Fixed dimensions do not change on scalar extension. Passage through a minimal invariant normal subgroup uses fixed-point lifting as before. Generation by the line centralizers follows from the same weight argument and lifting, since on a minimal invariant normal subgroup these fixed spaces span. Applying this first with any plane, then in each line centralizer with a complementary plane in $A$, gives generation by the plane centralizers. The criterion for $H=KL$ in §2 follows by using the displayed formula on all four groups in that calculation, with exponent $p$ on the two fixed-point factors in the resulting equality.
3. In §3 minimize the ambient section order and then $\sum_{a\ne1}|Y_a|$. For nontrivial compatible $X$, the proper normalizer and the quotient by a normal $X$ remain on the list. In the latter case $A$ injects since $X$ is a $p'$-group, each fixed coset represented in a value has a fiber of order prime to $p$, and the preimage of a $p'$-group is a $p'$-group. This proves normalizer completion. For the prime-deleted construction let $q\ne p$ be a prime occurring in the values. The complement calculation there uses averaging over a $q'$-group on an elementary abelian $q$-group. The orbit of complements and transporter cosets used for $A$-invariance are of size prime to $p$, since they are orbits or cosets in a subgroup of a value. The proof gives a compatible $B$ with $q\nmid |B|$ by the plane formula.
4. In §4, any two planes of $A$ have a common line, supplying the element $a$ in the trivial-intersection case of the maximal compatible $q$-subgroups. Generation by the plane centralizers and the same invariant Sylow conjugacy prove transitivity. If only one prime occurs in the values, the maximal compatible subgroup containing $C$ is unique by transitivity, as there. Otherwise choose $q\ge5$ in the values, possible since all orders are odd.
5. In §§5–6 use the [normalizer lemma](Normalizer.md) at this $q\ge5$. Every group to which it is applied is compatible and solvable by step 1. The proof of (5) there only uses generation by fixed groups, invariant Sylow conjugacy and the normalizer lemma. The fixed-factorization argument in (7) uses the action of $\langle a\rangle$ on a set of size prime to $p$. Thus the same two equalities hold with the same $M$ and $B$, including the normalizer adjustment by $C$.
6. In §7 use $K_F=\langle O_{q'}(Y_a):a\in F^\#\rangle$ for each plane $F$. By step 2, the factorizations of the line centralizers of $B$ give $B=K_F H=H K_F$ there. As in that calculation $C_Z(F)$ and $C_M(F)$ normalize $K_F$ since they lie in all the values indexed by $F^\#$. The groups $C_Z(F)$ generate $Z$ and the groups $C_M(F)$ generate $M$. Thus $BZ$ is a compatible subgroup, and the nontrivial subgroup generated by the $B$-conjugates of $Z$ is normalized by $B,M$. Its normalizer completion contains all the $Y_a$, proving the claim.

## 2. A connected family in a Sylow subgroup

Suppose $N$ is a maximal subgroup of $G$ and $L\triangleleft N$ is a nilpotent normal Hall subgroup with
$$
              C_N(b)=C_L(b) \qquad (1\ne b\in L).
$$
This holds, for instance, for a split Frobenius maximal with kernel $L$. Write $\pi=\pi(L)$ for the primes of its order. Assume
$$
      C_G(b)=J_b\rtimes C_L(b),\qquad
      J_b=O_{\pi'}(C_G(b)) \quad(1\ne b\in L).                         \tag{1}
$$
The [packet proof](LocalPackets.md) derives (1) from local fusion alone.

Let $R$ be the Sylow $p$-subgroup of $L$. It is normal in $N$ and Sylow in $G$. If an elementary abelian subgroup $B$ of $R$ has rank at least three, then
$$
                            J_b=1\quad(1\ne b\in B).                   \tag{2}
$$

For commuting $a,b\in L^\#$ the $\pi'$-elements of $C_G(b)$ lie in $J_b$ by (1). Hence $C_{J_a}(b)\le J_b$. For rank-three $B$, §1 applied to $Y_b=J_b$ therefore gives a solvable $p'$-group $W(B)$ generated by these values. Indeed each $J_b$ is characteristic in its centralizer. For every plane $F\le B$ the same group is generated by just the $J_b$ with $b\in F^\#$, by generation by the line centralizers of $F$ on $W(B)$. Thus two rank-three subgroups sharing a plane give the same group. All the rank-three subgroups of a larger elementary abelian group give the same group by replacing one basis vector at a time. More explicitly, if two have intersection of dimension less than two, replace one basis vector outside that intersection in the first subgroup by one from the second subgroup outside the first, increasing their common dimension.

Choose a normal elementary abelian plane $E$ of $R$ by the odd-prime argument in [B2 elementary §2](../B2/elementary.md), applicable since $R$ is noncyclic. The image of $R$ on $E$ has order at most $p$ by the order of $\mathrm{GL}_2(p)$. For every rank-three $B$ in $R$ we have $B_0=C_B(E)$ of rank at least two. If $B$ centralizes $E$, the elementary abelian group $BE$ contains $B$ and a rank-three subgroup through $E$. Otherwise $E\nleq B$, and $B_0 E$ is elementary abelian of rank at least three since $\dim(B_0\cap E)\le1$. It intersects $B$ in at least a plane and contains a rank-three subgroup through $E$. This connects each $B$ by planes to a subgroup through $E$, so all give the same $W$.

The group $N$ permutes the rank-three subgroups of $R$ and carries the values to the corresponding values by (1). Thus $N$ normalizes $W$. If $W\ne1$ its normalizer is proper by simplicity since $p\nmid|W|$, and hence equals $N$. As $W$ normalizes itself, $W\le N$. But $J_b\cap N=1$ by (1), so $W=1$. This proves (2).

## 3. A coprime automorphism test

If a finite $p$-group $P$ of odd order admits an automorphism $d$ of prime order $r>p$, then $P$ contains an elementary abelian group of rank at least three.

Take a $d$-invariant subgroup $U$ of least order admitting a nontrivial action. We have $U=[U,d]$, since otherwise $d$ centralizes this proper invariant subgroup and the commutator $u^{-1}u^d$, fixed by $d$, has $r$th power one by iteration. The subgroup $\Phi=U'U^p$ is proper and centralized by $d$. Since $u$ and $u^d$ then induce the same action on $\Phi$, we have $\Phi\le Z(U)$. The nonzero elementary quotient $V=U/\Phi$ has a nontrivial action, as otherwise all the commutators $u^{-1}u^d$ lie in $\Phi$ and the same iteration applies. We have $\dim V\ge3$ since neither $\mathrm{GL}_1(p)$ nor $\mathrm{GL}_2(p)$ has a prime divisor larger than $p$ for odd $p$.

All commutators in $U$ have order dividing $p$ since $[x,y]^p=[x^p,y]=1$. Hence $u\mapsto u^p$ is a homomorphism by the class-two power formula and oddness of $p$. It takes values fixed by $d$ and vanishes on $[U,d]=U$. Thus $U$ has exponent $p$. If $U$ is abelian, its rank is at least three. If its center has rank at least two and $U$ is nonabelian, adjoining a noncentral element to a central plane gives rank three. In the remaining case $\Phi=Z(U)$ has order $p$. For any noncentral $x$, the kernel of commutation with $x$ on $V$ has dimension at least two, so it contains a vector independent of $x\Phi$. Its lift, $x$ and a generator of $Z(U)$ give the required elementary abelian subgroup.

Consequently if a $p$-subgroup $P$ of $G$ centralizes an element of prime order outside $\pi(L)$, **every $r$-group of automorphisms of $P$ with $r>p$ is trivial**. Conjugate $P$ into $R$. A rank-three elementary abelian subgroup would have every nonidentity member centralized by the transported element outside $\pi(L)$, contradicting (1) and (2). Apply the test and Cauchy's theorem to the automorphism group.

## 4. Arithmetic scope

The list of sections has at most $2^{2|G|}$ pairs of subgroup masks. The family for $A$ is encoded by at most $p^3-1$ masks, with $p^3\le |G|$, and all subfamily choices are bounded by scans of these lists. The action, complement and normalizer steps have the trace bounds of [OddSpan §8](OddSpan.md), replacing the constant eight by $p^3$ and seven by $p^3-1$. The splitting field for the plane formula is obtained by adjoining roots of a separable polynomial of degree $p$ successively, with field size bounded by $s^{p^p}$ in characteristic $s$. Rank tests, subgroup intersections and power identities are bounded table and vector computations. These arguments use the same existential-induction interpretation as the rest of B1. No completed proof of B1 is used in the argument.
