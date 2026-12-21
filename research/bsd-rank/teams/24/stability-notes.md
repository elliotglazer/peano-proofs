# Calibration and the matched-interval test

These notes concern the finite implications corresponding to rank lines 41241–42774. In the formulas below all degrees are totals until a denominator is displayed. The letter \(T\) denotes the length of the high global band.

## The first calculation that changed the argument

The thin-slot lower bound is needed on the image of one near optimizer. Equality of corrected and original degrees on all of its cuts would suffice. I initially tried to prove literal depth by moving this optimizer to a second, larger high band, as in lines 41884–41978. The proof would need to transfer one and the same optimizer between the stations. Agreement of distributions would not do this.

Instead take the high optimizer on width \(T\) of the existing correction. Write \(X=E_\mu U\), \(G=E_T V\), \(N=n_{\rm high}(G)\). The correction charges an average of \([n(QX):R_iN]\) and the mask price \(W|N|/T\). This suggests two independent questions.

* The average is an absolute cost. Testing \(U\to V\) by a shear gives leakage \(\ell_0\). A common specialization map then bounds \([n(X):N]\) by the evaluation deficit plus \(\ell_0\sum h_p\). The entire deficit is paid by the degree gain on evaluation. This cancels even if the deficit alone would be too big for the normalized objective.
* The mask term is of order \(W\). It needs a compensating degree increase from the dyadic power in the definition of the corrected degree. Merely knowing \(d_W(QX)\ge d_0(X)\) loses that whole amount.

For a sample \(i\), reduce \(2^{q-i}\) modulo \(p^{l_p}\) with \(Q=2^q\), independently at each hit. Positive representatives cost at most \(l_p\log p/n\). They test the leakage of the high cut under all the required units without a single product of all moduli. This is needed for the unnormalized leakage test. A bound of size \(o(T)\) by itself would still permit a loss of size \(\sqrt{T}\).

For the dyadic gain, introduce the sole new cut \(Z=X+QX\). Abel summation of the prefix lower tests gives \(L(X)\ge z\nu-P\) with \(z=|G|/T\). On the fixed radial grading the rank of each grade is monotone, so \(L(Z)\ge L(X)+[QX:X]/b\). The node image of the actual join can be larger than the sum of the images. The inequality

\[
 |n(Z)|\le |N|+2(A_0+\chi)+\psi_0+\Gamma
\]

retains that excess as \(\Gamma\). The graph of \(Q\) pays \(\Gamma\), and the lower incidence bound costs \(C_Z\). In the combined estimate the sign of \(d_{w_1}(Z)\) is opposite in these two budgets. This gives \(\Gamma+C_Z\le B_0+B_1+2B_s+\epsilon_g\). No height or radial decomposition theorem for the join is left to prove separately.

This gives a small generic leakage under \(Q\). Averaging the bar-at-two costs over powers gives a bound for \(C_m(X)/m\). Its comparison to \(C_1(QX)\) uses the sum \(1+2+\dots+m\), hence the factor \((m+1)/2\). Using \((m-1)/2\) here would compare to the wrong endpoint. The degree gain then cancels the price of \(N\) to the error in b24:stone. The argument estimates the degree of the actual critical image. It never substitutes the degree of a nearly equal cut.

The exponent example originally allowed a number of repeated powers larger than \(W^{1/4}\). I increased the exponents on \(W,T\) and the later scales to keep \(m^4\le W\). The numerical example is an implication about accuracies. It makes no claim about simultaneous arithmetic realization of the graphs.

## Choosing the cuts

The quadratic perturbation is useful only through its affine tangents. Several quadratic maximizers can have different fractions. Near optimality for a chosen tangent is the useful criterion. Choose the best numerical upper endpoint at the reference width over a finite tangent mesh. At another width test each chosen cut also against its own nearest tangent. The bound

\[
 |x-z_*|^2\le l^{-2}+(2\kappa+u)/\rho
\]

then gives a common fraction even if the selected centers of two numerical brackets differ. For a length-\(J_0\) chain, suffix joins add at most \(J_0\) times the one-step error. A direct sum and a shear on a pair of widths turn this estimate into ordered leakage of the prefix map. I used the same calculation for the high action conjugated back through critical evaluation. The required list contains only the two bracketing powers of each high hit and the local unit representatives for the average.

A second possible route uses the strong convexity of the flag objective to give small integrated leakage. It does not directly bound the individual selected cuts after specializing on very long bars. The tangent mesh supplies individual bounds and the grid size is already available in the finite selection.

## The two envelope uses

There are two distinct uses of time. The thin comparison asks for time \(1/\lambda\), where \(\lambda\) multiplies the squared distance divided by two. The low slot can use time one even when the normalized insertion is tiny.

For a near-scalar Gram matrix, take the model root \(Y=(v,cI)\), value \(j=rcvz^2\), and ideal tangent \(G_0=(j,(2j/r)I)\). The center \(D=Y[\tau G_0]\) has the special property that \(d^2(Y[x],D)=|x-\tau G_0|^2\) for every matrix direction, because its relative matrix is scalar. Exponential convexity gives the affine lower test with the actual gradient. The gradient error is at most \(\sqrt{r+2}\Delta\) if the normalized Gram error is \(\Delta\). Completing the square costs \(\tau(r+2)\Delta^2/2\), in addition to the trace error \(\sqrt r\Delta\).

A straight use of the low envelope with the triangle inequality leaves a loss \(d^2/(2\tau)\) in the height bound. Taking a large time is possible but displaces the model center a long way. Instead one can test at a short interpolation from a cheap recovery \(Y'\) to the actual competitor. Strong convexity returns \((1-\epsilon)d^2/2\) at time one. For \(d\ge1\) nonnegativity already suffices. For the rest the residual error is at most \(\epsilon\) with the tolerances of b24:stlow. The interpolation can be inside the original cap.

On a spectator of size \(n\), making one calibration tree at every internal index can violate the ordinary list hypothesis. The grid optima on the rotation and bit restrictions are numerical reward values. Read those first. Select a worst lower discrepancy and a worst upper discrepancy for the constant tables after the readings. Only the selected labels require a calibration tree or pointwise upper recovery. One still has to present the whole array of grid optima and the sector swaps. Maximizing a difference of free rewards would be a different logical assertion.

At the thin boundary use the three forms of b18:three with arbitrary positive \(v,\lambda\). The center at the middle form asks for \(j=r\), not \(r c_*h_*\). The latter is the value of the unminimized model at the displaced center. The last form needs just an upper test, whose parameter bounds are uniform as \(h\downarrow0\). The tail test for moving a competitor is needed on the far side only, and must be chosen before the cheap graph is requested. A collection of squared-distance upper bounds alone cannot give this tail test. A variable equal to \(N\) with probability \(N^{-2}\) and zero otherwise has second moment one and a tail that persists past every fixed radius as \(N\) increases.

## Why the three-matrix test matters

On \(2\) by \(2\) matrices the positive form

\[
 (a+d)^2+(b-c)^2=\|P\|_{\rm F}^2+2\det P
\]

agrees with the Frobenius form on every rank-one matrix but gives four instead of two at the identity. A single scalar chart and pointwise rank-one calibration therefore do not bound the full insertion cost in this way. I kept the midpoint tests on the deformed matrices, and used a dyadic surrogate of \(C_{ij}/C_{ii}\). The extra model term in the cost of the perpendicular column is quadratic in this rounding error. The positive and negative tests at just two multiples then bound the mixed coefficient. A second pair of small signed multiples bounds the linear coefficient of the shifted height. No assertion of its exact vanishing is needed.

## Twisting a target without pricing a different mask

The digit comparison is a second use of a mask, with the opposite problem. The given paired lower bound gives \(d_W(X)\ge W|N|/T+\mathbb E[n(X):R_iN]-B\). On increasing to \(T'\) the target is \(Y=QX\). Compare the node sum \(A+R_q n(X)\) with \(R_{q+i}(A+N)\). The extra leakage of the second summand is exactly the already paid leakage, and the other one is a high scalar test.

I first tried to use the repeated-width formula on the far translate \(Y\) to get its width gain. That would require a projection deficit bound at the small width for \(Y\), potentially as large as \(T'\). The repair uses the paired upper bound on \(|n(X)|/T\) and the two-order incidence argument of b16:ipaired at the original width. For each prescribed coarse interval \(J\), ranks on the complementary prefix are exact in the original grading. Only the complementary suffix can have excess. Thus the part of \(X\) supported on \(J\) has rank at least the sum of its original grades there minus one suffix error. The last interval loses nothing. The translates of these pure parts give independent contributions to the power cokernel at two. This proves the far gain on \(Y\) without a degree estimate for \(Y\) at the old width. The grouping must precede choosing the precision of the incidence bounds.

At odd digit prime \(P\), the common dyadic power transports both projected targets by the same isomorphism. If the baseline is fixed, the paired moment and interpolation tests persist. The starting radix power of the suffix is a different matter. It is not a unit on the digit quotient. The leakage budget for \(P^{-k_0(j-1)}I_i\) in b24:stdjoint remains essential. The conditional proof allows a direct projected membership test instead.

## Prefix lengths and the final loss

A single auxiliary depth \(R\) suffices per arc. For a requested prefix of depth \(h\le h_*\), the number of full repetitions is \(\lfloor R/h\rfloor\). Its reciprocal is bounded by \(h/(R-h_*)\). Replacing it by \(h/R\) would fail already at \(R=11,h=4\). The auxiliary error is affine in the global cut price. Integrate that expression over thresholds before choosing an upper bound for the prices. Supermodularity controls the integral over all intersections by the two single integrals and the high subdegree upper bound. This avoids a worst individual cut or a lower bound on its score gap.

Keep the true digit mass on the right side of the hinge inequality. It is identical for the two members of each pair. After subtracting the baseline, the mass error is multiplied by \(D_i+d/2\) using the baseline hinge and the global mean change. Multiplying this error by the whole score cap would need an unnecessarily fine arc mesh.

The CAT inequality at the baseline is used with its actual defect. Retaining the distance to the interpolant on both sides gives the reverse triangle expression \(-2d_b(Z,Y)d_b(Y,J)\). This yields the desired linear coefficient even for a nonzero \(\xi\). The equality hypothesis is substantive. In the binary plane choose three distinct one-dimensional upper cuts with scores one and zero. With one as baseline and the other two as targets, the interpolation defect is \(1/2\). The finite checks include this example and noncommuting graph exchanges.

## Widths in the terminal shear

Completing the square with coefficient \(1-t_0\) on the section inequality costs \(t_0d^2(T_s,X_v)/(1-t_0)\) times \(\lambda/2\). The distance is between prescribed centers, so the choice of \(t_0\) needs no upper bound on the competitor. The small relative eigenvalue cancels at leading order for the two row diagonals. The remaining logarithm has a positive sign in the minimum and a negative sign in the gain. Keeping track of this sign also fixes the order of the two output flags in the final exchange.
