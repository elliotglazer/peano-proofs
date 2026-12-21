# Station prices on one ordinary presentation

These are the mathematical working notes for the price calculation (`teams/27/station-prices.tex`) and the radix comparison (`teams/27/station-radix.tex`). The two arguments apply to different parts of the weak point implication. The calculation of prices applies to the ordinary scalar stations used by the upper comparison. The radix argument concerns the unmasked lower evaluations that one needs when using an interval or a graph.

## Start with the quantity that is used

In the original point comparison (`teams/18/pointupper.tex`) the separated degree occurs once with its compensation, averaging over orientations, masks, and restored endpoints. The intervening estimates also use a collection of scalar charges on smaller cells. Reading only the final marked sum would lose the ability to control a large slope concentrated in a tiny subcell. Reading every charge with the same final coefficient would multiply the error by the number of subcells.

I used two sums. The auxiliary one contains a term for each distinct name. It controls the length of a finite search. The final one contains the true weights of the marks and contributes to the leading constant. A third sum is optional, for the endpoint pressures used to pass graph comparisons through the last increase of price. Center all sums on the same presentation. The scale of the actual lattices, the number of representatives of an angular cell and their rational dimensions can be much larger than the bound on the change of the sums.

Use the primal on each scalar space. A dual mask is represented by its annihilator \(Z\), so the marked charge is \(d(S)-d(Z)\). A nested family of dual masks reverses direction. For the search, put \(f(V)=d(S)+T-d(V)\) where \(T\) dominates all negative quotient degrees. Choosing the total upper cap \(T\) this way is useful for the auxiliary sum. It must drop out of the leading mark bound. The replacement calculation below does exactly that.

## Selection and order

The pressure at price \(s\) and reference \(R\) is

\[
 C_s(R)=\sup_V (d(V)-s\Delta(V,R)).
\]

At a fixed reference, moving from \(p\) to \(q\ge 2p\) consumes a nonnegative amount \(C_p(R)-C_q(R)\). If \(Y\) attains the second pressure to within \(b\), put \(e=C_p(R)-C_q(R)+b\). The triangle inequality on each trial immediately gives

\[
 (q-p)\Delta(Y,R)+C_p(Y)-d(Y)\le e .
\]

It is important here that the last excess has center \(Y\). A nominal center can be used from \(p\) through \(q\), with absolute error at most \(3e\). The moved center can be used at all higher prices. For the obstruction to extending the nominal assertion take a line of rank \(1/M\), degree one, center zero. For \(q\) small against \(M\), the change in price is tiny but \(C_M(0)=0\). No argument using only that small change can cover a new nominal request at \(M\).

Independent optimizers might violate the required order. Process names in a linear extension, performing meet and join between a name and each strict successor. The earlier completed comparisons survive by transitivity. Degree supermodularity and contraction of the total distance to ordered references make this operation safe. For a partial order it is necessary to visit all strict successors in the argument, since handling only adjacent pairs would need another pass. To preserve a common mark in two filtrations it must have one name. Its occurrences are counted later in the weights.

There are two ways to use this observation.

* With one unweighted comparison, allow a replacement on the subset of varied entries where the loss would be positive. The cost at the other entries can only improve when comparing at the lower price. Apply this twice, first at the unsorted tuple and then at the ordered tuple. This gives the positive part bound of b27b:trial. It works for restricted comparison sets if the stated mixtures really are available.
* With weights varying between names, choose each unsorted optimizer accurately enough to pay the sum of the weighted errors after sorting. The total unweighted deficiency still decreases. Weight it afterwards by a bound for that presentation. Sorting with unequal coefficients inside the supermodularity calculation would have no justification.

The largest error in a single presentation may be concentrated on a single marked cell. This causes no problem if its actual weight enters the objective. For the graph ratios and block comparisons, the same name can occur many times. Add those absolute multiplicities before the search. Bounds on those totals suffice.

## Changing candidates without changing winners mid-proof

For the variable version fix the list of prices first. Each admissible record \(z\) gives a full evaluation table with its own thresholds, trials, station set and coefficients. Use

\[
 J_s(z)=\sum_i w_i(C_{p_0}(R_i)-C_s(R_i))
             +\sum_a v_a(Z_{p_0}^a-Z_s^a).
\]

The second readings are nonincreasing. Restrict to records passing a decreasing family of eligibility tests. A single record at the last demand with bounded \(J_y\) bounds every earlier minimum on this list. Since the minima increase with price, two nearby even positions have small increase. Use the later position's witness at both positions and the price between them. This controls every weighted summand on the same record. No change of presentation is necessary in the subtraction. The common additive offsets dropped at \(p_0\) can be arbitrarily bad on other records.

The related one-comparison argument in the direct tuple development (`teams/28/direct-tuples.tex`) uses the same monotonicity of infima. Here the centering is explicit for candidate-specific station and graph readings, and the output includes bounds at the ordered centers themselves. Neither method infers that the same record works at a price announced after the finite list has been used. For example, changing reference flags while retaining only an unverified upper charge spoils monotonicity.

This is a numerical bounded argument. If availability of a real-valued pressure means only that there are arbitrarily good unbounded continuation witnesses, then one still needs a truth code or the explicit bounded search in b27b:select. In particular one cannot invoke a generic least witness through an unbounded alternating formula in the weak theory.

## Why there are two rank tolerances

Write \(D_j=R_j/R_{j-1}\). Let \(X\) be an actual object between the tensor lifts of the outer faces. On the \(j\)-th cell use two kinds of tests.

1. A coarse trial \(U_j\otimes D_j\) approximates the graded image of \(X\). Its distance is charged at the coefficient price \(n\).
2. For a scalar subspace in the cell the intersection rank may exceed the intended multiple \(h\) of that subspace's rank. Bound this excess, with an absolute error at the full cell. These errors are charged at the station price \(p\).

The second estimate is enough for integration against a decreasing clipped list. Do partial summation against the gaps, using the endpoint for the constant term. The variation is at most \(2p\), the endpoint coefficient has magnitude at most \(p\). This is the origin of \(3p\kappa\) even for a very long fine flag. Demanding the first error at \(p\) would make the coarse list depend on \(p\), which is chosen using the auxiliary bound on that very list.

For a change of the nominal flag use

\[
 X'=(X\cap(C\otimes Y_{\rm last}))+(C\otimes Y_{\rm first}).
\]

The movement of outer faces costs their total distance times \(c=|C|\). In the prefix estimate, pull the trial back to the old cell by its meet with the old top followed by addition of the old bottom. Sum errors at the two adjacent endpoints instead of charging each shifted face to every prefix. This gives the \(9c\) and \(7c\) constants of b27b:move. The positive and negative block tails of the moved quotients are paid by the two endpoint excesses. When the last top stays fixed its upper negative tail must be provided, or a selected top can be used with the separate cost in b27b:top.

For an unmasked degree use the same zero optimizer in the lower and upper list. In the two-list calculation the scalar expression simplifies to

\[
 (\ell+h)(d(S)-d(Y_Z))+\ell(d(Y_Z)-d(Y_0))
                  -\ell(d(S)-d(Y_0))=h(d(S)-d(Y_Z)).
\]

The analogous subtraction for the graph lower reading gives one rank coefficient as well. Taking zero literally at one occurrence and substituting the optimizer at the other can lose a whole upper tail.

## Getting the trial budget without removing atoms

For each strip take the physical quantity \(U_i=H_i^2 e^{-b_i}=256M_i^2\). Use the marked score and five auxiliary scores of b27b:scores. The auxiliary scores recover each angular coordinate as a difference of two scores. A joint grid with spacing \(\delta=6/m\) has Euclidean diameter at most \(4\delta\). Thresholds move together with one midpoint parameter. Reversing this parameter in the marked score preserves all its mean estimates. There is no independence assumption.

At one threshold the nearest fine midpoint differs on an atom only when the threshold passes within one fine step of the atom. The fraction of uniform midpoints in such an interval is bounded by its length divided by the sweep length plus one mesh term. Summing against atomic rank is legitimate before selecting the level. An argument using pointwise continuity at a fixed winning level has no such guarantee. The fine trial cost is bounded in mean by twice its integrated cost divided by the sweep length. A marked sweep of length at least \(1/8\) therefore has mean at most \(16K U_i\). Use a factor four for its simultaneous selection. Auxiliary lengths, ranks, and weights go into a separate bound.

Lexicographic initial unions are increasing expressions. At the first coordinate use the union of strictly earlier bins together with the intersection of weakly earlier bins and the desired shorter initial union. Iterating uses at most two initial unions per coordinate. It avoids the cost of complements, which can have uncontrolled primal prices. Meet and join the resulting list with the single mark to get the lower and upper chains. The order of the mark operation matters for the final cancellation. Passing to the primal in reverse order gives the desired annihilator chains. The fixed auxiliary budget may grow like the number of coarse cells but is independent of the subsequent price. For angular bins with ties there can be empty nominal grades. Rank and trial inequalities allow them.

The width cost is transported at the required old reading. Downward width changes use an explicit scalar comparison when the slot conventions require it. The free base option puts all requested widths above the masses. This choice still has to agree with the point determinant, the physical profile and the graph witnesses. The shift used in the separated endpoints enters both the priced width and the moment compensation. Subtracting it twice, or charging a copy of the full mark at every restored end, would destroy the small final bound. With a fixed row the initial and restored-end weights are \((1-\theta)^k\) and \(\theta(1-\theta)^{k-j}\). They sum to one. Average these weights over the eight orientations, and include any reflected half with its own multiplicity. The fixed constant \(256(64K+K_{\rm w})\) comes from the marked budget and transport only.

## One later image in the radix comparison

The stable-cut step in the original comparison suggested a dangerous shortcut. Given an integral contraction \(F\), one might try \(k\lambda(F,A)\le \lambda(F^k,A)\). Take \(F=\operatorname{diag}(p^3,p)\) on the two-coordinate rational space and \(A=(1,p^2)\). At the first step the primitive saturated image is \((1,1)\) and the determinant length is three. At the second step the composed length is four. One has to repeat on a larger cut.

Take \(I_1\) and \(I_k\) the two evaluation images, \(P_i\) the parallel radix paths, \(Q_i\) a coprime path, and set \(A=F_0^{-1}I_1\), \(B=P_k^{-1}I_k\). If moving the evaluation forward along each of the two paths preserves the required image inclusions, then \(Q_iA\subset P_iB\). Indeed after the \(i\)-th position one can commute the first \(F\) back across all coprime arrows. This visits \(I_1\) before the remaining string of maps. On each \(P_iB\) the local kernel is therefore at least that seen on \(A\) in the first step. Add these inequalities on the flag of the larger cut. For the numerical version one duration equal to the largest lower depth suffices, with errors for the commutators, path kernels and failed inclusions. An uncontrolled upper Smith exponent on some later map need not be computed.

The remaining estimate is on the quotient by the later image. Sort scalar bands by integer lower depth. At a depth layer \(u\) let its surviving suffix have rank \(m(u)\). The projection of the generic later image to this suffix has rank at most \(h m(u)+\xi_u\) from the two section ranks in b27d:later. Quotienting the reduction by the saturated image leaves at least \((c-h)m(u)-\xi_u\) in that layer. Use the rank of the generic projection to bound the modular loss, which is enough in this direction. Summing with the duration gaps gives \((c-h)L-E_{\rm pr}\). Requiring specialization to commute with each meet would be stronger than needed. A loss on every prefix with the same small absolute error still contributes after multiplication by the largest depth.

Let \(\phi_a(w)=d(S_a(w))-w\Lambda_a\). For a list of adjacent base positions each slot has a common bound \(R_a\) on its range. Assuming the finite gains and lower depths, the discrepancy at one step including the displacement from the scalar knot is bounded by

\[
 c\,(\phi_a(w_{j+1})-\phi_a(w_j)+6\eta).
\]

The right side is nonnegative even at a negative step. Multiplication by a fixed upper bound \(M_a\) on total weighted coefficient rank at that slot allows telescoping. The actual weights can vary at every base. A least weighted difference gives at most \(\sum_a M_a(R_a/N+6\eta)\). The common scalar endpoints must persist through this averaging. Selecting independent good widths and adding an error after the fact would not give that control.

## Reducing the kernel test

Let \(W=w+s\), and write \(\Psi_u(D)=\sup_{V\subset D}d(V)+u|V|\). The lower estimate needs the degree of an actual evaluation kernel \(K\) at \(W\). One upper test \(d(K)+v|K|\le\Psi_W(Y\otimes J)+b\), together with a lower rank on \(K\), is enough. For the scalar transposed object \(J\), it suffices to know

\[
 |J|\le v-\Lambda+\delta_R,\qquad
 v(w-m)-\Psi_w(J)\ge d(S(w))-\eta .
\]

For \(u\ge w\) the scalar rank gives a lower secant of \(v(u-m)_+-\Psi_u(J)\) of slope \(\Lambda-\delta_R\). Slopes of the coefficient with \(W+b_i<w\) have total weight at most \(P_Y(0)/s\). Pay the crude loss \(v(w-m)\) there, or the smaller one from the extra scalar test at \(m\). The term \(\delta_R sh\) requires care. Taking a large \(s\) to discard the negative coefficient tail also tightens the required accuracy of the scalar rank. The gain in this calculation is that no transposed identities at a continuum of line slopes are needed.

To get the coefficient side from ranks use one intersection \(R\) of the section \(P\) and a diagonal \(D\), with spectator factors. Impose the placed tests for \(P\) and \(D\), charging directed distances \(vE_P+cE_D\). After taking the quotient by a scalar test \(G_i\), the surviving coefficient condition is exactly \(Y_i\otimes J_i\). This is the intersection of two coordinate cylinders, regardless of the relative position of the \(G_i\)'s. One lower central test on \(R\), evaluated only at \(K\), and one upper central test on the combined list imply the desired inequality after charging a negative-strike quotient call. The scalar knot at \(w\) uses the opposite direction of transposition if obtained by the scalar kernel. In particular integral evaluation gives \(d(S(w))+d(K_w)\ge0\), while the needed upper bound on this sum is a fullness test. The new rectangle comparison does not reverse this sign.

Finally use \(A\) itself and the optimizer at zero on the tensor ambient. The degree of the join is bounded from below by supermodularity and the meet is a competitor for the upper tail on \(A\). This removes the unknown tensor zero pressure, leaving only \(H_A(q)\) and the movement of the unmasked reference. Estimate \(H_A(q)\) by the coefficient upper tail, the scalar block error, and the positive excess of the image at high scalar prefixes integrated against the slope gaps. Small unweighted excess by itself cannot control that integral if some slope is enormous.

## What still needs actual data

One common presentation must give the trials at the declared demand, the mixed preimages and their two rank controls, the moment and endpoint incidences, and the required graph and point determinants. If using the lower comparison it must give the scalar fullness or knot, the placed rank tests above, the commuting paths or their measured substitutes, the common evaluation images with projection ranks, and the high-prefix excess. The original comparisons at a limiting call identify the desired quantities, but passing to one numerical system preserving those inequalities is separate. No theorem here removes that requirement. The two search lists can be combined by selecting the free scalar width first and preserving its readings while selecting the prices, or by supplying the qualifying numerical tests jointly at all candidate widths.

## Recovering actual trials from neutral measurements

The last step of the neutral calculation (`teams/09/weak-logic.tex`) retains a useful inequality even after obtaining the distance estimate. I worked it out in the input comparison (`teams/27/station-inputs.tex`). Let \(c_i\) be the final neutral pressure, \(D_i\) the local distance to the computed modules, and \(V_i\) the actual ordinary optimizer at strike \(-T/2\). One has

\[
 -d(V_i)+D_i(V_i)/2\le -c_i+D_i(Z_i)/2+\eta_i.
\]

The right side is the network potential up to the ordinary optimization error. Dropping the positive term on the left gives a cost estimate on these very same optimizers. With the rank estimate one can now use them for both purposes. To bound the input potential, the loss in replacing the ideal input by an available generic one is at most its rank error times \(T/2\). An input objective with price \(P\ge T/2\) already pays this. Thus the controlling quantity is \(H_0+T\sigma/2+\alpha\) for the weighted initial cost plus distance bound \(H_0\), local module error \(T\sigma\), and network arithmetic errors \(\alpha\). The local error here must be small in absolute units. For the two final scalar inequalities alone take \(c_i=0,D_i(Z_i)=2,D_i(V_i)=0,d(V_i)=-1\). The normalized error goes to zero with duration, but those inequalities still admit cost one. This obstruction concerns the estimates alone.

The remaining question was how to pay for the change from the neutral dual tape to the charged dual box. Identifying the ranks gives no guarantee on prices. If the identity maps a standard line to one with norm multiplied by \(1/2\), the full dual trial changes from cost zero to \(\log 2\). There is an ordinary remedy using just the primal evaluation \(F:L\to S\). Pull the recovered \(V\subset L^\vee\) back by \(F^\vee\). The annihilator is \(F(V^\perp)\). If \(a\) bounds the forward graph loss, the projection and supermodularity calculation on the graph gives

\[
 d(FB)\ge d(B)-d(B\cap\ker F)-a .
\]

For \(B=V^\perp\) the first term is \(d(V)\) and the degree of the kernel term is nonpositive. Consequently the quotient costs at most \(d(S)+a-d(V)\). It costs at least \(-a\) by the preimage test for every quotient. Add \(a\) on each nonzero trial to obtain a nonnegative submodular sorting cost. The total surcharge is bounded by \(d(S)+2a\) per retained output. Integral contractions allow the sharper \(a=0\) even with positive metric graph loss. Generic deficiency \(\kappa\) costs \(\kappa\) in rank and a measured bound on negative quotient degrees of the missing part. Small deficiency alone would be insufficient.

I initially considered clipping the neutral answers to the image of the transpose and then pricing the inverse separately. The primal image argument avoids controlling two independent errors and also treats incomplete evaluations. Returning after the network charges each output once. Returning before it might charge every occurrence of the same elementary trial.

A grid on the interval of length six has total midpoint weight six. For uniform bounds in physical units \(H_0\le K_0 U_i\), \(T\sigma/2+\alpha+\lambda\le K_1 U_i\), \(d(S_i)+2a_i\le K_2 U_i\), the elementary price constant can be \(K_0+K_1+6K_2\). This quantity precedes the choice of the price ladder. The duration, the input objective penalty and the local comparison accuracy may all depend on the needed rank precision. A common neutral comparison with the actual angular images on these evaluations is still required. Arbitrary neutral answers with no such identification cannot be substituted.

This application avoids the charged lower tests of b09:wlanchor only for the finite ordinary station selection. It does not establish an infimum on every extension, the conclusion of the real level lemma for every later demand, or simultaneous arithmetic realization of the full mixed point diagram.

## Two refinements of the neutral comparison

One can recover the neutral inputs before sorting, perform the network entirely on ordinary answers and pull back only the retained outputs. On the ordinary network the cost is submodular under meet and join. Under the split into projection and kernel the quotient maps by a contraction to the saturated projection, so their summed costs do not increase. Paired generic ranks contract as well. This avoids the input penalty increment per sorting step while keeping the whole-box surcharge on outputs only. The price argument uses the degree of the ordinary answers in addition to the distance conclusion of b09:wlearly.

A duration much larger than needed can make the absolute price error poor even with a good relative local estimate. To reduce it, reserve one common sublist of duration between \(t\) and \(2t\) from a disjoint list of total duration at least \(2t\). Partition by consecutive valuation steps of weighted length at most \(t\). Close a group when its duration reaches \(t\). The discarded remainder has duration less than \(t\). Measure errors by restricting modules to each group. For a pair the induced meet embeds in the meet of the induced submodules, so the sum of these distances over the filtration is at most the original distance. One complete group therefore has normalized error at most twice the original mean. A saturated generic input restricts to its usual shorter reduction by a primitive basis, and the other local target may be arbitrary. Keep one contiguous interval per component in that group. Measurements on disjoint groups cannot be counted as independent places of the final comparison. Also the error on a merged interval can exceed the sum on its finer slices. This is why the duration choice measures the actual groups.
