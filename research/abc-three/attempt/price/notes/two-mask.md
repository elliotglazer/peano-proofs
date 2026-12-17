# Two masks at the same outside site

17 December 2026 UTC. These estimates use [T3-P11–13](output-profile.md), [the four-level price rules](../../../four/modules/tensor.tex) and [the four-level test](../../../four/modules/test.tex), at the hashes in [T3-P01](starting-point.md). The hypotheses on activation and the special issues for several branches are stated explicitly.

## T3-P14. A shifted mask and a collinear cut

Write \(\lambda_h=1/100\), \(G\ge 2C_{\rm mask}\ge2\), \(t>0\) and
\[
 A=(-G,0),\quad L=(0,t),\quad M=(\lambda_h,t),
 \quad T_0=(1+\lambda_h,0),\qquad s_A=G+\lambda_h+1 .
\]
As in the four-level proof \(w\) is the half-perimeter and \(e=w-s_A=(d(G)+d(1))/2\), where \(d(x)=\sqrt{x^2+t^2}-x\). Use \(0<t\le1\). In particular \(e\ge t^2/6\). Here \(D\) is the common scalar matrix size, \(y\) its **input** index and \(x\) its **output** index. The input mask \(\delta(y)\) has alphabet size \(m_+\), and the output mask \(\alpha(x)\) has alphabet size \(m_-\), with equal fibers. Write
\[
   X=nB,\qquad \log m_-\le B,\quad \log m_+\le C_{\rm mask}B .
\]
Denote the small output alphabet by \(P\). In its ambient mask group take \(H=PP^{-1}\) and \(P'=HP\). Suppose
\[
                 \log |H|,\ \log |P'|\le \log m_-+E .
\]
For the original integer masks one may take \(E=s^2(s+2)\log(4s)\). Expanding the inverse via the finite geometric series and then two products bounds the step-\(w\) entries of an element of \(P'\) by \((4s)^{w+1}e^{wL_-}\) in absolute value. Count the integer choices relative to the old interval, using \(2\lfloor e^{wL_-}\rfloor+1\ge e^{wL_-}\). The same argument works with a fixed number of formal coefficients in a truncated or closed polynomial pattern by counting the coefficient sums for the allowed products first. The hypothesis concerns actual formal symbols. A collection of \(k\) separate masks multiplies the sizes and adds the allowances.

For one channel and invertible matrix \(R\), use the array
\[
    \sum_{x,y,h\in H}^{\prime} R_{xy}
     e^{A}_{\delta(y),h\alpha(x)}
        \otimes e^{L}_{y}\otimes e^{M}_{x,h}\otimes e^{T_0}_{h},
\]
where the prime means \(x,y\) each run over \(1,\ldots,D\) and only \(h\) runs over \(H\). The auxiliary index \(h\) is independent of \(x,y\). In \(n\) channels use independent copies of \(h\). A probe of size \(r\times d\) has column at \(L\), row at \(T_0\), and any stack label at \(L\). For every helper and column, at \(L\) on one end of a \(D^n\) wire one produces the input \(y\), the coefficient of \(R_{xy}\) in every channel, the stack label and the probe. Send the \(\delta\) masks to \(A\) and the row to \(T_0\). At \(M\) on the other end \(x\) of that wire create \(h\), send \(h\alpha\) to \(A\) and \(h\) to \(T_0\). Thus a reference cost plus extras for that upper bound is
\[
\begin{split}
 P={}&|AL|n\log m_++\lambda_h n\log D+
               (|AM|+|MT_0|)n\log m_-+|LT_0|\log d,\\
 E_0={}& (|AM|+|MT_0|)nE+|LT_0|\log(r/d).
\end{split}
\]
Here \(P\) as a numerical reference is separate from the small alphabet. A further tag sent from \(L\) to \(A\) of size \(N\) costs at most \(|AL|\log N\). Charges here and below are once per array, with no multiplication by the number of helpers. The h-variables are independent of the probe dimensions. The \(L\)-only stacking also permits a different invertible transport for each column by the same construction.

For the target first assume its transport is independent of the column and its ideal probe is a \(d\)-wire. At \(t=0\) move the fiber coordinate of \(y\) from \(L\) to \(A\) at cost \(G\log(D/m_+)\) per channel. Move the full \(x\) from \(M\) to \(T_0\) at cost \(\log D\) per channel. Erase the copy of \(h\) at \(M\). The flattened matrix has row \((y,z)\) at \(A\), column \((x,h)\) at \(T_0\), and entry \(R_{xy}\mathbf 1_{z=h\alpha(x)}\). For any \(z\) in the original small alphabet and every \(x\), choose the column with \(h=z\alpha(x)^{-1}\). These columns are distinct and give an invertible block for each \(z\), with no overlap. The rank is at least \(Dm_-\), independently of the support pattern of \(R\). After subtracting the two moves the lower bound is
\[
          G\log m_++\lambda_h\log D+(s_A)\log m_- .
\]
In particular the inserted mask \(h\alpha\) does not require a nonzero-entry estimate for \(R\). The wire on \(LT_0\) is an independent product.

For the cost \(\mathcal H\) of the mask part let \(F(v)\) be its value at common ordinate \(v\). Let \(P_m(v)\) be the corresponding reference above without the probe. We have \(F(0)\ge P_m(0)\) and \(F(-t)\le P_m(t)+(|AM|+|MT_0|)nE\). Convexity gives
\[
 \begin{split}
   F(t)&\ge P_m(t)-2(P_m(t)-P_m(0))-(|AM|+|MT_0|)nE,\\
   P_m(t)-P_m(0)
     &\le [C_{\rm mask}d(G)+d(G+\lambda_h)+d(1)]X
       \le 6eX .
 \end{split}
\]
For the last expression use \(d(G+\lambda_h)\le d(G)\), \(C_{\rm mask}d(G)\le t^2/4\le 3e/2\), and \(d(G)+d(1)=2e\). Thus \(6eX\) has spare room. The comparison suffices without exact equality between the two collinear bounds.

The opposite placement of \(L,M\) with the large input mask shifted by \(h\) would charge \(m_+\) on both outside detours. Its corresponding bound includes approximately \(2 C_{\rm mask} eX\), potentially too large compared with \(e\log m_*\) for \(m_*=\lceil e^{100X}\rceil\). Charging the large alphabet at only one end is important.

## T3-P15. Packet recovery and the two cuts

The following version uses ordinary mask packets at both ends. The arithmetic labels are central displacements \(\tau_i=\iota(y_i)\) as in the four-level construction. At \(A\) supply two packet sections, one at \(\delta\) and one at \(z=h\alpha\). The packet of the first input after the transport decomposition is good at \(\tau_i\alpha\). The second packet remains at \(z\). At \(T_0\), where \(h\) is known, the decoder can undo the shift by using \(N(h^{-1}L_2)\) on the second normal form. It may then use the central entry of
\[
               N\big( N(h^{-1}L_2)^{-1} L_1\big)
\]
in the signed polarization, where \(L_1,L_2\) are the two packet variables. To check the centers and orders, write \(L_1=N(\tau_i\alpha\Delta_1)\) and \(N(h^{-1}L_2)=N(\alpha\Delta_2)\). If \(\alpha\Delta_2=N(\alpha\Delta_2)u_2\), the argument after undoing the second mask becomes
\[
    N(u_2\Delta_2^{-1}\tau_i\Delta_1)
          =N(\tau_i u_2\Delta_2^{-1}\Delta_1u_2^{-1}).
\]
The first equality as a substitution uses the right \(\mathcal U\)-invariance of \(N\). The second uses centrality and \(u_2\in\mathcal U\). Although \(u_2\) depends on increments, its coefficients have nonnegative order. Conjugation, inversion of the increment and normalization therefore give order at least \(p^j\) in slot \(j\), relative to the central constant. Step weights bound degrees exactly as for the old substitution, since group products and inversion preserve the grading and multiplication by a fixed mask does not raise it. Take aperture at most \(a/2\) per packet on good channels, or smaller when several variables share one channel. The decoder pairs the polynomial matrix with products of the original **unshifted testing monomials in the two variables**. This keeps the projection at the target equal to the identity on the original sections. One need not commute the projection past \(h\).

For the numerical estimates let each packet have input dimension \(b\), ambient dimension \(d_V\), with \(\log(d_V/b)\le C\). Allow smaller input aperture, for example \(a/4\), and upper aperture \(a/2\) after the last common path in T3-P12. The ideal cost becomes \(P_{\rm id}=P+2s_A n\log b\). The error in the transported first packet is taken before adding the second packet, masks or probe. Use the rectangle
\[
\begin{array}{c|cc}
 &0 &\lambda_h\\ \hline
 t &y,\ \text{stack label}& x\\
 0 &\text{input packet}&\text{output packet}
\end{array}.
\]
For every bad subset use T3-P13. Let \(\lambda'>0\) denote the output saving there. Suppose the individual label allowance is \(e^{JX}\), \(\kappa\beta/2\ge 5J\), and \(\log 3\le\beta\lambda' B/8\). The horizontal bound is then
\[
     \log r_h\le n\log(Dd_V)-\beta\lambda' X/4
\]
with room for \(\beta\lambda' X/8\) in extra grouping cost. Indeed in each pattern either \(u>\beta n/2\) or \(v>\beta n/2\), and all patterns together cost at most \(3^n\). The stack can include branch labels at this stage before the column is restored. The vertical bound, for one joint terminal path of unpadded length \(D_0\) as in T3-P13, is
\[
  \log r_v\le JX+n\log(m_++D_0^2).
\]
One may use any larger bound for the genuine vertical dimension. These are estimates on the same unprojected array. In particular the \(h\) labels are absent from both rank calculations.

Now move the bottom packet indices to \(A,T_0\). Recreate \(\delta\) from \(y\) at \(L\), and \(h,z\) from \(x\) at \(M\). Send \(\delta\) to \(A\), send \(h\) to \(T_0\) and route \(z\) through \((\lambda_h,0)\) on its way to \(A\). At that bottom point create the independent second packet map \(F_z\), sending its two indices horizontally to \(A,T_0\). The cost for the \(z\) index is at most \((|AM|+t)n(\log m_-+E)\). Send the probe row directly from \(L\) to \(T_0\), using the same single local map as for the original input. If the stack was split by branches, select only the corresponding columns. At the target use the decoder difference of T3-P13. All these operations are local restrictions or wires as in the four-level proof.

In total the horizontal rectangle and the two packet routings cost at most
\[
 \lambda_h n\log D+2s_A n\log b
                   -\lambda_h\beta\lambda' X/4
                   +(\lambda_h+2)nC .
\]
Indeed the first packet adds \(G n\log b+n\log d_V\) to the rectangle, the second adds \((G+\lambda_h)n\log b+n\log d_V\). Thus the error cost is at most
\[
 P_{\rm id}-\lambda_h\beta\lambda' X/4+
 t\log r_v+(\lambda_h+2)nC+E_0+t n(\log m_-+E)
\]
before additional tags. Working labels known at \(L\) and needed at a bottom point should first be copied vertically to \((0,0)\). To avoid a further horizontal charge one can route \(z\) via that point instead, at cost at most \((|AM|+t)n(\log m_-+E)\) as well, since the path from \(M\) by \((\lambda_h,0),(0,0)\) has that length. Supplying the second packet from \((0,0)\) adds only \(\lambda_h n C\) to the displayed bound. None of the restoration estimates multiplies \(E_0\) or \(\log |H|\) by a number of branches or a number of words.

## T3-P16. The position and the scope of the estimate

For \(X_m\) put the distinguished stack address and position at \(L\). The local operations constructing the coupon from the augmented stack still use only one site. For \(Y\) copy the tested position by an \(AT_0\) wire. In the ideal result it agrees with the position at \(L\). To copy that position to \(M\) the price overhead is at most
\[
   (|LM|+|MT_0|-|LT_0|)\log m
       =(d(1)-d(1+\lambda_h))\log m
       \le (e/10)\log m .
\]
The direct sum now separates all four sites. The independent \(h\) indices at \(M,T_0\) are reordered together with their factors. When the actual and desired results are compared, the terms with equal marked and tested positions are products of \(m-1\) undisturbed stacks and the target single-factor error. For distinct positions, remove the tested factor, relabel its complement in increasing order at \(L\), and use \(X_{m-1}\) times the single-factor helper error. These two comparisons involve \(2m\) summands, as in the original proof. No identification or new transmission of \(h\) is used. The cost for the ideal position remains \((9/10)e\log m\). Thus a loss \(12eX\) in the target comparison is affordable at \(m=\lceil e^{100X}\rceil\).

There are two restrictions on this calculation.

* If the target matrix depends arbitrarily on the branch \(\eta\), the \(d\)-wire need not be an independent factor. With \(k^f\) equal blocks one can still move just the branch part of the column from \(L\) to \(A\) at the collinear cut. Its extra rank then pays the full collinear reference, and the within-block part is independent. But the above midpoint lower bound loses an additional \(2(d(G)+d(1+\lambda_h))f\log k\). For \(k=3^{200X}\) this can exceed the gain. A sufficient simpler case is common target transport. Another is \(R_{*,\eta}=U_\eta R_* V_\eta\) where \(V_\eta\) acts within the \(\delta\) fibers, \(U_\eta\) within the \(\alpha\) fibers. Then copy the branch from \(L,T_0\) to \(M\) at cost at most \((\lambda_h t^2/2)f\log k\), undo both basis changes and discard the added copy. To make this last cost at most \(eX\) when \(\log k\le220X\), take \(\lambda_h\le1/(1000f)\) and recompute the horizontal allowance using that value. At a residue prime one can either use the copying lemma there or apply the integral argument to the exact shared tags before reduction.
* For activation depending on a common extra parameter the cost of a tag and the amount of lost target rank are separate. For example an additional tag \(N\) from \(L\) to \(A\) costs \(|AL|\log N\) in the upper reference. An error with a joint rank gain \(\log N\) on the main packet wire may then be affordable, whereas a target also losing \(\log N\) on that wire can remove the separation. This is a limitation of the comparison, independently of the output-space proof.

