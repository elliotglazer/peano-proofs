# A five-colouring theorem for 466 pairs

[The article](single.tex) sharpens the pair bound for planar unit-distance graphs requiring at least six colours. It proves that their vertex sets determine at least **467 unit pairs**. The bound of **86 vertices** is unchanged. The graph of all unit pairs is essential. The note does not bound the number of edges retained in an arbitrary subgraph on those vertices.

## Dependencies

The signed [input list](INPUTS.sha256) gives SHA-256 values after CRLF to LF conversion. The paths there are relative to the parent of this folder. All direct inputs are local. The mathematical reference is the [companion article](../clean/combination/lower.tex), with the [companion manifest](../clean/SHA256SUMS). The inputs are the reviewed manuscript and source files used for this calculation. Subsequent changes in a typeset edition should be compared to those pins.

| Item | Scope | Source and check |
|---|---|---|
| C1 | Any finite set with chromatic number at least six, all unit pairs included | Companion sections on recolouring, the hexagonal colouring and the four-edge configurations. The new score uses the four-edge classification only for placements off the boundaries and with exactly four bad edges. |
| C2 | Cost of the base and the endpoint discounts | Companion sections on averaging and conflicts at the ends of a base. Same widths, signs, base normalizations and endpoint domains. The new count only removes events. Subtractions still occur within the original outer region, on events incompatible with contribution. |
| C3 | Exactly one same-cell neighbour at an active apex inside the strip | Section 1 of the note uses the matching or triangle alternative together with the companion's exclusion of a same-cell bad edge in an active triangle. Without the indicator of four bad edges the statement would lack justification. |
| C4 | Interval hit directions and volume | Section 2 of the note, [one.py](one.py) and [strip.py](../bands/strip.py). Both angle signs tested. The cap holds for any finite number of rays in any configuration. The reverse calculation in [check.py](check.py) obtains the same raw values. |
| C5 | Five length-two chains among five to nine chains at a vertex | Section 3 of the note, [five.py](five.py), [charges.py](../clean/charges.py), [endpoint.py](../clean/endpoint.py), [chain.py](../bands/chain.py). Inputs are the [apex profile](../bands/profile.dat) and [endpoint profile](../clean/endpoint.dat). The common angular rounding and interpolation proof is in the companion's integer verification. |
| C6 | Price table and degree sum | Section 4, [five.py](five.py), [degrees.py](../clean/degrees.py) and the [angular table](../clean/maxima.txt). The second program uses differently ordered lists and a relaxed recurrence. The two checks agree. |
| C7 | Final inequality | The mean is at most $2499208647603/500000000000$ whereas the pointwise score is at least five. Only arithmetic and the pinned companion's input theorems are used. |

## Reproduction

With Python 3.12 and NumPy, keep the folders named as in the signed input list. The computations read their inputs relative to the program files.

```text
python -B singlehit/five.py
python -B singlehit/check.py
```

The first command regenerates the [certificate](certificate.txt), the second the [alternate checks](checks.txt). Both commands have been run against the pinned inputs. The secondary check uses independent recurrences and shares the interval geometry and angular majorants with the first. It is an author verification. No external review or proof-assistant verification is represented here.

## Arithmetic ranges

Scaled interval products in the new calculation are below $100S^2$ with $S=14500000$. The per-row length is at most $S$ and the scaled weight at most $S/35$, so the positive prefix sums are bounded by $512\cdot16S^2/35$. The forward calculation checks every path maximum before its use in the next step and compares it with twice the largest such sum plus two. Reverse maxima are bounded by the final forward maximum, since all costs are nonnegative and every partial list can be extended to a full list with sentinels. Every angular value is tested below $100H$ in absolute value and the selected sums have at most ten terms. Impossible degree states start at $-10^9$, and adding 186 times the largest admissible price would leave them negative. Normalization uses unbounded rational arithmetic.

See the [research record](NOTES.md) for the discarded tests and corrections. All files in this folder other than the manifest itself are covered by [SHA256SUMS](SHA256SUMS).
