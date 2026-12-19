# Uniform charts, marked collars and conversion to bistellar traces

Independent application check, 19 December 2026. The question is whether
the finite PL operations shared by the dimension-three, four, five and
higher arguments work in $I\Sigma_1$ when all input lists and the
dimension can vary. The [high-dimensional proof](../H.tex) supplies
the constructions. The [working notes](../H-notes.md) and
[feasibility study](../FEASIBILITY.md) identify the danger in a
dimension induction on all numerical instances.

**Result.** With the boundary and metric clarifications below, the
constructions in `H:charts`, `H:collar`, `H:stellar` and `H:moves` admit
the asserted induction on checked finite data. In particular, the
collar and ball-exterior arguments use *two separate* preparations of
strictly lower-dimensional requests. A new boundary extension depending
on a previous answer causes no further descent. For ordinary moves the
number of prepared requests bounds the total exchange count even before
the answers are assembled. These conclusions give the interfaces in
CC.6. They do not certify any analytical extraction, comparison of
algebraic invariants, smoothing or handle-cancellation argument.

## CC.1. Inputs and changes

SHA-256 below is for UTF-8 with LF. Interval digests include the last
line break. Stable TeX labels identify the passages if later additions
move their line numbers.

| Text checked | SHA-256 |
| --- | --- |
| [H as a whole](../H.tex), 1717 lines, with the two clarifications | `1bf326e1ad83300edc0595356bd0b72f514a8323b762da3095700836898d46df` |
| [H, lines 1–346](../H.tex#L1-L346), through marked blocks and exteriors | `8997f8660836377536db4afb2c4bcdc86c162f385a3a13d69b1d9d7c7e38440d` |
| [H, lines 523–691](../H.tex#L523-L691), move conversion | `54eeb2547d9ef274705a19eaef10095fae5738dd4d284853dbfb783cb2e62d4c` |
| [H, lines 1594–1717](../H.tex#L1594-L1717), terminal applications | `afb862d23bac4c8e13d169e3e8b1a62bc5bb5ca6455561c239b498abfb746dae` |
| [B, lines 1–645](../B.tex#L1-L645), PL interface, including the comparison and cutting argument | `3dba53339a2c888406fbe9703984306f2aa27616b1fcd0c5eb2a6934d26df048` |
| [B, lines 662–695](../B.tex#L662-L695), orientation at the degree calculation | `4f2e5dfe0e4bb3115ec5d9d7ef6809d2bd037d9995269a35d266d02e0b39b226` |
| [C, lines 1–45](../C.tex#L1-L45), four-dimensional predicates | `1768be874f85356ca93ac4f73ac217f489bb31bab4db351a87b067819d30b991` |
| [C, lines 391–474](../C.tex#L391-L474), chart transport | `60b902d49eb74b4f5996e94b4b4e65fb82d92c8ed7170dd16022477adfb59654` |
| [C, lines 975–1005](../C.tex#L975-L1005), fixed-certificate application | `917056c9e704fdaaefaa3e8b340f9542aca33eb7a3ab6dbaaef8a02d539a359a` |
| [D, lines 15–38](../D.tex#L15-L38), change-of-presentation requirement | `02033ab900bf995f7e9db3f2d9857f8c316a4ad26d89a10abbb0f88553f2fd4c` |
| [E, lines 21–55](../E.tex#L21-L55), diagram collars | `1093980521c395dce4715c44604ac137e82322aafbe70a4caefdf7d53a078b29` |
| [E, lines 1971–2245](../E.tex#L1971-L2245), shell interface | `77989d2ab6f2af64f3e60e5a2a4ed7efac940c7dfc719c841ef0e7b8ed65b4db` |
| [H, record lines 82–139](../H-record.md#L82-L139), recovered prefix and path restriction | `34410d0aa6fc304aa37aa84ba1077b1b35c926f1c4707bb6377cda5713302376` |
| [H working notes](../H-notes.md), rows and nonconvex overlap argument | `55b8a9885478ea10e60debaecb445b1caeca4c68791db7ea4998a3fb5952bed2` |
| [L](../L.tex), §1.1 on numerical induction | `b518e119f1853a69661385f941725e9f6c3934cb685c5971c2b596de9474e0c3` |

The public mathematical inputs are pinned at revision
`6edd00c8bd8b5f804e899241593ad09293353378`.

* [PL4, v1.27.0, §3][p4] gives the rational fan, block, exterior and
  lifting constructions. The source SHA-256 is
  `73717fffe1804ad89d16212d8a245fcab9a5a37400b8c259a1a33867fd35ac6e`.
  [Its §32][p4m] specifies what further changes of presentation are
  required for the punctured-manifold application.
* [PL spheres, v1.29.0, §§1–2][ps] gives the tests and the earlier
  interchange proof. The source SHA-256 is
  `0f1edee9489e4cbb4ab3deb35902567e793f4118b4d8db639c57415195ce1090`.
  The [old ledger, HU-01–07][hu], SHA-256
  `3422e269803484f7364a0df39efe385673fa651a37b41a95172cd28442b3fc63`,
  is explicit about using full PA. [PL-PC02–03][pc], SHA-256
  `c47dd0e5ba0f683bc50c9d85385dd617c0e5ede156150cedd2ba0c93ac55a458`,
  supplies the earlier link restriction argument.

For version tracking, the earlier application checks used the working
C 391–1019 (`3d1b577e66e8fd204cbf46fba3e7ca0ae66ee55b7c5ccaa907319a20323170d3`),
D 15–37 (`8474390df5e629ecd1238a625ca367c43aeb1ae2cd273d5dd68fa9c2e371dea4`),
[initial E 1–165](../E/initial.tex#L1-L165)
(`5c7fea0703017c781a37bfe55b689845615eef14bc518ba79ab080ce4079cf44`)
and [initial E 1946–2193](../E/initial.tex#L1946-L2193)
(`d007a4494ed98ce2fa36819ae99b935e873eb04e3fbc6e1f47485c7ff66ed972`).
CC.6 uses the rechecked passages in the table.

The [recovery instructions](../H-record.md#L82-L105) applied to
[initial H](../H/initial.tex) recover exactly the earlier 1,565 lines
through H:product. I checked the 84,520-byte reconstruction against
the original working digest
`f8162e1a556a0949112e358286f44bc189b75996e50fe89301be2b179671d031`.
Two points warranted explicit treatment.

1. A bound on slopes on separate pieces need not control a chart
   change on their nonconvex union. On $[-2,-1]\cup[1,2]$ take the
   identity on the first interval and translation by $M>0$ on the
   second. Every slope is one but the secant between $-1,1$ has ratio
   $1+M/2$. The repair from HU-02 is now in [H, lines 131–140](../H.tex#L131-L140).
   I checked it on the compact overlaps used in `H:position`, including
   inverse changes. It also applies to a fixed polyhedral shell in `E:fan`.
2. The return from a collar request should specify the two patches of
   the boundary of the remainder. [H, lines 233–238](../H.tex#L233-L238)
   now require its frontier to go to $S$ and its remaining boundary
   patch to $T$. The exterior is explicitly the closure of the complement,
   possibly empty. The given collar absorption proves the stronger marked
   assertion, as checked in CC.4. No further TeX repair to these clauses
   is needed.

## CC.2. Arithmetic of the finite tests

Use numerical lists of rational inequalities, subdivision vertices with
their carriers, incidence tables and affine formulas. A map of marked
polyhedra has a domain and target subdivision, and its inverse if it is
to be an identification. Equality on any prescribed subpolyhedron is
tested on a common refinement. An isotopy also has the interval coordinate
fixed. All of this is checked on a supplied finite record. A sphere or
ball model is a subdivision identification with the standard boundary or
simplex, including the rim of a ball. There is no search for an
unwitnessed manifold type in an input test.

For the list calculus see [L, §1.1](../L.tex#L100-L159). In particular
an induction on a bit computed by a fixed primitive recursion can be
written as induction on existence of a computation yielding that bit.
For [H:rows](../H.tex#L50-L76) fix the initial request, include each
row, each parent's next-row interval and the numerical preparation
witnesses, and check every rank inequality. The assertion that the
first $i$ rows have been recorded thus has one leading existential
block. The inner induction adds one prepared parent at a time. The
empty last row follows from the strictly decreasing rank on a path.
The upward pass uses the same offsets, recording checked answers.
It is essential that the test on a child answer be enough to justify
its use for **every** answer passing that test.

Here is one way to keep elimination in the same language. At one
step record every lower-upper comparison of the eliminated coordinate,
preserving strictness if either inequality is strict, and keep the
zero-coefficient constraints. Given any satisfying tuple, projection
gives a satisfying tuple at the next stage by the paired comparisons.
Conversely a given shorter tuple lifts by the midpoint of distinct
finite extremes, the common endpoint if allowed, a point one unit
beyond a lone extreme, or zero if there are no bounds. Apply the two
passes to actual tuples, saving their projections or lifts. This needs
no induction on an assertion about every tuple. The empty final tuple
tests feasibility. Boolean combinations are reduced to the list of
sign patterns. In particular a proposed coverage is tested by searching
for a feasible cell of the difference.

The vertex calculation for a bounded cell can use simultaneous chord
splitting. At a nonvertex choose a rational kernel direction of the
active normals and take both extreme points in that direction. A new
active normal with nonzero derivative on the direction appears at
each end, raising the rank. Both children are computed before any
convex representation is used. At most the ambient dimension many
rows of splits are needed for the given point. Closed bounded cells
therefore admit linear minimization by their rational vertices.
Project the maximum-norm distance inequalities to obtain the distance
function on affine cells. For a finite open cover relative to the
compact polyhedron, the maximum of the distances to the closed bad
sets is strictly positive everywhere. Its minimum over these cells
is positive. This yields a rational mesh without a compactness axiom.
Use distance one for an empty bad set and cap the other distances at one.

For a PL map on compact pieces, cut each product of two pieces according
to which signed coordinates give $s=\|x-y\|_\infty$ and
$t=\|f(x)-f(y)\|_\infty$. These two quantities are affine on each
cut product. Take the maximum of one and the ratios $t/s$ at all its
vertices with $s>0$. At the other vertices $t=0$ by agreement. Convex
combination now gives $t\le Ls$ throughout. The computation for the
inverse uses its own affine pieces. This proves the cross-piece estimate
used in CC.1, even when the segment from $x$ to $y$ leaves the domain.

## CC.3. Local links, chart quotients and traces

For [H:charts](../H.tex#L78-L210), near a point of the relative
interior of a face $\sigma$ the coordinates outside $\sigma$ are
the cone on the link. Solve for one coordinate on $\sigma$ by sum
one. The others are free in a sufficiently small box. A vertex link
model gives a conical chart on the open star. With $v$ vertices the
closed parts where the given vertex coordinate is at least $1/v$
cover the complex, so even compact chart buffers can be supplied.

In the opposite direction take a full-dimensional cell of the chart
restriction to $\sigma$ in its relative interior. At an interior
rational point linearize each incident affine piece by translation.
Its cone is the intersection of the active homogeneous half-spaces.
Each such cone has the tangent space of $\sigma$ in its lineality
and every incident linear formula agrees there. The inverse maps on
the matched cones give the inverse modulo this space. On the source
take the section where the sum of the transverse vertex coordinates
is one. In the target quotient take the cross-polytope section, or its
half with equator marked. On a common subdivision of the resulting
fans match the section points on corresponding rays and extend affinely
over the simplexes. This avoids claiming that pointwise normalization
on an arbitrary section is PL. A full quotient of dimension zero
gives the empty link, one of dimension one gives both points, and a
half-line gives one point with empty rim. The same procedure with an
edge chart for $S,T$ marks both hemispheres and their seam in the
boundary of the link ball at a face of the seam.

For connectedness by ridge adjacency, store the relation on the
**given** facets incident to each face. In codimension one the two
incident facets of an interior ridge are adjacent, with a single
incident facet at a boundary ridge. In higher codimension join link
vertices by reading paths in their positive-dimensional sphere or
ball model. The facet stars of these vertices have already been
treated at larger faces. Thus the descending traversal works on a
fixed finite table. Segment and facet signs transport by determinants
on common subdivisions, with outward normal first at a boundary.
This transports a supplied orientation. It does not assert that
all connected manifolds are orientable.

There is also a direct verification for the supplied link traces,
using [PL-PC03][pc]. In a trace of dimension $D$ take a nonempty
face $F$ with $|F|\le D$. Transport it through relabelings. At an
exchange $A\to B$ the following operations on its link suffice.

* If $A\subseteq F$, write $F=A\cup G$ with $G\subsetneq B$ by
  the exact link of $A$. Its link is already $\partial(B\setminus G)$.
  End the link trace before $F$ disappears, with a final relabeling.
* If $F$ survives in $A\cup B$, put $A'=A\setminus F$ and
  $B'=B\setminus F$. Both are nonempty and
  $|A'|+|B'|=D-|F|+2$. The face $A'$ occurs in the link, since
  $F\cap B$ is proper in $B$. The face $B'$ is absent there, since
  $F\cup B'$ contains $B$. The link of $A'$ in the link of $F$ is
  $\operatorname{lk}_K(A\cup(F\cap B))=\partial B'$. Intersecting
  the deleted and inserted faces with the condition of containing
  $F$ gives exactly this exchange in its link.
* If $F$ has a vertex off the support, its link is unchanged.

At the original final simplex boundary the surviving link is again
a simplex boundary. For a face of the original certified complex
with more than one vertex, remove one vertex and use the supplied
trace in that vertex link. At a facet the link is just the empty
face. These passes have at most the supplied trace length plus one
step each and can be run for all faces by numerical list induction.
In particular no lower-dimensional Poincaré assertion enters.

## CC.4. What the patch and exterior procedures return

First take a common triangulation with $S,T,E$ as subcomplexes and
the product edge charts recorded. The next statements about blocks
refer to that triangulation. Write $H_K(\sigma)$ for the order
complex of flags containing $\sigma$. For any subcomplex $Y$ of $K$,

$$
 H_K(\sigma)\cap Y=
 \begin{cases}
 H_Y(\sigma),&\sigma\in Y,\\
 \varnothing,&\sigma\notin Y .
 \end{cases}
$$

Indeed a flag vertex is a barycenter giving positive weight to every
entry of the flag. The carrier of a point in the block therefore
contains $\sigma$. If the point lies in $Y$, all flags with positive
weight belong to $Y$. The identity applies also to the two unions
$N,R$ with the corresponding restricted marking.

Color the vertices of the first subdivision according to membership
in $S$. In a mixed simplex the union of dual blocks of one color is
the locus where a barycentric coordinate of that color is maximal.
This follows by sorting coordinates and reading the flag of initial
segments. The two parts are cones from the barycenter over their
boundary parts, since the order of coordinates persists along a ray.
Cone the already matched boundary from a point of affine color height
$1/2$. The resulting cut has a product collar by the common face order
of the levels strictly between zero and one. At a point on the cut,
the height is nonconstant along its minimal carrier, so it is one of
the free coordinates in CC.3, also on a boundary carrier. This
explains the simultaneous restriction to old subcomplexes and the
product charts at a rim.

**Patch pass.** Split a flag at $\sigma$ into lower and upper flags
with empty flags allowed. This gives $D_\sigma\times B_K(\sigma)$ as
in [H:blocks](../H.tex#L257-L272). Sorting the partial sums of the
two barycentric coordinate lists realizes the product triangulation.
For $\sigma<\tau$ splitting at both entries gives

$$
 H_K(\sigma)\cap H_K(\tau)
 =D_\sigma\times H_{\operatorname{lk}_K\sigma}(\tau\setminus\sigma)
 =H_{\partial\tau}(\sigma)\times B_K(\tau).
$$

The projections agree on any further restriction by the same splitting
of the flags. At $\sigma\in S$ put $D=\operatorname{lk}_K\sigma$,
$P=\operatorname{lk}_S\sigma$. At a seam face also put
$Z=\operatorname{lk}_T\sigma$. The marked fan calculation supplies
$D$ as a ball with $\partial D=P$ or $\partial D=P\cup Z$.
In the latter case $P,Z$ are balls with
$\partial P=\partial Z=\operatorname{lk}_E\sigma$. The requests are
$(D,P)$ and, in the latter case, $(Z,\partial P)$. The models, rims
and exact triangulations are known at once. If the triangulation has
$v$ vertices, each child uses a subset of these as its abstract
vertices. Its rational subdivision witnesses can be stored separately.
Thus there are at most $2(2^v-1)$ children per request and depth at
most $\dim K$. This count does not bound the sizes of the unfolding
charts and is not needed for the row induction.

On return use the children only for models of the remainders with
their marked boundaries. Build the normal maps in descending face
order. Those over the larger faces induce
$N_D(P)\to P\times I$ because each is the identity on its lower
factor. A flag containing entries inside and outside $P$ has all
outside entries above the inside entries. The frontier is therefore
the top of those already constructed blocks. The intersection with
$Z$ is precisely $N_Z(\partial P)$ by restriction. The next
boundary maps are completely determined before each of the following
extensions.

1. In the seam case the remaining portion $R_Z(\partial P)$ is a
   ball with boundary the upper rim of $\partial P\times I$. Extend
   over this ball onto $(\operatorname{cone}\partial P)\times\{1\}$,
   then extend the resulting entire boundary map over
   $\operatorname{cone}Z$. For $Z$ a point the side is empty and
   this gives an interval with both endpoints prescribed.
2. The boundary of $R_D(P)$ is the frontier of $N_D(P)$ together
   with $R_Z(\partial P)$ when present. This follows from the cut
   charts and restriction to $\partial D$. It maps to the boundary
   of $\operatorname{cone}P$ at the top. Extend over this ball, and
   finally over $\operatorname{cone}D$ to
   $(\operatorname{cone}P)\times I$. At a facet of $S$ take the
   normal interval directly. For empty $S$ the remainder is $K$.

Each extension here is ordinary coning in the *given* ball models.
No child must extend a new parent parametrization. Put the new
collar and the adjacent collar inside $R_K(S)$ at heights $[0,1]$
and $[1,2]$. The affine interval bijection $[1,2]\to[0,2]$,
fixing $2$, extends by identity on the rest. It carries the frontier
to $S$ and the remaining boundary to $T$, including the lateral
strip over $E$. This proves the return specification of `H:collar`.

**Exterior pass.** At an interior face of a codimension-zero
submanifold $P\subset M$ in a closed manifold, its link fills the
ambient sphere link by ridge adjacency. Every ridge already has its
two neighbors in the sublink. The zero-sphere case has both points,
and at facets the empty link is automatic. At boundary faces the
requests are for the exterior of the given ball link in its ambient
sphere link. These are again known before return. Starting with the
other point in dimension zero, match both ball models to hemispheres
by extending the common boundary map. This makes the glued chart
and the exterior product charts. Components filled entirely have
empty exterior.

For the modelled-ball assertion choose an inner simplex in one
common affine piece of the given ball and sphere models, off the
lower skeleton. The complement of its open interior in the sphere
model is the cone of the other facets enlarged by a prism shell.
In the given ball model it amounts to adding a collar to the
original exterior. The patch pass is by now available at *all*
dimensions and absorbs this collar. This uses a supplied ball on
one side, never a general theorem on the two sides of an embedded
sphere.

## CC.5. Stellar paths and the two ambient exchange sequences

For [H:stellar](../H.tex#L525-L606), include equations of the affine
spans of the subdividing simplices among the cutting planes. At each
plane the new edges have one endpoint on the plane, so the initial
list of strict crossings suffices. Earlier planes remain respected.
Regularity of the heights is tested within each original starting
simplex on each side. A supporting plane of a simplex missing a split
edge is strictly low at some endpoint. On either daughter of a split
simplex, lowering the split point gives strictness at the omitted
endpoint. All other old strict inequalities have finitely many margins.
A supporting simplex containing a maximal simplex of a restricted cell
has no additional vertex in that cell, proving strictness on restriction.

To see why the height events give a finite list, take all independent
spanning sets of old vertices in a positive-dimensional cell. Perturb
the heights away from one dependence equation per dependent subset.
A rational line avoiding the parallel spaces can be chosen by root
division on a finite list, since $k+1$ distinct roots of a nonzero
polynomial of degree $k$ would supply $k+1$ linear factors. Choose the
same new point $v$ for both triangulations, avoiding proper old spans
and ties of full interpolants. The lower hull graph is the maximum of
the lower affine bounds, by elimination on the convex coefficients.
On a full-dimensional region the active bound has spanning contacts,
since any point of equality is a convex combination of its contacts.
A dependent contact must involve $v$, have full old span, and have
just one old affine basis of contacts. Its level is therefore one
old supporting value at $v$. A list of all interpolant values can
be used by skipping the nonsupporting ones.

At a crossing with dependence coefficients $c_i$, the vertical error
at omitted point $i$ is $(\sum_j c_j h_j)/c_i$ at the current heights.
Thus the two sign classes of omissions give precisely the two
triangulations. The Radon point belongs to the relative interiors
of both sign simplices and to the interior of their full hull by
averaging the two convex expressions. It lies inside the cell because
one expression gives $v$ positive weight. Hence the old sign simplex
has exactly the indicated link there and the other cannot occur there
or in an unrelated exterior cell. Strict cofaces contribute just
the already coned flag factor. The resulting stellar operations on
the whole star, including singleton renamings, leave the boundary
unchanged. The final simplices all use $v$, and their opposite faces
are boundary faces because any second simplex there would omit $v$.
For induction one stores the actual triangulation, heights and sign
checks through each list of cuts, cells and events.

For [H:moves](../H.tex#L608-L691) consider a request

$$
 A*\partial B*S*L \ \longrightarrow\ \partial A*B*S*L .
$$

It includes a sphere model of $L$ in dimension $m$, the exact link
of $A$, global absence of $B$ and the disjoint factors. The rank is
$m+1$, with the empty link at rank zero. Both endpoint complexes
and an identification are known by the face rule and the common
stellar subdivision. The answer sought is a trace on those exact
endpoint tables.

In the terminal case absorb a simplex boundary $L$ into the list
$S=\mathop{*}_i\partial D_i$, or drop the empty link. On the $A$
side include $\partial B$ among the factors in the sweep. For the
current facet $F$ let $R$ be the vertices preceding the omissions
in their respective factors. Each earlier tuple omits a member of
$R$ at the first difference, so the cone on $R$ from the new vertex
is absent. Every later tuple omits a member of $F\setminus R$. This
face contains $A$, excluding exterior facets. A ridge through it
exposed by the processed facets has its other incident facet still
unprocessed, since the ridge contains $A$. That facet can only be
$F$. Such ridges are precisely those omitting one member of $R$.
This proves the exact link and the cone update, starting with a
fresh singleton for $R$ empty. The other side uses $\partial A$
instead and the same cone point. Reverse its list.

Otherwise compute the entire stellar path of $L$ to a boundary.
Transport path relabelings along the remaining list and reserve the
labels of both outer simplices and the fixed factors. Write a step
as $C\to D$ in $L$, with $\operatorname{lk}_L C=\partial D*T$.
The residual $T$ is the link of $C$ together with a facet of
$\partial D$, so its rank is smaller. If $D$ is absent globally the
two outside steps are at $A*C$ and $B*C$. Their links are
$\partial D*\partial B*S*T$ and $\partial D*\partial A*S*T$.
The first changes the part of the link of $A$ from
$\partial B*S*C*\partial D*T$ to $\partial B*S*\partial C*D*T$.
Its remaining new part $\partial A*\partial B*S*C*D*T$ occurs on
the other side too. Thus the new middle request uses precisely the
next residual sphere. The original exchange introduces no $D$, and
the first outside step introduces no $B$.

If a singleton $D$ is occupied, rename its prospective vertex. For
an occupied larger $D$, pick $u\in D$ and star $A*u,B*u$ on the two
sides with one fresh $v$. These are smaller-rank requests with
residual $\operatorname{lk}_L u$. The same identity replaces $u$
by $v$ in the middle sphere. All new faces containing $v$ come
from these stars, and $D\setminus\{u\}$ was absent in the residual
link of $u$. Thus the renamed $D$ is now missing on both sides.
The preparation does not decrease path length. The original step
follows immediately at its original position. The square with the
external chord in [HU-07][hu] shows why ambient absence matters.

This gives two lists of endpoints known before computing any traces
at lower rank. Updated models come from the geometric stellar
identifications along the given path. On return concatenate the
first-side traces, the terminal sweep and the second-side traces
in reverse order and direction. Keep endpoint labels fixed under
auxiliary renamings. All trace comparisons are on actual lists.

**Count available after preparation.** For $\ell$ non-relabeling
steps on the residual path, a request has at most $4\ell$ children,
two outside steps and at most two preparatory steps per position.
In the terminal sweep let $\partial D_i$ denote all absorbed factors
apart from $\partial A,\partial B$. Its two sweeps together use

$$
 J=(|A|+|B|)\prod_i |D_i|\ \le\ 2^{d+1}
$$

exchanges, since $|A|+|B|+\sum_i(|D_i|-1)=d+2$ and
$t\le2^{t-1}$ for every integer $t\ge1$. The empty product is one.
If the prepared forest for the stellar operations contains $Q$
requests, including the roots, the sum of terminal counts is at
most $Q\,2^{d+1}$ apart from recorded relabelings. Count repeated
requests once per occurrence. Each child trace is used once in one
of its two directions. This is a bound from the prepared data,
without a proposed bound from the initial vertex count alone.

The [path restriction supplement](../H-record.md#L106-L139)
sharpens this when a stellar path to a simplex boundary is supplied.
The delicate case is an inverse starring $v\to A$ deleting a
tracked face $F=\{v\}\cup R\cup G$ in $v*\partial A*T$, where
$R\subsetneq A$ and $G\in T$. Its link was
$\partial(A\setminus R)*\operatorname{lk}_T G$. In the next
complex $A\cup G$ has link $\operatorname{lk}_T G$. Keep the
boundary factor under separate names. Thus the induced path costs
no step here and does not require an additional path to standardize
that factor. A forward starring at $A\subseteq F$ replaces one
member of $A$ by the new point and also costs no step. For a
surviving face, restricting a star gives at most one star. Consequently
each child inherits a path to a join of length at most the original
$\ell$. Depth at most $d$ and at most $\ell$ original requests give
$Q\le\ell\sum_{j=0}^d(4\ell)^j$. This strengthening assumes a
terminal join. For a general identification between triangulations
of a closed manifold CC.5 uses the actual model of each residual
sphere to supply its own path.

## CC.6. Applications and limits

**Dimension three.** [B, lines 16–22](../B.tex#L16-L22) specifies
rational subdivision identifications. A $C_3$ vertex trace is on a
two-complex. The reverse finite test in
[B:topology](../B.tex#L283-L332) uses connectedness, cyclic links
and Euler count two, also proved in [L, §2](../L.tex#L186-L254).
For a comparison through smooth maps B must first deliver the
rational PL maps and marked walls. Common cuts and coning give the
matched subdivisions of [lines 428–509](../B.tex#L428-L509).
The clearance estimates concern the compact buffered portions only.
A product neighborhood of a level is valid where no vertex value
intervenes, by the same face-order argument as in CC.4. In
[lines 578–644](../B.tex#L578-L644) the saddle analysis must exhibit
one ball before taking its complementary ball in the standard sphere.
The two-ball gluing used in that argument identifies the common
disk with a standard boundary disk by first matching the complementary
disks in the two boundary spheres and then coning. An arbitrary
collared sphere with no identified side is outside the scope of
H:collar. For [B:degree](../B.tex#L677-L695), adjacency gives equal
absolute values of the nonzero top coefficients, and the integral
inverse makes that common value one. If the analytic argument yields
an identification with the standard sphere after the capped unions
are reassembled, H:moves then takes the **original** triangulation
to $\partial\Delta^4$. Conversion does not provide the analytic input.

**Dimension four.** [C, lines 391–474](../C.tex#L391-L474) uses the
exterior only after a map is fixed on a specified little ball.
The transported collars have a whole marked boundary and lateral
product charts. In [C:fixed](../C.tex#L979-L1001) the marked product
charts supply a three-sphere model for each link. Either the general
conversion or the displayed edge-star conversion works. In the latter,
after starring the first tetrahedron the triangle $A*v_j$ still has
just the moving and next tetrahedra. The new edge $wv_{j+1}$ has not
yet appeared. The last triangle $wv_mv_1$ is absent because the first
split used no $v_m$ and subsequent exchanges use no $v_1$, also at
$m=3$. Each inverse is a legal reverse step. This uses no recognition
assertion about simply connected three-manifolds.

For a proposed $M_4$ one may compose the common stellar
identifications and take the image of a specified puncture ball in
the simplex-boundary model. Its exterior is a PL ball by CC.4.
Any specified boundary identification extends over this ball by
coning, after matching collars if prescribed. This is only a geometric
consequence. [D:interface](../D.tex#L15-L37) requires changes of
*presentations* in a specified pasting context. An abstract
identification of the punctured polyhedron with a ball does not
supply those changes. In [PL4 §32][p4m] the comparison instead uses
the product on each block indexed by the pasted patch, and the
fact from CC.4 that blocks outside the patch miss the patch itself.
An omitted exterior **facet block** can be disjoint from the support
boundary even when the facet meets it. This is the needed input to
the marked comparison, which must still record the actual changes.
Likewise a prescribed mark stays on a common subdivision under a PL
identification. An arbitrary move sequence need not keep it as a
subcomplex at each intermediate table.

**Dimension five.** In [E, sphere diagrams](../E.tex#L21-L55) a seam
may carry a literal triangulation and simplex labels. Cutting cells
indiscriminately could subdivide the prescribed triangulation.
Instead use the stated collar with its unchanged lower end, subdivide
the other end by the carrier choices, and cone the intermediate
prisms in order of dimension. On an already prescribed common face
the orders and labels agree. Coning unprescribed cells relative to
that subcomplex makes it full since every new simplex with only
prescribed vertices lies in a previously prescribed face. This is
the relative version of the gluing procedure. The two end maps
of a product identification are constrained by its common data.

In [H:filling](../H.tex#L1649-L1671) a trace gives a boundary
identification for the simplex filling. The reverse implication uses
the supplied filling and the separately established dimension-six
product conclusion. Given that conclusion, gluing the identification
of the two ends to the old boundary map gives a sphere model of the
original $K$. In [H:double](../H.tex#L1673-L1717) the vertex links of
the double are four-spheres with **supplied PL models**. The step to
their traces uses H:moves without invoking $P_4$. The double has
the product filling before any filling of $K$ is known. After obtaining
its model, remove an open ball from the opposite copy, use the
modelled-ball exterior and retain the first copy and the two banks
of its boundary. Use the standard boundary parametrization on both
shell halves, with the middle sphere at maximum-norm radius two.
This gives the map required by [E:shell](../E.tex#L1971-L1990)
with smaller radii toward the cap. A Euclidean sphere of radius
three lies in the open shell since $3/\sqrt5>1$ and $3<4$.
When an approximation is used in [E, lines 2224–2245](../E.tex#L2224-L2245),
its equality with the PL map at *both* shell ends is what permits
the original core and cap to be reattached unchanged.

**Variable dimension.** On the geometric side of
[H:position](../H.tex#L706-L806), linearity on the core is sufficient
for the skew form. At a point interior to a full-dimensional affine
piece of the core restriction the tangent space is contained in the
lineality of all incident cones. Quotienting gives the invertible
normal fan, with the tangent component allowed to contain a shear.
This application does not assume a differentiable normal frame. In
[H:neighbourhood](../H.tex#L839-L902) a deleted free pair off the
sheet has blocks disjoint from the sheet by CC.4. The first attachment
is the complementary lower ball times the normal ball, while the
second is the exterior of a given product ball in a boundary sphere.
Both additions can therefore be absorbed by collars. In the
$(3,3)$ descent at [H, lines 1066–1080](../H.tex#L1066-L1080), the
supplied loop misses a sufficiently thin full-dimensional box about
the standard disk. It is the exterior of this *box* that is known
to be a ball.

In [H, handle construction](../H.tex#L1130-L1148) only the incoming
end's blocks are set aside initially. All remaining faces, including
outgoing faces, are treated in inclusion order. At $\sigma$ all
proper faces are therefore present and no proper coface is.
The product formula gives precisely
$\partial D_\sigma\times B_K(\sigma)$ as attaching region.
At an outgoing face the normal factor is the cone on a ball.
Its base and the cone on the boundary exhaust the rim, keeping the
attaching side intact. Reserving every outgoing block for a final
collar would omit the outgoing foot of an edge between ends when
that edge is processed. The exterior uses in
[H:single](../H.tex#L1238-L1254) and [H:slide](../H.tex#L1336-L1357)
are for specified core balls or a specified disk in a boundary sphere.
Their subsequent transports can use the marked collars.

Finally [H:puncture and H:high](../H.tex#L1596-L1639) remove
known little balls using the chart procedure. The exterior is a
manifold with the marked rims, with no sphere model assumed for
the starting ambient manifold. Once the product theorem supplies
the marked cylinder, extend the end maps over the two caps by
coning and absorb the intervening product collar in one cap.
The resulting rational identification has source the original
$K$, with only subdivision changes. CC.5 converts precisely this
identification to an $M_d$ trace.

No computation is a proof premise here. The reviewed interfaces are
finite and numerical. The checks above concern the indicated versions
and uses. They leave separate the validity of the supplied smooth,
algebraic, path, homology and cancellation arguments, and any
subsequent edits to those arguments.

[p4]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L475-L1122
[p4m]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L20507-L20920
[ps]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L158-L419
[hu]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high-uniform/moves.md
[pc]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/predicate-audit/witnesses.md
