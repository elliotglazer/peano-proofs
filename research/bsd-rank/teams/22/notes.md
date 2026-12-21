# Finite surface and moment comparisons

All notation in these notes refers to the accompanying proof. The rank paper is denoted by R and the first companion by I. I worked with finite rational degree tables. The conclusions below are implications from finite tests. A simultaneous supply of the tests from elliptic-curve data remains open.

## Why a direct secant fails

The first idea was to take a large penalty K and approximate all the charged energy by a sum over graph atoms. Two quantities obstruct it. An error of order 1/K in a degree is integrated over a strike window of length K. Also the unknown positive variable v can have a large second moment on a tiny set, so a cutoff chosen from a purported bound on the slopes would be circular.

The graph comparison has a favorable sign. If L is a cut in X and L' its image in Y under the relation Γ, then

$$
d_D(L')\ \ge\
d_D(L)+\tau_D-d_D(L\cap\Gamma)
   +d_D(X/(L+\operatorname{pr}_X\Gamma)).
$$

At A the last two terms pay K times the ranks of the unwanted kernel and cokernel. In particular the strike can move by K. The transverse information comes with different whole-object terms at A and at B'. Using B' on the negative side gives the put comparison after subtracting the whole degree of Y. Replacing B' by A everywhere would lose this cancellation.

I first obtained the argument for slopes and atom count bounded by P. The large penalty gives a small whole degree and an energy bound. The smaller penalty uses that whole degree to control both lost ranks much more accurately than K to the power −2. This is useful when ranks of the atoms are approximate and their scores are already small. It gives the first two-penalty theorem in the proof.

## Removing the score and atom bounds

The decisive sign is in

$$
s=g+v\,\operatorname{adj} B/(-\det B).
$$

After ordering the axes the coefficient of V=v/N is close to −1 in entry 11 and to +1 in entry 22. Thus the positive A tail and the negative B' tail of the split object cost only the second moment of b, the sum of the absolute entries of g. The negative A tail of X is controlled by writing

$$
A=dB'+cD_1,\qquad c=\frac{2a}{1+a},\quad d=1-c,\quad a=1/100,
$$

and assigning half the strike to each term. The small coefficient c multiplies an energy by a factor of order c squared. Changing the test on the kernel and quotient costs at most \(4a\sqrt{U_0 z}\), where \(U_0=4S_X(A)+P\) and z is the sum of the two ranks. Completing the square against \(3Kz/10\) leaves \(14a^2 U_0/K\). The resulting coefficient \(88a^2\) of the unknown energy is less than one.

At the largest penalty this controls the V mass on both lost pieces. Pulling the negative tail of entry 11 back to X then bounds

$$
\sum_i y_i\min(U_i^2,\Lambda U_i)\le P^7,\qquad U=b+V.
$$

A full second moment at this stage is unnecessary. For the \(P^{120}\) dyadic penalties \(K_j=P^{120}2^j\), the sum of all
\(K_j U_i\mathbf1_{U_i>K_j/P^{20}}\) is bounded by \(2P^{20}\min(U_i^2,\Lambda U_i)\). One of the penalties therefore permits replacing all high scores by zero at cost at most \(P^{-88}/K_j\) in total degree. The tiny whole degree comes from the largest penalty before making this replacement. Keeping the same underlying law across the penalties is essential.

Charging each atom separately would make the accumulated rank errors proportional to the number of atoms. Instead decompose the positive and negative parts of the retained off-diagonal score into their nested superlevel sets. Each level increment multiplies the positive rank-one matrix with diagonal entries 1 and off-diagonal entry opposite to the sign. The total trace of the charges is at most four times the maximum retained score magnitude. Their sum cancels entry 12 on every atom. In the Euler update the pair coefficients are nonnegative. The actual meets of the charged cuts only have to dominate the pullbacks of the intended intersections, up to the small rank error. Exact disjointness would be too strong.

The tail of the energy as a function of the matrix test is convex at a fixed strike cutoff. Interpolate \(D_1+hD_2\) between \(D_1\) and A. The charged tail at A starts above the uncharged cutoff K because the positive charge is bounded by K. Consequently the tail error divided by h stays bounded by \(2\zeta\). Estimating the two tails separately would have produced a factor \(1/h\).

The weight variant uses \(\sum |w_i-y_i|(1+U_i)\le\delta\). Rank error by itself is inadequate. Moving \(1/k\) of the mass to a score of order k changes the first moment by one. The charged comparison only uses scores up to \(\Lambda\), so the above weighted error suffices even for the quadratic term.

## Averaging signs and preserving jointness

The two N signs may select different dyadic penalties. Take the common event that \(U\le P^{40}\) for every signed subset, including singletons. It lies below every retained threshold. On the complement replace the matrix by zero while leaving all labels unchanged. Conditioning the labels on this event could destroy their independence and centering. The replacement only needs the upper estimate \(\mathcal B(s)\le25b^2\). Indeed if both diagonal entries have the same strict sign then \(V\le2b\). A two-sided estimate would again require the missing second moment.

For \(R=-\det B\) the integrand after replacement expands to

$$
R\mathcal B(g)+\widehat v[g,B]_\beta-\widehat v^2
    +(1-\beta)\widehat v^2 T_{12}^2/R.
$$

The odd terms cancel exactly on averaging the two N signs. The final positive term costs at most \(\kappa \mathbb E\widehat v^2\) with \(\kappa=2m^2L_0^2/N^2\). Absorb this first, then insert the resulting second-moment estimate back into the original inequality. This gives the individual loss \(m^2/512\), leaving slack for the requested average loss \(m^2/128\). No upper rank hypothesis enters this argument.

Separate signed scalar laws cannot give the common matrix. With the three signed label pairs in the proof, singletons of value one and sign sums supported on \(1,5/2\) pass all these scalar moment tests. The sum of the two signed values would have to be four by polarization, which is impossible for their supports. The signed subset law, both N signs, and the common matrix must be produced jointly.

## What rank matching buys

Suppose the composites of the graded incoming and outgoing maps agree with matched composites up to rank \(e_0\). A left inverse of a single matched injection gives one middle map f. The incoming discrepancies then cost at most \(e_0\) in rank. The first incoming map has image of codimension at most \(e_0\), giving outgoing discrepancies at most \(3e_0\) in rank. Intersecting the resulting graphs and allowing the kernel of f yields distances at most \(2e_0,8e_0\). These estimates apply simultaneously to all designated maps.

The degree comparison still needs a modulus on graph perturbations. For a chain with ranks \(0,1-1/k,1\) and degrees \(0,-1,0\), all subcut slopes are nonpositive but the last quotient has degree one. A bound on slopes above for subcuts alone cannot supply the missing modulus. Two-sided bounds on the relevant quotient slopes suffice. The large curvilinear tests can use four rational ratios \(99/100,999/1000,1001/1000,101/100\) and \(4001N\) parallel translates per direction.

### Bypassing a modulus on graph perturbations

One partial repair intersects each outgoing graph with \(X\oplus iY\), paying a small subcut of the target quotient. Each incoming graph projects modulo the kernel of b, paying a small quotient of the kernel. This places all cuts in a common chart. There is still a problem in combining these cuts by optimizing the trace on \(X\oplus Y\). Its degree bound on flags could depend on the unknown second moment of v.

The better repair uses the original coordinate space with \(Y=U/L\). The comparison before quotienting in the adjacent Chapter 10 argument, b21:upstairs, gives the separate transverse cuts at this level. Use \(c=99/100\) and its reciprocal \(100/99\) so that two normalized transverse tests are complementary. Their nearby witnesses jointly give a lower bound for the penalized trace even when the reference graph has an arbitrarily negative trace. Optimize the first test centered at the other witness, clip to indicator range and average thresholds. This bounds the largest-penalty value from below. Telescope the resulting trace values down the prescribed finite sequence and apply the same inequality at the selected small drop for every test.

Finally intersect the chosen cut with \(X\oplus U\) and join with \(0\oplus L\). The companion sum and intersection only need estimates in the old coordinate space. They cost at most \(2\eta\) together in degree. If the two endpoints were themselves moved, add their two distances to the final rank budget. Interleave the precision choices as in b21:interleave. The old comparison radius is known before fixing its next penalty, so calculate the new trace thresholds inside that step. This avoids choosing a smaller radius in response to the rank accuracy it was meant to specify. The interval used for all slope and atom tests must be the interval after these choices.

## Finite evaluation and the two vertical rates

The horizontal proof samples independent arguments with replacement. A change in one argument moves the evaluation flags by at most \(3/N\) after integration. For the error in replacing the sampled overlaps by a fresh overlap, two centered increments for distinct samples have mixed expectation bounded by \(8(3/N)^2\) after a second independent replacement. This gives a square-root saving in the number of samples. The fresh argument can be fixed even when it depends on the strike. Translate the product law separately at each strike before integrating. Translating only once would miss the varying vertical restriction fiber.

The surface lower count gains the intersection rank at each graph crossing because the two separate lower counts already charged the two incident cut ranks. The exceptional samples are discarded using a count of collisions and a factor two on the good conditional mean. The vertical upper count initially seemed to need all torsion points at once. Use a finite test before dividing at normalized rate \(H+\Omega+2/h_y^2\) and another after dividing at \(H+2/h_y^2\), where \(\Omega=\sum\lambda_i r_i^2\). Subtract the lower bound for simultaneous membership at the first tests and all graph intersections. The subtraction costs at most \(N(3\epsilon_v+2/h_y^2)+1\). Division preserves the other tests after excluding graph collisions with their arguments. This explains the extra term \(2BN\cdot Nc_y\cdot a\) in the exceptional-set numerator. The order is vertical precision, vertical test count, horizontal precision, horizontal test count, large multiple, torsion group.

## Exact check for the reverse pencil

For the auxiliary curve \(y^2=x^3-x\), with \(X=x(t),Y=x(u)\), multiply by \(B_0=(X-Y)^2\). The elementary symmetric functions of \(x(t+u),x(t-u)\) have numerators \(B_1=2(X+Y)(XY-1)\) and \(B_2=(XY+1)^2\). The spans of the shifts of the three polynomials for bidegrees 2, 3, 4 have dimensions 3, 12, 24 in spaces of dimensions 9, 16, 25. Thus the naive small pencils miss even at degree four. At bidegree five the 36 columns specified in the proof give determinant \(-3\cdot2^{30}\). This provides a fixed explicit replacement for an eventual vanishing argument in the mixed reverse move. The subsequent elimination argument bounds multiplicities of a contrary relation, then realizes it as one iterated filtration by adding the indicated copies. The determinant consequence needs the single-filtration estimates at those large, specified bounds.

## From selected frame estimates to calibrated labels

The plane basis \(e_1,e_2,e_1+e_2\) recovers an off-diagonal coefficient by differences with total absolute coefficient \(3/2\). A covariance error \(\delta\) at pairs of those probes thus costs \(9\delta/4\) per entry. The section correction tensor is symmetric in all four variables, so it cancels from the determinant comparison. In the full section parameter space use the four integral null vectors \((e_i,\pm e_i)\). Half the sum of their outer squares equals the identity. This avoids an irrational normalization. Subadditivity of the square root of twice the centered energy bounds the identity test, and a single centered energy comparison per requested direction bounds that direction. The bundle variance comparison only needs (10.10) at one \(t<1\) after spacing the interval shifts. The frame existence theorem itself is still a separate input.

For product cells, taking a single threshold for each prescribed score can be unstable at a jump. Average over a small interval below each score instead. The mean outside rank at the sum of the thresholds is controlled by integrating just one variable. The rectangle joins give a one-sided tail estimate and the mean controls the other side. Lexicographically separated shifts then localize the integrated estimate to individual cells with their actual masses. For an adaptive list the resulting errors must be summed over all paths. A qualitative convergence assertion for each fixed path has no uniform force when the number of paths grows.
