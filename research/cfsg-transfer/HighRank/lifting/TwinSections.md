# Two simple sections in small binary degree

## 1. Scope and conclusion

Let $R$ be an odd classical simple group with matrix
dimension $h$ and parameter $k$ in the following table.
Use the parameter rather than the matrix-field size
in unitary type.

| Family | $k\ge5$ | $k=3$ |
| --- | ---: | ---: |
| Linear or unitary | $h\ge5$ | $h\ge9$ |
| Symplectic | $h\ge6$ | $h\ge10$ |
| Orthogonal | $h\ge9$ | $h\ge17$ |

These include every group chosen in
[MarkedClassical §3](MarkedClassical.md). Write $p$
for the characteristic of the parameter field. Then
$$
 v_p(|R|)\ge9,\qquad
                v_3(|R|)\ge18\quad\text{when }p=3,             \tag{1}
$$
by the orders of [TypeAFactors §2](../outer/TypeAFactors.md).
Also $R$ has a section $\operatorname{PSL}_2(u)$ with
$u=k^2$ at $k\ge5$ and $u=3^4$ at $k=3$, by the same
restriction of scalars as in [MarkedHosts §5](MarkedHosts.md).

**Proposition.** Over any finite field of characteristic
two a section $R$ requires degree at least $125$ except
for $\operatorname{PSp}_6(5)$ and $\operatorname{PSp}_{10}(3)$,
which require at least $62$ and $121$ respectively.
Over $\mathbf F_2$ the last two lower bounds improve to
$124$ and $242$ respectively. In degree at most $248$
over $\mathbf F_2$:

* A section $R_1\times R_2$ for two members of the
  table requires both to be $\operatorname{PSp}_6(5)$
  and degree exactly $248$.
* Even in that case there can be no section
  $R_1\times R_2\times\operatorname{PSp}_4(5)$.

We give the details since neither a quotient of an
arbitrary linear group nor two commuting factors modulo a
soluble kernel can simply be assumed to have faithful
linear actions of the original degree.

## 2. The projective bound

Suppose first that $R$ acts faithfully by projectivities
on a binary space of dimension $n$. Use a central extension
by scalars giving a linear action. Whenever desired, extend
the field to split the odd-order cyclic groups in the proof.
Such an extension is finite by I.3.

**The linear group.** Work first on five coordinates,
or nine if $k=3$, writing $b=4$ or $8$ for their number
minus one. Use the translations $U$ adding multiples
of the first coordinate vector to the last $b$. They
act faithfully in the projective simple group. Their
preimage in the scalar extension is abelian. Indeed the
commutator gives an alternating biadditive form on $U$
invariant under the special linear group on the last
$b$ coordinates. It is zero between different positions
by negating one and a spare position. For the pairing
within one position, replace a vector in a second
position by its sum with a prescribed multiple in the
first, holding the first position fixed. Invariance
and the already zero pairings give zero there too.

The sign on the last $b$ coordinates acts by inversion
on $U$ and trivially on the scalar kernel. In the abelian
preimage the displacement subgroup under this sign maps
isomorphically onto $U$: it surjects by inversion, and
itself is inverted with odd order so meets the scalar
kernel trivially. It is preserved by the special linear
group's preimage, since the sign commutes with that
group modulo scalars. A nonprincipal weight occurs.
All nonprincipal additive weights form one orbit under
this special linear group, using the trace pairing with
the dual space and extension of a vector to a basis.
Thus $n\ge k^b-1>124$.

**The quadratic group.** The conjugation action on
endomorphisms is an ordinary faithful action in degree
$n^2$. Restrict to the additive radical $R_e$ of a line
as in [OrthogonalGeometry §1](../balance/OrthogonalGeometry.md).
It has a nonprincipal weight. The natural derived group
on the residual nonsingular space of dimension $j=h-2$
acts on the weights as on vectors of that space using
the polar form and the field trace. It is transitive
on the nonzero vectors of each norm. For nonzero norm
extend by an isometry of perpendicular complements,
and at zero norm extend by hyperbolic pairs. Correct the
determinant and spinor sign on a spare hyperbolic pair
by reflections of the two norm classes. This is the
calculation of TypeAFactors §2.

For $j\ge8$ every orbit in question has at least $k^{j-2}$
members: prescribe one coordinate of a hyperbolic pair
to be one, choose the residual entries arbitrarily,
and solve the norm equation in the partner coordinate.
This exceeds $124^2$ for $k\ge5$, and for $k=3$ we have
$j\ge15$. When $j=7$ we have $k\ge5$. Write the norm
as $x\cdot y+c z^2$ with $x,y$ triples. Already the
choices $x\ne0$ give $(k^3-1)k^3\ge15500>124^2$
for every norm. Hence $n>124$ here too.

**The unitary group.** Use a Heisenberg
group $U$ with center $Z$ additive of size $k$ and
$V=U/Z$ of dimension $2j$ over the parameter field,
where $j=h-2$. On $V$ the commutator is a nonsingular
alternating form with values in $Z$. Take
[Unitary (1)](../balance/Unitary.md) with commutator
the difference of the two Hermitian pairings. The
residual special unitary group $D$ is
perfect, fixes $Z$ and acts irreducibly on the additive
group $V$. Indeed the diagonal even signs give
projections to individual
coordinates in an orthonormal basis by averaging, since
$h-2\ge3$. Coordinate exchanges with determinant correction
and all norm-one scalars on each coordinate then suffice.
Indeed a generator of the norm-one scalars has order
$k+1$, larger than the unit group of any proper subfield.

Use tildes for preimages in the scalar extension. Then
$\widetilde Z$ is central in $\widetilde U$. For any
$x\in U$ write each $z\in Z$ as a commutator on a
hyperbolic pair perpendicular to $xZ$, possible since
$j\ge2$. Conjugating both lifts by a lift of $x$ changes
them only by scalars, proving the claim. Also the
terminal derived group of $\widetilde D$ centralizes
$\widetilde Z$ by perfectness and central displacement.

On a weight space of $\widetilde Z$ the scalar
commutators of $\widetilde U$ give an alternating
form on the elementary group $V$, with values identified
with the additive prime field via the $p$-th roots of
unity. At least one such form is nonzero since a
commutator mapping nontrivially to $Z$ cannot act as
identity. The form is $D$-invariant, and therefore
nondegenerate by the irreducibility just proved. The
space has dimension at least $k^j$. Indeed the preimage
of a maximal totally isotropic prime-field subspace
acts there by commuting odd-order matrices. A simultaneous
weight has distinct translates under representatives
of the $k^j$ cosets by nondegeneracy. We have
$k^j\ge125$ for $k\ge5$ and $k^j\ge3^7$ at $k=3$.

## 3. Symplectic sections over the prime field

For the symplectic group, apply
[Orders §5](../projective/45-orders.md) to the section
$\operatorname{PSL}_2(k^{h/2})$ obtained by the traced
determinant form of MarkedHosts §5. This already
proves the characteristic-two bounds for arbitrary
sections in this family. We also use the same argument
for the auxiliary group $R_0=\operatorname{PSp}_4(5)$,
requiring degree at least $12$ via $\operatorname{PSL}_2(25)$.

Here is the strengthening needed over $\mathbf F_2$.
A section $\operatorname{PSL}_2(u)$ with $u=125$ or
$243$ requires
$$
                              n\ge u-1 .                      \tag{2}
$$
In an ordinary faithful binary action, the nonprincipal
weights of the translations occurring over a finite
splitting field are closed under the square multipliers
of the torus. They are also closed under doubling in
the additive dual because the matrices are binary and
squaring all coordinates conjugates the weights.
The multiplier two is nonsquare in both fields: it is
nonsquare in the prime field and the extension degree
is odd. Thus every nonprincipal weight occurs.
This proves the bound, also for permutation actions.

Apply the proof of Orders §5 with $n<u-1$. The step
excluding a noncentral abelian normal subgroup uses
just the permutation bound proved above. In the
extraspecial step of that proof, $s^j\le n$ and
$\operatorname{PSL}_2(u)$ embeds in $\operatorname{Sp}_{2j}(s)$
for an odd prime $s$. If $s$ differs from the defining
prime then $2j\ge(u-1)/2$ by the translation estimate,
impossible. For equal primes $u=s^f$, the nonsplit
torus gives $(u+1)/2\le s^j+1$, forcing $j\ge f$
and hence $s^j\ge u$. Thus only the central-kernel
case of Orders §5 remains.

In that case use its abelian Sylow subgroup $P$ lying
over the translations, with the lift $a$ of a generator
of the square multipliers. The calculation there shows
$[P,a]$ covers the translations. It maps isomorphically:
if $x^{-1}x^a$ is central, iteration through the
$(u-1)/2$ powers gives $(x^{-1}x^a)^{(u-1)/2}=1$,
since $a^{(u-1)/2}$ is in the central kernel. This is
coprime to $|P|$. Here $P$ is abelian so every element
of $[P,a]$ has this form. The action on the binary
space is faithful and the first paragraph of the
weight argument now applies to $[P,a]$ and $a$.
This proves (2) without any doubling assumption on
arbitrary characteristic-two fields.

## 4. The least lift of one or several factors

We give the common details of the passage to sections.
For the single-factor assertion use any finite field of
characteristic two. For the product assertions use
$\mathbf F_2$. In a putative counterexample choose a
subgroup $D$ of least order still mapping onto the
assigned product of simple groups and write $K$ for
the kernel. Then $D$ is perfect and $K$ nilpotent.
Indeed the derived group and each normalizer of a
Sylow subgroup of $K$ still map onto the product.
This least-lift property passes to every image of $D$
that still maps onto the same product by the given map.

Take a composition series of the given space over
the original field. Say that a constituent retains
a simple position if the kernel on this constituent
projects trivially there. Any other projection of
the kernel is full by normality, and normal subgroups
of the simple product are subproducts. Every position
is retained at least once. Otherwise each constituent
kernel would project fully on it, and so would their
intersection, by successively taking commutators. The
intersection has an upper unitriangular action, an
impossibility.

On a constituent retaining a list of positions, the
induced group still maps onto this subproduct, with
nilpotent kernel the image of $K$. Indeed the image
of the constituent kernel on the original product is
precisely the complementary subproduct. This same
observation gives the least-lift property for the
subproduct: a proper subgroup mapping onto the
subproduct would have preimage in $D$ mapping onto
the entire original product. Thus for a single factor
we need the bound on an irreducible constituent. For
the product assertions we show that no irreducible
constituent of degree at most $248$ retains two or
more positions. Each subproduct of size at least two
here includes a member of the table, and at most one
auxiliary group $R_0$.

Replace $D$ by the group induced on the chosen irreducible
constituent and $K$ by its new kernel. Its normal
Sylow 2-subgroup in $K$ is trivial, by a nonzero
fixed vector and irreducibility. We may extend the
field to split all odd-order cyclic subgroups and take
an irreducible submodule over the new field without
losing faithfulness. Indeed its kernel fixes a nonzero
vector and hence does so also over the original field
by solving the fixed equations. The original irreducible
space is then fixed pointwise by this normal subgroup.
The same argument allows further such extensions.
Bounds proved over these extensions bound the original
degree. The improvement (2) was already proved for
the original binary action and will be applied over
the original field when counting the separate
constituents.

In what follows let $D_i$ be the terminal derived group
over the $i$-th simple factor, in the inverse image of
that one factor. It is normal in $D$, perfect and
surjective there. Any nontrivial action of $D_i$ has
the corresponding simple quotient as a section. Indeed
if the kernel projected onto that quotient the image
would be solvable and perfect. The product of the $D_i$
is $D$ by the least-lift property.

## 5. Abelian kernels and the single-factor bound

First suppose $D$ has just one position from the table
and degree less than $125$, with the symplectic cases
already handled. Every abelian normal subgroup of $D$
lies in $K$ and is central. For if not, it gives a
transitive permutation action on more than one weight
space by irreducibility. The set of $K$-orbits there
has more than one member, since otherwise a weight
stabilizer maps onto the simple group. This contradicts
the bound of §2 for permutation actions. We will justify
below that the remaining nilpotent kernel is central.
Once it is, central elements act by scalars since their
orders are odd and split. Thus the projective bound of
§2 applies, proving the single-factor assertion.

Next consider a retained product in degree at most
$248$, using the single-factor assertion where needed.
Again if an abelian normal subgroup is noncentral,
take the nontrivial transitive weight action and then
the nontrivial action of $D/K$ on the set of $K$-orbits.
Every nontrivial permutation action of a table group has
degree at least $125$. Indeed after passing to binary
permutation matrices one can remove the constant line,
since action trivial modulo this line would be abelian.
Use the single-factor bound before extending scalars,
including (2).

If any table group acts nontrivially on the set of
$K$-orbits, it is transitive there: all its orbits
have equal size and two would require at least $250$
dimensions. The other factors act trivially there,
since the centralizer of a transitive action acts
semiregularly and each other simple order exceeds
$248$. Moreover each $K$-orbit is a single weight of
multiplicity one, again by dimension. Thus any other
$D_i$ acts diagonally, impossible by perfectness.
If only the auxiliary group acts, the number of
$K$-orbits is at least $12$. The sum of the weight
spaces in each such orbit has dimension at most
$\lfloor248/12\rfloor=20$ and is preserved by a
table $D_i$. A nontrivial action contradicts the
single-factor bound even over the extension field,
where the least possible degree is $62$.

We have therefore reduced in either problem to the
case that all abelian normal subgroups are central.

## 6. The nilpotent kernel and multiplicities

If the nilpotent $K$ is noncentral, a Sylow $s$-subgroup
$P$ of $K$ is noncentral for some odd prime $s$. Its
center is central in $D$. As in Orders §5, the last
lower central term of $P$ not central in $D$ would
itself be abelian if its index were at least two,
since the term two steps further is trivial. Hence $P$
has class two. If $P/Z(P)$ has exponent $s^b$ with
$b>1$, the subgroup generated by $s^{b-1}$-st powers
is abelian, characteristic and noncentral, impossible.
Thus $P/Z(P)$ is elementary abelian. Since $Z(P)$ acts
by scalars, faithfully on our current space, the
commutator form over the prime field is nondegenerate.
Write its dimension as $2j$.

There is a nontrivial action of the given simple product
on $P/Z(P)$ preserving this form. Indeed $K$ acts
trivially there by nilpotence, and if all of $D$ did
so, its action on $P$ would be by central corrections,
hence trivial by perfectness. Every active simple
factor thus embeds in $\operatorname{Sp}_{2j}(s)$,
simultaneously as a product. We have $s^j\le n$ by
the maximal isotropic weight argument of §2, so
$2j\le10$. Any active factor must have defining prime
$s$, by the projective line section of §1 and Orders §5,
since $12>10$. The auxiliary group also has this line
section. For a table group the defining-prime valuation
in (1) compared with $j^2$ in the symplectic group
yields $j\ge3$ if $s\ge5$ and $j\ge5$ at three. Thus
$s^j\ge125$. This is already impossible in the
single-factor problem.

In the product problem two active factors are impossible.
At three their valuations sum to at least $36>5^2$,
and at $s\ge5$ to at least $9+4>3^2$, while $5^4>248$.
For a single active factor, some other $D_i$ centralizes
$P$ by the central-correction argument. If the active
factor is a table group, $P$ acts irreducibly. Indeed
every irreducible $P$-constituent has the same faithful
central character and thus dimension at least $125$.
A group of commuting operators on an irreducible
module in characteristic two has no involution in its
unit group, since an involution would have a nonzero
fixed subspace invariant under the module action. This
excludes the commuting $D_i$.

If only the auxiliary group acts, $s=5$, $j\ge2$,
and every irreducible $P$-constituent has dimension at
least $25$. An irreducible $P$-submodule $A$ and all
its $D$-translates span the space. Because $P$ is
normal, it is a direct sum of at most nine such simple
modules, by adjoining a new translate only when its
intersection with the current sum is zero. The commuting
table $D_i$ acts on each multiplicity space, thus in
degree at most nine over a splitting field. This again
contradicts the single-factor bound. The scalar
endomorphism justification for these multiplicity
spaces is supplied below.

Finally suppose $K$ is central in the product problem.
Then $D_i,D_l$ for $i\ne l$ commute by perfectness and
central displacement. Choose a table $D_i$. Any
irreducible $D_i$-submodule is nontrivial by normality
and irreducibility for $D$, so has dimension at least
$62$ over any of the extension fields. Its translates
under $D$ span, giving at most four such constituents.
The commuting $D_l$ would act in degree at most four
on their multiplicities. Even the auxiliary group
requires degree at least twelve. This contradiction
proves that each irreducible constituent over the
original binary field retains at most one position.
Summing the single-factor bounds proves §1.

Here are details on the multiplicity argument in both
uses. Extend scalars if necessary, retaining an irreducible
faithful submodule for $D$ as in §4. Within that module
choose an irreducible submodule $A$ for the indicated
normal subgroup $P$ or $D_i$. If there is a nonscalar
commuting endomorphism, extend by a root of an irreducible
factor of its characteristic polynomial. A nonzero
proper eigenspace then supplies a smaller submodule.
If the $D$-module also becomes reducible, first replace
it by a smaller irreducible submodule as just explained.
The pair of dimensions decreases lexicographically,
so one can arrange scalar commuting endomorphisms.
All translates then have this same property. Between
two simple summands the space of module maps is zero
or consists of the scalars times one fixed isomorphism,
by the kernel and image test. Choosing identifications
within each isomorphism class puts the full commuting
group in the product of the general linear groups of
those multiplicities. This proves the asserted small
actions. The extensions involve at most $n^2$ degree
reductions, with each new field degree at most $n$ over
the previous one after the initial odd roots of unity.
Thus the finite arithmetic bounds of I.1 and I.3 apply
without any unrestricted algebraic closure.
