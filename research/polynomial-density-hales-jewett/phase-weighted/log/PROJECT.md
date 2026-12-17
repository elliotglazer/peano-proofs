# R39 · From sampled phases to bounded lists

17 December 2026 UTC. Research scope for the transfer sections in the follow-up to the minimum-correlation paper. The preceding [R38 numerical law and inverse](../RESEARCH.md) and its dossier remain separate. This handoff supplements them. The joint assembly is managed by the project coordinator.

## PL-T1. Threshold extraction on the symmetric square

A word has one independent binary bit at each singleton and unordered pair. The endpoint comparison at size $h$ uses a uniform $h$-set and a uniform common exterior. The problem is to bound the uniform phase-test degree at which balanced signs with small correlations cease to have counts near the sharp negative benchmark. R38 proves a lower construction at order $n^2/\log n$ and an upper obstruction at any fixed positive fraction of $n^2$. The target here is to close the order gap.

Supply a finite argument for a probability law of normalized quadratic disk products on subsets of $k$ sites. At a sufficiently negative average on prescribed geometric size intervals, the binary sign matrix obtained by drawing signs independently with means the real parts of the pair factors should have bounded rank on a random restriction of size proportional to $k$ with a positive probability bounded away from zero. Also give a degree bound proportional to $1+\log_2|\mathcal A|$ for the phase witnessing spectral mass on a finite list $\mathcal A$ of binary masks, up to an arbitrary rational loss. These feed the independent [finite coding and upper argument](../../phase-symmetric/log/drafts/04/logarithm.tex).

## PL-T2. Arbitrary loss and divisibility

Allow rational $\eta>0$, positive minimum size and divisor, with the degree constant depending only on $\eta$ and the divisor. Seek the same inverse inequality as R38 up to additive loss $\eta$, with one distribution independent of the bounded real function. For this transfer a binary rank test alone is insufficient. Supply instead, for each length $k$, a common permutation-invariant list of at most $2^{Ck}$ pair arrays over roots of unity of bounded order. A disk product with a negative average below the specified margin should have total squared pair discrepancy plus total modulus loss at most $Ck$ from one entry. The comparison is in the original coordinates even for a nontrivial divisor. The [predictor](../../phase-symmetric/log/drafts/04/predict.tex) and [inverse](../../phase-symmetric/log/drafts/04/lossless.tex) give the global application.

## SP-T1 and SP-T2. Additional scope

The [support extension](support/PROJECT.md) treats arbitrary degree on a distinct cube and restrictions of the physical orbit models. It has its own revision and verification records and shares the numerical and interval inputs here.

## Artifacts and trust boundary

[dyadic.tex](dyadic.tex), [phase.tex](phase.tex) and [dictionary.tex](dictionary.tex) are sections for joint assembly. The statements are paper proofs using finite number codes in PA. No premise of formalization, no proof by software sampling, and no unproved external result is taken as an axiom. The project input statements with proof locations, mathematical checks and remaining scope appear in the [ledger](ledger.md). The [guide](RESEARCH.md) covers the drafts, research history, evidence and reproduction commands. Release selection and publication are left to the project coordinator. No external correspondence is part of this record.
