# The exceptional odd-prime configuration in the uniqueness reduction

Here the assumptions are those of the [pinned clause B](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/RankThreeDefs.lean), together with the containing 2-local $M$ in that definition. This is an analysis **conditional on that configuration**. It does not use the preuniqueness theorem as a premise of B7.

Write $Q=O_2(M)>1$, $W=O_{p'}(M)$ and $P\in\mathrm{Syl}_p(G)$ with $r_p(P)=3$. Thus $p\ge5$, $M$ is solvable, and all normalizers of subgroups of $P$ of rank at least two lie in $M$. There is a weakly closed line $P_0\le P$, meaning a subgroup of order $p$ with no other $G$-conjugate inside $P$. Assume
$$
 L=E(C_G(P_0))\cong\mathrm{PSL}_2(p^m),\qquad m\ge2,\qquad L\not\le M,
 \qquad V=C_G(L).
$$
Only the fact that the layer $L$ is characteristic in $C_G(P_0)$ is needed from the layer terminology. The Frobenius condition is $WV=QV$ a subgroup, $Q\cap V=1$, $Q$ normal there and $C_Q(v)=1$ for every $1\ne v\in V$. Finally $N_G(Y)\le M$ for every other line $Y\le P$.

## 1. The two-dimensional field is forced

The line $P_0$ is central in $P$ since it is normal there by weak closure. Consequently $P\le C_G(P_0)$ and $U=P\cap L$ is a Sylow of $L$. It is the additive group of $\mathbf F_{p^m}$ in an upper transvection representation, as follows by counting bases in dimension two and dividing out the scalars. We have $P_0\le V$ and $P_0\cap L=1$ by triviality of the center of the projective group. The rank bound on $U P_0$ forces $m=2$. In particular $N_G(U)\le M$ and $V\le M$.

We have
$$
                P=U\times T,\qquad T=P\cap V\cong C_{p^a},\quad a\ge1. \tag{1}
$$
Indeed $P$ normalizes $U$ and $L$. Write $k=\mathbf F_{p^2}$. On $U$, the normalizer $N_L(U)$ induces the square scalars $(k^\times)^2$, by upper triangular matrices. Their order $(p^2-1)/2$ exceeds $p-1$. They generate the multiplication algebra $k$ over $\mathbf F_p$ since one of them is outside the prime field. Every linear map normalizing this scalar group therefore induces a field automorphism of $k$, with kernel the multiplications by $k^\times$. The field automorphism group has order two by the two roots of an irreducible quadratic. Thus the normalizer in $\mathrm{GL}_2(p)$ has order prime to $p$. It follows that $P$ centralizes $U$.

The Sylow subgroups of $L$ are the $p^2+1$ point groups in the projective line, by the index of the upper triangular normalizer. The action of $L$ is faithful since only scalar matrices fix every line. On that set $U$ fixes its own point and is regular by translations on the rest. Hence each member of $P$ has the same permutation as a member of $U$. Conjugation on $L$ by the quotient of these two elements is trivial by faithfulness of $L$ on this set. This proves the product in (1). The rank bound makes $T$ cyclic by [Overgroups.md, §2](Overgroups.md). In particular $E=\Omega_1(P)=U\times P_0$ is the unique triple in $P$.

## 2. Splitting the 2-local

Put $B=N_M(P_0)$. Then
$$
 M=Q\rtimes B,\qquad N_G(P_0)=L B,\qquad
 L\cap B=N_L(U),\qquad C_G(U)=C_Q(U)\rtimes (U V).                    \tag{2}
$$

We include details for the two solvable-group steps. For a finite solvable group $X$, let $F$ be the product of its largest normal $r$-subgroups over primes $r$. Then $C_X(F)\le F$. Otherwise for $C=C_X(F)$ the quotient $C/Z(F)$ is nontrivial, normal in $X/Z(F)$ and contains a minimal nontrivial normal subgroup of the latter. By solvability such a subgroup is elementary abelian of some prime order exponent $r$, by taking the last nontrivial derived subgroup and then the elements killed by a prime. Its preimage $D\le C$ has $D/Z(F)$ an $r$-group with $Z(F)$ central in $D$. A Sylow $r$-subgroup $S$ of $D$ satisfies $D=S Z(F)$ and is normal there, hence characteristic and normal in $X$. This forces $D\le F\cap C=Z(F)$, a contradiction.

The group $V$ has odd order since an involution acting on $Q$ has a nonidentity fixed point by orbit counting. Its Sylows are cyclic. An elementary plane acting on $\Omega_1(Z(Q))$ would have a line fixing a nonzero vector by [Graph.md, §2](Graph.md), contrary to the fixed-point-free action. Moreover every prime-order element $b$ of $V$ lies in the product $F(V)$ of the preceding paragraph. Indeed $V\le M$ is solvable. On each cyclic normal Sylow factor of $F(V)$ of the same prime as $b$, this follows for centralization because a common Sylow of $V$ is cyclic. For a different prime $r$, a nontrivial action would remain nontrivial on its subgroup $A$ of order $r$, since the kernel of reduction has $r$-power order. In a finite splitting field for $A$ on $\Omega_1(Z(Q))$, every occurring character is nontrivial by the fixed-point-free action. The element $b$ permutes one such character in a cycle of length $|b|$. Adding the orbit of a nonzero vector in this eigenspace gives a nonzero $b$-fixed vector, impossible by invariance of nullity under field extension. Hence $b$ centralizes $F(V)$ and lies in it. The product $F(V)$ is cyclic because its different prime factors commute. This shows that $P_0$ is the unique subgroup of order $p$ in $V$, so $V\le B$.

In $M/W$ the product of all normal prime-power subgroups is its $p$-core, since any normal subgroup of order prime to $p$ would lift to one in $M$. The image of $P$ is an abelian Sylow, and therefore centralizes this $p$-core. The solvable-group argument puts that entire Sylow in the $p$-core. Thus $PW$ is normal in $M$ and Sylow conjugacy in $PW$ gives $M=W N_M(P)$. By weak closure $N_M(P)\le B$, and $W\le QV$ by the Frobenius hypothesis. This gives $M=QB$ with trivial intersection since $Q\cap B=C_Q(P_0)=1$.

Since $U$ is a Sylow of $L$, conjugacy in $L$ gives $N_G(P_0)=L B$ by $N_G(U)\le M$. The group $L\cap M$ contains $N_L(U)$ and cannot contain $L$ by hypothesis. This normalizer is maximal by double transitivity on the projective line, so $L\cap M=N_L(U)$. Consequently $B$ normalizes $U$, the unique Sylow of $L\cap M$. If $x\in C_G(U)\le M$, write $x=qb$ with $q\in Q,b\in B$. Reduction modulo $Q$ shows $b$ centralizes $U$, as $U\le B$. The projective-line argument of §1 places $b$ in $U V$, and hence $q\in C_Q(U)$. This proves (2).

## 3. A lower bound from scalar orbits

With $a$ as in (1), let $d=\operatorname{ord}_{p^a}(2)$. One has
$$
             v_2([G:N_G(P)])\ \ge\ \frac{p^2-1}{2}\,d.                \tag{3}
$$
For instance the minimum bounds at $5,7,11$ are respectively $48,72,600$.

Let $A=Q/(Q^2[Q,Q])$. Since $M$ is of characteristic two, $P$ acts faithfully on $A$ by the argument in [Centralizers.md, §2](Centralizers.md). The subgroup $P_0$ has no nonzero fixed vector there by coprime lifting of invariant cosets. Split the abelian $P$ over a finite field of characteristic two using the roots of $X^{p^a}-1$. Every character appearing is faithful on $T$ by cyclicity and the fixed-point-free action of $P_0$. Choose one with nontrivial restriction to $U$ by faithfulness. The subgroup $N_L(U)$ normalizes $P$, acting trivially on $T\le V$ and by square scalars on $U$. The orbit of this character on $U$ under those scalars has size $(p^2-1)/2$, since subtracting one from a nonidentity field scalar is an invertible endomorphism. Squaring the characters gives $d$ different restrictions to $T$, each with such an orbit. This proves $\dim_{\mathbf F_2} A\ge (p^2-1)d/2$. Since $Q\cap N_G(P)=C_Q(P)=1$, the index in (3) is divisible by $|Q|$. In particular the bound uses the order of the cyclic factor even when $P$ has exponent greater than $p$.

The action of $N_G(P)$ on $P_0$ is nontrivial when $G$ is simple nonabelian. Otherwise a generator of $P_0$ cannot be fused in $G$ to a different element of $P$. Indeed any conjugation between elements of $P$ can be adjusted by the centralizer of the target element to normalize $P$, since $P$ is abelian. Transfer to $P$ on the given generator then gives its power by $[G:P]$, nontrivial by the cycle argument of [Intersections.md, §3](Intersections.md). This contradicts perfection.

## 4. The exceptional double coset

Let $G$ act on right cosets of $M$. For a line $Y\le P$ with $Y\ne P_0$ the only fixed point is $M$. For $P_0$ the fixed set has size $p^2+1$ and $U$ acts regularly on the points other than $M$. In fact, if $Y\le M^g$ then $Y\le P^{bg}$ for some $b\in M$. For $Y\ne P_0$, both $P,P^{bg}$ lie in $C_G(Y)\le M$ by (1). Thus $g\in M$ since $N_G(P)\le M$. For $Y=P_0$, weak closure gives $bg\in N_G(P_0)$. Consequently the fixed set identifies with the cosets of $B$ in $N_G(P_0)$, giving exactly the projective line action by (2). The subgroup $T$ fixes this entire set since it centralizes $L$ and lies in $B$.

Every other $P$-orbit is free because a nontrivial stabilizer would contain a line. In particular
$$
                  [G:M]\equiv 1+p^2\pmod {p^{a+2}} .                   \tag{4}
$$
There is exactly one double coset outside $M$ whose conjugate intersection has order divisible by $p$. Indeed a common line can be moved into $P$ by $M$ and then must be $P_0$, so the claim follows by transitivity on the other $p^2$ fixed points. The representative $n$ may be taken in $L$ interchanging zero and infinity. We can take the largest $p$-intersection $D$ of Intersections.md to be $T$. To see this, $T\le M\cap M^n$ and any such intersection has rank at most one because two independent lines of a conjugate Sylow would contradict the fixed-point test. The group $T$ has the exponent of $P$, so no cyclic $p$-subgroup in an intersection can be larger.

## 5. Limits

These conclusions require the stated exceptional hypotheses. In particular (3) is only a lower bound for arbitrary group orders. Under the full uniqueness condition [Abelian.md](Abelian.md) and [CentralInvolutions.md](CentralInvolutions.md) further exclude the case where every involution in $Q$ is central there. All field operations in §1 are in dimension two over $\mathbf F_p$ and the projective line has $p^2+1$ points. In §3 the splitting field can be constructed by adjoining at most $p^a$ roots by finite polynomial search and $p^a\le |G|$. The composition, conjugacy and transfer arguments are bounded calculations on subgroups and permutation lists in the finite-table convention of $I\Sigma_1$.
