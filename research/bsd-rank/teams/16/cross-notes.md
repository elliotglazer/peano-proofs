# Mathematical notes on the mixed start and the lifting comparison

## The finite residue target

The useful stopping point on the ordinary side is the single vector on \(P_{M_0}/3P_{M_0}\) of MI 32951–32969. At this stage the full group at three is still ordinary. The marking is downstream. The good values for the two rows with final three-part \(81\) include the quadratic modular sign of ML (40.1) in addition to the sign removing scalar inertia. The rank calculation cannot see the later return of that sign to the curve.

The first mixed occurrence is in a different module. At \(C/A^2\) it is an occurrence of the full tensor type over a number field, detected on \(e_\infty\) and the trivial character of each nonsplit factor. In the split prime factors \(e_\infty\) has nontrivial diagonal character. The diagonal fixed vector used to pass to ordinary level is the weighted sum on finite nonzero labels. The positive occurrence over the field gives this line. Reducing the initial detected vector and then trying to average by the order of the group can lose the entire occurrence. The safe rank argument is to intersect with the characteristic-zero types, saturate, and use the relative exactness on the orbit lattices of MI 15640–15833. Even with ramified coefficients the length ratio works because the two reductions are free over the same \(\mathcal O/(\zeta_3-1)\).

## Why a dimension calculation is insufficient

Suppose two commuting differences on a residue vector space of dimension two are zero and the nonzero square-zero Jordan block. Adding the second leaves the primary dimension equal to two. The second coordinate vector is killed only by the first difference. Thus adding one prime at a time and retaining the primary dimensions does not justify an all-prime assertion for the vector chosen before adding that prime.

Two ingredients repair this step in MI 16200–16232. The paired Kummer span gives the actual equations at all good primes on one parabolic kernel vector. A simultaneous polynomial identity on both cusp and parabolic lattices gives the values of each additional Hecke matrix on the entire common cusp kernel. Its polynomial evaluates to the desired residue on the parabolic vector. This argument also permits using a different starting eigenform for subsequent characteristic-zero comparisons by taking a primitive representative in the selected summand.

For a smaller graph one needs only the final ordinary exact kernel at \(B=C/A\), or \(C/(3A)\) when \(e=1\). The mixed projectivity proof uses the separator \(s\) and the ordinary identification uses \(r\). The initial comparison from pure to ordinary uses a rank inequality for which exponent-zero vanishing is unnecessary. Thus it is possible to keep only the tests that decrease the final ordinary kernel, plus \(r,s\). A premature use of the equal-rank two-way transfer would require deletion tests at every intermediate level. The later deletion tests can be performed after the ordinary witness has been established.

## Obtaining the split trace by a dilation identity

The original ordinary trace uses integrality of a partial Fricke transform on the marked component of an exact weight-one form. Compact comparison alone gives no such form. One unsuccessful idea was to get a Fourier expansion at that cusp from the full Fricke comparison. The missing matrix
\(\left(\begin{smallmatrix}1&d\\-3&-Lb\end{smallmatrix}\right)\)
has lower left \(-3\). The known compact transformations of the scalar series are for lower left divisible by \(3L\). Requiring this matrix in that comparison would assert an unproved identity.

The successful computation is local at three. In \(3d-Lb=1\) put
\(B_3=\left(\begin{smallmatrix}3&b\\3L&3d\end{smallmatrix}\right)\).
Apply the ordinary \(U_3\) recurrence to \(f|B_3\) by multiplying its three representatives on the right by \(B_3\). For two products the correction is in \(\Gamma_0(3L)\) followed by a translation by \(t/3\), with character \(\kappa(-L)\kappa(t)\). For the third it is in that same group followed by \(B_3\operatorname{diag}(3,1)\), with character \(\delta(3)\). If \(g\) is the twist by \(\kappa\), the two translates equal a constant times \(g-\beta g(3z)\). Including the local Euler coefficients at three is essential here. The product of the two restored eigenvalues is \(\alpha\beta=\delta(3)\). For \(c=i\kappa(-L)/\alpha\), the difference \(E=f|B_3-cg\) therefore satisfies the approximate equation \(E(z)=\beta E(3z)\).

A tempting argument is to iterate to infinity and use decay. Decay of the partial transform is precisely what is missing. A different consequence of the dilation is that every translation by a multiple of \(3^{-a}\) is almost a period. The two unit translations suffice on a larger finite box. A derivative bound from the original absolutely convergent series fills the gaps in this grid. Thus \(E\) is almost constant at each fixed height. Two points with factors \(1+3Liy\) and \(-1+3Liy\) under the lower shear have images of equal height, so subtraction makes the almost-constant small. The proof uses three corrections for the recurrence, three conjugates for the partial transform and one shear for the twisted series. The new scalar row is \(V\otimes\xi\kappa\). Its conductor at three remains one in exponent, since the two inertia lines are exchanged.

For transfer from the mixed upper group use \(j\) in the three classes modulo three subject to \(j\equiv-b\bmod P\). This enforces identity labels also at the split primes. Taking the three small representatives without the latter constraint can leave a nonzero upper entry at a split prime. For the observation use the upper principal modulus for every Hecke matrix even while projecting on the lower lattice. The trace cosets then act by four singletons on the principal period group. The central operator occurs on the left, so a formal commutation of the central sum through the trace on arbitrary functions would be unjustified. Sorting the actual tuples gives one correction per tuple. Its determinant-one diagonal at three is scalar and fixes the selected line. The sorted central label is unchanged since \(r\equiv1\bmod N\). The formal series after trace can have zero first residue coefficient. A separating prime with opposite residual traces on the two summands is needed before applying the lower bound. The toy calculation in cross-checks.py gives the successive residues \(0,1,2\).

## A bound even before the diagonal fixed spaces

At a full principal modulus \(m\), keeping the determinant class fixed avoids an issue with the induced actions. An arbitrary relation among operators involving different classes cannot simply be multiplied by their different shifts. Use translation averaging on the characteristic-zero Fourier expansion to retain only one class. The row identity after saturation has support exactly in that class. Any averaging denominators occur before the final relation on lattices.

The two-index formula transfers a row identity to a matrix identity. Initially it looked necessary to raise the level to handle the part \(b\) of the row index supported on \(m\). For the matrices \(\left(\begin{smallmatrix}1&mj\\0&b\end{smallmatrix}\right)\) the denominator in the sorting congruence is \(a+mjc\), always a unit modulo \(b\). Hence the bad-index operation \(U_b\) already preserves the principal group. At a fixed coefficient row \(l=b l'\) this gives
\(a_l(T_nF)=a_n(U_b T_{l'}F)\).
For \(p\nmid m\) one obtains \(T_p\) as a combination of \(T_n\) with \(n\le m^4\) and \(n\equiv p\bmod m\). Reflection puts the same coefficients on the other period part. The coefficient relation initially over a localized number field descends to \(\mathbb Z_{(3)}\) by Smith reduction on period matrices.

The induced recurrence contains a factor from the determinant-one diagonal and the square of the label shift. They cancel projectively at odd labels. At eight the leftover matrix is \(t^{-1}I\). It contributes \(\beta(t^{-1})\) only on the specified central summand, where it cancels the square of \(\chi(t)^{-1}\). The center has order four, so its idempotent is integral at three. The corresponding cancellation on a deck uses the square of the normalized deck multiplier. Ignoring the center before the quartic selection loses a factor of \(-1\) at units \(3,5\bmod8\).

## Interface to the local and lifting tests

The noninverted choice at each changed cubic prime preserves the remaining saturated conditions. Transfer modulo \(\zeta_3-1\) at the final marked level instead forgets the new conditions at three and retains the whole three-part in the ordinary level. The chosen marked vector is normalized in this ambient lattice. The polynomial comparison does not require a projection onto a marked character to be integral.

In the inverted case one projected witness suffices by the common polynomial on the ordinary levels. The two nonzero images alone would not imply an intersection. The odd substitutions hold the diagonal and \(\Pi\) fixed at two until the trace of \(Y\) gives all three multiplicities. The theorem b21qt:main returns the witness at \(256M=C\). The independent b21ol:main gives the final ordinary seed directly in these rows, so a second analytic graph for the mixed occurrence can be omitted there.

All ordinary base candidates, their common field and the separating bounds precede any auxiliary primes. The least wrong subset test is performed on the array of stored bits, with a single requested precision for each trial. No induction on the assertion of lifting at every future precision is necessary. The rank argument supplies the start to MI 45.7. Proving all of the local deformation theory, the pole or graph-sign premise, and the separate hard estimates in the length argument is outside these fragments.

## A determinant on the multiplicity space

It is possible to avoid the Hecke eigenvalue splitting and the product of local resultant denominators when specifying the graph precision. Let \(V\) be the vector space of equivariant maps from \(W\) into the entire induced parabolic lattice tensored with the finite label field. Form
\[
  F(X,u)=\det\left(\sum_t u_t(X_t I_V-A_t)\right),
\]
where \(A_t\) is postcomposition by the good operator. The polynomial degree in the Hecke variables is at most \(\dim V\). Its coefficients are integral since all diagonal entries of the operators after triangularization are roots of monic integer polynomials. The graph construction itself uses the original field and the determinant. The splitting argument is used only to justify the test.

The vanishing of all formal coefficients of \(F(a,u)\) modulo the place is exactly occurrence of a diagonal tuple lifting \(a\). If some coefficient is nonzero, use the corresponding polynomial in \(X\) as the strip observation, multiplying by \(X_s+a_s\) at the split trace. All the polynomials annihilate the multiplicity space by the same Cayley–Hamilton calculation. A passing comparison would produce a period contradicting that identity. This proves the desired implication without a field of simultaneous Hecke eigenvalues in the height calculation.

Testing \(F(a,u)\) at residue-field points is an unsafe shortcut. Four scalar diagonal tuples give \(u_1u_2(u_1-u_2)(u_1+u_2)\). This polynomial vanishes at all nine points over \(\mathbb F_3\), yet has coefficient list \(0,1,0,2,0\) and no vanishing factor. The exact checks include this case and commuting Jordan blocks.

Finally the retained prime list can itself be chosen on the ordinary cusp kernel, with at most its dimension plus the two separators. Transfer back to periods at that entire short cutoff uses the squared characteristic-polynomial test on the product of the primary projections. This last optimization uses the full list of *small* primes only for a finite algebraic implication.
