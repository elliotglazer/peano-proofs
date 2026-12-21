# Volume XI, correction to the joint positive domain

The [corrected source](../../../versions/corrected/vol11.tex) keeps the statement of Lemma 153.1 and every numbered assertion. It adds two unnumbered displays inside the proof. The original source has 32,540 lines and SHA-256 `408f1d7feb5ebed706970ba2e372d206815ba805c8b589a94ef8a9561172fdae`. The corrected source has 32,582 lines and SHA-256 `0035865bb439cd420849901ad565fbfe9b8521cee29c77f63ca2af72d55ca59f`. All hashes in [PINS.tsv](PINS.tsv) use UTF-8 with LF endings. Source paths there are relative to the rank project.

## Mathematical change

At original lines 19920 and 19959 the appropriate result is V, Theorem 45.2, lines 293–482. The two corrected citations are at 19920 and 19960. The earlier citations at 19868 and 19873 continue to use I, Proposition 11.3 for the angular carrier. One clearing exponent now serves the three modules on all the required grid sums. On degree-zero faces a lift to the first system is a cycle by injectivity on degree-one faces. Advancing by $6\cdot2^l-2$ transitions places it in the first augmentation image. Transitions on these images are isomorphisms, giving exactness in the coefficient for variable arity. At zero axes the grid sequence already gives the result. This agrees with the coefficient argument in EQ, lines 17996–18016. Saturated degree comparisons still use XI, Theorem 146.5.

## Source correspondence

| Original XI | Corrected XI | Correspondence |
| --- | --- | --- |
| 1–19919 | 1–19919 | Identical |
| 19920 | 19920 | Corrected theorem reference |
| 19921–19956 | 19921–19956 | Identical |
| 19957–19959 | 19957–20001 | Corrected theorem reference and coefficient argument |
| 19960–32540 | 20002–32582 | Identical with offset $+42$ |

The [range map](line-map.tsv) includes both hashes of each text block, including the last LF. The [section map](vol11-sources.tsv) retains the original fragment names and hashes. Only the inserted hash of §153 changes. Its corrected range is 19843–21775. The [citation map](vol11-cites.tsv) keeps the original fragment coordinates. The entries for the phase fragment at 78 and 117 now target V 45.2. In the integrated volume 649 outgoing citations are on unchanged lines, 698 move by 42 lines, and the two corrected references have the coordinates above. All 1,349 targets match the corrected text in order.

## Consumers

The source comparison preserves the ordered sequences of 505 labels, 1,796 environment delimiters and 159 section, tag and counter commands. The [label map](vol11-labels.tsv) records the old and new line of every target. Of these, 181 move and 324 remain on their original lines.

All 1,322 incoming references from the other fifteen numbered volumes still match their 221 distinct targets. The EQ and orbit location tables have 296 indexed uses of 92 targets. All agree on the original source pin, number and target label, and 102 of their target lines move. The eight companion manuscripts with volume XI citations have 151 formal citations in their reference tables. Their numbered references retain the same meaning. No consumer text needs renumbering. Location tables that carry the original digest, line or PDF page refer to the original edition. Use the new digest and mapped lines for this edition, and obtain pages from its typeset output.

## Role of AP

The general PA proof does **not** require AP as a separate publication. In EQ, lines 5166–5177, the growth and cusp-form assertions come from ML, Theorem 1.1, with the numerical comparison of RA, Lemma 3.1. The PA theorem in ML is stated at lines 71–79. For the ordinary price input, II 23.1 at 16946–16983, with the proof beginning at 18490, treats the common geometric price and simultaneous local means on Euclidean and tripod sites. III 30.2 at 8020–8041 applies this theorem at charge $1/t$. XI 160.11, originally 32332–32403 and now 32374–32445, uses that route. For the color sum XI 152.1 uses the finite interval argument of Er v1.28.0 directly.

AP provides additional finite adelic arguments for the ordinary sign estimates in the weaker arithmetic route. Those estimates are useful independently. The common PA price theorem and the growth input above do not depend on AP. The publication distinction leaves intact the cited inputs from Er and the other sources of ML and II.
