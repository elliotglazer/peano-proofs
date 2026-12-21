# Point columns after restriction

Proof (`teams/27/point-profile.tex`) · Author verification (`teams/27/point-profile-review.md`) · Finite checks (`teams/27/point_profile_checks.py`)

## What is being measured

For a vertical rational point row \(\lambda_i\), a horizontal ordinary row \(\mu_j\), and a regular receiving grade \(J\), the missing information is the ordered cross term of the degree. Put \(p(z)=\sqrt{R(z)}\,\omega\gamma(z)\), where the common left unit \(\omega\) is chosen on the coefficient family. The goal is the complete quaternionic entry \(H_{ij}\int_J p\,d\theta\). Its real part is the slope drift. Its three imaginary components are the negatives of the ordered probe readings in the bracket convention of b16:sentries (`teams/16/scaled.tex`).

Two appearances of a profile have different uses. The first is a narrow terminal cap on an old slot, where \([k]P_i\) is read by a packet. The second is an arbitrary receiving profile, possibly the entire phase space. Restricting the second one to the cap changes both its mean and its second moment. For example, on an increasingly small cap at the unit, the square of the real coordinate approaches one. On the entire full group or normalizer the mean square is \(1/4\).

## Recovering a cap on an old slot

The raw coordinate \(\gamma_*\) does not have to be Haar on the sphere. On one invariant continuity cell, left multiplication of the chart by any group element leaves the chart proof unchanged. Subtract the new histogram away from the cell. The restriction to the cell has invariant integrals against all Lipschitz tests. Finite quadrature then gives the Haar law there, multiplied by the original cell proportion. One can retain a positive-proportion child with a strict lower bound at each refinement, obtaining \(\omega\) from the inverse chart multipliers on that branch. This also permits an atom of the invariant coordinate on a prescribed old face. One only moves newly chosen faces.

A steep age ramp cuts out an upper angular level in the chart. Intersecting with the invariant cell costs at most one additional full-box price on the discarded side. The age variable removes an equality set at the ramp strike, with no assumption on the angular marginal at a single point. At critical width the retained upper tape cut is an intersection of the tape projector and the ramp kernel. The lower cut adds the full-box point kernel. These are matched by b12:pmatch (`teams/12/point-descent.tex`) and the old operations. A critical generic isomorphism at the translated box controls the translated preceding price through the matched tape-cut degree, so no new optimizer or new shape is needed after translating. The support and uniformity agree with b16:scap (`teams/16/scaled.tex`).

Fix the positive lower mass for one accuracy before decreasing the bandwidth. Choose scaled spans, grid, depths, multiplier and age in the order of b16:spacket (`teams/16/scaled.tex`). In particular the age can pay for factors \(k^2/(\delta\sigma)\). Its final value depends on all the prescribed contact primes and the marker spans.

## Why one arrow must be controlled directly

Take \(J_1\to J_2\to J_3\) with \(J_2\) already doubled, \(F\) its saturated first image and \(l,r\) the defects into \(F\) and out of \(J_2/F\). The correct additive identity is

\[
       l-r=d(J_2)-d(J_1)-d(J_3).
\]

I initially used the outgoing determinant inequality backwards. Allowing both losses to equal two gives zero alternating sum. Thus affine total degrees alone leave the image test open.

For the critical comparison let \(\alpha_j\) be the defects to the physical intervals. The physical outgoing row is strict because the ambient row is strict and factors through a saturated quotient. The comparison on the first image has defect \(\alpha_F\in[0,\alpha_2]\). Then \(0\le r=\alpha_2-\alpha_F-\alpha_3\le\alpha_2\). The alternating sum now bounds \(l\). The alternative from b22ps:main (`teams/22/point-shifts.tex`) bounds \(r\) by twice the middle upper endpoint cost in packet units. Shifts cancel at equal ranks. Directed induction of the two terms of each loss multiplies it by \(M_J\). This verifies the pure image premise in b12:prestrict (`teams/12/point-descent.tex`).

## The moving kernel

Repeated equal columns can force concentration of an unrestricted degree when their full pairing has already been identified. Here one needs the pairing itself. The horizontal integer point has positive height, so its graph in a neutral presentation is not supplied merely by identifying the row. To avoid that step, keep the horizontal maps literally fixed. In a sum \(\sum_i f_i\otimes h_i\), introduce one lift \(y_i\) of the output of \(f_i\) on the common input. Impose \(\sum_i(1\otimes h_i)y_i\) in the target lower endpoint, and project. This is the filtered argument of b25:gradedkernel (`teams/25/pointprice.tex`). Grading yields a directed comparison. Rank equality at this very index makes it symmetric. Even a very small uncontrolled error here could be amplified by the later degree penalty.

A genuine probe changes rank. For split ranks \(r_0+r_1 v\) at \(u x^2+v a^2\), positive progressions give a nonnegative rank derivative. The derivative at \((t x+a)^2\) has no \(t^2\) term, hence its \(t\) term must vanish by testing both signs at arbitrary \(t\). Thus the signed kernel at \(-2(x\pm a)^2\) has rank \(r_0-2r_1\). The old proof for constant horizontal ranks is recovered by setting \(r_1=0\).

The new coefficient can now be read at two horizontal backgrounds

\[
             W_\tau=8a^2+8b^2+\tau[b,\mu],\qquad \tau=\pm1 .
\]

Pair the two signed tests \(-2(x+\chi\tau a)^2\) for each fixed \(\chi\). The nuisance derivative in \([x,a]\) has degree at most two in \(\tau\), because the cube of the bracket derivative vanishes by square affinity. The signed sum keeps only the ordered term \(8\chi T_q(x,\mu)\). Its kernel rank is \(2(16-2)=28\). Forgetting the derivative of the rank would give 32 and leave a false multiple of the receiving base degree.

Two-sided kernel recovery at every moving label follows at fixed scaled offset. A uniform lower bound on the old degrees uses the open set where the infimum of the envelopes is too small. The upper bound uses b23:bandtilt (`teams/23/realization.tex`). These two scalar assertions can be included on the numerical dense sets in a diagonal selection of increasing offsets. The coarse mesh is chosen after the penalty, then the cap for the slopes on the actual coarse grades, then a refinement inside them. The ordinary convolution bound \(2C_n-d\) needs both sides. All compensation terms, including the contribution of the full lower endpoint, cancel exactly.

## Three probes and a fourth closure

For the grade derivative \(N\), a separate bound \(|T_l(X,Y)|^2\le N(X)N(Y)\) on each of three probes does not bound the Euclidean norm of the vector of those three readings. Take the product of three signed probes \((a_i,b_i)\) and the leading coefficient on the two steps \((a_1-a_i)^2\) for \(i=2,3\). The matrix of the resulting form on \(a_1 X\) and \(\sum_i n_i b_i Y\) has diagonal \(N(X),|n|^2N(Y)\) and cross term \(T_n(X,Y)\). Its positivity proves the desired joint bound. This is the direct use of the repeated-column idea.

The full mixed table needs the terms between \(b_i X\) and \(b_j Y\). A fourth pair \((c,d)\) of label \(q=e_j\bar e_i\) suffices. Add the positive step \((c-b_i)^2\) and use its leading coefficient. On the old columns this restricts to the old form by sign averaging and the zero constant rank of the extra pair. The pair \(b_i X,dY\) reads \(T_q(X,Y)\). The mixed rank between \(d\) and \(b_j\) is \(\operatorname{Re}(\bar e_j q e_i)=1\) by a three-cycle. Hence \(dY-b_jY\) is null. This closure removes the need for an additional determinant test on the whole receiving grade. The determinant comparison on the neutral section and horizontal system is still used for the section endpoint.

For a quaternion \(u\) write \(P(u)\) for its four real coordinates applied to \(a_1,b_1,b_2,b_3\). With \(B(X,Y)=g(X,Y)-\sum e_i T_i(X,Y)\), the complete table on \(P(u)X,P(v)Y\) is \(\operatorname{Re}(u\bar v\overline{B(X,Y)})\). On a grade approximated by a constant \(z\), use \(P(\bar z u)\mu_i\) for \(P(u)\lambda_i\). This order is essential. The square of the error on every unit \(u\) is \(H_{ii}\int |p-z|^2\).

## Full angular law, finite tests and obstructions

There are two independent ways to finish the calculation.

1. Four phases \(\omega,\omega i,\omega j,\omega ij\) make the imaginary coordinate vectors a tight frame with frame operator \(I_3\). Saturation in those directions forces the two pure ordered tables to agree. Two pure imaginary phases from the orthogonal coset planes force the sum of the tables to vanish by projection. The common error \(e\) in the normalized saturation test bounds each table by \(4(1+\sqrt2)\sqrt e\). Only the three-probe calculation is needed for this vanishing.
2. With the fourth pair, the horizontal table \(\eta\) determines the full vertical ordered table on any grade by \(\int p\eta\bar p\). A second-moment test on a full band annihilates the imaginary part of its integral. The profile focus identity applies the same constant vertical table on each smaller grade with its moment multiplier. Summing the norms of the finer integrals recovers the total norm of any imaginary part present before averaging. Consequently both tables are real. The finite inequality is recorded in b27y:integral (`teams/27/point-profile.tex`).

Wrongly assigned or untreated atoms of total weight \(b\) contribute at most \(4C^2b\) to the squared approximation error on \(|p|\le C\). Claiming null boundary error on a preassigned face would lose this term. For the lag product a separate comparison on the original full-phase state tests costs at most \(8(\Delta+\delta_1+\delta_2+2b)+10\delta_h\). No individual state has to carry a common lower mass.

Real-only measurements and whole-band imaginary means cannot replace the ordered profile tests. The example in b27y:obstruction (`teams/27/point-profile.tex`) uses the same alternating form on two real planes and takes \(X_i=cY_i+\sqrt{1-c^2}Z_i\). All diagonal real readings and the repeated norms hold. Both pure alternating tables remain nonzero. In the two-atom law at \(1,-1\) even the ordered profile data hold, showing the need for angular richness or the isotropic second moment.
