# Geometric points, finite projection and the exceptional open

The claim checked here is the passage from the finite geometric
promises of [the PA theorem](../../../../releases/vojta-v1.0.0/vojta.tex#L133-L198)
and its [arithmetic formulation](../../../../releases/vojta-v1.0.0/vojta.tex#L5951-L5997)
to V3.C7–C11 in [the current inventory](../V3-record.md), and
their use in [the program](../V2-search.tex#L271-L386). It includes
arbitrary dimension, a number field $K$, a possibly larger constant
field of $K(X)$, a degree bound $r\ge1$, and either instruction
for the additive constant in positive dimension. For the first-order
claim the charts, height presentations, point tests and generic
identification are data. The identities, section witnesses and other
certificates of their properties need only exist. The assertion is
under the finite promises. It does not extract an affine atlas from a
pointwise definition of smoothness or a projective modification from
an arbitrary formal assertion of properness.

The principal texts have the following SHA-256 values. The PA source
is the blob `bfaed28104f555fb128a9b1f68813d25292deb4b` of revision
`e7840896e74c6f10bdbd4f6178fe159bfa8a225e`.

| Text | SHA-256 |
| --- | --- |
| [vojta.tex](../vojta.tex) | `9b17d4d705cd41867a5fa164e8c955b56cb78ea3dd61c64bb5368be9c9a5b640` |
| [V3-geometry.tex](../V3-geometry.tex) | `97206785f5fb7078fb82d020e8677c1f9faa442eb0346ce89317dbdf31195371` |
| [V1.tex](../V1.tex) | `d9b81d03ee70755e5794c1d55e613794e23eba4aab45bd4214bf9e831efef322` |
| [V2.tex](../V2.tex) | `48f8c9b223af036f45cc95d40406bd3cd42111ae82bc443df27faf5936850bff` |
| [V3.tex](../V3.tex) | `59b82ec91aa85422e9cef92d645abb56d60bf0d8b30809344fc3fa6226f7440f` |
| [V2-search.tex](../V2-search.tex) | `a76a80bd8f08fd5393bf43f753db4bc2998c537d1812569e6e391bca95f49aa1` |
| [PA Vojta 1.0.0](../../../../releases/vojta-v1.0.0/vojta.tex) | `042e99e145e9643810f37d09e66b0eca848788cfb59f8d011d9267248b2dc12a` |

## P1. Which assertions are arithmetic

In [the presentation lemma and promises](../V3-geometry.tex#L13-L229)
all ring tests are on affine presentations over a characteristic
zero field. This includes the generic fibres of the integral charts.
The point certificate over a place still uses the original integral
equations. The following checks distinguish three operations.

1. **Checking identities.** For the membership algorithm choose the
   pivot rows as well as the pivot columns. After the fraction-field
   consistency check, solving on the pivot rows solves all rows.
   With $D$ their nonzero minor, the only obstruction to integral
   polynomial coordinates is $D\mid u+Vz$ entry by entry. If $D$
   is nonconstant the integer grid finds a direction making its
   highest homogeneous term nonzero. After this change the leading
   coefficient in the last variable is a field scalar. Reducing the
   free entries $z$ modulo $D$ is therefore valid over the
   remaining polynomial ring. It leaves a single polynomial linear
   problem in one fewer variable. This proof includes quotient
   rings with nilpotents by working on the defining equations in
   the polynomial ring. For example the geometric zeros of
   $T^2$ tell nothing about membership of $T$ in $(T^2)$.
2. **Geometric points and coverage.** In each coefficient branch a
   univariate leading coefficient is either imposed zero or inverted.
   Keep the divisions by monic gcds and the corresponding Bézout
   expressions. If all equations in the eliminated variable
   vanish identically, test the product of the inequations on
   a grid one larger than its degree. Interpolation gives either
   a choice or a zero identity for the product. In the other
   case, a surviving positive-degree monic factor prime
   to the product of inequations supplies a root and the inverse
   of that product in the monic algebra. If all factors are removed,
   their product divides a power of the product of inequations.
   This yields a unit identity on the rejected branch, independently
   of reducedness. A split on $f$ merges by expanding $(j+cf)^a$
   for $1=j+cf$, $j,f^a\in J$. Thus rejection gives actual
   substitutions and identities. A successful triangular list
   lifts by adjoining roots successively over the ground field.
   Neither a rational root nor a bound $r$ on the extension is
   required. On reducing a successful branch at a good prime,
   use the recorded identities and inverted scalars. The original
   grid argument in characteristic zero need not be rerun in a
   small residue field.
3. **Domains.** For a chart $R=K[X]/J$, demand $1\ne0$ and
   universally test the product of two nonzero classes. Then
   $g\ne0$ implies $R[1/g]\ne0$, since a contrary identity
   would yield $g^a=0$. The preceding point argument supplies a
   finite-extension point with $g\ne0$. No domain test on
   $R\otimes_K\overline K$ is used. Support equality requires
   only radical identities, obtained by adjoining the inverse
   of the function in question and clearing powers.

For a dimension sublist $T$, independence is tested universally
on nonzero polynomial codes. The remaining generators have supplied
monic equations over $K(T)$. Localization is proper since a cleared
unit identity would contradict independence. Its bounded powers span
a domain, hence a field. Indeed elimination on a spanning list
gives an invertible multiplication matrix for each nonzero element
after passage to a basis. Equivalently use the characteristic
polynomial of multiplication on the spanning column as in the text.
A solution in an extension of $K(T)$ therefore gives an embedding
of the localized ring. This is the function field needed for
[V1, presentations and choice of germ](../V1.tex#L60-L265).
If $K\ne\mathbb Q$, write its primitive equation over
$\mathbb Q(T)$. It stays irreducible by specialization away
from denominators in any proposed factorization.

The gluing, mutual inverse, transition and section comparisons
are checked as quotient identities, including the presentations
of standard projective pieces and the covers of those **whole**
pieces. A cover by principal opens uses $1=\sum b_i s_i$.
A determinant inverse and the two matrix compositions modulo
gradients certify the bases of ordinary differentials. For the
square étale systems, $G_Z^{-1}$ solves explicitly for $dZ$.
The last $n-a$ coordinate functions are units, so multiplying the
ordinary determinant by $h/\prod t_i$ after cancellation gives
the asserted unit. On the combined list of base tests an uncovered
pattern has a unit identity. These are the finite charts of
[PA §7.1](../../../../releases/vojta-v1.0.0/vojta.tex#L4830-L4906).
For coefficients initially in a finite extension one can adjoin a
primitive equation with invertible derivative. The square matrix
remains invertible by its block triangular form.

The model comparison $h^a=\sum c_iq_i,\ q_i^{a_i}=b_i h$ is
on a common generic refinement. The domain tests, the dimension
sublist and independence of the section ratios exhaust the
universal tests after the finite certificates are chosen. For
example the ratio test homogenizes a proposed relation and uses
membership after trivializing the power and clearing the indicated
denominator. A tag, an index and the polynomial arguments give
one residual test $\forall q\,R(u,a,q)$. Replacing the chart
by a principal open uses the same tests with an extra inverse
coordinate. These arguments justify the stated promise complexity
without a quantifier over arbitrary families of open covers.

## P2. A uniform finite projection for the section condition

The arithmetic hypothesis is the finite witness at
[V3, lines 141–149](../V3-geometry.tex#L141-L149). Here is a
supplementary verification of the link to the section-growth
formulation in [PA, Independent sections](../../../../releases/vojta-v1.0.0/vojta.tex#L5211-L5298).
It works over the given $K$. All lists below have the indicated
finite constructions. In particular one can use the argument for a
single sufficiently large supplied space of sections.

Given independent ratios of $s_0,\ldots,s_n$ of $A^m$, dividing
a homogeneous relation of degree $l$ by $s_0^l$ shows that the
$\binom{n+l}{n}$ monomials are independent. Conversely assume
$n>0$ and pull sections back to the integral projective $Y$.
This is injective by restriction to the inverse open. Choose
$k>0$ and a nonzero section of
$\mathcal O_Y(k)\otimes(f^*A)^{-1}$. To construct it take an
inverse frame on a nonempty homogeneous principal open $D_+(h)$
with $h$ of positive degree, refining by a nonempty standard
piece if necessary, and multiply by a high enough power of $h$.
On each trivializing piece clear the power occurring in the localized expression there.
One maximum suffices, and equality in the common field proves
gluing. Multiplication by its $m$-th power carries the sections
injectively to sections of $\mathcal O_Y(km)$.

**Producing the linear projection.** Write $L=K(Y)$. Use the
homogeneous coordinates in $L(u)$ obtained by dividing by one
nonzero coordinate and multiplying by an independent $u$.
These degree-one elements generate $L(u)$ as a field. It is
finite of degree $b$ over a rational field in $n+1$ variables
over $K$ by P1. Given an active list of $l>n+1$ linear
coordinates, express their multiplication matrices with a common
denominator and numerator and denominator degrees at most $c$
over this rational field. Monomials with each exponent at most
$r_0=b^2(1+lc)^{n+1}$, after clearing the common denominator
to power $lr_0$, give matrices in a space of dimension at most
$b^2(lcr_0+1)^{n+1}<(r_0+1)^l$. A nonzero linear dependence
gives a relation. Any nonzero homogeneous part is a relation by
independence of $u$. Make it monic in the last coordinate by
the grid change in P1. Discard this coordinate and keep its monic
homogeneous equation. Repeat exactly until $n+1$ coordinates
$T_0,\ldots,T_n$ remain.

All original coordinates are integral over the last ones, by
multiplying the successive bounded-power spanning lists.
The last ones are independent. For instance the differentials
of the original coordinates span the $n+1$ dimensional space of
differentials of $L(u)$ over $K$. For the recorded monic equation of
a discarded coordinate, take the first derivative in its last
indeterminate with nonzero value there. The top derivative is
a nonzero factorial in characteristic zero. Differentiating the
preceding derivative, which vanishes at the coordinate, expresses
its differential in the span of the retained ones. Hence the final
differentials are independent. A polynomial relation of least
degree would contradict this by differentiation in characteristic
zero. This check uses only dependence search up to the degree of
a proposed relation. For each degree expand all monomials as
matrices over the initial rational field, clear denominators and
take the kernel of the coefficient matrix over $K$.
Equivalently one can use the basis argument of [V1, lines 243–252](../V1.tex#L243-L252).

The $T_i$ have no common geometric zero. The homogeneous
monic equations would successively force every original coordinate
to vanish. Dividing each equation by the appropriate power of
$T_i$ makes the affine coordinate ring on $T_i\ne0$ finite
over $K[T_j/T_i:j\ne i]$. For a check using only the given
pieces, take the subring of $L$ generated by all original
coordinate ratios to $T_i$. Those ratios generate the unit
ideal since $T_i$ is linear. Localizing at any nonzero such
ratio gives exactly the common localization with the original
standard piece, by mutual division. A function regular on all
these localizations is in the subring. Indeed write it with the
respective denominators and combine using a unit identity for
their powers. This proves the chart assertion without computing
a saturated ideal.

**Norm and order bound.** Put $t_j=T_j/T_0$ for $j>0$,
$d=[L:K(t)]$. These data are effective by the function-field
procedures. More explicitly the bounded-power spanning list on
$T_0\ne0$ remains spanning after localizing at $K[t]\setminus0$,
giving a field. One can also present it by substituting
$T_i/T_0=t_i$ in a nonempty original chart, localizing at
$T_0$ in that chart and applying P1. For a nonzero regular
section $s$ of $\mathcal O_Y(a)$, $g=s/T_0^a$ is integral
over $K[t]$. Its norm is a polynomial. To see this without a
unique factorization induction let $P$ be a monic annihilator
over $K[t]$ from the spanning list, $M_g$ the matrix over
$K(t)$. The identity
$$
       P(Z)I-P(M_g)=(ZI-M_g)B(Z)
$$
shows by determinants that the monic characteristic polynomial
divides $P(Z)^d$.

Both monic factors have polynomial coefficients. Choose a grid
point $a_0$ avoiding all coefficient denominators and substitute
$t=a_0+zv$ with $v$ indeterminate. A pole in $z$ of a
coefficient of either monic factor is impossible over $K(v)$.
At an irreducible divisor the minimum coefficient orders add by
reducing the rescaled factors in the residue field. Both minima
are nonpositive by monicity and their sum is zero. The degrees
in $z$ are therefore bounded by the degree of the product.
Divide the denominators as truncated series to this bound at
zero, where their constant terms belong to $K^\times$.
The resulting coefficients belong to $K[v]$, and putting
$z=1$ gives the desired polynomial identities. Applying the
same argument to $g/t_1^a$ on the second chart gives
$$
 N(g)t_1^{-ad}\in K[1/t_1,t_2/t_1,\ldots,t_n/t_1].
$$
Distinct monomials transform to distinct Laurent monomials, so
$\deg N(g)\le ad$.

Choose a grid value in $K^n$ avoiding denominators of a
primitive equation of $L/K(t)$, its discriminant and the
denominators expressing the original affine generators in its
power basis. Take a splitting field $K_1$ of this specialized
equation. For any finite truncation in the $n$ increments at
this value, lift its simple roots one total degree at a time by
dividing the residual by the initial derivative. Their differences
are units. Interpolation in the primitive coordinate diagonalizes
multiplication, so the product of the $d$ evaluations of $g$
is the truncation of $N(g)$. The denominators are units for
all polynomials in the fixed generators. Indeed these use only
products of the fixed denominators and reductions by the monic
primitive equation. At order $ad$ the
product is nonzero by the norm bound. Thus on any one fixed
branch the initial graded lexicographic exponent of every such
nonzero section has total degree at most $ad$.

For $a=km$ a $K$-space of sections of dimension strictly
greater than
$$
          [K_1:K]\,(dkm+1)^{n-1}
$$
has $n+1$ affinely independent initial exponents. Indeed,
successively imposing vanishing of a coefficient on the space
remaining after earlier zeros loses at most $[K_1:K]$
dimensions each time. A set of exponents of affine dimension
less than $n$ admits an injective projection on at most $n-1$
coordinates. This proves the count by finite row reduction.
Choose the sections giving those $n+1$ exponents. The initial
exponents of distinct monomials in them of the same degree $j$
are distinct by affine independence and additivity of graded
lexicographic order. Truncation to $jad$ suffices for any
proposed degree $j$. Hence no homogeneous relation holds.
Removing the common multiplier gives the required section ratios
over $K$. Growth $\gamma m^n$ at arbitrarily large $m$
crosses the displayed threshold, for instance once
$m>[K_1:K]\,(dk+1)^{n-1}/\gamma$.

This argument uses no geometric integrality. If a finite collection
of independent global sections is first supplied after extending
constants, take one finite extension containing its coefficients.
Expand the local sections in a $K$-basis of this extension.
The gluing equations descend coefficient by coefficient.
The $K$-span of the descended sections has dimension at least
the original number of independent sections by scalar extension.
In dimension zero a nonempty chart is already a single finite
field extension and the line admits a frame there.


## P3. The chart and the returned exceptional set

In [the theorem](../vojta.tex#L44-L100) distinguish the point
used to establish nonemptiness, the test points for individual
functions and the point tested in the inequality. Only the last
has degree bound $r$. For example $\mathbb P^1_{K'}$ over
$K$ with $K'/K$ quadratic, empty boundary and the usual
$\mathcal O(1)$ is smooth integral and proper. With $r=1$
it has no point eligible for the inequality. A degree restriction
in the nonemptiness search would prevent termination.

On a supplied inverse chart use its actual equations, including
every inversion. For the projective identity without a selected
chart, [the search](../V2-search.tex#L277-L289) works even when
$h$ itself is only in the proof witness. In the homogeneous
case take an affine piece and one nonzero dehomogenized equation.
For a model take a supplied principal refinement of the generic
identification and one pulled-back support generator $q_i$.
Clear its denominators keeping every inverted factor. On a
nonempty common refinement the identity $h^a=\sum c_i q_i$
ensures some such generator is nonzero, since $h$ is a
nonzerodivisor there. Conversely $q_i^{a_i}=b_i h$ ensures
its invertibility excludes the boundary. Nonemptiness is found
by enumerating the chart choices and extension points jointly.
A declared empty boundary allows the choice $1$.

In [dimension zero](../V3-geometry.tex#L231-L250) all nonempty
pieces have the same finite field by the overlap substitutions,
and $D$ is empty. Each point factors through an embedding of
this field over $K$. Permuting all places by an isomorphism
of image fields and then extending fields preserves the two
heights. This also covers a search witness in an unnecessarily
large field. If $q$ approximates the height difference within
$1/4$, then $C=\max(1,\lceil q\rceil+2)$ leaves a margin
of at least $7/4$ before adding the nonnegative discriminant.
Hence the empty list passes the precision-two test.

For positive dimension use [the point test](../V2-search.tex#L212-L269)
and [the search application](../V2-search.tex#L299-L350).
Stabilization of the span under multiplication by the affine
coordinates proves the required generation of the point field.
Every old nonzero coordinate class has a passing old test $G$
by P1 after localization, independently of the actual witness
extension. The test bit persists in the upper arithmetic. All
old zero identities hold there by substitution. Thus passing
$T$ for all old indices implies exactly the injectivity used
in V3. The generic estimate with $C-1$ makes
$\Delta_C\le-1$, hence $q_2(C)\le-3/4$, contradicting
the universal failure of the sufficient test. This verifies
the geometric premise of [the search theorem](../V2-search.tex#L12-L25).

In the resulting bounded product, different factors can have
different test points. Each factor is nonzero in the **same**
$K$-domain, so induction on the partial products with the
membership test gives a nonzero product. P1 applied once more
gives a single extension point of the output open. An arbitrary
list of nonzero functions on different geometric components
would lack this argument. The complement is closed over $K$,
proper and contains $D$, since the open is principal in the
selected open chart disjoint from $D$. Clearing denominators
in a projective chart must include the defining coordinate of
that chart and all inverted factors.

Finally [the two transferred sentences](../V2-search.tex#L352-L386)
use the same run code in the correctness test as in the existence
statement. The witnesses for the promise are used in their proofs
only. After fixing the run, every eligible point gets one list
$W$ with $q_2(C)\le-1/4$, which yields $q_j(C)\le 2^{-j}$
for every $j$ with that same $W$. Neither selecting a list
for each precision nor giving the search the choice of sections
is necessary.

## P4. From the inverse chart to heights and contacts

Use [V3, frames and contacts](../V3-geometry.tex#L254-L355)
and the [number-field operations](../V3.tex#L1-L238). In the
presented pair let $x$ induce the injection of P3. Nonempty
old opens contain its generic image whenever viewed in the
common function field. In particular the inverse substitutions
give $y=f^{-1}x$ and the forward substitutions give back $x$,
so $K^N(y)=K^N(x)=F$. Every nonzero old rational denominator
survives. Genericity on the inverse open by itself would give
no uniform bounds on inverse norms at the places.

For those bounds take the standard projective piece selected by
a maximal coordinate of $y$ at $w$. The normalized coordinates
there have norm at most one. The identity $1=\sum b_i s_i$
on the **whole** piece bounds the inverse norm of a maximizing
$s_i$ by a sum of coefficient bounds, using a maximum at a
finite place. This gives bound one away from old denominators.
Each selected regular function, both directions of a frame unit,
and all coefficients in generating identities are now bounded in
this fashion. Thus for $\omega=c_w\xi_w$, comparison of the
two generating tuples gives
$$
       h_B(x)=-\sum_w n_w\log |c_w|_w+O_M(1).
$$
A list of sections of $B^m$ nonzero as a tuple at the point
only needs the upper local bound relative to $\omega^m$.
Its height is at most $m h_B(x)+O_M(1)$. In particular the
independent sections need no global generation hypothesis.

The ratios for $A$ have transcendence degree $n$. Thus all
embedding coordinate ratios are algebraic over their field
with old equations and surviving leading terms. The polynomial
root height estimate gives $H\le c h_A(x)+O_M(1)$ for the
integer $H$ approximating the embedding height. If $H$ had
an old upper bound, the monic rational minimal polynomials of
the embedding ratios would have bounded degrees and bounded
coefficient heights in $M$. Their entire list then has an
old code by initiality, since the lengths and the numerators
and positive denominators all have common old bounds. These
equations would hold in the old function field by genericity.
The ratios generate it over $K$, so products of bounded powers
would span, contradicting $n>0$. Consequently $H>M$.
Rational evaluation bounds give $O_M(H)$ for any fixed old
list of functions, including the affine coordinates.

At good finite places the selected refinement supplies an integral
model tuple satisfying its equations with the prescribed generic
identification. The two support identities give equivalence
between all $q_i$ reducing to zero and $|h(x)|_w<1$.
In the homogeneous case omit also the fixed primes preventing
a nonzero equation's coefficient list from being integral and
primitive. Dividing the point by a maximizing coordinate gives
the required primitive representative. The remaining omitted
places require no contact in the output. These checks produce
positive witnesses without any decision about nonexistence of
other integral lifts.

## P5. Order of the field extensions and local choices

There are two different extension steps in
[V3, local coordinates](../V3-geometry.tex#L357-L474).
First work over the old field $K(X)$. For a square system
$G=0$, treat the coordinate $Z_i$ as an indeterminate. A
solution in a finite extension of $K(X)(Z_i)$ would extend
the derivative in $Z_i$ and imply $G_Z dZ=0$ with $dZ_i=1$.
Hence P1 gives a unit identity there. Clearing denominators and
normalizing gives a monic univariate polynomial $P_i$ in the
ideal, with explicit multipliers. A unit ideal permits $P_i=Z_i$.
Split all such polynomials for all charts jointly and retain all
Cartesian tuples satisfying the equations. The zero-variable
case uses the empty tuple and the equations on the base.
These old data can be extended further as in P6 before any
decision about a local chart is made.

Second, fix a place of the evaluated common field. Extend **that
place** to a field containing temporary roots of the triangular
monic lists. At a good place the branch inverses are units and
every temporary root is integral. Reduction gives residual norm
less than one. With $A$ the inverse to $G_Z$ modulo $G$,
Taylor expansion gives $G(z-AG(z))\in(G(z))^2$ by the recorded
identities. The absolute ramification index $e$ in the bound
$e(k+1)$ is that of this temporary field at the extended place.
It gives $p^{-2^j/e}$ at step $j$. No old bound on the
accuracy $k$ is needed.

At an omitted place use $l+1$ disjoint gaps for $l$ test
values. On the chosen gap each inverse is bounded by
$\delta_j^{-1}$, and each small test has norm at most
$\delta_{j+1}$. The unit identity of a rejected branch would
give $1\le R_j\delta_{j+1}\le1/(8B_j)$. On a successful
branch the first residual has norm at most $1/(8B_j)$, so
each step costs at most $1/8$ times a geometric factor with
ratio at most $1/4$. This justifies use of the same correction
ball throughout.

For the switch back to the old root lists let $\kappa\le1$
be a positive lower bound on all nonzero residual norms in the
evaluated Cartesian product. Choose $\sigma<1$ with
$B'\sigma<\kappa/3$ for the Lipschitz bound on the enlarged
ball. At the specified accuracy each coordinate has
$$
       \prod_\alpha |z_i-\alpha|
        =|P_i(z_i)|\le A'\|G(z)\|<\sigma^{\deg P_i}.
$$
Here multiplicities count. Pick one root per coordinate at
distance below $\sigma$. Its tuple has residual below
$\kappa/3+B'\sigma<\kappa$, hence is exact. Since the monic
lists split already, this tuple belongs to the fixed evaluated
field. The good-place coordinates stay integral and the others
keep old bounds. Evaluation of $b,b^{-1},t_i$ is therefore
bounded. Off $D$ all $t_i$ are nonzero, and at good places
off contact they are units. The temporary ramification indices
do not enter the column congruences in P6.

## P6. Restriction of vectors and the coefficient one

In [V3, passage through the point field](../V3-geometry.tex#L476-L549)
the tuple of rational coefficients of the separate minimum
polynomials of the affine coordinates has old length and
heights $O_M(H)$. Form its germ $E$ by
[V1, choice and extension](../V1.tex#L194-L265). Split the formal
polynomials together with a primitive equation of $K$ over
$E$. Evaluate this one field extending the specified rational
evaluation into an extension of $F$. Splitting and monicity
ensure that each actual $x_i$ and the **specified** primitive
element in the image of $K$ occur. The joint index is old by
initiality, for instance by coding in mixed radix with the old
list lengths. Equivalently use [the list rule](../V2.tex#L320-L343).
Selecting those elements in the old field gives the defining
relations by injectivity of evaluation on the splitting field,
and exactly the right kernel by genericity of $x$ over $K$.
This is a simultaneous embedding of $K(X)$ in a finite extension
of $E$. No inclusion $E\subset K(X)$ is needed.

Extend by P5 and by the [critical-point construction](../V1.tex#L276-L391)
on the whole old list of nonzero arguments. The old absolute
degree bound is the degree bound for $F$ times the product
of the defining degrees. Omit all primes up to this bound or
the critical-point threshold. The [short-vector theorem](../V1.tex#L1322-L1339)
applies to the rational list over $E$. The map on differentials
of $K(X)$ into the common field is injective after scalar
extension by extending a transcendence basis in characteristic
zero. The common field is finite separable over $E$. A nonzero
rank-$n$ minor survives specialization, and changing the basis
of rational derivations preserves rank. Moreover $K$ is killed
and for the formal minimum polynomial $P_i$
$$
            D x_i=-(D P_i)(x_i)/P_i'(x_i)\in\mathbb Q_N(x_i).
$$
The denominator survives by separability of the actual minimum
polynomial. Thus the restriction matrix has entries in $F$
and admits $n$ independent rows there. On functions algebraic
over $K(X)$ the extensions agree by the same derivative formula.

**The projection used upstream.** In
[V1, Projection](../V1.tex#L406-L483) the free-coordinate step
needs a common splitting field for the leading factors and all
differences of distinct roots in the combined factorizations.
At $p>P$ apply the comparison to $D^*=pD$. For a nearest
root $\alpha_0$, prescribe
$D^*\log(U-\alpha_0)=\lambda v_u(U-\alpha_0)$.
In $U-\alpha=(U-\alpha_0)+(\alpha_0-\alpha)$ the two ratios
to the sum are integral by minimality and the ultrametric
inequality. A nonzero residue implies equality of valuations
with the sum. The weighted sum of logarithmic derivatives
therefore has the required residue with the same $\lambda$.
At the other places $DU=D\alpha_0$ removes the first term
and the second coefficient has norm at most two. Returning to
rational coordinates is essential. A maximal-rank minor of
largest norm expresses all rows of the free-coordinate matrix
in the selected rows with multiplier norms at most one.
Setting selected residuals to zero over $\mathbb Q_N$ subtracts
the same linear combinations of their previous residuals.
This preserves strict norm below one at $p>P$ and costs only
the stated rank factor at infinity. In the rational base case
omit the supports of the fixed base list to start with multiplier
one. This supplies the vector used in [the determinant gain](../V1.tex#L1399-L1418).
For [the quotient](../V1.tex#L1727-L1739), the same multiplier
lifts at large primes, and $p^{a_p}\ge C$ kills the small-prime
cost by giving an integral lift with multiplier zero.

**Local accounting.** In [V3, determinant](../V3-geometry.tex#L551-L624)
select the comparison matrix once per place for the full list,
then take the chart rows. All $n$ columns have integral parts
plus multiples of **one** column $\theta_u/p$. Terms with
two such columns vanish. At good places $p\det T_u$ is
integral, with zero residue off contact by the valuation
comparison for the selected units. Since $\det T_u=b a_w$
with $b$ a unit and $a_w\in F^\times$, intersection with
$F$ gives
$$
       \operatorname{ord}_w(a_w)\ge
            -e_w+1-\mathbf 1_{\mathrm{contact}} .
$$
This uses a full integer step in $F$ even at a ramified
place upstairs. With $n_w=e_w f_w/[F:\mathbb Q_N]$, the local
cost is bounded by
$(e_w-1+\mathbf 1_{\mathrm{contact}})\log\#\kappa(w)/[F:\mathbb Q_N]$.
Modulo $p$ the kernel of reduction to the product of residue fields has dimension
$\sum_{w\mid p}(e_w-1)f_w$. Its products with arbitrary
elements act nilpotently and thus have trace zero. This many
zero rows modulo $p$ after invertible row operations bound the
valuation of the trace determinant from below. This pays the
ramification term. The remaining good contacts are counted
once in $F$ and have the P4 witnesses. Supports of all nonzero
local equation values and frame evaluations together with the
old exceptions give a finite computation. The product formula
removes the global numerator in P4. Finally
$\eta<\epsilon/(2cn)$ leaves a positive old multiple of $H$
to absorb all old errors and any prescribed signed constant.

## Finding

The geometric input and its use in the exceptional-set search
pass under the finite promises in the identified texts. No
change in the theorem or the required data is indicated.
For clarity one may append at [the chart choice](../V2-search.tex#L284)
“For a model use a pulled-back support generator on a supplied
principal refinement of the generic identification.” At
[the iteration bound](../V3-geometry.tex#L456-L457) one may
specify “the absolute ramification index in the field containing
the temporary roots.” Both readings follow from the surrounding
hypotheses. P2 gives a separate finite bridge from section
growth. The audit requires the finite cover and comparison data
of P1 and makes no claim about producing such data from a
pointwise promise alone.
