# Research notes on the bounded chart construction

## Three separate length parameters

The modularity application raises coefficient precision twice after choosing a deck group. Write \(h\) for the original jet length, \(t\) for a coefficient precision and \(L\) for a local chart weight. In the graph argument the cyclic factors still have order \(\ell^h\), but the edge lattice is over \(\mathcal O/\ell^t[\Delta]\). Thus \((\tau_i-1)^{\ell^h}=0\) modulo \(\ell\), and the ideal of all \(\tau_i-1,\ell\) dies by exponent
\[
                  t(1+n(\ell^h-1)).
\]
This is the change needed in using b04:auxmodule. One cannot infer \(\ell^h=0\) from the chosen group when \(t>h\). The lifting idempotent on a finite list of modules of size at most \(W\) can be evaluated using the common power \(W!\). Genuine polynomial deck jets are requested only through \(h\). The local chart digits depend independently on the actual functions and the chart extension.

## Replacing open-ended searches

For \(F/K(x)\) with multiplication tables consider a nonzero \(z\) and clear the coefficients of its characteristic polynomial in \(x\), to degree at most \(B\). At a point of index \(e\) over \(x\), two terms must have equal minimum order, so \(|\operatorname{ord} z|\le eB\). Outside the zeros of the leading and constant coefficients and the infinite fiber, every order is zero. I use this before requesting a Laurent expansion at a possible cancellation.

The same matrix gives a degree bound for changing to an arbitrary separating \(X\). With content removed, the characteristic polynomial \(H(x,Y)\) is \(P(x,Y)^l\) times a scalar and the new degree is \(\deg_x H\). Construct the new multiplication table by taking scalars in \(K(Y)[x]/P\), extending the old one, then imposing \(Y=X\) by linear equations. A repeated factor in \(H\) matters. Using only \(\deg_x P\) loses the factor \(l=[F:K(x,X)]\).

At the new fiber take a uniformizer \(s_i\) at each point of order \(e_i\) over the base parameter \(y\). The terms \(s_i^j y^k\), \(0\le j<e_i\), have distinct successive orders. To prove the global basis still spans the product, assign the residue column supported at one point and power at a time. The old inverse matrices and polynomial remainders give these jets globally. The new column matrix is the identity modulo \(y\) and can be inverted by its unit recursion. Thus even if the new fiber is wildly ramified there is no need to write \(y\) as the exact \(e_i\)-th power of a parameter.

## Local coefficient detection

At a disk or a node \(uv=c\), normalize \(\nu(\varpi)=1\) and put \(a=\nu(c)\). A term in \(u^j\) or \(v^j\) with coefficient \(x\) has weight \(2\nu(x)+j\). The product \(uv\) has weight at least two. This permits multiplication and substitution of positive-order parameters by finite tables. For a proposed integral algebraic series \(f\) compute a polynomial equation in a single variable over \(K(u)\). Even starting from a coupled simple system one can perturb by \(tY_i^D\) with \(D\) above the total degrees. The monomials with all exponents below \(D\) give a reduction matrix of size \(D^s\). The characteristic relation holds by the adjugate on the column containing one, with no need to prove monomial independence. After clearing denominators, if the relation is divisible by \(t^r\), lifting the original simple solution up to \(t^r\) gives the nonzero specialization.

A nonzero \(f\) therefore has a complementary integral series \(g\) with \(fg=P(u)\ne0\). At the first boundary let \(W\) be the minimum coefficient valuation of \(P\). Each factor has minimum at most \(W\). The first exponent attaining that minimum is at least \(-\lfloor W/a\rfloor\). Since the two first exponents sum to the first exponent of the product, it is at most \(\deg P+\lfloor W/a\rfloor\). This detects the zero case as well.

The same argument detects interior multiplicities. At a root \(r\) put \(u=r(1+z)\), so \(v=(c/r)(1+z)^{-1}\). Both scales have positive order. If \(P\) begins with \(Cz^k\), the first two nonzero degrees of the factors sum to \(k\) and the valuations of their leading coefficients sum to \(\nu(C)\). It suffices to use degree \(k\) and precision \(\nu(C)+1\). Earlier apparently vanishing coefficients cannot mask a term further out in vertical precision because the leading valuations are bounded by the product. Removing a zero costs at most \(2\nu(r)+1\) weight using
\[
       (v^j-(c/r)^j)/(u-r)
          =-(v/r)\sum_{i=0}^{j-1}v^{j-1-i}(c/r)^i .
\]
After every interior zero is removed the complementary polynomial has affine minimum throughout the annulus. The two concave minima of the factors sum to this affine function and so are affine. Their endpoint exponent bounds give a finite lower-envelope calculation.

### Correcting the normalized Laurent cutoff

The first draft used a lower exponent depending only on the target precision after dividing a boundary expression by its minimum coefficient power. This fails already for
\[
 g=\varpi^{m-1}+v^m,\qquad
 f=\varpi^{m-1}u^m+\varpi^m,\qquad c=\varpi .
\]
On the \(u\)-boundary the normalized denominator is \(1+\varpi u^{-m}\). Dropping the second term gives a false constant \(\varpi\) in the quotient modulo \(\varpi^2\), while \(f/g=u^m\). This is the counterexample of teams/26/annulus-offset.tex.

The repair in b15i:jets uses the original minima \(U,W\) of \(f,g\) and computes \(d=b+W-U\) for output precision \(b\). If \(d\le0\), the quotient is zero at that precision. Otherwise the normalized factors have lower exponents bounded by \(-L_f,-L_g\) with \(L_f=\lceil(U+d)/a\rceil\), \(L_g=\lceil(W+d)/a\rceil\). If \(r\) is the first exponent on reduction of the normalized denominator, a sufficient upper exponent through output \(N\) is
\[
                 N+(d+1)|r|+L_f+(d-1)L_g .
\]
The \(j\)-th geometric term uses the exponent shift \(-(j+1)r\), and the extra \(|r|\) is for the unit part of the denominator. Each boundary needs its own minima. The bound for integral normal expressions before normalization stays unchanged.

## Actual cover and sections

An initial problem with the cusp calculation is that a Fourier variable is not known to be algebraic over the modular field. The first cusp permits a tame root of \(\lambda\). At the other cusp \(s=\lambda^{1/f}\) has order three in \(r=w^{1/(3d)}\), and \(Z=\lambda/u\) has order \(f=d/2\) prime to three. Choose \(3a+fb=1\). Then \(s_1=s^a Z^b\) is algebraic, and its series in \(r\) has invertible linear term. Inversion gives the necessary jets without a wild unit root. One-coordinate polynomial equations then follow by changing the field variable to \(s_1\).

There is a second way to avoid analytic choices. The global characters of the two cubic covers can be computed on the principal table by finite eigenprojections. The first cube has orders \(1,-1\) at the two cusps modulo three and no others. For the second cube, the three elliptic lifts above \(s^3=-27\) have multipliers \(\zeta^2\). The character exponents at them are \(j,j,j+1\), so the cube orders are \(-j,-j,-j-1\) modulo three. Coefficient conjugation negates the label character and also inverts \(\zeta\). The orders at the two nonreal values must therefore agree, so \(s=-3\) has the exceptional order. With the cusp order this determines the radicand up to a cube. This argument also fixes the actual sign labels used in the Fricke calculation.

For the simultaneous base the main quantitative issue is recognizing the normalized reduction \(z\) of a rational expression even after cancellation. Rather than searching arbitrarily many residue functions, write a polynomial equation over a separating lift and reduce after normalization. For coefficient degrees at most \(B\) and leading coefficient \(a_d\), the product \(a_d z\) is integral off infinity and has a pole bound \(2B\) on the base scale. Choose a basis \(e_i\) integral off infinity of bound \(H\). The traces of \(a_d ze_i\) have degree at most \(2B+H\). By the adjugate of the trace matrix its determinant times \(a_d z\) has coordinates of degrees at most \(2B+H+2H(n-1)\). Equality of such functions is detected at one ordinary disk by the resulting pole count. This gives actual exclusion sets for the sections used in b03c243:common, including the choice of integral columns before taking their signed minors.

