# Working notes on choices, charges and repeated groups

## Which arithmetic is being used

I use HC for the draft `horizons.tex`. There are three domains. A rational finite table can be checked in a number model of \(I\Sigma_1\). The table of decisions for each fixed formula of the Boolean and bounded closure of \(\Sigma_1\) is in the ambient extension \(K\). In a separated cut \(J\) a finite collection of these decisions can be used as trace parameters for positive induction. A bit trace about a decision made in \(K\) does not identify the numerical result as a number of \(J\).

The elementary construction first fixes the block constants. Its countable elementary chain supplies uniform narrowings of coded arrays. Only afterwards are the cuts chosen. Choosing individual cuts first and extending the model later could introduce new strategies for which the old separation proved nothing. A first illegal move in a variable game is meaningful once membership on the whole play has a bit code. I extended this to rectangular families with different row lengths. Processing the column of lengths simultaneously prevents an illicit maximum over a nonstandard number of external stages.

For later games used inside earlier decisions, the whole later block is held fixed when the earlier block is thinned. The number of colors on an earlier arity counts the actual formulas and parameters. Counting the possible future codes would destroy the growth recursion. Conversely, an unconstrained later integer parameter could give the value of one earlier marker and break homogeneity by equality testing. The later length in `hc:future` is computed from the short inputs inside the fixed decision.

## Local energy comparisons are insufficient

The critical use of induction in the binary search is on a record through a numerical number of actions. There are \(2^h\) calls for leaves and \(2^h-1\) of each other kind. Partial solvability on every possible retained list at each height would be the wrong induction predicate. Prefix solvability of one recorded run is positive, provided restrictions of passing certificates and actual rejections are available. The final energy induction makes a separate demand. It requires one numerical table of node values. Uniform positive approximations at the single error \((hb-C)/(4(h+1))\) suffice since a comparison costs \(2\sigma\) at each height.

I tested the weaker interpretation allowing individual model-valued energies with numerical comparisons only. In a countable nonstandard model, order-embed the underlying order externally into ordinary rationals \(t_x\) in \((1/4,3/4)\). For infinite \(a\), energies \(2^{\lfloor a(1-t_x)\rfloor}\) are separated by a factor of at least four at every ordered pair. With loss \(1_{x<y}\), combine by maximum. Even the relation comparing an arbitrary third proposal with the prescribed drop is elementary in the indices. Every coded list has a perfect response, while \(x+1\) rejects \(x\). This rules out a local-only interpretation. HC currently includes the joint energy clause, so this counterexample delineates its necessity.

A separate obstruction shows the quadratic dependence on inverse error is real. In the rational unit ball the losses \(1/k-x_i\) admit exact solutions on each \(k^2\)-list. In dimension \(4k^2+1\) a simultaneous solution at tolerance \(1/(2k)\) violates the norm bound. All certificates are rational here.

## Weighted responses and prices

A feedback rule using unrounded rational losses of \(K\) could compute weights outside \(J\). I round inside \([-M,M]\) at spacing \(\beta\in J\) and subtract one grid unit. The rounded responses have weighted excess at most zero. The sum of squared positive debts then increases by at most \(h(M+2\beta)^2\) per action. True losses at the leaves add at most \(2\beta\). The balanced midpoint comparison uses only the actual midpoint error on each level if the true readings have a joint table in \(K\). The midpoint operation must apply even to weighted answers that fail individual tests. The weaker retained-list operation is enough in the binary search because both its inputs already pass the retained list.

For mixtures with fixed time and fixed label second moment the exact correction is half a pairwise difference calculation followed by division by \(2t\). On Euclidean sites the condition becomes a dot product of differences of the two barycenters bounded by the squared norm of the difference of the vector first moments. This gives an if-and-only-if test on pairs. A common probability or common squared-mass array gives the fourth-power chart correction \(2^{13}Sa^4/t\) by using the variance of the centered first moments. The original proof permits four times this error.

On the probe objective one can avoid summing nonrational objectives. Certify positive integer bins separately and minimize their integer sum. Replacing one record forces that bin to be minimal. No common denominator for real-valued objectives is needed. For the three measured sums keep the sign of each error until after substituting \(Z_2\). The middle coefficient is \(M-2L=p\). The two endpoint coefficients are \(L\). Thus all are nonnegative, and a common upper error costs only \(M\delta/c\). The best quadratic-to-linear modulus contributes \(\sqrt2 A\sqrt{s+\delta/c}\) when the modified linear coefficient can actually be charged.

## A common row event

The signed moment proof uses conditional independence on sets of at most four rows. The mixed \(2\times2\) moment and the determinant mean must be fixed conditional on each experiment. Averaging over experiments then preserves orthogonality of the centered one-row terms and the degenerate two-row terms even if it destroys unconditional independence. The estimate against the random matrix uses Cauchy–Schwarz on that same law. Averaging the whole matrix first would lose the determinant event.

The numerical reserve in the moment calculation comes from
\[
  \mathbb E F\le p_e+5D^2/m+5/512\le p_e+10/512 .
\]
Rather than select rows and discard exceptional diagonals afterwards, charge the mean of the diagonals above \(K_0=256D^2\). This costs at most \(2/512\). At \(p_e\le1/128\), the total is at most \(1/32\). With \(j\) pivots left the trace still available on the capped rows is at least \(j/8-W\). At \(W<1/16\) one low-diagonal choice always works. At \(W<3/64\) the fraction of working next indices is at least \((8j-7)/(64K_0)\). Multiply the conditional fractions without replacement. The success mass averaged over all \(d\)-sets has the larger of two floors
\[
 \alpha_1=((16r+10)\tbinom md)^{-1},\quad
 \alpha_2=(32r+19)^{-1}\prod_{j=1}^{4r}(8j-7)/(64K_0).
\]
The second loses no further factor as \(m,n\) grow.

A useful last improvement was to postpone substituting \(p_e\le1/128\) in the proof. In the two cases the mass lower bounds are affine, with slopes \(-32\alpha_1\) and \(-64\alpha_2\). Select \(c=32\) or \(64\) from the larger floor \(\alpha\). The single comparison
\[
                  c(p_e-1/128)+b_e(u)/\alpha\le1/4
\]
allows an extra \(\alpha/4\) of accumulated charge after that prefix and still leaves mass at least \(\alpha/2\). A fixed numerical list permits \(1/2\) on the right directly. This avoids constructing geometric operations on a mixture. If the individual signed estimates of IV 38.5 already hold, \(p_e\le1/512\) gives room for total charge \(11\alpha/16\) or \(7\alpha/8\). The old diagonal cap in XI 148.4 exceeds the new one, so its specified mass grid has enough precision.

## Selection and repeated copies

The parent matrix in the sign comparison is retained on each refined label occurrence. For a row set \(I\), its success event \(S\) uses the determinant and cap on that parent. Write \(s=\Pr(S)\). Remove unary failures on the prefix to get \(S_u\) of mass \(s_u\). A later cost of arity \(k\) is measured on an actual occurrence projecting to the product of these parent spaces. Its contribution is its integral on \(S^k\) divided by \(a^k\tau\), where \(a=\alpha/2\) and \(\tau\) is the desired conditional tolerance. Take the maximum \(C_u\) over these normalized costs. Then
\[
   s-\min(s,s-s_u+C_u)=(s_u-C_u)_+ .
\]
This equality permits a maximum after computing each unconditional integral. It does not require the pointwise maximum over all products on one common product space. The positive part on the right averages to at least \(a\). One experiment and one row set give \(s_u\ge a\) and \(C_u\le1\). Restriction to \(S_u^k\) cannot increase a nonnegative integral, and division by the actual mass gives the desired conditional bound. The factor \(a^k\) may be replaced by \(\max(a,s_u)^k\) for an improved comparison. A separate unary cost requiring a pointwise conclusion must include the joint failure event. Controlling individual bad masses alone fails even for singleton tests on a uniform finite space.

For \(J\)-indexed measurements, after selecting the experiment use a table through a bound \(v>J\) in \(K\). The predecessor of the first failing numerical bound, or \(v\) if there is none, still exceeds \(J\). Thus the same unary event and row set work through every requested prefix. Its event code need only be in \(K\). The row indices are in \(J\) by their size bound. Availability of the event in a separate algebra of geometric projections is an additional condition.

On an actual product score matrix with \(G_i\ge\ell I\), diagonal cap \(M_0\), and all indicated mixed determinants at most \(u\), the residual through another group is at most \(u/\ell^d\) on each diagonal. For a column in its own group first project through another group. The coefficients have squared norm at most \(M_0/\ell\). Two uses of the preceding bound give the common entry bound \(2(1+dM_0/\ell)u/\ell^d\). The proof applies to a different approximation on each mixed block when its entries agree with the same scores to a known error. Metric, composition and intertwining defects are explicit blocks of these residuals. A conditional bound on the maximum mixed determinant gives corresponding conditional mean bounds. Exact equality on a larger numerical array cannot be inferred from errors infinitesimal relative to a smaller cut.


## What prevents a charge from moving past every prefix

For a fixed experiment the budget increases from zero to at most one. This alone gives no control uniform over experiments. To test the failure mechanism I took three independent signs \(A,B,C\) per row, \(r=1,\ D=5\), and labels
\[
  T=(A,A+C,B),\qquad g=(A-C,C,B/2).
\]
Here coordinates are \(11,22,12\). The mixed moments are exactly the specified diagonal moments, the determinant mean is zero, and \(\mathbb E\det(T)Q(g)=1\). The matrix \(3I/2\) passes all determinant and cap tests, and the signed scalar is \(-3/4-1/(2m)\). Every name \(e\) uses this same experiment and incurs the charge \(1_{y\ge e}\). Every prefix has a perfect response. Every mixture whose support list is coded in \(J\) incurs a simultaneous violation at an index in \(J\). This rules out a deduction of uniform charge control from the rank law or finite-prefix existence alone. It is a counterexample to that shortcut, with no claim that it is realizable on the original elliptic geometry.

A positive criterion uses disjoint intervals with an increase exceeding \(g=\alpha/4\) on some experiment. If the packing cardinality is bounded in \(J\), maximize it by witnessed search. Among lists of that size minimize the sum of the right endpoints. Taking the last point of each interval hits every qualifying interval. Any missed interval would be disjoint from all of them or could replace just one of them and reduce the sum. This avoids an iteration of searches for least possible endpoints, which would have made the partial history include assertions of minimality. The hitting set gives a common reference measure, and conversely a common modulus bounds the packing number by total mass divided by the least mass of a qualifying interval.

There is an even weaker condition on actual responses. Failure of all available responses at some later prefix would supply arbitrarily long increasing lists by positive induction. Each row of the resulting matrix of readings is low before its own transition and high afterwards. It suffices to exclude a single length of these triangular patterns. A bound on all experiments is unnecessary in this version.

## Finite triangular estimate and incidence support

For \(N=2^m\) the skew kernel \(A_{ik}=1/(i-k)\) off the diagonal, padded to columns \(-N,\ldots,2N\), gives a rational calculation. Its row Gram diagonal is at most four. The off-diagonal at \(i<j\) is \(2/(j-i)^2+(q_i-q_j)/(j-i)\), with \(0\le q_j-q_i\le2(j-i)/N\). Each absolute row sum is at most fourteen. Restricting to the original square thus gives norm at most four. The absolute sum of column sums there is at most \(2N\), so column thresholds introduce only \(2NRL\) of error after lowering each to the largest low value. A triangular gap \(\theta\) gives \((m-1)\theta\le12RL\). A tree with one coordinate per internal vertex realizes the triangular matrix with norm product \(m\theta\). This pins down the logarithmic order by finite rational operations.

On a sequence of disjoint qualifying intervals the subtraction \(b_{e_i}(a_i)\) reduces each earlier column to a nonpositive reading and all later columns exceed \(g\). One extra scalar feature suffices to absorb this subtraction. For response patterns the two prescribed thresholds already give the gap. Exact representations of a single common infinite array are unnecessary. Disproving one finite pattern requires feature bounds only on that pattern.

Finally, on the Walsh basis of the graph example each test exchanges strings \(t,t'\) differing on the first \(j\) bits. On this two-string orbit the plus-direction and minus-direction incidence integrals add to \(1-|x_t-x_{t'}|\). For an average of candidate scores of weights \(w_i\), the deviation from \(1/2\) is exactly one half the expected absolute value of the signed sum over \(i\le j\). Its worst value occurs at the last test. Equal weights minimize the worst value at a given support size by finite symmetrization. The second and fourth moments of the signed sum give the lower and upper bounds of order \(1/\sqrt{k}\).

