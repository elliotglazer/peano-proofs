# Determinant multiplicity, polarization and Hasse interpolation

## Scope and texts

This is an independent application check of [F §§3–4, 6](../F.tex) and their uses in §§5 and 7, in the [FLT assembly](../flt.tex). The relevant claims in the [record](../F-record.md) are F-A05–08 and F-A10–11, with the interfaces to F-A09, F-A12–13. I checked that the same auxiliary prime can be used for all three constructions, with sizes and cutoffs computed in the order required by F-T3. The index of the radical inequality is three, $s=4096$, $P=p^{s-1}$, $L=2^{s^2}$. Input dimensions, heights and primes can be nonstandard. This check assumes the price lemmas of §2 and the finite comparison rules of §1.1 as stated. The proof of those price lemmas, conservation and the bounded Fermat argument in §8 are outside this check.

The following are SHA-256 hashes of the source bytes examined.

| Text | SHA-256 |
|---|---|
| [Assembly](../flt.tex) | `d69446654f1879d80b3c1335346572bcfeeecacc0592678a5d8127784165b0ca` |
| [F, after the check](../F.tex) | `d0ca211781e709035d00130e162b37231fc7a6320cd03b81acee3ad0236b6ce0` |
| F, initial text | `7869596fc3f80f80b488067f0109975605633a54a72f1da7e7b643ab97ea51f7` |
| [A, abc4.tex at v1.28.0](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/abc4.tex) | `400e234a3984c40bd892b814810b85e19398d6308820e008369d948603ea906e` |
| [Application record](../F-record.md) | `8f0d701c8e7f2344fc17fd80971b1345d6c12b3ad7935a00ffde16d69bbb8fdb` |
| [Working notes](../F-notes.md) | `c61a35b1f7b2b0624dfc9f082b9bf150add11e1f610823cd6cb0b4ece399d40f` |
| [Feasibility](../FEASIBILITY.md) | `9eed3231f016fe2672c3dd9acd89d714cf5ab53099f462ca2efc0c6f24c08349` |

The only change to F between these hashes added “nonzero” before “nonunits” at line 2339 in §8. All passages checked here agree. A has Git blob `8a379b4ea17354153cb066ea04297cb9fe59bae1` at the linked revision. The line numbers below refer to these files. Prior issues [ABC-F04 and ABC-F06](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/abc/FINDINGS.md), [WT4-A02–05](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/abc-three/four/checks/wt4-author.md) and [WT4-P01–03, P05](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/abc-three/four/checks/wt4-polar.md) identify the distinction between the two degrees, the two rank estimates, and the dependence on the prime. I used the actual coefficient arguments in A. The supplementary bounds below require no external theorem or computational experiment.

## E1. Three contacts and simultaneous derivatives

F 443–496, 1480–1607 use A 428–613, 3188–3480. The ghost division works coefficientwise over the integers. If $\varphi$ raises the input variables to the $p$th power, $F^p-\varphi(F)$ is divisible by $p$, and raising congruent expressions to the $p$th power increases precision by one. Thus all terms from slots $i<j$ cancel to precision $p^j$ in the numerator at slot $j$. The same comparison to precision $p^{j+1}$ proves the product of pure slots in characteristic $p$. Its energy cost is at most $p^j ip^i+p^i jp^j=(i+j)p^{i+j}$. Constants cost zero. Products and sums therefore preserve the energy bound through all three changes of variables and their inverses, and through $M=G^e$.

For the count take $t=\tau P$, $r=1-1/t$ and the truncated geometric lists of F with endpoint $R'>(2s+1)2AP+4t^2$. No reachable exponent equals $R'$. Slot $j>0$ of weight $w_j=p^j$ has mean exponent $q_j(1-q_j^{R'})/(1-q_j)$, $q_j=r^{jw_j}$. Bernoulli gives total weight loss from $t\sum_{j<s,\,j>0}1/j$ at most $\sum w_j+(t^2/R')\sum 1/j^2<3P$. Conditioning on the other slots and summing the first-slot tail gives the bound $(s-1)e^{-g/t}$ for $\Pr(W>g)$. The remaining moment factors are bounded by $j/(j-1)$ including endpoint mass, since a finite geometric sum with its remaining mass at the endpoint is bounded by the full ratio in A 3327–3335.

For a fixed pair of positive-slot lists, a surviving marked weight $(D+i_0)P+h$ fixes both output base exponents after taking the power. A violation requires $W>DP+e(i_0P+h)$. There is one candidate per $h$, so the geometric denominator is $1-\exp(-e/t)$. The $e=1$ term pays for the positive-part tail of the first exclusion. It imposes no power condition. The strict margin of F 1577–1592 includes $1/\tau$ for the ceiling and $3/\tau$ for mean loss. Using $6/t\le6/\tau$ leaves $(864\tau-713200)/(10^5\tau)>0$ by subtraction. The weighted surplus thus selects an ordinary energy cutoff by finite summation by parts. All equations above it vanish on the selected input set, so row reduction finds a nonzero polynomial.

For $p>2s$, $Y\mapsto Z^e$ is injective on the coefficient ring in each $G_0$-degree by successive highest terms, with new-slot coefficient $eZ_0^{(e-1)p^j}$ for $j>0$. This proves contact upon replacing $M$ by $G^eY$. In $F(X+\Xi)$ keep $M(X)=G^eY+\Delta$ and the complementary coordinate free. Scaling $\Xi,\Delta$ by $[G_0]^{3s}$ makes the marked coordinate divisible by $G^e$ in the Witt ring, since $(G-[G_0])^s=0$. Slot $j$ acquires the scalar $G_0^{3s p^j}$ on each increment variable. Removing it costs at most $3s(3s+1)P$ in the base exponent. In particular the assertion includes the derivative of largest permitted weight and independent $\Delta$-weight $P$ together.

## E2. From a qualitative identity to a determinant over the base

**First descent.** In F 1608–1653 and A 3482–3569, $\mathcal D=\partial_z-z^{p-1}\partial_y$ at the last two slots has $\mathcal D^p=\partial_y$. The iterate is a derivation by cancellation of the intermediate binomial coefficients. Testing on $y$ gives $-(p-1)!=1$, and all other generators map to zero. For $r=\deg_y G<p$, a dependence at iterate $j\le r$ would make the span through $j-1$ stable. On the coefficient field $\mathcal D$ acts by $\partial_z$, so updates use the quotient rule. After at most $pr$ updates that span contains the $r+1$ independent ordinary derivatives in $y$ by their leading terms. The strict inequality $r<p$ matters, as $G=y^p$ would defeat the argument. The coefficient determinant is nonzero and column expansion expresses it in the displayed iterates with polynomial multipliers.

At length $d$ each removal replaces $a$ by $a(1+a)$ for the degree factor in units $P'=p^{d-1}$. Taking $p$ larger than the sum of the successive factors makes the combined derivative cost at most $P'$. For the shorter tuple $Z$, reduce increment powers individually modulo $\Xi_i^p$. Both the change to ordinary slot differences and its triangular inverse send the increment ideal into itself and preserve these power relations by Frobenius. Translation of ordinary differences by $Z$ gives a unitriangular change on the exponent box. Hence the coefficients $H_I^p$ of the residue decomposition of the shorter result are recovered through derivative weight $2(P'-1)$. Choose one nonzero $H_I$, and raise its shorter identity to the $p$th power. The cost is at most $3P'$ plus $p$ times the previous cost. For every multiplication of a derivative by a polynomial the product rule differentiates the multiplier also, and composition adds derivative weights by the formal sum of two increments. Back substitution therefore gives an actual identity $1=\sum A_u u$ in $k'[Y]$, $u$ ranging through $\mathcal U$ of weight cutoff $3(s-1)P$. Here $k_0=\mathbb F_p(t)$, $k'=k_0(x_1,x_2)$, and $Y$ consists of the $m=2(s-1)$ positive slots. Only the prime threshold pays for the sequence of degree factors.

**Reduction and the two finite lists.** In F 1655–1732 and A 3571–3707 the reduction of a list of length $b>d$ in $d$ variables uses an ordinary degree bound $r$ and $D'=(1+br)^d+1$. Products indexed by $[0,D']^b$ outnumber even the box of possible output monomials $[0,brD']^d$. The resulting nonzero relation has positive degree $h$. Its leading form at last coordinate one remains nonzero, since that coordinate's exponent is determined by the others. The grid $1,t,\ldots,t^h$ supplies pivot constants in $k_0$ even for coefficients in $k'$. Products of length $h$ reduce to shorter products or ones with a reduced factor. Two indices $h_1,h_2$ compose at $h_1+h_2-1$, since at each of the first $h_2$ replacements at least $h_1$ untouched factors remain on entering the replacement. The list length strictly decreases. For the first use, the initial $Y_i^{a_i}$ are protected by the stopping length $m+1$. The $v_i$ are combinations over $k_0$, so clearing denominators in the bases is unnecessary for these $v_i$.

Use the translated list and $G_i$ of F, with $g=(2A+1)P$, $a_i=g/w_i$, and $\gamma_0=2AP$. For reduction modulo all $G_i$ use the **assigned** weight of a term with $h$ factors $z\sigma u$, namely $\operatorname{wt}\nu+gh$ on multiplying by $\Theta^\nu$. For the reduction index $n'$, if $b\ge(n'+m)g$ then the remainders $\nu_i\bmod a_i$ have total weight below $mg$. Extract $n'$ blocks, replacing pure blocks by $\sigma(Y_i^{a_i})$ plus terms of lower weight. Products with any translated reduced factor lose weight, since the difference from the matching relation has $\Theta$-weight below $g$. This proves the reduction to $b-1$. For $b_0=(n'+m)g-1$ and $b_1=g+\max\deg_\Theta\sigma A_u$, the table through $b_0+b_1$ suffices for multiplication by $z$ on the list through $b_0$, by the identity for one. In particular its matrix has coefficients in $k'[Y]$ without division by a polynomial involving $Y$. The adjugate argument works on this possibly redundant list containing one. Clearing denominators gives
$$
 M(z)=\sum_{i=0}^m H_iG_i,\qquad
 0\ne\operatorname{lc}_z M\in k_0[x_1,x_2].
$$

**An explicit second cutoff.** F 1734–1754, A 3709–3740 require normal forms modulo $G_1,\ldots,G_m$ alone. Write
$$
 W=\sum_i(g-w_i),\qquad
 U=W+g+\max_{0\le i\le m,\,H_i\ne0}\deg_\Theta H_i ,
$$
using weighted $\Theta$-degree. It suffices to tabulate normal forms through $U$. Indeed a basis monomial $\Theta^\nu$ has weight at most $W$. Each pure block replacement lowers weight, and conflicting choices on distinct indices commute upon replacing both original blocks. Equal indices give the same monomial replacement. Induction by weight thus kills every monomial multiple of $G_i$, $i>0$, whose first block fits this cutoff. The identity above times a basis monomial fits it. Reducing $H_0\Theta^\nu$ first and then multiplying by $G_0$ also fits, since $\deg_\Theta G_0\le\gamma_0<g$. Every intermediate replacement difference times $G_0$ therefore reduces to zero within the same table.

Writing $T(H)$ for columns obtained by reducing $H\Theta^\nu$ gives the finite matrix identity
$$
 T(G_0)T(H_0)=M(z)I_{D'},\qquad D'=\prod_i a_i .
$$
This proves the required divisibility by taking determinants. Additivity of total $Y$-degree on the two nonzero leading coefficients forces $R_*=\operatorname{lc}_z\det T(G_0)$ into $k_0[x_1,x_2]$. Column $\nu$, row $\mu$ costs at most $\gamma_0+\operatorname{wt}\nu-\operatorname{wt}\mu$ in old variables by joint homogeneity and reduction. The differences telescope in every permutation, bounding $\deg R_*$ by $\gamma_0 D'$. The size of $U$ does not enter that estimate.

## E3. Multiplicity and its use on the labels

F 1755–1799 uses A 3741–3843. Let $J_0$ here denote the derivative ideal through weight $(3s-2)P$. Extracting through $\Theta$-weight $P$ from $\sigma u$ lands in $J_0$, since $3(s-1)P+P=(3s-2)P$. Each multiple of a defining relation has the same property, since the pure block has weight $g>P$. Thus in every row of weight $\le P$ all entries are in $J_0[z]$, including after normal form reduction. Expansion by permutations and extraction of the leading coefficient give an explicit product representation in $J_0^u$, where
$$
 u\ \ge\ \prod_i\big(1+\lfloor P/(mw_i)\rfloor\big)
 \ \ge\ \prod_i P/(mw_i).
$$
The coordinate box fits the basis even when $w_i=P$. In particular $u>0$ and
$\deg R_*/u\le 2A[m(2A+1)]^mP$.

Now use the second list reduction on $z$ times the generators in $m+3$ variables. Extracting the highest possible $z$-power at the reduction index $h+1$ kills all shorter products. Iterate the resulting formula $J_0^{h+1}=J'J_0^h$ on generator products. Take for instance $q'=p^{h+u+1}$ and $l=\lfloor(m+4)q'/u\rfloor$. Then $lu>(m+4)q'-u>(m+3)q'+h$, so every summand of the expanded representation of $R_*^l$ contains $q'$ copies of a single generator of $J'$. The $q'$th powers of its scalar coefficients remain in $k_0$. The original derivatives have coefficients in $\mathbb F_p$.

Explicitly, with $Z=(x,Y)$ let $P_\delta$ send $Z^{\delta+q'\eta}$ to $Z^\eta$ and all other monomials to zero, $0\le\delta_i<q'$. Directly
$$
 P_\delta(H F_\alpha(Z^{q'}))=P_\delta(H)F_\alpha(Z).
$$
Choose $\delta$ from a nonzero coefficient after collecting the left side. Distinct occupied exponents in this class stay distinct. The new left side is nonzero of degree at most $l\deg R_*/q'$. Taking a common $t$ denominator and one surviving $t$ coefficient preserves the identity over $\mathbb F_p$. This avoids inverse Frobenius on the imperfect field. Project homogeneously, then differentiate in the two bases by a componentwise maximal occupied residue pair modulo $P$. In $(x+\xi)^{P\eta+\delta'}$ the requested exponents below $P$ must come entirely from $(x+\xi)^{\delta'}$. Only the chosen pair survives and has coefficient one. The cost is at most $2(P-1)$, leaving the cutoff within $3sP$. The degree factor fits $L$ since $(m+4)2A[m(2A+1)]^m\le(6s^5)^{2s+1}$ and $(2s+1)63<s^2$. Homogeneous matching bounds the multipliers as well, even after padding by a power of $x_2^P$.

At F 2041–2129 and A 4053–4239 these are the **same** derivatives as in E1. Dividing the low $\Delta$ coefficients before substitution is legitimate even if the substituted base vanishes. The ring difference vanishes at the label, so terms above weight $P$ disappear on the required jet by the increment bound. In the vanishing case the nonzero homogeneous binary form pairs with one of the integer rows because their fixed determinant survives at $p$. The total excess of the two restored vector degrees is $\Lambda P$ together. The multiplier costs at most $LP$ in the digits other than $\theta$ at fixed $\theta$, by separate homogeneity on every occurrence of the ring-linear digit sum. Positive slots of $\theta$ are charged to energy. Splitting off $\theta_0^{kMP}$ thus leaves the low part within $kMP+L^3P$. The order-$2J_0$ Taylor expansion in F 2131–2189 uses the new meaning $J_0=\lfloor\rho T\rfloor$. Each term above that order has too many Witt base powers $\xi_0^P$ or too many ordinary increments in the product jet. This preserves the two representatives simultaneously for all integer labels.

## E4. Polarization with a finite choice of exceptional primes

**Freeness.** F 549–665 uses A 781–1041. In the sign construction the four-distinct sum-zero case has nonzero cube sum by the three pair sums. For two odd multiplicities the two-index cancellation applies, including a triple occurrence. Thus one gets the second moment and the upper bound three for the normalized fourth moment, also if the zero field element is a column. For cap $q'$ the Koszul argument only uses $d_0=\lfloor c_1nq'\rfloor$, $c_1=10^{-4}$. With monomial squared length
$\prod_i\big(u_i!(q'-1)!/(q'-1-u_i)!\big)$
the coordinate commutator is $q'-1-2u_i$, including at the truncated top. The moment bound charges deleted rows and $u_i/q'$ separately, giving
$$
 (q'-1)(1-1/50)-2q'/50\ \ge\ 0.9(q'-1)
$$
for every $q'\ge2$. The exterior contractions count each wedge basis vector its exterior degree times. Thus rational Gram projection proves exactness in positive exterior degrees. Alternating dimensions and quotient lifts give the square bijective generating maps. Avoiding their determinant numerators, denominators and the surviving column minors is a single finite condition before $p$, for every deletion and all three caps.

**A direct determinant specialization.** This also verifies the descent in F 632–648 without any numerical choice of the deformation parameter. In a truncated free presentation through $D'$, one can choose the homogeneous generators from the ambient coordinate basis. Indeed their classes must form a basis modulo the positive-degree source action in each degree. Pivot on coordinate classes to obtain such a basis. The new lifts span by increasing degree, and have the same counts so all generating maps are square. For each deformation in A 959–988 the change at nonzero parameter on the input and output monomial bases is diagonal by powers of $t$. Hence each generating matrix using these coordinate generators has determinant over the Laurent ring equal to a power of $t$ times the original determinant. Nonvanishing at zero forces the original determinant to be nonzero. The same coordinate list works. The two bases at the intervening additive stage differ only by nonzero digit factorials. This proves the descent twice using finite polynomials.

In detail, the first scaled laws have exponents $jp^j-\operatorname{en}(\text{term})$, positive for nonlinear terms. After specialization, a digit extracting exponent $p^h$ in slot $j$ has weight $p^{j+h}$ and $p$th power zero by the binomial coefficients. The second deformation gives image terms of length $b$ the factor $t^{b-1}$. The remaining terms are the sign forms since the coefficients satisfy $a_{ij}^{p^h}=a_{ij}$. Both deformations commute with the channel cap. Take $p>\max(sq,c_1nq)$. In the further quotient imposing exponent below $q'$ at each top digit, the maximum in slot $j$ is $q'P-p^j$. All such monomials fit. Each omitted channel in the kernel filtration costs at least $q'P$, so the contributing pieces omit at most $|I_0^c|+D'/(q'P)$ channels. At weights below $P$ use independent column completion, preserving the $p$th power ideal. At weight $P$ the relevant ordinary cutoff is at most $d_0<p$. Tensor the generating maps and lift through the finite filtration by adjoining submodule generators to quotient lifts.

**Capped sum.** F 666–735 uses A 1043–1308. A shifted equivariant lift is obtained on free generators by the degree-$e$ invariant functional killing all positive source products. This includes the case of output extraction degree below $e$, where the dual map vanishes. A corrected lower-degree map extends by keeping its values on all generators already in range. In the coefficient at the exact heavy monomial on $S$ a positive translation of weight $r$ would give capped sum $\phi-r$. Lower-degree images exclude this on the right. Losing weight on $S$ or losing a further overflow on its complement would lower the capped sum by less than $r$, forcing a source below $\phi$. Thus the tail is invariant, including all Frobenius orders.

Within that tail take the maximal number of channels above $B_1=sq_1P$, then maximal total weight there. The same coefficient check yields an invariant on the remaining $I_0$, and subtracting its lift strictly reduces this pattern. For $q_1=\lfloor b'/(2s)\rfloor$ and $q_2=\lfloor q-b'/s\rfloor$ the two freeness budgets divided by $n$ are bounded by
$$
 4\cdot10^{-12}/s^2+6\cdot10^{-12}/s,\qquad
 4\cdot10^{-12}/s^2+2c_1/3 .
$$
Both are below $c_1$, since $b'\ge10s$, $q_2\ge3q/4$ and the total cutoff is $c_1nqP/2$. Use the same $I_0$ for both head lifts. The first transfer of weights $h_i$ strictly improves the capped sum by $\sum_i\min(h_i,t_i-B')$ if any transfer occurs, because $2B_1\le B'$ and $t_i>B'$. With no transfer the second lift alone improves it on every nonleading term. The full bound is $2B_1+B_2\le sqP$. This proves termination by scanning the two finite ordered pattern lists, with exact monomials breaking ties. One linear map on the degree basis commutes with all constant right matrix products.

## E5. Interpolation as the packet dimensions grow

F 738–829 uses A 1310–1529. At step $w$ and slot $j$ the degree is $wp^j$, while the extraction order counts $p^j$. The mask factorization successively splits the slots after subtracting shorter paths. Full increments give the same span by the order bound on normalization. Conjugation by a fixed right subgroup element respects order in both directions. The translation matrix on step-graded polynomials is unitriangular because setting the translating mask to the identity recovers the top part. Restricting to the same monomials on both indices preserves this property. Hence the common projection splits each packet, independently of its centre. With $W_0$ variables the sums of the increment weights are at most $W_0P$. Counting ordinary exponent tuples by their quotients and remainders gives F's two ratios, in particular $d_V/b\le (2L_0/a_1)^{W_0}=C_{\rm dim}$ uniformly in $p$. The decoder products cost $(s^2+sa_1)qP$ in step degree per channel. Unrestricted extractions cost at most $b'P$ each in capped sum, hence the total consumption $\le3\beta n b'P/2<\Psi$ permits one decoder at each output tuple across all labels.

**Degree compression and sample columns.** At F 897–950 and A 1622–1766 the Teichmüller lift of a sum can have low increment powers in high slots. Moving $h_u=e([x+u]-[x]-[u])$ through the increment by conjugation retains the lower bound in the increment variables alone. After multiplying by $e([u])$ the bound holds jointly. If $A(T')=(T'-t)^{P-1}v(T')=\sum_{i<P} T'^i A_i(T'^P)$, then for $x\in\mathbb F_p$
$$
 [u^{hP+P-1}]A(x+u)=[u^h]A_{P-1}(x+u).
$$
Indeed $(x+u)^P=x+u^P$ and $i<P$ forces $i=P-1$ to reach that residue. Thus $A_{P-1}$ has degree at most $L_0q$ and value $v(t)$ at $t$. Its samples through order $\nu-1$ lie in the enlarged packet since $\nu/q\le\sigma$.

For $p>m$, the nodes are distinct and the local powers $(X-j)^\nu$ coprime. Hasse samples give invertible interpolation even without any factorial divisions by sample orders. The $m'=m-\lceil L_0 q/\nu\rceil$ selected nodes reserve enough degrees since $(m-m')\nu\ge L_0q$. Multiplying each compressed vector by each corresponding scalar interpolant gives $m'\nu b$ independent columns, by the first nonzero sample at each selected node. Both ends of the transition are in the enlarged packets. If $b_+=b(a_1+\sigma)$, restricting the two spaces costs at most $2m\nu(b_+-b)$ dimensions. Dividing by $m\nu b$ bounds the loss by
$$
 1-m'/m+2(b_+/b-1)
 \ \le\ 2\sigma+8W_0\sigma/a_1 .
$$
Here $W_0/q\le\sigma$ and $2W_0\sigma/a_1\le1$. The normalization uses the actual packet dimension at the chosen prime.

The node denominator $[j!(m-1-j)!]^\nu$ divides $(m!)^\nu$, and each inverse coefficient through order $\nu-1$ costs a divisor of $(m!)^{\nu-1}$. Thus $(m!)^{2\nu}$ serves the entire layer. Each inverse-series factor has coefficient sum at most $\sum_{i<\nu}\binom{\nu+i-1}i\le4^\nu$. Multiplication, shifting and sampling at a node plus a formal increment bound the absolute row sum by
$$
 m\nu (m+1)^{(m+1)\nu}4^{m\nu}(2+m+S)^{m\nu}.
$$
Including the common finite-place denominator gives the coefficient $10$ in F's row height. A maximum over labels at each place preserves this estimate.

**Helper correction.** In F 952–969 and A 1768–1817, $b_{\rm sim}\ge1$ makes the correction unitriangular in monomial coordinates. Terms of order $u\ge b_{\rm sim}$ vanish at $t_0-t$ modulo $\ell^{b_{\rm sim}}$. The $u$th coefficient of a sample row of order $h$ is $\binom{h+u}u$ times row $h+u$ for $h+u<\nu$. The discrepancy has this exact row relation since the output section is constant over the orders at the node. At most $mb_{\rm sim}$ block rows can escape the original span. The extra rank divided by $m\nu b$ is at most
$$
 \frac{d_V}{b}\frac{b_{\rm sim}}\nu
 \le 4e^R n e^{-9X}<e^{-8X}.
$$
This uses $\nu\ge qe^{-X}/2$ on corrected layers. The coefficient pairing costs at most $\ell^{b_{\rm sim}}$ at infinity. All finite denominators remain valid because $m\nu\le 6Re^R H^{5/3}<H^3<\ell$ throughout.

## E6. Order of choices and the two ranks

F 971–1181 invokes A 1819–2111 and 2972–3184. The grid of candidate indices through $160s\lceil H\rceil+1$ suffices by Bernoulli. After the endpoint tests one forms every aperture, then every floor $\nu$, then every ceiling $m$. The subpath starting at $L_{\rm sk}$ still uses $L_*=L_+$ in the aperture. In particular $\sigma\ge e^{-RB/32}/\sqrt{20H}>H^{-2/3}$ for the expansions, and the fixed repair aperture satisfies the same lower bound. The path height sum uses $\sum L/\sigma_L\le e^{L_*/32}L_{\rm fin}/(\sqrt{r_0}-1)$, avoiding a multiplier for the path length. The exponential loss terms decay by at least a factor two per step. Only the central path adds $e^{-X}$ at every step, and has at most $500RX$ steps per direction.

For an originally matched edge, the new mask difference is zero modulo $\ell^s$. A step-$w$ entry splits into $w-1$ copies of $\ell$ and a quotient still divisible by $\ell$, since $w\le s$. For each elementary shift the offset pairing uses $h''=h'u_0e(j')u_0^{-1}$ at both ends. Taking the inverse of the same completed permutation makes the corrected block congruent to the identity on every repeated index. Independent completions could leave a nontrivial permutation even when the corrected block is the identity. Each layer works in parallel on these repetitions. Using A 3099–3182 the conjugated offsets fit log size $e^{-370X}H\le L_b/2$. Hence the boundary charge from both ends is at most $4s^3 e^{-L_b/2}$. At most $e^{4R}X$ layers of joint cost $\le R^5qe^{-369X}H$ per channel give the stated helper allowance by $nq\le e^RT$. The three path products, one extra box and one repair repetition give the common length with $\log D\le H$.

Factor $R_{ij}=Q_{ij}P_0$. The part $(Q_{ij}\otimes I_V)\Delta(P_0)$ vanishes on one common kernel for the stacked horizontal rank at F 1384–1400. The other part only needs the per-label rank bound. For the vertical rank return to the unsplit blocks $R_{ij}[y,x](F^-_x-F^+_{ij,y})$ to obtain the span of at most $m_-+m_+$ sections per channel and label. This is why the common kernel estimate is compatible with the small vertical rank.

Before selecting $p$, take the maximum of all node counts, the prime bounds in E1–E4, the absolute values of the products of required nonzero denominators and determinant numerators, and the target modulus and absolute row determinant from F 2043–2045. All are independent of $p$. For F 1338–1354 take also $p>1+L_0q$, so $b\le d_V\le p^{sW_0}$. The powers in the format bound are therefore fixed before invoking the common prime lemma. The later coefficient and rank constructions are performed at that one prime. Tables verifying each successive identity have finite local checks. The induction is on existence of a completed prefix, including all multiplier records. It never asserts an inductive hypothesis about every later prime.

**Verdict.** I found no remaining mathematical defect in these applications. No TeX change is required. The cutoff $U$ in E2 and the coordinate determinant proof in E4 supply direct finite alternatives for the two most delicate uniformity steps. This verdict is limited to the claims and inputs stated above.
