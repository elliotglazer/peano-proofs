# A one-block loss under a maximum

## M1. The fixed-component test

Let $S$ be a projective special or derived group of an odd classical
space of dimension $d$ over parameter $q=p^f$. Let $R$ be the simple
quotient of the corresponding group after removing one basic block,
of dimension $a=2$ in A or C, $a=4$ in O. Use a split block in O.
Write $h=d-a$. The ranges here are $d\ge9$ in A, $d\ge10$ in C
and $d\ge17$ in O.

Let $J$ have an indexed nonabelian simple witness, with
$|J|\le |S|$. Let $v$ be an automorphism of order dividing two
with a component over $R$ in $C_J(v)/O_{2'}(C_J(v))$.
For a literal witness require $|R|\nmid |J|$. This follows
from N1.1–2 by the defining valuations except in C at three
and $d=10$. There the required order has divisor $3^{16}\cdot41$,
possible only at index 25 by the T06 ledger. That index is
excluded since its order exceeds $3^{55}>|S|$. Else the minimum is
21 in A, 36 in O, and 16 in C, increasing to 25 in C at three
and to 32 at any higher power of three in C.

**Conclusion.** The host $J$ is of the same family, sign in A
and parameter as $R$. Its dimension $n$ satisfies $h\le n\le d$.
The occurrence is either the full group for the identity or the
natural ordinary block on an $h$-space in a split decomposition,
nondegenerate for forms. The induced identification is semilinear
up to a possible linear dual. Here the sign in A distinguishes the
linear from the unitary family. A quadratic block has the prescribed
quadratic type. As in Normalizer §2 this also specifies the actual
quasisimple lift of the fixed block in a central 2-cover.

For $h\ge9$ in A, $h\ge10$ in C and all the stated O cases
use [T14, Blocks §§1–4](../T14/Blocks.md) and [Fixed D1](Fixed.md).
The possible $D_8$ in $E_8(q)$ has $h=16$ in O and thus
$d=20$. Its order is greater than $q^{240}$, too large
since $|S|<2q^{190}$. The restrictions on the remaining
natural hosts are proved below in M6.

## M2. A of dimensions seven and eight, C of dimension eight

In these small cases a section $R$ has sectional 2-rank at least
six, at least eight except in A of dimension seven, by disjoint
quaternion planes. Use the inner mark test of
[T06, N3](../T06/Numerical.md) on a proper four-space
at three, a proper plane otherwise. This excludes alternating
and even Lie hosts and the projective line. It gives a
quasisimple fixed lift on odd exceptional hosts, whose orders
are divisible by five since $|R|$ is. The odd half group has
no factor five. The abelian-index argument in
[TwoStep R6](TwoStep.md) excludes every other characteristic
for exceptional witnesses. For classical witnesses of another
odd characteristic use the section $\mathrm{PSL}_2(q^3)$
in A or $\mathrm{PSL}_2(q^4)$ in C and the degree and reverse
rank calculation of [Normalizer §6](Normalizer.md), this time
on $R$ itself. Thus we need only consider characteristic $p$.

In a classical host of characteristic $p$, apply the natural
fixed-block calculation of T14 Blocks §§3–4. In dimension eight
the 2-rank estimate there already gives the same input and the
surviving label is not a triality case. For A of dimension seven
we detail the small difference. The ambient linear or formed
degree is at least four by sectional 2-rank, and a quadratic
index starts at seven. These degrees permit the same
automorphism and matrix centralizer calculation, including
the change of identification for triality. A contributing
linear, unitary or symplectic block has degree at least four
and a quadratic block has degree at least six by Blocks (2).
All the surviving groups are simple modulo scalars by
[TypeAFactors §2](../../HighRank/outer/TypeAFactors.md)
and [SeveralTests §4](../../HighRank/outer/SeveralTests.md).

A quadratic six-space over parameter $p^b$ would require
$6b=21f$ by the defining part. Its simple order is greater
than $p^{15b}/8=q^{105/2}/8>2q^{48}$ by SeveralTests (7),
impossible. In the other cases the Sylow $p$-center gives
the parameter $q$, as in Blocks §4. The exponent 21 is
neither a square nor a product of consecutive integers.
Thus the block is in A of dimension seven and its sign
agrees by the scalar comparison in Blocks §4. All
identifications of the surviving A and C groups are natural
by [FixedInvolutions §1](../../HighRank/outer/FixedInvolutions.md).

## M3. The small exceptional order products

At a remaining exceptional host use parameter $w=p^b$.
The absolute $G_2$ case is already excluded by the 2-rank
bound $2+2=4$ from the torus and Weyl calculation of
[Fixed D2](Fixed.md), since the Weyl order is twelve.
For $E_7,E_8$ use Fixed D3–D5. Those arguments use only
the Sylow center of $R$ and the rank-one exclusion for
the comparison of the positive counts. The A counts
are 21 and 28, and C gives 16. Only 28 occurs, in $A_7$
fixed in $E_7$ at an inner-diagonal involution. Here $w=q$
and the opposite cell alone has order at least $q^{126}$
before central projection. The center has order at most two
by the Cartan determinant, so $|J|>2q^{99}\ge |S|$.

The rows left have the following order products before
dividing by the center. The factor in the last column has
the indicated powers of $w$ omitted.

| Row | $p$-part | Remaining product |
| --- | --- | --- |
| $\,{}^3D_4$ | $w^{12}$ | $(w^2-1)(w^6-1)(w^8+w^4+1)$ |
| $F_4$ | $w^{24}$ | $\prod_{j=2,6,8,12}(w^j-1)$ |
| $E_6$ | $w^{36}$ | $\prod_{j=2,5,6,8,9,12}(w^j-1)$ |
| $\,{}^2E_6$ | $w^{36}$ | $(w^5+1)(w^9+1)\prod_{j=2,6,8,12}(w^j-1)$ |

The two $E_6$ computations and their bounded algorithm are
[SmallFixed S3](SmallFixed.md). For triality use the additional
two steps $(0,1,3),(2)$ on the $D_4$ Cartan matrix in
[RootMatrices §1](../../HighRank/outer/RootMatrices.md).
Their costs are three and one respectively. For $F_4$ use
ordinary simple steps of cost one, with $C_{12}=-2$ and
$C_{21}=-1$ in zero-based numbering. In [folded_cells](checks.py)
the products of the length polynomial by the fixed torus
order $(w^3-1)(w-1)$ or $(w-1)^4$ give the displayed
products. There are twelve and 1152 Weyl elements and
largest lengths twelve and 24, respectively. The center
is trivial in these two cases and of order at most three in
the $E_6$ cases by the Cartan equations, as in SmallFixed S2
and Fixed D5. It follows in order of the displayed rows that
$$
       |J|>w^{28}/2,\qquad |J|>w^{52}/2,\qquad
             |J|>w^{78}/6,\qquad |J|>w^{78}/6 .
$$
Indeed the product of $1-w^{-j}$ over distinct $j\ge2$
exceeds one half by summing the losses.

## M4. Prime divisors and parameter restrictions

We record the elementary divisor argument, adapting the valuation
calculation of [MS-linear-offender §2](../../HighRank/quasithin/MS-linear-offender.md).
For odd prime $p$ and $n\ge3$ there is a prime $\ell$
with $\operatorname{ord}_\ell(p)=n$. Form
$$
       F_n=\prod_{j\mid n}(p^j-1)^{\mu(n/j)} .
$$
At an odd prime $\ell\ne p$ with $s=\operatorname{ord}_\ell(p)$,
the valuation on $p^{su}-1$ is that of $p^s-1$ plus that
of $u$, by the binomial formula. Thus the only nonzero
valuations on the divisor factors $F_m$ are that of $p^s-1$
at $m=s$ and one at $m=s\ell^i$ for $i\ge1$.
At two the corresponding valuations are those of $p-1$
and $p+1$ at $m=1,2$, then one at the higher powers of
two, by repeated doubling. These rules follow by summing
the proposed valuations over divisors of $m$ and using
the defining product. They prove integrality. A prime
divisor of $F_n$ without the desired order can therefore
only be the largest prime divisor $P$ of $n$, and then
only once, since $s\mid\ell-1$. On the other hand
$$
       F_n>p^{\varphi(n)}/2>P .
$$
For the first inequality drop denominator factors in the
product of $1-p^{-j}$ and sum losses for $1\le j\le n$.
For the second use $\varphi(n)\ge P-1$ for $P\ge3$,
$3^{P-1}>2P$, and $\varphi(n)\ge2$ for $P=2$, $n\ge3$.
The totient identity in the leading exponent is ordinary
inclusion-exclusion on the prime divisors.

In A the three degrees $3,5,7$ give primes of orders
$3f,5f,7f$ on $p$ in the linear case, or twice these
orders in the unitary case. The primes occur in the
simple quotient because their orders on $q$ exceed two.
Consequently for each $i=3,5,7$ we must have $if\mid bj$
for some effective degree $j$ of the host. In the M3
table the effective degree of $w^8+w^4+1$ may be taken
to be twelve since it divides $w^{12}-1$.
For $w^j+1$ take $2j$ instead of $j$.

In triality or $F_4$ these conditions give
$105 f\mid24 b$ by the common multiple 24 of the
effective degrees. Even $w^{28}/2$ now exceeds $2q^{99}$.
In the $E_6$ rows write $b/f=u/v$ in lowest terms.
No effective degree is divisible by seven, so $7\mid u$.
If $5\nmid u$, the degree used for $5f$ must be five or
ten and $v\le2$ since $5v\mid uj$. Otherwise $35\mid u$
and $v\le18$ since every selected degree is divisible
by $v$. Thus $b/f\ge35/18$ in either case,
and $w^{78}/6>2q^{99}$. This excludes all the A cases.

In C use the degrees six and eight in the same manner.
Here $|S|<q^{55}$. In triality $24f\mid12b$ forces
$b\ge2f$, impossible since $w^{28}/2>q^{55}$.
In $F_4$ one has $24f\mid24b$, and the order bound
forces $b=f$. In either $E_6$ row we have $b/f<3/4$
from the order bound. The divisibility $8f\mid bj$
allows only $b/f=2/3$ from $j=12$ or $4/9$ from
$j=18$ among the effective degrees of these rows.
The latter fails $6f\mid bj'$ since it would require
$27\mid j'$. At $b/f=2/3$ write $b=2g,f=3g$.
Take a prime of order $6g$ on $p$. Its order on $q$
is two and on $w$ is three. It is at least seven.
Its valuation on $p^{6g}-1$ occurs four times in the
order of $R$, from degrees $2,4,6,8$. It occurs at
most three times in the $E_6$ products, at degrees
$6,9,12$. No extra valuation occurs since the respective
multipliers of $6g$ are at most four, and a positive
sign factor cannot contribute for odd order three.
This is impossible.

## M5. A symplectic eight-space in a fixed group of $F_4(q)$

The remaining possibility is C of dimension eight and $J=F_4(q)$
with the **same** odd parameter. A trivial
operation would give the whole simple label, excluded by the
orders. There is no diagram operation at odd $p$ by
[AlternatingTest §3](../../HighRank/outer/AlternatingTest.md).
A field case has defining valuation $12f$ in the fixed group
by [OddFour §3](../../HighRank/outer/OddFour.md) and the trivial
center, less than $16f$. For a nontrivial inner-diagonal operation
the two subsystems are $A_1+C_3$ and $B_4$ by
[T16, Exceptional §2](../T16/Exceptional.md). Both have full
rank and have trivial length-preserving diagram group. Hence the
Weyl stabilizer quotient is trivial and the aligned rational
permutation of roots is trivial. The full torus descends by
$q$th powering. The cell count of the first subsystem gives
defining valuation $10f$, again too small.

In the second subsystem the centralizer $Y$ has order
$$
            q^{16}\prod_{j=1}^4(q^{2j}-1)=2|R|.
$$
This follows from the ordinary cells as in M3. Use type $B_4$
with the final simple root short and the entry $C_{23}=-2$.
The 384 Weyl elements have length polynomial
$[2]_z[4]_z[6]_z[8]_z$ by [folded_cells](checks.py),
where $[a]_z=1+z+\cdots+z^{a-1}$. The fixed torus is the
whole ambient split torus, of order $(q-1)^4$.

A quasisimple subgroup over $R$ in $Y$ has index at most two.
Thus it is normal and contains every $p$-subgroup of $Y$.
The Sylow $p$-groups and their centers are unchanged on this
inclusion. Their centers project bijectively onto the Sylow
centers of $R$, since the kernel has order at most two
and a central $p'$-kernel gives unique $p$-element lifts.
In particular the upper group of $Y$ has center of order
$q$ by the symplectic calculation of TypeAFactors §2. Its
highest-root group has that order and is central by the
positive collection rules. Therefore it is the entire center.

The normalizer of this highest-root group consists exactly
of the cells whose Weyl index fixes the highest root.
The Borel group normalizes it and the representatives
transport the root groups, which are distinct by triangular
coordinates and opposition. In the simple system
$e_1-e_2,e_2-e_3,e_3-e_4,e_4$ the highest root $e_1+e_2$
has stabilizer generated by steps $0,2,3$, by the dominant
descent of SmallFixed S3. Their length polynomial is
$[2]_q^2[4]_q$, by the commuting first step and the
dihedral group on the other two. The number of conjugates
of the Sylow center is consequently
$$
         [6]_q[8]_q/[2]_q=(1+q^2+q^4)[8]_q .
$$
But in $R$ the centers are indexed by the individual
lines of the eight-space, through the transvections with
that image line. There are $[8]_q$ lines, a contradiction.
This also avoids needing any assertion of simplicity for
the full fixed subsystem itself.

## M6. Eliminating the changes of natural representation

Only the natural classical table of TypeAFactors §3 remains.
For clarity we give order estimates at the smallest degrees.
Use [SeveralTests (7)](../../HighRank/outer/SeveralTests.md).
In A the starting order is less than $2q^{(h+2)^2-1}$.
The order of a same-dimensional host over $q^2$ exceeds
$q^{2(h^2-1)}/(2h)$. On twice the dimension over $\sqrt q$
the A host has order greater than $q^{2h^2-1}/(4h)$.
A formed host of twice the dimension with unchanged
parameter has order greater than $q^{2h^2-h}/8$.
All three lower bounds exceed the starting bound since
$h\ge7$. For example the exponent excess in the last
is $h^2-5h-3\ge11$ and is increasing.

In C the starting order is less than $q^{(h+2)(h+3)/2}$.
A graph host in A has order greater than $q^{h^2-1}/(2h)$.
Changing to field $q^2$ in C or doubling into C over
$\sqrt q$ gives at least $q^{h^2}/4$. These bounds suffice
since $h^2-1-(h+2)(h+3)/2\ge8$ from $h=8$.
In O the starting order is less than $2q^{(h+4)(h+3)/2}$.
An A host has order greater than $q^{h^2-1}/(2h)$ and either
field change in O gives more than $q^{h(h-1)}/8$.
Here $h(h-1)-(h+4)(h+3)/2\ge20$ from $h=13$.
The comparisons with a linear denominator follow immediately
at the displayed endpoints and then by induction, since each
increase of the exponent excess by one outweighs an increase
of the denominator from $h$ to $h+1$.

Thus only an unchanged family and parameter remain, with
ordinary block inclusion. An ambient dimension above $d$
exceeds the given maximum, again by the same order bounds,
even between different quadratic types. For instance going
from $d$ to $d+1$ in O gains $d$ powers of $q$ against
a factor at most sixteen. This proves M1.

All extension, torus and matrix bounds are as in Fixed D7,
TwoStep R6 and SmallFixed S3. The products and prime tests
in M4 need only integers through powers of $p$ with
exponents at most $18(b+f)$, or products of the divisors
listed there. The Möbius product can be taken as two finite
integer products and all its comparisons made after clearing
denominators. Divisor masks, residue powers and binomial
valuation arguments then use ordinary bounded induction.
No assertion about prime distribution is needed.
