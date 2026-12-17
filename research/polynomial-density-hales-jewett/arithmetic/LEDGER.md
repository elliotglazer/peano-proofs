# Arithmetic manuscript and review ledger

17 December 2026. Scope, exact statements, source URL and version evidence are [AA-00–02 and AA-S1–2](PROJECT.md). The evidence for the two mathematical roles is grouped here by use. Locations in the additive application record refer to draft 05 and increase by 27 throughout its unchanged mathematical body in [draft 06](drafts/06/paired.tex). The [input map](drafts/06/paired.tsv) gives all module hashes and the new boundaries. The probability notes use binary assembly 02. [Findings](FINDINGS.md) distinguish repaired versions from prior evidence.

## Additive result AA-01

|ID|Claim used and destination|Application and sources|
|---|---|---|
|AA-03|One finite profile and all lower-order inequalities for `aa:affine`|[Proof check](checks/paired.md). The character calculation, projector bounds, energy drop, finite bases and simultaneous witnesses are proved at 65–560. AA-S1 §§3–6 and Appendix A.8 motivate the choice of projector.|
|AA-04|Conditional atom reduction and paired group including the 2-part, used in `aa:recurrence`|[Proof check](checks/paired.md). Lines 562–963 give the coset decomposition, signs and quotient shift. Compare AA-S1 Appendix C. [Tests](checks/finite.md) check the finite normalization issues.|
|AA-05|Large Weyl moment case for `aa:conflict` and group bound for AA-06|[Proof check](checks/paired.md) and [contributing project](../arrays/PROJECT.md). Lines 965–1678 prove the graph and subgroup estimates, finite duality, ray decomposition, balanced updates and independent letter translations. Compare AA-S2 Chapter 50 and AA-S1 Appendix G.2.|
|AA-06|Conditional isotropic case for `aa:conflict`|[Proof check](checks/paired.md) and [contributing project](../rank-recurrence/PROJECT.md). Lines 1680–2369 give the exact skew constraints, hit laws, truncated factorial comparison, energies and both translated tests. Uses the actual AA-04 atoms.|
|AA-07|Remaining moment and Gaussian case for `aa:conflict`|[Proof check](checks/paired.md) and [contributing project](../moments/PROJECT.md). Lines 2371–3129 give operator and Weyl estimates, pairings, box-integral comparison, covariance preserving weights and their two-window bound, including the paired case.|
|AA-08–09|Final theorem, corollary, uniformity and opening assertions|[Closure check](checks/paired.md). Lines 3131–3273 combine the positive thresholds before the choice of the test size. Lines 1–64 give the supported introduction.|
|AA-T1–3|Optional exact examples and rejected variants|[Specifications, replay commands and outputs](checks/finite.md). No computation is required to prove AA-01.|
|AA-B1–3|Edition and inclusion of all ten exact inputs|[Assembly check](checks/assembly.md) and [content manifest](ADDITIVE-SHA256SUMS).|

All finite algebra uses counting norms for coefficient vectors and probability norms for functions. Character extension by adjoining one generator, Fourier inversion by orthogonality, prime decomposition by coprime idempotents, elimination and basis completion are the finite rules in AA-03–05. Indicator comparisons, repeated averaging, moment interpolation and all numerical limits are justified by moment inequalities, finite products and monotone estimates in AA-03 and AA-06–08. The proof supplies the finite spectral constructions, root-of-unity construction and Gaussian calculations. In particular neither a uniform version of a preprint nor an external quantified compactness theorem is invoked.

## Probability module AA-02 and binary review

|ID|Use in the assembled binary proof|Check|
|---|---|---|
|HP-01–06|Physical normalization, forcing, limiting spectrum, positivity, detector and finite extremum|[Hierarchy](checks/hierarchy.md), with pins for both stages and applied corrections.|
|BP-01–04|Common lower variables, character annihilation, wave consistency, weighted projection gap|[Separation](checks/plateau.md), including the XOR reindexing.|
|AB-01–05|Search over observable records, reservoir, low rows and conditional laws, comparisons after edits, one exterior mixture|[Binary balance](checks/bernoulli.md). AA-S2 §17.2 is a source of ideas. These applications use the conditional products of PA-03.|
|PA-01–04|Author check of `pa:pointwise`, `pa:kernel` and `pa:round` and their interfaces|[Probability notes](checks/probability.md) and [module](probability.tex). Consistent finite prefix arrays and arithmetic predicates suffice.|
|PA-05|Consumer, binary conditional atom exclusion|[Probability notes](checks/probability.md). The exact consistent law precedes approximation. At the last step all orders and the patch size are fixed before the ambient threshold.|
|PA-06|Consumer, transfer, remaining moments and covariance selection|[Probability notes](checks/probability.md) and [transfer project](../bridge/PROJECT.md). The two window levels follow the choice of one numerical schedule.|
|PA-07|Consumer, finite conclusion and three corollaries|[Closure](checks/probability.md). A single successful dimension gives the uniform upper size bound.|

These records concern the stated binary uses of AA-02. The other authors supply their own mathematical records. No full independent verification of the entire binary paper or of a stronger alphabet conclusion is asserted.

