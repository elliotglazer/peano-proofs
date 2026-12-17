# Why the Stage 2 checks suffice

This is a project proof of the certificate inputs to [the nine-colour argument](nine.tex), §§2–4. It uses Ali Uyar’s [data and integer program](SOURCES.md), particularly the second implementation, as a finite calculation. We give the soundness argument for the branch actually used. The notation, shell test and arithmetic follow Uyar’s [description](https://github.com/aliuyar1234/verified-math-bounds/blob/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3/DENSITY_PROOF.md) and [audit](https://github.com/aliuyar1234/verified-math-bounds/blob/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3/AUDIT.md). Neither a theorem about density nor a claim of formal verification is needed as an axiom here. The files and line references below use the hashes in [SOURCES.md](SOURCES.md). All the arithmetic in the checks is over integers and rational numbers.

## A. Harmonics and normalization

For clarity we recall why the three-dimensional formulas apply. The degree $\ell$ homogeneous harmonic polynomials on $\mathbb R^3$, restricted to the unit sphere, have dimension $p_\ell=2\ell+1$. The polynomial decomposition into $|x|^{2k}$ times harmonics follows by induction on degree, since the Laplacian takes $|x|^{2k}H_m$ to $2k(2m+2k+1)|x|^{2k-2}H_m$ when $H_m$ is harmonic and homogeneous of degree $m$. This gives surjectivity from degree $\ell$ to degree $\ell-2$ and hence the dimension by subtraction. The spherical eigenvalue is $-\ell(\ell+1)$ by the polar Laplacian. Distinct degrees are orthogonal by integration by parts and complete by density of polynomials.

The projection kernel at $v$ is rotationally symmetric about $v$, by uniqueness of orthogonal projection. The degree-$\ell$ zonal subspace is one-dimensional, since in $s=u\cdot v$ the eigenvalue equation is $((1-s^2)P')'+\ell(\ell+1)P=0$, with unique polynomial solution up to scale. Take $P=P_\ell$ with $P(1)=1$. The kernel diagonal is constant, equal to the trace $p_\ell$ for probability measure, so the kernel is $p_\ell P_\ell(u\cdot v)$. Reproduction gives $\int P_\ell(u\cdot v)^2\,du=1/p_\ell$ and Cauchy–Schwarz gives $|P_\ell|\le1$. Averaging over a fixed latitude around $v$ acts on degree $\ell$ by $P_\ell(s)$ times evaluation at $v$, since averaging over rotations fixing $v$ first projects onto the zonal subspace and preserves the value at $v$. This also holds at the two endpoints. Orthogonality gives the plane-wave projection in §2 and the two parity identities in §3 by integrating products of waves on the same or opposite axes. The sums converge absolutely by the squared norm identity.

The usual Legendre recurrence and differentiation rules needed here follow by comparing coefficients after differentiating $(1-2sz+z^2)^{-1/2}=\sum_{\ell\ge0}P_\ell(s)z^\ell$. The expansion itself follows from the differential equation and value at $s=1$. In particular $(\ell+1)P_{\ell+1}=(2\ell+1)sP_\ell-\ell P_{\ell-1}$ and $P_{\ell+1}'-P_{\ell-1}'=(2\ell+1)P_\ell$ for $\ell\ge1$. Inserting the first in the integral defining $j_\ell$ gives $(2\ell+1)j_\ell'=\ell j_{\ell-1}-(\ell+1)j_{\ell+1}$. For the second, integration by parts removes the boundary term and gives $t(j_{\ell-1}+j_{\ell+1})=(2\ell+1)j_\ell$. The $\ell=0$ formulas follow from $j_0=\sin(t)/t$ and $j_1=-j_0'$. The two recurrences imply $t j_\ell'=\ell j_\ell-tj_{\ell+1}$ and the differential equation for $v=tj_\ell$ in §4. They imply $v(t)=\sin(t-\ell\pi/2)+O_\ell(1/t)$ as $t\to\infty$, and the derivative formula gives $v'(t)=\cos(t-\ell\pi/2)+O_\ell(1/t)$, justifying the energy limit.

For any full-rank period lattice, choose a basis and use the ordinary Fourier basis on the resulting three-torus. Translation is an isometry and the product characters are complete by polynomial approximation or convolution with the product Fejér kernels. Parseval applies to indicators and their translates. One can choose a Borel representative of each class without changing any of our probabilities. Every sampled endpoint has uniform marginal in the torus from the independent translation, even at prescribed angles or collinear configurations. In triangle identities, changing the reference vertex amounts to a translation depending on the rotation, and reflections of a planar realization are achievable by proper rotations in three-space. Identities of the harmonic fields follow first for Fourier polynomials and then by $L^2$ approximation as in §2.

## B. The finite matrices and triangle terms

Use the entries at [independent.py lines 332–497](https://github.com/aliuyar1234/verified-math-bounds/blob/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3/independent.py#L332-L497). Normalize all matrix multipliers by $D=10^{12}$ and all lengths by 1000. The pinned input has no exchange, wave, angular or lower entries and its $z$ is zero. All 18 ordinary radii and all represented triangle sides are positive. The additional sphere has radius one. Call the certificate matrix on the $18+1$ ordinary and constant indices $B_0$ to distinguish it from the index set $B$ of Lemma 2. A superscript $-$ below denotes restriction to ordinary indices. The constant row of $V_0$ follows its derivative row, and the threshold is $.1234$. Rows may be permuted jointly with columns for positive matrix tests.

Every ordinary principal coefficient of $Q_\ell$ after the substitutions in §3 is the negative of
\[
 H_\ell=V_\ell^-+\operatorname{diag}G-\mathbf1_{\{\ell=0\}}B_0^-
         +\sum_{(i,j,s,w)\ \mathrm{linked}}w P_\ell(z_{ijs})E_{ij},
 \quad E_{ij}=(e_i e_j^t+e_j e_i^t)/2.
\]
The sign of the linked term follows because its identity is $\tau-\sum_\ell P_\ell Q_\ell=0$. Absolute convergence of all degree sums follows from the diagonal sums for $Q,T$ and Cauchy–Schwarz, since outside finitely many degrees only a bounded pair of parity matrices and finitely many scalar Legendre factors occur. We need $H_\ell\succeq0$ throughout. We also need $V_\ell\succeq0$ with its actual augmentations and $B_0\succeq0$. In particular, the zeroing operation does not presume that $T-\widetilde Q$ is positive semidefinite. It uses the explicit inequality of §3.

The code sorts all triangle triples. Each linked row contributes $w$ to its triangle coefficient. Each upper term contributes minus its nonnegative weight and has a recorded side belonging to the triangle. It is valid since it discards one indicator. For a cut with pole radii $r,s,u$ and endpoint lengths $v,w,z$ (in order 12, 13, 23), the doubled Gram has diagonal $2r^2,2s^2,2u^2$ and off-diagonals $r^2+s^2-v^2,r^2+u^2-w^2,s^2+u^2-z^2$. The checks at lines 127–154 test all its principal minors, sufficient even in the singular case. The three triangle coefficients have signs $-,-,+$ in type 1 and $+,+,-$ in type 3. In type 1 the scalar remainder is $f(r)$. In type 3 it is $1-f(v)-f(w)+f(z)-f(r)$. Indeed for fixed bits $b,c$ at endpoints 2 and 3 the expression $a-ab-ac+bc$ equals $a,0,0,1-a$ in the four cases. Multiplying by the pole bit or its complement gives the two forms. The same inequality with the distinguished bit in the middle of a collinear equally spaced triple gives $1-2f(s)+f(2s)\ge0$. The actual input uses only the specified types. Every combined triangle coefficient is checked nonpositive, so removing the triangle terms increases the expression. The check does not set $f(1)$ to zero.

### B1. Uniform control above the stored degrees

Here $L=134$, $J=16384$ and $P_{\rm out}=2^{84}$. The code builds the first $J+1$ matrices at scale $4DP_{\rm out}$ using the stored matrices through $L$ and parity matrices thereafter. Two further matrices bound all larger degrees. The actual scale of each linked integer $w$ is $w/D$. At an endpoint $z=\pm1$, $P_\ell(z)$ is exactly $z^\ell$. Interior angles use the Bonnet recurrence rounded to nearest at internal scale $2^{80}P_{\rm out}$ in lines 93–120.

To bound the error, let $e_k$ be the difference from the exact internally scaled polynomial and
$\rho_k=(k+1)e_{k+1}-(2k+1)z e_k+k e_{k-1}$. We have $e_0=0$ and $|\rho_k|\le(k+1)/2$, including initialization. For $P(y)=(1-2zy+y^2)^{-1/2}$ the recurrence, multiplied by powers of $y$, gives
\[
 \sum_{k\ge0}e_k y^k=P(y)\int_0^y P(v)\sum_{k\ge0}\rho_k v^k\,dv .
\]
Indeed differentiating gives the same inhomogeneous equation and both constant terms vanish. Each summand at degree $m$ has magnitude at most $1/2$ because $|P_j(z)|\le1$ and the integration denominator is at least $k+1$. There are at most $m(m+1)/2$ summands. Thus $(J+118)^2$ suffices through $J+116$ and is less than $2^{79}$. Final nearest rounding at $P_{\rm out}$ costs less than one unit in total.

A bound on the whole remaining sequence follows from the decreasing envelope
\[
 N_k^2=P_k(z)^2+\frac{(P_{k+1}(z)-zP_k(z))^2}{1-z^2}.
\]
The numerator after combining terms is symmetric in the two polynomial values. With the indices interchanged, the recurrence shows that the second term is multiplied by $((k+1)/(k+2))^2$ on passing to $N_{k+1}^2$ while the common $P_{k+1}^2$ stays fixed. The calculation uses the directly bounded late values through $J+115$ and this envelope at the final pair. Both coordinate errors are included also in the expression $bP_{k+1}-aP_k$ for $z=a/b$. The integer square root of a floor plus one is an upper bound on the original square root. Taking the minimum with the independent bound one preserves validity.

For $i\ne j$, the two off-diagonal entries at scale $4DP_{\rm out}$ get $2w\widehat P$ each and the two diagonals each lose $2|w|$ for rounding. For $i=j$ the diagonal gets $4w\widehat P$ and loses $4|w|$. This leaves the exact matrix above the tested one since $2|xy|\le x^2+y^2$. Beyond $J$, exact endpoint signs are retained and an interior term with $|P_\ell|\le b$ is bounded below using
\[
 2|x_i x_j|\le(a_j/a_i)x_i^2+(a_i/a_j)x_j^2
\]
for positive weights $a_i$ in the input. Rounding each deduction upwards and including both incidences for a repeated index makes a lower matrix for each parity.

### B2. Exact positivity tests

Lines 33–67 use rational $LDL^t$ factorization with strictly positive pivots for the explicit matrices, low degrees, the two tail bounds, and every 157th degree. Other matrices are also checked after multiplication by $2^{64}$. At a positive pivot $p$ with column $a$ below and remaining block $B$ of size $m$, test next the symmetric matrix with entries $B_{ij}-\lfloor a_i a_j/p\rfloor-m\mathbf1_{i=j}$. The exact Schur complement exceeds this lower matrix by $mI$ minus a symmetric matrix with entries in $[0,1)$, positive semidefinite by row sums. Iterating, positive pivots certify the starting matrix by backwards Schur complementation. Failure at any pivot would reject. There is no tolerance.

## C. Scalar profile

The remaining scalar terms of §3 give exactly equation (2). In the scale $D$, begin with $K=UD-B_0(b,b)$ and the unit sinc coefficient $\lambda D$. Here and in this paragraph entries of the arrays are unnormalized integers. At radius $r_i$ add $2w_i-2B_0(i,b)-G_i$ to the sinc coefficient. In the constant subtract
\[
 \left\lceil 2\sum_{i\in\mathcal R} w_i+(1/.1234-1)w_b\right\rceil .
\]
This follows from pairing the background row on $T_0-\widetilde Q_0$. The $*$ entry has no occupied cross term in that pairing, and the $\Delta$ entry has zero spatial mean. The ceiling decreases the lower spectral function, hence the sign used in Lemma 2 is preserved. Subtract the scalar parts of all the upper, cut and linear tests described above. On each ordered pair of shell indices subtract half the sum of the two parity entries at the absolute radius difference and half their difference at the sum of radii. Zero arguments enter $K$. For each low matrix subtract the parity matrix to compensate for counting the entire sequence in the preceding operation. These give $K=48250630394$ in stored units. At zero only degree zero survives, and the derivative coordinates vanish. The integer surplus over $D$ is $10479265$. The other scalar and matrix coefficients agree term by term between the assembly in [check_nine.py](check_nine.py) and that in the original checker as tested by [controls.py](controls.py).

The remainder of this appendix proves the original profile $W(t)\ge0$. All terms below are for $DW$ with distance arguments in actual units. A cosine term contributes even at zero. A derivative column has two copies in the matrix pairing and its diagonal has one. Both facts are used in the checks.

## D. Continuum check by the second implementation

### D1. Large frequencies

[Lines 623–666](https://github.com/aliuyar1234/verified-math-bounds/blob/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3/independent.py#L623-L666) use $c=L(L+1)/(\min_i r_i)^2$ and $u=t^2-c$. For $u>0$ the energy estimate in Lemma 3 gives $|j_\ell(r_i t)|\le1/(r_i\sqrt u)$. Likewise $d_\ell(t)$ differs from $\cos(t-\ell\pi/2)$ by at most $b_\ell/\sqrt u$ by that lemma’s recurrence with $b_\ell=1+\ell(\ell+1)/2$. Write $A,B$ for upper bounds on the coefficients of $u^{-1/2},u^{-1}$ in the cost of all decaying terms. An ordinary scalar sinc costs $|C_s|/s$ in $A$. Each ordinary ordered product costs $p_\ell|M_\ell(i,j)|/(r_i r_j)$ in $B$, where a negative diagonal $M_\ell(i,i)$ can be ignored since it has favorable sign. For derivative row $\ell$, put $h_\ell=2p_\ell\sum_i|q_{\ell i}|/r_i$ and $v=p_\ell v_\ell$. Then $A$ increases by $h_\ell+2b_\ell v$ and $B$ by $h_\ell b_\ell+b_\ell^2v$, by expanding cross and square terms.

The remaining lower bound at $x=|\cos t|$ is $K-O-(E-O)x^2-|\gamma|x$. Here $E,O$ are the parity sums including $p_\ell$ and all coefficients are still in stored units. Subdivide $[0,1]$ into 256 equal intervals, using each more adverse endpoint separately for the linear and the quadratic terms. This gives a positive rational lower bound $p$ for all $x$. The code checks $u>0$, $pu>B$ and $(pu-B)^2>A^2u$ at $t=12261$. Since $A/\sqrt u+B/u$ is nonincreasing thereafter, $DW(t)$ is strictly positive throughout the tail. This reasoning also explains termination of the cutoff search by doubling.

### D2. Node values

[Lines 500–587](https://github.com/aliuyar1234/verified-math-bounds/blob/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3/independent.py#L500-L587) evaluate each node by integer interval bounds. The final scale per scalar factor is $F=2^{56}$. At a working scale $S=2^b$, computing $\exp(\mathrm i x)$ uses argument halving to $|x|\le1/2$ and descending Horner steps on the exponential series. Choose $m$ with $2^m m!>S$. In scaled units the Taylor remainder is below $1/(2(m+1))$ by integration along a real parameter. Each Horner floor costs less than $\sqrt2$ in the complex plane and later factors have absolute value at most $1/2$, so four units cover truncation and rounding together. If the inputs to a complex product have unit target moduli and scaled errors $e,f$, the scaled output error is at most $e+f+\lceil ef/S\rceil+2$ after the component floors. This covers both repeated squaring and combining the two pieces of a base-4096 numerator split. No recurrence in the grid index is used.

The arguments $x>0$ of the spherical Bessel functions are rational. From the resulting sine and cosine intervals one takes outward divisions at each step in
\[
 j_0=\sin x/x,\qquad j_1=(j_0-\cos x)/x,\qquad
 j_{\ell+1}=(2\ell+1)j_\ell/x-j_{\ell-1}.
\]
In particular the subtraction uses the opposite endpoints and each upper division is implemented as minus the floor of a negative quotient. The working precision can vary with $x$ because the program checks each interval width against one final unit. Flooring the lower bound adds at most one further unit. At zero the values are known exactly. Thus the error per returned value is below $2/F$. The standalone sinc and cosine tests use the same width criterion.

For a derivative, compute one more degree with 32 extra bits and use $d_\ell=\ell j_\ell-tj_{\ell+1}$. The code checks $2(t+L)<2^{32}$ so the two input errors contribute less than $1/F$ combined. The final floor again yields total error below $2/F$. Put $B_\ell=1+b_\ell$. Each ordinary factor is bounded by 1 and each derivative by $B_\ell$ by §4 of the note. Denote the two relevant bounds in a product by $a,b\ge1$. Its pointwise error is at most $2(a+b)/F+4/F^2\le5ab/F$. The quantity called uncertainty is the sum of these costs against the absolute multipliers at scale $F^2$ with full off-diagonal weights. For scalar terms the cost is $2/F$ before scaling. This proves a uniform error bound for every used node.

### D3. All frequencies up to the cutoff

[Lines 590–622 and 668–721](https://github.com/aliuyar1234/verified-math-bounds/blob/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3/independent.py#L590-L721) use 32 nodes spaced by $1/h$ with $h=3$. The $h$ in this paragraph is only an interpolation parameter. The scalar bound for the 32nd derivative is $|\gamma|+\sum_s|C_s|s^{32}$. For an ordinary wave every derivative of $j_\ell(r_i t)$ is bounded by $r_i^k$ at order $k$, by the unit-interval integral. For a derivative coordinate the analogous bound is $B_\ell$ for every order, by the cosine expansion with sum of absolute coefficients $b_\ell$. Hence a product contributes its absolute multiplier times $ab(r_i+r_j)^{32}$ by Leibniz, regarding a derivative as a factor of radius one. The sum $H$ bounds the 32nd derivative of the full profile. The formula in the program uses integer distances, multiplying $H$ by $1000^{32}$ before the final division.

On each central interval use the variable $z\in[-1,1]$ with interpolation nodes $\pm1,\pm3,\ldots,\pm31$ and physical spacing $1/h$. The usual Lagrange remainder follows by subtracting a multiple of the node product to obtain 33 zeros and applying Rolle’s theorem 32 times. Pairing opposite nodes gives the bound
\[
 H\frac{(1\cdot3\cdots31)^2}{32!(2h)^{32}}
\]
on the whole central interval. The code rounds this cost upwards at scale $F^2$. Nodes at negative frequencies use evenness of the original profile, since $j_\ell$ and $d_\ell$ have the same parity and all products use the same degree.

The matrix of cardinal polynomial coefficients is built over denominator $2^{31}31!$. For each row the node error costs at most its absolute row sum times the common uncertainty, since $|z|\le1$. Deduct all these costs and the interpolation remainder from the constant coefficient with the appropriate denominator. The resulting polynomial is a uniform lower bound at positive scale. If its constant exceeds the sum of other absolute coefficients the lower bound is positive. Otherwise test the two substitutions $(z\pm1)/2$ by exact Horner multiplication with a common positive power of two. They cover the full interval. Reaching depth 20 without a proof would reject. The actual run needed at most depth four. All $12261\cdot3=36783$ consecutive intervals passed, proving the required positivity jointly with D1 and the origin calculation.

## E. Scope of the records

The two replays use the same underlying certificate. The argument above follows the second checker and suffices with its successful run. The primary replay is a separate corroboration with another interpolation method. The [controls](controls.py) also challenge the code on invalid inputs, check the interpolation basis on all powers through degree 31, and sample ordinary waves and derivatives independently by Taylor series. The samples supplement the uniform proof. These checks use the standard CPython semantics for integer arithmetic, floor division, rationals, JSON integers and integer square roots. No optimization, floating-point residual or unverified search result is a proof input.

The probability theorem uses A–D and the new inequalities in §§2–5 of [the paper](nine.tex). The finite graph statement uses the separate [squarefree-rotation project argument](SOURCES.md). The finite computations here concern a spherical certificate and its extension to a positive error. They do not generate the graph explicitly.
