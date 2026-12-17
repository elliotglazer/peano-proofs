# Independent check of the shorter slot count and revised obstruction scales

17 December 2026 UTC. This assessment concerns the [WT-Q01–05 calculations](wt-stronger.md), read at SHA-256 `17786fe07327870d2b69e43f4a41cf0cca88acf1e247d5618d1261145cc18bf6`, and [the R29 assembly](../../abc/drafts/assembled-02/abc.tex) at `7b2fff0ef3c37731635c62eda8ab6ea8688be4722cc173e1d957c81d7e186bd0`. I use the proof of R29 with specific changes below. These separate research calculations leave the R29 statement intact. The strongest numerical variant tested here is
\[
             c^{N-1}\le \max\{T_5(4N+\lceil\log_2N\rceil+29)^{N-1},
                                      \operatorname{rad}(abc)^N\}.
\]
As in R29, \(T_j(X)\) is a tower of \(j\) twos over the integer \(X\). The ceiling in this display can be taken by the least natural \(h\) with \(2^h\ge N\).

## QS-01. Slot count

Use \(u=4N,\ s=2^u,\ E=s,\ \tau=600s^2,\ i=\tau/6,\ \Delta=67\tau/25\) and \(D=\lceil\tau(\log s+7/4)\rceil,\ A=D+\Delta/2\). Thus \(u\ge8\) and \(A\) is an integer because \(50\mid\tau\). One has \(D/\tau\le 0.7u+7/4+1/\tau<u\) and \(A\le720us^2\le s^4\) by \(u=8\) and doubling \(s\). The use of a real ceiling involves only the comparison of fixed arithmetic names of §2. If desired take a rational upper approximation to \(\log s\) within \(1/(2\tau)\) before taking this ceiling. This adds at most \(1/\tau\) to the subsequent inequalities, strictly within their margins.

For \(P=p^{s-1}\), \(t=\tau P\), \(r=1-1/t\), the product distribution of WT-Q02 is rational and finite. The geometric series at one slot, of exponent probability ratio \(q_j=r^{jw_j}\), has \((1-q_j)\sum_{h=0}^{R-1} hq_j^h+Rq_j^R=q_j(1-q_j^R)/(1-q_j)\). This gives the claimed lower bound on the mean even with the terminal atom, since the two losses are bounded respectively by \(2P\) and \(2t^2/R<1\). In the tail argument, when \(g-Y\ge0\), the conditional probability is either zero or \(r^{w_1(\lfloor (g-Y)/w_1\rfloor+1)}\), hence it is at most \(r^{g-Y}\). The same inequality for \(g-Y<0\) needs no floor. Each other weighted exponential moment is bounded by \(j/(j-1)\) after including the terminal atom, by the finite sum in WT-Q02. Their product is \(s-1\). This verifies the tail including a possible equality at the cutoff. The geometric distributions provide weights only. They need no equidistribution of images of substitutions.

In the count of exponent positions, the first violation in a particular mark system has at most \(((D+i)P-W)_+\) compatible base completions. The elementary identity
\[
 \mathbb E(b-W)_+= b-\mu+\sum_{h\ge0}\Pr(W>b+h)
\]
holds for the integer \(b=(D+i)P\). After substitution of an \(e\)-th power, one must have ordinary weighted degree \(e(b+h)\) in that variable for some integer \(h\ge0\). Thus for a fixed pair of positive lists and a given \(h\) the base exponent is forced, and so is its complement in the second variable. Its failure requires \(W>DP+e(iP+h)\) strictly. This proves the claimed bound with the geometric tail summed in steps of \(e\), including step \(1\) above. Earlier discards make this count applicable even though the other systems constrain the same coefficients. The energy argument is still triangular for the original coefficient unknowns under all systems.

The numerical checks on the strict margin are small. With \(S_7(x)=\sum_{j=0}^7 x^j/j!\), direct summation gives
\[
\begin{aligned}
 S_7(11/10)&=50468973547/16800000000>3,\\
 (174/1000)S_7(7/4)&=1967716033/1966080000>1,\\
 S_7(1/6)^{-1}+S_7(47/25)^{-1}&=3727666798437289816808/3730706923595745761341<1,\\
 S_7(7/10)&=14499008339/7200000000>2,\\
 S_7(69/100)+2(69/100)^8/8!&=6379893448507462607/3200000000000000000<2 .
\end{aligned}
\]
The harmonic correction \( (s-1)/(2s)+7/6-\log 3>0.56\) already at \(s=256\) uses the exact first two differences. Thus the discarded excess compared to the two base exponents, in units of \(t\), is at most
\[
 \frac{169}{100}+\frac5\tau+
                  3\frac{174}{1000}\left(\frac{188}{100}+\frac6t\right)
 < 2.672 <\frac{\Delta}{\tau}.
\]
Here the extra \(1/\tau\) covers the optional rational choice of \(D\). This gives the strict weighted excess needed in the proof of §10.1.

## QS-02. Elimination and gluing

The loss in §10.2 through weights \(3sP\) and \(P\) is at most \((2E+s)(3s+1)P\). This yields \(b_e=\max(0,(e-1)D-(2E+s)(3s+1))\), including the case \(e=1\). No assumed lower bound on an additional accuracy parameter is needed. §§10.3–6 involve the total degree \(2AP\), the number of slots and the prime threshold. They are independent of the separate-degree upper bound of the old proposition. In particular with \(m=2(s-1)\) the final degree factor is at most
\[
 (m+4)2A[m(2A+1)]^m\le(6s^5)^{2s+1}\le2^{12su}=L.
\]
Indeed \((2+1/s)(5+3/u)\le (2+1/256)(5+3/8)<12\). The old larger degree from the successive last-slot eliminations still occurs only in the unrestricted threshold on \(p\). Multiplying by a power of \(x_2^P\) to reach degree \(L\) is permitted for each polynomial.

The proof of §11.1 loses at most \(6/E\) before multiplying by \(D\), exactly as at R29. The loss in the new \(b_\nu\) is at most \(3(2E+s)(3s+1)<0.047\tau\), since \(\sum w_{g_\nu}\le3\). Now \(6D/E\le24N\tau/s\le0.4\tau/N\). The last inequality is \(24N^2\le0.4\cdot 16^N\), true at two and preserved by the ratio bound \((1+1/N)^2\le9/4\). Consequently after the loss and the extra \(\Delta\) the margin in units of \(\tau\) is at least
\[
       4(0.69)+(1.75-0.4)/N-0.047-2.68>0.03 .
\]
The two variable degrees in each term, with the two increment weights restored, sum to \((2D+\Delta)P\) and individually exceed \(DP\). This follows term by term from the two directional exclusions before addition, even if the complementary degrees vary across the polynomial. If \(d_j\) are the restored degrees, the two costs \(d_j(kw_{x_j}+2)\) have sum at most \(kP(D\sum w_{x_j}+\Delta)+4AP\). Only one \(\Delta\) appears since \(w_{x_j}\le1\). The margin just proved allows \(k(D_d-1)P\) for every term. The bound on the energy remains \(2AsP\). This proves the precise replacement needed in §11.3 and explains why using separate maxima for the two degrees would be invalid here.

All later substitutions keep the same coefficient inequalities. In particular \(s^{20}<L,\ 2^{6E}s<L\), since \(20u,6s+u<12su\). Thus \(12E^2 A\le12s^6<L,\ 2A(2E+1)<L,\ D_d\le3D\le3A\). These give the same digit counts, complementary Bézout estimates and bounds for lifting the groups as in §§11.1–2 and 12.3. No change is needed in the proof of independence of the short rows or of the split according to the degree in \(\theta_0\). In §12.1 use \(D_0\le L^2+3A<L^3\) and the same \(\delta=1/4,\ C=L^{30},\ \rho=\zeta=L^{-50}\). In particular \(3\rho D_0+(C+1)\zeta+2/k<1/8\), and \(2\rho C<1/8\). Hence the ordering at infinity, the factor \(1-3\rho\), the size of both Taylor blocks and the helper accuracy do not require any earlier larger degree factor.

## QS-03. Exact footprint of the two large constants

At \(L=2^{12su}\) choose \(R=M_{\rm thr}=L^{500}\) and \(B=L^{10^6}\). In Lemma 4.2 replace the entries \(C_{\rm dim},(2U_s)^s\) by the least positive integers \(h\) with \(2^h\) at least the respective entries. This keeps the whole threshold list rational and implies the proposed logarithmic inequalities since \(\log 2<1\). To verify even this version of the list observe
\[
\begin{aligned}
  \gamma^{-1}&\le L^{40},&a^{-1}&\le L^{91},&
  \beta^{-1}&\le L^{100},\\
 \lambda^{-1}&\le L,&\kappa&\le L^{101},&
 C_{\rm mask}&\le L^{200}.
\end{aligned}
\]
These follow from \(C_*=L^{30}+4,\ L_0=4s^2,\ W_0\le s^3\), the formulas of §4 and the minimal grid power. Thus \(\log_2 C_{\rm dim}\le110s^3\log_2 L< R-1\). Also \(2U_s=6s^3 2^s\le2^{2s}\) by \(3+3u\le s\), so \(s\log_2(2U_s)\le2s^2<R-1\). The unlogged entry \(2160sL_0U_s\) is below \(L^3\). In particular \(C_s,U_s\le R\) still hold. All other entries are unchanged and \(B>R^{1000}\).

The following account covers the uses of both entries in §§5–9.

* The numerical dimension ratio \(d_V/b\) of §5 remains bounded by \(C_{\rm dim}\). In §6.3 the effect of altered rows at the simulation prime costs \(C_{\rm dim} b_{\rm sim}/\nu\). Since \(\nu\ge qe^{-X}/2,\ b_{\rm sim}\le2\gamma nq e^{-10X}\), the bound is now \(4ne^{R-9X}<e^{-8X}\). Indeed \(X=nB>100RB\), giving \(\log(4n)+R<X\). This is the only unlogged dimension charge. The uses in the error and reconstruction proof of §8 charge at most \(G_0\log C_{\rm dim}\) or \(s_A\log C_{\rm dim}\) per channel. In §9 the bounds \(2R^2+4R,\ R^4\) for the corresponding left sides are preserved.
* In §6.4 the flanking products in a word and its inverse cost \((2U_s)^s\) in \(\xi_L\). Their occurrence in the expansion-path bound of §9 is consequently at most
\[
 \begin{aligned}
 U_s(2+8W_0/a)(2+24s)+24s^3L_0U_s(2U_s)^s+4s^3
             \le R^{10}e^R\le e^{2R}.
 \end{aligned}
\]
This coefficient is multiplied by \(e^{-2Y}\) where \(Y=L_*/(64s)\) ranges from \(B/(128R^2)\) to \(X/100\). The other term is at most \(R^{10}Xe^{-X}\) from the skeleton with its \(\eta=e^{-X}\) floor. Since \(Y\ge2R+1\) and \(X-Y-10\log R-\log X\ge1\), the sum is at most \(2e^{-1}e^{-Y}<e^{-Y}\). The proof of the geometric bound on the decreasing exponentials still has ratio at most \(1/2\). In the later repair bounds, each elementary mask has size controlled by direct multiplication through at most \(U_s\le R\) moves. One bounds the conjugated offset there from the resulting mask and its inverse in log size. There is no further charge of the flanking product.

In these steps the packet and expansion lengths still refer to their actual dimensions. The replacement modifies two sufficient inequalities only. The denominator and row height bounds, powers of the interpolation lengths, numbers of helpers and their common residue test at an unbounded prime are unchanged. No new dependence on \(p\) enters.

## QS-04. Exponent arithmetic and scope

With \(k=2^{B^5}, Q=k^2, n=k^{20}, X=nB\), all inequalities \(k>2^{B^4}, k>L^{1000}, n>k\) hold and \(Q^2\mid n\). Put \(v=4N+\lceil\log_2N\rceil+29\). Then
\[
 6\log_2 B=288\cdot10^6 N\,2^{4N}<2^v=T_1(v).
\]
So \(B^6<T_2(v)\) and \(X^3=B^3\,2^{60B^5}<2^{B^6}<T_3(v)\), the middle inequality using \(60+3\log_2 B/B^5<B\). Since \(X^3\) is integral, \(2^{X^3}\le T_4(v)/2 <\log T_5(v)\). A violation of the proposed bound therefore gives both the complete §11 height assumption and the §4 assumption at height \((C+1)\log c_0\). With \(L=2^{s^2}\) one may instead take \(v=8N+23\), since \(6\cdot10^6s^2<2^{8N+23}\). Keeping both original obstruction thresholds and \(B=2^{s^{20}}\) also works with \(v=80N+3\), by \(6s^{20}<2^{80N+3}\).

I found no unaddressed occurrence of the old slot count, the previous separate-degree bound, or the full unlogged threshold constants in the proof consuming WT-Q. This supplies an internal calculation for a possible later supplement, still with five exponentiations. It does not supply the different prime-vanishing criterion needed for the three-level estimate in the alternate source.
