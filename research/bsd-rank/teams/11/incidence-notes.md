# Research notes on sparse signed incidence

Article (`teams/11/weak-incidence.tex`) · Author review (`teams/11/incidence-review.md`) · Finite diagnostics (`teams/11/incidence-check.py`)

## Which data survive the sign choice

For a point layout the occupied station is specified by one interval, its envelope, its sign and the raw angular direction. At a fixed sign vector the eight unshifted masks rotate the angular factor by left multiplication. The mixed point increment still has a single sign on a whole section. A sign change at one station cannot be represented by changing that section at that station. The signed calculation (`teams/26/signed-stations.tex`) isolates this distinction at lines 129–153, 232–261 and 293–365. The data used in the wave increment (`teams/10/weak-w.tex`) at lines 1047–1138 and 1419–1475 are smaller than an entire diagram of every auxiliary cut.

The approach here has three parts. Keep old operators in the coefficients whenever the equations admit it. Construct one actual integer evaluation with several angular masks, local length deductions and a rank estimate. When the old matrix is already specified, estimate what a continuation would cost without changing a single old row. These procedures have different hypotheses. In particular a new matrix with a large collection of prescribed ranks need not carry a nongeneric identity involving a point pencil.

## A chain instead of a splitting

I originally considered tensoring by a diffuse object to split the old coefficient diagrams. Permuting such added factors changes some word tests, and a generic splitting has no reason to be an integral splitting. A direct rank calculation avoids both issues.

For a directed chain the piece born at \(b\) and dying after \(d\) has multiplicity

\[
 m_{bd}=s_{bd}-s_{b-1,d}-s_{b,d+1}+s_{b-1,d+1}.
\]

The natural map is from the interval chain with parameter \(\ker(X_b\to X_{d+1})\) to \(X\), using the actual maps forward. Taking their images in birth order and then death order gives the right filtration. An equation on the graded piece has kernel the coefficient kernel tensored with the multiplicity object. It lifts from this larger actual kernel at \(b\) before taking the quotient. Once the kernel claim is proved, imposing zero on the projected variables and subtracting dimensions proves the projected-kernel assertion. This deals with an important failure of a naive graded argument. In general taking images or intersections does not commute with passage to grades.

A source flag, one evaluation and a target flag fit this format by replacing the latter with quotient tests. A matrix restriction to a selected target is tested by its discarded kernel. Arbitrary further matrices on other tensor positions stay in the coefficients. In particular any remaining charged operator on such a position keeps its original entries.

## Why summing the optimal values requires new witnesses

Subdividing a competitor proves one side of the desired value equation. An arbitrary choice of one optimum per interval is generally incompatible. An interval map \([b,d]\to[c,e]\) exists along the overlap when \(c\le b\le e\le d\). Every proper target is earlier in the order. Since the predicates respect such a map, one can keep the source choice and adjoin its image to the target. The target deficit increases by at most the source deficit. This follows by applying the two optimality inequalities to the enlarged target and the part of the source which already maps there.

Processing the sources in reverse order terminates without a convergence argument. The new choices can lose exact cutoffs in the process. At a common fixed penalty \(N\) the degree difference inequalities still apply and the total error grows by at most \(2^h\) for \(h\) proper pairs. A single final optimization turns the result into a controlled witness. In the lower degree proof the map onto a grade of the assembled subspace uses the actual trajectory parameter and its denominator. This uses quotient differences, since supermodularity of the filtration alone gives only the upper inequality.

At finite primes I first tried using the specialized generic projected kernel as the local target. A local matrix can acquire a kernel of positive length without any generic kernel. Instead compute the kernel anew in the window. The trajectory lift uses the cylinder of that local kernel on a bounded neutral parameter. The quotient on the parameter carries this cylinder onto the cylinder on the multiplicity object. The change of degree of each graded interval then agrees with the corresponding modified coefficient degree. No tensor product of two arbitrary torsion modules was treated as flat.

## A single matrix for prime collisions

For a log site \(x\), a local step forward multiplies the frequency \(R=e^x\) by \(p\). The exponent for a Taylor label should increase along the path. The station notation in the upper-rank comparison has the opposite sign of the log coordinate and must be reflected first.

Give each site \(q_s\) age coordinates. At a prime path use the Taylor coefficients of an integer polynomial at \(t_s=p^{c_s}\), with \(c_s\) increasing. Projection onto prefixes of lengths \(a_s\) has local index exponent \(\sum_{s<t}c_s a_s a_t\). The monic polynomial vanishing to all the specified orders reduces every column to the first \(\sum a_s\) columns. The triangular Newton basis computes their determinant. With age step \(\tau\), choose \(c_s\) close to \(K\tau\omega_p e^{x_s}\). The factors of \(\tau\) in the coordinate unit and in \(c_s/K\) supply exactly the two height factors in the mixed product.

I considered putting the nodes themselves through one Chinese remainder construction. Taking high powers of such nodes in an ordinary evaluation needlessly enlarges the infinite-place estimates. It suffices that the columns belong to the intersection of the local jet lattices. In an order of the rows a triangular basis has diagonal entries given by successive ratios of projected indices. Reduction of entries to the left of each diagonal bounds the whole corresponding row by that diagonal. A bounded matrix of small integers to the right avoids all finitely tested nonzero minor polynomials. This separates the arithmetic size from the number of powers in a monomial presentation.

A second concern was the old lattice in a mixed row. Subtraction of the defects of two arbitrary integral arrays would give no lower bound. In the projected column lattice, first lift a basis on the old rows, and then take a basis supported on the new rows. After killing the saturated old image, the new matrix factors through the transpose of the second block. Its elementary divisors already have the required sum and are bounded by the original lattice depth. On changing a tape competitor by \(\zeta\), one loses at most the duration times \(\zeta\) from the old coordinates and the same amount from dropping dependent new columns. This gives an actual arithmetic bound against every competitor, including ones mixing the repetitions.

## Total row cost and its limitation

The logarithmic projected index \(g(A)\) is supermodular. Greedy order costs fill the minimal part of the feasible region \(x(A)\ge g(A)\) by convex combinations. A finite list of upper constraints \(x(J)\le B_J\) therefore has a direct construction when this region is feasible. For two disjoint blocks only three lower bounds need to be checked. The two orders putting one entire block first or last achieve the two extremes of the cost allocation.

This reveals a logical obstruction to a proposed short proof of the preliminary balanced estimates. With a single wave the full index is \(D(P)=\mu(P)\nu(P)-S(P)\). At width tending down to the mass, a budget \(w\nu(P)+C_A\delta(P)^2\) on ordinary rows of full joint rank forces \(S(P)\ge-C_A\delta(P)^2\) already. A proof of the necessary budget cannot simply invoke the rectangle estimates obtained using these same balanced tests.

Once both rectangle estimates are available, the three inequalities hold for a single wave and its continuation with \(C_A=8C_2\). This is enough for both inequalities on the constructed kernel at finite penalties. The deduction uses all prime powers and the full old subtraction, and costs and lower bounds refer to the same old image. For a large freely chosen upper-rank width a crude bound per row works without any preliminary elliptic estimate. It uses an assigned Euclidean norm on the incoming coordinate lines. The height still needs to be compared with the genuine point quotient.

## The extra angular partition

Take phase on the two circles and all displacements in the same first circle. The covariance is correct, every prime uses the same right multiplier along its triples and the two copies of opposite multipliers cancel the skew part. Nevertheless this representation has a visible invariant partition.

For \(b=(1+j)/\sqrt2\), the absolute profile perturbation on either circle has size \(|\cos\theta|/(2\sqrt2)\) relative to the scalar wave. Sort the two signs into a larger choice on the first circle and a smaller one on the second, exchanging them for the other test. Both sorted masks have the old mass and moment. The mean of their new prime products exceeds the scalar product by at least a fraction \(1/64\) for every shift, using the square of \(\cos\theta\cos(\theta+\alpha)\). The total row cost has not changed. On \([0,L]\) the resulting gap is of order \(e^{L/2}\), whereas the allowed scalar error is linear in \(L\). This excludes simultaneous fullness on these extra masks under the two additive sign budgets at near-mass widths. It does not apply to a general old charge or a chart with other prime displacements.

## Keeping fixed old rows

For a prescribed ordinary old image \(A\) project the integer lattice to \(A^\perp\). For a rank \(m\) enlargement the greatest saving in logarithmic covolume is \(B_m(A)=h(A)-\min_{F\supseteq A}h(F)\), with the dimension of \(F\) fixed. A continuation with new jet index cost \(D_0\) and additional mixed deductions \(D_1\) must spend at least \(D_0+D_1-B_m(A)\).

The first basis reduction I tried used successive perpendicular projections followed by nearest lifts. Its accumulated estimate was quadratic in the dimension after taking logarithms. That would swamp the growth scale for some coordinate presentations. A better finite proof takes shortest independent vectors and a basis of their saturated spans. Dyadic coordinate reductions bound the number of lattice points in a ball from above. Counting integer coordinates in reverse Gram–Schmidt order bounds it from below. The comparison costs only \(O(m\log m)\) in the logarithm, and saturation of the chosen spans adds \(O(m\log d)\). Both are small in ordinary rank and height units.

Distribute the desired extra prime factors among the projected vectors, multiplying a currently shortest scaled vector each time. Round the lifts along the actual old rows. This leaves the old evaluation unchanged. It gives the lower cost apart from the logarithmic error when the mixed deduction is large relative to the old spanning norm. The new block has the prescribed internal jet constraints. Only the total additional index is specified at each prime. A separate construction would be needed to match an assigned old jet in each individual angular cell.

## Exact group operations and shorter widths

The right displacements commute with left multiplication by the eight quaternionic units. The jet lattices therefore have this permutation symmetry. Averaging an integral candidate over the finite group gives an equivariant candidate. Surjectivity on the rational space of intertwiners suffices to choose one candidate attaining several generic ranks, with a logarithmic price for the finite sum. These operations include additional fixed old coefficients when the required ranks really are generic there.

For a smaller tape width a projection onto the full output is unavailable. Over the field of two elements write an equivariant map to \(k\) copies of the regular module by \(k\) linear functionals and all their translates. For an input with orbit span of dimension \(r\), its annihilation probability is \(2^{-kr}\). To count a coordinate-supported family of such inputs, first fix its relation subspace in the group algebra. The possible components in each orbit lie in a right ideal of dimension at most \(r\). Averaging translates of a pivot set bounds the dimension supported on \(a\) coordinates by \(ra/g\), with \(g\) the group order. At most \(2^{g^2}\) relation subspaces have to be considered. This yields a loss \(g(g^2+1)\) independent of tape dimension, and full independence for a strict gap exceeding that loss. Integer lifts of the matrix entries work in characteristic zero. This procedure imposes the ranks for all nested widths before choosing the final matrix.

## PA audit

The rank window (`teams/25/separation.tex`) uses a valuation divided by the width. The joint system (`teams/09/feasibility.tex`) assigns a new letter to a copy of the separating register and reserves a different grade for the unit. A letter with a sum of length one therefore has no given isomorphism from that sum to the unit.

The gate estimate persists if one allows a small discarded subquotient. Restriction of a threshold and projection of that restriction each decrease its loss under a gate, with combined drop at most the discarded rank in the ambient. Integration over the score range costs a factor of 80. This also rules out recovery of the full auxiliary flag as a scalar directed-chain calculation. The citations in the PA packet and reference constructions use the valuation readings. I found no use there of an identification with ordinary dimension on the auxiliary flag. The finite ordinary realizations above still require a justification that the selected elliptic operators, comparison maps and mixed point probes have exactly the retained tests on one common word.
