# PAL-04 · Explicit simultaneous constants for the two tangents

17 December 2026 UTC. These are independent bounds for [the argument in the working notes](../../../phase-root/log/notes/tangents.md), using the integer cost [pal:cost](../powers.tex). A subsequent full assembly can choose other constants. This note concerns the slope proof on unit phases with \(L=1\). It needs no regularity under a limit. All averages below are on finite lists with finite rational weights, and the extension to arbitrary units follows by rational approximation when needed for entries. No continuity of the stepwise cost is assumed.

Use the geometric intervals and sampling estimate [prl:shift](../../../phase-root/log/drafts/01-intervals.tex). Write \(c=2^{-d}\), \(a=1-2c\), \(b_i=x_i+\mathrm i y_i\),
\(u_i=|b_i-c|^2-(1-c)^2\). For degree one, the sum of \(\min(|b_i|,|1-b_i|)\) is at most eight by the sampling-without-replacement calculation. The strengthened disk positive parts are bounded by three times these distances, and both tangent costs by the distances themselves, so take the base constants \(K_1=1,C_1=64\).

For \(d\ge2\) put \(K=K_{d-1}\), \(C=C_{d-1}\), and set
\[
 K_U=64K,\qquad M=2^{10}Kc^{-2},\qquad
 \sigma=c/(32M),\qquad K_d=\sigma^{-1},\qquad
 C_d=2^{25}c^{-4}\sigma^{-4}C .
\]
We will bound each of the three sums
\[
 \sum_i (u_i+c^2 y_i^2)_+,\qquad
 \sum_i\Psi_d((|y_i|-K_d(1-x_i))_+),\qquad
 \sum_i\Psi_d((|y_i|-K_d(x_i+a)_+)_+)
\]
by \(C_d\). The stepwise cost need not be monotone. When changing a cutoff or passing to any smaller argument, charge a factor of two by pal:cost. Grouping \(L\)-site bundles into one site can be done in advance when the conclusion concerns the average squared imaginary part of the actual product, by mixing the phase law. A tangent estimate on the resulting conditional means is a separate assertion.

For each later index \(j\) use \(H\) with its law there, \(F_H=F(H)\), \(v_i\) the earlier mean on the complement of the derivative \(\overline{F(H)}F(H\cup A)\overline{F(A)}\), and \(\eta_i=\eta_{ij}\). Thus for fixed \(j\) we have
\[
 |\mathbb E F_H v_i-b_j\overline b_i|\le\eta_i,\quad
 \sum_{i<j}\eta_i\le10/3,\quad
 \sum_{i<j} (|b_j||b_i-2c|-a)_+\le C+4.
\]
The last inequality uses the prior degree's disk estimate on the derivative and \(2a\ge1\). Splitting overshoots by the sign of \(y_i\) and using the last index in each part gives \(\sum_i O_i\le8C\), \(O_i=(-a-x_i)_+\), exactly as in prl:intervals. We stress a useful counting consequence. With \(s_i=|b_i|^2\),
\[
 T_{ij}=s_j|b_i-2c|^2-a^2,\qquad
 T_{ii}=(a+u_i)^2-a^2+4c^2y_i^2 .
\]
If \(T_{ii}\ge2b\) at a list of indices, \(0<b\le1\), bin their \(s_i\) at widths \(b/4\). Each class contains at most \(1+3(C+4)/b\le5C/b\) such indices, since all earlier members have \(T_{ij}\ge b\) against its last \(j\), while \((T_{ij})_+\le3(|b_j||b_i-2c|-a)_+\). Thus the count is at most \(25C/b^2\).

## Upper endpoint

For \(X_i=1-x_i\), \(D=\mathbb E(1-\Re v_i)\), put
\(\rho_i=(|\operatorname{Im}v_i|-K(1-\Re v_i))_+\).
The shift comparison for \(F_H(1-v_i)\) yields
\[
 |1-\mathbb E v_i-(1-\bar b_i)|
 \le 2\sqrt{X_jD}+2\sqrt{X_jX_i}+\eta_i .
\]
In particular \(D\le4X_i+6X_j+2\eta_i\), using
\(2\sqrt{X_jD}\le D/2+2X_j\).
Taking imaginary parts and bounding the same two root terms by sums gives
\[
 |y_i|\le(K+1)D+X_i+2X_j+\eta_i+\mathbb E\rho_i .
\]
Group \(X_i>0\) by dyadic bins, and let \(j\) be last in each. When \(X_j\le2X_i\), either \(K_U\) or the larger \(K_d\) absorbs the terms involving \(X_i\), leaving a residual bounded by \(5K\eta_i+\mathbb E\rho_i\). At \(X_i=0\) there is no residual. Since the residual is at most one the \(\eta_i\) may be clipped to one. The sum of \(\Psi_{d-1}\) of the residuals in one bin is bounded by
\(1+8(5K)^2(4+4C)\le1601K^2 C\),
using pal:cost for sums and for expectations. The one covers the final index. Since \(|y_i|^2\le2X_i\), the multiplier for changing to \(\Psi_d\) sums to at most \(2+2^{d+2}\) over bins, including the one at \(X_i>1\). Thus either upper slope gives a sum bounded by
\[
 C_U=2^{14}c^{-1}K^2 C .
\]
This part used only the earlier degree. Apply it to the squared phase, which still has unit factors of degree at most \(d\), and denote its upper residual with slope \(K_U\) by \(\zeta_j\).

## Lower endpoint

Write \(X_i=(x_i+a)_+\), \(w=v_i-2c=R+\mathrm i S\), and
\[
 E_i=(|w|^2-a^2+4c^2 S^2)_+,\qquad
 \rho_i=(|S|-K(a-|R|)_+)_+ .
\]
The sum of \(\mathbb E E_i\) is at most \(C\) and the sum of \(\mathbb E\Psi_{d-1}(\rho_i)\) at most \(2C\). Indeed \(\rho_i\) is the maximum of the two prior tangent residuals, so its cost is one of their two costs. If \(x_i,x_j\le0\), use
\[
 D=X_i+X_j+y_i^2+y_j^2+\eta_i+\mathbb E E_i,\qquad
 a-\Re\mathbb E F_H w\le D-\mathbb E E_i
\]
from \(x_j(x_i-2c)\ge(a-X_j)(1-X_i)\). Consequently
\[
 \mathbb E|w-a\overline{F_H}|^2+4c^2\mathbb E S^2\le2D,\qquad
 \mathbb E(\operatorname{Im}F_H)^2\le5c^{-2}D.
\]
Indeed \(2a^{-2}(2+1/(2c^2))\le5c^{-2}\).
The integral of \((a^2-|w|^2)_+\) is at most
\(\mathbb E E_i+2a(a-\Re\mathbb E F_Hw)\le2D\)
by comparison with the nonnegative squared residual. It follows that
\(\mathbb E(a-|R|)_+\le(2D+\mathbb E S^2)/a\le2c^{-2}D\).
By Cauchy–Schwarz
\[
 \left|\mathbb E R\operatorname{Im}F_H
        -\tfrac a2\operatorname{Im}\mathbb E F_H^2\right|
       \le4c^{-1}D .
\]
The upper tangent on the square bounds
\(|\operatorname{Im}\mathbb E F_H^2|\le2K_U\mathbb E(\operatorname{Im}F_H)^2+\zeta_j\).
Using also \(\mathbb E|S|\le2Kc^{-2}D+\mathbb E\rho_i\), expand
\(\operatorname{Im}[b_j(\overline b_i-2c)]=a y_i-y_j+y_j(X_i-O_i)-y_i(X_j-O_j)\).
This proves
\[
      |a y_i-y_j|\le MD+\mathbb E\rho_i+\zeta_j+O_i+O_j.
\]

Only indices with \(X_i<\sigma|y_i|\) need attention, so \(x_i<0\). Discard any such index with \(O_i\ge\sigma|y_i|\) or \(\zeta_i\ge\sigma|y_i|\), at a total cost at most \(2\sigma^{-2}(8C+C_U)\) by applying pal:cost directly to the residual. When \(|y_i|\ge4\sigma\) we have
\(u_i\ge y_i^2-2X_i\ge y_i^2/2\), so \(T_{ii}\ge8\sigma^2\). The counting bound with \(b=4\sigma^2\) costs at most \(2 C\sigma^{-4}\).

For all remaining indices bin \(|y_i|\) in dyadic intervals subdivided into \(1/c\) equal parts. Nonzero values in one class have ratio at most \(1+c\). Against the last \(j\),
\[
 |a y_i-y_j|\ge c|y_i|,\qquad
 X_i+X_j+y_i^2+y_j^2\le12\sigma|y_i|,\qquad
 \zeta_j+O_i+O_j\le4\sigma|y_i|.
\]
Thus \(|y_i|\le(2M/c)(\eta_i+\mathbb E E_i+\mathbb E\rho_i)\).
For this bin the sum of \(\Psi_{d-1}\) of the lower residuals is bounded by
\(1+18(2M/c)^2(4+C+8C)\le1000 C(M/c)^2\)
using clipping at one and the prior estimates. Summing the multipliers for \(\Psi_d\) costs at most \(2/c^2\). The discarded indices, counted large indices and bin cost together therefore give a lower sum bounded by \(C_L=16 C\sigma^{-4}\).

## Strengthened disk

Take \(\tau=\sigma/8\). At positive summands with \(|y_i|\ge\tau\), the diagonal surplus \(T_{ii}\ge 2c^2\tau^2\). The count bound and the estimate of four on an individual summand cost at most \(100C/(c^4\tau^4)\). Otherwise, at positive summands with \(x_i\ge-a\) and \(|y_i|<\tau\), the distance to a nearer endpoint of \([-a,1]\) is at most \(2y_i^2\) by
\((1-x_i)(x_i+a)<(1+c^2)y_i^2\).
The corresponding tangent residual is at least \(|y_i|/2\). If \(x_i<-a\) the lower tangent residual equals \(|y_i|\). The small summands are at most \(2y_i^2+3O_i\), so their sum costs at most \(8(C_U+C_L)+24C\). This yields the asserted \(C_d\).

The resulting \(K_d\) has binary logarithm \(\sum_{m=2}^d(15+3m)\). The logarithm of \(C_d\) grows as a fixed cubic in \(d\). In the grouping arguments dyadic bins need only reach the largest denominator bit length for nonzero tested inputs. All the positive-part comparisons, the stepwise cost, the finite sums and the squared residuals are rational on Gaussian rational unit data. Conditional means use the normalized derivative with a single occurrence of each surviving original factor. Every denominator in one such average divides the product of the original common denominators times a factorial for counting subsets and another for the size averages. Thus bounded induction need only quantify over the original size and factor bounds as in prl:intervals. Bounds using individual square roots are direct squared comparisons with specified signs.

