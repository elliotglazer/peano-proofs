# Working notes on the second return in weak arithmetic

## Starting point

For the second comparison the target is a loss below \(0.006\) at each of the two actual bracket powers. The same lower object and cut at \(n\) must work for a list of primes \(q\). The selected upper objects have width \(qn\). The auxiliary vertical receiver can depend on \(q\). The useful absolute gap before the final division is proportional to \(d_q\,10^{-82}n(qn)\). Thus it is feasible to make a bad-pair tree with arbitrary numerical values for the late cuts. A tree with a separate old realization for each cut would prove a different statement.

The old argument selected dyadic subsequences of low-cost thresholds by a predicate asserting unbounded recurrence of a cell. An internal list would require simultaneously making those decisions and recovering the degrees of many generic terms. The table in 11/weak-order.tex contains a more useful quantity. With cost \(f=-d\), let
\[
 F_j(X)=\inf_Y(f(Y)+j\Delta(X,Y)).
\]
It is \(-C_j(X)\) and is the equal-penalty \(G_{j,j}\) of 10/weak-w.tex. The approach below spends a finite penalty only on a change in a rank or a local length. I did not assume a real coordinate \(\sup_j F_j(X)\). The two wave estimates of b10:iwfree do not by themselves create the markings or the ordinary local diagrams.

## One arrow and an endpoint correction

For \(X\le A,\ H\le B\) and an integral arrow \(g\), the two outputs are \(K=X\cap g^{-1}H,\ J=gX+H\). Their ranks sum to those of the inputs and they increase on enlarging an input. Their two distances together therefore cost at most the sum of the two initial distances. On a \(v\)-interval its determinant loss is
\[
 L_v=d_v |J|-|\bar g\bar X+\bar H|.
\]
Both terms increase by at most \(d_v r\) on an input increase of rank \(r\), so their difference costs only \(d_v r\). The first bound I tried doubled both constants by estimating each output separately. The stronger estimate gives
\[
 F_j(K)+F_j(J)+\sum L_v\le F_{j+\sum d_v}(X)+F_{j+\sum d_v}(H).
\]
It is valid on the saturation and on the corresponding projected local map. An image can lose rank on the interval, so replacing it by the reduction of the saturated image would erase the needed term.

Team 24's b24:vpen treats the identity arrow. Intersect the graph of \(g|X\) with \(A\oplus H\). A shear identifies the graph with \(X\oplus0\), the intersection with \(K\oplus0\), and the sum is \(A\oplus J\). At positive penalty the extra endpoint prices need attention. In a general ambient the price of zero can be negative. The unremoved error is \(E_{R+D}-E_R\) where \(D=\sum d_v,\ E_R=F_R^B(0)+F_R^A(A)\). Use the sheared comparison at a large \(R\) on witnesses for the original input penalty \(j+D\). Lower only the output penalty to \(j\). The extra error then comes from a bounded monotone sum. One small increment among an explicitly bounded number of steps suffices. This avoids requesting a new near witness at a penalty depending on itself.

## Cost of the cone

A first approach was to take a separate intrinsic price on every dyadic translation graph. That works on ordinary bundles and introduces many constrained ambient observations. There is a simpler calculation. Read the price of the graph cut \(g|X\) directly in \(A\oplus B\). The first projection against \(X_0\le X\) proves monotonicity of the difference between graph price and source price. The second projection against a previous target sum gives the precise increment inequality for b26r:rev. The graph price is automatically \(j\)-Lipschitz. Thus an old image covering all but \(\eta/j\) of the fixed source needed at a revision costs only \(\eta\), regardless of the degree tail of that graph. If only a whole graph cost is available, charge the extra whole source cost against the summable sequence of revision weights. This still fits the stated constant.

On a source staircase one needs nested near optimizers. Sort by consecutive meets and joins. The pressure objective sum cannot increase under a comparison in the sorted direction. In a table of exact maximizers, evaluating the same calculation at any larger pressure \(R\) proves that every sorted entry has zero tail at \(R\). Sorting arbitrary controlled cuts without the optimality condition would not give this conclusion.

For a fixed requested penalty \(j\), take \(4js_l\le b/2\) with \(s_l=10^{-9}2^{-l}\). Use finite cone approximations at this scale and the mean-price estimate, selecting with a strict margin. For simultaneous all-penalty choices on one table, the threshold dependence of each price is \(3j\)-Lipschitz. At any binary depth a good threshold for the largest penalty passes all smaller penalties. The product tree therefore gives the closed choice directly. This argument works with an internally finite set of slots. No binary decision asks whether a sequence visits a given box unboundedly often.

## Receiver and the two prime schedules

The second broad-to-thin crossing calculation initially gave a residual term \((v_i^+-v_i^-)\Omega|U_i|\) on each upper origin. Increasing \(\Omega\) did not make its contribution to the generic image rank small. The fix is to refine the upper pieces first to relative spread
\[
 \delta\le\alpha z/(100d_*(1+M_{\rm tot})).
\]
Total pre-subdivision mass is fixed, and \(d_*\) and \(z\) are fixed by the test slots and probes. The residual contribution is now at most \(4\delta M_{\rm tot}/\alpha\) in rank units. The remaining offsets at mass width, including a whole ambient price discrepancy, are bounded before \(\Omega\) is chosen. The small low frequencies come last.

All the prime decisions can be taken at rational endpoints. In the probe search the start is increased by a factor \(1+10^{-13}\ell\) after selecting a rational bin. For reception, shorten the charged prime interval at both ends and use a low-band overlap. The deterioration in the logarithmic prime sum is covered by increasing the subtracted constant from 20 to 22. The resulting crossings have log margin at least \(\tau/8\) at both ends, and the selected primes are distinct within each application of the determinant inequality.

On a probe with tests \(1,\ldots,J\) set \(m_j=1+\sum_{k>j}D_k\), with \(D_k\) the sum of durations used on that test. All survivor prices cancel consecutively. The only denominator prices are those of the prefix support and the auxiliary slot images. A single receiver penalty chosen after the probe and crossing schedules handles all of them.

## Mixed pencils and the ordered sign

The structural issue in converting the sign proof is that a call restricted to an uncontrolled cut may be poorly approximated by simply penalizing distance to the cut. A plane with a strictly embedded line can already show the difference. In the finite example in second-weak-check.py, the intrinsic line price is \(1\) and the ambient price at the same argument is \(-2\). Using the ambient price as the intrinsic kernel price without a clamp would invalidate the pencil inequality.

For an integral row onto the selected target define
\[
 \partial_m(r)=F_m(X_{\rm source})-
        F_m(X_{\rm target})-F_m^{\ker r}(X_{\rm ker}).
\]
Kernel and image competitor distances have sum at most the source distance. If \(sr=hk\), first apply the kernel and sum operation on \(k\) against \(K_h\), then apply the kernel and image operation of \(r\) to the first kernel. The final outputs are the designated input of \(h\) and \(K_r,K_s\). The total distances telescope. This proves \(\partial_m(h)\le\partial_m(r)+\partial_m(s)\), even if \(k\) is far from surjective on its cut. With b11i:clamp, work at a higher output penalty on the full words, clamp the two terminal kernels and let the intermediate ambient kernel price cancel. Only the original strict column intervals must be controlled.

A single flat cut now has \(F_m\) concave on full square lines. Propagating an anchor upper bound by reflection gives upper bounds at all fixed positions from ambient calls. For unrestricted directions grade an arbitrary competitor. Its variation in grade ranks is bounded by its total distance from the cut. At \(m\ge N\max|c_J|\), this pays for the change in the test at the long endpoint of the progression. Use the two secants at \(\pm N\) to recover the linear increment to prescribed accuracy. This needs only the ambient shifted calls on the grades. Pure marker variation is controlled by chords to fixed outer points. A common short \(h\) in b25:mesh can therefore precede the \(\theta/h\) twists and the final penalty.

At a finite cube subtract the pure quadratics and interpolate the remaining vertex values. A quadratic lower bound and one center value bound the mean absolute vertex value. The square-free terms of degree three or higher are then small on the inner cube. The coefficients need no sign decision. To compare two nested systems use the integral change to \((A+\tau I,0,0)\) on a quotient and take large signed amplitudes. The allowed generic kernel size depends on the final penalty, so the auxiliary combination list is chosen last.

For an enlarged reference product the leading square test follows from the two signed large scalings. The second difference of the leading reading is a homogeneous quadratic whose diagonal entries are known to be small. Testing sums and differences of basis vectors bounds its off-diagonal entries. A rational square-coordinate cube and a rational linear correction enforce exact square affinity of an interpolating polynomial to the desired finite accuracy. The same polynomial must be restricted on all 24 pairings.

There are two different tensor estimates on those pairings. If the factor paired to the reference carries the variable cut, the fixed partners have bounded first absolute moment, so an \(O(1)\) error in the price suffices after division by \(n^2\). If the varying pair is whole and the cut lies on a fixed factor, a bound by the varying absolute moment would generally cost order \(n^2\). The direct tilted convolution estimate leaves only the varying whole tail at the chosen penalty and the bounded price of the fixed cut. Choose the scaling first and the tail penalty afterwards. The resulting measurements use the ordered horizontal readings of b07:f-sign, not pure quadratic values alone. The opposite-sign example in realization.tex still obstructs a shortcut omitting those readings.

## Separation and remaining scope

The newer b25:wranchors and b25:wrsecond use a smaller interface. On the original horizontal table take one controlled near witness \(V_j\) within \(10^{-4}\theta j\) of the optimized \(T_j\), where \(\theta=10^{-40}/4\). Provide the second-prime diagram only for those witnesses with a one-sided transfer of their two bracket image lengths back to the original horizontal table. The lower rank \(.989\theta j\) and the price and origin allowances fit b26iw:second. The terminal numerical sum is \(.006(1.011)^2+.001+10^{-4}(2+10^{-4})<.009\). This permits separate vertical tables per word and prime. The old horizontal observations still need their common identifiers and transfer tests.

I checked the precise penalty in that schedule. If one first uses a lower width price at \(1+a_i\), then telescopes the determinant without any refinement, a superfluous unit appears in the input penalty. For the upper origin pass to near witnesses at \(a_i+D_i'\), take the output price at \(1+a_i\) there, then replace the source output by \(a_i|K|\) and the tape output by zero. Transferring these lower bounds back costs only \(a_i\) times the input distance. Thus the smaller input penalty in 25/weak-return.tex is sufficient.

For the local combination trick, distinct integers can have the same residue. A relation among the initial kernels projects in each coordinate into the kernel of the product of the other combinations. Its length is charged by the sum of the two-column defects plus the losses of the integer differences. The latter are bounded by \(R'\log l/K\) for \(l\) tested combinations. This permits one common scalar cutoff after the list is known.

A single low finite price does not give rank approximation to every precision. For example put zero cost on an ordinary direct summand and cost \(C\) per rank on a complementary fraction \(\delta\). The price of the whole at \(m\) is \(\delta\min(C,m)\). For any fixed \(m\), taking \(C\) arbitrarily large leaves this price unchanged once \(C\ge m\). No budget independent of \(C\) then certifies approximations to error below \(\delta/2\). Hence b26iw:controlled uses the original slope estimate, a controlled cut, or the stronger price requests when the local product rule calls for such approximations.

The arithmetic exit is an exclusion of bad numerical records. Its depth is uniform by a closed failure tree, with all discrete alternatives and the two unnamed horizontal slots included before computing the depth. Constructing one common marked and local table satisfying the hypotheses remains a separate part of W. In particular separate positive results for one prime at a time do not supply the required coherent lower horizontal graph.
