# High-station pricing and the first-prime row

These are the working notes for `teams/11/weak-high.tex`. They continue the fixed-sign test in `teams/11/weak-initial.tex`.

## The direction of the inequality

I first tried to use an auxiliary prime to carry all the high cuts. The one-bar correction of **b28:plone** is tailored to an upper bound for the corrected degree. Here the high cut is dual, with primal annihilator X. The determinant argument consumes d(V) − d(X). If L denotes the scalar coefficient of the raw width and v = W + w, subtracting the wide contribution gives

$$
 d_v(V)-d_v(X)-W(L(V)-L(X))
   =D(V)-D(X)+W\delta_X-\Delta_X .
$$

The last two errors can both vanish on an arbitrarily expensive quotient. In a unit square take X spanned by (1,N), with N divisible by every tested prime power. Its generic saturation has degree loss log(1 + N²)/2, but its full projection length and all named reductions agree with the axis. The scalar tests are blind to this loss. This rules out extracting the missing sign from the scalar cap. A second difference on reserves has the same issue with the unshifted intercept. Under the extra unshifted upper test a crude polarization works. The exact mixed Hessian is unnecessary for an upper bound with a fixed constant. For l column shifts, subtracting the values on differences from l times the sum on the columns gives exactly the value on the sum. That is **b11s:reserve**.

The two-site construction **b11q:points** had the opposite problem. Its costs already contain the signed sum being estimated. I set it aside. All positive price arguments below use the measurements at the individual stations.

## Unprojected equations

A vertical equation from mass m with width allowance s can be imposed before projection to the output slot. Its kernel costs zero and is contained in the desired kernel. The missed directions embed in the generic kernel at m + s. Each output coefficient therefore costs at most ps at distance penalty p, or one full price of the wider output. Choosing the better bound on each separate block matters. Fixed section graphs have s approaching zero after fixing all the ranks and tolerances. The packet grids instead need a uniform bound at all penalties per unit of their own rank.

The ordinary height version uses one short independent equation list, binning rows by log size. At total L in normalized units and step h, the rounded total is at most L + 2hr, and dropping allowances above S loses at most (L + hr)/S in coefficient rank. The dropped rows need no matrices with a width depending on the moving digit index. This gives a finite common list, also for the stacks comparing different truncations.

On the horizontal side the ordinary scale is the square level of the passive factor. Scaling its log cost by the high vertical frequency would destroy the bound. For a prefix I used the image of the vanishing multiplier and a column wedge. At a fixed translation order the deck projectors are finite averages of isometries in the pullback basis, with coordinate loss tending to zero in those units.

## A signed pencil on split vertices

The degree-four pencil was chosen to simplify the two signs. Write P = Y/20, Q = R/20. The positive step is 4[P + ε Q]. Its opposite kernel is a column from that amount below the center. Cover this source by a row at the opposite sign. The composite now begins and ends on split widths since the two steps sum to 8[P] + 8[Q]. The addition formula gives G₊G₋ = (X − Z)²J. Multiplying the composite by (X − Z)⁴ identifies the lines. On the diagonals this is a section identity, with no inversion of X − Z in a reduced module. Every entry uses only the eight pole monomials through order eight separately on each axis. Thus sixteen one-axis graphs, with at most 512 occurrences in the elementary calculation, suffice. A bound for an independently chosen pencil of the same rank would be insufficient.

Three ways to price these graphs arose.

* Literal section actions use the two ordinary matrix scales above. A representative of a positive primitive formula can remain a relation after approximation. No bottleneck involving the heights of an inverse basis occurs.
* In the diagonal transfer the two correction products restrict to the same residual width. Use their single equality on actual representatives. Rank losses are small by the determinant perturbation, and all arrows in the neutral formula are free. First fix outer arities, allowed errors and diagonal widths, then take inner approximations finer than the reciprocal of their total multiplicity. This is a finite implication about those actual tape presentations. It does not construct the original minimizing tensor table.
* A new way of recovering the price works when the column is clear after adjoining an auxiliary interval. The section action itself may mix the coordinates of this interval. The image must be identified on the same diagram.

## Why the common coefficient can cancel

The first attempt to subtract the whole degree of a repeated coefficient G left an unknown contribution from the kernel of the column. On a controlled G there is a way around it. Use the first positive put at a rational mesh value s. Its predecessor a has zero put. The quotient Q by an optimizer at s has positive rank and all slopes at most s. Every source quotient has slopes at least a by convolution with the neutral tape. A single tilt on the target tape by the proposed cut F gives

$$
 d_n(Z)\le s|Z|-|Q|c_p(F)+p\operatorname{dist}(Z,F\otimes Q).
$$

This is valid for a generic F without a cutoff. The lower strip in the second cylinder has an exact product degree by its own cutoff. The remaining width s − a can be made arbitrarily small. The evaluation of the remaining quotient costs at most the whole slot bound times the rank of Q. In the exact repetition case the final estimate is independent of the mass of this bottom quotient. Approximate data require the errors divided by that mass. There is no uniform lower estimate for this mass before the table is fixed.

On an arbitrary G with both endpoint costs bounded, one can instead identify both kernel and image on a repeated factor. For exact identifications the product-grid argument cancels the common d(G) by the equality of the two coefficients. For noisy identifications a generic rank error multiplied by the last pressure index seemed circular, since that index could itself depend on the new cuts. The crucial estimate is **b11s:detect**. In the second cylinder use scores 8j, 0, −8j on the strips of G, and dominate its scored call by the numerical law on those three scores using only nonpositive degree. This leaves

$$
 |G|c_j(F)\le c_n(\widetilde Z)+j\operatorname{dist}(Z,F\otimes G)
 \quad(n\ge32j).
$$

The costs of the two actual preimages add to at most 12RB plus column loss. Consequently all the new cost bounds needed through a prescribed search length N follow from rank error less than 1/N. Compute N using that bound before asking for the copy test. The search uses no later increments of the new costs. In a section graph calculation the first coordinate is already generically invertible, so the source kernel is zero. This is the reason for the single graph test in **b11s:graphcopy**.

For a literal finite coordinate factor, agreement after replacing it by an independent copy can itself be tested in rank. Filter only the second copy by coordinates. The grades on one side are identical copies of the given cut, and on the other side are repeated coordinate grades. Summed distances of associated grades cannot exceed the original distance. Choose one coordinate for the weighted list. This proof needs an actual flag with identity grades.

## One high trial

To avoid angular approximation on the upper side I tried to synthesize a response linear in the fresh reading. The two observed signs have conditional values w(B ± r·v). Inverting w directly would require an increasing weight in age, while inexpensive masks give prefixes. The correction is to put the constant maximum C on the desired sign and D = C − 1/w on its opposite. Then D decreases to zero and the signed coefficient is exactly one. The surplus scalar is 2eB(1 − α)/(b − e). Reduce the coefficient on the free prefix mixture by the same amount. All the new weights are positive. The result divided by 2R is

$$
       (R-\alpha+r\cdot v)/(2R),\qquad R=2^{30}.
$$

Each time dependence has at most two upper intervals on the fixed piece. Layering makes a finite lottery with bounded expected price. Only the unsigned high reading enters the mean moment. There is no high unit-vector assumption or joint law of two high successes.

For the first-prime row, match the low direction to its local label and decrease to a common low age. At this age the high lottery has unsigned sum P and signed vector U. Sign symmetry leaves one weighted radial sum after the coupling. The required sign is an upper bound on that radial sum, since the low-to-high density is 1 − ξ q·r. The coefficient of β after normalizing by the two scalar fractions is √2 divided by 2^42. This is small but fixed. The odd valuation obstruction to rational cancellation in the residue argument is unchanged.

A genuine restricted diagram inside the intersection gives a lower bound by lifting its simultaneous witnesses. Computing on grades alone gives the reverse inequality in general. On a two-dimensional filtered space two different lifts of the same quotient line can have zero intersection. The remaining radial test is on the actual restrictions. A point count identifying β does not furnish it on arbitrary coefficient cuts.

## Common local receiver

The unphased scalar crossing gives a joint receiver at one sufficiently large width. Use both prefix images, with heights a and b, against the descending height (a + b − s/F)₊. Their two integrated heights less the height of the common container give exactly Fab. Only projections on the low side need to preserve this shared intersection. For k parts it suffices to check the binary group projections, losing at most the sum of the deficiencies weighted by powers of two. A simultaneous integral splitting incurs no loss.

With constant rational coefficient masks the residual excess at p is an elementary-divisor sum. Each nonzero divisor of the addition matrix contributes the minimum of its valuation and the exponent of each scalar cyclic summand. The total weighted excess is bounded by the covolume defect of the fixed pair of coefficient subspaces. Outside that index support only the generic intersection fraction remains. This helps distinguish a genuine moving action on the shared register from a family specified solely by its unchanged generic dimensions.
