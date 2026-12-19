# Part VI · Statements and conventions

## A1 · Simple tables with abelian Sylow group at two

[Theorem 1.1](01-reduction.tex#L29) concerns every table of a finite nonabelian simple group with an abelian Sylow 2-subgroup, in first-order arithmetic with existential induction. The output must supply [the full indexed catalogue answer](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L446-L590), including the isomorphism or signed-word data tested there. Field and presentation indices have the original orientation. The rank-two case uses the earlier four-group result, the soluble case uses strong embedding, and the remaining input gives rank three with first Janko or small Ree output.

## A2 · A local Sylow eight

The [second theorem](01-reduction.tex#L53) assumes just one nonsoluble involution centralizer whose Sylow 2-subgroup is elementary abelian of order eight. It allows an odd kernel. Its conclusion includes Sylow ascent, the actual centralizers, identification of the ambient group, and occurrence of both kinds of output. There is no assumed classification of the proper simple sections.

## Present scope

The [31-chapter paper](abelian-sylow.pdf) treats both questions. After [the reduction](10-separation.tex) and [the character calculation](13-seven.tex), the proof separates [the first Janko witness](16-janko.tex) from [characteristic three](../Work/T01/02-characteristic.tex). In the latter case it proves [triviality of the field image](../Work/T02/05-orbit.tex), [uniqueness of the action](../Work/T03/03-conjugacy.tex), [the matrix construction](../Work/T04/01-model.tex) and [the required isomorphism](../Work/T04/02-witness.tex). The larger classification still requires the four implications in [IV.22.5](../FinalRank/22-catalogue.tex#L426).

The proofs use the finite interpretation of I.1 with table and section bounds, finite field and character constructions, and exceptional arguments where uniform transfer requires extra work. Chapter 15 states its realization hypothesis separately and gives a sufficient test. The signed presentation comparison is the fixed-instance case of V.1. For the first Janko group the [signed transition generator](../Work/T04/J1.md) supplies the derivation lists in compressed form. Its arithmetic assertion is existence. Full lists have not been expanded.

## Record

This is an untagged working checkpoint in the research archive. Preserve the earlier five tagged editions. See [the inventory](REVIEW.md), [computations](COMPUTATIONS.md), [research handoff](RESEARCH.md) and the [project-wide brief](../PROJECT.md). The mathematical review of the complete assembly and its dependencies is a separate step before a release.
