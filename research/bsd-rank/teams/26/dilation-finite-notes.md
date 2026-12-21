# Working notes on the upper wave comparison from mean prices

## What the old argument needs

For the wave \(P\) the relevant upper assertion is the production of one \(Y\) on the tape of width \(w\) with

\[
 f(Y)+m\Delta(Y,K_w(P))\le
 U+\epsilon,\qquad
 U=(w-\mu(P))\nu(P)+r|q_P|^2+(C'+F')\delta(P)^2 .
\]

Here \(m\) may be chosen after other geometric constants. On the chosen multiplicative level \(qP\) the empty-old calculation already gives the correct *centered* right side multiplied by \(q^2\). Its term lives on the tape of width \(2w\). Changing only the target, by rank continuity at this stage, would cost \(O(m|q-1|)\) and would still leave the wrong width. A uniform bound on the mean of the slot prices does not give the same bound on a small initial fraction of levels. Conditioning the average on such a fraction \(h\) can cost \(1/h\).

Two exchanges change the width and the level. With \(R(y)=e^{y_0}\) and the positive scalar \(q\) central, the transformation \(D_qP(y)=R(y)^{-1}P(y^{-1}q)\) has mass \(\nu(P)/q\), first weighted mass \(\mu(P)\), square \(P/q\). Starting at \(qP\) gives \(P\) on the second pass. Monotonicity in the first penalty allows the two drops \(2a\to qa\), \(2w\to qw\). There is no need for an optimizer at the intermediate kernel if the whole term on the first product survives the next exchange.

## Replacing the tilt inside each exchange

The critical test in `b10:wdupper` comes after replacing many local penalties by a single generic penalty. On a fixed chosen path one has an incumbent \(Y\supset A\otimes C\) and a small low cut \(Z\subset T\). The bound just before the tensor call estimates \(mV_0(Y,0)\) by the score on \(Y\cap(Z\otimes C)\), where \(m\) is the codimension of \(A\). This suggested repeating the estimate for many \(Z_i\). The temptation was to find disjoint *windows* with these costs. What is required is independence of the generic \(Z_i\), which comes from a single full low band. Keep the window in each inequality if desired. In each inequality the term \(f(Y)\) is charged once again. No sum of local excesses for the same two cuts at overlapping places is being asserted.

Take a scalar band of width \(c\), height \(u/c\) and total mass \(u\). Mark \(N=\lfloor u/m_0\rfloor\) disjoint subintervals of mass \(m_0\) just above the upper focus mass. Leave out one when forming each kernel \(Z_i^0\). All other kernels vanish on the missing interval. The intersection of \(Z_i^0\) with that condition is zero by saturation of the full band. Thus a rank-\(m_0\) direct family is available. The approximants need only total defect \(O(N\xi)\). On \(U_i=Y\cap (Z_i\otimes C)\) the excess of the sum of the ranks over the rank of the sum is at most \(v\kappa_0\) with \(\kappa_0=\sum|Z_i|-|\sum Z_i|\). Both the cost and the penalty for leaving a common target are subadditive. This produces a new comparison term on the product.

There was a timing problem in the first version of the low-band argument. Trimming every subinterval boundary would force a trim thickness of order \(1/N\). Since the log support of a focus is chosen before its height, \(N\) was not yet bounded at this step. For each omission there are exactly four relevant boundaries, the ends and the two sides of the omission. Remove strips of width \(c\delta/(64u)\) about those alone, and take focus log radius at most half this value. On the retained part a duration \((u-\delta/4)/c\) is possible, with a gap for the height of the focus. The remaining loss \(u-Nm\) is absorbed by \(F_0/m\), which is bounded independently of small focus masses after its own relative price test.

The star of new widths can now be chosen from the prescribed base penalty without knowing the level mesh or the number of orbit cells. Only the error in the upper replacement and the lower rectangle count enter. A finite value \(B\ge2(1+nv)\) suffices on the incoming leg. The selection tree and the scalar cuts can use smaller tolerances after this count. An existing spectator stays on the same side of every cylinder. Division by its rank leaves the step estimate unchanged because the long-interval comparison is made first in the common coefficient quotient.

## Why the raw phase needs its own construction

A slot lives on the raw sphere even when the pulse action covers just a circle or its normalizer. A useful normalized coordinate on an orbit is \(h(\gamma)\) with \(\gamma=a(c(\gamma))h(\gamma)\). The metric of a chart can be controlled on a small label patch. A cost for multiplication of a slot by a rapidly changing choice of section would be a stronger input. Freezing the section separately in each label cell avoids it. For the normalizer the label \(vv^{\mathsf T}\), \(v=\gamma i\bar\gamma\), is essential since the disconnected component sends \(v\) to \(-v\).

The finite version of the common frame is a rank statement. On two high scalar frames strengthen the condition outside the given label cell by continuous majorants at tiny added mass. At the same disjoint late bands impose vanishing on the compact outside region, separately on each high kernel. The individual loss bound is needed here. Just knowing the sum of two colengths is not enough. The strengthened sum vanishes on this common outside part. Its rank is at most \(\beta l\) up to the chosen strip and frame slacks. Each high kernel already has rank \(\beta l\) to this accuracy. One cheap approximation on a very low frame therefore suffices for all the tested frames at this width. Completing any subbox to a frame proves the requisite outside vanishing on that subbox.

On the restricted factor the lower colength test uses three disjoint time regions. Use the proposed mask on the given cell, a scalar filler on that cell and a scalar frame on its complement. Every orbit sees at least the width, independently of its label. A small extra pulse gives strict excess. Taper outward by small rank error on all boundaries. This proves the conditional kernel rank, including above saturation. No disintegration at an individual label is needed. The approximating factor may have very small positive cost even though its nominal counterpart has no assigned degree.

For the focus price use a fixed buffer protecting the entire cell and the inner angular patch. This bound enters before the height. The arbitrary inward error can then be prescribed after the long durations. A transport test can lose the boundary strip on both sides, paid against the durations. This latter loss should never be put in the inward price bound and amplified by reducing the focus height. For actual outputs there are two different discrepancies. After paying the defect of the actual output map to its saturated image, there is still the length of \(\bar V\cap\bar K\) modulo \(\overline{V\cap K}\). On available approximants this is the determinant excess of the pair. The high errors can reject a bounded number of disjoint candidate windows, while the low comparisons use small prices on one path.

## Returning the pieces

Taking all projections of \(X\) to the summands would count a diagonal line twice. Instead for \(A_i=\sum_{j\le i}V_j\) take

\[
             X_i=((X\cap A_i)+A_{i-1})\cap V_i .
\]

The defect \(\kappa\) of the sum of the \(V_i\) occurs in the total rank of these outputs for every \(X\). It cancels in comparing two inputs by their meet. For the targets this costs at most \(\kappa\) once. The cost bound uses submodularity twice with the intermediate cost of \(A_i\) telescoping.

There are three versions of the return.

1. On a product with additional copies of \(S=T(2w)\otimes T(a)\), use the piece \(S_i\) at the first occurrence preceded only by complementary \(S'_i\)'s. Each piece can use a different such sum. The leftover rank decays geometrically since \(|S_i|/|S|\ge\beta_*^2/4\). This needs product tests on the extra words. For genuine neutral coordinate spectators a single projection onto a copy followed by its kernel also gives a direct extraction after finite repetition.
2. With a final one-reference upper comparison, test the competitors obtained by replacing the \(i\)th part of a split base incumbent on \(S_i\) only. Use \(S'_i\) with the entire incumbent. After division by \(|S_i|/|S|\), every mismatch in the full target is magnified. It would be wrong to put the section oscillation or the omitted mass inside this division. Include a discarded-union piece and use the exact cuts \(V_i\cap K\) first. Their sum approximates \(K\) arbitrarily well for each fixed partition by the full mass identity. Only after cancellation compare the local targets to their frozen versions.
3. The mean itself gives a return with only two untwisted tensor tails at each tested slope. This calculation follows below. It requires no cylinder comparison at a generic target, nor any additional tensor powers. The trials on the pieces are all taken on the full original tape.

## A critical coefficient of two

Let \(B\) minimize, to the needed slack, \(f(B)+t\Delta(B,K)\). With \(S\) neutral of rank \(R\), write \(B'=S\otimes B\). On \(A\subset B\) the comparison to \(B\) gives \(d(A)+t|A|\le d(B)+t|B|\). On extensions \(A\supset B\) it gives \(d(A)-d(B)-t(|A|-|B|)\le0\). The errors are the comparison deficits. These are just the two ordinary interval excesses. Taking their unweighted product bounds with \(S\), inserting the meet and join of \(B'\) with the amplified witness \(X\), and adding gives

\[
           R f(B) \le f(X)+t\Delta(X,B')+\text{errors}.
\]

If \(X\) is close to \(K'=S\otimes K\), the triangle inequality now costs **twice** \(t\Delta(B,K)\) in bounding the unamplified objective. One copy is the direct objective. The other is the cost of moving the product comparison from \(B'\) to \(K'\).

A first attempt at absorbing this used a dyadic plateau for the prices \(E(t)=F_t(K)\). It assumes the required bound on \(E(t)\), precisely what has to be proved here. Instead take one amplified upper witness at a large \(p\), with normalized cost plus \(p\) times its distance bounded by \(U+o(1)\). On every lower \(t\) we obtain \(E(t)-U-o(1)\le 2t\delta(t)\). The comparison of prices at adjacent levels bounds \((t-t')\delta(t)\) above by \(E(t)-E(t')\) plus the witness deficit. A retained positive excess at \(m\) forces growth like \(\sqrt{t/m}\). A naive dyadic discretization loses the exponent since \(\log_2(4/3)<1/2\). At \(t_j=m j^2\) the factor in the reverse recurrence for the excess divided by \(j\) is exactly \(1+1/(2j(j-1))\). Its product is bounded by two by the finite reciprocal estimate. Thus a positive excess forces \(E_j\ge \epsilon j/4\) for every \(j\le J\).

The arithmetic of the mean matches this critical exponent exactly. A target perturbation of size \(Ms\) costs at most \(t_jMs\) on the \(j\)th comparison. At dyadic \(j\) use the disjoint ranges \(c/(2j)\le s<c/j\), \(c\le\epsilon/(32mM)\). Each range has mass at least \(c/(4j)\) on the fine grid. Its contribution to the total mean is bounded below by \(c\epsilon/32\). More than \(64(C+1)/(c\epsilon)\) such ranges contradict a mean bound \(C\). The single high price \(p\) is computed from \(C,M,\epsilon,m\) before taking the mean grid and the amplified wave comparison. This is not an argument about integrability at a limiting endpoint.

The mean is present before the choice of the good level in either level sort. Transport every midpoint witness at the cost of the entire transport loss on its enclosing box. For this rough mean no suffix estimate is needed. The sum of these full losses is fixed independently of the number of levels. On a common grid the normalized rank errors in the mean may be taken below \(1/(2p)\). A single good level at width \(2w\) and the whole mean at \(w\) can therefore coexist. The expensive amplified comparison is used once.

I first proved this for \(S^{\otimes M}\). The more economical version uses only \(S\) and different \(B_{ij}\) for every cell and slope. Use the two tails on the product against \(X=U_i+S'_i\otimes B_{ij}\). The cost of the second summand cancels the part of \(Rf(B_{ij})\) coming from \(S'_i\). The distance of \(X\) from \(S\otimes B_{ij}\) includes only \(|S_i|\Delta(K_i,B_{ij})\) plus replacement and complement errors. On division by \(|S_i|\) the coefficient of this distance is still \(t\). Sum the resulting objectives before the recurrence and use the ordered splits of the mean trials. The mean coefficient \(M\) and the critical factor two are unchanged. The errors from complement and tensor tests are made small after the lower bounds on the masses are known.

## Lower estimates and projections

For the lower calculation with a right balancing interval alone, the terminal price no longer has a small reference term. The low-height iteration instead yields \(f(Y)\ge\nu(P+Q)|Y|-D_*|Y:K'|-\epsilon\). For the actual image annihilator one has \(|Y|\ge |X|-\mu(Q)-\rho\) and \(|Y:K'|\le|X:K|+\rho\). Paying the total symmetric distance in the second relation would multiply the missing-rank coefficient by \(D_*\), potentially large when the actual width is large. With the directed estimate the coefficient of \(|K:X|\) needs only the duration coefficient and \(\nu(P+Q)\). The coefficient on the other side can still use the width. This is the distinction needed for an initial negative tail in `b08:fowave` and a terminal positive tail on a bounded probe in `b10:cwgrade`.

For a single paid flag it is safer to pick one gap across a window of dyadic indices. With \(p=AT\), \(A=2^h\), test the sum of the increases from \(T/2\) to \(p\). Each adjacent increase appears at most \(h+1\) times. Now the upper prices at all slopes are available, so the plateau argument is valid. Sorting the near trials costs no total objective. The error \(p\sum_i\Delta(B_i,K_i)\) is small and both slope tails beyond \(T\) are small on the paid grades. The length choice \(N=DT\) can be imposed with \(D\) fixed before \(A\). A rank penalty \(2p\) at the magnified scale then corresponds to \(2Atc/D\) at the original scale. Taking \(N\) quadratic in \(T\) instead spoils the corresponding rank comparison.

To avoid pricing isolated angular masks I used a buffered trial \(E_i\), corrected by replacing it with \((E_i\cap O_i)+C_i\), and intersected it in the source with the entering affine wave. The nominal kernel of this intersection is the sum of the two individual kernels since the two rows together inject. Fit **one** enclosing box at a time by using short log subbands. The common refinement must include the Boolean labels used for the trial. Merely knowing the mass of each trial separately would not give the needed kernel identity.

A basic warning for projections is the binary even-parity plane in dimension three with cost ten times support size minus ten times rank. Every nonzero subcut of this plane costs at least ten. Its hard call at strike two vanishes, while the full ambient at distance one has call six. Thus a small distance from an unpriced target cannot be charged at strike alone to change a hard call to an approximate one.

For a soft projected difference there is a different way to avoid actual grade degrees. With \(U=B_i\), \(V=B_{i-1}\), make a finite convex envelope of \(d(Y)-d(U)+x(|Y|-|U|)\) on lifts between them, and use its secants. The signed moment is \(C_i(T)-C_i(-T)-T(|V|-|U|)\). The absolute moment is \(2C_i(0)-C_i(-T)-C_i(T)+T(|V|-|U|)\). For the whole paired upper test lift the actual term by adjoining \(U\otimes E\). Its degree gain is bounded by submodularity, and each directed loss of the join is the sum of its loss on \(U\otimes E\) and the loss on the new grade. The constant and linear terms cancel against the total mass and first moment of the opposite score list. This still uses a paired whole upper test on the original neutral ambients.

Finally charge the joint incidence by a single directed rank penalty. If \(X_i=X_{i-1}\cap(B_i\otimes E)\), the codimension of \(X_i+(X_{i-1}\cap Z_0)\) inside \(X_{i-1}\) is precisely

\[
              |X_{i-1}:Z_0|-|X_i:Z_0| .
\]

This telescopes through all the grades. Charging the original loss at every new patch would change the penalty by the number of patches. Integration and resetting a configuration at one fixed finite penalty are separate geometric requirements. This calculation alone gives the projected difference.
