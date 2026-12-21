# Independent review of the modularity test

I checked team 05's proof (`teams/05/proof.tex`), including the revised degree and area bounds. The line numbers below refer to the revision with \(J_*=D^4\) and \(d_*=163J_*!\,J_*^{3J_*}\). The equation and lemma labels are more stable than the line numbers.

**Verdict.** I support the arithmetic implication from a successful certificate in b05:main. I found a false estimate in an external source used for the earlier height argument. The revised b05:classical avoids the estimate. Below I give a sharp uniform truncation for the reduced formal comparison, explicit rational height and dimension bounds, the counterexample and repair, and the checks at bad primes and in twists. The general existence assertion in b05:classical remains external. A primitive recursive test with true standard instances supplies a proof per fixed standard input. Its universal closure, or the corresponding universal closure over twist representatives in b05:oneinvariant, still needs a separate proof for the full arithmetic application.

## A uniform finite Frobenius comparison

This strengthens b05:formal, b05:degree and b05:finitefrob, lines 432–601. It uses the cusp, Hecke and integral-coefficient conclusions already proved before these lemmas. The trivial point count bound suffices.

**Claim.** At a prime \(p\notin S_0\) it suffices to compare the two sides of b05:sum through degree \(p^3\) in \(r\). If \(p\nmid\tau\), for \(\tau\) the trace from the point count, degree \(p^2\) suffices. The \(p^3\) bound is sharp for the comparison of the reduced formal maps with integer candidates of size at most \(p+1\).

Every cusp translate has zero constant and the bounds of b05:tail. On \(y\ge 1/2\) in a chart of width \(L\), split \(e^{-2\pi n y/L}\) into two equal exponential factors. One factor absorbs \(y\) at cost \(L\) for \(n\ge1\), and summing the other at \(y=1/2\) gives a computable bound. Take a common integer bound \(M\) over the finite list of translates. Reduction to the fundamental region, using the change of \(y\) under the slash operator, now gives \(y|f(z)|\le M\) on the whole rational upper half plane. The finite sampling argument at \(y=1/n\) gives
\[
              |a_n|\le e^{2\pi}Mn\le Cn
\]
with, for example, \(C=2^{12}(1+M)\). The integral coefficients and \(a_{p^{h+1}}=a_pa_{p^h}-pa_{p^{h-1}}\) imply \(|a_p|\le p+1\). Indeed \(|a_p|\ge p+2\) gives successive absolute ratios at least \(p+1\) by induction, since \(p+2-p/(p+1)>p+1\). For \(h=p(C+1)\) the inequality \((1+1/p)^h\ge 1+h/p\) already contradicts the upper bound.

Set \(a=a_p\), \(H=[a]\pi-\pi^2-[p]\). The proof of b05:sum uses the logarithm over the rational cyclotomic algebra only to the requested truncation. Before reduction, take the equality of the two integral formal group expressions in the monic quotient over \(\mathbb Z_{(p)}\). Substitution \(\xi\mapsto1\) there is defined modulo \(p\). Reducing the integrated logarithm itself could fail. The inverse of \(\bar T\) has unit linear coefficient, so inversion and formal subtraction preserve the order of agreement. For precision \(m\), computing \(U,W\) through \(m+e+3\) certainly suffices for \(-U/W\) through \(m\), by the leading term of \(W\) in b05:lead.

By b05:par, \(d(H)\le 2pa^2+8p^2\le 2p(p+1)^2+8p^2<p^4\) for \(p\ge5\). For a nonzero map here the abscissa is some reduced \(U_0(x)/V_0(x)\), and its formal parameter has positive order \(h=\deg U_0-\deg V_0\le d(H)\) because \(x(t)\) has pole order two. The leading order of any nonzero formal homomorphism in characteristic \(p\) is a power of \(p\). Comparing the first homogeneous terms of the homomorphism identity gives \((X+Y)^h=X^h+Y^h\). If \(h=p^s b\) with \(p\nmid b\) and \(b>1\), the coefficient at \(X^{p^s}Y^{h-p^s}\) would be \(b\ne0\). The map \(H\) is such a homomorphism because Frobenius respects the integral formal law over \(\mathbb F_p\). Thus \(h\le p^3\). Vanishing modulo \(t^{p^3+1}\) proves \(H=0\) on the generic point. The integer trace then follows by b05:degree.

This is a bounded argument over \(I\Sigma_1\). It uses explicit tails at one positive height per argument, a specified exponent in the contradiction, and a leading degree computed from coprime univariate pairs. There is no need for compactness over a family of formal truncations.

### Sharpness and the ordinary improvement

Here is a direct derivation of the characteristic equation. Write \(I\) for the identity, \(Q\) for the degree in b05:par and \(B(X,Y)=Q(X+Y)-Q(X)-Q(Y)\). By the parallelogram law, \(B\) is odd in each entry and
\[
 B(X+Z,Y)+B(X-Z,Y)=2B(X,Y).
\]
Swap \(X,Z\), add and cancel two in the integers to obtain additivity. Also \(Q(X\circ Y)=Q(X)Q(Y)\) by substitution of coprime homogeneous abscissa pairs. If the substituted forms had a common zero in an extension, the inner pair would give a defined projective point there and the outer pair would vanish on it. One checks a possible common irreducible factor by reduction modulo that factor, with a separate check at infinity. A constant map here is the zero map.

With \(\tau=p+1-\#E(\mathbb F_p)=B(\pi,I)\), multiplicativity gives
\[
 Q(\pi^2-I)=Q(\pi-I)Q(\pi+I)=(p+1)^2-\tau^2.
\]
Thus \(B(\pi^2,I)=\tau^2-2p\). Composition with \(\pi\) gives \(B(\pi^2,\pi)=p\tau\). Expansion now gives
\[
 Q(\pi^2+[p]-[\tau]\pi)
   =p^2+p^2+p\tau^2+p(\tau^2-2p)-2p\tau^2=0.
\]
The formal value at the origin is the origin, so this is the zero map. The point-count formula for \(\tau\) is the independent pole calculation of lines 566–576. All compositions use maps generated by addition, negation and Frobenius. Their additive identities can be read at the generic formal parameter, where Frobenius is the \(p\)-th power and commutes with the group law.

Consequently \(H=[a-\tau]\pi\). Since \(|a-\tau|\le 2p+1<p^2\), a nonzero difference contains at most one factor \(p\). Multiplication by a prime-to-\(p\) integer has formal order one. If \(p\nmid\tau\), then \([p]=([\tau]-\pi)\pi\) has order \(p\), so \(H\) has order at most \(p^2\). For \(p=5\) on \(y^2=x^3+1\), cubing permutes the field and \(\tau=0\). Taking the incorrect candidate \(a=5\) gives \(H=[5]\pi=-\pi^3\) of exact order \(125\). This defeats every smaller universal cutoff at that prime for the post-reduction comparison, including \(2p^2+7\). It makes no assertion about passing other tests of the certificate.

## Explicit sizes of the two linear systems

For lines 227–332 and 690–728, the following estimates make the finite search independent of any implicit height estimate for the coordinates of a modular map. Height means the larger of the absolute numerator and positive denominator of a reduced rational, with height one for zero. Use the article's \(L\), \(k=36d_*\), \(J=b(3k+2,N)+10\), \(C_*\). Set
\[
 b_2=b(2,N),\qquad P=\max(J+10,b_2^2),\qquad M=LP.
\]
For weight \(w=2,k\) put
\[
 s_w=L^{4w+1},\quad q_w=(2L)^w,\quad
 H_w=L^5[12L^2(M+1)^2]^w .
\]
There are at most \(s_w\) columns. Two labels determine a triple and \(j\) has \(L\) possible values. Through index \(M\) of \(q^{1/L}\) the coefficients of \(2L\) times one triple have integral polynomial representatives in \(\zeta\) of coefficient absolute sum at most \(12L^2(M+1)\). For the constant at \(a=0\) use \(L(Z+1)/(Z-1)=(Z+1)\sum_{i<L}iZ^i\). For positive index \(n\) each label uses at most \(2n\) summands. There are at most \((M+1)^w\) choices in a convolution and at most \(L^5\) pairs \((g,u)\). Thus multiplying every column by \(q_w\) bounds its coefficient absolute sums by \(H_w\), even in the slashed charts before reduction modulo a cyclotomic polynomial. At infinity the coefficient values after this multiplier are integers by the unit sums in b05:cols. The choice \(P\ge b_2^2\) covers the initial Hecke tests.

The first system has \(r_2=b_2+1\) rows. Multiplying through by \(q_2\) gives an integer augmented matrix with entry bound \(H_2+q_2r_2^2\) by the elementary bound on \(A_n\). For a consistent system take a maximal nonsingular pivot minor and set free variables to zero. The determinant formula bounds each numerator and a single common denominator by
\[
 D_f=r_2!(H_2+q_2r_2^2)^{r_2}.
\]
This applies with a fixed pivot convention by taking its chosen independent rows and columns. Coefficients of \(f\) through \(P\) therefore have height at most \(D_f(q_2+s_2H_2)\).

Write \(w(t)=t^3v(t)\) and \(T_c=qZ\), so that
\[
 v=1+At^4v^2+Bt^6v^3,\qquad
 {\cal L}'=(1-2At^4v-3Bt^6v^2)^{-1},\qquad
 X_c=q^{-2}Z^{-2}/v(T_c),\quad Y_c=-q^{-3}Z^{-3}/v(T_c).
\]
Compute \(v\) by triangular recurrence, then the inverse series, then integrate coefficientwise. In \({\cal L}(T_c)\) each coefficient of \(T_c\) occurs with coefficient one and the other terms involve only earlier indices. The nonzero constant of \(Z\) is \(c\). Through \(J\) for the Laurent series one needs \(Z\) through \(J+3\), so \(T_c\) through \(J+4\) is enough. The product with \(V\) uses its coefficients through \(J+3\).

For a generous integer estimate put
\[
 H=\max(2,P,|A|,|B|,C_*,D_f(q_2+s_2H_2)),\quad
 T=1000(P+1)^6,\qquad R=(2H)^{2^T}.
\]
One rational operation on inputs of height at most \(h\) gives height at most \(2h^2\) whenever defined. The displayed series computations and \(c^{-2},c^{-3}\) use at most \(T\) operations. Indeed one truncated product costs at most \(2(P+1)^2\) scalar operations. Inversion at a unit constant needs at most \(4(P+1)^2\) by recurrence. Even recomputing all powers through \(P\) at each of \(P\) triangular steps and recomputing the products in the equation for \(v\) at every step fits within that allowance. Thus \(R\) bounds all the rational heights needed here.

There are at most \(3s_k\) unknowns and at most \(r=3(e+1)+2(J+4)\) equations in the second system. Multiply by \(q_k\) times the product of denominators of the coefficients of \(X_c,Y_c\) through \(J\) and of \(c^{-2},c^{-3}\). There are at most \(2J+9\) such denominators. Each augmented integer entry is bounded by
\[
       H'=(J+5)(q_k+H_k)R^{2J+10}.
\]
Each numerator and a common denominator for the output are bounded by \(D_{\rm par}=r!(H')^r\). Using the actual common pivot denominator or the least common multiple of the reduced denominators, all exceptional primes in \(S_0\) are bounded by
\[
                         D\,C_*^2 q_k D_{\rm par}.
\]
Here the multiplier for the columns is \(q_k\). The bound on the primes is determined before expanding \(f\) at those primes. One can now repeat the weight-two coefficient estimate at the enlarged Fourier index. There is no feedback from this enlargement into the systems.

Finally if \(U=X_cV+O(q^{J+1})\) and \(W=Y_cV+O(q^{J+1})\), the two products \(X_cV,Y_cV\) already have nonnegative orders by \(e\ge3\). The operator \(q\,d/dq\) preserves an error of order at least \(J+1\). The polynomial and differential identities in b05:cubic and b05:diff therefore hold through \(J\) for every output satisfying the linear equations. A choice of free variables cannot spoil the two checks.

## A counterexample in the old height source and the repair

The estimate in [Murty and Pasten, Lemma 5.2, pp. 7–8](https://people.math.harvard.edu/~hpasten/preprints/modabcJNT.pdf#page=8) loses a factor \(24\) from the product for the weight-twelve discriminant. Take \(\tau=1/2+2i\) and \(q=-r=-e^{-4\pi}\). For \(0<r\le1/100\),
\[
 \log|\Delta_{\rm mod}(\tau)/q|
 \ge 24\left(\log(1+r)-\frac{r^2}{(1-r)(1-r^2)}\right)>20r.
\]
The lower bound follows from the \(n=1\) factor and \(\log(1-x)\ge -x/(1-x)\) on the rest. The cited upper bound is \(-\log(1-r)/(1-r)<2r\). This invalidates using that estimate as written. No conclusion about the later height theorem is needed.

The revised argument in lines 808–827 uses just the two sheets of the short equation and the width-one strip. Put \(g(x)=x^3+Ax+B\). The area of \(dx/(2y)\) equals \(\frac12\int_{\mathbb C}dA/|g(x)|\). In a cell closest to one root, let \(a\le b\) be the distances from it to the other roots and \(s\) the radial coordinate. The other distances are bounded below by \(\max(s,a/2)\), \(\max(s,b/2)\). Integration on the three intervals cut out by \(a/2,b/2\) gives the cell bound
\[
 \frac{2\pi}{b}(2+\log(b/a)) <6\pi
\]
because \(1\le\sqrt{|\operatorname{disc}(g)|}\le2ab^2\) and \(2+\log(2b^3)\le2+\log2+3(b-1)<3b\). Total area is at most \(18\pi\). The strip \(|\Re z|<1/2,\Im z>1\) injects since a nonzero lower left matrix entry sends height \(y>1\) below one. The first Fourier coefficient alone gives \(\int |f|^2\ge e^{-4\pi}/(4\pi)\) there. The pullback of the area gives \(\pi|c|^2 e^{-4\pi}\le18\pi\deg\phi\). With \(c=c_E/u\), \(u\) an integral model scale of absolute value at most \(D\), this implies both height bounds for \(c\). This repair is incorporated in the article.

### External inputs to the existence argument

I checked the following uses in b05:classical, lines 730–867.

* [Breuil, Conrad, Diamond and Taylor, Theorem A and introduction](https://math.stanford.edu/~conrad/papers/tswfinal.pdf#page=1) provides classical modularity. For the conductor divisibility and local factors see [Stoll, §23](https://www.mathe2.uni-bayreuth.de/stoll/teaching/ElliptischeKurven-SS2023/Notes-EllipticCurves-pub-screen.pdf#page=112). A separate accessible reference for the Fricke eigenvalue at trivial character is [Computing classical modular forms, §8.3](https://sites.math.rutgers.edu/~sg1108/Mathematics/cmfs-mf-021120.pdf#page=28).
* [Khuri-Makdisi, Theorems 3.5 and 5.1 and Corollary 3.13](https://arxiv.org/pdf/0903.1439) gives the product span at principal level for the required weights, including weight two. Averaging over the image of \(\Gamma_0(N)\) and taking finite Fourier combinations in \(j\) to isolate \(u=1\) gives the needed span of rational columns. Rational elimination works because the truncated right sides are rational. The clearing form at a noncuspidal pole has a zero in the quotient parameter even at an elliptic point, since the invariant function \(j-j(z_0)\) vanishes there and \(\Delta_{\rm mod}\) is a unit. At a cusp the order of \(\Delta_{\rm mod}\) in the cusp parameter is at least one. Three times the total pole-fiber multiplicity is at most \(3d_*\).
* [Murty and Pasten, Theorem 4.1 and §6](https://people.math.harvard.edu/~hpasten/preprints/modabcJNT.pdf#page=6) states the modular-degree divisibility with the congruence number in precisely the orthogonal integral cusp-form convention, and the integral minimal differential scalar. The separate cyclic degree classification in [Theorem 2.1 of arXiv:1711.00412](https://arxiv.org/pdf/1711.00412#page=3) bounds a least-degree rational isogeny by \(163\). A noncyclic kernel would contain the full \(\ell\)-torsion for some prime \(\ell\), permitting factorization through \([\ell]\) and a smaller degree.
* [Stein, Theorem 9.4 and its following paragraph](https://www.wstein.org/books/modform/modform/newforms.html) supplies the direct decomposition including the translates from proper levels and the separation on the new subspace by operators away from the level. In the determinant argument the orthogonal complement includes all those translates. No assertion of simultaneous diagonalization of bad-prime operators on old spaces is used.

For the revised degree calculation the integral full lattice is justified by the independent columns and injection into the first \(1+b(2,M)\) coefficients. It has full rank because the Fourier vectors of the columns are rational. A common scalar makes every column integral at all indices. The integral Hecke action therefore puts every conjugate of \(a_p(h)\) among the eigenvalues on the full space. In the case of zero constant, a nonzero coefficient of least index \(n\) forces \(p\nmid n\), by the recurrence at \(n/p\) otherwise. For \(|\lambda|>p^2+1\), successive ratios in absolute value at the indices \(p^jn\) exceed \(p^2+1-1/p>p^2\), contradicting the quadratic coefficient bound. Each positive index in the individual weight-one labels has at most twice the divisor count as its number of summands. The convolution of two such bounds grows at most quadratically. The newform recurrence now gives \(|a_i(h)|\le i^3\) in every embedding. The selected nonzero determinant divided by the congruence number is an algebraic integer, since replacing the row of \(f\) by the congruent orthogonal form makes the determinant zero. Some embedding has absolute value at least one by the norm, giving the displayed \(J_*!\,J_*^{3J_*}\) bound. This argument needs neither the erroneous product inequality nor a small-level table.

## Local data and twists

The changes of variables at lines 68–118 are adequate also for rational shifts with denominators at other primes. The valuation exclusions work in characteristic-zero local coordinates. At \(2\), a negative \(v(s)\) forces \(v(s)=-1,\ v(r)=-2,\ v(t)\ge-3\), and \(3r^2\) is alone at the lowest valuation in the fourth numerator. At \(3\), negative \(v(r)\) forces \(v(r)=-1,\ v(t)\ge-1\), leaving \(r^3\) alone at the lowest valuation in the last numerator. Once one larger integral scale is possible, residues modulo \(p^6\) suffice for scale \(p\). Conversely two terminal models related by a rational change have unit relative scale and mutually inverse integral changes. This proves invariance of the residual tests. A shortcut that reduces the original short equation without these changes fails for the level-eleven example at both \(2\) and \(3\). The short model looks cuspidal with trace zero at both, while the minimal model gives good traces \(-2,-1\).

For clarity the singularity test can be proved total directly. Infinity is smooth. In odd characteristic complete the square to a cubic. A repeated root, if present, is unique by degree and is rational because Frobenius preserves it. Equivalently use the gcd with the derivative, treating a zero derivative in characteristic three by cubing. In characteristic two the two gradient equations are
\[
             a_1x+a_3=0,\qquad a_1y=x^2+a_4 .
\]
If \(a_1\ne0\) they give one candidate to test. If \(a_1=0\) and \(a_3\ne0\) there is none. If both vanish, the second equation fixes \(x\) and the cubic fixes \(y\) by squaring. The tangent at a singular point with abscissa \(x_0\) has equation
\[
             Y^2+a_1XY-(3x_0+a_2)X^2=0.
\]
The \(Y^2\) coefficient is one. All directions can therefore be counted with \(X=1\), also in characteristic two.

I checked b05:twist and its application, lines 874–999. For a signed squarefree \(m\equiv1\bmod4\) coprime to \(D\), twisting the completed equation and retaining \(a_1,a_3\) is integral at \(2\). Terminality is preserved at any \(p\nmid m\) because twisting a smaller model again and undoing the unit scale \(m\) would decrease the original discriminant valuation. When \(m\equiv5\bmod8\) the right side of the uncompleted equation changes modulo two by \((a_1x+a_3)^2\). This reverses the trace by exchanging the zero- and two-ordinate fibers. It toggles the split type of a node and leaves the double tangent case unchanged. At a prime dividing \(m\) the good original short model twists to discriminant valuation six and a double tangent. At all other odd primes the quadratic multiplier on the trace comes directly from the completed equation.

The matrix computation with \(M=|m|\) gives
\[
 R_a W_{NM^2}
 =\begin{pmatrix}(1+aNb)/M&a\\Nb&M\end{pmatrix}M W_N R_b,
 \qquad b\equiv-(aN)^{-1}\pmod M.
\]
The first matrix has determinant one and lower left entry divisible by \(N\). Thus the sign is \(\epsilon\chi(-N)\), including the sign for negative \(m\). The decomposition of an arbitrary twist into \(s m h^2\) chooses the sign of \(m\) by its residue modulo four, putting the remaining sign on \(s\). The finite list of signed squarefree divisors of the original \(D\) suffices. For b05:oneinvariant, the pair \((3uv^3,2uv^5)\) has \(4A^3/(27B^2)=u/v\). Removing the largest common square and cube scale ensures that an integral equation with the same nonexceptional invariant has an integral twist parameter. This justifies the uniform finite list per invariant.

## Other arithmetic checks

* In b05:cut one needs the cosets \(\Gamma_0(N)\backslash{\rm SL}_2(\mathbb Z)\), now written explicitly. Right multiplication permutes the factors of the product. The finite selection of first nonzero coefficients works by \(\Sigma_1\) collection for nonzero witnesses followed by bounded maximization of the number of simultaneous positive answers. The upper bound improves by a factor at most \(\sum_{n\ge4}e^{-n/2}<1/2\) on each step. The assertion being iterated is a \(\Pi_1\) bound on all rational points at every precision. No induction over arbitrary sets of real numbers is needed.
* In b05:testhecke, the operator on a prime dividing the level has no second summand. For a larger unchecked prime \(p>b(2,N)\), the already verified small-prime recurrences give \(a_{np}=a_na_p\) through the same cutoff by induction on \(n\). The fixed denominator from the columns forces integrality via the exact denominator of \(a_{p^e}\). This is the integrality needed in the uniform truncation proof above.
* At the exceptional invariants I checked b05:period, b05:support and the scalar and lattice normalizations in b05:poisson and b05:gauss. In the ramified Gauss comparison, if the ratio is close to no root modulo \(\lambda^3\) in the quartic case, at most two root differences have valuation two, and the total is at most six. In the cubic case failure modulo \(\lambda^2\) gives a total at most three. Thus the stated precisions seven and four suffice. The special good model at \(2\) when \(B=16B_o,\ B_o\equiv1\bmod4\) is \(Y^2+Y=X^3+(B_o-1)/4\) with trace zero. The Poisson dual coordinate \(\overline{2\beta/(\delta M)}\) and lattice area \(\sqrt d\,\nu(M)/2\) yield exactly the factor \(4/(d\nu(M)\bar M s^2)\). The root-number identity squares to one by a nonzero first-term evaluation. The direct decay estimate b05:cmdecay also avoids needing the full multiplier calculation if only rational decay is used.

## Independent finite checks

`teams/29/review05-check.py` uses only Python integer and rational arithmetic. A fresh run passed the following checks.

| Test | Result |
| --- | --- |
| Every general Weierstrass coefficient vector at \(p=2,3,5,7\) | 20,207 reduced models |
| All listed unit twists at those primes | 121,274 comparisons of both local coefficients |
| Integer Fricke matrix identities at sample levels and odd moduli | 6,746 comparisons |
| Level 11 with the given columns and group sum | Both cusp constants, Fricke and checked Hecke relations through index 6 |
| Level 11 Fourier data and point counts | All 30 displayed coefficients and every prime trace through 53 |
| Level 11 cubic and differential equations | Exact rational identities through index 54 |

These checks exercise the formulas and the small explicit certificate. They do not enumerate the much larger deterministic search, nor can they decide its universal success. I found no further blocker to using the revised conditional result or the fixed-invariant results in the arithmetic growth argument.
