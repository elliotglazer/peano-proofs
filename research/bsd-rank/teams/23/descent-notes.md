# Working notes on numerical descent and point extraction

These are mathematical working notes for `teams/23/descent.tex`. The author review (`teams/23/descent-review.md`) records the source locations, checks and exact scope. The earlier extraction (`teams/23/extraction.tex`) addresses the PA version. Here the variable number of axes belongs to the number sort of \(I\Sigma_1\).

## Where to start the search

The assertion W only needs matching point and coefficient witnesses. Fix any successful pair \(j,t\) and carry the number \(\lambda=(|d_{j,t}|-2^{-t})/2\). Under the finite growth and polynomial estimates of the coefficient calculation (`teams/07/proof.tex`), each new request of tolerance \(\tau\le\lambda\) admits the following test. At a computed \(q>t\) with \(2^{-q}\le\tau/32\), a projected coefficient of index \(i<j\) outside the tolerance gives a new success of margin \(>\tau/8\). Keep the old precision while the lower tests pass. A failed graph comparison provides no evidence at all for a smaller coefficient index.

There are two useful logical forms.

* With a numerical witness for the successful branch or a smaller success, extend a coded list of decisions. Pad an accepted list. After \(J\) steps one has a witness. A bound for the next precision and a bound for the point height imply a primitive recursive bound by taking maxima over earlier precisions at each step.
* If the geometric input is available only assuming absence of a smaller success, argue under the negation of W. Any success without a smaller one would now give a matching point tuple. Thus every success has an actual smaller success. The induction formula says that a descending list of a given length exists. It contains no negative statement about arbitrary search and no condition on the selected tables. A list of length \(J+1\) is impossible.

The second proof explains why no modulus for the precision at the least index enters the extraction. It gives no algorithm from a bare assertion of geometric existence. In the first proof the decision list can include a complete verified computation of a reply even when its running time has no supplied primitive recursive bound.

## Why to charge a graph at a fixed price

Write \([U:V]=|U|-|U\cap V|\), \(\Delta(U,V)=[U:V]+[V:U]\). A tiny omitted subspace of a lattice can have very negative degree. Any argument throwing such a space away just by estimating rank needs a further inequality. The transform
\[
 H_p(X)=\sup_U(d(U)-p\Delta(U,X)),\qquad
 \Phi_p(X)=H_p(X)-H_p(0)
\]
costs at most \(p\) times the rank distance. Its supermodularity follows by intersecting and adding competitors along with their arguments. Projection to complementary coordinates gives the same inequality as for \(d\), since the two distances of the subquotients add to at most the total distance. The zero subtraction is additive on coordinate sums. On an interval take differences of the ambient values. Smoothing again in an independently realized subspace would change the question.

For a concrete rational Gram matrix, an exterior coordinate bound follows from the estimate by the zero competitor. If \(G\succeq cI\), then the squared volume of a primitive exterior vector \(v\) is at least \(c^n\sum v_I^2\) for \(0<c\le1\). The degree bound therefore gives a finite enumeration with logarithms enclosed by a series. Its size is allowed to depend on the price and the matrix. This applies before any limit requiring unspecified convergence rates.

## Solving and forgetting linear equations

A relation \(R\subset X\oplus Y\) has a vertical space \(R_0\) at input zero. Its value for transport out of \(X\) is
\[
                 \Psi_X(R)=\Phi(R)-\Phi(R_0).
\]
If \(P\subset X\oplus Y\oplus Z\) projects to \(Q\subset X\oplus Y\), two separate projection bounds for \(P,P_0\) do not subtract in the needed direction. The successful calculation adds \(Q_0\oplus Z\) to \(P\). The sum is \(Q\oplus Z\) and the intersection is \(P_0\). Supermodularity gives \(\Psi_X(P)\le\Psi_X(Q)\) with the entire \(Z\)-term cancelled.

Keep all previous variables alive as each solution is adjoined. If the input misses the solution domain by \(h_i\), the new vertical space enters both the lower bound for the full incidence and the upper bound at original input zero. Their difference pays only \(e_i+2ph_i\) for a step with projection loss \(e_i\). Thus an unfolded list of \(\ell\) steps with rank proofs of size \(n\), leaf defect \(\delta\) and uniform generator loss \(e\) costs at most
\[
                      \ell e+3p(\ell+1)n\delta .
\]
This allows repeated uses of earlier variables. A coordinate copy or addition is itself a matrix step, so its graph must be included. The mixed extension (`teams/12/proof.tex`) gives an order for the solves. In particular a stable-cycle lift starts with the cleared face maps on the old input. Simply assuming a lift through the desired mixed matrix would beg the question. The final graph and inverse comparisons concern the induced matrices on the common subspace or quotient presentations.

One residual test in the nonneutral case is the upper bound on the kernel of a centered row. A full-space Euler identity plus forward graph estimates allows a very negative hidden component. The calculation through an intermediate pencil uses a genuine inverse comparison of the centered row, then a forward map on the image of the first column. It does not derive that centered comparison from the degrees of the three full spaces.

## Two kernel terms that must be kept

1. In applying the inverse relation of \(m\) to a cut \(C\), the projection to the output has zero kernel, but the vertical space over input zero is \(\ker m\). The resulting upper bound has the term \(-\Phi(\ker m)\). For projection onto the second coordinate with source weights \((-4,1)\), target weight \(1\), and price \(7\), the graph and source have value \(-3\), the kernel has value \(-4\) and the image has value \(1\). Both graph losses vanish. Omitting the vertical term would assert \(1\le-3\). The repaired row test charges \(p|\ker m|\) along with \(2p[C:\operatorname{im}m]\) in the same tolerance.
2. At a local window let \(A=\sum\pi^{k_i}A_i\), \(B=\sum\pi^{k_i}B_i\). Scaling the lifted outputs can miss the vertical space of the reduced relation. For the full relation on two copies of \(\mathbb Z/4\), a full flag term on each side and \(k=1\), the unscaled defect and the domain defect vanish. The scaled target is \(2\mathbb Z/4\), whereas the output on the scaled input is the whole ring. This costs length one. The estimate charges \([\bar K(0):B]\) once. When some exponent is zero, that summand already contains all of \(\bar K(0)\).

The exact small checks (`teams/23/descent-check.py`) contain both examples. A second local difficulty is using generic kernels after reduction. For an integral matrix \(M\) and a competitor \(R\) close to \(K\), the image of \(\bar R\) is contained in the reduction of the saturated generic image \(MR\). Its length is bounded by \(b([K:\ker M]+\Delta(R,K))\) for window duration \(b\). This measures the defect relative to the kernel of the reduced equations. The reduction of the generic kernel can be strictly smaller.

## The last nonzero relation

List the candidate point labels, all signed words and all possible widths before fixing the row bounds. The boxed test (`teams/23/extraction.tex`) gives a finite list of normalized multiples of every nonzero relation in a relevant tuple's own box, including repeated labels. Thus the numerical comparison needs only the first failing row. A rational point test uses the original radius even when the menu uses a larger maximum. An irrational coordinate needs only its associated extra prime.

For a row challenge put \(A_*=aRN\), \(b_\circ=(\kappa/64)^a\). The required lower test on the product is
\[
        \Phi(B)+2A_*|B|-192A_*[B:J]\ge4A_*b_\circ.
\]
A product argument at successive binary stages supplies this from individual lower bounds with one reference per stage. A controlled witness near the reference may be used in each factor. The two distance costs are paid in order with the new rank of one factor and the old rank of the other. Their coefficient errors cost at most \(4C^2/p'\) at the higher price \(p'\). Only these actual witnesses need controlled degrees. This avoids asking for a degree modulus of every intermediate product. The zero pressure in the output and the input rank and product comparisons still have to be checked.

For the upper test use the split estimate with a separate lower price on the product and a higher price on the factors. A twist \(c\) belongs in the measured degree of the relevant ambient. Smoothing before and after twisting need not differ by exactly \(c\) times rank on every cut. The signed progression calculation uses a bound \(2(i+j)\xi\) for the change in an individual mixed difference. The sum over an \(M\)-by-\(M\) rectangle can cost \(2M^3\xi\) before division by \(M^2\).

The combined rank error in b23:yranktests includes defects of both jet implications, the middle kernel modulo the column image and the first kernel. It is paid at the final price. With \(\epsilon=A_*b_\circ/64\), choose it at most \(\min(b_\circ/192,\epsilon/(2p+1))\). The discarded part together with the packet gap occupies at most \(1/48\) of the cut. The remaining coefficient is \((2/3)(47/48)-21/48=31/144>1/5\). The strict numerical contradiction uses \(H>(400\cdot9/64)A_*\). It does not demand an exact sequence of lattices at a single common finite scale.

## A positive comparison between two placements

Let \(F_s(X)=D(X)+s r(X)\), with modified normalized degree and rank. The four-value profile (`teams/29/realization.tex`) uses two comparisons susceptible to an increase of the new optimum. First I tried transporting every competitor and retaining each endpoint optimum in both directions. Instead, take the sum of endpoint values as a bounded objective. A definite increase permits replacement of the list. Without that increase, supermodularity between nearby strikes gives a large intersection on the new middle prefix. The calculation b23:yjump uses only unmarked maxima and transported terms.

An alternative when comparison of calls is easier uses
\[
 S=\sum_{k<m}(2F_{s_k}(T_k)+F_{s_{k+1}}(T_{k+1})).
\]
Take a pair with rank gap at most \(1/m\), and a support hit \(J\) there. Replace its three terms by competitors scored by \(F_s(X)+u r(X\cap J)\). The old value increases by at least \(7\theta u/8\). In the new realization, upper bound two of the scores by \(F'_s(T'_i)+u r(T'\cap J')+3\tau\), using supermodularity with the new middle optimizer \(T'\). Bound the third by \(F'_{s+2u}(T'_{i+1})-u r(T')+2\tau\). Thus one lower test gives either a strict increase in \(S\) or \(2r(T'\cap J')-r(T')>\theta/2\). This is sufficient for the later transposed alignment.

For one retained block, a high ordinary pressure at the old cylinder and the original local losses suffice if the generic displacement is at most \(h\), local target losses at most \(d_1\) and packet loss at most \(d_2\). In normalized units an ordinary error \(e\) and local error \(f\) yield the adverse cost
\[
                   e+f+(p+2T+1)h+d_1+u d_2 .
\]
The two local shifts of \(T\) enter from the ordinary pressure at \(p+T\) and the change in the local loss. These are directed comparisons of actual targets. The same local length at another placement supplies no comparison.

## Coupled changes of all axes

Independent replacement of one axis may be unavailable. A joint bin of the total sum suffices if each challenged axis passes the marked comparison with the other new endpoint sums added to it. This still asks for several aggregate inequalities. Adding the inequalities directly could hide a bad axis behind a strong improvement on a different one.

A sharper solution uses \(m=\lceil256a/\theta\rceil\), one upper rounding \(R_l\) of each chosen rank to mesh \(\theta/(256a)\), and \(\alpha_l=\theta/R_l\). Retain the old endpoint pair with weight \(1-\alpha_l\). At weight \(\alpha_l\) take three marked readings, capping the last packet reward at \(R_l\). The increase on the old list is \(\theta u\) per challenged axis less total errors at most \(7\theta u/256\). On the new list let \(t_l\) be the middle rank and \(z_l\) the packet intersection rank. The upper bound for the gain falls short of \(\theta u\) by
\[
          \theta u\,\frac{(R_l-z_l)_++t_l-z_l}{R_l}
\]
up to the stated tolerance. Every such deficit is nonnegative. A single comparison at the upper endpoint of the joint bin, with total loss \(\theta u/8\), forces the sum of relative deficits below \(1/4\) unless a larger bin is attained. This gives a strict majority on every challenged axis on one diagram.

There is a useful way to evaluate the cap. With ordinary endpoint readings \(A,B\) and tilted lower reading \(G\), take
\[
       (1-\alpha_l)(2A+B)+\alpha_l(2G+\min(G,A+uR_l)).
\]
Both upper estimates on \(G\) hold at a single competitor. This expression needs no new type of maximum. One can even use \(G\) for the minimum when \(z_l<R_l\) and \(A+uR_l\) otherwise, provided the deciding middle terms are on the same table. The per-occurrence error \(\theta u/(48am)\) is sufficient for retention over the weighted \(3am\) occurrences. The dependence on \(a\) is essential in this proof.

One way to pay for the new prefix precision before the measurement is to increase the literal interpolation bound of b25:interp (`teams/25/proof.tex`) to at least \(a^3\) before using b27x:early (`teams/27/extension.tex`). The jet containing the output only gets larger. The resulting \(n\) is at least \(2\cdot10^{430}a^3\). Even with the original \(\eta=10^{-300}\), the prefix mesh loss \(2\eta/n\) uses less than a quarter of the new \(\tau\). This changes subsequent menu sizes and has to be done at the start.

## Logical scope of bounded records

A record contains label, strike, score bin and any discrete parameters required by the continuation. In the aggregate argument it includes the rounded ranks and uses a single bin for the entire tuple. No arbitrary real reading needs a number code at all precisions.

* For decreasing record sets with witnessed exclusions, maximize the length of a coded list of distinct excluded records together with their failure witnesses. At the largest depth in this list the surviving set has stabilized. Choose its largest score bin. A challenge giving a strict increase at this depth contradicts maximality. This does not produce a modulus for stabilization or a coherent infinite sequence of geometric choices.
* When membership instead has a positive numerical witness, a verified total relation \(C(h,H)\) giving sufficient earlier accuracy is enough. Construct a list of depths ahead of time for one more transition than the bound on bin increases. Start high and consume the list backwards. The list existence assertions are \(\Sigma_1\). An unverified universal claim about every tuple at \(H\) cannot be inserted as a witness.

These are alternatives for a fixed presentation. Neither argument establishes the initial support tables or the challenge extension from the elliptic curve coefficients. In particular, the order of references (`teams/11/weak-order.tex`) and the local comparisons (`teams/24/weak-w.tex`) have to hold for the actual inserted cylinder and its paired targets, and the mixed pencil and split measurements must remain available there. An arbitrary two-layer eventual decision table is outside the argument.
