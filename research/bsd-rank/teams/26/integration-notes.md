# Research notes on the finite integration and reset calculation

## Where the argument starts

I use the tape convention of `10/weak-dilation.tex` and the ordinary coordinate convention of `29/sigma-library.tex`. A kernel \(K_w(P)\) has colength \(\min(w,\mu(P))\), a cost is \(f=-d\), and \(|X:Y|\) counts rank lost from \(X\) on cutting by \(Y\). My target quantity is the whole-space call

\[
 H_L(Y,b)=\sup_X\{b|X|-f(X)-L|X:Y|\}.
\]

There are four different large parameters. The graph sees \(L\). A trial clipping strike \(T\) is used to prepare bounded probe grades. The index \(Q\) gives a lower degree certificate \(C_Q\) in an enlarged presentation. A polynomial sector used in a closed problem can also be charged \(\lambda |D|/k\). Identifying any two at the beginning caused problems. The last one can be as small as needed for certain positive witnesses. \(Q\) may have to exceed all graph scales. I let the calculation find one finite \(L\) for all the effective widths, resets, endpoints and probes in a successful response.

## Why a single fixed discretization failed

The tempting approximation of the diagonal is to choose a finite number of strict rectangles, lift with their actual costs, and intersect with all the higher rectangles at error less than \(1/L\). This is circular. Each new required rectangle contributes a fresh term to the lower bound on \(L\). Even an arbitrarily small final error in the **price** of its low translate does not bound its **mass**. One needs different rectangles in the two estimates or one needs a uniform bound on their mass independent of the accuracy. I found no reason for the latter bound.

My replacements for the two estimates are in `integration-finite.tex`. Use the common cheap intersection of many low copies. The excess for a fixed pair is bounded over all its candidate windows together by their summed cost. In the strict-increment argument this still works for the cut depending on the whole batch of low copies. The excess is applied to this same cut over disjoint windows. It would fail with different reoptimized cuts at the different places. The strict gap allows shrinking to inner cells and choosing displacement patches with positive weight. The proof uses a lower bound for their actual weight in the finite tests.

On the lifting side keep a marked focus of mass \(m\) in a residual tape of width \(u\). The high price \(aw m\) is too big after several low masks are present. An excess estimate on the mask window gives the sharper \(au m\) term after intersection. Lift \(X\) by putting it, cut by the off-axis term \(M\), on the larger cylinder and adding the masked focus cylinder with \(M\) on the other side. In the staircase cost the amount multiplying \(f(X)\) is the focus mass. The error from the initial potential of a cell is at most its mass times the rank leaking from \(X\). Adding all these terms gives the earlier incident mass \(D\). Hence \(L\ge a(u+D+2)\) suffices. This is the point of keeping the initial loss in the potential throughout the cell calculation. Paying the whole leaking rank at every height increment would give a later mesh in \(L\). I keep \(f(M)\) with multiplier \(u/m\) and make it small after fixing \(m\).

On the compression side, the sum of the omitted low bands covers the residual tape inside its mask up to the allowed overlap and rank errors. Adjoin the focus cylinder first. The join and the intersection with the focus must both be counted in submodularity. The latter term is bounded by the high cap estimate, and the upper call on the compressed cut is controlled by a cylinder over \(Y\). The comparison with the starting graph uses a later incidence list chosen at this particular \(L\).

If \(v_j=a|S_j|\) on the nested lists, this gives

\[
   v_{j+1}-e\le H_{L_j}(Y_j,au)\le v_j+e .
\]

Plan two more stages than the last permitted index. For \(1\le c\le d\) take \(L_{j+1}>dL_j\). With \(Y_{j+1}\le Y_j\) the call at \((Y_{j+1},cL_j)\) lies between \(v_{j+2}-e\) and \(v_j+e\). The sum of all two-step drops is at most twice the starting sum. This permits use of the actual **middle** list where the errors needed as small as \(\rho/L_j\) are already available. Include unscaled masked ranks in this sum for the removal argument. Keep the same names in both orientations of each edge. A product of disjoint graphs is then literally a product of the rank terms. Separate solutions for separate graphs lose this equality.

## Centering and resets

I initially tried to compare the loss after a reset and before it by Lipschitz continuity in width. For a large auxiliary width \(U'=2^{20a'}\) the controlled shift is \(\sigma'=2^{1-5a'}\), so \(U'\sigma'\) grows. A small unscaled displacement cannot justify that replacement.

I used an independent offset \(j\sigma'\mathbf 1_S\) with \(0\le j<J\) once for the entire walk. The width boxes for the primary comparison had already been given slack for \(J\sigma'\). In a fixed history suppress the offset. Let \(A\) denote the new placement and \(B\) the old one. The extra cost is \(L_T^A-L_T^B\) because the compared graph readings in the original sum are product minus loss. I checked the sign by writing both terms on each side of a single reset and cancelling the identical product terms. The old-loss term must be **subtracted**. The new loss can use an arbitrary fresh placement \(F_j\) with its own support at \(k_{j+1}\), associated to the same column. The auxiliary comparison then centers it against the old reading there. The old term at \(k_j\) uses monotonicity. Summing in \(j\) leaves only

\[
 K'_0/a'+2\gamma+
 \big(L_{U'}^B(k_J)-L_{U'}^B(k_0)\big)/J.
\]

Choose \(J\) using the uniform loss bound before choosing \(a'\). This last difference costs at most \(\gamma\). Averaging at fixed offset-free history uses the fact that the active indicator, deductions and jumps are unchanged. If \(B\) could depend on \(j\), take \(L^{B_j}(k_i)=1_{i>j}\). Every difference is then one even though each row is in \([0,1]\). This is the negative test in `reset_checks`.

The order for the old constants is important. For the removal comparison I first fix old profiles, old reduced edge tests and an old focus with positive mass. The constant for using the old optimizer is then independent of the future lengths. At a common finite penalty an optimizer on the smaller target can be intersected with the near optimizer on the larger target using supermodularity of both the cost and the bonuses. The loss is at most the larger deficit. Its leakage is paid at the old scale, then its cost is divided by the fixed old mass. Reversing this choice would force the eventual \(L\) to precede a support selected using \(L\).

If an updated anchor stores just a numerical pressure, increasing a penalty in another response need not keep the same value, and changing the evidence can destroy the comparison. Instead retain the actual low rectangles of the stored graph along that branch of the revision tree, including on dominating profiles. Its rank can only decrease. The upper comparison with the anchor and the strict loss required for an update then bound the number of revisions. The counter in the manuscript counts drops in rank. It never counts distinct optimized flags. Reservations for windows used in several responses are made for the union of the lift requests on that branch. Their candidate pools can grow after the numbers of accepted copies have been fixed.

## Preventing the clipping strike from chasing the penalty

The walk length changes with the clipping strike. Estimating the variation of the probe flags only over a short interval near the last penalty leaves the cost at the beginning of the walk uncontrolled. On a binary two-space with \(K=\langle(1,1)\rangle\) and cost 100 times the support deficit, the optimal symmetric price is \(F_t(K)=\min(t,100)\). There is no difference between the prices at 200 and 400, but the price at 2 is only 2.

For a proposed \(T_j\) compute every upper bound on the later \(L/2\), over the placement and graph histories for that trial. Take \(p_j\) above those bounds, then \(T_{j+1}>2p_j\). Compute \(D(t)=\sum_i F_t(K_i)\) on the **same** nominal flags over these separated intervals. It has bounded total increase. Select a trial at which \(D(p_j)-D(T_j/2)<\tau/8\). A paid flag at \(p_j\) with total deficit below \(\tau/16\) has \(p_j\sum_i\Delta(B_i,K_i)\le\tau\) and works throughout the intervening slopes. Thus the bounded second moment is charged at \(T_j\), the comparisons at \(L/2\), and the single probe score law can use \(q=6p_j+1\). The naive choice of an immense fixed \(q\) unrelated to the gap would lose the factor \(q\sum_i\Delta\).

## Width transfer and the four comparisons

In the thin-edge step one might try to keep a fixed focus and require the profile opposite it to approach the full requested addition to \(o(1/L)\). The strict rectangle has a fixed margin only for a smaller profile. Choosing a new smaller focus after \(L\) sends its inverse mass into all the incidence requirements. I instead start with a slightly larger profile \(P^+\). The requested profile \(P\) is a strict test inside that enlargement for the whole focus. Error in effective width now costs the two deletion bounds times \(\mu(P^+-P),\nu(P^+-P)\), independent of \(L\). The price needed at the positive effective width \(t\) is only

\[
 f(R')+p\Delta(R',K_{t+\mu(P^+)}(P^+))\le t\nu(P^+)+E+\epsilon.
\]

The multiplier from the two rounded sequences of translated increments is \(t/(ml)+t/(mj)\). Use \(l\le k/n+2,\ j\le t/m+2\) to get \(1+t/k\) less \(2m/t+(t/k)(|n/m-1|+2n^2/(mk))\). Taking \(m\) small, \(n/m\) close to one, then choosing the remaining absolute errors as small multiples of \(m\) gives the stated width estimate. The extra unit of rounding avoids an exact ceiling choice for a real input.

The apparent need for a new paired upper estimate at each optimized prefix can be removed. The actual uses are one tilted reference with a neutral factor, two separate reference calls, a compensated tilt on an identified thin trial against a reference, and the two-sided interval between nominal consecutive probe masks against a reference. For the initial flags, penalize the two cylinders separately, then compare the second call with the \(3L\) penalty on their common intersection with the new edge. The cross meet-and-join inequality follows from monotonicity of each of the two penalties under the meet and from its increment being bounded by the increment of the penalty on the intersection. In the last paired test move the reference arguments from paid to nominal, paying the rank Lipschitz estimates on both sides and using the paid clamp on the same scores. This adds at most \(4Rq\sum_i\Delta(B_i,K_i)\le28R\tau\) to \(13R\tau\). No new first-moment error was assigned to this substitution.

To make a paired upper test closed, replace the two factor pressures on its right by *lower* sector readings on a mesh. Arbitrary such readings need not even be convex. Take the maximum over a fixed slope grid of the minimum affine function with those intercept constraints and include zero. Interpolate its vertex values by secants. The two outer slopes are prescribed. Their consecutive differences give positive masses on fixed nodes. The mixed hinge value exceeds the true one by at most the two mesh errors, for **every** choice of certified lower readings. On well chosen readings it also has the required lower bound by rounding a supporting slope. This allows the actual test to compare each product sector against a continuous expression in recorded lower witnesses. Directly minimizing the discrepancy of a supremum and a convolution of two other suprema had no justification by the one-sided optimization theorem.

## What can be returned to ordinary coordinates

The priced terms are deliberately separated from the reference names. In `integration-coordinate.tex` the first method uses an auxiliary duration \(T\) on old components. Intersect one generic flag with one old local flag. The mixed difference table has nonnegative entries \(m_{ij}\). The total discrepancy across all thresholds is bounded by \(\sum(i-j)^2m_{ij}\), which uses two known marginals and one mixed second moment. Equal marginal ranks alone do not identify two lines in a plane. For an old congestion charge at strike \(-T/2\), the excess bound and the old near optimizer give

\[
 \Delta(K,Y)\le 3\zeta+2\theta+(4B+2\eta)/T.
\]

Here \(B\) need only be bounded at the fixed input rank accuracy \(\zeta\), before increasing this duration, and valid at the needed later pressure index. I found no bound close to \(B\) for the returned price from this argument. A second, entirely generic, minimization at two approximated outer names recovers the price against the true cut. It is also valid for two different nonnegative coefficients. Doing all remaining geometry on ordinary coordinates then avoids a new comparison against every optimized product. Multiplying a one-tape local implication by a spectator is legitimate after quotient by a saturated coordinate summand. It is unsafe to treat the specialization of a generic meet as a local meet.

One concern was that an optimized trial between two empirical values might not be a Boolean event, so the distribution of its mass across small patches was unclear. Correct it in rank to any intermediate subspace between the true core and outer parts. For its successive added ranks \(r_i\), a sublist \(J\) claims at most the dimension of the sum of its subspaces, hence at most the occupied mass of its neighboring cells. The totals are equal. Partial summation on the sorted patch multipliers gives both sides of the quadrature bound. Integer alternating paths after outward rounding give a second proof with an explicit dummy cell for a uniform error. These arguments use the price only **before** correction. An unpriced exact meet can cost more than the trial.

## A second return using the empirical expressions themselves

A possible way around identifying old local shadow flags is to return actual increasing expressions. The difficulty is that they can depend on extra tensor positions. The rank of an event on a spectator does not identify a base space. I considered averaging all coordinates after projecting the event to each. That argument fails even for a single tilted line with both coordinate projections full. The correct projections are the grades after intersecting with successive coordinate prefixes.

For ordinary \(U\subset W\otimes S\), put its two copies on \(W\otimes S\otimes S\), each with the unused factor full. Let \(e(U)\) be their normalized rank distance. Filter on the last factor and call the grades \(U[i]\) on the base. The common part of the two copies maps into the common parts of the grades, so

\[
 \frac{1}{\dim S}\sum_i\Delta(U,U[i]\otimes S)\le e(U).
\]

The matching cost estimate goes in the same direction by determinant contraction of each projection. A separate use of the grades of a paid term, with two fixed cylindrical references, returns its full penalized price with coefficient one. The paid term need not itself have a small two-copy discrepancy. To bound the generators and equations of a returned reference, first obtain a row with bounded normalized height and small distance. Use that row only as a reference in a whole call with rank penalty greater than \((3B+2)/\delta\). The old comparison of `b29i:domain` bounds the two-sided matrices of its near optimizer independent of the row coefficients. The latter method also applies to the paid term directly with the two actual rank coefficients.

For a raw empirical event the discrepancy is bounded without a pre-existing ideal indicator. Take the two reference averages \(Z_1,Z_2\). Their cross moment is at least \(1-\tau\) if the distinct-position tests apply across the two copies. The individual second moments are at most \(1+r\), with \(r=R_*^2/m_1+\tau\). This gives \(\mathbb E|Z_1-Z_2|^2\le 4r\). On adding the errors of normalization the two directions have mean distance at most \((2\sqrt5+2)\sqrt r+2\sigma\). A buffer with inner and outer boundary strips and an actual joint incidence of the two increasing expressions now controls \(e(U)\). This is a different use of the trial moments than estimating a single success frequency. If the same physical base carries only a phase relative to a moving external reference, two independently moved references need not have this common cross moment. That reference must be retained or its agreement separately proved. An ordinary realization of all auxiliary gates cannot be presumed in view of `b11o:sep`.

The result is a finite implication. For the first return the mixed old flag measurements or the corresponding directed tests still have to be constructed on the actual unremoved tapes. For the two-copy alternative one needs the ordinary empirical expressions on the two designated occurrences, their common intersection and moment readings, and the scalar width maps on the base. Both alternatives require the charged local tests, price bounds and actual image comparisons there, with the integrated numerical order. No marginal law, isolated compactness argument or single-sector witness resolves those conditions.
