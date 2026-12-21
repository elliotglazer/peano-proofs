# Research notes on phase recovery

## Which data actually vary

The trial counts a cluster of imaginary zeros. Its numerical algebra has a quaternionic zero component when present and one complex two by two block for each pair of nonzero frequencies. On physical masks all coefficients remain ordinary real values. The replacement at the mixed column for an outgoing wave is \(e^{t/2}\chi(t)\gamma\). Here \(t\) is log frequency, \(\gamma\) is the original angular unit and \(\chi(t)_\omega=e^{i\omega t}\) acts centrally.

The analytic and comparison arguments sometimes vary arbitrary entries of the larger algebra. This does not mean the score selection must support arbitrary active algebra-valued columns. Each original matched letter is changed as a whole. The real test used after a right-linear substitution has columns \(p_a=b_a u_a\chi(t_a)\) with one scalar per group of old rows. The group can be large. In the trace test each term is \(p_a p_a^*=b_a b_a^*\). This equality is valid before any passage to a limit. It explains why the original trace survives even at an irregular sequence of substitutions.

Two ideas are unsafe.

* A common real trace alone gives no common maximizer of the component degrees. The three atoms of b08:prfailure give cuts \(A,D\) at distance \(\epsilon\) with identical optimal trace and component gap one. The diagonal degrees are the negatives of cuts of directed edges \(a\to j\to b\). Moving the tiny atom between the two sides costs nothing in trace.
* Evaluating only fixed phases and then asserting uniformity for all competitors is insufficient. The rank limit of a moving competitor could have an unbounded trace deficit. Coefficient convergence on the old representatives only evaluates those representatives. The upper bound must be tested at the moving probe itself.

## A shorter complementary comparison

My first approach used the finite estimate in b23:tracegain. If \(f=d_Y\), \(X=I-Y\) and \(\tau=d_I\), that estimate at \(\Delta(D,A)\le t^2\) gives a trace price gap plus \(O((1+k)\sqrt t+t)\). Adding a large penalty \(L\Delta\) first forces closeness and then controls the clipped objective by integrating the estimate. It works but introduces two additional small parameters, and led to an unnecessary concern about the convergence of all phased charged calls.

There is an exact shortcut. Put \(P=X+Y\), possibly singular. Evaluate the charged comparison at the first test \(uY\), charged by the indicator of \(A\), and the second test \(uX\). Adding them gives exactly the trace objective centered at the same indicator. Expanding the two squares and canceling the common term gives
\[
 m_f(u,A)-f(A)\le m_\tau(u,A)-\tau(A)-u e(Y,X).
\]
The unphased trace can now be any positive majorant with the same degree in the two presentations. This bypasses choosing an optimizing flag in an enlarged chart. Splitting the centered comparison at \(t=u/2\) gives
\[
 h(Z)-f(A)\le \tfrac32(m_\tau(u,A)-\tau(A))
   +\Delta(Z,A)/(2\alpha u)-u(c+3e(Y,X))/2 .
\]
In particular the unbounded pressure optimization on the right occurs only at the old trace. Uniformity in the whole family of actual competitors is built into the bound.

For the first recovery use the unprojected identity (a fixed multiple of the one-real-line trace is harmless). For any later right-linear substitution use \(P=a_0\sum_a[b_a]\) at the first passage with \(a_0\) greater than the squared active norm. This second use of the inequality is made at a fixed word before taking the outer limit. It avoids ever asking for a common rate over the unreduced large words. The old scalar call with charge \(u^{-1}1_A\) is sufficient. At the first neutral limit its clipped and full objectives coincide. Clamping to regular trace-zero boundaries restricts this argument exactly, and normalizing by the event rank multiplies every term by the same positive scalar.

For the later active recovery no call passage is required. With the old diagonal tail bounds in normalized units, \(T_{2DH}(A)-\tau(A)\le2D a_j\) by b23:msmall. Taking \(u\) small after fixing the price and taking the rank limit first bounds any actual gain. Even the earlier square-root version gives \(T_k-\tau\le C^2/k+a\). The rate for an active chart does not involve the number of inactive positions.

## Finite pair versus the full-model argument

The finite model comparison b10:cppair separates the hub of the argument into actual images of two exits, one reverse lower-face comparison, fixed-price restriction and tensor products. Its useful estimate at an actual endpoint controls all larger prices. It cannot be used to infer full path laws on every later target. Its smaller-cut bounds on positions and wave lengths would also need bounds on the frequency separation.

At the full-model PA trial the additional lengths can depend on the actual gaps. I used the compensated heads and the kernel derivative before the one-pair variance calculation. The missing reverse inequality on the weighted blank is then obtained at one finite price from monotone approximation to the derivative. One takes the supremum of the weighted losses. There is no exchange with an integral. Monotonicity gives a common integer by taking the maximum on the internally finite list. The divisor \(\overline m\) must already be positive and fixed. Request the finite-price errors after selecting this integer. In the target zero-pivot calculation all residual errors have a factor \(\sigma\), so their relative precision can be decided before that divisor is known. The three complementary columns still give total \(26r/55\), since multiplying the last column by a central unit leaves its square and its Schur diagonal unchanged.

The actual second moment entering the next stage is in the capped interval. A small absolute first moment alone would not bound the untrimmed finite second moment. The variance step uses the capped law of b08:fopath or clips first and then takes the limit. This distinguishes the pair test from the later passage through centered histories.

## What the new blank may conceal

The selected unary projector lives in an extension. Assigning it a visible t-dependent measurement by interpolation would assume what needs proof. The old pair trace avoids it. Write \(F_a\) for the square invertible frames at the common unit frequency and \(D_{ab}(t,u)\) for real normalized polarized degree measurements. On old events the measured matrices \(G_{ab}=F_a^tF_b\) are available. The coefficient
\[
 G_{bb}^{-1}G_{ba}G_{aa}^{-1}=F_b^{-1}F_a^{-t}
\]
uses only these matrices. Thus the trace of the unknown isometry pairing \(Q(t,u)\) is an integral of old readings with fixed bounded coefficients. Old endpoint degrees depend linearly on the squares of the varying columns. For fixed \(u\) the trace lies in the space generated by \(e^{\pm t/2}\) and \(e^{i\omega t}\). This is obtained on the old grids, then by limits. It uses two independent copies at the same radius to identify the matrix on rectangles by positivity.

## Why a bounded grid suffices

The earlier weak estimate b08:foweaker used the second derivative of the trace and lost \(2r\). A stronger finite observation also handles the normalizer at the link.

Write \(d=|\Omega|+2\) and \(l=d(d+1)/2\). Interpolate the direct sum of all frame vectors at \(j/l\) for \(0\le j<d\). The measured sum of the diagonal kernels is the Gram of this direct sum. Since its scalar rows interpolate, the vector interpolation error is orthogonal to its own span, hence zero. The squared norm polynomial has exponents in the pairwise sum set of the \(d\) exponents of the interpolation. There are at most \(l\) distinct sums after collecting coincidences, and zero is in the list. The known constant norm at \(l\) consecutive points therefore gives an identity. Coefficients at real exponents \(1,-1\) are individually squared norms, so both real growth columns vanish. This works in finite Gram space with null vectors and requires no stationarity.

For an individual disconnected generator, translate its whole trajectory simultaneously by a unit of frequency one. For the linked generators, use a repeated external unit on the pair for each separate trajectory. The isometry b23:cisometry preserves its self-kernel. Positivity now identifies each trajectory in the common real Gram space, even if two generators of different kinds have no separately prescribed mixed values. The fixed row chosen at unit angular parameters has constant normalized norm by simultaneous physical dilation. Its vector polynomial also has the old frequencies and constant norm. The smallness of the displacement must be proved for this row after substitution. A triangle estimate on the input generators could cost the row norm in the wrong coordinates.

For the sharp bound use the odd period-four triangular wave agreeing with \(y\) on \([-1,1]\). The finite Fejér means for its product with \(i\) have coefficients of total absolute value at most one, as evaluation at \(1\) aligns their signs. Their uniform approximation error is at most \(a+8/(Na^2)\). At \(y=\omega/\rho\) this realizes the derivative as a limit of sums of translates of total coefficient norm at most \(\rho\). These translates are evaluations of the polynomial already recovered on the bounded grid. They are never physical test requests. Thus the error after alignment is bounded by \(\rho|t-u|\) times the actual normalized row norm, even for a positive nonstationary kernel.

## Scope

All arithmetic choices use the full PA model. The cluster separation, the inverses used for evaluation, and the first successful price can be very large in that model. They enter no initial height or analytic tolerance. The proof still uses the original ordinary profile, tensor, field, strict section and extension operations. It works at the mixed readings of the existing W construction and gives the actual pairings for the two signed tests. The quaternions at different radii are compared by a norm bound. The exact unit identities are used only at a common radius. No passage to a weaker induction fragment is implicit.

