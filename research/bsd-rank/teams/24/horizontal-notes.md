# Research notes on simultaneous horizontal and visible comparisons

These notes accompany `teams/24/horizontal.tex`, with the notation of `teams/24/pathcuts.tex` and the original restriction diagrams of Chapters 9–10. All degree comparisons below are in total rank units until an explicit division.

## Which variance enters a product?

The arithmetic step of b24:plaws needs a correction in its justification. The \(170\delta\) estimate in b22:frame concerns the visible centered objective. The integral convolution uses a larger collection of represented subspaces. In general an upper bound for a supremum over a smaller collection yields no upper bound for the larger supremum. For the one-letter interval data I get the reverse comparison with a correction from (10.10).

Let \(p_i,b_i\) be the cell ranks and means, \(V\) twice the centered visible energy bound after grading, and \(e\) the ungraded additive correction at the scalar probe. For the horizontal interval law test a finite list \(Q\) by
\[
 L_Q(s)=\max_{q\in Q}(2qs-q^2).
\]
Testing all such lists from below suffices to control the quadratic moment. The breakpoints for the upper envelope occur at adjacent midpoints. Thus its integral is a finite linear combination of calls, rank and degree. Independent near-optimizers of the calls can be sorted into a flag. The unweighted sum of **deficits** decreases at every adjacent join and meet. This is enough even though the actual call coefficients differ. Choose the initial total error below the desired accuracy divided by one plus twice the score range.

The spaced prefix in the original comparison can depend on the test. Take a finite flag on each interval and put gaps exceeding \(4\beta\) times the largest absolute score plus one. Add the scores multiplied by \(2\beta t\) to these constants. The visible upper estimate is obtained by grading at these same constants. With \(S=V+\sum p_i b_i^2\), the upper estimate is \(d(A)+S/2\), while on the unrestricted side the chosen concatenation gives at least \(d(A)+\beta t\sum(2d_i(F_i)-\|F_i\|^2)\). The terms in \(d(A)\) cancel in (10.10). Letting \(t\) approach one on these finite tests gives
\[
  \beta\sum p_i B_i\le V-e+(1-\beta)\sum p_i b_i^2.
\]
The last two terms on the right are the negative of the centered correction. Thus I request \(\delta_0\le\delta\) with \(253\delta_0\le170\beta\delta\). This recovers the numerical bound used in b24:plaws. It does not give equality of horizontal and visible variances.

Clipping the sum after convolution would require a uniform second-tail estimate. Only the first tails are available a priori. Fix \(Q\) first, put \(R=\max |q|\), and clip each centered variable at \(M\). If \(T_i\) is its absolute excess beyond \(M\), clipping changes the tangent objective by at most \(2R\sum T_i\), and the clipped means are bounded by \(T_i\). For a mesh \(P\) containing both endpoints and zero with gap at most \(a\), the clipped square is at most \(L_P(s_i)+a^2\) even outside the mesh. By independence the cross terms cost at most \((\sum T_i)^2\). This is enough for each fixed joint finite menu. A lower limit of quadratic truncations is never interchanged with a varying convolution.

## Why the old and new words can share actual cuts

Separate occurrences in a tensor product get independent rows and independent quadrature samples. Repeating a name across two calculations keeps the same row and selection. The weights of joint quadrature must multiply before any normalization. With the sector and frozen coordinates fixed at positive probability, the surviving sample densities are products with the success ranks in each factor. Common grade multipliers give the same units in all occurrences.

An adaptive leaf is a quotient by a sum of lower faces, irrespective of its lexicographic presentation. Let \(P\) be the prefix before a rectangle \(B\), and \(A=P\cap B\). Each lexicographic increment is bounded below by \(d(B)-d(A)\). Summing the latter values gives the whole degree by the independent tensor calculation, even if the next choice depends on the previous grades. Therefore every increment attains its lower bound. Apply supermodularity to \(P,Z\) and \(P+Z,B\) for \(A\le Z\le B\). The two bounds on the internal increment coincide. This identifies the literal leaf with the lexicographic quotient also on internal subcuts.

For a cylinder over a centered old cut, the new factor contributes its zero centered whole degree. At an old-supported matrix test the entire visible pressure with rank distance penalty also agrees. Here I need b20r:spectator, including its upper bound over nonsplit competitors. A calculation on products of optimizers only supplies the opposite inequality. The same assertion at the level of all horizontal competitors would miss the common visible domain for matrix probes.

At fixed price \(p\) the objective is \(p\)-Lipschitz in its rank target. Consequently the upper relaxation at any positive test is the infimum over prices **after** the stage limits. At a finite value \(c\) choose near-optimizers of payoff above \(c-1/p\), then let the price increase on successive successful prefixes of this list. With degree upper bound \(M\) the distance is at most \((M-c+1)/p\). No quantitative rate of convergence at growing prices is assumed. On the cylinder the old-only relaxation equals the old trace, and the new-only relaxation is at most zero by neutrality. The literal cylinder of an old trace recovery attains their sum. The common trace argument therefore gives the full degree matrix, even at mixed probes. This gives zero loss for the actual old negative columns restricted by old event projectors, before replacing scores on a refinement.

## An extension from whole spectators to arbitrary flags

I first tried to use a complementary spectator to force equality for a rectangle with a proper new cut. This works for complementary zero-degree events but breaks down for two arbitrary regular cuts. A general regular cut need not admit a complementary regular summand of opposite degree.

There is a stronger argument. Write a lower set of a product grid by a decreasing row cutoff \(i(j)\) for each spectator column \(j\). At a test on the old word, grade a competitor \(W_n\) representing the lower set by \(H_j=1\otimes B_j\). Its degree is bounded by the sum of degrees of the cuts \(((W_n\cap H_j)+H_{j-1})/H_{j-1}\). Each approaches a *single* cylinder over \(A_{i(j)}\) with spectator \(B_j/B_{j-1}\). Subtract price \(p\) times the rank error from each. The interval pressure bound controls that sum by
\[
    \sum_j (|B_j|-|B_{j-1}|)\lim_n {\cal P}_{n,X}(A_{i(j),n},p).
\]
Take the infimum over \(p\) only after the rank errors have vanished. Repeat on the other factor, add the two trace bounds and compare with the literal lower set of the two recovering flags. It attains their sum. This proves recovery simultaneously on every lower set, with mixed entries supplied by the common trace theorem. The proof permits vanishing cell masses since there is no division by a cell rank.

The relative call result now follows by lifting each charge chain in its product interval and applying the charged convergence theorem on the two sides. This is the induction step needed to run the same proof a second time on active words. In particular on a disjoint product projector \(E\otimes F\), the old part of the mass is \(|F|\) times the old mass on \(E\). This conclusion has a specific domain. An event of a larger word that mixes the two blocks need not be of this form.

## Singular active tests and the order of choices

After the first trace passage the full word at stage \(j\) can have many inactive coordinates. Write \(J_j\) for its full trace and \(X\) for a singular active matrix. For an overlap charge \(C\) I obtain the active supremum as
\[
    \sup_{k\ge1}\lim_n\sup_W
           \big(d^c_{j,n,X+J_j/k}(W)+C_n(W)\big).
\]
At fixed \(j,k\) the lower estimate from zero and the upper estimate at \(X\) give a lower bound on full trace degree. Thus the maximizer obtained after the inner passage is full-regular. Any full-regular competitor is recovered on all tests and has finite trace cost, so the limit as \(k\) increases gives precisely the full-regular supremum at \(X\). The witness search is over the numbers \(k\) and fixed numerical families of clamped templates. At the next passage the only uniform dimensions and growth bounds needed are the active ones.

A finite example shows why the small additional trace cannot be fixed before the moving list. Use the lattice of subspaces of \(\mathbb F_2^2\), a distinguished line \(a\), zero active degree and full degree \(-j\) at \(a\), zero elsewhere. This degree is supermodular, as is clear on the only incomparable pairs of distinct lines. Use the charge minus rank distance from \(a\). The regularized supremum equals
\[
       \max(-j/k,-1).
\]
For each \(j\), sending \(k\) to infinity gives zero. Sending \(j\) to infinity first gives minus one for all \(k\). This refutes an interchange based only on rank, supermodularity and neutrality. It makes no claim that the example satisfies the full geometric hypotheses.

For a retained interval of rank \(b\) with full-regular boundaries of degree zero at all retained tests the previous argument also works after division by \(b\). Inherit the charged inequality before normalizing. A charge of total weight \(C\) between \(A\) and \(B\) contributes \(C\) times rank below \(A\), and zero above \(B\). The energy equals the middle energy plus \(C^2|A|/2\) since clipping middle scores to \([0,C]\) can only help. These constants cancel from the charged inequality. Every search on the unnormalized stage now uses error \(b\) times the desired error. A uniform positive lower bound on \(b\) over the moving list is unnecessary for the normalized neutral interval itself. Rank estimates on any previously selected maps must still be converted to these units.

## Actual ordinary operations

A separately obtained neutral category would be insufficient for the common rank statements. The separating permutations, shears and sign gates have to occur on the same ordinary registers at zero graph price. The choices of support, success margin and gate size precede the selection of the record. External coordinates for the function fields can be evaluated on the common torsion grids and repeated with inverse rank. The exceptional fraction for a fixed finite menu is \(O((a!)^{-2})\). The algebraic matrices at a fixed grid have zero limiting graph price by taking the ordinary scale limit before changing the grid. Their heights need no uniform bound in \(a\). The subsequent PP comparison uses the ranks of normalized external objects, together with the number of occurrences of each map.

The phase quadrature only requires a numerical procedure on the unit sphere of quaternions or the one or two circles of the CM computation. In dimension \(d=2,4\), apply the polynomial Laplacian in \(v\) to the invariant moment of \(\langle x,v\rangle^{2k}\). This gives \(c_k/c_{k-1}=(2k-1)/(2k+d-2)\). Tensor Bernstein approximation has explicit error \(L\sqrt{d/m}\) on the rescaled cube. Use disjoint ramps inside the allowed range of a coordinate face to find one small-mass strip and iterate. This handles components on which a coordinate is constant. Reversal multiplies a positive height margin by at least \(e^{-B}\) on the band of radius \(B\). A fixed positive short bandwidth \(1/16\) is available in the station range. The positive lengths of the subdivisions for a longer requested band are held fixed while the inner station index increases.

For the strict-prefix comparison the two fresh rows use one sufficiently large diagonal over all the components. A component input \(U_\nu x\) can be placed in the cross block \(B_\nu U_\nu\), preserving both query anchors and the outgoing waves themselves. Thus an additional outer clear target may mix the remaining summands. Apply the raw star formula before projecting any summand. The use of this target is only a rank identity. For simultaneous translation in one ambient object the section kernels and matched clear data carry the action, with price \(pR(z)\). For separate choices on different letters build the joint query from the changed waves. No action on a wholly arbitrary mixed cut is inferred. The equality \((B_j u)s=B_j(us)\) is imposed before approximation, so large operator norms on the moving full word incur no error in this step.

## Unrestricted placements

The unrestricted bundle assertion uses an independent check of admissibility. At the original ordinary stages, paired tilted convolution and the grid formula apply to both placements and the actual weighted interval endpoints. On a saturated product the degree on each rectangle modulo its two lower faces equals that on the tensor of the quotient intervals. The projection from the rectangle then identifies the underlying bundles. These operations precede the grading argument in b23:mcommit. Using only that algebraic part of the proof gives \(2\beta{\cal E}(h)+c\le 2{\cal E}(f)\), with \(h\) unrestricted and \(f\) visible. Both terms controlling \({\cal E}(h)\) tend to zero. The positive call at zero is bounded by \(\sqrt{2{\cal E}(h)}\) times the square root of the total rank and the negative put differs by the whole degree. The first passage is thus admissible, and the receiving powers are semistable of slope zero. Disjoint products and zero-boundary subquotients remain so. This supplies the admissibility for the next passage also in normalized units.

The operation on unrestricted bundles uses the fixed ordered limits of b11r:orderedlimits. The visible argument needs the separate charged trace proof. Passing to a visible family too early would discard the competitors in the initial scalar comparison. At each inner quotient the transform at a specified reference has numerical near-optimizers at the previous indices. Choosing them jointly produces the inner value and a witness. This avoids a countability assumption on the full collection of rank classes.
