# A root and a residual coordinate

17 December 2026 UTC. This note develops the arithmetic reduction in [the modules](../modules). The earlier articles, source history and exact numerical goals are in [the inventory](../PROJECT.md). The reduction is conditional. A small common transport at a real radical has yet to be proved.

## AR3-F01. Which count matters

The four-level proof spends at most \(\log(r/d)\le n\) for the ordinary Taylor matrices. Its digit representation of a large integer uses about \(k\) variables, where the small target entries must have logs at most \(2H'/k\). In its other estimates \(k\) must cover an exponential of the log size of a large mask alphabet. With \(n\) at least a power of that digit count, the extra exponential is costly.

Keep the contact and elimination construction of the four-level proof. Use \(s=2^{4N}\), \(L=2^{s^2}\), \(C=L^{30}\), \(\rho=\zeta=L^{-50}\). These degrees are fixed before selecting a certificate prime. Removing the \(k\) digit count and the \(L\) power count separately will leave only \(O(s^2)\) labels. It suffices to spend \(O(f\log k)\) on the row ratio if \(f\) is polynomial in \(s\).

## AR3-F02. One linear factor and binary powers

For \(x=(a,b)\) choose \(w'_1 b-w'_2 a=1\). Then with \(t=b+ja,\ u=-w'_2-jw'_1\) one has \(u x+t w'=(1,-j)\). At a certificate prime take the homogeneous eliminant \(B_{\rm el}\) of degree \(L\). Its projective specialization \(B_{\rm el}(1,-j)\) is nonzero for some \(j=0,\ldots,L\), since \(p>L\). Construct all candidate data before fixing this index. One index works for unboundedly many primes, or for a large fraction in the finite variant.

Use the old grouped marks \(M_\nu=g_\nu^{e_\nu} y'_\nu\), with \(d=\prod g_\nu^{b_\nu}\), and the single modulus \(t d\). In the case where the low derivatives vanish at the target, the multiplier to reduce modulo \(t\) has the form \(d u^L R_\alpha\). Record residues and quotients only for \(d u^L\) and \(x_i^{2^h}\), \(i=1,2,\ 0\le h\le s^2\). This covers every power through \(L\) by a product of at most \(s^2+1\) list entries per coordinate. With \(H=\log(a+b)\), the log of each residue is at most \(2H\) when the threshold is exceeded. The error allowed in the contact count is \(0.03\cdot600s^2 H\). The binary product costs only \((4s^2+6)H\), leaving room for the other terms. This is a compression of the [linear-factor method](../../../four/wt-linear-row.md). The entry \(d u^L\) is essential because multiplying all the unreduced factors first would reinstate an \(L\) loss.

## AR3-F03. Encoding each entry

For each recorded integer \(v\) separately use \(v=Z_{v,1}^k+Z_{v,2}\). The target takes \((v^{1/k},0)\) with \(k=3^{RB}\). The two weights are the upper rounding of \(\log^+ |v|/H\) to the next available multiple of \(s^{-10}\), always positive, and one. This bounds the target archimedean contribution of a monomial by its weighted degree times \(H/k\), uniformly over every embedding. On the other hand the positive Witt slots from the substitution cost no more energy, by the substitution lemma of the four-level article.

For \(P=p^{s-1}\), remove every full \(kP\) block of the first base coordinate by \(Z_{x_i,1,0}^{kP}=x_i(Z_0^P)-Z_{x_i,2,0}^P\). The remainders cost less than \(4kP\) in weighted degree. The degree in the residual vector before extraction is at most \(LP\) by ring linearity up to a translate, and the binomial expansion adds at most \(LP\). All remaining positive first slots cost at most \(2sLP\). With \(k>L^{1000}\) these terms together use at most \(5kP\). The binary replacements of AR3-F02 then use at most another \((4s^2+6)kP\). The low representative consequently fits in the contact gain. In the second representative the high-degree terms carry \(td\), and the energy bound permits transferring the full base powers in ordinary Taylor order through \(2\lfloor\rho T\rfloor\). The details are [Division on jets and A low representative](../modules/gluing.tex) and [One certificate](../modules/application.tex).

At each simulation prime \(\ell\equiv2\bmod3\) choose a degree-one place by [the real cube-root tower](../modules/fields.tex). Choose the small rational integer record \(\widehat v\) satisfying the exact mark, linear and division equations. With \(a_v\) the least nonnegative integer representing the real root modulo the \(s\)th power of the place, use \((a_v,\widehat v-a_v^k)\) for the helper label. It is integral, congruent to the target label there and realizes the desired entry exactly. The residual coordinate means one need not lift a helper record to actual roots or put all the helper fields in the price argument. This separation of roles is why the degree bound of the field is \(k^Q\) regardless of the number of helpers.

## AR3-F04. Quantitative order

In the conditional version use
\[
 R=2^{140}s^{20},\quad B=2^{24}R^6,\quad k=3^{RB},
 \quad Q=64 s^2,\quad n=Q^{60},\quad X=nB .
\]
Then \(X=2^{1224+960N}\) and \(c>T_3(2100N+4000)\) gives \(H>2^{X^2}\). The field degree is at most \(k^Q<e^{X/10}\). The ratio of the Taylor row and column counts satisfies \(\log(r/d)\le6Q RB\), which can exceed \(n\). In the four-site test the same quantity is multiplied by \(|MT_0|\) in the size, comparison and final gap bounds. The original geometry, independently of the new choice of \(B\), has \(|MT_0|\le4R_0\) and \(e_{\rm gap}^{-1}\le2^{18}R_0^4\) for \(R_0=2^{80}s^6\). Hence
\[
 \frac{6 Q R B\,|MT_0|}{e_{\rm gap} X}
   \le 2^{23} Q R R_0^5/n =2^{209}s^{-68}\le 2^{-335}.
\]
Using the coarser \(R\) throughout this inequality would fail. Every geometry estimate in this paragraph is specific to the four-level placement. A change in placement needs its own check.

At the certificate primes the auxiliary recurrence uses only a log bound \(O(2^{2s}\log s)\) for the threshold on \(p\). The [finite variant](../modules/finite.tex) gives \(e^{Y/2}\) primes with \(Y=e^{-800X}H'\) and \(Y<\log p\le e^{2X}Y\), each with one unramified degree-one place in the target field and with the indicated sign-matrix ranks. If the certificate prime need not be bounded, first split the finitely many candidate fields completely using a primitive element and an integer polynomial prime-divisor argument. This gives every place over an unbounded arithmetic set, with no analytic density assumption.

## AR3-F05. Limits of the argument

The article's characteristic-zero transport originally uses integer shifts. At an algebraic target, reducing at every certificate place supplies legitimate Witt arguments. It does not supply the integer permutation matchings in the interpolation route. For a first-superdiagonal move the scalar formula still works, and the fact that denominators at different helpers may be coprime can be handled locally. If a rational helper matrix has additional denominator \(d_\ell\) prime to its assigned prime, multiply the entire block by \(d_\ell\) times its least positive inverse modulo \(\ell^{b_{\rm sim}}\). This keeps the required congruence and adds at most \(\log d_\ell+b_{\rm sim}\log\ell\) at infinity. It can be used before a common row-height bound, provided the full denominator is itself controlled and every altered block has a common scalar. Arbitrary rowwise rescaling inside an interpolation with varying packets would require a further check.

The unresolved step is constructing simultaneous transports of small joint height at the higher steps. For example, scaling a grid in \(E_{23}\) by \(\alpha^{-1}\) and then moving in \(E_{12}\) by \(\alpha\) makes the commutator of these two particular displacements rational. Yet after the first scaling the masks \((i,j/\alpha,z+ij/\alpha)\) in coordinates \(12,23,13\) have no grid in \(i\) with constant last coordinate when \(j\ne0\), \(z\in\Z\) and \(\alpha\notin\Q\). Increasing the integer range does not give those equalities. See [the separate line and correction analysis](../../price/notes/dilation.md). Moving the entire construction to a bounded certificate prime would permit small CRT representatives. The price comparison then needs control of a stack which can itself depend on the chosen prime. Neither the finite count nor matching a fixed reference after reduction proves such a comparison.
