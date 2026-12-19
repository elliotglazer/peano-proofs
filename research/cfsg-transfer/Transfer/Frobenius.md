# Coherence of Frobenius families under the full packet hypotheses

The exceptional case of the degree estimate in [Isometries, §5](Isometries.md) is a nonabelian prime-power kernel with few linear characters. This paper handles it by a congruence for central characters. The proof uses the packet extension on the punctured kernel. Trivial intersections of distinct conjugates of the kernel are unnecessary.

## 1. The assertion and reductions

**Theorem.** Let \(G\) be a finite group, \(M=K\rtimes E\le G\), where \(K\ne1\) is nilpotent of odd order, \(E\) has odd order \(e\), and \(C_K(t)=1\) for \(t\in E^\#\). Assume the following packet data on \(K^\#\).

* Two elements of \(K^\#\) conjugate under \(G\) are conjugate under \(M\).
* For each \(x\in K^\#\),
\[
 C_G(x)=H_x\rtimes C_M(x),\qquad
 (|H_x|,|C_M(y)|)=1 \quad (y\in K^\#).
 \tag{1}
\]

Let \(\Lambda\) be the integral span of \(\operatorname{Ind}_K^M\theta\) over \(\theta\in\operatorname{Irr}(K)\setminus\{1_K\}\). Define \(\tau\) on functions supported on \(K^\#\) by copying the value at \(x\) to all conjugates of \(xH_x\), with zero values elsewhere. Then there exists an additive isometry of \(\Lambda\) into the integral virtual characters of \(G\) agreeing with \(\tau\) on the degree-zero sublattice. It can be taken to commute with duality.

This is the character extension assertion for the Frobenius situation in [TypeIAlternativesFrobeniusDadeCoherence](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIAlternativesFrobeniusDadeCoherence.lean#L261-L315). We will use the same conclusion in an even-order linear group in §7. The proof places no parity condition on \(G\).

Let \(T\) be the restriction of \(\tau\) to the degree-zero sublattice. It is an integral isometry commuting with the bar by [IT-06](Isometries.md). Write
\[
       u_i=\operatorname{Ind}_K^M\theta_i,\qquad d_i=\theta_i(1),
\]
using one \(\theta_i\) per \(E\)-orbit of nonprincipal irreducibles. These \(u_i\) are orthonormal, and \(i\mapsto i^*\) induced by the bar is fixed-point-free. Indeed the free action gives \(e\mid |K|-1\). For \(1\ne t\in E\), every element of \(Kt\) is \(K\)-conjugate to \(t\) because the \(K\)-orbit has size \(|K|\). Thus no nonidentity class of \(K\) is \(t\)-stable. Otherwise some element of \(Kt\) would centralize a representative. Taking the trace on class functions in the two bases shows that only the principal irreducible is \(t\)-fixed. This gives orthonormality by restriction and reciprocity. Inversion fixes only the identity class of an odd-order group and hence only the principal irreducible. No element of the odd group \(E\) interchanges two distinct dual irreducibles. The degree-unit indices \(d_i=1\) number \(m=(|K:K'|-1)/e\), positive and even.

If \(K\) is abelian, all \(d_i=1\) and [IT-05](Isometries.md) proves the result, including \(m=2\). If \(K\) has at least two prime divisors, each Sylow factor \(Q\) is characteristic and nontrivial, and \(E\) acts freely on the nonprincipal linear characters of \(Q\) by the same class trace argument. Thus \(|Q:Q'|\ge2e+1\). The direct product decomposition gives \(|K:K'|\ge(2e+1)^2>4e^2\), so the large-abelianization corollary of IT-05 applies.

It remains to consider a nonabelian group \(K\) of odd prime-power order, say a \(p\)-group. Now \(C_M(x)=C_K(x)\) for \(x\in K^\#\) by the same coset argument, and \(H_x\) consists of precisely the \(p'\)-elements of \(C_G(x)\). We will use an elementary selection rule for this situation.

## 2. A section average for arbitrary finite groups

For any finite group \(G\) and prime \(p\), put
\[
 \mathcal U=\{g\in G:p\nmid |g|\},\qquad
 b=\sum_{g\in\mathcal U}g,\qquad
 \lambda_\chi=\chi(b)/\chi(1),
\]
extending each character linearly on the group algebra. The numbers \(\lambda_\chi\) are integers. Indeed \(b\) is central, acts by this scalar and has an integer multiplication matrix in the group basis. The scalar is rational since each power substitution prime to the conductor permutes \(\mathcal U\). The rational root test applies.

**Section lemma.** Suppose \(x\) is a \(p\)-element and \(C=C_G(x)\) has a normal subgroup \(H\) of order prime to \(p\) with \(p\)-group quotient. Then
\[
      \operatorname{av}_{h\in H}\chi(xh)
                    =[p\nmid\lambda_\chi]\,\chi(x) .                 \tag{2}
\]

Here is a proof using rational matrices, included to specify the arithmetic and the selection rule. It adapts the earlier low-rank section-average argument. Write \(R\) for the rational numbers of denominator prime to \(p\).

First let \(Q\) be a permutation matrix of \(p\)-power order, and \(A\) an idempotent over \(R\) commuting with \(Q\). If the block with both indices fixed by \(Q\) vanishes modulo \(p\), then
\[
                             \operatorname{tr}(Q A)=0.              \tag{3}
\]
Take the span \(V\) of all fixed indices and write \(i,\pi\) for inclusion and projection. With \(N=1-A\), the matrix \(\pi N i\) is invertible over \(R\). Replace the inclusion of \(V\) by \(N i(\pi N i)^{-1}\), leaving the other basis vectors unchanged. The replacement is a section of \(\pi\) and commutes with the permutation actions, so in this basis \(Q\) is unchanged. The new first summand is killed by \(A\), and the remaining diagonal block is again a commuting idempotent. Next choose a remaining cycle of length \(p^j>1\) for \(V\). Its block \(\pi A i\) is a polynomial in the cycle shift since it commutes with that shift. Over the residue field the shift minus the identity is nilpotent. Thus one of \(\pi A i,\pi(1-A)i\) is invertible by evaluation of the polynomial at one, and remains invertible over \(R\) by determinants. Take \(N=A\) or \(1-A\) accordingly in the same change of basis. On this new summand \(A\) acts by one or zero, and the cycle has trace zero. Successive removal of these blocks proves (3).

Let \(D\) be the set of eigenvalues \(\lambda_\chi\) divisible by \(p\), with zero adjoined, and \(V\) the others, with one adjoined. The polynomial
\[
    h(X)=\prod_{d\in D}\left(1-\prod_{v\in V}
                                     \frac{X-v}{d-v}\right)
\]
has coefficients in \(R\) and takes values zero on \(D\), one on \(V\). Then \(a=h(b)\) is a central idempotent by checking the ordinary irreducibles, hence the regular representation. For elements invariant under conjugation by \(x\), reduction modulo \(p\) followed by retaining only labels in \(C\) respects multiplication. At a fixed output label the pairs of input labels in an orbit of length greater than one contribute a multiple of \(p\). This retention also preserves augmentation modulo \(p\). The retained part of \(b\) is the sum on \(H\). Hence \(|\mathcal U|\equiv |H|\not\equiv0\pmod p\), and \(h(|H|)\equiv h(\lambda_1)=1\pmod p\). With \(f=|H|^{-1}\sum_{v\in H}v\), the retained part of \(a\) is \(f\) modulo \(p\), since \(f\) is idempotent and \(h(0)=0\).

Take \(Q\) conjugation by \(x\) on the group basis and denote left and right multiplication by \(L_c,R_c\). Use (3) with the two idempotents
\[
                L_{a(1-f)}R_{1-f},\qquad L_{(1-a)f}R_f.
\]
They commute with \(Q\). Their fixed blocks vanish modulo \(p\) because the fixed indices are exactly \(C\), multiplication on either side by elements of \(C\) preserves its complement, and the retained part of \(a\) is \(f\). By ordinary column orthogonality \(\operatorname{tr}(L_c R_d)=\sum_\chi\chi(c)\chi(d)\), first for group elements and then by bilinearity. With \(Q=L_x R_{x^{-1}}\), (3) gives
\[
    \sum_{p\nmid\lambda_\chi}|\chi(x)-\chi(xf)|^2=0,\qquad
    \sum_{p\mid\lambda_\chi}|\chi(xf)|^2=0 .
\]
The bar sends \(x\) to its inverse on character values and \(f\) is fixed by inversion. The rational trace form is positive on every nonzero summand, giving (2).

## 3. A congruence from two finite sets of pairs

Return to (1) with \(K\) a \(p\)-group. A character is called selected here if \(p\nmid\lambda_\chi\). The definition extends to its negative and is invariant under duality. Put
\[
                             J=Z(K)\cap K'.
\]
It is nontrivial since \(K\) is nonabelian nilpotent, by its last nontrivial lower central term. It is \(E\)-stable.

**Central congruence.** Suppose \(\chi\) is a selected signed irreducible of \(G\) taking one constant value \(c\) on \(J^\#\). Then
\[
                             |K|\mid\chi(1)-c.                    \tag{4}
\]
The value \(c\) is an integer by power changes and cyclotomic integrality. It suffices to prove (4) for the positive sign by negating both values if necessary.

For every nontrivial \(D\le K\) there is a decomposition
\[
                C_G(D)=H_D\rtimes C_K(D),                          \tag{5}
\]
where \(H_D\) is the set of \(p'\)-elements of \(C_G(D)\). Indeed take \(z\in Z(D)^\#\). The projection from \(C_G(z)=H_z\rtimes C_K(z)\) to \(C_K(z)\) fixes each element of \(D\). Thus it sends \(C_G(D)\) onto \(C_K(D)\), and its kernel there has order prime to \(p\). This proves (5).

For \(a\in J^\#\) let \(\Omega_a=(aH_a)^G\), the packet over the \(M\)-class of \(a\). For the action by conjugation of a nontrivial \(D\le K\) one has a disjoint union
\[
                  \Omega_a^D{}_{\rm fix}=
                           \coprod_{r\in a^E} r H_D .              \tag{6}
\]
Here \(a^E\) is its \(E\)-orbit. To verify (6), take the \(p\)-part of a fixed element in \(\Omega_a\). It is conjugate to \(a\) and lies in \(C_G(D)\). A Sylow conjugation in (5) brings this part into \(C_K(D)\) by a member of \(H_D\), since \(C_K(D)\) is a Sylow subgroup there. It is then \(M\)-conjugate to \(a\) by fusion, hence in \(a^E\) since \(a\in Z(K)\). The conjugation by \(H_D\) has not changed its projection to \(C_K(D)\). Conversely the \(p\)-part of any element in \(rH_D\) is \(H_D\)-conjugate to \(r\) by the same Sylow argument and projection. Its commuting \(p'\)-part, after this conjugation, belongs to \(H_r\) by (1). Thus it lies in the packet. The projections distinguish the displayed cosets.

Fix \(a,b_0\in J^\#\). Consider two \(K\)-sets with \(K\)-invariant weights in the ring of cyclotomic integers.

| Set | Action of \(K\) | Weight |
|---|---|---|
| \(\Omega_a\times\Omega_{b_0}\) | Simultaneous conjugation | \(\chi(xy)\) on \((x,y)\) |
| \(a^E\times b_0^E\times\mathcal U\times\mathcal U\) | Trivial on the first two and simultaneous conjugation on the others | \(\chi(rsu)\) on \((r,s,u,v)\) |

For every nontrivial \(D\le K\) the sums of the weights on the two fixed sets are equal. In fact (6) gives for the first
\[
  \sum_{r\in a^E,s\in b_0^E}\ \sum_{u,v\in H_D}\chi(rusv)
      =|H_D|\sum_{r\in a^E,s\in b_0^E}\ \sum_{u\in H_D}\chi(rsu).
\]
The equality uses \(s\in C_K(D)\) normalizing \(H_D\). On the second set the fixed \(p'\)-elements are exactly \(H_D\), giving the expression on the right. Subtracting weights on strictly larger stabilizers in descending order shows that the sums with each prescribed nontrivial stabilizer agree. Points with trivial stabilizer occur in orbits of size \(|K|\) and their weights are constant on those orbits. Thus the total weights agree modulo \(|K|\) in the cyclotomic integer ring.

The first total is the trace of the product of two central packet sums. The two packets have equal size \(|G|/|K|\) by (1) and centrality in \(K\). Their average values are \(c\) by (2). Each packet sum therefore acts by the same scalar, so the first total is independent of \(a,b_0\) in \(J^\#\). The second total is
\[
                      |\mathcal U|\,\lambda_\chi
                      \sum_{r\in a^E,s\in b_0^E}\chi(rs),
\]
by central scalarity of \(b=\sum_{u\in\mathcal U}u\). Compare \(b_0=a^{-1}\) and \(b_0=a\). In the first case exactly \(e\) pairs have \(rs=1\). In the second there are none, since an odd-order element cannot interchange \(a\) with \(a^{-1}\). All other products lie in \(J^\#\). The difference is
\[
                   |\mathcal U|\,\lambda_\chi\,e\,(\chi(1)-c).
\]
It is divisible by \(|K|\) by the comparison of total weights. Since this is an integer, divisibility in the cyclotomic integer ring implies divisibility in \(\mathbb Z\) by rational integrality. All three factors preceding the difference are prime to \(p\), by §2, selection and freeness. This proves (4).

## 4. The two partial families

For every \(i\) the integral vector \(T(u_i-u_{i^*})\) is anti-invariant under the bar and has squared norm two. Thus it equals \(\rho_i-\bar\rho_i\) for an irreducible \(\rho_i\) with \(\rho_i\ne\bar\rho_i\). Call those two coordinates the pair of \(i\). Distinct unordered pairs of indices use disjoint pairs of coordinates by orthogonality. Both coordinates are selected. Indeed \(\lambda_{\rho_i}=\lambda_{\bar\rho_i}\). If it were divisible by \(p\), (2) would give zero averages on all the packets for their difference. But \(T\) copies \(u_i-u_{i^*}\) constantly to each packet, and this difference is nonzero somewhere on \(K^\#\), since it has degree zero, vanishes off \(K\), and has squared norm two. This proves selection.

Consequently, for each signed unit \(v\) on any of these pairs, and any \(f\) in the degree-zero lattice, we have
\[
                   [T f,v]_G=[f,v|_M]_M .                           \tag{7}
\]
Indeed the inverse pairing of IT-06 uses the average on \(xH_x\), and (2) says this average is \(v(x)\) for \(x\in K^\#\). In particular for any integer combination of the \(u_i\) of degree zero the corresponding pairing is computed by restriction of \(v\) to \(K\) and reciprocity.

Apply IT-05 first just to the \(m\) linear indices. It supplies orthonormal signed units \(v_l\) on their pairs with \(v_{l^*}=\bar v_l\) and
\[
                     T(u_l-u_k)=v_l-v_k.
\]
When \(m=2\) either choice of orientation is allowed for now.

Separately, call an index \(a\) detecting if \(J\nleq\ker\theta_a\). This family is invariant under the bar and consists of nonlinear characters since \(J\le K'\). Put \(b_1=|K:J|\). Central scalarity and the degree sum give
\[
         d_a^2\mid b_1\quad(a\text{ detecting}),\qquad
         \sum_{a\ \rm detecting}d_a^2=(|J|-1)b_1/e .               \tag{8}
\]
For the first assertion the contribution of \(J\) to the norm on \(K\) gives \(d_a^2\le b_1\), and these are powers of \(p\). The second removes the irreducibles of \(K/J\) from the full degree sum and divides by the orbit length. The right side is divisible by \(b_1\), since \(E\) acts freely on \(J^\#\).

Let \(d_0\) be the least detecting degree and put \(n_a=d_a/d_0\) on this family. These are integers by the chain of \(p\)-powers. For any occurring \(n_a>1\), the positive sum over smaller detecting degrees of \(n_c^2\) is a multiple of \(n_a^2\). Indeed before division by \(d_0^2\) the total sum and every term of degree at least \(d_a\) are divisible by \(d_a^2\), by (8). Hence the sum over smaller normalized degrees is at least \(n_a^2>2n_a\). If the least-degree family has only two members, this also shows there are no larger detecting degrees. Applying IT-05 with degree scale \(e d_0\) gives a coherent extension on the detecting subfamily, with signed units supported on the detecting pairs. This is independent of any orientation on the linear indices.

## 5. Joining the families and completing the extension

For a linear index \(l\), the restriction multiplicities \([v_l|_K,\theta_a]\) on all detecting orbits are \(d_a\alpha_l\) for one rational number \(\alpha_l\). Indeed for a fixed detecting index \(a_0\) of degree \(d_0\), the image of \(u_a-n_a u_{a_0}\) is supported on the detecting pairs by §4. Pair with \(v_l\) and use (7). This proves the assertion for representatives and hence for their translates by conjugacy invariance.

Subtracting \(\alpha_l\operatorname{reg}_K\) from \(v_l|_K\) leaves only characters inflated from \(K/J\). Therefore \(v_l\) takes one value \(c_l\) on \(J^\#\), with \(v_l(1)-c_l=|K|\alpha_l\). Its selection and (4) make \(\alpha_l\) an integer. Moreover it is one integer \(\alpha\) independent of \(l\), since
\[
                   (v_l-v_k)|_K=(u_l-u_k)|_K.                     \tag{9}
\]
The equality holds on \(K^\#\) by copying the packet values, and at the identity because the packet extension is supported off 1.

There is also one integer \(c_0\) with
\[
                      [v_l|_K,\theta_k]=c_0+[l=k]                 \tag{10}
\]
for all linear indices \(l,k\). For fixed \(l\), pair \(v_l\) with \(T(u_k-u_j)\) and use (7) to obtain the differences in \(k\). Then (9) gives independence of the constant in \(l\), since \(u_l|_K\) is the orbit sum with each multiplicity one.

Choose a reference linear index \(l\). For a detecting \(a\) of degree \(d=d_a\), \(T(u_a-d u_l)\) has squared norm \(1+d^2\), and its coefficient at \(v_k\) is
\[
                       d(w-[k=l]),\qquad w=\alpha-c_0 .
\]
Hence \((w-1)^2+(m-1)w^2\le1+1/d^2<2\). The integer \(w\) is zero unless \(m=2,\ w=1\). In this case change both linear units to the negatives of their duals. Their difference is unchanged. Equations (9)–(10) then replace \(\alpha,c_0\) by \(-\alpha,-c_0-1\), so \(w\) becomes zero. This choice works simultaneously for all detecting \(a\).

It follows that
\[
                          v_a=T(u_a-d_a u_l)+d_a v_l              \tag{11}
\]
has squared norm one. Its pairing with the difference on its own pair is one, so it is supported there. For dual \(a\) the resulting units are dual, since (11) is independent of the choice of the reference linear index. This constructs an orthonormal assignment on the combined family, agreeing on all degree-zero combinations by the degree-unit basis. It need not agree with an arbitrary initial orientation of two detecting characters. The only use of that earlier orientation was the restriction calculation on their differences.

For a remaining index \(i\) of degree \(d>1\) the character factors through \(K/J\), so \(d^2\le b_1\). Define \(v_i\) by (11) using \(i\) in place of \(a\), and let \(t=[v_i,v_l]\). Expanding as in IT-05 gives \(\|v_i\|^2=1+2dt\) and \([v_i,v_a]=d_a t\) for every detecting \(a\), without any ordering of the degrees here. Its own pair costs at least one and the detecting pairs are disjoint from it. But (8) gives
\[
               \sum_{a\ \rm detecting}d_a^2
                    =(|J|-1)b_1/e\ \ge\ 2b_1>2d ,
\]
since \(e\) is odd and divides the positive even number \(|J|-1\). Therefore \(t=0\) and \(v_i\) is again a signed unit on its own pair. Duality and the degree-unit basis finish the proof for the full family. \(\square\)

## 6. Exact use in the odd-order proof

In the [actual type I assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIFrobeniusCoherentFamily.lean), take \(M=L\), \(K=\operatorname{hallCoreIn}(L)\) and the specified complement \(E\). The Hall core here is the product of the normal Sylow subgroups, hence nilpotent. The application requires the local claims that \(K,E\ne1\), \(M=K\rtimes E\), the action of \(E\) on \(K^\#\) is free, and the given signalizers on \(K^\#\) satisfy (1) and fusion. The ambient odd order implies odd \(K\) and \(E\). On those inputs:

* The orbit calculation of §1 gives the entire family of induced irreducibles, closed under duality, with a degree-\(e\) member and at least two members. Also \(2e\mid |K|-1\).
* IT-06 identifies the exact support extension and proves integrality. The map constructed above agrees on the full integral degree-zero kernel. If the source uses a total function with axioms only on the integral span, extend by zero outside the span. Membership on virtual coordinates is the image test of IT-02, and the asserted identities are only used on the span.
* For any coherent map, its images of \(u_i,u_{i^*}\) must be the two signed units with difference \(T(u_i-u_{i^*})\). Thus each image is the positive unit \(\rho_i\) or the negative of its dual. The theorem gives existence and this orientation alternative without any uniqueness claim in the two-index case.

The source splits coherence into [trivial intersections, commutativity and an exponent condition](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIAlternativesFrobeniusDadeCoherence.lean#L261-L315). The argument above gives the extension directly under the common packet data. In particular the use of the [nilpotent trivial-intersection theorem](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/SibleyNilpotentFrobeniusCoherence.lean) can be replaced here by §§2–5. Group-theoretic derivations of the type I Frobenius action or the signalizers remain separate. This result has no bearing on a putative free action when \(C_K(t)\ne1\) for some \(1\ne t\in E\), as happens in the [types III–V noncoherence problem](../FT/coherence/README.md).

## 7. Even-order application

For an odd prime power \(q\equiv3\pmod4\), take \(G=\operatorname{PSL}_2(q)\), \(K\) the image of the upper unitriangular group, and \(M\) the stabilizer of the first coordinate line. Then \(K\) is the additive group of the field, \(E\) is the image of the determinant-one diagonal group and has order \((q-1)/2\), odd. Its action on \(K\) is multiplication by the nonzero squares and is free on \(K^\#\). Every nontrivial translation has exactly one fixed projective point, so a conjugator returning such an element to \(K^\#\) stabilizes the first coordinate line. Thus (1) holds with \(H_x=1\).

Exactly two nonprincipal orbits on \(\operatorname{Irr}(K)\) occur, exchanged by duality. The packet map here is induction on the degree-zero lattice they generate. The theorem, or the two-index case of IT-05, gives exactly two coherent maps, with ordered images \((\rho,\bar\rho)\) or \((-\bar\rho,-\rho)\) for a nonreal ordinary pair of \(G\). Their difference is the induction of the difference of the two local characters. This produces a pair supported in difference on the unipotent classes without a prescribed complete character table of \(G\).

For a nonabelian kernel where the large-abelianization bound fails, let \(V=\mathbb F_{27}\) as a three-dimensional vector space over \(\mathbb F_3\), and \(J_0=\bigwedge^2 V\). Make \(K=V\times J_0\) a group by
\[
      (x,s)(y,t)=(x+y,s+t+x\wedge y).
\]
Bilinearity gives associativity, and the commutators \(2x\wedge y\) generate \(K'=J_0\). Let \(E\) have order 13, acting by multiplication on \(V\) and by the exterior square on \(J_0\). A generator on \(V\) has eigenvalues \(\alpha,\alpha^3,\alpha^9\) for an element of order 13. The three products on \(J_0\) have nonzero exponents \(4,10,12\) modulo 13, so every nonidentity member acts freely on \(K^\#\). Here \(m=2\) and nonlinear characters exist, so the inequality (6) of IT-05 fails at the first nonlinear degree.

For a concrete ambient group let \(R\) be the elementary abelian 2-group of functions on \(V\) with values in \(\mathbb F_2\). Let \(M=K\rtimes E\) act by the permutations of \(V\) through \((K/K')\rtimes E\), and put \(G=R\rtimes M\). Projection to \(M\) gives fusion control and \(C_G(x)=C_R(x)\rtimes C_M(x)\), with \(C_R(x)\) a 2-group. Thus (1) holds. For the indicator \(r\in R\) of zero, \(K\cap K^r=C_K(r)=K'\), since all nonzero translations move that indicator. In this example the quotient projection itself gives a check of coherence. Every lift of \(x\in K^\#\) has \(3\)-part conjugate into \(K\) above \(x\) by Sylow conjugacy in \(R\rtimes K\), and the remaining part belongs, after conjugation, to \(C_R(x)\). Thus inflation through \(G\to M\) agrees with the packet map on degree zero.

## 8. Arithmetic scope and checks

The [ordinary character rules](Characters.md), [isometry rules](Isometries.md) and [finite interpretation theorem](General.md) apply throughout. In §2 there are at most \(|G|\) cycles and \(|G|+2\) scalar labels for interpolation. Determinant tests over \(R\) use fractions with denominators prime to \(p\). The invariant in the trace calculation records the already processed cycles, the remaining commuting idempotent and its change-of-basis identities. In §3 the acting subgroup is fixed and its subgroups occupy at most \(2^{|K|}\) masks. Both weighted sets have at most \(|G|^4\) entries. Exact stabilizers are recovered by a descending traversal of the mask list, using the equality of fixed weights already proved. Congruence is divisibility in an integral cyclotomic basis. In §§4–5 the partial list of signed units has length at most \(|K|\), every pairing is a finite sum in the ordinary tables, and the choice at \(m=2\) has two alternatives. These are induction statements about existence of checked partial records with their arithmetic traces. No induction on an unknown global character map occurs.

The argument in §§3–5 uses three distinct requirements. All nonidentity kernel elements need the packet formula (1), the particular selected pair must have nonzero packet difference, and the central subgroup used for the congruence must be invariant under the complement. In particular the congruence was proved for selected characters only. In (6) the \(p\)-part of an element of \(rH_D\) need not equal \(r\). The proof uses conjugacy inside (5), which is sufficient for the weighted fixed-set comparison.
