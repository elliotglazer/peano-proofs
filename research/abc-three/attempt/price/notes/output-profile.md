# A common output space for right-hand errors

17 December 2026 UTC. These finite estimates supplement [the source ledger](starting-point.md). They use the line and box estimates from [§6 of the four-level article](../../../four/modules/transport.tex), the packet spaces from [§5](../../../four/modules/polar.tex) and the placement argument in [§8](../../../four/modules/test.tex), all pinned in T3-P01. The placement below has the stack on the left and **both** mask labels at the leftmost site. It admits an independent second packet. The computations here do not establish that an arithmetically admissible activation exists.

## T3-P11. An output version of Hermite transport

Use the packet notation \(\mathcal B_g(a)\subset V\) of §5. Write \(d_V=\dim V\). Fix a first-step direction and a starting mask \(g\), which may vary with the arithmetic label or a common auxiliary parameter. Take \(m\nu\) Hermite coordinates at the \(m\) integer nodes of §6, orders \(0,\ldots,\nu-1\), with \(p>m\). Repeated letters such as \(m\) used here for node counts are local to the line calculation. At each of those coordinates take an arbitrary vector in \(\mathcal B_{ge(j)}(a_0)\). Apply \(R_z\otimes I_V\) by ordinary interpolation, translation by \(z\) and resampling. If \(3\nu/q\le1/4\), and the enlarged apertures are in the packet range, the result is a sum of

* a vector with entries in \(\mathcal B_{ge(j+z)}(a_0+3\nu/q)\), and
* a vector in \(P_z\otimes V\), where \(P_z\subset\mathbb F_p^{m\nu}\) has dimension at most \(L_0 q\) and depends only on \(z,m,\nu\).

Here \(z\) in the field denotes the base of the shift, and the line is parameterized by that base. In particular the exceptional space is independent of the starting mask and of all simultaneous left translations. All decompositions may be made linear on inputs.

For the proof take the scalar Hermite cardinal polynomial \(l_{j,h}\) of degree below \(m\nu\) supported on node \(j\), order \(h\). Prescribe the desired input polynomial successively at each node and increasing order \(h\) by adding
\[
                  l_{j,h}(X) w_{j,h}(X).
\]
At the \(h\)-th step the residual at that order belongs to the packet of aperture \(a_0+2h/q\). In fact every earlier order \(h'<h\) at the same node contributes a section derivative of order \(h-h'\), of aperture at most \(a_0+(2h'+h-h'+1)/q\le a_0+2h/q\). All other nodes are untouched. The Cartier line lemma gives a section of this aperture through the residual with degree at most \(L_0q\). The assertion of that lemma applies unchanged to smaller or enlarged initial apertures as long as the final apertures stay below one and the indicated test monomials are present. At an output node the derivative of order \(r<\nu\) of any summand has aperture at most
\[
             a_0+\frac{2(\nu-1)+r+1}{q}.
\]
Thus the larger output aperture in the first bullet covers each of those derivatives.

Call the resulting \(V\)-valued polynomial \(w\). It has degree below \(m\nu+L_0q\). The polynomial used by actual interpolation is its remainder modulo \(M(X)=\prod_{j<m}(X-j)^\nu\), with nodes starting at zero. Thus the output difference is a linear combination with arbitrary vector coefficients of the scalar sample lists
\[
  \left([u^h] M(j+z+u)(j+z+u)^a\right)_{j,h},
                           \qquad 0\le a<L_0q .
\]
This gives \(P_z\) and proves the assertion. The residual choices can be made on a basis of each packet and extended linearly.

### Why the unprojected assertion matters

A normalized discrepancy would subtract the projection of each output error onto its packet. This may move the normalized discrepancy out of \(P_z\otimes V\). Only membership modulo the enlarged output packet has been proved. It is sufficient for the error test in T3-P13.

## T3-P12. Composition and uniformity

Consider a common terminal path of scalar matrices on a fixed list of length \(D\), comprising ordinary interpolation blocks, restrictions to separate repeated lists, and permutations with mismatches. It may be run backwards by reversing the lists and using negative shifts, with the permutations inverted. Suppose the shifts of every interpolation block and all permutations are fixed **as scalar matrices and lists of addresses**, and the subset of indices charged for each mismatched permutation is fixed. Starting masks, including any central translate, may vary, provided the same edges are exact outside the charged subsets. Conjugates of elementary directions by a fixed scaling can use the same estimate when the parameter of the scalar interpolation matrix is still the same. This follows by applying the packet proof to the corresponding one-parameter line. Any mismatch bound used here must give a common set of addresses, not only a common cardinality.

For each ordinary block charge \(L_0q\) exceptional scalar coordinates per \(m\nu\), a proportion at most \(\sigma\) by the interpolation parameters. For each mismatch charge a coordinate vector at its output address. Repeated blocks use their direct sums. Propagate each of these scalar spaces by the remaining scalar matrices and take the sum of their images. Denote it by \(P^+\subset\mathbb F_p^D\). Then
\[
   \frac{\dim P^+}{D}
          \le\sum_{\text{layers}}\text{charged proportion}.
\]
On any input list initially lying in the specified packets, the terminal path gives
\[
 \text{a list in the final packets}\quad+\quad
                   \text{a member of }P^+\otimes V .
\]
The final aperture can be taken to be the initial one plus \(3\sum \nu/q\), the sum being over successive interpolation layers and using the largest \(\nu/q\) in any parallel layer. This follows inductively. At a mismatch discard that component of the good list into its coordinate space. On an ordinary interpolation apply T3-P11 to the current good list, and on previous errors use the actual scalar matrix tensored with \(I_V\). There is no enlargement factor on the old errors. These arguments hold also for an ordered list of independent packet variables. In that case the active interpolation acts on one factor, the other factors can be carried in their fixed packet spaces, and the overall aperture allowance can be taken to cover the sum of the increases. On the enlarged ambient product use the full \(V\) in the error.

For the reversed common path from \(L_+\) to \(L_-\) of §6 the charge coincides with the path leakage estimate there after replacing \(C_a\) by 1 on the interpolation terms. The total aperture increase is bounded by three times the corresponding sum of \(\sigma_L\)'s, including the number of successive moves. In the four-level regime both are bounded by \(3e^{-\lambda B}\). For variants, one may require explicitly
\[
  3\sum\nu/q\le a/4,\qquad
  (\dim P^+/D)(d_V/b)\le e^{-\lambda' B}.
\]
For instance \(b\) can count the monomials of aperture \(a/2\), and one may take \(\lambda'=\lambda/2\) if \(\log(3d_V/b)\le\lambda B/2\). The old volume bound for \(d_V/b\) changes only by replacing \(a\) by \(a/2\). The decoder must use the **final** aperture in its capped-degree estimate. In particular it suffices to keep the final aperture bounded by \(a\).

Suppose the label-dependent part before this terminal path has an ordinary discrepancy of rank at most \(e^{-\kappa B}Db\) with the initial aperture \(a/2\). Precompose if needed by an input change of basis on each packet. Apply the terminal path to that discrepancy as is. Each channel then has an identity
\[
          \text{transported section}=B_i+E_i+E'_i
\]
where \(B_i\) has output packets at the enlarged aperture, \(\operatorname{im}E_i\subset P^+\otimes V\) simultaneously, and \(\operatorname{rank}E'_i\le e^{-\kappa B}Db\). The statement does not require \(\pi E_i=0\). It allows a common starting section for all labels, or different sections if controlled by an available input index. Any extra lifting of packet factors must still supply these initial bounds.

## T3-P13. Target subtraction and the horizontal cut

In the notation of the four-level test let \(\Phi\) be the full transported packet operator before the decoder, and \(\pi\) the packet projection. For simplicity write the target row matrix \(S_1\) without indicating separate blocks of columns. Its desired output on the unaltered input is the result of replacing the decoder composed with \(S_1\) by \(\pi^{\otimes n}\otimes I_d\). Thus on **every** term of the product expansion use the target residual operator
\[
  v\otimes c\longmapsto
    \mathcal D(v\otimes S_1 c)-\pi^{\otimes n}(v)\otimes c ,
\]
and on the helpers use the decoder composed with \(D_i\). In a branch-dependent application take the displayed formula with the corresponding block of columns in both terms. Both residuals vanish on good packets in all but at most \(\beta n\) positions by the decoder identities. The ideal comes from applying the projection to the original transported sections, before any decomposition. In particular it is the exact matrix \(R_i\otimes I_b\) in a channel when that section splits \(\pi\). There is no error multiplier in the projection term, nor does one need projection cancellation on the summands individually. If an activation uses a different ideal on its original sections, the identity of that ideal with the projection must be proved separately.

Stack the labels on the **input** side of the rank cut. For \(u\) common-output errors and \(v\) individually bounded errors in one pattern the horizontal rank is at most
\[
 (D d_V)^n e^{-\lambda' B u}
                    \min(1,N_{\rm lab}e^{-\kappa B v}).
\]
Indeed the common output lies in the indicated product of fixed spaces, using the entire ambient output at every other channel. For one label also use the individual rank bounds. This estimate pays \(n\log(d_V/b)\) in the final comparison, which is harmless only if the relevant dimension ratio is bounded independently of \(p\). Grouping by a common auxiliary \(t\) for the whole word of \(n\) channels costs at most one additional log size of its grid. This grouping applies if the common space depends on \(t\), and it also suffices to include \(t\) in \(N_{\rm lab}\) for the individual ranks.

One must check the vertical cut without assuming low-dimensional block spans for \(E_i,E'_i\) separately. Expanding only the unsplit discrepancy into the true input and good part reduces the issue to bounds on the individual block spans for the good part. It generally does not suffice to project the good part into packet coordinates after the horizontal calculation, since the projection may depend on a label located on the other side of the cut.

If \(\log D\) is large, the unconditional vertical estimate from all \(D^2\) scalar blocks is too weak. For the common path alone, however, its length before padding can be chosen with log size \(O(\operatorname{poly}(s)B)\) by the §6 short expansion, independent of \(H\) except for the log of the Hermite repetition. If the starting transport is the normalized one, its good blocks are scalar multiples of the input sections to the common path, from an alphabet of size \(m_+\) at the joint. The true input blocks have an alphabet of this size as well. Choose all interpolating decompositions once on the unpadded terminal path, then repeat the same maps on identical copies. For each fixed label the block span after subtracting the new \(B_i\) is bounded by \(m_++D_0^2\), with \(D_0\) the unpadded terminal path length. To see this, each new good block is a linear combination of the \(D_0^2\) maps of that fixed path from the normalized packet coordinates at each source to the packet ambient space at each destination. Joint permutations simply reindex the addresses, and the earlier good blocks pass only scalar coefficients into those coordinates. The first operator in the difference is still the initial section multiplied by a scalar. This proves the bound. It requires either \(\log q=O(\operatorname{poly}(s)B)\), or a separate removal of the large Hermite repetition from the span count. In the former range one can take \(\log D_0\) explicitly from the product in §6, then choose the vertical displacement of the rectangle to pay that log size. Each additional independent mask or fixed number of lifted coordinates gives its own multiplicative factor in the span count. Free choices of decompositions at distinct occurrences of the same repeated path are unnecessary and would invalidate this estimate.

