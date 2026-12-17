# PSL · Diagnostic checks

The five independent diagnostics use only the Python standard library. CPython 3.9.6 gave identical output with and without `-O`. Each check raises an exception on failure. None depends on Python assertion optimization or external data. Compare from the directory containing this file. The code and expected outputs are bound by [SHA256SUMS](SHA256SUMS).

```sh
python3 -B -I -X utf8 checks/rank.py | cmp - checks/rank.txt
python3 -B -I -X utf8 checks/frame.py | cmp - checks/frame.txt
python3 -B -I -X utf8 checks/predict.py | cmp - checks/predict.txt
python3 -B -I -X utf8 checks/interpolate.py | cmp - checks/interpolate.txt
python3 -B -I -X utf8 support/checks/arity.py | cmp - support/checks/arity.txt
```

## PSL-T01 · Binary rank and the exceptional graph

[Source](checks/rank.py) and [output](checks/rank.txt). Exhaustion of all 32,768 symmetric binary matrices with zero diagonal on six vertices compares elementary row reduction with vanishing of all principal four-point Pfaffians. The ranks \(0,2,4,6\) have counts \(1,651,18228,13888\). For the rank-at-most-two cases all 8,980 splits with rank already captured on three anchor sites give the right predictions on all three remaining pairs. Replacing the two-by-two inverse by an identity gives 6,720 wrong predictions. There are 4,060 splits failing to capture a rank-two edge. This rules out using an arbitrary initial part. The 491,520 four-site samples also give the stated variance bound by direct sums. Six explicit hub graphs have probability at least \(3/4\) of missing every error but at least \(n^2/(5v)\) errors. This shows why the proof first records high-degree vertices. The six-vertex instances exercise local identities, below the asymptotic size assumptions of `ps:code`.

## PSL-T02 · Adaptive frame

[Source](checks/frame.py) and [output](checks/frame.txt). Two observed bits with four outcomes each determine the phase at a third bit. Sum the 32 effects of the three-step experiment exactly and verify normalization with common denominator 128. The predicted basis uses the conjugated parameter in the upper-right matrix entry. A check of 2,048 product-vector evaluations recovers the disk weights. Reversing the conjugation changes final acceptance on 128 of 256 real sign inputs and disagrees with the required range factor 512 times. The values are complex integers represented by Python complex numbers. Intermediate entries, dot products and sums have absolute value at most \(2^{12}\), so componentwise integer addition and multiplication in this test are exact in binary64. No trigonometric comparison is used.

## PSL-T03 · Prediction

[Source](checks/predict.py) and [output](checks/predict.txt). Use an invariant candidate list on three edges, radius-one Gaussian rational palette including \((3+4\mathrm i)/5\), four signed observations per edge and every order. The 1,152 updates check exact squared-loss identities, positivity, normalization and the rounding bound. For an independent check of the held-out step, enumerate only prefixes preceding a uniform target. Its expected loss is \(1510037/1058400\), exactly one third of the average total rounded loss. Revealing the target before prediction instead gives total \(237514733/56448000\). The observation loses unbiasedness on conjugating in the wrong direction. An early nonsymmetric palette gave the same nearest entry after all updates and did not detect the target leak. The paired opposite directions now test that failure. The small chart verifies the online identity without a large-sample conclusion.

## PSL-T04 · Interpolation and Fourier restriction

[Source](checks/interpolate.py) and [output](checks/interpolate.txt). Three choices of a two-color partition of eight bits, two palette entries and markers of degree one give 4,704 direct agreement checks. Newton interpolation on each bin is exact at integer counts one through three. On 86 words the exceptional sets differ between templates, so control on a single template would fail to cover their entire span. A count weighted only by palette indices need not identify the product after independent rational changes to the palette. The Gaussian integer values in these tiny sums are exactly representable. A second test uses nine sign tables on three sites. All 216 checks of the squared coefficient identity agree by direct Walsh transforms. Squaring the exterior mean instead of averaging its square fails in all 216.

## PSL-T05 · Size and arity

[Source](support/checks/arity.py) and [output](support/checks/arity.txt). The 121 packets on \(d+3\) sites for \(2\le d\le5\) expose every prior observation for a single test \(d\)-set. Adding another unrelated site would create 500 other unseen targets over this list. All hypergraphs on five sites at those degrees and all sample sizes give 7,234 direct variance and mean tests. The size checks run 72 symbolic regimes up to degree 40 without expanding \(n=2^{(4d+4)k^{d-1}}\), and 48 checks of row growth bounds. At \(d=2,\delta=2^{-64}\) the condition \(k\ge4d\) alone is insufficient at \(k=8\). At \(k=17\) the coarse exponent test fails but the actual square exponent fits. Both are consistent with the separate large-\(n\) requirement.

The main estimates come from the algebraic and probabilistic arguments in the paper. These finite tests neither assert nor substitute for their universal validity.
