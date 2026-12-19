# Source applications

The paper and ledger use the same Roman numerals. These are internal
mathematical arguments in the transfer project. They supply
proofs in arithmetic. No general classification theorem, published
strong closure theorem, automorphism classification for simple groups
or external fixed-set recognition result is assumed. The research
notes linked in [RESEARCH](RESEARCH.md) identify the route to the
proof. The current paper gives the arguments needed from that route.

## Versions

Start with the revision
`a353e318d13a88a08780c78c7e65853d8389bec6`.
[INPUTS.sha256](INPUTS.sha256) binds the particular files in the
review to their bytes, including the later Part VI inputs.
The labels and links below identify the precise theorem statements.
I checked the statements and their uses, with proof passages where
the conventions, lifting or generality mattered. This is an application
review. The preceding volumes have their own proof and review records.

* I is [Finite groups of odd order in arithmetic](../../OddOrder/README.md),
  edition `0477c1ee77bcbdc01991eadcc56dff7a30b2e292`.
* II is [Strong embedding and involution centralizers](../../Embedding/README.md),
  edition `5c0b2df3c7a05545df0d7a897cea891a9367912c`.
* III is [Simple groups of 2-rank two](../../RankTwo/README.md),
  edition `cedc161063a08d0b4338dd735bb851c470f708b9`.
* IV is [Wreathed and semidihedral groups](../../FinalRank/README.md),
  edition `6ff2c4420569d6b0d314ed06d9e516c165b528dd`.
* VI is [Finite simple groups with abelian Sylow 2-subgroups in
  arithmetic](../../Abelian/01-reduction.tex) in the current assembly.
  Its [existing review](../../Abelian/REVIEW.md) covers the earlier
  state of Chapters 1–16. I checked the changes from the baseline in
  [Chapter 4](../../Abelian/04-quadratic.tex#L28),
  [Chapter 7](../../Abelian/07-rotations.tex#L19) and
  [Chapter 8](../../Abelian/08-components.tex#L207) against the uses
  here. They supply the projective simplicity argument, require positive
  binary dimension and specify the scalar field, and clarify the
  factorwise centralizer, respectively. The claims below use the inputs
  recorded here. [The closing argument](../T04/02-witness.tex) is an
  extra input for the last two catalogue rows alone.

The catalogue specification is `cfsg-v2.0.0`, source revision
`31167aac21883919ecc7704c963f2bea4633ff94`, read in
[the release TeX](../../../../releases/cfsg-v2.0.0/cfsg.tex#L446-L590).
The scope and checking standard are in [PROJECT](PROJECT.md).

## Arithmetic, group tables and elementary methods

**I-A.** [I.1.1–4](../../OddOrder/01-arithmetic.tex#L52),
[I.1.6–7](../../OddOrder/01-arithmetic.tex#L318) apply to the fixed
derivation in Chapters 1–10. Each group, action, coset, subgroup
and operation is on a finite list. The induction assertion is a test
on entries of a finite list of sections. It asks for isomorphisms only
to the indicated bounded models when the Sylow group is nonabelian.
The other tests and the auxiliary group orders are detailed in
[§2.7](02-closure.tex#L395) and [§10.5](10-conclusion.tex#L147).
The interpretation uses no truth predicate or reflection principle.

**I-B.** [I.2.1–8](../../OddOrder/02-solvable.tex#L58) supply orders
and indices, Cauchy and Sylow, normalizer growth in $p$-groups, central
fixed points, nilpotence and the elementary properties of soluble
groups. These are used throughout. Important instances include Sylow
intersection along each step of a subnormal chain in §2.3, preservation
of a Sylow group after odd-kernel adjustment in §§3.1, 4.1, 5.2 and
7.4, and normalizer growth in §§5.2, 7.1 and 9.6. Component dichotomy,
central products and the centralizer of their product with the normal
$2$-core are proved in [§2.2](02-closure.tex#L65). For a minimal normal
subgroup in §8.5 use characteristic simplicity. Distinct automorphic
images of a minimal normal subgroup inside it commute and their product
is the whole, since the product is characteristic. With both cores
trivial the factors cannot be abelian. Intersection with the product
of the others is central and normal, hence trivial. Each factor is now
simple since a normal subgroup of it is normal in the whole product.

**I-C.** [I.2.11](../../OddOrder/02-solvable.tex#L438) supplies
coprime complements and conjugacy. In §6.3 the normal Hall subgroup is
the regular model root group in the punctured-set action. The odd
permutation image and the stabilizer of any one point are complements
there. In §§7.1 and 8.1 the normal Hall subgroup is a Sylow $2$-group
in its normalizer or the root group in its product with the torus.
These normal Hall groups are soluble. In §§5.3 and 8.2 the field and
root corrections are in the displayed linear or affine groups.
Whenever a Sylow map is adjusted in an odd kernel, use Sylow
conjugacy in the preimage, deleting a final Sylow factor.

**I-D.** [I.2.13–17](../../OddOrder/02-solvable.tex#L555)
give fixed representatives, invariant Sylow subgroups, displacements,
generation by hyperplane centralizers and adjustment. All fixed
lifting on odd fibers in Chapters 2–9 is by a $2$-group acting on an
odd set, so a fixed representative exists by parity. In particular
$C_{H_x}(a)$ maps onto $C_{X_x}(a)$ where $X_x=H_x/O(H_x)$ and
$a$ is an involution in $H_x$. The same argument applies simultaneously
for a whole $2$-group in $H_x$. The invariant Sylow subgroup at an odd
prime in §8.5 uses parity of the Sylow list in the odd core. A four
acting on an odd group supplies generation by its three centralizers,
including on invariant intersections in §§3.5, 5.4–5 and 6.3.

**I-E.** [I.2.18–19](../../OddOrder/02-solvable.tex#L878) give
transfer under fusion control and a normal odd complement when
the Sylow subgroup is central in its normalizer. For the latter
use $P/A$ in $C/A$ in §9.5, then the central Sylow $A$ in the
preimage. In §9.6 fusion control and passage to the proper transfer
kernel are proved before using induction. The separate homomorphism
in §2.2 needs only the central-element power rule. In §3.4 the
character is first proved constant on fusion into $P$. In §§5.2,
7.5 and 9.5 only the value at a specified involution is used. Fixed
cosets are odd in number and every two-cycle contributes the identity.

**I-F.** [I.3.1–2](../../OddOrder/03-characters.tex#L47)
supply finite linear algebra, fields and cyclic units. Uses include
scalar extension and binary polynomial expansions in §§2.3–5, 7.2,
8.3–5 and 9.1–5. Powers of Frobenius are linearly independent as maps
by the polynomial root bound and exhaust the additive maps by counting.
A field automorphism is a Frobenius power. Subfield bounds follow from
the tower law. The sign decompositions are projections by $(1\pm t)/2$
in odd characteristic. The adjacency identity of §9.7 uses rational
linear algebra on the sum-zero subspace, where two distinct rational
roots give a direct sum of eigenspaces.

**I-G.** [I.11.1–3](../../OddOrder/11-conclusion.tex#L9) give
solubility at odd order, even order for nonabelian simple groups
and completion. These apply to terminal derived preimages in
§§3.2 and 3.6 and the series in §6.1. The completion applications
in §§3.5, 3.7 and 4.3 use $A$ of rank at least three. Those in
§§5.2 and 5.5 use $A\langle t\rangle$ of rank three. Each value is
an invariant odd subgroup centralizing its line, and the two-line
fixed-subgroup inclusions are proved before invoking completion.

## Recognition and local inputs

**II-A.** [II.1.8](../../Embedding/01-reduction.tex#L393)
applies after I.11.2 to each nonabelian simple factor, especially
the possible factors in §8.5 with a common Sylow four.
[II.2.3–4](../../Embedding/02-models.tex#L122),
[II.2.7–9](../../Embedding/02-models.tex#L568) give the root groups,
regular punctured actions, squares, tori and orders for §§2.3–5,
3.2, 4.1 and Chapters 5–10. For left conjugation the Suzuki multipliers
are $d,d^{1+\theta}$. In the unitary group they are $d^{2q-1},d^{q+1}$.
The norm of the first is the second. The kernel on the first has
order $(3,q+1)$ before the scalar quotient. The kernel on the center
after projection has order $(q+1)/(3,q+1)>1$.
[II.12.1](../../Embedding/12-recognition.tex#L12) supplies the actual
permutation actions at a strongly embedded subgroup. The hypotheses
in §§4.2, 6.2, 6.5 and 10.2 are on nonabelian simple groups. A unique
fixed point for every involution in a transitive action of degree
greater than one, with an involution in a point stabilizer, suffices
for strong embedding. No prior classification of smaller sections
is an input to this theorem.

**III-A.** [III.1.14](../../RankTwo/01-isolation.tex#L706) supplies
the dihedral conjugations and odd-product test, and
[III.1.16–18](../../RankTwo/01-isolation.tex#L795) supply isolation
and movement. In §§2.2–3 the groups on which movement is tested have
trivial odd core and the chosen involution is central in a Sylow
subgroup. In §6.2 use isolation inside $D\langle a\rangle$, so the
commutators lie in its odd core, contained in $D$ by index two and
hence in $O(D)$. In §6.4 the list of involutions exchanging the
points is invariant under the group it generates, with odd pair
products, giving the quotient of order two. At rank one in §3.1
strong closure isolates the only nonidentity member.

**III-B.** [III.2.13](../../RankTwo/02-shapes.tex#L623) and
[III.3.9](../../RankTwo/03-exception.tex#L760) are invoked in §5.1
only after assuming all involutions are in a central four. The Sylow
group is then of rank two, and the unitary exception forces strong
embedding. [III.8.1](../../RankTwo/08-four-recognition.tex#L23)
and [III.8.3](../../RankTwo/08-four-recognition.tex#L148)
give the dihedral centralizer and projective semilinear action for
odd $s\ge5$ in §§3.2, 4.2, 5.1–6 and 8.5. At $s=5$ the projective
involution centralizer in the automorphism group is a $2$-group,
while at $s>5$ in the allowed congruences the inner rotation group
has a nontrivial odd part. In §8.5 the simple normal factor has Sylow
four, precisely the hypothesis of [III.8.10](../../RankTwo/08-four-recognition.tex#L646).

**VI-A.** [VI.1.3](../../Abelian/01-reduction.tex#L103) and its
[conclusion](../../Abelian/10-separation.tex) are used on simple
tables with abelian Sylow subgroup in §§3.2, 4.1–2, 5.1, 10.2.
The rank-three nonsoluble centralizer includes its full field group.
We retain it. The application of [VI.7.1](../../Abelian/07-rotations.tex#L19)
in §§3.3 and 9.5 is to an odd group already proved transitive on
the nonzero vectors of a positive-dimensional binary space.
[VI.8.1](../../Abelian/08-components.tex#L15) is a comparison for
the proof in §4.2. Its needed conclusion is proved there directly.
[VI.9.2](../../Abelian/09-kernels.tex#L107) in §§3.5 and 5.4 uses
a space of rank at least two acting on an odd group with all local maps
to one identified automorphism group per coordinate. The identifications
and agreement come from §§3.2 and 5.3, respectively. Conjugating the
extended homomorphism by a further commuting operator preserves the
specified restrictions, so uniqueness gives equivariance.

## Additional catalogue inputs

**C-A.** [II.2.1](../../Embedding/02-models.tex#L34),
[II.2.11–12](../../Embedding/02-models.tex#L873) and
[III.15.5](../../RankTwo/15-indices.tex#L344) convert the proved
isomorphisms to maps into the prescribed carriers. In particular the
small projective rows at $4,5$ give the five-letter alternating group.
At [IV.22.5](../../FinalRank/22-catalogue.tex#L426) the additional
rank and embedding hypotheses exclude exactly the rows specified
in §10.4. The indexed application uses the
[remainder format](../../../../releases/cfsg-v2.0.0/cfsg.tex#L259)
and [four tests](../../../../releases/cfsg-v2.0.0/cfsg.tex#L446-L590).
[II.12.6](../../Embedding/12-recognition.tex#L226) explains the
original input labels.

**C-B.** [VI.1.1–2](../../Abelian/01-reduction.tex#L26) are an
explicit additional input only for the last two rows of §10.4.
At a nonsoluble centralizer in the Sylow-eight case, the whole
Sylow group centralizes its chosen involution. This gives exactly
the local hypothesis of VI.1.2. The
[closing proof](../T04/02-witness.tex) supplies the comparison,
including [VI.16.4](../../Abelian/16-janko.tex#L235) at $s=5$.
The earlier parts and their computational evidence are maintained
by [the Part VI assembly](../../Abelian/README.md) and
[the comparison project](../T04/README.md). This review checks
the application and transport on the given table. It does not
repeat their full recognition proofs or their presentation computations.
