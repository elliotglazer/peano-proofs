# Research notes on a finite unlinked point calculation

The proof (`teams/27/point-finite.tex`) concerns the profile and section prices in U. Its input is a single family of rational observations, at one accuracy, with the same brackets, widths and old horizontal labels whenever a difference is formed. The review (`teams/27/point-finite-review.md`) records the precise scope.

## Why three probes are enough

The four point readings in b16:sentries (`teams/16/scaled.tex`) have angular coordinates \(v=\bar z\) in the conventions of b27y:ordered (`teams/27/point-profile.tex`). The original direct approach was to force the ordered vertical and horizontal tables to vanish through their values in different small caps. That works in b27y:six (`teams/27/point-profile.tex`) but requires comparison on each cap. Another route in b27y:fourth (`teams/27/point-profile.tex`) identifies every marker product using an additional neutral pair and a three-cycle. Both solve a larger identification problem than the symmetric price needs.

Write the three-probe table with operators \(P_0,P_1,P_2,P_3\). Polarizing the rank-one relation says that \(P(u)^*P(w)+P(w)^*P(u)=2\langle u,w\rangle I\) in the source metric. It leaves the individual skew terms unspecified. At a hit \(P_0X=P(v)Y\) it is tempting to conclude \(P_\alpha X=P(\bar z e_\alpha)Y\). That would insert a multiplication law on the marker product that the polarization did not give. Permuting two imaginary axes takes a valid orthogonal multiplication to a valid one and changes that law.

There is a smaller useful identity. Directly expanding gives

\[
 \|P(v)(X-2v_0Y)+|v|^2P_0 Y\|^2
     =|v|^2\|P_0 X-P(v)Y\|^2 .
\]

The version with four explicit residuals is in b27z:columns (`teams/27/point-finite.tex`). In the desired pairing, change the first row to \(P(v)Y_i\), move \(P(v)\) to the second row by polarization, and use this norm identity. The resulting sum involves only the horizontal entries \(F_{\alpha\beta,ij}\), with coefficients

\[
 2v_\alpha v_\beta F_{0\beta,ij}
      -2v_0v_\beta F_{\alpha\beta,ij}
      +|v|^2 F_{\alpha0,ij}
\]

where the sum over \(\beta\) applies to the first two terms. At isotropic second moment the mean is proportional to \((F_{0\alpha,ij}+F_{\alpha0,ij})/2\). This symmetric sum is known. The centered part can be checked directly, even when the full horizontal table is unavailable. The mixed drift with symmetric \(B\) is easier still because its horizontal skew terms cancel for every phase.

The contraction needs one lower bound summed over all diagonal labels. It is useful to keep the scalar moment accurate separately. An entrywise error \(a\) in the angular matrix can cost \(4a\,\operatorname{tr}H\) in the scalar norm, so the kernel argument measures \(M\) directly or sets it equal to the observed squared-length sum. The weighted sign for a lower bound on a diagonal coordinate is positive in the ordinary kernel convention and negative in the ordered convention. For the final upper bound on an individual signed profile choose the real lower comparison in the opposite direction.

The proof uses Cauchy only on three types of pairs. Testing the signs of \(Z\pm s Y\), with \(s\) chosen from the allowed total error, bounds the sum of the absolute pairings by adding the worse test on each piece. The largest vector has nine distinct coefficients. This is b27z:small (`teams/27/point-finite.tex`). The pieces may have zero rank. Exceptional atoms are charged in squared phase error, before taking any square root. Dividing by a small piece mass would spoil that estimate.

## The finite section stencil

A direct rank-one argument cannot exclude an exterior quadratic term. On two by two matrices the determinant vanishes on every rank-one input and has a nonzero mixed polarization. The source example is R 56988–56996. The proof therefore retains the alternating matching relation from b07:f-pair (`teams/07/phase.tex`).

The ordinary rows are contracted by \(B\) before testing, so only \(r^2\) pairs of paired factors remain. The last column is scaled by \(N^{-2}\) after replacing the ordinary rows by \(N\) times themselves. The fixed neutral block can have any inverse of controlled norm. In particular its error from identity does not multiply an unbounded mixed reading. Summing the Schur complements before taking absolute values is important. The checks allow individual mixed readings with large opposite terms.

The initial attempt was to fit a polynomial of all marker and unrestricted widths. The local proof b27z:local (`teams/27/point-finite.tex`) pulls the scalar array back to four formal occurrences after fixing the other six brackets. Ten coordinates of symmetric matrices suffice. Repeated rows remain separate coordinates until pullback. The mixed pairing residual is extracted from the sixteen signed square directions with divisor 32. A full interpolation on this fixed cube can be expensive, so the measured residual is also a direct option. It requires no array outside these four-occurrence comparisons. The cube lemma only shows how to derive the residual from pencil errors.

The matching cancellation on eight edges has a bound from depth 28. A numerical simplification combines coefficients of identical matchings after every crossing resolution. In the exact calculation (`teams/27/point_finite_checks.py`) the 384 initial terms give 14,753 nonzero resolutions with total integer weight 102,402. Each residual costs this weight divided by 256. The estimate from depth alone is independent of these counts.

The even part of the section is read at the two actual signs. A large multiple of the mixed increment itself can violate marker margins. In the square directions \(b(x_i\pm Ny'_i)^2\), the marker component is independent of \(N\), and the desired arguments have coefficients \(1/(2bN)\) with prescribed signs. With \(L=bN\) the size of the observed degree on displaced arguments can grow like \(L^2\). It is enough to stop expanding each term after the fourth difference. This bounds the remainder by \(O(Cr^4/L^2)\) from the diameters of the sixteen-entry difference arrays. The lower-order odd terms cancel. The second differences are exactly the ones used in the matching calculation, including the two repeated-argument diagonals. All growth tests are at interior marker widths.

For the profile both types of point rows are unrestricted. An individual signed change can be taken with a second-order stop, since here the bounding twist has size \(A\) and the target coefficients have size \(1/A\). The resulting two bounding diagonals for \(B=I\) differ only by the pure increments on the original point rows. This is b27z:signed (`teams/27/point-finite.tex`). Reading only the odd part would be insufficient if the two signs refer to two different profiles.

## Keeping the same price calculation

The layout in b28:dcpoint (`teams/28/direct-capstone.tex`) uses the four horizontal transforms of one family. To use only ordinary horizontal points one can take four initial caps at \(\kappa\bar q\). In the normalizer case these are available by right multiplication in the adapted basis. Moving the units to the other side of \(\kappa\) can move the required direction out of its coset. Thus the corrected profile uses \(\langle\gamma,q b\rangle\) and \(b\) near \(\bar\kappa\). The local products still sum to \(\operatorname{Re}h\). For degree changes their sum is \(\langle b,\bar\kappa\rangle\) at every phase, even with state-dependent phase measures.

The corresponding price argument rounds \(\bar a_E q u\bar q\) separately for each \(q\) and cell, using the old list at a single level. The fiber estimate is unchanged. One must keep nonnegative charges before averaging them over \(q\). A bound on the signed price after subtraction would not permit the counting estimate. This is b27z:menu (`teams/27/point-finite.tex`).

The four initial caps also allow the centered horizontal expression to be averaged over the cap choice on each common calibration piece. Thus one can avoid a separate angular moment test, provided the horizontal observations coincide across the four products. The final determinant uses the same three by three block, the same right column and the same orientation on its last row. Only the signed mean of the three ordered tape coordinates has to be small. Each cap still carries its own tape rank, and their average real matrix suffices. The two signs for one cap must use the same section.

The single-circle case is a genuine caveat for this route. A two-dimensional orbit inside one coset cannot contain four orthogonal centers. b20b:group (`teams/20/bridge.tex`) excludes that case given a weak prime-window estimate. b10:ablocks (`teams/10/analytic.tex`) gives such an estimate under its hypotheses. The finite arithmetic argument does not itself build those prime windows or the four cap systems.
