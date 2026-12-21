# Research notes on the point comparison

## Why I changed the entrance to U

The round sum in R 1748–1792 is fine. If the row and column measurements use the same totals, then the column factor is exactly N+5. The layout can already be the minimizer in b28:ccomparison. Moving from a universal layout statement to that minimizer still leaves the common point and pressure comparison. I tried to isolate what can actually be added across different representatives. Let the row totals be R and the column totals be C_j. The cost for changing representatives is

\[
                 \frac{N}{N+5}(R-\sum C_j)_+ .
\]

This term needs a bound even if one has separate optimal choices. The example with R=2r, C_j=Q=0 shows the danger. Together with separately averaged errors this gave b25:roundaverage. It is a sufficient averaged form of the old comparison and does not construct its gain array.

The more useful escape was to compare the actual quotient mask at a positive rational excess over its mass. For a mixed section, one lower sum of squares moves a full split evaluation into the mixed one. A different upper sum moves to a split evaluation where the old ordinary local rows are accessible. The upper sum of squares only needs to control the kernel of the evaluation. In particular a loss proportional to its rank can be made small. The formulation in b18:dkernel captures this observation. No source rank is held fixed when moving between the two split widths. The domain of the smaller split source must still lie strictly above the marker boundary.

## Removing a semistability test

Let the upper horizontal factor, after fixing the step parameter at one, be B, with base rank b. The upper pure vertical object is a neutral sum of rank w+u. Compose all paired columns on the r steps. Its restriction embeds the kernel into 2^r copies. The maximum contribution at a cutoff c is

\[
 c(w-\mu)+2^r(w+u)H(B,-c)/b .
\]

Only the tail is multiplied by the number of copies. Choose c using w ≤ μ+1 and all upper factors on the finite list. Then choose δ and use every rational w in (μ+δ/2,μ+δ). Finally choose the lower step L with L² Σ g_i < δ/4. No knowledge of an optimal w is necessary. This is b25:tailgap.

For bounding the degree polynomial at an arbitrary mixed amplitude t, use lower and upper steps with one fixed vertical contribution L² and signed horizontal contributions ±(t/L)². The positive call of the backward shift and the negative call of the forward shift are bounded by their zero-width values. Their total degrees are known quadratic functions of t. Consequently both missing calls are O(1+t²). The quotient of the lower sum and subobject of the upper sum bound the degree polynomial from both sides. This also dispenses with semistability at nonzero linked widths in b25:unknowngram. Finite first moments on a common horizontal family and convolution with neutral factors remain necessary. A new unrelated horizontal family chosen after seeing w does not support the cutoff choice.

## Why literal integer rows were a concern

The first comparison has actual ordinary coefficient rows. The residual restriction built from frames has specified cuts, projections, local contacts, and prices of its own. In teams/20/frames.tex the construction of b20f:tape uses matched partial sums of quotients. It is insufficient to cite the first coefficient matrices for arbitrary growing ordinary integer actions on this second set of quotients. A proof that the requested actions actually descend could rescue such an argument. I use the new interval presentation instead. I am not asserting an impossibility theorem for an alternative construction.

At the labeled point [k]P the Taylor ideal is rational. Across the Frobenius colors the label is literally fixed. This gives the one-height comparison for a vertical packet at any fixed proper depth. Intersect with the angular cap on the old tape. The preimage of the graph of a vertical section f on these quotients consists of x in A, x' in A', x'-fx in L'. This uses exactly the old neutral graph and the two moving endpoints. A full packet comparison alone neither bounds the price of an arbitrary angular prefix nor makes it regular. Use the ramp estimates at the identity and the translation degree law. Defect on any piece of the critical generic isomorphism is at most the whole defect. The preceding prefix price on translation is bounded by minus the translated preimage degree plus the full slot degree. This is enough at the small age scale.

## Mixed calculations in actual horizontal coordinates

The original argument at R 54243 makes the whole mixed kernel a code in neutral horizontal coordinates. For point lines that is an unnecessarily strong requirement. For an expression Σ Φ_a tensor M_a, keep M_a in its actual horizontal factor. Use vertical graph preimages for Φ_a. A prefix representative x of the kernel admits witnesses in its own prefix. A graded kernel element therefore satisfies the equations of the kernel on grades. The converse direction can fail individually. The exact total kernel rank on the translated coefficients times the slot rank equals the whole kernel rank on the induced bundle. This turns the one directed comparison into a two-sided integrated estimate with twice the error. The comparison is b25:gradedkernel.

One must have this equality at the coefficient index before choosing a tilt. Knowing a rank limit with an unknown speed would incur an unknown tilt times the rank discrepancy. Split ranks are exact in the point packet presentation. The finite extension supplies generic mixed pencils there. Rank is nondecreasing on positive increments, since an affine forward progression cannot turn negative. The mixed argument fits between equal-rank split diagonals on both sides, using the unrestricted horizontal width. One can freeze the needed horizontal factor before testing all positive forward rays. It is unnecessary to suppose the whole preimage has neutral horizontal graphs. For the ordinary convolution version use recovery on the actual signed kernels before claiming a uniform lower estimate on the numerical quadrature labels.

I first considered transposing both point rows and the section tape to realize a negative dual shift. This risked reversing the finite marker margin and the probe order. A primal quotient at the critical width is cleaner. Its shift before compensation is positive. The auxiliary common adjustment can absorb an arbitrarily negative preliminary shift, including all lower endpoints and pencil image representatives, without requiring a good tail on the original presentation.

## Order and strictness

The original marker span for u is (B_i+ρ_i² u)/k². The signed entries need a fixed negative reach but no unbounded negative reach. The target degree differential is nonnegative and monotone on positive rays of a tail. Its diagonal entries on every interior width are trapped between their known equal values at split diagonals. Then each cross derivative is bounded and affine on every forward ray, hence constant. One can keep B_i fixed throughout this argument, avoiding the unjustified inference that a measurement on fixed scaled spans is uniform for spans growing without bound.

The row on a physical packet quotient is strict since it is a factor of the ambient strict row followed by the quotient. The deficit of the incoming column on the image is exactly twice the middle degree less the two outer degrees. The linear limiting slope formula makes it vanish. I use b16:ssplit and b16:spacket in the final argument. Using an exact degree polynomial on an arbitrary finite packet merely from a generic pencil would be incorrect. For a single finite request fix the cap and its inner mass, narrow the band, take the auxiliary dyadic grids, then the two depths, then k, then the age h. The factor 1/(m σ d) in front of a full-slot defect must be known before decreasing h.

## Local incidence and the four tests

The ordinary inequality needed at a prime is the entire aligned-row lower bound. In increasing frequency order, heights a_i, rates η_i, and common base piece of measure κ, the required lower loss is

\[
         \kappa\left(\sum_{i<j}\eta_i a_i a_j
                                      -\delta_0\sum_i a_i\right).
\]

Use one thicker common bar with all the simultaneous displacements. Its crossing maps onto the chosen rectangles survive on both induced endpoints and the quotient. Their dual embeddings are in that single bar, so b06:row applies. It is enough for the section evaluation on this row to factor through the common bar. The section evaluation need not be onto that bar. Adding independent lower bounds from pairs without a joint source would risk double counting.

Writing φ_s(g)=Re(q₀ g conjugate(s)), one has Σ_s φ_s(g)²=1 and Σ_s φ_s(g)φ_s(gh)=Re(h) pointwise. Averaging over the four directions plus the two signs removes the need to identify a conditional second moment on a rare sector. The global phase mean is zero by the negative unit. These scalar identities hold even on the circle. This last observation concerns the averaged scalar step, conditional on having all geometric directions there.

The alternating determinant is applied to the full degree. In every permutation term where the degree belongs to a pair away from the horizontal rows, the paired horizontal rank is independent of the horizontal and cross widths. Its alternating operator kills the term. Average the last column of the numerical determinant. The unknown imaginary readings on the tape then drop out. The remaining real rank derivative D is positive semidefinite with known diagonal. The price is Σ D_ij G_ij. Making the rational Gram errors <1/(64r²) before the layout gives a total comparison deficit below 1/16. No identification of D with G is needed, even if D changes with the layout.

## Independent checks against the parallel arguments

The point lift and the strict limiting test in teams/16/scaled.tex fix the main weakness in a first version of this calculation. Teams/12/point-descent.tex independently supplies the section and slot route, and teams/27/point-profile.tex gives an ordered alternative. Teams/18/direct.tex supplies the numerical signed comparison, including the independent real matrix estimate b18:dpsd. The useful additions here are the graph estimate with explicit errors, the full-row proof on the quotient, the fixed marker-tail argument, the determinant applied directly to full degree, and the common rational gap using only slope tails. The old round calculation is logically separate.

