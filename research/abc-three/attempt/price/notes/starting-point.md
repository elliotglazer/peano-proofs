# Three exponentiations for rational abc, working record

17 December 2026 UTC. These notes separate established finite estimates from attempts at a new obstruction. The benchmark here is the maximum form
\[
 c^{N-1}\le \max\{T_3(u)^{N-1},\operatorname{rad}(abc)^N\},
 \qquad T_{i+1}(t)=2^{T_i(t)},\quad T_0(t)=t
\]
for \(N\ge2\), coprime positive integers \(a,b\), and \(c=a+b\). The target dependence is \(u=O(N)\), with comparison to the \(12(N-2)+90\) multiplicative budget in the [Alpöge implementation map](../../../../abc/notes/alpoge-criterion.md). That map records a different prime criterion without proving it. The analysis here uses only the displayed finite lemmas of the two preceding rational articles. There is no three-level claim in this record.

## T3-P01. Pinned inputs and status

| Item | SHA-256 |
|---|---|
| [R29, released article](../../../../../releases/v1.25.0/abc.tex) | `7b2fff0ef3c37731635c62eda8ab6ea8688be4722cc173e1d957c81d7e186bd0` |
| [Four-level assembly 01](../../../four/abc4.tex) | `6e5fc63fa698171eb2dd30896ecce8964e836ea4ac1319ba7927c9d131c3cfcf` |
| [Four-level scale derivation](../../../four/four-level.md) | `25e646b6e22a33a25bebd458fb339ba924ce819b88e8fdd3701e159bce4e8a9e` |
| [Alpöge map](../../../../abc/notes/alpoge-criterion.md) | `2e1e1160a4c4ccf0c4cf7325cd00c59d0c472df85645a00b7da407ef01a99d96` |
| [Polarization](../../../four/modules/polar.tex) | `b709d76354185884f442ecd2b0a1088e7cb6d3eda6d02653169dbcb4ec02add9` |
| [Transport](../../../four/modules/transport.tex) | `30ebe6d8529215cee0fdbe00ba3b007138b786830efd49e35e95f55875877d8f` |
| [Prices](../../../four/modules/tensor.tex) | `5511c3a957a4ad453d96f00637b19272c952b4d14ca93857776e559cb827072d` |
| [Four-site test](../../../four/modules/test.tex) | `711b0f72a40259fedfdda2379b11ce75d08f4889dd62949811f3f706150b0c49` |
| [Prime lemma](../modules/primes.tex) | `93166deabd1f5554d57018d7a7d65c4f0e4e861fd8cc93d4010e74b6a056ec2b` |

R29 proves a five-level maximum with \(u=10^7 N\). The four-level work changes the contact count and polarization, giving the maximum with \(u=168N+590\). In the latter the required Witt length is \(s=2^{4N}\), the derivative-ideal multiplier bound is \(L=2^{s^2}\), and \(\log L\) fits a polynomial budget in \(s\). Making \(\log\log c\) at least a polynomial in \(s\) is affordable for the proposed three-level result. Making it bigger than \(L\) already costs another exponential. These statements concern the asymptotic scales as \(N\) varies in the proof and require no computation of enormous numerical values.

## T3-P02. The loss in the four-level method

Keep the notation of the four-level text. A common integer bound for the weight of a channel polynomial is \(s q P\), where \(P=p^{s-1}\) at an arbitrarily large prime, and
\[
  \gamma=10^{-4}/(4 C_*),\quad q=\lfloor T/(\gamma n)\rfloor,
  \quad C_*=L^{30}+4,\quad \rho=\zeta=L^{-50}.
\]
The capped-degree argument gives tolerance of \(\beta n\) arbitrary channels with \(\beta=10^{-13}/s^2\). The remaining channels require jet aperture \(a'=\beta\rho\gamma/4\). Thus the ratio of packet costs is charged through
\[
 \log C_{\rm dim}=\tbinom{s+2}3\log(8s^2/a')\le110s^3\log L.
\]
This step accommodates large \(L\). The target change of coordinates costs at most
\[
 C_s \gamma^{-1} e^{L_+/32} T\,(L_++2L_b+20r_0 H/k).
\]
In this notation \(H\) is the height in the obstruction, \(H=(L^{30}+1)\log c\) in the application. To use this estimate one makes \(k\) exponentially large in the mask scale. For example the four-level values are \(k=2^{RB}\), \(R=2^{80}s^6, B=2^{24} R^6\). The radix construction then has on the order of \(k\) digits even for one coordinate of log height comparable to \(\log c\). It uses \(Q=k^2,n=k^{20}, X=nB\) and \(H>2^{X^2}\). A large \(n\) occurs in the last condition because \(m=\lceil e^{100X}\rceil\) tensor words are used, and the proof charges the helper height \(m-1\) times. Merely choosing smaller constants at the same rates retains all these exponentiations.

In the new calculation we test \(R=2^{140}s^{20}, B=2^{24} R^6, k=3^{RB}, Q=2^6s^2,n=Q^{60},X=nB\). Here \(\log_2 X=1224+960N\), giving \(H>2^{X^2}\) already from \(c>T_3(2100N+4000)\). Indeed \(2^{2100N+4000}> X^2+1\) and \(\log 2>1/2\). The room for the logarithm of the ordinary matrix ratio is \(6QRB\), much larger than the old individual-channel allowance of one, but still much smaller than \(e_{\rm gap} nB/(4R_0)\) by the geometry estimates. Here \(R_0=2^{80}s^6\) is retained from the four-level geometry, independently of the new larger \(R\) used to select \(B\). Thus \(e_{\rm gap}^{-1}\le 2^{18}R_0^4\), and \(6\cdot4\cdot 2^{18} Q R R_0^5<n\) for \(s\ge256\). In fact the left side is at most \(2^{569}s^{52}\) and \(n=2^{360}s^{120}\). The preliminary version used \(R^6\) instead of \(R R_0^5\) in this last inequality, which made it false. Retaining the actual geometric constants fixes the comparison. This checks the sizes only. A transport realizing the new scale is needed.

## T3-P03. Encoding, congruences, and an information test

Write each integer entry as \(v=z_v^k+\epsilon_v\), with target \(z_v\) the real root and \(\epsilon_v=0\). At a prime \(\ell\equiv2\pmod3\) prime to the nonzero entries, all successive cubic roots of units have unique lifts. At one unramified degree-one place over \(\ell\), take rational lifts \(r_{\ell,v}\) and use the small integer record \(\widehat v\) in the helper with \(\epsilon_{\ell,v}=\widehat v-r_{\ell,v}^k\). Congruence at that place follows. Weight lost at a single place is at most the field degree in the denominator, here \(k^Q<e^{X/10}\). The prime lemma proves abundance without a nonuniform distribution assertion. At certificate primes all reductions are made after passing to an unbounded family splitting completely. Choosing just one prime at which an unrelated member of the polynomial family vanishes would not suffice.

An alternative of replacing the digits by coefficients of polynomials with large integer entries faces the following exact test. Suppose a fixed polynomial over \(\Q\), with support of size \(l\), has integer values \(v_i\) of absolute value at most \(U\) at all helper labels. Its monomials take integer values of absolute value at most \(V\) there, where \(U,V\ge1\). Choose a basis of the rows of the helper evaluation matrix, then the same number of pivot columns. Invert their minor with all remaining coefficients zero. The resulting polynomial has all coefficients and common denominator, in one integer representation, bounded by \(l!\max(U,V)^l\) by column replacement, and gives all the same helper values by linear dependence. If the target monomial row and value are integral and congruent to their helper versions modulo distinct assigned primes, this polynomial also gives the target value provided the product of those primes exceeds
\[
      l!\max(U,V)^l\left( |v_*| + l\max_{M}|M(z_*)|\right).
\]
Indeed the integer defect after clearing the common denominator is divisible by the product and bounded by the displayed expression. The zero-rank case uses zero polynomial and denominator one. This explains why fixed large coefficients alone can lose their apparent flexibility when many congruences are required. It is only a test under the stated support and value bounds.
