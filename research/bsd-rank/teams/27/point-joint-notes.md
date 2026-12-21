# Working notes on the unfilled point test

Proof (`teams/27/point-joint.tex`) · Verification (`teams/27/point-joint-review.md`) · Exact checks (`teams/27/point_joint_checks.py`)

## What has to be simultaneous

The target in [point-rows.tex](../../../../releases/bsd-rank-v1.0.0/point-rows.tex), lines 77–131, asks only for a mean real table with small trace and entry sum. Lines 157–178 distinguish a variable base with a terminal box from a displacement at a fixed base. Neither choice is forced once one has a sufficiently large rational base and an upper bound on the kernel at a containing split. The older mixed isomorphism argument b08:irmixed (`teams/08/interval-audit.tex`) requires imposed mass exactly equal to the base. Substituting an unfilled target there drops a kernel of rank \(w-\mu\).

Keep the old unmarked reference, one common point layout, the same exceptional set and one level and direction in the price menu. All eight masks are fixed in the arithmetic system. For each orientation the target charge, the signed section charge, the generic kernel and the local image must belong to one evaluation. Their direct sum divided by eight is an efficient convention for one test. It would be wrong to add eight lower bounds on different local projections of a single shared source without taking the direct sum. Within each orientation the same section must evaluate on *all* its boxes.

## Which term makes the excess width harmless

For \(Q\) the target with mixed increment, write \(d(Q)=w\nu+\mathcal R+L\). Put \(c=-\nu+\tau/J^2\) using a positive integer \(J\). The lower split \((-I,-I)\) has rank \(w-\tau>\mu\). The upper split \((J^2 I,J^{-2}I)\) sends the mixed kernel into copies of the pure evaluation kernel tensored with the horizontal line of slope \(\tau/J^2\). The relevant input is b16:paufocus (`teams/16/pa-unfilled.tex`) on the *whole* imposed profile. A slope estimate just on the containing section would miss the term \(-\nu\).

For the resulting evaluation, a rank-\(u\) generic deficit in the target and a weighted local cokernel bound \(\Lambda\) give
\[
 d(X)+\Lambda-d(Y)
       \le d(K)+(p_0+D_*)u+P_Y(p_0).
\]
Here the isogeny is onto the saturated image. In the limit \(u=0\), \(d(K)\le c(w-\mu)\). Moving the affine target term to the other side leaves precisely \(\Xi-\mu\nu\). The error \(\tau(w-\mu)/J^2\) is small for one fixed \(J\) selected before the coefficient index. The target put uses a strike picked on the limiting target before that index. No signed-kernel lower slope or universal unit-price argument enters.

I kept the ordinary presentation (`teams/16/pa-receiver.tex`) through its actual continuation. The comparison is generically defined by the section radix. The next local test still uses the old diagonal. Pullback uses one target copy for each box. An auxiliary section at the extended width may vary with the box. The original section cannot vary with it. A target top deficit \(a\) costs at most \(D_* a\) in the local inequality, and a bottom deficit \(b\) increases the generic deficit by at most \(b\). The new kernel lies in the previous one by literal factorization, so its maximum \(d(Z)-c|Z|\) over subcuts does not increase.

## Why the trace is cheaper than identifying the matrix

The first proof strategy would have read all real off-diagonal coefficients on every grade, identified the tape matrix for each orientation, and then removed all imaginary rows separately. The determinant comparison sees their contraction with an external column common to all four orientations. Thus one needs just their **mean**. The separate full calibration band has height \(1/2\), log length \(1/16\), mass \(m=1/32\), and moment \(m/2<M\le m\). It has no role in evaluating the imposed mask.

The right direction menu \(qb\) on the receiving chart goes with \(z_q=\sqrt R\,\kappa\bar q\gamma\) for the raw translates. For \(v_q=\bar z_q\), all four vectors at one sample satisfy
\[
 \sum_q v_qv_q^{\mathsf T}=RI_4 .
\]
Sampling on a common partition therefore removes the centered terms on every piece. No angular covariance on one profile, individual isotropy, vertical links, or recovery of a small grade divided by its mass is needed. The three probe forms give two norm identities for the column errors. If the squared sampling discrepancy on the full band is at most \(\delta\), the averaged ordered tape row is bounded by \(4\sqrt{h_i h_j m\delta}/M\). Cancellation must take place before absolute values in the four-direction average. The diagnostic has nonzero individual values in all 432 tested substitutions.

The pure height table \(V^{(q)}\) is positive semidefinite from monotonicity of rank on squares. Its diagonal is already \(h_i\). The determinant has leading block \(I_3\), one fixed right column \(u_{ij}\) and the ordered tape row up to one common signed permutation. Its last entry contains \(q_{ij}^{(q)}-V_{ij}^{(q)}G_{ij}\). The sign mean reads \(-\sum q_{ij}^{(q)}\) on the same section. Averaging before solving for any off-diagonal leaves \(V=\frac14\sum_q V^{(q)}\) with \(\operatorname{tr}V=\tau\). No conclusion about equality of the four matrices is needed for this use.

## The failure of direct rank substitution

The arithmetic receiver (`teams/16/pa-receiver.tex`), lines 1005–1113, correctly treats a numerical difference of lengths as an approximation even when the rank references fail incidence. It does not assert a quotient at these approximate inputs. Two problems arise when trying to obtain an actual map instead.

* Small rank changes alone do not bound degree below. A line of very negative slope can have arbitrarily small rank in the normalization.
* Restoring one arrow by shrinking the source and enlarging the target can destroy a previously restored inclusion. For \(L\xrightarrow{1}L\xrightarrow{1}L\), start with the subspaces \(L,L,0\). The first arrow is already respected. The next comparison changes the cuts to \(L,0,L\).

The solution in b27jt:sort (`teams/27/point-joint.tex`) is to use the same comparison for every composite, in order of the source. On \(i\to j\), put \(U'=U\cap F^{-1}V\), \(V'=V+FU\), with the old source in the join. The two rank changes agree. If \(b\) units are lost from the source reference, at least \(b-[FR_i:R_j]\) are gained at the target reference. The total rank penalty grows by at most \(2q[FR_i:R_j]\). The degree sum does not decrease for integral arrows, since the removed quotient maps integrally and generically isomorphically onto the added interval. When the later source shrinks, images from earlier sources are protected by the composites already processed.

This extends the station price comparison (`teams/27/station-prices.tex`), lines 30–192. At two prices \(q\ge2p\) the objective loss plus the gap of the two pressure sums controls both total movement and the new excess of the prices over the degrees. One pays by distinct endpoint name. Repeated occurrences enter only when multiplying the final errors. The argument is acyclic and does not construct invariant optimizers for a cyclic system.

## Recovering the actual charges

For the last diagonal alone there are four cuts \(B\subset A,\ D\subset U\). Sort these with the two arrows under the fixed ambient diagonal. The literal local length is
\[
 \ell(\bar U)-\ell(\bar D+\bar F\bar A).
\]
One cannot replace the second term by the reduction of the generic join \(J=D+FA\). For example let \(F(t)=(t,t)\) and \(D=\langle(1,1+p^a)\rangle\). The saturated join is the plane, while the local cokernel length at precision \(p^m\) is \(\min(a,m)\).

For the signed charges there is a stronger option in b27jt:separated (`teams/27/point-joint.tex`). Sort the original pure tape ends with all the pure coefficient entries of the separated matrices and the diagonal. Use the same name on repeated copies. The coefficient maps are fixed on their containing neutral tapes. Then tensor with the actual ordinary factors. This preserves the split commutation even for a horizontal arrow whose graph costs a positive amount in neutral coordinates. Apply the following identity with actual measured preimages of the kernel and saturated image,
\[
 d(J)+d(K)-d(A)-d(D)=\lambda .
\]
The old loss \(\lambda\) can first be made small for the strict composites. The sorted loss is nonnegative, and upper envelopes for the new \(J,K\) and accurate degrees at \(A,D\) now give lower bounds for both \(J,K\) separately. This retains the prices of the recomputed signed kernels. The same reasoning would generally fail for the mixed evaluation, whose positive loss is the signal. Its kernel uses the one-sided clamped pressure b27jt:oneway (`teams/27/point-joint.tex`) instead.

## Order of accuracy

Fix the layout and level menu, common \(w\), requested scalar tolerance, the two split paths, the calibration box, and the required durations. The full modular input is used for the raw four translates. Choose the internal second adjustment after the actual unadjusted ranks and before its last normalization. Choose the joint coefficient index with the prices and losses on the original list, then a common continuation increment. The final target put uses \(p_0\) chosen earlier on limiting targets. The clamping and endpoint envelope prices may be much larger and depend on the actual continuation. Their coefficients multiply rank errors. The sorting tolerances can therefore be chosen last.

The mixed determinant comparison costs \(6\eta\). Adding the measured section and contraction, then the measured target and same old degree, costs \(2\eta+2\eta\). The old price costs \(\eta\). One extra \(\eta\) suffices for prescribed scalar enclosures. At \(\eta=1/16\) the total is \(3/4\) and the separate angular loss remains \((r+1)\beta^2 I\), already in the scalar test. The pressure and arithmetic limit supply is still required. Only the explicit manipulations of given tables are claimed in the weak fragment.
