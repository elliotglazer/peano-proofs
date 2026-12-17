# Reading the positive kernel argument

This folder covers the two PG sections for R38. Start with the [scope](PROJECT.md). The conclusions and proofs are in the two TeX files. The [ledger](LEDGER.md) matches the source hypotheses and claims to named locations. [Findings](FINDINGS.md) separates issues, corrections and extra checks. [Finite controls](checks/README.md) provide independent small examples.

## Mathematical route

The finite chart is a word on the set of supports. The difficult point is to obtain entrywise information from an estimate that initially sees only the two constant words. Read the [measurement and recovery notes](notes/measurement.md) with [gram](gram.tex). The five effects retain both diagonal entries. The order of the conditional replacements matters. Arbitrary singleton restrictions with all common exteriors suffice. This is the reason that a block-stationarity premise from the earlier project can be left out.

The [boundary and block notes](notes/boundary.md) explain how to handle a tilted law of labels and how to pull back with independent block lengths. The residual need not be assumed independent under the original rounding. Positivity and the normalization tests suffice. See the [quadratic notes](notes/columns.md) and [quadratic proof](quadratic.tex) for the separate argument at degree two. It starts with disjoint rows and columns, so a choice of fictitious diagonal is unnecessary. The [application checks](notes/joins.md) include the common crossing entries in the two-block test and the rectangle argument on grouped arrays.

## Development log

Original TeX drafts are retained, including those superseded by stronger results. Each link below is to the changed module in a snapshot with its own manifest. The new explanatory notes are edited mathematical records of the checks, with reconstructions of some alternate arguments from these drafts. They are not a chronological transcript. The accompanying programs and their deterministic outputs are original test files. No private exchanges, personal data, outside preprint text or raw software cache are needed. The [component manifest](SHA256SUMS) fixes these files.

| Draft | Development on 17 December 2026 |
|---|---|
| [01](drafts/01/gram.tex) | Conditional real lower bound using three outcomes for the endpoints. |
| [02](drafts/02/gram.tex) | Full disk via the finite-group derivative inequality. The projection still only concerns the endpoints. |
| [03](drafts/03/gram.tex) | Five outcomes, all entries, boundary mixtures and recovery by repeated rows. Residual gap \(t^4\). |
| [04](drafts/04/gram.tex) | Spanning from frequencies and invariant tests on the original phase array. Added common linear change of basis criterion. |
| [05](drafts/05/gram.tex) | Residual gap \(t^2\). Separate random block lengths remove dependence on an unknown frequency vector. |
| [06](drafts/06/gram.tex) | Recovery by marked averaging replaces the row argument. Added the coefficient independence criterion and quadratic components including the nonreal ones. This is the current first section. |
| [07](drafts/07/quadratic.tex) | Direct proof for quadratic arrays using a collision test and character averaging. |
| [08](drafts/08/quadratic.tex) | Separate placement lemma, conditional independence, explicit role of the auxiliary law. This is the current second section. |

## Continuing the work

The proofs and tests here support the claims at their precise scope in the parent handoff. For a changed assembly compare the exact sections in [integration draft 04](../phase-root/drafts/04/pairs.tex) and their [line ranges](../phase-root/drafts/04/lines.tsv) with the ledger, especially the conditioning events in the cut and grouping applications. Re-run the controls with the same versions. A natural further problem is to remove the graded finite-group representation in higher degrees or improve the gap separating other components from the boundary. Neither strengthening is required for the present claims.
