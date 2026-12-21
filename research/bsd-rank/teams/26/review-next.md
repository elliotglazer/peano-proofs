# Independent check of the rational point and quotient arguments

20 December 2026. I checked the rational point argument (`teams/02/proof.tex`),
the common-width argument (`teams/29/proof.tex`) and
the cyclic quotient argument (`teams/29/elkies-algebra.tex`). The review is an
informal arithmetic proof check. All references below use the files at
the end of this note.

## Conclusions

* The short relation theorem **b02:short** and finite generation theorem
  **b02:mw** work uniformly in the equation and tuple length in
  \(I\Sigma_1\). The number of candidate vectors in the relation box
  is polynomial in the bit lengths of the abscissas when both the
  equation and tuple length are fixed. The
  descent gives existence of a basis. Computing it from this argument
  requires a tuple already known to attain the rank.
* The same descent admits the sharper uniform bound
  \(2^r\le 1+32(2+|A|+|B|)^{16}\) for every independent tuple. A proof
  is given below. The larger bound in the article is valid as printed.
* **belka:main** works for variable odd prime, coded number field, and
  finite positive odd multiplicity outside \(0,1728\). I recommend making
  geometric surjectivity explicit, identifying the invariant subfield,
  and specifying the finite induction and field construction below.
  The implication alone gives no prime selection, integrality or degree
  in the first modular variable, diagonal leading term, or reduction
  at a finite place.
* **b29:final** is conditional on its single simultaneous diagram.
  Its finite choices are uniform when width functions and relation
  bounds are fixed primitive recursive formulas with variable data,
  or are supplied by suitable finite tables. Arbitrary codes for
  primitive recursive programs cannot stand in for that convention.

## What the inductions quantify over

Use the trace convention of 02 lines 23–71. A fixed finite collection
of primitive recursions can be named in a conservative extension.
A test with quantifiers bounded by values of these recursions is
decidable by another such recursion. Existence of a trace, and of
a list of witnesses to a given existential test along a supplied
prefix, are \(\Sigma_1\). If a universal induction is convenient,
a failed conclusion at \(N\) lets one induct on the existential
counterexample at \(N-i\) through \(i\le N\). This applies to
\(\Pi_1\) properties. It does not authorize induction on a general
assertion that every input admits an output satisfying an unbounded
universal condition.

The following concrete replacements avoid this latter hazard.

1. Given a list and a target length, induct on the verified prefix of
   the list of partial sums, powers, products, or matrix identities.
   For a recurrence using indices \(m,m+1\) to form index \(2m+1\),
   store a table up to the supplied final index. The entries use
   ordinary earlier rows. For pointwise identities fix the field and
   points before that induction. For rational maps use the identities
   after clearing denominators in a fixed number of generic variables.
   This also covers induction on degrees proportional to \(n^2\),
   arguments involving \(4^n\), and loops whose current coefficients
   enter the bound for the next inner loop.
2. A point-code calculation may have repeated or infinite points.
   The vertical and identity branches must be retained in the trace.
   The group proofs (02 lines 96–161, 29 algebra lines 48–73) use
   finite generator certificates. In particular \(J\bar J=(h\bar h)\)
   and \(\bar J\subseteq(\bar h)\) give the missing inclusion by
   cancellation of the scalar \(\bar h\). No induction on an ideal
   class group or over all fields is used.
3. When a computation is stated for independent inputs, independence
   is a bounded test by the argument below. In the proof establishing
   that test, take one witness relation as a parameter and work inside
   its signed coordinate box. Hence the proof is independent of any
   preceding effective rank computation.
4. In 02 lines 965–1099 the determinant arguments use permutation
   expansions of supplied matrices. During reduction store the
   unimodular matrix and its inverse. Rounding preserves the prefix
   Gram determinants. Each swap multiplies their positive integral
   product for the denominator-cleared form by less than \(3/4\).
   Its initial value bounds the number of swaps. Apply the hypothesis
   on integral vectors at the actual nonzero first column. Positivity
   on rational vectors is used at the actual projections. There is
   no induction on a uniform assertion about every matrix of a given
   dimension. The lower bound for the determinant is for the
   corrected matrix \(G_n+\epsilon I\) at a specified precision.
   The uncorrected initial approximation need not be positive.
   The limiting height here uses the full logarithmic abscissa
   height. A convention using half that height changes the determinant
   of size \(r\) by \(2^{-r}\).

## Exact relation proof and its use before the final cuts

The following checks concern 02 lines 163–417. Write
\(H(O)=1\), \(H(P)=\max(|X|,Z)\) with \(x(P)=X/Z\) reduced.
Set \(L=8(1+|A|+|B|)^2\), \(K=2L\), \(C=8!L^7\),
\(U=\lceil C^{1/3}\rceil\) and
\(\nu(D)=1+2(2D+1)\lfloor\sqrt D\rfloor\).
The denominator of \(f(X/Z)\) is \(Z^3\), hence \(Z\) is a square.
This proves the count \(\nu(D)\).

The determinant of the two-cubic to septic map in 02 lines 199–217
has absolute value \(4^4(4A^3+27B^2)^2\). After removing the top
column, use division by the monic cubic. The remainder action is
the square of multiplication by \(f'\), whose matrix has determinant
\(4A^3+27B^2\). The two cofactor identities at \(X^7,Z^7\) imply
that the common divisor of the duplication outputs divides that
determinant of the septic map. The reduced product triple of the
sum and difference is primitive by reduction modulo any prime.
If its maximum entry in absolute value is \(M\), both cross products
satisfy a monic quadratic with coefficients bounded by \(M,M^2\),
so their absolute values are at most \(2M\). Thus the required
inequalities hold with the constants above,
\[
 H(P)^4\le C H(2P),\qquad
 H(P+Q)H(P-Q)\le K H(P)^2H(Q)^2 .
\]
The second estimate on \(iP,P\), divided by two neighboring heights
and multiplied over the indices, gives
\(H(dP)\le K^{s(s-1)/2}H(P)^{s^2}\), \(s=|d|\). Combining the terms
of a list of power-of-two length \(N\) in pairs changes the exponent
of \(K\) from \(a\) to \(1+4a\), starting at zero. The resulting bound
is \(K^{(N^2-1)/3}\prod_i H(S_i)^N\).

For the tuple of length \(r\) with one coordinate omitted put
\[
 D=C\max_{e_i=0,\pm1}H(\textstyle\sum e_iP_i),\quad
 N=\min\{2^l:2^l\ge r+2\},\quad
 q_i=\left\lceil\sqrt{(r+1)N\ell(KH(P_i))}\right\rceil ,
\]
where \(\ell\) is bit length. A step \(Q'=2Q+R\) by a signed
digit sum satisfies \(H(Q)^4\le D^2 H(Q')^2\), since \(K\le C\).
For \(mQ=\sum n_i P_i\), \(m>0\), set
\[
 Y_t=tQ-\sum_i\lfloor tn_i/m\rfloor P_i.
\]
It has period \(m\). The difference \(Y_{2t}-2Y_t\) is a signed
digit sum even for negative \(n_i\), by Euclidean division. Taking a
maximum over one period bounds every height by \(D\). Each \(Y_t\)
has a presentation with fractions \(\alpha_i\in[0,1)\) obtained
by taking remainders. The same bound holds for every point with
such a presentation by using \(t=1\). Existence of a finite list
of presentations uses only the existential prefix argument above.

Partition coordinate \(i\) into \(q_i\) equal half-open intervals.
Take \(h\) a power of two at least four times the largest of \(1\),
the \(q_i\) and \(\ell(K^{(N^2-1)/3}D^{2N})\). For two entries \(Y,Z\)
in a common box, subtract their two period remainders at \(h\).
The other terms of \(h(Y-Z)\) are \(d_iP_i\) with
\[
 |d_i|\le h/q_i+1\le 5h/(4q_i),\qquad
 N\sum_i d_i^2\ell(KH(P_i))\le
             \frac{25r}{16(r+1)}h^2 .
\]
The list bound, with identity padding, gives \(H(h(Y-Z))\le2^{2h^2}\).
Indeed \(1/4+25/16<2\). This uses integer exponents throughout by
comparing four times the bit length of the prefactor with \(h^2\)
and clearing \(16(r+1)\) in the second inequality. Iterating the
lower duplication estimate gives
\[
 H(Y-Z)^{h^2}\le C^{(h^2-1)/3}4^{h^2}\le (4U)^{h^2}.
\]
Translation by a single entry of the box therefore bounds its
number of **distinct** entries by \(T=\nu(4U)\).

Take a nonzero relation minimal in the product of signed intervals
from 0 to its coordinates. For \(v_k\ne0\) orient the whole relation
so \(m=v_k>0\), set \(Q=P_k,\ n_i=-v_i\) for \(i\ne k\), and use
the preceding construction. An equality \(Y_s=Y_t\), \(0\le s<t<m\),
gives a subrelation
\[
 w_k=t-s,\qquad
 w_i=\lfloor sn_i/m\rfloor-\lfloor tn_i/m\rfloor .
\]
Both floors lie on a monotone path from \(0\) to \(n_i\), so \(w_i\)
is between \(0\) and \(v_i\). Since \(0<w_k<v_k\), minimality
excludes the equality. Thus all \(m\) points are distinct and
\[
 |v_k|\le T\prod_{i\ne k}q_{j-1}(P_i),\qquad j=r+1 .
\]
The empty product for \(j=1\) and period \(m=1\) cause no exception.
No distinctness claim holds for an arbitrary nonminimal relation.
The factorization into minimal relations follows by repeatedly
removing a subrelation of least positive absolute coordinate sum.
At most the initial sum many passes are needed. A torsion combination
becomes an ordinary relation after multiplication by its positive
annihilator.

For 29 lines 685–735 one may consequently use
\(H_{\rm rel}=\max_k T\prod_{i\ne k}q_{j-1}(P_i)\) for \(j>0\),
with default 1. This omits the height of the coordinate being
bounded. Each ceiling is at most twice the corresponding square
root. The number of factors varies with \(j\), and \(T\) depends on
the coefficient magnitudes. The unrestricted uniform conclusion is
primitive recursiveness. The alternate base-four proof also works,
since two lower duplications cost \(C_E^5\) before the exponent-six
translation bound is applied.

## Saturation, units, and the rank deduction

In 02 lines 439–541 the bounded test on \((\mathbf P,Q)\) supplies
coordinates \(\lambda_i(Q)\) whenever \(Q\) lies in the saturation
of an independent tuple. Each nonzero relation on the augmented list
then has nonzero last coefficient. Subtract the integer parts of
these coordinates **from the point**, keeping its torsion translate.
Two resulting points in the same coset have equal coordinates,
and \(\lambda\) is injective on the original integral span. Thus
the enumeration up to height \(D\) is a complete transversal.
After clearing denominators the matrix of generators contains
\(bI\) among its columns. The Bézout column steps displayed in
the article have determinant one, and each successive pivot exists
by this containment. Storing the inverse operations on the given
columns suffices to prove generation. Torsion is the coordinate
kernel. Its elements have height at most \(U\) by the periodic
maximum argument with lower duplication alone.

The potentially unbounded algebra in 02 lines 543–784 reduces to
finite lists as follows.

* For an ordered factor the one sequence of bisections depends only
  on the polynomial. A Bézout equation \(ab+cg=1\) gives the
  sign threshold \(2(D_cD_g+D_aD_b)w<1\) for nonzero reduced \(a\).
  A shorter common interval handles any given product or sum.
  This proves consistency of the comparisons without choosing a
  real embedding for a variable family of fields.
* For the cubic, the coefficient norm of \(W\) is at most
  \((48M^4+576M^7)H^2\) by the multiplication bound, hence at most
  \(10^3 M^7 H^2\). For this and the three smaller forms the reciprocal
  bound is at most \(6\cdot10^6 M^{20}H^4\) when nonzero. This
  validates the stated dyadic ranges. With the increments \(x,y\)
  in one record, the identity at 02 lines 665–668 gives
  \[
    |W_{v-u}|/|W_u|
      \le ((1/2)(1/4)+2/16)/(3/2)=1/6 .
  \]
  The split norm then has absolute value below one, including
  the quadratic case where \(\rho=1\). The imaginary quadratic
  case uses the separate integer count.
* Five positive units yield the claimed collision since
  \(n=J^4+1\) implies \((Jn)^4<n^5\). Divide the signed exponent
  relation by its common power of two using positivity and the
  ordered-field identity \((z^2=1,\ z>0)\Rightarrow z=1\).
  For each original unit keep the identity
  \[
       u_j^{\rm orig}=\epsilon_j w_j^2
                  \prod_{i\in I}u_i^{b_{ji}},\qquad b_{ji}\in\{0,1\},
  \]
  with \(\epsilon_j\) its original sign. Express one unit with odd
  exponent in terms of the others times a square, substitute and
  reduce signed exponents by Euclidean division by two. Each update
  shortens \(I\). All witnesses are computed in the given order
  using norm-\(\pm1\) inverses. The terminal four parity bits and
  sign give 32 records on the given list. No collection of all
  classes of units is required.
* For \(n_g=N(X-Z\theta_g)\) the squarefree part of \(|n_g|\)
  divides \(R\) by parity and coprimality with \(Z\).
  In the small-element step, evaluation at \(Zz=X\bmod m\) is
  applied to the coefficient polynomials of degree less than \(d\).
  The difference vanishes at \(z\) modulo \(m\), so it belongs to
  \((m,\theta-z)\subseteq(m,\alpha)\). This does not require
  assuming that an arbitrary such evaluation is an order map.
  Integrality of \(b=e\beta^2/\alpha\) follows from
  \(em^2/\alpha=\pm\alpha^\#\). Congruence modulo
  \(l=|N(b)|\) with the first entry gives an integral ratio of norm
  \(\pm1\). The preceding list argument now applies.

The determinant halving identity at 02 lines 787–812 follows by
multiplying the characteristic polynomials evaluated at opposite
arguments and substituting \(u=-t^2\). The determinant sign
\(c=-y\) gives third intersection \(-P\), including the triple-root
case \(b=0\). An ordinate zero at the repeated root would give a
multiple root of the original cubic. In the line argument with
\(P,-Q\) all factors are invertible on the remaining branch after
excluding \(P-Q=O\) or \(2(P-Q)=O\). The exceptional label for
\(O\) and ordinate zero is sufficient.

For the proof at 02 lines 836–868 use the basis of the saturation
of the **given** independent tuple, of the same length \(r\).
If two distinct binary sums on this basis differ by \(2H+T'\),
then \(2H\) is in the saturation, so \(H\) is too by doubling a
witnessing multiplier. The coordinates of the difference would
all be even, impossible. The labelling argument on this one list
therefore bounds \(2^r\) by \(S\). The article's bounds
\(L_g\le2^{36}M_0^{30}\), \(\prod_g(32R)\le2^{24}M_0^9\) and
\(\sum_g(d_g+1)\le6\) give \(S\le2^{241}M_0^{189}\).
If every independent tuple had an extension, induction on
\(\exists t\,(\mathrm{length}(t)=i\ \land\ \mathrm{accepted}(t))\)
would give a tuple of forbidden length \(\ell(S)\). This is a
\(\Sigma_1\) induction even for nonstandard \(\ell(S)\). A tuple
with no extension consequently exists, and its saturation is the
whole group. No bound on the search for that tuple follows here.

## A smaller uniform bound for the same descent

Put \(M_0=2+|A|+|B|\ge3\). Keep the unit argument unchanged.
At the small-element step replace \(6M_g^6\) by any \(C_g\) for
which \(|N(z)|\le C_g\|z\|^{d_g}\). Then
\(|N(b)|\le C_g^2 R^{d_g-1}\), since \(\|\beta\|^{d_g}\le m\).

For an irreducible cubic, expansion in \(1,\theta,\theta^2\) gives
\[
\begin{split}
 N(a+b\theta+c\theta^2)
  ={}&a^3+Aab^2-2Aa^2c+A^2ac^2\\
     &+3Babc+B^2c^3-Bb^3-ABbc^2 .
\end{split}
\]
The absolute coefficient sum is bounded by \(M_0^2\). Thus
\(R=1\), \(|N(b)|\le M_0^4\) for the small-element output and
at most \(32 M_0^{16}\) labels are needed on the nonexceptional
list.

For \(f=(X-e)g\) with \(g=X^2+eX+A+e^2\) irreducible, it suffices
to label the quadratic factor. Indeed a square ratio of its
\(\alpha_g\)'s has square rational norm, and the full product of
norms at each point is a nonzero square. This forces the linear
ratio to be a square. Here
\[
  R=|3e^2+A|\le4M_0,\qquad
  C_g=1+|e|+|A+e^2|\le M_0 .
\]
For \(e=0\) both estimates are immediate. Otherwise
\(e^2=-A-B/e\), and \(A+e^2\ne0\) by irreducibility. Thus
\(|e|+|A+e^2|\le1+|e|\,|A+e^2|=1+|B|\).
The norm bound follows from \(N(a+b\theta)=a^2-eab+(A+e^2)b^2\).
Consequently \(|N(b)|\le4M_0^3\), and the number of labels is
at most
\[
  32(4M_0)(4M_0^3)^3=2^{13}M_0^{10}\le32 M_0^{16}.
\]

For three linear factors record the sign and squarefree part of
each of the first two norms. Their ratios are squares for equal
records, hence so is the third ratio by the full product identity.
This uses at most \((2R)^2\le2^8 M_0^6\le32M_0^{16}\) labels.
Adding the exceptional label in each case proves
\[
       2^r\le 1+32M_0^{16},\qquad r<5+16\ell(M_0).
\]
For the strict inequality use \(M_0\le2^{\ell(M_0)}-1\).
This improvement uses only the same finite-list descent. As a
diagnostic I checked the cubic expansion against its multiplication
matrix and the bound on the box \(|A|,|B|\le7\),
\(|a|,|b|,|c|\le3\), all 77,175 cases. The determinant expansion
above gives the proof for arbitrary inputs.

## Variable-field details for the cyclic quotient argument

The following additions would make the arithmetic reading of 29
`teams/29/elkies-algebra.tex` explicit.

**Field construction, lines 523–568.** Use a monic irreducible
power basis over \(\mathbb Q\). For a nonconstant input over the
current field take its monic squarefree part \(p\), and put
\(R=k[T]/p\) of rational dimension \(D_0\). The matrix with columns
\(1,\xi,\ldots,\xi^{D_0-1}\), \(\xi=\theta+cT\), has determinant
of degree at most \(\binom{D_0}{2}\) in \(c\). To prove that it
is nonzero, use successive **monic free** adjunctions and linear
divisions in a splitting ring. A derivative Bézout identity makes
the products of the differences from any one root units, so their
individual factors are units as well. Evaluation on all the split
coordinates is a change of basis with unit determinant by successive
Vandermonde calculations. The Vandermonde product for \(\xi\)
has lowest coefficient a unit, because differences over the same
conjugate of \(\theta\) have a unit coefficient of \(c\) and no
constant term. All other differences have unit constant terms.
The rational determinant is therefore nonzero, and testing
\(0,\ldots,\binom{D_0}{2}\) suffices.

After integral scaling of \(\xi\), the characteristic polynomial
annihilates its matrix by coefficient comparison in
\((ZI-M)\operatorname{adj}(ZI-M)=\det(ZI-M)I\).
For example multiply each coefficient identity of degree \(i\)
on the left by \(M^i\) and sum, so the adjugate terms telescope.
The power basis excludes a polynomial of smaller degree killing
\(\xi\). This proves the presentation by that monic integral
characteristic polynomial. A monic factor of least positive degree
can be found by the divisor and interpolation test in lines 544–550.
It is irreducible and gives a field quotient retaining the preceding
field, since images of nonzero elements retain their inverses and
\(1\) survives. This proves a fixed primitive recursive one-root
operation. Splitting a polynomial of supplied degree \(d\) iterates
this operation at most \(d\) times, updating the remaining polynomial
and embeddings. The splitting ring in the determinant test uses
only free monic adjunctions, so this construction has no recursive
call to field factorization of unbounded depth. Store the successive
irreducibility test results, structure constants and surviving
equalities as finite data.

**Specialization and nonlinear induction, lines 75–214.** For a
nonzero function \((a+yb)/c\) the order of the numerator at a
nonbranch finite point is bounded by the order in \(x\) of its
norm. At a branch point conjugation fixes the point and preserves
order, so the order of the numerator is exactly the order in \(x\)
of the norm. The factor of two from \(x-u\) cancels the one from
the two conjugates. This verifies the order bound of lines 555–559.
At infinity the nonzero numerator terms have opposite pole parities.
The specialized addition formula is obtained at an ordinary or
reciprocal slope, with the two-torsion case using \(f'(u)\ne0\).
When an input specializes to infinity, one can choose an auxiliary
finite point with abscissa outside the finite forbidden list and
adjoin a square root. The translations are by opposite points.
These computations require finite jets only.

For identities of multiplication maps take the generic variable
\(P\) on the fixed short curve. Compute \([i]P\) successively in
\(k(E)\) with normal forms \((a+yb)/c\) and the symbol \(O\).
Additivity can be checked on a second generic point or on two
given points by the same prefix induction. In the generic case
one can work over \(k(E_1)\) with a second cubic in a new variable.
Irreducibility of its ordinate equation still follows from odd
degree. The specialization identity for one given point is
preserved by each step of the addition table, so no induction
on a statement quantifying over arbitrary field extensions is
needed. The same method handles derivatives and composition.
The degree recurrence uses only the finite coprime triples.
The polynomial \(a(T)-Zb(T)\) is irreducible by its degree one
in \(Z\) and the coprimality of \(a,b\). For nonconstant \(a/b\)
it is primitive also as a polynomial in \(T\) over \(k[Z]\),
since a common factor of its coefficients would imply
proportionality. Gauss cancellation follows by reduction modulo
irreducible divisors in \(k[Z]\), or directly by Bézout for the
contents. This proves the stated field-degree computation.

For even and odd index recurrences store both the generic point
table and the coprime abscissa table up to the required index. The
degrees satisfy \(d_{i+1}=2d_i+2-d_{i-1}\) with \(d_0=0,d_1=1\).
In the odd step for the homogeneous coefficients the leading
coefficient of \(G_{2m+1}\) is \(((m+1)^2-m^2)^2=(2m+1)^2\),
and that of \(F_{2m+1}\) is
\(2(m^2+(m+1)^2)-(2m+1)^2=1\). No cancellation is possible by
the degree formula. Independently, the coefficient-sum bound of
29 `teams/29/proof.tex` lines 244–288 costs exponents
\(1+4(m^2-1)=n^2-3\) or
\(1+2(m^2-1)+2((m+1)^2-1)=n^2-2\), both sufficient.

The invariant derivative gives speed \(i\) for \([i]P\).
At a preimage of infinity its local parameter has derivative
\(i\ne0\), hence simple zero. At infinity
\(\partial t=1+O(t^4)\) on both curves gives
\(t([i]P)=it+O(t^5)\) by comparing coefficients through degree
four. The resulting \(R_i(x)=x/i^2+O(1/x)\) has no constant
term. Nonzero odd-prime torsion avoids the finite branch points,
so the denominator there has exactly double roots.
This proves \(G_\ell=\ell^2g^2\) with \(g\) squarefree of the
claimed degree. There are \(\ell^2\) torsion points after splitting.
Partition the nonzero ones by the lists of nonzero multiples of
each generator to get \(\ell+1\) subgroups, with no use of a
classification theorem.

**Geometric quotient, lines 216–309 and 464–465.** Read
“surjective” in **belka:quotient** as “every point has a preimage
over a finite extension of its field of definition.” The polynomial
preimage calculation proves exactly this. Rational surjectivity on
the original number field would be too strong. In the smoothness
test a multiple root at the target would give order at least \(2m\)
on the right of the cubic identity, whereas the square of the
ordinate has order \(2m-2\). For additivity the speed-zero test
reduces to rational functions of derivative zero. For a reduced
fraction \(a/b\), \(a'b=ab'\) forces \(b\mid b'\), so \(b\) is
constant and then \(a\) is constant in characteristic zero.
Applying this to \(fb^2\) in line 277 excludes nonzero \(b\) by
degree parity. One may take the translating point generic in a
second variable to obtain the rational identity, followed by the
specialization calculation above.

To identify the target as \(E/H\) purely algebraically, work over
a field containing \(H\), write \(K=k(E)\) and
\(L=k(\mathcal X_H,\mathcal Y_H)\). The abscissa degree calculation
gives \([K:L]=|H|\). The \(|H|\) translates \(x(P+T)\) are
pairwise distinct since their poles are at \(-T\). A relation
of degree less than \(|H|\) on \(x\) over \(L\) would give the
same polynomial vanishing at every translate, impossible for a
nonzero polynomial. Thus \(1,x,\ldots,x^{|H|-1}\) form an
\(L\)-basis. Write an invariant function as a polynomial in \(x\)
in this basis. Its translates have the same value. Subtracting
that value yields a polynomial over \(K\) of degree less than
\(|H|\) with those \(|H|\) roots. It is zero, so all nonconstant
coefficients vanish and the function lies in \(L\). This gives
the invariant-field identity by a finite argument for any one
supplied function. In the equality \(\phi_C\psi=[\ell]\) one can
cancel the nonconstant \(\phi_C\) on the right by injectivity of
pullback on functions, or use the geometric preimages.

**Truncations and parity, lines 311–521.** The determinant on the
abscissa algebra counts each cyclic subgroup \(m=(\ell-1)/2\)
times. Extraction of its monic \(m\)-th root must precede the
diagonal specialization. At every precision one obtains its next
coefficient by dividing by \(m\) after subtracting known terms.
For the two-step calculation the second monic algebra has rank
\((\ell^2-1)/2-m\) over the first. Its roots at a smooth split
fibre are precisely the abscissas outside the chosen subgroup.
This proves invertibility of the required denominators by
determinants. Reduce the identities in the two monic bases, clear
denominators, multiply by \(4A^3+27B^2\), and interpolate on an
integer grid one longer than the resulting degree in each variable.
This justifies evaluation on rings with nilpotents. Residual point
values in the truncated ring alone would not justify it.

At \(0,1728\) the two test families have orders \(3,2\) in the
respective local invariant coordinates. A pole persists with that
multiplied order under substitution. This proves polynomiality,
including the two exceptional fibres, while the dual involution
uses both coefficients invertible. The equality of invariants
gives \(d^2=A'/A,\ d^3=B'/B\) for \(d=B'A/(BA')\).
Thus after the first quotient the rescaled second generator
abscissa specializes to a generator of \(C^\dagger\). Unique
simple-root lifting gives
\(F_{C^\dagger}(F_C(s))=s\bmod s^{n+1}\).
For finite multiplication use the order truncated at \(n+1\),
assigning zero that value. It satisfies
\(v(uv')=\min(n+1,v(u)+v(v'))\) by the first nonzero coefficients.
The product has order exactly \(n\), so the sum of the factor
orders is exactly \(n\). The inverse identity forces a unit
linear term, so substitution preserves each order. All two-element
orbits contribute even sums. Odd total forces a fixed subgroup.
The positive-square alternative gives \((d_+-d_-)^2=16\ell\)
by the degree identity and multiplicativity, impossible since
\(\ell\) is prime. This proves the negative square for the desired
endomorphism over a finite extension. The argument assumes a
finite positive multiplicity and does not infer that the diagonal
is nonzero from its formal construction.

## Common widths and remaining hypotheses of 29

In `teams/29/proof.tex` lines 36–153 the root count is
uniform in \(d\). For the index argument use the supplied basis of
the evaluation kernel and triangularize by integer column operations.
If the index over \(uR\) is \(j\), every class is killed by \(j\),
as follows directly from the adjugate of the inclusion matrix
in that basis. Thus \(d\) residues modulo \(uR\) in
\(j^{-1}uR/uR\) suffice, with at most \(j^{d^2}\) choices.
The lower count via pairs of coprime integers distinguishes the
first and second chosen roots modulo each prime. The dyadic harmonic
sum gives the strict contradiction even for \(M_0=1\). The order
reduced at the chosen prime may be the order generated by the
specified integral power-basis generator. The inverse change of
basis is required to have denominators prime to \(q\). The sector
ratio \(s/d\) uses the stated length rule. It is automatic in
the ordinary free model. The three separate local hypotheses give
\(15/16\le s/d+3/32+\zeta\), hence \(s/d\ge13/16\) for
\(\zeta\le1/32\).

In lines 367–514 the finite jet rectangle has nilpotence index
at most \(1+\sum_i(d_iK-1)\). Thus \(h>\sum d_i\) suffices.
The unit in the surviving column of the pencil holds on the
ordinary generic diagram. A scalar multiple of an integral arrow
can lose saturation. The index or lifting hypothesis in lines
566–639 must be retained. For the slope calculation, the three
minimum coefficients \(t/(1+8thu/7)\) for \(t=1,0,-3\) are
bounded below by \(2/3,0,-21\) when \(hu\le1/4\). The two losses
\(b/128\) leave the coefficient of \(H_w\) at least
\((84-21)b/128>2b/5\).

For lines 713–799 fix the lists and exclusions first, select all
separating primes, then take the maximum of the finitely many
width requirements and relation bounds. For width functions
\(T_i(q)\) the single-axis application has the fixed formula
\(4b_i n_i q\) with variable \(b_i,n_i,q\). For a more general
statement either fix one primitive recursive formula with the axis
data as parameters or supply the values on the selected finite
prime lists. This avoids an unrestricted program evaluator.
The same convention applies to \(H_{\rm rel}\). Common
denominator clearing for the jet widths, decrements and rational
forms uses one finite product over all the potential diagrams.
This presupposes that the earlier constants remain valid at
that level.

Indeed \(C\le V\le V_*\) and \(L\ge8V_*(1+\sum d_i)\) give
\(h>\sum d_i,\ h\ge L/(8V),\ Ch\le L/4\). Since \(m_i>L/R_i\)
one has \(hu\le1/4\). The matrix margin gives
\((2/5)h\,w^{\mathsf T}Gw\ge5aL\), contradicting the lower slope
bound. This arithmetic part has no standard-length restriction on
\(a\). The existence of a simultaneous geometric diagram, its
integral costs and transfer of the ordinary implications are
separate inputs. A collection of individual eventual assertions
without joint control would not suffice.

## Reviewed versions

| Local source | SHA-256 |
| --- | --- |
| `teams/02/proof.tex` | febb0b6fb6ca94aae4862d4b764b52bdd53ee34a50e671e5138655bd7aa001da |
| `teams/29/proof.tex` | a8553ee59c3d34028d5d8e6143067322fc2f2db76931fb8e4ac279eb9c83b03b |
| `teams/29/elkies-algebra.tex` | aa33c6e534b787fe719709e62058383b8e1fc8189e09b98190bfabb1cdc4a7b2 |

The elementary proofs above use the displayed local constructions.
I did not run a theorem prover or an external verifier.
