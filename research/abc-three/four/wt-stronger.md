# A sharper slot count for the single-triple argument

Research note of 17 December 2026. This concerns a possible separate supplement to the 02 manuscript on rational abc (TeX SHA-256 `7b2fff0ef3c37731635c62eda8ab6ea8688be4722cc173e1d957c81d7e186bd0`). It does not change that manuscript. All logarithms without a base are natural. The inequality under discussion is the maximum form with exponent $N/(N-1)$ for an integer $N\ge2$. The calculation uses the existing obstruction and derivative elimination. It does not use the different prime-vanishing criterion of the Alpöge archive.

## WT-Q01. Choice of parameters

The [positive-slot count](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/AuxiliaryBinaryForms/DisjointUnion.lean) in project 11 includes the parameter $i$ in the directional cutoff and a geometric tail for the powers. At three marks, its harmonic term permits a length close to $2^{4N}$. We can use the same two features in the finite rational count of the 02 manuscript. The resulting count needs no limiting distribution. The other essential point is to charge the excess in the total degree only once at the digit substitution.

Replace the auxiliary scales and $b_e$ by
\[
\begin{gathered}
 u=4N,\quad s=2^u,\quad m=s-1,\quad E=s,\quad
 \tau=600s^2,\quad i=\tau/6,\quad \Delta=2.68\tau,\\
 D=\lceil\tau(\log s+7/4)\rceil,\qquad A=D+\Delta/2,\\
 c_{\rm der}=(2E+s)(3s+1),\qquad
 b_e=\max\{0,(e-1)D-c_{\rm der}\}\quad(1\le e\le 2E).
\end{gathered}
\]
Here $D$ denotes a degree parameter, unrelated to transport length. The decimals are exact rationals and $A$ is integral. The real ceiling may be used as in §2 of the manuscript. Take $L=2^{s^2}$ unless using the last refinement below. We have $s\ge256$, $D\le u\tau$ since $\log 2<0.7$, and $A\le720u s^2\le s^4$. For the last inequality start at $u=8$ and double $s$ at each step. The prime $p$ and $P=p^{s-1}$ are as in the manuscript.

We seek a homogeneous $F\ne0$ of weight $2AP$. In each of the three mark systems $(M,V)$, require $M$-degree at least $(D+i)P$ in every monomial. For $2\le e\le2E$ require order at least $(e-1)DP$ in $G_0$ after replacing $M=G^e$. As before, count in the second condition only positions attainable from terms obeying the first. All equations are linear, and the energy of each possible output position is no larger than that of each input feeding it. Thus a strict weighted dimension inequality gives a nonzero solution through some energy cutoff by the summation by parts argument of §10.1.

## WT-Q02. A finite tail bound

Put $t=\tau P$, $r=1-1/t$, $w_j=p^j$ and $q_j=r^{jw_j}$ for $1\le j\le m$. Take an integer
\[
             R>(2E+1)2AP+4t^2.
\]
Give $I_j$ the capped geometric law with probabilities $(1-q_j)q_j^h$ for $0\le h<R$ and $q_j^R$ at $R$. Take the product of these finite laws and put $W=\sum w_j I_j$, $\mu=\mathbb E W$. With $h_m=\sum_{j=1}^m 1/j$,
\[
             \mu\ge th_m-3P,\qquad
             \Pr(W>g)\le m e^{-g/t}\quad(g\ge0).
\]

Indeed $v_j=q_j/(1-q_j)$ lies between $t/(jw_j)-1$ and $t/(jw_j)$ by the two binomial inequalities for $r$ and $1/r$. Hence $\mathbb E I_j=v_j(1-q_j^R)$, and $q_j^R\le t/(Rjw_j)$. Use $\sum_j w_j\le 2P$ and $\sum_j1/j^2\le2$ to obtain the stated mean with losses at most $2P$ and $2t^2/R$.

For the tail condition on all slots except the first. With $Y=\sum_{j\ge2}w_jI_j$, the conditional probability of $w_1 I_1>g-Y$ is at most $r^{g-Y}$. This covers $Y>g$ too. At every other slot,
\[
 \mathbb E r^{-w_j I_j}
   \le\frac{1-r^{jw_j}}{1-r^{(j-1)w_j}}
   \le\frac{j}{j-1}.
\]
The finite geometric sum gives the first inequality, since the terminal mass contributes $r^{(j-1)w_jR}$ and the ratio on the right is at least one. For the second, the average of the first $j$ terms of a decreasing geometric progression is at most the average of its first $j-1$ terms. Independence and telescoping now give $m r^g\le m e^{-g/t}$.

## WT-Q03. Counting the excluded positions

Use two independent positive-slot lists. All counted positions have exponents strictly below $R$. Thus multiplication by $\prod_j(1-q_j)^2$ converts the weighted counts with weight $r^{\rm energy}$ into expectations of the number of compatible base exponents. The input count is at least $2AP+1-2\mu$. In one mark system the first exclusions cost at most
\[
       \mathbb E((D+i)P-W)_+
      =(D+i)P-\mu+\sum_{h\ge0}\Pr(W>(D+i)P+h).
\]
All sums of probabilities here are finite, by the cap.

After $M=G^e$ let $W$ count the positive-slot weight of $G$ instead. The original $M$-degree is $(D+i)P+h$ for some integer $h\ge0$. Hence the output exponent of $G_0$ must equal
\[
                e\big((D+i)P+h\big)-W .
\]
This uses homogeneity in $G$, in particular the congruence of $W$ plus that exponent to zero modulo $e$. The complementary base exponent is fixed by total homogeneity. A violating position therefore requires $W>DP+e(iP+h)$. For each pair of positive lists and each $h$ there is at most one such position. Forgetting the congruence would cost a factor near $e$. Including the first tail as $e=1$, the total tail in one system is bounded by
\[
\begin{aligned}
 T_{\rm tail}
 &\le m e^{-D/\tau}
       \sum_{e=1}^{2E}\frac{\exp(-ei/\tau)}{1-\exp(-e/t)}\\
 &\le t e^{-7/4}
       \left[-\log(1-e^{-1/6})+\frac6t\right].
\end{aligned}
\]
To see this use $m e^{-D/\tau}\le e^{-7/4}$ and $(1-e^{-y})^{-1}\le 1+1/y$ for $y>0$. At $x=e^{-1/6}$ we have $\sum_{e=1}^{2E}x^e\le1/(e^{1/6}-1)\le6$ and $\sum_{e=1}^{2E} x^e/e\le-\log(1-x)$ by comparing derivatives from zero. The denominators in the first bound also majorize the corresponding *finite* progressions in $h$.

The following estimates give enough strict margin.
\[
 h_m>\log s+0.56,\qquad e^{-7/4}<0.174,\qquad
 -\log(1-e^{-1/6})<1.88,\qquad 0.69<\log 2<0.7 .
\]
For the first, $1/j-\log(1+1/j)\ge1/(2j(j+1))$ by differentiating $x-\log(1+x)-x^2/(2(1+x))$ from zero. Retaining the exact terms at $j=1,2$ gives the lower correction
\[
             \frac{m}{2(m+1)}+\frac76-\log 3>0.56
\]
since $s\ge256$ and $\log3<1.1$. For the numerical exponential bounds take $S_7(y)=\sum_{d=0}^7 y^d/d!$. Direct rational comparisons give
\[
 S_7(1.1)>3,\quad 0.174 S_7(7/4)>1,\quad
 S_7(1/6)^{-1}+S_7(1.88)^{-1}<1,
 \quad S_7(0.7)>2,\quad S_7(0.69)+2(0.69)^8/8!<2 .
\]
The series bound from §2 suffices for the upper estimate.

Now
\[
 \frac{DP+3iP+3T_{\rm tail}-\mu}{t}
   <1.75+0.5-0.56+\frac4\tau+3(0.174)(1.88+6/t)
   <2.68 .
\]
This gives $3((D+i)P-\mu+T_{\rm tail})<2AP+1-2\mu$ and proves existence of the required polynomial.

## WT-Q04. Once-only degree cost

Through differentiation at weight $3sP$ and mark increment weight $P$, the same scaling as in §10.2 loses at most $c_{\rm der}P$ powers of the base. This gives $b_eP$ with no proportional accuracy parameter. Assume $p>2E$ as before. The qualitative last-slot recurrence and both ideal reductions require only the homogeneous degree bound $2AP$. The final degree and multiplier bound follows from
\[
 \big(2(s-1)+4\big)2A[2(s-1)(2A+1)]^{2(s-1)}
     \le (6s^5)^{2s+1}\le 2^{s^2}.
\]
Indeed $A\le s^4$ and the last binary logarithmic inequality starts at $s=256$ and persists on doubling.

For the marked groups of §11, the original rounding loss $6/E$ is unchanged. The new loss in passing to $b_\nu$ is at most $3c_{\rm der}$ since $\sum w_{g_\nu}\le3$. Thus
\[
\begin{aligned}
 D_d &\ge D(w_{x_1}+w_{x_2})+D/N-6D/E-3c_{\rm der}\\
     &> D(w_{x_1}+w_{x_2})+\Delta+0.03\tau,\qquad
 D_d\le3D .
\end{aligned}
\]
In fact $D/N\ge\tau(4\log2+1.75/N)$, $6D/E\le 0.4\tau/N$ by $24N^2\le0.4\cdot2^{4N}$, and $3c_{\rm der}<0.047\tau$.

For each nonzero term of an invariant derivative of $F$, add the two respective increment weights back to its two vector degrees. The results $d_1,d_2$ satisfy
\[
        d_j\ge DP,\qquad d_1+d_2=(2D+\Delta)P
\]
by the first two directional conditions and joint homogeneity of Witt addition. The ordinary ring degrees of the digit expressions for $x_j$ are at most $kw_{x_j}+2$. The substituted scalar degree is thus at most
\[
 \sum_j d_j(kw_{x_j}+2)
     \le kP\big(D(w_{x_1}+w_{x_2})+\Delta\big)+4AP
     \le k(D_d-1)P,
\]
since $w_{x_j}\le1$, $k>L^{1000}$ and $0.03\tau>2$. This is the required replacement for the separate degree estimates in the auxiliary proposition and the proof of divisibility. The energy bound is still $2AsP$. Charging $\Delta$ at each $x_j$ would not fit.

The remaining estimates in §§11–12 continue to hold. In particular $12E^2A<L$, $2A(2E+1)\le L$, $2^{6E}s<L$, and all comparisons with $L$ that involve a fixed power of $s$ up to $s^{20}$ have slack at $s\ge256$. The last inequality $s^{20}<L$ follows directly from $20\log_2s<s^2$. The remaining power-exponent and logarithmic inequalities in those sections use $E\le s$, $A\le s^6$, $k>L^{1000}$ and the lower bounds on the height. The sign, exact label equations and prime-dependent selection of a detecting row do not change.

With the original obstruction scales $B=2^{s^{20}}$, $k=2^{B^5}$, $X=Bk^{20}$ and the same proof of §9, this would already give a tower of five twos over $80N+3$. Indeed $6s^{20}<2^{80N+3}$ supplies the initial comparison of §11.


## WT-Q05. Two thresholds to check against the obstruction

The following are two possible numerical choices, using exactly the cutoffs of §9 except where explicitly indicated.

* With $L=2^{s^2}$ impose the threshold list of §4 with $C_{\rm dim}$ replaced by $\log C_{\rm dim}$. Set $R=M_{\rm thr}=L^{500}$ and $B=L^{10^6}$. The result would be a tower of five twos over $8N+23$.
* With $L=2^{12su}$ replace both $C_{\rm dim}$ and $(2U_s)^s$ by their logarithms in that list. Use the same formulas $R=L^{500}$ and $B=L^{10^6}$. The result would be a tower of five twos over $4N+\lceil\log_2N\rceil+29$.

For both choices $k=2^{B^5}$, $Q=k^2$, $n=k^{20}$, $X=nB$, $M=L^2$, $C=L^{30}$, $C_*=C+4$, $\rho=\zeta=L^{-50}$, $\delta=1/4$. Retain the other hypotheses of §4. With the second, smaller $L$, the last inequality bounding the degree in WT-Q04 follows from
\[
            (2s+1)(3+5u)\le12su\qquad(u\ge8).
\]
The other power checks there also hold since $6s+u<12su$ and $20u<12su$.

For the threshold list, $2U_s\le2^{2s}$, so in the first choice $(2U_s)^s\le L^2$ and in the second $\log((2U_s)^s)\le2s^2\log 2<R$. In both cases $2160sL_0U_s<L^3$ and the elementary entries $24s,L_0,W_0$ are smaller. As in the application,
\[
 \gamma^{-1}\le L^{40},\quad a^{-1}\le L^{91},\quad
 \beta^{-1}\le L^{100},\quad
 \kappa,\lambda^{-1},C_{\rm mask}\le L^{200}.
\]
These inequalities use $L_0=4s^2$, $W_0\le s^3$ and the first grid ratio attaining the mask cutoff. In particular
$\log C_{\rm dim}\le110s^3\log L<R$. Also $B>R^{1000}$.

For clarity on the changes in §9, the power $C_{\rm dim}$ itself enters the packet ratio and the individual corrected interpolation error, and the other dimension comparisons cost only $\log C_{\rm dim}$. In the former error the estimate becomes
\[
             C_{\rm dim} b_{\rm sim}/\nu\le4 e^R n e^{-9X}
                      <e^{-8X}
\]
since $X=nB>100RB$ and $R>10^6$. The calculation in §8 uses the same packet ratio as before and charges $G_0n\log C_{\rm dim}$ or $s_A n\log C_{\rm dim}$. This suffices for the first choice.

For the second choice, $U_s$ itself and $C_s$ are still $\le R$, using the separate entry $2160sL_0U_s$. The power $(2U_s)^s$ bounds the flanking products when conjugating the node displacement. It occurs in $\xi_L$ and then in the sum over the expansion path. The first path coefficient at lines 2785–2796 of the assembly is now bounded by
\[
 U_s(2+8W_0/a)(2+24s)+24s^3 L_0 U_s(2U_s)^s+4s^3
        \le R^{10} e^R\le e^{2R}.
\]
The ratio of consecutive exponentials is unaffected. The additional skeleton term, independent of this coefficient, stays bounded by $R^{10}X e^{-X}$. With $Y=L_* /(64s)$, one has $B/(128R^2)\le Y\le X/100$ on the three paths. Then
\[
    e^{2R-2Y}+R^{10}X e^{-X}\le e^{-Y},
\]
since $Y-2R\ge1$ and $X-Y-10\log R-\log X\ge1$. This supplies the original bound for each path and also makes the offset allowances small. Counts and heights on repaired edges use $U_s$, while their entry estimates use the step-wise products and the separate bound on $s$. No other change is needed in §9.

Finally, for the first choice $6\log_2 B=6\cdot10^6\cdot2^{8N}<2^{8N+23}$. For the second,
\[
             6\log_2 B=288\cdot10^6 N\,2^{4N}
                        <2^{4N+\lceil\log_2N\rceil+29}.
\]
For the respective argument $v$ put $T_0=v$, $T_{j+1}=2^{T_j}$. Then $B^6<T_2$, $X^3=B^3 2^{60B^5}<2^{B^6}<T_3$ and $2^{X^3}\le T_4/2<\log T_5$. This supplies the required lower bounds for $\log c_0$ under a violation of the proposed maximum inequality. The last expression can use the least integer $j$ with $2^j\ge N$ in place of $\lceil\log_2N\rceil$.

These calculations are for independent checking prior to any supplementary claim. They concern the same five-level argument and give no inference of the separate three-level height estimate.

