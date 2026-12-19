# An inner fixed label with a larger section in the same exceptional table

## S1. Statement

Let $J$ have an indexed exceptional or half witness. Use the families
A (linear or unitary), C (symplectic) and O (quadratic), with a common
odd field parameter $k=p^f$ for the two classical labels on one row.
Assume the following two conditions simultaneously.

* $J$ has a section $R$ in the third column. In A at dimension nine
  require that this section is the simple quotient of a quasisimple
  group modulo an odd kernel in a subgroup of $J$. More explicitly,
  require $P\le J$ and $I\triangleleft P$ odd with $P/I$ quasisimple
  over $R$.
* For an **inner involution** $v$ of $J$, the group
  $C_J(v)/O_{2'}(C_J(v))$ has a component over $R_0$
  in the middle column.

Then none of the following pairs can occur.

| Family | Dimension $h_0$ of $R_0$ | Dimension $h$ of $R$ |
| --- | ---: | ---: |
| A | 7 | $\ge9$ |
| A | 8 | $\ge10$ |
| C | 8 | $\ge10$ |
| O | 9 or 10 | $\ge11$ |
| O | 11 or 12 | $\ge13$ |
| O | 13 through 15 | $\ge13$ |
| O | 16 | $\ge17$ |
| O | $\ge17$ | $\ge13$ |

In A the two signs may differ, and the same is allowed in even
quadratic dimensions. No identification of the embedding of $R_0$
inside a group over $R$ is needed. It is essential here that the
two tests refer to **one** $J$.

## S2. The fixed system

Use the whole section $R$ in [Fixed D1](Fixed.md) for the
characteristic test by $\rho_p(R)\ge15$ and for the exclusion
of the odd half index by five. In O at dimension eleven
or twelve use instead the two-space radical of
[TwoStep R6](TwoStep.md), whose abelian index is at least
$k^{h-4}\ge p^7$. For $G_2,F_4,{}^3D_4$ the
sectional 2-rank of $J$ is at most eight by Fixed D2. The
quaternion quotient on the larger section gives rank at least
ten except in A at dimension nine. In O at eleven and
twelve use two split determinant four-spaces together with
the two independent even signs on three orthogonal lines
of equal norm in the remainder, as in T14 Blocks §5.
No scalar relation removes a sign on the three lines since
their number is odd. In A at nine the final paragraph
of Fixed D2 works by the extra hypothesis of S1. Indeed a
Sylow 2-subgroup in the preimage in $P$ of the four quaternion
groups projects onto their product in $R$ with **central**
kernel. Its intersection with $I$ is trivial, so centrality
can be checked in $P/I$. For clarity, no further central
preimage in the split matrix carrier is required.

The covering subgroup of the split group has trivial center.
In the $G_2$ and $F_4$ cases this follows
by the Cartan determinant one. In the triality case the fixed
center is trivial as well. The absolute $D_4$ center at an
odd field consists of four elements, with the three nonidentity
ones permuted cyclically by triality. In simple-coroot coordinates
the Cartan equations give sign coordinates at the three outer
nodes with product one, and coordinate one at the central
node. Indeed the outer equations force their squares all
equal to the middle coordinate, and the middle equation sets
their product equal to its square. Squaring the latter gives
the middle coordinate one. The field powering fixes signs.
By [OddCoordinates §1](../../HighRank/outer/OddCoordinates.md)
the center in the fixed group is just the fixed part of this
center. Consequently in all three cases $J$ itself embeds in
the split carrier and no additional central lift is needed.
One can therefore use the Sylow preimage inside $P$ directly
in the last paragraph of Fixed D2.

This leaves the $E$ systems. All the labels $R_0$ have order
divisible by five by the factors of degrees two and four.
Use [MarkedAction §§4–5](../../HighRank/outer/MarkedAction.md)
to obtain the quasisimple fixed lift. The proof of Fixed D3–D4
applies to the inner action without any lower bound on $h_0$
beyond the Sylow center calculation and exclusion of the
rank-one factor. These hold by
[TypeAFactors §2](../../HighRank/outer/TypeAFactors.md) and
the quaternion quotient of sectional rank at least six.
Since $v$ is inner and nontrivial, only the last column of
the Fixed D3 table occurs. In particular the parameter of
$J$ itself is $k$, by equality of the centers of Sylow
$p$-subgroups with the connected factor.

In A at dimension seven the positive count is 21. In C at
dimension eight it is 16, also the count in O at dimension
nine. In O at dimension eleven it is 25.
None occurs in the last column of the table. The other counts
under consideration are as follows.

| Label | Positive count | Only remaining possibility |
| --- | ---: | --- |
| A, dimension 8 | 28 | $A_7$ in $E_7(k)$ |
| O, dimension 10 | 20 | $D_5$ in $E_6(k)$ or $\vphantom{E}^2E_6(k)$ |
| O, dimension 12 | 30 | $D_6$ in $E_7(k)$ |
| O, dimension 16 | 56 | $D_8$ in $E_8(k)$ |

All further O rows are excluded by Fixed D1. We now use the
larger section to remove even these three possibilities.

## S3. Order products

For $m=7,8$ the order of $E_m(k)$ divides
$$
              k^{N_m}\prod_{d\in D_m}(k^d-1),                 \tag{S1}
$$
where
$$
\begin{array}{c|r|l}
 m& N_m &D_m\\ \hline
 7&63&2,6,8,10,12,14,18\\
 8&120&2,8,12,14,18,20,24,30 .
\end{array}
$$
We give a small calculation of these products to fix the exact
finite input. Before central projection the split cell count
of [RootMatrices §5](../../HighRank/outer/RootMatrices.md) is
$k^{N_m}(k-1)^m\sum_{w\in W_m}k^{\ell(w)}$. Here $W_j$ uses
the first $j$ nodes in the node order of that note and $W_0=1$.
For each $j=1,\ldots,8$ start at the vector $u$ having
last coordinate one and all other coordinates zero in the
basis of fundamental weights on those $j$ nodes. Its stabilizer
is $W_{j-1}$. In fact for a nonidentity word $w$ fixing $u$
take a left descent $s_i$ so $w^{-1}a_i$ is negative.
The pairing of $u$ with that root equals its pairing with
$a_i$, hence is zero. This gives $i<j-1$ in zero-based
indexing and one can remove the descent, proving the assertion
by induction.

A representative of least length in a coset $wW_{j-1}$
takes each retained simple
root to a positive root. Thus it takes all retained positive
roots to positive roots. Appending a reduced word on those
nodes adds lengths by the positive crossing rule. This proves
both uniqueness and the recursion multiplying the length
polynomial by the distance polynomial of the orbit of $u$.
Indeed a word moving $u$ to a point of its orbit is precisely
a representative of its coset.

Here is the complete bounded procedure for that polynomial.
Process orbit entries in insertion order, starting at $(u,0)$.
For each pair $(x,d)$ append $(x-x_i C_i,d+1)$ for each
$i$ whose resulting vector has not yet occurred, where $C_i$
is row $i$ of the truncated Cartan matrix. By induction on the
distance, the assigned integers are minimal lengths. The
eight list sizes in order are
$$
                  2,\ 2,\ 3,\ 10,\ 16,\ 27,\ 56,\ 240.
$$
Counting by the second coordinate and multiplying these
polynomials up to $m$ gives
$\prod_{d\in D_m}(1+z+\cdots+z^{d-1})$ for $m=7,8$,
by coefficient comparison in [cell_tests](checks.py).
Thus the displayed split order formula gives (S1). Only
the upper multiple is needed.

At $m=6$ the same calculation gives $N_6=36$ and
$D_6=\{2,5,6,8,9,12\}$. In the twisted row replace
$k^5-1,k^9-1$ by $k^5+1,k^9+1$. Here is the additional
cell calculation. Use the node sets $(0,5),(2,4),(3),(1)$
and a step consisting of right multiplication by the
commuting simple reflections on a node set, of cost its
cardinality. List the reflection matrices starting at one,
always processing first a pending matrix of least cost and
relaxing its four adjacent costs. The first removed cost
is minimal since all step costs are positive. In fundamental
weight coordinates a reflection in $i$ subtracts entry $i$
times row $i$ of the Cartan matrix from each row. By
[FixedCells §2](../../HighRank/outer/FixedCells.md) the
minimum costs on this fixed Weyl group are exactly absolute
lengths and the cell indices are $k$ to these powers.
There are 1152 matrices and the maximal cost is 36.
The length polynomial times $(z^2-1)^2(z-1)^2$, accounting
for the orbit torus, is the product with the two signs
just specified by coefficient comparison in
[folded_cells](checks.py).

## S4. Divisibility contradictions

For A in the first remaining row put $\epsilon=1$ in the
linear case of $R$ and $-1$ in its unitary case. Choose a
prime $\ell\ne5$ dividing
$$
              \Phi_5(\epsilon k)=(\epsilon k)^4+
                    (\epsilon k)^3+(\epsilon k)^2+\epsilon k+1.
$$
This integer is odd and greater than five. A factor five
requires $\epsilon k\equiv1\bmod5$ by the fourth power
$(X-1)^4$ modulo five, and then the value is five modulo 25
by expansion at one. Thus such a prime exists. Its order test
is $\operatorname{ord}_\ell(\epsilon k)=5$.
The two factors in the A order at degrees five and ten both
contribute. No scalar divisor removes $\ell$ because it divides
neither $k-\epsilon$ nor $k$. In (S1) for $m=7$ every degree
is even, and the only contributing degree is ten.
The factor at ten is identical in both products. This
contradicts the divisibility of $|J|$ by $|R|$.

In O at $h\ge11$ the larger label has a factor $k^{10}-1$
in its order before division by powers of two. For split
$E_6$ choose an odd prime $\ell\ne5$ dividing $\Phi_5(-k)$
as above, of order ten on $k$. For twisted $E_6$ choose
instead an odd prime $\ell\ne5$ dividing $\Phi_5(k)$, of
order five on $k$. Neither host order is divisible by its
chosen prime by S3. This excludes the $D_5$ case.

In O at $h\ge13$ choose any odd prime $\ell\mid k^2+1$.
It exists since $v_2(k^2+1)=1$, and has order four on $k$,
so $\ell\ge5$. In the larger orthogonal label the degrees
$4,8,12$ all occur among the factors $k^{2j}-1$,
including in even dimension fourteen. In (S1) at $m=7$
only $8,12$ contribute. They are identical to the two factors
of the same degrees in the larger label. Neither the derived
index nor the scalar index removes an odd factor. This
excludes the $D_6$ possibility.

Finally at $h\ge17$ the larger orthogonal order includes
$k^{16}-1$. Take an odd prime divisor of $k^8+1$, which
exists by the same 2-valuation. The order of $k$ modulo it
is sixteen. No degree of $D_8$ in (S1) is divisible by
sixteen. This excludes the last possibility and proves S1.

The orbit and polynomial checks above are on fixed integer arrays.
For variable $k$ the prime searches are bounded by $k^8+1$ and
divisibility uses the displayed integers. All remaining operations
and preimages are those of Fixed D7 and Normalizer §8. This
argument needs no catalogue witness for any group larger than
the supplied simple host or any additional group order table.

## S5. The linear square-field and repeated eight-space tests

Add two alternatives to S1 with an inner involution, using the
same common parameter $k$.

* Take $R_0$ in A of dimension six and take the whole section
  to be $\mathrm{PSL}_8(k)$ for $k$ an odd square.
* Take $R_0$ in A or C of dimension eight and the whole section
  to be a direct product of two A groups of dimension eight.
  Their signs can be chosen independently.

Neither pair is possible. In the first alternative the whole
section has sectional 2-rank at least ten. On four planes
take quaternion eights together with scalars of order four,
available since $4\mid k-1$. Modulo the four central signs
these groups together have rank twelve. Requiring determinant
one costs one binary equation, since a scalar of order four
on a plane has determinant minus one. Projective scalar
identification costs at most one further dimension, since
the scalar subgroup in this product has order at most four
and its involution is already killed. This gives the bound.
In the second alternative the sectional rank is at least
sixteen by the quaternion quotients alone.

The characteristic is forced by the whole section in both
cases, since on eight coordinates the rectangular and
skew-Hermitian ranks are at least sixteen. The small absolute
ranks are excluded by S2. At the inner action the positive
count in A of dimension six is fifteen, forcing $A_5$ in
an $E_6$ row with parameter $k$. But $1+k+\cdots+k^6$ is
odd, is greater than seven and has valuation at most one
at seven by expansion at one as in S4. A prime divisor
other than seven has order seven on $k$. It divides
$|\mathrm{PSL}_8(k)|$, surviving scalar projection, while
neither $E_6$ order of S3 has such a factor.
In dimension eight C is already excluded by S2, and A
requires the $E_7$ host. Its sectional 2-rank is at most
$7+8=15$ by the torus and Weyl argument of Exceptional §2.
This proves both tests.
