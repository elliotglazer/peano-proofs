# Elimination of the odd field factor in both Sylow shapes

The argument works in the wreathed and semidihedral cases before proving that the local determinant-one subgroup has a lift centralizing the odd core. It uses [the interior weights argument](rep-field-borel.md) for the split projective point stabilizer. In particular, no field elimination obtained *after* a centralizing lift is imported here.

## 1. Statement and input

Let \(G\) be a nonabelian simple finite group in either of the two cases of [the common fusion argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/fusion.md). Write \(E=\langle i,j\rangle\) for the four-group of that argument, taken in the base in the wreathed case, and \(l=ij\). All involutions are conjugate and \(N_G(E)\) induces \(S_3\) on \(E^\#\). For \(i\in E^\#\) put
\[
 H_i=C_G(i),\qquad O_i=O_{2'}(H_i),\qquad
 \pi_i:H_i\longrightarrow H_i/O_i=Y_i\rtimes\Gamma .
\]
Here and below all ordered choices of different letters in \(E^\#\) are permitted. The local quotient and its parameters are as in [the centralizer argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/centralizer.md), using the simple dihedral identification. We write \(q\) for its odd prime power and use the following common notation.
\[
\begin{array}{c|ccc}
 & h=\delta q & c=(q-\delta)_2 & k\\ \hline
 \text{wreathed} & h\equiv1\bmod4 & m\ge4 &(q-\delta)/c\\
 \text{semidihedral} & h\equiv-1\bmod4 & 2 &(q-\delta)/c
\end{array}
\]
Thus \(k\) is odd and \(c\) denotes the order of the scalar 2-subgroup in \(Y_i\). In the semidihedral case the separate parameter called \(m\) in the earlier notes is \((q+\delta)_2\). The group \(Y_i\) has cyclic center of order \(c\) and quotient \(X={\rm PGL}_2(q)\). The field group \(\Gamma\) is cyclic of odd order \(g\).

**Theorem.** Under these local conclusions and the two character inputs below, \(g=1\).

The first character input is the absence of a nontrivial odd-order linear character of \(H_i\) invariant on \(C_G(E)\) under \(N_G(E)\). This is [the wreathed twist theorem](wc-twist.md) or [the semidihedral twist theorem](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-twist.md). For invariance, the character is restricted first. The second input is one ordinary irreducible \(\chi\) of \(G\), of degree \(d<2q^2\), with the following values. Put
\[
 C=C_G(E),\qquad K=O_{2'}(C),\qquad A_i=C_{O_i}(E)=O_i\cap K.
\]
For \(x\in O_i\) and \(u\in K\) with \(\pi_j(u)\in Y_j\) we use
\[
 \chi(ix)=\chi(i),\qquad |\chi(i)|\ge q-1,\qquad
 \chi(ju)=\epsilon\bigl(d_*+\delta c k\,[u\in A_j]\bigr),           \tag{1}
\]
where \(\epsilon=\pm1\), and \(d_*=2\) in the wreathed case and \(1\) in the semidihedral case. Square brackets denote a truth value. The assumption on \(u\) in (1) is essential. No character formula on a nonidentity field coset will be needed.

For the wreathed case take the signed position \(p\) of [the degree calculation](wc-degrees.md), already of positive degree \(q(q+\delta)\), so \(\epsilon=1\). Its value on the indicated section is \(A_0+B_0\) by [the even columns](wc-even.md). For the semidihedral case take the ordinary character underlying either \(\widehat B_0\) or \(\widehat B_1\) in [the global calculation](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-columns.md), with sign \(\epsilon\) converting that signed row to the ordinary character. Their signed degrees are
\[
                   X_0,\qquad -q^2(X_0-1)/(X_0-q^2).
\]
If \(|X_0|\ge2q^2\), the absolute value of the second is strictly smaller than \(2q^2\), including equality in the hypothesis. The even evaluations in [the semidihedral twist argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-twist.md) give \(B_0\) or \(B_1\) on the indicated section. In both cases the quotient image of \(u\) here is in the odd part of the first torus described below. Its nonidentity members have the regular value in [the wreathed table](w-local.md) or [the semidihedral table](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-local.md). The change from that value to the one at the identity of the torus is \(h-1=\delta c k\). This proves (1).

## 2. Torus coordinates and field maps

Write \(\gamma_i:H_i\to\Gamma\) for projection. Identify the three copies of \(\Gamma\) by conjugation in \(N_G(E)\), which is independent of choices since differences in the transporting elements act by inner conjugation in the corresponding \(H_i\) and the target is abelian. Thus \(N_G(E)\) permutes the three maps on \(K\).

We recall the local facts used before controlling \(O_i\). There is a Sylow 2-subgroup \(B\) of \(C\), the full base in the wreathed case and \(E\) itself in the semidihedral case, such that
\[
 C=K\rtimes B,\quad [K,B]\le A_i,\quad
 K/A_i=T_i\rtimes\Gamma,\quad |T_i|=k,\quad T_i\text{ cyclic}.      \tag{2}
\]
The projection of \(B\) into \(Y_i\) contains its center. In \(X\) its image is the full subgroup of order \(c\) in the projective torus of order \(q-\delta\). We use \(T_i\) for the odd torus *in the quotient* in (2). In particular its use does not require a subgroup lifting it that commutes with \(O_i\).

In detail, for \(j\ne i\) the centralizer of \(\pi_i(j)\) in \(Y_i\) is the first torus in the respective local table, of order \(c(q-\delta)\) with 2-part of order \(c^2\). The odd part is identified with its image in the projective group. The centralizer in the full quotient maps onto \(\Gamma\) since the noncentral involutions of \(Y_i\) are conjugate there. The map of \(C\) onto this centralizer is surjective by conjugacy of involution lifts over \(O_i\), with kernel \(A_i\). The 2-part of that normal torus is central in the full image. Indeed every member there fixes its involutions as it lifts from \(C\), and the kernel of reduction modulo two on the automorphisms of \(C_c^2\) is a 2-group. The residual action through the field group has odd order. Transfer onto the central Sylow group gives a normal odd complement, whose preimage is \(K\). These arguments also give \([K,B]\le A_i\). For a splitting over the field group take the projective involution represented over its fixed field as in [the centralizer calculation, §4](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/centralizer.md). In the split case use the rational diagonal reflection. In the nonsplit case take a trace-zero matrix with opposite eigenvalues in the quadratic extension. The induced pure field generator centralizes the projective involution. On lifting, its discrepancy at the involution belongs to the central scalar 2-group and is killed by its odd order since that group is fixed pointwise. Thus an odd-order lift of the generator centralizes the involution itself. Conjugating in \(Y_i\) gives the claimed form at \(j\).

Assume \(g>1\), so \(g\ge3\), \(q=b_0^g\) for an odd prime power \(b_0\ge3\), and \(q\ge27\). The generator of \(\Gamma\) given on the field by the \(b_0\)-power map acts on \(T_i\) by exponent \(\delta b_0\), up to inversion for the conjugation convention. Indeed the split eigenlines are rational, while the nonsplit pair is interchanged by the \(b_0\)-power map. In the latter case \(g\) is odd. In projective torus coordinates the eigenvalue ratio is inverted by interchange. Equivalently, of the two exponents \(b_0,-b_0\) only the sign \(\delta\) has \(g\)-th power one modulo \(k>1\). The assertions hold after replacing the field projection by its inverse uniformly. Since \((q-\delta)/(b_0-\delta)\) is odd, \((b_0-\delta)_2=c\). With \(K_0=\bigcap_{i\in E^\#}\ker(\gamma_i|_K)\), we have
\[
 K'\le K_0,\qquad
 |\pi_i(K')|=\frac{k}{\gcd(k,b_0-\delta)}
            =\frac{q-\delta}{b_0-\delta}.                        \tag{3}
\]
This is the commutator subgroup in the metacyclic quotient (2). In particular the image in \(X\) of \(BK_0\) on the \(i\)-side is a cyclic torus subgroup of order at least
\[
                 c\,\frac{q-\delta}{b_0-\delta}>\sqrt q,\qquad
                 c\,\frac{q-\delta}{b_0-\delta}>4 .               \tag{4}
\]
For example the ratio without the factor \(c\) is at least \((q-1)/(b_0+1)\), and \(2(q-1)>(b_0+1)\sqrt q\) follows from \(b_0\le q^{1/3}, q\ge27\).

On \(K\), for each pair of distinct indices, the homomorphism
\[
                             \gamma_i/\gamma_j:K\to\Gamma          \tag{5}
\]
is onto. Otherwise all such images are the same proper subgroup by the permutation action and our choice of identifications. A nonprincipal character of its quotient in \(\Gamma\), composed with \(\gamma_i\), agrees on \(K\) with the corresponding characters at both other letters. This character of \(H_i\) has odd order and is trivial on \(B\), as are its transported characters. Hence the three agree on \(C\), contradicting the twist input.

## 3. A primitive prime and independent coordinates

There is an odd prime \(\ell\mid k\) with
\[
                 {\rm ord}_{\ell}(\delta b_0)=g,\qquad \ell\ge 7. \tag{6}
\]
Here is a direct proof covering all parameters in use. Put \(a=\delta b_0\), so \(a^g-1=\delta(q-\delta)\). The positive integer \(|\Phi_g(a)|\), for the cyclotomic polynomial of order \(g\), divides \(|a^g-1|\) and is odd. The latter statement follows since the ratio \((a^g-1)/(a-1)\) is odd. It has the lower bound
\[
                       |\Phi_g(a)|\ge (b_0-1)^{\varphi(g)}.
\]
One finite arithmetic justification takes the product of \(a-\zeta^u\) over primitive exponents. In the cyclotomic field, each factor times its conjugate is
\[
 (b_0-1)^2 + b_0(1-\delta\zeta^u)(1-\delta\zeta^{-u}).
\]
Expand the product and apply the normalized rational trace of Volume I. Every nonconstant summand has nonnegative trace since it is a nonnegative rational multiple of a product times its conjugate. The product is the rational square \(\Phi_g(a)^2\). This proves the bound without an ordering of the cyclotomic field.

If an odd prime \(r\) divides \(\Phi_g(a)\), let \(d={\rm ord}_r(a)\), so \(d\mid g\) and \(d\mid r-1\). For \(n\ge1\),
\[
        \nu_r(a^{dn}-1)=\nu_r(a^d-1)+\nu_r(n).
\]
This follows by binomial expansion, first for powers prime to \(r\) and then for successive \(r\)-th powers. Among cyclotomic factors of \(a^{dn}-1\), only those of index divisible by \(d\) can contain \(r\). Comparing the product over divisors of \(n\) in this equality, or inducting over these divisors, shows that for \(g>d\) the only possibility is \(g=d r^v\), \(v\ge1\), and then \(r\) occurs exactly once. Such \(r\) must be the largest prime divisor \(P\) of \(g\). If all factors were of this kind then \(|\Phi_g(a)|\le P\). Yet \(\varphi(g)\ge P-1\) by the prime-power product formula, and \(2^{P-1}>P\) for odd \(P\ge3\). This gives (6), since \(\ell\equiv1\bmod 2g\) and \(g\ge3\). The elementary polynomial factorization and finite trace operations are those of Volume I, Chapter 3.

For each letter the map \(K'\to T_i\) contains the full Sylow \(\ell\)-subgroup of \(T_i\) by (3) and (6). In fact the simultaneous image in \(T_i\times T_j\times T_l\) contains those three Sylow subgroups **independently**. To prove this, retain only the \(\ell\)-parts by taking a suitable common power, using the Chinese remainder theorem. Write the product of the three \(\ell\)-groups additively. The image is stable under conjugation by \(K\), which acts on the three coordinates by the respective exponents \(e_i(x),e_j(x),e_l(x)\) prescribed by (2). By (5)–(6), for each \(j\ne i\) choose \(x_j\in K\) with \(e_i(x_j)-e_j(x_j)\) a unit modulo \(\ell\). Subtract the scalar endomorphism \(e_j(x_j)\) from the action of \(x_j\). This kills the \(j\)-coordinate and acts invertibly on the \(i\)-coordinate. Composing for the two other letters isolates the whole \(i\)-coordinate. This proves the claim. In particular \(A_i\) maps onto both of the other torus \(\ell\)-parts independently, since the isolated lift at either of those coordinates has trivial \(i\)-image.

## 4. The first derived term with trivial field images

For \(v\ge0\) write \(A_i(v)=C_{O_i^{(v)}}(E)\) with \(A_i(0)=A_i\). Choose \(n\) least such that \(\gamma_j(A_i(n))=1\) for \(j\ne i\). This exists by odd-order solvability in Volume I. The least index is the same for every ordered pair by \(N_G(E)\). Put
\[
 U_i=O_i^{(n)},\qquad A_i^*=A_i(n),\qquad R=\bigcap_{i\in E^\#} A_i^* .
\]
All \(A_i(v)\) are normal in \(C\), are permuted by \(N_G(E)\), and \(A_i^*\le K_0\). In the last assertion \(\gamma_i(A_i^*)=1\) from the definition of \(O_i\), and the other two field images are trivial by the choice of \(n\).

We still have independent \(\ell\)-parts in the \(j,l\) images of \(A_i^*\). Induct from \(v=0\) using the preceding paragraph. If \(v<n\), choose an element of \(A_i(v)\) with nontrivial \(j\)-field image. It acts without fixed points on the nonidentity elements of the \(j\)-torus \(\ell\)-part by (6). Taking commutators with elements of \(A_i(v)\) whose simultaneous images have only this coordinate nontrivial gives its entire \(\ell\)-part, still with trivial \(l\)-coordinate. These commutators belong to
\[
                          A_i(v)'\le A_i(v+1).
\]
Exchanging \(j,l\) finishes the induction. In particular
\[
             b=|\pi_j(A_i^*)|\mid k,\qquad \ell\mid b,\qquad s=k/b. \tag{7}
\]
The \(j\)-image here is cyclic inside \(T_j\). The deliberate use of \(U_i\) allows us to work with linear characters of this image, even if the \(j\)-image of the original \(A_i\) has nontrivial field part. The case \(n=0\) is included throughout.

## 5. Mandatory character labels

Fix the ordered triple \(i,j,l\) and abbreviate \(U=U_i\), \(A=A_i^*=C_U(j)\). Let
\[
 \mathcal D=(\pi_j(A))^\vee\le {\rm Irr}(A),\qquad
 \mathcal D_*=\{\alpha\in\mathcal D:\ell\mid |\alpha|\}.
\]
Characters of the quotient are inflated here, and the order of a linear character is its multiplicative order. We have
\[
             |\mathcal D|=b,\qquad |\mathcal D_*|\ge(1-1/\ell)b .
                                                                    \tag{8}
\]
By the independence at the end of §4 a member of \(\mathcal D_*\) is nontrivial on the part supported at \(j\) alone. In particular it cannot also factor through \(\pi_l|_A\). Conjugation by \(K\) on \(\mathcal D\) is by powers via \(\gamma_j\), since the \(j\)-image of \(A\) lies in \(T_j\). The subgroup \(B\) acts trivially by (2). On any member of \(\mathcal D_*\) the action of the field group is faithful by (6).

We recall the involution coset correspondence in the precise form needed here. For a \(j\)-invariant irreducible \(\lambda\) of \(U\), extend it to \(U\langle j\rangle\) with the sign making
\[
                         \tilde\lambda(ja)=\alpha(a)
                     \qquad(a\in A)
\]
irreducible on \(A\). This is possible and defines a bijection between the \(j\)-invariant irreducibles of \(U\) and all irreducibles of \(A\). Indeed a \(j\)-intertwiner can be scaled to square one, giving two extensions differing by sign on the coset. The displayed function before choosing signs is integral virtual on \(A\) by the two eigenspaces. Its scalar products are those on \(jU\) with denominator \(|U|\), since conjugations by \(U\) partition \(jU\) into equal fibers according to the involution power, and the fiber of \(j\) is \(jA\). Subtracting the scalar products over \(U\) from twice those on \(U\langle j\rangle\) gives an orthonormal list on the coset, one extension per invariant irreducible. The other irreducibles of the overgroup vanish on \(jU\) by their interchanged isotypic spaces. The list therefore spans the coset class functions. Two points of \(jA\) conjugate under \(U\) are conjugate by \(A\) since the involution powers agree. Hence this is a full orthonormal integral virtual list on \(A\), giving the assertion. The correspondence commutes with conjugation by \(C\). An element of \(N_{H_i}(E)\) exchanging \(j,l\) also transports the correspondence, because \(j\) and \(l=ij\) act identically on \(U\). On linear characters the correspondence is simply restriction, injective on the \(j\)-fixed ones.

Call \(\lambda\) required if its corresponding \(\alpha\) belongs to \(\mathcal D_*\). Let \(V\) afford \(\chi\) and let \(V_\lambda\) be its \(U\)-isotypic space, with multiplicity \(d_\lambda\) and irreducible degree \(n_\lambda=\lambda(1)\). Then
\[
                d_\lambda\ge cs,\qquad
                \dim V^U\ge q-1 .                                 \tag{9}
\]
For the first assertion, evaluate (1) at \(ja\), \(a\in A\). We have
\[
                 \chi(ja)=\epsilon\left(d_*+\delta c s
                                      \sum_{\alpha\in\mathcal D}\alpha(a)\right)
\]
by \(A\le K_0\) and (7). In this trace the interchanged \(U\)-spaces contribute zero. On an invariant space the representing operator of \(j\) is the extension intertwiner tensored with an involution on the multiplicity space, by the commutant calculation. The coefficient at each required \(\alpha\) is its multiplicity-space trace and has absolute value \(cs\). For the second assertion, averaging \(\chi(ix)\) over \(x\in U\) gives the trace of \(i\) on \(V^U\), proving the bound. It also shows this space is disjoint from all spaces in the required orbits.

The \(O_i\)-orbit of a required \(\lambda\) has odd size \(N\). Exactly
\[
                      t=|\gamma_j(A_i)|                           \tag{10}
\]
members of that orbit are \(j\)-fixed and they are all required. In fact, if two \(j\)-fixed labels are conjugate by \(O_i\), their transporter is a \(j\)-invariant coset of odd size and has a \(j\)-fixed member. Thus the fixed labels are the \(A_i\)-orbit, of size \(t\) by (6) and (8). Also \(t\mid N\). To see this, let \(D\) be the stabilizer of \(\lambda\) in \(O_i\). For each prime choose a \(j\)-invariant Sylow subgroup \(P\) of \(D\) inside a \(j\)-invariant Sylow subgroup \(Q\) of \(O_i\). Such a \(P\) exists by oddness of the Sylow set. Any invariant prime-power subgroup is contained in an invariant Sylow subgroup, by growing it in its normalizer quotient if necessary. The fixed subgroups \(C_P(j),C_Q(j)\) are Sylow in the corresponding fixed groups. Indeed all invariant Sylows are conjugate by a fixed element by the odd transporter argument, and they accommodate every fixed subgroup at the prime. The inequality
\[
                  [C_Q(j):C_P(j)]\le [Q:P]
\]
now follows since \(P\cap C_Q(j)=C_P(j)\). This proves divisibility at each prime. In particular \(N>t\) costs a factor of at least three.

## 6. Projective stabilizers

Write \(H_i^0=\pi_i^{-1}(Y_i)\) and \(\rho:H_i^0\to X={\rm PGL}_2(q)\) for the projective projection. Fix a required \(\lambda\) and set
\[
                    J_\lambda=\rho((H_i^0)_\lambda).
\]
Here the subscript denotes stabilizer for conjugation on the irreducible labels of \(U\). The group \(BK_0\) fixes \(\lambda\), since it fixes \(\alpha\) and centralizes \(j\). Hence \(J_\lambda\) contains the torus subgroup of (4), and \(\ker\rho\) is \(O_i\) times a cyclic 2-group in \(B\) fixing \(\lambda\). Thus the \(\ker\rho\)-orbit of \(\lambda\) is its \(O_i\)-orbit.

Use the two eigenlines of the indicated torus in the projective line over the quadratic extension. No element of \(H_i^0\) whose projective image swaps this pair can send a required label to a required label. Indeed such a swap carries \(\pi_i(j)\) to \(\pi_i(l)\) in \(Y_i\). This is the swap of the two opposite eigenvalues of the lifted involution in the wreathed case, and multiplication of the outside involution by the central sign in the semidihedral torus. More explicitly, in the latter case the representative on the determinant-one layer is trace zero, and an interchange conjugates it to its negative. A determinant-one interchange of square the central involution conjugates the chosen outside involution to its product with the center, by the same trace-zero lift calculation in [the local plane coordinates](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-local.md). Any other interchange differs by the torus centralizing it. Correcting the lift by \(O_i\) thus gives an element interchanging \(j,l\) in \(N_{H_i}(E)\). This takes the label on \(A\) to one factoring through the \(l\)-image, which cannot be required by the independent \(\ell\)-parts. An additional conjugation by \(O_i\) between \(j\)-fixed labels is realized by \(A_i\), preserving the property of factoring through the \(l\)-image. This proves the assertion for every lift. In particular \(J_\lambda\) contains no swap.

Here is a useful elementary overgroup argument for such a large torus subgroup. Let \(J\le X\) contain a subgroup \(T_0\) of a projective torus of order \(|T_0|>\sqrt q,\ |T_0|>4\), and suppose \(J\) contains no interchange of its eigenlines \(P,Q\).

* In the split case, if the stabilizer of \(P\) in \(J\) contains a nonidentity translation, it contains the entire translation group there. Indeed the additive group of parameters is invariant under the multipliers \(T_0\) and thus under the subfield they generate. This is the full field, as every proper subfield has size at most \(\sqrt q\). If \(J\) moved \(P\), the two resulting full translation groups would generate \({\rm PSL}_2(q)\) by elementary shears. This group contains a swap of the two rational eigenlines, contradiction. Thus \(J\) fixes \(P\), and the same holds with \(P,Q\) interchanged. If the stabilizer at \(P\) contains a member not fixing \(Q\), it supplies such a translation, by commuting with a nonidentity homothety fixing \(P,Q\). In coordinates with \(P=\infty,Q=0\), the commutator of an affine map with nonzero translation part and a nonidentity multiplier is a nonzero translation.
* In the nonsplit case a rational map fixing one of the conjugate eigenlines fixes both. Thus, apart from the split point-stabilizer case just settled, the stabilizers at \(P,Q\) coincide with \(J\) intersected with the torus. Let that common order be \(u\). The points lie in two different \(J\)-orbits. Indeed a transporter between them must transport their common stabilizer to itself and therefore preserve its two fixed points as a pair, giving a swap. Count the fixed points of the nonidentity elements of \(J\) on the quadratic projective line. The two orbits already contribute \(2|J|(1-1/u)\), whereas the total is at most \(2(|J|-1)\) by the quadratic fixed-point equation. Any further orbit with nontrivial stabilizer would contribute at least \(|J|/2\), impossible since \(u>4\). Thus every nonidentity element fixes exactly two points, because it has at least one eigenline over the quadratic extension and the stabilizers on the two orbits are conjugates of subgroups of a torus. The equality \(2|J|(1-1/u)=2(|J|-1)\) gives \(|J|=u\). Hence \(J\) is contained in the torus.

Consequently each \(J_\lambda\) either lies in the torus, or \(\delta=1\) and it fixes one of the rational eigenlines and contains the full translation subgroup there. We call the latter case the point-stabilizer case. This allows a proper subgroup of the full point stabilizer.

## 7. Counting the required isotypic spaces

For each \(H_i^0\)-orbit of characters of \(U\) meeting the required list, retain a required representative \(\lambda\). We project this orbit equivariantly onto a transitive \(X\)-set as follows.

* In the torus case send \(\lambda\) to the ordered eigenline pair. Its \(X\)-orbit has size \(|X|/(q-\delta)=q(q+\delta)\).
* In the point-stabilizer case send \(\lambda\) to the rational point fixed by \(J_\lambda\). Its orbit has size \(q+1\).

Here equivariance is with respect to \(\rho\), and existence follows from the stabilizer containments in §6. Denote the common fiber size in either case by \(n_0\). Every required character in this orbit lies over the **same** point of the target as \(\lambda\). Indeed the large torus subgroup of (4) fixes every required character, so only the indicated two eigenlines or their two orderings can occur. A passage to the reversed pair would require the forbidden swap. If the image point changes to the opposite end in the point-stabilizer case, adjust the projective transporter at the source by a translation in \(J_\lambda\), transitive on the other points. This can make it take the other source point to the remaining target point. Such an adjustment lifts in the stabilizer of \(\lambda\), so it would again produce a forbidden swap.

Each fiber is a union of \(O_i\)-orbits of the same size \(N\), since \(O_i\triangleleft H_i^0\) acts trivially on the target. Among the \(n_0\) labels over the original point at most \(n_0t/N\) are required by (10). Every isotypic space in the entire \(H_i^0\)-orbit has the same dimension \(n_\lambda d_\lambda\). Thus, per required character in an orbit, we may charge at least
\[
           cs(q+\delta)\, n_\lambda\,\frac Nt
              \begin{cases}
                    q &\text{torus case},\\
                    1 &\text{point-stabilizer case}.
              \end{cases}                                        \tag{11}
\]
This is just the total dimension in the orbit divided by the upper bound on its required labels, using (9). Different orbits are disjoint.

First, all required \(\lambda\) are linear. The labels in \(\mathcal D\) corresponding to linear \(\lambda\) form a subgroup, by the restriction rule of §5. If proper, its index is at least three. At most a third of \(\mathcal D_*\) belongs to that subgroup. Indeed if a subgroup of a cyclic group of order \(b\) has order \(b'\), the proportion of its members of order divisible by \(\ell\) is \(1-1/(b')_\ell\), at most \(1-1/b_\ell\) for the full group. At each remaining required label \(n_\lambda\ge3\) since it divides the odd order of \(U\). The average lower factor in (11) is then at least \(1/3+2\cdot 3/3=7/3\), even discarding \(N/t\) and the torus improvement. The fixed space \(V^U\) in (9) is disjoint from all these orbits. Consequently
\[
 \begin{aligned}
 d&\ge q-1+\frac73(1-1/\ell)b cs(q+\delta)\\
  &=q-1+\frac73(1-1/\ell)(q^2-1)
    \ \ge\ q-1+2(q^2-1)>2q^2 .                                  \tag{12}
 \end{aligned}
\]
This contradicts (1). At the smallest possible prime \(\ell=7\) the coefficient of \(q^2-1\) is exactly two, so the fixed-space term is useful here.

We may therefore assume all already counted orbits consist of linear characters of \(U_i\). The torus case gives an extra factor \(q\) in (11), and any orbit with \(N>t\) gives a factor at least three. In the remaining point-stabilizer case use [the interior weights argument](rep-field-borel.md), with its \(\kappa=cs\). Its hypotheses are now verified. The projective point stabilizer of the \(O_i\)-orbit is exactly \(J_\lambda\), since any transporter preserving that orbit can be adjusted by \(O_i\) to fix \(\lambda\). The scalar 2-part, lifted inside \(B\), fixes \(\lambda\). The scalar subgroup modulo \(O_i\) acts trivially on the whole orbit of \(O_i\)-labels by centrality in \(Y_i\). The projective point action is split with \(\delta=1\), so \({\rm ord}_\ell(b_0)=g\). Our two independent projections and the fixed-character count are those of §§4–5, including \(t=N=1\). The full projective torus lifts in \(O_i(C\cap H_i^0)\) because its preimage in \(Y_i\) is precisely the centralizer of \(\pi_i(j)\), and the lifts may be corrected over \(O_i\). Thus all the inputs of that argument hold.

For clarity, the extra dimension comes from transporting the sum of all interior spaces in these orbits twice, using elements interchanging the three indices. Its characters on \(R=A_i^*\cap A_j^*\cap A_l^*\) are fixed by \(A_i^*\) but by neither other group. The two transported copies are therefore disjoint from each other and from **all** the linear \(U_i\)-spaces, including the fixed space and the torus orbits counted above. The proof in the companion note distinguishes the three families by a triple commutator on at most eight projective lines of weights. This is why the previous exclusion of nonlinear required characters comes first. Counting the two endpoint fibers once and each interior fiber three times gives a minimum charge \((3q-1)cs\) per required label in these orbits, a factor \(3-4/(q+1)>7/3\) over the basic bound in (11).

Every orbit now contributes at least the factor \(7/3\). The same contradiction (12) follows. Hence \(g=1\), proving the theorem.

## 8. Dependence and arithmetic checks

The two-cover conclusion of [ws-cover](ws-cover.md) and the conditional component calculation of [ws-layer](ws-layer.md) are not inputs. The local splitting in (2) is obtained in the quotient by the odd core, and the only solvability used in choosing the derived term is Volume I for odd-order subgroups. In particular the field calculation is available before any assumption about control of the odd core in the ambient group. The use of the companion argument is confined to the point-stabilizer case with linear labels and \(N=t\).

All three field maps and projections are obtained on subgroups of the given finite table. The exponent \(g\) divides the field degree of \(q\), so field operations in §6 use size at most \(q^2\). In §3 the value of the cyclotomic polynomial divides \(|(\delta b_0)^g-1|\le q+1\). The product and the expansion for the trace estimate have at most \(g\) factors and \(2^g\) subsets respectively, and binomial lifting uses valuations of the finite powers in question. The derived series has at most \(|O_i|\) strict decreases. Each label and coset is on a finite subgroup or character list. The weighted counts divide only by the positive integers specified in the text. The linear-algebra and character arguments, including any intertwiner extensions for the involution coset, use the finite rules of Volume I, Chapter 3.
