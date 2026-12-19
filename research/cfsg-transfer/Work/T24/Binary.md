# One involution centralizer in the two binary polar cases

## B1. The result

Let $G$ be a nonabelian simple table of characteristic two type with connected
commuting involutions. If $C_G(x)$ for one involution $x$ is isomorphic
to the centralizer of a transvection in $K=\mathrm{PSU}_6(2)$ or
$\mathrm{Sp}_8(2)$, then $G\cong K$. The tag-2 tuples are $(1,5,2,1)$
and $(2,4,2,1)$ respectively, with $S=S_*=\{3\}$ and full 3-rank four.
This proof uses [binary.py](binary.py); see the replay record in
[Checks.md](Checks.md).

Write $H=C_G(x)$, $U=O_2(H)$ and $D=x^G$. In both models the transvection
group $X$ has order two, the given centralizer is the whole point
stabilizer and its center is exactly $X$. The identification therefore
sends $x$ to the indicated transvection. For the symplectic case see
[SymplecticSix, S1](SymplecticSix.md). In the unitary case
[UnitaryCentral, C2](UnitaryCentral.md) uses only transitivity of the
residual special unitary group on singular vectors, their spanning and
the trace pairing. These apply equally with the four-dimensional residual
space by [Polar, P2](Polar.md). In either case $U$ is the displayed flag
kernel. If given this subgroup $P$ as $P=N_G(O_2(P))$ instead of a
centralizer, the argument of S1 or C6 with the same four-dimensional
unitary module gives $P=C_G(x)$.

We prove that every member of $D\cap H$ is a transvection under this
chart. Then [Polar, P1–P9](Polar.md) gives the result. The basic
reversal principle is that for $y\in (D\cap H)\setminus\{x\}$ the
**same** group $C=C_G(x,y)$ can also be read with $y$ as the distinguished
transvection and $x$ represented in the chart at $y$. We do not assume
a group element interchanges this pair.

## B2. Six unitary representatives

Let $k=\mathbf F_4$. Work over a hyperbolic basis $e_1,e_2,e_3$
and its dual, with $x=T_{e_1}(1)$. The central odd projective kernel
has no effect on 2-subgroups. The image $E$ of $y-1$ is totally singular
and contained in $e_1^\perp$. Extend $E+\langle e_1\rangle$ to a maximal
singular three-space $L$. With $L$ as first half, a shear has matrix
$\left(\begin{smallmatrix}I&M\\0&I\end{smallmatrix}\right)$
for a hermitian three-by-three $M$. Use $ij$ for the hermitian matrix
with entry 1 in positions $ij,ji$ and zero elsewhere, counting a diagonal
once. The rank of $M$ is $\dim E$.

In a basis starting with $e_1$ up to scalar, the following list suffices.
If $e_1\notin E$ take $22$ at rank one, $23$ at rank two. If $e_1\in E$
use the nonsingular inverse hermitian form of the coefficient on $E$.
If the distinguished line is nonsingular take $11+22$ or $11+23$ at
rank two or three. If it is singular take $12$ or $13+22$ respectively.
These choices follow by splitting a hyperbolic pair through a singular
line or taking a perpendicular complement to a nonsingular one, as in P2.
The case of image the first line is excluded since $y\ne x$. These basis
changes only describe the chart; a full unitary isometry, regardless of
its determinant, transports the special unitary group and its projective
center. Scaling $e_1$ leaves $x$ unchanged since every nonzero scalar in
$k$ has norm one.

Let $S$ be the unitriangular group using these coordinates, namely the
512 hermitian shears extended by the upper unitriangular three-by-three
changes on $L$ with conjugate contragredient on the dual. Thus $|S|=32768$.
The table records $|S_y|$ for $S_y=C_S(y)$ and the numbers of square roots
in $S_y$ of $x,y,xy$. The program computes these **in the chosen groups**
and checks the order column.

| $M$ | Order | $x$ | $y$ | $xy$ |
|---|---:|---:|---:|---:|
| $22$ | 8192 | 96 | 96 | 288 |
| $11+22$ | 8192 | 96 | 288 | 96 |
| $12$ | 16384 | 224 | 416 | 416 |
| $23$ | 1024 | 0 | 32 | 0 |
| $11+23$ | 1024 | 0 | 0 | 32 |
| $13+22$ | 4096 | 32 | 0 | 0 |

Here $S_y$ is Sylow in $C$. To see the upper bound, $C$ preserves the
space $E+\langle e_1\rangle$. When its dimension is two, the flag kernel
has order $2^{12}$: the free two-by-two block from the middle space to
the plane gives $2^8$ choices, and a top right block plus its adjoint
prescribed by this choice gives at most $2^4$ further choices. This is
the block multiplication in C3 with two middle coordinates instead of
one, in an orthonormal middle basis. The unitary middle block has
2-part two by the three singular lines and their stabilizer. The block
on the first plane has odd order when fixing both axes ($22$), or
preserving one nonsingular line of the inverse form ($11+22$). In the
remaining case $12$ it preserves a singular line of that form, giving
2-part at most two. In dimension three the flag kernel has order $512$.
In the cases $23,11+23$ the remaining block preserves the distinguished
line and the unitary two-space, with 2-part at most two. In $13+22$
its action lies in a singular-line stabilizer in a unitary three-space,
of 2-part eight by the flag kernel of [UnitaryFive, U1](UnitaryFive.md)
and [Polar, P4](Polar.md). These give exactly the upper bounds achieved
in the table.

For the computation, right and left entries use $0,1,\omega,\omega^2$
encoded by $0,1,2,3$ and $\omega^2=1+\omega$. The generators in
$\texttt{unitary}$ set one upper triangular parameter, or one hermitian
shear parameter, using the binary basis where appropriate. Their products
with exponents zero or one have the claimed number of distinct matrices;
each belongs to $S$, so this is all of $S$. The test also verifies the
form on the generators. Commuting with $y$ depends only on the upper
unitriangular diagonal block since the shears commute. A square root
of $y$ or $xy$ in $S$ already commutes with $y$ since $x$ is central
in $S$. Roots of $x$ are tested for commutation individually.

All Sylow subgroups of $C$ give the same counts since $x,y$ are central
there. Interchange the $x,y$ columns leaving the order and $xy$ columns
unchanged. Only $22$ and $11+23$ have matches, each with itself.

## B3. The remaining unitary rank-three case

Suppose $y$ has matrix $11+23$. Then $V=O_2(C)$ is the group of all
hermitian shears on $L$, of order $2^9$. In fact the action on $L$
preserves the first line and the hyperbolic plane of the inverse form.
The first scalar is determined by the determinant of the unitary
two-space since a block matrix with upper block $A$ on $L$ has determinant
$\det(A)/\overline{\det(A)}$ and $k^\times$ has order three.
Thus before projectivizing the block group is the full unitary group
on the plane. It acts on its three singular lines as the full symmetric
group, by the elementary two-dimensional matrices over $\mathbf F_2$;
the kernel is the scalar group since fixing three distinct projective
points forces scalar action. Those scalars give exactly the projective
kernel. The quotient has trivial 2-core. This proves the intrinsic
description of $V$, also in the reverse chart.

The groups $U\cap V$ and $U_y\cap V$, where $U_y=O_2(C_G(y))$, have
binary dimension five. In their respective charts these are precisely
the hermitian matrices supported on the first row and column, by the
translation formula. Their intersection has dimension at least one.
It cannot contain $x$ since all noncentral involutions of $U_y$ have
rank-two difference with the distinguished axis isotropic for the inverse
form (the matrix has a nonzero cross term and zero second diagonal),
the excluded $12$ case. Equivalently use the translation formula in
the whole space, choosing the second vector in the parameter direction.

Hence some member of the intersection has a nonzero cross coefficient
with $e_1$. The elementary group $\mathrm{SL}_2(2)$ on the last two
coordinates of $L$ normalizes both groups, being in $C$. Exchange those
coordinates if necessary and take the difference under $e_3\mapsto e_3+e_2$.
This gives a nonzero member $w$ of the intersection with just the
$12,21$ conjugate pair of entries. Now $y+w$ is conjugate to $y$ in
$H$ by adding an appropriate multiple of $e_1$ to $e_3$ on $L$ and
acting conjugate contragrediently on the dual. But $y+w$ is a
noncentral involution of $U_y$, also excluded by $12$. This contradiction
finishes the unitary case.

## B4. Binary symplectic class enumeration

Use the alternating space with Gram matrix $J$ exchanging the two
four-coordinate blocks. A matrix is encoded as $1+uJ$, with $u$ packed
by rows of eight bits. Its product with $1+vJ$ has parameter
$u+v+uJv$. In particular $x$ has parameter $1$ (the first diagonal
matrix unit), and squaring gives $uJu$. Involutions have symmetric $u$
by adjointness, and the identity is included with parameter zero.

The Sylow group in $\texttt{bsylow}$ consists of all symmetric shears
on the first four-space and all upper unitriangular operations on that
space with dual action on the second. The distinct-product count $2^{16}$
is the full size. It is Sylow since the symplectic group is transitive
on hyperbolic bases, whose number has 2-part
$2^{7+5+3+1}$ by choosing vectors and partners successively, and the
displayed subgroup fixes $x$. It follows that **every** $H$-class of
involutions meets this list. A class contains squares in $H$ exactly when
it contains the square of a member of this Sylow group, since every
square root of an involution has order four.

For orbit generation use transvections in the binary directions
$$
               2,4,8,32,64,128,6,10,12,1,3
$$
in little-endian bit numbering. They generate $H$: the first six
generate the symplectic groups on the three remaining hyperbolic planes.
The next three give by conjugation all transvections in sums of two
nonzero vectors from different such planes. They give transitivity on
all nonzero vectors of their direct sum, by successively reducing the
support. Indeed to replace the components $v,w$ on two planes by just
$v'$ on the first, take $v'$ with $B(v,v')=1$ and use the transvection
along $v+v'+w$. Thus every transvection on the residual space is obtained
and they generate by [Classical, §4](../../B7/Classical.md). Finally
$1$ gives $x$ and $3$ gives a transvection in a sum with $e_1$.
Conjugation and $n(a,0)=T_{e_1+a}(1)T_{e_1}(1)T_a(1)$ supply the flag
kernel. Conjugation by $T_v$ takes $u$ to
$$
        u+vw^t+wv^t+(w^tJv)vv^t,\qquad w=uJv .
$$
This is the action used in $\texttt{binclasses}$. On each orbit the
program checks constancy of the label
$(\operatorname{rank}u,\operatorname{rank}(u+e_1e_1^t),j)$, where $j$
is one for zero diagonal vector, two for diagonal vector $e_1$, zero
otherwise. These are only names for the computed orbits. Distinct labels
and the orbit construction, not an assumed classification of symmetric
forms, give the coverage.

There are 16 orbits including the identity and 104960 elements in the
enumerated union, including identity. Their labels and lengths are in
[binary.txt](binary.txt). Number the orbits by lexicographic label from
zero. Orbit 1 is $x$. As $x$ is not a square by [S2](SymplecticSix.md),
only $2,3,8,9,10,11,12$ can occur besides it in $D\cap H$.

## B5. Reversing the binary pairs

For every nonempty subset of the seven possible orbits, add the singleton
$x$ and let $d$ be its indicator on the union of all 16 orbits. For
each proposed orbit $i$ take one $y$ in it. On all $u\in C_H(y)$ with
$u^2=1$ count the 16 possible Boolean patterns
$$
                         d(u),\quad d(xu),\quad d(yu),\quad d(xyu).
$$
Here letters denote group elements; the code uses the packed product
of B4. Reversing the pair must give a proposed orbit of the same size,
since its length in either centralizer chart is $|H|/|C|$. Its counts
must be the same with the middle bits exchanged. This is a **necessary**
test. The code tests all 127 supports and obtains exactly
$$
                 (2),\ (3),\ (9),\ (2,9),\ (3,9).
$$
The empty support is impossible: $x$ is 2-central in $G$. Indeed $S$
Sylow in $H$ contains $U$ and $Z(S)\le U$ since $C_H(U)=U$.
By S2 each member of $U\setminus X$ is a square in $H$, while $x$ is
not a square in $G$. Thus $N_G(S)$ fixes $x$, giving $S$ Sylow in $G$.
By [T28, N1](../T28/Normalizer.md) the class graph is connected, and
it has more than one vertex.

## B6. Removing orbit 9

An orbit-9 member has standard example
$y=e^2+u*d$ on the singular three-space $L$ with basis $e=e_1,u=e_2,d=e_3$,
using the shear notation of S2. Indeed this gives label $(3,2,2)$.
It is the only length-1260 orbit left, so the reverse chart also has
this form. Put $Q=O_2(C)$. In the chart at $x$, $C$ preserves $L$,
the difference image of $y$, and acts on $L$ fixing $e$ and preserving
the two-space $\langle u,d\rangle$ with its alternating coefficient
matrix since it fixes $x$ and $xy$. Thus the quotient by its flag kernel
is the direct product of the two groups $\mathrm{Sp}_2(2)$ on this
two-space and on $L^\perp/L$. Both actions are realized by block matrices,
and neither has a normal 2-subgroup. The kernel is therefore $Q$.
As in [S3, (3)](SymplecticSix.md), now with three outer coordinates and
a two-dimensional middle space, $Q'$ consists of the alternating shears
on $L$. Indeed the same block equation gives three-by-two free parameters;
the commutator matrices are alternating and individual pairs of rows
produce all elementary alternating entries. Thus $A=Q'$ is intrinsic
of binary dimension three.

Each of $U\cap A,U_y\cap A$ has dimension two in the corresponding chart:
these are the cross entries with the first coordinate. A nonzero common
member $w$ has the form $e*(a u+b d)$. Adding it to $y$ gives a conjugate
under $H$, by adding the corresponding multiples of $e$ to $d,u$.
But this gives a member of $U_y\setminus\langle y\rangle$, forbidden
by S2. Thus orbit 9 is absent.

## B7. Removing the mixed products

Orbit 2 consists of the transvections on the other 126 vectors of
$e^\perp$ outside $\langle e\rangle$. Orbit 3 consists of their products
with $x$, by the labels and sizes. Suppose only orbit 3 occurs. Label
its members $xT_v$ by the same directions as in [Polar](Polar.md).
The action of $H$ on the neighbors and their commuting relation coincide
with those on the ordinary directions since $x$ is central in $H$.
Thus P3–P5 apply unchanged to this graph: the intrinsic lines, counts
of common neighbors and the propagation of all directions use only the
local graph and the point stabilizer action. For clarity, the two
opposite involutions in a common-neighbor chart are $zT_v,zT_w$ with
$B(v,w)=1$. They do not commute, and their product has order three.
At the chart point conjugation by a mixed neighbor on other neighbors
is exactly conjugation by its transvection. This verifies (1) of P5.

Normalize an opposite $Y$ as in P5. The pair stabilizer preserves the
singular points of $W$ and hence is contained in
$X\times\mathrm{Sp}(W)$ in the $x$ chart by the flag kernel formula.
It intersects $X$ trivially because $x$ does not commute with $Y$.
But all $xT_v$ with $0\ne v\in W$ belong to it, being common neighbors.
Take a totally isotropic three-space of the six-dimensional alternating
space $W$. Multiplying over its seven nonzero vectors, the transvections
give the identity: they commute and the sum of the seven matrices $vv^t$
is zero by counting each diagonal and off-diagonal entry on a basis.
Thus the seven mixed elements multiply to $x$, a contradiction.
Only orbit 2 survives, establishing the hypotheses of P1.

## B8. Computational boundary

The binary lists have fixed numerical bounds. The orbit loop can never
exceed the $2^{64}$ binary matrices and inspects eleven generators per
visited element. The unitary lists, centralizers, and support tests run
over the indicated fixed finite matrices. The negative checks in the code
alter a unitary generator by deleting the dual correction and propose the
inconsistent support $(2,3)$. No result about a varying table is inferred
from fixed examples alone. The finite facts used in B2 and B4–B5 enter
as computations on the fixed possible charts, by the closed-instance
argument [F1](../../HighRank/transfer/Fixed.md). The arguments applying
them, including conjugating the indicated Sylow subgroups and carrying
the actual $G$-class across a pair, are bounded table operations in
$I\Sigma_1$. The witness from P9 then applies to the original labels.
