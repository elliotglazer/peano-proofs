# Research notes on the full three-image test

## Which obstruction is present

The input required by the growth theorem is the absence of the original signed AH record on the equation selected by MI 46.7. It is a statement about a particular lift of the mod-three representation, its twist, and the common-disk orders of the two monomial factors of that representation. It is strictly more specific than the abstract complex Artin assertion. The only part of the proof requiring the lift in the full-image case uses these signs. MI 19.2 also supplies a converse for the exact weight-one series. A weight-two congruence does not supply this converse.

The three formulas worth checking together are

\[
 \Psi=I_{T,\alpha}-I_{B,\psi},\qquad
 D=-\frac{d}{ds}\log(F_6/F_4),\qquad
 \sum_g(\Psi/2)(cg)\overline{(\Psi/2)(g)}
                 =\frac{d}{8}\Psi(c).
\]

The first uses inverse-image subgroups and the same scalar twist on both terms. The middle sign means an excess denominator order has a **positive** coefficient. For a negative signed record the integral of the completed \(D\) divided by \(2\pi i\) is \(k_4-k_6>0\). The third formula fixes the sign and factor in the real-part upper bound. Using the raw character in the third formula changes the factor by four. No normalization alters the sign. The choice of the torus orbit matters. There are two orbits among odd exponents modulo eight, and the other orbit conjugates the trace at a primitive element. The test uses the one belonging to the lift, with the specified reduction of the square root.

A pole cannot be excluded merely by placing both divisors on the same line. A pair with local models \(w\) and \(w^2\) already defeats that inference. Conversely one must keep repeated entries in the orbit calculation even when their phase and norm agree. Two copies of \((1-\lambda X)^{-1}\) give coefficient \(2\lambda\) at \(X\). Removing a copy changes the very polynomial in the record. Deletions at a finite prime set are valid in the sign comparison after verifying the original full coefficients, since the corresponding factors are units in the strip.

## From a box estimate to a comparison on one disk

AH1 14.3–14.5 and 26.1–26.3 first prove the Laplace sign for each spectral point. The original continuation passes through residues indexed by conjugacy classes. The two-factor case admits a direct calculation on the whole diameter. Use the Euler log derivatives of the actual linear pair. This suffices because the correlation is a positive multiple of this single character. No passage through all class-function residues is needed.

Keep the proof of nonnegativity of Taylor coefficients at one in AH1. Do not multiply immediately by a power of \(x\) and take the limit. Before that step the proof says

\[
 L_t(x)\le B_*(1+x),\quad
 \operatorname{Re}\{K(x+it)D(x+it)\}\le C_0
\]

for a whole interval of heights, with \(C_0\) independent of small \(x\). The interval length and center can be fixed by the record. The term at the constant character is regular at zero of the shifted variable, and completion corrections are uniformly bounded on the compact rectangle. In splitting the real part both shifted analytic expressions must be retained at complex \(z\). Pointwise conjugation on a Cauchy circle would destroy the coefficient calculation.

An initial idea was to integrate the bound over the diameter and read the winding difference from the integral. That alone leaves \(C_0 |I|\), and the record radius is already fixed. A narrow real kernel suppressing this error would usually change the residues at unknown zeros. Instead use the product \(P_0=F_6F_4\) and the holomorphic weight

\[
 W_N=(1-P_0P_0^\rho/(2U_0^2))^N,\qquad
 A^\rho(w)=\overline{A(-\bar w)} .
\]

It equals one modulo \(P_0\), so the winding is unchanged algebraically. On the axis it lies between \(2^{-N}\) and one. The compact polynomial tests give \(U_0\) and an endpoint lower bound. Interpolation at separated nodes makes the integral arbitrarily small with an explicit choice of \(N\). This avoids both a measure-theoretic exceptional set and any simultaneous decision about equality of analytic zeros.

The next difficulty is that \(W_N/K\) is real on the diameter but complex on the shifted segment. A bound for the imaginary part of \(KD\) near all the poles would require quantitative separation data. Write \(f=W_N/K\) and \(H=KD\). On \(w=x+it\),

\[
 \operatorname{Re}\int H f
 =\int \operatorname{Re}H\operatorname{Re} f
   +\frac12\operatorname{Re}\int H(w)(f(w)-f(w-2x)).
\]

The integrands here are in \(dt\). The second integral is a contour integral after multiplying by \(i\). Move it to the other three sides of a fixed right rectangle. The difference is \(O_N(x)\) there by the derivative bound for \(f\). On the first integral the sign uses positivity of \(\operatorname{Re} f\) for sufficiently small \(x\). Choose \(N\) before \(x\). Reversing those choices would give no uniform lower bound on the real part of \(f\).

## Removing the zero-location assumption in this step

The first comparison proof uses DZ1 at the rational zeta function and the two faithful quotient fields. These fields can be nonnormal. The original input is available for every number field. Trying to propagate the Laplace inequality in the disk of radius one about one without this input fails. A complex pole could shrink the radius of convergence. There is a replacement using good horizontal lines and positive coefficients.

* Euler nonvanishing at one fixed point and a bound on an enlarged disk give a fixed upper bound on the number of mutually separated small nodes, with the threshold depending on the separation. Among sufficiently many parallel segments one has a positive lower bound. This works even when the center height is a large nonstandard rational.
* At a good ordinate the expression for \(U\) has a zero-free denominator tube around the real interval after the explicit pole cancellation. Translate the Taylor coefficients in finitely many short equal steps. All entries stay nonnegative by the positive binomial formula. The invariant quantifies coefficient index and precision together as one universal assertion relative to a single coefficient table. The number of steps can depend on the segment. The ultimate upper bound cannot, and does not.
* Pass by density to every regular point in the right half-band. This gives only a real-part bound, also when interior zeros might remain. To justify moving a contour without building the divisor of the quotient, integrate the bounded analytic functions
  \[
       b(w)j(\exp((H(w)-C_0)/j)-1).
  \]
  On regular points these have absolute value at most \(2j\sup |b|\). Interpolation gives a perturbed mesh of good grid lines. The same interpolation argument on four parity classes bounds the number of cells to be omitted independently of the mesh. Their total perimeter tends to zero. The bounded functions therefore have zero boundary integrals. A uniform limit on that fixed boundary, first choosing \(j\) for its desired error, gives the exact integral for \(bH\). This avoids a separate analytic choice of a removable extension at each potentially common zero.
* Good vertical lines now suffice for both the circular cap and the rectangle. The two individual linear reflection identities are used to reflect the chord replacement. No functional equation for a previously holomorphic virtual character was assumed. In the pointwise version on the axis one can stop even before using those reflection laws.

The scope is narrow. DZ1 zero exclusions used to prove quantitative prime estimates for the upstream comparison have not been removed. The exact radius bound in AH1 14.11 can use its own finite lists to bound one factor. This construction avoids matching the two lists in the signed comparison. The converse that a pole gives a centered record uses the location of that pole. It can be proved by the faithful quotient field of the denominator and the rational approximation in MI 19.3. The phase comparison itself can also rule out poles directly if supplied on all bands, as shown in `b08:residualpole`.

## Reducing the tests at each size

For these twists the representation has nonreal trace. At an auxiliary prime this follows by disjointness, and alternatively by an involution above determinant minus one. The contraction with no complex conjugate vanishes, so one real phase already gives the four-phase average. This would fail for a general self-dual irreducible, for example the two-element sign character where the unpaired contraction at the identity equals two. The four-phase argument stays available in general.

The original mesh \(D=2^{8m}\) and matrix remain unchanged. Let \(M_0\) be the next power of two at least \(m^2H_{m-1}\). Select only the fine midpoints of indices \(vD/M_0\). Using the nominal coarse midpoints instead would miss the fine grid when \(D/M_0\) is even. A coarse cell contributes at most its diameter to the Lipschitz comparison regardless of where its point lies. Each window meets at most \(M_0\) nodes. The total length relevant to the quadrature error is \(1/8\), independent of \(T\).

The natural error bound for the prime sum uses \(\sum_{n\le e^Y}(\log n)n^{-1/2}\le 2Y e^{Y/2}\). Dropping \(n^{-1/2}\) would cost an additional factor \(e^{Y/2}\), unnecessarily enlarging the mesh. With the sharper sum the error is at most \(54dY^2 e^{Y/2}\|\bar F-f\|_\infty\), which is absorbed at the chosen \(M_0\). The new number of masks at one size is at most

\[
 (3+2mM_0r)(M_0+1)q_0^2 M_0^4,\qquad
 q_0=\min\{2^e:2^e>m+1\}.
\]

Four-wise bits are generated by linear functionals on the columns \((x,x^3)\). Two independent affine evaluations in the other field give sufficient independence for the starts and thinning variables. The same choices may be shared over the whole group. Separation greater than three cell lengths applies to every prime power on the list. In the main term the band of possible covariance has area bounded by six cell lengths times the support length.

This reduces the list of masks. It does not shrink the prespecified matrix, positions or carries in `b21int:matrix`. The dependence of the mask frequencies on the record is harmless for the upstream inequality, which applies to every such mask. It is also distinct from choosing a frequency after selecting an actual zero.

## Arithmetic and limits of the audit

There are two independent finite conclusions. Lack of a certified violation of AH1 (14.1) on the restricted masks implies the sign estimate. Lack of a failing graph trace implies it by graph totality and the conditional comparison. One must prove both implications directly. Failure at some unrestricted box does not select an offending mask in a smaller family.

In each case the finite check is a positive existential witness after a proposed successful record. Conserve the universal-input, existential-output implication in DZ1 Section 2. Use the sign theorem afterward. This order avoids a conserved existential selection of an entire family of analytic data. The optional shorter list of auxiliary primes in `b21g:primes` must be selected at the correct canonical equation. Its implication can change the record and disk. Applying the present comparison to the original family avoids that extra implication completely.

I found no mismatch in the stated full-image character tests, the disk convention, or their application to the analytic residual input. The sign theorem, the construction of the linear ray functions and the lifting side of MI remain genuine dependencies. The proof here isolates their use and supplies an alternative signed comparison.

## The next quotient bound in MI

A separate issue arises after pole exclusion. The damped contour uses a quadratic logarithmic bound on the entire quotient. An auxiliary choice of numerator zeros is unnecessary. At one outer radius selected by a strict search, take the list of distinct denominator zeros with their multiplicities from DZ1 Section 4. Build the finite Blaschke product on this disk. Division of both functions by its numerator polynomial can be done by Cauchy integrals and one confluent interpolation matrix. The needed assertions on the numerator are just the vanishing of the prescribed Taylor coefficients at the given nodes. No new orders have to be chosen jointly.

After division, the two functions have unchanged boundary moduli. The new denominator is a unit, and its value at the center is at least as large as the old absolute value. The positive harmonic function \(M-\log|B/D|\) costs at most three times its center value on the half disk. This gives \(\log^+|A/B|\le6M\). For a common name at arbitrary radii use the first certified outer circle and the Cauchy integral of the original quotient there. The denominator zero list is needed only in the finite proof of correctness at a requested radius. This distinction removes any inference from separate existence of finite lists to an infinite table of such choices.
