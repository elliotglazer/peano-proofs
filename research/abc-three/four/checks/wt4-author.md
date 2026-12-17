# Author check of the arithmetic certificate for the four-level bound

17 December 2026 UTC. I checked the following working modules for the claim
\[
 \gcd(a_0,b_0)=1,\quad a_0,b_0>0,\quad c_0=a_0+b_0,\quad N\ge2
 \quad\Longrightarrow\quad
 c_0^{N-1}\le \max\{T_4(168N+590)^{N-1},\operatorname{rad}(a_0b_0c_0)^N\}.
\]
This is an author check of the construction given Theorem 4.1 and its stated sufficient hypotheses. A separate check covers the proof of that theorem. All variables in the target are integers. The towers obey $T_0(x)=x$, $T_{j+1}(x)=2^{T_j(x)}$.

| Version read | SHA-256 |
| --- | --- |
| [§2](../modules/arithmetic.tex), input | `f1c166ca6f3930ba2ec81c42e6043b1cb3c528af0f2bd1ea9764c04090cd8083` |
| [§3](../modules/witt.tex) | `f4086e484ab21714d24e866f101013286d2b57a5d93ea87570504dedb807b0c9` |
| [§4](../modules/obs.tex), statement | `1b8eac4f4ec8e9d84e632eb406eba6762493f289a8aafcda1ef9f97240af2ecf` |
| [§10](../modules/vanishing.tex) | `91da23094cd55bf0a409650b1f1027c8826b08d88f27705b2706c98c0edc4320` |
| [§11](../modules/gluing.tex) | `4cec246f92684b3b3fd1e3839b6227b0e1ccc0159e312a7faefe029360988732` |
| [§12](../modules/application.tex) | `a4136b093492f9fb814cb42793f441ac1055730ee6c4b22f685621d5c4e9f25e` |

### WT4-A01. Sources and inherited checks

The base is [R29 assembly 02](../../../abc/drafts/assembled-02/abc.tex) with SHA-256 `7b2fff0ef3c37731635c62eda8ab6ea8688be4722cc173e1d957c81d7e186bd0` and its [module inventory](../../../abc/drafts/assembled-02/SHA256SUMS). The detailed earlier checks [WT-01–14 with the two repairs](../../../abc/checks/wt-author.md), SHA-256 `95d7c64acd7a90a04e2ffec0b04f82f1b5d06f3e82037db11c3e85fd326ea5c8`, and [PA review](../../../abc/checks/wt-pa.md), SHA-256 `817fa8daad7975d1d32f2f56dfc68750922081784d615619d943b9578dc72553`, are retained for the unchanged arguments. I compared the complete differences on the four construction modules, and checked their consumers against the new bounds. WT4-A02–06 give the scope and reasons for reusing each part of those records.

The [upstream comparison](../../../abc/notes/wt-alpoge.md), SHA-256 `cf3d45940265992c652ef5d496155ad3cd9aa81b4a6d3eac72dc366f891743b3`, identifies the precise project 11 sources at revision `91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14` for counting, eliminating and detecting the base form. In particular `AuxiliaryBinaryForms/DisjointUnion.lean`, `TailENNReal.lean`, `LogLogPos.lean` and `Chart.lean` give the model for the sharpened directional cutoff, congruence and geometric tail in §10. The [finite variant](../wt-stronger.md), SHA-256 `17786fe07327870d2b69e43f4a41cf0cca88acf1e247d5618d1261145cc18bf6`, WT-Q01–04, is the working proof. The new manuscript writes $u_0,i_0,\Lambda$ in place of $u,i,\Delta$ there. It does not use the obstruction choices in WT-Q05. The working derivation [WT-N01–03](../../../abc/notes/wt-01-route.md), SHA-256 `3d7b9ba6d96a955c8525799e1a80fd75f2536205c779f6f603f92904108c2fc3`, records the OpenAI abc and Vojta manuscript locations and hashes. Their Witt laws, contact transfer, elimination and Taylor constructions are proved here as in the earlier arithmetic argument. Neither a preprint nor software acceptance supplies any mathematical premise.

§2 covers the coded number, polynomial and matrix operations, exact prime-field arithmetic and real inequalities. All inductions on exponent or index lists are on numbers. Every degree cutoff has a finite monomial list. The use of unbounded witness degrees for ideal membership in §10 means existence of a finite polynomial list, an arithmetic predicate. Ceilings and grid choices using real comparisons are arithmetic tests on the given approximations and do not enter the final tower definition.

### WT4-A02. Witt operations and new count, §§3, 10.1

The §3 text is unchanged. WT-01–02 check the integral ghost recursion, shift and pure-slot products, newest-slot coefficient, integer image, energy inequality and full Hasse motion. In the new proof the mark changes still have ordinary ring degree one and invertible integer linear inverses. The power substitution multiplies the marked weight by $e$ and never raises energy, even for an individual output coefficient. The total degree stays exactly $2AP$ before that substitution. A row of equations at a higher energy than the selected input cutoff cannot use any of those inputs. Second-stage equations need be imposed only for positions reachable from terms retained by the first stage, because the omitted terms already vanish. The existence of a single good energy cutoff follows by multiplying cumulative counts by successive differences of $r^u$ down to the final term. This is a finite identity.

I checked each numerical step of the replacement for WT-03. $s=2^{4N}\ge256$, $\Delta_0$ of the preliminary calculation is now $\Lambda=1608s^2$, and $i_0=100s^2$. Thus $A$ is integral. $D\le u_0\tau$ follows from $u_0(1-0.7)>1.75$ for $u_0\ge8$ and integrality of $u_0\tau$. $A\le720u_0s^2\le s^4$ follows first at $s=256$ and then by doubling. The cap $R$ in the probability law exceeds every individual input and output exponent. For each counted positive list the atom at $R$ has no effect and the common factor is exactly $\prod(1-q_j)^2$. The law is a finite independent rational one. $q_j^R\le t/(Rjw_j)$, $t/(jw_j)-1\le q_j/(1-q_j)\le t/(jw_j)$ follow from the stated binomial inequalities. Multiplying the mean by $w_j$ and summing the truncation and rounding errors costs at most $2P+2t^2/R<3P$.

For the tail, conditioning on all but $I_1$ gives at most $r^{g-Y}$ also if $g-Y<0$ or above the largest possible value. In the other slots the exact expectation of $r^{-w_j I_j}$ equals
\[
 \frac{1-r^{jw_j}}{1-r^{(j-1)w_j}}(1-r^{(j-1)w_jR})+r^{(j-1)w_jR}.
\]
It is bounded by the ratio, and the ratios are bounded by $j/(j-1)$ using the averages of successive initial geometric progressions. The product telescopes to $m$. Using $r\le\exp(-1/t)$ gives the required upper bound.

The first exclusion count is bounded by the positive part with threshold $(D+i_0)P$, whose expectation differs from $(D+i_0)P-\mu$ by the sum over its upper tail. In the second count a marked input degree $(D+i_0)P+h$ yields $G_0$ exponent $e((D+i_0)P+h)-W$ with the complementary base exponent fixed independently by the total degree. Hence for fixed positive lists, $e,h$ there is at most one position and a violation requires $W>DP+e(i_0P+h)$. This uses strict inequality, and avoids a factor of $e$ in the number of positions. The $e=1$ tail only pays for the first exclusion count. Summing the positive finite progressions is bounded by the expressions with denominator $1-\exp(-e/t)$. The bound by $1+t/e$ is by $\exp y\ge1+y$. The estimate for $\sum x^e/e$ follows by differentiating the finite sum and bounding the result by $1/(1-x)$ on $0\le x<1$.

For the harmonic lower bound the derivative of $x-\log(1+x)-x^2/(2(1+x))$ is $x^2/(2(1+x)^2)$. Keeping the first two exact differences leaves $m/(2(m+1))+7/6-\log3>0.56$ even with $\log 3<1.1$ and $m=255$. For transparency, the five signed positive differences in order in the $S_7$ display of §10.1, taking the larger side minus the smaller, are
\[
 \frac{68973547}{16800000000},\
 \frac{1636033}{1966080000},\
 \frac{3040125158455944533}{3730706923595745761341},\
 \frac{99008339}{7200000000},\
 \frac{20106551492537393}{3200000000000000000}.
\]
They are direct rational sums of eight terms with the displayed remainder bound in the last case. These signs prove all the real comparisons by §2. At $t\ge\tau\ge600\cdot256^2$ the margin in the comparison with $2.68$ is at least $84932873/9830400000>0$ by substitution of these lower bounds on the denominators. Thus the strict surplus for the count uses no numerical approximation hypothesis. Adding back the derivative increment weight in each vector preserves both lower degrees $DP$ and exact total $2AP$ by separate homogeneity.

### WT4-A03. Contact and determinant, §§10.2–10.6

The transfer of contact in WT-04 now starts from $(e-1)DP$, loses at most $(2E+s)(3s+1)P=c_{\rm der}P$ and gives $b_eP$ with the automatic lower bound zero. Injectivity of $Y\mapsto Y^e$ still uses $p>2E$ in the newest-slot coefficient, and the common scaling factor is valid for all $e$ by nilpotence. There is no second loss from a rounded proportional bound.

WT-05–08 apply verbatim through the Frobenius residue projection. The large prime may be chosen after $s,A$, including after the finite slot recursion and after all integer labels. None of its lower bounds feed into $H$. The finite-module determinant estimate gives
\[
 (m+4)2A[m(2A+1)]^m\le(6s^5)^{2s+1}
\]
with $m=2(s-1)$. At $u_0=8$ we have $(2s+1)(3+5u_0)=22059<65536$. Under doubling $s$ the first factor grows by less than two and the second also by less than two, while $s^2$ quadruples. Thus $L=2^{s^2}$ still suffices at the smaller starting value. In particular the output is one nonzero homogeneous base form of degree $L$ and multiplier degree at most $LP$. The maximal base residue pair loses at most $2(P-1)$ in derivative budget, so the final bound is still $3sP$. All hypotheses for the first two parts of the auxiliary proposition apply simultaneously to the derivatives used in its third part.


### WT4-A04. Height and digit gain, §§11.1–11.3

The obstruction uses $R_{\rm thr}=2^{80}s^6$, $B=2^{24}R_{\rm thr}^6$, $k=2^{R_{\rm thr}B}$, $X=k^{20}B$. In §11 $R=R_{\rm thr}$. Then $RB=2^{168N+584}$ and $k>L^{1000}$. Put $T_j=T_j(168N+590)$ locally. Since $\log_2 X^3=60RB+3\log_2 B<63RB<T_1$, integrality gives $X^3+1\le T_2$, whence $2^{X^3}\le T_3/2<\log T_4$. A violating triple therefore has $H=\log c_0>2^{X^3}$. This directly replaces the R29 scale argument, including its earlier finding WT-F02.

For the grouping loss in WT-09 the only requirement on $E$ was positivity and the number of allowed exponents $2E$. With $E=s$ one still has $e\le2E$, $6E$ groups at most and rounding loss $6/E$ in the weighted radical sum. Multiplying by $D$ and passing to $b_e$ costs at most $3c_{\rm der}$. We have $6D/E\le24N\tau/2^{4N}\le0.4\tau/N$ because $24N^2/2^{4N}$ starts at $3/8$ and decreases. Also $3c_{\rm der}/\tau=(27+9/s)/600<0.047$. These bounds give
\[
 \frac{D/N-6D/E-3c_{\rm der}}{\tau}
   > 4(0.69)+(1.75-0.4)/N-0.047
   >2.68+0.03 .
\]
This proves exactly the displayed new lower bound on $D_d$ and uses no lower bound on either individual coordinate beyond positivity. The upper bound $D_d\le3D\le3A$ still holds, and $\sum b_\nu\le12E^2 A<L$ by $s\ge256$.

The difference matrix now named $\mathcal D$ is the same as at WT-10. The ratio $a_0/b_0$ is at most one and $b_0\ge c_0/2$, so the estimates on the $L+1$ rows and the top-degree argument modulo $p$ apply unchanged. All entry and length bounds follow from $E\le s$, $A\le s^4$, $k>L^{1000}$, $H>2^{X^3}$. The required helper equations remain exactly the three families from the resolution of WT-F03, with $w_v,D_d$ fixed at the target. In particular no helper relation involves a logarithm.

In WT-11 the low-degree proof uses the sum of the two excess degrees. For every monomial, after restoring the two increment weights, $d_j\ge DP$ and $\sum(d_j-DP)=\Lambda P$. Therefore $\sum d_j w_{x_j}\le P(D\sum w_{x_j}+\Lambda)$ by $0\le w_{x_j}\le1$. Charging $\Lambda$ twice would exceed the gain. The two extra units in the digit lengths add at most $4AP$. Since $4A\le k$ and $0.03\tau>2$, the bound is $k(D_d-1)P$ as before. The division in $G_0$ before substitution and multiplication by the complementary Bézout factors still hold through order $P/2$. The estimates $(2E+1)2A\le L$, $sL\le L^2$ give the stated degree and energy bounds on all quotient terms.

### WT4-A05. Equal jets and obstruction data, §§11.4, 12

The denominator split is still by powers of the base slot of $\theta$, with $t(U)=\theta_0^{kMP}$ and $M=L^2$. WT-11 applies in both branches. The small terms in the vanishing branch cost at most $(k(D_0-1)+L^3)P$ and $(k(D_0-1/3)+2L+2)P$ before taking the larger. Here $D_0=M+D_d$ in §§11–12. Both fit $k(D_0-1/4)P$. The high block is a multiple of $m_0(U)$ of degree at most $kCP$, $C=L^{30}$, and both energy bounds are $CP$. The target value is nonzero at every sufficiently large $p$ by the row determinant and the fixed integer modulus.

In §12.1 the parameters of Lemma 4.2 are exactly those in §§10–11 with $H_{\rm obs}=(C+1)H>2^{X^2}$, $T=\lceil H_{\rm obs}\rceil$, $Q=k^2$, $n=k^{20}$ a multiple of $Q^2$, and $C_*=C+4$, $\rho=\zeta=L^{-50}$. There is no other threshold assertion required from the old WT-12. For the Taylor probes $D_0<L^3$ gives $3\rho D_0+(C+1)\zeta+2/k<1/8$ and $2\rho C<1/8$. Also $T>Q\ge f$, $\rho T>12$ and $e^{-10X}<\rho/4$ by the height bounds. The proof from the full Taylor matrices on is unchanged. The column factor $h_b=m_0^{T-2J}$ retains at least $T-3J$ constant factors, hence the divisibility, strict ordering of norms and placewise saving are in the required orientation $S_1=S_a$, $S_2=S_b$, $D_*=S_1-S_2$. The radii $J=\lfloor\rho T\rfloor$, $j_0=\lfloor J/2\rfloor$ obey the estimates used by WT-12. Counts and translation bounds there need only $H_{\rm obs}>k^{100}$, $k>L^{1000}$ and $n=k^{20}$, all retained.

For WT-13, $Y=e^{-400X}H_{\rm obs}>e^{1000X}$ and the binomial prime count yield the stated $\lceil e^{901X}\rceil$ helpers after removing the divisors of the marked groups. The power cost of successive lifts is $2^{6E}s<L$, now checked by $6s+\log_2s<s^2$. Thus the bounds $L^2,L^4,L^{10}$ in the group lifts and $k^{20}$ units of $\log\ell$ in the label lifts all remain valid. Omitted Taylor terms leave $\ell^{s(J+1-j_0)}$ with exponent at least $b_{\rm sim}$, so the full helper difference is still transferred to the restricted target columns. $k^{20}\le e^{9X}$ and $k^{30}\le e^{249X}$ give precisely the two target fractions in the upper bounds on helper sizes. No rank or nonvanishing at a helper is required.

WT-14 still uses $G$ on product jets through weights $\rho TP$ and ordinary order $J$. The omitted binomial terms have more than $2\rho T$ factors of order greater than $P/2$. Positive slots have weight at most their energy, and the base remainders add at most $f(P-1)<TP$. In the change $U-Z'=\xi_0^P-u$ at most $2J$ factors survive, leaving $h_b$ on that side. Normalizing the common jet only at the target gives degree at most $(C+2+\rho)TP\le C_*TP$ after multiplying and extracting. The same $G$ works on every full helper difference and both target matrices. No step of the argument has used a bound on the least permissible certificate prime.

### WT4-A06. Scope of the conclusion

These checks establish the new arithmetic construction given the obstruction with its parameters in §4. Raising the resulting positive-real comparison to $N-1$ gives the stated integer result, and the same maximum form can be consumed at all $N\ge2$. The altered channel extension and the transport thresholds are checked separately. I found no unresolved issue in the construction itself, no need for the separate elimination experiments and no use of an external prime-selection theorem. The simple rational sums above can be checked by clearing the positive denominators. There is no required software or numerical test for the inequalities.

