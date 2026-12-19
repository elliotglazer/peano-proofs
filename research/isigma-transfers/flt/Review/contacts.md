# Ranks, contact orders and the cutoff in the four-site obstruction

Independent application check, 19 December 2026.

## C0. Claim and evidence

The [proof body](../F.tex) constructs the forbidden data of Proposition F:obs from a coprime pair $a+b=c$, $c>K_{\rm F}$ and $c^2>\operatorname{rad}(abc)^3$. The construction and contradiction take place in $\mathcal T=\mathsf{WKL}_0+\mathsf B\Sigma^0_2$ with set parameters. I checked the finite rank and degree calculations, the three simultaneous contacts, their use in the two representatives of the jet, the integer labels and the height cutoff. The resulting assertion is a uniform radical inequality with one fixed cutoff. The passage to the first-order language and the verification of the closed box are separate applications in [Box](box.md). I take the price laws and common-prime lemma as in [Prices](prices.md), especially P3–P6. Neither comparison prices over a characteristic-zero lift nor the conclusion of the earlier PA proof is being inferred from a calculation on a few primes.

**Result.** The specified $1094$ cutoff works. There is no unresolved defect in these applications. A smaller cutoff follows from the same argument, with the scale choices and new inequalities proved in [the optional corollary](contacts.tex) and C6 below. This sharpening is separate from the statement reviewed.

The following SHA-256 values identify the principal texts. A is [An explicit abc inequality in Peano arithmetic with four exponentiations, v1.28.0](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/abc4.tex). I use the linked finite arguments from this input, including the arithmetic of the identifications. The previous applications and their history are indexed under F-A05–13 and F-O03–05 in the record.

|Text|SHA-256|
|---|---|
|[F, initial reading](../F.tex)|`7869596fc3f80f80b488067f0109975605633a54a72f1da7e7b643ab97ea51f7`|
|[F, recheck](../F.tex)|`d0ca211781e709035d00130e162b37231fc7a6320cd03b81acee3ad0236b6ce0`|
|[Wrapper](../flt.tex)|`d69446654f1879d80b3c1335346572bcfeeecacc0592678a5d8127784165b0ca`|
|[Record](../F-record.md)|`8f0d701c8e7f2344fc17fd80971b1345d6c12b3ad7935a00ffde16d69bbb8fdb`|
|[Working arguments](../F-notes.md)|`c61a35b1f7b2b0624dfc9f082b9bf150add11e1f610823cd6cb0b4ece399d40f`|
|[Initial scope](../FEASIBILITY.md)|`9eed3231f016fe2672c3dd9acd89d714cf5ab53099f462ca2efc0c6f24c08349`|
|A|`400e234a3984c40bd892b814810b85e19398d6308820e008369d948603ea906e`|

The rechecked revision qualified the factors at F line 2339 as nonzero nonunits. The ranges in §§3–7 were unchanged. Source locations below refer to these revisions. I checked the existing objections [WT-F01–03 and ABC-F04–06](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/abc/FINDINGS.md) against their actual consumers.

## C1. What may depend on the prime

At [F 422–547](../F.tex#L422-L547), distinguish the parameter $H$ of the obstruction from $\log c$ in §7. In applying the obstruction one uses $H_{\rm obs}=(C+1)\log c$. For fixed integer matrices and labels satisfying its first two clauses, one needs the last clause for every prime above one bound. A 643–685 only asks for arbitrarily large primes. The stronger quantifier in F is needed here, since the price argument chooses the prime after the four arrays and the desired precision have been fixed.

In the polarization, $q,b',n,f$ are fixed before $p$ and $P=p^{s-1}$ afterwards. The three values $q'$ in [F 585–620](../F.tex#L585-L620) are at least five, since $b'\ge10s$ and $b'\le q/4$. The deleted-row estimates in A §§5.1–5.2 apply simultaneously. To see the margin, write $u_i$ for a monomial exponent at ordinary degree $\le c_1nq'$. The fourth moment bound and $\sum u_i^2\le c_1 n(q')^2$ give losses relative to $n(q'-1)$ of at most

$$
  \sqrt{3c_1}\left(1+\frac{2q'}{q'-1}\right)
   \le\frac{7}{100}<\frac1{10}.
$$

The first term treats deleted rows, the second the occupancy term in the exterior action. Four independent row parameters are unnecessary. The signs from the two parameters in $\mathbb F_Q^2$ already have the stated moments by translation cancellation of the nonzero pair of sums of first and third powers. A selected column can be the zero field element. An even product with distinct odd-multiplicity support of size two or four still vanishes on averaging.

The resulting rational Gram matrices, column minors and square spanning determinants are checked before reduction for the finite list of deletions and $q'$. In [F 622–664](../F.tex#L622-L664), A 929–1041, the first change of coordinates means the conjugate $D_t\circ\phi\circ D_t^{-1}$ with $D_t$ scaling the $j$th slot by $t^{jp^j}$. Thus every lower-slot term has positive parameter exponent $jp^j-\operatorname{en}(\text{term})$. The second change assigns length $b$ a factor $t^{b-1}$ in a generator image. The two determinant tests at $t=0$ operate in reverse order to return to the original coordinates. In each case a nonzero constant term gives invertibility over the rational function field. Descending generators by the quotient by the positive source ideal uses only linear algebra. It never requires a large polynomial to have a nonzero value in $\mathbb F_p$.

After imposing the $q'$th power relations on weight-$P$ digits, each slot has maximum weight $(q'-1)P+P-p^j$. Filtering its channel kernel by ordinary increasing weight cutoffs makes each successive piece annihilated by positive generators in that channel. Thus $d$ lost channels cost at least $dq'P$ even when several different slots of a channel are involved. On each contributing piece the hypothesis $|I_0^c|+D'/(q'P)\le c_1 n$ gives exactly the earlier deletion allowance. For lower digit weights an invertible change preserves the ideal of $p$th powers. At weight $P$ the contributing ordinary degrees are at most $\lfloor c_1 nq'\rfloor<p$. This verifies the rank on the truncated product and in particular bounds all rational exceptions independently of $P$.

For [F 666–736](../F.tex#L666-L736), A 1043–1280, the two corrections use different orders on monomials. In a minimal offending capped sum, holding fixed its monomial on the channels over $B'=b'P$ forces all remaining weights at most $B'$. Losing weight on a channel already over the cap in order to reach this monomial after translation forces a smaller original capped sum. The coefficient on the complement is therefore invariant, by comparison with the translated images of smaller degrees. In the second ordering, introduce $B_1=s\lfloor b'/(2s)\rfloor P$. The inequality $2B'/5\le B_1\le B'/2$ covers the floor error. First maximize the number of complement channels above $B_1$, then maximize their total weight, retaining the exact monomial to break ties. Every extra term of the lifted invariant decreases one of these two quantities. Thus each elimination can be implemented by a scan of a bounded monomial list.

Writing $e'=\phi-|S|B'$ for the remaining weight, the number of unavailable channels is at most $|S|+e'/B_1\le(5/2)\Psi/B'$. The two extra degree costs divided by channel capacity are at most $5\cdot10^{-12}n/s$ and $2c_1n/3$. Both sums fit the deletion budget. In the product of the two lifts the initial change of capped sum is $\sum_{i\in S}\min(h_i,t_i-B')$ with $B'<t_i\le B'+P$. Even a loss of one gives a strict increase. If no weight is lost in the first lift, every nonleading second term adds positive weight to a channel below the cap. The relation $2B_1+B_2\le sqP$ keeps all individual weights allowed. These checks use exact monomials and handle ties, including the constant coefficient on an empty complement.

## C2. The two ranks at fixed $p$

At [F 738–829](../F.tex#L738-L829) there are $\sum_{w=1}^s w(s+1-w)=W_0$ normal slots, with two different degree assignments. If a monomial has extraction weight at most $a_1 qP$, its polynomial weight is at most $sa_1qP$. Translation of a coordinate on the normal forms is that coordinate plus lower polynomial weight terms. Therefore any selected principal submatrix of the translation pairing is unitriangular when ordered by polynomial weight. Closure of the selected set under translation is unnecessary. For the count of monomials with positive integer weights $w_i$, the map from ordinary exponents to quotients has at most $\prod_i w_i$ preimages, giving the lower count. Appending all remainders for the upper count gives ordinary total at most $\lfloor u\rfloor+\sum_i(w_i-1)$. The shifts in the binomial count account for the missing ones. In particular the same cutoff on both sides is valid for nonintegral $u$.

For the packet dual over all channels the testing monomial and pulled-back polynomial have separate degrees at most $(sa_1+s^2)qP$. Since $b'\ge\rho\gamma q/2$, the testing extractions at good and exceptional channels cost in total at most $(3/2)\beta n b'P<\Psi$. After substituting the output masks, this estimate leaves a decoder depending on $\delta$ alone. A helper label at the middle site need never be read by that decoder.

The following details check the hypotheses of the cuts. At [F 897–969](../F.tex#L897-L969) the order-$h'$ Hasse sample of the retained polynomial is the coefficient of $u^{h'P+P-1}$ before projection. Indeed $(x+u)^P=x+u^P$ for $x\in\mathbb F_p$ and all lower residues of the exponent modulo $P$ vanish at this extraction. The aperture increase is at most $(h'+1)/q$. On $m'=m-\lceil L_0q/\nu\rceil$ nodes the vector columns obtained by multiplying by scalar cardinal interpolants have leading Taylor coefficients equal to the chosen packet bases. Increasing sample order gives a triangular independence test, and the product degrees are strictly below $m\nu$. The corrected shift uses rows of orders $h'+u$ multiplied by $\binom{h'+u}u$. This is a row identity with the two endpoint sections fixed, so only the last $b_{\rm sim}$ rows per node may violate it. The resulting cost is at most $d_V b_{\rm sim}/(b\nu)$.

In [F 971–1182](../F.tex#L971-L1182), the grid base $L_*$ on the subpath starting at $L_{\rm sk}$ is still $L_+$, as in A 1928–1939. This matters for the lower bound on $\sigma$ and the sum of losses. In a repair step conjugating the corrected interpolation by the completed offset permutation gives the identity modulo $\ell^{b_{\rm sim}}$ even on unused addresses. The size of the unmatched part only affects rank. Write the full path as $R_{ij}=S_{ij}P_0$ with $P_0$ the initial common expansion, including the same repetitions. In the first term of the discrepancy of this product, the map on the right is always $\Delta(P_0)$. Thus the intersection of its kernels over all labels has codimension at most $e^{-\lambda B}Db$. Here $L_-/(64s)=\lambda B$. The remaining discrepancy has rank at most $e^{-\kappa B}Db$ label by label, using $\lambda C_{\rm mask}\ge\kappa+1$.

At [F 1357–1421](../F.tex#L1357-L1421) take the horizontal domain to be the tensor of the $n$ input spaces of dimension $Db$. First quotient at precisely the positions bearing the common-kernel term. Every label factors through this same quotient. Alternatively sum the per-label ranks using both kinds of discrepancy. On the vertical cut fix a label and both addresses before taking the span of sections. This uses the discrepancy before the splitting into two terms. Counting all patterns at this step would insert an unnecessary extra factor. These two cuts therefore apply to the very same array, with
$$
 \log r_h\le n\log(Db)-\beta\lambda X/4,\qquad
 r_v\le N_{\rm lab}(m_-+m_+)^n .
$$
A zero array is omitted before taking logarithms. The first price saving is $25c_0 X$ and the second costs at most $c_0X$. The packet and row costs leave the asserted $c_0X$ saving by F:gap. The price argument in [Prices, P5–P6](prices.md#p5-the-two-projections-and-exact-copying) works with this common array. In particular $b,d_V$ need only the polynomial bound in $p$ of F:dims. No common integer rank for the lifted arrays was assumed.

## C3. Three contacts with one polynomial

Write $P=p^{s-1}$, $t=\tau P$, $r=1-1/t$, $w_j=p^j$ and $q_j=r^{jw_j}$. The issue at [F 1524–1594](../F.tex#L1524-L1594), A 3261–3437, is that a count in one coordinate system need not furnish a simultaneous solution. In all three systems substitution does not increase energy. In a pure-slot product the input energy at an output in slot $i+j$ is $ip^{i+j}+jp^{i+j}$. In a sum the lower-slot terms have smaller energy. Thus a row of energy $u$ uses only columns of energy at least $u$. For the power test one may first delete the prohibited terms of the marked-coordinate expansion. This gives the right map on the simultaneous kernel of the first tests and still respects the energy inequality. A strict weighted excess then gives one common energy cutoff by summation of the cumulative counts with coefficients $r^u-r^{u+1}$ and the final coefficient $r^{u_{\max}}$. Higher rows vanish on all columns through this cutoff.

The positive-slot distribution has terminal mass $q_j^{R'}$. In particular
$$
  \mathbb E I_j=\frac{q_j(1-q_j^{R'})}{1-q_j},\qquad
  \mu\ge t\sum_{j<s,\ j\ge1}1/j-\sum w_j-
           \frac{t^2}{R'}\sum_{j=1}^{s-1}\frac1{j^2w_j}
       \ge t H_{s-1}-3P .
$$
Here $H_{s-1}$ is the harmonic number, $\sum w_j\le 2P$ and $R'>4t^2$. At $j\ge2$ the finite moment with its endpoint equals $A_j(1-z_j^{R'})+z_j^{R'}$ for $z_j=r^{(j-1)w_j}$ and $A_j=(1-q_j)/(1-z_j)$. Since $1\le A_j\le j/(j-1)$, conditioning on slots after the first gives $\Pr(W>g)\le(s-1)r^g$ also at a tie. No infinite product or limiting distribution occurs.

After normalization by $\prod(1-q_j)^2$, the input count is at least $2AP+1-2\mu$. At each mark, fixing the two positive lists and original marked weight $(D+i_0)P+h'$ fixes both remaining base exponents. In particular the substituted base has exponent $e((D+i_0)P+h')-W$. A violating position requires $W>DP+e(i_0P+h')$. Summing over $h'$ retains this step size $e$. For $e=1$ no power exclusion is needed, so its tail can be used for the excess of the first positive part. The sum of all three counts is at most $3((D+i_0)P-\mu+T_0')$. The required normalized strict margin follows by subtracting
$$
  1.75+0.5-0.56+4/\tau+3(0.174)(1.88+6/\tau)
$$
from $2.68$. Multiplication by $10^5\tau$ leaves $864\tau-713200>0$. This check includes the loss $3P$ and the ceiling loss $P$.

At [F 1596–1606](../F.tex#L1596-L1606), A §10.2, divisibility after $M=G^e$ persists after $M=G^eY$ by first substituting $Y=Z^e$. The map on the $Y$ slots is injective by successive leading coefficients $eZ_0^{(e-1)p^j}$ at $j>0$, since $e\le 2s<p$. This checks divisibility coefficient by coefficient in $G_0$. Let $U=G-[G_0]$ in the Witt ring. In $[G_0]^{2s+s}=(G-U)^{3s}$ every surviving term is a multiple of $G^e$ since $U^s=0$. This scales the increment in either marked linear form, including the sum, by the same multiplier as the two individual increments. Scaling a slot-$j$ variable costs exactly $3sp^j$ powers of $G_0$. The total loss for the derivative and the retained $\Delta$ terms is thus at most $3s(3s+1)P$, including the endpoints. The argument proves the divisibility before any evaluation at a label.

## C4. Degree after eliminating the positive slots

In [F 1608–1653](../F.tex#L1608-L1653), A §10.3, the $p$th iterate of $\mathcal D=\partial_z-z^{p-1}\partial_y$ is a derivation and agrees with $\partial_y$ on generators, since $-(p-1)!=1$ in the field. The coefficient field omitting $y$ is stable under $\mathcal D$. A first linear dependence before the $r+1$ vectors would yield a stable space containing all $r+1$ distinct degrees of the ordinary $y$ derivatives, impossible for $r<p$. The determinant therefore eliminates a last slot, and its expansion uses actual derivatives. For both slots at length $d$ the total cost is at most $P'=p^{d-1}$ by the chosen upper bound on the sum of the successive $a$ values. The remaining $2(d-1)$ increment variables, with exponents below $p$, cost at most $2(P'-1)$. The inverse triangular change to ordinary increments preserves the ideal of their $p$th powers. This justifies coefficient extraction in the shortened variables and the recursion $C(d)\le3P'+pC(d-1)$, with $C(1)=0$. It gives a representation over the fraction field, without requiring that its degrees satisfy the final bound.

For [F 1655–1799](../F.tex#L1655-L1799), A §§10.4–10.6, I checked the following potential loss of uniformity. The reduction index $n'$ can depend on $p$. The finite reduction using $n'$ serves only to make multiplication by $z$ a finite matrix on the spanning list at $b_0$. Reduction through $b_0+b_1$ suffices because multiplying each member by $z$ increases its assigned bound by at most $b_1$. The adjugate gives an annihilator of this spanning list without assuming linear independence. The matrix determining the degree bound uses a different list, the actual basis of the quotient by the $m$ separate relations with leading monomials $\Theta_i^{a_i}$. These leading monomials are coprime in pairs, so overlapping choices can be reduced by substituting both disjoint blocks and then inducting on weight. Multiplication by $G_0$ on this basis has nonzero determinant because it divides the indicated power of the annihilator. Its leading coefficient is a base polynomial by additivity of the $Y$ degree on leading coefficients.

For each reduction of a term through weight $P$, its low coefficients come from the low coefficients of a relation or of $G_0$, hence lie in $J_0$. In more detail the initial column is $\Theta^\nu G_0$. A replacement of $\Theta_i^{a_i}$ by $-z\sigma v_i$ can contribute below the cutoff only through a coefficient of $\sigma v_i$ of weight at most $P$. Every such coefficient lies in $J_0$ since $3(s-1)P+P=(3s-2)P$. Thus the low rows contribute $u$ factors to the determinant. With $D'=\prod_i a_i$ the resulting ratio is
$$
  D'/u\le[m(2A+1)]^m .
$$
For the second reduction $q'>h+u$ gives $u\lfloor(m+4)q'/u\rfloor\ge h+(m+3)q'$. Some generator therefore occurs at least $q'$ times. Projecting an occupied residue class of the exponent vector gives the original generators because their coefficients lie in the prime field. No coefficient root in the auxiliary rational function field is needed. Finally a maximal base residue pair costs at most $2(P-1)$ more derivative weight and kills each other pair by the identity $(1+u)^P=1+u^P$. The derivative cutoff $3sP$ and the degree cutoff $LP$ hold together. For $s=2^{12}$ the margin $s^2-(2s+1)(3+5\cdot12)$ equals $16261057$.

## C5. Integer realizations and a smaller terminal box

At [F 1825–1906](../F.tex#L1825-L1906), A §§11.1–11.2, writing $v=je+r$ gives the exact loss $v-1-j(e-1)=j+r-1$, zero for $j=1$ and at most $2v/s$ otherwise. The mark loss from $b_e$ can be reduced to $(3/2)c_{\rm der}$ since $e=1$ contributes zero and $\sum_{e\ge2} w_g\le3/2$. The weaker manuscript bound $3c_{\rm der}$ is sufficient. A single group of contacts causes no exceptional Bézout case since its complementary product is one. At the short rows the two extreme minors are coprime also for $a_0=1$. After adjusting the first coordinate, the recurrence has just one inhomogeneous step, so the bound is $b_0^L+t/b_0$ with no extra factor $L$.

The degree of $m_0$ survives every prime because the digit polynomial uses a distinct top digit with coefficient one, including for entries whose target value is zero. At [F 1908–2039](../F.tex#L1908-L2039), A §§12.1–12.3, inverse translation is triangular on the ordinary jet basis of order $j_0$ and the constant of $h_b$ is nonzero at the target. The diagonal block checks the full column rank over $\mathbb Q$ and remains invertible for $p>m_0(z_*)$. The factors $(L_\bullet+i)/(j_0+i)$ give the stated ratio for $r/d$. A helper uses all columns through $J_0$ before multiplication by $M_\ell$. Terms omitted in translation have divisibility at least $s(J_0+1-j_0)$ since $z_*-z_\ell$ is divisible by $\ell^s$ entrywise. The CRT lift of each group is a unit modulo $\ell$ and coprime to earlier groups. No inverse of the lifted $\theta$ is needed since the units digits are separate variables.

At [F 2041–2190](../F.tex#L2041-L2190), A §§11.3–11.4 and 12.4, the local divisions occur before evaluation, so a zero value of a contact factor does not obstruct assembling the jet by the complementary Bézout identity. In the case of vanishing derivatives at the target, the full fixed short-row determinant excludes a singular reduction before the auxiliary form is chosen. The selected pairing is nonzero. Outside the base of $\theta$, the cost in $A_\alpha$ is at most $(2L+1)P+L^2P\le L^3P$ by counting digits and positive-slot energy separately. Hence $L^3<3k/4$ and $2L+2<k/12$ give the required savings on both terms of $F_a$ even after rounding. In the two jet systems the expression $U-Z'=\xi_0^P-u$ admits at most $J_0$ factors of either kind. This explains the degree $2J_0$ and why $m_0^{T-2J_0}$ really divides the second polynomial. The same coefficient matrix acts against every label, with the jet inverse taken only at the target. All exceptional integer numerators may therefore be fixed before the common prime is chosen.

Here is an additional elementary bound for the finite proof. For a minimal primitive putative $X^r+Y^r=Z^r$ with $r\ge5$, one has $X\ne Y$ by coprimality and $Z^r\ne2$. Thus one base is at most $Z-2$ and the other at most $Z-1$. In fact $Z>2r$. If $Z\le2r$, put $t=i/Z$ for $i=1,2$ and expand $(1+t+t^2+t^3)^r$ through degree three to obtain
$$
 (1-t)^{-r}\ge1+rt+(rt)^2/2+(rt)^3/6 .
$$
For $i=1$ the quadratic truncation alone gives $13/8$, and for $i=2$ the cubic one gives $8/3$. The ratio of the power sum to $Z^r$ is at most $8/13+3/8=103/104$, impossible. These are integer inequalities after clearing denominators. Consequently one may replace the rectangular enumeration by $Z^5\le K_{\rm F}$ and $(2r+1)^r\le K_{\rm F}$ in addition to the manuscript bounds. This is optional and does not change the need for the external success check on a closed finite proof.

## C6. Exponent and optional improvement

In [F 1802–1823](../F.tex#L1802-L1823), A 3850–3878, $R=2^{152}$, $B=2^{936}$, $RB=2^{1088}$ and $\log_2(X^3)=60RB+2808<63RB<2^{1094}$. Since $X^3$ is integral, $X^3+1\le2^{2^{1094}}$. Exponentiating gives $2^{X^3}\le D_{\rm F}/2<\log K_{\rm F}$. Lowering $1094$ to $1093$ with this same cubic comparison fails because $60>32$. However the actual height condition used is $H>\exp(10000X)$ in F:room, which already follows for $1093$ since $\log_2(20000X)<20RB+951<32RB$. This distinction concerns two different sufficient conditions.

The [optional TeX insertion](contacts.tex) goes immediately after §7. It proves a stronger radical bound using $s=1024$, $R=2^{62}s^6$, $B=2^{16}R^6$, $n=Q^2$. The sufficient thresholds of A 720–731 are a particular choice. For this variant the relevant proof is the sequence of inequalities in A 2974–3185, checked directly in the insertion. The smaller sign list uses the whole field square once. The contact gain uses the new $10\log2$ in $D/\tau$. In particular the original requirement $12\log2$ is not silently retained. For the altered geometry the margin in units of $R^2$ is at least $85/4-16>0$. The same cubic comparison gives $874$, while the exponential comparison gives $873$. Neither the previous result nor its fixed box is being silently redefined. No edit is required for the printed $1094$ statement.

## C7. Exact checks

I used [the independent check](contacts/check.ps1), with [exact output](contacts/output.txt), under PowerShell 7.7.0. From the directory containing `F.tex` run

~~~powershell
$got = & ./Review/contacts/check.ps1
$expected = Get-Content -Encoding UTF8 -LiteralPath ./Review/contacts/output.txt
if (($got -join "|") -cne ($expected -join "|")) { throw "Different integer check" }
~~~

The script constructs seventh partial sums by Horner recurrence with integer numerator and denominator. At $69/100$ the exponential remainder is bounded by twice the eighth term. The harmonic, weighted count, derivative, contact and elimination tests clear the denominators of the inequalities in C3–C5. The mask test checks $8sR>(8s+1)(\kappa+1)128sW_0$. The geometry and gap tests check $6\cdot200^2<2^{18}$ and $85B/R^6>16\cdot2^{18}$. All comparisons of towers use only integer exponents. The negative controls reject the stronger tail constant $0.173$ by this Taylor test, the lower sufficient gap margin with $B/R^6=2^{15}$, and equality in a strict sign check. Failure of a sufficient test by itself says nothing about optimality. These checks neither enumerate the finite box nor test the unbounded polynomial identities by sampling.

|Artifact|SHA-256|
|---|---|
|[Script](contacts/check.ps1)|`f43f39af89f57174c09d0613576ddfaf85df08769733e454d27b129ed4eb7803`|
|[Output](contacts/output.txt)|`1833313aa3f07c1ae33413d690281960d8c8e45ab51678fe24ee4ab5eee9e41d`|
|[Optional corollary](contacts.tex)|`7e4b20c98004fd2ba69d856de6d3b456fd19d54c153787f11e9e4052b42fc177`|

The optional corollary is a separate mathematical refinement. The proof of F-T2 with its stated cutoff requires only the original column of parameter checks. The external source verifications for the price and induction principles and for the closed standard box are outside this check.
