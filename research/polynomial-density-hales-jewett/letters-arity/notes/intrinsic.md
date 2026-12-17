# LA-I. An intrinsic finite family of pure directions

December 17, 2026. Alternative to the finite slicing argument for the full-row scalar case of the two-color reservoir. This note treats the choice of directions at one reading and the effect of deletion and editing. It does not claim the chart-level conditional pairing or a pure extension theorem. The main development of that part is in letters-ray and letters-orbit.

## LA-I1. Nested bounds

Write \(f(a)\) for the scalar after translating the reservoir letters by a finitely supported vector \(a\in H^{(O)}\). Require finite moments through order eight, measure-preserving finite translations, permutation symmetry and common exterior deletion of the scalar tables, as in pr:ambient. For edge equivariance assume that changing finitely many coded bits acts by the corresponding unitary Fourier chirp on those positions. Here the rows are all of \(H\), without a supplementary column factor. A pure direction on \(H^n\) is the line of a nonzero function supported on a coset and proportional there to a quadratic phase. Fourier and chirp changes preserve these directions, as recorded in ray:setup. Slices at fixed letters are either zero or of the same type.

Use probability norm, write \(P_n\) for averaging over the first \(n\) letter shifts, \(f_n\) for the table on that finite group, and
\[
 R_n=P_n|f|^2,\quad M_n=P_n|f|^4,\quad
 L_n=\max_{r\text{ pure}}\|\Pi_r f_n\|_2^2.
\]
By finite orthogonal projection the score \(L_n\) is invariant under the first \(n\) shifts and \(0\le L_n\le R_n\). For \(m\ge n\),
\[
 L_m\le P_m L_n .
\]
Indeed for any maximizing direction in the larger table, its projected vector \(V\) has gain \(2\Re\langle f_m,V\rangle-\|V\|^2=L_m\). On each slice this gain is bounded by the projection score in its restricted direction, interpreted as zero at a zero restriction, and hence by the slice optimum. Average over the other entries. It follows that
\[
 \mathbb E L_n L_m=\mathbb E(P_m L_n)L_m\ge \mathbb E L_m^2,\qquad
 \mathbb E|L_n-L_m|^2\le\mathbb E L_n^2-\mathbb E L_m^2 .
\]
Thus \(L_n\to L\) in squared mean, since the nonnegative right-hand sequence of second moments is decreasing. Also \(R_n,M_n\) converge by the nested group projection identity. The limits are unchanged after freezing any fixed initial list. Indeed compare the averaging group of the next \(n\) positions with the first \(n+j\) positions, where \(j\) were frozen. The smaller table has the law at length \(n\) by deletion with a common exterior. These estimates apply as well on any fixed available prescription, after multiplication by its finite reciprocal probability.

The per-slice deficit estimate we will use is as follows. Choose uniformly among all maximizing directions at length \(m\), before singling out a letter pattern on the complementary positions. This means fixing the table of absolute letters, taking the direction with independent tie randomness, and only then evaluating a uniform translate of the base point. Equivalently one chooses uniformly in the translated table, as the translation carries the entire maximizing set bijectively. The expected deficit at length \(n\) between \(L_n\) and the score there of this restricted direction is at most \(\mathbb E L_n-\mathbb E L_m\), by the same gain argument. The right side is independent of the manner of breaking a tie in the absolute table.

## LA-I2. All competitive trajectories

Choose one increasing list \(n_k\) with \(n_k>2k\), large enough that
\[
 \mathbb E(|L_n-L|+|M_n-M|+|R_n-R|)\le 2^{-4k}
       \qquad(n\ge n_k-k)
\]
where \(M,R\) denote the other limits. Use the common single-reading laws to make this choice before fixing any finite mark set. A candidate, when \(L>0\), is a consistent list of pure directions or zero on all initial lists. Consistency means that restricting a representative to the earlier group with zero on additional positions gives that direction, including an empty restriction for zero. Require for every fixed integer \(j\), eventually in \(k\),
\[
 \|\Pi_{r|_{n_k+j}} f_{n_k+j}\|_2^2\ge L-2^{-k}.
\]
The score of zero is zero. Keep no candidates when \(L=0\).

Almost surely there is a candidate on \(L>0\). Impose even the simultaneous requirements \(|j|\le k\) for all \(k\ge s\). For every finite truncation to \(k\le K\), restrict an optimizer from a list longer than all the tested lengths. The expected positive deficit against \(L\) at each tested length is at most \(2\cdot 2^{-4k}\), by LA-I1. The probability that the constraints admit no solution to this depth is at most \(\sum_{k\ge s} 2(2k+1)2^{-3k}\). The bound is independent of \(K\). Passing to all depths and then increasing \(s\) gives the claim by finite branching. Representatives normalize at a first nonzero position and use phases of order dividing twice the exponent, so each level has a numerical finite alphabet.

There are finitely many candidates almost surely. Along \(n_k\), the three finite quantities converge pointwise by the summable bounds. When \(L>0\), choose positive rational amplitude and finite norm cutoffs valid eventually on that realization. At all sufficiently large tested lengths any candidate meeting the score bound then qualifies for the bound of lo:pack, whose constant is independent of the length. A list of distinct candidate trajectories is distinguished by one finite level and remains distinct thereafter, since restriction is deterministic. Choose \(k\) large enough to apply the bound to the entire list with \(j=0\). This also gives a deterministic bound after cutting off the limiting norm and bounding \(L\) below.

This selection is arithmetic. For \(j=0\) and each possible eventual starting time use the finitely branching tree of constraints. Whether a prefix has extensions to every depth is an arithmetic predicate. Every branch in each such tree is isolated by some finite prefix by the finite family bound. Thus every branch occurs among the first extendible continuations of the prefixes. Apply the remaining tests for \(j\in\mathbb Z\) to those enumerated paths and remove duplicates. All choices are on one common table, even for varying input groups.

## LA-I3. Equivariance, deletion and size

Finite permutations and finite shifts act on all sufficiently long prefixes. So does a chirp edit, preserving scores there and commuting with freezing positions outside its support. The edits have inverse edits. Therefore the unordered family is carried exactly to the family for the edited data. After deleting an initial list of length \(d\), the prefix of length \(n_k+j\) in the tail is taken from the old prefix of length \(n_k+j+d\) by fixing those \(d\) coordinates. It is useful here to check carefully that the restricted direction is still near optimal for the smaller table.

For a fixed \(n\), at most the bound from lo:pack on the chosen norm and score window of LA-I2 can be within squared deficit \(a\) of \(L_{n+d}\), for all sufficiently small \(a>0\). The list is formed on the larger table, before evaluating the frozen entries. For each of these directions of deficit \(a\) the expected smaller deficit is at most \(a+\mathbb E L_n-\mathbb E L_{n+d}\) if one chooses the best direction on the complement of the window, by the slice gain inequality. This alone gives an error of order \(a\) and does not imply the very same numerical cutoff after restriction. We can use the fixed positive probability of the zero slice instead, as follows.

Refine the candidate definition in LA-I2 by allowing the right-hand deficit to be \(C_j 2^{-k}\) for some positive integer \(C_j\) depending only on the path and \(j\). The existence argument still gives \(C_j=1\) simultaneously, and the finiteness and enumeration arguments hold verbatim by allowing a countable list of \(C_0\)'s. For a fixed \(j,d\), and \(n=n_k+j\), the nonnegative random difference between the average slice optimum and the full optimum on \(n+d\) positions has mean at most \(2\cdot 2^{-4k}\) for large \(k\), so it is at most \(2^{-k}\) eventually almost surely. For every full direction, the deficit in the specified slice is at most
\[
 |H|^d\left(P_{n+d}L_n-L_{n+d}
                 +L_{n+d}-\|\Pi_{r|_{n+d}} f_{n+d}\|_2^2\right)
\]
where \(L_n\) is on the tail. This follows by summing all nonnegative deficits and applying the same gain inequality. Since the limiting scores coincide and both optima are within \(2^{-k}\) of them eventually, a candidate with the refined cutoff restricts to a candidate, and eventually the restrictions are nonzero. We use this refined definition throughout the deletion assertion.

Deletion is injective almost surely. A finite prefix witnesses nonvanishing of all members and distinguishes them. Every finite deletion disjoint from it preserves distinctness. For a specified deletion size, the expected fraction of disjoint blocks of that size on which injectivity fails therefore tends to zero, by bounding the length of the witness first. By exchangeability this fraction in expectation is the failure probability for any one specified block. The counts have the same law before and after freezing and are finite, hence the injection is onto, by applying any bounded strictly increasing function of the count. The deterministic restriction maps commute in any composable chain. Available finite prescriptions preserve these assertions by bounded pullback.

Finally, when the support direction on the initial list has index \(D_n\), Cauchy gives
\[
 \|\Pi_{r|_n} f_n\|_2^2 \le
       P_n(|f|^2{\bf1}_{\mathrm{supp}(r|_n)})
           \le\sqrt{M_n/D_n}.
\]
Once the restrictions are nonempty these indices are nondecreasing. Thus \(D_n\) stabilizes at an integer \(D\le M/L^2\) and the limiting direction on the direct sum has this index. The inequality suffices for deterministic moment losses on activity windows, without identifying the projected value with the original scalar. The support direction and polar give precisely the type of input used in LA-D. No claim of extension to nonavailable edges is made here.
