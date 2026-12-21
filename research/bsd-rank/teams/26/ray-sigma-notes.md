# Signed residual comparison, research notes

## Comparing the two formulations

I first tried to pass between the two lists of primes by inclusion. The bounds do different jobs. In sigma §19 one takes every nonprincipal character at primes outside \(D\) up to \(Y=X(P,PD)\), with \(P=(32\cdot72D^3)^4\). Representatives have small entries by choosing a primitive bottom row modulo the level and adjusting one entry by CRT. A Schreier generator then has entries bounded by \(64N^4\), so the cyclotomic Frobenius search is covered by this \(Y\). The old argument in ray §12 uses breadth-first representatives and the *first* prime avoiding finitely many extra divisors of chosen different generators, one per prospective generator with nonzero lower left entry. The corresponding prime may have no useful relation to the other search bound. If its generator has bottom row \((c,d)\), search over positive primes in the residue class of \(d\) modulo \(|c|\). The resulting \(k=(q-d)/c\) can be negative.

Only the statement about a single field and signed pair is needed in the application to the determinant. The joint assertion across prime lists follows independently by recovering the weight-one cusp series with either list. This makes the all-primes search unnecessary for the comparison of the two encodings. A single new counterexample chooses the exact twist whose regularity is to be deduced from that series.

## A character computation avoiding complex decomposition

Write \(A=\operatorname{Ind}_{T}^{G_0}\alpha\) and \(B'=\operatorname{Ind}_{B}^{G_0}\psi\). The triple check uses the inner product of \(A-B'\) with itself, giving a positive mixed multiplicity subtracted twice. The nonsplit torus acts transitively on the four lines, with stabilizer the scalar group. The mixed multiplicity is therefore one. For the torus acting on its six left cosets there are two singleton orbits and one of size four. A noncentral intersection determines the full centralizer and hence forces normalization. The singleton arising from cubing fails the phase equality, while the four-element orbit passes by oddness. For the Borel, the distinct-line orbit fails on the diagonal element reversing one line only. Thus the multiplicity matrix is
\[
  \begin{pmatrix}2&1\\1&1\end{pmatrix}.
\]
The dimension difference is two. To show each signed term stays nonprincipal after twisting, a lift of the scalar \(-I\) alone might have unknown cyclotomic character. Choose it as the commutator of lifts of two anticommuting matrices. This forces the cyclotomic component to be the identity. The same double-coset counts work for the preimages since both phases are multiplied by the same scalar \(\omega(h)=\omega(x^{-1}hx)\). No formula for the degree of the compositum is needed.

I tested the powers \(1,3,5,7\) on multiplication by \(1+i\) in \(\mathbb F_3[i]\), \(i^2=-1\), using exact basis \(1,\zeta_8,\zeta_8^2,\zeta_8^3\). The pairs \(1,3\) and \(5,7\) give the same character within each pair. Switching pairs twists it by determinant. A lift fixed with \(\sqrt{-2}\) reducing to one must use one of its *own* two eigencharacters. When changing the complex embedding, reflect and conjugate the cusp series, or simultaneously conjugate characters and heights at the level of analytic functions.

## The two disks

At fixed twist an AH witness selects one common rational circle centered at \(1/2+iT\), with separate integer orders and two dominance tests. A winding witness can start anywhere in the strip. A negative sum of the local order differences forces an individual negative difference by a finite union of zero lists. At a pole on the line choose the radius first centered at that pole. Shrink until the sum norm of higher terms on radius \(r\) is smaller than the maximum norm of the first term there, for each series separately. The numerator may have order zero. A common radius works because the extra factor after dividing by \(r^{k_i}\) is \(O(r)\). Then move the height to a rational value, preserving a common margin. A new witness typically has a different disk.

The local approximation is deliberately asymmetric. AH uses arithmetic Frobenius, a positive root-of-unity phase, and a negative \(T\log n\) phase. Reflecting the height and replacing every exponent \(h\) by \(d-h\) in a raw successful record need not give the conjugate truncated polynomial because the arctangent approximation to \(\pi\) is rational. A proof of equivalence by conjugation should reconstruct a certificate from the pole with fresh precisions. Conversely the direct use of the numerical theorem never changes any of these approximations.

The coefficient-tail budget for \(j\) beyond \(n>L^4\) is \(4^j3^d/L\). The sum with weights \(2^j\) and the shifted indices is at most \((3+|T|)3^d\sum_{j=0}^J8^j/L\). At the leading term the loss in maximum norm is bounded by the same sum norm controlling every other coefficient. Therefore the combined loss is at most \(4E_i\), not one such loss for each side of the dominance inequality. One further \(E_i\) is required by the test. This gives the common target \(E_i<\delta/5\).

The disk bound for each factor can use the regularized Dedekind function of its own faithful cyclic quotient field. This gives the required majorant by degree and discriminant monotonicity even if the field is nonnormal over the rationals. Its zeros in the strip count the zeros needed for Jensen. Locating a zero on the line requires the numerical Dedekind theorem. Merely checking the error allowance on the disk does not require that theorem.

## A twist sharing bad primes

Suppose a source cusp series has coefficients \(b_n\) and the target signed quotient is for the product of its twist sign and a new character. Take the primitive inducing character \(\eta\) of conductor \(a\). The Gauss sum of rational translates of the source has Mellin series \(\sum b_n\eta(n)n^{-s}\). On the Euler half-plane the ratio of this series to the primitive Artin series is the product over \(p\mid a\) of the local reciprocal polynomials on the actual inertia fixed spaces. If two local signs cancel at a prime, that prime can disappear entirely from \(a\). If some inertia survives, the representation can still regain an invariant vector there. In both cases each local factor is a unit on \(\Re s>0\), by the finite order of Frobenius. The signed tests live entirely in this region. Crossing the imaginary axis using this unit argument would be invalid. A statement about the whole plane uses the dual completed equation instead.

## Number quantifiers

A counterexample in sigma is a successful finite trace \(R(Z,b)\) containing the ordinary AH polynomial, root ordering, signed pair, local lists as computed, and rational parameters. Extract \(w(b)\) with that ordering. One obtains directly
\[
 \forall Z,b\;\forall C\ge1\;\exists u\;
 [\neg R(Z,b)\ \lor\ \operatorname{FailBox}(M_b,S_b,C,u)].
\]
At a putative successful \(b\), instantiate \(C\) only for its field. A common constant over all twists or a bound for the box witness in terms of \(Y\) would add an unnecessary obligation.

For the relative comparison with the line test, the conditional deduction from no numerical Dedekind violation can be conserved as
\[
 \forall X,v\;\exists b,e\;
 [\neg R_1(X,v)\ \lor\ R_0(X,b)\ \lor\ \operatorname{Bad}(e)].
\]
Here \(e\) need only be found in the off-line case. This avoids putting any set-based assumption into the conservation theorem. It also exposes why a critical-line theorem alone does not supply the signed inequality. The latter comes from the independent fixed-length box estimate.

## Direct order comparison and inertia check

The fastest proof on this family uses \(W=\omega\otimes(V\circ\pi)\) itself. In a unitary basis the four test functions \(g\mapsto W(g)_{ab}\) give
\[
 \sum_{a,b}W(cg)_{ab}\overline{W(g)_{ab}}=
 \operatorname{tr}(W(cg)W(g)^*)=\operatorname{tr}W(c).
\]
Summing over \(g\) contributes \(|G|\). Thus the critical sign is the sign of minus the residue of the negative logarithmic derivative, exactly the numerator order less the denominator order. The double negatives here are important. At an actual pole the negative logarithmic derivative has **positive** residue. At a root of the numerator alone it has negative residue. This direct test requires one box bound in the given compositum.

I separately checked the arithmetic Frobenius convention in the local coefficient rule. For each inertia subgroup \(U\) of the group of order 48 and each normalizing element \(s\), let \(Y\) be the left coset space of either inducing subgroup \(H\). Divide \(Y\) into inertia orbits, then cycle the orbits under \(s\). On the cycle through \(xH\) kill it if the character is nontrivial on \(H\cap x^{-1}Ux\). Otherwise let \(l\) be the length of the cycle and use the phase \(\xi(x^{-1}us^lx)\) with \(u\in U\) correcting the return. All correcting \(u\)'s give the same phase, since the quotient of two such corrections lies in the conjugate inertia stabilizer. For every \(1\le n\le |Y|\) compare
\[
 |U|\sum_{\text{surviving cycles }l\mid n} l\,\xi(x^{-1}us^lx)^{n/l}
       =\sum_{u\in U}(\operatorname{Ind}_H^G\xi)(us^n).
\]
The left side comes from the proposed local reciprocal polynomial. The right side is obtained from the trace of the inertia projector followed by Frobenius. These powers determine the characteristic polynomial by Newton recursion, padding by zero when the invariant subspace has dimension smaller than \(|Y|\). Every calculation used integer vectors in the eighth cyclotomic basis. The enumerated pairs include formal subgroup data with no claim of local field realization.

