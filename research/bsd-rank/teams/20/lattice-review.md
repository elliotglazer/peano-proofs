# Rational lattices in the trace-zero prime argument

## Verdict

The rational-parameter theorem belkl:main survives review. I found no fatal issue in the lattice argument, its use of the series and algebra results, or the two uses of the product formula in the diagonal argument. The coefficient identity is uniform in the odd prime, the two rational coordinates and the precision. The proof works for internally finite grids in $I\Sigma_1$ with the fixed primitive recursive approximation procedures of the text. The strip extension is optional for both applications. I give explicit precision choices below to clarify this interpretation.

This is a mathematical proof review. I have not checked the separate reduction theorem belkr:main or carried out a formal derivation in a proof assistant.

## Source versions

Line references use these local files relative to the original manuscript directory. The last column is the SHA-256 digest.

| Key | File | Digest |
| --- | --- | --- |
| L | teams/02/elkies-lattice.tex | 061A35D3495DA77C1E2CC69B5938EEDF120E08747403B7AB8829F4A9461B20E8 |
| S | teams/03/elkies-series.tex | B6E4CC76D673B5ADD230B5030E4A049B2E404ADBEC708EA7E22803786249F076 |
| A | teams/29/elkies-algebra.tex | AA33C6E534B787FE719709E62058383B8E1FC8189E09B98190BFABB1CDC4A7B2 |
| T | working/elkies.tex | E63D353983A9E5033C18FF7467E43ED6E99B30962C8372A95077A26106DB3482 |

## Coefficients, periods and local evaluation

S 85–110, 230–304, 390–433 use the lattice $2\pi i L_\sigma$. Hence L 31–60 must include the factor $\lambda^{-2}$ in $X$, with $\lambda=2\pi i$, and use $D=\lambda^{-1}d/dz$. It does. For $L=cL_\sigma$ and $w=\lambda z$ the identity $X_L(z)=c^{-2}X_{L_\sigma}(z/c)$ gives $\alpha=c^{-4}E_4/240$ and $\beta=-c^{-6}E_6/6048$ as the regular coefficients of $w^2,w^4$. This yields
\[
 A=-5\alpha,\quad B=-7\beta,\quad
 4A^3+27B^2=-c^{-12}\Delta/16,\quad
 j=1728\cdot4A^3/(4A^3+27B^2).
\]
In particular the factor $3c^{-12}/64$ in the lower bound $d_L$ is correct. The proof of the discriminant bound in S reduces a rational parameter by minimizing the rational squared lattice length and uses a series estimate at the reduced height. It does not use a lattice addition law or the quotient identity.

For L 74–115 put $b=\max(|p|,|q|)$. The bound $|\omega|\ge b/U$ gives a finite proximity test for rational centers. Outside the stated square the norm of the subtracted summand at $k=0$ is bounded by $8(R+1)|\omega|^{-3}$, since $\sum_{j\ge1}(j+1)t^j\le 6t$ for $0\le t\le1/2$. For $1\le k\le4$, use $(k+1)!2^{k+2}|\omega|^{-k-2}$ and $|\omega|\ge1$. Summation with $8b$ points per shell gives exactly the stated allowance. For a shift of size $b$ the subtracted constants cancel in the difference of the *same two index squares* before reindexing the inverse squares. The unmatched strip contains at most $(2M+2b+1)^2-(2M-2b+1)^2$ terms with norms at most $16U^2/M^2$. Thus no conditional rearrangement of the individual inverse squares is needed.

In L 117–142 all possible poles, including every translated one, lie on the same rational grid $\ell^{-1}L_\tau$. If the center is within $8\rho$ of such a point, its distance from that point plus the new radius is at most $9\rho$. The old radius $16\rho$ is valid since distinct grid points are separated by $64\rho$. Reduction of the center by rational floors and the slack in $R$ cover the displacement to this nearby point. All distances for the branch can be compared as rational squares.

Here is an explicit precision rule for the translation step. After cancellation of the principal part, let $K\ge1$ bound the power series norm at $16\rho$. In the coefficient of degree $j$ at the new center the error from old degrees $n\ge N$ is at most
\[
 K\rho^{-j}(9/16)^N .
\]
This follows by the binomial theorem applied with the absolute displacement and radius $\rho$. Take $N=2q$ with $q=t+1+\lceil K\rho^{-j}\rceil$ for error at most $2^{-t-1}$, as $(9/16)^2<1/2$. Coefficients below $N$ of a Laurent product need each input only through $N$ plus the sum of its factors' pole orders. For each such input L 87–103, 418–431 give a finite cutoff and rational arithmetic error allocation. This fills in a primitive recursive choice even for variable $j$ and variable numbers of translates. When two regular descriptions overlap they agree on ordinary rational points by the underlying sums. A removed point is reached by rational displacements with the geometric tail estimate. Comparing successive coefficients uses division by a chosen nonzero rational displacement and the same estimates, with no analytic identity principle.

## The polygon argument

L 144–202 uses an ordinary $z$ derivative. If $\sum |a_n|\rho^n\le B$ on finite sections, the Taylor error at $|h|\le\rho/2$ is bounded by $B|h|^2/\rho^2$, and the derivative change by $2B|h|/\rho^2$ since $n2^{-(n-2)}\le2$ for $n\ge2$. The stated constants allow slack. Evaluating at named polygon vertices only requires approximation by rational centers. These estimates remain valid with the text's constants by taking finer rational tables inside the larger radius. In particular a vertex near a removed point requires no test of equality of names.

For $N=m^2$, S 43–83 gives $2/N\le|\zeta-1|\le16/N$. With $m\ge 16R/\rho$ and $m\ge4$ both $R|\zeta-1|$ and $R/N$ are at most $\rho/4$. The cyclic shift of the average with weight $\overline{u_k}$ multiplies it by $\zeta$. On dividing by $\zeta-1$, one gets the error $Cr^2|\zeta-1|$ in $M(r)-rA(r)$. In the radial step substitute $|A(r)-M(r)/r|\le Cr|\zeta-1|$ and divide by $r+h$. Summing gives the claimed $7CR/m$ allowance because $\sum_{j\le m^2}1/j\le2m$. There is no passage to a circle integral.

Given $\varepsilon>0$, take an integer $R>2B/\varepsilon$ first, then $m$ satisfying the preceding restrictions and $m>14CR/\varepsilon$. This proves the closed equality $F'(z)=0$. For segment length at most a rational $D_0$, take $n>2D_0/\rho+CD_0^2/\varepsilon$. The total Taylor error on the segment is then smaller than $\varepsilon$. The entire argument has primitive recursive bounds with parameters $B,\rho,\varepsilon$ and the prescribed centers.

## Equations, division and separation

The two differential equations in L 210–230 give Laurent differences with zero principal part and zero constant at the origin after substituting $A=-5\alpha,B=-7\beta$. For the cleared chord identity at $-v$ the constant on each side is $4b^2$. At the origin the coefficients in $X(z+v)$ through degree three, in $w$, are $u,2b,3u^2+A,4ub$. Substitution into L 236–239 cancels all three potential negative coefficients. The polygon argument then makes the chord difference constant, and its value at $-v$ makes it zero. Comparison at $z=v$ is legitimate because $2v\ne0$ on the odd grid. It yields $4b^2(X(2v)+2u)=f'(u)^2$ without dividing by $b$.

The order of the next steps matters. Compute $H$ at coarse precision on the finite grid, with slack as in L 261–264. Then $|f'(u)|^2\le12H|b|^2$ and $|f(u)|\le H|b|$. Expanding the displayed Bézout identity at L 267 gives the constant $4A^3+27B^2$, so $|b|\ge d_L/(5H^2)$. For $v\ne\pm t$ both signs of the cleared chord have regular values. Adding their two modulus bounds gives $2|\mathcal Y(v)|\le4H|X(v)-X(t)|$. Thus $\eta=\min(1,d_L/(10H^3))$ works before any abscissa difference or ordinate has been inverted.

For L 277–312 the cosets yield precisely the horizontal lattice $\ell^{-1}L_{\ell\tau}$ and the $\ell$ lattices $L_{(\tau+a)/\ell}$. The pole coefficient is the same in every translated sum because $w=\lambda z$ is unchanged. The pair $\pm v$ contributes $D^2X(v)$ and $D^4X(v)/12$ to the two regular coefficients. Differentiating the equation twice gives $2f'(u)$ and $4f(u)+2u f'(u)$. These match A 216–249 including the factors $-5,-7$. The quotient denominator is now bounded below by $d_{L_C}$, independently of any injectivity statement for a complex parametrization.

## Specialization of the torsion algebra

A 184–214 defines polynomial pairs over the coefficient variables. In the even step the second coordinate at $X(v)$ is $4G_k^4 f(X(kv))$. In the odd step it is $(G_kG_{k+1})^2(u-t)^2$ with $u=X(kv)$ and $t=X((k+1)v)$. The sum of the opposite cleared chords gives
\[
 (u-t)^2(X((2k+1)v)+X(v))=2(u+t)(ut+A)+4B.
\]
For $2k+1<\ell$ the two arguments are distinct modulo sign. For $2k+1=\ell$ they are opposite and only the second coordinate is needed. Thus L 314–339 proves exactly the recurrence in A, including the boundary $\ell=3$. The decreasing rational sequence $b_1=1$, $b_n=\eta^2 b_{n-1}^4$ supplies a uniform lower bound at all earlier stages. One never evaluates $X(\ell v)$.

A 204–214 gives a monic $g$ whose coefficients are rational polynomials in $A,B$. Equivalently the odd recurrence itself gives the square, with leading square root coefficient $\ell$ up to sign. The implication $G_\ell(X(v))=0\Rightarrow g(X(v))=0$ is valid for names since $|g^2|=|g|^2$. The evaluation matrix on $r=(\ell^2-1)/2$ sign classes has determinant modulus at least $\eta^{r(r-1)/2}$. Conjugating multiplication matrices by this evaluation matrix justifies all the following bounds.

| Inverted quantity | Lower bound on modulus |
| --- | --- |
| Source cubic denominator | $d_L$ |
| Evaluation determinant | $\eta^{r(r-1)/2}$ |
| Determinant of multiplication by $G_i$ | $b_i^r$ |
| Determinant of multiplication by the quotient cubic denominator | $(\min_C d_{L_C})^r$ |

These are all the variable denominators in the free-algebra calculation A 311–339. In particular one must use the **polynomial** $Q$ of A 370–396 before specialization. Its temporary model with $X/(1728-X)$ is unnecessary here. L 372–383 correctly clears the listed denominators and multiplies by $4A^3+27B^2$ to permit rectangular interpolation on all rational pairs. Monic reduction modulo $g$ introduces no further denominators in the variables. After substitution, the bounds in the table allow cancellation. This argument covers $j=0,1728$ and never tests either equality. Each line contributes $m=(\ell-1)/2$ equal diagonal factors, and the next unknown coefficient of a monic $m$-th power has multiplier $m$. No separation of distinct quotient invariants is used.

## Arithmetic interpretation and uses

S 10–34 and L 418–439 provide the requisite convention. Each family has a fixed primitive recursive approximation procedure with arbitrary integer parameters. A closed inequality is a universal precision assertion on rational tables. Induction on these assertions follows by $\Sigma_1$ induction backwards from a proposed failure. This covers the simultaneous earlier recurrence cases and the recovery of monic coefficients. A table of variable length is handled by first bounding the moduli, then propagating error budgets backwards over its finite dependency order, then computing the needed entries. Thus an individual step does not call an unbounded search for a successful precision. The proof uses no uniform interpreter for arbitrary indices of primitive recursive functions.

If the optional corollary L 395–416 is read with free name parameters, a precise formulation is to fix a family as above, or to give the estimate for each individual rational approximation. For clipped input error $e$ and the constants of those lines, the discrepancy of each coefficient is at most
\[
 (dPM^d+\ell(\ell+1)M^\ell)L'e .
\]
This uses S 435–496 on the enlarged strip. The polynomial norm on the product side is bounded by telescoping $\ell+1$ factors of norm at most $M$. This finite estimate already gives the general corollary for the stated convention.

T 99–168 uses only $\tau=i\ell m$ with positive integral $m$, so the rational theorem suffices. For diagonalization at the roots of unity one may use the determinant bound $(2/\ell)^{\ell(\ell-1)/2}$ by S 43–83. The regularized product has $\ell+1$ factors of norm at most $2C$ after distributing $\ell^2$ powers of $t$ to the first and $\ell$ to each remaining factor. This agrees with the stated common power and bound. A small simplification in T 153 is to take $2^{-16m}<t<2^{-m}$, immediate from the coarser bounds on $\pi$ and $e$. The stronger lower bound in the text is also true. For example seven terms of the alternating sum give $\pi<10/3$, while the factorial series gives $e<11/4$ and $(11/4)^{20}<2^{30}$.

T 185–225 uses rational heights from S 507–529. For the second line the fixed residue is $(\ell-1)/2$ and the determinant-one map $(z-1)/(2z-1)$ indeed sends $1/2+iy/\ell$ to $1/2+i\ell/(4y)$. Both unpaired heights on each line exceed $H+3$ under the stated threshold. All other factors occur in conjugate pairs. Vanishing pairs cause no difficulty for the closed inequality on the diagonal. Passing to the squarefree part by rational increments on both sides preserves the strict sign even at a repeated root of the diagonal.
