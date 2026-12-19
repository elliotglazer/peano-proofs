# Many equal odd classical components

## 1. Range and exact residual input

Let $G$ be nonabelian simple and let $S$ be an odd classical
simple group of **maximum simple quotient order** $m$ on
the components of $X_a=C_G(a)/O(C_G(a))$ at involutions $a$.
Suppose $n$ components over $S$ occur together at $t$.
Use the number of all such components at $t$. Use $q$ for
the odd field parameter and $h$ for the natural dimension.
In unitary type the matrix field has order $q^2$.

Every one of these components has a quasisimple canonical
lift centralizing $O(C_G(t))$ in the following ranges.

| Family | Parameters | Number $n$ sufficient |
|---|---|---|
| Linear or unitary | $h\ge5$ | $7$, or $9$ at $(h,q)=(5,3)$ |
| Symplectic | $h\ge6$ | $7$ |
| Orthogonal | $h\ge9$ | $7$, or $9$ at $q=3$ and $h=9,10$ |
| Linear or unitary | $h=3,4$ and $q\ge5$ | $12$ |
| Symplectic | $h=4$ and $q\ge5$ | $12$ |

Here is the proper-section hypothesis. Every nonabelian
simple section $J$ of a **proper** subgroup is alternating,
an indexed Lie group, or satisfies one of the following
residual tests.

* $|J|<m^n$, or the corresponding failure of a divisibility
  $m^n\mid |J|$.
* $J$ has no section $S^n$.
* No automorphism of order dividing two of $J$ has a
  centralizer containing $n$ components over $S$ after
  division by its odd core.

The last test suffices on its own. These alternatives
should be checked on the actual carrier hypotheses of any
application. A presentation with few generators alone
does not give a bound on $|J|$. For instance a supplied
bound $2^{512}$ suffices directly whenever $m^n>2^{512}$.
There is no assumption about involution fusion in $G$.

We prove the assertions by [SeveralFactors](SeveralFactors.md)
and its two refinements in [SeveralCounts](SeveralCounts.md).
The comparison in the last paragraph of §7 records some
sharper counts when the local tests are easy to check.

## 2. A sectional rank bound

Write $\rho_\ell$ for the largest rank of an elementary
abelian $\ell$-section. Equivalently this is the largest
generator rank of an $\ell$-subgroup, by Sylow lifting and
the Frattini lemma. It is subadditive on an extension by
intersecting and projecting any section.

For the symmetric group on $d$ positions,
$$
                  \rho_\ell(\mathfrak S_d)\le\lfloor d/\ell\rfloor .
                                                               \tag{1}
$$
To see this, proceed by induction on $d$. For an intransitive
$\ell$-group use the product of its orbit actions and the
induction bound for their sectional ranks. A nontrivial
transitive $\ell$-group $P$ has a central element of order
$\ell$ with all orbits of length $\ell$. On the $b=d/\ell$
orbits let $P$ induce $Q$. Its kernel $A$ is an invariant
subspace of the permutation module on $b$ positions over
$\mathbf F_\ell$, by the centralizer of a cycle on its own
positions. Indeed elements of $P$ identify the cyclic
orbits respecting their specified generators. Then
$$
        d(P)\le d(Q)+\dim A/[A,Q]
$$
by projection of the Frattini quotient, with $d(P)$ the
number of generators. If $Q$ moves $s$ of the $b$ positions,
$d(Q)\le s/\ell$ by induction. Filter $A$ by kernels of
successive projections onto the orbit subspaces. Each
successive factor embeds in the corresponding permutation
module, and the dimension of coinvariants is subadditive
over this filtration by projection. A fixed position costs
at most one. For an orbit of size $u>1$, take in its
transitive image a central element $z$ of order $\ell$.
On any invariant subspace $V$ of that orbit module,
$$
            \dim V/[V,Q]\le\dim V/(z-1)V=\dim C_V(z)
                              \le u/\ell .
$$
The last count uses the regular cycles on that orbit.
Thus $d(P)\le s/\ell+(b-s)+s/\ell\le b$, as claimed.

The monomial argument of [TorusRank §1](../lifting/TorusRank.md)
now gives for any finite matrix group of degree $d$ in
characteristic different from $\ell$
$$
                            \rho_\ell\le d+\lfloor d/\ell\rfloor .
                                                               \tag{2}
$$
Indeed an $\ell$-subgroup over a splitting extension has a
diagonal kernel of sectional rank at most $d$ and permutation
quotient as in (1). The estimate applies to all its sections.

For every exceptional or half row of matrix characteristic $u$
and absolute rank $r$ we get
$$
 \ell\ne u \quad\Longrightarrow\quad
 \rho_\ell(J)\le r+\rho_\ell(W)\le
     \begin{cases}
                  20&\ell=2,\\
                  13&\ell\text{ odd},
     \end{cases}                                               \tag{3}
$$
where $W$ is the absolute Weyl group. Use the split extension
of [SmallFields §2](SmallFields.md). Over an extension
of order congruent to one modulo $\ell^b$ with
$b>v_\ell(|W|)$ the flag count is congruent to $|W|$
modulo $\ell^b$. A Sylow $\ell$-subgroup thus lies in the
torus normalizer, and the original group is a section of
this split group before passing to its Sylow subgroup.
The torus contributes at most $r$. At two the integral
reflection action embeds a Sylow subgroup of $W$ into
$\operatorname{GL}_8(3)$ by reduction as in SmallFields,
so (2) gives twelve. At odd primes retain the bound
$v_\ell(|W|)\le5$ from the same paper.

## 3. The upper test on a simple host

For the first three rows of §1,
$$
                      \rho_2(S)\ge4,\qquad \rho_p(S)\ge4,      \tag{4}
$$
where $q=p^f$. For linear and unitary groups use the even
signs on a basis, losing at most the scalar sign and losing
none in odd dimension. In symplectic dimension at least six
use quaternion eights on three perpendicular planes. Their
product has an elementary abelian quotient of rank six by
the three centers, and any scalar kernel lies in these
centers. In an orthogonal basis keep signs with determinant
and spinor sign one. The dimension drops by at most three
including the scalar quotient. At $p$ use the rectangular
shears of size at least two by two in linear groups, the
skew-Hermitian shears on at least two hyperbolic pairs in
unitary groups, the symmetric ones on three in symplectic
groups, and the alternating ones on four in orthogonal
groups. Their dimensions over $\mathbf F_q$ are at least
$4,4,6,6$, respectively. These are the operations of
[SmallFields §3](SmallFields.md), using both matrix-field
coordinates for unitary off-diagonal entries. In the last
two rows of §1 both ranks are at least two. At two use II.1.
At $p$ the only additional calculation needed is in unitary
dimension three. The upper line group maps onto the additive
matrix field by its first off-diagonal entry, since the
remaining norm equation has a trace solution.

The occurrence of $S^n$ as a section of a simple exceptional
host is impossible by (3), using two in odd host
characteristic and $p$ otherwise. The same holds for any
classical host or block of natural degree at most fifteen:
the upper bounds from (2) are $22,20$, against at least
$28$ or $24$ from (4) and its small-rank version. These
comparisons also work for sections of scalar quotients.

On a classical host of degree at least sixteen apply
[TypeAFactors §3](TypeAFactors.md) in odd characteristic
and [EvenFactors §§2–4](EvenFactors.md) in characteristic
two. Up to solvable kernels and quotients the involution
centralizer has at most two natural blocks, with no
nonsolvable permutation factor. A block of degree at least
nine gives just one nonabelian factor. In odd characteristic
this is TypeAFactors §2. In characteristic two the proof
in EvenFactors §2 applies unchanged from degree nine.
There are at least four hyperbolic pairs in a formed block,
including the nonsplit quadratic case whose dimension is
then at least ten. This gives both the third coordinate in
the commutators and a spare hyperbolic pair after matching
two singular lines, for the determinant or index adjustment
there. The lower bound of sixteen for a separate numerical
estimate in EvenFactors is unnecessary here.

The two remaining small blocks have combined degree at most
sixteen. In characteristic two (2) gives at most $21$ at
$p$ and in odd characteristic at most $24$ at two. For the
odd case use the sharper threshold seven from TypeAFactors
§2, so in fact their combined degree is at most twelve and
the bound is $18$. To justify counting across the blocks,
in any section isomorphic to $S^n$ a series coming from the
two block projections has a product of some of the copies
as kernel and the remaining copies as quotient, since a
normal subgroup of a direct product of nonabelian simple
groups is a subproduct. Solvable terms disappear. Thus two
small blocks cannot suffice. If one block is large, it
can supply at most one copy **as a composition factor**
and the small block would need to supply a section $S^{n-1}$.
For this use take the series in the full fixed group,
intersect it with the preimage of the layer modulo the odd
core, and project to its central quotient. The preimage is
normal, so a simple term of the full series remains simple
or disappears. If the layer has other coordinates, take the
normal product of all the $S$-coordinates first. A single
small block has bound twelve at two and ten at $p$, both
strictly below $(n-1)\rho_\ell(S)$ for the relevant prime.

An alternating host of degree at least eight allows at most
two nonabelian factors, on the transposition pairs and on
the unused letters, by [B5 Alternating §1](../../B5/Alternating.md).
Smaller alternating degrees are excluded by order. This
proves test 1.

## 4. Orders and small formed blocks

Use the notation $A_r^\pm(q)$ of TypeAFactors for projective
special linear and unitary groups, $C_r(q)$ for projective
symplectic in **dimension** $r$, and $D_r(q)$ here for either
orthogonal type including odd dimension. In an order estimate
on a nonsimple block take the product of its nonabelian
simple orders. Put
$$
           a(r)=r^2-1,\quad c(r)=r(r+1)/2,\quad o(r)=r(r-1)/2 .
$$
We use
$$
 \begin{array}{lll}
 q^{a(r)}/(2r)<|A_r^\pm(q)|<2q^{a(r)} &
       (r\ge3),\\
 q^{c(r)}/4<|C_r(q)|<q^{c(r)} &
       (r\ge4\text{ even}),\\
 q^{o(r)}/8<|D_r(q)|<2q^{o(r)} &(r\ge5).
 \end{array}                                                    \tag{7}
$$
In odd orthogonal dimension $r\ge5$ the sharper bounds
$q^{o(r)}/3,\ q^{o(r)}/2$ hold. These are the frame counts of
[TypeAFactors §2](TypeAFactors.md) and
[LineBounds §2](LineBounds.md). The product of the factors
$1-q^{-2i}$ exceeds $1-\sum_{i\ge1}3^{-2i}=7/8$ for a finite
list. The extra even orthogonal factor $1\pm q^{-r/2}$ and
central divisor at most four give (7). For $r=2$ and $q\ge5$
use $\mathrm{PSL}_2(q)$ with order $q(q^2-1)/2>q^3/3$,
also the simple quotient of the unitary plane. Simplicity
here follows by the primitive action on the line, using the
normal abelian group of translations in a point stabilizer.
Its conjugates generate by row operations and the group is
perfect by a diagonal multiplier with square different from
one. The usual short argument is that a nontrivial normal
subgroup acts transitively, so in the quotient a point
stabilizer surjects and the normal abelian subgroup and all
its conjugates have the same abelian image.

For completeness the orthogonal bound in dimensions five
and six uses simplicity modulo scalars also there. In each
case the Witt index is at least two. Use the generators
$T_e(z)$ of [FixedGeneration §3](FixedGeneration.md) in
singular directions $e$. For a fixed hyperbolic pair
$e,f$ these add in the parameter $z$ of the perpendicular
residual space. They generate the derived group when all
directions are used. The group is perfect. Indeed for a
nonsingular $z$ change signs on the pair, correcting
spinor sign by a product of two reflections in the
perpendicular complement of $z$ in the residual space.
This space has dimension at least two and represents
both norm classes. The resulting element of $\Omega$
conjugates $T_e(z)$ to its inverse. These parameters span
by an orthogonal basis. The projective action on singular
lines is faithful, as a transformation fixing all these
lines has scalar action on a hyperbolic frame and on the
vectors obtained by adjoining a residual vector and the
compensating partner coefficient. It is primitive by the
two point-stabilizer relations of TypeAFactors §2.
Explicitly a matching of a pair of lines extends by the
hyperbolic basis argument. One reflection in the residual
complement corrects determinant when needed (dimension at
least one even after matching two perpendicular points).
A scaling on a matched hyperbolic pair fixes both lines
and can correct either spinor sign, by using reflections
in the two norm classes of the plane. The perpendicular
and nonperpendicular relations with equality both fail
transitivity, seen on two hyperbolic pairs. The fixed
point stabilizer has the displayed abelian $T_e$-group
normal in it, so the preceding primitive argument applies.

We also use small orthogonal blocks. Ternary gives simple
order $|\mathrm{PSL}_2(q)|$ at $q\ge5$, the split four-space
gives its square when $q\ge5$, and a nonsplit four-space
gives $|\mathrm{PSL}_2(q^2)|$ at all odd $q$. Here are the
maps. In three variables use the determinant on symmetric
two by two matrices, with $g:X\mapsto gXg^{\mathsf T}$.
In four use the ordinary determinant with left and right
special linear groups, or the determinant on Hermitian
matrices with $g:X\mapsto gX\bar g^{\mathsf T}$. In the
last case the determinant is a hyperbolic pair minus a
nonsplit norm. The kernels are the scalar sign, the common
scalar sign, and the scalar sign respectively. For the
Hermitian calculation first fix both diagonal units and
then all off-diagonal parameters. The remaining diagonal
entries $u,u^{-1}$ satisfy $u\bar u=1$ and $u/\bar u=1$.
The symmetric calculation is the same with ordinary
transpose. The images are perfect and lie in $\Omega$ in
the stated ranges. Their orders give precisely $\Omega$
by the paired-vector counts and the determinant and spinor
index four of TypeAFactors §2. In particular the lower
bound $q^6/8$ applies for the four-space unless it is
split at three. No nonsolvable factor of the split
four-space at three is used.

The natural products in TypeAFactors §3 for involutions
give **components** modulo the odd core for every simple
order just counted. Indeed each perfect natural block is
subnormal by its block stabilizer, and its central image
in the ambient projective group has the indicated simple
quotient. A possible permutation of two blocks does not
affect subnormality. In smaller dimensions the proof of
that table uses only the decomposition, trace form and
fixed-basis constructions, which are dimension independent.
The automorphism descriptions at these dimensions are
given in [FixedInvolutions §1](FixedInvolutions.md) and
the four classical papers cited there. For a nonsimple
plane at three discard the block. The scalar and determinant
quotients require no extension of their simple factors
to the entire centralizer.

## 5. Marks

The quaternion eight in $\operatorname{SL}_2(q)$ can be
taken as in [FourAxes §1](FourAxes.md). In a unitary plane
use a trace-zero multiple of an alternating matrix as the
Hermitian form. The same eight works. Repeating these
matrices along an even block gives an eight with central
sign $-I$ on that block. The complement in the following
choices is nonempty, so it remains an eight in the simple
projective group. It lies in the indicated natural perfect
component in the sign centralizer. In particular its
two generators meet the mark hypothesis, even before
forming any larger central cover.

* In $A_h^\pm$, $h\ge5$, take the largest even $r<h$.
  The simple order $\ell$ on this block satisfies
  $\ell^3>m$ by (7), since $r\ge4$, $h\le r+2$ and
  $3a(r)-a(r+2)=2r^2-4r-6$. At $r=4$ the comparison is
  $3^{10}>2\cdot8^3$ and the left ratio increases.
* In $C_h$, $h\ge6$, take $r=h-2$. Here
  $3c(r)-c(r+2)=r^2-r-3\ge9$ and $3^9>4^3$.
* In orthogonal dimension $h\ge9$ take the largest multiple
  $r$ of four strictly less than $h$. A split block of
  this dimension exists, even in minus type, since then
  $r\le h-2$. Use determinant four-spaces and repeat the
  left special linear eight in each. These actions belong
  to the derived orthogonal group by left row generation
  in odd characteristic, since the orthogonal abelianization
  has exponent two. The sign lies in the perfect group on
  this $r$-space. Now $3o(r)-o(r+4)=r^2-5r-6\ge18$,
  and $3^{18}>2\cdot8^3$.
* In the last two rows of §1 take one plane. For $q\ge5$,
  $\ell>q^3/3$ and $m<2q^{15}$. Thus $\ell^8>m$
  by $5^9>2\cdot3^8$.

This gives $c=2$ in (3) of SeveralCounts for the first
three rows, and $c=7$ in the remaining rows.

## 6. Products of simple orders in the fixed group

We verify (5) of SeveralCounts. In the first three rows
we need the product $d=d(S,v)$ to satisfy $d^3>m$,
except in the stated short exceptions where $d^4>m$
suffices. In the last two rows we need $d^5>m$.
We use all the available natural blocks as in §4.
The identity action has $d=m$.

### Linear and unitary dimension at least five

For a split decomposition write $s+t=h$, $s\le t$.
With both blocks usable the lower bound for $d$ is
$q^{s^2+t^2-2}/(4st)$. For $h\ge6$ the cube comparison
follows from
$$
                 3^{h^2/2-5}>2h^6 .
$$
At six this says $3^{13}>2\cdot6^6$, and increasing $h$
by one multiplies the left side by at least $3^6$ and
the right by at most $(7/6)^6$. Half exponents can be
cleared by squaring. At $h=5$, $q\ge5$, use
$3(3+8)-24=9$ and $5^9>2\cdot24^3$. If $s=1$, or $s=2$
and $q=3$ with $h\ge6$, the larger block alone works
by the first inequality of §5 with $t$ in place of $r$.
At $h=5,q=3,s=2$ the three-dimensional block has order
greater than $q^8/2$ because its scalar divisor is one.
Its fourth power suffices.

A quadratic linear block of dimension $h/2$ contributes
more than $q^{h^2/2-2}/h$. The same inequality at
$h\ge6$ applies. A field change, including the Hermitian
fixed group of graph-field type, contributes more than
$q^{a(h)/2}/(2h)$. Here $3^{a(h)/2}>2(2h)^3$ from
$h=5$ onward. An orthogonal or symplectic fixed group in
dimension $h$ contributes more than $q^{o(h)}/8$.
The cube exponent difference is at least
$(h-1)(h-2)/2$, enough from six, by $3^{10}>2\cdot8^3$.
At five use the stronger divisor three of §4.

### Symplectic dimension at least six

For two nondegenerate blocks $s+t=h$ the exponent difference
$3(c(s)+c(t))-c(h)$ is at least $h^2/4+h$.
This exceeds the needed loss since $3^{15}>16^3$.
The omitted plane at $q=3$ is covered by the single
larger block as in §5. In a paired or skew-adjoint case
the linear or unitary block on $r=h/2$ has exponent
difference
$$
                     3a(r)-c(2r)=r^2-r-3 .
$$
For $r\ge4$ use $3^{r^2-r-3}>(2r)^3$, starting at
$r=4$. At $r=3,q=3$ the divisor two suffices as above.
At $r=3,q\ge5$ the actual block order exceeds $q^8/4$ by
$(1-q^{-2})(1-q^{-3})>3/4$ and the scalar divisor at
most three. Now $q^3>4^3$. In the self-adjoint nonsplit
case the symplectic block over the quadratic extension has
exponent difference $3(2c(r))-c(2r)=r^2+2r$ and divisor
at most four before cubing. For a field involution use
$3^{c(h)/2}>4^3$.

### Orthogonal dimension at least nine

Here the two split blocks $s+t=h$, $s\le t$, give
$3(o(s)+o(t))-o(h)\ge h^2/4-h$. When $s\ge4$ and
both usable this gives integer difference at least twelve,
and $3^{12}>2\cdot64^3$. If $s\le3$, use just the larger
block, since $3o(h-3)-o(h)=h^2-10h+18\ge9$ and
$3^9>2\cdot8^3$.

For the split four-space at three giving no factor, use
the complementary block alone. Its difference
$3o(h-4)-o(h)=h^2-13h+30$ is at least eight for $h\ge11$.
At ten the fourth power suffices, since
$4o(6)-o(10)=15$ and $3^{15}>2\cdot8^4$.
At nine use $4o(5)-o(9)=4$ and the sharper odd-dimensional
bounds $d>q^{10}/3$ and $m<q^{36}/2$.

A paired linear or skew-adjoint unitary block on $r=h/2$
has difference $3a(r)-o(2r)=r^2+r-3$, enough from five
with $3^{r^2+r-3}>2(2r)^3$. A self-adjoint extension
block has $3(2o(r))-o(2r)=r^2-2r\ge15$ with divisor at
most eight. The field case uses
$3^{o(h)/2}>2\cdot8^3$.

## 7. The remaining small dimensions

For $q\ge5$ in dimension three of linear or unitary type
every case supplies at least $q^3/3$ in simple order.
For a split or orthogonal case use the plane or ternary
group, respectively. For a proper field change use the
full group over the square-root parameter, of order more
than $q^4/6$. Thus $d^5>m$. In dimension four use
$d>q^6/10$: a split into planes or a split orthogonal
form gives two orders greater than $q^3/3$, a single
ternary linear or unitary block gives more than $q^8/6$,
and a quadratic plane or minus four-space gives more
than $q^6/3$. The symplectic fixed block has order above
$q^{10}/4$, and the field cases give more than
$q^{15/2}/8$. Thus $d^5>m$ by $5^{15}>2\cdot10^5$.

For symplectic dimension four the paired and skew-adjoint
cases have a plane of simple order greater than $q^3/3$.
This lower bound also holds for a split into two planes,
a quadratic symplectic plane, or a field involution
(the last case has order greater than $q^5/4$).
Thus $d^5>m$ by $5^5>3^5$. This completes the tests
of SeveralCounts and the proof of §1.

All thresholds are sufficient. For instance when the
individual order test of §5 holds already with the
cube, the small dimensions need only the actual
sectional-rank and fixed-group tests, without the uniform
twelve. A change of exponent can be checked by the same
integer powers. The searches and extensions are those
of SmallFields and SeveralCounts. Every elementary
abelian rank is bounded by the corresponding table
size. In the auxiliary characteristic changes the
extension degree bound of SmallFields §2 is unchanged.
