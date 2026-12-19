# Prime-order fixed-point-free automorphisms

**Theorem.** A finite group $A$ admitting a fixed-point-free automorphism of prime order is nilpotent.

This is the Thompson theorem needed for the regular subgroup in the Suzuki recognition step. We give a proof using only the solvable case of the normalizer formula at primes at least five, proved in [B4, Normalizer](../B4/Normalizer.md), together with the finite transfer, character and coprime arguments in this directory. For comparison, the classical Thompson normal-complement criterion uses the normalizer of the Thompson subgroup and the centralizer of the Sylow center. Here it suffices to test **every** nonidentity characteristic subgroup of one Sylow subgroup, and the prime used in this test can be chosen to be at least five.

## 1. A transfer criterion for normal complements

Let $r$ be a prime. A normal $r$-complement in $G$ means a normal $r'$-subgroup of $r$-power index. Such a subgroup equals $O_{r'}(G)$ and is characteristic. The property of having one passes to subgroups and quotients by intersection and image.

We first prove that $G$ has a normal $r$-complement if $N_G(U)$ has one for each nonidentity $r$-subgroup $U$. Fix $S\in\mathrm{Syl}_r(G)$. We show that $S$ controls conjugation at $r$ in the sense of [transfer.md §3](transfer.md). For any $1\ne U\le S$,
$$
N_G(U)=C_G(U)\,T_U\qquad(T_U\in\mathrm{Syl}_r(N_G(U))).
$$
Indeed the normal $r$-complement of $N_G(U)$ centralizes its normal $r$-subgroup $U$ by the trivial intersection, and its product with $T_U$ has full order.

Consider a conjugacy class of $r$-subgroups of $G$ of positive order greater than one and choose a member $V\le S$ with $N_S(V)$ Sylow in $N_G(V)$. Such a choice is made by taking a Sylow of the normalizer at any member of the class, which contains that member, and transporting it into $S$. We prove by descending induction on the subgroup order that every conjugation between members inside $S$ coincides there with conjugation by an element of $S$. At order $|S|$ this is the displayed factorization. For smaller order, any $x$ taking a member $U\le S$ to $V$ can be adjusted on the right by $y\in N_G(V)$ so that
$$
N_S(U)^{xy}\le N_S(V).
$$
Conjugacy of Sylows in $N_G(V)$ gives this choice. The domain $N_S(U)$ is strictly larger than $U$, so conjugation by $xy$ there is induced by a member of $S$ by induction. Conjugation by $y$ on $V$ is induced by an element of $N_S(V)$ by the displayed formula. This proves the assertion for any transporter to $V$. Composing a transporter with one from its target to $V$ treats arbitrary pairs. This is control.

If $S=1$ the complement is $G$. Otherwise $S/S'$ is nontrivial and transfer to it maps $S$ onto this quotient by [transfer.md (6)](transfer.md). Its kernel is proper normal of $r$-power index. Every nonidentity $r$-subgroup in the kernel still has a normalizer with a normal $r$-complement there. Induct on the group order to obtain a normal $r$-complement of the kernel. It is characteristic in the kernel, normal in $G$, and its index in $G$ is a power of $r$. This proves the criterion.

## 2. It suffices to test characteristic subgroups when $r\ge5$

Let $r\ge5$, $S\in\mathrm{Syl}_r(G)$ and suppose
$$
N_G(U)\text{ has a normal }r\text{-complement whenever }1\ne U\text{ is characteristic in }S .
\tag{1}
$$
Then $G$ has a normal $r$-complement.

For a solvable group with $S\ne1$, set $D(S)$ equal to the intersection of the abelian subgroups of $S$ of maximum order. It is characteristic and contains $Z(S)\ne1$. By the [solvable normalizer formula](../B4/Normalizer.md),
$$
G=O_{r'}(G)N_G(D(S)).
$$
Modulo $O_{r'}(G)$ this group has a normal $r$-complement by (1) and passage to quotients. Taking its preimage in $G$ proves the result in this case.

In general induct on $|G|$, discarding the trivial cases $S=1$ and $G=S$. Every proper subgroup containing $S$ satisfies (1) with the same $S$, hence has a normal $r$-complement. We distinguish two cases.

**Case $O_r(G)=1$.** If the assertion fails, by §1 take $1\ne U$ an $r$-subgroup such that $H=N_G(U)$ has no normal $r$-complement, maximizing the $r$-part of $|H|$ among such subgroups. Conjugate so that a Sylow $r$-subgroup $T$ of $H$ lies in $S$. Then $U\le T$. The group $H$ is proper because $O_r(G)=1$, so $T<S$ by the preceding paragraph. For every nonidentity characteristic subgroup $Z$ of $T$, its normalizer in $G$ contains $N_S(T)$, strictly larger than $T$. Thus $N_G(Z)$ has a normal $r$-complement by maximality, and so does $N_H(Z)$. Now $H$ satisfies (1) with Sylow subgroup $T$, a contradiction by induction.

**Case $U=O_r(G)\ne1$.** Put bars for the quotient by $U$. It has trivial $r$-core by taking preimages. Thus the normalizer of any nonidentity characteristic subgroup of $\bar S$ is proper in $\bar G$ and contains $\bar S$. Its preimage is a proper subgroup of $G$ containing $S$, so has a normal $r$-complement. This proves (1) in the quotient. By induction $\bar G$ has a normal $r$-complement $\bar K$, with preimage $K\triangleleft G$.

Choose, for each prime $s\mid|\bar K|$, a Sylow $s$-subgroup $\bar T$ of $\bar K$ invariant under $\bar S$. This is possible since the number of choices divides $|\bar K|$ and is prime to $r$. The preimage $H$ of $\bar T\bar S$ contains $S$. It has a normal $r$-complement, either by properness or because $H=G$ implies solvability, being an extension of prime-power factors by prime-power factors. The complement in $H$ maps bijectively to $\bar T$ by orders and the fact that $\bar T$ is the normal $r$-complement in $\bar T\bar S$. It centralizes $U$ since both subgroups are normal in $H$ and have coprime orders.

These $\bar T$ generate $\bar K$ since their orders together include every prime-power part. Hence $C=C_K(U)$ maps onto $\bar K$ and has central Sylow $r$-subgroup $C\cap U=Z(U)$. Transfer to that subgroup is surjective by the prime-to-$r$ index formula for a central Sylow, giving a characteristic normal $r$-complement $C_0$ of $C$. Since $C$ is normal in $G$, $C_0$ is normal in $G$ and has order $|\bar K|$, as required. This proves (1) in both cases.

## 3. The solvable fixed-point-free case without an odd-order restriction

Let $P$ be the prime-order automorphism group acting on $A$, with $C_A(P)=1$. Put $p=|P|$. We have $p\nmid|A|$ by the orbit count. Every invariant subgroup and invariant quotient inherits fixed-point-freeness, for the latter by applying orbit counting on a coset.

We first allow $A$ solvable of arbitrary order. The proof in [coprime.md §3](coprime.md) applies if for every $P$-invariant Sylow $s$-subgroup $S$ and every $r\ne s$, $S$ centralizes $O_r(A)$. For completeness here is a direct argument for that fact even when $s=2$. If $S\ne1$, let $B$ be the image of $S$ acting on $O_r(A)$. It is an $s$-group with a fixed-point-free $P$-action by the quotient observation. If $B\ne1$, take its nontrivial characteristic elementary abelian subgroup $Y=\Omega_1(Z(B))$. Since $P$ acts freely on $Y\setminus\{1\}$, $[Y,P]=Y$ by the injective difference map for a generator of $P$.

The semidirect product $Y\rtimes P$ acts on $O_r(A)$ with coprime orders. Use the characteristic series obtained by repeatedly taking the subgroup killed by $r$ in the center of the current quotient, and lifting it. Its factors are elementary abelian and the action of $P$ is fixed-point-free on each. Extend each factor to a finite splitting field for $X^s-1$. If $Y$ acts nontrivially there, a nontrivial common weight for $Y$ has orbit length $p$ under $P$, since an invariant weight kills $[Y,P]=Y$. A nonzero vector in its weight space summed over the orbit gives a nonzero fixed vector, impossible since fixed-space dimension is unchanged by the field extension. Thus $Y$ acts trivially on all factors. It acts trivially on $O_r(A)$ by the coprime lifting argument of [coprime.md §2](coprime.md), contradicting the choice of $Y$ in the faithful image $B$.

Therefore $S$ centralizes all the factors $O_r(A)$ with $r\ne s$. The Fitting argument of [coprime.md §3](coprime.md) now proves nilpotence without any restriction on the parity of $|A|$.

## 4. The general case

A group whose only prime divisors are two and three is solvable. Here is the exact character argument needed. By induction on order it suffices to exclude a nonabelian simple group $G$ of that form, as one can otherwise use a proper nontrivial normal subgroup and its quotient. A group of prime-power order is solvable. In the remaining case take a central involution $u$ of a Sylow 2-subgroup. Its conjugacy class has size a power of three greater than one. As in [frobenius.md §1](frobenius.md), the regular character identity at $u$ gives a nonprincipal irreducible character with degree prime to three and nonzero value at $u$. The class sum acts by a rational algebraic integer, forcing $u$ to act by a scalar. A nonprincipal irreducible representation of a simple group is faithful, making $u$ central in $G$, impossible.

Now induct on $|A|$ for the fixed-point-free theorem. If $A$ has a proper nontrivial $P$-invariant normal subgroup, that subgroup and its quotient are nilpotent by induction, so $A$ is solvable. Section 3 finishes the proof. Otherwise we can assume $A$ is nonsolvable, so choose a prime $r\ge5$ dividing $|A|$ by the preceding paragraph. Choose a $P$-invariant Sylow $r$-subgroup $S$ of $A$ by the orbit count. For every nonidentity characteristic subgroup $Z$ of $S$, $N_A(Z)$ is $P$-invariant and proper, since $Z$ cannot be normal in $A$. By induction it is nilpotent, so it has a normal $r$-complement. Section 2 gives a normal $r$-complement in $A$. It is a proper nontrivial characteristic subgroup because $A$ is nonsolvable, contrary to our assumption. This completes the proof.

## 5. Arithmetic scope

All inductions can be implemented over the subgroups and subquotients of one fixed group table. The fixed-point-free automorphisms on the smaller sections can be kept as restricted and induced permutation tables. For the complement induction, the finite tests include all Sylows and all characteristic subgroups, tested by automorphism tables of size bounded by the factorial of the group order. The class sum and transfer calculations use the operations in [v2 §§4 and 27](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). The field adjunction bounds of [coprime.md §4](coprime.md) apply in §3. This gives bounded predicate traces and existential induction. The theorem uses no odd-order theorem or simple-group classification input.
