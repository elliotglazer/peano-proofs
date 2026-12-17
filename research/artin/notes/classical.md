# Classical reduction and the pole detector

Mathematical working note, 2026-12-17 UTC, in advance of the first manuscript draft. These are proposed arguments to be checked. A downstream proof still has to establish nonnegativity on the line.

## C1. Why use integral induction

For a signed decomposition in cyclic inductions with a denominator cleared, one gets a meromorphic power of an Artin Euler product. Even an entire power would leave a local divisibility question at coincident zeros. Use monomial inductions with integer coefficients for continuation. Cyclic subgroups alone still recover the class residues.

Let \(G\) have order \(d\). Irreducible decomposition over the algebraic numbers suffices. Average projectors over the group. On the regular representation split at an invariant subspace found from a nonscalar commuting operator and an eigenspace. For a simple module the commuting algebra has dimension one. Matrix ranks persist under extension to the complex numbers and an averaged invariant complement would yield a nonscalar projector. Every complex irreducible then occurs via the regular character since the inner product with it equals the dimension of its module. Inner products are dimensions of intertwining spaces by the trace of the averaging projector. In particular decomposition is a finite arithmetic table for each group.

For each prime \(p\le d\), call \(H=C\times P\) elementary here if \(C\) is cyclic of order prime to \(p\) and \(P\) a \(p\)-group. All simple modules of \(H\) are monomial. Indeed the \(C\) part is scalar. Quotient a simple \(P\)-module by its kernel to work with faithful action. In the nonabelian case take a central element modulo the center outside the center, giving an abelian normal subgroup (adjoin the center) acting nonscalarly. Its different weight spaces are permuted transitively, so the module is induced from a simple module on one such space for its proper stabilizer. Induct in the group order. Quotient induction inflates from the inverse image subgroup.

Take a representative \(y\) of a \(p\)-regular class, \(C=\langle y\rangle\), \(P\) a Sylow subgroup in \(Z_G(y)\). Existence follows by acting on subsets of cardinality the full \(p\)-part of the order of the centralizer. The number of subsets is prime to \(p\) by the binomial identity modulo \(p\), and a stabilizer acts freely by translation on its subset. Form \(f_y=\operatorname{Ind}_{C\times P}^G\delta_y\), where \(\delta_y\) tests the \(C\)-component. Fourier inversion on \(C\) uses coefficients in \(A=\mathbf Z[\zeta_d]\) with denominators \(|C|\). At \(x\) with prime-to-\(p\) part conjugate to \(y\), assume \(x=yx_p\) after conjugation. Then \(f_y(x)\) counts fixed cosets of \(x_p\) on \(Z_G(y)/H\), a positive number prime to \(p\) and at most \(d\). Else \(f_y(x)=0\). Thus
\[
1-\prod_{1\le j\le d,\,p\nmid j}(1-f_y/j)
\]
is the indicator of the prescribed prime-to-\(p\) class. These indicators sum to one. Each has vanishing constant term as a polynomial in \(f_y\). Multiplying a monomial induction by a character uses restriction to the elementary subgroup and its decomposition into monomial representations, followed by induction in stages. Hence any \(\psi\) is a combination of monomial inductions with coefficients in \(A\), up to a common denominator \(D_p\) prime to \(p\) with all prime factors \(\le d\). Take inner products with each simple character **before** projecting the coefficients \(A\to\mathbf Z\) along the power basis of \(\zeta_d\) onto \(1\). The multiplicity matrix has integer entries. Eliminate the denominators by Bézout since they have no common prime divisor. The order-one group is immediate. This argument avoids a denominator-clearing gap for individual orders.

## C2. Finite and infinite places

At a finite prime \(v\) of the base choose \(Q\) above \(v\) and arithmetic Frobenius \(\sigma\in D_Q\). On an induced representation each \(D_Q\)-orbit in \(G/H\) corresponds to a prime \(w\) of the fixed field, with stabilizer \(D_Q\cap xHx^{-1}\) at \(xH\). The \(I_Q\)-orbits within it cycle with length \(f(w/v)\). On one such orbit an invariant vector is specified by its entry at \(xH\), which lies in \(V^{H\cap x^{-1}I_Qx}\). The return sends that entry by \(x^{-1}i\sigma^f x\in H\), with \(i\in I_Q\) chosen to close at \(xH\). This is a Frobenius lift upstairs over \(w\). A block cycle gives the factor \(\det(1-z^f A)\). Inflation preserves local factors since decomposition groups and inertia map onto those in a normal quotient by transitivity of primes and multiplication of ramification indices. This includes wild ramification.

For a linear character quotient to its cyclic faithful extension \(N/F\). The omitted Euler factors are exactly those at ramified primes. The cyclic reciprocity result in Peano ERH §6 allows a modulus avoiding any given finite list of unramified primes. Take a second modulus avoiding the unramified support of a first. Equality of the pullbacks of the characters to the lcm follows on the outside primes. Descend to the gcd, keeping all real signs. Ideals away from the union represent all gcd classes by weak approximation. If \(x\) is positive, a unit on the union and one modulo the gcd, choose \(a\equiv1\) at the first modulus and \(a\equiv x\) at the second, positive at the real places. Then \(x/a\) is one at the second. This kills the kernel. Surjectivity to each old ray group verifies the resulting character also at primes in just one old support. This gives an exact equality between the Artin factor and a ray factor. For the trivial character use \(\zeta_F\).

At a real place \(v\) the ray parity of each character of the cyclic group is a homomorphism in that character by inflating to a common modulus. If \(v\) splits then all parities vanish. To see this take a generator upstairs near one at the primes over this modulus, negative at one specified real embedding over \(v\) and positive at every other real embedding. Its norm has the prescribed sign at \(v\) alone. Its principal ideal has trivial character by norm functoriality at unramified primes and its finite residue is one.

By the ray Mellin calculation, at \(-n\) with \(n\ge0\) a nontrivial linear factor has order at least
\[
r_2(F)+\#\{v\text{ real of }F:\epsilon_v\equiv n\bmod 2\}.
\]
For the trivial character the Dedekind functional equation gives equality with subtraction of one at zero. The product of all the linear factors equals \(\zeta_N\). At \(n=2\), the displayed sum over all characters is at least \(r_1(N)+r_2(N)\), the exact order of this product. At a nonsplit real place the contribution is at least half the cyclic group size because parity is a homomorphism. Equality forces parity to be nontrivial there. It must be evaluation at the unique involution, i.e. complex conjugation. Hence at all nonpositive integers the bounds sum to the exact order and hold as equalities individually. Elsewhere on \(\Re s\le0\) no linear factor has zeros by the same product and the functional equation on the top field, including nonvanishing on \(\Re s=1\). The induced archimedean counts over \(\mathbf Q\) equal the eigenspace dimensions of complex conjugation with eigenvalue \((-1)^n\), counting fixed cosets with the desired sign and one each for the transpositions. This makes subtraction of signed inductions safe. The lone correction at zero is minus the multiplicity of the trivial character.

## C3. A common disk and the same height

Use \(D_C\) with the class-size divisor as in Peano ERH §7, and \(r_C=\operatorname{res}_\rho D_C\). Comparing logarithmic derivatives with finitely many exceptional primes removed gives
\[
n_\psi(\rho)=-\sum_C |C|\psi(C)r_C.
\]
For \(U=\langle g\rangle\) one has
\[
-d r_{[g]}=\sum_{\xi\in\widehat U}\overline{\xi(g)}\,\operatorname{ord}_\rho L_{U,\xi},
\]
so \(r_{[g^{-1}]}=\overline{r_{[g]}}\) at that same point. This uses the reality of the orders, without a conjugation of \(\rho\). In particular the central residue form is Hermitian. All strip zeros of individual factors in this construction are zeros of the top zeta by the abelian regular product and transfer in §7. Off the line they are excluded by ERH in its enlarged-model interpretation. The remaining problem is positivity of the full residue form. Positivity only on the cyclic restrictions would repeat information already used here.

For a counterexample detector write \(\psi=\sum_i a_i\operatorname{Ind}\xi_i\) with integer \(a_i\). Take the entire factors \(F_i=(s-1)^{e_i}L_{\xi_i}\), \(e_i\) indicating triviality. Test the signed sum of zero counts **on a common rational disk**, by polynomial dominance with a certified remainder separately for each factor. A negative sum forces a pole. Conversely near any pole the orders of the factors give a common radius with strict leading-term dominance. Nearby rational centers preserve all margins. No equality test of independently computed zeros is needed. For a numerical group check use integer degree, trivial multiplicity and norm squared one computed by monomial double-coset counts.

## C4. Explicit bound with qualitative ray growth

Every \(F_i\) has \(\log^+|F_i(s)|=O((1+|s|)\log(2+|s|))\) by the ray argument in §4, with a possibly complicated constant. We want an explicit bound from \(d\), \(D_M\), \(T\) only, for \(M/\mathbf Q\) Galois, \(d=[M:\mathbf Q]\), \(c=2+iT\), \(|w|\le 9/4\). Put \(A=D_M+3d+(d+1)(7+|T|)\). The zeros in the open strip, translated by \(c\), have \(\sum|\alpha|^{-2}\) bounded by counting those of \((s-1)\zeta_M(s)\) in height bands around \(T+j\). Use the disk bound of §4 at \(c+ij\) and the center lower bound \(2^{-d}\). The band of half-width \(1/2\) is in radius \(17/8\). A radius between \(35/16\) and \(9/4\) has ratio at least \(35/34\), giving count at most \(35(A+2(d+1)\sqrt{|j|})\). With \(|\alpha|^{-2}\le4/j^2\) for \(j\ne0\), and at most \(d\) zeros at each nonpositive integer, the total is \(\le 2d+35(17A+48(d+1))\le1024 A\).

On a large radius \(R\) avoiding the zeros write
\[
F_i(c+w)/F_i(c)=\exp b_R(w)\prod_{|\alpha|<R}
 (1-w/\alpha)/(1-\bar\alpha w/R^2),\qquad b_R(0)=0 .
\]
On the boundary the modulus of each factor is \(R/|\alpha|\). Thus \(\Re b_R\le M_R=O(R\log R)\), and integration against the nonnegative function \(M_R-\Re b_R\) shows \(|[w^k]b_R|\le2M_R/R^k\) for \(k\ge1\). The terms of degree at least two vanish uniformly on bounded disks as \(R\to\infty\). Extract the linear term via \(F_i'/F_i(c)\). Use \(\log|(1-z)e^z|\le |z|^2/2\) and \(|-\log(1-u)-u|\le2|u|^2\) for \(|u|\le1/2\). This yields the bound by \(\log|F_i(c)|+|w||F_i'/F_i(c)|+3|w|^2\sum|\alpha|^{-2}\), hence an explicit rational majorant \(2^{2^{16}\lceil A\rceil}\). Differentiation also gives the vertical partial fraction expansion. One can quantify the discarded denominator derivative by \(\ll |w|N(R)/R^2\), which tends to zero by Jensen at \(2R\).

Approximate the Taylor coefficients at \(c\) by the Euler series with \(n\le L^4\), grouping coefficients as counts by exponents \(h\bmod d\) of \(\zeta_d\) in the local geometric series. The tail in degree \(j\) is at most \(4^j3^d/L\). The log, phase and complex exponential errors have rational majorants by the odd-power expansion of log, alternating arctan at one, and the exponential integral remainder on the imaginary axis. The tail after degree \(J\) at radius two is at most \(9B(8/9)^{J+1}\) with the preceding majorant \(B\). Translate by \(-3/2\) to \(1/2+iT\) and use a common radius below \(1/8\). The doubled disk remains in radius two, so the weighted coefficient errors on the single disk sum to at most \(2\sqrt2\) times the uniform error there. This gives a purely rational strict-dominance test and permits the precision choices \(J,L,U,W,V\) in that order.

## Open checks at this stage

Verify the ray hypotheses with the exact moduli of the archived proof. Check the geometric mean, vertical derivative expansion and integer checker conventions for countably coded analytic data. Compare the two external research sources, particularly their uses of Brauer induction, ramification, powers, and full irreducible targets. Verify the line argument separately.

## C5. Changes after the cross-repository comparison

The normalizer construction in project 14 of Alpoge's repository gives a shorter integral induction proof. For each \(x\) and \(p\le d\) let \(C\) be the cyclic prime-to-\(p\) part of \(\langle x\rangle\). In \(N_G(C)\) take \(H\) above a Sylow \(p\)-subgroup of \(N_G(C)/C\). Every prime-to-\(p\) element of \(H\) belongs to \(C\), so any coset of \(G/H\) fixed by \(x\) is in \(N_G(C)/H\). There \(x\) acts with \(p\)-power order. Hence the fixed count is congruent to the index of \(H\) in the normalizer, prime to \(p\). For fixed \(x\), these counts over primes \(p\le d\) are integers in \([1,d]\) of gcd one, so an integer combination \(f_x\) of permutation characters takes value one at \(x\). Now \(1-\prod_x(1-f_x)\) is one on the entire group and expands into nonempty permutation products. Each orbit stabilizer is a subgroup of a conjugate of the first factor's stabilizer. The group condition of a cyclic normal subgroup of order prime to \(p\) with \(p\)-power quotient passes to subgroups and quotients. Such groups are monomial by the weight argument of C1. For faithful nonabelian simple action either \(C\) acts nonscalarly, or the quotient by the center is a nontrivial \(p\)-group. This replaces C1's cyclotomic projection and character-valued interpolation in the manuscript.

For the full positivity implication in project 14, put \(\theta(g)=-r_{[g]}(\rho)\). The desired quadratic form is
\[
\Re\sum_{g,h\in G}\theta(g)\phi(gh)\overline{\phi(h)}.
\]
Unitarize the representation by the finite averaged Hermitian form. Summing over its matrix coefficients as test functions gives \(d\Re\sum_g\theta(g)\psi(g)=d n_\psi(\rho)\) with the correct orientation.

## C6. Prime sums

Use \(A_*(T)=\log D_M+3d+(d+1)\log(7+|T|)\) instead of \(A\) in C4 inside the proof. The band shift is bounded by \((d+1)\log(1+|j|)\le2(d+1)\sqrt{|j|}\). Thus the whole explicit log bound uses \(A_*\). On ERH the disk around \(2+iT\) of radius \(11/8\) has no zeros of any \(F_i\). The same Fourier coefficient argument for \(\log(F_i(s)/F_i(2+iT))\) yields logarithmic derivative \(O_M(\log(2+|T|))\) for radius \(5/4\). Work with \(D_C\) retaining unramified primes outside a fixed finite exceptional set. Replacing primitive cyclic factors by deleted versions contributes bounded logarithmic derivatives for \(\Re s\ge3/4\). Thus \(D_C(s)-1/(d(s-1))\) has that growth throughout \(3/4\le\Re s\le2\).

By absolute inversion on \(\Re s=2\), integrate \(D_C(s)y^{s+1}/(s(s+1))\). Closing the elementary kernel left or right verifies inversion also at \(y=p^\nu\). Shift to \(3/4\) to obtain
\[
\sum_{p^\nu\le y}F_C(\sigma_p^\nu)\log p\,(y-p^\nu)
=\frac{y^2}{2d}+O_M(y^{7/4}).
\]
Nonnegative coefficients give the ordinary weighted sum by two-sided differences of step \(y^{7/8}\) with error \(O_M(y^{7/8})\). Prime powers of exponent at least two cost \(O(\sqrt y\log^2 y)\). Partial summation on \([x,y]\) gives the reciprocal weighted sum with error \(O_M(x^{-1/8})\) uniformly in \(y\ge x\).

The polynomial bounds also give a match to the project 14 explicit-formula matrix at the level of the hypotheses. Use columns \((U,\xi)\) over cyclic subgroups of \(G\), functions \((s-1)^{\mathbf1_{\xi=1}}L^S_{U,\xi}\), and coefficient \(d^{-1}\mathbf1_{U=\langle g\rangle}\overline{\xi(g)}\), with the coefficient interpreted as zero off its support. Taking only \(S\) dividing the discriminant matches the prime weights there. The proof route considered here needs the two estimates above directly and does not assume the project's power-series input.

## C7. Constant and scope checks before writing the quantitative lemma

The provisional \(A_*\) of C6 gives the right growth for the logarithm. Merely substituting it for \(A\) in the numerical chain of C4 would leave a failed last comparison at \(d=1,D_M=1,T=0\), since \(2d+35(17A_*+48(d+1))>1024 A_*\). Use \(A_0=\log D_M+4d+(d+1)\log(8+|T|)\ge4(d+1)\), which makes that last comparison valid, and \(A_{\rm rat}=D_M+4d+(d+1)(8+|T|)\) for the verifier. The original C4 bound using the larger nonlogarithmic \(A\) was already sufficient for the disk certificate.

The prime-interval proof has moved to the height paper. To avoid an Artin dependency it uses only the Peano ERH cyclic series, qualitative ray growth and a second Riesz kernel. This yields exponents \(11/12\) and \(-1/12\), adequate for the height application. No prime-interval estimate or explicit-formula matrix beyond the local class residues is needed in the classical Artin reduction.
