# Finite arithmetic foundations for ordinary characters

This appendix to [Ordinary characters](README.md) is an edited
extract of the 18 December 2026 B1 manuscript, characters.md,
SHA-256 `16A2F7CD77C86592950712C7F86BB16A2F5DD47FDCB913119E08EE3CE0D8BB6F`.
The earlier packet references have been removed. The present
version spells out two uniformity checks and distinguishes the
existential construction from optional bounds on field sizes.
The method comes from
[CL-F1–3 and CL-F6](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-isigma1/local/finite-characters.md)
and [CL-R1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-isigma1/local/brauer-induction.md)
in [v2 §27.1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4704-L4785).
We give the argument here with simultaneous block diagonal forms,
and do the ideal calculation entirely in a finite ring. This also
specifies which facts about characteristic zero are used when
applying $I\Sigma_1$.

Fix $n\ge1$. For every group $H$ whose order divides $n$
the following hold with a single field of values
$E=\mathbb Q[\zeta_{4n}]$.

1. The ordinary irreducibles form an orthonormal basis of the
   $E$-valued class functions. Their values lie in
   $O=\mathbb Z[\zeta_{4n}]$. The list is given by a primitive
   recursive test. Degrees and restriction multiplicities, tensor
   products, duals, induction, inflation and their inner products
   are computable by finite sums. The degree of each irreducible
   divides $|H|$.
2. Each change of primitive root permutes the list and preserves
   degrees and integer coefficients. A group automorphism fixes
   as many irreducibles as classes. If $|H|$ is odd, the only
   self-dual irreducible is the principal character.
3. Averaging the Hermitian form over root changes gives a rational
   positive definite form. The averaged squared length of any
   nonzero element of $O$ is at least 1.
4. A class function is an integral virtual character if its
   restrictions to all elementary subgroups are integral virtual
   characters. Here an elementary subgroup is $C\times P$ with
   $P$ a $p$-group and $C$ cyclic of order prime to $p$.

No assumption of solvability enters. Throughout, a matrix or a
list is finite and may have nonstandard length. An integral
virtual character means an integer linear combination of the
listed irreducibles.

## 1. One field for all the required representations

Put $N=4n$. Include the left regular representations of **all**
multiplication tables of orders dividing $n$ that pass the group
laws. There are at most $\sum_{m\mid n}m^{m^2}$ tables to check.
This includes every labeling of a subgroup or quotient encountered
in the argument. It suffices to use a sublist containing all of
them.

Use nonzero commutative unital rational algebras $D$ given by a
finite basis, rational multiplication constants and the unit
vector. Require a factorization of $X^N-1$ into monic linear
factors in $D[X]$. For each regular representation $\rho$
of dimension $m$, require a partition of $m$ into positive
parts and inverse matrices $B,C$ over $D$ for which every
$C\rho(h)B$ is block diagonal with those parts. Maximize the
sum of the numbers of parts.

Here are the existence and induction details.

* One block in every table is possible. Adjoin a root of a monic
  polynomial using the residue algebra and divide off that linear
  factor. Each step has a free power basis over the preceding
  algebra, so the unit remains nonzero. Iterate on the remaining
  degrees $N-1,\ldots,1$. The same construction works over any
  coefficient field given by a finite basis over $\mathbb Q$.
* The existence of a diagram with at least $i$ blocks has an
  existential witness. It consists of the listed data and the
  computation traces of the rational tests. Algebra axioms on
  basis elements suffice by multilinearity. No field test occurs.
  The total dimension bounds $i$. If no maximal attainable
  value existed, existence at threshold $i$ would imply
  existence at $i+1$. Existential induction gives a contradiction
  beyond the bound.
* In the chosen algebra take a proper ideal $J$ of maximum
  rational dimension. Apply the same argument to the existence
  of a basis of length at least $i$ and less than $\dim D$
  closed in its span under multiplication by every algebra basis
  element. The zero ideal starts this search. For $d\notin J$,
  the span of $J+dD$ is an ideal strictly larger than $J$.
  Thus it contains 1 and $d$ is invertible modulo $J$.
  The result $F=D/J$ is a field with a rational basis.

On reduction to $F$ the inverse identities persist. In particular
the designated dimensions of the blocks are unchanged. Over $F$
or any finite extension $L/F$, a proper nonzero invariant subspace
of one block would have a complementary invariant subspace. Start
with a linear projection to the subspace and average its conjugates
over the group. The average has the same image and is the identity
on that image. Its kernel supplies the complement. Their two bases
refine the diagonal forms, contradicting the maximum since $L$
itself has a finite rational basis. Thus each block is simple over
all these fields.

An equivariant endomorphism of a block is scalar. Adjoin an eigenvalue
by the monic construction and proper ideal argument over the field,
and use the invariant eigenspace. Reading a diagonal entry gives the
scalar in the original field. The same proof works over each finite
extension. A nonzero intertwiner of simple modules is an isomorphism
by its kernel and image. Hence isomorphism of two blocks is decidable
by the rank of a linear system. Extension cannot change the absence
of nonzero solutions.

Every finite matrix module over $F$ or such an extension is a
direct sum of listed simple modules. The direct sum of copies of
the regular module indexed by a basis maps onto the module, sending
the identity of each copy to the corresponding basis vector.
Read the images of the simple summands in order. Each nonzero
image is simple. Its intersection with the sum already retained is
either zero or the whole image. Keep it in the former case. This
gives the required decomposition by a bounded traversal. It also
applies to restrictions, tensor products, duals, coset inductions
and inflations. For an invariant subspace one uses any supplied
basis for that subspace.

All extension arguments can use an explicit new field over the old
one. For a monic polynomial of positive degree take its quotient
algebra over the old field and a proper ideal of maximum dimension
over that field. The image of the old field is embedded since its
nonzero elements are units. For a polynomial of degree $s$ a root
therefore costs extension degree at most $s$. To see the adequacy
of the eigenvalue step, over a field an invariant splitting over
any extension gives a nonscalar endomorphism there by projection.
The endomorphisms solve linear equations, so some nonscalar one
already exists over the old field. Its eigenspace after this
one-root step is proper and nonzero. Thus if one wants explicit
dimension bounds, start by splitting $X^N-1$ in a tower of degree
at most $N!$ and make at most the sum $s_0$ of all listed regular
module dimensions many refinements, each of degree at most $n$.
A rational dimension bound is then $N! n^{s_0}$. The existential
argument above does not require such a bound.

An extension degree bound alone does not bound heights. Section 3
removes all the auxiliary tables from the predicate identifying
ordinary characters.

## 2. The value field and the two trace forms

The $N$ roots in $F$ are distinct by the derivative test.
Their group is cyclic. For each prime dividing its order take an
element realizing the maximum corresponding prime-power part of
an order, then power it to obtain that part alone. Their product
has order the least common multiple $m$ of the orders. Every
root solves $X^m=1$, so $N\le m\le N$. Choose a generator
$\zeta$.

Every change $\zeta\mapsto\zeta^a$ with $(a,N)=1$
gives a field automorphism of $E=\mathbb Q[\zeta]$.
For details, take a prime $\ell\nmid N$ and the rational
minimal polynomials $f,h$ of $\zeta,\zeta^\ell$.
Minimal polynomials are obtained by the first linear dependence
of powers and are irreducible by the field property. Monic rational
factors of monic integral polynomials are integral. Indeed clear
the two monic factors to primitive integer polynomials. Their
product is primitive since it stays nonzero modulo every prime.
Comparison of contents forces unit leading coefficients.
If $f,h$ differed, $fh$ would divide $X^N-1$ and $f$
would divide $h(X^\ell)$. Reducing these monic divisions modulo
$\ell$ would give a common nonconstant factor of the reductions
of $f,h$, since $h(X^\ell)\equiv h(X)^\ell$. This contradicts
squarefreeness modulo $\ell$. So $f=h$. Iterate over prime
factors of the representative of $a$ in $[1,N]$.
The inverse residue gives the inverse field map. This iteration
can be over an explicit list of powers of the chosen root. Test
at each step equality of the two first-dependence polynomials in
rational coordinates. Irreducibility of all rational polynomials
does not occur in the induction formula.

All roots of this minimal polynomial have order $N$, since a
root of smaller order would force the polynomial to divide
$X^s-1$ for a smaller $s$. Thus the minimal polynomial is
$\Phi_N$, the product over the primitive roots. Applying this
argument to each divisor of $N$ computes these polynomials by
dividing $X^s-1$ by the factors for proper divisors of $s$
in increasing order. We may use
$$
 E=\mathbb Q[X]/\Phi_N,\qquad O=\mathbb Z[X]/\Phi_N.
$$
In particular $O\cap\mathbb Q=\mathbb Z$ by the power basis.
The bar is the map at exponent $-1$.

For $d=\deg\Phi_N$, multiplication by $z\in E$ has rational
trace $\sum_a\sigma_a(z)$, summing over the $d$ unit residue
classes. Indeed over $F$ evaluate the power basis on the
distinct primitive roots. The resulting Vandermonde matrix
diagonalizes every multiplication matrix. In particular any
element fixed by all $\sigma_a$ equals this rational trace
divided by $d$.

For $E$-valued class functions use the field pairing
$$
  \langle f,h\rangle_H=\frac1{|H|}\sum_{x\in H} f(x)\overline{h(x)}.
$$
For estimates take the rational trace divided by $d$ **after**
this sum. Write $L(z)=\operatorname{Tr}(z\bar z)/d$. The
associated rational scalar product is positive definite. To see
this, multiply a rational polynomial representative of $z$
by the idempotent that is 1 modulo $\Phi_N$ and 0 modulo
$(X^N-1)/\Phi_N$, given by Bézout. Let $a_j$ be the
coefficients after reduction modulo $X^N-1$. The sum of
the products of the values at each root and its inverse over
all $N$ roots is $N\sum_{j<N}a_j^2$ by the geometric sum.
The same sum is $dL(z)$ by the idempotent. It vanishes only
for $z=0$.

For $0\ne z\in O$, in a rational orthogonal basis $e_i$
put $a_i=L(ze_i)/L(e_i)$. The Gram determinant after
orthogonalizing the $ze_i$ gives
$\prod_i a_i\ge\det(M_z)^2\ge1$, where $M_z$ is multiplication
by $z$. Its nonzero determinant is integral in the power basis.
The adjoint is $M_{\bar z}$, so $\sum_i a_i=dL(z)$.
For a pair $0<a<1<b$, replacing $a,b$ by $1,ab$
preserves the product, decreases the sum and decreases the number
of entries different from 1. At the end all entries are at least
1, because the product is at least 1. This proves $L(z)\ge1$.

An equality of field pairings implies equality of the rational
averages. Conversely, in recovering a coordinate of a general
class function one uses the field pairing itself. The rational
form suffices for sums of squared lengths, or for pairings
already known rational. Thus one first proves packet adjunction
by finite counting and uses the field pairing on a basis to recover
coordinates. Rational traces may then be taken for inequalities.

## 3. The ordinary list and finite operations

Take representatives $V_i$ for the distinct blocks of $H$
up to isomorphism, with $d_i=\dim V_i$ and trace $\chi_i$.
Every matrix of a group element is killed by $X^N-1$, with
distinct roots. Its eigenprojectors come from the Lagrange
polynomials for those roots, so its trace is a sum of $d_i$
powers of $\zeta$. The dual trace is $\chi_i(x^{-1})=
\overline{\chi_i(x)}$. The dual of a simple module is simple
by annihilators.

Average the $H$-action on $\operatorname{Hom}(V_j,V_i)$.
This projects to the intertwining maps, of dimension $[i=j]$
by Section 1. Matrix units give the trace of the operator for
$x$ as $\chi_i(x)\chi_j(x^{-1})$. Therefore the field pairing
of $\chi_i,\chi_j$ is $[i=j]$. The trace of the regular
module is $|H|$ at 1 and zero elsewhere. Its multiplicities
are $d_i$, giving $\sum_i d_i^2=|H|$.

A basis of the center of $E[H]$ consists of the class sums
$K_C$, by constancy on conjugacy orbits. On block $V_i$
the sum $K_C$ acts by the scalar $|C|\chi_i(c)/d_i$ for
$c\in C$, by taking its trace. Thus the scalar map from
the center to $E^r$, for $r$ listed characters, is injective
by faithfulness of the regular representation. There are at most
$r$ classes. Orthonormality gives the reverse bound, so the
irreducibles give an $E$-basis of class functions and the
scalar map is an algebra isomorphism. The column formulas follow
by inverting the square matrix of the row orthogonality equations.
In particular $\sum_i\chi_i(x)\chi_i(y^{-1})$ is
$|C_H(x)|$ for conjugate $x,y$ and zero otherwise.

Try $1\le d_0\le |H|$ and functions on the classes with each
value a sum of $d_0$ powers of $\zeta$, requiring the value
at 1 to equal $d_0$. Require field squared norm 1 and test
whether $K_C\mapsto |C|f(c)/d_0$ respects the unit and
multiplication on the class sums. The latter test uses counts
of pairs giving a specified product. A unital algebra map
$E^r\to E$ selects a coordinate by the orthogonal idempotents.
Thus the test gives $f=(d_0/d_i)\chi_i$, and squared norm
1 gives $d_0=d_i$. Conversely every $\chi_i$ passes.
There are at most $|H|N^{|H|^2}$ trials. Delete repeats
in power-basis coordinates. This yields the same list without
the auxiliary field or any search over representation matrices.
The test commutes with root changes, hence these permute the
list. They preserve degrees and signs of signed irreducibles.

For a group automorphism use the trace of its action on class
functions in the indicator and irreducible bases, obtaining
equal numbers of fixed classes and fixed irreducibles.
Inversion also permutes both bases, acting as duality in the
second. For odd $|H|$, if an element is conjugate to its
inverse, a conjugator of odd order would invert its cyclic
group. Such an inversion is trivial, so the element is 1.
Only the principal irreducible is then self-dual. The linear
characters are exactly the irreducibles inflated from the
abelianization, since simple modules of an abelian group have
scalar action.

For the degree divisibility, each central scalar above is an
eigenvalue of an integral matrix in the regular basis.
Character values are sums of eigenvalues of the integral
companion matrix of $X^N-1$. Sums and products of finitely
many such eigenvalues are eigenvalues of the corresponding
sums and products of matrices in distinct tensor positions,
acting on the tensor of their chosen eigenvectors. Hence
$$
 \sum_C (|C|\chi_i(c)/d_i)\,\overline{\chi_i(c)}=|H|/d_i
$$
is a rational root of a monic integral polynomial and is
integral. The tensor construction here can use at most
$|H|(|H|+1)$ factors of dimension at most $N$.

For a subgroup $D\le H$, the induced module has one summand
per left coset. Only fixed cosets contribute to the trace, giving
$$
 (\operatorname{Ind}_D^H f)(x)=
 \frac1{|D|}\sum_{t\in H,\ t^{-1}xt\in D} f(t^{-1}xt).
$$
Changing variables gives adjunction to restriction for the
field pairings, also for arbitrary $E$-valued class functions.
Successive inductions compose by concatenating transversal
choices. The formula also gives
$u\operatorname{Ind} f=\operatorname{Ind}((u|_D)f)$.
Products of characters come from tensor products. Pullback
through a quotient preserves irreducibility since the image
of the acting group is unchanged. All these matrix constructions
have integer multiplicities by Section 1, computed by field
pairing. If $A$ is a subgroup centralized by $x$, the average
of a character on $xA$ is the trace of $x$ on $A$-fixed
vectors, by the projecting average over $A$. Hence the average
belongs to $O$, even for signed or virtual characters.

## 4. Elementary restrictions suffice

Write $h=|H|$. The case $h=1$ is immediate, so suppose
$h>1$. Let $R$ be the integer span of the irreducible list,
with its tensor product multiplication. In $R_O=O^r$ use
this multiplication in irreducible coordinates. Denote by
$I_O$ the $O$-span of the characters induced from irreducibles
of elementary subgroups. The product formula in Section 3 shows
it is an ideal. For $x\in H$ the cyclic group $C=\langle x\rangle$
is elementary by separating its primary part. Its function
$|C|[t=x]$ is an $O$-combination of its linear characters
by the geometric sum. Inducing gives $|C_H(x)|$ times the
indicator of the class of $x$. Multiply by the class size and
sum over class representatives to obtain $h\,1_H\in I_O$.
Thus $hR_O\subseteq I_O$.

Take the finite ring $D=R_O/hR_O$, of order at most
$h^{4nh}$. If the span modulo $h$ were proper, choose a
maximal proper ideal containing it by finite subset search.
The residue is a finite field $k$ of characteristic $p\mid h$.
For each $x\in H$ evaluation modulo $hO$ on $D$ is
well defined. The product of its kernels over all $x$ vanishes
in $D$. Indeed lift one member of each kernel and subtract
its value at the corresponding $x$ times $1_H$. This value
lies in $hO$, so the lift is unchanged modulo $hR_O$.
Their product now vanishes at all $x$ exactly, hence is zero
by the class-function basis. Thus one evaluation kernel maps
to zero in $k$, since otherwise one could multiply a choice
of nonzero images from every kernel. For that $x$ the map
to $k$ is evaluation followed by reduction of constants.
This argument avoids assuming the full evaluation matrix stays
invertible modulo $h$.

Write $x=yv$ for commuting powers with $v$ of $p$-power
order and $y$ of order prime to $p$. In $k$ each
$p$-power root of unity reduces to 1, since
$X^{p^a}-1=(X-1)^{p^a}$. Diagonalizing $x$ shows every
character has equal residues at $x$ and $y$. Put
$C=\langle y\rangle$ and choose $P$ Sylow at $p$
in $C_H(y)$. In $C\times P$ inflate the function
$|C|[t=y]$ on $C$ and induce to $H$. The result is in
$I_O$. Its value at $y$ is $|C_H(y)|/|P|$, because a
conjugate of $y$ in $yP$ must be $y$ by its order.
This integer has nonzero residue in $k$, a contradiction.

It follows that $I_O=R_O$. Projecting the coefficient of 1
in the integral power basis **in each irreducible coordinate**
fixes integer vectors and sends $I_O$ into the integer span
of the same induced characters. Hence each irreducible is in
that integer span. For explicit witnesses the span modulo $h$
can be searched using coefficients reduced modulo $hO$.
Lift the difference, a multiple of $h$, by the displayed
construction of $h\,1_H$ and its products with the basis
characters.

Finally, if every elementary restriction of $f$ is integral
virtual, adjunction gives integer pairings against each inducing
generator. The spanning result gives integer coefficients on
the entire irreducible basis. This proves assertion 4. It is the integral test requested by
the coherence argument. The subgroup restrictions in an application
still have to be verified.

## 5. Induction boundary

The two maxima of Section 1 use existence at an increasing
threshold, with all matrix ranks checked by elimination on
supplied arrays. Neither maximality nor simplicity over every
finite extension occurs inside an induction invariant.
Simultaneous choice over all tables above avoids having to
repeatedly collect such maxima along a group descent.

Thereafter the algorithms on $E,O$ use power bases of
length at most $4n$. The character tests, rational trace
forms, class multiplication constants, finite ideals and
subgroup restrictions have the stated finite bounds. In the
applications, a family assembled one degree at a time records
the chosen indices and signs in a list. Its claimed identities
are checked in integer irreducible coordinates or in power
bases. An induction records existence of the partial list and
the rational computation traces through the specified degree.
In particular these arguments quantify over no arbitrary map on
an infinite space of class functions. Equalities for linear maps
used on a whole support are established on the finite indicator
or character bases, or directly by the sum formulas.
