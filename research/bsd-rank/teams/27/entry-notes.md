# From old columns to a measured phase

The proof is in `teams/27/entry.tex`. The calculation has two independent parts. The first gets a unit orbit before induction. The second obtains the mixed coefficients on the actual induced grades.

## Where the symmetry is needed

The scalar equality in b27a:trace (`teams/27/trace.tex`) identifies a common real horizontal matrix of trace four. The two circles in the normalizer only see its diagonal two-by-two blocks. The matrix with diagonal blocks \(I_2\) and off-diagonal blocks \(I_2/2\) passes that test. Extra information in the quaternionic links resolves this.

An initial idea was to use the simultaneous unit average in b27o:align (`teams/27/orientation.tex`). That works with real tests on the averaged table. But the original selected summand and its independent copies have precise incidences. Moving a pair with unlike components and continuing to read an unchanged old table would have to be justified. Mere equality of event masses could fail, as in b23:mincidence (`teams/23/matched.tex`). A much smaller projection works directly.

Use \(X_{\ell t}\) at the horizontal identity and \(U_{\ell t p}\) at \(s_p\). To compare \(U_{\ell t p}\) with \(\sum_u(e_t s_p)_u X_{\ell u}\), every nonzero term belongs to the same component. In the second component use just one simultaneous right multiplication by \(\bar j\) on this old list. The old projections must move with the old product as in b11f:selected (`teams/11/placement.tex`). Only columns at \(4x^2\) and \(4(x+y)^2\) are needed there. Dividing by four and polarizing gives a zero residual in the old real form, so the residual is zero in the left Hermitian form supplied by b23:ccalibrate (`teams/23/calibration.tex`). This applies to a selector of varying labels as well.

For each \(b\) form \(A_{\ell b}(p)=\frac14\sum_t\bar e_t e_b U_{\ell t p}\). Transposing right multiplication in the **coordinate** space gives \(\sum_t(e_t s_p)_u\bar e_t=s_p\bar e_u\). This is the only transposition required. Hence \(A_{\ell b}(p)=s_p A_{\ell b}(o)\). A reversed order would move \(s_p\) past the left coefficient or the old vector, and would generally fail. The reconstruction \(\sum_b\bar e_b A_{\ell b}(o)=X_{\ell1}\) shows there are enough rows. The lower bound on \(4r\) old vectors guarantees real rank at least \(r\) among the projected candidates. Maximizing the real Gram determinant handles simultaneous rational rounding even when \(r\) is large in the model.

The four horizontal directions of the chosen row \(u\) are \(u,iu,ju,iju\). The degree of any real linear combination with coefficient vector \(v\) is \( |v|^2\|u\|^2\). Thus the actual Gram obeys the required unit symmetry on the full four-space. Across axes the proof gives the real pairings on the first marks. It does not determine the imaginary off-axis entries. The terminal relation test uses the first real marks.

The example in `teams/27/entry_checks.py` takes \(X_1=1,\ X_2=i,\ X_3=(3+4j)/5,\ X_4=(3i+4ij)/5\) in a quaternionic line. Each component is isometric. Yet simultaneous right multiplication by \(i\) on the labels takes the old real pairing of \(X_1,X_3\) from \(3/5\) to \(-3/5\). The projected rows still transform correctly. This separates the numerical hypotheses of the two approaches.

## Why the threshold calculation has bounded weights

A direct sum by parts along one fine chain uses \(w_j=z_j-z_{j+1}\). The sum of the absolute weights need not stay bounded. Sorting one coordinate can make the other coordinates jump many times. I first considered ordering all step values by a curve through the angular cells. The path length would still depend on the grid.

Instead work with overlapping masks. For two regular profiles \(P,Q\), consider the restrictions from their union to their direct sum and on to their intersection. At a signed width the first map is generically injective by comparison with a larger split diagonal. The right arrow is a strict epimorphism since each component is. Ranks fix the dimension of its kernel. A degree loss at the first map is possible, but the loss is affine on an entire signed line and nonnegative. It is therefore constant. The **increments** are modular on all these mask pairs. This use of signed widths is essential. An affine expression nonnegative only on a positive ray can have a nonzero derivative.

For each membership pattern take the positive difference \(M_P-M_{P\cap Q}\), with \(P\) the intersection of positive conditions and \(Q\) the union of excluded masks. Splitting a pattern preserves its form by modularity. This yields common positive forms on the finite Boolean partition without calling a new geometry on every Boolean set.

For each \(s_a\in[-R,R]\) use \(-R+b\sum_l 1_{\{s_a\ge -R+lb\}}\), with \(b=2R/m\). The four families of lower comparisons have total coefficient \(8R\), and one lower comparison at \(-\sum e_a\) on the full slot has coefficient \(R\). The latter direction is an integral row of the same horizontal family. The additional required graph is at width \(4(\sum \mu(e_a))^2\). This is why the fifth reference is legitimate on the unrestricted split lists.

If each mask is approximated to rank error \(\delta\), the weighted indicator error is at most \(8R\delta\). The coordinate bound clips the resulting squared error to \(8|S|b^2+32R^2\delta\). Summing the one-sided inequalities bounds the sum of the residual squared norms, and Cauchy–Schwarz recovers every prescribed grade. The argument works with upper step approximations at an atom of a coordinate. It avoids assigning a continuous-density law to the circle normalizer.

The fifth direction has real content. If four oriented tests are given, choose a nonzero \(h\) pairing nonnegatively with each, by solving with all right sides equal to one or by taking a vector orthogonal to their span. Reflect the half of the phase with \(s\cdot h<0\) in the hyperplane perpendicular to \(h\). This preserves the pure norms and increases every tested pairing on all masks. Its mean in direction \(h\) is positive, violating the required mixed formula. Thus five is minimal under the stated scalar assumptions.

## Keeping the two limits separate

At a given label the degree of the old uninduced negative line is \(d_y-2r_y(\nu+|v|^2+2s\cdot v)\). The old pure replacements in neutral coordinates identify the rank of the corresponding kernel and the moving-label comparison. The numerical penalty estimate requires the degree in the actual horizontal bundle, including its displacement. In the ordinary convolution variant the term is \(2C_n(Y)-d(Y)\). An upper bound alone on the old kernel degrees would give no corresponding upper bound for that expression. Strict recovery on the numerical menu chosen after the penalty supplies the required lower bound. The menu can depend on the outer data because every moving compact selector has the comparison. The kernel rank \(u_i\) must be kept intact until subtracting the shifted lower rectangle. Replacing it too early by \(r_y\) leaves an uncontrolled multiple of the shift.

These calculations require the original selected products, their actual restrictions and arithmetic rank and degree witnesses. They do not construct those witnesses from the analytic lower failure.
