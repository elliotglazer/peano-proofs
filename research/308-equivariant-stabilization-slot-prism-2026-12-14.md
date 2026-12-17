# Smith–Toda #308: an equivariant finite-slot prism for ordinary stabilization

Dec 14, 2026. This advances the free-generator part of the comparison.
It is not a complete positive J_p closure argument, PA/ACA₀ formalization,
or a construction of the uniform attaching maps.

## 1. Marked injections: exact finite simplicial homotopies

Let I be the category of finite sets and injections. For a finite set M,
write C_M for the slice with objects injections j:M→V, and arrows f:V→W
with f j=j'. Let R be disjoint from M. Forgetting the R marks gives a
functor U:C_(M⊔R)→C_M. A finite group H may act on M and R, by
precomposition with the inverse on markings and trivially on the underlying
arrow f. Suppose H acts faithfully on the retained marks M; in the
positive smash case, M consists of ordered nonempty blocks and permutations
of the blocks are faithful. If needed restrict to the image on retained
marks; the argument as stated does not handle a kernel acting on R alone.

**Claim.** U has an H-equivariant homotopy inverse on nerves. Each
simplex-prism witness uses only its input injections and a copy of R
of extra slots per object. Neither averaging nor division by |H| occurs.

For each j choose the least element of its H-orbit under a fixed ordering
of the finite tuples. There is a unique a(j) carrying that representative
to j, since j injective and the H-action on M faithful imply trivial
stabilizers. Then a(hj)=h a(j). Standard finite orders on an ambient
skeleton suffice; the orders do not need to be preserved by arrows.

Define S:C_M→C_(M⊔R) by adjoining R as disjoint ambient slots. Mark
M by j, and mark r in the fresh block by a(j)^{-1}r. On f:j→j',
use f on old coordinates and the permutation a(j')^{-1}a(j) on
fresh coordinates. The permutations compose by cancellation and take each
fresh mark to its corresponding new mark. Direct substitution gives
S(hj)=hS(j) and S(hf)=hS(f); on morphisms the h's cancel. Thus S is
strictly equivariant, not merely equivariant up to a chosen reindexing.

The inclusions V→V⊔R are a natural transformation id→US. For a
marking i:M⊔R→V, define id→SU by keeping all old positions other than
i(R), and sending i(r) to the fresh position a(Ui)^{-1}r.
This is injective and sends precisely the retained and extra marks to
their prescribed new locations. For an arrow f, injectivity prevents an
unmarked old point from landing on an extra mark of the target. The
naturality square on an extra-mark point is the equation
a(Ui')^{-1}a(Ui)·a(Ui)^{-1}r=a(Ui')^{-1}r. Equivariance follows
because applying h to the marking assigns the same old point the mark hr
and a(hUi)^{-1}(hr)=a(Ui)^{-1}r.

The standard nerve prism of a natural transformation acts on a chain by
using its initial objects before a chosen cut, then the transformed
objects after the cut, with the component injection at the cut. Faces and
degeneracies, including repetitions of the cut, commute by the just-verified
naturality. This also gives a finite chain homotopy: use the alternating sum
over the cuts. If the coefficient spectrum is a single constant E on each
category with an H-action on E, the same prisms tensored with identity on E
work before or after the Borel construction. An arbitrary coefficient
diagram does **not** get a comparison merely from this claim: it needs
specified compatible coefficient maps along the two transformations.

## 2. Where the λ cylinder enters

For the semirepresentable free spectra, the level-n form of
λ:F_(m+1)(K∧A)→F_m(A) is indexed by restricting injections from m+1
to m. In a given summand it moves the extra K into the distinguished
complement slot. With K=S² the orientation sign on ordinary stable
coefficients from reordering suspension slots is +1. Shipley's
[proof of Lemmas 3.2.2 and 3.2.5](https://homepages.math.uic.edu/~bshipley/k.thy.pdf#page=16)
identifies the analogous map after detection with the restriction
map of free injection diagrams and uses vanishing of their higher
colimits. The explicit prisms above implement this last support
comparison, including an external action permuting several positive
blocks. They do not assume the incorrect stable-equivalence test using
the naive sequential underlying groups of symmetric spectra.

More concretely, the free coefficient comparison at a fixed outer
suspension level amounts to wedge-versus-loop-of-wedge and the iterated
suspension map for each sector, just as in Shipley's argument. In any
fixed test degree a sufficiently high finite outer suspension puts
both comparisons in their stable connectivity range; the wedge/product
comparison has a dimension bound uniform in the number of sectors.
This remains a classical comparison unless the connectivity/filler proof
is itself interpreted in the finite coding. Once that coefficient
comparison is supplied, the prism checks the λ map itself, not just
that its source and target happen to have isomorphic groups.

For the mapping-cylinder generator, the cylinder projection to the
target is a levelwise deformation retraction and its composite with the
lower-end inclusion is λ. This reduces the free lower-end comparison to
λ and the explicit cylinder homotopy. It does not yet show that the
resulting homotopies respect the attaching maps after general old
coefficients are glued or after positive flat replacement. Nor does it
address degree-prime-to-p localization on represented modules or
the full signed-power comparison. The next target is to apply the same
finite code to the actual relative boundary of a mapping-cylinder
pushout product, including when the cylinder endpoint changes sector
labels; no such compatibility is asserted here.

## 3. Finite arithmetic checks

A deterministic sample for r=1,2,3,4,5 arity blocks, retained width 1 or 2,
and extra width 1 or 2 checked 756 marked objects, 9,072 sampled injections
of ambient finite sets, and 70,956 identities. These cover both comparison
components, naturality on old and moved marks, equivariance of the
objects/arrows, and the underlying inclusion. The code is just integer
tuple/permutation arithmetic. These checks are illustrations of the
displayed symbolic proof, not checks of a model-category or spectrum
theorem.
