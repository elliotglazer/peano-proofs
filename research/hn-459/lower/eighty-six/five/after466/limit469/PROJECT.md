# A bound on unit distances in sets of at most 86 points

[Article](distances.tex) · [Working notes](NOTES.md) · [Review](REVIEW.md) · [Earlier certificate](../limit470/PROJECT.md) · [Hashes](SHA256SUMS)

Every set of $n\le86$ distinct points in the Euclidean plane determines at most $5n+39$ unit pairs. Applying the [468-pair lower bound](https://github.com/elliotglazer/peano-proofs/blob/public-v1.49.0/research/hn-459/lower/eighty-six/five/edition149/lower.tex), a set of 86 points requiring six colours must determine either 468 or 469 unit pairs. The possibility of such a set remains open. All pairs at distance one are counted, even if a selected graph omits edges.

## Claim inventory

| Claim | Proof and assumptions | Inputs and checks |
|---|---|---|
| Arc drawing and sample | §2, minimum degree at least three. Matching crossing single arcs and optimizing unmatched arcs increases the expected score by at least one eighteenth per single arc. | [External statements and scope](REVIEW.md). Every simple sample retains all vertices. |
| Lower bound on single arcs | §2, $n\le86$. Double arcs contribute squared chord length in a sum over oriented incidences. The rest is bounded using the positive part beyond $3/2$. | [Tangent check](controls.py) at $233/100$. The penalty vanishes at the endpoints of a distinguished unit edge. |
| Distance inequality | §3, diameter at most six, $n\le86$. Euclidean and circular squared distances agree at length one. Odd angular frequencies use a difference of sums, even ones a single sum. | [First coefficients](../limit470/line.txt) and [second coefficients](biased.txt) with separate rows at one. |
| Triangle and pair tests | §§3 and 5. The two limiting values at distance two, degenerate triangles and special row at one are included. The penalty uses three smooth branches. | [First verifier](../limit470/linecap.py), [second verifier](biased.py), [first output](../limit470/linecap.txt), [second output](results.txt). |
| All orders | §4. A least counterexample to either affine bound has minimum degree at least six. Elementary estimates handle small orders and large diameters. | [controls.py](controls.py) checks orders 3 through 86, both signs in the final comparison and the printed tables. |
| Consequence for six colours | §1. The earlier 468-pair theorem is used solely to narrow the possible pair counts. | The earlier 467-pair five-colouring proof is independent of both numerical inputs here. |

## Replay

Keep limit469 and limit470 as sibling folders. From this directory run the following commands using Python 3.12 with assertions enabled.

~~~text
python -B ../limit470/linecap.py ../limit470/line.txt
python -B biased.py biased.txt
python -B controls.py
~~~

Only the standard library is needed. Compare with [the first output](../limit470/linecap.txt), [the second output](results.txt) and [the final comparisons](controls.txt). The final command checks stored counts and coefficients. The two preceding commands perform the interval computations.

To reproduce the TeX from the prior text and the exact coefficient lists run

~~~text
python -B article.py path/to/releases/v1.48.0/lower.tex --check
~~~

Use the [1.48.0 source](https://github.com/elliotglazer/peano-proofs/blob/public-v1.48.0/releases/v1.48.0/lower.tex) with the digest in [article.py](article.py). This optional comparison checks an existing article. Omitting the flag rewrites it. The proof can be read directly without this step. All local SHA-256 entries in [SHA256SUMS](SHA256SUMS) use CRLF to LF conversion and omit the manifest itself.
