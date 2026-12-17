# Why the short amendment works

## HS-W1. Three possible proofs

The [proposed version](double.tex) retains the full exponential count in a one-page addition. The first values in dimensions \(2,3,\ldots,10\) are \(6,7,9,10,12,13,15,18,21\). The upper bound on the graph order also controls coordinate degrees and heights. The [ledger](VERIFICATION.md) checks every new input.

The [earlier longer proposal](../rank/double.tex) has the same statement and a separate three-dimensional check at normalized gap \(1/3180\). Its [notes](../rank/RESEARCH.md) derive the logarithmic change of radial variable. Reviewing the older examples at their exact citations produced a simpler option. The already cited [RG §7.1](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/earlier/v1.21.0/radicals.tex#L1085-L1109) uses the same marked tetrahedron geometry with **different weights** and gives normalized gap \(1/3144\). This one input replaces the separate calculation. The transfer at this gap gives the same order bound. The endpoint checks in higher dimensions simplify too. A positive cubic lower sum gives monotonicity in the next two lower dimensions. This removes fourteen shifted-coefficient tests. No new extensive numerical computation is required.

A separate [floor alternative](floor/double.tex) uses the plane witness in dimension three. It gives exactly \(\lfloor6\cdot2^{(d-2)/5}\rfloor\) colours with no extra reference. In particular the counts at \(d=3,4\) are only six and seven. Its short analytic argument uses
\[
 f_3(t)=\sin(t)/t,\quad f_5=-3 f_3'/t,\quad f_3=f_5+t f_5'/3.
\]
At a negative minimum \(t>0\), one has \(\sin t=t f_5(t)\), \(\cos t=(1-t^2/3)f_5(t)\). The first identity gives \(t>\pi\), the second gives \(\cos t>0\), hence \(t>3\pi/2\). Therefore \(-\tan t=3t/(t^2-3)<1\), so \(t>7\pi/4>\sqrt{30}\). It follows that \(|f_5(t)|<3/\sqrt{999}<2/21\). A negative minimum exists since \(f_5(2\pi)<0\) and \(f_5\) tends to zero. The elementary estimate \(\pi>3.14\) follows for example by summing the alternating arctangent series for \(4(\arctan(1/2)+\arctan(1/3))\) through the negative term of degree seven. Projection gives the same bound for \(f_6\), and the comparison factor \(2/\exp(1)<3/4\) covers the two-step growth \(2^{2/5}<4/3\). Here \(q_6<21/2\). The dimension-four start uses energy at \(9/2\) to get \(f_4\ge-1/6\). With \(k=\lfloor q_d\rfloor-1\) and \(D=I_k/k\) the gap is \(1/k^2\). For \(d\ge4\), \(q_d^2\le2^{d/2+4}\) by comparing at four and the one-step growth rates. The rest follows from Corollary 17 as in the recommended proof. The source of this alternative has SHA-256 `2247497b0272824811bc6d34009960f09634142df3ebfe7ab2f0108ed268c225`.

If an integer-linear formula is preferred to a ceiling, \(\chi(G)=d+4\) follows by deleting vertices. Indeed \(6r^{(d-2)/2}>d+3\) for \(r=19/14\), by the first two cases and increments greater than one starting at \(d=3\). This loses the exponential growth. The recommended statement uses the ceiling, which is exactly computable by integer comparisons.

## HS-W2. Replay

Use a fresh copy of this directory and set `ASTRA_HN` to the absolute path of the original `hadwiger-nelson` directory at the [pinned public tag](https://github.com/elliotglazer/astra-6-3-math/tree/hadwiger-nelson-v1.0.0/hadwiger-nelson). With CPython 3.9.6, the following standard-library checks reproduce [the small computations](check.txt) and the exact [archived three-dimensional receipt](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/verification/evidence/hadwiger-nelson-v1.0.0.json#L1065-L1077).

~~~sh
python3 -I -B -X utf8 check.py > reproduced.txt
cmp reproduced.txt check.txt
python3 -I -B -X utf8 "$ASTRA_HN/scripts/check_hn_three.py" > three.txt
~~~

The following commands recreate the complete TeX and diff, then check patch application in an isolated directory. The first command writes `double.tex` and `cor18.patch`.

~~~sh
python3 -I -B -X utf8 assemble.py "$ASTRA_HN/releases/v1.21.0/double.tex"
mkdir -p build/replay
cp "$ASTRA_HN/releases/v1.21.0/double.tex" build/replay/double.tex
(cd build/replay && patch -s -p1 < ../../cor18.patch && cmp double.tex ../../double.tex)
SOURCE_DATE_EPOCH=1797490800 tectonic --only-cached --keep-logs --keep-intermediates --outdir build double.tex
~~~

The production replay uses Tectonic 0.17.0 with its default v33 bundle. For a new installation omit `--only-cached` once to populate the fonts and package cache. All three versions above are local working arguments. Their inclusion here does not replace the [pre-existing research archive](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/RESEARCH.md).
