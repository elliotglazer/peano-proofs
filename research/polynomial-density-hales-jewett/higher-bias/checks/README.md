# HB-C. Reproducible finite controls

17 December 2026 UTC. These are diagnostic tests. None of the general arguments assumes the success of a numerical search or an unverified computer theorem.

## HB-C01. Exact examples

Run from the directory containing [the guide](../RESEARCH.md).

```sh
mkdir -p build
python3 checks/bias.py >build/bias.txt
cmp build/bias.txt checks/bias.txt
```

Tested using Python 3.9.6, only the standard library and exact integer or rational comparisons. The program [bias.py](bias.py) has SHA-256 `0c9a619e1d7dc6fc53d68cd7cc86068f8a7980e6cb1b0368cb691b17992a9696`. Expected [output](bias.txt) has SHA-256 `48c382d47458fb22153fed84329f60617582b961dc1da04a4fb5f95ec29cb3a4`. The first diagnostic draft, [drafts/02/bias.py](../drafts/02/bias.py), has SHA-256 `62591ceadae984729951b545c4340723598bedce858e617746dc4eabe741ae40`. Comment edits left output unchanged. I reran both and compared the results.

| ID | Illustrative check | Adverse control or limitation |
|---|---|---|
| B01 | 196 Walsh combinations of triangular arrays over the two-element field, with widths 2, 3 or 4. The mean equals the joint zero probability and obeys the conditional new-column estimate. | Reusing a single column at successive steps defeats that estimate. |
| B02 | Fourth-root quadratic phase over eight count choices, a signed comparison with red counts of parameter 1/3 and two separated supports, and 17 doubling-length laws. | The uncorrected unsigned coupling fails four of eight comparisons. A parameter varying as 1 divided by the current length has larger aggregate replacement error than the tested fixed laws. |
| B03 | Newton inversion modulo repeated linear factors at gap 1/3. For both sides of lengths 1 to 8 the two complementary products sum to one and 576 rational Hasse derivatives agree to the required orders. | A root on both sides forces division by zero. |
| B04 | Terminal faces for 55 order and residue pairs, orders 2 through 11. Check cross intersections and coverage. Character extensions from the subgroup of order four in the group of order eight. | One fewer copy keeps coverage but breaks connectedness. A phase coupling an ordinary bit and a pin shows why equality at a single ordinary background alone cannot yield the free comparison. |
| B05 | Six strictly positive effects in three binary bases, with signs along the tested basis having probabilities 4/15 and 1/15, other outcomes combined into probability 2/3. At 120 lengths, the exact likelihood comparison obeys the affinity bound with factor 14/15 and the one-overwrite check. | An unrestricted independent binary phase dictionary permits a dominated positive submatrix with unequal diagonals. Its logarithmic size is too large for reconstruction. |
| B06 | 256 scalar cases modulo four for the replacement on a scaled pivot. | Lifting the factor freely on a unit pivot can change the result. The quotient of order two from the cyclic group of order four has no group section. |

In B05 the event of an incorrect decision after a possible overwrite is bounded by the event that the original signed sum is at most two. A change of one outcome alters the sum by at most two. Equivalently apply the square-root likelihood estimate to that smaller margin. The constants here are only for the example. The proof uses the actual minimum outcome probability for the chosen spanning measurement.

## HB-C02. Local TeX check

The module test used Tectonic 0.17.0 with its existing local resource cache and the preamble of the arity chapters. The following driver is sufficient when run from the indicated folder layout.

```sh
mkdir -p build
cat >build/read.tex <<'END'
\input{../../arity/preamble.tex}
\begin{document}
\setcounter{section}{13}
\input{../rank.tex}
\input{../phases.tex}
\input{../grade.tex}
\input{../covariance.tex}
\input{../compare.tex}
\input{../bands.tex}
\input{../filter.tex}
\input{../fields.tex}
\input{../pins.tex}
\input{../descent.tex}
\end{document}
END
cd build
tectonic --only-cached --keep-logs read.tex
```

The driver used for the recorded run concatenated these lines. It produced the mathematical sections without TeX errors or overfull boxes. The standalone test has underfull page boxes by lines 213 of grade.tex and 147 of descent.tex. The only missing references are the external article labels hg:tables, hg:spectral and hg:weakfamily, and bibliography item H. Those are supplied by the full article. This driver is for local checking and does not replace an assembly test by the integrating author. If the common preamble is not a sibling in an archive, use the common article preamble supplied with that edition at the indicated driver input.

## HB-C03. Manifest

Run `LC_ALL=C shasum -a 256 -c SHA256SUMS` from the module directory. The manifest excludes itself, the temporary build directory and any untracked scratch files. The submitted TeX modules and diagnostic sources are original. The numbered draft folders contain historical module or prefix snapshots. Hashes in older reviews must be compared to those snapshots, not reassigned to a later revision.
