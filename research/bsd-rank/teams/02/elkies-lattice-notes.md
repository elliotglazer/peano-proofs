# Analytic evaluation of the cyclic quotient product

20 December 2026 · Article fragment (`teams/02/elkies-lattice.tex`) ·
Series input (`teams/03/elkies-series.tex`) ·
Algebraic input (`teams/29/elkies-algebra.tex`) ·
Diagnostics (`teams/02/elkies-lattice-check.py`) · Results (`teams/02/elkies-lattice-checks.txt`)

## Target and scope

For each odd prime $\ell$, the algebraic construction $Q(X,Y)$ satisfies

$$
 Q(j(\tau),Y)=(Y-j(\ell\tau))
      \prod_{a=0}^{\ell-1}(Y-j((\tau+a)/\ell)).
$$

The primary arithmetic inputs are the two rational coordinates of
$\tau$ in the upper half-plane, the prime, a coefficient index and
precision. Primitive recursive approximation algorithms define
coefficient names whose equality at all precisions is proved in
$I\Sigma_1$. The final corollary extends this equality to a given
complex name in a supplied positive strip.

## Working arguments

### 1. Keeping pole checks rational

Use rational lattice coordinates $z$ with actual argument
$w=2\pi i z$. This lets every distance test at an ordinary sample
point use rational arithmetic. Keep the differential operator
$\mathcal D=(2\pi i)^{-1}d/dz$ to preserve the original Laurent
normalization. The curve has coefficients $-E_4/48,E_6/864$ and
discriminant denominator $4A^3+27B^2=-\Delta/16$.

Reducing centers to the fundamental parallelogram alone does not
bound summands having a pole there. Each potential pole belongs
to the larger grid $\ell^{-1}L_\tau$. For a common bound $U$ on the
inverse lattice coordinate maps choose $\rho=1/(64U\ell)$. Near a
pole expand at the pole itself with radius $16\rho$, cancel the
principal part algebraically, and translate to the desired center.
The displacement plus the new radius is at most $9\rho$. Elsewhere
all summands are individually regular at radius $\rho$. Both
choices work simultaneously for every over-lattice in the product.

For the series tail the subtraction of $\omega^{-2}$ is indispensable
in degree zero. It gives a bound starting at
$8(R+1)|\omega|^{-3}$. Derivatives of positive order $k$ have direct
bound $2^{k+2}(k+1)!|\omega|^{-3}$ on the omitted terms. The
eight-times-index shell count then gives a tail proportional to
$1/M$. To check periodicity compare the two translated summation
squares. The unregularized summands need be bounded only on the
unmatched strip of size linear in $M$ for a fixed translation.

### 2. A discrete circle argument

To prove a bounded entire remainder constant by finite operations,
take $u_k=\zeta^k$, $\zeta=e^{2\pi i/N}$, $N=m^2$, and compare

$$
 M(r)=\frac1N\sum_{k<N}F(z+r u_k)\overline{u_k},\qquad
 A(r)=\frac1N\sum_{k<N}F'(z+r u_k).
$$

The weight $\overline{u_k}$ turns the cyclic difference into
$(\zeta-1)M(r)$. The first derivative term similarly averages to
$r(\zeta-1)A(r)$. Without the weight the cyclic difference has
average zero and gives no bound on the first coefficient.
With Taylor constant $C=2B/\rho^2$ the discrepancy of $M(r)$ from
$rA(r)$ is at most $Cr^2|\zeta-1|$. The divisor $\zeta-1$ has
modulus at least $2/N$.

For the radial step $h=R/N$, eliminate $A(r)$. The errors in the
normalized mean $M(r)/r$ cost at most
$Ch(|\zeta-1|+1/(j+1))$ for $r=jh$. The first radius estimates
$F'(z)$ directly. Using $|\zeta-1|\le4/m$ and
$\sum_{j=1}^{m^2}1/j\le2m$ gives $|F'(z)|\le B/R+7CR/m$.
For a positive tolerance $\epsilon$ first take $R>2B/\epsilon$,
then $m>\max(4,16R/\rho,14CR/\epsilon)$. A segment subdivision
gives constancy once the derivative vanishes. Only the polygon
vertices require values at nonrational arguments. Evaluate the
regular series on rational approximations, using the same local
Lipschitz bounds after pole cancellation.

### 3. Separation before division

At $z=-v$ the squared vanishing factor in the cleared chord formula
removes the double pole. Its regularized value equals the square
of the ordinate difference even if that ordinate vanishes. At zero
the other negative coefficients cancel by the differential equations.
The value at $-v$ determines the constant. Comparing the quadratic
coefficients at $v$ gives

$$4b^2(X(2v)+2u)=f'(u)^2,\qquad (u,b)=(X(v),\mathcal Y(v)).$$

There is no prior division by $b$. The inverse numerator for
multiplication by $3x^2+A$ modulo $f=x^3+Ax+B$ gives the identity

$$
 (6Au^2-9Bu+4A^2)f'(u)-(18Au-27B)f(u)=4A^3+27B^2.
$$

The tangent identity and a common modulus bound $H$ now imply
$|b|\ge d_L/(5H^2)$. For two distinct grid points unequal up to
sign, the two sign choices in the chord identity control both
ordinate combinations by $2H$ times the abscissa difference. Hence
$d_L/(10H^3)$ is a lower bound on that difference. Oddness of
$\ell$ enters at the tangent step, since $X(2v)$ would have a pole
if $2v=0$.

### 4. Matching the algebraic product

The quotient abscissa is a sum over translates by a line of the grid.
Subtract each nonidentity constant $X(v)$ so the regular difference
at zero vanishes. Exactly one summand has a pole at each point of
the over-lattice. The circle argument proves equality. For a pair of
opposite points the changes in the quadratic and quartic coefficients
are

$$
 \mathcal D^2X(v)=2f'(u),\qquad
 \mathcal D^4X(v)/12=4f(u)+2u f'(u).
$$

Multiplication by $-5$ and $-7$ gives the two changes in the normalized
quotient model. The horizontal over-lattice is $\ell^{-1}L_{\ell\tau}$.
The scale multiplies $A,B$ by $\ell^4,\ell^6$ and leaves the invariant
unchanged. The other over-lattices are $L_{(\tau+a)/\ell}$.

Applying a result on algebraic numbers directly to arbitrary complex
names leaves an input mismatch. The even and odd multiplication
recurrences only need the tangent formula and a sum of two opposite
chord formulas. This proves $F_n(X(v))=X(nv)G_n(X(v))$ with the
separation $|G_n(X(v))|\ge b_n$ up to $n=\ell-1$. At $n=\ell$
the two arguments in the odd denominator are negatives, so the
denominator vanishes. The polynomial identity $G_\ell=\ell^2g^2$
identifies all grid abscissas as roots of $g$.

There are $r=(\ell^2-1)/2$ such values up to sign. The determinant
of evaluation has modulus at least $\eta^{r(r-1)/2}$. Diagonalizing
the multiplication matrices now bounds all inverted determinants,
including the final discriminant denominator. Thus the polynomial
identity cleared over smooth rational fibres can be evaluated with
the analytic coefficients. Each line contributes $m=(\ell-1)/2$
opposite pairs. The determinant gives an $m$-th power and monicity
allows coefficientwise extraction by division by $m$. This treats
coincident quotient invariants and the exceptional invariants $0$
and $1728$ without a branch test on complex names.

## Protocol_A author checks

The ledger records checks on this local component. The article is an
informal proof. No independent review, machine verification or
separate release is asserted. The two input files were checked at
the lines and digests indicated below. They carry their own arguments
for the input identities. No additional external theorem on analytic
uniformization, modular polynomials or Liouville's theorem is used.

| ID | Lines of the lattice fragment | Inputs and application reviewed |
| --- | --- | --- |
| EL1 | 11–61 | Series lines 220–286, 288–294 and 364–407. Substitution of $w/c$ and the scalar $c^{-2}$ gives weights four and six. The discriminant denominator gains $c^{-12}$, and its lower bound includes division by 16. |
| EL2 | 62–142 | EL1 and elementary binomial expansions. Checked the convergent third-power tail, cancellation at a possible pole, the unmatched boundary count, both radii and the finite rational floor tests. |
| EL3 | 144–202 | EL2 and series lines 36–83 for the root of unity and separation. The input error controls are uniform at polygon vertices. The angular Taylor errors are divided by a separated quantity and the radial errors are summed over the finite radii. |
| EL4 | 204–275 | EL1–EL3. The Laurent cancellations use the signs of both cubic coefficients. The chord difference at $-v$ determines the constant. The tangent coefficient is taken before any division by the ordinate. Both choices of sign are used to separate the abscissas. |
| EL5 | 277–312 | EL1–EL4 and algebra lines 216–249. Checked the preimages of the horizontal and nonhorizontal grid lines, exactly one pole per translate, the zero constant term and both coefficient weights. |
| EL6 | 314–393 | EL1, EL4, EL5 and algebra lines 178–214, 311–396. The signs in the odd numerator and its final $-xG_n$ term follow from adding opposite chords. At the terminal index only the denominator is used. The Vandermonde bound, all inverted determinant bounds and the multiplicity $m$ are explicit. The diagonal endomorphism argument of the algebra file is outside this application. |
| EL7 | 395–440 | EL6 and series lines 409–469. The strip includes all transformed arguments. Coefficientwise bounds telescope the finite product, so rational approximation gives the named version. The finite calculation uses fixed primitive recursive schemes and induction on closed comparisons, with all grid sizes and precisions variable. |

All identified issues are resolved in these statements. The diagonal
polynomial's leading coefficient, integrality, its arithmetic reduction
and any prime-selection argument are separate steps.

### Reproduction

The calculation used `elkies-lattice-check.py`.
The recorded run used Python 3.14.7 and the standard library. For
343 integer triples the Laurent cancellations and polynomial Bezout
identity are exact rational checks. The numerical diagnostics use
90 decimal digits, 240 coefficients of each Eisenstein series,
36 pairs of translated Fourier rows, and relative error threshold
$10^{-32}$ with the denominator bounded below by one. They use
$\tau=i$ and $\tau=1/4+4i/5$ at primes $3,5,7$. The normalization
of the separate sample evaluator is

$$
 X(z)\simeq1/12+F(t)+\sum_{n=1}^{36}
  \big(F(q^nt)+F(q^n/t)-2F(q^n)\big),
 \qquad F(t)=t/(1-t)^2,\quad t=e^{2\pi i z}.
$$

The omitted tail is left out of the numerical checks. The
diagnostics checked 5,568 cleared chords, 160 tangent identities,
640 multiplication pairs, 160 terminal zeros, 80 model comparisons
and six products at $Y=19-3i$. A deliberately reversed sign for the
change of the horizontal quotient's $B$ coefficient fails in all
six cases. The script also checked 39 TeX references. These checks
are supplemental. They do not compute the entire symbolic polynomial,
and no numerical comparison enters the proof.

### SHA-256 at review

| File | SHA-256 |
| --- | --- |
| Lattice argument (`teams/02/elkies-lattice.tex`) | 061a35d3495da77c1e2cc69b5938eedf120e08747403b7ab8829f4a9461b20e8 |
| Diagnostics (`teams/02/elkies-lattice-check.py`) | 5a6cf3790d7ce050408fabe786e5f1567d00ac6323f97601911fe47e6eac5cd5 |
| Results (`teams/02/elkies-lattice-checks.txt`) | 90d6a12b9344f4ca45c47ab646a16144c877e19d5689494303363532c1a0b33a |
| Series input (`teams/03/elkies-series.tex`) | b6e4cc76d673b5add230b5030e4a049b2e404adbec708ea7e22803786249f076 |
| Algebra input (`teams/29/elkies-algebra.tex`) | aa33c6e534b787fe719709e62058383b8e1fc8189e09b98190bfabb1cdc4a7b2 |
