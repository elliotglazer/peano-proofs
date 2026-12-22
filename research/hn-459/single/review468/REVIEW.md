# Mathematical review of the 468-pair bound

I approve the proof in [Five-colouring planar sets with at most 467 unit pairs](../../lower/eighty-six/five/ordered/ordered.tex), SHA-256 `2acbeaf920d65194b88d92c0ed991b758fbc66e98668346b94b7c32608be136e` with LF endings. A finite planar point set requiring at least six colours at unit distance determines **at least 468 unordered unit pairs**. The companion order bound of 86 is unchanged. The pair estimate counts every unit pair on the vertex set, including any omitted from a drawn subgraph.

I read the 21 December 2026 mathematical source and calculation programs and checked the argument with an additional implementation. This is an independent calculation within the research team. It uses prior reviews of the four-edge classification and geometric tables. There is no external referee report, formalization or PDF inspection in this review.

## Verification inventory

[INPUTS.sha256](INPUTS.sha256) records UTF-8 text after replacing CRLF by LF, relative to the [ordered work directory](../../lower/eighty-six/five/ordered). [RELATED.sha256](RELATED.sha256) records raw bytes relative to [this parent directory](..). [SHA256SUMS](SHA256SUMS) covers raw bytes of the local review except the manifest itself.

| Source | Review |
|---|---|
| [Companion article](../../lower/eighty-six/five/clean/combination/lower.tex) and [review](../review466full/REVIEW.md) | Used exactly the earlier four-edge classification for generic placements of a set requiring at least six colours. The earlier reviews [of the profiles](../review86/REVIEW.md) and [of the endpoint charges](../review466/REVIEW.md) checked the retained angular data and maxima. |
| [Single-hit calculation](../../lower/eighty-six/five/singlehit/one.py) | Checked both signs, the full ordered ray set including multiple occupied positions within a bin, the two sentinels and the nonnegative indicator difference. Reimplemented the angular grid by exact Taylor evaluation, directed integer rounding and an independent reverse recurrence. |
| [Angular calculation](../../lower/eighty-six/five/ordered/angles.py) and [bounds](../../lower/eighty-six/five/ordered/bounds.txt) | Checked preservation of the expected upper bound by common rounding, all directed lower bounds and subset inequalities. Recomputed the bounds using maxima for sums of two angular terms and a cyclic ordering for the homogeneous quintets. |
| [Vertex calculation](../../lower/eighty-six/five/ordered/vertex.py) and [controls](../../lower/eighty-six/five/ordered/controls.py) | Recomputed the 169 packing bounds, 41011 star cases, the formula above degree 42 and the maxima for all 176 possible orders. Used direct counts over five-element subsets and a recurrence with actual degrees and trailing degree-five positions. |
| [Additional calculation](verify.js) and [results](verify.txt) | Standalone JavaScript with no numerical package. The basic integer, affine majorant and degree operations adapt the independent implementation in [review466](../review466/verify.js). The input files are data tables and the recorded vertex results. No code from the authors' calculation is executed. |

## Geometric arguments

The factor $\mathbf 1_{\{X=4\}}$ is essential. For that event an active vertex has two bad edges only if it lies in the monochromatic triangle. A same-cell bad edge cannot be part of such a triangle. Inside the specified strip all bad rays from the selected completion stay in its cell. Consequently one, and only one, of its unit rays lands in this cell whenever the completion contributes. Applying this claim without the four-edge restriction would be unjustified.

Writing the angle as $\pi+\epsilon z$ gives horizontal and scaled vertical changes $-\cos(z+\epsilon\theta)$ and $-\epsilon\rho\sin(z+\epsilon\theta)$. In the strip $U>1/3$, $U<1/2$ and $|V|<1/2$. The height bound follows from the cutoff up to the half-angle tangent $1/25$, and from $c/2+2h-L/2$ after that point. The two facet tests exclude the range with nonpositive sine argument and the range from $60^\circ$ onward. In the remaining range $\cos\psi>U$, the left-hand cutoff comes from the horizontal facet and the upper vertical constraint is redundant. The lower vertical constraint increases up to the clamped value at $60^\circ$. The two ends of the interval on each side of the ray are thus in the stated order whenever a hit occurs. The final possible angle is below $75^\circ$.

For one successful ray of one sign, the preceding occupied bin has all its rays below the lower cutoff and the following bin has all above the upper cutoff. The left edge of the previous bin and right edge of the next give necessary inequalities. Rays in the same bin only loosen this test. Ignoring the other sign gives an upper bound for each sign before adding. Neither left sentinel nor right sentinel imposes an extra test. The contribution from a rectangle is the clipped difference of the vertical thresholds times the first-possible indicator minus the first-certain indicator at the previous left endpoint. The latter formula never subtracts a rectangle that could still count. Reversing the base and the perpendicular reflection for a negative inclination give a new list of rays to which the same upper bound applies.

The endpoint subtraction is confined to the original outside volume. A competing ray in a different chain precludes payment, as a second incident bad ray would belong to the same bad triangle and hence to the original chain. The events for rays within the chosen competing chain are disjoint by the two-cell lemma. Select the maximizing chain after integrating, separately for each base at each end. Averaging those two endpoint deductions is valid even if their events overlap. The inside volume may independently use the smaller of the sum over candidate rays and the single-hit bound. The subtractions occur only in the outside part. Their validity before summation preserves the direction of the final normalization by the upper constant $p_*$.

Each initial marked run has width less than one sixth of the circle. Two rays in a common chain cannot be closer, and two in distinct chains that close would force the prohibited discount. For another marked run strictly between $120^\circ$ and $180^\circ$, translate the weak directions by its midpoint. An original and a translated point at distance strictly less than the specified radius would have original directed difference in that run, up to sign. This cannot come from one chain. The translated copy is therefore disjoint and the circular spacing bound applies to twice the original number of points. Summing the number of rays above each threshold undercounts their total discount, including the case of equality at a threshold.

## Numerical checks

The reverse single-hit calculation uses pairs of integers in base $2^{14}$ for all large sums. Each elementary product is below $S^2/35<2^{53}$. For a given angular cutoff the upper digits summed over 32768 rectangles are below $2^{44}$ and the uncarried lower digits below $2^{29}$. Carrying before each comparison gives exact values. The signed maxima are $14571058536414060$ and $11738396099721859$, giving $26309454636135919/112382445158400000<0.235$ after normalization.

At a whole-degree knot the directed bound takes the minimum of the sum over the 120 microintervals abutting it. The common randomized rounding changes each angle difference by less than one degree, and interpolated affine majorants preserve their expectations under that rounding. Since a maximum over fewer competitors can only decrease, multiplying it by a negative coefficient gives the correct upper estimate for each subset. The identity $(s-1)\binom{r-1}{s-1}=(r-1)\binom{r-2}{s-2}$ gives the subset inequality.

The independent check evaluates all six triple cases directly. For each quartet with three fixed angles it bounds two of the three remaining terms by their joint maximum and the third by its largest entry. It takes the least of the three such bounds, using existing competitors for the initial deduction. The surviving 244435774 angular assignments require the complete maximum at each ray. Every one of the 126 quartet inequalities holds.

For five two-chains, place the first chain immediately after a largest circular gap and sort the remaining four angles. The final angle is at most $288^\circ$ and the last gap is at least each of the first four gaps. This includes repetitions and all ties. With the first four angles fixed, bound the remaining four terms by the least sum over pairings of their joint maxima. A total of 52423 angular assignments reach the full calculation of the deductions. For a singleton and four two-chains, fix the singleton, sort the other angles, and use the verified mean-discount majorants. The same pairing bound certifies all three remaining inequalities. The independent check uses no floating point trigonometry.

The optimized prices agree for all degrees 5 through 93. The positive-excess recurrence of the article and the actual-degree recurrence here both allow relaxations of graphicality, which is harmless for an upper bound. The latter records a maximizing sequence of relaxed degrees at order 87. Its value $228807$ gives
\[
  467\frac{10270161}{10^9}+
     \frac{228807}{2000}\frac{1779531}{10^9}
   =\frac{9999499523517}{2000000000000}<5 .
\]
No adjustment to the mathematical statement or the calculation is required.

## Reproduction

Run `node verify.js` in this directory with the listed sibling paths present. An optional first argument specifies the location of the ordered work directory if the files are laid out elsewhere. The script reads the two geometric data files, the previous maxima, the new angular bounds and the reported vertex table. Compare its output to [verify.txt](verify.txt). The in-memory replay used exactly these data and no native executable.
