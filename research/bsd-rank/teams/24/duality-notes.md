# Working notes on joint volume, opposite tests and the physical program

## What needs a comparison

The useful object is a numerical state on each orbit of the row permutations, with one fixed value at every program node. A column measured after moving the markers is pulled back as \(u_f^{\mathsf T}z\). Its value and the old value enter **two opposite slope inequalities**. Minimizing afresh for each pullback would change the comparison. The same problem occurs if a local station retains a different normalization of its interval from the one used to calculate the objective. I kept the actual row actions, the weights of the same sliced product and a common array of names throughout.

There are two different ways of doing this. The general calculation asks for numerical rank laws on additional, sometimes very large, scalar tests on repetitions. It makes no incidence assumption on the letters. In the second calculation the initial predicates on an orbit have a small description by subspaces of dimension one or two. One then needs physical matrix tests only on the formulas eventually read on the tape. This second calculation also exhibits why independent one-letter tests, followed by scalar averaging, would miss some joint ranks.

## The relation carrying the missing volume

For a projected equation \(Ax+By=0\) with \(s\) free coordinates and witness cut \(D\), its rank is

\[
 s-|[A\ B]\,(T^s\oplus D)|+|BD|.
\]

This eliminates the rank of the whole witness space. For ordered cells \(C_j\), let \(a_j\) be the gain over the preceding sum. A letter \(X_i\) has an unexplained length \(e_i\) after subtracting its incident gains. In the image of a matrix, take the gain detected by any independent set of pivot rows at that cell. This gives the lower bound. For the other side I first attempted to compute images of arbitrary lifts of the coordinate complements. That demands splittings that may not be measured. Instead add the kernels supported on the incident columns. Their gains are bounded below by the same subtraction on the preceding intersection. Thus the matrix error lies between zero and \(\sum_i e_i\) before scalar errors. Taking the above difference only costs this sum once. The rank checks needed are the full rectangle and one full minor. The minors do not require the map obtained by Gaussian elimination to be a natural endomorphism of an arithmetic tape.

Two flags have zero unexplained length by the grid of intersections in the two-column flag calculation (`teams/29/twocolumn-flags.tex`). For three different lines in a plane all incident gains sum to at most one, whereas the lengths of the three lines sum to \(3/2\). No refinement into scalar events fixes this. In fact any pair of the three has a two-event joint law, although the three pairs have no common extension as events.

For the three letters I used \(U=X\cap Y\cap Z\), \(V=(X\cap Y)+(Y\cap Z)+(Z\cap X)\). Above \(V\) the images meet pairwise in zero. The remaining relation \(x+y=z\) is the source of a plane. Every relation modulo \(V\) lifts to an actual relation, by absorbing the discrepancy in the three pair intersections. Take the actual relation cut \(D\), with \(D'\) its part over \(V\). A pair of copies of \(D\) maps by \((u,v)\mapsto x(u)+y(v)\). The diagonal input gives \(z(u)\) exactly. This last identity is important for lifting the **kernel** on the plane. A decomposition valid only on associated graded images would have given just one rank inequality.

The lift extends to an entire chain \(C_0,\ldots,C_n\) and two arbitrary other letters. Set \(X_j=X\cap C_j,\ Y_j=Y\cap C_j\) and \(P_j=X\cap Y+X_j+Y_j\), with the intersection taken before the sums. Between \(P_{j-1}\) and \(P_j\) the coordinates from \(X,Y\) are independent. For \(i<j\) the image of \(C_i\cap P_j\) is a graph \(L_{ij}\) projecting injectively on each coordinate. Indeed if \(y\) is old, replace it by an element of \(Y_{j-1}\) and transfer the difference through \(X\cap Y\). Then \(x\) is old too. Its multiplicity increment

\[
 a_{ij}
 =|C_i\cap P_j|-|C_i\cap P_{j-1}|
 -|C_{i-1}\cap P_j|+|C_{i-1}\cap P_{j-1}|
\]

is the number in rank units of planes with a diagonal line entering at \(i\) and the plane filling at \(j\). At each such step take the full preimage of the direct sum of both projected images of the graph. Lift with actual pairs \(x+y\in C_i\). The remaining single-coordinate increments, the chain inside \(X\cap Y\), and the chain modulo \(X+Y\) account for all the scalar pieces. Thus the proof needs only \(4n+n(n-1)/2\) types. With \(C_1=Z,C_2=T\) one recovers the three-letter result using two copies in the relation. The separate triple proof makes the symmetry of the three roles explicit.

On restricting the chain move birth and death to the first retained indices at or above them. Coincident ends split into the two axes. If an extra letter disappears, use the surviving axis and diagonal instead. The rank formulas telescope. Consequently an endpoint calculated once can be used on different incident edges, even though their decompositions into planes and scalar spaces differ. The change of basis is common along the orbit, so the position matrices commute with it. Corrected numerical probabilities contract in total absolute distance under the restriction. On an edge with different approximate marginal weights it is enough to pay \(R^3\|v\|^2\) times their total absolute discrepancy on the quadratic term. This avoids a simultaneous feasibility problem for probabilities on every edge. The general family of row rays has no proved chain or cardinality property of this kind.

The scalar and plane formulas have a sharp restriction. Four distinct lines in a rational plane give the same lattice of sums and intersections whatever their cross ratio. Fix the first three as the two axes and the diagonal. If the last has slope two, then \(x\) on the first axis can be completed by \(y\) on the second so that \(x+y\) is diagonal and \(x+2y\) lies on the last line. If its slope is three the same condition forces \(x=0\). Even the data of every three-letter subfamily miss a normalized rank difference of one half here.

## A dual test that uses just the original names

Write \(S=\{x:\exists y,\ Ax+By\in C\}\). Formally the reverse image is

\[
 S^\perp=A^\vee(C^\perp\cap\ker B^\vee).
\]

Here the opposite has the same carriers, reversed order and complementary rank. The formula can be read back on the original system by elimination. In particular if \(Z=SR^{-1}C\) and \(W=S'(R')^{-1}C^\perp\) is computed on the opposite, the primal representative of its annihilator is \(H=(S'^{\mathsf T})^{-1}R'^{\mathsf T}C\). For a contraction \(D\) one has

\[
 |DZ:H|\le |EC:C|+\operatorname{rk}(S'^{\mathsf T}DS-R'^{\mathsf T}ER).
\]

The identity follows by keeping one witness for the original relation and projecting. The second term permits a measured product defect. A projection on the first half followed by a kernel on the second reverses to a kernel first and projection second. Using the same order on both sides can give the wrong grade even for a single graph line. The coefficient transpose reverses only the coefficient indices. Transposing the regular representation on the hidden field basis would need another identification. There is no invocation here of an unmeasured perfect pairing on the entropy carrier.

## Volumes and large scalar matrices

The normalization at a node with \(2^j\) copies is \(2^j V_0\). The unscaled entropy query agrees in both neighboring units. An error of a child therefore enters with weight \(1/2\), so after \(h\) levels the loss is at most \(h\epsilon\). An arbitrary permutation splits into two controlled layers and two smaller disjoint permutations by alternating colors on cycles of the bipartite degree-two graph of pairs. This gives a bound \(100(h+1)^4\epsilon\) by changing the order of the bits in the packing trees. An argument that paid once per individual lane would fail at the digit count \(J\).

The volume of a new gate counts its active input and witness coordinates, with multiplicity. The earlier formulas are retained in its name. Putting all of their active variables into one simultaneous system at every use would falsely inflate the volume. This separation uses the product, shear and split rows on existing names, including their common comparison rows. It does not make those rows exist. For the dense action use prefix products calculated first in the coefficient ring. Each adjacent product gets its own short comparison. This is why a bound of \(t^{500}\) stages in the dense calculation applies to a numerical telescope, without charging that depth to every new token.

On the \(J\)-fold digit repetition one convolution is an entire integer matrix with block entries given by the numerator digits. Compare two lifts at the radix \(R_0\) by \(\Delta=(R_0-z)B\bmod z^J\). This is one raw matrix of carries, together with its two multiples. It avoids adding all the individual carry errors. A rational denominator \(2^v u\) with \(u\) odd uses \(t=\lceil v/\beta\rceil\) and an inverse of \(u\) in the finite coefficient ring. On the tape use the residue map followed by a backwards partial permutation through \(t\) digits. Clearing a common positive shift before comparing the actions loses at most \(t/J\) on removal. The addition and product errors are \(4t_*/J,5t_*/J\), apart from graph errors. Two ordinary rank factorizations now suffice for each matrix. All of this assumes the stated additive radix comparisons on the actual widths. The digits of an integer in a finite cyclic group do not by themselves form an additive splitting.

For the weighted product with pre-normalization lengths \(L_i\) and stack volumes \(v_i\), the ambient error multiplier is
\(\sum_i\pi_i v_i/L_i=V_*\). The original normalized difference of the product pair is exactly \(1/V_*\). Thus a lower certificate for this single thickness is enough. Component bounds can be weaker on very small weights. A second estimate uses occupancy of a common error image. It extends to a repeated register by grading, averaging and using the same head on each grade. It would fail for an arbitrary separate error cut per component.

## Deterministic centers and the simultaneous comparison

A best pre-step of a single trajectory can depend on the measured ranks. Choosing such a trajectory independently at every label of every node would require too many possible continuations. I used the product law of every word of length \(N=M^2\) and the uniform pre-step time. Round these frequencies to \(2^k\) leaves, using floors and a single sweep through positive remainders. Take balanced midpoints in a prescribed order. Writing \(C\) for a bound on the multipliers, \(A_0\) for the objective bound, \(D\) for the menu size and \(\xi,\zeta\) for the local movement and convexity errors, the regret is bounded by

\[
 10C^2/M + M\xi/2 + A_0ND^N2^{-k}+k\zeta .
\]

The proof sums the squared movement estimate at prefixes. The initial cost can be as large as \(4B^2\) at a nonzero start. Each depth of the midpoint tree contributes its mean error. The same construction commutes with direct sums and works against competitors that mix the spectator, because the proof holds with the rival fixed across all the trajectories. This is stronger than choosing a pre-step independently on each coefficient cell.

Uniform matrix tests at a derived state use the shear with off-diagonal entry \(D\) on two arrays of repetitions. Its integrated displacement in twice the unit equals the leakage of \(D\) in the single unit. No nonsingularity of \(D\) is needed. The shear acts on a fresh index, so it commutes with the other graph actions with their product errors. A scalar matrix mixing the original labels has no such invariance. To handle entries depending on the label address in the core estimate I use triangular interpolation and the terminal uniform tests on the **whole** cut. A bound per tiny leaf is unavailable. Likewise the surface order comparisons use all intercepts and the same core predicates across the two orders.

The installed axes bound the ordinary energies at one node by comparison with zero. The grouped calculations then feed the earlier covariance matrix theorem (`teams/24/covariance-matrix.tex`). The outcome is one positive semidefinite \(J_f\) per tested state and frame. It uses the actual columns, the pulled columns and the same energy tests at all requested resolutions. The downstream error is \(R^{-35}\) before weights. The rank and energy calculations end before any inference about the local reduction of a projected global cut.

## Remaining source problem

The finite construction still asks for the positive certificates through the initial feasibility length for the enlarged vocabulary, the common names of the passing endpoints and letters, the actual first generator and radix comparisons on those intervals, and the physical frame and marker data. The PA alternative at the source and the scale argument in the manuscript are different inputs. In particular counting the additional token strings and queries within the reserve bounds does not prove simultaneous feasibility of the original numerical rows. The emitted shorter presentations also require their station tests before one can draw any rank conclusion there. No estimate of their prices or local specialization is derived from this argument.
