# Verification of the two unit-distance bounds

Reviewed on 21 December 2026. The [manuscript](distances.tex) has LF-normalized SHA-256 f1ea78622050db013d049b41e86028d83f9c057a307d6abca551f1f6ce32e8f4. This is a mathematical proof with rational computations. No formalization or compilation check is claimed here.

## References and scope

The source checks for the crossing constants are recorded in [S01 of the earlier inventory](https://github.com/elliotglazer/peano-proofs/blob/public-v1.46.0/research/hn-85/proof/INVENTORY.md), LF-normalized SHA-256 0b2fb46f16ef9ac3ca88e7ddbbfd07b3ed601c3ca2a9724d94e15da16864eaf7. I used those recorded checks for this revision.

* Büngener and Kaufmann, [JGAA, file 3937, Theorem 4(a), printed page 149](https://jgaa-v5.cs.brown.edu/index.php/jgaa/article/download/3000/3042/3937), [DOI 10.7155/jgaa.v29i3.3000](https://doi.org/10.7155/jgaa.v29i3.3000). The statement applies to simple graphs with $n>2$. The edge range in the abstract describes where the result improves earlier estimates. Hence individual samples may have fewer than $5n$ or more than $6n$ edges. The pin uses the publisher file ID and page. The original review lacked a local byte copy.
* The same authors, [conference version, Theorem 6(a), printed page 29:4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol320-gd2024/LIPIcs.GD.2024.29/LIPIcs.GD.2024.29.pdf). This supplies $(73m-305(n-2))/18$ for the first calculation. The second calculation uses $(37m-155(n-2))/9$. The weaker inequality does not give the final contradiction at 470 with these coefficients.
* Ágoston and Pálvölgyi, [arXiv:2006.06285v3, Proposition 12](https://arxiv.org/pdf/2006.06285v3). The article derives the required bound on intersections directly. The perturbation is fixed before taking the sample. Retaining at most one arc per support gives a simple graph on the original vertices, including isolates. Its crossing number is bounded above by the number of surviving crossings in that drawing.
* The [1.48.0 source](https://github.com/elliotglazer/peano-proofs/blob/public-v1.48.0/releases/v1.48.0/lower.tex) supplies reusable proofs of the quadratic inequalities and interval estimates. The [assembly](article.py) pins that source. The [working proof for 467 pairs](https://github.com/elliotglazer/peano-proofs/blob/public-v1.49.0/research/hn-459/lower/eighty-six/five/edition149/lower.tex) is used only for the six-colour application. The reviewed draft of the latter had LF-normalized SHA-256 d699d82cb590419c2ebc2a5848df559163ae68a19a7d9bdac3c525162fcde773.

## Sign and multiplicity checks

For each matched pair of single arcs the improvement of $1/4$ is in expected score. Each unmatched single gains at least $1/18$ conditionally. The conversion to the intersection inequality multiplies by four. The subsequent average of the incidence excess subtracts $\mathcal E$ from the lower bound on $2s/9$, giving a negative sign in $K$. Each distinguished edge with a third point contributes one penalty. A nonunit pair with $c$ witnesses has $2c$ choices of distinguished edge. A unit triangle contributes once at each of its three unit pairs. The two diagonals of a rhombus are paired before comparison, with each used exactly once.

At frequency zero the edge embedding has squared distance $r^2$. It needs no normalization at zero. The angular mode one uses the odd case with denominator $43$. At $r=0$ the angular coefficient vanishes identically on the first interval. At the bends of the penalty the least of three smooth functions is bounded from above by a branch active at the expansion point. This is the direction required to obtain a lower bound from corner values.

## Arithmetic checks

Python 3.12.16, standard library, assertions enabled. The [replay instructions](PROJECT.md) use the files in these two directories. The checks cover all closed intervals by subdivision. In each run the special unit row is tested separately. The leaf counts in order are as follows.

| Test | Independent selection | Paired selection |
|---|---:|---:|
| Triangle polygons | 69,883 | 170,820 |
| Near, zero common neighbours | 779 | 1,850 |
| Near, one common neighbour | 27,581 | 100,580 |
| Shorter diagonal | 28,181 | 106,209 |
| Far, zero common neighbours | 3,843 | 38,504 |

[controls.py](controls.py) verifies both transformations from the saved decimals and checks 1,406 scaled parameters including the 198 rows. It verifies the sine and cosine enclosures, the two affine functions, the two small-order and two large-diameter margins, and the positive margins on all remaining orders. At 86 points the conference calculation excludes 471 pairs by more than three in the comparison. The journal calculation excludes 470 pairs by more than one. Reducing either tested pair count by one makes its margin negative even against the journal estimate. The [record](controls.txt) gives exact fractions.

The separate arithmetic and argument reviews can be identified by their original SHA-256 hashes. They cover the two calculations and the assembled article, respectively.

| Review | SHA-256 |
|---|---|
| reviewline/REVIEW.md | 894b87902faa3a9656f4ed64035dfede7623f3fb1ff7d9ba1cafcc026f05fb31 |
| review469/REVIEW.md | 0e0e4037838b3043f3283b7ea8768d6623d20454dd538e951e4b14132a76db36 |
| review469full/REVIEW.md | e024d5449e17de93bfd528ea8adf42ab5c97e96a5d061b32230636bd360c65c6 |
