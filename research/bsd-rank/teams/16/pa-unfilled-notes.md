# Research notes on an unfilled point test

The argument is in `teams/16/pa-unfilled.tex`. The notation follows `teams/16/finite-scaled.tex`, with the normalized height matrix denoted by \(G\). I used the original-action part of the coefficient placement (`teams/29/u-placement.tex`), the ordinary pole audit (`teams/21/pole-audit.tex`) and the interval audit (`teams/08/interval-audit.tex`). These notes describe the choices, the places where they can fail and what the strengthened test uses.

## The sign that pays for the section excess

Write \(m=\mu(P)\), \(M=\nu(P)\) for the mass and the first frequency moment of the imposed profile. At mixed sign \(\chi\), the source has rank \(w\), the target rank \(m\), and the map is generically onto. Projection gives
\[
       d(S_\chi)+\Xi-d(Q_\chi)\le d(K_\chi).
\]
Using the upper slope of the full source would give \(d(K_\chi)\le s(w-m)\). Even decreasing \(s\) to zero leaves the positive excess \(M(w-m)\) after inserting the ordinary target degree \(wM+\mathcal R(P)\). This was the reason for taking a small gap in b16:funfilled and b27j:direct.

The same containing column has a commuting square with evaluation. On the kernel it takes values in copies of the kernel of the upper split. At \((J^2 I,J^{-2}I)\) that split is the vertical section tensored with an ordinary line. The vertical kernel costs \(-M\) per rank or less by b16:sfocus. The ordinary line adds \(t/J^2\), where \(t=\operatorname{tr}G\). The sharpened estimate is
\[
               d(K_\chi)\le(-M+t/J^2)(w-m).
\]
The coefficient \(M\) cancels exactly. At precision \(\eta\), \(J^2>sw/\eta\) suffices. One may use the split \((I,I)\) to obtain the local loss independently. Every enlargement keeps the same mixed vertex and the same imposed mask. Multiplying the slope loss by the number of column copies would invalidate this conclusion. Filtering a subspace by its coordinates charges each unit of rank just once.

The profile in b16:sfocus must be the entire imposed profile, including disjoint pieces. Applying a slope bound to the quotient of two nested kernels without proof would fail. The grade calculations use subtraction of identities on regular endpoints. The proof does not assume that an interval of two kernel cuts has the same slope bound as either one.

## Why the cutoff can precede the support

At \(s=r+1\), take \(w>9\int f e^{x/2}+16s^2+1\). This choice can be made before the threshold and angular net. Take the lower section at vertical diagonal \(-16s I\) and common horizontal diagonal \(-I/(8s)\). There is ample rank above the entire imposed mass at this lower section. Any chosen lower target is then covered by the neutral lower vertical section after its ordinary line twist. For a signed kernel on point \(i\) only, lower its own horizontal coordinate by another \(3/a^2\). Use \(a=1\) for unchanged kernels and \(a=2\) for the reciprocal rescaling \(X_i\mapsto2X_i,\ Y_i\mapsto Y_i/2\). The horizontal lower price bound is
\[
                    t/(8s)+3h_i/a^2 .
\]
Its ceilings are four and one. All the two-dimensional Schur margins are positive even at \(r=1\). The reciprocal substitution keeps the real and ordered cross entries, the rank 28 and the two marker widths eight. It changes both pure coefficients. The old price constants cannot be reused after changing just one of the two point rows.

The price convention matters. In a measured bundle \(Z\), the one-sided pressure \(C_p^Z(Z)\) exceeds \(d(Z)\) by exactly its put \(P_Z(p)\). This is the stated fixed price. In the containing section sum there is also an upper bound on the quotient by the actual image. The quotient of a single pencil column is its next forward term. Composing the columns gives a filtration by those terms with multiplicity \(2^{j-1}\) at the \(j\)-th step. A further positive horizontal displacement of small slope bounds every such quotient. Thus the fixed normalized ambient pressure for these sections agrees too. A line of slope seven has one-sided price seven at threshold one and normalized price one. This already precludes replacing all target prices by normalized ambient pressures at threshold one on the strength of a lower slope alone.

The two larger sums remain available with a separate common price chosen before the coefficient index at a given tolerance. The recovered mixed kernel is not needed for this purpose. In the infimum of limiting penalties, an upper estimate uses any sufficiently large single price. The ordinary degree of an arbitrary representative need not converge to the limiting degree.

## Receiving grades, old motions and rank calibration

The marker cell is chosen on the original action. On the receiving chart \(\gamma=a(c)\gamma_*\) the cap at the identity has a limiting raw center \(\kappa\). Right translation first by \(\bar q\) and then by the label \((R,\gamma)\) gives \(z_q=\sqrt R\,\kappa\bar q\gamma\). Its product action still satisfies the same matching relation on each pair because the extra factor multiplies the label on the left. The receiving displacement remains on the right. At the local powers one has to use the old joint state even when choosing a different initial cap.

The menu is on the right of \(q\). Keeping the order of multipliers from the other convention would ask a noncommutative product to commute. With one \(b\) near \(\bar\kappa\), projection of the vectors \(\gamma\kappa,\gamma\bar b\) in the same orthonormal basis gives the exact drift and lag product sums. The price is fixed by rounding \(\bar a_E q u\bar q\) before choosing a direction. This is b27z:menu on the half-level list of b09:lhalf. The original full modularity bound supplies the required weak second moment. A sole circular subgroup would not contain the four initial positions.

For each of the four systems the pure degrees and ranks agree by endpoint subtraction at the same shift. The rank \(w+\operatorname{tr}(VU)\) initially has only its diagonal known. The real focus comparison extends to each regular endpoint by comparing positive additions with a higher diagonal, and the ordered focus comparison uses the two signs of the corresponding one-pair product. The three-probe form can now be used separately on each system. The full calibration band is never added to the imposed mass. Its measure and Haar law imply the \(I_4/4\) second moment at each frequency, also for the normalizer. The integrated column comparison gives \(V=G\) and all three ordered vertical entries zero.

A further contraction gives the off-diagonal real velocities without a fourth probe. Write \(v=\bar z_q\) and approximate by \(v_D\) on a chain. The first replacement error for \(P_0X_i-P(v_D)Y_i\) has squared norm \(h_i\int_D|v-v_D|^2\). In the pairing with \(P(v_D)X_j\) replace the first column, use the rank-one identity on the two identical marker arguments and replace \(P_0X_j\). With the three ordered vertical entries zero, the remaining signed expression has a factor \(\sum_{\alpha>0}v_\alpha B_{0\alpha,ij}\) in the horizontal first row. Weighting by \(v_\delta\) identifies each entry by the matrix \((\int R^2)I_3/4\). This uses the focus identity on each piece. If one had only the sum of the ordered vertical entries over the whole band, this extra contraction would lack a justification. The real mixed entries on every grade are then \(G_{ij}\int_D\operatorname{Re}z_q\). No individual piece mass is inverted.

## Individual section degrees and optimizing the cross matrix

At \(Z=(U,B,V)\) the signed upper comparison with small positive displacement of \(V\) bounds every source subdegree by \(\operatorname{tr}(GV)\) times rank. A fixed smaller vertical diagonal and sufficiently negative horizontal displacement give a lower bound of this form up to a constant. Polynomiality thus removes \(V\) after subtracting \(v\operatorname{tr}(GV)\), where \(v=w+\operatorname{tr}(GU)\). On \(U=k^2 D,\ B=kB_0\), with \(D\) positive definite, the horizontal lower width can be fixed independently of \(k\) by a Schur complement. The remaining degree is between \(-O(k^2)\) and zero. Hence its weighted degree is at most two with weights two on \(U\) and one on \(B\). The pure vertical degree is zero and the linear mixed coefficient vanishes by the two signs at zero. The matched probe determinant then gives
\[
                 d(S(Z))=v\operatorname{tr}(GV)
                       -\operatorname{tr}(GBGB^{\mathsf T}).
\]
This includes nonsymmetric cross matrices. Generic evaluation rank is identified on diagonal \(U\). On an arbitrary \(U\) the proof also gives surjectivity whenever a strict lower diagonal already reaches the imposed mass. It does not assert evaluation has maximal rank at every other nondiagonal position.

The same profile menu and losses work for any such cross matrix, using \(U=V=0\). Write \(L=\langle b,\bar\kappa\rangle\int f\). Subtracting the upper bound from its optimum gives exactly \(\operatorname{tr}(G(B-LG^{-1})G(B-LG^{-1})^{\mathsf T})\). Approximating \(LG^{-1}\) on a rational mesh gives \(rL^2\). Just \(G^{-1}\) gives the exact linear count \(2r\int f-r\) up to the angular error. At \(0\le\int f\le2\) all these grids can be taken in the operator ball of radius three. At the lower split one enlarges \(16s\) to \(128s\), leaving the same horizontal prices and increasing the allowed scalar width in advance.

## Remaining distinctions

The arithmetic supply uses the old PA selection, contact and coherent pressure calculus. The finite coefficient index lies over that system. It gives no primitive recursive modulus for its construction on raw number-field lattices. The old price tilt at the full preimage above a growing lower cylinder remains a separate choice. The local wave and clipped-normal statements, when requested, concern named phase pieces on the original chart with the same auxiliary copy at a crossing. A common marginal alone does not yield the lag products. No distribution on an arbitrary subspace chosen by a later optimizer is postulated.

## Explicit test before taking a mixed kernel limit

The finite projection calculation in b27j:finiteprojection can be used on the actual graph with the new kernel bound. At upper width \(v_+=w+J^2t\) choose the old comparison b23:nearpressure at strike \(\nu\) with tolerance \(\zeta\) after fixing the number \(l\) of copies. The original section call on any \(Z\) is bounded by \(\zeta+C_1[Z:L(P)]\). At this very index the upper evaluation kernel \(T\) misses \(L(P)\) by at most \(\mu N(B_0,b)/(v_+-\mu)\) in the directed comparison. After the ordinary line twist, filtering the containing sum by the copies gives an additional cost
\[
           l\left(\zeta+C_1\mu N(B_0,b)/(v_+-\mu)\right).
\]
An ambient price \(n\ge C_1+|\nu-t/J^2|\) absorbs the directed rank penalty against the mixed kernel. The lower price test needs only the put of the actual lower generating section sum, by preimage of the selected competitor. This supplies the two source-side tests while retaining the critical old pressure comparison as an input.
