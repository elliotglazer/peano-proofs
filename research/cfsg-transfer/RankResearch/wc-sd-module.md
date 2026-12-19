# The defining-prime rank obstruction in the balanced split case

## 1. Exact scope

Use [the semidihedral inertia setting](wc-sd-inertia.md), including its common fixed group hypothesis, with \(q=p^f\equiv-1\bmod4\). In particular \(q\ge7\), \(p\equiv3\bmod4\) and \(f\) is odd. The letters \(H,O,Y,L,z,y,E\) have the same meanings, and the action of \(y\) modulo \(O\langle z\rangle\) is the split projective involution represented by \(\operatorname{diag}(-1,1)\). Put
\[
        d=\nu_p[O:C_O(y)],\qquad
        D=H^\infty,\quad B=D\cap O .
\]
Here \(D\) denotes the last derived term, no longer a character dimension. The rank in this note is over the prime field unless specified otherwise.

**Theorem.** If \(B\) is a \(p\)-group and \(d<3f\), then \(B=1\) and (C) holds. In particular \(d<2f\) suffices. More generally a counterexample with \(B\) a \(p\)-group must have a nonzero simple module in a central elementary abelian subgroup of \(B\), with a translation-fixed weight fixed by a nonidentity odd multiplier. Its digits satisfy the explicit restrictions of §5.

The \(p\)-group hypothesis follows from coverage at all other odd primes. We give this reduction separately. We do **not** assume that \(O\) is abelian, that any irreducibles on \(B\) are linear, or that the rank estimate has already been proved in all cases. No global order estimate is used within the theorem.

### Coverage outside the defining prime

Suppose that for each \(r\ne p\) dividing \(|O|\) and a Sylow \(r\)-subgroup \(R\) of \(O\), the image of \(C_H(R)\) in \(Y\) contains \(L\). Then \(B\) is a \(p\)-group. For every \(H\)-chief factor \(M/N\) inside \(B\) of order a power of \(r\), \(R\cap M\) maps onto \(M/N\) by Sylow orders. Therefore \(C_H(M/N)\) supplements \(O\) over \(L\). The quotient of \(H\) by this centralizer is solvable, since \(O\) has odd order and \(Y/L\) is cyclic. Thus \(D\) centralizes \(M/N\).

Indeed \(D\) maps onto \(L\) by perfectness of the latter. Induct on a chief series of \(H\) inside \(B\), taking a minimal nontrivial \(H\)-normal subgroup \(M\le B\), elementary abelian by solvability, and applying induction modulo \(M\). The conclusion modulo \(M\) gives \(B/M\) a \(p\)-group. For \(M\) at another prime, \(M\le Z(D)\) by the preceding paragraph. Hence \(B=M\times P_0\), taking \(P_0\) Sylow at \(p\), since a central subgroup and a complementary Sylow subgroup commute. The subgroup \(P_0\) is characteristic in \(B\). Now \(D/P_0\) is a perfect central extension of \(L\) with nontrivial odd kernel, impossible by [the splitting proof](wc-inertia.md#3-a-lifting-fact-for-the-full-inertia-case), also valid at \(q=7\) as observed in [the semidihedral inertia note](wc-sd-inertia.md). Thus \(M\) is at \(p\) and the induction follows. Its hypothesis on the action on the non-\(p\) chief factors passes to the quotient by its formulation in terms of the given series.

## 2. The finite-field module calculation

We supply a direct calculation of the simple modules used below. The separate [matrix coefficient argument](wr-borel.md) gives an alternative. Write \(P=\mathrm{PGL}_2(q)\), \(S=\mathrm{PSL}_2(q)\), \(k=(q-1)/2\), \(U=\{x\mapsto x+a\}\), and \(\epsilon\) for the sign character of \(P/S\). For each even integer \(0\le t\le q-1\), write \(t=\sum_{i=0}^{f-1}t_i p^i\) in base \(p\). Over \(\mathbf F_q\) form
\[
     W(t)=\det^{-t/2}\otimes
       \bigotimes_{i=0}^{f-1}(\operatorname{Sym}^{t_i}\mathbf F_q^2)^{(p^i)} .
\tag{1}
\]
On the \(i\)-th tensor factor use the matrix obtained by raising entries to \(p^i\). Scalar matrices act trivially in (1). The complete list of simple \(P\)-modules over this field consists of \(W(t)\) and \(\epsilon\otimes W(t)\), all absolutely irreducible. They remain absolutely irreducible on \(S\).

To verify this use the column basis \(X,Y\). A basis of the tensor space has labels \(j=\sum j_i p^i\), \(0\le j_i\le t_i\), corresponding to the products of \(X^{t_i-j_i}Y^{j_i}\) in the different factors. The upper translation with parameter \(a\) sends \(Y\) to \(Y+a^{p^i}X\) in the \(i\)-th factor. The coefficient of the all-\(X\) vector on the translated \(j\)-th basis element is \(a^j\). Since the distinct powers have degree at most \(q-1\), this proves that the invariant space of \(U\) is the all-\(X\) line. Opposite translations of the all-\(X\) vector have coefficients \(a^j\prod_i\binom{t_i}{j_i}\), with all these binomial products nonzero. Their span is the entire space. Every nonzero invariant submodule has nonzero \(U\)-fixed vectors by the elementary fixed-vector theorem for a \(p\)-group in characteristic \(p\), proved by taking the kernel of a central order-\(p\) operator minus one and inducting on the quotient. These arguments work over all extensions and use only elements of \(S\).

On that fixed line a multiplier \(a\in\mathbf F_q^\times\) acts by \(a^{t/2}\), or \(a^{t/2+k}\) after the sign twist. These distinguish all labels except the collisions between \(t=0,q-1\), where dimensions one and \(q\) distinguish the rows. The restriction to the square multipliers on \(S\) distinguishes different \(t\) with the same endpoint convention.

Here is an elementary completeness argument. The traces of distinct absolutely simple modules over a splitting field are linearly independent as functions on the group in its own characteristic. For detail, for pairwise nonisomorphic such modules \(V_i\) take \(\bigoplus_i V_i^{\dim V_i}\) and the vector whose coordinates in each block list a basis of \(V_i\). The span of its translates is the whole module. Otherwise there is a nonzero map to a simple module killing that span, by taking a simple quotient. Such a map must be a scalar linear combination of the coordinate maps in one block, by Schur's lemma, impossible on that vector. Thus elements of the group algebra can realize any one matrix unit in one block with zeros in all others, proving trace independence. Over a finite splitting field the scalar conclusion in Schur's lemma also follows by extending scalars and testing kernels.

The trace in characteristic \(p\) depends only on the prime-to-\(p\) part of an element. On each eigenspace of that part, the commuting \(p\)-part is unipotent. The number of prime-to-\(p\) conjugacy classes of \(P\) is \(q+1\). Besides the identity there are the inverse pairs of nonidentity elements in cyclic tori of orders \(q-1,q+1\), with one singleton involution in each. Thus the list of \(q+1\) modules just exhibited is complete. More explicitly, to rule out any further simple module over \(\mathbf F_q\), choose a simple quotient after passing to a finite extension on which it is absolutely simple. Its trace would be additional unless it is one of the displayed modules, in which case a nonzero homomorphism to that module descends by solving the linear equations over \(\mathbf F_q\) and gives an isomorphism. The finite extension step can equally be avoided by taking a simple module over \(\mathbf F_q\), testing its commuting endomorphisms, and successively adjoining a root of the characteristic polynomial of a nonscalar commuting endomorphism. Its eigenspace gives a smaller nonzero submodule, so one can repeat on a simple submodule of smaller dimension. A scalar commutant gives absolute simplicity by the same spanning argument, which gives the full matrix algebra on that module. With the submodule construction, descend the resulting homomorphism in the reverse direction. The final field has at most \(\dim V\) adjoining steps of degrees at most \(\dim V\).

## 3. Dimensions of prime-field sections

The following consequences use only the list (1), including its two signs. For a simple \(P\)-module \(W\) over \(\mathbf F_p\) extend scalars to \(\mathbf F_q\). The resulting module is a direct sum of simple modules in one Frobenius orbit, allowing repetitions. Indeed the sum of simple submodules is nonzero and stable under the coefficient Frobenius. A Frobenius-stable subspace in a prime-field basis descends to \(\mathbf F_p\), since the unique reduced row echelon basis is itself fixed. Thus this sum is the whole module, and the same argument applied to any orbit sum proves the assertion. This uses no multiplicity-one hypothesis.

Frobenius rotates the digits of \(t\). In fact the tensor factors are cyclically shifted, and the determinant exponent may change by \(k\) modulo \(q-1\). Such an extra sign has no effect on the digit period. If the period is \(e\mid f\), the number of distinct conjugates is at least \(e\). Put \(b_0=f/e\), odd. For a nontrivial action of \(S\), \(t\ne0\). Its digit sum is even and therefore so is the sum in the repeated block of length \(e\). The dimension of each absolutely simple factor is
\[
                      N=\prod_i(t_i+1)\ge3^{b_0}.
\tag{2}
\]
Indeed the product over one block is at least one plus its digit sum. Every nonzero \(S\)-invariant subspace of \(W\) has prime-field dimension at least
\[
                           eN\ge3f .
\tag{3}
\]
To check this, extend the subspace to \(\mathbf F_q\) inside the semisimple restriction to \(S\). All simple constituents on restriction are nontrivial by (1), and have the indicated \(t\) up to rotation. One such constituent brings all its conjugates, distinct as \(S\)-modules for distinct digits by the square-multiplier test. Here the possible endpoint collision with \(t=0\) never occurs. This proves (3) also for the dual, which is simple over the prime field and nontrivial on \(S\).

An absolute simple factor contributes at least \(\lfloor N/2\rfloor\) to the rank of \(y-1\). Up to the sign from the determinant and quotient twist the eigenvalues on the monomial basis are \((-1)^{\sum_i j_i}\). The difference of the two counts is up to sign \(\prod_i\sum_{a=0}^{t_i}(-1)^a\), equal to zero or of absolute value one. This also proves the claim for the dual. In particular the rank is at least \(e\lfloor N/2\rfloor\).

## 4. Detecting a central elementary abelian subgroup

Take \(B\ne1\) and suppose \(B\) is a \(p\)-group. Put \(H_*=D\langle y\rangle\). Its quotient by \(B\) is \(Y\) and it contains \(z\), since \(D\) maps onto \(L\) and the unique involution above \(-I\) is \(z\). Indeed the coset \(zO\) has the central representative \(z\), and taking the involution power of any lift in \(D\) gives it. The quotient by \(B\langle z\rangle\) is \(P\). In particular the [inertia calculation](wc-sd-inertia.md) applies unchanged to the restriction of the same faithful representation \(V\) to \(H_*\).

We must have \([D,B]\ne1\), since otherwise \(D\) is a perfect odd central extension of \(L\), which splits. Choose \(M\le B\) normal in \(H_*\), minimal with \([D,M]\ne1\), and put \(M_0=M\cap Z(D)\). Then \([D,M]=M\), because if it were proper it would be centralized by \(D\) by minimality, and a perfect group acting trivially on a normal subgroup and on the quotient acts trivially on the whole group when the subgroup is central. Explicitly the changes of each element would form a homomorphism from \(D\) to the central subgroup. The same argument shows \(D\) acts nontrivially on \(M/M_0\).

Every proper \(H_*\)-normal subgroup of \(M\) is contained in \(M_0\), so \(W=M/M_0\) is a minimal normal subgroup of \(H_*/M_0\) and is elementary abelian. Since \(B\) is a normal \(p\)-group it acts trivially on \(W\), by its nonzero fixed vectors. Thus \(W\) is a simple prime-field \(P\)-module nontrivial on \(S\), and
\[
                             [B,M]\le M_0.
\]

We claim \([B,M]=1\). Otherwise take an irreducible \(\theta\) of \(B\) in \(V\) detecting an element of \([B,M]\) by faithfulness. Its central character on \(M_0\) is a linear character \(\lambda_0\). Commutators give a pairing
\[
             (b,mM_0)\longmapsto\lambda_0([b,m])
                          \qquad(b\in B,\ m\in M).
\]
It is multiplicative in each entry since \([B,M]\) is central in \(D\). Its values are \(p\)-th roots, identified with the additive prime field. The image of the induced map from \(B\) to \(W^\vee\) is nonzero and \(S\)-invariant since \(\lambda_0\) is fixed by \(D\). By (3) its size is at least \(q^3\). The transpose has the same rank, by ordinary matrix rank on \(B/\Phi(B)\) and \(W\). Hence matrices representing elements of \(M\) on \(\theta\) exhibit at least \(q^3\) distinct simultaneous weights for conjugation by \(B\), by the scalar commutator identity. The matrices from distinct weights are linearly independent, giving
\[
                               \theta(1)^2\ge q^3 .
\]
This contradicts the inertia bound \(\theta(1)<q\). For the full or index-two case that bound is (7) in [the inertia note](wc-sd-inertia.md), and for the point stabilizer case it is (2) there. This proves the claim without assuming \(M\) abelian in advance.

It follows that \(M\le Z(B)\). Since \(M/M_0\) has exponent \(p\) and \(D\) centralizes \(M_0\), \([D,M]=M\) gives \(M^p=1\). Thus \(M\) is elementary abelian. The group \(P\) acts on it, since \(z\) centralizes \(H\). The restriction of every irreducible \(\theta\) of \(B\) in \(V\) to \(M\) is a multiple of one linear character \(\lambda\). Each such \(\lambda\) is fixed by the inertia image \(R\) of \(\theta\). A nonprincipal \(\lambda\) cannot be fixed by \(S\) since \([D,M]=M\). Therefore all nonprincipal \(\lambda\) are fixed by a projective translation group \(U\) in suitable coordinates and by an odd multiplier subgroup of order \(c'>1\), by (2) of the inertia note.

Finally every such \(\lambda\) vanishes additively on \(M_0\). Indeed after identifying the \(p\)-th roots with \(\mathbf F_p\), the sum of the \(S/U\) translates of \(\lambda\), one for each coset, is \(S\)-invariant and hence zero. On \(M_0\) it restricts to \([S:U]\lambda\), with coefficient prime to \(p\). Faithfulness on \(M_0\) now gives \(M_0=1\). This proves that \(M\) itself is simple over \(\mathbf F_p\), and that a nonzero weight in \(M^\vee\) is fixed by \(U\) and by an odd multiplier of order \(c'>1\). This conclusion is independent of any numerical bound on \(d\).

## 5. The forced rank

Take the nonzero weight of §4. In \(M^\vee\otimes\mathbf F_q\), at least one projection to a simple summand is nonzero and still fixed by \(U\) and the subgroup of order \(c'\). Use its label \(t\ne0\). By (1) the \(U\)-fixed line has multiplier exponent \(t/2\) or \(t/2+k\). Thus
\[
                         c'\mid t,\qquad c'\mid q-1,\quad
                         c'>1\text{ odd}.
\tag{4}
\]
By the ranks in §3 and the same rank on a space and its dual,
\[
     d\ \ge\ \log_p[M:C_M(y)]\ \ge\ e\left\lfloor N/2\right\rfloor.
\tag{5}
\]
Here the logarithm denotes the exponent in a \(p\)-power. For the first inequality use \(M\triangleleft B\) and \(B\triangleleft O\), applying the index identity first to \(B C_O(y)\) and then to \(M C_B(y)\).

If \(b_0=f/e\ge3\), (2) gives \(\lfloor N/2\rfloor\ge(3^{b_0}-1)/2\ge3b_0\). This gives \(d\ge3f\). Otherwise \(e=f\), and \(d<3f\) would imply \(N\le5\). Since the digit sum is positive and even, (1) permits only
\[
                  t=2p^i,\qquad p^i+p^j\ (i<j),\qquad 4p^i
\]
among the available digits. The first and last violate (4). For the middle label a prime \(r\mid c'\) would give \(p^{j-i}\equiv-1\bmod r\) while the order of \(p\) modulo \(r\) divides the odd integer \(f\). This too is impossible. This proves \(d\ge3f\) if \(B\ne1\), completing the theorem. For \(B=1\), \([D,O]\le D\cap O=1\) and the image of \(D\) is \(L\), giving precisely (C).

The estimate records a real distinction at its endpoint. For example over \(\mathbf F_7\) the label \(t=6\) has a \(U\)-fixed line fixed by the order-three multiplier subgroup, and one of its two signs gives \(y-1\) rank three. The rank argument by itself cannot replace the strict inequality by \(d\le3f\).

## 6. Dependencies and finite bounds

The character use is confined to the small ordinary representation \(V\) on the subgroup \(D\langle y\rangle\), the coset vanishing hypothesis inherited there, and the inertia inequalities. No hypothesis about the action of a Sylow \(p\)-subgroup on a chosen irreducible is needed. In particular no ordinary nontrivial constituent on the original \(O\) is assumed to factor through an abelianization. The two applications of faithfulness concern just the actual restriction of the faithful representation of \(G\). The hypothesis that \([B,M]\) is central at the time the pairing is formed follows from the minimal choice of \(M\), before any claim about its own commutativity.

The digit calculations use matrices over \(\mathbf F_q\) of dimension at most \(q\) for each absolute simple factor. The descent step, the common-weight calculations and the elementary field extensions in §2 are finite linear algebra, with repeated extensions along strictly decreasing matrix dimensions. The minimal subgroup is chosen in the subgroup table of \(G\), and the degree estimates come from the ordinary lists and bounded determinant normalization in [the inertia note](wc-sd-inertia.md).

## 7. A direct exclusion for prime fields

Keep the assumption that \(B\) is a \(p\)-group, but make **no** assumption on \(d\). If \(q=p\) then \(B=1\). This proof uses §1 and the inertia theorem, omitting §§2–6.

Indeed \([D,B]=B\) since \(D/[D,B]\) is a perfect central extension of \(L\) by an odd group and the splitting argument applies. Take any nonprincipal irreducible \(\theta\) of \(B\) in \(V\) if \(B\ne1\). It exists by faithfulness. Apply the inertia theorem on \(D\langle y\rangle\); its last derived subgroup is \(D\). The first alternative there is impossible by \([D,B]=B\). Thus its projective inertia fixes a unique rational point and contains all translations at that point. Its multiplicity is at least two by (5) of the inertia calculation.

The center of \(B/\ker\theta\) contains an element of order \(p\). Its scalar on \(\theta\) is a primitive \(p\)-th root by faithfulness on that quotient. Therefore at least \(p-1\) distinct Galois conjugates of \(\theta\) occur on \(V\), by rationality of \(\chi\). They have exactly the same inertia subgroup since powering roots of unity commutes with transport of the characters. The \(q+1\) conjugate points give disjoint such lists, since the fixed point of each inertia subgroup is unique. Consequently
\[
             \dim V-\dim V^B\ge2(p-1)(q+1).
\]
For \(p=q\) this contradicts (3) of the inertia calculation. This covers \(q=7\) as well, independently of the small degree enumeration in [the split covering calculation](ws-split.md).

More generally let \(c\) be the order of the multiplier subgroup in the inertia of \(\theta\). At one point the multiplier orbits on the union of the Galois and multiplier images all have size \((q-1)/c\). The Galois orbits there all have size divisible by \(p-1\), by the same scalar argument. Hence the size of the union is divisible by
\[
                    \operatorname{lcm}(p-1,(q-1)/c)
                 = \frac{q-1}{\gcd(c,(q-1)/(p-1))}.
\]
By (2) of the inertia note the multiplicity of each member is divisible by \(2c_2\). In particular, even for a non-linear constituent,
\[
       2(q^2-1)>\dim V-\dim V^B
          \ \ge\ \frac{2(q^2-1)c_2\theta(1)}
                        {\gcd(c,(q-1)/(p-1))}.
\tag{6}
\]
The strict inequality strengthens further to \((q-1)^2\) on the left under the nontriviality assumption by [the split covering calculation, §2](ws-split.md), since \(B\le O\). The greatest common divisor in (6) is odd as \(f\) is odd.
