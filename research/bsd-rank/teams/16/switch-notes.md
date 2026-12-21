# Working notes on changing the degree in the ordinary sweep

These notes accompany `teams/16/switch.tex`, `teams/16/point-code.tex`, `teams/16/nodes.tex` and `teams/16/scaled.tex`. They continue the obstruction in b16:kcap of `teams/16/increments.tex`. The short path to the current formulas is b16:nexact for common nodes, b16:spacket for four linked readings, b16:slift and b16:scap for the input to b12:psource, then b16:sfocus through b16:sinverse for the simultaneous tape and slot. All applications retain the hypotheses on the arithmetic realizations in those results.

## 1. Why change the degree

The original attempt changed the heights on principal grades using one family of coefficient increments. With both containing and contained grades available, the comparison recovers the signed height on the principal cuts, and the specialization loss is paid out of exactly that height. On compatible grades the resulting scalar estimate leaves too little for the two simultaneous lower tests. Merely making the approximations better strengthens that obstruction.

Instead start with zero comparison flags on both sides of the signed calculation. Use the same old angular, age and radial labels at both signs. On the section and its evaluations take an actual parallel change of the width matrix by an off-diagonal block \(M=\pm B\). The vertical rows are point rows \(\lambda_i\), the horizontal rows \(\mu_i\) are the original ordinary points, and \(H\) is their positive definite height pairing. On a slot of constant rank expect a *linear* response, whereas the whole section pays a negative *quadratic* term. The predictions in intrinsic coordinates are
\[
  \Delta d_J=\pm 2\operatorname{tr}(HB)
                  \int_J\sqrt{\nu}\Re(\kappa\gamma)\,d\theta,\qquad
  [d_{\rm tape}]=-\operatorname{tr}(HBHB).
\]
A positive profile can use the sign by changing only the angular part of its scores. For a ramp \(\epsilon\alpha(x)\Re(\kappa\gamma)+\beta(\xi-1/2)\) its signed gain before rounding is \(\operatorname{tr}(HB)\int \alpha\sqrt{\nu}/2\) with the slot weights. The factor \(1/2\) is \(2\) times the real second moment \(1/4\). The age term cancels on averaging signs even before conditioning on phase. Full slots have zero linear change. Edge products on successive tags are measured with the same \(\kappa\), so their real covariance is unchanged. On the one-column normalization of b28:ugainpart the formal choice \(B=\sqrt2 H^{-1}\) gives \(4(1+1/P)r-2r\) before other errors. Use rational approximations and the two explicit trace errors in b16:sinverse.

The operation requires the natural mixed evaluation diagram. A different metric assigned separately to each cut would not provide it. The case at \(B=0\) therefore has to be carried along as an actual reference with the same local arrows. In particular the one-dimensional height alone cannot verify the ordered products.

## 2. Obstruction from alternating terms

On a rank-one mixed block \(xy^{\mathsf T}\), the separated pencils and square affinity determine the unsigned price as \((x^{\mathsf T}Hx)(y^{\mathsf T}Hy)\). After subtraction of \(\operatorname{tr}(HMHM^{\mathsf T})\), polarizing in a row or a column kills all same-row and same-column terms. On each remaining rectangle the two coefficients sum to zero. The remainder can be *any* linear combination of two by two minors at this stage. In size two, \(Q(M)=\sum M_{ij}^2\) and \(Q+\det M\) are both nonnegative, agree at every rank-one test and differ by one at the identity. Even testing full square lines leaves this ambiguity. The missing data must tie different vertical and horizontal point rows together.

Ordered neutral probes supply the needed tests. In an angular piece use the horizontal links \(J_s\mu_i\), \(s=1,i,j,ij\). If the four measured entries equal \(H_{ii}\int_J\Re(z\bar s)\) with \(z=\sqrt{\nu}\kappa\gamma\), then for a constant \(c\)
\[
 g_J(\lambda_i-u_i(c),\lambda_i-u_i(c))
          =H_{ii}\int_J|z-c|^2,\qquad
 u_i(c)=\sum_s\Re(c\bar s)J_s\mu_i .
\]
This identity uses the diagonal horizontal pairing and the diagonal vertical moment. For the latter, first compare the as-yet unknown tape matrix \(V_0\) with the vertical slot coefficient \(G_F\). Along \(U=U_0+nll^{\mathsf T}\), the split low evaluation remains surjective generically and the kernel embeds in copies of one at a higher diagonal. Its slope upper bound \(-M_F\) gives \(G_F\succeq M_F V_0\) on letting \(n\) increase at the same scalar width. Diagonals agree, forcing equality. Now replace both rows in the displayed Gram calculation, using stepwise \(c\) approximating \(z\) in mean square. The errors sum to at most \(2\sqrt{\sup\nu}\sqrt{H_{ii}H_{jj}|F|E}\) where \(E\) is the integrated squared error. The new real pairing is \(\Re(c\eta_{ij}\bar c)=|c|^2H_{ij}\) for the horizontal quaternion Gram \(\eta\). This proves \(V_0=H\) even when the starting basis is far from orthogonal.

Repeat the kernel comparison on an external probe with a mixed shift and with the first width large enough for both signs. The inequality of b16:xfocus is \(Q_{P,F}\le M_F Q_P\). Its two sides agree on rank-one tests. The difference is positive semidefinite on the full rectangular matrix space, with zero diagonal on matrix units, and hence vanishes. This permits the same row replacements in the ordered probe form. The remaining three imaginary readings involve conjugation by the phase. Averaging \(z\eta_{ij}\bar z\) removes its imaginary part because \(\gamma\) has the signed unit second moments. The cycle formula b07:f-degree then removes the exterior coefficient in the *whole* section. This last use needs the joint probe product and cycle identities. The nonnegative rank-one counterexample explains why it cannot be dropped.

## 3. Why a scaled packet

One possible way to read the mixed coefficient would identify the formal marker centered at each rational point with the actual Taylor packet centered at that point. The marker system retains dyadic torsion data. Knowing the literal additional point labels survive does not itself identify their center with a prescribed unrestricted marker row. Thus b16:xreverse and b16:xrows give a conditional route. The subsequent argument uses literal packets to *make* the new rows.

For \(P\) a point of height \(H>0\), take \(P_k=[k]P\) with \(k=2^j\). The old marker rows are \(y,z\). Put \(Y=y/k,\ Z=z/k\), old spans \(A/k^2,C/k^2\) and depths \(d=\delta/k^2,\ e=\delta'/k^2\). The evaluation of the vertical slot is restricted to a terminal angular grade of fraction \(\sigma\) on a box of mass \(m=h\ell\). The vertical and ordinary quotients are normalized separately by neutral spectators of ranks \((m\sigma d)^{-1}\) and \(1/e\). At this normalization the pure costs are of order one, including the original horizontal shift by \(P\).

Two issues arise before using the finite probes.

* I 34155–34185 requires only dyadic point labels in its full marked system. Earlier split data do contain additional rational points. In b16:slabels the extra split tests are named at the initial level. Each point label can be completed separately by fresh dyadics of large exact order. Choose the order above the bound \(2q+1\) for every original reduced point group on the finite list. Base change does not change the order of these points, whereas distinct dyadics of that large order still have distinct reductions at odd good primes. Coincident reductions belong to separate decompositions. The spectator maps preserve each of these decompositions, so b07:a-grade applies. On a single label the age-prefix intersections plus the total area determine each triangle by staircase approximation. This retains the direction of the old contact inclusion after grading without declaring arbitrary specialization of meets.
* At fixed nonzero depth a generic packet pencil can have a real degree defect. Its mixed saturated subquotient could also have a substantial moving local defect. In particular a contact inequality after replacing the local image by its saturation costs the sum of the replacement losses. Simply assigning the mixed packet its expected rank and using old contacts would miss these terms. The remedy is to establish strictness of the split pencils only in the normalized limit, and squeeze the actual mixed maps between two split objects.

For the vertical split slope, a single auxiliary packet at \(O\) at depth \(a-2d\), \(a=A/k^2\), suffices. Any subcut of the moving packet is disjoint generically and has contact through \(\nu_0(a-3d-h)L_v\) at a good place. The sum of the \(L_v\) outside the fixed exclusions is at least \((1-\eta)k^2 H\) at selected levels. The auxiliary price divided by \(d\) tends to zero with \(\delta\) fixed. Subtract the remaining complementary cost from the full upper bound to get the normalized two-sided moment estimate, with terms of size \(O((\delta+\operatorname{osc}\nu)/\sigma)\). This works in an initial or terminal grade. For the vertical preimage in the tape, if \(B\) is the preceding dual prefix use \(A_{\rm top}=K(B)\), \(L=A_{\rm top}\cap \operatorname{Ann}(Y(P_k,d))\). The critical comparison loss divided by \(m\sigma d\) must tend to zero. This dictates the final order of the age choice. For the ordinary jet at the origin use \(O(e\log(e_0c/e))\) with \(c=C/k^2\). Translating to \(P_k\) and the identity
\[
 C Z^2+(C/\epsilon)(Z-(1+\epsilon)\mu)^2
    =C(1+1/\epsilon)(Z-\mu)^2+C(1+\epsilon)\mu^2
\]
control the limiting slopes by domination. The exact translated origin at \(C(Z-\mu)^2\) has limiting degree zero. Positivity makes \(Z-\mu\) a null direction, also for the ordered cross test by its positive quadratic form.

A generating pencil row on the quotient is a quotient of the ambient row. The incoming arrow in its generic three-term sequence loses exactly the residual second difference of degree. On the normalized split family the limiting slopes are affine, so this defect vanishes and the limiting pencils are strict. For an actual mixed test write \(D_S\to D_X\to D_T\) for a generating row and a containing column on primal packets. The composite is a fixed split matrix in scaled variables. With its saturated kernel and image \(K,J\),
\[
                   d(D_S)-d(K)\le d(D_X)\le d(J).
\]
The split source degree converges. Relaxation gives an upper comparison for *both* other degrees, and in the strict limit the bounds coincide. Hence \(d(J)-d(D_X)\to0\). By the determinant principle this pays the total reduced kernel loss, or dually the total local cokernel loss, on any finite set of places. The number of places can grow with \(k\). When several lie over one prime use the largest duration on that prime and decompose into sectors before shortening. The sum is paid once.

### Recovery correction and the two losses

The auxiliary depth in the small-span, one-contact calculation is \(a-2d\), so the duration coefficient is \(\nu_0(a-3d-h)\). At a contact either packet can be completed with the complementary depth at a fresh label of order \(2^{n+1}\), larger than the orders on the grid \(E[2^n]\). Their reductions split the full slot at the selected odd good places. For an arbitrary preceding prefix the specialized intersections with these two packets have lengths that add to the prefix length. Both are contained in the corresponding intersections after reduction, and the latter are disjoint. Equality follows. This proves exactness of the projection of each of the two contacting packets to the terminal interval before the price estimate. Consequently b16:pcsmall does not assume the small cokernel loss later deduced from it. The proof is now written in b16:pcgrid. The quantitative version b22ps:pc gives the same conclusion using two-torsion at contacts with the origin.

An earlier draft of b16:ssplit tried to get an upper bound on the limiting kernel degree from integrality of the limiting row. That gives the opposite inequality. Write \(X\to Y\to Z\) for a generically exact complex, \(K\subset Y\) the saturated kernel. The two defects are
\[
 e_\mathrm{in}=d(K)-d(X),\quad e_\mathrm{out}=d(Z)-d(Y/K),\qquad
 e_\mathrm{in}-e_\mathrm{out}=d(Y)-d(X)-d(Z).
\]
Both are nonnegative. Even equality of the degree sum does not imply strictness. Coordinate inclusion and projection with degrees \(-1,0,0,1\) can have both defects one. The ambient strict row gives zero outgoing defect at each original index. For an alternative representative \(W\) in the same middle term,
\[
 d(W)-d(K)\le n\Delta(W,K)+N(X,n)+H(Z,-n).
\]
First keep \(n\) fixed to remove the rank error, then increase \(n\) in the two tails. The bound applies to the supremum defining the relaxed price. This is the corrected proof in b16:ssplit, using b23:oneway and b12:ploss. It also works with an outgoing defect tending to zero and an affine limiting degree sum. The separate squeeze for the mixed presentation uses the opposite signs in the two isogenies \(D_S/K\to D_X\to J\), and is unaffected by this correction.

## 4. Turning the local intersections into the four ordered readings

On the paired cone with vertical and ordinary rows \(y,z\), the real-modulus calculation gives \(H(y,y)=\nu\), \(H(z,z)=1\), \(H(y,z)=\sqrt{\nu}\gamma_*\) pointwise in its normalized rank. With the left Hermitian convention \(z-\bar\gamma_*y/\sqrt\nu\) is null. On a thin cell replace the quaternion by a rational \(q\), put \(u=z-qy\), and raise both the changed split and the mixed width by the same positive completion. The gap in rank is bounded using \(\epsilon y^2+b^2u^2/\epsilon\). The rank increment can be arbitrarily small after approximating the center. The signed change \(b[y,z]_+\) therefore allows an additional split capacity \(2b\Re\gamma_*/\sqrt\nu\). This argument is generic. It uses no equality of degrees under the formal rotation.

For a neutral pair \(p,r\) with prescribed ordered unit \(q\), take the cross entries \(s_1[Y,p]_++s_2[Z,r]_+\). Adjoin \(T(p-\bar q r)^2\) along the null probe relation. The Schur complement in the basis \(p,\bar q r\) has two denominators \(2(1-\tau)\) and \(2(1-\tau+2T)\). Taking \(T\) large then \(\tau\) small gives capacity
\[
  A+C/\nu-\tfrac12|s_1+s_2\bar q\bar\gamma_*/\sqrt\nu|^2.
\]
In particular the cross coefficient in the **norm** after multiplying by \(\nu\) is \(+2s_1s_2\sqrt\nu\Re(q\gamma_*)\). Changing the order inside the conjugates without checking the probe convention could reverse a coordinate.

For either capacity choose rational \(D_0\) strictly below it and a torsion grid of size \(N=4^n\). At each label put depths \(d_l=D_0/(Nk^2)\), \(e_l=B_0/(Nk^2)\) with \(B_0>\nu_1D_0\). Mixed directness follows by the two split reductions. On the full containing split the two moving jets map into the corresponding torsion jets through duration \(D_v=\nu_0(d_l-d-h)L_v\). Passing first to the terminal piece, then through the dual containing column, costs two *aggregate* cokernel bounds. The sum over all places of directed distances is \(o(m\sigma d e)\). Add all auxiliary packets first and the moving packet last. The mixed dual price of the entire sum is at least minus the preceding price. The sum of the torsion prices divided by \(m\sigma d e\) is bounded by a constant times
\[
 \frac{\log(e_0N)}{N^2 k^2 \sigma\delta\delta'}
                   +\frac{E_h}{N\sigma\delta\delta'} .
\]
Consequently the moving normalized degree divided by the probe rank is at least
\[
       H\nu_0\{D_0-N(\delta+k^2h)\}(1-\eta)-o(1).
\]
At the limit take both signs of the real shear. For the ordered readings first average over simultaneous negation of both entries to kill linear terms, then compare opposite relative signs. Positivity of the negative quadratic coefficient gives the same null row \(Z-\mu\) as in the actual horizontal packet. The answer is \(g(Y,\mu)=H\Re z_c\) and \(T_q(Y,\mu)=H\Re(qz_c)\). Passing to a link \(J_q\mu\) reads \(H\Re(z_c\bar q)\). This distinction is required for the signed cancellation.

Choose translated caps on one invariant part of the phase chart. On that part \(\gamma=a(c)\gamma_*\) and the inverse multiplier is close to one fixed \(\kappa\). Conditional Haar follows by changing the chart on just that invariant part and subtracting the two histogram identities. At the identity the cap has normalized phase near one. Its right translates have raw center near \(\kappa g\). A cheap prefix at the original position has all its true translates cheap by b23:transport and critical evaluation. The coefficient cap can shrink. The receiving slot still has its full phase law. Conditioning the receiving slot on the cap would destroy the covariance used in the degree test.

## 5. Common nodes without a simultaneous splitting of coefficient endpoints

The full two-tag quotient has a cheap grade calculation. In a component \(A-B=X^m\) times a unit, and division by \(A^i\) modulo \(B^{q'}\) identifies the block of thickness \(d\) with the quotient by \((A^d,B^{q'})\). Its length is \(mdq'\) and it needs only horizontal precision \(m(q'+d)\). This gives an upper estimate on a projected mask if a projector preserves both filtrations and the node kernel. Without strictness the same estimate on the sum of graded images can be false. For the projection of \(\mathbf F_2^2\) onto the first coordinate, filter by the first coordinate line and take the slanted line spanned by \((1,1)\). Both induced graded images of the slanted line have rank zero and its actual image has rank one.

For an induced matched subobject \(F\) in \(C\otimes V\), define its own node \(N(F)\) as the cokernel of the difference map from a common thicker bar to the two thinner ones. Project dual triangle **sums** from the old thick bar, and compute each single-family meet only inside that family. Radix lowering bounds the intrinsic cokernel from above by \(|F|_{\rm coefficient}\,abL_f\), where \(f=(\log p)/\max(s_j,s_k)\). For the opposite bound, let \(J\) be the common image of the two ends on \(C\otimes N\). Filter the *quotient* by \(J\). On a short block of the first thickness, the shortened induced interval lies in the kernel by surjectivity of the restriction diagrams. Thus the resulting quotient has the upper estimate for the complementary rank. Subtracting from the full length forces \(J\) to be as large as the upper estimate on \(N(F)\). This proves injectivity and the exact node length without applying the invalid graded-image argument.

Right exactness of cokernels now gives \(N(\widehat A/\widehat B)=N(\widehat A)/N(\widehat B)\). Use all subarcs, phase summands, lowered tags and radix powers on this one diagram. The evaluated lengths follow by nonnegative discrepancy of complementary summands and equality of the scalar total in expectation. After subtraction use only the interval rank, even for very large \(|A|+|B|\). b16:ntransfer applies on fixed mixed lists under preservation of the natural restrictions. The full prime-power row test b18:iupowers uses a thicker common source and sums cokernel losses on all positions together. Pairwise lower estimates cannot simply be added around a cycle.

## 6. Extremal tests from the two adjacent split positions

The original argument in R 54215–54275 reads a mixed degree by a kernel of a matrix on widths zero and four. In `teams/16/extrema.tex` enlarge the **coefficient** list to minus four as well. On the actual split products put
\[
 D_t=J_z(t)\otimes P(t)^{\oplus2},\qquad
 D_{-4}\xrightarrow{G_{-\epsilon}}D_0
                    \xrightarrow{G_\epsilon}D_4 .
\]
The two alternating matrices of b12:xmaps compose to zero. The generic ranks are both the horizontal rank \(r_P\), so the complex is exact at \(D_0\) generically. For the displaced kernel the initial vertical width needs room down through \(-6\) in square units. Take the positive first offset before choosing the physical scales. This is a test on the coefficient intervals, independent of positivity of the section rank at \(-4\).

For \(U=\ker G_\epsilon\), the preceding image gives \(N(U,n)\le N(D_{-4},n)\) and the next map gives \(H(D_0/U,-n)\le H(D_4,-n)\). Here \(N,H\) are the lower and upper slope tails in b23:oneway. Add the two outside terms for the actual preimage \(X\) over the bottom of the coefficient presentation. The cost of every competitor \(Z\) is bounded by
\[
                   d(Z)-d(X)\le n\Delta(Z,X)+E_M(n).
\]
The four slope pairs entering \(E_M(n)\) are all at the identity translate, since b23:transport scales vertical slopes by \(R(z)\le M\). In each convolution use the sum of tails at half the strike, scaling the first strike by \(1/M\). Thus a choice by the four pairs suffices uniformly over the compact band. Their ranks may grow with the index. Penalty \(2n\) bounds the excess in value by \(E_M(n)\), the distance of **either** extremal optimizer by \(E_M(n)/n\), and the excess in degree by \(2E_M(n)\). The same estimates hold after adding a rank-Lipschitz payoff and increasing the penalty by its Lipschitz constant. The function of the translating label is continuous in rank at each original index. A violation of the uniform upper bound on any large set therefore gives a joint arithmetic selector from the dense list. This gives a direct penalty for b12:pmixed. The two meshes for the integral are still required after that choice.

For the actual evaluation \(f:S\to Q\) let \(K=\ker f,\ I=\operatorname{sat\,im} f,\ e=|Q/I|\). At duration \(D_v\), the local cokernel length into \(Q\) exceeds the one into \(I\) by exactly \(D_v e\). Hence the lower bound \(\Xi-\rho\) on the weighted loss gives
\[
 \Xi-\rho-e\sum n_vD_v\le d(I)-d(S)+d(K).
\]
A source call at strike \(a\) bounds \(d(K)\le a(w-m+e)+E_S\) and a lower target tail bounds \(d(I)\le d(Q)+ne+E_Q\). These estimates can be taken at the upper source and lower target respectively on the ordered diagrams. For \(q\) pencil combinations, the total additional error from finitely many steps is at most \(m((D+a+n)j_-+Dj_+)/q\), \(D=\sum n_vD_v\). The error from an actual generic deficit at the lower split is separate. For an exactly onto mixed evaluation the term \(E_Q\) is unnecessary. This calculation preserves the required direction of the local loss at both signs and uses the prescribed prime durations only once.
