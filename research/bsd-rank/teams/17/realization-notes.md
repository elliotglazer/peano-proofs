# Common restrictions and Frobenius motion

Supplement to [the first research notes](notes.md), accompanying the realization paper (`teams/17/realization.tex`).

## Separate the two cancellation problems

A four-term relation on the reduction of the elliptic curve cancels the raw permutations on the labelled grid. It does not force the lifted scalar gate product to be a scalar matrix. The surviving label in the formal group is exactly the point where an attempt to lift the whole identity from residue characteristic fails.

I used the normalized chord function
\[
 \rho(z,z';T)=l_{-z,-z'}(T)/v_{z+z'}(T).
\]
Its divisor is \([-z]+[-z']-[-z-z']-[0]\). For \(W=-b\) the correction for combining two shifts is
\[
 {\cal A}(s,z,z')=\rho(z,z';W+s)/\rho(z,z';W),
\]
and the correction for passing a dyadic factor from one coordinate to the other is
\[
 {\cal D}(s,z)={\cal A}(s,z,z)/{\cal A}(z,s,s).
\]
The commutation of multiplicative differences gives the doubling identity. A direct check also shows why the normalization at spectral zero is essential. Without it, an undetermined constant would remain in multiplying chord functions. That constant can depend on the spectral point if one combines shifts with the wrong argument held fixed.

The local computations work with nilpotent coefficients. Two points may even have identical reductions while remaining distinct. In the free local coordinate the equation of their chord is obtained by a divided difference of the cubic with a unit partial derivative. Merely intersecting the two point ideals cannot establish that the line restriction contains both factors in the presence of zero divisors. The quotient after removing the first linear factor must vanish at the second section. This gives exactly the divided difference condition.

The universal three-argument symmetry can be seen without any theta theory. Normalize the nonvertical tangent or secant through \(-z,-z'\) with numerator \(y+L_{z,z'}(x)\), where \(L\) is the affine equation through the positive points. After cancelling the vertical line, evaluation at \(s\) becomes a quotient of two alternating determinants in the three points. Comparing at the pole of the variable \(W\) fixes the constant. The identities extend by clearing the chart denominators on the universal cubic. At actual evaluation the auxiliary point is outside the subgroup containing every other residue argument, so none of the line values is zero in reduction. This avoids a separate generic denominator chosen anew for each grid.

For the normalized scalar at multiplier one take a product of chord functions with divisor \([M]^*([-X]-[0])\). The \(M^2\)-torsion grid already supplies every point needed to build the product. A preimage of \(-b\) under multiplication by \(M\) in its own odd order group fixes the frame. The resulting character, obtained by translating the product by \(M\)-torsion, is nondegenerate by the degree calculation on successive doublings. I use the large chord product only to define and identify the scalar. Charging its full size to leakage would make the result unusable. All leakage costs come from the small corrections above.

The highest degree in the small corrections is twelve. The apparent singularity of \(s=(s-b)+b\) at \(s=0\) disappears in the projective pair for \(x(s)\). In the affine addition variables \(d=x(s-b)-x(b)\), \(e=y(s-b)-y(b)\), if \(d\) is a nonunit then \(e\) must be a unit. The abscissa pair is \((e^2-d^2(x(s-b)+x(b)):d^2)\). Applying the homogeneous quartics for doubling gives a primitive pair even at infinity. Gradient coordinates for the tangent cost at most degree eight. I used a deliberately loose \(2^{20}\) multiplier allowing all eight line evaluations and a coefficient error for every monomial.

For the residual formal point, write \(y=c\alpha\), \(z=M\alpha+t_0\), \(ct_0=0\). The total ordinary point is vertical and the formal inverse is unique, so the substitution matrix on the formal coordinate really is a vertical spectator. A shift \(u(t)\) with constant term in \(pO_v\) need not preserve the ideal \((t^K)\). The first \(K-e\) rows of substitution through \(e\) digits are enough. Discarded powers cannot reappear in those rows. The finite error in relative length is at most \(\min(1,e/K)\).

For arbitrary packed shifts this argument cannot be carried through inside one formal coordinate. A table may depend on that coordinate. Instead I average the constant-table statements by exchanging entries on one binary digit at a time. Swapping blocks of two copies has directed loss represented by a single image of the digit projector modulo the original cut. Two exchanges per digit and a final permutation give the explicit logarithmic error, with no formal length factor.

## Quantitative probes on quotients

The full binomial evaluation need not be unimodular at a retained prime. I first change the polynomial basis over the field. Lower-degree terms only weaken the threshold, so normalized Newton columns have precisely the same rational masked span. Their evaluation matrix is integrally invertible. This identifies the saturated lattice simultaneously at all the prescribed bars.

The next issue is intersection with a row cut after moving by the inverse row permutations. In a single layer, if \(q\) coefficient columns are active and \(r\) rows are excluded, the field contribution to the kernel is \((q-r)_+\). Over the digit ring there is an extra quotient length. Select the first \(\min(q,r)\) columns and as many excluded rows. The minor valuation is the number of collisions modulo each power of \(p\) in the selected rows minus the corresponding count for the normalized Newton pivots. For rows in a union of \(b\) intervals the collision excess is at most \(b\min(q,r)/2\) at each power, from the maximum class count and the square lower bound for the pivot counts. For arbitrary rows the span bound divided by \(p-1\) often suffices at the moving primes.

There is a useful monotonicity argument for a further quotient with layers \(T_i/T_{i+1}\). Passing to the associated graded of the image gives the lower bound on the image length, but not the upper bound. The numbers \(q_i\) of active columns increase and the numbers \(r_i\) of target rows decrease. Split at their crossing. Charge the source above the crossing, then the remaining target below it. This gives the desired sum of the layer minima. Hence there is a two-sided bound even without a direct decomposition of the original module into its layers. For \(T=S/X^H\) the effective thickness of a nonzero layer is \(H/\min(m,H)\). This distinction matters on short bars.

A concrete strict change already occurs on nodes \(0,1,p\) with two active columns and excluded rows \(0,p\). The first two Newton columns are \(1,x\) up to a unit change. A linear polynomial vanishing on both excluded rows is identically zero over the field. Modulo \(p^e\) its slope can be any multiple of \(p^{e-1}\), producing one extra length unit. Thus a field sorting identity alone cannot be substituted on a bar.

## A common nonconstant model

Use regular shear lanes \(H\in\operatorname{Mat}_2(\mathbb Z/M)\). A coordinate score constant on every marker and spectator copy makes the multiplier part preserve the cuts. Motion is then literal translation of \(H\). A linear score on a finite circle has a large jump across the wrap. In second moment the rare wrap may dominate the entire displacement. The triangular score
\[
 f(t)=-A+\frac{4A}{M}\min(t,M-t)
\]
has bounded slopes on both halves. All listed observations agree simultaneously with linear changes except near the two corners. Even there the changes have the same absolute bound. The common sign is harmless for a centrally symmetric law, and cannot simply be omitted for an asymmetric one.

At a chain starting in branch \(\sigma_0\) the branch at position \(j\) is \(\sigma_j=\Phi^{-j}\sigma_0\). The score coordinate \(\chi(\sigma_0 H)\) changes by \(\chi(\Phi^j)\) per step. If \(\chi(I)=d_0\), \(\chi(\Phi)=d_1\), all powers read the same two initial velocities. To solve for \(\chi\), use \(H_{11},H_{12},H_{21},H_{22}-H_{11}\) as coordinates. The greatest common dyadic divisor of the three off-scalar coordinates of \(\Phi\) costs at most \(\sqrt{|a_p^2-4p|}\). Round to this divisor and assign a unit on a spare coefficient to get a uniform phase.

A common rational lift can be chosen across all the specified primes and places by a matrix congruent to the desired permutation at each place. The determinant is then nonzero, and saturation preserves the reductions. Doing just this does not control the action on the field. The additional matching of increments repairs the problem. Two phase maps with equal increment send each translation orbit onto an identical type of coset. Match the orbits by coset and then match starting phases. The resulting permutation commutes with translation. Lifting equal tuples of entries by the same rule preserves this commutation over the field. Since zero tuples lift to zero, one pays at most the number of prescribed places in each absolute row sum, independently of the dimension.

For near increments with disjoint integer histograms, break all the orbits at the same cyclic offsets. An extra passive base coordinate makes the phase at the start of a block uniform. Matching these starting phases costs the increment error times block length. A common interior of the offsets still intertwines the whole finite list of translations. Here it is essential that the same boundary offsets work at every place before lifting. A separate exceptional set per place could exhaust the entire space.

## Integer histograms and normal tests

For a local chain use the integer points in the ellipse
\[
 x^2+(y-a_px/2)^2/(p-a_p^2/4)\le R^2 .
\]
This is exactly a disk in the two physical velocity coordinates. Projection onto \((A_j x+B_j y)/g_j\), for \(T^j=A_j+B_jT\) in the Frobenius algebra, has primitive integer fibers. Completing the square gives one interval on each fiber. The count there differs from interval length by at most one. Comparing both the ellipse and the reference disk to their semicircle widths gives the total variation bound.

Forcing a common integer mesh at all primes fails already at trace zero. The second increment is \(-p d_0\), divisible by \(p\) irrespective of the first two increments. More generally \(g_j=\gcd(A_j,B_j)\) divides a power of \(p\) since the norm of the coefficient pair is \(p^j\). Mixing the integer step over a box of prime powers ensures that multiplication by \(g_j\) only shifts an exponent box by \(v_p(g_j)\). The unmatched fraction is at most the shift divided by the box width. At an ordinary prime \(B_j\equiv a_p^{j-1}\) modulo \(p\), so no box is needed for that prime.

Uniform disks of squared radius \(2t\) mixed against \(t e^{-t}\,dt\) give the standard two-dimensional normal by direct integration. I approximate by finitely many rational weights and then compare a uniform lattice point to a uniform point of its fundamental cell. The only lost area is in an annulus of width twice the cell radius. This gives explicit errors for a finite family of hinges, powers through six and clipping tests before the score and matching errors. The general rank argument does not entitle us to assume an arbitrary recovered law is jointly normal.

## Prices and a real obstruction

For all good primes a common trace score \(f(d\operatorname{tr}(\sigma H))\) on the high atom gives increment \(2d\) at the high end and \(t_{p,j} d\) after a shift of \(j\) Frobenius powers. Thus the velocity of the transported argument is multiplied by \(\cos(j\theta_p)\). This is adequate at the narrow positive endpoint for the omitted directions with small normalized shifts. It is inadequate at a general prescribed test prime with nontrivial angle. For lower atoms incident to only one prime, the local increments have the same histogram at every place above that prime. The equivariant lift imposes them globally at zero loss of repetitions.

Under the incremental width rule the scaled price of a lower lift at depth \(e_p\) is bounded by the basis cost and \(\sum e_p\log p/(n\lambda)\). The ratio \(\nu/\mu\) of horizontal to ordinary length matters here. An apparent gain of a factor \(u\) from the multiplier in the remote minimum disappears against the horizontal length. For sparse incidence and \(e_p/n\le4\lambda^2\) the cost from each prime is at most \(4\lambda\log p\). The angular mass bound does not ensure sparse incidence. In fact a Plücker coordinate outside a prescribed local coordinate plane loses at least \(e_p\) digits per row outside the plane. Summing local losses gives a lower bound for systems of incompatible coordinate planes, independent of the lifting method.

The construction deliberately repeats the entire marker coordinate. Invertible basic tests therefore fix it. For \(a_l,\tau>0\) the expression \(a_l e^{-z}+z^2/(6\tau)\) is at least \(\min(a_l/e,1/(6\tau))\) by splitting at \(|z|=1\). With \(Z=Y\) this contradicts the required positive lower bound at sufficiently small slack. Thus this explicit wave family cannot supply the calibrated Chapter 4 flags. The cancellation theorem is independent of that example, and is available for nontrivial marker flags if their finite leakage bounds can be supplied.

## Finite checks

The finite-field test uses the curve \(y^2=x^3-x\) over the field of 73 elements with a full 4-grid and an auxiliary point of order five. This tests the chord and scalar identities on a subgroup avoiding the auxiliary point. The substitution test uses sample polynomial substitutions with constant term divisible by the residue prime. The probe test also includes dyadic and triadic digit modules because the module estimate does not depend on the good-prime restriction used for the cubic.

*Editorial omission of the program in original lines 83–283.*
