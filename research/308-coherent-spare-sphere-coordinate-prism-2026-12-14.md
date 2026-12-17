# #308: a common spare sphere gives coherent coordinate prisms

December 14, 2026. This supplies finite, based homotopies for the coordinate-permutation part of the free stabilization comparison. It does not supply relative stable exactness for arbitrary coefficients or complete the ACA₀ proof.

## Rational rotation between represented frames

Let A:U→V be an isometric embedding of finite-dimensional real or complex inner-product spaces, and add a labelled spare copy of U. For 0≤t≤1 put
    c=(1−t²)/(1+t²),  s=2t/(1+t²).
On V⊕U use
    R_A(t) = [ I+(c−1)AA*     −s A
                     s A*      c I ].
It acts identically on the orthogonal complement of A(U) in V and is the usual rotation on the two copies of U. In particular R_A(0)=1, R_A(1)(Au,0)=(0,u), and R_A(t)* is its inverse. The identities follow from A*A=1 and c²+s²=1. No choice of complement frame is needed.

For A,B with the same typed domain, spare, and ambient space let
    P_(A,B)(t)=R_B(t)* R_A(t).
At t=0 this is the identity. At t=1 it sends the embedded A(u) to B(u). The full comparison, not just a determinant or degree, obeys
    P_(B,C)(t) P_(A,B)(t) = P_(A,C)(t).
More generally give a finite family of frames separate parameters t_i and set g_i=R_(A_i)(t_i). Comparisons g_j* g_i compose by cancelling the intermediate g_i, with no relation required among the parameters. Thus a redundant intermediate frame can be erased before or after computing the product. An identity edge is literally the identity when its two data agree. These are operator identities, not higher homotopies chosen using topology.

If U=U₀⊕U₁ and A and B agree on U₀, factor each rotation into its two commuting block rotations, using the same split spare. The rotation on U₀ is identical in the two factorizations and cancels. The entire path fixes A(U₀)⊕U₀, and also fixes any common subspace orthogonal to both moving frame images and the spare. Disjoint orthogonal substitutions are respected by direct sum. This is the precise relative property: it does not fix an old subspace intersecting a moving complement.

For unitary changes T on V and S on U, direct substitution gives
    R_(T A S*)(t) = (T⊕S) R_A(t) (T⊕S)*.
This works for actions on a family of frames, not just a single invariant frame. In particular finite arity-group relabeling acts on the spare by the same representation as on U. There is no division by the group order and no choice of an averaging idempotent, even when arity is p.

## Based sphere witnesses and a uniform boundary filler

One-point compactify by realizing S^(V⊕U) as the unit sphere in (V⊕U)⊕ℝ with the last axis fixed. Then the displayed matrices define based sphere maps through the entire homotopy; the distinguished point is fixed exactly. This also applies to finite families of frame matrices, with common rational continuity bounds. In operator norm on isometries,
    ||AA*−BB*|| ≤ 2 ||A−B||.
The off-diagonal block has norm ≤||A−B||, and the two scalar rational functions have Lipschitz bounds 4 and 2 on [0,1]. Hence 4||A−B||+6|t−t'| bounds the difference of rotation matrices. By unit norm the analogous comparison bound is the sum of the two rotation bounds. Rational code and moduli for the input frames therefore give a finite coded continuous witness, without an unbounded search for a homotopy or use of arbitrary triangulation. This is a represented continuous witness; a finite simplicial representative still needs a chosen approximation procedure when the downstream model requires one.

A separate consequence fills any finite boundary family A(z):U→V after exactly one common spare U. On the cone over the boundary put
    (u ↦ (c(t) A(z)u, s(t)u)) : U→V⊕U.
It is isometric by the same identity, agrees with the old frame at t=0, and is independent of z at t=1, so it descends to the cone. Continuity at the apex follows from c(t)→0 uniformly in z. The construction is relative to the original boundary and equivariant if the input is and the spare has its given action. It is compatible with restricting the domain to labelled summands. No fixed-ambient nullhomotopy is being asserted: already the loop of scalar complex frames in one-dimensional complex ambient space need not fill there.

## Application to the last free λ comparison, and its limit

In the positive projectively free K=S² cylinder, consider a finite list of actual suspension-slot bijections on one matched retained/free sector. After placing the loop and output sphere coordinates into common labelled stabilizations, the recorded permutations are complex coordinate isometries. The formulas compare any two embeddings whose input and output types have actually been matched. Apply simultaneous input and output comparison to a represented based map f by
    f_t = P_out(t) f P_in(t)^(-1)
after adjoining the indicated spare on both ends. For composable maps with the same intermediate coordinate match the intervening matrices cancel on the nose. This preserves compositions throughout the homotopy; on pairs it is relative to the subspaces fixed by the preceding criterion. This is a geometric version of the even-coordinate comparison: it does not replace sphere maps by their homology classes or infer coherence merely from the determinant being +1.

The model descriptions used here are [Schwede, Symmetric Spectra, coordinate-free levels and orthogonal spectra](https://www.math.uni-bonn.de/~schwede/SymSpec.pdf#page=13) and [Shipley, §3.1, injection maps and simultaneous loop/output conjugation](https://homepages.math.uic.edu/~bshipley/k.thy.pdf#page=10). If an edge also merges sector labels or changes a space coefficient, the actual coefficient transition must still be identified on the matched sectors. A formal manipulation of the support row is not this identification. The earlier [relative cylinder audit](308-free-cylinder-relative-bar-2026-12-14.md) gives the degreewise chain contraction after that identification. Remaining gaps include finite stable homotopy and skeletal exactness for genuinely variable flat coefficients, compatibility of the required signed operations, and uniform attaching-map existence. No tagged theorem, prime cutoff, or TREE bound is changed.

An exact rational matrix test checked 695 frame triples/parameters and 3,892 identities (orthogonality, the comparison cocycle, endpoints and relabeling). The test includes non-coordinate rational frames; the matrix identities above prove the general case.

Replay the exact arithmetic tests with `node scripts/check_308_spare_frame_prism.js`.
