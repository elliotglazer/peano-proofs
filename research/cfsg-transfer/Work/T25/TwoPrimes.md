# Two primes in the line groups, with no height restriction

Assume the setting of [Completion](Completion.md) with operator rank \(m\ge4\) and all \(K_L\) solvable of orders divisible only by two fixed primes \(q,r\), both different from \(p\). Then the conclusion of the theorem there holds **without its Fitting height hypothesis**. The primes \(q,r\) need not be two and three. With just one prime, [Signals S1](Signals.md) suffices.

This proof adapts the transitivity, uniqueness and final center comparison from [Kurzweil and Stellmacher, Chapter 11, 11.1.7–9, 11.2.2 and the last part of 11.3.2](https://homes.psd.uchicago.edu/~sethi/Teaching/P342-W2017/Kurzweil-Stellmacher_Theory%20of%20finite%20groups.pdf#page=318). The extra operator rank here avoids the Thompson factorization or primitive-pair alternatives. We give the details, including how we force a single Fitting prime. None of those more general alternatives is used.

## T1. Invariant Sylow subgroups

As in Completion, \(K_B=\bigcap_{L\le B}K_L\) for \(1\ne B\le E\), where \(L\) runs through the lines. Call an \(E\)-invariant \(p'\)-group \(Y\le X\) admissible if \(C_Y(L)\le K_L\) for every \(L\). Every \(K_B\) and every invariant subgroup of an admissible group is admissible. Moreover every prime dividing an admissible group divides some \(K_L\). Take an invariant Sylow subgroup at that prime, and use coprime generation on it. When one admissible group normalizes another their product is admissible. Indeed every fixed element has a fixed decomposition in the two factors by the orbit count on the set of decompositions, of size the order of their intersection. The same proof works if the product is a subgroup. We use solvability of such a product only with a normal factor, or when the product is a prime-power group.

Put \(C=K_E\). For each prime \(s\ne p\) the maximal admissible \(s\)-groups are conjugate under \(C\). This transitivity needs neither solvability nor the two-prime assumption. Suppose otherwise and take nonconjugate maximal groups \(P,T\) with \(|P\cap T|\) largest. Write \(D=P\cap T\). The groups \(N_P(D),N_T(D)\) are larger than \(D\) by normalizer growth. By coprime generation each has a hyperplane fixed group escaping \(D\). Take a line \(L\) common to the two hyperplanes. Both \(P\cap N_{K_L}(D)\) and \(T\cap N_{K_L}(D)\) now escape \(D\). These subgroups are \(E\)-invariant. In \(N_{K_L}(D)\) they extend to invariant Sylow \(s\)-subgroups and these are conjugate under the fixed group there, by the normalizer and fixed-coset argument in Completion G4. That fixed group lies in \(C\).

Thus for some \(c\in C\cap N_X(D)\) the join
\[
             J=\langle (P\cap N_{K_L}(D))^c,\ T\cap N_{K_L}(D)\rangle
\]
is an admissible \(s\)-group. So is \(DJ\). A maximal admissible \(s\)-group through \(DJ\) intersects \(P^c,T\) in strictly more than \(D\), contradicting maximality of the chosen intersection.

For any admissible \(Y\) containing \(C\), and any maximal admissible \(s\)-group \(S\), it follows that \(Y\cap S\) is Sylow in \(Y\). Indeed an invariant Sylow of \(Y\) lies in some such maximal group and the conjugators are in \(Y\). This applies in particular to every \(K_B\).

## T2. Consequences of minimality

Suppose the assertion false and minimize the ambient order \(|X|\). We have \(X=\langle K_L\rangle\) by restriction. No nontrivial normal solvable admissible subgroup \(D\) of \(X\) exists. Otherwise in \(X/D\) take the projected line groups, which remain compatible by the fixed-fiber argument of Completion G3. The quotient is a soluble \(p'\)-group with the prescribed fixed groups by minimality, whence so is \(X\), since \(C_D(L)\le K_L\). For each nontrivial admissible solvable subgroup \(U\), \(N_X(U)<X\) and the assignment \(K_L\cap N_X(U)\) therefore has a soluble completion. Write \(B(U)\) for that completion. It contains **every** admissible group normalizing \(U\), by coprime generation, and is itself admissible and solvable.

Let \(\mathcal M\) be the maximal solvable admissible subgroups. For any \(M\in\mathcal M\) and any nontrivial \(E\)-invariant subgroup \(U\triangleleft M\), we have \(B(U)=M\). Also if a single \(M\) contains the line groups of a plane, then \(M=X\) since the plane acting on each \(K_L\) gives generation by its lines' fixed groups. This is impossible because then \(X\) would already be admissible and solvable with the required fixed groups.

For \(s=q,r\) we have
\[
              \bigcap_{L\le U}O_s(K_L)=1
                \qquad\text{on every plane }U.                       \tag{2}
\]
Otherwise Completion G2 gives a nontrivial normal solvable admissible \(s\)-group.

## T3. A uniqueness lemma

We first verify a normalizer fact. For solvable \(Y\) and any \(s\)-subgroup \(S\) of \(Y\),
\[
                 O_{s'}(N_Y(S))\le O_{s'}(Y).                          \tag{3}
\]
Modulo \(O_{s'}(Y)\), \(Y\) has characteristic \(s\) since its Fitting subgroup is its \(s\)-core. The normalizer projects onto the normalizer of the image of \(S\), by Sylow conjugacy in \(S O_{s'}(Y)\). In a group of characteristic \(s\), an \(s'\)-normal subgroup of that normalizer centralizes \(C_{O_s(Y)}(S)\), a normal \(s\)-subgroup, using \(Y,S\) temporarily for the projected objects. It therefore centralizes \(O_s(Y)\) by the commuting-actions lemma of [Constrained C1](Constrained.md), and is trivial. This proves (3).

Suppose \(M\in\mathcal M\) and \(D\le F(M)\) is \(E\)-invariant with \(D_q,D_r\) its two Sylow groups both nontrivial. We claim \(M\) is the unique member of \(\mathcal M\) containing \(D\). Suppose otherwise and choose a failure with \(|D|\) largest. For either \(s=q,r\), let \(t\) be the other prime. We first show that \(B(D_s)\) is contained in \(M\) and in no other member of \(\mathcal M\). If \(D_s=O_s(M)\) this follows from T2. Otherwise
\[
                N_{O_s(M)}(D_s)\ O_t(M)
\]
is an invariant subgroup of \(F(M)\) strictly larger than \(D\), lies in \(B(D_s)\) and has both primes. The choice of \(D\) gives the assertion.

For any \(H\in\mathcal M\) through \(D\), we have \(N_H(D_s)\le B(D_s)\le M\). Hence \(D_t\le O_{s'}(N_H(D_s))\) by intersecting with \(O_t(M)\), and (3) gives
\[
                        D_t\le O_{s'}(H)=O_t(H).
\]
This is the use of the restriction to two primes. Applying it for both choices yields \(D\le F(H)\). Now \(B(D_s)\le H\) as well. If \(D_s=O_s(H)\) this is immediate. Otherwise the same larger subgroup with \(H\) in place of \(M\) has the uniqueness property by maximality of \(|D|\). Thus \(H=M\), proving the claim.

Every \(M\in\mathcal M\) consequently has Fitting subgroup at just one prime. If it had both, take a hyperplane centralizing a nonidentity member of \(O_q(M)\) and another doing so for \(O_r(M)\), using coprime generation. The two hyperplanes share a **plane** \(U\) since \(m\ge4\). Then \(D=C_{F(M)}(U)\) has both primes, and every \(K_L\) with \(L\le U\) contains \(D\) by admissibility. Each such \(K_L\) is solvable admissible, so the uniqueness claim puts all of them in \(M\), contrary to T2. A maximal group is nontrivial since some \(K_L\ne1\), and its Fitting subgroup is nontrivial by solvability.

## T4. Crossing two hyperplanes

For \(s=q,r\) let \(S_s\) be a maximal admissible \(s\)-group, nontrivial since the prime occurs in some value. Choose a hyperplane \(H_s\) with \(1\ne Z_s=C_{Z(S_s)}(H_s)\). By (2) some \(L_s\le H_s\) has \(Z_s\nleq O_s(K_{L_s})\). Now \(Z_s\le C_{S_s}(L_s)\) centralizes \(O_s(K_{L_s})\), since \(S_s\cap K_{L_s}\) is Sylow by T1. It cannot also centralize \(O_t(K_{L_s})\) at the other prime, by self-centralization of the Fitting subgroup. Thus a hyperplane \(J_s\) satisfies
\[
       [Z_s,T_s]\ne1,\qquad T_s=C_{O_t(K_{L_s})}(J_s),
\]
by coprime generation. In particular this commutator lies in a \(t\)-group and \(T_s\le K_{J_s}\).

Choose a line \(I\le J_q\cap J_r\), and \(M\in\mathcal M\) containing \(K_I\), thus also \(C\). Write \(F(M)=O_s(M)\) by T3. Then \(O_s(M)\le S_s\) by T1. Consequently \(Z_s\) centralizes \(O_s(M)\) and \(Z_s\le B(O_s(M))=M\) by T2. Self-centralization gives \(Z_s\le O_s(M)\). But \(T_s\le K_I\le M\), so \([Z_s,T_s]\) lies in an \(s\)-group, a contradiction. This proves the theorem.

## T5. Interpretation

The proof uses induction over tables of order at most \(n=|X|\), maps from the fixed elementary operator group into their permutations, and lists of subsets, as in [Signals S5](Signals.md). Maximal solvable groups are selected by testing the derived series to depth at most \(n\) on the at most \(2^n\) masks. Normalizer and conjugation searches in T1–T4 cost no more than the same bounded enumerations. Solvability of groups with only two prime divisors is not used as an additional theorem. It suffices to assume the individual line values soluble, as stated.

[Completion G5](Completion.md) now applies if just one elementary group of rank at least four has soluble values with the two-prime bound, assuming (1) and equivariance throughout the marked pairs. Neither the bound on the set of primes nor the local solvability checks need to be repeated on the other triples.
