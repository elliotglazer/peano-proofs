# Research notes on the mixed lift at 81

## Separating the three uses of the number 81

The bad local row is the normalized short equation \(y^2=x^3+Ax+b_0/3\) at 3, with \(A,b_0\) units. The modular level contains 81. The order on \(G=E[9]\) also happens to have rank 81. The additive order of the mixed lift has rank \(81^2\) over the cubic valuation ring at prime-field coefficients. The shorter construction below uses a third occurrence of 81, the coefficient modulus \(3^4\) on each of the two comparison towers. The printed proof uses \(3^{39}\) for this last modulus.

The point I checked first was whether a generic change of frame or a divided difference had been silently used as a map of two fixed orders. In the difference construction, pairs in the product modulo \(3^{t+2}\) agree modulo \(3^t\). The kernel for the desired quotient is the diagonal nine-multiple subgroup. Restricting a supplied order to the closed subgroup of pairs and then taking the quotient by this kernel constructs a new order. No map dividing a parameter in an existing order by \(3^t\) is required. At \(t=2\) each coordinate has 729 pairs, its quotient has 81 elements, and the full two-coordinate quotient has 6561 points. The \(t=1\) alternative fails as a product test. The product of \(1+3e_{12}\) and \(1+3e_{21}\) contributes a term \(3e_{11}\) after dividing the difference by three modulo nine.

For an isomorphism from the high curve order to a proposed alternative order the model on the target matters. Graph closure by itself gives only two arrows out of a third order. The endpoint calculation forces each generically invertible arrow to the curve order or its dual to be invertible. A nonunit projection gives six orders strictly above \(1/3\) and two at least \(1/2\), contradicting the bound three from the cotangent relation. Filtering a graph by the source and using the torsor bases now makes its first projection invertible. This is the reason the high isomorphism test works after F29. A conjectural extension criterion for arbitrary equivariant arrows would already fail on the example in MI 49.4.

## The estimate in the multiplication algebra

I first checked the printed matching argument using the derivative product and individual Lagrange denominators of order \(3a\), with \(w(3)=3\). The two losses in passing from evaluating a new polynomial to evaluating a new integral parameter seemed wasteful. It is enough to make the correction in the old parameter algebra.

For \(z\in\pi B\), tripling satisfies
\[
                P(z)=3z-8tz^3+O(z^5),\qquad w(t)=2.
\]
For \(z,z'\in\pi B\), the difference after subtracting \(3(z-z')\) lies in \(3\pi(z-z')B\). Thus \(P^{\circ a}/3^a\) on this ideal differs from the identity by a function gaining a digit on differences. The defect \(P_{t',a}(T)\) lies in \(3^a\pi B\) whenever \(D=w(t'-t)\ge3a+1\), and the equation is solved by adding the correction to \(T\) by the *new* formal law. Interpolating the actual unique close roots at the end only costs working digits. It costs no extra digits of closeness of the two curves.

There is a converse. If an arrow reduces to identity on \(C[3^j]\), its difference from the old parameter under the new law lies in \(\pi B\). Its \(3^j\)-multiple must cancel \(P_{t',j}(T)\), so the latter must lie in \(3^j\pi B\). For unequal coefficients divide the series difference by \(\pi^D\) before reducing in the power basis. All inner changes in the last composition die by the derivative. The first remaining term is
\[
 -8\,\overline{\frac{t'-t}{\pi^D}}\,
            \big(\bar P_{t,j-1}(T)\big)^3 .
\]
Its degree \(3\cdot9^{j-1}\) survives below \(9^j\). Consequently the exact order of the defect is \(D\). This proves \(D\ge3j+1\), strengthening \(j+1\) in ML 35.3. This fixed-degree obstruction appeared experimentally at degree three in the first power algebra. The check for \(j=2\) separately computes the actual pair of tripling series and finds the first defect at degree 27.

## The boundary case and the determinant

I initially regarded \(D=3a\) as unusable. Full identity on the special group really is impossible at that boundary. A map whose first correction has degree \(9^a/3\) still suffices. In the old power algebra \(T^{9^a}\in\pi^2 B\), because all terms of tripling below degree nine are divisible by \(\pi^2\). Put \(r=9^a/3\) and lift the negative divided defect modulo \(\pi\) to \(z_0\in T^r B\). Then \(z_0^3\in\pi^2 B\), so the cubic in \(P(z_0)\) has order at least four, and all remaining terms beyond the linear one have order at least four as well. The normalized multiple \(P^{\circ a}(z_0)/3^a\) has the desired residue. One addition by the new law leaves a defect in \(3^a\pi B\), where the previous correction applies. The displacement at every point has order at least \(2/3\). Nonzero torsion parameters have order at most \(1/2\) by dominance of the linear term for larger orders. This proves unique matching and the full equivariance needed in the proof.

This relaxation changes the Frobenius argument. At exponent nine, after conjugate comparisons, the map \(U\) need only be a scalar \(u\) congruent to one modulo three. Requiring \(u=1\bmod9\) here would incorrectly use special identity in degree nine or higher. Instead the assigned Frobenius differs by \(u^{-1}\) from the ordinary one. The determinant correction is the unramified square root equal to one modulo three, whose value there must be \(u\bmod9\). It restores all of \(E[9]\). At exponent 81 the boundary comparison is identity on the special subgroup of exponent 27. That suffices for the exclusion test.

## Three choices of isogeny

For the case \(\bar A=-1\), let \(s\) be one of the two translations by a nonzero residue in the abscissa and \(F\) the cubing Frobenius of \(C:y^2=x^3-x\). With \(s(X)=X-1\), the chord of \(sP,-P\) gives \(F=1+2s\). With \(s(X)=X+1\), it gives \(F=-1-2s\). In both conventions \(F^2=[-3]\). The printed high-degree endomorphism fixes all two-torsion. For smaller degree it is useful to let the endomorphism permute those three points and choose the simple lifted preimage of \((0,0)\) for the subtraction in the translated sums.

| Construction | \(h,H,d,j,M\) | \(\gamma\) | Special preimage of \((0,0)\) | Kernel size |
| --- | --- | --- | --- | --- |
| ML 35.4 | \(38,39,9,36,159\) | \([4]+[3^{36}] (1+2s)\) | \((0,0)\) | \(16+3^{73}\) |
| Full special comparison | \(4,5,3,2,6\) | \([4]+[9]s\), \(s(X)=X-1\) | \((1,0)\) | \(61\) |
| Preceding subgroup comparison | \(3,4,2,1,4\) | \(1+[3]s\), \(s(X)=X+1\) | \((1,0)\) | \(7\) |

Here \(d\) is the starting precision of \(b\) in powers of three and \(M\) is the ending precision in the Frobenius equation. The full special method permits \(h\ge4\) with \(d=3,j=2,M=h+2\) fixed accordingly. For degree 61, \(2\gamma=F^5-1\). For degree seven, \(2\gamma=F^3-1\). Thus the reduced kernels can be obtained by multiplying the corresponding rational points by four. At the final comparison write \(N=s-1\). For the degree-seven choice \(\gamma-[4]=[3]N\) has first degree 27. An isomorphism modulo 27 would force a scalar through degrees below 243. An even exponent of three is the only possible first degree of a nonzero scalar difference, ruling this out.

For all three choices the drift satisfies \(v_3(G(b)-b)=j+1\) exactly. A larger order would allow a comparison preserving the full special group at exponent \(3^{j+1}\). Its ratio with the isogeny would commute with inertia and therefore be scalar. The residual isogeny has an odd first exponent in its difference from the indicated scalar, visible at this precision. This is an independent check on the direction and scale of the drift.

## An actual nonrational coefficient

I used \(A=-1\), \(b_0=1\) in the small quotient test and the exact rings with \(\pi^3-3\pi^2+3=0\), working modulo \(3^{12}\). For \(y^2=X^3+tX^2-X\), the projective abscissa recursions used in the test are
\[
 X_{2a}=\frac{(X_a^2+1)^2}{4X_a(X_a^2+tX_a-1)},\qquad
 X_{2a+1}=\frac{(X_a X_{a+1}+1)^2}{X_1(X_a-X_{a+1})^2}.
\]
They follow by adding opposite chords and by doubling. Starting with the residue abscissa of a generator, iterate \(X_1\mapsto X_{m-1}\). On the chosen disk that function has derivative zero modulo \(\pi\), since \(3\mid m-1\), the ordinates are units and it has speed \(m-1\). It fixes the residue. The fixed lift satisfies \([m-1]P=-P\) since the signs are distinct mod \(\pi\). The resulting \((m-1)/2\) abscissas give the short coefficients by the two Laurent sums. I evaluated \(3c_2\) in integral coordinates to avoid dividing by three at the center.

For \(m=7\), \(G(1)=465094\bmod531441\). Let \(\theta^3-\theta+1=0\) and \(b_1=1-18\theta\). The second Artin--Schreier right side \((G(b_1)-\phi b_1)/27\) reduces to \(2+2\theta+\theta^2\). There is no root of \(x^3-x=2+2\theta+\theta^2\) in the 27 residues. Choose \(z\) with that equation over the unramified cubic ring. Setting \(w_0=z^3-z\) gives
\[
 w_0^3-8w_0^2+23w_0-17=0,\qquad
 \theta=\frac{2w_0-5}{w_0+1}.
\]
The denominator is a unit. The test constructs this degree-nine unramified extension, checks both defining equations, recomputes the seven-point quotient at \(b=1-18\theta+27z\), and obtains \(G(b)=\phi b\bmod81\) directly. The calculation used the actual lifted kernel at the final \(b\). The existence proof for general coefficients uses two simple cubic corrections and does not depend on this example.

## Transfer to the finite quadratic

Projecting each action separately before taking the simultaneous algebra could lose a tangent. Include the mixed lift and the curve point through the requested digits first. The local product entry algebra is local because all residue matrices coincide and the kernel lies in the product radical. Its column is a stable subgroup even on the frame variables. It receives the closure order. The mixed and curve maps agree after setting \(\epsilon=0\) and reducing the latter to nine.

In cotangent dimension five the projection of the distinguished coordinate \(Y\) is a unit multiple of \(\epsilon\). Subtracting multiples of \(Y\) from the other coordinates preserves a zero-entry tangent with nonzero unframed class. Testing that direction modulo nine produces the relation with nonzero \(TX\) coefficient. Evaluating at the actual mixed point rules out \(TY\) in every quadratic relation. The curve through three digits rules out \(T^2\). These arguments retain terms in the simultaneous ring, even when a target has ramified coefficients. The origin is available to the prescribed precision of the extra curve point, while the multiplicative norm is calculated using a chosen polynomial representative at whatever larger order is needed. Project the additions away before counting global tangent parameters.
