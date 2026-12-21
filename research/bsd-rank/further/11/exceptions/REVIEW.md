# Author review of exceptional primes

**Disposition.** The deleted parenthesis supplies no premise of corrected EQ. The separate `EQ-exceptions.patch` clarifies the existing choices at EQ 528–531, 1536 and 3217–3219. No statement, numbering or citation changes. The patch is optional for this change in R. The underlying distinction is necessary. A prime satisfying a cardinality test alone does not certify membership in the bounded unramified menu.

## Source control

I checked the selected text of revised R at commit `25d68c071b4859f800ddbe07a3d51f37830104d2`, blob `04e0b4a41be2fdc88596c83f35bddeaec91e2a3f`, against the earlier local R identified in SOURCES.md at `82134501e62799757b9ca899d24403885c3dd1bf`. The line ranges in the following table are inclusive.

| Revised R | Earlier R | Result |
| --- | --- | --- |
| [3346–3357](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L3346-L3357) | 3009–3020 | The initial finite exclusions and the auxiliary size test agree. |
| [3501–3516](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L3501-L3516) | 3164–3179 | The definition of test prime agrees. A later definition changes emphasis. |
| [10815–10831](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L10815-L10831) | 10474–10490 | The bounded unramified list remains in force. One defined term changes emphasis. |
| [10854–10911](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L10854-L10911) | 10513–10570 | The scope at 10882–10884 drops the parenthetical inference. The scale conditions remain. |
| [11040–11061](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L11040-L11061) | 10699–10720 | The bridge separately requires a test prime in the retained menu and the scale conditions. |

This is a comparison of those passages only. No claim is made about unrelated revisions or the full proof in R. The older R references in XV 21124–21135 describe conditions on the vertical restriction problem. The use of XV 222.10 in EQ 790 and 6091–6098 is the ordinary additional-label inclusion at XV 19341–19437. The local input used at EQ 1549–1556 is VII 88.3 and X 136.16. The two auxiliary prime powers of R are absent from that proof.

## Independent checks

1. EQ 74–81, 439–455, 519–531, 1363–1383 and 1535–1576 use the old station exceptions before the signed test. SG 84–102, IX 18737–18755, X 3290–3315 and 3358–3370, VII 5441–5453, 5475–5480 and XIII 9606–9612 supply the coefficient and local requirements. EQ 5816–5823 and XVI 29692–29709 explicitly preserve those weights.
2. EQ 3157–3177, 3217–3246 and 20900–20923 use one comparison background for both signs and the waves. I checked CE 4454–4460, 5121–5146, 5149–5178 and 5496–5526 against SR 77–98. A late unpriced omission would affect the scalar term. NOTES.md gives a test detecting it.
3. EQ 687–724, 5828–5863 and 6090–6098 distinguish contact trials and generic interpolation. PU 3640–3652 and 6178–6228 make the distinction effective. EQ 4152–4188, 4910–4932, 4991–5006, 7002–7027, 7053–7066, 7335–7341 and 7398–7414 use the later places in the order permitted by XIII 3270–3340. No step examined requires a late point field to be unramified at the original comparison primes.

## Verification record

The LF SHA-256 of the 28,676-line frozen EQ is `b4c5117d60b8db5f3629a28afe44313f075b0871e49bd9284e212ce19d1c4f3f`. Replaying the three diff hunks in memory, including original line counts and all context, yielded 28,693 lines with LF SHA-256 `c5a0368d346fc2ec76374d226f2193003d08fe80c6dd3fce5b17aa3c64f61ea0`. The ordered 287 labels, 792 reference commands and sequence of structural environments agreed. Exact rational checks covered the log 5 inequality in NOTES.md and 5,145 truncation comparisons with old ramification 1–5, relative index and scale 1–7, and lengths 0/11 through 20/11. They supplement the proof.

PINS.tsv records local paths relative to work/bsd-rank. Local hashes normalize line endings to LF. Revised R slice hashes use the indicated inclusive lines joined with LF and no trailing LF. No frozen source was changed and no build was run.
