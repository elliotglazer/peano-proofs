# CFSG in first-order arithmetic

Work in progress against [Peano Proofs, release cfsg-v2.0.0](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-mm0). The target is the single uniform statement in [§3 of the manuscript](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). Every passing group table must have a certificate identifying it with an entry of the specified catalogue.

**The classification theorem is open in this package.** The shared deduction [altLocalInputs](Shared/mm0/Alternate.md) includes explicit arithmetic for the cyclic and alternating tags. It supplies smaller simple sections and the entire case split from eight group-theoretic premises. The abelian case is [proved separately](Shared/mm0/README.md) with the actual tag-0 conclusion. Starting from the [local version](Shared/mm0/Local.md), a [separate checked reduction](B1/arithmetic.md) replaces the first of the eight premises by a minimal odd-order obstruction. None of those reductions proves its remaining premises.

## Read in this order

1. [Eight implications](Shared/mm0/Eight.md) gives the induction, the section hypothesis $K$ and the exact eight cases. The formal proof ranges over a bounded rectangle of numerical tables. [The executable section algorithm](Shared/Sections.md) follows the smaller archive construction in §6.
2. [Local tests](Shared/mm0/Local.md) expands the type and odd-prime rank conditions in arithmetic. The final nonzero-tag disjunction and its four renamings are parameters here. The five syntax premises express their boundedness and substitutions.
3. [Shared work](Shared/README.md) separates MM0 proofs from implementations and finite tests. It includes the normal-mask equivalence, collection, the cyclic branch and the signed-word identities.
4. The eight directories below contain proposed mathematical arguments, reductions and finite computations. A successful example or a paper argument does not discharge a premise in MM0.

## Branches

| Case | Entry point | Status and outstanding work |
| --- | --- | --- |
| B1, odd order | [Arithmetic](B1/arithmetic.md) and [cross-review](B4/B1Audit.md) | Candidate paper argument. MM0 still needs the denial of the minimal odd-order configuration. |
| B2, strong embedding | [Argument and dependencies](B2/README.md) | Candidate paper argument under odd-section solvability. This uses earlier results about odd sections and an additional induction for recognition. |
| B3, 2-rank at most two | [Case inventory](B3/B3.md) | Abelian and dihedral Sylow cases, small semidihedral cases and conditional models. Remaining semidihedral and wreathed cases need the full reduction and recognition. |
| B4, characteristic two | [Review and dependencies](B4/README.md) | Paper reduction using odd-order consequences. The necessary steps in B1 use only the specified local and solvable lemmas. |
| B5, component type | [Components](B5/Components.md) | Local structure and intersecting components. A complete reduction to catalogue answers remains open. |
| B6, $e\le2$ | [Quasithin](B6/B6.md) | Reductions for one maximal 2-local and several local subgroups. General recognition remains open. |
| B7, $e=3$ | [Even rank three](B7/B7.md) | Uniqueness and centralizer alternatives. The universal conclusion remains open. |
| B8, $e\ge4$ | [Large even rank](B8/README.md) | Specific extraspecial and unitary cases including a Conway presentation comparison. The general reduction and recognition remain open. |

The papers use the fixed numerical conventions of the manuscript. Any comparison to a named group must still give the required map or presentation witness. All claims of formal checking refer to the stated MM0 formulas, including any listed hypotheses. The checker does not certify a prose interpretation. No theorem counts from separate packages should be added together.

## Reproduce the snapshot

This is a working record from 18 December 2026, outside the reviewed claims of the release. For the checksums and local file checks use CPython 3.12 with assertions enabled. For both external proof checks add the C executable and the pinned MM0-JS source directory described in the [MM0 guide](Shared/mm0/README.md). Paths below are relative to this directory.

~~~sh
python -B check.py
python -B check.py --ccheck /path/to/mm0-c --js /path/to/mm0/mm0-js/src
~~~

The first command checks [the file digests](SHA256SUMS), local Markdown links, Python syntax, JSON and proof pairings. Only the second runs both reference verifiers. Individual proof guides include the commands for regeneration and deliberate corruptions. The branch directories document their own computational checks.
