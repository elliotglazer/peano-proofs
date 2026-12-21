# Wave comparison and original path in PA

This is the working record for the proof (`teams/11/wave-audit-proof.tex`). The review (`teams/11/wave-audit-review.md`) separates established dependencies, mathematical repairs and the scope of the checks. The [proposed edits](wave-audit-edits.md) use the ninth revision.

## Where the apparent cycle came from

XIV 209.7 names the ordinary list of XI 150.16. The latter needs a matched construction at positive central order, while the former is used to prepare the ordinary data before any phase is fixed. Reading this as a call to the conclusion of XI 150.16 would be circular. Read the parameters instead. The gates for all numerical sizes, torsion parameter matrices with reciprocal rank multipliers, division choices, both orders of crossing, directions of the propagation tests and the zero-query positions all have ordinary expressions from XIV 209.2–6 and XI 150.13. These expressions exist before knowing which ones a path will need.

The phases are specified in two stages. The first reference gives its angular grids only after the ordinary library is present. Use the numbered hull with those grids and the old names before shrinking. At cell mass $p$ and $v$ independent factors the absolute budget is proportional to $p^v$. There is no claim that an arbitrary old neutral subset is conditionally independent of these cells. Supply gates by separate factors. The profile slots then use the actual choices of phase, common periods, evaluation windows and their pullbacks. X 134.13 proves the old comparisons on this system and allows the enlarged list of fixed competitors. The latter uses the enlarged determinant excess bound.

CE 9.9 also cites XI 150.16. CE 9.5 and 9.7 with SR 1.1 already supply the wave inequality, including the overlapping mirror. They need the actual angular system and the full growth estimate. Radius eight suffices to read the translated coefficients. The particular exclusion of the circle uses the deleted cusp bound before choosing the group. I checked the dependencies separately because using the calibrated energy at that exclusion would put the desired conclusion among its own inputs.

In the projection part of XI 150.16 the high and low estimates are on fixed earlier cuts and fixed translated approximants. At a new stage fix the earlier width increments, height loss, suffix and phase cell. A single failed pair at each of $N$ disjoint candidate windows would cost more than its total allowance when $N>\sum B_i/\xi_i$. This only needs VII 96.1, 96.3, 96.6, 96.16 and X 136.4–6 on the actual chart. Preassigning a tiny projection error before knowing the number of increments has no justification. The finite revision handles the multiplicities. CE 9.9 can then be used for the layer calculation of VII 93.27.

## Width calculations tried

A tempting shortcut was to use one high numerical width to make every raw top optimal. This can lose the entire degree. At mesh index $a$, let the slope measure be
\[
 (1-a^{-1})\delta_0+a^{-1}\delta_{-a}.
\]
Then $v-H(v)=\min(1,v/a)$ at positive $v$ in rank one. Taking the numerical supremum first gives one, taking it after the mesh gives zero. The low mass tail is really present before the limit. This is why the proof uses the decreasing upper readings of VII 93.20–22 on the restricted variables.

For a variable $X$ and finite shift $I$, choose the price $p$ above $4(1+|I|)(1+|d(X)|)/\eta$ with limiting excess below $\eta/4$. After a common mesh choice the optimizer inside $X_a$ loses rank at most $(1+|d(X)|)/p$ by nonpositivity. Its degree is bounded below by the limiting degree up to the finite approximation error. Keep the full targets of its equations so that the shrunken variable is a genuine restriction. Products and projection charge the lost codimension times the other ranks, then subsequent finite prices and inverses of normalizations. This derivation explains why the proof never estimates the change of an arbitrary degree from rank distance alone.

For each fixed compact probe box the endpoint difference $d_p^x(A)-h_x(A)$ tends uniformly to zero. The fixed-price modulus comes from approximating $A$ in rank to precision divided by $1+p$. If the uniform bound fails choose a sequence of strict counterexamples. Every fixed earlier price still fails weakly at its one filter limit, contradicting the infimum. This works on singular probes too. It does not yield a common rate when the spectator dimension changes. In IV 37.16 the spectator count is chosen before transverse thickness and before the coefficient precision on that large system. This is exactly the available order.

For the ordinary layer walk, if the before and after residuals each belong to $[0,B]$, their difference has modulus at most $B$. Take $B=4C_e b_i^2/L$ at a whole wave and its mirror. No factor of two or subdivision count is needed. The extra unit above total mass is used at the layer step with auxiliary masks. Earlier effective widths use positive $t$ at $\mu(P)+t$. Widths can be large after any fixed earlier support because the uniformity assertion in VII 93.26 fixes the old background first.

## Pair estimates and a failed calibration shortcut

The relative error
\[
 E=16^r(5\eta_V+2\eta_K)/(8^{-2r}(r!)^4(11/7)^r)
\]
must be small compared with $\ell^2$ at mesh length $\ell$. A scalar perturbation $v_1^2$ on the shrinking support has size $O(\ell^2)$ but changes the average second derivative by two. The scaled error of III 34.18 enters before this division. Its small-index alternative matters at fractional spread. The $C^3$ beta density has score second moment $48/\ell^2$ and second derivative integral at most $288/\ell^2$. Its support can be inside $(-1/4,1/4)$ before the background is increased. These facts give explicit tolerances for the actual one-pair prescription, without assuming a rate in a parameter-dependent determinant asymptotic.

For an off-diagonal probe I first considered differentiating the rank in a general mixed direction twice. This is unnecessary. The moving upper call at the zero last pivot controls $\mathbb E(\Lambda_x-rx^*\Pi x)_+$. The trace from the diagonal derivatives and the complementary unit direction provide the missing side of the mean. An operator error $\le r/55$ keeps $|G_{12}|\ge r/55$. The uniform variance bound follows since the uncentered law lives in $[0,r]$ for a unit probe. For a single-sided sign vector, apply that estimate to each pair before adding, so the scaled variance is linear in $R$, instead of the quadratic bound obtained by using just the norm of the entire word.

## Sparse comparison

The common second variation at each arity comes from VII 93.15. There is one shape and one filter on its coefficient sequence. The elementary signs of the coordinate probes are harmless since the rank-one matrix is unchanged by a right unit rotation. Factorization at diagonal perturbations on two different matched pairs gives exact product derivatives. In particular there is zero discrepancy on different-pair coordinates on this limiting table.

Let $J$ support $y$. The horizontal convolution with an arbitrary centered spectator shows $F(b+s,y)\le\epsilon\|b\|^2\|y\|^2$ with $b$ on $J$ and $s$ off it. The shorter near-optimizer lifts because the visible test vanishes on the spectator. These two uses concern different domains. At disjoint supports the sign average of $F$ is zero, and its upper bound is zero, so every sign assignment gives zero. Now the polynomial in $t$ at $b+ts$ has vanished quadratic coefficient and is bounded above for all rational $t$. The linear coefficient vanishes. Restricting and extracting coefficients in each direction removes all monomials on unequal block sets.

On support sizes one or two in each argument there are at most four relevant sign choices after the two overall signs are removed. An average at least $-4\epsilon$ and an upper bound $4\epsilon$ give a lower bound $-28\epsilon$. The two-block terms have one symmetric bilinear form by permutation invariance. Polarizing their sum leaves the coefficient $42d^2\epsilon$ in the final estimate. I keep the looser $256d^2\epsilon$ for the rest of the calculation. The shortcut of retaining a fixed small residual $\tau$ on all disjoint coordinates fails already for
\[
  -\tau\sum_{i\ne j} x_i^2y_j^2 .
\]
With balanced signs and amplitudes $N^{-1/2}$ the ratio to the intended tensor error is $\tau(N-1)$. A mesh-independent approximate calibration would therefore require another argument.

## Conditional record

The actual grade weights are $w_\pi f_\pi s^k$ with $k$ active pairs. Conditional on a sector the active law is a product of the original success-weighted pair laws. All retained left and right sets are fixed, so the centered location score is independent of which pairing was used to write it. The sector score on the original flag depends on no noises. This allows the covariance estimate before dividing by the small grade weight $Q$.

In the derivative of an integrated preimage keep $2Q$ fixed. A numerical rank error $\delta$ before division in each of two samples costs $\delta/(Q|t|)$ at step $t$. Choose the Taylor step using $Q$, then the rank accuracies. A normalized error bound against the earlier unconditional distribution could not replace this calculation.

At a fixed pair choose the left multiplication $u=\overline{G_{12}}/|G_{12}|$ on every right input. Both Hermitian cross factors become the same positive real scalar. The sector sign is common on all right positions. Therefore the real polarized score and the centered Hermitian mixed entry agree even for two correlated columns. The diagonal tensors are constant across sectors. The two off-diagonal tensor positions are orthogonal and contribute at most six times the common fourth-moment factor. Add the bound of 64 for the squared lengths. Division by four in the scaling gives $70/4\le18$. The signed permutation symmetry was used for the native density before this linear evaluation. Invariance under a nonpermutation left multiplier would be a stronger and unnecessary statement.

The arithmetic gain in IV 37.13 alone is insufficient for the joint sign choice. The later loss includes $D_*/\sqrt n$ and $4/p$ from IV 37.27. These are harmless with $c,d_*$ fixed, then the pair and recording tolerances, then sufficiently large $n$. A tiny $Q$ affects the numerical precision but stays out of the coefficient lower bound.

## Breaking the dependence between rounding and the cover

The two directions of dependence are easy to miss. XI 151.11, lines 14708–14716, permits choosing the equal-column count $L$ after budgets for auxiliary tests and covers. XI 151.13, lines 14948–14958, counts the resulting intervals before the tolerance in XI 151.3 and hence before a cover. The loss in XI 151.4 is $v(w)+2s\eta$. If $s$ counted each repeated column separately in that loss, enlarging $L$ could invalidate the previous cover choice. An argument based only on enlarging both parameters successively has no termination guarantee. This is a question about the available estimates.

There are two ways out. Exact weighted columns from XIII 186.9 work when the prescribed path operations are available on real rank multipliers. For ordinary equal columns I chose a single refinement of all the cumulative intervals for the earlier histories. A common parameter $u\in[0,1)$ specifies a complete list of choices, one for each possible earlier history. At most 32 outputs per history give at most $1+31|\mathcal H|$ positive intervals. The earlier histories are identical in law across columns. Thus conditioning on a realized history takes the correct marginal, and choices on histories that never co-occur need no independence. Use independent copy parameters for independent rows.

For each resulting single-column filtration, keep all later pencil outcomes and all actual earlier means. Choose one factorial cover on this finite union. Let $s_*$ be the greatest grade count on one such column. A grade on the repeated object is the same single-column quotient multiplied by $1/L$ when the copies are ordered first. In particular once a single-column comparison has been established with loss $\eta$, its repeated use has loss $\eta/L$ in total units. This follows on the prescribed evaluations because the scalar maps there are direct sums on the copies, even for a prefix mixing several line summands within one copy. For the associated call calculation, grading handles competitors that mix copies. Thus the error over $F$ requested sublists is bounded by their actual averaged variances and $2Fs_*\eta$. The variance is available independently of the choice function because the old law is unchanged and pencil contributions have zero centered variance.

Only now choose the number $L$ and use parameter values $(i-1)/L$. Every outcome belongs to a half-open cumulative interval. Its count differs from $L$ times its length by less than one, including the endpoints at zero and one. This preserves the conditional moment allowances of XI 151.11. The discrepancy in total predicted dimension is controlled after summing over the columns. It can be wrong on a single column, which is why the absolute-error bound should be applied once to all grades. The individual grades and their means must remain available in the mixed degree calculation.

## Dependency boundary

The supplement uses the PA interpretations of the cited comparison and field results. There is no new proof here of the modularity theorem, the existence of the original unphased library, or the transfer of later selected moving words. The XI and XIV references in the paper distinguish these stages. The proof of the original comparison ends with the common hypotheses for the first path. The actual spectra on an arbitrary new selected product, and the proof for its blank, require the separate prefix and preservation arguments. The counterexamples in this record target shortcuts. They do not contradict the stated estimates with their specified orders.

There is a second chronology distinction. Scalar formulas, placement rules and their shared incidences must be on the old list before taking a cover. An actual regular grade preimage can reference the resulting cover. XIV 204.15 allows its witnesses to have precision depending on the final finite history. Static requests before the cover and adaptive witnesses after it resolve that dependence. In PA the relevant sums, suprema and choices are fixed arithmetic predicates in the tables. Taking ever more distinct truth predicates for the increasingly long histories would not be justified.
