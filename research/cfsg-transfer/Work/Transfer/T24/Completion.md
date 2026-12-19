# T24 · The five chain recognitions

**Claim.** On the finite generated groups $X$ specified below, transfer
[InputsCT, 13–85](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartOne/S12/InputsCT.lean#L13-L85)
and the odd-prime version of the Phan conclusion used at
[PhanBridge, 46–119](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo/Sec21/PhanBridge.lean#L46-L119).
These are inner model identifications. $X$ need not be simple and
need not be the ambient group. In particular, the target here is an
actual multiplication map to the stated model, without a conclusion
about the ambient catalogue.

Use the pin and conventions of [T24](../T24.md). Abbreviate
`RankThree/PartOne/CTP` by CTP, `RankThree/PartTwo` by II,
`ClassicalInvolution/WeakCT` by W, `ClassicalInvolution/Phan` by P,
`LieType/CurtisTits` by CT and `LieType/Steinberg` by St.
Paths and line numbers in this note are relative to that source.
The ordinary finite group and form calculations cited below use
[General](../../../Transfer/General.md). The two changes of proof
are to use the *finite target* throughout CT, and to give a finite
induction predicate in the gallery argument.

## 1. Inputs and callers

Take $q=2^f$, $f\ge2$, $r$ an odd prime,
$E\le X$ elementary abelian at $r$, and a path of $m\ge3$ subgroups
$K_i$ generating $X$. Require commuting groups at distance at least
two and
$$
 E=C_E(K_i)(E\cap K_i),\quad |E:C_E(K_i)|=r,\quad
 |E:C_E(\langle K_i,K_j\rangle)|=r^2\quad(i\ne j).
$$
Distant groups intersect trivially, automatic from commutation and
trivial centers. Write $A(u)=\mathrm{SL}_2(u)=\mathrm{PSL}_2(u)$ in
even characteristic. $\mathcal L(u)$ means an actual $\mathrm{SL}_3(u)$
or $\mathrm{PSL}_3(u)$, and $\mathcal U(u)$ means an actual
$\mathrm{SU}_3(u)$ or $\mathrm{PSU}_3(u)$. Entries under edges give
the generated pair groups in path order. Bars mean quotient by the
entire center.

| Input | Nodes | Edges | Required model |
|---|---|---|---|
| A | all $A(q)$ | all $\mathcal L(q)$ | $\bar X\simeq\mathrm{PSL}_{m+1}(q)$, also $X$ for $(m+1,q-1)=1$ |
| Sp | $A(q),A(q),A(q)$ | $\mathcal L(q),\mathrm{PSp}_4(q)$ | $X\simeq\mathrm{PSp}_6(q)$ |
| B | $A(q),A(q),A(q^2)$ | $\mathcal L(q),\mathrm{PSU}_4(q)$ | $X\simeq\mathrm{P}\Omega^-_8(q)$ |
| U | $A(q^2),A(q^2),A(q)$ | $\mathcal L(q^2),\mathrm{PSU}_4(q)$ | $\bar X\simeq\mathrm{PSU}_6(q)$ |
| Phan | all $A(q)$ | all $\mathcal U(q)$ | $\bar X\simeq\mathrm{PSU}_{m+1}(q)$ |

The first four rows have $r\mid q-1$. In B require $E\cap K_2$
not to centralize $K_3$, and in U require $E\cap K_3$ not to
centralize $K_2$ (nodes numbered from one). Phan uses $r\mid q+1$.

* `RankThree/PartOne/S12/Final:120–121,185–202` uses A, Sp, B and Phan.
  Under that directory see `Sec138141:76–84,95–130,139–176`,
  `Sec141Struct:375–398` and `Sec1320:435–492`. A occurs with
  three and four nodes, Phan with four and $r>3$. In particular
  `Node126kFinal:91–116` applies Phan at line 112 with $r=5$,
  rank-four $E$, $f\ge2$ and $5\mid 2^f+1$. The A call at
  `Sec141Struct:387–396` has four nodes, $r=5$ and $5\mid 2^f-1$.
  Thus the coprimality clause fails. It is the projective answer
  on the quotient of `lieGenerated` by its center that enters
  the rank argument at 393–396. In the last B use at 479–491
  take the **new** prime and elementary group for
  the same generated target. T22 supplies these inputs.
* II/`Sec21/CurtisTitsBridge:122–226` uses all four CT rows with
  three nodes, $r=3$ and positive even $f$. In II/`Sec21/PhanBridge`
  the call at 108–119 has $r=3$ and odd $f$. Lines 87 and 92 use
  the edge and completion lemmas directly, avoiding the $3<r$
  premise of `ExtPhan`. T23 supplies the chain hypotheses. In
  subgroup calls transport the entire configuration along the
  inclusion of its join. Centralizer intersections and relative
  indices are preserved.

## 2. Getting actual compatible maps

These are the finite calculations used before completion.

* Read CTP/`ExtA:22–130`, `ExtSp:23–116`, `ExtB:29–147`,
  `ExtPhan:17–71` and II/`CTU6/ExtCU:20–90`. Choose a common field
  by finite-field isomorphism, using the quadratic extension when
  needed. The projective kernels in degrees two for linear groups
  and four for the symplectic and special unitary groups are
  trivial by the scalar equations. In degree three take the supplied
  map or compose with projection. Its central kernel has order
  dividing three. Identification of the two-dimensional special
  unitary group with $A(q)$ uses a hyperbolic basis and fixed-field
  entries, as at II/`Sec21/PhanBridge:56–68`.
* In CTP/`LinearEdge:198–226` and `UnitaryEdge:214–247` the lifted
  pair uses only the following splitting. Over a node $A(u)$ the
  preimage has central kernel $Z$ of order dividing three. In the
  nontrivial case a Sylow 3-subgroup of $A(u)$ is cyclic of order
  $3^a$ in a split or norm-one torus, by $|A(u)|=u(u-1)(u+1)$.
  Its generator is inverted by exchange of the eigenlines or
  quadratic conjugation, both determinant one in characteristic two.
  For its lift $x$, a lifted inverter sends $x$ to $x^{-1}z$,
  $z\in Z$. Thus the central element $x^{3^a}$ equals its inverse
  and is trivial. The full Sylow preimage is $\langle x\rangle\times Z$.
  Transfer to this abelian subgroup followed by projection to $Z$
  raises central elements to the index, prime to three. Compose
  with the inverse power to obtain a retraction. Its kernel maps
  isomorphically to the node. Transfer here is the product of
  transversal displacements, multiplicative by reindexing the
  cosets. This also covers $u=4$ without a multiplier theorem.
* The standard pairs then use CTP/`LinearCore:321` and
  `UnitaryEdge:87` with the preceding edge lemmas,
  `SpEdge:118–325` and `SpSwap:92–138` for the symplectic
  orientation, `SuEdge:43–196` for the unitary four-space and
  `SuSpin:66–110` for its two blocks in B. These are finite
  eigenspace, form and change-of-basis calculations. The two
  independent torus tests apply to each edge by restriction.
  The relevant order-$r$ eigenvalues are already in the displayed
  field or its specified quadratic extension, by $r\mid q\pm1$.
  The exceptional interchange in the symplectic pair uses the
  binary Frobenius, bijective on this field. The minus plane uses
  the irreducible quadratic in `SU4EvenField:13–94`. Preserve this
  choice when returning the two coefficients.
* W/`Coherent:141`, `TwistedTorus:117`, `TwistedAssembly:291`,
  CTP/`SpEven:489–521,544–656`, `SpinMinusEven:248–395`,
  II/`CTU6/WeakCT:66–193` and P/`Coherent:195` match the
  identifications on common nodes. All maps including automorphisms
  of the node groups and field automorphisms are on finite tables.
  A path has no final cycle condition. Along it, collect one
  consistent initial segment at a time. One can bound each choice
  by the lists of maps on the given groups. For distant pairs use
  multiplication of the commuting images.

In the B construction the classical Clifford algebra also has an
explicit finite carrier. For an ordered basis $v_i$ use the ordered
square-free monomials. Moving a later letter past an earlier one
adds the polar scalar and repeating a letter gives its quadratic
value. Reduce by length and inversion count. Independence follows
on the exterior space from the operators of exterior multiplication
by $v_i$ plus contraction by $b(v_i,-)$, for upper triangular $b$
with diagonal $Q(v_i)$ and $b+b^t$ the polar form. The operators
satisfy the defining equations, and the largest degree part on $1$
separates the ordered monomials of largest length. Thus dimension
$2^d$ suffices, $d\le8$. Even the algebra and spin operations can
be performed by finite multiplication tables.

## 3. The finite CT extension

For A, Sp, B and U respectively take $K$ to be the ordinary simply
connected classical group in CT/`SpecialLinear:25–32`,
`Symplectic:17–25`, `Spin:84–92` (minus case) and `Unitary:18–26`.
Use their root subgroups and torus factors, finite classical
identifications and ordinary quasisimplicity in these dimensions
and field sizes. What is consumed from CT/`Conclusion:29–45` is the
third clause at 34–39 for **one finite target** $X$.
In W/`Amalgam:251–274`, line 270 applies precisely this clause.
For Sp the call at CTP/`SpEven:519` passes through
W/`LeviRecognition:13–60`. So do B and U, via
CTP/`SpinMinusEven:395`, II/`CTU6/WeakCT:193` and
W/`TwistedAssembly:222–270`. In the common proof
W/`LeviRecognition:28–53` already
constructs homomorphisms on the groups generated by all roots of
each pair support. Restrict them to the Levi groups generated by
the corresponding simple rank-one groups. They agree on singleton
Levis since they agree on the two opposite simple root groups by
`hcompat`. Use the trivial map for the empty set. This supplies
the same compatible family and avoids the separate hypothesis
`LeviConePresented` in `Timmesfeld/RankTwo/Levi:17–23`. In
particular no second general presentation theorem is needed.

Here are details for transferring the surviving extension argument.

1. Use only the relative roots of $A_m,B_3,C_3$. These are the
   differences of distinct coordinate vectors in A, and the signed
   two-coordinate sums together with signed single coordinates in
   B or twice signed single coordinates in C. They are reduced.
   All support tests on simple coefficients and cone tests of
   `LieType/Universal/RootData:14–75` are finite. For an independent
   pair solve a nonzero two-row minor for the two coefficients.
   For repeated roots test the sum of coefficients. Opposite
   roots are treated separately. The values on integer vectors
   outside the root list never enter the relation sets.
   Each pair lies after a permutation or signed permutation in
   support of size at most two. For A move the three coordinates
   together or use two disjoint neighboring pairs. In rank three
   put two coordinates last if the roots live on two, and for two
   overlapping pairs on three coordinates sign them to differences
   along a path. A disjoint singleton and pair go last and first,
   respectively. The Weyl tables are $S_{m+1}$ and signed $S_3$.
2. The reduced lifts of CT/`Reduction:76–110` use shortest words
   of length below the corresponding table order. For clarity,
   independence of the chosen word needs only finite descent.
   Count positive roots sent negative. Right multiplication by a
   simple reflection changes the count by one with sign determined
   by the image of its simple root, since only that positive root
   changes sign under the reflection. If none decreases the count,
   all positives stay positive, forcing the identity by ordered
   coordinates. Thus this is word length. Two distinct final
   descents make every positive root of their rank-two subsystem
   negative. Multiplication by its longest element decreases length
   by the number of these positives, since the other positives are
   permuted as a set. Its two alternating reduced expressions end
   in the two descents. By induction on shorter prefixes, append
   the chosen last letter to link each original expression to
   the corresponding expression with longest suffix. The braid
   then links the two. Only suffixes of lengths two, three and
   four occur. Hence the braid identity of the pair groups
   suffices for the lifts and for the analogous parabolic choices.
3. As in CT/`Reduction:807–829` take the compatible maps together
   with inclusion in $K$, so the target $Y=X\times K$ projects
   back to $K$. For each root choose a Weyl element sending it
   into a simple support and transport the compatible map back
   by the lifted element. The independence calculation is
   `Reduction:467–496,502–611,613–715`. Its inductive predicate
   at 546 is conjugation equality for all elements of a given
   length with the stated simple images, on finite groups. The
   simple torus images and lifts belong to $Y$. Lines 715–744
   now apply the *same* conjugating element to every letter in
   a supported relation. In particular this proves all relations
   on any cone of nonopposite roots, and on each simple opposite
   pair, since all the roots of each such set fit one conjugated
   pair Levi. Lines 745 onward recover the specified Levi maps
   from an extension by generation.
4. The outstanding assertion at CT/`Reduction:54–61` is the
   Steinberg presentation for these root maps $\psi_\gamma$.
   Replace the abstract group at St/`Presentation:18–41` and
   St/`CoreBasic:474–576` by
   $$
     D=\langle (x,\psi_\gamma(x)):\gamma\in\Phi,\ x\in X_\gamma\rangle
       \ \le K\times Y,\qquad \pi:D\to K.
   $$
   Write $D_S$ for the same construction restricted to roots
   in $S$. The source's `RelationsHold` for $S$ is equivalent to
   injectivity of $\pi$ on $D_S$. Indeed positive products of
   generators already form the subgroup by finiteness. A violation
   is detected by a path of length less than $|K||Y|$ to a
   nonidentity element above $1$, deleting repetitions of the
   **pair** of products. In particular the root and rank-one
   groups map isomorphically to their images, all stipulated
   cones lift injectively and $D_\Phi=D$. Maps and inclusions
   of these subgroups give the other properties of
   `CoreBasic:474–576`. This replaces the entire use of the
   free root symbols and the quotient by a normal closure.
5. For the rest of the Steinberg argument use $D_S$ in every
   occurrence of `stSub`. The calculation at `CoreBasic:628`
   lifts the commutator containment in the open cone by the
   injectivity on the closed cone. St/`CoreUnipotent:93–339`
   orders positive roots by height, lifts the positive groups,
   the groups with a simple direction omitted, and conjugation
   by simple representatives. St/`CoreTorus:101–277` uses
   the independent simple torus factors in $K$, the lifted
   rank-one groups and their Weyl representatives to get the
   lifted torus, its injection and normalization. These arguments
   are on the finite root list and its subsets and subgroups
   of $D$. St/`Core:16–206` gives injectivity on the lifted Borel
   and the Bruhat cover by closure under rank-one multiplication.
   For the word between two Borel elements one may record the
   pair (lifted product, action on roots), deleting loops, so
   length $<|D||W_K|$ suffices for Weyl table $W_K$.
6. For injectivity in St/`Core:212–303` an element above $1$
   has middle word with image in the Borel. Its action preserves
   positives by nontriviality of each root group and trivial
   intersection of positive and negative groups. For a nonempty
   word $\rho j$ the prefix $\rho$ sends the simple root at $j$
   negative. At the sign crossing in $\rho=pav$ the suffix $v$
   sends that root to the simple root at $a$. In the lifted
   rank-one group the conjugate of the $j$ representative by
   the lift of $v$ equals the $a$ representative times a torus
   factor (lines 251–260). Thus the lift of $pavj$ differs from
   the lift of $pv$ by a torus element. Induct on the bounded
   length for all such words to put the middle lift in the
   torus. Borel injectivity finishes. Projection $\pi$ is onto
   by generation, so its inverse followed by projection to $Y$
   gives the extension. Finally project to $X$.

This proves the necessary instance of CT/`Conclusion:59–81`. No
claim about arbitrary infinite targets, or about the group defined
by an arbitrary presentation, is used.

## 4. Phan via finite path products

The actual target of CTP/`PhanFour:14–60` is $X$. Put
$K=\mathrm{SU}_{m+1}(q)$ on the identity Hermitian form.
P/`Parabolic:237–279,325–341` gives compatible maps
$\phi_J:P_J\to X$ on the stabilizers of the standard residues for
$|J|\le2$. In P/`Frames:261–335` the chambers are ordered orthogonal
frames of nonsingular lines, and an edge of type $i$ changes the
two neighboring entries $i,i+1$ in their span. By transitivity
choose representatives $s_c\in K$ of the frames, $s_o=1$ for the
standard frame $o$. Label the edge $c\to d$ of type $i$ by
$\phi_{\{i\}}(s_c^{-1}s_d)$. Reversing an edge inverts its label.
On a path of types in $J$, $|J|\le2$, the product telescopes to
$\phi_J(s_c^{-1}s_d)$ for its endpoints. This is the only
invariance under elementary moves that we need.

The source proves two-connectedness by induction on an interval
of types, P/`Residues:119–135` and `SimplyConnected:87–145`.
Its predicate concerns **all** words and existence of homotopies.
Use instead the following bounded predicate at each interval. In
each connected component choose a base vertex and a tree of paths
to all others, and let $a_c$ be the corresponding path products.
Require every directed edge to have label $a_c^{-1}a_d$.
This is equivalent to identity on closed paths by cancellation
and testing the tree path to $c$, the edge, and the reverse tree
path from $d$. Shortest paths in a component have length below
the number of frames. Apply bounded induction on interval length,
recording the test for every interval of that length or less.
Lengths at most two follow from telescoping.

For the step, a run of $\ell\ge3$ types changes a frame on a
nondegenerate space $V$ of dimension $\ell+1$. Project to its first
line. Use the finite connectivity and lift calculations of
P/`FirstLine:19–55,64–127,397–448`. The graph has nonsingular
lines as vertices, two distinct lines adjacent when their span is
nondegenerate. The fibre of a line is connected by the shorter
trailing run. Use paths in the fibre from its chosen frame, with
products $b_c$. The trailing induction gives the prescribed labels
$b_c^{-1}b_d$ there. Change all labels to $b_c\,l(c,d)b_d^{-1}$.
The fibre labels become one, and loop products are conjugated.

For a crossing from line $x$ to $y$, the first two lines before and
after are determined by $x,y$. In their common plane the second
line on each side is the orthogonal complement of the first.
The remaining frame in the perpendicular space can be changed
by a connected sequence of distant types, commuting across that
first edge. Each resulting square has at most two types and hence
preserves the product. Thus every crossing $x\to y$ has a common
new label, and every point edge has a crossing. This is the
finite product version of P/`FirstLine:243–388,450–477` and
`GalleryWalk:253–262,405–456`.

Any point loop supported on a proper nondegenerate subspace
$A\le V$ of dimension at least two has product one. Choose the
initial frame adapted to $A$ and the indicated first line. Lift
the successive crossings inside $A$, changing only its trailing
frame to prepare each crossing, and close inside the fibre in
$A$. The resulting gallery belongs to a run of length
$\dim A-1<\ell$, so the shorter induction applies, exactly the
support reduction of P/`SimplyConnected:19–85`.
It suffices to use this test on a finite set of loops. By
P/`Geometry/Decomp:83–120` the graph has diameter at most two.
Take tree paths of length at most two and test the resulting
loops of length at most five. For a triangle, choose a common
neighbor making the three resulting triangles lie in proper
nondegenerate subspaces, by lines 83–96 there. Each of the
three edge labels therefore equals the two-step product through
the neighbor. Cancellation proves the triangle identity. For
a quadrangle choose a common neighbor by lines 98–104 and apply
the triangle identity. For a pentagon $abcdea$ choose $u$
adjacent to $a,c,d$ by lines 106–111. The quadrangles
$abcua$, $audea$ and triangle $ucdu$ give the identity by
substitution. This also handles repetitions and backtracks
as in P/`Geometry/ShortCycles:107–137`. All products keep their
order. The geometric choices are made on the finite Hermitian
space with $q\ge4$ and
$\dim V\ge4$. This replaces the general walk equivalence closure
of `Geometry/WalkHomotopy:55–78,216–295`. The induced point
labels therefore telescope, proving the step for frames.

Finally let $a_c$ be the product from $o$ to $c$ for the full
interval, using frame connectivity, $a_o=1$. Set
$$
   u(g,c)=s_{gc}^{-1}g s_c\in P_\emptyset,\qquad
   \theta(g)=a_{go}\phi_\emptyset(u(g,o)).
$$
The translated edge has label
$\phi_\emptyset(u(g,c))\,l(c,d)\,\phi_\emptyset(u(g,d))^{-1}$.
Translating a path from $o$ to $ho$ and telescoping gives
$\theta(gh)=\theta(g)\theta(h)$. For $g\in P_J$ choose the path
inside the standard residue. Its product is $\phi_J(s_{go})$,
so $\theta(g)=\phi_J(g)$. This gives exactly the map needed
from P/`TitsChamber:487–517` and agrees on the node groups.
The argument also treats $r=3$ because no step after the edge
calculation uses this prime.

## 5. Readout

In each row the map $K\to X$ is nontrivial and onto by its values
on the nodes. Quasisimplicity of the indicated $K$ gives central
kernel. The full preimage of $Z(X)$ is $Z(K)$, since commutation
with a lift central modulo the kernel defines a homomorphism
from the perfect group $K$ to that kernel. Thus the quotient
isomorphism of CT/`Conclusion:17–27` gives the required projective
map, inverted as necessary. The centers in Sp and B are trivial
in characteristic two, and the center in A is trivial under the
extra coprimality test. Keep the full center quotient in U and
Phan. In B the natural image is the derived isometry group with
the supplied anisotropic plane, as in [Classical §§3–5](../../../B7/Classical.md).
These readouts are finite-field and finite quotient calculations.
They also explain why no use of simplicity of $X$ or of the
ambient $G$ entered the completion argument.

## 6. The even orthogonal calls in the Seitz reduction

Here the target is a finite subgroup $X$ generated by the images in
question, inside the finite ambient table of [T15](../T15.md). Take
$n\ge4$, $q=2^a$, $a\ge1$, and $K=\operatorname{Spin}^\epsilon_{2n}(q)$.
In the minus case use the actual irreducible $s^2+bs+c$ and its
norm plane. There are two sufficient inputs.

* At $q\ge4$ use the weak hypotheses in W/`Spin:65–75` for plus
  and CTP/`SpinMinusEven:248–261` for minus. In plus the $n$ nodes
  have diagram $D_n$. Every edge has a linear standard pair over
  the given field with its two indicated blocks. In minus the
  $n-1$ nodes form a path. All edges except the last have the
  same linear data. The last is a `TwistedB2BlockStandardPair`
  for $b,c$, with the long and short blocks in that order.
  Nonneighbors commute in both cases. Require generation by the
  nodes. The output is an isomorphism $K\to X$ mapping each
  rank-one group onto its node, with the indicated projective
  model for $X$ and trivial center.
* Also at $q=2$ one can start with actual compatible maps on
  all the standard Levis of size at most two as at CT/`Conclusion:34–39`,
  generating a nonidentity $X$. The isomorphism must extend these
  maps. This input requires no reconstruction of a frame.

**Weak to compatible.** For plus, use the tree rooted at the first
node as in W/`Spin:16–49,91–94`, including the fork when $n=4$.
The edge maps from $\mathrm{SL}_3(q)$ have central kernel and
injective restriction to either $\mathrm{SL}_2(q)$ block.
At each vertex the other endpoints of incident edges commute
pairwise. Hence the induced diagonal tori in the common node
agree, for every orientation, by W/`Tree:99–145`. Lines 146–189
choose the common map at the root, then adjust one edge at a
time to its already assigned endpoint while preserving the torus
at the new endpoint. These are finite field and two-block
automorphism calculations, using $q\ge4$. The induction predicate
is existence of simultaneous maps on nodes through depth $d$ and
their edges satisfying the torus and block equations there.
All maps are bounded lists and $d\le n$. The two children at
the fork have independent adjustments because both retain the
same map at the parent.

In $K$, the corresponding edge really is an embedded
$\mathrm{SL}_3(q)$. On three hyperbolic pairs use the natural
action and inverse transpose on the paired coordinates, exchanging
the last hyperbolic basis vectors at the final fork edge. This
uses the identification with the derived isometry group below.
For clarity, in the usual ordering the final simple roots are
$e_{n-1}-e_n,e_{n-1}+e_n$, so this exchange preserves the
shared $e_{n-2}-e_{n-1}$ block. Both edge parametrizations thus
match, with all signs equal in characteristic two. Nonedges
give commuting groups, with trivial intersection by triviality
of their centers. This realizes the finite maps of
W/`SimplyLaced:97–174` and `Timmesfeld/RankTwo/SimplyLaced:226–382`
directly. Restrict the edge and product maps to the Levis as in
§3. The signed presentation used in the more general construction
of the edge maps is unnecessary.

For minus, use CTP/`SpinMinusEven:263–315`. Keep both terminal
block maps. On the long path rooted at its last vertex use
W/`TwistedTorus:117–135`, with the nontrivial torus element
at CTP line 269 and commutation of the short node with the
preceding long neighbor. The path has $n-2\ge2$ vertices, so
that neighbor exists. The same bounded tree predicate suffices.
Lines 323–395 give the actual node injections in $K$, linear
three-block embeddings, terminal six-space embedding and
commuting products. Restrict to Levis as in §3. No presentation
premise from line 321 remains. In either sign the resulting
maps agree on every singleton and at least one is nontrivial.

**Extension.** Apply §3 with CT/`Spin:21–33,60–65,84–92`, using
the finite root, torus and commutator calculations there for
the split and twisted data. The twisted relative system is
$B_{n-1}$ and the split one $D_n$. Here are the changes for
variable rank. In $B_r$ use all signed permutations. Pairs of
roots supported together on at most two coordinates go in the
last two slots. Two overlapping supports of size two on three
coordinates can be signed to differences along a path. Disjoint
pairs go to two separate consecutive pairs as differences, and
a singleton disjoint from a pair goes last with the pair first.
In $D_n$ use even signed permutations. Equal two-coordinate
supports go to the last two slots, where both signs are present.
For overlap on three coordinates correct sign parity using an
unused coordinate. For disjoint supports put a difference first
and a difference or sum in the last two slots, choosing this
last type to correct parity even when $n=4$. These choices put
the roots in a common pair support, including negatives.

There are at most $2^n n!$ Weyl elements and $2n^2$ roots.
Adjacent swaps and the last sign change in B, or the last
signed swap in D, permute the other positive roots. An element
preserving all positives fixes the ordered chamber. In D apply
it to $(n,n-1,\ldots,1)$ using
$x_1>\cdots>x_{n-1}>|x_n|$. The absolute values are forced in
order and parity fixes the last sign. B uses all coordinates
positive. Thus the finite descent in §3 applies, with the same
braid lengths and the same finite group $D$ of pairs there.
No step in this extension requires $q>2$. The Clifford carrier
of §2 now has $q^{2^{2n}}$ elements, still a primitive recursive
bound. The field table, integer root coordinates and all
lists of maps in the construction are bounded in these data.

**Readout.** Use the quasisimplicity and projection to the
stated projective derived isometry group at CT/`Spin:64–65,90–92`
and §5. To see the center test directly, the polar form is
nondegenerate in either sign. Each nonsingular vector $v$
defines the symmetry with direction $v$ by Clifford conjugation.
For independent nonsingular $v,w$, normalize $vw$ to spin norm
one using the unique square root in the field. The product
of the corresponding symmetries minus the identity has image
$\langle v,w\rangle$, by independence of the two polar
functionals. Hence the action of a central spin element preserves
each such plane and, by intersection, each nonsingular line.
Indeed nonsingular vectors span, since for a singular vector one
can add a nonsingular vector in its perpendicular to obtain a
nonsingular vector. Such a perpendicular cannot be totally
singular by its dimension. Preservation of the quadratic value
then fixes every nonsingular vector. An element commuting with
all vectors in the Clifford algebra is scalar. In the ordered
basis of §2, commutation with a polar-dual basis vector deletes
its paired letter in each monomial containing it and gives zero
on the others. Only the empty monomial survives every test.
Norm one forces scalar one. This is the center calculation of
CTP/`SpinCenterEven:14–39` in both signs. Thus the extension is
injective and the projected model identifies the whole $X$.

**Call sites.** Write SR for `LocalAnalysis/SeitzReduction`.
T15 supplies the pieces, their commutation and the required join,
or the compatible family.

* SR/`OmegaPilotGlobalGen:29–81,201–212` and
  `OmegaPilotWeakCT:22–80` restrict every edge map to the join
  since its image is generated by the two indicated blocks.
  The latter uses $a=2f$ for $f\ge1$. Preserve the rank-one
  images for `OmegaPilotGlobal:43–57`. The map at
  `OmegaPilotQ2FieldCTRecog:45–70` has $q\ge4$ and uses the
  split matrix projective derived model, obtained by inversion
  and coordinate change.
* SR/`SymplecticPilotKindOmegaPlus:158–236`,
  `SymplecticPilotKindOmegaMinus:38–67,84–175` and
  `SymplecticPilotThreeGraphOmega:25–108,128–220` use $n=m+3$
  with $m\ge2$ or $m\ge1$. The terminal twisted map also has
  image in the join by generation by its two blocks.
* SR/`SymplecticPilotQ2OmegaCT:19–59,84–122` has $q=2$ and
  uses the second input alone. Restrict the maps to the given
  join `nsGlobal`, nontrivial by lines 84–93. Here the source's
  parameter $n$ gives orthogonal rank $n+2$ with $n\ge3$.
  The label `omegaMinus` calls the **split** datum at 112 and
  `omegaPlus` the **twisted** one at 120. The resulting injection
  into the ambient table is the extension followed by inclusion.
  This gives exactly the sign used by `q2GlobalKind`.



