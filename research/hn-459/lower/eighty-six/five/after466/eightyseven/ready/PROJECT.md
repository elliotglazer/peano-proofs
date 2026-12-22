# Unit distances on at most 86 points in the plane

[Article](order87.tex) · [Witness](witness.txt) · [Original specification](SPEC.md) · [Research notes](NOTES.md) · [Verification](REVIEW.md) · [Hashes](SHA256SUMS)

Every set of $n\le86$ distinct points in the Euclidean plane determines at most $5n+37$ unit pairs. Consequently any planar unit-distance graph of chromatic number at least six has at least **87 vertices**. This consequence uses the [467-pair argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.49.0/research/hn-459/lower/eighty-six/five/edition149/lower.tex). The upper bound on pairs holds without a colouring assumption.

## Replay

Use 64-bit Python 3.12 with NumPy 2.3.5 as in the recorded run. From this directory run

~~~text
python -B verify87.py
python -B controls.py
~~~

Compare with [verify87.txt](verify87.txt) and [controls.txt](controls.txt). The first command checks the complete continuous certificate. The second checks selected evaluations by independent rational formulas and compares the displayed counts with the first output. The [numerical search](NOTES.md) is optional. Verification requires neither SciPy nor a semidefinite optimization package. Hashes use SHA-256 with CRLF converted to LF in text files and raw bytes for the NumPy archives.

## Claim inventory

| Claim | Source and hypotheses | Checks |
|---|---|---|
| Upper estimate for $S+2F$ | §2. At least three unit neighbours at every vertex. | [Crossing theorem and application](REVIEW.md). Every sample is simple with more than two vertices. |
| Three-point positivity | §3. All unordered triples with a special value for actual unit sides. | The norm expansion counts diagonal terms twice. A unit triangle contributes three codegree terms. Unit rhombi pair complementary diagonals. |
| All orders through 86 | §§3–4. Diameter at most six for the distance estimate. Deletion gives minimum degree six in a least counterexample. | The origin test bounds every ordinary value of $f$. The [verifier](verify87.py) checks all orders. |
| Rational data | §5. Interpolated $q$ and quintic vectors at $k=0,\dots,10$. | [Numerators](witness.txt), [format](SPEC.md) and exact endpoint tests. |
| Continuous inequalities | §§6–7. Closed triangle domains, degeneracies and diagonal tests. | [Integer verifier](verify87.py), [complete output](verify87.txt) and [review](REVIEW.md) including the pure derivative correction. |
| Six colours | §1. Complete all unit pairs before applying the five-colouring theorem. | At most 86 vertices give at most 467 pairs. The [earlier working source](https://github.com/elliotglazer/peano-proofs/blob/public-v1.49.0/research/hn-459/lower/eighty-six/five/edition149/lower.tex) applies. |

The original specification was frozen before continuous verification. Its proof explains the consequence at order 86 alone. The article derives the estimate for smaller orders as well. This proof gives no construction on 87 vertices.
