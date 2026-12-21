# Working notes on the two-wall degree and the joint tape comparison

These notes accompany `teams/14/degree.tex`, `teams/14/grids.tex` and the small exact tests in `teams/14/degree-check.py`. The author review (`teams/14/degree-review.md`) records the derivation checked, dependencies and open uses.

## The limit object is easy to name in the wrong way

One tempting definition gives a numerical rank class its derivative by selecting a preferred presentation. It fails even in one variable. Give the full ray width \(2/(1+x/2)\) and multiply length by \(1+x/2\). At \(x=0\) the two images of the pencil of increment one span the ray, so their sum represents the full class. On the positive side the intersection has vanished. The scaled length of the sum is \(2-x\), while the scaled length of the full ray stays two. Any derivative table that identifies those two formulas from the start loses a unit in that comparison.

I found it useful to keep three different objects throughout.

* A presentation retains the kernel witnesses, the entire sequence of stabilizations and the original finite offset labels. Its derivative is modular on this syntax.
* An optimum of bounded objective is approximated by a sequence of codes. The midpoint test controls its rank metric, even when there is no maximizer among the codes.
* A maximal degree of a specified Cauchy family gives a bound in a whole neighborhood of that family. This latter uniformity is what controls competitors arising only after a call height was chosen.

The last implication needs a matrix estimate. The proximal value near \(tI\) supplies it. Use \(t(I-[y]/2)\) as the lower test for a unit vector \(y\) and a \(t^2\)-optimal term at \(tI\). The error after division by \(t/2\) is \(2t+O(\rho/t)\), besides the Euler correction of order \(t\). This ordering of \(t\) and the neighborhood radius avoids a compactness argument about an entire completed lattice. For a chain one can sort approximate cuts and charge the losses to upper bounds at the intended meets and joins.

## Why the two endpoint maps are necessary

The rank comparison after a small shift has a one-sided derivative estimate that survives changes of presentation. A naive second differentiation of this estimate need not be valid. In the spectator construction the same final inclusion is obtained twice.

1. Keep the target spectator shear zero. The same formula for its image now lives at both target endpoints, which permits raising the optimizer on that cut.
2. Put \(D_+=D+[y]/L\) and start with a decoupled source of multiplier \(L_*=L+y^tD^{-1}y\). The vector \(z=D_+^{-1}y/L\) gives \(1/L_*=1/L-z^tD_+z\). A source shear now has exactly the prescribed final inverse. Its initial preimages are the original flags, so the moment estimates at the final injection have an identified initial value.

The \(N\) copies only require a pencil at one fixed thickness \(1/(N-1)\) for this comparison. There is no assertion of uniform boundedness of \(N\) as the optimizing formulas vary. The transport constants instead use the finitely many original lane slopes. The comparison of auxiliary preimages uses their own almost-optimal input at zero and upper and lower difference quotients, so a large center in a stabilizing presentation does not force a new global bound on derivatives.

A more subtle remainder appears in the tilt. For the initial mass tested by \(\psi\), the expansion has an error \(o(s)\) but the desired finite difference divides by \(s^2\). Pointwise substitution is insufficient. For each function in the finite partition, use one displacement
\[
        \tau_\psi=(-sD b_\psi,s^2 b_\psi^t D b_\psi)
\]
and average at all sums of multiples with coefficients below \(\lfloor\zeta/s\rfloor\). Count coinciding sums separately. Each difference then sees two boundary faces, giving a total error at most \(2\sup|o(s)|/(\lfloor\zeta/s\rfloor s^2)\) per function. This tends to zero at fixed \(\zeta\). The remaining expressions are polynomial in the shifted argument. The subsequent limit in \(\zeta\) is elementary.

## The number of charges is an arithmetic variable

A proof by induction on a sequence of changing second-order constructions would be insufficient. The useful predicate here says that for every finite cap there is a bad chain from the original presentation syntax. The bad chains must have a common number of steps, positive lower bounds on step masses, two-sided bounds on their uncharged endpoint matrices and one fixed strict deficit. The chains themselves may change with the cap. The order of the energy in a profile is
\[
      \sup_K\lim_j S_K(A_j).
\]
Trying to extract the limits of uncapped energies first loses the finite witness for a bad profile. Near-optimal evaluations of the scalar calls and the two-sided endpoint controls suffice for each fixed cap.

For a change of Lorentz direction the old profile is refined by a finite mesh of calls. The subinterval calls add to the old call in the limit. For any strike one takes the full intervals to its left, a possible partial interval containing it, and the empty intervals to its right. A competitor in any of the other intervals is bounded by comparing to the appropriate endpoint at the retained strike. If ranks coalesce at the outer endpoints the complementary strike inequality is missing. Finite old energy supplies it by testing arbitrarily large constant scores on the vanishing end. This is why the positive-definite finite-energy condition was retained explicitly.

Writing \(r\) for each new mean minus its parent mean, the score \(s=(q\cdot r)/(q\cdot p)\) orders the steps. The square of \(r-sp\) is nonpositive because it is orthogonal to the future unit \(q\). Therefore the increase in half the sum of the Lorentz squares is paid by the old centered objective evaluated on those very scores. With a last charge parallel to \(q\), the mean correction in the bad-chain predicate is invariant. The actual increase in the objective comes from summing the old competitor with the projected charging flag. A strict failure now gives one for a shorter list with new numerical witnesses. Null charges can be perturbed to timelike ones before shortening the list.

The auxiliary ignored coordinate in the last step is important. Charging that coordinate changes the optimizer of a lifted rank-one probe without changing the degrees on the old coordinates. This converts the charged lower bound into the original inequality with general positive matrix increments.

## Comparing the two laws

The two frame maps tested at \((v,v)\) and \((v,-v)\) have zero self correction, even for distinct vectors in one block, since their within-block \(J\) pairing vanishes. The cross pairing is \(2v\cdot w\). Thus the covariance change is \(4\alpha(v\cdot w)^2\). The labels on the chain are reconstructed by taking finitely many means of projected lane flags and polarizing them. Taking the mean of an arbitrary projected flag separately for every vector would give no exact quadratic label.

The available scalar comparisons are directed. I used positive combinations of rank-one probes and interpolation at the integers from zero to the moment order. This extracts signed mixed monomials by coefficients, without asking for a negative probe. A direct polynomial approximation to the determinant on a large cube could have a very large uncontrolled tail outside it. Instead, compare finitely many characters by short Taylor advances, requesting the orders recursively backward from the terminal accuracy. A periodic cutoff of the test function has a finite positive trigonometric approximation by averaging translates of powers of the cosine kernel. This keeps the tail control at the prescribed polynomial growth order. The Gram denominator must be included when tangent bases are rational and oblique.

For selection it is crucial that kernel expectations be compared on the full list at the same actual width. Subtracting the expected size of the witness-only kernel on both sides of a one-sided comparison can reverse the desired ordering. On the score calculation I checked both the upper and lower signs through the four subspaces. The lower comparison removes one copy of the full intersection from the three evident solution subspaces. The upper comparison uses a projection modulo the first-pair intersection and two finite kernels which retain the decomposition variables. The correction to the score from the mixed determinant derivative has sign opposite to the correction in the baseline. Its coefficient is \(399/484\), leaving a positive margin even after the first-pair penalty.

## One joint section test in place of separate image losses

The original route imposes only the high comparator when counting the sections at threshold \(x\). Bad images at individual low slots are then charged by separate directed ranks. A single direction can give a nonzero projection to all of them. Trying to bound each bad projection by an annihilating matrix also puts a size requirement on the equations for the last cut of every pencil.

The useful change is to intersect the testing sections with the inverse images of every low comparator at that same \(x\) from the beginning. In a sweep the tested section space starts at the joint inverse image and ends at zero. Its global loss still maps to the same high comparator quotient. Its tightening loss is now bounded inside the required low comparator exactly, by construction. The only change is the initial count. Relative to the old cost, one pays the joint image of the high test in the sum of the low quotients. The active subset version of this argument pays the expected joint image on a random subset. For one-dimensional identical evaluations with zero low comparator, that cost is \(1-\prod_i(1-p_i)\), while the separate cost was \(\sum_i p_i\). The improvement can be arbitrarily large in ratio.

The price calculation under both signs of the pencil survives this modification. The row carries simultaneous lifts to upper-sign lifts. Its kernel sees exactly the simultaneous lower-sign lifts in the column. The width comparison does lose equality on the last endpoint. The chord bound actually subtracts the final deficit with nonnegative weight, so high injectivity already gives the correct sign. For the quadratic comparison the sum of the two pulled-back flags sits inside the joint pullback of the sums. The separate high center term cancels if its unchanged low cuts contain every evaluated high preimage.

For numerical coefficient flags, the stronger argument only groups independent columns by the width that remains after paying for each column. Each group acts on a shorter prefix. The simultaneous section arrow from their direct sum is injective by a single high-band rank test of the grouped matrix. Its output already lies in every low comparator. The loss is bounded by the normalized sum of the column costs and an arbitrarily small binning error. The restriction on the maximum cost of a column disappears because a column too expensive for the width contributes zero.

The two-entry row and column give a further determinant cancellation on the actual coefficient subspaces. The upper-sign image costs the row norm times its own dimension in the logarithmic inequality. The orthogonally projected input lattice divides by the covolume of the full lattice in the row kernel. That kernel is the column of the lower-sign subspace. Its covolume comes with the opposite sign. Bounding the saturation index there by \(c^{2\dim R^-}\) and using the larger spectral value at each embedding leaves the difference of the upper and lower dimensions. This difference is twice the displacement. The proof thus uses a lower volume estimate only on the column of that particular lower-sign subspace. A determinant estimate on the full ambient column with no control on individual restrictions would not yield the result.

The application has an important boundary. If all base flags and inserted operations really are these common coefficient flags, the joint section bound is available without any further determinant loss from the equation bases. However the same field columns may give very small upper prices even when the movement has no useful low gain. In the binary model distinct ratios can turn the upper lines into full planes and the lower intersections into zero. All the leaves then have small Fourier columns. Their combined price can vanish. There is still no computation of the signed low chain heights on the optimizer's actual returns from this fact. A successful use of the construction must verify those heights and the crossing and moment charges on these same leaves, or supply the corresponding tests of the more general simultaneous pencil.
