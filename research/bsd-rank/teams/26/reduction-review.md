# Independent check of the trace-zero specialization

20 December 2026. Reviewed `teams/13/extension.tex`
and its use of `teams/29/elkies-algebra.tex`.
This is an informal arithmetic review.

**Verdict.** The implication in **belkr:main** works for variable
\(p\ge5\), prime \(\ell\), and coded fields, curves and maps, including
\(p=\ell\). I found no need for algebraic closure, completion,
an extension theorem for smooth group schemes, or a surjectivity
claim on the rational points of the initial field. The one
potentially delicate specialization is a rational map with a base
point after coefficient reduction. The translation argument in
**belkr:lifts** resolves it before the endomorphism is used. In
the ramified case one must keep the argument modulo \(p^2\).

## Fields, primes and orders

In lines 38–87, iterating the gcd with the derivative until its
degree would become zero gives a squarefree **divisor** of the
starting polynomial. This suffices for one-root adjunction.
After a root is found, divide the original polynomial by its
linear factor. In the reduced algebra \(K[U]/g\), if the powers
of \(z\) first become dependent at index \(m\), their minimal
relation \(f\) is squarefree. A squarefree positive-degree divisor
\(u\) of \(\gcd(f,f')\) would imply \(u\mid f/u\), making
\((f/u)(z)\) a nonzero element of square zero. Thus \(f'(z)\) is a
unit in \(\mathbb Q[z]\). For \(b\) outside this subalgebra the
last column after replacement by \(f(z+tb)\) has constant term
zero and linear term \(bf'(z)\) outside it. A minor has nonzero
linear coefficient, so testing \(0,\ldots,m(m+1)/2\) increases
the generated dimension. Its final monic relation after scaling
has a least positive-degree monic factor by integer divisor
interpolation. This gives the desired field quotient by bounded
search. The old field embeds since the identity survives.

For the finite fields there is a simple way to avoid an implicit
choice of compatible copies in lines 43–48 and 496–570. Start from
the **current** residue field, first adjoining the scalings needed
for the isomorphism. Split \(X^{p^{p-1}}-X\) over that field. Its
distinct roots form the required subfield of order \(p^{p-1}\).
Construct the torsion point on the original curve over that subfield,
and transfer it to the good model in the common containing field.
The later auxiliary abscissas can be obtained by the same procedure
starting from the new current field. If a particular finite extension
is supplied by its multiplication table, use its finite list of
basis elements to form a tower of minimal polynomials. Embed it one
generator at a time by taking roots of the transported relations.
All embeddings are finite tables on bases.

I checked the valuation construction at lines 89–204, including
primes ramifying in the defining field.

1. The order \(A_0\) comes from scaling all basis elements other
   than \(1\) by a denominator of the multiplication constants.
   Integral elements have integral characteristic polynomial by
   the full lattice \(A_0[x]\), and the converse follows by the
   adjugate identity. Products and sums use \(A_0[x,y]\). The trace
   pairing is nonsingular since \(x\ne0\) pairs with \(1/x\) to the
   nonzero dimension. Its determinant bounds the denominators
   of the integral closure. This replaces an unrestricted search
   by finitely many cosets.
2. To extend a chosen prime, use the additive generators of the
   new ring of integers \(B\). If \(\mathfrak m B=B\), expressions
   of these generators in the product ideal give a matrix over
   \(\mathfrak m\). The determinant of identity minus that matrix
   kills \(1\) but equals one modulo \(\mathfrak m\). The needed
   expressions can be computed by integer column operations on
   products of additive generators. A maximal ideal in the finite
   quotient by \(pB\) containing the proper image exists by finite
   search. This proves the extension assertion also from
   \(\mathbb Z[\alpha]\) with \(\alpha\mapsto j(E)\).
3. In \(A=\mathcal O/p\mathcal O\), with \(J=\mathfrak p/p\mathcal O\),
   let \(q\) be the first positive index with \(J^q=JJ^q\).
   Then \(J^{q-1}\setminus J^q\ne\varnothing\), including \(q=1\)
   since \(J\) is proper. The determinant applied to \(J^q\)
   gives \(d\equiv1\bmod J\) killing \(J^q\).
   For \(y\) in that difference \(dy\ne0\) and \(Jdy=0\).
   Thus its lift divided by \(p\) gives \(b\notin\mathcal O\)
   with \(b\mathfrak p\subseteq\mathcal O\). If all products
   lay in \(\mathfrak p\), the integral multiplication matrix on
   this full lattice would force \(b\) integral. Therefore there
   is \(\varpi\in\mathfrak p\) with \(u=b\varpi\) a local unit.
4. For nonzero integral \(x\), put \(M=|N(x)|^{[K:\mathbb Q]}\).
   The adjugate gives \(|N(x)|\mathcal O\subseteq x\mathcal O\).
   If \(x_M=b^M x\) were integral, two of
   \(1,\varpi,\ldots,\varpi^M\) would coincide modulo \(x\mathcal O\).
   Say \(\varpi^i-\varpi^j=xw\), \(i<j\). Then
   \(u^M(1-\varpi^{j-i})=\varpi^{M-i}x_Mw\), impossible modulo
   \(\mathfrak p\). This gives a bound on the first exit from
   \(\mathfrak p\), and each step up to that exit is integral.
   Passing to fractions gives the valuation and reduction.
   In a larger field each old unit stays a unit and the old
   \(\varpi\) acquires some positive order. No assertion that
   \(p\) itself has order one is used.
5. A monic lift of an irreducible residue polynomial, a number
   field root and an extension of the prime realize the specified
   finite residue extension inside the new residue field. The
   latter can be larger. Reduction of the root gives the required
   embedding because the original polynomial is irreducible.

## Specializing maps without a completion

Lines 206–347 use only local identities. At a finite point on a
short cubic use \(t=x-u\) for \(v\ne0\) and \(t=y\) at a branch
point. In the former chart \(y-v\) is \(t\) times a fraction with
unit denominator \(y+v\). In the latter
\(x-u=t^2/(x^2+xu+u^2+A)\). At infinity \(t=-x/y\), \(w=-1/y\)
satisfy \(w=t^3/(1-Atw-Bw^2)\). Thus a regular numerator vanishing
at the center can be divided by the parameter using fractions
with unit denominator in all three charts. At a finite point
the order of \(a+yb\ne0\) is at most twice the degree of
\(a^2-fb^2\). At infinity its pole order equals that degree.
For a rational projective triple clear common denominators
and, at infinity, multiply all entries by the same \(w^N\) to
clear powers of \(w\). This adds \(3N\) to the orders just
computed. Divide by the parameter to the minimum of those orders. The
resulting triple has a unit entry and can be substituted in
any following regular chart.

For the homomorphism identity, specialize the first generic point
over the field of the second, then specialize the second. Translation
by the fixed first point is nonconstant, with translation by its
negative as inverse. The group law respects these specializations
by the slope computation in **belkr:reduce**. In particular two
points reducing to infinity can be translated by opposite points
with abscissa zero, after adjoining a square root of the constant
coefficient. This uses an extension only of the constant field in
a function-field calculation. The same slope computation applies
at a number field prime of good reduction. The conclusion about
an arbitrary endomorphism at that prime needs the separate
argument below.

For **belkr:lifts**, lines 577–622, write the projective triple of
\(\phi\) in \(K[x]+yK[x]\) and divide by the power of \(\varpi\)
given by the minimum order among nonzero coefficients. At least one reduced
entry \(h=a+yb\) is nonzero. Its norm \(a^2-\bar f b^2\) is
nonzero by parity. If its degree is \(d\), at most \(1+2d\)
residue points are excluded including infinity. For a fixed
residue \(P_0\) avoid these points and their translates under
\(U_0\mapsto P_0-U_0\). There are at most \(2+4d\) exclusions.
Choose \(3+4d\) distinct abscissas in a finite residue extension
and adjoin ordinates. The lifting in step 5 above, followed by a
lift of the abscissa and a square root of the cubic, supplies \(U\).
The ordinate is locally integral by the equation. One of its two
signs has the required residue, also when that residue is zero.

For \(P,P'\) reducing to \(P_0\), the points \(P-U,P'-U\)
now have the same nonexcluded residue. Evaluating the normalized
triple there has a unit entry at each lift and equal reductions.
Adding \(\phi(U)\) and reducing proves
\(\operatorname{red}\phi(P)=\operatorname{red}\phi(P')\).
This equality descends by injectivity of the residue embeddings.
The argument allows coefficients of the original map to acquire
poles and any common factors of its reduced entries. It requires
no degree computation for a map on the special fibre.

## Degree, point count and cyclicity

I checked the all-prime version of **belkr:hasse** at lines
348–462. An invariant rational function on the general
Weierstrass curve lies in the abscissa field. In characteristic
two the alternative \(H=0\) would give a singularity after adjoining
a root of \(F'\) and an ordinate. The three displayed biquadratics
are free of common zeros. At equal abscissas their last two
values are \(-k^2\) and
\(l^2+a_1lk-(a_2+2r)k^2\), where \(k=2u+H(r)\),
\(l=F'(r)-a_1u\). Simultaneous vanishing contradicts smoothness.
A common homogeneous factor after substitution could be detected
by one finite root extension in an affine chart, with infinity
tested separately. The output linear forms give the same projective
triple generically and have coprime product coefficients.
This proves the degree identity even for inseparable maps.

For Frobenius minus identity let \(D=x^p-x\),
\(L=y^p+y+H(x)\), \(S=L(L+a_1D)\).
The expansion in lines 425–435 gives
\(S=x^{3p}+O(x^{2p})\) by weights 2 and 3, including \(p=2\)
where \(2y^{p+1}=0\). Polynomial division therefore gives
\(S/D^2=x^p+2x+O(1)\) and a simple pole at infinity after
subtracting \(a_2+x^p+x\). At \(u\in\mathbb F_p\), the pole
order equals the number of rational ordinates. With two distinct
rational ordinates the two factors of \(S\) specialize to the same
nonzero value. With two conjugate nonrational ordinates the two
coefficients of \(L\) in \(1,y\) vanish at \(x=u\).
At a double ordinate \(v\), put \(w=y-v\). Both factors equal
\(w\bmod(x-u)\) because \(w^p\) is a multiple of \(x-u\).
The displayed identity for \(w^2\) shows that \(S/(x-u)\)
specializes to \(F'(u)-a_1v\ne0\). Thus
\(d(\pi-[1])=\#E(\mathbb F_p)\). Second differences on the two
integer axes and the value at \((1,1)\) give
\(d([m]-[n]\pi)=m^2-a_pmn+pn^2\), hence \(a_p^2\le4p\).

The extension recurrence in **belkr:traces**, lines 463–489,
holds in every characteristic. Write
\(\beta(U,V)=d(U+V)-d(U)-d(V)\). It is odd, and interchanging
\(U,W\) in the two-term second difference gives additivity after
cancelling the integer factor two. Composition multiplies degrees
by homogeneous substitution, including when one map is constant.
Expand
\(\beta((\pi-1)U,(\pi-1)V)=(p+1-a_p)\beta(U,V)\).
This gives
\(\beta(\pi U,V)+\beta(U,\pi V)=a_p\beta(U,V)\).
For \(m\ge1\), setting \(U=\pi^m,V=1\) yields
\(t_{m+1}+p\,t_{m-1}=a_p t_m\) since
\(\beta(\pi^m,\pi)=p\beta(\pi^{m-1},1)\).
Here \(t_m=\beta(\pi^m,1)\) by the same pole count with
\(p^m\) in place of \(p\), and \(t_0=2\) by doubling.
This proof also works at \(p=2\), as the cancellation occurs
in integer degrees.

There is also a short independent way to obtain the only part
of this estimate needed for \(p\ge5\). The count of ordinates
gives \(|a_p|\le p\). Equality forces all the values of
\(f^{(p-1)/2}\) to be one sign \(\epsilon=\pm1\). Write
\[
       f^{(p-1)/2}-\epsilon=(X^p-X)g .
\]
Differentiate and multiply by \(2f\) modulo \(X^p-X\). This
gives \(2fg\equiv\epsilon f'\). Both sides have degree below
\(p\), since \(3+\deg g=(p+3)/2<p\). The identity is impossible
as \(f'\ne0\) has degree two. Thus \(a_p\ne0\) implies
\(p\nmid a_p\) independently of the full Hasse bound.

For **belkr:cyclic**, lines 490–570, the power sum over
\(\mathbb F_{p^m}\) selects precisely degree \(p^m-1\) in
\(f^{(p^m-1)/2}\). The constant term contributes zero in the
field. In the product of the \(m\) dilates of
\(f^{(p-1)/2}\) the only possible lowest digit in
\([0,3(p-1)/2]\) is \(p-1\). Subtract it and divide by \(p\)
at each step. Thus \(a_{p^m}\equiv a_p^m\bmod p\), and \(m=p-1\)
gives group order divisible by \(p\). Rotation of the zero-sum
\(p\)-tuples supplies a nonidentity point \(T\) of order \(p\).

The invariant derivative on the short curve gives speed \(n\)
for \([n]\) at the generic point. The doubling step is separate.
At every subsequent addition the input abscissas differ as
rational functions by their unequal integer degrees. Thus the
speed of \([p]\) vanishes. For \(R_{[p]}=a/b\) in lowest terms,
\(a'b=ab'\) and coprimality force both derivatives to vanish.
So \(b=b_0(x^p)\), and \(\deg b<p^2\) since the map has degree
\(p^2\) and takes infinity to infinity. In any finite extension
\(b\) has at most \(p-1\) distinct roots by injectivity of
Frobenius. Hence fewer than \(2p\) points are killed by \(p\).
In any extension containing \(T\) an additional coset would
already give \(2p\), so the multiples of \(T\) exhaust them.

The polynomial \(a-x(T)b\) has degree \(p^2\), with no root of
\(b\) among its zeros. Adjoin one root and an ordinate, then
choose the sign to get \([p]Q=T\). This is the only surjectivity
step needed. If \([p^2]Z=O\) in any further finite extension,
write \([p]Z=[j]T\), and \(Z-[j]Q\) is a multiple of \(T\).
This proves cyclicity of the whole group of points killed by
\(p^2\) in every such extension.

## The ramified prime and the diagonal factor

The model from lines 624–663 has
\(4A^3=\alpha/1728\), \(27B^2=1-\alpha/1728\).
All denominators here are prime to \(p\). The coefficients are
locally integral and the discriminant factor is exactly one.
Conjugate the endomorphism in characteristic zero, then transfer
the finite-field point from \(E\) to the reduction by a separate
isomorphism over a finite residue extension. The conjugating
scaling in characteristic zero need not be a unit. Exceptional
residue invariants use a fourth or sixth root as appropriate.

Suppose \(a_p\ne0\). Lift the point \(Q\) above to \(L\). Since
\([p^2]L\) and \(O\) are congruent, the congruence result gives
\([p^2]\operatorname{red}\phi(L)=O\). Thus
\(\operatorname{red}\phi(L)=[n]Q\) for an integer \(0\le n<p^2\).
Apply the result to \(\phi(L)\) and \([n]L\). This yields
\[
 [-\ell]Q=\operatorname{red}\phi^2(L)
          =[n]\operatorname{red}\phi(L)=[n^2]Q .
\]
The exact order forces \(p^2\mid n^2+\ell\). When \(p=\ell\)
reduction modulo \(p\) gives \(p\mid n\), whence
\(n^2+p\equiv p\bmod p^2\). In the other case \(-\ell\) is
already a nonsquare modulo \(p\). Both give contradictions.
A proof using only a point of order \(p\) would leave the first
case unresolved.

For clarity the following is the precise arithmetic link from
a signed diagonal value to **belkr:factor** (lines 664–711).
Assume the following hypotheses from the other parts of the
argument.

* \(j=b/d\), \(d>0\), \((b,d)=1\), \(b(b-1728d)\ne0\). Take
  \(B\ge5\) covering the bad primes and all prime divisors of
  \(d b(b-1728d)\).
* \(\ell>B\), \(\ell\equiv3\bmod4\), and \((q/\ell)=1\) for
  every prime \(q\le B\).
* The monic integral diagonal \(D=-Q(X,X)=FG^2\) is decomposed
  with \(F\) the product of the distinct monic irreducible
  factors of odd multiplicity. Assume
  \(D\equiv(X^\ell-X)^2\bmod\ell\) and \(F(j)<0\).

Every factor of the reduced \(F\) is linear and its multiplicity
is zero or two by the displayed congruence. Thus \(F\bmod\ell\)
is a monic square and its degree \(m\) is even. The integer
\(N=d^m F(b/d)\) is negative. If \(\ell\mid N\), take \(p=\ell\).
Otherwise \(N\) is a nonzero square modulo \(\ell\), so
\((-N/\ell)=-1\). Some prime divisor \(p\) of \(-N\) has
\((p/\ell)=-1\), hence \(p>B\). The finite reciprocity calculation
in 13 gives \((-\ell/p)=-1\). In both cases the reduction of
\(j\) is defined and nonexceptional, and \(F(j)=0\bmod p\).
Only one monic irreducible factor of \(F\) vanishing there needs
to be selected. Adjoin a root \(\alpha\) of that factor. Its
multiplicity in \(D\) is finite and odd, since the factor is
separable and coprime to the other factors over \(\mathbb Q\).
It cannot be \(0\) or \(1728\). Apply **belka:main** at that
coded root and extend the chosen prime using step 2 above.
The trace-zero specialization follows. This link uses the
stated sign, integrality, diagonal congruence and auxiliary-prime
hypotheses. It does not establish those hypotheses.

## Arithmetic scope and diagnostics

Each successive field is checked by a finite table or a power
basis with the bounded irreducibility test. Splitting a degree
\(d\) polynomial takes at most \(d\) one-root steps. The dimension
of the next algebra at each step is bounded by the current
dimension times the remaining degree. All loops are primitive
recursions on the indicated list lengths, including when \(p\),
\(d\), extension degrees, dimensions and coefficient sizes are
nonstandard. For the generic group law use two quadratic function
fields successively. For the local identities first fix the point,
field, and map. Iterate addition or composition with the identity
and nonzero-denominator checks stored for each prefix. The
extension and valuation constructions keep their embedding and
residue certificates. These are bounded tests in fixed primitive
recursive functions. Existence of the calculation lists uses
\(\Sigma_1\) induction. There is no induction on an assertion
that all curves or fields have compatible infinite towers. The
root implication from **belka:main** is used once on the selected
irreducible factor, so it needs no uniform collection of witnesses
to generally quantified statements.

As a diagnostic I enumerated general Weierstrass equations over
the four indicated fields, rejecting zero discriminant. For
each remaining equation I compared the biquadratic sum and
product with the two chord values at distinct abscissas and the
diagonal with \(k,l\) above. I formed \(S\) by multiplication
in the basis \(1,y\) and checked that its ordinate coefficient
vanishes, that the unreduced numerator after subtraction has
degree \(2p+1\), and that the pole contribution at each finite
abscissa agrees with its number of ordinates. The denominator
has double zeros, so testing the value and first derivative of
\(S\) at each such point suffices. I also checked the Hasse
inequality and the failure of \(n^2+p=0\bmod p^2\) by finite
enumeration.

| \(p\) | Nonsingular equations | Ordered affine pairs with distinct abscissas | Double ordinates |
| --- | ---: | ---: | ---: |
| 2 | 16 | 32 | 8 |
| 3 | 162 | 1,026 | 108 |
| 5 | 2,500 | 51,500 | 2,000 |
| 7 | 14,406 | 615,342 | 12,348 |

All these checks passed. No external verifier or theorem prover
was run. The mathematical conclusions rely on the preceding
identities for arbitrary inputs.

Reviewed SHA-256 values follow.

| Source | SHA-256 |
| --- | --- |
| `teams/13/extension.tex` | 86ddd6e659646e9f5edf7865c837f60e2d0cdbef4b7b5e02f2f5c9ca7b6f2295 |
| `teams/29/elkies-algebra.tex` | d02982fed81d41b92500171983af171f4e2e2355f3f9bd175cf7770c3a1cb2a8 |
