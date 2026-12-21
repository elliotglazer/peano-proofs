# Joint presentations of restriction and degree data

## Scope and inputs

This extends the arithmetic-filter argument in proof.tex. The new results are in extension.tex. All line references use the copies pinned in SOURCES.md. Base integers, including counts chosen after older precision thresholds, range over a countable model of PA. Lists of varying size require joint arithmetic tables. Nothing in this extension establishes IΣ₁ sufficiency for arbitrary iterated limits.

The generic rank quotient in b09:relations takes arrows represented by relations of almost full domain and negligible vertical part. Its use at an intermediate stage allows a relation that becomes a map only at the final stage. The degree construction uses b09:filter, b09:diag, b09:recovery and b09:chains. The numerical repair uses the same arithmetic tree argument as b09:closed. The union and return results in b09:union and b09:return can be applied to closed observation lists with the stated joint-family hypotheses. A map preserving the full arithmetic and coherent categories needs further verification.

## A finite obstruction to ordinary matrices

The first concrete obstruction I obtained to replacing the source by ordinary number-field subspaces is the separating-flag condition in I.tex 26454–26464. The source requires these flags together with the other tests in Theorem 4.1 at 26873–26883. The actual use at 39738–39761 needs just three changes of coordinates and the transposition. The first two already contradict an inequality satisfied by every ordinary matrix model.

Write δ for normalized dimension distance. Put a cut J in D rows with common multiplicity V. The first operation G is the two-copy shear by the Walsh matrix H. The second P acts in row a on the bits of the repeated copy index by a permutation πₐ. All πₐ are distinct. With τ the row and repeat interchange, b09:walsh proves

    δτ ≤ 12 δP + 16 δG.

Each distance is normalized on its own repeated array. For scores in [−21,21] the corresponding root mean square distances satisfy

    dτ² ≤ 42 (12 dP + 16 dG).

The source asks for dτ at least 0.01 and both other distances at most 20/√n, at arbitrarily large n. Taking √n greater than 235,200,000 already contradicts this. A weighted sum of ordinary realizations still obeys the cut inequality before integration. A further rank ultralimit cannot remove it.

My first approach was to compare Hilbert–Schmidt and dimension displacements directly. A small angle between two lines shows why this fails in one direction. The correction is to vary the metric on V by arbitrary invertible transformations. All three dimension displacements are invariant under these transformations. On each semistable grade for the function

    U ↦ dim(J ∩ (ℂᴰ ⊗ U))

one can make the partial trace of the orthogonal projection onto J arbitrarily close to scalar. This follows by minimizing a log determinant. The greedy minors surviving all changes of unitary basis give its lower bound. The derivative under a change measured by the traceless partial trace gives the required balancing.

The permutation test bounds the off-diagonal part of this projection, since a nonidentity permutation of positions fixes at most half the strings. Conjugating the traceless row diagonal by the normalized Walsh matrix sends it into the off-diagonal part. This gives the norm estimate on each balanced grade. To return to rank, take the prefix of the polygon of slopes at least D/2. The sum of the grade bounds controls the dimension distance to precisely this tensor subspace. That subspace is fixed by τ. This last choice avoids trying to deduce dimension distance from a single Euclidean angle estimate.

This theorem does not concern arbitrary modular rank lattices, abstract predicates, or subspaces in dimensions over varying positive characteristics. It rules out the simultaneous use of finite characteristic-zero vector-space ranks with the usual copy operations in the specified tests.

## What the coordinate construction actually gives

The common field Fₛ contains the first s coded number fields and their normal closures. Choose Dₛ divisible by (s+1)! and larger than the absolute discriminant of Fₛ, and Kₛ = Dₛ². In each grade j use Kₛ⁻ʲ times dimension, and Kₛ⁻ʲ⁻¹ times the normalized negative adelic log determinant degree. Thus the determinant tensor error tends to zero, including at nonstandard fixed j. Coordinate and field inputs use Peano ERH v1.24.0 lines 939–1248. The finite degree and slope estimates are b11:coorddegrees, b11:convolution and b11:coordtilt in teams/11/proof.tex. The latter is used only on nested recovering chains with finite degrees, then extended to their rank closure. The logarithmic prime budget is obtained from the central binomial coefficient.

The decisive facts for I.tex 32281–32309 and 37337–37384 are as follows.

- A degree-maximizing representative of a rational cut has uniformly integrable slopes on its saturated subbundle and quotient. A persistent bad tail would allow a negligible-rank deletion or enlargement improving its degree. Conversely both tails bound every possible gain from such a change.
- Ambient receiving ranks may grow without bound before the cut is taken. A saturated subspace of an ordinary neutral array with bounded normalized rank and degree tending to zero has nonpositive slopes of vanishing absolute first moment. The restriction is a neutral bundle in the limit.
- A recovering integral graph has negligible total determinant loss when projected to the source. The ordinary finite-place indices are summands of this nonnegative loss. Hence on every fixed finite-place interval the projection is an isomorphism modulo negligible length. The representative of a graph may have denominators. Reducing the saturated relation avoids identifying multiplication by a scalar of very small depth with the identity.
- For two arbitrary cuts the reduction of their meet can be smaller than the meet of their reductions. The sum of the weighted excesses over distinct primes is bounded by the degree supermodularity defect. This is needed for the local projection comparisons.
- For the coordinate matrices of I.tex 32076–32108 and 32158–32185 one gets actual generic ranks, the lower bound on graph degree, twists absorbing positive budgets, calibration, and the elementary-divisor formula at finite places. At infinity the log determinant difference gives the requested numerical singular-value expression. An abelian interval category there is still missing.

The restriction result is relative to the actual finite lattice arrays. It does not construct an arithmetic slot with the matching heights, Frobenius data, auxiliary exact pencils and theta comparisons. A separate check in b09:witt shows that direct additive embedding of the local digit intervals into this model is impossible. The duration-b interval for (ℤ/p)ᴺ, N approximately n Mₙ/log p, has length b in I.tex 26749–26770 and is killed by p. In the bounded-rank ordinary interval model p is invertible after passage to the quotient. The source lifts through predicates and a Gaussian construction, which avoids demanding this direct embedding.

## Repair using cut ranks and tilted pressures as independent observations

The pressure test b09:pressures replaces actual linear realizability by a system of closed inequalities on named rank terms, pressures and near-optimizer witnesses. The ranks of repeated intersections and projections are unknowns constrained by the prescribed exact identities. Each fixed finite list reduces to rational approximations on a bounded grid. The lower degree can be unbounded in magnitude. Use the finite observations

    Cq(X) = sup_Y (d(Y) − q δ(Y,X)).

Then d(X) is the decreasing infimum of Cq(X). For each pressure objective with payoff Φ, the comparison to Cq(Y)+Φ(Y) for q at least Lip Φ tests all competitors. The upper estimate uses one near-optimizer working at every q. In the arithmetic limit it gives an actual maximizing cut. The joint version handles multiple horizontal competitors and one visible variable with different penalty weights. This is the comparison required by b20:F in teams/20/proof.tex. The inner optimization here is over every horizontal cut. Restricting it to the visible cuts could change the price.

A further point is that the whole degree identity for lower sets in product grids follows from the closed tests for tilted convolution. No unknown modulus for each individual cell is necessary. The proof is b09:forcedgrid, extending to interval convolution in b09:intervalconv.

Choose row and column scores strictly decreasing so the desired cells have strictly positive sum relative to a threshold. Multiply these scores by m and evaluate tilted calls at m times gap probes. The linear loss per unit of distance from the designated prefix is at least m times the gap. Removing the leading linear term in the call therefore leaves exactly the relaxed degree of the prefix in the limit. Interpolate the calls on a finite mesh. The jumps of the slopes are a finite measure whose prefix integrals recover both the leading term and the degree. Probes to either side of a cell center show that the integrated excess outside a band of radius εm vanishes. This gives the constant term of the product call cell by cell. In particular the product grid degree formula holds even if no degree had been supplied for the join. To pass to two intervals use scores (2,0,−2) and (1,0,−1). Only the desired middle pair survives at zero. Equal coefficients would retain two unwanted pairs.

## Remaining numerical hypotheses

Finite feasibility in every M for the actual combined geometric system is unproved. For example one needs the common tests of I.tex 26873–26883, restriction family rules at 33591–33652, packet and wall data at 34141–34360, and their comparisons under the changes used in rank.tex 44198–44277 and 47890–47956. The presentation identifies required terms and gives a proof of the pressure and product laws when the listed inequalities are jointly feasible. A choice of independent optimizers for individual geometric comparisons would not imply this joint feasibility.

The numerical schedules matter. An upper degree assertion needs a witness to the corresponding approximation by Cq. A fullness assertion needs its width threshold. In the two-price use of b20:prices the repeated count must already work for the fine optimizer selected later. The common diagram at the end of extension.tex lists the old and shifted equation squares, omitted permanents, repeated heads, both exits, common shifts and the path states for b20:q0 through b20:qu. The required raw error before division is the normalized error times the whole divisor. In particular the factor (u²)^(rd) cannot be discarded.

## Author checks

I checked the following cases with short in-memory Python standard-library calculations without writing generated data.

- For D in {2,4}, multiplicity 1 through 3 where used, and two or three repetition bits, 116 finite rational subspaces from seed 10993. Exact elimination checked that the normalized Walsh displacement equals twice the shear displacement and that the two-test cut bound holds.
- With seed 4132, 400 pairs of finite integer slope lists supported in [−30,30], clipped at 6, 12 or 18. I checked interpolation masses and knot identities, the two-variable clipping error and isolation of the middle call with unequal penalty strengths.
- On all Boolean lattices on one to four letters, all intervals, a modular function plus a convex function of cardinality. The distance envelopes were supermodular and the interval penalty bound held for the two tested linear objectives and all integer penalties from 3 through 9.
- A structural scan checked ASCII TeX, bracket, math and environment nesting, and the target of every reference in the fragment against the accompanying proofs in teams/09, teams/11 and teams/20. No TeX build was run.

These finite checks supplement the proofs. They give no finite feasibility result for the source geometry.
