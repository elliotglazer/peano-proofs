# Point fibers and pencils on the vertical tape

## Problem and initial attempts

The sweep in `gains.tex` needs a common realization of a lower comparison. The scalar displacement that should be visible on a positive vertical coordinate is \(a\widehat h(P)\). On a generic target the point should have only its assigned multiplicity. We need the displacement on the neutral source, in the evaluation ranks and in the prices of the point restrictions. Agreement of separate marginal distributions is insufficient.

The centered coefficients in `b12:xslot` give literal primitive columns on a first system. A moving primitive is generally a growing integer vector. Even when its local action is elementary, equality of its full graph on the system after selection is a separate statement. The rank transfer of `b20t:quot` applies to the prescribed levels, their lattice expressions and designated prices. It does not by itself transfer every moving graph. Likewise the switched scalar identity `b16:xsplit` suggests the correct split increment but does not transport a full graph through the frame change. I looked for a description in the specified levels themselves.

Take the rational point as a center in the vertical frame. Small vertical vanishing orders are among the level tests. A single packet at one prime band can be much smaller than the desired dual image. One needs a span over bands. Use an increasing join of the images of
\[
 u/h+\sum_i y_i/d<1 .
\]
Here \(u\) is the age in the band and \(y_i\) the normalized vanishing order. The age restriction matters in forming this join. A rectangular point condition of full age at the outset need not be one specified level. First detect only the interior simplex on the shifted target and use many disjoint bands with a small initial age fraction. The sum of those fractions of the masses can exceed the whole shifted width. Missing Taylor layers have rank bounded by their multiplicity times that output width. Let the inner simplex approach the original one. This gives the detector on the first chart. Finite joins transfer and have arbitrarily small price sufficiently far to the left on the second chart. Intersecting with additional specified levels recovers the full-age simplex by rank approximation. This proves clarity without supposing a closed-form projector transferred between the two charts.

## Jets and the sign of the increment

For one order \(j\), a mere determinant upper estimate gives the easy direction of the centered image bound. The opposite direction requires the norm of the new Taylor coefficient *after* imposing all previous zeros. At a smooth rational point choose a cubic zero with nonzero linear term. Multiply its \(j\)-th power by a residual peak section at each place. The norm cost of the powers is \(O(j)\) after passing between the chosen bases. The product formula removes the leading coefficient. At degree \(N\) the result is \(N\widehat h(P)-O(j+\log^2(2N))\). The spanning estimate for the kernel needs the same order bound on its columns. Applying a comparison between two bases at every multiplication would charge a spurious \(j\log^2 N\). Take the product first.

At several points the new rows can be triangularized separately. Their tensor products give exactly the diagonal indices in a lower set of orders. The product of the successive diagonal lengths yields the lower wedge bound. The integral spanning columns for the omitted directions can be chosen from the tensor products of the one-variable annihilators. Apply the centered lattice theorem only after both estimates. For order simplex volume \(v_d=d^r/r!\), free multiplicity \(\rho\), scalar width \(w\) and spans \(a_i\), the dual image rank is
\[
 \rho v_d(w+s+o(1)),\qquad s=\sum_i a_i\widehat h(P_i).
\]
For an unused mixed axis \(l\) with block \(b[l]+2c\,lx+a[x]\), complete \(x\) by a primitive multiple of \(l+(c/b)x\). Its effective span is \(a-c^2/b\) and the multiplicity gains a factor \(b\). Only the active coordinate is marked by the Taylor conditions. This also identifies where a naive choice of span \(a\) would overstate the rank increment by \(c^2\widehat h(P)/b\).

The single-point work in `teams/17/pointfibers.tex` supplies the zero estimate, grid comparison, and a parallel construction of the detector and critical evaluation. The proof in `pencils.tex` needs the simultaneous simplexes, auxiliary mixed pair, order of projection, and quantitative relative comparison of the section graphs. The fixed-profile displacement and one-axis refinement in `teams/17/affine.tex` uses an additional scaling of the label and spans. No identification of that realization with a fixed-label chart is used here.

## Why the price test uses both bands

The inner simplex contains many coordinate overlaps. In the dual convention \(f=-\deg\), adding up separate rectangular upper bounds without paying for intersections loses a factor comparable with the mesh size. Use a lower estimate on *every* subcut first. The complementary grids give this estimate. For each \(P_i\) choose an independent large multiple \(k_i\) and \(z_i=(a_i-d)/k_i^2\). The projection through the \(i\)-th grid has contact at least \(N(z_i-d-h)L_p([k_i]P_i)\) on the selected places. There can be primes used by several coordinates. Applying the maps successively and summing losses of isogenies charges contacts at that prime several times legitimately. Treating the same map as vanishing to the sum of the individual lengths would be invalid. A separate scalar radix supplies the baseline. The resulting lower estimate applies to every subcut in a small rectangle, including the intersections. Subtract these prices when adding the upper estimates over an inner staircase. The mesh is fixed first and the small-box errors are divided by the number of cells as needed.

For evaluation on any given disjoint family, test the kernel on remote boxes of frequency \(N\). For target mass above \(w+s\), the forced crossing lengths on sufficiently small remote boxes exceed \(N(w+s+\delta)\) per unit of residual image. The price estimates bound its allowed cost by \(N(w+s)\) times its rank plus a small absolute multiple of \(Nm\). The kernel cost divided by \(N\) can be made small at the fixed original request. Hence the kernel is invisible on the inner levels of a detecting remote family, up to explicit errors. Use auxiliary boxes to treat the reverse inequality when the given mass is small. This yields the sharp \(\min(m_*,w+s)\) in point units on one list. It would not follow from the individual single-box inequalities.

Conversely, to prove lower quotient prices on the actual projected targets, put the small test box first and compare it to much lower bands. The sum of the masses can approach \(W_B\) from below. The projection of a dual subcut of the first box modulo the lower images kills only the joint evaluation defect. Its remaining image has the crossing zeros. The price of the lower images can be made negligible in units of \(Nm\) by taking their frequencies far enough down. The sign is essential. A quotient of a neutral object has nonnegative degree, while the projected dual lands in a possibly positive-degree quotient. The cost of the whole removed lower image must be subtracted. The resulting lower bound on every quotient, together with an upper bound on total degree, controls both tails.

## The two projection orders

A generic projection lemma is enough to see the spectator grades at the critical mass. At that mass evaluation is an isomorphism modulo a small rank. A finite list of equations, including auxiliary variables and relations for graphs, consumes at most the number of occurrences times this defect. On the slots the spectator acts separately from the active Taylor conditions. Thus at this point one can compute all the generic ranks, including those needed after grading. Away from criticality append boxes on the shorter side to obtain the needed comparison. This argument uses the actual common critical evaluation.

For prices the distinction between two orders is essential. If \(S\) is the ungraded slot and \(Q\) its vanishing kernel, compare
\[
 U_i/\operatorname{sat}(U_{i-1}+U_i\cap Q)
 \quad\longrightarrow\quad
 \frac{\operatorname{sat}((U_i+Q)/Q)}
      {\operatorname{sat}((U_{i-1}+Q)/Q)} .
\]
The arrows are integral isogenies. An example over the integers is the image under the quotient matrix \([A\,|\,I_2]\) of the first two coordinates, with \(A\) triangular of diagonal \(d,e\). The successive indices at a prime have lengths \(v_p(d)\) and \(v_p(e)\). Generic equality does not give equality of structures. The total loss is the degree of \(S/Q\) minus the sum of the degrees on the left.

For many points use the right-hand order. The quotient then has the ungraded total degree exactly, by telescoping. The spectator-graded evaluation lands integrally in this order. On the selected good intervals the two orders coincide by the common decomposition. This permits the two-band argument with the actual low crossing maps. At one point a separate moving-width calculation also controls the left-hand order. I did not assume the single-point left-hand estimate tensorizes.

## Restricting the section action

The free univariate marker acts in a coordinate \(l\). It would be circular to put that same action at the prescribed point coordinate \(x\) by stipulation. Instead impose \(l=x\) in an auxiliary pair. Write \([u]\) for a square, \(F=\epsilon[l-x]\), \(B_0=\epsilon[l]+a[x]\), \(B_s=B_0+h[l]\), \(B_1=B_0+h[x]\). The forms
\[
 p=\epsilon(x+l)+\epsilon^{-1}(x-l),\qquad
 q=\epsilon(x+l)-\epsilon^{-1}(x-l)
\]
give \(U=h[p]/4\), \(V=h[q]/4\) and \(B_s+U=B_1+V\). Both corrections restrict to thickness \(h\epsilon^2\) on the diagonal. This is much smaller than the displayed coefficients suggest. In particular one can choose many alternate labels for a single correction.

A face with diagonal coefficient \(t\) has slot rank \(\epsilon\) and tape rank \(\epsilon(w_0+tH)\) after omitting common factors. The identity
\[
 \det B-\det(B-F)=\epsilon(a+2c+b)
\]
gives the tape rank and the predicted total price. In the critical transverse width the slot restriction is an isomorphism. The corresponding tape restriction is generally only monic. Dividing the rank by \(\epsilon\) leaves a discrepancy \(\epsilon H\), which tends to zero. Demanding a tape isomorphism before this limit would be a false step.

On the full face a joint map onto the individual correction cokernels is surjective at a positive remaining width. It stays surjective to their point quotients. Their total rank is thus bounded by that of the common point face. For a finite list combine all the losses before choosing the label. The same label then works for the list by averaging. Solve the partial graph \(us\xi=v\eta\bmod f\) with the free section \(s\) only on a split argument. One must check independence, products, sums and the row and column assertions. The wall equations and naturality handle rearrangements. The row after quotient by the diagonal is surjective, and the column is detected by generic slot tests with the critical mass. The equal-rank balance gives exactness, with the separate constant-rank powers argument used for the slot column.

The price on a face needs more than subtracting two known prices. A pole on the wall could lower the degree of the actual quotient. In \(z=l-x\) write \(B=t[x]+2u\,xz+b[z]\). From \(C=(t-\eta)[x]+\epsilon[z]\) correct by \(\eta[x+(u/\eta)z]+L[z]\). This is \(B+(\epsilon+u^2/\eta+L-b)[z]\). An alternate label in the \(z\)-direction identifies the stabilized restrictions. Taking \(J\eta<t\) makes the rank not reached on the face at most \(1/J\) in face units, for some common choice of label. For one point this supplies a lower degree estimate directly. For several points it supplies a generic evaluation estimate first. Use the two-band argument after descending crossings through the face wall. Equality with the upper degree bound now gives strictness.

## Why absolute errors suffice for a shrinking packet

The main difficulty with this construction was the identity \(Is=sI\) for a mixed wall product \(I\) between two split ends after restriction to the point packets. On an ordinary full slot the prescribed graph comparison has small absolute error \(\tau\). There is no reason for \(\tau/d\) to be small. Choosing the section representatives after \(d\) breaks the rank estimates that count every occurrence of the representatives. Increasing all accuracies in one informal limit does not repair this.

For a nontorsion label of height \(H\), use the whole system at scalar width \(w_d=dH\), or a rational lower approximation within \(d^2\). Nonzero integral sections with at least \(nd\) zeros have log norm at least \(ndH-o(n)\). Packing proves that the centered kernel at this width has zero normalized rank. Thus the detector already fills the tape. The full mixed defect *on the tape* is bounded by \(dH\tau\), so it survives division by \(d\) as at most \(H\tau\).

One cannot substitute \(w=w_d\) in a theorem proved for \(d\) small depending on *fixed* \(w\). The separate proof of `b14:pzero` uses upper and lower prices at an arbitrarily small fixed \(w'>w_d\). The whole packet loses exactly the radix increment on returning to \(w_d\). A subcut loses at most that total amount. This supplies the high-box estimates. High-box thickness may now depend on \(d\), and the original kernel may have any finite cost \(C_d\) before the test frequency is chosen. The detector at that \(d\) still uses arbitrarily far bands. These facts give the separate rank formula \(\min(m_*,aH)\).

Use this smaller width to compare mixed graphs on slots from an onto map up to \(o(d)\). Only one active point is needed at a time. For other active coordinates use the independent spectator projectors and then the simplex count. The comparison is on the slots, whose generic equations are independent of the auxiliary scalar width. It therefore proves the needed comparison on the generic slots at the original \(w\). Slot detection at that width proves the corresponding graph identities on the point tapes.

## What this identifies

The positive margin uses \(w=W-\sum\Omega_{ii}H_i>0\), \(a_i=\Omega_{ii}+U_{ii}\). With the common unary marker, division tower and mixed extension inputs it gives \(R(U)=W+\operatorname{tr}(VU)\) for \(U+\Omega\succ0\), \(V\succeq0\) and \(V_{ii}=H_i\). In one coordinate the even mixed degree at \(\pm t\) is \(HG_{11}t^2\). In several coordinates the proof gives an even comparison on rank-one mixed directions. The first difference in the two signs is not computed. Independent comparison of a primitive graph on the old chart with the final mixed section is still missing. In particular no deduction of `b14:hexacttarget` follows solely from the new ranks or the average of the two signs.

The small-box targets have rank in units \(1/(v_dm)\). An isolated target of mass \(m\) tends to zero in tape units as \(m\) decreases. Thus the local isometries do not by themselves identify the assembled profile on a box of fixed thickness. Reassembling such a box requires an estimate for the overlaps and the degree of the saturated sum, or a fixed-box calculation in the same realization.
