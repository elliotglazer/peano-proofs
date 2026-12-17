# PW. Exact Walsh obstruction for common-exterior pairs

17 December 2026 UTC. This is the Walsh contribution to the R38 minimum correlation project, following [the article brief](../phase-root/BRIEF.md) and [initial calculation](../phase-root/notes/first.md). It replaces the earlier bound for a legal square sampler by an exact extremal calculation. This project is separate from existence of a pair in any fixed-density family and from the weighted converse for indicators with restricted phase correlations.

## Target

Use positive integers n,d, one bit at every orbit of ordered d-tuples including repeated vertices under an arbitrary subgroup of the position permutations, and any law on nonempty active subsets with any common exterior. Compute the value of the finite game in which the sampler maximizes the mean product while the two signs are a common Walsh character chosen to minimize it. Identify all extremizing distributions, the small-size cases, and sharp stability of the concentration on minimizing masks when the supports are uniform. Give the condition ensuring a coefficient of highest possible degree is present for use in the selector constructions. Examine economical support for a minimizing law.

## Trust boundary and evidence

The exact claims are to follow by elementary finite arguments in [walsh.tex](walsh.tex), using only the conventions in the article. All required structures admit finite tables. Probability laws may first use rational vectors. Statements for arbitrary laws are finite linear statements under the article's numerical conventions. No algorithm for deciding equality of arbitrary real inputs is assumed. The diagnostics will be exact but nonessential to the proof.

The ledger and notes in this package are for the same project research handoff as the article. Preserve earlier working arguments and versions, identify the exact scope of author review and diagnostic checks, and include an internal digest manifest. The package does not authorize publication, repository operations or redistribution of source materials. Any exploration of the distinct abelian polynomial bias question has to be identified separately from the Walsh claims.

## Added scope for R38

This folder contributes four sections to *Sharp counts for square changes in binary arrays*. Use the [cumulative research record](RESEARCH.md) and [ledger](LEDGER.md) with the [diagnostic instructions](checks/README.md). Edition 2 of Protocol A with the 16 December amendment governs this contribution. The project owner handles the combined release, repository operations and public links. The proposed research handoff path ends in `research/polynomial-density-hales-jewett/phase-walsh/`. This is a module submission for that assembly. It does not assert that a release occurred.

* [Equality](equality.tex) classifies equality for every finite abelian group in the degree-d phase disk using the group argument supplied in the same project. Its additive difference convention includes nonhomogeneous phases. Degree one has a different classification.
* [Integer tests](cut.tex) concern consistent exchangeable sign kernels on one bit per support. Normalized covariances with common marginal are also allowed. At d=2 the endpoint outside the binary extremal component gains 11/200 in the mixture inequality. At unequal means a separate parity argument also applies at higher d.
* [Location of the projection error](density.tex) uses the extra constraints of indicator tables in degree two. For every K,M≥1 there is a single bounded list of sizes at least K divisible by M and a rational law on it for which every sufficiently large ordered or symmetric square cube has weighted uniform pair count at least 10^{-4}(b/a)^2 for every family of density b≥a=81/250. Both models include loops. The exteriors are uniform common exteriors, including mixed cells. The proof is numerical in PA, with an exhaustive search specification. There is no efficiency claim for this search.

No unpublished result is taken as an unproved premise of these sections. They consume companion arguments identified in the ledger, including the earlier project's numerical-table conventions. The quadratic portion has a direct route through the companion degree-two argument. No external preprint is assumed. The separate existence results for all positive densities are outside this module. The numerical suites under checks and historical search under notes are supportive evidence. All proof inequalities are derived in the article without relying on a program output.
