# Recovery at the small upper endpoint

These notes refer to [Volume XVI](../../../versions/corrected/vol16.tex) and the line numbers in the [correction record](REVIEW.md). The issue concerns Proposition 241.2. It is essential to separate the two maps of generic rank one in the normalized sequence. Their losses can agree without either being small.

## The row before passing to a limit

Fix one translated box, one pure pencil on its marked coordinate and its three consecutive positive spans \(a_i=B_i/k^2>d=\delta/k^2\), \(i=0,1,2\). All three use the same \(Q=[k]P\), the same preceding dual prefix transported to this position, the same terminal fraction \(\sigma\), and the same depth. Here \(B_i\) denotes a scaled span. Write \(m=h\ell\) and \(q=m\sigma d\). Use original degrees until division by \(q\).

Let \(T_i\) denote the neutral tape at the critical width and \(S_i\) the full primal slot. The critical evaluation \(E_i:T_i\to S_i\) is integral and generically invertible. Write \(U_i=\operatorname{Ann}(B'_i)\) for the primal kernel of the prefix quotient, \(Y_i\) for the full dual packet and
\[
 A_i=E_i^{-1}U_i,\quad
 D_i=E_i^{-1}\operatorname{Ann}(B'_i+Y_i),\quad
 R_i=A_i/D_i .
\]
All preimages and quotients have their saturated structures. These are the actual endpoints of XVI 235.4, lines 16025–16138. That proposition also supplies the old pure arrows on the tapes and their commutation with evaluation, so they preserve both endpoints. In the diagram of 241.1 the vertical projections are the saturation quotients \(A_i\to R_i\). These projections are strict before any limit.

For the top row first work on the full slot. The ambient column is monic and fills the ambient kernel. If its two components lie in \(U_1\), the column after restriction to the prefix kills the restricted antecedent. That restricted column is monic, so the antecedent lies in \(U_0\). For a sum of prefix tests impose every kernel condition. This uses the old split column tests, with rank continuity for a regular approximation, as in XVI 232.2, lines 11215–11261, and 234, lines 14009–14036. The rank of \(U_i\) is \(m\sigma a_i\). Thus the row image has rank \(m\sigma(2a_1-a_0)=m\sigma a_2\). Transfer this generic calculation through the three \(E_i\). Intersecting with the packet annihilator gives the bottom calculation by the packet column test and subtraction of the constant terminal packet rank \(q\). Passage to the quotient gives the exact generic sequence
\[
 R_0\longrightarrow V=R_1^{\oplus2}\longrightarrow R_2 .
\]
Only the generic row calculation on preimages and integrality of the arrows are used.

Put \(K=\ker(V\to R_2)\) with its saturated structure, \(T=V/K\),
\(l=d(K)-d(R_0)\) and \(r=d(R_2)-d(T)\). The two losses are nonnegative. Additivity gives
\[
 l-r=2d(R_1)-d(R_0)-d(R_2).
\]
To bound \(r\) independently, the right projection on \(A_2\) induces a filtration of the top row isogeny from its coimage onto \(A_2\). The quotient loss in this filtration equals \(r\), since the composite onto \(R_2\) has the same strict source quotient either way. Both parts of the loss are nonnegative. The top kernel and \(A_2\) are subobjects of neutrals, so the top loss is at most \(-2d(A_1)\). Finally \(T_1/A_1\to S_1/U_1\) is an integral generic isomorphism. Therefore
\[
 0\le r\le -2d(A_1)\le 2f(B'_1),
 \qquad f(B'_1)=d(S_1/U_1).
\]
This is 241.1 applied in 241.2, lines 24917–24972. No price bound is needed on \(D_1\). Equivalently, on the physical row use the second inequality of 241.1, which gives \(r_{\rm phys}\le d(S_2)+2f(B'_1)\).

## Simultaneous smallness and both tails

The translated prefix is the selected one. At the reference position its price is \(O(h^2)\) by the ramp and complementary summand estimates, lines 15136–15174 and 20813–20845. For the matched preimage write \(t_z=-d(A_z)\). Then \(t_z=R(z)t_1\) by X 136.9 and
\(0\le f(B'_z)-t_z\le d(S_z)\) by the two steps of the critical filtration. This gives the bound on each prescribed compact translation range, without changing the prefix. For the whole slot and the interval comparison loss the common bound after division by \(q\) is
\[
 \frac{B_i R_*\bar\nu}{\sigma\delta}
      \{h\ell+C h\log(2/\ell)\},
\]
by XVI (235.5), where \(R_*\) bounds the translation multiplier. In particular \(f(B'_z)/q=O(h k^2/(\ell\sigma\delta))\) with the earlier choices fixed.

Take the finite list, offsets and repetitions first. Reserve the common inner cap mass, then choose the band oscillation, contact tolerances and positive depth numerators, with \(4\delta<\min_i B_i\). Use the auxiliary grid and margins for any requested mixed tests. Choose \(k\) late enough for the contact bounds and, on the two-axis tests, for \(1/(k^2\delta\delta'\sigma)\) to be small. Only then decrease \(h\). This order in XVI 232.6, lines 11620–11658, also handles the stronger prefix requirement \(o(qe)\) on a whole mixed containing sum, with \(e=\delta'/k^2\) already fixed. At a larger finite request redo the choices using the new bounds and total multiplicities.

The absolute slope errors per packet rank on the physical quotients tend to zero about the primal centers \(R(z)B_iH\) by XVI (227.14), duality and the translated comparison. Pulling back to the tape changes each first absolute deviation by at most the degree loss. Indeed the positive call of the source is at most the target call and the negative put of the source is at least the target put. The sum of these two nonnegative changes is the degree loss at equal ranks, and their difference controls the change in absolute deviation. Hence the tape has the same first moment estimate. The centers form an arithmetic progression, so the displayed difference of losses divided by \(q\) tends to zero. The row bound gives \(r/q\to0\), and therefore \(l/q\to0\). The ordinary Taylor sequence in 234.3 uses its strict row and its own normalization \(1/e\). A spectator multiplies each loss by its rank since its degree cancels at equal ranks. The tensor slope law bounds the first absolute deviation of a product about the summed centers by the sum of the two deviations in rank units.

Now use normalized degrees. The integral generic isomorphisms \(R_0\to K\) and \(T\to R_2\) bound the lower tail of \(K\) by that of \(R_0\) and the upper tail of \(T\) by that of \(R_2\). The opposite tails come from \(V\). For every representative \(Z\) of the limiting kernel, X (136.19), lines 15278–15291, gives
\[
 d(Z)-d(K)\le n\Delta(K,Z)+N(R_0,n)+H(R_2,-n).
\]
Take the arithmetic limit at fixed positive \(n\), then increase \(n\). The distance vanishes first and the two tails vanish next. The supremum over representatives recovers the kernel degree. Subtraction recovers the quotient degree. The recovered saturated sequence passes to the limit, and the two zero-loss generic isomorphisms become integral isomorphisms by VII 88.25. These are exactly the hypotheses and conclusion of XVI 235.6, lines 16354–16406. The row in isolation would give \(d(K)\ge 2d(R_1)-d(R_2)\), in the wrong direction for the upper bound on the supremum.

The two remaining conclusions of 241.2 are unchanged. The projection of the dual packet uses the three one-axis prices of 234.3, lines 14413–14439. For 234.4 the original integral factorizations and generic ranks yield (234.1). In the recovered separated limit the strict presentation identifies both endpoints with the same degree. Upper semicontinuity for the two saturated split cuts bounds the upper endpoint from above and the lower endpoint from below. The resulting loss tends to zero and the summed local determinant inequality applies once, with one duration per place. This last step retains the mixed factorization hypotheses of 241.2.
