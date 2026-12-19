# The two character estimates from the elementary pair

Assume the [elementary pair hypotheses](Exclusion.md) and the trivial intersections proved there in §1. This note gives the witness ratio (7) of [Reduction.md](Reduction.md) and the two integral virtual characters needed in [Support.md](Support.md). We use the argument of [B1 on reciprocal cores](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/paired-characters.md) and [the two integral characters in B1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/support-characters.md). The scope here is the paired application. The two outputs together replace the local uses of [the source ratio and bridge assertions](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/KappaCandidateStatements.lean#L338-L398).

## 1. Ordinary inputs and supports

For \(g=|G|\) use [the ordinary character foundations, §§1–3](../ordinary-characters/foundations.md). Write \(E=\mathbb Q[\zeta_{4g}],\ O=\mathbb Z[\zeta_{4g}]\) and put
\[
 L(z)=[E:\mathbb Q]^{-1}\operatorname{Tr}_{E/\mathbb Q}(z\bar z).
\]
We need the ordinary irreducible list, restrictions and induction with their adjunction, orthonormality, and the actions on the list by conjugation and by power changes of the root. For estimates \(L\) is positive on nonzero values and \(L(z)\ge1\) for \(z\in O\setminus\{0\}\). Each value fixed by all power changes belongs to \(\mathbb Q\), and \(O\cap\mathbb Q=\mathbb Z\). Write \([X,Y]\) for the ordinary inner product, integral on virtual characters. Then \(\sum_{z\in G}L(X(z))=g\|X\|^2\) for virtual \(X\). No nonprincipal irreducible is self-dual in odd order. Indeed inversion on class functions has trace 1 on the class indicators because no nonidentity conjugacy class is stable under inversion. A conjugating element taking a nonidentity element to its inverse would invert it by an automorphism of odd order. The trace in the irreducible basis counts the self-dual characters.

Use \(F=P\times C,\ K=Q\times C'\) as in [Reduction.md, §1](Reduction.md), and set
\[
 W=A\times B,\quad W_0=A^\#B^\#,\quad
 \mathcal F=(F^\#)^G,\quad \mathcal K=(K^\#)^G,\quad \mathcal W=W_0^G ,
\]
where a superscript \(G\) means the union of conjugates. These three supports are disjoint. The elements of \(W_0\) have order \(pq\) and \(q\nmid |F|,\ p\nmid |K|\). If \(z\in F^\#\cap K^a\) then \(P\le F\le C_G(z)\le T^a\) by abelianness and trivial intersections for \(K\), impossible since \(|T|_p=p\).

The set \(W_0\) consists of the generators of \(W\). Its returning conjugators normalize \(W\), hence normalize \(A\) and \(B\), and therefore lie in \(S\) by trivial intersections for \(F\). But \(N_S(B)=AB\), since \(N_{U\rtimes B}(B)=B\) by freeness, and a translation normalizing \(B\) centralizes it. Thus the returning conjugators are exactly \(W\). For each of \((S,F^\#),(T,K^\#),(W,W_0)\), induction of a class function supported on the displayed set to \(G\) copies the value to every conjugate and gives zero elsewhere. This follows by counting the conjugators in a returning coset. The disjoint translates give preservation of inner products on those supported functions.

## 2. The signed array

Use \(\alpha_i\), \(i\bmod q\), for the characters of \(B\) and \(\beta_j\), \(j\bmod p\), for those of \(A\), numbered by powers of fixed generators. For \(i,j\ne0\) form
\[
 X_{ij}=\operatorname{Ind}_W^G((\alpha_i-1)(\beta_j-1)).
\]
Then \([X_{ij},1]=1\) and
\([X_{ij},X_{kl}]=(1+[i=k])(1+[j=l])\), using square brackets around predicates for their indicators. We claim there are mutually orthogonal signed irreducibles \(\eta_{ij}\) for all indices, with \(\eta_{00}=1\), such that
\[
 X_{ij}=\eta_{ij}-\eta_{i0}-\eta_{0j}+1,\qquad
 \eta_{ij}(ab)=\alpha_i(b)\beta_j(a)\quad(a\in A^\#,b\in B^\#).       \tag{9}
\]

Indeed \(X_{ij}-1\) has norm squared 3, so its integral coordinates give a triple of distinct signed nonprincipal irreducibles. The power changes transitively permute the cells by the Chinese remainder theorem, prescribing independent units modulo \(p,q\) and units at the other primes of \(4g\). A constituent cannot occur with opposite signs in two triples. Transport one triple to the other by a power change. This would give two distinct entries of the latter with opposite signs and equal absolute degree. Evaluation of \(X_{ij}\) at identity, where it is zero, would make the third a signed nonprincipal character of degree 1, impossible since \(G\) is perfect.

Thus distinct triples intersect in one entry along a row or column, and are disjoint when both coordinates differ. In each triple the entries shared along the row and those shared along the column form two disjoint nonempty sets of constant sizes by transitivity. Neither size can be 2. Otherwise along that row or column one would have distinct pairwise intersecting two-element sets, with every element repeated. From \(\{x,y\},\{x,z\}\), either all sets contain \(x\), leaving their other entries unrepeated, or \(\{y,z\}\) is present and there can be no further set. The latter gives length 3, impossible for the even lengths \(p-1,q-1\). Consequently each row has a common entry \(-\eta_{i0}\), each column a common entry \(-\eta_{0j}\), and each cell a private entry \(\eta_{ij}\). This also proves the asserted power action on the signed array.

For the restriction of \(\eta_{ij}\) to \(W\), let \(n_{kl}\) be its integral coefficients in the product characters. Pairing with \(X_{kl}\) shows that \(n_{kl}-n_{k0}-n_{0l}+n_{00}\) is the same as for a single 1 in position \((i,j)\) and zeros elsewhere. Subtracting this single entry leaves a matrix of the form \(a_k+b_l\), whose corresponding function vanishes on \(W_0\). This proves the value assertion of (9). Summing over rows shows that differences of restriction multiplicities on \(A\) at \(\beta_s,\beta_t\) are congruent to \([j=s]-[j=t]\bmod q\). On \(B\) the analogous differences are \([i=s]-[i=t]\bmod p\).

A virtual character \(Z\) orthogonal to 1 and vanishing on \(\mathcal W\) has array coefficients \(z_{ij}=z_{i0}+z_{0j}\) by (9). If \(z_{0j}\ne0\) each row is nonzero and the array costs at least \(q\) in squared norm. Equality forces a single column of entries all equal to one sign. In fact row 0 then has one unit, and any nonzero \(z_{i0}\) would give at least \(p-1\ge2\) nonzero entries in row \(i\). The reciprocal statement holds with rows and columns reversed.

## 3. The fixed extensions and a witness

There is exactly one \(B\)-fixed extension \(\lambda_j\) of \(\beta_j\) to \(F\). In additive notation \(F=A\oplus(b-1)F\) for a generator \(b\) of \(B\), since \(1+b+\cdots+b^{q-1}\) kills the second summand and is invertible on \(A\), and the dimensions or orders add or multiply correctly by the kernel count. Every other character of \(F\) belongs to an orbit of length \(q\) with constant restriction to \(A\). Consequently the restriction multiplicities \(\mu_Z(\nu)=[Z|_F,\nu]\) obey
\[
       \mu_{\eta_{ij}}(\lambda_s)-\mu_{\eta_{ij}}(\lambda_t)
                         \equiv [j=s]-[j=t]\pmod q .              \tag{10}
\]
For \(j\ne0\) the stabilizer of \(\lambda_j\) in \(J=S/F=D\rtimes B\) equals \(B\). Its stabilizer in \(D\) is normal in \(J\), since \(D\) is abelian and \(B\) fixes \(\lambda_j\). This subgroup fixes a nonzero dual vector on \(P\), hence all dual vectors by combined irreducibility, using annihilators for the dual. Faithfulness gives triviality. Distinct nonzero indices give distinct \(J\)-orbits, since a conjugator between them would normalize \(B\), hence belong to \(B\) by freeness.

For any nonprincipal linear character \(\nu\) of \(F\) set \(Y_\nu=\operatorname{Ind}_F^G(\nu-1)\), and abbreviate \(Y_{\lambda_j}=Y_j\) for \(j\ne0\). Then
\[
 [Y_\nu,1]=-1,\qquad [Y_\nu,Y_\xi]=f+\#\{a\in J:\nu^a=\xi\},
 \qquad f=qu=[S:F].                                               \tag{11}
\]
This follows by restricting to \(F\) and summing returning conjugates. At identity all differences vanish. The supports lie in \(\mathcal F\). No nonprincipal \(\nu\) is conjugate to \(\bar\nu\) under an odd-order group, by the order argument in §1.

Suppose a witness \(\lambda\) exists. Its stabilizer is trivial by [Reduction.md, §1](Reduction.md). By (11) and antisymmetry, \(Y_\lambda-Y_{\bar\lambda}=\rho-\bar\rho\) for a nonprincipal irreducible \(\rho\), since the squared norm is 2. Both entries lie outside the signed array by its minimum cost \(\min(p,q)>2\).

Fix \(k\ne0\). For \(j=k,-k\) set \(Z_j=Y_j-Y_\lambda\). By (11), \(\|Z_j\|^2=q+1\) and \([Z_j,\rho-\bar\rho]=-1\). The coefficients at \(\eta_{0k}\) of the two \(Z_j\) differ by 1 modulo \(q\) by (10). Choose one where it is nonzero. The lower bounds \(q\) on the array and 1 on the pair \(\rho,\bar\rho\) exhaust the norm. Consequently
\[
                 Z_j=\epsilon \sum_i\eta_{ik}+\delta\rho_*,
 \qquad \epsilon,\delta\in\{1,-1\},\quad \rho_*\in\{\rho,\bar\rho\}.  \tag{12}
\]
A simultaneous witness on the other side would give the reciprocal row identity. Its external pair differs from the pair of \(\rho\), since the two antisymmetric differences are orthogonal by disjoint support. The row and column identities would have inner product \(\pm1\) from their single common cell, again contradicting disjoint support. Therefore there is no witness on the other side. By (6) in [Reduction.md](Reduction.md) this gives \(K=Q,\ v=(q^p-1)/(q-1)\). Only §1 of that note was used in obtaining this conclusion.

## 4. The numerical witness estimate

For an abelian group \(R\) with restriction multiplicities \(m_a\) of a virtual character \(Z\), orthogonality gives
\[
 \sum_{x\in R^\#} L(Z(x))=|R|\sum_a m_a^2-(\sum_a m_a)^2
                         =\sum_{a<b}(m_a-m_b)^2.
\]
If two disjoint sets of \(d\) characters have constant integral multiplicities differing from each other, this is at least \(d(|R|-d)\). The cross pairs give \(d^2\), and each remaining entry differs from at least one set, adding \(d\).

Fix \(i\ne0\), set \(\eta=\eta_{i0}, h=|F|=p^q c,\ w=|K|=q^p\). The bounds required are
\[
 \begin{aligned}
   \sum_{x\in F^\#} L(\rho_*(x))&\ge f(h-f),\\
   \sum_{x\in F^\#} L(\eta(x))&\ge h-1,\\
   \sum_{x\in K^\#} L(\eta(x))&\ge v(w-v).
 \end{aligned}                                                     \tag{13}
\]
Indeed the coefficients of \(\rho_*\) at \(\lambda,\bar\lambda\) differ by a unit by adjunction and the antisymmetric difference. Their orbits have size \(f\). For the second bound use (10) with \(j=0\) at one trivial and one nontrivial index, taking \(d=1\). For the third use the reciprocal of (10) at \(i,-i\). Those two fixed extensions have distinct orbits of size \(v\).

Outside \(\mathcal F\) at least one of \(\eta,\rho_*\) is nonzero. This is immediate on \(\mathcal W\) by (9). Elsewhere if \(\eta(x)=0\), every \(\eta_{i'0}(x)\), \(i'\ne0\), vanishes by the power action. Since \(X_{i'k}(x)=0\), summing (9) gives
\[
                \sum_{i'}\eta_{i'k}(x)=1+q(\eta_{0k}(x)-1)\ne0.
\]
The rational \(1-1/q\) is not in \(O\). Thus (12), vanishing here on its left, forces \(\rho_*(x)\ne0\).

Sum the two global squared norms. Count identity separately at cost at least 2, use (13) on the two disjoint supports and the preceding nonvanishing at cost at least 1 elsewhere. This gives
\[
 2g\ge 2+\frac{g}{hf}\big(f(h-f)+h-1\big)+\frac{g}{wvp}v(w-v)
            +g-1-\frac{g}{hf}(h-1)-\frac{g}{wvp}(w-1).
\]
Hence
\[
  \frac{qu}{p^qc}=\frac fh
       \ge\frac1g+\frac{v(w-v)-(w-1)}{wvp}
       =\frac1g+\frac{q-2}{p(q-1)}(1-q^{1-p}).
\]
Dropping the strictly positive \(1/g\) gives exactly (7), in either orientation.

## 5. Two integral characters, independent of witness existence

Put \(C_j=\sum_i\eta_{ij},\ R_i=\sum_j\eta_{ij},\ x_i=\eta_{i0},\ y_j=\eta_{0j}\). The subscripted \(C_j\) are column sums. For distinct nonzero indices \(j,k\), (10) forces every coefficient of \(Y_j-Y_k\) on the two columns \(j,k\) to be \(1,-1\bmod q\) respectively. The squared norm \(2q\) from (11) then forces
\[
                             Y_j-Y_k=C_j-C_k.                       \tag{14}
\]
Thus outside \(\mathcal F\cup\mathcal W\) the \(y_j\) for \(j\ne0\) have a common integer value \(y\). Indeed \(C_j-C_k=q(y_j-y_k)\) there, and all power changes permute those indices. Reciprocally the nonprincipal \(x_i\) have a common integer value \(x\) outside \(\mathcal K\cup\mathcal W\).

For \(j\ne0\), define
\[
                          Z=(Y_j-C_j+C_0)/q.
\]
By (14) the definition is independent of \(j\) and is invariant under all power changes. We verify integrality of the coefficients. Extend \(\lambda_j\) to \(FB\) trivially on \(B\) and set \(I=\operatorname{Ind}_{FB}^G(\widetilde\lambda_j-1)\). On first inducing to \(S\), the values on \(F\) are the sum over \(u\) conjugates, each occurring \(q\) times in the induction from \(F\) to \(S\). The difference vanishes on \(PU\setminus F\). Every member of \(S\setminus PU\) is \(S\)-conjugate into \(AB^\#\), first by freeness on \(U\) in the quotient by \(P\), then by \(P=A\oplus(b-1)P\). On \(ab\in AB^\#\) there is exactly one returning \(FB\)-coset by freeness on \(D^\#\). The induced difference equals \(\beta_j(a)-1\) there, zero if \(a=1\). Inducing to \(G\), the TI calculation of §1 gives \(I=Y_j/q\) on \(\mathcal F\), \(I(ab)=\beta_j(a)-1\) on \(W_0\), and zero off \(\mathcal F\cup\mathcal W\). For the mixed elements, returning into an \(S\)-conjugate of \(W_0\) already forces the conjugator into \(S\).

By (9),
\(C_j-C_0=\sum_{i\ne0}X_{ij}+q(y_j-1)\)
and the sum of \(X_{ij}\) on \(ab\in W_0\) is \(-q(\beta_j(a)-1)\). Therefore \(Z=I-y_j+1\), an integral virtual character. In particular
\[
     \bar Z=Z,\quad [Z,1]=0,\quad Z=0\text{ on }\mathcal W,\qquad
     Z=1-y\text{ outside }\mathcal F\cup\mathcal W .                \tag{15}
\]
Here the vanishing on \(\mathcal W\) also follows from the definition, since every column sum vanishes there.

Write \(Z_{\rm out}\) for the part on irreducibles outside the signed array, and \(s=[Z,y_j]\) for \(j\ne0\), independent of \(j\). By §2 the array coefficients of \(Z\) have the form \(z_{i0}+z_{0j}\). Expanding \(\|Y_j\|^2=q(u+1)\) now gives
\[
  \|Z\|^2+2s=(u-1)/q,\qquad
  \|Z_{\rm out}\|^2\le(u-1)/q.                                      \tag{16}
\]
Indeed row 0 costs \((p-1)s^2\), and \((p-1)s^2+2s\ge0\) for integral \(s\). **If \(p\ge5\), equality in the second bound forces \(s=0\) and every array coefficient of \(Z\) to vanish.** At \(p=3\) the equality implication need not follow. The reciprocal character \(Z'\) has the corresponding bound \(\|Z'_{\rm out}\|^2\le(v-1)/p\), and we shall use just that inequality on the reciprocal side.

All arrays have \(pq\le g\) cells. The multiplicities, signs, translates, and root changes are entries of finite lists. Power changes may be enumerated modulo \(4g\). All projections are sums of coordinates in an orthonormal list of at most \(g\) irreducibles. Partial lists and their arithmetic computations give existential induction invariants by the ordinary foundations. No assertion of existence of an arbitrary map on a space of complex-valued functions enters these arguments.
