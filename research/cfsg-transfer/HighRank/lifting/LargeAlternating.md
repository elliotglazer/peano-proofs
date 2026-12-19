# Exact rank-one centralizers at large alternating degree

## 1. Result and catalogue input

Let $G$ be finite nonabelian simple, $H_t=C_G(t)$ for an
involution $t$, $O_t=O(H_t)$ its odd core and $X_t=H_t/O_t$.
Assume
$$
        X_t=\langle\bar t\rangle\times T,\qquad
             A_m\le T\le S_m,\qquad m\ge 2^{32}.              \tag{1}
$$
Assume also that no component of **any** $X_v$ for an
involution $v$ has simple quotient by its center of order
above $m!/2$.

For nonabelian simple sections of proper subgroups assume that
each is alternating, has one of the indexed Lie witnesses, or
has order at most $B$, where $B$ is any specified bound with
$$
                       8 B\le m.                              \tag{2}
$$
One may replace (2) by $B!<\lfloor m/4\rfloor!/2$.
This is precisely a use of a bounded residual list, for
example in [Fixed F8](../transfer/Fixed.md). On a version
with presentation indices one needs an actual common order
bound for them, or the two small-section tests isolated in §3
below. No identification of a presentation is inferred from
its name.

**Theorem.** Under these assumptions $O_t=1$.

The numerical threshold is intentionally coarse. The result
applies before any hypothesis on the action on the odd core
or the number of its Sylow factors. In particular it rules
out the active case at a maximal alternating component in
(1). It does not identify the simple ambient table when the
odd core is trivial.

## 2. Two estimates on a finite simple section

We give the estimates in a more general form. The first
applies to sections, even when elementary abelian subgroups
in the quotient need not lift to abelian groups.

**Matrix estimate.** If $A_h$, $h\ge16$, is a section of
$\operatorname{GL}_d(k)$ for a finite field $k$, then
$$
                             d\ge h/8.                        \tag{3}
$$
Take $\ell=2$ unless the characteristic is two, in which
case take $\ell=3$. At two the even flips on
$\lfloor h/2\rfloor$ disjoint pairs give an elementary
abelian group of rank $\lfloor h/2\rfloor-1$ in $A_h$.
At three use $\lfloor h/3\rfloor$ disjoint cycles. Either
rank is at least $h/4$. A Sylow $\ell$-subgroup of the
preimage surjects onto this elementary group.

Every finite $\ell$-subgroup $P$ of $\operatorname{GL}_d(k)$
is monomial over a finite extension containing all roots of
unity of the exponent of $P$. Indeed split the module into
irreducible summands by averaging and on each use the
faithful image. For a nonabelian image choose a noncentral
element central modulo its center, by the center theorem
for $\ell$-groups. It and the center generate a normal
abelian subgroup. The common weight spaces are permuted
transitively by irreducibility, and there is more than one
since the element is nonscalar. Use induction on the
smaller stabilizer on one space, then transport its
monomial basis to the other spaces. This works since a
choice of two transporters differs at the source by the
stabilizer. The abelian case is simultaneous
diagonalization. These arguments use the finite splitting
and weight facts of [I.3](../../OddOrder/03-characters.tex).

The diagonal kernel of the monomial action is a subgroup of
a product of $d$ cyclic groups. Its elementary abelian
quotients have rank at most $d$, by successively projecting
onto the coordinates and lifting generators. The permutation
quotient has order dividing the $\ell$-part of $d!$, at most
$\ell^d$ by summing the multiples of the successive powers.
Thus the elementary quotient has rank at most $2d$, proving
(3).

**Centralizer estimate.** Suppose a finite group $S$ contains
the group $U$ of matrices
$$
             \begin{pmatrix}
              1&A&C\\0&1&B\\0&0&1
             \end{pmatrix}
$$
over a field of order $q$, with all three free blocks of
size $k$ by $k$ and $4\mid k$. Every automorphism $\alpha$
of $S$ of order dividing two satisfies
$$
                 |C_S(\alpha)|^2\ge q^{k^2/4}/2.              \tag{4}
$$
This includes automorphisms not induced by matrices on these
blocks.

Write $\operatorname{cp}(D)$ for the proportion of commuting
ordered pairs in a finite group $D$. It cannot increase on
passing to a larger group. Indeed if $D\le S$ has index $j$,
then $|C_S(x)|\le j |C_D(x)|$ for any $x\in S$. Sum over $x$,
reverse the restricted count, then apply the same inequality
on $D$ to obtain
$$
 \sum_{x\in S}|C_S(x)|
   \le j\sum_{x\in S}|C_D(x)|
   = j\sum_{y\in D}|C_S(y)|
   \le j^2\sum_{y\in D}|C_D(y)|.
$$
For $U$ the equation for commutation is $AB'=A'B$.
There are at most $q^{k^2/2}$ choices of $A$ of rank below
$k/4$, by factoring each through a space of dimension $k/4$.
For the other choices, given $A,A',B$ the allowed fraction
of $B'$ is at most $q^{-k^2/4}$ by working column by column.
Consequently
$$
           \operatorname{cp}(S)\le\operatorname{cp}(U)
                                 \le 2q^{-k^2/4}.
$$
Let $I$ be the set of elements inverted by $\alpha$.
It contains all $g^{-1}g^\alpha$, so $|I|\ge
|S|/|C_S(\alpha)|$. If $x=ab$ with $a,b\in I$, then
$a^{-1}xa=ba=(x^\alpha)^{-1}$. There are at most $|C_S(x)|$
choices of $a$ and each determines $b$. Therefore
$$
             |I|^2\le\sum_{x\in S}|C_S(x)|
                     =|S|^2\operatorname{cp}(S).
$$
This proves (4).

## 3. The two section tests

For $h\ge m/4$ the following implications suffice.

1. If $S$ has order at most $m!/2$ and $A_h$ is a section
   of $\operatorname{Aut}(S)$, then $S$ is alternating.
2. If $A_m\le S$ and $\alpha$ is an automorphism of $S$ of
   order dividing two with $|C_S(\alpha)|\le2m!$, then $S$
   is alternating.

Here $S$ is any of the nonabelian simple sections in §1.
The bounded rows satisfy both assertions just by
$|\operatorname{Aut}(S)|\le |S|!$. For the Lie rows the
outer group is solvable. The precise matrix inputs are the
automorphism calculations in
[Linear §1](../balance/Linear.md),
[Unitary §§1–3](../balance/Unitary.md),
[Symplectic §§1,5](../balance/Symplectic.md) and
[OrthogonalGeometry](../balance/OrthogonalGeometry.md).
In the classical cases the remaining automorphisms after
semilinear similitudes form a subgroup of a permutation
group on at most three families. Field and scalar quotients
are cyclic or subquotients of multiplicative field groups,
and the isometry quotients in the orthogonal case are
abelian by [B5 Orthogonal §1](../../B5/Orthogonal.md).
In particular all these successive quotients are solvable.
For the exceptional and half rows use
[FullOuter](../outer/FullOuter.md). Thus an $A_h$ section
of the automorphism group is a section of $S$ itself.
Indeed intersect its upper group with $S$. Its image in
$A_h$ is normal with solvable quotient and hence is all of
$A_h$.

The exceptional and half models are sections of matrix
groups of dimension at most 248, by the actual indexed
arrays in [RootMatrices](../outer/RootMatrices.md).
They fail (3) since $h/8\ge m/32$. The classical simple
groups are sections on their natural spaces of dimension
$d$ by [B5 Generators](../../B5/Generators.md) and
[B5 Orthogonal §§1–2](../../B5/Orthogonal.md).
In particular the latter use the quadratic space after
the central-kernel map, rather than the dimension of
the exterior arrays. We get $d\ge m/32$ from (3).

Each of these classical groups contains $U$ of §2 with
$$
                  k=4\lfloor (d-2)/24\rfloor
                         \ \ge\ d/8\ \ge\ m/256 .
$$
For a linear group use any $3k$ coordinates. For a
formed space take $3k$ positive members of a hyperbolic
basis, and act by the corresponding inverse adjoint on
their partners. The Witt index is at least $(d-2)/2$
in the specified models. In the unitary case one may
use just the ground subfield for the matrix entries.
These determinant-one operations belong to the indicated
groups. In the orthogonal case they are products of the
$X_{ij}$ in [B5 Orthogonal §1](../../B5/Orthogonal.md).
The block subgroup survives quotienting by central
scalars, since its intersection with them is trivial.
Equivalently it is inside the perfect linear group on
the chosen positive space, so a central element there
must be scalar on that space.

It now follows from (4) that
$$
                |C_S(\alpha)|>2m!
$$
for **every** $\alpha$ of order dividing two. For an integer
check choose $j$ with $2^j\le m<2^{j+1}$. Then $j\ge32$,
$m/2^{19}\ge 2^{j-19}>j+3$ by induction, while
$m!\le2^{m(j+1)}$. As $k^2/8\ge m^2/2^{19}$ this gives
the stated strict inequality even with the factor two in
(4). The identity automorphism suffices for test 1. This
proves both tests without listing involution classes of
automorphisms.

## 4. The normalizer when an odd core is present

Take $n=4\lfloor m/12\rfloor+4$, $r=m-2n$. Then
$n>r\ge m/4$, and test 1 with the maximality hypothesis
of §1 gives (L) of [Frames](Frames.md). Write $W$ for the
odd group obtained there. Suppose $W\ne1$ and put
$$
                 N=N_G(W),\qquad X=N/O(N).
$$
This is a proper subgroup and quotient by simplicity
of $G$. We have $H_t\le N$ and $O_t\le W\le O(N)$.
Since $C_{O(N)}(t)$ is odd normal in $H_t$ it equals $O_t$.
By odd lifting, writing $t$ for its image in $X$,
$$
       C_X(t)=\langle t\rangle\times T,\qquad
                 ta\sim_X t\quad(a^2=1,\ a\in A_m).          \tag{5}
$$
Indeed the involutions at (1) lift, and all the required
conjugations belong to $N$ by Frames §6.

We claim that $X$ has a normal subgroup $A_m\times A_m$
interchanged by $t$. First $O_2(X)=1$. Otherwise its
$t$-fixed subgroup is nontrivial by parity and lies in
$O_2(C_X(t))=\langle t\rangle$. It follows that $t\in
O_2(X)$, impossible by (5) since the even involutions
generate $A_m$.

We also have $O(X)=1$. Thus the product $L$ of the minimal
normal subgroups of $X$ is a direct product of nonabelian
simple groups with $C_X(L)=1$. Indeed a minimal normal
subgroup is a product of simple groups by taking conjugates
of a minimal normal subgroup inside it, using commutation
of distinct minimal normal subgroups. Neither an abelian
type nor a centralizing further minimal normal subgroup
can occur. The involution $t$ permutes these factors.
Every orbit contributes a nontrivial group to $C_L(t)$,
by parity on a fixed factor of even order and by the
diagonal on a pair. These groups form a direct product.

The normal subgroup $C_L(t)$ of $C_X(t)$ contains $A_m$.
Otherwise it commutes with $A_m$ and is contained in
$\langle t\rangle$, forcing $t\in L$. Then (5) puts all
the even involutions in $L$ and in $C_L(t)$, a contradiction.
Exactly one orbit can supply this $A_m$, since each fixed
direct factor is normal in $C_L(t)$ and any one not
containing $A_m$ commutes with it. A second orbit would
have to contribute precisely $\langle t\rangle$, placing
$t$ in the factor product of that orbit alone. Conjugation
by $X$ preserves the number of nontrivial simple coordinates.
At each element $ta$ of (5) with $a\ne1$, the original
nontrivial coordinates of $t$ remain and a new one is
added, impossible. Consequently there is just one orbit.

If it is a single factor $S$, test 2 with the action of
$t$ shows $S=A_d$ for some $d\ge m$. The action of $t$
on $S$ is a nonidentity permutation involution $\tau$ of
the $d$ letters. For at least three transpositions the
normal even-flip group of the centralizer is a 2-group
of order greater than two. It lies in $O_2(C_L(t))$,
characteristic in $C_L(t)$ and hence normal in $C_X(t)$,
contradicting (5). For one or two transpositions the
perfect alternating subgroup $A_m$ fixes their support
pointwise since the acting group there is solvable.
Thus $\tau a$ has strictly more transpositions than $\tau$
for any nonidentity involution $a\in A_m$. But (5)
conjugates these permutations inside
$X\le\operatorname{Aut}(A_d)=S_d$. This rules out a
single factor.

Only a pair remains. The diagonal is simple and contains
$A_m$ as a normal subgroup by (5), so it equals $A_m$.
This proves the claim.

## 5. Transfer from the actual normalizer

Identify the two factors by $t$. Conjugation on $L$ embeds
$X$ between $A_m\wr C_2$ and $S_m\wr C_2$ with $t$ the
coordinate interchange. There are three possibilities for
the signs on the base. They are both even, equal signs, or
all signs, since the image is a subspace of the binary
plane invariant under interchange.

No conjugate of the original $t$ in $G$ lying in $N$
can have base image in $X$. Indeed any permutation
involution on $m$ letters, including the identity, centralizes
an elementary group of rank at least $\lfloor m/2\rfloor-1$
in $A_m$. Extend its pairs to a maximal set of disjoint
pairs and use the even flips. Thus a base image has in
its centralizer an elementary group of rank at least
$2\lfloor m/2\rfloor-2$. Its centralizer lifts across
$O(N)$ by odd adjustment, and then the elementary group
lifts isomorphically by a Sylow subgroup. This exceeds
$r_2(H_t)\le1+\lfloor m/2\rfloor$. The latter follows from
(1), since an elementary group on $m$ letters has rank at
most the sum of the binary logarithms of its orbit sizes,
and an orbit of size $2^e$ contributes at most $e\le2^e/2$.

All remaining involutions of $X$ have the form
$(a,a^{-1})t$. In the both-even and all-signs cases
they are conjugate to $t$, by changing one coordinate.
In the equal-sign case they form two classes, according to
the parity of $a$. Indeed changing one coordinate by an
even permutation supplies each parity class, and the common
base parity extended by zero on $t$ is a homomorphism.
The second class has exactly the same centralizer order as
the first, since conjugation by an odd permutation in one
coordinate normalizes this equal-sign group and interchanges
the classes.

Conjugacy and centralizer orders at two lift through the
odd kernel $O(N)$. For a homomorphism $\lambda:N\to
\mathbf F_2$, transfer to $G$ evaluated at the original
$t$ receives zero from each two-cycle of cosets. The fixed
cosets for a given $N$-class of $x\in t^G\cap N$ contribute
$$
                       [\,|H_t|/|C_N(x)|\,]\lambda(x)
                      \quad\text{in }\mathbf F_2.             \tag{6}
$$
Indeed count the conjugators to that class and divide by
$|N|$. The coefficient is one at the $N$-class of $t$
and odd at the possible second class by equality of the
centralizer orders at two.

If just one class occurs, take the interchange homomorphism.
If both occur, take the common base parity homomorphism.
In either case (6) sums to one. This contradicts
perfectness of $G$. In particular the argument requires
neither a Sylow subgroup of $G$ inside $N$ nor any exclusion
of odd-permutation fusion before transfer.

We conclude $W=1$. As $O_t\le W$, this proves the theorem.

## 6. Applications and arithmetic

Under the maximum simple order of [Universal](Universal.md)
an alternating component of degree $m$ with rank-one
centralizer in the odd-core quotient has precisely the
needed numerical maximality. If it is normal there, then
[Roots](../standard/Roots.md) eliminates a rank-one
centralizer of order divisible by four in a simple ambient
group. Order at two equal to two makes that centralizer
just $\langle\bar t\rangle$, by central Sylow transfer and
trivial odd core. With the split quotient (1), the above
theorem now gives the stronger conclusion $O_t=1$.
This application does not address a larger 2-rank in the
quotient centralizer, an even cover of $A_m$, a component
permuted by $X_t$, or the bounded-degree exceptions.

The threshold comparisons in §§1–3 are integer calculations
after clearing denominators. One can test $B!<\lfloor
m/4\rfloor!/2$ at a fixed residual bound without taking
any quotient order as a field-size parameter. In the matrix
estimate a section of a $d$-dimensional linear group over
a field of size $q$ uses at most $q^{d^2}$ elements before
projection. The splitting extension for an $\ell$-group
can be taken with degree bounded by its order, using the
order of the field size modulo the group exponent.
The diagonalization proof is induction on that finite
group order. The counting proofs of (3)–(6) use finite
products, matrices, permutations, centralizers and
subgroups with the bounds of [I.1](../../OddOrder/01-arithmetic.tex).
All larger matrix groups used for a Lie witness are on the
given natural parameters or the fixed exceptional arrays,
with the bounds of the model calculations cited above.
All structural arguments on $X$ are on the quotient table
of a proper subgroup. No catalogue hypothesis on $G$ is
used.
