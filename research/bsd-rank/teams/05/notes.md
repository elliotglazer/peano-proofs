# Arithmetic modularity for the growth estimate

The normalized curve is \(E:y^2=x^3+Ax+B\), with \(D=6|\Delta|\). The relevant quantifier is over **all primes**, even after fixing a standard curve. A list of conjectural coefficients to a large cutoff supplies no uniform assertion. The principal result in `teams/05/proof.tex` is a finite certificate that works across this quantifier in \(I\Sigma_1\). A separate argument treats the exceptional invariants without modularity as an external input.

## Why the existing transfers stop short

The Peano-Proofs Fermat paper uses a global arithmetic bound that reduces the hard remainder to one fixed standard box. The external theorem validates the production of a single closed proof. The bound depends on no universally quantified curve. In contrast, bounding the degree of a map attached to \(E\) by a primitive recursive function of \(E\) leaves a universal assertion about \(E\). The same distinction applies to any proposed deduction from a formalization in another foundation. A finite Galois Artin product is also inadequate here. At a good prime a two-dimensional finite-image determinant is a root of unity, whereas the coefficient of \(X^2\) in the elliptic local polynomial equals \(p\). Passing to the first \(k\) coefficients of a finite division representation modulo a prime gives only congruences. Analytic continuation or a complex norm bound does not transfer by reducing a series modulo a variable prime.

## From a parametrization to every Euler factor

The decisive simplification was to take a formal group identity first and reduce its two *integral sides* only after eliminating the logarithm. With \(T(q)=-X(q)/Y(q)\), the test gives
\[
 \mathcal L(T(q))=c\sum_{n\ge1} a_n q^n/n,\qquad T(q)=cq+\cdots.
\]
For \(p\nmid N\), the linear Hecke identity then says exactly
\[
 [a_p]P(r^p)=P(r^{p^2})+\sum_{i=0}^{p-1}P(\xi_p^i r).
\]
On the right, only exponents divisible by \(p\) survive the root sum. The logarithm can have unbounded \(p\)-denominators, so reducing it would be invalid. Invert it over the rationals first. Only the chosen coordinates and the group law now need integrality. The exceptional list includes every prime dividing the common denominator bound for the coordinate forms and every prime at which \(c\) fails to be a unit. These primes are checked directly. The prime coefficient \(a_p\) is an integer because the Hecke recurrence raises a reduced denominator \(b>1\) to \(b^r\) at \(p^r\), contradicting the fixed denominator of a rational column combination.

Reduction by \(p=0,\xi_p=1\) and a change of formal parameter give \([a_p]\pi=\pi^2+[p]\). Merely comparing the first term of this identity would lose multiples of \(p\). At the generic point use the degree of the abscissa, computed as the maximum of the degrees of two reduced polynomials. The unordered pair of abscissae of a sum and difference has coefficients of bidegree \((2,2)\) without common projective zeros. This is the exact analogue of the homogeneous duplication calculation in the independence test. It gives the degree parallelogram law by polynomial gcd. Put \(\tau=p+1-d(\pi-I)\). The abscissa of \(\pi-I\) has poles above the rational abscissae, with orders \(2,1,0\) at square, zero and nonsquare cubic values, and a simple pole at infinity. Hence \(\tau\) is the point-count trace. A first degree comparison gives \(a_p(a_p-\tau)=0\), which fails to identify \(\tau\) when \(a_p=0\). Translating the relation by \(\pi\) gives \((a_p+2)(a_p-\tau)=0\) and removes this exception. This avoids all questions about slopes of \(p\)-adic recurrences.

## Differential, column and coefficient choices

A rational function in \(j(z),j(Nz)\) is a tempting description of a form. Evaluating the cleared identity at a chosen imaginary argument can leave a zero denominator, and estimating the order of a transformed meromorphic expression by its apparent pole divisor can introduce unwanted dependence on \(p\). Instead the test uses holomorphic forms from products of three-point weight-one lattice sums. Denominators occur only in the *formal coordinate* expressions, where the leading terms give exact inverses. The derivative uses \((\mathcal D U)V-U\mathcal D V\), in which the extra automorphy terms cancel. Khuri-Makdisi's spanning theorem enters only the external proof that such columns suffice for every standard curve.

For the finite coefficient argument take the product over the integral cosets. If \(k\) is the weight and \(s\) the index, the full-level weight is \(K=ks\). Instead of using a valence formula one can start with any explicit global bound for \(y^{K/2}|H|\), extract coefficients at height \(1/2\), and compare at height at least \(3/4\). Above index \(K/4\) the multiplier is at most \(e^{-n/2}\). Starting above index three makes the sum less than \(1/2\). The bound halves indefinitely by \(\Pi_1\) induction. Determining that a product of a variable number of translates is nonzero requires a simultaneous list of nonvanishing indices, obtained by \(\Sigma_1\) collection. This order bound stays independent of the determinant of a Hecke matrix. Checking the small prime recurrences gives \(a_{np}=a_n a_p\) for every large prime \(p\) and all indices below the bound. The coefficient argument applied a second time proves the full \(T_p\) identity.

## Finding the level 11 example

I used the short model obtained by scaling \(y^2+y=x^3-x^2-10x-20\). The torsion labels at level 11 were chosen horizontal, so a generator is specified by a triple of integers \((1,i,-i-1)\). The two weight-two columns have leading raw pairs \((-133100,-319440)\) and \((-26620,0)\). Cancelling the constants and normalizing gives \((5 C_{12}-C_{11})/7260\). I compared this with \(q\prod(1-q^n)^2(1-q^{11n})^2\) as an independent heuristic for identifying the useful column. The proof only uses the finite column computations.

The pattern \(V=f^3\) is suggested by the poles of \(X,Y\) at infinity. With \(s=c\sum a_n q^n/n\), coefficient comparison in the cubic with differential gives
\[
 x(s)=s^{-2}-As^2/5-Bs^4/7+\cdots,\qquad
 y(s)=-s^{-3}-As/5-2Bs^3/7+\cdots.
\]
Only these local terms are needed for \(U,V,W\) through order six. The first six independent columns yielded rational coefficients with a prime factor 23663 in the denominator. This would force an expensive direct prime test. I enumerated the 210 degree-six monomials in the five horizontal triples and sampled 3000 six-column bases using seed 11. Sorting by the denominator part prime to \(2,3,5,11\) and then by the largest raw numerator found the six columns printed in the article. The function `find_basis()` in `teams/05/checks.py` records this discovery procedure separately from the deterministic check. The complete coefficient proof uses exactly the displayed columns, with no need to trust that the search was optimal. The successful example is a direct soundness certificate, distinct from evaluating the extremely large bounded test built from the general degree bound.

## Twist arithmetic

Coprimality of the character modulus and the level is needed for the translation matrix in the Fricke calculation. A decomposition \(d=s m h^2\) solves it uniformly. The finitely many signed squarefree factors \(s\) are supported on the base discriminant and 6, and \(m\equiv1\bmod4\) by the sign choice. At two the completed-square change must be converted back to a general Weierstrass model. For \(m\equiv5\bmod8\) the change adds \((a_1x+a_3)^2\) modulo two and exchanges zero and two ordinates precisely where the linear coefficient in the ordinate is nonzero. At a singularity with \(a_1=1\) it exchanges split and nonsplit tangent cones. This direct argument also explains the sign of \(\chi(2)\).

## Cubic and quartic twists

The remaining invariants permit another proof. Their coefficient rings are the Gaussian and Eisenstein integers. At a split prime the point-count trace is the sum of a unit times a Jacobi sum of norm \(p\) and its complex conjugate. The primary associate is fixed by a short congruence. Multiplicativity reduces the full coefficient problem to proving periodicity of a finite character on primary elements. I initially considered invoking cubic and quartic reciprocity, but the supplementary laws at the ramified prime would still require transport into arithmetic.

The alternative is to multiply Gauss sums belonging to the prime factors of just two primary inputs. On writing \(H_\alpha\) for the product with the inert correction, one has
\[
 H_\alpha^r=\nu(\alpha)\alpha^{r-2},\qquad
 \sigma_l H_\alpha=\chi_\alpha(l)^{-1}H_\alpha .
\]
For \(\alpha,\beta\) congruent modulo the prescribed period, the ratio of the products is an \(r\)-th root modulo the prescribed local power. At an unramified \(l\), reduction followed by ordinary Frobenius or Frobenius and conjugation proves invariance under \(\sigma_l\). At the ramified prime, splitting the cyclotomic quotient modulo \(\lambda\) and lifting its idempotents allows the root argument component by component. For fourth roots the values lie in two pairs modulo \(\lambda^2\), so a product of the four differences cannot have valuation seven unless one difference has valuation at least three. For third roots valuation four forces a difference of valuation at least two. Frobenius fixes every component and every chosen root. This is enough for the exact periodicity theorem, including the missing supplements.

For the incomplete series a repeated summation by parts gives uniform decay directly. The repeated periodic primitives have size at most \(2(2M)^m\). Expanding \((x+u)e^{-(x+u)^2}\) and using annihilation of every degree below \(m\) under the \(m\)-th difference avoids any unbounded sequence of integrations. With \(m=2(j+4)\), the factor \((4mM/T)^m\) pays exactly for \(2^{-g_j}\) on the grid in the growth test.

For full Fricke symmetry one must pass to the **primitive** modulus. The initial Gauss sum test at the Eisenstein example \(B=1\) failed because my diagnostic script had reduced only the ramified prime of the trial modulus 12. The exponent at the inert prime 2 also drops, leaving conductor ideal of norm 12 and level 36. I corrected the script. The proof already requires minimizing each local exponent. The exceptional case \(B=16B_o\), \(B_o\equiv1\bmod4\), gives good reduction at 2 and removes that prime entirely. In the full transformation calculation the averaging shift \(cu/(\delta\bar\phi)\) isolates the stationary residue before completing the square. The character \(\kappa\) of rational units cancels the finite norm Gauss sum and gives trivial nebentypus.

## Remaining obstacle

Each fixed standard rational invariant now has a proof uniform in all its integral equations, including unbounded twists. These proofs are a family indexed externally by the invariant. The only uniform theorem for all invariants in this note is conditional on a primitive recursive modularity test. A proof in arithmetic of the required supply of modular maps for unrestricted nonconstant \(j\), or of a weaker analytic replacement covering those curves, is still necessary. None of this addresses the two rank inequalities.

## Truncating the formal relation

The exact computations in `teams/05/formalcheck.py` initially failed my additional uniqueness diagnostic. At a supersingular example with \(a_p=0\), the truncation through order \(2p^2+7\) cannot distinguish \(a_p\) from \(a_p\pm p\). The extra term \([p]\big(T^p\big)\) begins in degree \(p^3\). Thus a proof using only that truncated relation and the trivial bound \(|a_p|\le p\) would have an actual exception. The main argument identifies the rational maps by the complete formal identity and uses the two integer degree comparisons. The diagnostic now verifies the predicted ambiguity instead of requiring false uniqueness.

For a proposed value \(a\), the endomorphism \(H=[a]\pi-\pi^2-[p]\) has degree at most \(2pa^2+8p^2\) by two applications of the parallelogram identity. If nonzero, its formal order at the origin is bounded by that degree, by the pole order of its reduced abscissa there. The cutoff in b05:finitefrob is therefore sufficient. Unlike \(2p^2+7\), the new cutoff grows cubically for \(a=\pm p\).

## A coarse geometric cap

The ordinary existence argument needs only a primitive recursive degree estimate. Two estimates in the [Murty–Pasten manuscript](https://people.math.harvard.edu/~hpasten/preprints/modabcJNT.pdf) deserve care. In Proposition 3.4 the displayed majorant on p. 5 has a single \(r\) where expanding the determinant trivially costs \(r!\), and bounding each divisor function by \(2\sqrt j\) costs \(2^r\). The log-discriminant product in the proof of Lemma 5.2 also appears to lose a factor 24. I avoid both delicate constants.

Let \(J_*=D^4\). Use the entire cusp space, including oldforms. The truncated rational lattice in the full weight-two space makes all conjugates of each prime coefficient eigenvalues of the same operator. The quadratic growth of the weight-one products forces each modulus to be at most \(p^2+1\) by iterating on a nonzero coefficient. This gives a cubic bound at every index. In the normalized oldform basis, the determinant through \(J_*\) is divisible as an algebraic integer by the congruence number. Taking any embedding in which the quotient has modulus at least one leaves \(J_*!\,J_*^{3J_*}\) as a safe cap for the optimal degree. Ribet's divisibility and the degree-163 isogeny to the given curve suffice. Finally direct area integration over the three root cells costs at most \(18\pi\), which bounds the input pullback scalar using the strip at infinity. This argument uses no height comparison.

## Later work on the restricted-induction argument

[Research notes on the global comparison and lifting](isigma-notes.md) explain the smaller prime cutoff, the sharp precision example, the initial residue test, and the separate choices of base and auxiliary precisions. The later work concerns the deleted series and growth. It does not construct the geometric maps considered earlier in this file.

