# Fixed calculations in the catalogue comparison

The [main suite](COMPUTATIONS.md) concerns the transfer paper. Three longer calculations in the earlier papers enter at §§12–13. The [replay](fixed.py) repeats them from their original programs. It needs a checkout of [TauCeti at 8da081f](https://github.com/TauCetiProject/TauCeti/tree/8da081f38942c3b2b4930ac863f772106d6ef9d8) with the original LF bytes. The [list of objects](../../T29/tau-objects.txt) specifies the 29 required files. A directory containing the same bytes at the indicated shortened paths also works. Run from this directory with the [same tools](README.md#numerical-checks-of-the-assembled-argument) as for the main suite.

~~~text
python -B -X utf8 fixed.py /path/to/TauCeti
~~~

No checkpoint is read or written. The comparison normalizes CRLF to LF and checks every output line. The reference digest is checked separately. For each of the three outputs, deleting the last byte, appending a newline and changing the first byte must all fail. These nine tests check the comparison code. They are distinct from the mathematical negative tests on altered inputs.

| Calculation | Reference output | SHA-256 of the compared stream |
| --- | --- | --- |
| [Twenty programs including the source reread](../../T29/replay.py) | [205 lines](../../T29/results.txt) followed by `matched results.txt 20 programs` | `e980170856feaa49cec96daa5be686ddd25d538be129f116c4e4fc3a26eda130` |
| [Two Fischer actions](../../T11/paired.mjs) | [14 lines](../../T11/Checks.md#L64-L79) | `5b4d8c225b2b7990112940e24e29179a6b4b18b979de735aee5308f5bc078559` |
| [Thompson coset tables](../../T11/th-cosets.mjs) | [54 lines](../../T11/th-cosets.txt) | `c278c8004aa605ffd49e894728858820b58f548bf4bb7cdc1b5b59e3f402e790` |

## What these calculations prove

**The presentations.** The [source comparison](../../T29/sources.py) recovers the 26 entries, 124 generators, 707 defining words and 8,422 signed letters of the [literal list](../../../Shared/catalogue_data/words.json). Its digest is `49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198`. The comparison rejected a changed source and a sign change and a deletion at each position. These tests guard the connection between names and the exact words of the arithmetic predicate. The applications of the other calculations are in the [position-by-position analysis](../T29.md). The [native matrix check](../T29/native.mjs) in the main suite uses a different set of inputs from the AxiomMath proof.

**Fischer, positions 19 and 20.** The smaller calculation of the [31,671-point action](../T11/short.mjs) is included in the main suite. Its stabilizer chain and its parity and simplicity arguments are explained in the [short proof](../T11/FixedData.md). In the paired calculation, the second action has 306,936 points. The replay checks 57 and 136 literal relations respectively, all nine groups of stabilizer edges and the three suborbits of lengths $1,31671,275264$. These sum to the degree of the second action. The two image orders are $4089470473293004800$ and $1255205709190661721292800$. Use the [coset upper bounds and marking argument](../../T11/Diagrams.md) to pass from the permutation images to the groups defined by the words. The first orbit in the smaller proof belongs to a different action.

**Thompson, position 23.** After 195,210 identifications, 284,454 of the 479,664 rows survive. For the auxiliary group of order 504 each live row contributes at most $504/|S_r|$ cosets, with $S_r$ the recorded stabilizer. Exactly 759 live rows have $S_r\ne1$. Their contribution is 144,720, giving
$$
 [T:H]\le 283695\cdot504+144720=143127000.
$$
An actual stabilizer can be larger, which only decreases the bound. The two other bounds in the same run are 12,096 and 17,472. The [deductions T1–T7](../../T11/Thompson.md) and [comparison at 23](../T11/FixedData.md) use the lower divisor separately. The compressed enumeration alone does not prove simplicity.

**Scope.** These are fixed calculations. Passing from a finite presentation to all transition derivations can be done by a single [finite search with a proof of termination](../T29/Finite.md). This is a generator for those particular certificates. The certificates for the largest groups have not been printed or traversed in full. The graph and covering arguments at 24 and 25 require [additional mathematics](../T29/Sources.md), including the [seven faces](../T28/Faces.md). No numerical check of a permutation or matrix image replaces those arguments.
