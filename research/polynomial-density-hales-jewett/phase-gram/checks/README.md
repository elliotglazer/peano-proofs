# Finite controls for PG

All tests are internal diagnostics of necessary identities or possible failure modes. The proofs establish the general claims and do not invoke the outputs. The scripts are original, deterministic, use only the Python standard library, take no external input and use integer or rational arithmetic for the assertions. Decimal displays are rounded. Run with assertions enabled. The recorded text was reproduced byte for byte with Python 3.9.6 on 17 December 2026.

```sh
mkdir -p build
for f in gram finite columns tail
do
  python3 -B "checks/$f.py" > "build/$f.txt" || exit 1
  cmp "checks/$f.txt" "build/$f.txt" || exit 1
done
for f in drafts/*/
do
  (cd "$f" && shasum -a 256 -c SHA256SUMS) || exit 1
done
shasum -a 256 -c SHA256SUMS
```

The independent label and layout checks in [scope.py](scope.py) take the two TeX files in order. This is the preserved local compiler harness, using the [shared preamble](../../arity/preamble.tex). It stubs outside references and citations for typography only. Check their actual targets in the integrated article as described in the [ledger](../LEDGER.md).

```sh
python3 checks/scope.py gram.tex quadratic.tex
tectonic -C --keep-logs -o build build/scope.tex
```

The second command needs an existing Tectonic cache with the article packages. The final local test used Tectonic 0.17.0 with such a cache, 23 labels, 22 distinct reference targets, no duplicate labels and no warning or overfull line in the scope log.

## What was tested

| ID | Calculation | Diagnostic or contrary case |
|---|---|---|
| PG-M1 | [gram.py](gram.py), [output](gram.txt). Use \(\mathbb Q[\omega]\) for a primitive cube root, test all score/effect identities and all entries of a three-cell complex rank-one matrix. | 125 outcomes, 64 entries, 75 positive one-cell conditionings. Reversing the entry order gives 40 wrong answers. This finite mixed-phase table tests the measurement before the infinite consistency argument. |
| PG-M2 | Same script. All four-site label tuples for \(d=2,3,4\). Compare subset inversion, greedy basis coordinates, rank counts, pair signs and a two-block pullback. | For each \(d\) there are ties on deleting one sign. None has complement labels spanning the full space. The exhaustive sizes include lower-rank tuples. |
| PG-M3 | Same script. Exact convolution on the coset with probabilities \(1/3,2/3\) in \(\mathbb F_2^2\), eight blocks. | At \(N=2,7,32\) the independent-length bounds pass. The common-length failure probability is at least \(1/2\). If zero has mass \(1-1/1024\), even 512 drawings are all zero with probability greater than \(1/2\). |
| PG-M4 | [finite.py](finite.py), [output](finite.txt). Use the preceding script for support operations. Enumerate greedy canonical six-site configurations through \(d=4\), testing one-sign ties. | Full rank alone is insufficient. Robust complements have no ties, and at \(d=3\) there are 300 nonrobust ties. |
| PG-M5 | Same script. Encode all full masks by their subspaces in the dual of the site space. Compare unordered distinct pairs with equal sum, support sizes and intersection defects for \((d,n)=(2,5),(3,6),(4,6)\). | No output is another full mask. Repeated outputs occur only at defect one with a common intersection. Examples include multiplicity seven. The mask representation here uses all subset values of a Boolean function, equivalent by inversion to its square-free coefficients. |
| PG-M6 | Same script. Model 555 movements of unreplaced cells and previous conditional approximations at five sites, \(d=3\). | A smaller active face remains unmoved in the wrong order. Swapping onto an already occupied reserve can remove the only reserve site. |
| PG-M7 | [columns.py](columns.py), [output](columns.txt). Perfect cyclic forms through order nine and two binary examples. Test missing-diagonal lifts by enumerating the whole group, relations on triples and cyclic quadratic primitives. | 30 pairing cases, 378 lifts. A primitive can have order 16 on an order-eight group. Loss of generation after deletion gives two possible lifts in the negative test. |
| PG-M8 | Same script. Compare collisions of subset sums of repeated infinite-order elements to central binomial probabilities and test dissociated powers. | A single exceptional infinite-order column among zeros would give collision probability \(1/2\) even with 64 sites. Exchangeability is needed to remove that example. |
| PG-M9 | [tail.py](tail.py), [output](tail.txt). Evaluate all 32,768 five-site quadratics without constant, testing every suffix predictor at fixed pair positions and characterizing vanishing on the radical. | 8,437 rank-retained, radical-vanishing tests. For each fixed assignment of the pair coefficients exactly a fraction \(2^{-l}\) of loops give success at the first \(l\) places. Removing either hypothesis gives failures, masks 33 and 1. |
| PG-M10 | Same script. Lift exactly the four possible characters on a repeated binary alphabet, and count the third roots in marked translates of a cyclic quadratic. | Character twists preserve vanishing on including an independent additive singleton. One exceptional nonexchangeable column cancelling that singleton violates it. |
| PG-M11 | Same script. Exact rational checks for the density constants. | Minimum of the relaxed quadratic exceeds the chosen gain by \(9679/55770000\). |

All input sizes and stopping rules are in the code. As further examples one can increase the small sizes in the loops. Full subspace pair enumeration grows particularly quickly.
