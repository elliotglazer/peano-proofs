# Transfer of ordinary character calculations

**18 December 2026. Paper theorem CT, version 1.** The transfer theorem
below applies to finite groups of either parity. It separates the
arithmetic needed to manipulate character tables from the arguments
that supply particular characters, groups and relations. The first
application is to the Feit–Thompson noncoherence argument. The
second uses the dihedral Sylow hypotheses of Bender–Glauberman
Theorem C. We give a separate proof of its whole order-four Sylow
case in §10.

## 1. Statement and scope

Let $L_1,\ldots,L_s$ be finite groups given by multiplication tables,
with specified subgroup, section, inclusion, quotient, isomorphism
and action data as needed. Empty lists are allowed. Let $g$ be any
common multiple of their orders, including the orders of any
additional tables to be used. For subquotients of one ambient group
use its order, and for a list one can always take the product.
Put
$$
 N=4g,\qquad F=\mathbb Q[X]/\Phi_N,\qquad O=\mathbb Z[X]/\Phi_N,
 \qquad \zeta=X\bmod\Phi_N,\qquad \bar\zeta=\zeta^{-1}.
$$
An **ordinary character calculation** here uses the following
finite data and rules.

* It may form the character lists and permute them by group
  isomorphisms, duality or specified root changes. It may take
  a parameter character of arbitrary finite degree by its list of
  nonnegative integer multiplicities, or a virtual character by
  integer multiplicities. A degree or norm bound permits enumeration.
* It may use the algebra, induction and restriction operations,
  support and kernel tests, products of class sums, orbit,
  inertia, extension and integral restriction rules CT-01–05.
  It may perform scalar tests under the precise hypotheses of
  CT-06 and §7, including inversion of explicitly nonzero
  denominators.
* A calculation can be assembled by composition, finite branching,
  iteration with primitive recursive bounds, and verified finite
  sums and products. A family of calculations may depend on
  parameters. The bounds on any loops, array shapes and
  coefficient inputs are part of a uniform prescription.
  An additional induction is permitted when the induction formula
  in arithmetic has been supplied, for example existence of a
  partial list with primitive recursively checkable identities
  through the current index.

**Transfer theorem.** For every fixed prescription of this kind,
$I\Sigma_1$ proves the existence and correctness of the resulting
finite data, uniformly in the input tables and parameters. Each
application of CT-01–06 gives the stated mathematical conclusion
for the arithmetic lists. It suffices to prove the remaining
implications from those rules and to check the finite hypotheses
of each application. Linear statements about class functions and
specified polynomial identities in unrestricted scalar variables
pass by the argument of §7. In the usual characteristic-zero setting
these lists give exactly the ordinary irreducibles over a splitting
field, with the same operation matrices and integer multiplicities.

This is a theorem about an indicated collection of mathematical
operations and inference rules. It supplies no inference from
the existence of a proof in a stronger theory. The existence
of an unspecified coherent map, a comparison of a chosen real
embedding, modular representation theory and the orbit geometry
of an arbitrary particular group all require additional arguments.
Section 11 lists the boundaries.

### Uniform arithmetic

For the general arithmetic convention see the [finite interpretation](General.md).
The underlying witnesses are finite arrays of integers, signed
rational pairs, multiplication constants and change-of-basis
matrices, together with traces of the indicated computations.
A rank is certified by elimination, a subgroup by scanning its
table and a character equality by comparison in the rational
power basis. Primitive recursive traces can be used in existential
induction by recording their whole history and testing each
transition by bounded arithmetic. Endpoints of finite searches
can therefore be nonstandard. One does not need induction on an
assertion about all rational ideals or all coefficient fields.

Sections 2–7 prove the theorem. To compose the rules, suppose
the data through step $j$ are stored together with the calculation
traces justifying their entries. Each next operation below gives
another such trace under its explicit hypotheses. Concatenation
proves the induction step for existence of the trace through
$j+1$. Verification and comparison of branches are primitive
recursive. Thus existential induction supplies a complete trace,
and equality of any outputs defined by a finite test follows
from the proved character identities. Choices whose result is
not unique, such as label order or bases, retain their specified
witnesses. Equivariance or invariance has to be proved if the
choice is discarded.

## 2. CT-01. An exact common ordinary character list

Use the simultaneous construction in
[Ordinary foundations §§1–3](../FT/ordinary-characters/foundations.md).
Here are the essential steps and bounds.

1. Include all the required regular modules. Even taking every
   table of order dividing $g$ gives at most
   $D=\sum_{h\mid g}h^{h^2+1}$ total regular dimension. Begin
   with $X^N-1$ split in a nonzero commutative rational algebra
   by successive monic quotients. Maintain rational bases,
   multiplication, identity and inverse matrices exhibiting
   simultaneous block forms for the list of regular modules.
2. A diagram with at least $j$ blocks has an existential
   certificate, and $j\le D$. A maximal attainable threshold
   exists by existential induction. Otherwise attainability
   would pass from $j$ to $j+1$ through $D+1$. Use the same argument
   for the dimension of a proper ideal of the chosen algebra.
   In a maximal such ideal quotient every nonzero element
   generates the unit ideal. The quotient is a field $E$ with
   rational basis. Inverse identities retain all block sizes.
3. Averaging a projection over a group in characteristic zero
   gives an invariant complement to any invariant subspace.
   Any further split over a finite extension of $E$ would
   therefore contradict maximality. An equivariant endomorphism
   is scalar, by adjoining one eigenvalue in a finite extension
   and using its eigenspace. The regular modules give all
   simple modules by taking independent images of their simple
   summands under a surjection from a sum of regular modules.
   Isomorphism of simple blocks is tested by the existence of
   a nonzero intertwiner, a rank calculation.
4. The $N$ distinct roots form a cyclic group by the root count
   for the least common multiple of the element orders. A generator
   realizes $F$ inside $E$. The irreducibility and power-substitution
   proof of the cyclotomic polynomial is in
   [Foundations §2](../FT/ordinary-characters/foundations.md#2-the-value-field-and-the-two-trace-forms).
   In brief, if a primitive root and its $\ell$th power at a prime
   $\ell\nmid N$ have different monic minimal polynomials $f,h$,
   then $fh\mid X^N-1$ but $f\mid h(X^\ell)$. Reduction modulo
   $\ell$ contradicts squarefreeness because $h(X^\ell)$ reduces
   to $h(X)^\ell$. Monic rational factors are integral by
   the primitive polynomial content argument. Iterating over
   the prime factors of each unit representative supplies all
   primitive roots. Thus $F$ and $O$ have the indicated power
   bases of length $\varphi(N)\le N$.
5. For each group $L$ of order $h$ enumerate functions $f$ on
   its classes, with $f(1)=d$, $1\le d\le h$, and each value a
   sum of $d$ powers of $\zeta$. Require squared norm 1 and
   require
   $$
     K_C\longmapsto |C| f(c)/d\qquad(c\in C)
   $$
   to be unital and multiplicative for the class sums $K_C$.
   Their multiplication constants are counts of ordered pairs.
   There are at most $hN^{h^2}$ trials. After deletion of repeats
   the result is exactly the desired list by CT-02 below.

There is also a construction with explicit bounds on the
intermediate field tables in
[Fields and modules §§1–2](../FT/fields-modules/README.md).
One can use extension degree at most $N!\max(2,g)^D$. Each
nonscalar commutant gives a proper eigenspace at cost at most
the current block dimension. At most $D$ refinements occur.
A degree bound alone gives no height bound. The rational quotient
and height calculations in that argument supply the additional
control. The recognition procedure in step 5 uses neither
auxiliary bases nor a search for ideal heights.

For the usual external interpretation, let $d_i$ be the simple
degrees of $L$ over $E$. The map
$E[L]\to\bigoplus_i\operatorname{Mat}_{d_i}(E)$ is injective
by the faithful regular module and bijective by the sum of squares
in CT-02. The same identities survive extension of scalars.
One can also realize each simple over $F$ itself, by integral
induction CT-05 followed by the descent in
[Fields and modules §3](../FT/fields-modules/README.md#3-realizing-the-irreducibles-over-the-value-field).
The latter uses linear sources, then a nonzero minor of an
intertwiner evaluated on a finite rational grid. With those
realizations the same matrix-algebra isomorphism holds over $F$,
as its rank is unchanged after extension to $E$. Each full
matrix algebra has just its column module as simple type, by
the matrix units. Thus over any field extension of $F$, including
the usual complex numbers for a chosen primitive root, the list
and multiplicities are unchanged. Arithmetic never has to code
all elements of that extension.

## 3. CT-02. Orthogonality and class coefficients

For a group $L$ of order $h$ use the pairing
$$
 [f,k]_L=h^{-1}\sum_{x\in L}f(x)\overline{k(x)}.
$$
The left variable is linear. Each matrix of a group element has
eigenvalues among the $N$th roots by Lagrange projection, so
characters have values in $O$ with
$\bar\chi(x)=\chi(x^{-1})$. Averaging the action on
$\operatorname{Hom}(V_j,V_i)$ projects to the intertwining space.
The trace of the action of $x$ is $\chi_i(x)\chi_j(x^{-1})$.
This proves $[\chi_i,\chi_j]=[i=j]$, using brackets around
a condition for its indicator. The regular character has
multiplicities $d_i$ and $\sum_i d_i^2=h$.

The center of $F[L]$ has basis the class sums, each acting
on $V_i$ by $|C|\chi_i(c)/d_i$. These scalars lie in $F$.
The scalar map on the center is injective by the regular module,
so the class count is at most the simple count. Orthonormality
gives the opposite inequality. The scalar map is therefore an
algebra isomorphism onto $F^{|\operatorname{Irr}L|}$. A unital
algebra map from that product to $F$ selects one coordinate by
the orthogonal idempotents. A candidate from CT-01 step 5 is
thus $(d/d_i)\chi_i$, and its norm forces $d=d_i$. This proves
recognition. No character values need be known when counting
pairs for the test.

Inverting the row identities gives the column identities, in
particular
$$
 \sum_i\chi_i(x)\overline{\chi_i(y)}
   = |C_L(x)|\,[x\text{ is conjugate to }y].
$$
For $z$ in class $T$, the coefficient of $z$ in $K_C K_D$ equals
$$
 \#\{(x,y)\in C\times D:xy=z\}
   =\frac{|C||D|}{h}
       \sum_i\frac{\chi_i(c)\chi_i(d)\overline{\chi_i(z)}}{d_i}.
 \tag{1}
$$
This follows by multiplying the central scalar equations by
$d_i\overline{\chi_i(z)}$ and summing. Equivalently the central
projection onto the $i$th simple type is
$$
 e_i=\frac{d_i}{h}\sum_{x\in L}\overline{\chi_i(x)}\,x .
 \tag{2}
$$
Indeed its trace on each block is $d_i[i=j]$ by orthogonality.

The central scalars are eigenvalues of integral class-sum matrices
on the regular basis. Sums and products of a finite list of
algebraic integers are integral by their companion matrices acting
in distinct tensor positions. Taking a tensor of eigenvectors
exhibits each desired sum or product as an eigenvalue of an
integral matrix. Hence
$\sum_C (|C|\chi_i(c)/d_i)\overline{\chi_i(c)}=h/d_i$
is a rational algebraic integer, so is integral by clearing a
monic polynomial. Thus $d_i\mid h$. In particular the degree
of any ordinary irreducible of odd-order $L$ is odd.

An automorphism fixes as many characters as conjugacy classes by
taking the trace in the irreducible and class-indicator bases.
The inversion permutation similarly counts self-dual characters.
In odd order the only element conjugate to its inverse is 1, as
an odd-order conjugator cannot induce nontrivial inversion on
a cyclic group. Thus the only self-dual simple is principal.

## 4. CT-03. Operation matrices

Each listed operation uses exact finite sums or elimination and
preserves integer multiplicities in the indicated sense.

* Direct sums and tensor products give addition and pointwise
  multiplication. Duality acts by the bar. Twisting by a linear
  character permutes simples, with inverse given by the dual
  twist. External products give all simples of a direct product
  since they have orthonormal rows whose squared degrees sum
  to the group order. For an abelian group every simple is linear
  by scalar endomorphisms.
* Group maps act by composition. Restrictions remain actual.
  Pullback through a surjection preserves irreducibility.
  A representation with character $\chi$ kills $x$ exactly
  when $\chi(x)=\chi(1)$. With eigenvalues $\lambda_i$ this
  equality forces $\sum_i L(\lambda_i-1)=0$ using the positive
  form in CT-06, and then every eigenvalue equals 1.
  Diagonalizability gives the assertion. A virtual character
  alone has no such kernel test.
* For $J\le L$ and a class function on $J$,
  $$
    \operatorname{Ind}_J^L f(x)
      =|J|^{-1}\sum_{t\in L,\ t^{-1}xt\in J} f(t^{-1}xt).
  $$
  One copy of the module per left coset, with $x$ acting from
  the $tJ$ copy to the $uJ=xtJ$ copy by $u^{-1}xt$, proves this
  is actual for actual input. Only fixed cosets contribute.
  The degree multiplies by $[L:J]$. Changing variables proves
  adjunction to restriction. Successive inductions compose, and
  $\operatorname{Ind}((k|_J)f)=k\operatorname{Ind}f$.
  For $P\le L$, grouping the cosets by $P$-orbits gives
  $$
    (\operatorname{Ind}_J^L f)|_P
     =\sum_{t\in P\backslash L/J}
       \operatorname{Ind}_{P\cap tJt^{-1}}^P
             (x\mapsto f(t^{-1}xt)).
  $$
  The stabilizer is exactly $P\cap tJt^{-1}$. The matrix of
  induction in irreducible bases has nonnegative integer entries
  $[\lambda,\chi|_J]_J$ at $(\chi,\lambda)$.
* If $x$ normalizes $J$, averaging $\chi$ over $xJ$ gives the
  trace of $x$ on the $J$-fixed space. This follows by applying
  the averaging projection. The value lies in $O$ even after
  integer linear combination. More generally a centralizing
  involution $t$ gives a virtual character $j\mapsto\chi(tj)$
  of $J$, the difference of the characters on the two
  eigenspaces. Its multiplicities agree modulo two with those
  of $\chi|_J$.

All formulas are compatible with transport along specified table
isomorphisms by substitution. An identification of an abstract
quotient with a concrete subgroup must supply the actual map.

## 5. CT-04. Clifford correspondence and cyclic extensions

Let $K\triangleleft M$ and $\theta\in\operatorname{Irr}K$.
Let $I$ be its stabilizer under conjugation and put
$f_\theta=\operatorname{Ind}_K^M\theta$. Then
$$
 [f_\theta,f_\varphi]_M=[I:K]\,[\varphi\in\theta^M].
 \tag{3}
$$
Indeed restriction is the sum of the $M/K$ translates, and
adjunction gives (3). Equal inductions correspond exactly to
the same orbit. Distinct orbits have disjoint constituents.

For a simple $M$-module restricting with constituent $\theta$,
the $\theta$-isotypic space is simple under $I$. Its translates
over $M/I$ are distinct types whose direct sum is the entire
module. To see this, the sum of simple $K$-summands of a given
type is intrinsic by projection onto each of the other types.
Every $K$-submodule splits across types. The sum over a type orbit
is $M$-invariant, and a proper nonzero $I$-subspace of the
$\theta$-space would have translates giving a proper nonzero
$M$-subspace. Conversely, induction of a simple $I$-module
over $\theta$ is simple by the same decomposition into types,
and the $\theta$-space recovers it. The multiplicities in the
restriction are constant on one orbit.

If a particular simple $K$-submodule $V$ is specified, one can
exhibit a direct sum of translates of **that submodule**. Scan
all $m\in M$, retaining $mV$ if its intersection with the sum
so far is zero. Every rejected translate lies in the sum by
simplicity over $K$. The resulting sum contains the entire
orbit and hence the whole simple $M$-module. The map $v\mapsto mv$
gives the required conjugate representation, and traces add.
This version includes the case of repeated copies of one type.

If $I/K$ is cyclic of order $s$, every irreducible of $K$
fixed by $I$ extends to $I$. For the type $\theta$, choose an
intertwiner $T$ implementing conjugation by a generator lift $x$.
For a representation $\rho$ of that type,
$T^s=c\rho(x^s)$ by scalar endomorphisms. Adjoin a root $b$
of $X^s-c$ in degree at most $s$ and assign $x$ to $T/b$.
The conjugation and power relations define the extension on
$kx^j$ for $0\le j<s$. Its $s$ twists by the linear characters
of $I/K$ are inequivalent by scalarity of intertwiners over $K$.
Equation (3) and reciprocity show these exhaust the possibilities
and the multiplicities are one. The extension is used only to
prove existence. The resulting characters are selected from
the original finite list by restriction.

## 6. CT-05 and CT-06. Integrality, Galois action and estimates

### CT-05. Integral elementary restrictions

An $F$-valued class function is an integral virtual character if
and only if every restriction to $C\times P$ is, with $P$ a
$p$-group and $C$ cyclic of order prime to $p$. Moreover the
inductions of the irreducibles of these elementary subgroups
generate the full integer lattice.

The detailed proof with witnesses is
[Foundations §4](../FT/ordinary-characters/foundations.md#4-elementary-restrictions-suffice).
For clarity about effectivity, the character ring with $O$
coefficients on the irreducible basis has an ideal generated
as an $O$-module by the elementary inductions, by CT-03. It
contains $h1_L$ by inducing cyclic point indicators multiplied
by their cyclic orders and summing with class-size weights.
It thus contains $h$ times the ring. For $h>1$ work modulo
$h$ in a ring of size at most $h^{Nh}$. If the ideal were
proper there, quotient by a maximal proper ideal. The resulting
field map factors through evaluation at some $x\in L$.
Indeed the product of the evaluation kernels vanishes modulo
$h$. Lift a factor for each $x$ and subtract its value at $x$
times $1_L$, preserving its residue and making the product
identically zero. Hence one kernel maps to zero in the field.

In residue characteristic $p$ the $p$-part of $x$ disappears
on eigenvalues. Let $y$ be the remaining part and $P$ a Sylow
$p$-subgroup of $C_L(y)$. Induce from $\langle y\rangle\times P$
the inflated indicator at $y$ scaled by $|\langle y\rangle|$.
The value at $y$ is $|C_L(y)|/|P|$, nonzero modulo $p$,
a contradiction. This proves the ideal equality. Lifting the
modulo-$h$ coefficients uses the displayed multiple $h1_L$.
Taking the coefficient of 1 in the integral power basis in
each irreducible coordinate yields integer generation.
Adjunction proves the restriction test. The group of order 1
is immediate.

### CT-06. Scalar operations and their limits

Every unit $a$ modulo $N$ acts by the explicit substitution
$\zeta\mapsto\zeta^a$. These substitutions permute the list
by CT-01 and preserve degrees and integer multiplicities.
Their sum on $z\in F$ is the rational trace of multiplication
by $z$, since evaluation at all primitive roots diagonalizes
multiplication by the Vandermonde matrix. Thus a value fixed
by every substitution is rational, and if in $O$ it is integral
by the power basis. If the value uses just roots of order
dividing $m\mid N$, it suffices to realize all units modulo $m$.
Every such residue lifts to a unit modulo $N$ by prescribing the
other prime-power components separately.

For sums of squared lengths write
$$
 L(z)=\operatorname{Tr}_{F/\mathbb Q}(z\bar z)/[F:\mathbb Q].
$$
This rational quadratic form is positive definite and
$L(z)\ge1$ for $0\ne z\in O$. Here are the two distinct steps.
In the rational algebra modulo $X^N-1$ multiply a representative
of $z$ by the idempotent for the $\Phi_N$ factor, obtained by
Bézout. Write $a_j$ for the resulting $N$ coefficients. The
geometric sums at the $N$ roots and their inverses give
$[F:\mathbb Q]L(z)=N\sum_j a_j^2$, positive for $z\ne0$.
For nonzero integral $z$ take a rational orthogonal basis $v_i$
for this form. Write $b_i=L(zv_i)/L(v_i)>0$. Orthogonalizing
the vectors $zv_i$ can only decrease their squared lengths,
so $\prod_i b_i\ge\det(M_z)^2\ge1$ for the multiplication
matrix $M_z$. Its determinant is a nonzero integer in the power
basis. The adjoint of $M_z$ is $M_{\bar z}$, whence
$\sum_i b_i=[F:\mathbb Q]L(z)$. Replace any pair $a<1<b$
by $1,ab$. The product stays fixed and the sum decreases.
After at most $[F:\mathbb Q]$ such replacements every entry is
at least 1, proving the bound. This proves rational trace bounds,
with no choice of ordering on a field.

Two precise forms of modular reduction are useful.

1. For a rational prime $\ell$, elements of
   $O_{(\ell)}=\mathbb Z_{(\ell)}[X]/\Phi_N$ are reduced
   coefficientwise in
   $(\mathbb Z/\ell^a)[X]/\Phi_N$, $a\ge1$.
   The ring has $\ell^{a\varphi(N)}$ elements. Its constants
   contain $\mathbb Z/\ell^a$ injectively by monic division.
   It need not be a field. A denominator divisible by $\ell$
   cannot be discarded.
2. If a source uses congruence of algebraic integers in the sense
   that $(z-w)/m$ is integral over $\mathbb Z$, for $m>0$ and
   $z,w\in F$, this too has a direct arithmetic test. Compute the
   monic minimal polynomial of $(z-w)/m$ by the first linear
   dependence of its powers. It is integral exactly when its
   coefficients are integers, by the monic factor argument of
   CT-01. For two virtual characters with that pointwise congruence
   on a group of order $h$ coprime to $m$, their multiplicities
   are congruent modulo $m$. Pair the difference with each
   irreducible and multiply by $h/m$. The result is a rational
   algebraic integer by the tensor argument of CT-02. Thus
   $m$ divides $h$ times the multiplicity difference, as claimed.
   In particular congruent irreducibles coincide for $m>1$.
   This argument does not assume equality of two different
   definitions of an integral lattice.

### Height and enumeration bounds

In ordinary list coordinates all ring operations use power bases
of length $\le N$. The cyclotomic polynomials and structure
constants are obtained by a finite sequence of monic divisions
in increasing divisor order. Every rank, trace, substitution or
minimal polynomial test uses at most the indicated matrix sizes
and finite lists of input coefficients. A concrete rule for
bounding subsequent rational heights is as follows. Given maximum
reduced numerator or denominator $H\ge1$ and a bound $s$ on
dependent rational arithmetic operations along the construction,
iterate $H_{i+1}=2(H_i+1)^2$ from $H_0=H$ for $s$ steps.
Each allowed rational sum, product, difference or quotient
satisfies this estimate. An entry obtained by direct enumeration
includes its enumeration bound in $H$ when first introduced.
An explicit $s$ can always be taken as the count from replacing
each loop by its given maximum length and including both branches
of every finite conditional. This is a primitive recursive bound
for a fixed prescription. The prior rational field construction
has its own height bound as indicated in CT-01.

If a virtual character has squared norm at most $t$, every
coefficient is between $-t$ and $t$, so $(2t+1)^h$ trials suffice
for integral $t\ge0$. If an actual character has degree at most
$t$, $(t+1)^h$ trials suffice by positivity of the degrees.
Without a supplied norm, degree or other bound, arbitrary virtual
coefficients remain integer parameters. For linear constraints
on them use [Integral character lattices §§1–3](Isometries.md).
A numerical bound on the degree alone does not control arbitrary
virtual multiplicities, since the degree map can have a nonzero
integer kernel.

## 7. Unrestricted scalar variables and exceptional arguments

The finite operation rules also suffice for a useful class of
claims whose source quantifies over all complex class functions.
Here is a precise elimination argument. Each unspecified class
function on $L$ has at most $h$ free values, one per conjugacy
class. If the source uses all functions, use $h$ separate values.
For a specified support, set the forbidden coordinates to zero.
The difference matters in a source such as
[the Bender–Glauberman class-function conventions](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/Theory/Character/ClassFunction.lean#L27-L61),
where the type called ClassFunction consists of all functions and
conjugacy invariance has a separate predicate.

Consider finite expressions built from these variables, explicit
$F$-coefficients, the involution, sums, products and linear
operations of CT-03. Allow division by supplied nonzero constants.
One may impose real-linear equations on the variables and a
finite list of polynomial nonvanishing conditions. For an
involutive field extension containing $F$ put $\iota=\zeta^g$,
so $\iota^2=-1$ and $\bar\iota=-\iota$. Every free value is
uniquely $x+\iota y$ with $x,y$ fixed by the involution, by
using the half sum and the difference divided by $2\iota$.
Write $F^+$ for the fixed part of $F$.

The linear constraints, including any conjugates, become linear
equations over $F^+$ after separating real and imaginary parts.
Elimination gives either an inconsistent row or one particular
solution and a basis of homogeneous solutions. This description
persists over every extension by the same pivots. Substitute the
free parameters into a proposed equality to obtain its residual
polynomial $Q$. If the required nonzero expressions are
$P_1,\ldots,P_m$, the equality holds at every admissible point
exactly when
$$
                       Q\prod_{i=1}^m P_i=0
 \tag{4}
$$
as a polynomial. For complex-valued nonvanishing conditions use
the same complex polynomials. Zero at a point is ordinary field
zero. If the product in (4) is nonzero of total degree at most
$D_1$, there is a nonzero value on the rational grid
$\{0,\ldots,D_1\}$ in each free variable. This follows by
successive univariate interpolation. Thus that point already
violates the assertion over $F$, and zero polynomials give
identities over every extension. When only existence subject
to linear equations and nonzero conditions is required, test
the product of the $P_i$ alone for a nonzero value.

For $q$ free real parameters the grid has at most
$(D_1+1)^q$ points. Degree bounds are obtained by assigning
0 to constants, 1 to variables, taking maxima for sums and
adding degrees for products. Conjugation does not increase
degree. If a division by a variable occurs, the denominators
must be recorded among the nonzero hypotheses and cleared
before (4). The case of no parameters is a single evaluation.
For an ordinary linear or sesquilinear identity one can instead
check the basis vectors or pairs of basis vectors.

For an example of the boundary, a root of $X^2-2$ need
not lie in the chosen $F$ when $g=1$, although such a root
exists in an algebraic extension. Equation (4) concerns
universal identities on the indicated domain. Arbitrary
existential polynomial equalities require an extra argument. Likewise $L(z)\ge1$
does not assert $z\bar z\ge1$ at a specified complex embedding.
For a primitive fifth root $\xi$, the nonzero algebraic integer
$1+\xi^2$ can have complex modulus less than 1. Indeed $\xi^2+\xi^{-2}$
and $\xi+\xi^{-1}$ are the two roots of $t^2+t-1=0$, by
summing the fifth roots. One choice of primitive root therefore
gives squared modulus $2+\xi^2+\xi^{-2}=(3-\sqrt5)/2$. Only the rational averaged
inequality is used in CT-06.

## 8. First application, the Feit–Thompson character inputs

The [live call](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrder/OddOrderTheoremUnconditional.lean#L640-L677)
uses [noncoherence on the full induced family](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L573-L578).
Write $M=K\rtimes A$ with $K=M'$ and cyclic $A$ of order $e$.
In the relevant witnessed configuration $M$ is solvable of odd
order, $(e,|K|)=1$, $C_K(a)=B\le K'$ for $a\ne1$ in $A$ and
$B$ is cyclic of prime order $p$. The two axes are $A,B$.

CT-01–04 give a basis of the integer span by choosing one induction
$f_\theta$ per $A$-orbit of nonprincipal irreducibles of $K$.
Indeed (3) makes distinct orbit entries orthogonal and their
norms positive. Each induction vanishes outside $K$. A
nonprincipal linear character $\gamma$ of the nontrivial
solvable $K$ exists by its abelianization. Include $\gamma$
as representative. Since $f_\theta(1)=e\theta(1)$, the exact
degree-zero integer basis consists of
$$
             f_\theta-\theta(1)f_\gamma\quad(\theta\ne\gamma).
$$
There is no division of an unverified lattice relation here.
Over $F$ the corresponding space is all $M$-class functions
supported on $K\setminus\{1\}$ of zero sum over $K$, since
$\operatorname{Ind}_K^M(f|_K)=e f$ on that support. These are
precisely the calculations needed in
[the coherence argument §1](../FT/coherence/README.md).
For a map on the entire space of supported functions,
§7 checks linearity on the indicator basis. Its virtual
character property requires a separate argument, for example
[the direct packet proof](../FT/coherence/dade.md).
CT-05 is available if elementary restrictions are supplied.

Here are the special arguments that give the required character
witnesses, recorded in [Ordinary characters](../FT/ordinary-characters/README.md).

* OC-07–10 prove that $f_\gamma$ is an actual irreducible of
  degree $e$ and identify all induced rows over $A$-fixed
  constituents. The twist differences have squared norm 2 by
  CT-03 and the transporter count. Comparing a difference with
  its translate forces adjacent signed units on a twist cycle.
  The values on the axes and a root change on the prime-order
  factor then give $d-\delta=en$ with $d>1$ odd,
  $\delta\in\{1,-1\}$ and $n\ge2$ even. This supplies
  [the actual constants and bridge data](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIIIVCoherentCrossedRowData.lean#L143-L208).
* OC-11–12 prove the common signed ambient array from the
  mixed transporter property and perfection. The proof
  separates the composite axis into blocks by character
  order. The coprime-axis odd sum follows by CT-06, without
  transitivity of root substitutions on all characters of a
  composite cyclic group.
* OC-13–15 establish the equal-degree pair and the
  [four-function support](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIINonfrobeniusCrossedColumnData.lean#L627-L651)
  on the opposite Type II witness. In those paragraphs the two
  axes are reversed. A separate weight count on an elementary
  quotient is essential to the existence of the moving
  character. CT-04 then gives the required induction and
  orthogonality. CT-03 gives vanishing on cosets filled by a
  conjugacy orbit.

The local configuration and required support geometry are
additional inputs. The [linked noncoherence argument](../FT/Noncoherence.md)
and [local analysis](../FT/local-analysis/README.md) specify their
scope. The character transfer theorem alone does not assert
their existence.

## 9. Non-FT application, character bounds for dihedral Sylows

We use the exact local notation of
[Hypothesis 1.1 and the additional inverted subgroups](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderGlauberman/Defs.lean#L66-L131)
and [its notation block](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderGlauberman/Defs.lean#L179-L210).
The group $G$ has a dihedral Sylow 2-subgroup $S$ with cyclic
subgroup $S_0$ of index two, generated by $t_1t_2$ for
involutions $t_1,t_2\in S\setminus S_0$. Let $t$ be the
involution in $S_0$, $H=C_G(t)=US$, $U=O(H)$ the normal
odd-order core. All involutions of $G$ are conjugate.
For each $i=1,2$ the hypothesis supplies a largest odd-order
subgroup $K_i$ of $H$ inverted by $t_i$. Put
$$
 B_i=C_U(t_i),\qquad B=B_1\cap B_2,\qquad
 K=K_1\cap K_2,\qquad A=B_1\cap K_2 .
$$
The existence of the two largest subgroups is part of the source
data. A set of inverted elements need not be a subgroup in an
arbitrary group.

**CT-BG1. Local verification.** The quotient $H/U$ is a
2-group, so $K_i\le U$. Conversely an inverted element of
$U$ generates an inverted odd-order cyclic subgroup, hence
belongs to $K_i$. Thus $K_i$ is exactly the inverted set in
$U$. It is abelian since inversion is a group automorphism
there. The map $v\mapsto v^{-1}v^{t_i}$ on $U$ has image in
$K_i$ and restricts to the bijection $x\mapsto x^{-2}$ on
$K_i$. Equal images mean that the two inputs belong to the
same right coset $B_i x$. Hence $U=B_iK_i$ and
$B_i\cap K_i=1$. As $B_i$ normalizes the inverted set,
$K_i$ is normal in $U$. In particular $K$ is normal abelian,
and $B\cap K=1$. Every $x\in S\setminus S_0$ inverts $K$,
since $t_1t_2$ centralizes it and $x\in t_1S_0$. This proves
the needed data at
[the inversion step](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderGlauberman/TheoremC.lean#L977-L980) and
[the normal abelian step](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderGlauberman/TheoremC.lean#L1094-L1116).
The use of right conjugation $v^{t_i}=t_i^{-1}vt_i$ causes no
inversion ambiguity for an involution.

**CT-BG2. Fixed characters and bounds.** If a reflection
$x\in S\setminus S_0$ fixes $\alpha\in\operatorname{Irr}U$,
then $K\le\ker\alpha$. By CT-04 the constituents of $\alpha|_K$
form one orbit of odd size. Inversion preserves that orbit by
the assumed equality of characters and CT-BG1. An involution
on an odd-sized set has a fixed member. By CT-02 the only
self-dual irreducible of $K$ is the principal character, whose
orbit is a singleton. This proves the precise
[fixed-character conclusion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderGlauberman/TheoremC.lean#L1638-L1646).
If an actual direct sum of translates of a chosen simple
submodule is used, the scan in CT-04 supplies precisely
[that stronger assertion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderGlauberman/TheoremC.lean#L1274-L1294).

Assume $U=A(BK)$ with $[A,BK]=1$ as in the
[degree-bound consumer](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderGlauberman/TheoremC.lean#L7062-L7118).
The condition $A\cap BK=1$ there is harmless. Since $A\le K_2$
is abelian and commutes with $BK$, it acts by scalars.
Consequently $\alpha|_{BK}$ is irreducible, as a $BK$-invariant
subspace is invariant under all of $U$. If $x$ fixes $\alpha$,
then $K$ acts trivially and $\beta=\alpha|_B$ is irreducible
with $\beta(1)=\alpha(1)$. The same conclusion holds directly
when $U=BK$. It gives the restriction used at
[the order-four step](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderGlauberman/TheoremC.lean#L3187-L3205).

If $B'\ne B$, then $B$ has odd order greater than 1. Thus
$2\beta(1)^2\le |B|$. For a nonprincipal character count it and
its distinct dual in the degree sum of squares. For the principal
character use $|B|\ge2$. If $\nu\in\operatorname{Irr}(US_0)$
satisfies $\nu(1)=2\alpha(1)$, this yields exactly
$$
 \nu(1)\le |B|,\qquad \nu(1)^2\le2|B|,\qquad
 |\nu(t)|=\nu(1).
$$
The last assertion holds because the central involution acts by
a scalar with square 1. These values are integers, so the
real-part operations of the source have disappeared.

**CT-BG3. Moving characters.** Assume the source's
[Frobenius kernel condition](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderGlauberman/Defs.lean#L56-L64) on $BK$
with kernel $K$. If $\alpha\in\operatorname{Irr}U$ detects $K$,
then
$$
                         |B|\le\alpha(1).
 \tag{5}
$$
Some constituent $\lambda$ of $\alpha|_K$ is nonprincipal,
and it is linear since $K$ is abelian. Each $b\in B\setminus\{1\}$
is outside $K$ and has $C_K(b)=1$. Thus $k\mapsto k^{-1}k^b$
is bijective on $K$. An invariant $\lambda$ would kill the
image of that map. Hence the $B$-orbit of $\lambda$ has $|B|$
members, all occurring in the restriction. This proves (5)
by CT-03–04. It is the
[Frobenius degree bound](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderGlauberman/TheoremC.lean#L6764-L6772)
used for the minimum of
[four given degrees](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderGlauberman/TheoremC.lean#L8073-L8098).
That use first proves $U\ne BK$ to invoke the conditional
Frobenius hypothesis. The four detections of $K$ and the
inequality $U\ne BK$ are inputs to this application, and are
not inferred from the character bound.

These three deductions work for all the stated dihedral orders.
They do not settle the source case $|S|\ge8$. The remaining
application is different in scope. We prove the entire
[order-four contradiction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderGlauberman/TheoremC.lean#L8107-L8115) directly,
and hence the corresponding branch of
[Theorem C](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderGlauberman/TheoremC.lean#L8302-L8316).

## 10. Exceptional application, the entire case of Sylow order four

**CT-BG4. Theorem.** Under the hypotheses at the start of §9,
suppose $|S|=4$, $B'\ne B$ and
$\gcd(|K|,[G:H])=1$. Then $G$ is not simple.

This argument adapts the [Klein-four character calculation](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/KleinFour.md)
to the exact case in the preceding source. It proves the
contradiction without assuming absence of a strongly embedded
subgroup, odd-order solvability, a classification of smaller
groups or any additional coherent family. In particular the case
$K=1$ will be dealt with inside the argument.

### 10.1. Reduction and columns

Suppose $G$ is simple. Here $S_0$ has order 2 and its generator
$t_1t_2$ is $t$. With $u=t_1$ outside $S_0$ we have $t_2=tu$,
since $S\le C_G(t)$. Thus $S=\langle t,u\rangle$ is elementary
abelian of order four. In particular $G$ is nonabelian and
perfect, and all nonprincipal irreducibles are faithful. As
$t$ centralizes $H$, the two actions on $U$ are the same.
CT-BG1 gives
$$
 B=C_U(u),\qquad
 K=\{v\in U:v^u=v^{-1}\},\qquad U=K\rtimes B,\qquad
 H=U\rtimes S.
$$
In particular $K$ is abelian,
$m=|K|=[U:B]$, and $B\ne1$ by $B'\ne B$. Write $r=[G:H]$,
the number of involutions of $G$. Since $u$ inverts $K$,
CT-BG2 implies that the $u$-fixed irreducibles of $U$ are
exactly the inflations from $B\cong U/K$. Indeed the converse
holds since $u$ centralizes $B$.

For each $\chi\in\operatorname{Irr}G$ put
$d_\chi=\chi(1)$ and $h_\chi=\chi(t)$. For
$\theta\in\operatorname{Irr}U$ set
$$
 q_\theta(\chi)=\frac1{|U|}\sum_{v\in U}
                \chi(tv)\overline{\theta(v)},\qquad
 Y_\theta=\sum_{\chi} q_\theta(\chi)\chi .
$$
The columns $q_\theta$ are integral by CT-03 on the eigenspaces
of $t$, and $q_{\theta^u}=q_\theta$. By column orthogonality
$Y_\theta$ vanishes outside the conjugates of $tU$ and
$$
 Y_\theta(tv)=2(\theta(v)+\theta^u(v)).
$$
In fact $tv$ has 2-part $t$, so all transporters between
members of $tU$ lie in $H$. In the defining sum for $Y_\theta$
the column identity counts transporters of the inverse element.
Counting each transporter with multiplicity gives
$$
 Y_\theta(tv)=\frac1{|U|}\sum_{s\in H}
                       \overline{\theta(s^{-1}v^{-1}s)}.
$$
In the $H=US$ sum, $\overline{\theta(v^{-1})}=\theta(v)$
leaves two copies from $1,t$ and two from $u,tu$. Thus
$$
 q_\theta\cdot d=0,\quad q_\theta\cdot h=4\theta(1),\quad
 q_\theta\cdot q_\psi=2([\theta=\psi]+[\theta^u=\psi]),
 \quad
 h_\chi=\sum_{\theta\in\operatorname{Irr}U}q_\theta(\chi)\theta(1).
 \tag{6}
$$
The first two equalities evaluate $Y_\theta$ at $1,t$, the third
pairs its values on $tU$ with $\psi$, and the last expands the
character difference on the two eigenspaces.

Take one column per $u$-orbit. The columns are orthogonal.
A nonfixed orbit gives two nonzero entries, opposite signs on
rows of equal degrees by $q_\theta\cdot d=0$. A fixed orbit
gives four sign entries, since a lone entry $\pm2$ would violate
that same equality. On each row the sum over these representatives
of $q_\theta(\chi)^2/\|q_\theta\|^2$ is strictly less than 1.
Project the coordinate vector onto the perpendicular columns
and the additional nonzero degree vector $d$. Their squared
projection lengths sum to at most 1 by expanding the squared
length of the residual, and the projection on $d$ is positive.

### 10.2. Squaring the involution class

Write $\tau=8m^2/r$. We claim
$$
              \sum_\chi q_\theta(\chi)\frac{h_\chi^2}{d_\chi}
                   =\tau\,\theta(1)[\theta^u=\theta].
 \tag{7}
$$
The trace of the square of the class sum of involutions on
$\chi$ is $r^2 h_\chi^2/d_\chi$ by CT-02. Taking the same
linear combination of traces with coefficients $q_\theta(\chi)$
amounts to summing $Y_\theta(vw)$ over all ordered pairs of
involutions. For a term to contribute the product must have
2-part an involution. All $r$ possible choices of that 2-part
give equal totals by conjugacy. Fix the 2-part to be $t$.

Each factor inverts the product, so centralizes its involution
part $t$ and lies in $H$. In $H/U$ their two images are
nonidentity with product $t$. Thus they are $u,tu$ in one
order or the other. The involutions with these images are
$ux,tuy$ for $x,y\in K$, by the description of $K$. Each order
gives products $t x^{-1}y$ as $x,y$ run over $K$.
Conversely all these products have 2-part $t$. Using the formula
for $Y_\theta$ and the fact that $u$ permutes $K$, the required
sum of traces is
$$
                8rm\sum_{k\in K}\theta(k).
$$
Since $K\triangleleft U$, its fixed space in a simple module
has dimension either the whole degree or zero. The former case
is exactly $\theta^u=\theta$ by §10.1. Dividing by $r^2$ proves
(7).

On a nonfixed column with signs $1,-1$, (6) gives
$h_1-h_2=4\theta(1)$ and (7) gives $h_1^2=h_2^2$ by equality
of the two degrees. Hence $h_1=2\theta(1)$ and
$h_2=-2\theta(1)$. No other column meets those two rows.
Indeed the strict projection bound permits at most one
additional fixed column, and no additional nonfixed column.
The two copies of the nonfixed orbit already account for all
of $h_i$ in (6), precluding any extra fixed column.

### 10.3. Separating the labels by a congruence

The normalizer $N_G(S)$ acts transitively on the three
involutions of $S$. A conjugator between two may be adjusted
in the centralizer of the target, since it contains both $S$
and its transported Sylow subgroup and these are conjugate
there. The kernel of the action is
$C_G(S)=B\times S$. Its order contains the full 2-part of $G$,
so the image is an odd transitive subgroup of the permutation
group on three letters. It has order 3. Choose $n\in N_G(S)$
carrying $t$ to $u$. The group $B$ is characteristic in
$C_G(S)$ as its set of elements of odd order. Conjugation by
$n$ induces a permutation $\alpha$ of $\operatorname{Irr}B$
of order dividing 3, since $n^3\in B\times S$ acts there by
an inner automorphism.

Consider a row $\chi$ meeting a fixed column. The function
$f(b)=\chi(tb)$ on $B$ has, by §§10.1–2, precisely the
corresponding irreducibles $\theta|_B$ of all the incident
fixed columns as its nonzero coefficients, each with sign
$\pm1$. Call these the labels of the row. By CT-03 on $t,u$,
$\chi(tb)$ and $\chi(ub)$ agree modulo two in integer
multiplicities. The second function is a transport of the first
by $n$. The labels therefore form a union of $\alpha$-orbits.

They form a single orbit. For such an orbit $\mathcal O$, use
(2) to form the central idempotent of $B$
$$
 z_{\mathcal O}=\frac1{|B|}\sum_{b\in B}
               \sum_{\beta\in\mathcal O}
                   \beta(1)\overline{\beta(b)}\,b .
$$
Any two members of $B$ conjugate in $G$ are conjugate by
$N_G(S)$, by the same Sylow adjustment in the target centralizer
as before. The coefficients of $z_{\mathcal O}$ are invariant
under that normalizer. Extend them to the whole corresponding
$G$-classes and put zero elsewhere, obtaining a central element
$z$ of $F[G]$, supported on odd-order indices. Its coefficients
belong to $O_{(2)}$ because $|B|$ is odd.

Put $f_z(b)=\chi(tb z)$ by linear extension. Centrality gives
$f_z=c f$ for a scalar $c\in F$. On the other hand, in evaluating
$f_z(b)$ modulo two, the terms on every nontrivial $S$-orbit
of indices cancel since $S$ centralizes $tb$. The remaining
odd-order indices of $C_G(S)$ are in $B$. Therefore
$$
                  f_z(b)\equiv\chi(tb z_{\mathcal O})\pmod2.
$$
The right side projects $f$ onto its $\mathcal O$-constituents,
by (2) on the two eigenspaces of $t$. Taking inner products
on $B$ preserves the congruence since the denominator is odd.
If the row had a label inside and one outside $\mathcal O$,
the two corresponding coefficient columns of $f,f_z$ would
give a two-by-two determinant congruent to 1 modulo two.
It is exactly zero by proportionality. This contradicts CT-06,
without reducing $c$ itself or assuming that the residue ring
is a field.

A label fixed by $\alpha$ consequently has four rows supported
on its fixed column alone. For a moved label the three columns
in its orbit have the same four rows, with signs in every
position. There are no other incidences there.

### 10.4. Two reciprocal bounds and the moved orbit

The principal label is fixed. Its four rows include the principal
character, and on each such row $h_\chi=q_{1_U}(\chi)=\pm1$
and $\chi(tv)=h_\chi$ for every $v\in U$. For $s\in S\setminus
\{1\}$ the element $sv$ has 2-part an involution, since
$\langle s\rangle U$ has order $2|U|$. Conjugate that part to
$t$ in $G$. Its commuting odd part now lies in $U$, since all
odd-order elements of $H$ lie there. Thus $\chi(sv)=h_\chi$.
The $U$-averaging formula in CT-03 shows that the complement
of the $U$-fixed space has character zero on all three
nonidentity members of $S$. For every nonprincipal row of
the principal column this complement is nonzero by faithfulness
and $U\ne1$. Restricted to $S$ it is therefore a positive
multiple of the regular character by orthogonality. In
particular $d_\chi\ge4$ on those rows.

For every row, the multiplicity on $S$ of any nonprincipal
linear character is $(d_\chi-h_\chi)/4$, since all involutions
are conjugate. Thus $d_\chi\equiv h_\chi\pmod4$. In the
principal column a negative signed degree has magnitude at
least 7. Among the three nonprincipal entries at most two
are negative, since their signed degree sum equals $-1$.
The principal entry is positive of degree 1. Applying (7) gives
$$
                       \tau\ge1-2/7=5/7.
 \tag{8}
$$

This already excludes $m=1$. In that case $U=B$ and
$H=U\times S$, so each involution belongs to a unique Sylow
2-subgroup. Indeed any Sylow containing $t$ centralizes it,
and $H$ has just the one Sylow at 2. If $n_2$ counts the
Sylow 2-subgroups, $r=3n_2$. From (8) we have $r\le56/5$.
The positive odd number $n_2$ is then 1 or 3. The first
contradicts simplicity, the second gives a nontrivial and
hence injective action of $G$ on three objects. This is
impossible since 4 divides $|G|$ and does not divide 6.

Now $m>1$. As $B'\ne B$, choose a nonprincipal linear
character $\beta$ of $B$ by its abelianization and inflate
to $\theta$ on $U$. If its label is fixed by $\alpha$,
its four rows are disjoint from the principal column and
$h_\chi=q_\theta(\chi)$ on them. Every positive signed
degree is at least 5 by $d_\chi\equiv1\pmod4$ on those rows
and perfection of $G$. There are at most three positive
entries by $q_\theta\cdot d=0$. Thus (7) gives
$\tau\le3/5$, contrary to (8).

If the label is moved, its orbit gives three linear labels
and three orthogonal columns $q_1,q_2,q_3$ on the same four
rows. Their pointwise product is a fourth sign column
perpendicular to each of them, since the product of either
other pair sums to zero. The degree vector on these rows is
also perpendicular to all three. Hence all four degrees are
equal to some $d>0$ and the product column has constant
sign $\epsilon$. Each column now sums to zero. On these rows
$h=q_1+q_2+q_3$ by (6). In $q_1\cdot h^2$ only the cross term
from $q_2q_3$ survives, giving $8\epsilon$. Thus (7) gives
$$
                     8\epsilon/d=8m^2/r .
$$
We obtain $\epsilon=1$ and $m^2d=r$, impossible since $m>1$
and $\gcd(m,r)=1$. This completes CT-BG4.

All projection bounds in this proof are rational. The only
modular argument reduces explicit cyclotomic coefficients
with odd denominators. The subgroup and character labels,
class sums, signs, permutations and coefficients in (6)–(8)
are given by CT-01–06 or finite table operations. The
special work is the involution product count, the orbit
idempotent extension and the two uses of the reciprocal
bounds. None of these is inferred from a test on a sample
of groups.

## 11. Coverage, limits and findings

### Inventory

| Item | Uniform material and dependencies | Additional work at the indicated use |
|---|---|---|
| CT-01 | Existential maxima, regular modules and cyclotomic bases, with explicit [bounded fields](Fields.md) as an alternative | The ordinary calculation must use one common order multiple. For a new family of sections the needed labels must be accounted for. |
| CT-02 | CT-01 simple modules, class sums and rational trace | Equations (1)–(2) alone do not count the products of a specified conjugacy type in a new group. Section 10.2 does so for involutions. |
| CT-03 | CT-01–02 and the positive form in CT-06 | Subgroup, conjugacy, support and quotient identifications have to be checked. The involution columns in §10.1 use the actual centralizer $C_G(t)$. |
| CT-04 | CT-01–03, the finite eigenspace and intertwiner operations | Orbit lengths and stabilizers require proof, as in §§8–9. An extension from an arbitrary noncyclic quotient is not supplied. |
| CT-05 | CT-01–03 and a finite ring calculation | Individual restrictions must already be integral. A support isometry by itself does not imply integrality. |
| CT-06 | Rational power bases of CT-01 and the integral eigenvalue argument of CT-02 | Coefficients with bad denominators must be treated before reduction. A scalar in §10.3 is avoided by a determinant. |
| Section 7 | Real-linear elimination and interpolation | The argument needs polynomial identities with the specified constraints. It does not give a solution to arbitrary polynomial equations. |
| Section 8 | CT-01–06 applied to the induced lattice, ordinary rows and columns | The linked Feit–Thompson proofs contain the special signed-array and weight arguments. The group and packet hypotheses must come from elsewhere. |
| CT-BG1–3 | CT-02–04 with verified local hypotheses in §9 | The four given detecting characters and the Frobenius condition in the large Sylow application are separate premises. |
| CT-BG4 | CT-BG1–2 and CT-01–06 for the column argument | The full order-four branch is proved in §10, including trivial $K$. No assertion is made here for the remaining branches of the classification. |

The six ordinary operations and the scalar-variable rule are
seven reusable arguments. There are three grouped live
applications, the Feit–Thompson character input, the
reflection and Frobenius degree comparisons, and the complete
order-four contradiction. The last is a separate exceptional
argument with its own hypotheses. A grouped application can
serve several source declarations. These counts do not
estimate coverage of unexamined imports.

### Limits and recorded checks

* **CT-F1, unbounded scalars.** A complex coefficient is not in
  general a member of a finite character list. The proof either
  uses its specified coordinate array, eliminates it as in §7,
  or restricts its use to a matrix with integer image coordinates
  proved bounded. Unbounded virtual character coefficients need
  extra input when the conclusion asks for their existence.
* **CT-F2, arithmetic embeddings.** Equality of averaged traces
  does not give equality of character values. CT-02–05 use
  field-valued identities before CT-06 is used for an inequality.
  The lift from character values to actual modules over $F$
  requires the integral descent argument, beyond field
  membership of the values.
* **CT-F3, modular reductions.** The quotient by two may have
  zero divisors. Section 10.3 uses a determinant equal to zero
  in the field and congruent to 1 in the residue ring, which is
  impossible even in that case. There is no choice of a prime
  ideal or cancellation of a nonunit.
* **CT-F4, the local subgroup.** The stronger inverted-subgroup
  condition in the source is retained. If the inverted set
  is not closed, the quotient $U/K\cong B$ in §10.1 is
  unjustified by this proof. See the different, more general
  correspondence in [Klein four §2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/KleinFour.md).
  The order-four argument here separately removes the
  no-strong-embedding hypothesis used there to exclude $m=1$.
* **CT-F5, unsupported transfers.** A chosen nonrational
  embedding, Brauer characters in defining characteristic,
  irreducible projective representations with an unspecified
  factor set, an unbounded search for unknown towers, or a
  fresh induction on reasoning about infinite spaces lie
  outside the stated rules. Each such use needs a separate
  transfer theorem or a direct mathematical replacement.

### Provenance

The arithmetic constructions above use the proofs in
[Ordinary foundations](../FT/ordinary-characters/foundations.md)
and [Fields and modules](../FT/fields-modules/README.md). Their
antecedents are the
[finite-character](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-isigma1/local/finite-characters.md)
and [integral-induction notes](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-isigma1/local/brauer-induction.md).
The non-FT comparison uses [AxiomMath CFSG revision a41915e0](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderGlauberman/TheoremC.lean#L8302-L8316)
as the exact statement and application reference.
Sections 9–10 prove the needed results independently of the
source library. Section 10 is an edited adaptation of the
18 December B3 draft KleinFour.md §§1–5, SHA-256
**437851BB88B883C49BC5B7060D506D23AAECE5CBA0CA823DEF758F87EE9E7617**,
with the witness check and the $m=1$ branch given explicitly.
The [subsequent involution-centralizer application](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/KleinReduction.md)
and [Klein recognition argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/KleinRecognition.md)
use the more general B3 version. The extra closedness assumption
in §10 must not be imported there without proof.

This is a paper argument with author checks, subject to the
stated dependencies. There is no formal verification claim.
No computer enumeration or published result from the cited
source code serves as an axiom.
