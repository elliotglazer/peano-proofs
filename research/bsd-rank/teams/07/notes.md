# Analytic transfer for the rank comparison

These are the working derivations behind the article fragment. I use the manuscript names I for elliptic RH, R for the rank paper and Z for the Peano-Proofs ERH proof with $\Sigma_1$ induction. The line references and theorem hypotheses are in the verification record (`teams/07/review.md`).

## Which zeros enter the argument

The scalar measure in I (11.7) only needs the zeros of ordinary zeta, including the fact that the midpoint is regular. The calibration of high frequency bands earlier in I uses the Dedekind zeros of the auxiliary field and two copies of the ordinary zeros. All three lists can be truncated with multiplicity. In contrast the elliptic term in the comparison ultimately asks for a single real number, the central order. The overlap at positive lag already integrates the signed prime measure twice. Consequently the noncentral elliptic frequencies can be estimated in the original variable, leaving only the central singularity to analyze.

Write $u_j=\alpha_p^j+\bar\alpha_p^j$ for the unnormalized power trace at a good prime. The recurrence for $u$ continues to make sense without Hasse. At $j=1$ the signed coefficient of the overlap in the positive prime sum is $a_p\log p/p$. An equivalent way to keep the sign straight is
\[
 H(x)=-\sum_{p\nmid D,j}(\log p)p^{-j}u_j(x-j\log p)_+,\qquad
 F(z)=L^D(E,1+z).
\]
Then $z^2{\cal L}H=F'/F$ at the Euler germ. In particular a zero at zero of order $r$ gives **positive** $r x_+^2/2$ in $H$, hence **negative** $r/2$ in the ordered angular average on one normalized interval. The factor $-2$ in the layout formula restores the positive rank. The four-corner functional uses the differences $d-a,c-a,d-b,c-b$ for intervals $(a,b),(c,d)$ with signs $+,-,-,+$. This is a useful check for shared endpoints and nested intervals.

## Short intervals and high frequencies

A lag law with prescribed angle suffices. At a prime power the two arguments are projections on unit vectors having inner product $\kappa$. The trace of their rank-one product always equals $\kappa$, before any average over frames. Thus four coordinate tests at radius one recover the triangle bound. Two rational reflections suffice to approximate all frames even when the angle is almost zero. Prescribe the angle by a canonical pair first. Approximating the second vector by normalizing its component perpendicular to the first would introduce an unnecessary $1/\sin(j\theta_p)$.

For the Haar alternatives one direction suffices. The full sphere is rotationally invariant. On the two circles an element of the second circle exchanges the circles, so a product of two clipped real parts is zero. An element of the first circle gives half the circle average. At zero real part that average vanishes anyway. Consequently the inequalities for scalar real-part clips can be combined across radii even if the evaluations come from different geometric choices. For the analytic test one can rechoose every multiplier in the first circle. A direction of projected lengths $s,t$ on the two planes gives the sum of the two scalar formulas with squared factors $s^2,t^2$ and divided radii. This supplies common laws for the Gaussian argument.

A first attempted estimate clipped the two Gaussian variables separately at each lag and summed absolute errors. It costs roughly the full sum of weights, potentially exponential in the separation. The needed estimate is obtained in the reverse order. Fix the ambient Gaussian vector, use the bound for the entire short sum on its direction and normalized radii, and integrate its squared norm over the one tail. This works for the two continuous mixtures in R because all radii in them are at least the specified base radius.

It matters that the triangular tests are available at the requested short widths. In the general signed problem a bound at only one width $h$ misses a resonance. For example
\[
 B(x)=(x-1)_+^2\sin(2\pi(x-1)/h)
\]
has bounded centered second difference at $h$ and its Laplace transform is regular near zero. Beyond $1+h$ the second difference is exactly $2h^2$ times the sine, yet $B$ is unbounded. This example concerns the analytic inference from one width, without any Euler-product assumptions. Using every short width repairs the inference by the exact identity
\[
 \Delta_t^2 H(x)=\sum_{|k|<n}(n-|k|)\Delta_{t/n}^2 H(x+kt/n).
\]
The triangular coefficients sum to $n^2$. Taking $x=0$ bounds $H$ by a quadratic since its support is positive. The same formula bounds the difference from convolution with any even probability kernel of bounded second moment.

## Local pole and finite continuation

For the infinite version, the Laplace name is now available throughout $\Re z>0$. The differential equation $z^2GF=F'$ extends from the Euler germ by uniqueness on the intersection with the radius-eight disk. The exponential of the integral of $z^2G$ gives a positive lower bound for the modulus in the right half of that disk. There is no need to bound a first off-line elliptic zero, to form a Hadamard product or to count high elliptic zeros.

At zero remove $z^r$, then use the coefficient bound $2M$ and the supplied lower bound $\lambda$. This gives a disk of radius $4d$ for the remaining nonvanishing factor, $d=\min(1/32,\lambda/(64M))$. One must remove **three** singular terms from $G$, since the constant and linear terms of the regular logarithmic derivative give $c/z^2$ and $c'/z$. Dropping the last of these leaves a nonuniform bound as the contour approaches zero. Its time function is just a bounded step. A fourth power of a sinc of bandwidth $d/4$ has finite second moment and only sees the Laurent expansion. The kernel could not be replaced by a squared sinc in this argument, because of the quadratic bound on the input.

The first finite attempt used a sharply truncated Laplace transform with damping small enough to remove the damping on the full interval $[0,X]$ by absolute estimates. This forces $\sigma X^3$ small, enlarging every continuation bound. A better method keeps the damping on the residual until after the convolution. A first difference over $t$ follows from second differences by telescoping for $m=\lceil(1+X)/(1+t)\rceil$ steps. Its cost is $O(U(1+X)(1+t))$. Thus $\sigma\le1/(16(1+X))$ suffices in the product difference. Past the horizon, where a sharp cutoff really can have huge local second differences, the central argument is still at $x\le X$ and the tested displacement exceeds $X$. The size bound then suffices.

For finite data continue the defect
\[
 z^2G_Y P-P'
\]
instead of attempting to continue the quotient through unknown zeros. Remove all earlier coefficients of the polynomial $P$ in advance. At $3$ the Euler estimates make the defect small, and on each outer disk the size is bounded by $H_*$. On doubling a disk the two Taylor bounds optimized at $2^l\asymp H_*/t$ send $t^2/(16H_*)$ to $t$. Constant-radius disks all the way to $\sigma$ require order $1/\sigma$ steps. Switching to radii $u/6$ at real part $u\le3/8$ gives at most four steps per halving. Hence the bit precisions, Taylor lengths and maximum **logarithmic lag** are $O((1+X)^4\log(2+X))$ for fixed other inputs. The prime enumerations remain exponential in the logarithmic bound and the resulting algorithms are large.

## Choosing an index without a zero test

The exact least index needs negative information at every smaller index. In a finite comparison it suffices to have a witnessed nonzero index and to suppress the lower coefficients to the tolerance computed after choosing the horizon. A naïve descent through polynomial coefficients loses track of them when the Taylor length changes. Project each actual coefficient at $3$ to the radius-eight interval independently. The projected infinite series has an unconditional geometric tail and defines fixed comparison numbers $\widehat c_i$. The finite growth checks at a certificate bridge its unprojected value to these numbers.

The invariant is $|\widehat c_r|\ge2\lambda$. At a failed lower test $|\gamma_i|>\tau$, the new witness is $|\widehat c_i|>\tau/2$, and the next inputs are $(i,\tau/4)$. This strictly lowers the index. At success use fresh growth checks at a precision with $2^{-t'}\le\lambda/8$ and output the certificate at this same index. The target diameter can change in each trial. For example one can demand all layouts and the additional wave only after the constants for that trial are fixed. A successful index need not be proved to equal the true order. To prove the upper rank inequality from this reduction one still needs a lower score at those finite scales. For the other direction one must obtain independent points at the successful index.

## Finite profile costs

The lower energy comparison uses an opposite wave **at the original width**. Denote the total parameters by $b,q$. Adding $(b,-q)$ on a far-right interval of length $k^2$ costs at most $2b/k^2$ in mass, though the comass can be very large. Subtract the mass-comass contribution before inserting an error. The small-prime mixed saving discarded by I (11.4) is bounded by $3N_P b^2/k^2$ where $N_P$ exceeds the exponential of the original support diameter. The error in the rectangle terms involving the added wave is at most $4C_2b^2/k^2+8C_2b^2/k$. Thus one chosen $k$ suffices for a requested lower tolerance. Applying separate upper bounds to the two energies would leave the original error uncancelled.

For a general finite-cost lattice, sorting $U_i/j$ gives a relative approximation to $\sum U_i$ whose total cost is bounded by a fixed multiple of the sum of the input costs, independent of the number of summands. Repeated binary addition with a factor of two at every addition would lose this uniformity. The argument uses one harmonic sum for all entries. Selecting from its upper indices retains enough mass to pay a factor of two.

I initially only had this approximation. On a fixed finite row lattice one can correct it exactly. Two rows having proportional columns of input values must be identified. On different row classes $x,y$ write $d_{xy}=\min_i U_i(x)/U_i(y)$ over positive denominators. At $U=\sum U_i$ one has $U(x)>d_{xy}U(y)$, with equality only in the proportional case. These inequalities persist on a small multiplicative box. There the max-min interpolation formula in the article gives a finite, potentially huge, upper bound $L$ for the cost. Now vary one row class by powers of $k$ from the approximate value to the desired value and onwards, fitting $N$ such steps inside the box. Homogeneous submodularity gives $a_j-a_{j-1}\ge k(a_{j-1}-a_{j-2})$ for the successive costs. The cost of the **first** step is at most $L/N$ above the initial cost. First pick $N$ large and only then request the required relative accuracy in the harmonic sorting. This proves finite subadditivity up to any requested slack with explicitly bounded operations.

For a target with uniformly positive entries on a specified interval the local box can also be acquired from a single localized seed. Given two distinct rows, move through the seed by their group difference. The iterates exit its support after boundedly many steps by translation in time or rotation of the quaternion. Along that finite sequence one step reduces the value by a factor exceeding $64$ starting at a value greater than $a128^{-m}$ for a chosen initial lower bound $a$ and an exit bound $m$. The slack avoids an equality test for positivity. A minimum over competing rows gives an approximate indicator, sufficient for exact interpolation of values in $[1/16,3]$. These expensive vectors enter only the correction estimate. The low-cost approximation comes from the finite Neumann approximation on the fifteen coefficients of degree at most two, followed by translates of the seed. A second moment bound and a sum over the fixed rows give the required pointwise tolerance. The exact conclusion relies on costs actually living on the specified finite rows. Replacing a profile by one agreeing on a sample does not by itself control a kernel degree.

## Dedekind bands

The least common multiple test in Z controls the sum over prime ideal powers by taking logarithms. Removing powers and higher degrees costs at most $n\sqrt{x}\log x$. This solves the counting input but leaves the Mellin pairing. Its numerical evaluation uses the functional equation on the left side of a rectangle and the local count from Z on the right. The substitution for two intervals is
\[
 J_{AB}(x)/x=(\min(a^{-1},(cx)^{-1})-\max(b^{-1},(dx)^{-1}))_+ .
\]
A reversal here would use the wrong prime in separated bands. The gamma derivatives leave two finite integrals. On a diagonal short band the first gives $g(u)-g(v)-g(u-v)$ and the second $g(u)+g(v)-2g((u+v)/2)$ for $g(t)=t\log t$. These give independent numerical checks on the signs.

A direct interpolation at all ordinates in a finite list risks denominators involving their unknown separation and uncontrolled mass on the omitted tail. Instead the base interval $(1,3/2)$ has transform $(1-e^{-w\rho})/\rho$ with $w=\log(3/2)$. A geometric series in $e^{-w\rho}$ converges uniformly with ratio $\sqrt{2/3}$. Multiplying by $a^{-\rho}-b^{-\rho}$ yields a signed combination of translates for an arbitrary target band. Its total variation is uniformly bounded in the length of the geometric approximation.

To remove a negative unit translate, first approximate it by a narrow average of translates. On the two lists carrying the extra scalar $c$ take $c=-1/n$ with mass $n$. This supplies exactly the required negative coefficient there, even at a central Dedekind zero. On the first list add a nonnegative density of terms with $c=0$ to make the total equal to the negative bump plus a multiple of a fourth sinc power. The sinc term integrates to zero on that list by the rational zeta gap. It is important that the gap is only needed for ordinary zeta.

One isolated simultaneous phase return is insufficient to assign many small positive high-band weights. Instead put the first $L+1$ phase vectors in $M$ bins. When $L\ge2M$ there are at least $(L+1)^2/(4M)$ equal-bin pairs, each positive difference appearing at most $L+1$ times. This supplies a density of approximate returns at every large scale. In blocks $(A,8MA]$ it yields at least $A$ times at which to place dyadic multiplicities, each producing $b_i$ between $\eta/t_i$ and $3\eta/t_i$. The linear mass per block has a lower bound independent of its starting point. The quadratic cost is at most $3\eta$ times the total mass. This handles arbitrarily late times without estimates on gaps between ordinates. The output is checked by interval pairings computed from the Euler and gamma formula. The separate packet and merge estimates for geometric realizations remain open here.

## Two further finite checks

For the completed critical-line implication the Euler product omitted at the primes dividing $D$ must be restored before reflection. The local reciprocal polynomials are nonvanishing on $\Re z>-1/2$ in the shifted coordinate. Their product is bounded by $4^s$ on the positive side with $s$ omissions. In the reciprocal gamma product the linear terms cancel against the exponential and the remaining sum is bounded by $T^2$ for $|z|\le T$. The right-hand lower bound from the differential equation therefore transfers quantitatively to the completed function, and the functional equation gives the left half. This is a separate conditional consequence. In the rank comparison the coefficient $r$ is always attached directly to the incomplete central series, for which the removed factors are units at zero.

For the phase group exclusion one needs a square sum through one prescribed $X$. A full transformation law for an infinite Fourier series is stronger than necessary there. I considered bounding cusp transforms of the finite polynomial by the trivial coefficient estimate, but it only decays as $y^{-1/4}$ after slashing. To recover $1/y$, center a rectangle of width $N$ at the reduced point $w$. Integrate the slash transform against $(2\pi i/N)/(\exp(2\pi i(v-w)/N)-1)$. On the bottom side the kernel gives the needed factor $1/y$. On the top, raising the height to $(16X)^4+N+X$ lets the weak decay suffice. On the two sides only the difference over one period matters. A derivative bound for the polynomial controls it from a finite rational mesh. Approximate equality to one bounded lower-row representative finishes the estimate at the reduced point. The final Parseval integral can itself be replaced by a grid of one more point than the polynomial degree. The degree is chosen large enough to make these tests necessary consequences of the full transformation law, including at the small imaginary parts produced by the slash operation.

## Choosing one finite list in advance

The input coefficient determines the initial margin. At a trial the proposed geometric applications choose all lengths and endpoints before the lower coefficient tests are inspected. Thus each possible failure at index $i<r$ leads to the known inputs $(i,\tau/4)$. All paths, including partial paths, correspond to subsets of the original $j$ earlier indices. Listing at most $2^j$ nodes in advance removes a dependence of the geometric request list on the successful trial. It still matters that the short-test constants were chosen before this procedure.

The clipping proof for irrational interval endpoints needs a quantitative rounding argument for this finite use. On a combined diameter at most $X$ enclose both intervals outwards to tolerance $2^{-\lceil R_*^2\rceil}/(32M_X)$, where $R_*$ bounds the base radius and $M_X=2^{2(\lceil X\rceil+3)}$. Every overlap moves by at most twice this tolerance. Both correlations are bounded by two and each weight by two, so the error in their difference is at most the Gaussian tail allowance. The proof for rational intervals had a spare factor in the cell count, making the final constant unchanged.



