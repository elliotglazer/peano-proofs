# Comparing successive assemblies

These are original work files of the integrating author on the four-dimensional project, 17 December 2026 UTC. Earlier conclusions apply at their stated versions and scope. For current status use [the author register](../VERIFICATION.md), [findings](../FINDINGS.md) and [the R31 record](../../../verification/pl4.md). The [main guide](../RESEARCH.md) also links the writers' development notes and the other readings.

## Source snapshots

These directories retain the actual module copies used together for early readings, with their assembler and output. They intentionally overlap the module history in [the drafts](../drafts). Each `sources.sha256` applies to the individual TeX files in that directory. Run `python3 -I -B combine.py --draft --verify pl4.tex` in any of those three directories. The [article checker](../../../scripts/check_pl4.py) verifies the ledgers, compares each assembly both ways and tests the match between 02 and A0. No draft substitutes for the [standalone release](../../../releases/v1.27.0/pl4.tex).

| Reading | Scope |
|---|---|
| [01](versions/01/pl4.tex) · [files](versions/01/sources.sha256) | A partial compilation. The graph section had not been included. [IA01–10](review-a.md) check the statement, number convention, geometry, pin and move arguments, relying on the proposed interface to the obstruction. |
| [02](versions/02/pl4.tex) · [files](versions/02/sources.sha256) | Identical to [A0](../drafts/a0/pl4.tex). [IB](review-b.md) takes the disk calculation through cut and paste, [IC](review-c.md) checks the planar, representation and graph calculations. The comparisons with later versions are stated separately. |
| [03](versions/03/pl4.tex) · [files](versions/03/sources.sha256) | Intermediate text before A1. [ID](review-d.md) checks the auxiliary sweep, pole and width calculations, identifying the version of the adjunction correction. |
| [A1](../drafts/a1/pl4.tex) | [IE](review-e.md) follows the relative bounds through the application. The original version of the angular calculation is corrected in [IG01](review-g.md). |
| [A2](../drafts/a2/pl4.tex) | [IF](review-f.md) reviews oriented tree operations, stationary bars, the stronger two-end test on the residual tangle, and how to fix the geometric sign without taking a square root by convention. |
| [A3](../drafts/a3/pl4.tex) | [IG](review-g.md) checks marked radii, writes out the dimension predicate and follows it through the boundary comparisons. |
| [A4](../drafts/a4/pl4.tex) | [IH](review-h.md) checks the six component changes. It also reviews clearing a Laurent comparison in all orders, including the scheme-level flag test, and a second proof of the width step. |
| [A5](../drafts/a5/pl4.tex) | [II](review-i.md) checks the forward references, two indexing directions, label lifting, fraction order, two linear comparisons and seam signs. |
| [A6](../drafts/a6/pl4.tex) | [IJ](review-j.md) rechecks the three changes, including application to the prescribed summands, and tests uniformity of the argument in the number model. |
| [A7](../drafts/a7/pl4.tex) | [IJ04–05](review-j.md) give the rational-cut objection to pointwise covers and check the finite family repair. |
| [R31](../../../releases/v1.27.0/pl4.tex) | [IK01–06](closing.md) compare the last three replacements and recheck the claim, the two coefficient maps, the exterior and the numerical conclusion. |

[IL01–04](challenges.md) preserve the final tests of a meridian twist invisible at its ends, an omitted facet with four shared faces, a possible boundary involving positive widths and two restrictions of represented tests. The arithmetic review [LG-01–14](../review/logic/README.md) and [Laurent support review](../review/price/valuation.md) give separate countertests and an alternate finite selection argument.

## Working arguments and diagnostics

- [The coarse row calculation](rows.md) develops a direct proof for a mixed tree. Testing a whole multiplied output after closing a row would require unjustified negative vanishing. Instead keep the target row factors free. Use the strengthened hypotheses in [IF04–05](review-f.md) and the final [grid argument](../cloud-grid.tex) when applying it.
- [The permutation check](tubes.md) describes the failure of an ordered diagonal under interchange and the signed boundary on nested sets of connected edges. [Code](tubes.py) · [output](tubes.out).
- [IC01](review-c.md) tests possible cancellations for an annular word at its maximal length and why downward neighbors matter. [Code](annular.py) · [output](annular.out).
- [Two witness predicates](certificate.md) gives representations of $K,w,r$ and complete tests on small standard spheres. [Code](certificate.py) · [output](certificate.out). A separate [comparison](../review/energy/predicates.md) tests against facet incidence, insertion rules and signed relabelings.
- [The collapse and cone test](../review/arrays/stellar.md) exercises different ambient subcomplexes and 7,824 length-three subdivision histories. The [code](stellar.py) and [output](stellar.out) are exact extracts of ARL4-L8, retained here for replay. They are compared to the original blocks on each run.

For the examples run `python3 -I -B` followed by the file name from this directory. They also run in the [offline replay](../../../verification/pl4/reproduction.md). The tests look for counterexamples and check conventions. All arbitrary-length assertions require their mathematical arguments. The preserved versions, even where their wording has become obsolete, are included in the [file manifest](../../../verification/pl4-files.json).

