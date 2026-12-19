# D. Frames of rank five with a smaller residual space

## D1. Range

Use [C1–C3](Completion.md), [F1–F6](Frames.md) and [N1.1–2](Numerical.md).
No maximum is imposed here, in particular no use is made of N1.3. Put
$k=3$ throughout. The following are sufficient dimensions for the
full conclusions of F1, including displacement.

| Family | Parameter | Minimum dimension | Basic size | System |
| --- | --- | ---: | ---: | --- |
| A | $q\ge5$ | 9 | 2 | four |
| A | $q=3$ | 11 | 2 | even five |
| C | $q\ge7$ | 10 | 2 | four |
| C | $q=5$ | 12 | 2 | even five |
| C | $q=3$ | 18 | 4 | four |
| O | $q\ge5$ | 17 | 4 | four |
| O | $q=3$ | 19 | 4 | four |

A is linear or unitary and O includes both quadratic types. In every
row use the supported quaternion commutators of F2 on disjoint
blocks. The unused summand $D$ is nonzero, of dimension at least
three for four blocks in O at three. Each block may be enlarged by
taking a sum of basic blocks of the indicated size, split in O.
A four system uses the four pure signs as in F1. An even five system
takes **all even products of five signs**, a subgroup of rank four.
In both cases adjoin the point $t$ to obtain rank five. Even five
is also allowed on each of the other rows whenever these sizes and
a nonzero unused summand fit. This includes O at three with five
split four-spaces and a nonzero remainder.

The resulting group $W$ is independent of choices in the given row.
The same $W$ is obtained across eligible components by F4, also for
a diagonal on two copies of the same system. Two different rows on
the same component can be compared whenever their identifications
are semilinear or dual as in D5. The raw frame conclusions here do
not require an identification theorem for automorphisms of a host
of a smaller fixed section. Such a theorem must be checked separately
where used.

## D2. Balance

For four use F2–F4. The minimum large positive dimension, for weight
at most two, and negative dimension, for weight at least three, are

| Family | Parameter | Positive | Negative |
| --- | --- | ---: | ---: |
| A | $\ge5$ | 5 | 6 |
| C | $\ge7$ | 6 | 6 |
| C | $3$ | 10 | 12 |
| O | $\ge5$ | 9 | 12 |
| O | $3$ | 11 | 12 |

These individual dimensions pass N2–N3. At C with $q\ge7$ the
only extra prime-power test is at nine, where the order of the
six-dimensional quotient has factor 73. In O at three the positive
valuation is at least 25. Increasing the size of any supported
block with the stated residual does not lower the bounds. In
particular no comparison of two four-dimensional symplectic orders
is necessary. The last direction of F4 uses $A\le\Gamma_1$.

For even five every nonzero pure word has weight two or four on
the five positions. Apply F2 using all five individual signs,
lifting their full group through the odd kernel. At weight two a
coordinate receiving only negative blocks has rank at most two,
counting $t$ and using the relation for the product of the two
positions with $t^b$. At weight four a coordinate receiving only
positive blocks has rank at most two including $t$. All signs in
both cases have perfect witnesses. Thus at weight two the positive
block is required, and at weight four the negative one. The minimum
positive dimension is $3a+\dim D$ and the minimum negative dimension
is $4a$ for basic size $a$. In A they are at least 7 and 8,
in O at least 13 and 16. In C both are at least 8, and at three
they are at least 14 and 16. Each has a mark from N3. The defining
valuations are at least 21 except possibly in C with $q\ge5$,
where the minimum 16 suffices for $p\ge5$ and the field degree
multiplies it by at least two when $p=3$. This proves C1.

These counts also apply to two matched lists using the same even
products. For the reverse comparison of F4, taking $A$ pure on
one member bounds its image by two on the negative space at weight
two, by one on the positive space at weight four. In the forward
direction a receiving coordinate for the other member has its full
simple quotient, otherwise project to the first list as in F4.
Equality across different eligible components needs only the last
paragraph of F4, since the whole first component is undisturbed.
The needed full-source order tests and marks follow already from
the large block bounds.

## D3. Normalization and displacement

Use F5. On the even subspace of the five signs the equation
$x_i=x_j$ or $x_i=0$ leaves rank at least three, so there is still
a common rank four with $t$ under each of the generating operations.
The same argument works when changing one position or reducing
one enlarged block. Where both four and even five of the same
basic size are allowed, the even products of the first four
positions with $t$ give a common rank four. Thus their groups agree.

For four use F6 with the dimensions in D2. For even five put
$\Gamma$ equal to the even subspace. Every nonzero functional on
$\Gamma$ has a representative $\beta$ of weight one or two, by
complementation. Take $u\in C_{U_t}(\ker\beta)$. Choose three
positions outside the support of $\beta$ and let $A$ be the rank
two group of even products on those three. For each $x\in A^\#$
take $i$ in the support of $\beta$ and $j$ the remaining position
of the chosen three outside the support of $x$. Then
$e_i e_j\in\Gamma$ has $\beta$-value one and both positions lie in
the large positive block of $x$. All these products give the
**same** displacement of $u$, because any two differ by an element
of $\ker\beta$. Apply (F3) to the two individual signs, or directly
to their product in that positive block. This gives the displacement
in $D(\langle t,A\rangle)$ and hence in $W$. Finish as in F6 by
hyperplane generation on $\Gamma$, then normal generation in $K$.

## D4. Six signs and a common four

Suppose six such blocks and a nonzero residual are available.
Use now **only** the even subspace on the six positions, of rank
five, without adjoining the point $t$. This has C1 at $k=3$.
At weight two a coordinate receiving only negative blocks has image
rank at most two. At weight four the same is true for a coordinate
receiving only positive blocks, since no $t$ direction is present.
At weight six no position acts on the positive space. Each required
block is at least as large as in D2. The same proof applies to a pair
of matched lists. By the common rank four of even products on the
first five positions the completion is $W$.

In particular let $r=e_1 e_2$ and use all even products on
positions $3,4,5,6$. These with $r$ give a rank-four subgroup
determining $W$. In the frame at $r$ it suffices that the last
four positions occur in an even five system or a four system,
with their even products matched. Indeed the two groups then
share that rank four. This comparison only concerns actual
involutions. Where equality is first given modulo an odd kernel
use a simultaneous lift through the corresponding common
centralizer as in F2.

## D5. Transport of the configurations

This paragraph assumes the exact natural comparison on a given
occurrence, as in [T07 §2](../T07/Normalizer.md). It supplies the
frame check. No assertion is made here that the hypothesis holds
in every smaller dimension.

In the same family, with the same parameter or descent to a source
parameter whose square is the ambient parameter, the source signs
have the same sizes. The exceptional source sizes at three fit the
larger-field row after allowing enlarged blocks. A source even five
at three or five remains permissible in a four row. A source C at
three in the four system goes to C at nine with enlarged positions.
For a doubled representation transport the block plus its dual or
use restriction of scalars. The sizes and the spare dimension both
double. A source of A or C into O gives split blocks, by duality
or trace of a hyperbolic unitary plane. For O over three a doubled
quadratic source over nine might have only two spare dimensions.
Here the four positions have size at least eight. Thus the positive
dimension at weight two is at least 18. After the first position
is reduced to size four, there are at least six spare dimensions
and all the ordinary four comparisons of D2 apply. This is precisely
the enlargement of [L2](Nonmaximum.md).
For a doubled linear or unitary source in O over three
the parameter on that source is three, by the dual or skew-adjoint
case of the fixed-group table. Its system is even five, which works
with any nonzero spare. For a doubled source A in C over three,
the sizes are at least four and the ambient dimension at least
18 even if the parameter on A is nine. An O source in A retains
its split four-blocks, and a C source in A retains its even sizes.
These are the ordinary operations of
[NaturalSections §4](../../HighRank/lifting/NaturalSections.md).
On a pair use the matched diagonal. As in F2 the quaternion
commutator specifies the same lift under central surjections.

There are two further comparisons when a target row uses even five
and a **four** system reaches it.

* In C over five the doubled source has four positions of size
  at least four. The same-family case with unchanged parameter
  already starts with even five. Parameter descent to a source
  over a smaller field cannot occur at five.
* In A over three the four positions again have size at least
  four, from C or O, or from doubling a source. No smaller odd
  parameter descends from three.

In either case reduce those four positions to size four one at a
time, if necessary. Throughout, each of two positions plus the
residual has dimension at least nine and each triple at least twelve.
Reduce the first position once more to size two, returning its
other plane to the residual. Now the positive dimension is still
at least nine by the enlarged residual and the negative one at
least ten. The rank arguments for four are unchanged and every
large individual order and mark still passes. Include the returned
plane as a fifth position in even five. The even products on the
other four give a common rank four with the point. This comparison
uses only agreement on subspaces in C1, so there is no requirement
that the original quaternion on a four-space come from a specified
choice of planes.

For an arbitrary natural isomorphism of two descriptions of one
simple section, the semilinear and dual operations carry the actual
decompositions and their possible central commutators as in F5.
These compatibility assertions are conditional on the natural
isomorphism premise when no independent comparison has been
established.

All arithmetic bounds are those of C4 and F7. The only new choices
are even products on at most six positions and selection of three
positions avoiding at most two prescribed coordinates. Each can
be read off a six-bit list.
