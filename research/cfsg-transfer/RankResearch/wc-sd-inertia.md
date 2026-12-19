# Inertia in the semidihedral case with a common fixed group

## 1. Statement and inputs

Use the semidihedral setting of [the local character calculation](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-local.md), with trivial odd field quotient. Thus \(G\) is simple, \(E=\langle z,y\rangle\) is a four-group,
\[
 H_i=C_G(i),\quad O_i=O_{2'}(H_i),\quad
 H=H_z,\quad O=O_z,\quad
 H/O=Y,\quad Y/\langle zO\rangle=P=\mathrm{PGL}_2(q).
\]
Here \(q=p^f\ge7\) is odd, \(h=\delta q\equiv-1\bmod4\),
\(Y\) contains \(L=\mathrm{SL}_2(q)\) of index two, \(zO=-I\), and \(C_G(E)=E\times K\) with \(K\) odd. Assume
\[
                 A=C_{O_i}(E)\quad\text{is independent of }i\in E^\# .
\tag{1}
\]
Use \(H^\infty\) for the last term of the derived series. It maps onto \(L\). Condition (C) means that \(C_H(O)\) maps onto a subgroup containing \(L\).

Let \(\chi\) be the ordinary irreducible underlying the smaller absolute degree among \(\widehat B_0,\widehat B_1\) of [the global character calculation](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-columns.md). Let \(V\) afford \(\chi\) and put \(D=\dim V-\dim V^O\). If \(\theta\) is a nonprincipal irreducible constituent on \(O\), put
\[
 n=\theta(1),\qquad b=\langle\chi|_O,\theta\rangle,\qquad
 I=H_\theta,\qquad R=I/(O\langle z\rangle)\le P .
\]

**Theorem.** Under just these hypotheses, for each such \(\theta\) one of the following holds.

1. \(R\ge\mathrm{PSL}_2(q)\), and \([H^\infty,O]\le\ker\theta\).
2. \(R\) fixes a rational point. In coordinates with this point at infinity it consists of all \(t\mapsto at+u\) with \(u\in\mathbf F_q\) and \(a\) in the cyclic group of order \(c\mid q-1\). In this case
   \[
     2c_2\mid b,\qquad
     D\ \ge\ (q^2-1)nb/c\ \ge\ 2(q^2-1)n/c_{2'},\qquad c_{2'}>n.
   \tag{2}
   \]
Here \(c_2,c_{2'}\) denote the 2-part and odd part of \(c\).

In particular failure of (C) forces a constituent of the second kind. This statement uses neither the estimates on the individual primes in \(O\) nor the comparison of the two character degrees with the model degrees. In particular \(O\) need not be abelian. We use the finite odd-order theorem and the multiplier bound of [the local subgroup argument, Lemma 5.1](sd-local.md). The latter is used only in §6.

## 2. Cosets and the multiplicity space

The two signed degrees are
\[
                  X,\qquad \frac{q^2(X-1)}{q^2-X}.
\]
If \(|X|\ge2q^2\), the absolute value of the second is less than \(2q^2\), for positive and negative \(X\) separately. Hence \(\chi(1)<2q^2\). The character \(\chi\) is rational. Indeed the Galois automorphisms acting by powers on roots of unity permute the local \(C_i\) and preserve \(A_j,B_j,P\). In the notation of [the global calculation, §1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-columns.md), the isometry is inflation and induction here. The common nonprincipal position of the \(I F_i\) fixes \(\widehat B_0\). The supports of \(I D,I D'\) distinguish \(\widehat P\) as their unique common position and then \(\widehat B_1\) as the remaining nonprincipal position of \(I D\). Thus both signed rows are fixed. Equivalently, the displayed virtual character identities express both as fixed under every action by a power coprime to \(|G|\).

The character \(\chi\) is constant on every coset of \(O\) in \(H\) consisting of even-order elements. For an element with involution power \(z\) use [the all-even formula at the end of §1 of the twist argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-twist.md). For any other such coset conjugate the involution power modulo \(O\) to \(yO\). The centralizer of \(yO\) in \(Y\) is the first torus, with Sylow 2-subgroup elementary of order four. Thus the 2-part of every lift is an involution conjugate by \(O\) to \(y\). After these conjugations every element is \(yv\) with \(v\in K\), and the coset \(vA\) is fixed. In \(H_y/O_y\) all these elements again have the same image by (1). Apply the same formula at \(y\), transporting by a single conjugator between \(y\) and \(z\). This proves the assertion.

Averaging on \(zO\) gives trace \(\chi(z)=\pm q\) on \(V^O\). Consequently
\[
               n b[P:R]\le D<2q^2-q<2(q^2-1).
\tag{3}
\]
The first inequality counts all conjugates of the isotypic summand. We will use vanishing of traces on the multiplicity space even when \(\theta\) need not extend to \(I\).

For this purpose take the finite group of pairs \((g,T)\) of [the wreathed inertia argument, §3](wc-inertia.md), with \(g\in I\), \(T\) an intertwiner for \(g\) on a fixed representation \(\rho\) affording \(\theta\), and \((\det T)^{|O|}=1\). The kernel over \(I\) consists of scalar matrices of order dividing \(n|O|\), odd since \(n\mid |O|\). Factor out the normal graph \((a,\rho(a))\) for \(a\in O\). This gives an odd central extension of \(I/O\). Over any 2-subgroup it splits by Sylow conjugacy and order. A splitting over \(J/O\le I/O\) gives an extension of \(\theta\) to \(J\), since the preimage of the complement in the group of pairs projects isomorphically onto \(J\).

Whenever there is such a splitting, the \(\theta\)-isotypic space is the tensor product of the extension and a representation of \(J/O\) of degree \(b\), by Schur's lemma. Its multiplicity character \(\psi\) satisfies
\[
       \psi(gO)=\frac1{|O|}\sum_{a\in O}
                   \chi(ga)\overline{\widehat\theta(ga)}
                   \qquad(g\in J),
\tag{4}
\]
where \(\widehat\theta\) denotes the extension. This follows by ordinary matrix coefficient orthogonality on \(O\). On any other isotypic space the trace contribution vanishes if the space moves, and the matrix coefficients are orthogonal to those of \(\theta\) if it does not. The mean squared norm of \(\widehat\theta(ga)\) on \(O\) is one by the same orthogonality, using an invariant inner product. For \(gO\) of even order this sum vanishes by coset constancy and the absence of \(O\)-fixed points on \(\rho\). Taking \(J/O\) Sylow at two gives
\[
          2|R|_2=|I/O|_2\mid b,\qquad
          D\ge \frac{2q(q^2-1)n}{|R|_{2'}},\qquad
          |R|_{2'}>qn .
\tag{5}
\]
This proves (2) whenever \(R\) has the indicated shape.

## 3. Projective subgroups of large odd part

We give the subgroup count explicitly, including the small exceptions. Work over the quadratic extension when counting fixed points. Suppose first \(p\nmid |R|\). Every nonidentity element has two fixed points and each nontrivial point stabilizer is cyclic of order dividing \(q-1\) or \(q+1\). For a rational point this follows from the homomorphism to the multiplier group with translation kernel. For a nonrational point its conjugate is also fixed. For the orbits with nontrivial stabilizers of orders \(e_j\), counting incidences gives
\[
               \sum_j(1-1/e_j)=2-2/|R|.
\]
Thus there are two or three such orbits. For two, both \(e_j=|R|\), contrary to (5). For three, sorting gives \(e_1=2\), then either \(e_2=2\) and \(|R|=2e_3\), again excluded, or \((e_1,e_2,e_3)=(2,3,3),(2,3,4),(2,3,5)\). The possible orders \(12,24,60\) leave only \(60\) with \(q<15\). Divisibility by 5 excludes \(q=7,13\), and \(p\nmid60\) excludes \(q=9\).

Now let \(p\mid |R|\). A Sylow \(p\)-subgroup of \(R\) consists of translations in suitable coordinates, by Sylow conjugacy in \(P\). Let its order be \(v\) and let the multiplier group of its point stabilizer have order \(c\). This stabilizer is exactly its normalizer and has order \(vc\). Indeed it has a normal Sylow subgroup of translations. The nonzero translations are permuted freely by the multipliers, so \(c\mid v-1\). Put \(N=|R|/(vc)\), the number of points in this orbit. The Sylow subgroup acts freely on the other \(N-1\) points, hence \(v\mid N-1\).

If \(N=1\) then \(v=q\). Otherwise the additive group of translation parameters is a proper subspace over the subfield generated by the multipliers, so \(q/v\) is at least the size of that subfield, greater than \(c\). This contradicts (5). With \(v=q\) we have alternative 2 of the theorem.

For \(N>1\) exactly \(N(v-1)\) nonidentity elements have one fixed point and the remainder have two. Delete from the incidence sum the orbit of size \(N\). There remains
\[
      2-\frac{2+N(v-1)}{Nvc}-(1-1/(vc))
             =1-\frac{v-2+2/N}{vc}.
\]
This is strictly between zero and one. Thus there is exactly one further orbit with nontrivial stabilizer, of order \(t=Nvc/(N(v-2)+2)\). Consequently
\[
                t-c=\frac{2c(N-1)}{N(v-2)+2}.
\]
This positive integer is at most two when \(v\ge5\), at most three when \(v=3\). In cases one and two we get respectively \(N=1+v/(2c-v+2)\) or \(N=1+v/(c-v+2)\). As \(N\ge v+1\), each denominator is one. Thus \(N=v+1\), \(c=(v-1)/2\) or \(v-1\). The third case has \(v=3,c=2,N=10\), giving order 60 with \(q=9\) by (5).

For \(N=v+1\) the subfield generated by the multipliers has order \(v\). Its size is at least \(c+1\ge(v+1)/2>\sqrt v\), and \(v\) is a power of this size. After translation and scaling, the orbit consists of the \(v\) elements of this subfield and infinity. A projectivity preserving that set belongs to \(\mathrm{PGL}_2(v)\) by uniqueness on triples of distinct points. By order \(R\) is this whole group or its unique index-two subgroup \(\mathrm{PSL}_2(v)\), since the latter is generated by odd-order elementary matrices. If \(v<q\), (5) gives \(q<v^3\) and so \(q=v^2\). Also \(v\ge11\), since \(v(v^2-1)_{2'}\le v^2\) for \(v=3,5,7,9\).

### Elimination of the two orders 60

For \(q=9,11\) an \(R\) of order 60 is self-normalizing. Indeed the same subgroup count applies to its normalizer, of odd part at least 15. It can have a strictly larger order only by containing \(\mathrm{PSL}_2(q)\), impossible since this simple group has order greater than 60 and index two in \(P\). The two conjugate characters \(\theta,\overline\theta\) are distinct because \(O\) has odd order. To see this without an indicator theorem, if \(\theta\) were self-dual the invariant tensors in its tensor square would have dimension one. The trace of interchange on this invariant space is the mean of \(\theta(a^2)\) over \(O\), which is zero by bijective squaring and \(\theta\ne1\). This is impossible on a line. By rationality both characters occur. Their stabilizers coincide, so an element interchanging them would normalize \(R\), impossible. The two orbits therefore cost at least \(2\cdot 2q(q^2-1)/15\) by (5), exceeding (3) for both \(q=9,11\).

## 4. A lower bound for characters vanishing on even orders

We need the following two versions. Write \(s\) for the field size. Take either the semidihedral local group \(Y\) above, with \(s=q\), or the group
\[
       J_s=\{g\in\mathrm{SL}_2(s^2):[g]\in\mathrm{PGL}_2(s)\}
\]
over a subfield of index two. Both groups have order \(2s(s^2-1)\), contain \(\mathrm{SL}_2(s)\) with index two, and have center of order two. In the second case a determinant over the subfield is a square in the larger field. For \(s\ge7\) a nonzero ordinary character \(\Psi\) of either group vanishing on all elements of even order has
\[
                         \Psi(1)\ge 4(s-1).
\tag{6}
\]

For \(J_s\) the character table of [the local calculation, §§1–2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-local.md) works with sign \(\epsilon=+1\), replacing its two tori by cyclic groups of orders \(2(s-1),2(s+1)\), both with swap inversion. Here are details of the substitution. The tori are diagonal in eigenbases, hence cyclic, and have the indicated orders by projection with kernel \(\{\pm I\}\). The swaps may be chosen in \(\mathrm{SL}_2(s)\) by the determinant or norm correction and interchange the eigenvalues. The only fixed elements are the two central matrices, so all noncentral regular classes and centralizers are counted by the same pairs. All nonidentity translations are again conjugate by lifts of the projective diagonal group, and the signed translations are distinguished by trace. Thus the induced functions from the two tori and from signed translations giving the rows \(P_\xi,C_\eta\) have exactly the same displayed values as in that calculation with \(h=s\). The norm-one computation there uses only the two orders, the two fixed central elements and the nonfixed pairs of labels. The same count of \(2s+2\) rows and classes proves completeness. In each torus the two fixed labels are the restrictions of the trivial and quotient sign characters, since each projective torus contains both determinant types. For \(Y\) use the original table with \(\epsilon=\delta\).

In either table \(A_0,A_1\) agree on the odd-order elements, as do \(B_0,B_1\). Thus their ordinary multiplicities in \(\Psi\) are respectively \(\alpha,\alpha\) and \(\beta,\beta\), where the ordinary rows for the second pair are \(\epsilon B_i\). Indeed equal restrictions imply equal scalar products against a character supported on odd orders. Each nontrivial odd label up to inversion on either torus gives one row per lift of a chosen representative of that label. The number of such lifts is the 2-part of the torus order, at least four. The swap exchanges the two distinct odd characters, so no two of these lifts are paired. These rows agree on odd elements within their family, including at the identity and translations. Any positive multiplicity among them already gives (6).

For labels trivial on the odd part, each torus gives at least one nonfixed pair. In the first torus the fixed labels give \(P_\xi=A_i+B_i\), and in the second \(C_\eta=B_i-A_i\), by the table. The corresponding ordinary multiplicities for each nonfixed pair are therefore
\[
                       \beta+\epsilon\alpha,\qquad
                       \beta-\epsilon\alpha ,
\]
using the signed conventions for \(P,C\). Both are nonnegative. If the preceding nontrivial odd labels are absent, \(\Psi\ne0\) forces \(\beta\ge1\). Counting just one pair of each kind and the \(A,B\) rows gives
\[
  2\alpha+2s\beta+(s+\epsilon)(\beta+\epsilon\alpha)
                    +(s-\epsilon)(\beta-\epsilon\alpha)
                 =4\alpha+4s\beta ,
\]
which proves (6).

## 5. Excluding proper subfields and bounding invariant degrees

For \(s\ge7,\ s\ne9\), every odd central extension of \(\mathrm{SL}_2(s)\), and likewise of either index-two enlargement in §4, splits. Indeed the proof in [the wreathed inertia argument, §3](wc-inertia.md) uses just the normal special linear subgroup with 2-group quotient. For \(s=7\) the alternating pairing on the defining Sylow group vanishes since its rank is one. We will avoid the assertion at \(s=9\).

In the subfield case \(q=v^2\) of §3 take coordinates for the subline as there. The subgroup \(\mathrm{PGL}_2(v)\) lies in \(\mathrm{PSL}_2(q)\) since its determinants are squares in the larger field. Thus its inverse image in \(Y\) is \(J_v\), and that of \(\mathrm{PSL}_2(v)\) is \(\mathrm{SL}_2(v)\). Since \(v\ge11\), the odd central extension from §2 splits over \(I/O\). The multiplicity character from (4) is now defined on all \(I/O\). Inducing it to \(J_v\) gives a character of degree \([\mathrm{PGL}_2(v):R]b\) vanishing on even orders, so (6) gives
\[
 D\ \ge\ n[P:\mathrm{PGL}_2(v)]\,4(v-1)
       =4nv(v^2+1)(v-1)>2q^2 .
\]
This contradicts (3).

For \(R\ge\mathrm{PSL}_2(q)\) and \(q\ne9\), induce the multiplicity character to \(Y\) in exactly the same way, obtaining \([P:R]b\ge4(q-1)\). By (3),
\[
                      n<(q+1)/2,\qquad n\le (q-1)/2.
\tag{7}
\]
For \(q=9\) the simpler bound (5) gives \(n<5\), which also implies (7).

## 6. The full and index-two stabilizers

We prove that (7) forces \([H^\infty,O]\le\ker\theta\). Put \(a=(q-1)/2\) and \(S=\mathrm{PSL}_2(q)\). We first record two immediate forms of [the multiplier argument, Lemma 5.1](sd-local.md).

* A permutation group on \(u\) letters with quotient \(S\) satisfies \(a\le u-1\).
* A finite linear group on \(u\) dimensions in characteristic different from \(p\), including characteristic zero, with quotient \(S\) satisfies \(a\le(1+1/p)u\).

In both cases take the inverse image of the translation group, a Sylow \(p\)-subgroup in this inverse image, and a lift normalizing that Sylow subgroup of a generator of the square multipliers. On the translation quotient its eigenvalues have order \(a\). The two bounds proved in that lemma apply directly to this elementary section, with no assumption on the rest of the kernel. The linear proof uses simultaneous weights of abelian \(p\)-groups over a splitting field and the pairing of linear characters. Both work unchanged in characteristic zero.

Restrict the group of pairs of §2 to the inverse image of \(L\) in \(H\). Let \(J\) be the image of its second-coordinate action of degree \(n\). The group of pairs maps onto \(S\) with solvable kernel, using solvability of \(O\). If \(J\) is solvable then the last derived term of the pairs acts trivially. Its first-coordinate projection is \(H^\infty\), since the inverse image of \(L\) has index two. By intertwining, this proves the claim.

Otherwise the kernel of the map to \(J\) has trivial image in the simple group \(S\) and \(J\) itself maps onto \(S\). Write \(W\) for this kernel in \(J\) of the map to \(S\) and \(Z\) for the scalar subgroup in \(J\). Then \(Z\le W\), and \(W/Z\) is odd and solvable, since a lift of \(z\) has scalar intertwiner and the remaining elements of \(W\) are represented by \(\rho(O)\) up to scalars. In particular \(W\) acts irreducibly. If \(W=Z\), then \(n=1\) and \(J\) is abelian, impossible.

The representation of \(J\) is primitive. Indeed, in a nontrivial permuted direct-sum decomposition into \(u\ge2\) blocks, the blocks have common dimension \(n/u\) by irreducibility. The kernel \(J_0\) on the set of blocks maps onto \(S\), since \(u\le n\le a\) and the permutation bound excludes such a quotient of the permutation group. On some block the image of \(J_0\) still has quotient \(S\). Otherwise all the separate block kernels would map onto \(S\), hence so would their iterated commutator since \(S\) is perfect. That commutator lies in their trivial intersection. The linear bound on one block would now give \(a\le(1+1/p)n/2<a\). This proves primitivity.

Choose a minimal nontrivial \(J\)-normal subgroup \(M/Z\) inside \(W/Z\), elementary abelian at an odd prime \(r\). The center of \(M\) is \(Z\) since every abelian normal subgroup acts by scalars, by primitivity applied to its weights. The commutator pairing of \(M/Z\) into the scalar \(r\)-th roots is therefore nondegenerate and alternating. Write \(|M/Z|=r^{2t}\). Representatives of the cosets of \(Z\) are linearly independent matrices since they have distinct weights for conjugation by \(M\). Thus
\[
                             r^t\le n\le a.
\tag{8}
\]
The action kernel on \(M/Z\) is \(M C_J(M)\). Indeed the scalar changes under an automorphism inducing the identity on \(M/Z\) and fixing scalars pointwise form a linear character of this space, realized by an inner automorphism by the pairing. If that kernel maps onto \(S\), so does \(C_J(M)\). The restriction to \(M\) is isotypic since its isotypic spaces are permuted by \(J\). Its irreducible factor has dimension at least two since \(M\) is nonabelian and acts faithfully. By Schur's lemma the centralizer acts faithfully on a multiplicity space of dimension at most \(n/2\), again impossible by the linear bound.

Consequently a subgroup of \(\mathrm{GL}_{2t}(r)\) has quotient \(S\). For \(r\ne p\) the multiplier bound gives
\[
                       a\le 2t(1+1/p)\le 8t/3<3^t\le a,
\]
using (8). For \(r=p\) we have \(t<f\), so \(f\ge2\). There is an odd prime \(\ell\) with \({\rm ord}_\ell(p)=2f\), dividing \(q+1\). It divides \(|S|\) but cannot divide \(|\mathrm{GL}_{2t}(p)|\) by the ordered basis count, the last contradiction.

For completeness, put \(d=2f\ge4\). The same trace product and valuation argument as in [the field calculation, §3](ws-field.md) gives \(\Phi_d(p)\ge(p-1)^{\varphi(d)}\), and any odd prime dividing \(\Phi_d(p)\) with order less than \(d\) must be the largest prime factor of \(d\), occurring only once. For 2, if \(d=2^b\) with \(b\ge2\), then \(\Phi_d(p)=p^{2^{b-1}}+1\equiv2\bmod 8\). If \(d=2^b e\) with odd \(e>1\), then \(\Phi_d(p)\) divides the odd geometric sum \((p^{2^be}-1)/(p^{2^b}-1)\). In the power-of-two case \(2^{\varphi(d)}>2\), and in the other case \(2^{\varphi(d)}\ge2^{P_0-1}>P_0\) for the largest prime \(P_0\mid d\). This proves the assertion about \(\ell\).

This completes the theorem. Indeed if all nonprincipal constituents are in alternative 1 then \([H^\infty,O]\) acts trivially on \(V\). The principal isotypic space causes no restriction. Faithfulness of \(\chi\) by simplicity gives (C). The argument is unchanged if the small representation is restricted to a subgroup \(H_*\le H\) mapping onto \(Y\) and containing \(z\), with \(O_*=H_*\cap O\) replacing \(O\). The needed coset constancy is inherited, and \(D_*=\dim V-\dim V^{O_*}\le D\). In particular (5) applies to such a subgroup without any new hypothesis on four-groups in \(H_*\).
