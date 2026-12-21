# Mathematical working notes on generic cylinder comparisons

## Placement of the question

The earlier finite return (b10:cvfinal) used tilted convolution on products of ordinary intervals. The two places where a numerical loss can enter the new comparison are very different.

* Before the PP comparison, a fresh query register has a nearly zero upper call at zero and a nearly full test at one negative strike. Its actual total degree after translation may be arbitrarily negative. The opposite targets are expressed in terms of the old blank variables.
* On a matched product at a fixed background, the actual factors have the form \(T/J\). The lower endpoint \(J\) is chosen inside the physical kernel \(K\) at a finite price. Here there is a bounded nonnegative spectator law up to two tail errors. Only this law will eventually be centered. A small gap involving \(s|K:J|\) was purchased earlier, before the large auxiliary prices in the present comparison.

On the return path all new generic charges in an individual comparison can be collected on one factor. This remains true for a partial move to the next level and for the reverse direction of a distance. A constant independent of the competitor is removed before taking the call. In particular \( -l|D:X|=l|D\cap X|-l|D|\). The other factor can have a nonzero ordinary slope law.

The scalar input stated for the earlier masks in b20r:joint uses a single active family too. In a fixed PA presentation the ordinary subquotient estimates at that step can use just the same active chain argument. The two-family version gives a more general result on ordinary intervals. The whole proof concerns comparisons on the actual normalized products. A graph with a matching list of marginal numbers alone cannot change the grade of a competitor on a different register.

## Why the ordinary estimate survives arbitrary generic charges

The useful function is \(f(U)=|Z\cap(U\otimes B)|\) with the mixed competitor \(Z\) already chosen. The upper polygon of \(f\) gives an increasing flag \(P_i\) with decreasing slopes \(\alpha_i\) in \([0,b]\). On step \(i\) the gain of \(f\) is bounded by \(\alpha_i\) times rank gain with equality at the top of the step. A generic reference \(D\) need not be comparable to any \(P_i\). Insert \(P_{i-1}+(P_i\cap D)\). Supermodularity gives
\[
 f(D)\le\sum_i\alpha_i\Delta_i|P_i\cap D|.
\]
The right side simultaneously handles every later nonnegative linear combination. To compare the degrees, refine each step by its ordinary slope flag of slopes \(s_j\). For \(z_j=\Delta_j f\), \(r_j\) the ordinary rank increments, all prefix sums of \(z_j-\alpha_ir_j\) are nonpositive and the total vanishes. This is precisely the sign needed for summation by parts against decreasing \(s_j\).

Suppose the only ordinary mixed estimate is the slope upper bound on products of ordinary semistable intervals, with loss \(\kappa\). With a semistable spectator of slope \(t\) the resulting upper bound is
\[
 d(Z)\le(t+\kappa)|Z|+\sum_i\alpha_i\Delta_i d_A.
\]
If the active side is semistable after adding the rewards, a second summation by parts proves the same mixed estimate for that new system. Exact lower-set degrees survive because an intersection with the cylinder over a reference is computed on each row by the ordinary induced reference. Repeating on the other side gives the full comparison. There is just one shift loss. A second application uses the first as its ordinary bound, and the loss is summed against disjoint occupied ranks.

This also explains why a fresh-prime construction for every reference is unnecessary on genuine finite coordinates. One only needs the short-vector bound for ordinary semistable tensor factors. Choosing vertices of the incidence polygon is arithmetic in PA even if there is no algorithm deciding every possible tuple of rank conditions on rational cuts. There are two bounded rank coordinates. Existence of a subspace with given ranks is an arithmetic predicate and a representative for a realized pair can be selected by arithmetic search.

## A finite mesh that avoids small positive ranks

There are two tempting shortcuts which lose uniformity.

1. Using the full incidence polygon at an innermost realization may ask for as many levels as the physical dimension. That does not give a bound in a cut of the outer parameters.
2. Coarsening \(f\) alone and then paying the cost of a short slope interval by the size of its boundary rank can charge an unbounded negative degree against a fixed error.

Use internal thresholds \(\alpha_i=b-i\theta\), \(\theta=b/k\), on \(f+\delta d_A\). The optimizer error is \(\eta=\delta\tau\). Cut the ordinary interval at equally spaced decreasing strikes from \(R\) to \(-R\), with \(R\ge b/\delta\), including zero. On the positive half the near witnesses have degree at least \(-\tau\) relative to the bottom. On the negative half the remaining degree above a witness is at most \(\tau\). These are the signs required to convert the two endpoint inequalities for \(f+\delta d_A\) into prefix and suffix estimates for \(f\). The zero-strike cut in interval \(i\) is \(G_i\).

The algebra that prevents a hidden loss is
\[
 \sum_i\{\alpha_i[d(P_i)-d(P_{i-1})]
          +\theta[d(G_i)-d(P_{i-1})]\}
        =\theta\sum_i d(G_i).
\]
In the last step \(\alpha_k=0\), so the missing negative endpoint comparison has coefficient zero. The corresponding first positive endpoint contributes \(bH_A(R)\). When insertion of a reference uses the tilted incidence test, its single lower degree bound suffices, with coefficient \(\delta\). A cut of rank distance \(\sigma\) from the reference can be substituted first for an error \(2b c\sigma\) for coefficient \(c\).

In a pressure table a sorted intersection need not itself stabilize. Starting from the top, first meet the proposed near witness with the next controlled endpoint. Losing at most that endpoint's deficit follows by comparing the join at the next strike. Then optimize the distance pressure of the meet within the upper interval. The choice \(Q\ge b/\delta\) on the active register repays the loss in the rank part and gives a controlled witness. The temporary \(C_Q\) is kept throughout the incidence calculation. The final product index can be chosen above all the ordinary grid cutoffs. This needs the individual pressure, clamp and ordinary product rules specified in b10:cyntable.

## A single list of competitors for the graph comparison

For the one-sided upper test, minimize \(H_B(t)+ty\) over a finite spectator mesh to obtain the concave function \(g(y)\). On active step \(i\) use a supporting \(t_i\) at \(y=\alpha_{i-1}\). The chosen \(t_i\) are nondecreasing, including after sorting near choices. The sum involving the unknown \(d_i\) now has a favorable sign,
\[
  -\sum_i t_i d_i
     =-t_k d_A(A)+\sum_{i<k}(t_{i+1}-t_i)d_A(P_i).
\]
At a missing endpoint with the relevant sign one can use zero as the multiplier of the degree. The modified sequence stays nondecreasing. The bound uses only \(H_A(0)\) and \(|d_A(A)|\). The score terms that remain are the differences \(g(\alpha_{i-1})-g(\alpha_i)\), which are masses of scores, so there is no division by \(\theta\). They are paired with the same \(G_i\) used to control all the reference incidences.

To put that list on the paid graph of b29df:graph, round each overlap of a score block with a rank interval and restore the assigned count of axes in the block. Total error is at most the original mass error plus \(4jk/M_g\) for \(j\) scores. The cost of every \(G_i\) is bounded using the test at zero in its ordinary interval and the test against zero at the preceding incidence cut. This justifies choosing the graph denominator before the mixed optimizer. For a measured coefficient repeated unchanged on axes, split a mixed term by a balanced binary tree. At most \(\lceil\log_2 N\rceil\) steps of the two-index inequality for the local excess are required. Every edge enters one varying axis as a charge on its section or a loss on its projection. Keep the bottom at the original index when comparing relative calls.

The proof depends on the actual strip upper estimates. The graph certifies them directly for its own axes. Identifying ranks of the two prefix masks without identifying the mixed test would lose the direction of the inequality.

## Where to obtain the first paid approximation

I originally tried to use the support calculation for \(C_q(\bar U)\) before the first comparison of realized queries. That would use the desired result to justify an input to it. A one-sided rank comparison suffices instead. Keep the old target, the query and its actual vertex unchanged, and enlarge the hidden covariance from \(X\) to
\[
   (X_o+\eta I)\oplus(X_f+\eta^{-1}C^*C).
\]
The difference is positive semidefinite. Normalized rank of the augmented formula can only decrease. In the new disjoint diagram the product of the old PP target and the fresh section is a subobject of the solution set. The fresh residual width is \(p-r\|Cq_f\|^2/\eta\). The old loss is bounded by \(L\eta\) using the rank Lipschitz constant before adjoining the vertex. The change of the comass is exactly zero.

Taking \(\eta\) proportional to \(\sigma\) and \(p\) of order \(\sigma^{-2}\) with the explicit old bounds gives a witness within rank error \(\sigma\) and with degree at least \(-p\sigma\). This suffices for the incidence test. It gives no uniform degree limit as \(\sigma\) decreases. At the later matched step a single price in b10:csval gives a second route. Meet the paid representative with the actual top \(T\), join the actual bottom \(J\), and subtract the bottom degree. If the ambient zero call is at most \(v\) and \(d(T)\ge-v\), the additional cost is at most \(3v\), independently of \(d(J)\).

## Independent copies and rank descent

I wanted an alternative using only one positive distance price, in the form already used in b26io:roster. Trying to draw a random coordinate from a general predicate register is unjustified. Only the ordinary coordinate argument of b26ix:copy has those rows. Trying to contract through a tensor dual can introduce a factor equal to the dual rank, which is particularly bad on long powers.

For \(X\le A\otimes B\) write \(e(X)\) for the rank distance of two independent lifts on the same \(A\), dividing by the two spectator ranks. Replacing those lifts by their meet and join does not decrease the sum of the objectives when adding the spectator preserves the normalized degree. The two normalized ranks are the old rank plus or minus \(e(X)/2\). Therefore the second moment of rank increases by the mean of \(e(X)^2/4\). At some depth below \(k\) the mean discrepancy is at most \(2|A|/\sqrt k\). The loss from each copy of a spectator with small negative top is also explicit. The powers needed for this argument are large, up to \(2^k\).

The key question is how to descend an almost agreeing \(X\). Write the current whole spectator as \(P/Q\) in a fresh auxiliary word \(F\), with rank fractions \(p,q\). Use \(n\) fresh positions of \(F\) and take the ordinary preimage of \(X\) in each, one at a time. Sort these \(n\) terms by adjacent join and meet. With one extra original spectator still present, compare each preimage to the ideal cut which is full on \(Q\), has the original \(X\) on the middle grade and vanishes above \(P\). The cost of each comparison in rank is \((p-q)e(X)\). Sorting is nonexpanding for the **sum** of distances. On the ideal side all terms are lower sets of one product grid. Thus the two counts of occupied positions have the binomial marginals of parameters \(n,p\) and \(n,q\).

Take the sorted outputs with index weights equal to overlap with \((nq,np]\). Their total weight is \(n(p-q)\). The mean distance from the original \(X\) is at most
\[
                     e(X)+2|A|/((p-q)\sqrt n).
\]
The factor \(p-q\) cancels on the input errors. There is no multiplicative rank loss on \(e(X)\) as the auxiliary word grows. For a fixed finite test list one may just use the weighted sum throughout. A thin grade can be omitted before this argument against its mass and its ordinary positive call. A bound on the size of \(F\) is still needed for bounded fresh positions.

For a subobject of a neutral auxiliary word, the simpler sorting argument gives the objective estimate directly. Below a nonzero paid bottom one obtains the explicit price \(-|A|d_F(Q)\) using the two active tails outside the middle interval. If the top \(P\) is clear, this is controlled by the positive call of the quotient. The proof requires the fresh active candidates to be admissible at the stated degree. One cannot silently replace this active call by an older smaller one.

For the full comparison on a general grade, only a single distance-price upper check against the indicated descended target is needed. For an already Lipschitz regularization, a bound at the cylinder itself suffices. The equation \(d_m(Y^\uparrow)=d_A(Y)\) is a direct sum identity for genuine repetitions of a measured coefficient after removing its scalar shift. This same equation is an extra compatibility statement on a different product. The proof never estimates a mixed degree variation by multiplying a rank error by an unspecified Lipschitz constant of high tensor powers.

## Two traps with regularization

* With a large negative tail on the inactive factor the relative score on a strip cannot be computed by subtracting an unidentified bottom. Use one product pressure \(C_N\) on all preimages. For the bottom use a rectangle with a near witness at \(-N\) on the spectator. This costs \(O(a\nu+M\nu/N)\) if the positive call and the finite deficit are at most \(\nu\). At the first cell take the absolute upper bound before subtracting the pressure at zero. This cancels the possible extra \(C_N(0)\) exactly.
* One-sided strip bounds in both directions at the same regularization index do not imply the two-sided assertion. On each coordinate plane give a noncoordinate line cost five and the coordinate subspaces cost zero by the rank formula in b10:cygfail. Add the two cylinder costs on the product. At price one the costs become distances to coordinate subspaces. Every line strip against the whole opposite plane has its correct one-sided upper estimate. But rewarding a noncoordinate line on each side with coefficient four gives individual slope lists \(3,1\), so the convolution at six vanishes. Their tensor line has score one at six. Its cost would be two on the product of the two induced ordinary intervals, and is only one under separate clipping.

## Numerical scope

The route with active strips has no dependence on the rank grid, on the reciprocal of a positive increment, or on the size of the last mixed optimizer. The route by copies trades these strip requests for repeated lifts and a single pressure comparison per selected target. For a matched law the ordinary end errors can be chosen after the copy count at the fixed coarse width. For an unbounded law first use separate exterior grades with an unmarked comparison. Otherwise one would be asking for a tail smaller than a quantity determined by a count which itself depended on that tail. At the initial query only a unit negative strike is needed, with one additional ordinary comparison on the omitted grade.

A proof of finite PA feasibility for every ordinary interval can make auxiliary selections internally. When the only available ordinary operation is checking a predeclared list, the listed alternatives and their actual images must be present. The new computations bound their **counts**. They do not force near witnesses to have bounded descriptions on an arbitrary numerical language. On the return path no such description becomes an initial PP template. The final price list still tests members of a family already produced, and every change of the actual query by a hidden comparison uses the original external rank divisor.
