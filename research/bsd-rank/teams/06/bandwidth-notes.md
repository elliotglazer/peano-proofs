# Working notes on the ordinary bandwidth and point codes

The local article is `bandwidth.tex`. The useful point-code chain is b06:ubase, uramp, uraw, ucritical, uorigin, ucode, ushift, ucorrect, uprobed, upoint. The estimates starting at unode also keep the older approach with a remote band available.

## Which scalar object to keep

Write \(x=\log s\) for the sweep coordinate. The restriction coordinate is \(-x\). At time \(x\) the scalar frequency of the old restriction system is \(e^{-x}\). A box of thickness \(a\) on a log band \(I=(b,b+\ell)\) has mass \(a\ell\) and moment \(a(e^{-b}-e^{-b-\ell})\). For \(\ell\le 1/4\) the original length cap and ratio less than two both hold. A period is split into finitely many such intervals. No condition demands a single full period shorter than \(1/4\).

The chronology matters. At the first reference in the external probe construction keep the two orientations, unmarked coefficient expressions, moment tests, powers, local interval observations, and arbitrary spare probe positions. Products of these first positions are available before any proposed second reference. The argument in 11/placement at b11f:order separates these stages. Only the first stage is used for the unmarked price. In particular the analytic assumption in the later ordinary construction of b24:hactual is unnecessary for this first stage. The unmarked ordinary carrier and the two batches then give the actual trial readings and prices. The integrals and local terms on those trials use their original common reference.

At the mass width the full box price per \(N a^2\) is uniformly bounded because \(\ell\log(2/\ell)\le 2\). It can be wrong to suppress this factor before multiplying a pole per unit rank by the source rank. The price of the elementary bit test contains \(1/\ell\), but the source rank contains \(\ell\). The staircase and the dyadic pole sum both cost \(O(1+M_0)\) in these units for the auxiliary height \(M_0\). This is why shrinking bands leave a uniform constant in the signed comparison. I use \(h=1/8\) for b06:tsigned, and \(h=1/16\) in the one-lag application where the final log interval may be longer than the others.

## Retaining a remote band

A pair of ordinary slots at \(x,x+kP\), \(P=\log p\), can be compared as images of one thicker slot, even for very small original tape width. Its two quotient kernels produce a node of length \(ab\int P e^{-x-kP}\,dx\). On a lowered pair the two kernel enlargements give the quotient by the sum of the two suffix images. Commutation follows on this presentation by using one other-prime map to raise all auxiliary widths. The same local quotient can be used for an entire finite list of angular cells. Its length on a cell follows by a one-sided filtered estimate and exhaustion over the complementary pieces. Specializing an arbitrary meet as an equality would be unjustified.

On a far hit the high-side kernel of reduction to a node and the image of the old prime radix are bracketed by changing the exponent by \(2(D+w_i)/p\) in the units of b06:ubracket. Their measured discrepancy is the length difference of two nested radix images. This yields the linear error for the evaluated high test. A bound on the rank of the global image alone would miss that error.

For a remote kernel selected by pressure, a near maximizer in a single finite list need not be stable under a further fresh rotation. The argument of b06:uarray uses allowed joins and meets at the next depth, with the average of the two objectives gaining a quadratic leakage term. On a finite history one child improves by at least the required unit until the terminal test holds. The crude bound on all histories is enough here. It comes from the split endpoints with at most \(4^r\) copies of a strict presentation. The resampled terminal alternatives are weighted by the given law of the old rotations. Independence of the current optimizer from all prime data is never used.

## The critical width

A positive level experiment has \(A=8+z\) and imposed profile \(e^{x/2}(A g-4\epsilon f\phi)\). Every angle used here has zero first moment under the ordinary phase law, including for the circle. Thus
\[
 m=A\int e^{x/2}g,\qquad \nu=A\int e^{-x/2}g .
\]
All the sign and coordinate choices have the very same \(m\). Select the common level before evaluating the point action at the named scalar width \(m\).

For an integral evaluation \(e_\chi:S_\chi\to Q_\chi\), a commutative square with vertical target arrow \(B\) gives a cokernel estimate by the earlier cokernel plus \(\operatorname{coker}B\). There is no term from the vertical arrow on the source. At a lower split \(m-u\), \(u=L^2\sum H_i\), the initial generic cokernel has exactly rank \(u\). The arbitrarily small positive \(L\)'s and the target column test force the fixed mixed cokernel to have rank zero. The horizontal shifts grow during this comparison, but there is no uniform height assertion in this step. Rank \(m\) on both sides now implies generic isomorphism. On the path to the upper split use just one \(L\), with the very same mixed graph, and apply the local version of the estimate. The upper loss gives a lower bound at the mixed graph. Consequently
\[
                     \Xi(P)-d(Q_\chi)\le-d(S_\chi).
\]
The common scalar object at the endpoint is important. Showing only that unrelated approximants have small positive-dimensional kernels would leave their degree unbounded. For a rational width strictly above the mass, b06:utail instead uses the positive call of a fixed horizontal factor tensored with the neutral upper split.

The older centered route asks for the same shifted integer matrices after the change of register in the vertical construction. A strict-level result about their supports cannot be applied as though it transported each matrix with its composition relations. The translated calls in b08:menu suffice. I leave that condition open on the centered approach. The coefficient approach supplies the endpoints in a different way.

## A coefficient interval need not be a tensor factor

For \(J=A_1/A_0\), write \(G_V=\widehat A_{1,V}/\widehat A_{0,V}\). In a shifted presentation \(v=c+w,\ j=|J|\) the induced quotient has degree
\[
 j\,d(Q_0(v))+d(J)\nu
 = j\,d(Q_0(w+t))+\bigl(d(J)+(c-t)j\bigr)\nu.
\]
It is essential to multiply the large shift by \(j\) at both occurrences. A limit with \(j\to1\) does not by itself absorb \(c(j-1)\).

For a corrected profile, the two endpoint evaluations have deficits \(N(A_i,v-m)-N(A_i,v)\). On their quotient the kernel rank is at most \(H(J,v-m)+N(A_0,v-m)\) and the cokernel rank at most \(N(J,v-m)+N(A_0,v-m)\). These are one-sided tests. At \(w+t=m\), both vanish in the shifted limit. For a raw direction the same mass occurs for every constant approximation to the coset correction. Still, one cannot assert that ranks at one coset part are proportional merely from equality of total ranks. Instead project the two one-sided bounds to invariant summands and add them, fixing the finite partition before taking the coefficient limit. The cost of reverting to the actual raw profile is bounded by its rank distance times \(j\), by stability of the rational slot kernels. An error times \(|A_1|+|A_0|\) at this point would be fatal. Only the approximation to a nonregular profile at each fixed index uses those larger ranks.

Local cokernels on these induced intervals can be tested before the code limit. Align all occupied times at a given prime, take a common thick slot, and work in the dual of its induced interval. Each short rectangle has the expected length by saturation, the complementary phase projections and shortening before and after each duration cut. In increasing frequency order the last rectangle of height \(t+d/\eta_i\) contains the \(i\)-th of height \(t\) at duration \(d\). Thus the same convex polygon in b06:row proves the sum over all pairs on a row. This step does not sum pairwise lower bounds abstractly, which could count common defects twice. The induced section maps factor through the common slot on local intervals, so the defect can only increase on mapping to the actual dual sections. No survival of the entire auxiliary thick diagram as a new bounded section object is needed. The surviving comparison is the actual cokernel length at fixed duration.

## Corrected masks

The point code tests the phase \(\kappa\gamma\), \(\gamma=a(c)\gamma_*\). In general \(\kappa\gamma\) and \(\gamma_*\) have different pointwise values. The scalar law by itself is insufficient to substitute one for the other. Use the four masks with angular readings \(\langle\gamma,bs\rangle\) for \(s\in\{1,i,j,ij\}\). For a local rotation \(h\),
\[
 \sum_s\langle\gamma,bs\rangle\langle\gamma h,bs\rangle
     =\operatorname{Re}h .
\]
For the point readings, the corresponding sum with \(\langle\kappa\gamma,s\rangle\) in the second factor is precisely \(1-\|\bar b-\kappa\|^2/2\). This calculation uses the common sign and the same coordinate on the two slots. It needs no exclusion of a circle or identification of the endomorphism ring.

A fixed preliminary cap permits the choice \(b=\bar\kappa\). The finite vertex decomposition in b20b:weights and b14:hramp works also for a time-dependent bounded coefficient of bounded variation. Only nine vertices are used. Conditional multiplication by a coset weight costs at most the full slot price times the total positive weight. Thus refining the chart does not multiply the price by the number of pieces.

If the cap is learned later, pricing separately on tiny coset pieces and then adding global bounds would lose the number of pieces. Use the integer directions \(k/\|k\|\) of a common cube. For each cell, nearest-integer rounding of \(\bar a_E u\) has bounded multiplicity at most \(5^4\), wherever \(N/2\le\|u\|\le3N/4\). The nonnegative raw component prices add to the global raw price on each \(k\). Summing first in \(u\) and only then over cells keeps that multiplicity independent of the chart resolution. Any cap of radius \(\beta/2\) contains a proportion at least \((\beta/384)^4\) of the whole cube in the permitted annulus by a small coordinate cube about the point \(5Nq/8\). This yields simultaneous choices near every member of a finite net. The directions and level have one arithmetic cluster value. Passing the weighted price by lower semicontinuity gives exact regular corrected profiles. There is no continuity claim for cost as a function of the direction.

At \(t=1\) take \(\beta=1/(16(r+1))\), fix the enlarged price constant before choosing \(\rho\), and allow the point drift error \(2(r+1)\beta^2\). It is below \(1/128\). The scalar and elliptic correlations have no directional loss. The six-probe comparison on one product leaves the vertical rank matrix \(V_0\) in the tape term \(\sum_{ij}(V_0)_{ij}G_{ij}\). Its diagonal comes from the point ranks. Positive semidefiniteness bounds the remaining entries by the geometric means of the diagonal terms. After rational orthogonalization with the tighter tolerances of b18:dpsd this suffices. The point-code proof therefore does not require b16:svertical or a separate test identifying every vertical off-diagonal with an ordinary point height.

## A rational width without any upper tail estimate

There is a second rational-width argument that uses b12:psource on one more ordinary box. It also avoids a lower bound on the smallest nonzero profile mass. After selecting the level let the original profile have mass \(m\) and moment \(\nu\). Pick an integer \(T\ge1\) larger than \(m,\nu,C\), where \(C\) is the box constant. At tolerance \(\xi\) put \(\delta_*=\min(1,\xi/(200T))/2\). If \(a\) is the top of an interval enclosing \(m\) of length at most \(\delta_*/8\), take rational \(w=a+\delta_*/4\). With \(\delta=w-m\), adjoin the full box of thickness \(16\delta\) on a band of length \(1/16\) far enough to be disjoint, at positive sweep time.

On the enlarged profile the total mass is exactly \(w\), and b12:prank or the lower split gives a generic isomorphism. Projecting the cokernel onto the old cokernel is surjective, so every old prime-power lower bound survives. No new prime or shifted product is required. At zero twist the additional degree is at most \(\delta(w+16C\delta\log 32)\). The signed drift of that box is zero by the unconditioned first moment. Subtracting the original scalar term \(m\nu\) costs an additional \(\delta\nu\). The two charges together are below \(\xi\). This argument is unchanged on averaging over layouts because the probability weights sum to one. The new box is outside the analytic layout and is never inserted into the analytic convolution.

The useful incoming implication is b29v:source on the original library with the old angular reference retained. Its proof works through b16:scap with the raw center option. The remaining product check in b29v:exit keeps six old probe positions. Its last step applies b06:upoint, so b29v:exit is a downstream use of this proof, and is not used to justify a hypothesis of b06:upoint. The rational-width modification simply includes the extra ordinary boxes in that finite list. The comparison is also independent of the direct proof in 18/pointupper, which uses an upper tail for rational widths.

## Limits of this deduction

I have used the original arithmetic restriction results as stated. The common measured products and the actual matched action in 12/point-descent remain substantial hypotheses. The independent checks in 16/scaled, including the extra-label and cap calculation, are relevant there. Calling the scalar test generic would lose exactly the measured hypotheses used in the local comparison. The arithmetic growth and failure certificate assumptions also have to be supplied separately. The finite checks accompanying this note test identities and error estimates and do not verify these existence statements.
