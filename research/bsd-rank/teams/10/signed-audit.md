# The signed test and the numerical growth condition

## Decision

The numerical implication survives with the coefficientwise $\mathsf G$ of the arithmetic paper, the single witness $\mathsf V(E,j,u)$, and an **integer** $r>j$. The stronger finite version in signed-audit.tex, Theorem b10:sgbounded, uses only finitely many rational instances of $\mathsf G$, all at a single precision. It uses the recurrence for the signed prime weights, so the point-count argument needs only $|a_p|\le p$. Neither the scalar nor the elliptic argument uses a zero-location statement. This deduction constructs a test. It supplies no geometric comparison, no proof of $\mathsf G$ for all curves and no unconditional arithmetic rank bound.

## Changes needed in the draft

1. The signed draft at lines 35–39 attributes a bound on the sum of the absolute Taylor coefficients to the arithmetic growth hypothesis. At rank-arithmetic.tex 258–268 the bound applies to each coefficient separately. Even coefficientwise bounds at every integer radius do not imply the *same* sum bound for arbitrary sequences. Take $b_0=M_4$, $b_1=1$, the other coefficients zero, with $M_R=2^{4(R+4)^2}D^{3R-5}$. This example only diagnoses the logical inference between bounds. It says nothing about realization by a curve. Replace sg:growth by the individual rational bound, or deduce
   \[
   \sum_{k\ge0}|b_k|R^k\le(R+1)M_{R+1},\qquad
   \sum_{k\ge N}|b_k|R^k\le 2^{1-N}M_{2R}.
   \]
   Use the first at lines 180–193 and the second at 670–676. With $R=\lceil|t|\rceil+10$, the extra cost fits $10t^2+4096(d+1)^2$ in binary logarithm, even with the extra factor four allowed in b10:sggauss. There is no change to $U$. For the certificate keep the individual bound at 8.
2. Specify $r\in\mathbb N$ in sg:main and sg:choice. Their proof uses $r-m\ge1$, and the displayed choice of $T$ in sg:T assumes integrality. If $r$ is to be real one needs an explicit gap hypothesis and a corresponding target.
3. At the application just after sg:finite, impose $|\beta|\le1/(16(r+1))$, or state nonnegativity of the mesh parameter. The error uses its square. For the direct arithmetic reading use integer $m$ and rational $\delta,\epsilon$ in sg:kernel. For cell endpoint values in sg:windowest take interior one-sided limits, use half-open intervals for the flat averages and apply variation bounds before extension by zero.
4. If Hasse is retained, identify its arithmetic proof wherever the theorem is presented as depending on $\mathsf G,\mathsf V$ alone. For a short alternative use the recurrence and the two different truncation exponents below. This bypass concerns the numerical test. The receiving geometry can need additional point-count inputs.

## Independent calculations

### The derivative and the half factor

The coefficient identity on $\Re z=3$ is $\mathcal B H=-H'$. It follows after multiplying by $H$ from the formal logarithmic derivative of the good reciprocal polynomial. There is no need to divide by $H$. Replacing $H$ by $J=H-P$ subtracts $\mathcal BP+P'$. Differentiating the entire Gaussian product in the second transform would introduce the spurious $128zJ$. The correct transform in sg:kernel uses $-e^{64z^2}J'$. In the moment argument the two primitive polynomial tails are $0$ and $-mh_m$ at order $m-1$ and the next moment of the first product is $h_m$. In the finite contour version these become the residues of $J/z^m,-J'/z^m,J/z^{m+1}$ after multiplying by the exponential and dividing by $h_m$. The normalized residues are $0,-m,1$, including $m=0$. Averaging the jump by a uniform window creates a ramp of mean $1/2$ on the window. Thus the resulting term is $2\mathcal T_S(f_*)=-m+O(B^3/T)$, with the sign and factor in sg:target.

The contour identity would fail as a proof if one simply evaluated the infinite Taylor series of each $n^{-it}$ inside the full Dirichlet sum for arbitrary $t$. That absolute interchange requires $\sum |a_n|n^{-4+|t|}$ to converge. The path translation in the completed sg:finite fixes this. Equality of all coefficients between explicit primitive recursive names at a step is a $\Pi_1$ assertion, and the radius $1/8$ after a displacement at most $1/4$ leaves ratio $3/4$ inside the norm of radius $1/2$. The bounded proof gives quantitative truncation losses instead.

### Why a finite rectangle suffices

A first attempt to use a Taylor polynomial on the whole vertical line commits to controlling its growth very far beyond the part where the Dirichlet comparison has been proved. A finite right edge through $3$ avoids that. Let its endpoints be $3\pm iY$. The inverse integrals give a primitive $w$ of $p$. Work with $(w(x)-w(x-T))/T$ for $x\le49T$ and set it to zero further right. Every prime displacement is positive. Hence in the convolution at any tested $x$ this right cutoff leaves all arguments of the inverse integral unchanged. Keep the line through $3$ on $x<0$, obtaining $e^{3x}$ decay. On $0\le x\le49T$ move it to $-4$, paying the known residues and at most $B_0 2^{-32Y^2}e^{3x}$ for the horizontal pieces. For $Y=8\lceil\sqrt{T^\#}\rceil$ with $T^\#\ge T$ this fits the required $e^{-4x}$ bound. This proof needs no Fourier inversion or integration of an arbitrary function code.

The polynomial must be fixed before one infers smallness of lower coefficients. Recomputing a polynomial to greater degree after descending to a new index could change earlier comparisons. The remedy is to compute the entire threshold schedule from $j$ to zero first, using $\delta_j=2^{-u-1}$ from the actual precision reserve in the arithmetic certificate. The maximum window is $T^\#$. Use the same polynomial and the same right-edge height throughout. Pick the least index passing its own threshold by rational arithmetic. The lower coefficients are then all bounded by $2^{-20T}$.

The norm of the Taylor difference through the retained degree $k$ is propagated at radius $1/2$. Recenter by at most $1/8$, measure first at radius $1/4$ and keep only degrees through $k/16$. The discarded tail is at most $A_0(3/4)^k$, and changing to radius $1/2$ costs $2^{k/16}$ on the retained range. This explains the degree $16^{8Y}K_*$, the uniform absolute error $6\cdot2^{-64T^\#}$ in b10:sgedge and the choice of a single precision $b_*$. All the required growth comparisons are between rationals, with $R\le 8\lceil\sqrt{T^\#}\rceil+12$, $k\le N$.

### Two truncation exponents

Using a single exponent $2/3$ on both measures presupposes decay in the elliptic coefficients. Under the trivial bound $|a_p|\le p$, the roots of $X^2-(a_p/p)X+1/p$ have modulus at most $1-1/p$ for $p\ge5$. Therefore the elliptic displacement coefficient has size at most $2\log p$ and deleting one prime costs at most $2p^2$ in total variation. Enlarge $B$ by using $\sum_{p\in S}p^2$ for the omission term. The elliptic measure weighted by $e^{-2y}$ has mass at most $4$, and the signed average decays with distance exponent at least $3$. In the original infinite contour proof use its separate signed bound from sg:pq, which is even stronger. Keep exponent $2/3$ for the scalar measure against the decay exponent $3/4$. The general cut error is
\[
 \frac{4W}{a-\nu}(B/T)^2 e^{(2\nu-48(a-\nu))T},
\]
giving exponents $-44T$ and $-8T/3$. The elementary coefficient bound $194T$ on retained support preserves the same $2^{512T}$ bilinear norm in sg:choice.

The scalar cancellation is independent. In $\Phi(y)$ the numerator term $(y-2)e^y+y+2$ has second derivative $ye^y$. Its double-integral bounds give $y/(6e^{2y})\le\Phi\le2y$ on $0<y\le1$. The logarithmic Riemann sum uses $\int\phi=0$ and $\int\phi\log=1$. For the total variation estimate one may use $7+(6+8+2)+3=26$ in place of $32$. The leading $e^{x/2}$ cancels exactly against the first continuous term since $\int\Phi=1$. Absolute values are taken only after this cancellation when integrating against the line measure. Commuting the convolution at fixed $x$ is justified separately by $3/4>1/2$. There is no bound here on arbitrary scalar rectangles of growing length.

### Sampling and the geometry interface

The count of cells is $1552T$. The sum of the two initial heights in one cell equals the unsigned envelope there. The variation allowance in the amplitude sum costs $4aB/T$ after multiplication by $a=1/16$, and the $4/n$ total rounding loss per cell costs $388T/n$ globally. The nonempty amplitudes have $\sum M_i\le24$, $\sum M_i^2\le96B/T$. The two profiles are bounded by one. Within a cell the continuous kernel is bounded by two. At every nonzero prime lag the two factors come from distinct cells.

The finite proof uses pairwise independent bit strings per cell, generated by a binary Toeplitz matrix and a common independent offset. For any two cells the highest differing bit gives successive pivots for the difference of their output words. This proves the exact pairwise uniform distribution by elementary counting. Rounding run probabilities down and putting the remaining mass on the empty choice costs at most $2M_i n^2 2^{-16384T}$. The small common collection of seeds is sufficient for the expectation of every quadratic term. Alternatively a product distribution with conditional means works.

The deterministic selection can be evaluated at the larger charges $T/(2^{20}B)$ and $T/(2^{20}B^2)$ because their contributions to the mean lower bound total $97/2^{20}$. Costs below these bounds can be chosen later. The sign adjustment at $17/2$ costs less than $1/1024$, followed by at most $9/4096$ to pick the half. The score still exceeds $127/128$. Corollary b10:sgweak allows a nonsymmetric numerical table with diagonal sum at most $r+1/64$ and all entries bounded by two. The change from $r$ in the trace and the table pairing costs at most $3re+1/64+2r^2e<1/32$. Even a pair of levels per station can be rounded using the scalar cross term with at most $1/128$ loss. This calculation leaves the usual $15/16$ additive allowance, with the angular error separate. All tests still require the same mixed table and angular measurements on the actual signed profiles. A collection of favorable marginal measurements does not supply those data.
