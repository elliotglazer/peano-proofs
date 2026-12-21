# Research notes on the two ordinary references

## Starting point

The previous measured search had a useful comparison at the original integer parameter. Its unmarked input still required a sufficiently accurate trial on old and new letters, continuation of each proposed piece through that same test, and the appropriate second trial over a selected first trial. The difficulty is geometric even with accurate decisions. An angular observation at the physical index is a list of subspaces. Replacing a reference involves restriction to subquotients, and those operations can change the joint readings.

The new argument works on bounded programs and on records reachable by the specified interval replacements. It takes the numerical data of the original blank and of the permitted external operations on those programs. The main economy is that one can use a fixed blank as the fresh factor throughout. The later factors need not be freshly supplied in the hypotheses of every extension. The original old letter still has to exist with the signed degree, rank, tensor and label tests.

## Constructing larger observations

For a list E with excess o, the cost

    c_E(X) = r(X) - sum r(X intersect E_i) + o

is nonnegative and submodular. It differs from the loss of rank in spanning the intersections by at most o. This fixes a defect in an approach using the spanning loss directly. A sum of intersections can have relations, and the loss without its correction has no immediate submodularity proof. On refining by one more list, the new missing rank is at most the old missing rank plus the sum of these corrected costs on the prefix cells. The added relations are bounded by the sum of the overlaps within each prefix cell. These two estimates are independent. They work on an arbitrary finite intersection grid in the subspace lattice.

This means that on a word of letters, the needed input can be given independently on each overlapping pair of edges. The two readings of one edge must be the same subspace or have a small measured distance. There is no requirement for any of the auxiliary partitions on triples to agree outside their shared readings. On disjoint supports tensor algebra gives the necessary comparison. Hence tests on up to three positions build the longer words. Coincident supports in opposite directions require an inverse test or its replacement below. The construction gives actual subspaces by intersection. Replacing them by cells of the same masses would be unsafe. For instance in a plane the two coordinate lines and the two diagonal lines each decompose the whole, while all four common intersections vanish.

## One ordered product of measurements

I first used both orders P Q R and R Q P to control off-diagonal blocks of Q in the P decomposition. If two well-separated outcomes a,a' of P have disjoint permitted third outcomes at the same b, insert R_C plus its complement between the two copies in

    P_a Q_b P_a' = P_a Q_b Q_b P_a'.

Each resulting term is forbidden at one end. A first error estimate paid for all exceptional P rows once for each b, which would multiply a strip estimate by the number of fine outcomes. The repair is to compress to nonexceptional P rows and columns first, sum the compressed blocks in b and restore the exceptional rows only for the grouped Q. This pays only the rank of the strip.

There is a stronger one-sided argument. Let D and V be coarse groups in P and Q. Let C_b be the union of the sets of allowed R outcomes for the nonexceptional a in D at b. Compare

    P_D Q_V    and    sum over b in V of Q_b R_{C_b}.

The second map has image in Q_V. Left projection of the difference onto a nonexceptional P_a gives a sum of forbidden P Q R products, irrespective of the side of the boundary. The exceptional rows cost their rank once. This estimates the block from Q_V to its complement. Use V's complement separately to obtain the commutator. No reverse product bound has entered. Algebraic duality now gives the corresponding estimate for the last two edges of the very same ordered product. This step works without self-adjointness.

For copies of the same letter, P, Q, R on edges 12, 23, 13 predict P via the product R times inverse Q. Swapping copies 1 and 2 predicts the reverse measurement via Q times inverse R. Group Q and R at an intermediate mesh. A coarse P event is close in map rank to a sum of Q_I R_J over the predicted cells. Its reverse is close to the sum of R_J Q_I over precisely the same cells. Duality in the previous paragraph pays for changing that order. This is why one physical ordered triangle and permutations suffice, even for the inverse estimate. A separate proof has been included with both product orders to expose how the strip charge arises.

There are two mesh decisions. Fix a coarse resolution. Make the intermediate mesh small for the coarse boundary strips. Bound the intermediate counts at this mesh. Only then choose the fine product tolerance to pay for the intermediate strip multiplied by both intermediate counts. Lastly budget the sum of forbidden ranks, allowing a factor cubic in the number of fine outcomes when individual product errors are given. For rational near-isometries the inverse used here is just transposition. Closeness of A B to C and the Gram controls give closeness of A to C B transpose and B to A transpose C. Thus the two predicted labels in the swapped triangles are literally transposes. The three equations and their transposes check all the directed paths.

This implication does not construct the initial product test. Small ranks of intersections of bad outcome spaces cannot be substituted for ranks of their products. In particular a generic oblique pair of lines can have zero intersection while the product of the two indicated projections still has rank one. If the actual input is an approximate decomposition, retain direct cores for the linear argument only and charge the residual dimensions. Degree estimates are always on the original grouped subspaces.

## Why one fresh factor works

Write a descendant as N/D inside Q times the original A. Record this representation by taking full preimages along the path of interval substitutions. For two descendants use a direct reading in N_R N_S modulo D_R N_S plus N_R D_S, purely for rank comparison.

If Y on P R is well split against A, lift it to its full preimage in P N_R. The loss in lifting is bounded by the old defect of P D_R against A. After adjoining the ambient of S, intersect the lifted cylinder with the top of S. Submodularity of the corrected cost gives a defect bounded by the two single-sided defects and the overlap, with the unused rank factors. On passing to the image the defect cannot increase. Thus Y against every permitted S is controlled by Y against A and by the original endpoint measurements of the two descendants.

I rejected an argument claiming literal equality of direct and successive restrictions of pair cells. Take a two dimensional first factor with basis e1,e2 and second with basis f1,f2, and first quotient by e1. Then restrict the second factor to the line f1. On the line generated by e2 f1 + e1 f2 the successive image has rank one. Direct intersection with the first factor times f1 has rank zero. What remains true is containment in the successive result. On a whole list the sum of the differences of the ranks is at most the missing rank of the direct cells plus the overlap of the successive cells. This is enough to propagate a distance bound on the actual stored lists, while retaining the actual induced cells for the metric comparisons.

The resulting bound per generation can be taken to be 256 M^4 times the incoming uniform error, with M bounding individual and accumulated spectator ranks including the normalization. The two edge directions can also be reduced to one when the meshes are carried into one another by inversion. Tensor the original inverse comparison with the untouched factors and induce on the same direct product interval. The two stored distances give the extra charges. The enlarged factor 1024 M^6 suffices. On the same local lattice reduction the error in length is at most duration times the rank distance, by inclusion of the reduction of the intersection in the intersection of the reductions.

## Degree estimates independent of neutrality at zero

A problem with repeated narrow bands is that the next secant calculation seems to need a much smaller zero call on the fresh letter. Taking the fresh letter to be A resolves this part. A second issue is that the old extension contains a descendant of nonzero width. Its sum of absolute cell degrees need not be as small as the secant error. The ordinary splitting calculation uses a signed deficit and whole tails at positive strikes. With a bounded shift the signed deficit changes by at most the shift times the rank errors. The numerator and denominator of a product interval have the estimates of the induced-list formula, with no error equal to the band width itself.

There is also a way to obtain the signed deficits on longer words without a small whole positive call at zero. For a cell E put Z equal to the span of the other cells. The degree of Z from below is the sum of the other degrees less the overlap charge and a multiple of the positive tail. Bound d(Y)+d(Z) by d(Y+Z)+d(Y intersect Z) with Y either above or below E. This bounds the quotient positive tail and cell negative tail by the signed deficit, whole tails and the two rank errors times the strike. Intersecting a second list inside E now has the desired lower degree bound. Summing over E proves the recurrence. Absolute degrees are required only at the short-list stage, where the actual centered width was chosen in advance.

The order of the numerical choices matters. Choose widths, rank cutoffs and the finite number of replacements first. Compute bounds on the normalization products before taking any secant panel counts. Then prescribe the errors backwards. The secant selection needs a finer grid inside a fixed open strike window. It does not require the interval between successive windows to collapse. This reasoning requires the given bounds for the unmodified tails and the tensor errors on the requisite product grades. A bound on the first moment is insufficient for a prescribed small tail at a given strike.

## Selection on the original subspace lattice

For a fixed strike, use rank as energy and meet as the operation in the positive traversal of the direct same-cut theorem. Rank at the meet is the mean rank minus half the symmetric rank distance. A rejecting test that the right child passes thus gives a linear energy drop. Nonnegative submodular costs on the meet add. This gives the levels

    s_i = (2^(i+1)-1) delta
    delta = epsilon / 2^(h+4)
    h = 1 + floor(4 R (1+L) / epsilon).

Only a leaf of the ordered binary tree must solve the enlarged list of at most h tests. The leaf precision is correspondingly stringent. The old degree gap may be compulsory, in which case it needs no continuity bound. Among two near optimizers of the compulsory cost, the difference of a further gap with the same degree part is controlled by the rank and local Lipschitz bound plus the compulsory slack. This keeps the original saturation correction. In particular I do not use a join formula for reduction of a saturated subspace.

A different argument uses only one passing witness per test, at each allowable strike midpoint. Select a midpoint from the old call table alone where the second difference is small. At that midpoint every two near optimizers have small symmetric distance by comparing their meet and join at opposite endpoints. Thus any one old optimizer works for each individual extension, even when the separate extension witnesses were never chosen together. Without the window or the bounded joint list condition this inference fails already for the two linear losses r(X) and 1-r(X) at a flat optimum on a line.

## A fixed score through the finite history

Use the score sum from k=1 through a common truncation ell of 2^(-k) times the normalized trace powers. On a piece its score S_i, its cross score C_i with the current record and the unrestricted score S give the discrepancy S_i - 2 C_i + S. Each power contributes a squared norm up to the declared Gram errors. A matrix monomial can test the same vectors via an operator of norm at most (2d)^k, so a failed monomial test also forces a squared difference at that power.

Only one triple of empirical means is required for the failed cross calculation. The other pieces can have separate joint comparisons with the unrestricted type. Their cross scores telescope on each subdivision. With Delta = epsilon/(8 R^2 L), an offending piece on one side has relative mass at least Delta and vector distance above Delta. The weighted gain at the common truncation is at least 2^(-ell) Delta^3 up to the error terms. The slack in g = 2^(-ell) Delta^3 / 1000 even permits discarding otherwise eligible bands of total weighted mass 100g.

A bound on the tail of the infinite score at ell cannot be charged against this g. The tail divided by g is at least 1000. The solution is to evaluate the very same truncated score on the promoted band with the original induced pair, using its own fixed fine mesh. Degree and slope normalization keep that pair score. A switch back to a moving objective would invalidate this particular quantitative descent.

For a pair, weight the second energy by half the first required gain. A first improvement permits resetting the entire second record, even if its score drops from one to zero. A second improvement must keep the actual first record. The energy then drops by at least g1 g2 / 2 per step. Only individual certified failures and one response per failure are required along admissible histories. No graph of every possible continuation is used. The extra marked response requirements must still be verified on the retained bands or controlled by the permitted-weight estimate.

## Quantifier checks

The positive traversal uses induction on existence of an initial segment of a finite record. Existence of a successful extension for all possible histories is not used as the induction formula. In a traced cut the physical computations may be much larger than the name of the history. A bounded test table in the ambient model can select the first passing response and recompute each earlier prefix deterministically. If only special responses have the later bounds, those bounds must be in the selection test. Existence of some response does not justify a different prescribed selection rule.

For increasing cuts, each legal prefix with entries below the lower markers admits a response below the upper marker of the response cut. This is one bounded decision on an increasing tuple, so it remains true after changing that last bound to the lower marker. A bounded computation can now look for a first stopping record using only lower markers. The final absence of an objection is transferred to the upper marker by moving just the last bound. This works because the choices on the prefix use no later bound. Only the number of moves in the earlier parameter cut is used. For a common cut there is instead the direct traversal, also at an arbitrarily small fixed accuracy of that cut.

A separate argument is possible when all final conclusions are finite inspected tests. One upper table of the decisions of the existence of a successful output makes it enough to establish feasibility separately at every small level. The predecessor of a first failed decision above the cut is still above the cut. The successful upper bit gives an actual witness, even though the geometry for constructing the small witnesses need not transfer above the cut. This argument requires the table of the output checks on the same earlier system. Separate tables of lower checks or a table of coding formats do not suffice.

For two different ranges, the column of first failures must be separated at the larger cut, unless one has a common diagonal range or another uniform first bound. A concrete obstruction uses a decreasing sequence of large witness bounds g(i) in an elementary extension of arithmetic and the cut below all g(n) for standard n. The decision x < g(y) holds for each pair in the rectangle on that cut and the standard cut. At a nonstandard y its right side is inside the larger cut, making simultaneous extension impossible. This counterexample prompted the alternative using separate successes with first bounds supplied at later indiscernible markers. The permitted invariance moves each such tuple to the initial tuple and hence gives one uniform lower bound before the remaining one-variable passage.

## Boundary of the result

The calculations above apply to the actual noncommuting subspaces when the stated input comparisons hold. They leave open the supply of the initial ordinary pair measurements and their forbidden products, the old arithmetic data and moduli for the external programs, and the required marked tests on the improving bands. They also leave open a completely unrestricted extension to tests with no positive failure presentation or bounded numerical reading. These are specific additional inputs to the use on the original curve. No conclusion about their existence has been inferred from a finite array of masses alone.
