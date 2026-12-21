# Working notes on Chapter 3 of the rank paper

## The direction of the reduction

For a variable independent tuple of rational points, the role of Chapter 3 is to supply simultaneous restrictions and controlled arithmetic operations on the division grids. The interaction of the same system across choices of rows and columns is essential. Throughout these calculations I let the rank and the curve enter the starting precision. Fixing the degree of the division field before taking that precision would throw away the main uniformity issue.

I separated the local transfer problem from two later problems. The first of those is realizing compatible answers for the many competitors. The second is justifying that the chosen cuts specialize on the auxiliary lattices with the required intersection estimates. The separation makes it possible to prove several arithmetic estimates even when the existence of a compatible system remains open.

## Flat coordinates without a uniformization input

The period lattice argument needs only points obtained by finite algebraic operations. Near the origin choose the parameter $u=-x/y$ and integrate the invariant differential term by term to get $l$. Use a small domain $U$ defined by a lower cut on $|x|$. A smaller concentric parameter disk is contained in $U$. In the duplication quartic giving a half of $P$, the sum of the four abscissae is $4x(P)$. Some root has modulus at least that of $x(P)$. Choose the sign giving $P$. This is the ingredient needed to halve in $U$ using algebraic points only.

To get from elsewhere to $U$, moving the abscissa in short steps works if one can also control the ordinate change. The better sign has change at most the square root of the cubic change. A small affine change gives a point difference near the origin, but the slope formula with numerator $y_1+y_2$ degenerates near a root of the cubic. The other expression for the same slope has numerator $x_1^2+x_1x_2+x_2^2+A$ and denominator $y_1-y_2$. Near that root the numerator stays away from zero. A Bézout identity for the cubic and its derivative gives the uniform switch. Connecting to a fixed root also eliminates an ambiguity from the two sheets of the abscissa map.

A lift is a finite sum of logarithms of points of $U$. A period is such a lift of $O$. The difficult direction is that a small lift, which might arise by cancellation among arbitrarily many large summands, determines a small point. Halve all summands by a common power of two until their absolute sum fits in a small disk. Now add them and then double back, using the bound on the final lift. The intermediate sums in the forward direction have logarithms at most the small absolute sum. Those in the reverse direction have logarithms at most the final bound. This gives a period gap $c>0$. At bounded length $B$ all periods occur in the list $D l(T)$ with $T\in E[D]\cap U$, $D$ dyadic and $D>8B/a$, for $a$ a radius of the smaller disk. Halve by more than $D$ if necessary and stop doubling at $z/D$. The bound on $D$ is independent of the length of the original expression.

I first tried to select a shortest basis by exact comparisons. Equality of arbitrary archimedean logarithms is unavailable. For two periods of length at most $B$, use $M>16B/c$ and pigeonhole the first $M+1$ rational approximations to multiples of the parallel coefficient. If the real determinant is smaller than $c^2/(8M)$, an integral linear combination has length below $c$ and hence vanishes. This turns a test of nonzero determinant into a separated test. Two independent points of order two give two periods by doubling their lifts. Any integer relation can be divided by the common power of two and then by two once more to contradict independence in $E[2]$.

Choose a pair with determinant within a factor $1.01$ of the minimum on a slightly enlarged finite list. Independent unbiased rounding of both coordinates bounds the expected squared norm of a residual but allows a coefficient arbitrarily close to one. This would fail to give a strict enough determinant improvement. Round coordinates within $.05$ of an integer deterministically, use the two adjacent integers with prescribed mean on the others, and compute with accuracy $.001$. The residual coefficients are then at most $.97$ in absolute value. The bias contributes at most $(.102)^2$ to the squared norm in units of the longest basis vector squared. The variance contributes at most $1/2$. One of the four candidates has norm below the list cutoff and any nonzero residual would improve the chosen determinant. Hence the pair generates all periods. Torsion coordinates now come from rounding to the nearest multiple of $1/d$.

## Interpolation, then spatial localization

For a jet transfer on $G=E[d]$, the numerator line is represented by $H(z)=\sigma(b+dz)^j$. The divisor of the source grid is represented by $H_0(z)=\sigma(dz)^j$. Dividing by $H_0$ leaves a simple pairing twist. Multiplication by
\[
 K_\alpha(z-w)=\frac{\sigma(\alpha+z-w)}{\sigma(\alpha)\sigma(z-w)},
 \qquad \alpha=-jdb,
\]
makes the residue calculation scalar in $z$ with a constant target line. The residue at $w$ reads the required value of the section divided by $H_0(w)$. At a grid point only the first $j$ source coefficients enter. The sum of residues is elementary in the quadratic extension generated by $y$. The even differential comes from the abscissa line, and the odd differential cancels under negation.

A naive lower bound on the distance of $w$ to the source grid cannot hold for arbitrary algebraic $w$. Put $\eta=\|\sigma(\xi-w)\|$ at the source being expanded. At a finite place put $q=|d|_v$ and work on radius comparable to $\min(q,\eta)$. On this disk $d$ times the parameter has size $q|u|$ in the formal law. After multiplying by $u^j$ the required coefficient has order $j-1$. Including the target vanishing factor gives, up to the exceptional constant to power $j$,
\[
 q^{-j}\eta^{-1}\min(q,\eta)^{-(j-1)}\min(1,\eta)^j
       \le q^{-2j}.
\]
In the smallest distance range all powers of $\eta$ cancel. At infinity use $\min(1/d,\eta)$ in the radius and $\min(1,d\eta)^j$ in the target factor. This gives a bound throughout the curve with no analytic compactness argument.

A second failed shortcut would expand $s(w)/H(w)$ across a large square containing targets. There can be intervening poles. Instead remove $H_0(w)/H(w)$ and trivialize the remaining pairing in a fixed local chart common to every exterior column. Its analytic continuation through that square has uniform bounds as long as the exterior sources stay a few side lengths away. Taylor approximation to length $l$ therefore has geometric error. Reinsert the removed factor only on the small disks used to extract the target jets. In particular the approximating rank on that rectangle is $l$ independent of the number of target jets. The formal series version uses $kl$ because there are $k$ possible input degrees. This is the saving needed at large $j$.

Write $h=(j+k)\log(2d\,{\rm ord}(b)\,{\rm ord}(t))$, $N=jd^2$, and use cell side $L$ comparable to $A\sqrt{(\tau+h)/N}/\epsilon$. A single interior square per cell would leave too many boundary points. A uniform subdivision into $\epsilon^{-2}$ squares would save too little rank. Quarter only squares touching a fixed multiple of their own side length from the boundary and stop at mesh $\epsilon L/C$. The number accepted per cell is $O(1/\epsilon)$ by a geometric sum over boundary strips. Count the remaining boundary rows by rank. Taylor length $O(\tau+h)$ then gives an additional rank fraction $O(\epsilon/A^2)$. Increase the Taylor constant for inverse stability before increasing $A$.

The raw diagonal compression can be singular. Its small singular space has dimension at most the rank cost of deletion because on the complementary kernel the compression is close to the original invertible transfer. Raise the small singular values and use the inverse difference identity. For the formal transfer centered at zero, keep the compression as it is. Its constant coefficient is the identity. In the inverse coefficient of degree $i$ the products correspond to compositions of $i$, at most $2^i$, with sum of the orders plus number of factors at most $2i$. Applying one large bound for all coefficients before inversion could give a quadratic loss in the jet order.

## The field and the integer basis

An independent tuple of length $r$ and two generators of the torsion grid supply $r+2$ initial generators. Choose normalized frames for those generators and for pairwise sums. The cube identity supplies all other frames. Taking powers through $[s]$ reduces to rational normalized frames, unique up to sign. The factors in the degree bound are
\[
 [K_0:\mathbb Q] D^{2r}(DL)^4(2s^2)(s^2)^{(r+2)(r+3)/2}.
\]
The factor $2s^2$ allows the roots of unity needed for both signs. Taking a general normal closure of a field with this bound could introduce a factorial. Instead check stability of the constructed field under each embedding using the available torsion and all the frames. Outside the exceptional set inertia fixes the points by the unit linear coefficient of the formal law. The roots defining frames are units after choosing a local unit frame, and their orders are invertible at these places.

For the local discriminant calculation, the decomposition and inertia fixed fields replace completed field towers. Over the decomposition field there is only one prime in the extension above the specified prime. Its base has ramification and residue degrees one over the rational prime. Over the inertia field, powers of a uniformizer have distinct valuation classes modulo the relative ramification index. In the derivative of the uniformizer polynomial the nonzero terms again have distinct classes. The leading derivative term bounds the value from above by $e-1+e v_p(e)$, and the differences of conjugate roots bound it below by $e-1$. Comparison of the trace pairing modulo $p^a$ recovers the absolute result. Taking $a$ past the sum of all upper bounds suffices.

Ordinary exponential bounds in the field degree are not useful for the height costs. Successive shortest vectors in projected lattices give control of the orthogonal lengths from a harmonic sum. The last dual vector comes from the codifferent and controls the last upper endpoint. The first endpoint comes from the nonzero integer norm. Integer column subtraction one column at a time can still leave a large inverse. Bisection into two diagonal blocks followed by reducing the remaining rectangular block modulo the integers gives a factor bounded by $1+g$ in each direction per level. This accounts for the square logarithm in $g$.

## The split node over two

The original local question is about a tuple of character values indexed by inertia, so individual integrality of each value alone is much weaker than needed. On one residue component let $R$ be the horizontal valuation ring, $z_\sigma=\sigma\varpi/\tau\varpi$ and $S=R[z]$. The derivative calculation, after scaling by $(\tau\varpi)^{e-1}$, gives
\[
 2^{v_2(e)}R^e\subseteq S .
\]
A product of a horizontal scalar with a vertical element lies in $S$ whenever the total valuation is nonnegative. This follows term by term in the vertical powers basis. In particular quotients comparing horizontal and vertical coordinates of equal positive valuation are admissible. Arbitrary quotients of two elements of $S$ of equal coordinate valuations need not have this property.

The direct addition formula for $P-\sigma Y$ has unstable denominators if the two points reduce to the singular point. Interpolating the character on the nonsingular generic fiber could introduce denominators depending on $M$. The repair was to solve for the translating smooth point. Use the Deuring model and translate by the critical point. The two tangent slopes differ by a unit, giving coordinates $U,V$ with $UV=c_0$. Replace the constant temporarily by the product of two independent variables. Addition of a smooth point $Q$ acts by $U\mapsto UA$, $V\mapsto V/A$. The two divisibilities follow from the normalization on the two axes. If $t=y(Q)/x(Q)$ and $d_1,d_2$ are the slopes, the reduction of $A$ at the origin is
\[
               (t-d_2)/(t-d_1).
\]
The inversion here matters. On $V=0$ the point is near the slope $d_2$, so $U$ is a parameter at the pole of the multiplicative coordinate. This fractional linear function has unit derivative, also in the coordinate at infinity. Solve $A=U(P)/U(\sigma Y)$ in each local factor of $S/2^N S$. The right side belongs to the required local ring by the mixed product calculation. To identify the resulting smooth points with the actual differences, allow the valuation loss in the last translation over the fraction field. A chart nonzero on the specified pair bounds that loss effectively.

For a rational function $f$ transforming by the character, normalize numerator and denominator separately as integral polynomials of ordinate degree at most one. The special cubic is geometrically integral, so neither reduces to the zero function. Choose a smooth horizontal point $Z$ avoiding all the bad residues for $Z$ and for its finitely many translates. The ratio $f(Z+P-\sigma Y)/f(Z)$ then has a simultaneous integral computation on each local factor. Computing through $1+v_2(e)$ dyadic digits suffices by the conductor inclusion. This avoids needing any bound on the degree of the chosen rational function in the final conductor.

The local test uses the ring $(\mathbb Z/2^{16})[\omega]/(\omega^2+\omega+1)$ for $a=7,11,19,35$. The corresponding node constants have valuations $2,3,4,5$. For all intermediate valuations $i$ and nonzero residue units $u$, set $U=2^i u$ and $V=(c_0/2^i)/u$. Recover the affine coordinates and translate using the homogeneous third-intersection formula. Smooth points include three residue classes with four lifts each, one class at infinity. The tests check the product relation, both valuations and both linear multipliers. They detect exchanging the slopes in the displayed formula.

## Subdivision and local losses

Let $J$ be the smaller lattice, $U$ a cut and $P=\ker R$. The exact excess for the induced gain is the length of
\[
        (R(J)\cap R(U))/R(J\cap U).
\]
The two axes and the sum functional in dimension two give an excess of one despite surjectivity on both axes. Among the $16^3$ triples of subspaces $(P,U,J)$ in $\mathbb F_2^3$, 588 have positive excess. In that enumeration $R$ is quotient by $P$. This explains the need for a simultaneous incidence test.

The short-bar calculation has two errors. With absolute ramification $e_0$ in the fixed field and discretization $n$, the digit approximation on a bar of width $b$ is short by at most $Cb+1/n$. Repetition of each component $e_0$ times and joint detection give deficit at most $f e_0(Cb+1/n)b$ in units of the logarithmic radial width. Sum over widths no larger than $b_0$ with total at most $B$. On the radial variable the reference lattice is $(T')^{-k}H$. A piece of log width $\delta$ changes its suffix depth by at most $(k/n)\log(2)\delta/(e_0 a)$ plus two rounding errors. The preimage of the lower $J$ inside the reference lattice lies in the upper $J$ because the extra kernel is $(\beta/T')^k H$. Thus this part costs only the length between the bounding suffixes. These estimates require the stated inclusions for cuts in the projected digit rectangles.

I retained the row character denominator. With $Z={\rm End}(E[M])\oplus E[M]^r$, character projection costs $|Z|=M^{4+2r}$, and the thickened lift costs a factor two. Composing the two cleared directions costs $(2|Z|)^2$. It is enough to bound the kernel length of this scalar on the quotient. The resulting bar error contains $(4+2r)\log M/n$. It cannot be estimated with a constant independent of the rank before the scale has been chosen.

For an interval of proportion $f$, the direct comparison on the full system loses a factor $1/f$. First lower the thresholds to the greatest nondecreasing unit-step minorant and then round down in multiples of $b_*\le fm/(1+R_K)$. The lowered sequence has slack $b_*$, and restoring the old thresholds costs at most $2m/(1+R_K)$ in height. Comparing on the whole system first and using subdivision twice leaves normalized error $(\eta+2\rho)/f$ beyond the main constant. Cutting before constructing the character correction would require the multiplier to preserve both cuts.

## Internal lists and precision

At the interpolation levels $E_j=\exp((\log d)^j)$, the logarithm of the number of entries in a candidate block can be small even though the logarithm of the number of candidates is large. Integer search over matrices bounded at every embedding is finite by applying the inverse embedding matrix to each entry. This gives no license to evaluate the entire set of competitors simultaneously under a locality budget. A sufficient input is a fixed prescription of approximate answers with common realizations on each required pair. When the prescribed heights are multiplicatively accurate up to $E_{15}^{-1}$ and the true enlarged heights are at most $E_{13}^a$, the absolute error on each corrected height is at most $(E_{13}^a+1+d)/E_{15}$ including the index approximations. Multiply by the total variation of the weights. Pairwise realizability with answers allowed to change between pairs would not justify a maximum.

For bit interpolation there is a similar distinction between characteristic zero and torsion. In characteristic two, for $q=2$, $P(z)=z$, and a bit acting by one, the grid $0,1,2$ gives only one nonzero value. Therefore the claimed one-step estimate $2\,{\rm leak}(P(1))\le\sum_i {\rm leak}(P(i))$ fails for full source and zero target cuts even though the bit preserves the two cuts. The kernel of $q!$ on the target quotient must be budgeted. The mask proof avoids summing the errors for single branches by using the doubling recursion for constant prefix lengths and then binary digits of all the counts at once.

## Graph and score

A Euclidean graph may cost degree even for the identity. Its primitive vector on a line has length $\sqrt 2$ when the original one has length one. In a literal lattice computation the direct determinant inequality uses the image index and archimedean operator norm. For prescribed cut degrees I stated the graph loss separately. The rebate is a projection deficit, and an edge quotient contributes its full length only if its difference equation has the stated image. A forest of joint tests is onto by sequential lifting along the tree. A triangle of three identical one-dimensional quotient maps has three independent target slots and an image of dimension two. This is the obstruction to summing arbitrary local rebates.

With two disjoint bands, the example $I=(1,3/2)$ and $I'=11^2 I$ has contribution $(\log 11)/363$ for unit thickness. Keeping only the first power of the prime would give zero. The shell calculation uses $s=p^j r$, so the factor in the integrand is $p^{-k}$ for $j'=j+k$. The later gain normalization contributes the square roots and changes this to $p^{-k/2}$.

The final numerical bound uses one array $W_j$ on both sides. The exact lower expression is $2r e^{-r/b}N/(N+5)-rA_b-uN/(N+5)-v$. The explicit error $(2r^2+2r)/b+10r/N+u+v$ is convenient for varying $r$. No quantitative choice of $b,N$ can compensate for two different choices of the gain array. Existence of a common system that simultaneously supports the critical map, the prescribed answers, the local cuts and the optimizing flags remains the central missing step.
