# Research notes on the reserve graph, pressures and flags

The source is `reserve-flags.tex`. The comparison starts with the jointly presented reward system of `working/reserve.tex`. The local separation of upper numerical arrays gives indicators on every bounded interval of the cut \(J\). An indicator on each interval and a single trace on the whole cut have different consequences here.

## What must be changed in the argument over PA

In `b28:ctrace` the successful indices of
\[
             \exists X\in K\ \forall t\in J\ \Phi(i,t,X)
\]
were treated as an arithmetic set. This used conservativity and arithmetic induction. The reserve version gives a \(\Pi^0_1\) formula over traces, one upper witness array on the successes, and bounded indicators. For a family of upper prices \(b\), let \(T_G(b)\) denote the same test with one flag of ordinary distance zero from \(G\) and cost at most \(b\) in ordinary value.

The local bits suffice to bracket infima on any one finite mesh. They suffice for induction through an arbitrary \(J\)-finite number of tests, so long as the prices are already named. One cannot turn the bits for each mesh into a fast name by simply repeating the proof. Even the usual search for a fast subsequence of an arbitrary Cauchy sequence may need more sets. A modulus or a given limit with the required approximations works. The lower-bound test \(\forall k\,\neg T_G(b-2^{-k})\) itself can have two unbounded quantifiers.

I kept the following three cases separate.

1. At a fixed penalty \(p>0\), optimize \(c(X)+p d^2(X,G)/2\) on numerical tokens. Its negative is a reward. Choose one winner and read one objective value. Subtract its measured penalty to read the cost of the winner. This gives the ordinary minimum on the winner's class, since the penalty is constant there. For an indexed family the winning entries and costs must have joint readings. There is no joint reading requirement on all competing options.
2. For a prescribed class use the upper price test itself. With a common grid of options, \(T_G(b)\) is equivalent to \(E_p(G)\le b\) for every positive integer \(p\in J\). A large finite penalty forces every distance in a prescribed prefix, and the same-prefix witness rule gives a single representative. Thus the entire class upper cut is available. A modulus for the increasing pressures, a pair of matching comparisons to a proposed value, or the single slack test of `rs:same` suffices for an exact name.
3. On \(i<a\) with a given common bracket in \(J\) and at one accuracy, use the local success bits on a mesh finer than that accuracy. At the predecessor of each first passing point there is a fixed-pressure countertest, witnessed by a penalty and an approximation depth. These are positive numerical witnesses relative to the joint table of envelope names. Collection of the witnesses gives a single penalty for the list. If the downstream range is a proper smaller cut, the mesh may be chosen finer than all of its precisions as in `rs:lower`. This does not change the defining tests of the domain, which still run over \(J\).

For a fast positive table over \(J\) its code can be used to get a rational multiplier in \(K\) to all ordinary precisions. Totalize decoding through a bound above \(J\) and take the largest rectangular prefix passing the Cauchy inequalities. Every \(J\)-bounded prefix passes, so the last available column gives a common representative. Clamp positive multipliers to \([1/f,f]\) away from the original indices. For ordinary pressures this changes no comparison at finite objective because the penalty statistic of a bounded trial is ordinarily finite.

## A finite contraction estimate

Let \(f>J\) be the scale and \(R\ge f\) one moderate bound on total length, score cap, displacement coefficients and height Lipschitz constant in \(d_1\). Work on a grid with mesh \(R^{-200}\). The important parameters are the actual powers, since a displacement multiplier can be much larger than every member of \(J\).

For \(F_{A,p,U}=A+p d^2(\cdot,U)/2\) use trials of error \(\xi=R^{-120}\), where \(A\) is a leakage, their sum, or clipped height. The key identity is
\[
 d^2(X+a,U)-d^2(X,U)
    =2a(\operatorname{tr}X-\operatorname{tr}U)+M a^2 .
\]
When \(A\) shifts by \(\lambda a\), testing \(a=\pm R^{-50}\) bounds the error in the shifted trace of any trial of error \(2\xi\) by \(R^{-48}\). Meet an optimizer at \(U\) with one at \(U\wedge gU\). Joint submodularity of the squared distance gives a trial at the smaller center with only twice the error. Its trace is therefore almost that of the previous smaller-center trial. Repeating with \(gU\) gives an estimate on the common meet. Substituting in the formula for \(d_1\) shows that the cost of each commuting test increases by at most \(R^{-45}\).

This needs no completed space or iterated limit. The proof of height preservation does use one segment test. From a leakage trial \(X\) take a height trial \(Z\) at penalty \(R^{10}\). Its distance to \(X\) is at most \(R^{-7}\). Contraction for the height step forces the leakage objective of \(Z\) to be nearly as good, so its distance to the original center cannot be much smaller. Apply the strong convexity comparison on the segment from \(Z\) towards the original center, at fraction \(R^{-30}\), rounding once. After multiplication by \(R^{10}\) and division by the segment fraction the stated errors leave \(H(X)\le H(U)+R^{-4}\). The argument for a finite law is obtained by summing the comparisons towards its actual atoms. For a leakage trial the same segment estimate gives an objective gap of one half the penalty times squared distance, up to \(R^{-15}\).

## Prescribed upper bounds without individual infimum names

First ignore symmetries. To adjoin one upper test, take a trial for that cost with a penalty above \(J\), sufficiently slow that its payment on the given separate representative is ordinary infinitesimal. This comparison keeps the class, meets the new cost bound and preserves previous bounds by contraction. The induction predicate is the finite prefix test with the given prices. Invoke the local indicators of `rs:main`. This produces a common flag \(V\). It does not give a numerical record of an iteration with an external optimizer as a function.

The difficulty in making \(V\) invariant is that the inequality
\[
                   \sum_i q_i(Y)\le\sum_i a_i
\]
has no coordinate implication for upper prices. In the previous PA proof the membership of each \(a_i\) at the lower endpoint was used here. Encoding invariance as another positive test would also require control of all upper scalars.

I chose one interval of penalties after \(V\) is fixed. The center \(G\) is invariant. Let \(m\) be the largest integer with \(2^{3m}\le R\) and \(2^{3m}e\le1\) for a rational approximation to \(d^2(G,V)\) at error \(R^{-4}\). Then \(m>J\). On all \(m+1\) prices \(p_j=2^{m+j}\), the payment on \(V\) is ordinary infinitesimal. Choose invariant trials for the sum objective via a small positive perturbation of the squared cut lengths. This requires the enlarged reward with independent auxiliary tangent choices, and the action must preserve the unperturbed objective. The gap at a cut of length difference \(2b\) under a symmetry contributes \(2h R^{-160} b^2\) in the meet and join comparison. One nonzero difference in the residue contradicts maximality.

With \(C_j\) the original objective at these trials, compare the trial at \(p_j\) to the previous price. This gives \(p_jd^2(Y_j,G)/4\le C_j-C_{j-1}+\xi\). Use a smallest adjacent increment in one rational array. The selected invariant trial \(Y\) satisfies
\[
          p d^2(Y,G)\simeq0,\qquad p d^2(V,G)\simeq0.
\]
The interval length is internal. A monotone limit at unbounded ordinary prices has played no role.

Now pick one coordinate and a small ordinary \(\delta>0\). Test that coordinate from \(Y\) at \(p/\delta\) and call the output \(Z\). Comparison with \(V\) gives \(q_i(Z)\lesssim q_i(V)\). Comparison with \(Y\) bounds the movement payment at the original price by \(2\delta B_0\), where \(B_0\) bounds the sum at \(Y\). Every other coordinate increases at most infinitesimally by the commuting contraction. At the original objective the new trial would therefore improve any \(i\)-th excess beyond \(2\delta B_0\). The same \(Y\) was selected before \(i,\delta\). This gives the prescribed coordinate bounds simultaneously, including height when the tests have the two zero bounds.


## Clipping, regular comparison and actual height

At zero and the whole object the clipping normalization matters. With the convention \(H_e(U)=-\sum h\,e(U_\nu)+B e(1)\), the exact correction between the clipped height and a maximizing actual flag with the movement payment is
\[
              B(C_f(0)+C_f(1)-d_0(1)).
\]
Here \(C_f\) is the maximum before subtracting \(C_f(0)\). It lies between zero and \(3B\alpha\) under the stated bounds on degrees. Omitting the endpoint terms loses this identity even on a Boolean lattice.

Independent maximizing cuts need not be nested. Insertion by join and meet gives actual nesting. To allow nonmoderate negative values on other candidates, record a joint numerical table of the intermediate query values. A first total below a large negative moderate cutoff is ruled out by summing prior decreases on that table. Before a crossing every term is moderate using the upper bounds and the moderate length. At the crossing the one-step comparison enforces the same property. This allows the negligible errors to be summed without induction on an external maximizing predicate.

The exposure calculation at an invariant center requires the actual restriction to an enlarged target, the radix and the clearing estimate from `b28:cexpose`. They are independent of the existence of the reserve graph. Under those assumptions an optimizer of actual height plus a finite penalty can be chosen invariant by the cut-by-cut perturbation. For just a prescribed height upper test take a slowly increasing upper penalty against the known actual trial. The upper test gives the needed comparator even if the actual infimum has no name.

To approximate a height envelope at a center with regularity bounds, write \(W\) for its invariant height optimizer and \(G\) for the center with all upper tests simultaneously imposed. At \(W\) take a trial for the sum of basic leakages at a large price \(p\) in \(J\). It is enough to assume one segment comparison towards \(G\). Its objective gap gives
\[
 Q(Y)+p d^2(Y,W)/2+p d^2(Y,G)/2
       \le Q(G)+p d^2(G,W)/2+R^{-15}.
\]
This controls both the error at the original height envelope and finiteness of all basic tests. The height estimate keeps \(H(Y)\) below \(H(W)\) in ordinary precision. No lower value for any of the displacement tests was used. At a finite law the strong gap gives uniqueness of the minimizing class, and upper bounds on other coordinates can be improved by changing the starting representatives within their classes.

## Two obstructions

The first attempt at a general counterexample used a chain with ranks \((1-2^{-n})/2\) and an increasing cost \(a_n\). Put one more endpoint at rank one of cost zero. Every degree on a chain is supermodular and a sufficiently large clipping leaves this one unchanged. At the binary flag of index \(N>J\), ordinary distance zero forces the upper sets to have index at least \(k\) on almost the entire positive score interval for every \(k\in J\). The opposite direction follows by a bounded search above \(J\). Using
\[
         a_n=\sum_{e<n,\ \exists t<n\,D^*(e,t)}4^{-e-1}
\]
therefore codes the projection of a trace \(D\) in the relaxed cost. The local prefix bits give the finite lower and upper estimates needed to decode a purported real name. A global trace for the projection would be the desired stronger comprehension.

There is also a displacement example. One cycle for \((e,s)\) has length \(c2^{-s}\) and atom weight \(4^{-e-1}/c\), with \(c=2^N\). Turn on its first half precisely when \(s\) is the first hit for \(e\). The cost of a one-step shift times \(c/2\) counts \(4^{-e-1}\) on this cycle. Every ordinary hit retains this cost in every representative, by the variation between the two half averages. Turning off the cycles after a threshold above \(J\) costs ordinary infinitesimal distance. By choosing this threshold below every spurious late hit for \(e<m\) one gets the matching upper bound. At each finite penalty the optimization is just the scalar minimum of \(z + p2^{-s}(1-z)^2/8\) on \([0,1]\). This exhibits the failure of a general passage from the table of pressures to an exact class minimum even for one permutation test if arithmetic comprehension is unavailable.

The second obstruction concerns an unpriced list of finite costs. For \(\forall i<a\ \exists y\ \forall t\ D(i,y,t)\), let \(y_i\) be the least successful \(y\) separately. Use commuting shifts on different components. Give one unit of cost to a cycle indexed by \(i,e\) when all \(y\le e\) have a failure. Weight and lengths make the contribution independent of \(e\) and the activation time, with uniformly bounded total mass. Each individual minimum is then \(y_i\). A joint finite bound, or a common representative with finite costs and their numerical readings, supplies the collection for that \(\Sigma^0_2\) assertion. This explains the finite bound input in the regularity application. Neither example claims to encode these predicates in actual elliptic curves.

## Calibration via a finite list of comparisons

The previous calibration proof `b28:ccal` used induction on a predicate quantifying over all centers, times and convergence thresholds. Its lower bound can instead be tested on a finite tree of requests. For one law take iterated averages of the unchanged trial points with the two weights proportional to \(\pi_i |z_i|^2\) and \(\pi_i\). Every merge retains an explicit variance. Lower estimates for the earlier column and coordinate cost at these two centers give the lower bound at the unknown flag \(X\) by testing a midpoint with \(Y\). Half of the resulting quadratic growth is sufficient to absorb the change of the distinguished atom. Counting both positions of that atom in the pair penalty produces the signed chord sum.

To test that sum, compare the weighted average of the negative endpoints with the point on the continuation of the requested center through \(Y\), at fraction \(a=t/(\lambda W)\) past \(Y\). Strong convexity on this line gives the whole penalty at the requested center. The only loss from this replacement is \(W D_1 \rho/t\) for the measured distance \(\rho\). The branch coverage test uses actual distances to neighbors of subdivided segments. On every segment a small chord exists by the two endpoint slopes. The finite list must have enough room for the corresponding perturbations on each descending branch.

The lost lower estimate at a child is amplified by \(2/(\pi_0\beta)\), and by a further \(S\) for the coordinate part. The variance deficit also has a factor \(1/(2t)\). These constants are retained in `b28:rfresidual`. For an arithmetic check I used the scalar affine family \(h_z(x)=A+B z^2+(u+vz)^2x\) on the tested bounded region, with labels \(1,-1,2,-2\). At \(X=\mathbb E F-tv^2\) the exact barycenter slack is \((\mathbb E z F+t u v)^2/t\). The prescribed tangent velocities have zero first entry and moments \(v^2,u^2,-uv\). The earlier centers are the exact optimizers and the two unperturbed sides cancel. This directly checks the two factors of two in the calculation. It supplies no elliptic interpolation law.

The price induction is now on an actual list of \(\Pi^0_1\) inequalities of fast names. The existence of geometric labels, bounds on the actual trial menu, compatible interpolation, the law inequality and the simultaneous initial feasibility are independent inputs. A convergence hypothesis at each individual center without a simultaneous stage on the indicated list does not itself supply those data.

