# Fixed dimension and infinite height

Second cross-check of [S 20275–20855](../../isigma1/schanuel-isigma1.tex#L20275-L20855), 17 December 2026. S SHA-256 `65de1535b2516f7de44c7e2b4fa46ebc923881169331d4c3bca2d01c6b3498e3`. The [companion note](finish.md) pins E, P1, P3 and the question list and treats conservation, proof enumeration and the exceptional-input citation. This note checks S-10/11 at the infinite-height interface and the part of F-08 preceding the exceptional inputs. The scope is the proposed paper proof with the same earlier inputs as that note.

**Finding.** I find the estimates sufficient at the stated exponents. Two tempting shortcuts would be incorrect. Changing to a primitive relation-line basis need not be tempered in the given gauge. Also $v_*/\log k$ need not be negligible at the outer cut. S avoids the first shortcut by retaining induced gauges and the second by bounding only the number of grades on the last, smaller band. Below I check those points and the dependence on the height in the rest of the argument.

## XH-1 · The cut and which kind of induction

If the stronger tail has no proof for any standard cutoff, compactness and elementary extension give one saturated countermodel with $D+H$ infinite. The $F_5(K_4(D+1))$ theorem disposes of every infinite $D$, even if the height is standard, since $K_4$ is standard. In the remaining model $D$ is standard. Prove the assertions restricted to **all infinite heights in this model** by external finite induction over $r=-1,\ldots,D$ with standard successive exponents. There is no claim that the infinite heights form a predicate of the weak theory. In the induction step take standard $X\ge\max(D,c,2^{20})$, $C=F_2(X)$, $Z=2H$, $k=H^{\lfloor C/4\rfloor}$, $\gamma=1/(10^4(c+1)^2)$, $H_1=\lfloor k^\gamma\rfloor$. For every fixed finite list of standard iterates one can first take standard $Y$ sufficiently large for the lower bounds and still below $\log H$ after the iterates. Saturation gives infinite $Y$ with $I=I_8(Y)<\log H$. Then $2H\le H_1$, $H_1^c\le k^{1/100}$ and $k^4\le H^C$. In particular passing to the previous assertion at $H_1$ is legitimate.

The difficulty is the other alternative. Here $\log Z/\log k$ can be bounded below by a **positive standard** number. Thus one cannot simply cite the sheet lemma with its subpower hypothesis. In what follows I use $r$ for the number of free coordinates and $r_k=\log k$ for the scale. The symbols $s,h=s+1,d,m,q_*,\lambda,\tau_0$ are from S 17972–17977 and 18197–18203. They are standard. The arbitrary standard constants allowed in intermediate estimates are independent of $H$. They may depend on the fixed templates but never on a subsequently chosen witness degree or the number $N$ of simultaneous copies.

## XH-2 · Counting the indices and controlling the two bands

S 20343–20508 against P1 13136–13345, S 14070–14125, 14174–14255, 14546–14781, 17654–17698, 18521–18547 and 18609–18625.

1. The full step of either template is zero, the top is at most $m$. In a request for a vector of index $j$, loss $\ell\le j$, the word truncation is $\ell+1$ per factor. There are at most $d$ multiplicative factors. Put $L=d(\ell+1)$, or $\ell+1$ for a single path. A commutator of order $p\le\ell+1$ tensors with $p$ upper graph lines, each made from two length-one arcs with one positive shift. A shift by $+1$ uses projection to the loop at a split endpoint and the inverse Tate factor. The loop of reference degree $-1$ cancels the inverse of reference degree $+1$. A negative shift uses the constant section of reference degree zero. In either case the reference degree on the shifted unit is zero. A jump before aligning the active index has $-L\le i\le p$, so shifting it to $j$ requires at most $L+m+p$ units.
2. The binomial divisibility test on the slots $\pi^i u$ uses $(\mathrm{shift}-\pi)^{\ell+1}$ on successive windows, each with $\ell+2$ entries. The number of slots can far exceed $\ell+1$. A label $\pi^i u$ is a witness entry. Its exponent indexes a slot, leaving the tensor length of the test unchanged. Intersections over losses use the diagonal, and the stepwise sum over the chosen vectors uses addition. Neither operation tensors the previously accumulated result with the next test. Even allowing double length for coefficient tests, $L+4p+4(L+m+p)$ with $L$ doubled is $<R=10^4(d+2)(m+2)$. Clearing inverse Tate factors on each expanded term with the common twist $M_0=R$ keeps all indices within $3R$. This includes the scalar indices $0,16d$ before twisting.
3. Use the central maps in length coordinates before analyzing actual arithmetic lines. They preserve length with the indicated shifts. The bounded-angle comparison after scaling and its inverse have bounds depending on the fixed templates. On central subspaces and quotients one uses the induced gauge and a nonzero minor on each degree of the fixed rational map. One may flatten before undoing the length scaling. Thus fixed presentation constants are absorbed by one spare power of $k$ and $k^{4R}$ suffices at this stage. A rational isogeny of fixed index per summand costs $O(1)/r_k$ after normalization. Applying a fresh dyadic enlargement along every slot of an auxiliary list is unnecessary.
4. On the second flag restrict each path block to the line with $y$ coefficient 1. This is split over the integers. For a relation $\prod x_j^{a_j}=1$ at width $w_1$ use $b_{w_1}$ from $\prod r_j^{a_j}=\zeta_{w_1}^{b_{w_1}}$. Writing the phase of $r_j$ as $t_j$ in the chosen log basis and that of the primitive root as $u$, one gets $\sum a_jt_j-u b_{w_1}\equiv-\sum a_j\log x_j/\theta$ modulo $2^{w_1}$. Thus even when the arithmetic marks are large the analytic line uses only the indicated bounded-angle correction. The exponent and correction bounds below make its entries at most $k$. A generator $(1,n)$ of such a line in a Euclidean plane may have norm comparable to $k^\alpha$ and its normalized log need not vanish. Keep this norm, as in S 20440–20451. The identification of the underlying group by a unimodular change is different from a claim about tempered equivariance.
5. For the actual unit graph, its coordinates may be written $(Q,x,Ux)$ with $x$ all its retained unit variables. The diagonal products are imposed on **active steps** by the second flags. The graph itself equates the prescribed integer expressions in the unit variables and does not refer to $Q$. Subtracting $Ux$ is split, with inverse adding $Ux$, even on a finite cyclic band. In the initial orthogonal sum gauge, the infimum over $x$ at fixed $Q$ is attained at zero, giving exactly $\|Q\|$. Replacing that initial gauge by a uniformly tempered equivalent one changes this statement by at most the same factor on the quotient. The active projected flag uses solutions of the jet equations. It cannot be computed by setting $x=0$. This difference is what permits simultaneous control of the lattice and the ranks.
6. Work on a large common band of standard radius $B_1$ chosen for the finitely many template types and the polynomial basis and gauge allowances. These allowances are uniform under taking orthogonal sums of $N$ copies, by XH-5 below. Increase the marking width in advance, keeping **all** lifts of each packet. On projecting to $Q$, pass to the desired inner band by a prescribed subquotient. For $A\subset B\subset X$ the composite $B\to X\to X/A$ gives the map from the quotient of the subgroup to the subgroup of the quotient on $B/A$. Factoring the direct inclusion or projection identifies the two outer measurements on $A$ and $X/B$ in both directions. By conservation the lengths on $B/A$ agree, so the single comparison there reverses to the same order of error. This uses the signed self-defects in S 11661–11694 and a common larger approximation before canonical restriction as in S 9067–9088. It avoids asserting an equality of iterated metric projections on arbitrary finite registers.
7. Taking $P=10R$ covers the indices. After the common twist the frame exponents needed for the final monomial and scalar objects are at most $2R$ from their lengths $0,\ldots,d$, the scalar exponent $16d$ and fixed factors. The smaller radius $B_0=10^{10}(D+2)^2R$ exceeds $2+12P+2R+2$. In S 14092–14116 this suffices for both frame directions. Only this band is divided into grades of at most $w=\lfloor\tau_0\log_2k\rfloor$ digits. At most $G=1+\lceil10(B_0+1)/\tau_0\rceil$ pieces are needed since the full width in digits is $\le2B_0\log_2 k+2$ and $w\ge(\tau_0/2)\log_2 k$. In particular an arbitrarily large auxiliary width $B_1$ cannot enter the number multiplying the interpolation loss.

## XH-3 · Uniform allowance before field choices

In S 20510–20530 put
$$
 T=2^{20}(X+\lceil\lambda^{-1}\rceil+d+m+q_*+B_0+G+1)^2,\qquad
 \alpha=T^{-4}.
$$
The use of $T$ here for a numerical bound is separate from the free-variable tuple. The formulas give $\lambda^{-1}\le2^{16X}$, $A\le2^{32X}$, $d,m\le2^{256X^2}$, $q_*\le(d+h+1)^{h+1}$. For example $\log_2\lambda^{-1}=\log_2(1600\cdot100\cdot10^4)+2\log_2(c+1)+5(r+1)$, so the first bound has ample margin. Since $1/\tau_0=10q_*^2/\lambda$, these imply $T\le2^{10^5 X^3}$, $\alpha<\min(\xi/10^4,\lambda/100,\tau_0/4,1/(4G),10^{-6})$. Iterating exponentials at $1$ reaches $X$ with at least three iterations left in $F_2(X)$, so $C>10T^{104}$. Now
$$
 T^{100}\log Z\le2T^{100}\log H
              <\alpha\lfloor C/4\rfloor\log H=\alpha\log k.
$$
For each *fixed* standard multiplier in an estimate $O(Z^j)$ one additional power of the infinite $Z$ absorbs it. The strict gap here is needed throughout. In particular $k^\alpha$ can be small compared to the designated powers of $k$ without being subpower in the cut sense.


## XH-4 · Branch tests, gaps, translation and interpolation

**Branch and projector.** S 17831–17968, 20532–20626. A complementary test has at most $Z$ nonconstant factors counted with multiplicity. At least one primitive irreducible has modulus at most $e^{-k^3}$ since $Zk^3<k^4$. Coefficient maxima obey the estimate from S 17849–17877. For later shifts one can sharpen the counting step. The original polynomial has at most $(Z+1)^D$ terms and separate degree sum $\le DZ$. Thus each factor has log maximum at most $Z+DZ\log2+D\log(Z+1)$ by the polydisk product comparison and nonzero integral content. Shifting the indicated coordinates by 1 costs at most $Z\log2+D\log(Z+1)$ more. Even after this increase the sum is at most $(1+2D)Z$ since $D\ge3$ and $Z$ is infinite. An additional derivative of order at most $m$ costs $\le m\log(2Z)$.

The free-variable test is used only for a prescribed range of polynomial data. Its use on the leading coefficients and resultants first guarantees that every chosen complementary equation involves the complementary variable and has simple roots at $t$. No packing data are needed yet. Factoring at $t$ gives a root within $e^{-k^2}$, since otherwise the original log modulus would be at least $-k^{1/50}-Zk^2>-k^3$. The Sylvester identity bounds the inverse derivative by $e^{k^{3/100}}$. The diagonal Newton map is contracting on radius $e^{-k^{1/20}}$ for base changes $\le e^{-k^{1/10}}$, since the upper log bounds $k^{1/500}$ on derivatives below and $k^{3/100}$ on the frozen inverse are dominated by $k^{1/20}$. On the actual base disk $e^{-k\log k}$ this gives the required displacement $<e^{-k\log k/2}$. Continuous idempotent evaluations are $0$ or $1$ on the whole sheet.

The absolute projector lives in the finite free algebra over the base with the leading and resultant polynomials inverted, by the dual trace argument. Its trace rank survives specialization. Its conjugates after clearing a common power are among the $\le d_0\le Z^D$ primitive projectors, hence the field $E_0$ with $i$ adjoined has degree $\le2d_0$. The chart constants enlarge this to $[E:\mathbb Q]\le Kd_0$ for fixed standard $K$. S 17487 only puts the **initial template field** degree in $I$. The packet field may be larger. The characteristic polynomial is computed on the whole separate-companion algebra, **before** projecting, so no height bound for an individual projector is needed.

**Size of the tests.** With $z_1=Z^{T^8}$, a polynomial of degree, joint log height and coefficient field degree $\le z_1$ uses companion powers through $2z_1$. Clear leading powers using the bound $4(D+1)z_1$ on factors per term. The factors have degree $\le Z$ and log coefficient maximum $\le(1+2D)Z$. The number of index choices per factor is at most $z_1$ and of monomials at most $(2z_1)^D$. Taking logs, the total entry bound for degree and joint height is $<z_1^{10}$, since the test coefficients enter linearly with their joint height. A determinant of order $n\le z_1$ adds the entry heights and at infinity $\log(n!)+Dn\log(2z_1^{10})$. The coefficients of the characteristic polynomial and the Sylvester determinants and adjugates fit $z_2=z_1^{20}$. The number of field coefficients in each such polynomial is at most $(2z_2)^D$. Clearing by their primitive leading integers costs at most $(2z_2)^D z_2^2$ in log. There are at most $z_2$ conjugates and evaluation at the unchanged tuple uses $\log^+|p_i|\le Z+4$. The degrees and log losses, including derivatives through $m+2$, fit $Z^{T^{20}}$ since even $20T^8(D+10)<T^{20}$. This is below $k^\alpha$, hence below $H_1$ and $k^{1/500}$. The separation loss $2H_1^c$ plus these terms is below $k^{1/50}$.

For a polynomial nonzero on the chosen component, strip only the largest power of the characteristic variable, by cancellation in its generic field. The remaining identity holds in the algebra on the open, and its nonzero constant coefficient has the preceding separation. If $|P(q)|<e^{-k^{1/25}}$, every other term is bounded by $e^{k^{1/500}-k^{1/25}}$ in modulus, with fewer than $Z^{T^{20}}$ terms. This contradicts the lower bound. The bound applies first to the fixed original and coordinate tests, then to the linear tests after bounding their coefficients. No inference of uniform separation for arbitrary polynomial size is needed.

**Unrestricted degree.** In S 17970–18073, $16^j\xi\le\gamma/100$ at $j\le r$ and $k^\xi$ dominates $(r+1)^4(\log k)^4$. The coefficient and translate estimates require $Z+4\le k^{1/1000}$, which holds. If an irreducible factor of the indicated weight has degree $m\le k^{4v}$, its log coefficient maximum is at most $k^{8v}<H_1$ and its tiny value contradicts separation. Otherwise $L/U_*\ge m k^{-3v}>k^v$ and the translated resultant has at least $L/(16rU_*)$ suppressed rows, using $L\le2mU_*$ and a variable of degree $\ge m/r$. Then $q_0L\ge m^2 k^{1-5v}$ dominates $2m^2 k^{1/500}+2m\log(2m)$ and leaves the next threshold $2m^2 k^{1-16v}$, by the uniform gaps. For an arbitrary *given* witness degree $m_0$ all assertions fit the finite envelopes $M_0=m_0$, $M_{j+1}=2M_j^2$, coefficient maxima $\le2^{2M_jk}$. The extrema have names by the mesh moduli and positivity by extraction. The joint table permits the descent. There is no request that the original degree or its envelope be small in $I$.

**Packing and translations.** S 18074–18326. The order matrix has entries $\le2d_0 Z$ by taking two least terms, hence minors $\le L_*=D!(2d_0Z)^D\le Z^{T^2}$ over either constant field. A grid of side $10(D+1)(Z+1)^2$ avoids the product of leading, required nonzero constant and resultant coefficients by their degree bound. On the resulting fiber each root has height $O(Z\log Z)$, so the constants $a_j$ have heights $\le H_0=Z^{T^3}$. This is independent of how the projector was computed. The nontorsion height gap $\kappa_n=(10n)^{-8}$ in S follows from the combined Vandermonde with $4n^2<p\le2(10n)^4$, giving a lower bound $\log(p/(2m))/((2m-1)(p+1))$ at actual degree $m\le n$.

For $b$ independent constants, choose the maximal-volume log minor. In the corresponding coefficient box each log vector has coordinates bounded by 1. On exponent tuples through $R_{\rm pack}$ the cell count is at most $(1+4(b+1)^2R_{\rm pack}H_0/\kappa_{[E_0:\mathbb Q]})^b$. Choosing $R_{\rm pack}$ as in S 20552–53 yields fewer cells than tuples. The difference has height below the gap, and torsion order is at most $2[E_0:\mathbb Q]^2$. This includes $b=0$. It gives endpoint rows of size at most $2[E:\mathbb Q]^2(D+1)R_{\rm pack}L_*$ and period coefficients at most $(D+1)(Z+1)$ times this. One pairwise cross multiplication fits $Z^{T^8}$, as required for the linear tests above.

For translations, a primitive annihilator modulo $2^j$ would give a $2^j$th root over the cyclotomic extension. The commutation identity in S 18259 kills at most $e$ powers with $2^e\le4[E:\mathbb Q]$. Such a root group element exists since $[E:\mathbb Q]$ is far below $2^{w-1}$, by XH-3 and $w=\lfloor\tau_0\log_2 k\rfloor$. The order determinant $D_P$ and the earlier $\Delta$ cost at most $L_*^2$. If a primitive constant part remains after cancellation, its $M_0=2^{b'-f}$ multiples in S 18283–94 give a nonzero vector of norm $\le2 M_0^{1-1/b}$ by subdivision into $\lceil M_0^{1/b}\rceil-1$ pieces per side. Independence and the height gap imply $M_0\le(2bH_0/\kappa_{[E:\mathbb Q]})^b$. When $b=0$ the pivot divisibility already rules out this branch. Rounding up costs one factor two. Thus the bound for $2^{u_0}$ in S 20554–55 is valid, and both this and $R_{\rm pack}$ are $\le Z^{T^5}$.

Take $l$ least with $2^{l-1}\ge(d+1)[E:\mathbb Q]$. There are $d+1$ distinct cyclotomic values mod $2^l$. On each translated grid a univariate Lagrange denominator has dyadic order $\le d(u_0+\lceil\log_2(d+1)\rceil)$ in one translation coordinate. In the last coordinate the order is at most $dl$. Thus $v_*=q_*[sd(u_0+\lceil\log_2(d+1)\rceil)+dl]$ is sufficient for the joint determinant, by expanding minors of the left inverse. This gives
$$
  2^{v_*}\le\big[(2^{u_0}2(d+1))^{sd}
                   (8(d+1)[E:\mathbb Q])^d\big]^{q_*}\le Z^{T^{10}}.
$$
Also $(d+1)2^{u_0+l}\le k^{\tau_0/2}$ and $v_*<w$. These inequalities use strict slack in XH-3. They give $v_*\log2/r_k\le\alpha$, which is all that will be used.


## XH-5 · Packet mass and cost at unrestricted multiplicity

S 17487–17542, 17567–17606, 17753–17785, 18330–18422, 18574–18772, 20628–20717.

For $r>0$ the lower-sheet mass before removing bad minors satisfies
$$
 \delta\ge\frac{\rho_0}{8b_0[E:\mathbb Q]\deg(V/T)},\qquad
 M+k^{\xi/2}< k^{1-\xi/2}\rho_0.
$$
The multiplier $[E:\mathbb Q]d_0$ and root-height multiplier $O((2Z)^{4D+4})$ are each $\le k^\alpha$. Consequently
$$
 b_0 k^{1-\epsilon}\delta
 \ge \tfrac18 k^{\xi/2-\epsilon-\alpha}(M+k^{\xi/2})
 \ge k^\alpha(M+2)+k^\epsilon.
$$
The second inequality uses $\epsilon=\xi/16=100\lambda$, $\alpha<\lambda/100$ and $k$ infinite. Since $b_0\le2^{wh}\le k^\lambda$, this gives
$L_0=\operatorname{ht}(p_0)+k^\lambda\le\delta k^{1-99\lambda}$.
At $r=0$ the same conclusion follows from the number-field mass $1/(b_0[E:\mathbb Q])$ and the separate polynomial height bound. Only the lower field occurs here. On increasing the marking width one must retain all lifts, as in S 18390–18422 and 18733–18762. The norm of a linear form is raised to the relative degree under extension, with the same normalized log average. Counting all archimedean lifts gives the same identity for the archimedean weights. The higher field receives its own prices. Pulling prices from a lower field or dividing by the number of new lifts without summing them back would be erroneous.

There are at most $(Z+1)^D$ monomials per equation and $O(Z)$ bits per coefficient after the shifts checked above. Binary expansion thus uses $b_{\rm mon}=O(Z^{D+1})$ terms. The subset exponents are $O(Z^{D+2})$ with at most $(2z_0+1)^{D+1}$ distinct tuples for maximum modulus $z_0$. Even multiplied together with the fixed factors these fit $Z^{T^4}<k^\alpha$. Thus the cost of *distinct* calls in S 18595–18607 fits $(\delta/2) k^{1-8\lambda}$, leaving room for the subsequent mass restrictions. The number $N=2^{b_{\rm mon}}$ need not belong to $I$ or be subpower.

For a single equation the identity
$$
 C_\nu D_*L_\nu D_*^{-1}+D_*L_\nu D_*^{-1}C_\nu=R_\nu 1_N
$$
uses cancellation between unequal creation and contraction indices and the identity for equal indices, including the coefficient sign in the contraction. Each integer layer has norm at most $b_{\rm mon}$ by the triangle inequality on partial signed permutations. The number of successive layers per equation is fixed, and each diagonal call uses a template of fixed rank. In the notation of S 18687–18703, $L^2=0$ and $P(1+L)B f=\sum R_\nu f_\nu$. Thus solving the diagonal residuals by $x=(1+L)(w'+Bf)$ leaves the independent equations on each copy after adding $P(1+L)w'$ to the final residual. This works with $Q=0$ as well. No determinant on an $N$-fold stack is needed.

For the conditioning estimate, the one-copy sum of heights of all nonzero entries and minors is at most $O((2Z)^{4D+4})L_0\le k^\alpha L_0$ using the derivative bound of XH-4. The relative loss at $k^{1-4\lambda}$ is at most
$$
       2 k^\alpha L_0/(\delta k^{1-4\lambda})
        \le 2k^{-95\lambda+\alpha},
$$
negligible in $I$ and below $1/2$. The same closed tests serve every packet. Orthogonal repetition takes maxima. The translated jet-ring changes use $\log^+|\mu|$ and $\log^+|\mu^{-1}|$ bounded by $O((1+z_0)k^{1/500})<k^{1/250}$ and the fixed-order binomials of S 18641–18655. They cost at most $k^{1/100}$ in log norm. Thus the inverse minors, truncated jets and substitutions give active log allowances at most $k^{1-3\lambda}$, below the required exponent since $\beta\ge1-7\lambda/4$. On the dormant side the integral changes only need polynomial gauge and lattice bounds. Split integral changes of the path block have the $y$ coefficient 1 and the unit graph is split by subtraction, so the restrictions commute with reduction.

One possible source of a multiplicity error is the sampling alphabet. The number of temperature groups is controlled by the template types and expanded scalar expression at the requested precision. The actual matrix dimensions include the alphabet. The seed and padding labels cost $O_I(nB\rho)$ in log dimension with $\rho=N\log k$ and $\lambda_b=(nB)^{-1/2}$, due to $O_I(N)$ coordinates and $O_I(\log k)$ digits each. Thus $\lambda_b^2\log d_0/\rho$ in the notation of S 16806–16811 is bounded in $I$ for sufficiently large block $B$. Mode and Fourier dimensions contribute a fixed-data multiple of $1+\log(nB)$. At fixed $k,n$ the index $\mathcal N$ grows at most polynomially in $B$. Its cost $\lambda_b\log(\mathcal N)\sum_t|t|$ even multiplied by the fixed window count divided by $k\sqrt\rho$ vanishes in this inner limit. The calls, block rank, alphabet and number of distinct tests play different roles here.

## XH-6 · Final arrows and the remaining loss

S 18424–18472, 18804–18855, 20708–20777. Turns for sheet logarithms are $O(Z+1)$. On the length gauge their added loop coefficient has modulus $O((Z+1)/k)$, uniformly tempered even though $Z$ itself is not subpower. On unscaled coordinates a fixed power of $k$ bounds each change and inverse, also after taking fixed symmetric powers. Therefore the perturbation $e^{-k\log k/4}$ remains below $e^{-wk}$ for every $w\in I$ since $r_k>I$. This covers both branches of the use of path changes in S 18804–18814.

For a source path change $B_s$, destination change $B_t$ and transport $g_i$ the grade equality is
$$
  e_i\rho(B_s)\rho(B_t^{-1}g_iB_s)^{-1}
  =e_*\rho(g_i)\rho(B_s)\rho(B_s^{-1}g_i^{-1}B_t)
  =e_*\rho(B_t).
$$
This uses the action $Q(X)\mapsto Q(Xg)$ and the packet convention $\mathrm{ev}_b\circ g_i$. The common Tate unit cancels. Only the grade at width $\le w$ uses this congruence. The actual scalar map on the destination is small because $\|e_*\rho(B_t)\|\le k^{2d}$ without weights, the inverse monomial gauge costs at most $k^{2d}$ more and the scalar gauge is $k^{-16d}$. Its norm is $<1$. The active positive steps vanish by evaluation at the center in transported coordinates. The scalar reference index dominates every source index. The common twist also cancels between negative log covolume and index sums in the size formula.

For one grade the Smith kernel bound costs at most $2v_*\log 2/r_k$ after counting both real copies and dividing by $N$. The joint map incurs this loss **once per grade**. S 14257–14274 first bounds the source by the sum of individual graded images and this kernel loss. Only those image tests are compared across packets. At a destination the sum of graded images is at most the size of the total image, by the filtered arrow into the corresponding grades. Surjectivity onto each grade of the total image would be an unwarranted extra assertion. The $G$ kernel losses sum to $\le 2G\alpha<1/2$ even if they fail to be negligible. All other losses are $o_I(1)$ on the prescribed finite list. Subtracting the source lower bound from the scalar upper bounds with the common $2B_0q_*$ term gives
$$
           2\lambda h_F\le 8C_0 d q_*+1+o_I(1).
$$
If $r<h$, the jet formula gives
$$
 h_F/q_*\ge Ad-\binom{m+h-1}{h}/\binom{d+h}{h}
       \ge Ad-A^h>(A-1)d,
$$
by taking ratios termwise and using $d=A^{D+1}+1>A^h$. Since $A=\lceil8C_0/\lambda\rceil+10$, this contradicts the preceding bound, including $r=0$. Period elimination uses only integer entries bounded by $k^\alpha$. Consequently $B=\lfloor k^{1/3}\rfloor$ dominates the entries and $100(H+a+2)$, and the same projection and Taylor inequalities as XF-1/2 apply.

Finally apply the resulting restricted assertion at $H^{(D+4)^2}$, still infinite. After the $D+1$ external steps the spare application of $F_2$ absorbs $(D+4)^2$. Since $\max(D,2^{20})\le D+2^{20}$, the bound is
$$
 F_2^{[D+2]}(\max(D,2^{20}))
        \le F_3(2D+2^{20}+2)\le F_5(D^2).
$$
For the last inequality $F_5(D^2-1)\ge F_2(6)+D^2-7\ge2D+2^{20}+2$ for $D\ge3$ and $F_4$ dominates $F_3$. This excludes the remaining countermodel. The search, conservation and citation conclusions are in XF-6 and XF-6a.

This checks the return to arithmetic conditionally on the earlier inputs stated above. I see no further numerical enlargement or additional induction required in this step. No exceptional cutoff or least constant was determined.
