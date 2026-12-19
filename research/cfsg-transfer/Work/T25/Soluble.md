# Soluble signalizers at rank at least four

Let an elementary abelian \(p\)-group \(E\) of rank \(m\ge4\) act on a finite group \(X\). For each line \(L\le E\) suppose we have an \(E\)-invariant solvable subgroup \(K_L\le C_X(L)\) of order prime to \(p\), satisfying
\[
                  C_{K_L}(J)\le K_J\qquad(L,J\text{ lines of }E).      \tag{1}
\]
Here and below a line means a one-dimensional subspace. **Then**
\[
             X_0=\langle K_L:L\le E\rangle
          \ \text{is a solvable }p'\text{-group},\qquad
                         C_{X_0}(L)=K_L.                              \tag{2}
\]
There is no restriction on the Fitting heights or prime divisors of the values. The ambient group may be nonsolvable, and \(E\) need not act faithfully.

This is the rank-at-least-four case of the soluble signalizer functor theorem. We give a proof in the finite-table setting. The extra rank permits three hyperplanes to have a common line. Parts of the proof develop the transitivity and intersection arguments of [Kurzweil and Stellmacher, Chapter 11, §§11.1 and 11.3](https://homes.psd.uchicago.edu/~sethi/Teaching/P342-W2017/Kurzweil-Stellmacher_Theory%20of%20finite%20groups.pdf#page=318). The prime reduction in §§4–6 below does not use a Thompson factorization or classification of primitive pairs. We give precise dependencies at the end.

## 1. Preliminaries and induction

For nontrivial \(B\le E\) write \(K_B=\bigcap_{L\le B}K_L\), with the intersection here and below over lines. Thus \(K_B=C_{K_L}(B)\) whenever \(L\le B\). Write \(C=K_E\), so \(C=C_{K_L}(E)\) for every line. Call an \(E\)-invariant \(p'\)-subgroup \(Y\le X\) admissible if \(C_Y(L)\le K_L\) for all lines. Then \(C_Y(B)=Y\cap K_B\). Every \(K_B\) is admissible, by (1).

**Coprime generation.** Any noncyclic elementary \(p\)-group \(A\) acting on a \(p'\)-group \(Y\) has \(Y=\langle C_Y(H):H\text{ a hyperplane of }A\rangle\). For an \(s\)-group \(Y\), consider the vector space \(Y/(Y^s[Y,Y])\) over \(\mathbf F_s\). As operators on this space, the sum over the hyperplanes of the sums of their elements, minus \(c\) times the sum over \(A\), is \(p^{d-1}\) times the identity. Here \(d=r_p(A)\), and \(c=(p^{d-1}-1)/(p-1)\) counts the hyperplanes through any nonidentity element. The equality follows by counting coefficients since the total number of hyperplanes is \((p^d-1)/(p-1)\). Each summand before subtraction has image in the corresponding fixed space. Thus the fixed spaces span, and each fixed vector has a fixed lift by the orbit count on its fiber of size prime to \(p\). These lifts generate, since each maximal subgroup in an \(s\)-group is normal of index \(s\) by normalizer growth and contains \(Y^s[Y,Y]\). Normalizers grow on proper subgroups of an \(s\)-group by induction modulo its nontrivial center, or by counting the fixed cosets.

For general \(Y\), choose one \(A\)-invariant Sylow subgroup at each prime. Such a choice exists since the number of choices divides the order of a \(p'\)-group. The preceding argument applies to each, proving generation. In particular every admissible group lies inside \(X_0\), and every prime dividing an admissible group divides some \(|K_L|\), by applying the argument to an invariant Sylow at that prime.

**Transitivity.** For each prime \(s\), the maximal admissible \(s\)-groups are conjugate by \(C\). First note that in a \(p'\)-group on which \(E\) acts, any invariant \(s\)-subgroup extends to an invariant Sylow. A non-Sylow \(s\)-subgroup has a larger \(s\)-group in its normalizer by normalizer growth inside a Sylow. For an invariant subgroup we may therefore increase it by taking an invariant Sylow in its normalizer, which contains the original subgroup by normality. Two invariant Sylows are conjugate by an element fixed by \(E\), since their conjugators form an invariant coset of size prime to \(p\).

Assume transitivity fails. Choose maximal admissible \(s\)-groups \(S,T\) not conjugate by \(C\) with \(|D|=|S\cap T|\) greatest, where \(D=S\cap T\). Both \(N_S(D)\) and \(N_T(D)\) are larger than \(D\). Coprime generation supplies for each normalizer a hyperplane whose fixed group escapes \(D\). Take a line \(L\) in both hyperplanes. Then \(S\cap N_{K_L}(D)\) and \(T\cap N_{K_L}(D)\) both escape \(D\). They are invariant and extend to invariant Sylows in \(N_{K_L}(D)\). By the fixed-coset argument some \(c\in C\cap N_X(D)\) aligns these Sylows. Here we use right conjugation. Consequently
\[
              J=\langle(S\cap N_{K_L}(D))^c,\ T\cap N_{K_L}(D)\rangle
\]
is an admissible \(s\)-group. So is \(DJ\). Indeed \(J\) normalizes \(D\), and each fixed element of \(DJ\) has a fixed decomposition by the orbit count on its \(|D\cap J|\) decompositions. A maximal admissible \(s\)-group through \(DJ\) meets both \(S^c\) and \(T\) in strictly more than \(D\). By the choice of \(D\) they are conjugate by \(C\), a contradiction.

If \(Y\) is admissible and \(C\le Y\), then \(Y\cap S\) is Sylow at \(s\) in \(Y\) for **every** maximal admissible \(s\)-group \(S\). Indeed one invariant Sylow of \(Y\) lies in such a group, and all conjugators needed by transitivity are in \(Y\).

Let \(\pi\) be the union of the sets of primes dividing the line orders \(|K_L|\). Suppose (2) false, with \(|X|+|\pi|\) least for this \(E\), over all actions and assignments. We have \(X=X_0\) by restriction. The empty set of primes is impossible. If \(\pi=\{s\}\), transitivity gives \(K_L\le S\) for each line and any maximal admissible \(s\)-group \(S\), by taking \(Y=K_L\). Thus \(X=S\) and (2) holds. Hence \(|\pi|\ge2\).

There is no nontrivial admissible solvable subgroup \(D\) normal in \(X\). In the quotient by \(D\) the projected groups still satisfy (1), since a fixed coset in the image of \(K_L\) has a fixed lift in \(K_L\) by the orbit count on its fiber of size prime to \(p\). The line orders have no new prime, so minimality gives (2) in the quotient. Then \(X\) is soluble of order prime to \(p\), and any \(z\in C_X(L)\) agrees modulo \(D\) with an element of \(K_L\). Their discrepancy lies in \(C_D(L)\le K_L\), proving (2) already in \(X\).

Thus for every nontrivial soluble admissible \(U\) we have \(N_X(U)<X\). The restrictions \(K_L\cap N_X(U)\) satisfy (1) on this smaller group. By minimality their join, denoted \(B(U)\), is admissible and solvable. It contains every admissible subgroup normalizing \(U\), by generation from the fixed groups. In particular, for \(M\) maximal among the solvable admissible subgroups, we have
\[
                B(U)=M\quad\text{if }1\ne U\triangleleft M
                               \text{ is }E\text{-invariant}.          \tag{3}
\]

## 2. Admissible subgroups omitting a prime

Fix \(s\in\pi\). In each \(K_L\) take \(D_L\) to be the intersection of all \(E\)-invariant Hall \(s'\)-subgroups, meaning the subgroups of order prime to \(s\) and index a power of \(s\). Then \(D_L\) is the largest \(E\)- and \(C\)-invariant \(s'\)-subgroup of \(K_L\). Indeed the intersection is invariant under both, since \(C\le K_L\) centralizes \(E\). Every invariant \(s'\)-subgroup extends to an \(E\)-invariant Hall \(s'\)-subgroup by applying the soluble Hall lemma below to its product with \(E\) in \(K_L\rtimes E\) and intersecting back with \(K_L\). All such invariant Hall subgroups are conjugate by \(C\), since their conjugators in \(K_L\) form an \(E\)-invariant coset of size prime to \(p\). Hence a subgroup invariant under both \(E,C\) and lying in one Hall choice lies in all.

For completeness, the Hall lemma used here follows by induction on the order of a solvable group \(Y\). For a set of primes \(\rho\), every \(\rho\)-subgroup extends to a Hall \(\rho\)-subgroup and all Hall choices are conjugate. Take a minimal nontrivial normal subgroup \(V\) elementary abelian at a prime \(t\). Apply induction in \(Y/V\) and take the preimage \(W\) of a Hall choice there. For \(t\in\rho\) this already gives a Hall choice. Otherwise \(W/V=D\) has order prime to \(t\), and one needs complements of \(V\) in \(W\). They exist and are conjugate by \(V\), including over any subgroup of \(D\). To check this, use representatives \(u_x\) of \(x\in D\), write \(u_xu_y=f(x,y)u_{xy}\) and use addition in \(V\), with \(x\) acting by left conjugation. Associativity gives
\[
                  f(x,y)+f(xy,z)=x f(y,z)+f(x,yz).
\]
Averaging over \(z\) shows \(f(x,y)=h(x)+x h(y)-h(xy)\), with \(h(x)\) the average of \(f(x,z)\). Replacing \(u_x\) by \(-h(x)u_x\) in additive notation on the first factor gives a complement. Two sections preserving multiplication differ by \(b(x)\) with \(b(xy)=b(x)+x b(y)\). Averaging over \(y\) gives \(b(x)=v-xv\), a conjugation by \(v\). Restricting a chosen complement to the projected subgroup and applying this conjugacy there gives the required containment. Hall conjugacy follows by first aligning the quotient choices and then the complements. This proves the lemma.

Now \(C_{D_L}(J)\) is an \(E,C\)-invariant \(s'\)-subgroup of \(K_J\), so the \(D_L\) satisfy (1). They omit \(s\). **With the same ambient group** the measure in §1 has decreased, giving a solvable admissible \(s'\)-group
\[
                       B_s=\langle D_L:L\le E\rangle .
\]
It has order prime to \(s\), since every prime in a group admissible for the new values occurs in some \(D_L\), by §1. In particular **every \(E,C\)-invariant admissible \(s'\)-group lies in \(B_s\)**. Its fixed groups on the lines lie in the \(D_L\), and generate it.

## 3. Intersections on planes

Write \(O_{s'}(Y)\) for the largest normal subgroup of order prime to \(s\). We show for every prime \(s\in\pi\) and every plane \(U\le E\)
\[
                        \bigcap_{L\le U}O_{s'}(K_L)=1 .                \tag{4}
\]

Recall that the Fitting subgroup \(F(Y)=\prod_t O_t(Y)\), the product of the largest normal prime-power subgroups, satisfies \(C_Y(F(Y))\le F(Y)\) when \(Y\) is solvable. Otherwise take a minimal nontrivial normal subgroup of \(Y/Z(F(Y))\) inside \(C_Y(F(Y))/Z(F(Y))\). Its preimage has central kernel and abelian quotient by solvability. Thus it is nilpotent normal in \(Y\), impossible. Indeed any nilpotent normal subgroup has characteristic Sylow subgroups, by normalizer growth and the self-normalization of Sylow normalizers, and is therefore in \(F(Y)\). In particular for soluble \(Y\), \(O_{s'}(Y)=1\) gives \(C_Y(O_s(Y))\le O_s(Y)\), called characteristic \(s\).

First, if a noncyclic elementary \(p\)-group \(V\) acts on a solvable \(p'\)-group \(Y\), then
\[
                   \bigcap_{L\le V} O_{s'}(C_Y(L))\le O_{s'}(Y).       \tag{5}
\]
Factor out \(O_{s'}(Y)\). Fixed groups project onto fixed groups by the fixed-fiber count. In the new group the Fitting subgroup is its \(s\)-core \(P\), and \(C_Y(P)\le P\), using \(Y\) here for the quotient. Each normal \(s'\)-subgroup in (5) centralizes \(C_P(L)\), which is normal in \(C_Y(L)\). These fixed groups generate \(P\), proving (5).

For \(r_p(U)\ge2\) put \(T(U)=\bigcap_{L\le U}O_{s'}(K_L)\). This is an admissible \(s'\)-group normalized by \(E,C\), hence lies in \(B_s\). We have \(C_{T(U)}(J)=T(UJ)\) for every line \(J\). In fact if \(z\in C_{T(U)}(J)\) and \(I\le UJ\) is any line outside \(U\), then for each \(L\le U\)
\[
           z\in C_{O_{s'}(K_L)}(I)\le O_{s'}(K_{LI})
                                       =O_{s'}(C_{K_I}(L)).
\]
Apply (5) to \(K_I\) with operators \(U\). The reverse inclusion is immediate. Consequently for \(U<E\), \(T(U)\) is generated by \(T(H)\) over the hyperplanes containing \(U\), using \(E/U\) when the codimension is at least two.

Now \(T=\langle T(H):H\text{ a hyperplane}\rangle\) is an \(E\)-invariant subgroup of \(B_s\), hence solvable and admissible. For hyperplanes \(H,J\),
\[
                         [T(H),K_J]\le T(H\cap J)\le T.
\]
Indeed for every line in their intersection we take commutators with its normal \(s'\)-core. The intersection has rank at least two. Since the \(K_J\) generate \(X\) by coprime generation on each line value, \(T\triangleleft X\). By §1 it is trivial. This proves (4).

## 4. Normalizers with one Fitting prime

We use the following commuting-actions lemma. Suppose an \(s\)-group \(Q\) and a commuting automorphism \(b\) of order prime to \(s\) act on an \(s\)-group \(S\), and \(b\) fixes \(C_S(Q)\) pointwise. Then \(b\) fixes \(S\). Otherwise \(D=C_S(b)<S\) is \(Q\)-invariant. The number of \(Q\)-fixed left cosets of \(D\) is divisible by \(s\) and one is \(D\). For a fixed coset \(zD\ne D\) we have \(z^a=zd_a\) with \(d_a\in D\) for every \(a\in Q\). Then \(z^bz^{-1}\) is fixed by \(Q\), hence by \(b\). Iteration to the order of \(b\) gives \(z^b=z\), a contradiction.

It follows that for any \(s\)-subgroup \(V\) of a solvable \(Y\),
\[
                        O_{s'}(N_Y(V))\le O_{s'}(Y).                  \tag{6}
\]
In fact \(N_Y(V)\) maps onto the normalizer of the image of \(V\) modulo \(O_{s'}(Y)\), by Sylow conjugacy in \(V O_{s'}(Y)\). It therefore suffices to prove (6) with \(O_{s'}(Y)=1\). Write \(S=O_s(Y)\). The normal \(s'\)-core of \(N_Y(V)\) centralizes both \(V\) and \(C_S(V)\), normal \(s\)-subgroups of \(N_Y(V)\). By the preceding lemma it centralizes \(S\), so is trivial by characteristic \(s\).

Suppose \(P\ne1\) is an admissible \(s\)-group fixed pointwise by some hyperplane \(H\) of \(E\). Then \(B(P)\) has characteristic \(s\). Indeed, for each line \(L\le H\), \(P\le K_L\) and
\[
               B(P)\cap K_L=N_{K_L}(P)
\]
by §1. Thus \(O_{s'}(B(P))\cap K_L\le O_{s'}(K_L)\) by (6). For any hyperplane \(J\), the \(J\)-fixed group of \(O_{s'}(B(P))\) is therefore in \(T(H\cap J)=1\) by (4). These fixed groups generate, so \(O_{s'}(B(P))=1\), proving the assertion by solvability.

We deduce that **every maximal solvable admissible \(M\) has \(F(M)=O_s(M)\) for one prime \(s\)**. The Fitting subgroup is nontrivial by solvability and maximality, since some line value is nontrivial. Suppose \(Q=O_s(M)\) and \(V=O_t(M)\) are both nontrivial with \(s\ne t\). Choose \(H\) a hyperplane with \(P=C_{Z(Q)}(H)\ne1\) by coprime generation. The commuting groups \(Q,V\) both centralize \(P\), so both lie in \(B(P)\). Put \(S=O_s(B(P))\). Then
\[
                        C_S(Q)\le B(Q)=M
\]
since \(C_S(Q)\) is admissible and (3) applies. Now \(V\) normalizes \(C_S(Q)\) and is normal in \(M\), so centralizes \(C_S(Q)\) by coprime orders. Applying the commuting-actions lemma above at \(s\), with \(Q\) acting on \(S\) and with each element of \(V\), gives \([S,V]=1\). This contradicts characteristic \(s\) of \(B(P)\). This proves the assertion.

## 5. Excluding a Fitting prime on a hyperplane

For each \(s\in\pi\) choose a maximal admissible \(s\)-group \(S_s\), nontrivial since some \(K_L\) has order divisible by \(s\). We claim there exists a hyperplane \(J_s\) such that
\[
   K_{J_s}\le M,\quad
   M\text{ maximal solvable admissible}
                  \quad\Longrightarrow\quad F(M)\ne O_s(M).          \tag{7}
\]
Take a hyperplane \(H\) with \(Z=C_{Z(S_s)}(H)\ne1\). Some line \(L\le H\) has \(Z\nleq O_s(K_L)\). Otherwise for any \(t\ne s\) in \(\pi\), \(Z\) lies in the normal \(t'\)-cores on all lines of a plane of \(H\), contrary to (4). By transitivity in §1, \(S_s\cap K_L\) is Sylow at \(s\) in \(K_L\). Thus \(Z\le K_L\) centralizes \(O_s(K_L)\). It does not centralize all of \(F(K_L)\), since the Fitting subgroup of a soluble group is self-centralizing. Take \(u\ne s\) with \([Z,O_u(K_L)]\ne1\), and by coprime generation take \(J_s\) such that
\[
                [Z,W]\ne1,\qquad W=C_{O_u(K_L)}(J_s)\le K_{J_s}.
\]
In particular \([Z,W]\) is contained in the \(u\)-group \(O_u(K_L)\).

If \(M\) as in (7) had \(F(M)=O_s(M)\), then \(O_s(M)\le M\cap S_s\) by transitivity and \(C\le K_{J_s}\le M\). Thus \(Z\) centralizes \(O_s(M)\). Since \(Z\) is admissible, (3) places \(Z\) in \(M\), and self-centralization gives \(Z\le O_s(M)\). Now \(W\le M\), so \([Z,W]\) is an \(s\)-group, a contradiction. This proves (7).

## 6. Reducing all primes to two at a single hyperplane

Some \(B_s\) is nontrivial. Indeed take a nontrivial \(K_L\) and a prime \(t\) with \(O_t(K_L)\ne1\) by solvability. For any \(s\in\pi\setminus\{t\}\), this group is \(E,C\)-invariant and contained in \(D_L\) of §2.

Choose \(q\in\pi\setminus\{s\}\) with \(A=O_q(B_s)\ne1\), and a hyperplane \(H\) with \(C_A(H)\ne1\). We claim that every maximal solvable admissible \(M\) through \(K_H\) satisfies
\[
                         F(M)=O_q(M)\quad\text{or}\quad F(M)=O_s(M).
\]
Otherwise by §4 write \(F(M)=O_t(M)\) for \(t\notin\{s,q\}\). As \(C\le K_H\le M\), \(O_t(M)\) is \(E,C\)-invariant and lies in \(B_s\) by §2. Now \(C_A(H)\le K_H\le M\), and the commutator
\[
                        [C_A(H), O_t(M)]\le A\cap O_t(M)=1
\]
by normality in \(B_s\) and \(M\), respectively. This contradicts self-centralization of \(F(M)\).

Finally \(H\cap J_q\cap J_s\) contains a line \(I\) since \(m\ge4\). A maximal solvable admissible \(M\) containing \(K_I\) contains \(K_H,K_{J_q},K_{J_s}\) and \(C\). The preceding claim and (7) contradict one another. This finishes (2).

## 7. Arithmetic and sources

For the induction let the initial order of \(X\) be \(n\) and the fixed operator order be \(a\). The number of distinct prime divisors in the line values is at most \(n\). One can prove the assertion for all tables of order at most \(n\) and all actions of the fixed \(E\), increasing the measure from zero through \(2n\). Enumerate each subgroup by its membership mask and test from the tables for closure, invariance and the specified fixed group inclusions. Solvability is checked by at most \(n\) commutator iterations, closing under generation by adjoining products until the mask stabilizes. This uses at most \(n^{n^2}\) tables at any one size, \(n^{na}\) action arrays, and \(2^{na}\) assignments. Each use of normalizers or quotients decreases the first coordinate without increasing the second, and the use of \(B_s\) keeps the order and decreases the second. All terminations refer to finite multiplication tables. Hall choices in §2 can be tested on masks on at most \(na\) entries, with all averages evaluated by summation in finite vector spaces of dimension at most \(na\). The induction on the order for that separate lemma is independent of the main measure. All Fitting groups are computed by testing normal prime-power masks and multiplying them. The proof uses bounded induction in \(I\Sigma_1\), not a reflection principle.

Background for the ordinary theorem and methods includes H. Kurzweil and B. Stellmacher, [*The Theory of Finite Groups: An Introduction*](https://doi.org/10.1007/b97433), Springer, 2004, Chapter 11, 11.1.6–9 and 11.3.2 (6) and its final comparison, and P. Flavell, [*A new proof of the Solvable Signalizer Functor Theorem*](https://doi.org/10.1016/j.jalgebra.2012.12.009), *Journal of Algebra* 398 (2014), 350–363, §§2–4 and 6. Compare especially the normalizer lemma in §2 and descent by removing a prime in §6 of the latter paper. Neither external completion theorem is needed for (2).

