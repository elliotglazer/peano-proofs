# Working notes on radix, simultaneous masks and node pressure

The proof is `teams/16/calculus.tex`. The earlier negative test in `teams/16/realization.tex` concerns subgroup relations. The present construction is a different model of a specified part of the calculation.

## Where the binary argument breaks

With a common additive ambient group, the difference between a prefix and a multiplier can be propagated by doubling. At the end, a subgroup that contains the prefix contains every integer multiple of it. The latter assertion is very strong. The section in II 33558–33590 is an interval on each wire, with integer matrix width computed before reduction. The use of scalar actions on short lists at II 11432–11557 does not justify closing that interval under arbitrary integer multiples at fixed width.

To see the size of this distinction, use every width in the doubling argument with \(j=2^l\). In width units before dividing by \(n\), let \(E_a\) have radius \(2^{j-1+a}\) below the last width and radius \(2^{j-1}(1+2^j)\) at the last width. All the graph equations, including the mixed square and initial addition, hold exactly. Every final digit has at most two lifts. The size of \(E_j\) has log within \(\log 2\) of \(2j\log2\). Still \(2^jE_0\) escapes \(E_0\). In this example it is the final use of subgroup closure that fails even if all the difference reads themselves vanish.

This alone gives no arithmetic transfer. One must use the same bounded set in later equations, retain repeated occurrences of the same variable, and be able to compare restrictions of that very set. Counting after choosing one lift of each output is enough for dilation, the zero-fiber rule and replacement of inputs in systems of equations. Doubling a box costs one logarithmic unit per bound. A repeated occurrence in a common equation uses one variable. Duplicating the input predicates as independent tests costs the full expanded number of uses.

## A horizontal mixer that serves the critical widths

The first idea was to put an independent interval on each station row and reduce that interval directly. This gives a loss equal to the sum over rows of \((A_r\log p/n-w)_+\). Even at a critical width, the row orders can have gaps as big as the entire width. Averaging the row counts after this loss cannot fix it.

Use a single random integral matrix in the horizontal direction and keep it fixed at every depth. It must commute with every vertical action, so randomizing all the integer coordinates without respecting the lane and coefficient factors would not work. For a difference vector let \(W\) be the span of its horizontal rows inside the \(D\)-wire coefficient lattice modulo \(p^E\). For one random row the output is uniform on \(W\). With \(f\) rows per symbol this becomes uniform on the extension to the unramified factor, even after splitting the coefficient algebra. Two facts do all the work.

* Once the span is fixed, the number of horizontal vectors in the difference box is bounded by the size of its reduction through \(p^u\), raised to the row count. Here \(p^u\) exceeds the width of the difference box.
* Eliminate a least-valuation pivot in a coordinate, then pass to the kernel of that coordinate. The order realizes the elementary divisors. The same order works on every row label. Requiring a zero in the full earlier coordinates only decreases the projection-fiber cardinality after truncation. Thus the lower entropy of the truncated uniform span is the sum of the positive parts with those divisors. The row average of each positive part is at least the positive part at the average row order.

The second argument needs equal average total order in each split component. This holds for uniform masks, even at a single fixed horizontal place. It also holds for arbitrary profiles after averaging the horizontal embeddings in the mixer. The count of spans is at most \(p^{D^2 E}\). Independent repetitions beat this term. The union bound is on order and width tests. Right hand sides, branch matrices and choices of compatible masks need no separate union bound. Every fiber injects after subtraction into the same difference kernel.

The stationary mixer on every layer then gives the critical product estimate. Modulo the first \(i+1\) powers of \(X\), two extensions of identical first \(i\) coefficients differ at the next layer by a multiple of the constant term \(p^A\). Thus the one-layer bound multiplies over layers. This argument uses a product of factors on a common row. Separate images have a joint cokernel that survives at short depths.

## A small change in the annihilator bound is essential

The cokernel of separate evaluation of factors of orders \(a_i\) on indices \(m_i\) has residue length
\[
 g=\sum_{i<i'}a_i a_{i'}\min(m_i,m_{i'}).
\]
Using \(X^g\) to kill this cokernel looked harmless at first. It can force the depth of the long box to exceed the short depth by a factor of order \(n\). The elementary critical-width error contains \((\log 2+\log p)/n\), so that amplification need not tend to zero.

For a pair one can kill the difference quotient by \(X^{(a_i+a_{i'})\min(m_i,m_{i'})}\) instead. Multiply the individual congruences for a fixed target across all the other targets. This gives a polynomial supported on this one target with the stipulated power of \(X\) there. Take the largest of the resulting exponents. The complementary duration is now bounded independently of \(n\) for fixed thicknesses, frequencies and lists. Use the length bound for ordinary colength estimates and the sharper annihilator bound only for projections.

## Saturated mask equations and their joint indices

In the untruncated separate lattice \(\Lambda\), write \(I\) for the actual joint polynomial image. A mask \(B\) is a product of rational coefficient spaces stable under \(U\), taken with the integral lattice in the coefficient basis and extended by the powers \(1,\ldots,X^{m-1}\). A nonunit change of generators can have an entirely different image after reduction. The mask retains the saturated lattice.

The separate condition on a bar is read in \(\Lambda/B\). The marked quotient is \(I/(I\cap B)\). The discrepancy comes from the finite group
\[
 C(B)=\Lambda/(I+B).
\]
In fact the kernel of the map on bars of depth \(h\) is \(C(B)[X^h]\). At long depth its normalized ordinary size can be made small, although its local area may be substantial. Projecting far enough to the left kills this kernel exactly. The long marked solutions give a lower bound on the actual prefix because a fixed prefix has at most a controlled number of continuations in the marked system.

The first version charged the full cokernel of the ambient node for every mask. That ruins the degree bound for masks containing most of the target. The correct number is \(c(B)\), the sum of the local areas of \(C(B)\), with positive sign in the pullback degree. If \(U_0\) and \(J_0\) are the saturated meet and join, the marked defect is
\[
 \Delta=\delta+c(U_0)+c(J_0)-c(B)-c(C).
\]
Here \(\delta\) is the low lattice defect of the ordinary sum. This sign follows by comparing the two addition maps under passage from \(\Lambda\) to \(I\). The sum of the ordinary log indices is paid by projection of Euclidean volume onto orthogonal complements. On each shifted pair one must also charge the valuation of the least common multiple divided by the respective shift. That is exactly the extra term supplied by the logarithmic width loss.

The graph test is simpler. Any joint comparison annihilating the polynomial rows factors through the joint node cokernel. After passage modulo the image of a mask the comparison is a quotient of \(C(B)\). This gives the correct inequality for the whole graph at once. Different coordinates of a star cannot be treated as independent just because each comparison separately is onto. In the first-prime crossings, disjoint low incidence supplies genuine surjectivity.

## The digit representative and the failed intrinsic reduction

Let \(G\) be the same lane subspace \(V\) on the global band. Below the global critical width the image of a bounded integral annihilator \(Q_V\) of \(V\) has small entropy. For each fixed annihilator value, subtraction gives a bounded section in \(V\) satisfying the remote equations. Above the remote threshold, the quotient fiber of those equations has known size. These two bounds overlap in the entire interior range except for one digit of slack.

Restrict further to the actual \(V\)-valued sections with the marked remote equations. They are solutions of every relevant shifted condition. After one digit of such a section is fixed, subtract a lift and divide by the radix. The remaining remote quotient value is annihilated by the radix. Its size in area units is bounded by the digit width times the horizontal mass of the remote quotient. This is the local projection cost. It survives at short depth and need not be charged again for every use of the same rectangle.

The simplest counterexample to intrinsic projection already uses a single vanishing condition. At sufficiently large width the actual first-digit image is exactly the kernel of reduction to the station lens. At depth \(H\), ordinary colength is \(\beta\nu/d_H\). On a fixed shorter bar the area colength remains \(\beta\nu\). Declaring the ordinary image equal to the whole digit and using literal projection to reduce that equality would lose the entire rebate.

The calculation therefore distinguishes the ordinary digit image, the full lane representative of its grade, and the actual prefix read. The assigned suffix degrees certify the separation tests on those presentations only. The direct cut inequality on the marked grades is stronger because the common rectangle read modulo its masks factors directly through \(M_R/(U_R+P^eM_R)\). It needs neither the endpoint estimate nor a comparison between the two ordinary grade representatives.

## Bypassing the suffix calculation on the common nodes

For a high lane cut the image on a crossing is literally the image of the corresponding low lane cut. Use the determinant of the high factor acting on the low mask and quotient. The value of the directed leakage is sandwiched between the geometric contribution of the low coefficient quotient and that same contribution minus the actual low sum index. This avoids the remote–remote prime sum and the comparison of the widths of the modified ambient and unmodified masks.

The next question is whether the high cut must be split in the powers of \(U\). Filter a node by \(x=p-X^{m_{\rm high}}\), while the low parameter is \(y=p-X^{p m_{\rm high}}\). Multiplication by \(x\) is regular on the low station and its saturated quotient. Consequently every grade of the low mask is the same image in the quotient by \(x\). This simple regularity is what makes it possible to grade a varying high cut without making independent choices of the low targets.

In the \(t\)-th grade the high lattice contains the image of its integral leading coefficients. The index of those coefficients in their saturation is chargeable once at each prime because a high atom has at most one low first-power hit there. The determinant calculation uses the \(m_{\rm high}\) copies on the high side of the node. A volume calculation using the same layer order produces precisely this log index in the global height. The resulting graded inequality has two visible errors beyond the width term. One is the deficit of the low coefficient sum with the selected lane. The other is the discrepancy of the actual Frobenius matching of the two colors from the independent color mixture.

This also explains the scope of the elementary prime averaging. For one high index and one low index the exact weight involves primes in a single mesh interval. Averaging the high index over successive translations turns their union into one elementary Mertens interval. Since every fixed low index gets the estimate, the average works for an entire list of tests. A flag selected differently on each translate may correlate with the prime counts, so the estimate cannot be applied after making those independent choices.

## The common triangular chain

There is a stronger result if every low mask is an upper triangular change of coordinate suffixes in one fixed lane order, with the same exponents on all colors. Project each high integral leading lattice to its pivot lanes. The determinant of this projection includes both the preceding saturation loss and the additional pivot factor. The high metric in the ordered coordinates pays the whole log determinant beyond its Gram–Schmidt lower bound.

On one high grade the common quotient satisfies \(X^{m_{\rm high}}=p\). There \(y=p-p^p\) is \(p\) times a unit. Undoing the low triangular change preserves the coordinate prefix chain. At a high pivot of valuation \(d_i\) the \(i\)-th quotient then gives at least \(m_{\rm high}(q_i-d_i)_+\) residue factors. The determinant just computed pays all those \(d_i\). No estimate on the smallness of the actual coefficients of the high competitor is needed. Neither the low incidence defect nor the Frobenius discrepancy survives.

For binomial interpolation the common basis need not be the original one. A minimizing Newton order yields an integral lower triangular matrix with unit diagonal blocks. Row operations \(T_\nu\) on auxiliary lanes would seem to break triangularity inside the blocks. Precompose column \(j\) by \(T_j^{-1}\). Since its suffix is imposed on the entire auxiliary space, the cut is unchanged. The new diagonal blocks are scalar. Reversing the node order supplies the required common chain. Consecutive nodes have a simultaneous minimizing order at every prime because the first \(j\) differences multiply to an integer multiple of \(j!\).

The digit representative in this argument consists of the selected pivot coordinates moved by the fixed digit matrix. The metric contribution is the signed Gram–Schmidt tangent. Equality with a subspace height on an arbitrary pivot subset would be an extra assertion. In comparing a pair of slots it is essential that the moved coordinate cuts be the same on the matched rectangles. This can fail even when the two matrices separately are unimodular. At present it is a concrete matrix test on the actual probes.

## Remaining implications

The cases with the strongest quantifiers are the all-mask graph calculation and the triangular node calculation for arbitrary high competitors. The first allows masks on every color with arbitrary stable subspaces, at the stated supplying widths. The second works below that threshold but uses a shared coordinate filtration on the low masks. The overlap is useful for tests on the translated flag systems. Neither result proves that the required calibrated elliptic flags occur as the simultaneous minimizers of all source objectives. The norm, degree, marker and compatibility conditions for that identification still have to be checked. Their verification cannot be replaced by assigning fresh independent flags at each use.
