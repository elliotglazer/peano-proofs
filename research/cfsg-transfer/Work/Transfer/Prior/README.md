# Intermediate texts of the classification transfer

**19 December 2026.** These are earlier proof sections and editorial sources for `cfsg-transfer-v1.0.0`. For the active proof use the [assembled manuscript](../../Papers/transfer.tex). The [concordance](../LOCATORS.md) gives immutable links for the earlier commits and explains the two numberings.

## Two reconstructions

The original pre-edit mathematical sources and the exact substitutions used by the section editor survived the provisional typesetting run. Its directory did not survive. Applying those substitutions again gave [earlyT07.tex](earlyT07.tex) and [earlyT22.tex](earlyT22.tex). Both reconstructions match the full SHA-256 values in the contemporary records.

* The earlier §15 was the text read for [the §24 check](../T16/Edition.md#L137). The 32 lines [86–117](earlyT07.tex#L86-L117) on equality of orders and the two exceptions agree in all three versions. The intervening change rewrapped two lines and made explicit the identity automorphism, the full automorphism group and the non-Held application.
* The earlier §30 is the one read for [§15, application 5.2](../T07/Edition.md#L133-L146). [The section argument](../FixedFamilies.md#L94-L107) then replaced the request for an embedding with a centralizer calculation. The final proof supplies the required section directly from the diagram, without a fixed embedding of a double cover of the unitary subgroup in the Baby Monster.

## The intermediate 174-page reading

[The original master](transfer.tex), [§15](T07.tex), [its references](T07-bib.tex), [§24](T16.tex) and [§30](T22.tex) retain the exact bytes used for the assembly `18b36369…`. The §15 and §30 texts were extracted unchanged from the assembled source. The other three are copies of the corresponding files before the next revision. Other inputs in that reading remain in their numbered directories. The paths in this earlier master refer to the parent directory. To reproduce the single-file source without overwriting any active input, run the [reproduction script](reproduce.py) from this directory.

~~~sh
python -I -B -X utf8 reproduce.py
~~~

The intermediate reading still has the incorrect subscript in §15. Use [the correction](../T07/Large.md), [the order calculation](../T07/Fischer.md), [the normalizer proof](../FixedFamilies.md) and [the proof in §30](../FixedFamiliesUpdate.md) for the new arguments. The archives give the texts actually assessed at each step. No completeness claim is made for every intermediate change of layout or working fragment.

## SHA-256 values

| Source | UTF-8 with LF |
| --- | --- |
| [earlyT07.tex](earlyT07.tex) | `0192693559deb5075064ecf6743152360b795cf6ee5c9b81db6d995a31d5a620` |
| [earlyT22.tex](earlyT22.tex) | `6fc531c4a95589729eb50e4576edb9e9e932e673fc3be7b6206f163b6edffe9e` |
| [T07-bib.tex](T07-bib.tex) | `bcb6fa97fab1119205a270007aaaea5c2e6548642b5bf7530466d78d9eeeefbb` |
| [T07.tex](T07.tex) | `b68ee912cd9f50fdb68a3f04a181065f214949bd56ec439fb53612a0f434c134` |
| [T16.tex](T16.tex) | `ff187fd12981d61613642f1c4f1bb924053e8d7e450f60e79cf7d569e7821faf` |
| [T22.tex](T22.tex) | `c9c55fef620513e85339adcc237d42088f6b575e581613dad3010e4bc8a2958b` |
| [transfer.tex](transfer.tex) | `796c32900cbc3294429f0b32ac4250dfa3abed4d04c74f5faf8a043f2b757a91` |

## Second assembly and final version

The subsequent [§15](T07-second.tex) and [its bibliography](T07-bib-second.tex) have SHA-256 `24e57f01a653365d5b0a3849928b8ee87be6c0b6c91280e7b9a2866b939186b7` and `63f5aaae2612817834c3441bcafcb633ed26aea0fdaac44518b2f620c83b6c5e`. These are copies taken before the last six class-order comparisons. Restoring them in the final master gives the assembly `2d82a1d3…` used for the [graph application](../../../../graph-isomorphism/Notes/Applications.md). The [current §15](../T07/section.tex) uses the further argument of [BOUNDARY §2](../BOUNDARY.md) for six groups. The three outputs of the reproduction script are the two intermediate sources in chronological order and the complete release source. It normalizes line endings, checks each digest and compares the last text with the standalone paper.
