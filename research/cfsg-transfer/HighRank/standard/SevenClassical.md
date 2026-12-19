# The fixed alternating subgroup on seven letters

## 1. Statement and dimension tests

Suppose an automorphism $\tau$ of order two of a nonabelian
simple group $J$ has fixed subgroup $F$ with a normal
$A\cong A_7$, and $A$ maps to the pure alternating factor of
$$
  F/O(F)\cong
   \begin{cases}
      A_7\text{ or }S_7&(\tau\text{ outer}),\\
      \langle\bar\tau\rangle\times A_7
         \text{ or }\langle\bar\tau\rangle\times S_7
                                       &(\tau\text{ inner}).
   \end{cases}                                                 \tag{1}
$$
For inner $\tau$ we identify it with the inducing element.
Suppose $\tau$ is conjugate in $\operatorname{Aut}(J)$ to
$\tau a$ for a nonidentity involution $a\in A$.

**Theorem SC.** No alternating or classical simple group $J$
satisfies these conditions.

The perfect residual and order observations of
[NineClassical §1](NineClassical.md) now give
$$
     F^{(\infty)}=A,\quad |F|_2\le32,\quad |O_2(F)|\le2,
       \qquad |A|_p\le p^2\ (p\text{ odd}).                     \tag{2}
$$
No faithful projective representation of $A_7$ has degree at
most two in any characteristic. In degree two and characteristic
two an involution centralizer in the projective group is an
elementary abelian group, by the unipotent matrix form. In odd
characteristic, over a field splitting the eigenvalues, it
is contained in the group of diagonal and antidiagonal
projectivities. Every abelian subgroup containing an element
of order three there is cyclic: the antidiagonal elements
invert the diagonal ones and have order two. But a double
in $A_7$ centralizes the product of the regular four on its
support and the cyclic three on the spare letters. This proves
the bound.

In characteristic two the linear lower bound six for a
symplectic representation and for a unitary representation
over $\mathbf F_4$ follows, as in
[EightClassical §1](EightClassical.md), from the orbit of
a primitive seventh root. For $A_7$ we need a check on
projective lifting because the odd central kernel might now
be nontrivial. In symplectic similitudes one can normalize
each element by the unique square root of its multiplier,
giving an actual linear representation. In the unitary
case over $\mathbf F_4$ a lift of a seven-cycle has a unique
order-seven representative, by the central kernel of order
dividing three. Its eigenvalues after scalar extension
include a primitive seventh root and are invariant under
$\lambda\mapsto\lambda^{-2}$ by the form equation. A lift
of order seven preserves the form, since its multiplier
has order dividing the base-field order minus one.
This already gives six eigenvalues.

For alternating $J$, order forces degree at least seven.
The argument of [NineClassical §2](NineClassical.md)
excludes an automorphism induced by two or more disjoint
transpositions by the normal $2$-subgroup test. For just
one transposition its product with $a$ cannot have the
same permutation type. We next handle all classical entries.

## 2. The useful matrix bounds

Use the same indexed matrix groups and their automorphisms
as in [NineClassical §2](NineClassical.md). The support
argument with flag quotients and permissible scalar changes
there requires only the degree-three lower bound here. The
larger symplectic degree bound already excludes ambient
symplectic dimension four in characteristic two. In
characteristic two we use the following inequalities.

* A fixed linear group on a block of dimension $n\ge3$
  over a field of size $q$ contains the special linear
  unipotent group of order $q^{n(n-1)/2}$. This exceeds
  $32$ unless $(n,q)=(3,2)$. In the latter case a faithful
  projection of $A$ to $\operatorname{PGL}_3(2)$ is
  impossible by its order $168$. For the field case every
  fixed projectivity is defined over the fixed field
  after normalizing one entry.
* For a fixed hermitian form over the field of order $q^2$
  with $q\ge4$, use the special unitary unipotent group
  of order $q^3$ on a nondegenerate three-space. Explicitly
  take a hyperbolic pair $e,f$ and a perpendicular unit
  vector $b$, with the form linear in its second argument.
  Fix $e$, send $f$ to $f+c b+d e$ and $b$ to
  $b-\bar c e$, where $d+\bar d=-c\bar c$.
  The triangular isometry kernel has $q^2$ choices of $c$
  and $q$ of $d$. For $q=2$ the degree bound six and
  the three-pair upper-right blocks of NineClassical give
  order at least $2^9$.
* For fixed alternating forms use the degree bound six
  and the same symplectic subgroup of order at least $2^9$.
  This includes the alternating quotient arising from a
  nonalternating symmetric form: the other flag sections
  have dimension at most one. For fixed orthogonal spaces
  of the indexed even-characteristic dimensions at least
  eight, the two successive singular point groups of
  NineClassical already suffice.
* A linear unipotent representative $1+N$ of the
  automorphism gives a normal $2$-group in the centralizer
  of order greater than two by the flag calculation of
  [NineClassical §5](NineClassical.md). In the linear
  case at dimension three and rank one this is the full
  three by three upper unitriangular group. In the unitary
  case at dimension three it is the isometry kernel just
  displayed. Higher dimensions and the symmetry exception
  in the orthogonal case are unchanged.

In odd characteristic we must place a sufficiently large
$p$-subgroup in a **perfect** fixed group, because $O(F)$
may have $p$-part. A special linear group of dimension at
least three works by elementary commutation and its
unipotent group of order at least $q^3$. We give the
other small-dimension details next.

## 3. Odd characteristic on the blocks

For a hermitian space of dimension at least three use the
unipotent group on three coordinates from §2 and the opposite
one obtained by exchanging $e,f$. They generate a perfect
group. Indeed the two central parameter groups on the
hyperbolic pair give the upper and lower elementary matrices
with trace-zero parameters. Taking nonzero trace-zero
parameter $s$ and $-s^{-1}$ in the upper-lower-upper product
gives the matrix
$\left(\begin{smallmatrix}0&s\\-s^{-1}&0\end{smallmatrix}\right)$
on this pair, squaring to $-1$ there. It is identity on the
middle coordinate. Thus an element of the generated group
negates $c$ modulo the central parameter of each unipotent
group. The entire central parameter is a commutator image,
since $\bar c c'-\bar c' c$ ranges over the trace-zero line.
Consequently the derived group contains both unipotent
groups by odd characteristic. It has $p$-part at least $q^3$.

For a symplectic space of dimension at least four choose
a hyperbolic pair $e,f$ and a perpendicular symplectic
plane $W$. For $v\in W$, fix $e$, send $f$ to $f+v+ce$
and each $b\in W$ to $b-\omega(b,v)e$, with
$\omega(e,f)=1$. Direct pairing gives an isometry. This
kernel has $q^3$ elements and its commutators on the
central parameter have values $\pm2\omega(v,v')$, filling
the field. The two opposite central parameter groups give
the same negative sign on the first pair by elementary
matrices. The preceding commutator argument again proves
perfectness for the generated group.

For an orthogonal block of dimension $n\ge5$ the index
is at least two by the ternary isotropy argument. The
groups $R_e=\{t_e(z):z\perp e\}$ of
[Orthogonal geometry §1](../balance/OrthogonalGeometry.md)
are defined on every singular line, and the group they
generate is perfect even with only two hyperbolic pairs.
Here are details for this size. Choose a pair $e,f$ and
in its complement a pair $e',f'$, with pairing one in each.
For $z$ perpendicular to both pairs the operator
$t_{e'}(z)$ fixes $e$ and sends $f'$ to
$f'+z-Q(z)e'$. Conjugating $t_e(b f')$ by this isometry
and dividing by the initial operator gives
$$
                       t_e\bigl(b z-b Q(z)e'\bigr)
$$
in the derived group, by the additive parameter rule.
Doing the same with $-z$ gives all $t_e(bz)$ and, with
one choice of $Q(z)\ne0$, all $t_e(b e')$. Such a choice
exists by nondegeneracy and $n\ge5$. Interchanging $e',f'$
gives the remaining direction. This proves the assertion
for every $R_e$. Its order $q^{n-2}\ge q^3$ is too large.

All these perfect groups belong to the appropriate special
or derived groups of the ambient spaces, also for fixed
subfield forms and restriction of scalars. The scalar
projection kernels are prime to the characteristic, so
the bounds persist. For the orthogonal blocks of dimension
three or four we use a different obstruction. A faithful
projective action of $A_7$ by orthogonal similitudes on
such a block would give a faithful projective action in
dimension two over a finite extension.

For dimension three take the conic of singular points,
written over a splitting field as the images of $[u:v]$
under $[u^2:uv:v^2]$. The symmetric-square action of
$\operatorname{PGL}_2$ acts transitively on ordered triples
of distinct conic points by ordinary fractional linear
transformations. A projective similitude fixing such a
triple pointwise is identity. The three vectors are a
basis by the degree-two determinant, have nonzero pairings
in every pair, and the three multipliers on their lines
must be equal by comparing those pairings. For dimension
four write the form as the determinant of a two by two
matrix. The singular points are the rank-one matrices.
The two families of singular projective lines have one
or the other factor fixed in a rank-one product, since
two independent factors in both positions give a
nonsingular sum. The families may be exchanged, but
$A_7$ preserves both by perfectness. Its action on the
two parameter lines is by projectivities, since a
member of the other family identifies that parameter
line linearly with a projective line in the matrix
space. The joint action is faithful: fixing all the
rank-one lines forces a scalar by testing matrix units
and sums in the same row or column. Either dimension
would contradict §1.

## 4. Exhaustion of the matrix possibilities

We specify how to use the preceding tests, to make clear
that a small block discarded here cannot carry the fixed
alternating group.

A nontrivial field part without inverse transpose gives
a fixed basis after norm normalization as in
[NineClassical §3](NineClassical.md). The fixed linear,
symplectic or orthogonal groups are over the fixed field
with the same dimension. For a unitary group the descended
matrix is a nondegenerate bilinear form, symmetric or
alternating. A duality automorphism in a linear group
gives a bilinear form, or a hermitian form for nontrivial
field part. The projective action of $A$ is by similitudes
on the corresponding space. In the nonalternating symmetric
case in characteristic two pass to the alternating quotient
of the invariant hyperplane as in that proof. The lost
flag factors are lines, so $A$ is still faithful projectively
on the quotient. These cases were all tested in §§2–3.

For a linear representative with square scalar in odd
characteristic, use the two eigenspaces or the quadratic
extension model of [NineClassical §4](NineClassical.md).
The perfect $A$ fixes the eigenspaces individually and
in the extension model acts linearly over that extension,
since the relative Galois group has order two. At least
one block carries a faithful projective action of $A$.
On that block the fixed groups tested in §§2–3 occur,
using the dual special linear action for a pair of
totally isotropic blocks. The nonsplit self-adjoint
and skew-adjoint forms are exactly the bilinear and
hermitian forms over the quadratic extension given there.
The final unipotent cases in characteristic two were
handled in §2. This proves SC with the same field and
finite-table bounds as [NineClassical §6](NineClassical.md).
