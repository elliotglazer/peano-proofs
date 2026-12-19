# Automorphisms of three Sylow groups

**Theorem.** Let $X$ be a nonabelian simple table with a full supplied
answer at literal index 13, 17 or 18. Let $P\in\operatorname{Syl}_2(X)$.
Then $\operatorname{Aut}(P)$ is solvable and has order prime to five.
At 17 and 18 it is a 2-group.

## A. The reduction to sixteen counts

Consider $V=P/(P'P^2)$ and label $v\in V$ by the number of involutions
in its inverse image, excluding the identity. Every automorphism of $P$
induces an invertible linear map on $V$ preserving this function.
The kernel is a 2-group. In fact choose a basis of $V$. Every tuple
of lifts generates $P$, since a proper subgroup is contained in a
maximal subgroup of index two, which contains $P'P^2$. Here the
normalizer condition in a finite 2-group follows by passing to the
quotient by its center if the subgroup contains the center, and
enlarging by the center otherwise. Thus maximal subgroups are normal
with simple 2-group quotient of order two. The kernel on $V$ therefore
acts freely on the set of lifts, whose size is a power of two.

For each of our three inputs $\dim V=4$. Here are the 16 values in
order of increasing binary mask in the bases specified below. The
last column gives the full order of the subgroup of $\mathrm{GL}(V)$
preserving the count function.

| Index | Counts by mask from 0 | Order |
|---|---|---:|
| 13 | 175,128,32,0,0,64,0,32,64,0,32,0,0,64,0,32 | 24 |
| 17 | 23,16,0,32,40,16,0,16,0,16,0,0,32,0,0,0 | 1 |
| 18 | 1087,640,256,256,256,256,0,0,0,0,0,0,0,512,0,0 | 8 |

For the exclusion of five alone it suffices that there is a unique
nonzero vector with count 128, 40 or 640 respectively. A point
stabilizer on nonzero vectors has order $20160/15=1344$.
For the full count test extend a map on the current basis prefix
by trying every vector outside the span of the images. Test the new
coset of that span for agreement of counts, retaining the extension
only on exact agreement. This exhausts all invertible maps. As a
control the constant count function gives all 20160 maps. The group
of order 24 in the table is solvable. Its number of Sylow 3-subgroups
is one or four. In the first case use the normal subgroup of order
three. In the second use the permutation action on four objects,
whose kernel lies in a normalizer of order six. This proves the
theorem given the finite data.

## B. Model and base checks

[automorphisms.mjs](automorphisms.mjs) uses these ordered actions,
with permutations acting in written order.

* At 13 take the seven letters in the 1782-point numbered coset
  action of [U1](Suzuki.md).
* At 17 take the seven binary matrices in the K2 order on the
  11178-point orbit of [K6](Conway.md), listing the orbit from
  column 1. Apply each matrix as a permutation, using a right
  action for the following computations. This convention amounts
  to the inverse identification with the group on columns since
  the generators are involutions.
* At 18 take the nine ordered diagram letters on 3510 labels in
  [F1](Fischer.md). These generate that group by F2.

For an ordered list $G$ and point $b$ write $R(G,b)$ for this
particular short list of elements of the point stabilizer. Compute the
orbit $L$ by queueing $b$ first and appending new images in generator
order. Keep first-discovery words $r_v$ from $b$, empty at $b$.
For $j=1,\ldots,91$ take, with zero-based positions,
$$
 x=L[(108j+19j^2)\bmod |L|],\qquad g=G[(j+1)\bmod |G|],
 \qquad r_x g r_{x^g}^{-1}.
$$
Retain new nonidentity elements in order, ending on collecting
eight or exhausting these trials. Starting with the indicated
model generators, at each step take the least point moved by the
first current generator, record the orbit length and replace the
list by $R$ there.

| Index | Base | Orbit lengths |
|---|---|---|
| 13 | 2,1,0,4,8,14 | 1782,1365,1024,15,4,3 |
| 17 | 0,1,2,3,4 | 11178,4125,28,64,6 |
| 18 | 1,13,0,3,5,8,9 | 3510,2816,567,96,10,6,2 |

The product reaches the exact model order in each row. This verifies
that the base separates group elements. Indeed any remaining pointwise
stabilizer multiplies the product lower bound by its order, via the
full successive stabilizers in the model.

## C. The three Sylow lists

Use the initial list $G$ of B. Take $u=1,1,6$ respectively in
the three rows, and $D=R(G,0)$. Let $g=r_u$ from the $G$-orbit
of 0, and let $h$ be the transporter to $0^{g^{-1}}$ from the
$D$-orbit of $u$. Put $s=hg$, checking $0^s=u$ and $u^s=0$.
Use $R(D,u)$ followed by $s$ as the ordered register list.
Here a negative index $-k-1$ means the inverse of register $k$.
Use the following products of registers.

~~~text
13   [6,-6] [8] [0,6,-6,-1] [3,2,-1] [3,3] [3,5]
17   [2,-1] [4] [5] [8] [0,0,-4]
18   [0] [2] [3] [4] [7,-2] [8] [5,4,-4,-6] [1,5,7]
~~~

These lists were found by looking for 2-subgroups in small induced
actions of the unordered-pair stabilizers. The proof uses the
displayed elements directly. For each row take closure of the ordered
base tuple of B under the listed generators $g_j$ in order. The sizes
are $8192,1024,131072$ respectively. The action on this tuple is free.
Consequently the list gives every element of a subgroup of precisely
the indicated order, the entire 2-part in each case. Use that subgroup
as $P$.

## D. Quotient and arithmetic

With $d$ generators use the coordinate units $e_j$ of $\mathbf F_2^d$.
Keep the first-discovery word for each element $p$ of the closure and
its letter parity vector $v_p$, using the empty word at 1. Take
the span of
$$
                v_p+e_j+v_{p g_j}
$$
over all directed edges. The quotient of $\mathbf F_2^d$ by this
span is exactly $V$. It maps onto $V$ on generators because all
these rows are relations. Conversely $p\mapsto v_p$ in the quotient
adds $e_j$ on every right generator step. Every group element is a
positive word by finiteness, so this map is a homomorphism and factors
through $V$. The two maps are inverse on generators.

Eliminate with the highest set bit leading, in discovery order.
The surviving units, packed as powers of two, are respectively
$1,2,8,32$ at 13, $2,4,8,16$ at 17, and $1,32,64,128$ at 18. Use
these as the four basis vectors in order. Check each fiber has the
full size $|P|/16$. For the count in A apply the stored word once
more to its tuple, comparing the result with the original base,
and exclude the empty word. This is an exact square test by separation.
The detailed raw labels and counts are in [results.txt](results.txt).

Every test is bounded by the displayed finite orbits, the closure
lengths, and the elementary linear operations on at most eight
letters. [L1 and L4](Catalogue.md) transport the result and subgroup
conjugacy covers every Sylow 2-subgroup of the original table.

**Application boundary.** A subgroup of outer automorphisms can
be pulled back to automorphisms stabilizing a chosen Sylow 2-subgroup
by conjugacy. A perfect subgroup so obtained acts trivially on that
Sylow by A. Concluding that it acts trivially on the simple group
requires a further argument by the consumer. The theorem here is
about automorphisms of the Sylow subgroup.
