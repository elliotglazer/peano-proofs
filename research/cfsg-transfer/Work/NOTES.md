# Assembly checks and mathematical notes

This working record of 19 December 2026 concerns the supporting papers for [Objective 2](Transfer/README.md). The [previous snapshot](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/Work) preserves the earlier arguments.

## Abelian Sylow subgroups

Four readings of [the same version](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/Abelian) cover chapters [1–10](VI-review/Reduction.md), [11–16](VI-review/Columns.md), [17–26](VI-review/Descent.md) and [27–31](VI-review/Recognition.md). They raised no outstanding mathematical objection. These are internal checks by Codex. The presentation argument generates transition proofs without expanding all the word derivations.

## The Thompson group

With Node.js 24.24.0 and CPython 3.12.16, run from the cfsg-transfer directory

~~~text
node Work/T11/th-cosets.mjs --small --large
python -B -X utf8 Work/T11/thompson_article.py --verify
python -B -X utf8 Work/T11/simple.py
python -B -X utf8 Work/T11/check.py
node Work/T11/paired.mjs
node Work/T11/subdiagram.mjs
~~~

A second full run returned 479664 rows with 195210 lost, 759 nonfree, 18528206 scans and index bound 143127000. Its output agreed byte for byte with [the recorded log](T11/th-cosets.txt), SHA-256 c278c8004aa605ffd49e894728858820b58f548bf4bb7cdc1b5b59e3f402e790. The other five commands succeeded, including the negative tests in [simple.py](T11/simple.py). The [separate review](Thompson-review/Review.md) covers the coset invariant and an independent test of the initial 209 labels. See [the review ledger](Thompson-review/README.md) for the shorter checks. This records the standalone presentation theorem T1–T9. Later local recognition claims require their own readings.

## Triality and the fixed centralizers

From the same directory run

~~~text
node B6/exceptional.mjs
python -B -X utf8 Work/Triality-review/check.py Work/Generation/triality.tex
python -B -X utf8 Work/T19-review/hexagon.py
python -B -X utf8 Work/Generation/oneclass.py
~~~

The first calculation checks the integral root data. The three Python runs agreed with [the trilinear and matrix replay](Triality-review/check.txt), [the hexagon replay](T19-review/hexagon.txt) and [the Janko replay](Generation/oneclass.txt). The first of the three read both tables directly from the revised manuscript. The hexagon calculation gives 819 points with diameter six and girth twelve. See also [the order-192 exclusion](Twelve/Exclusion.md), [the independent checks](Twelve/Checks.md) and [the Tits comparison](Tits/README.md).

## Further working results

The [rank-four argument](T25/Soluble.md) incorporates a [single induction on weight](T25-review/Weight.md) in its alternative formulation. The separate [rank-three reduction](RankThree/Completion.md) uses [a calculation on quadratic actions](RankThree/Quadratic.md) and [the two remaining primes](RankThree/SmallPrimes.md). The [closing argument](Signalizer-review/Finish.md) and [readings](Signalizer-review/README.md) specify the hypotheses. The soluble hypothesis must still be checked at each use.

The manuscript [on soluble local actions](Empty/README.md) includes the corrected direction of the section map in §18.2. See [the reading](Empty-review/Result.md). For the [binary theorem](Binary/README.md) the hypothesis on the largest local 3-rank is essential to the statement as given. The [projective-line theorem](T12/15-Selection.md) uses maxima of simple quotient orders. These are separate hypotheses, and the three proofs do not exhaust all possibilities for the original group.

## Manuscripts

The additional papers were built with Tectonic 0.17.0+20260731 in cached, untrusted mode, with the output directory separate from the source directory. Poppler rendered selected pages for inspection. The local Fontconfig installation gave a configuration warning. The printed mathematics and Latin Modern fonts were present. The publication files are working copies. The current [manifest](SHA256SUMS) identifies the exact PDF and TeX files, with earlier releases retaining their own manifests.
