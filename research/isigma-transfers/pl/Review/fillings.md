# From the two low surgeries and the middle pairing to a marked six-dimensional filling

## Claim and disposition

For every supplied \(C_5(K,w)\), the output at [E:conclusion](../E.tex#L3324-L3347)
meets the numerical hypotheses of [H:filling](../H.tex#L1641-L1671).
This is an application check of the dimension-five part of
[the project](../PROJECT.md). I use E's incoming smooth level, the
normal smoothing and diagram lemmas, and H's PL constructions as stated.
I check what the surgeries do to the marks, orientations, words and
integral chains, including whether the hypotheses of the PL moves are
available. The construction of the shell and the separate proof of the
relative handle theorem are outside this check.

The [original criterion](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L7570-L7605) and
[H lines 78–103](../H.tex#L78-L103) require a connected oriented finite
PL six-manifold, every relevant link identification with boundary rims
marked, a rational PL identification of the whole boundary with the
submitted \(K\), actual tree-loop reductions, and integral paired
chain bases with inverses and a single survivor in degree zero. In
particular neither an abstract vanishing result for the fundamental
group nor a homotopy model of the boundary would finish the proof.
See [H18](../H-record.md#L57), [E's diagram notes](../E-notes.md)
and the [first study](../FEASIBILITY.md#L40-L46).

Two points in the [initial text](../E/initial.tex) needed explicit
justification. At lines 2327–2338 the PL model needs a coherent
orientation as well as charts. At lines 3121–3128 the reverse projection
at a crossing can be a creased PL fan even when the forward projection
is affine. The revised E at lines 2399–2406 and 3220–3230 includes the
solutions checked below. The revised attachment homotopy and boundary
identification also pass the checks. No further hypothesis is needed at
this interface. All E line references below use the rechecked snapshot in
the evidence table.

## The relative data and the two kinds of model

At [E lines 2256–2332](../E.tex#L2256-L2332) the smooth regular level
has an extended product boundary identified with the specified smooth
\(M\) and stably trivial tangent bundle. Select its component at \(M\)
by the finite model (2693–2699). There is only one such component since
the boundary is connected. The compact presentation is retained by
separation of the finitely many components. This choice removes all
additional closed components.

In [E:model](../E.tex#L2354-L2436) the full ambient chart starts with
the common PL normal coordinates \(f_h\) and, at the rim, continues
with \(g_h\) and the remaining independent coordinates. Orient the last
six coordinates to make the full chart positive. All affine pieces in
a small box have the same sign by their perturbation bound from one
invertible linear map. Changes preserve \(f_h\), so their matrices have
identity on the normal quotient and positive determinant on the fiber.
On a wall containing an open part of the fiber use either adjacent
full-dimensional extension after common subdivision. The restrictions
agree there. This gives coherent facet signs by rational determinant
tests. The half-space cut \(g_h\le0\) marks the rim. H:charts converts
these charts to the link data for **every** nonempty face, carrying
the boundary sublink to the model boundary. Either global orientation
works for H. One may reverse it to agree with a specified generator
from \(K\).

The low surgeries take place strictly in the interior. Their smooth
output still has the same marked \(M\) and a stable frame. Therefore
[E:boundary](../E.tex#L2438-L2509) applies again to the final smooth
model. Its map \(P_hG\) goes from the PL union with original ends to
\(\partial X_h\). In the comparison coordinates of \(J\), tangent
projection of this map and of the reference graph each differs from
identity by a small Lipschitz error. Invert the latter on a smaller
box, using the fixed separation and the larger boxes for the common
sheet. This gives local injectivity and coverage on the chosen finite
cover. Separated pairs remain distinct. The rational PL inverse and
the original PL identification of that union with \(K\) give the
required matched subdivisions. The homeomorphisms \(J,J_h\) serve to
prove the estimate. The boundary identification saved in the filling
is the rational PL one. It need not send a vertex to a vertex before
subdividing.

A different construction, [E:cylinder](../E.tex#L2567-L2689), transports
only chains and paths. It uses the **same** marked exterior \(A\) with
each union \(B\) of products and common rim list \(L\). For the
simplicial approximation \(F\) of the actual attachment \(a\), insertion
of the homotopy and its reversal fixes \(A,B\). In the mixed-poset
model \(P\), the prism retracts to \(A\) and reads the other end by
\(F\). For the revised comparison at lines 2660–2675, split the
\(L\)-weights of total \(s+m\) after mass \(2m\), where
\(m=\lambda\min(s,1-s)\). The resulting weights are nonnegative, sum
with the \(x\)-weight \(1-s-m\) to one, and remain on a chain because
\(x\) precedes the prism. They start at the identity. At \(\lambda=1\)
they give the claimed two branches of the composite. On \(s\le1/2\)
use the unnormalized \(L\)-weights multiplied by \(1+\lambda\).
On \(s\ge1/2\) use the unnormalized \(A\)-weights multiplied by
\(1-\lambda\). This checks continuity with moduli at both ends.

Thus for \(N=P\cup_{\operatorname{sd} L}\operatorname{sd} B\) the triple
\((N,P,A)\) gives \(H_k(N,A)=H_k(B,L)\). A chain \(c\) in \(B\) with
boundary on the rim has connecting image \(a_*[\partial c]\) with
the displayed positive sign. Indeed \(\partial c\) in \(P\) is sent
to \(F_\#\partial c\) by the retraction. Relative to \(A\) one can
subtract the prism taking this rim chain from \(F\) to inclusion.
There is no demand that \(F\) embed the rim or that \(N\) be a PL
manifold. Compact homotopies read back by the open-star and prism
comparisons give the same calculations in the actual manifold models.

## Old and new products

For the replacement at an embedded \(S^r\), write
\(B^-=S^r\times D^{6-r}\), \(B^+=D^{r+1}\times S^{5-r}\) and
\(L=S^r\times S^{5-r}\) per component. The relative cell of a sphere
simplex times the disk has only its side incidences modulo the rim,
with the sphere simplex first. Filtering by these cells gives precisely
the shifted sphere chain complex. The disk over a point is a primitive
generator in the lower listed degree. The oriented whole product is
one in degree six.

| \(r\) | Nonzero degrees of \(H_*(B^-,L)\) | Nonzero degrees of \(H_*(B^+,L)\) | Rim edge group |
| --- | --- | --- | --- |
| 1 | 5, 6 | 2, 6 | \(\mathbb Z\) |
| 2 | 4, 6 | 3, 6 | trivial |
| 3 | 3, 6 | 4, 6 | trivial |

Each entry in a listed degree is one \(\mathbb Z\) per product.
In each round \(H_0(A)\to H_0(X^-)\) is an isomorphism since the
old relative groups in degrees zero and one vanish. The exterior is
therefore connected. Attaching the new pieces along connected rims
preserves connectedness. Empty lists mean identity operations.

For \(r=1,2\), [E:low](../E.tex#L2813-L2923) uses normal rank
\(6-r>r\), since the tangent bundle of the ambient space is stably
trivial and \(TS^r\) plus its radial line is trivial. In removing
stabilizing lines every last-column map lands in a sphere of dimension
at least \(6-r\). Omission of a point and transport along the
contraction trivialize the actual bundle and also deform a frame
discrepancy into the normal rotation block. Under
\((x,z)\mapsto(x,R(x)z)\) its extra derivative in the \(x\)-direction
is zero at \(z=0\). Choose the inverse block on the side of the handle
frame. Contraction in the disk fiber then makes the new discrepancy
null on the whole attaching product. Extend it across the handle by
the nullhomotopy in the radial variable, using a constant end before
the origin and using the attaching product formula in a short collar
first. The transverse line to the outgoing face supplies the extra
stable line. The construction leaves the original boundary collar
untouched. The two disjoint-family rounds preserve the input for
E:model. There is no frame extension requirement for \(r=3\).

### Tree words and the degree-two calculation

The old rim inclusion induces an isomorphism to the old product
edge group for all three rows. This statement comes with derivations.
Commute paths across product rectangles, contract the disk factor
and reduce the simply connected sphere factor by its triangle
diagrams. For \(r=1\) read the remaining circle path by its signed
winding using the interval lift. In the strip presentation the graph
with one exterior vertex, one vertex per product and one edge per
product is a tree. Replace each old product letter by its rim word.
The inverse substitution on relators is provided by the same
rectangles and contractions. Thus \(A\to X^-\) gives an isomorphism
with explicit word substitutions, without a group word problem.
See [H:strips](../H.tex#L349-L427).

In round one take every fundamental edge loop of the initial tree.
The changes to disjoint smooth representatives give free homotopies.
Their base paths conjugate the old generators, and projecting a parallel
circle in the old product gives the central circle. Each old generator
thus becomes a conjugate, possibly inverted, of its rim circle after
the inverse substitution to \(A\). In \(B^+\) the circle bounds
\(D^2\times\{p\}\). For a tree generator of the new complex reduce
it first to an exterior word, write its old image in the initial
tree generators by inserting tree paths, and substitute back these
rim derivations. The comparison homotopies supply the inverse
composites on letters. This produces actual lists of constant,
reversal and triangle operations, including after subdivision.
In rounds two and three both products and rims are simply connected,
so the same substitutions carry the reductions through with no new
relation needed. Tree reductions also give \(H_1=0\) by decomposing
a one-cycle into tree loops and taking the triangle chains.

In round two compute integral generators in the **post-circle**
model, retaining torsion generators. [E:bottom](../E.tex#L70-L79)
applies at \(t=2\) because of the just obtained reductions. For the
disjoint representatives, the old relative groups in degrees two
and three vanish, so the exterior carries precisely this \(H_2\).
The new degree-three relative disk generators have boundaries the
parallel spheres in that exterior. In the old product even a twisted
section \(x\mapsto(x,R(x)p)\) contracts fiberwise to the central
sphere. The connecting map is onto over the integers, including on
torsion. A surjection here may have a kernel, and no primitivity of an
individual sphere class has been assumed. Exactness gives \(H_2(X_h)=0\). E:bottom
now fills every two-sphere diagram and applies at \(t=3\).

## Dual blocks, signs and the primitive half-basis

In [E:middle](../E.tex#L3148-L3230) the dual block of a \(p\)-simplex
is the cone on its subdivided link. For a boundary simplex the
additional part of its rim is the cone on the boundary of that link.
This part already lies in \(\partial X_h\) by the marked link condition.
The remaining faces are blocks of cofaces. Relative to the preceding
stage and \(\partial X_h\), the filtration by block dimension thus has
one ball-pair generator per block in the indicated degree. Oriented
flag sums take these to the relative generators of the simplicial
filtration. The pair sequences over seven stages give the claimed
duality. For the incidence at \(\sigma^p<\tau^{p+1}\), the outward
normal on the block is minus the outward normal of \(\tau\) at
\(\sigma\). Moving it across the \(p\) simplex directions gives
\((-1)^{p+1}[\tau:\sigma]\). This degree sign preserves kernels and
images.

Under last-vertex projection a surviving top flag over \(\sigma\)
adds successively larger vertices. Hence the first \(p+1\) vertices
are exactly \(\sigma\), and the output is the back face with the
coefficient of the front face and the top orientation sign. For
the subdivision comparison on a simplex, write \(h\) for a contraction
to a vertex with \(dh+hd=1-\pi\). A contraction on the tensor square
is \(h\otimes1+\pi\otimes h\) with the graded tensor convention.
This supplies the carrier fillings for the two diagonal maps,
also in the boundary subcomplex. Thus the sign formula can be used
on product subdivisions even if the original vertex order differed.

Orient a tube by the normal disk first, followed by its given central
sphere \(x\). Pull back a relative disk cocycle of evaluation one and
extend it by zero to the exterior. This is a cocycle since the
restrictions on the common rim vanish. In product shuffles its front
evaluation can survive only for the three normal steps first. The
remaining three sphere steps give the central class after retraction
of the tube, with coefficient one. Thus its absolute cohomology class
is dual to the image of \(x\) in relative homology. Evaluation on a
transverse \(y\) counts the degrees of projection of the small patches
to the normal disk. Shrink the tube off the compact complement of the
crossing boxes. Each such patch projects homeomorphically onto the
small disk with its boundary going to the rim.

Here is the reverse sign check in the coordinates of
[H:skew](../H.tex#L706-L720). Use the fixed normal and fixed core
axes, positively ordered. In moving core and moving normal coordinates
the map is
\[
                      (u,z)\longmapsto(Au+a(z),b(z)).
\]
The forward sign is \(\operatorname{sgn}\det A\). On the fixed core
the reverse normal projection is \(b^{-1}\), since
\(u=-A^{-1}a(z)\). Its degree is the common sign of the fan \(b\),
read at a point interior to an image sector. The product of these
signs is \(-1\), since the moving coordinates here put the core
before the normal, exchanging two triples. This verifies skew symmetry
also for a crease. For the diagonal take two transverse copies of the
same class. The resulting integer equals its own negative, hence is
zero. No mod-two inference is needed.

Put \(X=X_h\). Its boundary is an integral homology five-sphere so
\(H_3(X)\to H_3(X,\partial X)\) is an isomorphism. Evaluation
\(H^3(X)\to\operatorname{Hom}(H_3(X),\mathbb Z)\) is an isomorphism.
Indeed \(C_3\to B_2\) splits since \(B_2\) is free, so a functional on
cycles vanishing on boundaries extends to \(C_3\). A cocycle zero on
cycles factors through \(B_2=Z_2\), which splits off \(C_2\) because
\(B_1\) is free. It is therefore a coboundary. Duality now makes the
finitely generated middle group free and its pairing unimodular.
For a basis vector \(a\) the row of coefficients of \(a\cdot-\)
is primitive, by the inverse matrix. Solve \(a\cdot b=1\) and use
\[
                         x-(x\cdot b)a+(x\cdot a)b .
\]
This kills \(a,b\), has image orthogonal to both and fixes that
orthogonal summand. Compute a basis of the image by integral
reduction, retaining the operations and inverses. The two-by-two block
has determinant one, so the complement is again unimodular. The rank
drops by two. This gives an integral basis \((a_i,b_i)\) with the
indicated symplectic matrix, also covering rank zero.

## The marked middle surgery and final chains

At [E lines 2511–2565](../E.tex#L2511-L2565) and
[2927–3146](../E.tex#L2927-L3146), the order of choices matters.
The model and its projection margins are fixed before the representatives.
A mapped Whitney disk need not have stayed in the smaller reserved core.
One may push every finished smooth tube back inside by the same inward
collar embedding. If the deleted width is \(d\), choose the collar
coordinate \(r\) positive inward, a cutoff \(\chi\) equal to one near
zero, and \(\delta>d\) with \(\delta\|\chi'\|_\infty<1\), possible by
the initial choice of short width. Then
\(r\mapsto r+t\delta\chi(r)\) is strictly increasing and unchanged
at the inner end. This homotopy from the identity preserves all central
classes and leaves room for a slightly larger normal cube. For inverse
Lipschitz bound \(L\) of the tube \(A\), the estimate on the PL
approximation is
\[
 |\Delta(P_h A'-A)|\le
 \left[\tfrac18(1+\tfrac18)+\tfrac18\right]|\Delta A|
 =\tfrac{17}{64}|\Delta A|.
\]
Hence the fixed projection is sufficient even for very large \(L\).
The homotopy back by \(J_h^{-1}\) gives the correct oriented class.
The larger product supplies an exterior prism collar of the smaller
one, by the interior link test in the closed double.

Realize the \(a_i\) individually. The two-connectivity above, E:bottom
and E:threesphere apply to a whole list. For the skew calculation one
can first use a finite family for a basis and its copies, then a second
family for the chosen \(a_i\). The basis operations themselves are
numerical. In the resulting PL problem the \(a_i\) have zero pairings.
After avoiding previous finite crossing sets, opposite points can
be paired with arcs avoiding the remaining crossings on their sheets.
The two-arc loop bounds a mapped disk by the actual tree reductions.
Push any contact with the ambient boundary off it by a sufficiently
short collar fixed at the loop. [H:whitney](../H.tex#L910-L927) is
used with \(p=q=3\) in dimension six. The other sheets have dimension
three and miss the arcs, so its marked avoidance clause applies. One
can choose arcs anew for each deletion. Each move preserves the
selected sheet class by its isotopy, transports its tube, preserves
the other crossings and is supported off the outer boundary.
The finite crossing count drops by two. Shrink the disjoint cores'
tubes by rational separation, preserving their collars.

Let \(Y\) be the closed exterior. In the old pair sequence the map
\[
 H_3(X)\longrightarrow H_3(X,Y)=\mathbb Z^g
\]
has coordinates \(a_i\cdot-\) with the chosen disk signs. It sends
the \(b_i\) to a signed basis and has kernel the primitive span of the
\(a_i\). Since \(H_4(X,Y)=0\) and \(H_2(X)=0\), the inclusion embeds
\(H_3(Y)\) onto that kernel and \(H_2(Y)=0\). The parallel copies on
the rims map to precisely those generators. In the new pair
\((V,Y)\) the boundary from degree four sends
\([D^4\times\{p\}]\) to these copies up to sign, an isomorphism.
Thus \(H_2(V)=H_3(V)=0\). The path calculation above gives the
trivial edge group with reductions. Orient each \(D^4\times S^2\)
to oppose the induced rim orientation from \(Y\). The gluing is along
the actual product parameterizations. Matched subdivisions and
collar charts give interior links across the seam and retain marked
links at the whole original outer boundary. Transport the PL map to
\(K\) by common subdivision.

For the upper degrees, duality and the same cochain splitting with
\(H_1(V)=H_2(V)=0\) give \(H_4(V)=0\) and
\(H_5(V,\partial V)=0\). The coherent relative fundamental chain
has boundary the coherent cycle of the **single** outer component,
each boundary facet occurring once. This cycle is primitive in its
free cycle group, since a coefficient is a unit and there are no
six-chains in the boundary. Thus the map
\(H_6(V,\partial V)\to H_5(\partial V)\) is a unit and \(H_6(V)=H_5(V)=0\).

A second check uses the relative products alone after applying
this upper-degree argument to \(X\). Then \(H_6(Y)=H_4(Y)=0\), and
the old connecting map \(H_6(X,Y)\to H_5(Y)\) is an isomorphism
with generators the oriented rim cycles. The new map
\(H_6(V,Y)\to H_5(Y)\) has the same generators up to signs, hence
is again an isomorphism. Together with the degree-four isomorphism
this gives all three upper vanishings, including when \(g=0\).

Finally use [H:chains](../H.tex#L429-L458) on the actual triangulation.
In positive degree take a basis of \(B_k=Z_k\) and lifts of the chosen
basis of \(B_{k-1}\). In degree zero use \(B_0\) and a root vertex of
augmentation one. These lists are integral bases by applying the
differential first and then reducing in its kernel. They give literal
unit pairs, and the unimodular computations supply two-sided inverses.
Together with the tree derivations and boundary data this supplies
each item of H:filling. The two smooth rounds have fixed depth with
simultaneous choices on the given lists. The remaining PL, word and
matrix steps have finite checked states. The predicate for the filling
and its conversion under \(C_5(K,w)\) are numerical, so the final
implication has the input form of [PL:cons](../high.tex#L76-L99).
This does not require a choice of smooth names in the transferred
sentence.

## Evidence

The principal working texts and original source were checked at these
SHA-256 hashes. The [public surgery argument](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L9806-L9893) and
[middle calculation](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L10058-L10205) give the earlier argument.
The strip elimination and the explicit signs above check the weaker
arithmetic version at its actual calls. I rechecked the intervening
revision against the final snapshot listed below, including the inward
collar push (3124–3132), the smooth domain of the last-column argument,
active boundary weights and the disjoint joining arcs (3266–3271).
For the last change, intersecting segments on disjoint pairs of endpoints
would put four of the moved points in a plane. Pulling back the segments
uses a chart of the individual sphere, preserving the actual crossings.

| Text | SHA-256 |
| --- | --- |
| [PL spheres v1.29.0](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex) | 0F1EDEE9489E4CBB4AB3DEB35902567E793F4118B4D8DB639C57415195CE1090 |
| [E initial](../E/initial.tex) | 1309542D9F86A7FEC49C1C498B6303CFE7738754CC478F29350B7FA40229E937 |
| [E intervening revision](../E.tex) | CD146369FCB823BE6D9ACF3D0DF93E7C4BA3BC2A616C8D9469A6119E9749AE96 |
| [E rechecked](../E.tex) | AF2BE940A5206AE22C27985AF24B900EC94831D6280CE30189F3C55746A14888 |
| [H](../H.tex) | 1BF326E1AD83300EDC0595356BD0B72F514A8323B762DA3095700836898D46DF |
| [Arithmetic introduction](../high.tex) | 4BF00A8EB00E79CAF32E53024655E6309B3408AE63EEB443BD714487ADF7E916 |
| [H record](../H-record.md) | 3223ACBD5EF6CC49606E54142015A2A710330B49FEB9FA4D3A080029F8B708DE |
| [H18 rechecked, unchanged](../H-record.md#L57) | D1E99C41FA234AA249AC6889D2BFF7D706D15C21EAE33F530CC0FB901735A0DB |
| [E notes](../E-notes.md) | F07470FD5E782A1EC1E938654E9D2152B7F79BE00D92E405A6016F432D05452C |
| [Project](../PROJECT.md) | 6C6F4F22EB544198E84751FE90D24F4B60EE65646706F04A436945BF8E5A9E3F |
| [Feasibility](../FEASIBILITY.md) | 8EDF670DD07D1822854915EA74524CED5B245CB5A7787E9FE999B8C569295C5E |

No computer calculation is essential to these mathematical checks.
This is the interface review, conditional on the cited incoming
constructions at the stated domains.
