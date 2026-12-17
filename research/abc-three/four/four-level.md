# Four exponentiations for rational abc

Research supplement, 17 December 2026 UTC. The proof here uses the [R29 text](../../abc/drafts/assembled-02/abc.tex) at SHA-256 `7b2fff0ef3c37731635c62eda8ab6ea8688be4722cc173e1d957c81d7e186bd0`, the strengthened [polarization lemma](wt-polar.md), and WT-Q01–04 of the [shorter slot count](wt-stronger.md) at SHA-256 `17786fe07327870d2b69e43f4a41cf0cca88acf1e247d5618d1261145cc18bf6`. Section numbers refer to R29. The supplemental statements do not change the archived text.

Let \(T_0(u)=u,\ T_{j+1}(u)=2^{T_j(u)}\). The following result uses only arithmetic proof schemes from those texts.

**Theorem.** If \(a_0,b_0,c_0\) are positive integers with \(a_0+b_0=c_0\), \(\gcd(a_0,b_0)=1\), then for every integer \(N\ge2\)
\[
  c_0^{N-1}\le\max\{T_4(168N+590)^{N-1},\
                          \operatorname{rad}(a_0b_0c_0)^N\}.
\]
Using the original count of §10 throughout gives the same assertion with \(4{,}200{,}000N+590\) instead. The theorem concerns the maximum form. The optimal-constant calculation and the Fermat height application of §13 use only this form and remain valid with the new cutoff.

## FL-01. The independent error fraction

In §§4–6 two costs have quite different effects. The order through which a good channel must preserve the test can be small. Its reciprocal enters the ratio of dimensions, which is charged under a logarithm in §8. The fraction of channels which may be wholly arbitrary enters the exponent of the required leakage and then the cost of transporting a large shift. The strengthened lemma decouples these quantities.

Use the notation of §§4–5 and the probe parameters of §§11–12. Thus \(P=p^{s-1}\), \(c=10^{-4}\), \(L=2^{s^2}\), \(C=L^{30}\), \(C_*=C+4\), \(\rho=\zeta=L^{-50}\). The scalar \(c\) here is the small constant of the polarization argument. The height in the obstruction will be denoted by \(H\), reserving \(H_a=\log c_0\) for the triple. Set
\[
 \gamma=\frac{c}{4C_*},\quad q=\left\lfloor\frac{T}{\gamma n}\right\rfloor,
 \quad \beta=\frac{10^{-13}}{s^2},\qquad a=\frac{\beta\rho\gamma}{4}.
\]
All formulas in §§4–8 depending on \(a,\beta\), including those defining \(C_{\rm dim},\kappa,C_{\rm mask}\), use these values. The equality \(\beta=a/L_0\) is dropped. The replacement for the sufficient threshold list of §4 is given below.

The signed channels and linear extension can be chosen so that each output still has degree at most \(sqP\) in a channel. A term of input degree \(d\le cnqP/2\) gives only output terms of channel weights \(w_j\) satisfying
\[
 \sum_{j=1}^n \min\{w_j,b'P\}\ \ge\
 \min\{d,\Psi\},\qquad
 b'=\lfloor\rho\gamma q\rfloor,\quad
 \Psi=10^{-12}n b'P/s^2 .
\]
Here \(b'\) is an integer degree parameter, separate from the packet dimension \(b\). This is the conclusion used from the strengthened polarization lemma. The extension commutes with translation by the code and preserves constants. Below \(b'\ge10s\) and \(\gamma nq\le T\le2\gamma nq\), so \(C_*TP\le cnqP/2\) and \(\Psi\le\rho TP\).

The only decoder change is the last degree comparison of §5. At a label the difference from the prescribed matrix has only terms of original increment weight \(d>\rho TP\), by the hypothesis on \(G\). After extension to the signed channels these have clipped sum at least \(\Psi\). The central substitutions at the testing masks use the central increments there by the group action, and multiplication by any testing monomial cannot decrease the clipped sum. For extraction in the packet at \(n-\lfloor\beta n\rfloor\) or more channels, with arbitrary remaining extractions, the clipped sum is bounded by
\[
             n a qP+\beta n b'P\le \tfrac32\beta n b'P <\Psi
\]
using \(\rho\gamma q\le2b'\). Thus the same output identities hold, with this \(\beta\). Step-weighted degrees are still bounded by \((s^2+sa)qP\). Arbitrary positions are handled by writing their functionals as sums of full extractions as in §5. The discrepancy argument needs the identities on these whole subspaces for the same decoder at every label.

## FL-02. Sizes used in the contradiction

First take \(s=2^{4N}\) with WT-Q01–04. Alternatively take \(s=2^{10^5N}\) with all the algebra of §§10–12 unchanged apart from the new obstruction parameters and height assumption. In either case \(s\ge256\). Set exactly
\[
       R=2^{80}s^6,\qquad B=2^{24}R^6,\qquad
       k=2^{RB},\qquad Q=k^2,\qquad n=k^{20},\qquad X=nB .
\]
In particular \(Q\) is a power of two and \(Q^2\mid n\). Take \(H>2^{X^2}\), \(H\le T\le2H\) in the obstruction. The estimates below replace §9 for these data. The symbol \(R\) serves as a numerical bound only. For example, \(U_s\) in the transport is allowed to exceed \(R\).

From \(W_0=\binom{s+2}3\le s^3,\ L_0=4s^2,\ r_0=1+1/(8s),\ \lambda=1/(128sW_0),\ \kappa=10^4/\beta\) and the first mask grid point, one has
\[
 24s,\ W_0,\ L_0,\ \beta^{-1},\ \lambda^{-1},\ \kappa,\
 C_{\rm mask},\ c_{\rm geom}^{-1}\ \le R,\qquad
                         c_{\rm geom}=\beta\lambda/10^4.
\]
Here \(c_{\rm geom}\) denotes the constant \(c_0\) of the four-site proof. Indeed \(\kappa=10^{17}s^2,\ C_{\rm mask}\le r_0(\kappa+1)/\lambda\le 4\cdot10^{17}\cdot128s^6\), and \(c_{\rm geom}^{-1}\le10^{17}\cdot128s^6\). For the larger quantities,
\[
 \gamma^{-1}\le L^{40},\quad a^{-1}\le L^{91},\quad
 \log C_{\rm dim}\le 110s^3\log L,\qquad
 \max\{\gamma^{-1},\rho^{-1},\zeta^{-1},a^{-1},C_{\rm dim},
                   U_s,(2U_s)^s,C_s\}\le e^R.
\]
In fact \(4\beta^{-1}<L\), \(C_{\rm dim}=(8s^2/a)^{W_0}\), \(2U_s=6s^3 2^s\le 2^{2s}\), and \(C_s\le2160s L_0 U_s\) by the bound \(1/(\sqrt{r_0}-1)\le24s\). Also \(1/\log r_0\le24s\). These estimates yield \(C_a=2+8W_0/a\le e^{2R}\).

We use
\[
 \frac{B}{2R}\le L_-\le L_+\le RB,\quad
 100RB<X,\quad H>e^{10000X},\quad X^{100}<e^{X/2}.
\]
These follow from the formulas and \(\log X\le\sqrt X\) in this range. In particular \(H^{1/10}> e^{1000X}\), and the constants measured by \(e^R\) will be small compared to the exponentials in \(X\).

## FL-03. Four sites and the two cuts

Take the four-site geometry of §8 with \(\lambda_h=1/100\), \(G_0=2C_{\rm mask}\), \(J=1000\), \(t=c_{\rm geom}/(100(J+C_{\rm mask}+5))\). Its geometric estimates are unchanged. In particular
\[
 \max(s_A,w,|MT_0|)\le4R,\qquad t^{-1}\le200R^2,\qquad
 e_{\rm gap}^{-1}\le6t^{-2}\le2^{18}R^4.
\]
The packet size bounds on the two alphabets follow from \(s^2\log3\le B/2\). For the cost of an insertion the original formula gives \(\alpha_0^{-1}=2+80/\zeta\le82e^R\). Hence
\[
  L_c=1+w\log\!\left(\frac3{2^{\alpha_0}-1}\right)
          \le1+4R\log(246e^R/\log2)\le9R^2 .
\]
In the rank estimate, \(\beta\lambda B/4\ge B/(4R^2)>\log4\) and
\[
 G_0\log C_{\rm dim}+|MT_0|\le2R^2+4R<19c_{\rm geom}B .
\]
The last inequality in §8 follows from
\[
 L_c+|MT_0|+s_A\log C_{\rm dim}+(2w+e_{\rm gap})\log2
                  \le16R^2 <85 e_{\rm gap} B .
\]
Indeed \(B=2^{24}R^6\) suffices even with \(e_{\rm gap}^{-1}=2^{18}R^4\). The two smaller requirements \(e^X\ge\max(w,\zeta^{-1})\) and \(H\ge e^{150X}\) hold as well. These checks include the cost of testing all exceptional patterns and all simulation labels in one array. No dimension depending on the large certificate prime enters these comparisons.


## FL-04. Interpolation and growth of masks

The comparison of the floor of \(q\) with \(T/(\gamma n)\) gives
\[
 H/(2\gamma n)\le q\le2e^R H,\qquad
                 \gamma nq\le T\le2\gamma nq .
\]
Indeed \(H/n>2\). Thus \(b'\ge \rho H/(2n)-1\ge10s\). With \(f\le Q\le n\) the signed sums cost at most \(\log n\le\min(H/k,e^{-390X}H)\) beyond the largest coordinate log-plus size. This proves the center bounds in §5. The congruences are retained by addition.

Use all three expansion paths and the repair prescription of §6, with the same skeleton, buffer and end points. They obey
\[
 L_{\rm sk}\le2e^{-388X}H\le L_b/2,\quad
 L_b\le2e^{-300X}H<10H/k,\quad L_{\rm end}\le10r_0 H/k .
\]
Here \(L_+<e^{-388X}H\) and \(L_b,H/k\ge H^{9/10}\) by FL-02. The middle term of the interpolation scale \(\sigma_L\) is at least \(e^{-RB/32}/\sqrt{20H}>H^{-2/3}\). Including the repair scale gives the uniform range
\[
 H^{-2/3}\le\sigma\le 2e^{-B/(64R)}+e^{-X}
         \le e^{-2R}\le\min(1/4,a/(2W_0)),\qquad
 q\sigma\ge H^{1/3}/(2n)>W_0.
\]
Thus \(m\nu\le 3L_0q/\sigma\le6Re^R H^{5/3}<H^3\), with \(m,\nu\) the node parameters. Every simulation prime satisfies \(\log\ell\ge e^{-400X}H>H^{9/10}\), so \(\ell>H^3\). On corrected blocks \(\nu\ge qe^{-X}/2\) and \(b_{\rm sim}\le2\gamma nq e^{-10X}\), whence
\[
             C_{\rm dim} b_{\rm sim}/\nu
                  \le 4e^Rne^{-9X}<e^{-8X}.
\]
This controls the unlogged dimension cost in the transport. Also \(b_{\rm sim}\ge1\).

For \(c'\ge1/(32s)\), we have \(c'(r_0-1)L_*\ge B/(512s^2R)>\log 2\) for either starting value \(L_*\). Decreasing exponentials in the path sum therefore cost at most twice their initial term. The numerical coefficient of the first term \(e^{-L_*/(32s)}\) in §9 is now at most
\[
 U_s C_a(2+24s)+24s^3L_0 U_s(2U_s)^s+4s^3\le e^{5R}.
\]
There are at most \(500RX\) steps each way in the skeleton because \(L_{\rm end}/L_{\rm sk}\le e^{500X}\). Hence the contribution from the added \(e^{-X}\) floor is at most \(500RXU_s C_a e^{-X}\le e^{5R}Xe^{-X}\). With \(Y=L_* /(64s)\) one has \(B/(128R^2)\le Y\le X/100\), so the full estimate is
\[
           e^{5R}(e^{-2Y}+Xe^{-X})\le e^{-Y}.
\]
The step height of §6 uses \(m\le3L_0 e^{L'/16}\) at grid position \(L'\), giving \(\log(2+m+\lceil e^{r_0 L'}\rceil)\le3L'\). Its summation still gives \(C_s e^{L_*/32}q L_{\rm fin}\).

## FL-05. Repairs and simultaneous heights

Measure each mask \(u\) by \(d(u)\), the log of its maximum absolute entry including the diagonal. As in §9,
\[
 d(uv)\le d(u)+d(v)+\log(s+1),\qquad
 d(u^{-1})\le R^2(1+d(u)).
\]
A reduced block starts with log-plus sizes at most \(s\log\ell\le s e^{-399X}H\) in the mask and its shift. Its node indices are below \(3L_0e^{2X}\). The endpoint masks cost at most \(sL_{\rm sk}\) plus the size and addition charge for the central translation of log-plus size at most \(e^{-389X}H\). Thus the reduced masks \(u,v\) to be joined at any edge obey \(d(u),d(v)\le R^3 e^{-388X}H\le F=e^{-380X}H\). This is before buffering.

For \(u^{-1}v\) and every elementary shift arising from it, the log-plus size is at most \(R^3F\), including shifts by \(\ell\). The path through at most \(U_s\le e^R\) elementary moves therefore gives \(d(u_0)\le e^{2R}F\) and \(d(u_0^{-1})\le e^{3R}F\) at every intermediate mask. With the same node-index bound, all conjugated offsets and intermediate data have log size at most \(e^{5R}F\le e^{-370X}H\le L_b/2\). The claimed buffer boundary cost follows as in §6.

In the notation \(N_1,N_2\) of §6, \(N_1\le1000RXU_s,\ N_2\le N_1+1\), so \(N_1+N_2U_s\le e^{4R}X\). All four paths, the two buffer matchings, the central shift and repairs now cost at most
\[
        4 e^{-(\kappa+1)B}+e^{8R}Xe^{-X}\le e^{-\kappa B}
\]
in leakage after the common initial path. Indeed \(L_b,H/k\ge H^{9/10}\), \(C_a\le e^{2R}\) and \(\kappa B\le RB<X/100\). The common initial path still costs at most \(e^{-\lambda B}\).

Each path has at most \(2R\log H\) steps with \(\sum_{L'<L_{\rm fin}}L'\le8sL_{\rm fin}\). The log length per step is bounded by \(W_0(1+r_0)L'+2s^2\log3+3\log H\). The three products, buffer and single repair repetition give
\[
        \log D_{\rm tr}\le R^{10}(H/k+L_b+L_++\log^2 H)\le H .
\]
Here \(D_{\rm tr}\) denotes the transport length. This sum has no factor \(U_s\). For each step the same indices and repetition length are used on every elementary move. For the last inequality use \(k=2^{RB}, L_b/H\le2e^{-300X}, L_+/H\le RB/H\) and \(\log^2 H\le\sqrt H\).

Take heights in units of \(h=TH\). The prefactor \(C_s e^{L_+/32}/\gamma\le e^{2R+RB/32}\) is at most both \(\sqrt{k}\) and \(e^X\). The target cost is therefore bounded by
\[
      \sqrt{k}\left(\frac{L_++2L_b}H+\frac{20r_0}k\right)
             \le e^{-R}/4\le\zeta/4.
\]
For example \(20r_0/\sqrt k\le e^{-R}/8\) and \(e^X(RB/H+4e^{-300X})\le e^{-R}/8\). In the repaired blocks \(\log(2+m+S)\le2 e^{-370X}H\) for the maximum shift magnitude \(S\), and \(m\nu\le3L_0qe^X\). The joint height per corrected layer in §6 is at most \(R^5 q e^{-369X}H\), using also \(b_{\rm sim}\le2\gamma nq e^{-10X}\). Summation over \(e^{4R}X\) possible layers per channel and \(nq\le T/\gamma\le e^R T\) gives a contribution at most \(e^{8R}Xe^{-369X}\) in units of \(h\). Thus the full joint cost for the helpers is at most
\[
             e^X(L_++2L_b)/H+e^{8R}Xe^{-369X}\le e^{-200X}.
\]
The proof of §6 takes a maximum over the helpers at each place at each layer, so summing the number of simulated labels would overcharge this estimate.

## FL-06. From the conditional obstruction to the cutoff

For \(v=590+42\log_2 s\), an integer in either choice of \(s\), one has
\[
  64 RB=2^v,\qquad
  X^3=B^3 2^{60RB}<2^{64RB}=T_2(v).
\]
A violation above \(T_4(v)\) would consequently give
\[
         H_a=\log c_0>(\log2)T_3(v)>2^{X^3}.
\]
Indeed \(X^3\) and \(T_2(v)\) are integers and \(2^{X^3}\le T_3(v)/2\). Also \(k>L^{1000}\). Set \(H=(C+1)H_a,\ T=\lceil H\rceil\). Then \(H>2^{X^2}\) and \(H\le T\le2H\).

The rest of the proof of §12 uses only \(k>L^{1000}\), \(Q=k^2,\ n=k^{20}\), \(X=nB\), the height just obtained, \(s^{20}<L,\ 2^{6E}s<L\), and the established bounds on the auxiliary polynomial. In particular \(D_0\le L^2+3A<L^3\), \(2\rho C<1/8\), \(3\rho D_0+(C+1)\zeta+2/k<1/8\), and \(e^{-10X}<\rho/4\). The same \(S_1\) is the distinguished matrix at infinity and \(S_2\) gives the saving at the finite places. All target and helper data are fixed before choosing a certificate prime. Its allowed lower bound plays no role in \(H\). The reduction scales in FL-02–05 and the decoder of FL-01 now give the contradiction of §8.

For the first choice of \(s\), the [independent computation](obstruction-scales.md) QS-01–02 details the changes to the directional degree count of §10 and to the use of the restored two-variable degrees in §11. Take \(L=2^{s^2}\) here, which dominates \(2^{12s\log_2s}\) since \(s\ge256\). In particular WT-Q04 gives \(D_d>D(w_{x_1}+w_{x_2})+\Delta+0.03\tau\). The increments restore degrees \(d_1,d_2\ge DP\) with \(d_1+d_2=(2D+\Delta)P\), so
\[
 \sum_j d_j(kw_{x_j}+2)
        \le kP(D(w_{x_1}+w_{x_2})+\Delta)+4AP
        \le k(D_d-1)P .
\]
The energy is at most \(2AsP\) as before. Thus the shorter count applies with precisely the lower degree used in the split without charging the excess twice. The second choice of \(s\) needs only the original auxiliary inequalities.

Finally \(v=168N+590\) for the first choice and \(v=4{,}200{,}000N+590\) for the second. Raising the resulting maximum bounds to \(N-1\) gives the assertion. All comparisons of cutoffs are finite integer or rational comparisons or strict estimates of the elementary functions handled in §2. The proof does not require a rate of convergence for the normalized prices at large primes.

