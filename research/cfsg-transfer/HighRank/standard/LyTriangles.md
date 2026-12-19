# Uniqueness by transport around triangles

## 1. The theorem

**Theorem LU.** Any two finite nonabelian simple groups
having an involution with centralizer the perfect double
cover $2.A_{11}$ are isomorphic.

We use [LyGeometry](LyGeometry.md), denoted LG, and
[LyTransport](LyTransport.md), denoted LT. In particular
the degree-$275$ McLaughlin calculation and the order
calculation [C11](../transfer/FortyTwo.md) are inputs.
This proof uses no presented Lyons group or diagram
completion theorem as an input. The distinction between
uniqueness and producing a presented example is important.

Keep $\Omega$ and $\Lambda$ of LG. Consider an ordered
edge $AB$ and a further vertex $X$, called the observer,
which may be an endpoint. We seek the following assertion
for the triple $(A,B;X)$.
$$
            F_\phi(X)=F_{\phi_B}(X)
          \quad\text{for every local isomorphism at }A .       \tag{1}
$$
Here the target group is fixed but the target point may
vary. This assertion is invariant under simultaneous
conjugation of the triple by $G$, by equivariance of
the construction. Reversing $A,B$ preserves (1) by
reversibility of transport. For a triangle $ABC$,
(1) on $AC$ and $BC$ for the same observer implies
(1) on $AB$, since the transported local maps at $C$
are identical by LT §5. From LT §6 we already have
(1) if $X$ equals or is adjacent to an endpoint.

It remains to check a finite assertion about the
commuting graph.

**Triangle lemma.** Starting with edges having an
endpoint equal or adjacent to a fixed observer, close
under reversal and adjoining a third side of a triangle
when the other two sides are present. This gives every
edge.

Here is the structure of the check. We only use the
permutation group $\widehat M_A$ on the $15400$ neighbors,
together with the stabilizers found in LG. There are
$68$ types of edge with observer. There are $2772$ types
of triangle with observer. Interchanging the last two
vertices of an ordered triangle can be computed locally.
Interchanging the first two looks at the two ends of an
edge, and needs care. We bound **all** its possibilities,
using a group on the $90$ common neighbors and the braid
relation on ordered triangles. Four arrays survive the
test. All four give the same conclusion of the lemma.
This avoids any assumption that a group already given
in some representation has the same graph as the
unknown group.

## 2. Point coordinates and flags

Write $M$ for the explicit $275$-letter group of
[McLShort](../balance/McLShort.md) and $Y=\operatorname{Aut}(M)$.
Use the action of $Y$ on the set $\mathcal L$ of
$15400$ single three-lines in $M$. Make two elements
of $\mathcal L$ adjacent if they commute.
For $\ell\in\mathcal L$ let $I(\ell)$ be the list of
its ninety neighbors. By LG §3 this is exactly the
graph in a neighborhood, and those ninety are the
common neighbors of the original point and $\ell$.

Fix $A$ in $\Omega$. Choose one representative $X_j$
for each row of LG (1), and let $K_j$ be the image
of $N_{A,X_j}$ in $Y$ using LG (2). These images are
as follows.

* $K_0=Y$.
* $K_1$ is a single-line stabilizer in $Y$.
* $K_2,K_3$ are the preimages in the involution
  centralizer in $Y$ of the one-letter and unordered
  two-letter stabilizers on the eight letters.
* $K_4$ is the group (9) of LG projected through
  $A$. This is the order-$125$ subgroup at a
  five-cycle of the eight letters, extended by the
  spare triple and an outer involution inverting
  both the five and the triple, as specified in
  LG §5.

The integer $j$ together with the $K_j$-orbit of
$B$ in $\mathcal L$ classifies $(A,B;X)$ up to $G$.
Indeed move $(A,X)$ to $(A,X_j)$ and then use precisely
its stabilizer. We call this type $s$ an edge type.
Choose for it the representative $b_s\in\mathcal L$.
If its orbit length is $l_s$, the order of the
stabilizer of the triple in $G$ is
$$
     m_s=\frac{|N_{A,X_j}|}{l_s}.                             \tag{2}
$$
This uses the full stabilizer in LG (1), including
the extra factor three at $j=0,1$.

Likewise the $G$-orbits of $(A,B,C;X)$ with $ABC$ an
ordered triangle are the $K_j$-orbits of ordered
adjacent pairs in $\mathcal L$. Over edge type $s$
these are exactly the orbits of $(K_j)_{b_s}$ on
$I(b_s)$. Number all the resulting triangle types
consecutively, keeping those above a given edge type
together. Write $h(f)$ for the underlying edge type
of triangle type $f$. The involution
$$
           L:(A,B,C;X)\longmapsto(A,C,B;X)
$$
is computed on the triangle types as follows. For
$c\in I(b_s)$ use an element of $K_j$ carrying $c$
to the representative of its own orbit. Read off
the type there of the image of $b_s$ in the new
ninety-set. Different choices give the same orbit
by construction.

For clarity, fix a base $\ell_0\in\mathcal L$ and
order $I(\ell_0)$. For every $\ell$ order $I(\ell)$
by transporting that list by some element of $Y$
carrying $\ell_0$ to $\ell$. Define
$$
              R_s(i)=\text{triangle type above }s
           \text{ of entry }i\text{ of }I(b_s),\qquad
                             0\le i<90.                       \tag{3}
$$
Write $n_f$ for the number of occurrences of $f$ in
its unique row.

The finite orbits give $1,5,8,16,38$ edge types in
order of the five rows of LG (1). With zero-based
numbering and increasing lengths in each row, the edge
types having an endpoint equal or adjacent to the observer
are
$$
                     0,1,2,3,4,5,7,15,30 .                  \tag{4}
$$
To verify both this list and its prescribed reversal,
row $0$ has type $0$. Row $1$ has lengths
$1,90,1215,2430,11664$. For a fixed adjacent pair
$A,X$, the number of neighbors $B$ of $A$ giving
each of the last three types relative to $X$ is
$$
          \frac{534600\cdot35}{15400},\qquad
          \frac{1871100\cdot20}{15400},\qquad
          \frac{7185024\cdot25}{15400},
$$
by counting $(B,X)$ with $A$ fixed in the two orders.
The first two orbits are $B=X$ and $B$ adjacent to
$X$. Each remaining number is a single orbit by the
five-orbit count. On reversing, the orbits in rows
$2,3,4$ with the second endpoint adjacent to the
observer have lengths $35,20,25$ respectively and
are unique with those lengths. In detail each is a
single orbit since the reverse row-$1$ choice is
transitive. The prescribed edge reversal on (4) is
therefore
$$
          (0\ 1)(3\ 7)(4\ 15)(5\ 30),\qquad 2\text{ fixed}.   \tag{5}
$$

## 3. The allowable changes of end

Fix a base edge $A,B$ modeled by $(123),(456)$
at $t$. Set $D=N_{A,B}$. Its action $D_0$ on the
common ninety vertices is precisely the action of
$Y_{\ell_0}$ on $I(\ell_0)$ by LG. It has order
$38880$ by the local computation below. Thus the
kernel has order nine and is exactly $P=AB$.
The inclusion of $P$ in the kernel follows from
commutation. In particular $Q/P$ in LG (4) acts
faithfully on the ninety vertices.

An element $q$ interchanging $A,B$ normalizes $D$.
It cannot act on the ninety vertices as an element
of $D_0$. Otherwise after multiplying by a member
of $D$ it would centralize that action pointwise.
It normalizes $Q=O(C_{A,B})$, so it would induce
the identity on $Q/P$ by the kernel calculation.
Since $Q$ has class two and $P=Q'$, taking commutators
would make it fix $P$ pointwise, which is impossible.

There is such a $q$ in the cover at $t$ supported
on just the first six letters. Exchange the two
triples and correct the odd sign by a transposition
within one of them. Its lift centralizes the
$2.A_5$ on the spare five letters. It fixes the
ten spare single lines individually. On $I(\ell_0)$
this spare group has three orbits, of lengths
$10,40,40$ by the calculation. Its image is the
image of the centralizer of the chosen triple in the
eight-letter $2.A_8$, since the additional three
there acts trivially on the ninety vertices.

We can therefore bound the change of end without
assigning any particular ambient element. Search
among permutations of the ninety vertices commuting
with this spare group, fixing the ten individual
points, normalizing $D_0$ and lying outside it.
There are four, all in a single coset of $D_0$.
For an elementary way to make this small search,
an equivariant map on each of the two remaining
orbits is specified by the image of one point.
Try all ninety choices, propagating along the spare
generators, rejecting a conflict or a repeated image.
Combine the two maps and the fixed points, require a
bijection and check conjugation of the generators
of $D_0$. This proves that **every** change of end
on the ordered ninety-set lies in the computed
coset $\mathcal R$ of size $38880$. Indeed every
other interchange differs by a member of $D$.

## 4. A bounded search for triangle reversal

Let $U$ denote the as yet unknown permutation of the
triangle types induced by
$$
          (A,B,C;X)\longmapsto(B,A,C;X).
$$
The following are necessary conditions.

1. There is an induced involution $u$ on the edge
   types, preserving (2) and the number of triangle
   types over each edge. It agrees with (5).
2. If $u(s)=w$, for this row there is some
   $g\in\mathcal R$ such that
   $$
                  U(R_s(i))=R_w(g(i))\qquad(0\le i<90).
                                                                  \tag{6}
   $$
   The point counts satisfy $n_{U(f)}=n_f$.
3. We have $U^2=1$ and
   $$
                            ULU=LUL.                          \tag{7}
   $$

For (6) choose one representative $(A,B;X)$ and
normalize it as in §2. Do the same for its reverse,
choosing the normalizations once for the entire row,
independently of the third vertex. Undoing each of
the chosen transports of the lists $I(b_s),I(b_w)$
takes the two edges back to the same base. All
those list transports come from $Y$ and hence from
$N_A$. Their composite with the change in representative
is an interchange of the base ordered edge in $G$.
It acts by an element of $\mathcal R$ by §3.
The full stabilizers of the two triples are conjugate
by this comparison, so the lists of orbits correspond
under that one element. This explains why it is
essential to use the same $g$ throughout (6).
Condition (7) just interchanges three ordered positions.

For reproducibility, the following gives the exhaustive
procedure used in [ly_closure.py](ly_closure.py).
Rows have at most ninety entries. In a partial assignment
every specified pair $U(i)=j$ is entered in both
directions, rejecting conflicts. Repeat the following
steps.

* For every $f$ for which both $U(f)$ and $U(Lf)$
  are specified, insert
  $U(L(Uf))=L(U(Lf))$ by (7). Iterate to stability.
* A row with a specified image of any entry has a
  prescribed target row. Opposing prescriptions
  reject the branch. Use (5) as prescriptions too.
  On each prescribed row $s\to w$ try (6) on all
  $38880$ permutations. Filter by (2), equal
  numbers of triangle types and all existing assignments.
  Read one entry per source orbit first and check the
  target orbit lengths. Require that the resulting map
  works on **every** member of each orbit in (6).
  This gives a bijection on the orbit labels by the
  equal lengths and the permutation test. On a row
  mapping to itself require an involution. Keep distinct
  maps of the orbit labels only.
* An empty list at a prescribed row rejects the branch.
  A singleton list forces the whole row. Whenever
  entries change, repeat from the braid step.
* When stable, choose the shortest nonsingleton list
  at a prescribed row, with ties broken by edge type,
  and branch on each map on that list. If no such
  list remains, check that the array is total. A
  partial outcome at this point would invalidate
  the calculation. No claim is made that arbitrary
  instances of this procedure must determine all
  their rows from the prescribed ones.

All insertions are necessary and all branches with
a possible solution are retained. Caching an already
verified **full** row does not impose a further test.
At a leaf the code verifies all rows and (7) anew.
The initial lists for $0,1,2,3,7,4,15,5,30$ have
lengths $1,1,1,1,1,1,1,4,4$. The search has $629$
nodes, with four total arrays, at nodes
$78,209,394,551$ in the recorded order. The two
stopping bounds of twelve strict branch choices
and $5000$ nodes cause an error if reached, so
they do not discard unvisited continuations.

## 5. Closing the check and proving uniqueness

For each total array let $E$ initially consist of
the nine edge types (4). In one step retain them,
adjoin $u(E)$, and adjoin
$$
        h(f)\qquad\text{if}\quad h(Lf),\ h(LUf)\in E .         \tag{8}
$$
In fact the two latter faces are $AC$ and $BC$
when $f$ represents $ABC$ with its observer.
Simultaneous $G$-conjugacy ensures that existence
of such a triangle proves the implication for the
whole edge type. This calculation gives, for each
of the four arrays, the following numbers of marked
types starting with the initial ones.
$$
                      9,\ 31,\ 47,\ 66,\ 68,\ 68 .
$$
These are all the types, proving the triangle lemma.

Consequently (1) holds for all edges and observers.
Fix one local isomorphism $\phi$ from LT §3. The map
$F=F_\phi$ is a bijection of the point sets. By (1)
it equals the point map from every transport along
a path, so at every vertex $A$ it agrees with a
local isomorphism on its neighborhood. For any
such local map and $g\in N_A$ it satisfies
$$
             F(gXg^{-1})=\phi(g) F(X) \phi(g)^{-1}            \tag{9}
$$
using $\phi$ for the map at that vertex. This follows
from conjugation equivariance in LT §§4–6, including
the definition on paths of length two. The formula
therefore identifies the full permutation group of
each point stabilizer with its counterpart. The
two actions on points are faithful by simplicity.
The point stabilizers generate each group, since
their union generates a nonidentity normal subgroup.
Thus $F$ conjugates the two permutation groups
onto each other, proving LU.

## 6. Local replay and checks

Run the following from the workspace root, with
Python and NumPy.

~~~text
python -B outputs/HighRank/standard/ly_closure.py
~~~

The calculation uses [ly_flags.py](ly_flags.py) and
the group operations of [small_images.py](../balance/small_images.py).
The only group data read by these two local steps
are the pinned [rank data](../../B6/rank-data.json)
of SHA-256
~~~text
dbcfd6ae9155a36900767df33b5a40d34851183703c76390785a647efbe5727d
~~~
and the six pivot indices already used in McLShort.
The two local source digests for the replay reported
here, followed by the shared group operations digest,
are
~~~text
c8cbcd3dab3e001bb3ee63ed2ab7e69d7bd2a78bb8e20cfe37e14194a8c9bf66
4f01ff8b2c26d8e7326b9a838ba9c7ef7c3f821141a5388a6b205581ce9eebd5
12e61adcc25baec8ab9fc668cd6154d1f6c72c3357b26e12ceed09657169f4c1
~~~
A sample [full trace](ly_closure.txt) includes the
orbit sizes, the number of triangle types above every
edge type and the four induced edge reversals.

Here are the details linking the first replay to the
groups of §2.

* Use the $275$-letter generators as in McLShort.
  Orbit traversal at the first involution $t$ gives
  $22275$ elements. Generate the stabilizer by Schreier
  products using the transporters, obtaining $40320$
  elements. In lexicographic order on their permutation
  arrays as little-endian two-byte strings, take indices
  $268,25090,29357,2967,38330,20121$ starting at zero.
  These six lifts give the triples $(12i)$ on the
  eight letters by the relations and generation tests.
* Obtain an outer automorphism inducing $(12)$ by
  solving on the $275$ letters for a permutation taking
  every one of the six picks to its inverse by
  conjugation. As in §3 try the destination of a seed
  in each orbit and propagate. Retain a permutation
  conjugating both McLaughlin generators inside the
  group. Membership of $g$ is tested by transporting
  $gtg^{-1}$ back to $t$ and testing the resulting
  product in the computed stabilizer. The chosen
  permutation is outside the group and its square
  lies in the stabilizer. Its action on the eight
  letters is outer, so LG (2) identifies the resulting
  action with $Y$.
* List the $30800$ conjugates of the first triple,
  taking the smaller of each inverse pair for
  $\mathcal L$. Its line is the base $\ell_0$.
  The $90$ commuting lines there are computed
  by direct comparison of products. Transport the
  list everywhere by orbit traversal. The generators
  for the line stabilizer in $Y$ are the stabilizer
  in the lifted eight-letter group together with
  products of $t$ with the involutions centralizing
  that triple. These give an order-$243$ group,
  containing the triple, by direct closure.
  The lifted letter stabilizer has order $1440$
  and the centralizer in the order-$243$ group
  of $t$ has order three. The latter follows also
  from D8 since the group generated by those
  products projects trivially modulo the odd core
  at the triple. This gives the full $116640$
  elements of $K_1$.
* For $K_2$ use the first five picks and the outer
  permutation. For $K_3$ use the first four, the
  outer permutation and its conjugate by the product
  of the last two picks, which supplies the spare
  transposition. For $K_4$ use the five at index
  $173$ of the involution centralizer. Products
  of $t$ with the involutions centralizing that
  five generate its order-$125$ group. Use also
  the spare three and an outer inverting involution
  as in (9) of LG. The sizes $10080,2880,750$
  are checked by closure.
* Collect the edge types by the $K_j$-orbits on
  $\mathcal L$, ordering by increasing length and
  then the first point in the traversal. For the
  triangle types, transport the representative
  list $I(b_s)$ by a tree of this orbit. For a
  generator $g$ and a point $v$ of the orbit,
  compare the list transported to $v$ and then
  acted on by $g$ with that transported directly
  to $gv$. The permutation of list positions
  is the induced Schreier generator on the ninety
  points. This gives (3) and the indicated algorithm
  for $L$. The code checks constancy of $L$ on every
  orbit and $L^2=1$. When collecting a generated
  action one may stop when the full upper bound
  (2) has been reached. In row zero the line
  stabilizer is transitive by LG §3.

The remaining arithmetic uses permutation indices,
finite subsets and orbit products. The small integer
arrays on the $275$ points store indices, not
unreduced matrix products. The $38880$ permutations
of degree $90$ have entries $0$ through $89$.
The search uses no approximate arithmetic. For
negative checks the verifier rejects an incomplete
array, a broken involution and the identity in
place of the reversal. An equivalent bounded-table
replay may always range over the permutations of
$2772$ entries and check (5)–(8), with the row
choices among the $38880$ permutations. The
branch calculation above makes this particular
finite fact directly inspectable. All inputs
are fixed images or bounded constructions as in
[I.1](../../OddOrder/01-arithmetic.tex).
