# Corollary 18 research notes and replay

The [target](PROJECT.md) and [author checks](VERIFICATION.md) cover the local manuscript proposal. The starting archive is the [first public Hadwiger–Nelson distribution](https://github.com/elliotglazer/astra-6-3-math/tree/hadwiger-nelson-v1.0.0/hadwiger-nelson), including its [research history](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/RESEARCH.md). The proposal keeps the article's title, abstract, Corollary 2 and Corollary 17. A new introductory sentence points to the statement. The estimates and the three-dimensional certificate follow it in separate subsections.

## H18-W1. Choosing a single formula

The height of a tower matters here. Write \(E_0(t)=t\), \(E_{j+1}(t)=2^{E_j(t)}\). We want exactly \(E_3(92)\) at \(d=2\). The general table in Corollary 17 uses \(2J\) in that position at the double logarithm level, whereas the proof of Corollary 2 gives the smaller \(J+1400m+4\). They lie on opposite sides of \(2^{92}\). This is why a direct substitution into every row of the table does not work.

One possible three-dimensional argument would append zero to the two-dimensional points, retaining six colours. A route to more colours at larger order is already in the archive. [Spatialplus, Theorem 1](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/releases/v1.22.0/spatialplus.tex#L70-L95) gives eight colours at \(E_3(516)\). [Tree, final strengthening](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/releases/v1.22.0/tree.tex#L3119-L3133) gives nine at \(E_7(3000)\). These are comparisons only. A larger existing order bound does not imply the smaller order required here. The two tetrahedron constraints of §10.3 give seven colours at \(E_2(448)\), allowing a single ceiling instead of rounding down to six in dimension three. See [independent calculations](../review/check_simplex.py) for further small-dimensional estimates and an alternative polynomial test. The related [linear version](../review/simplex.tex) has a different objective.

For \(d\ge4\) the proof actually gives a bound below \(E_2(\max\{128,d\})\). The much larger constant in Corollary 18 keeps the display uniform and preserves the plane headline. At \(d=4\) the specific order and height bound is \(2^{20132659200}\). In dimension \(d\ge5\) one may retain
\[
           2^{d(2^{33+\lceil d/2\rceil}+32\lceil\log_2 d\rceil)}.
\]
For example at \(d=5\) the exponent here is \(343597384160\). This exceeds \(2^{d+32}\). The proof uses a different estimate that covers this transition.

## H18-W2. From spherical energy to a sharper comparison

For the radian characteristic functions \(f_n\), the quantity \(f_n^2+(f_n')^2\) decreases. At a negative minimum \(x\) of \(f_{n+2}\), the identities in §10.2 give
\[
 f_n(x)=f_{n+2}(x),\qquad f_n'(x)=-x f_{n+2}(x)/n.
\]
One may start the energy estimate at the preceding zero of \(f_{n+2}\), a stationary point of \(f_n\). With the zero beyond \(n/2\) this gives a factor \(2/\sqrt 5\) on the magnitude of the new minimum. The loss is substantial.

A second comparison uses \(h=-f_{n+2}\) on a positive excursion of \(h\) starting at \(z\) and \(f_n\ge-M\). Then
\[
 f_n'=xh/n,\qquad h'=n(-f_n-h)/x\le n(M-h)/x.
\]
Before a first crossing \(h=4M/5\) one has \(x\ge n/2\) and
\(f_n'\ge (1/4)hh'/(M-h)\).
Integration from \(z\) would force \(M/5\ge M(\ln 5-4/5)/4\), contradicted by \(\ln 5>8/5\). The last inequality follows by keeping through degree seven in the positive series \(2\sum_{j\ge0}(2/3)^{2j+1}/(2j+1)\). Thus one has a factor \(4/5\) even without finding stationary points.

The logarithmic radial variable streamlines both comparisons. It gives both the zero threshold and the factor \(2/\exp(1)\) by one tangent line on every negative excursion. Only the inequality \(\exp(1)>19/7\) is needed in the proof. A rational base below \(\exp(1)/2\) makes the ceiling an integer square-root operation. The convenient base \(19/14\) yields nine colours at \(d=4\) and twelve at \(d=6\). With \(4/3\) those counts would be eight and eleven. The rational choice also avoids any need to round an expression involving an exponential at an exact integer. In particular \(d=2\) is treated correctly by subtracting one **before** the integer square root division in [the checker](check_dimension.py).

## H18-W3. Version history

* [First assembly](drafts/01/double.tex), SHA-256 `2a1cc79822ca444b7e421fede293b44f65af4efda513337ad7d5f2448eb6e65c`. This has the final theorem and the first integrated proof. Its compressed ceiling induction needed the extra unit of slack recorded in H18-F1. Two displays were too wide.
* [Second assembly](drafts/02/double.tex), SHA-256 `69a07d01b72712f6ab3958a95ba383297822526e42661d8632bb1d138970055c`. This gives the explicit induction, adds the published simplex comparison and adjusts both displays. Two bibliography entries were alone on the final page.
* [Current proposal](double.tex), SHA-256 `430c42cc577a577ffc08cb7601922f764934f59f4c90a7db1d46415f2ca98624`. The introduction of §10.3 now gives literal tetrahedron coordinates. The recurrence shows which quantity it bounds. The 24th page holds the complete three-dimensional argument and all ten references. H18-F1–F4 in the [ledger](VERIFICATION.md) give the checks.

These working notes document the estimates, including discarded approaches. The two preceding source versions are preserved for comparison. Neither is the active proposal. The finite transfer results remain the author's linked internal proofs at the pinned edition. If changing the dimension formula, first check the ceiling at \(d=2,3,4\) and the product of the two spherical base bounds with the proposed count at \(d=5,6\), then redo the gap and order inequalities.

## H18-W4. Replay

Work in the directory containing this file. For the exact mathematical computation use CPython 3.9 or newer. The computation is deterministic and uses only standard-library integer and rational operations.

~~~sh
python3 -I -B -X utf8 check_dimension.py > reproduced.txt
cmp reproduced.txt check_dimension.txt
~~~

Set `ASTRA_HN` to the absolute path of the original `hadwiger-nelson` directory at the pinned public tag. To recreate the revised manuscript and diff from the exact original, run the following in a fresh copy of this proposal. The assembly command writes `double.tex` and `cor18.patch`.

~~~sh
python3 -I -B -X utf8 assemble.py "$ASTRA_HN/releases/v1.21.0/double.tex"
mkdir -p build/replay
cp "$ASTRA_HN/releases/v1.21.0/double.tex" build/replay/double.tex
(cd build/replay && patch -s -p1 < ../../cor18.patch && cmp double.tex ../../double.tex)
~~~

For the optional production checks, use Tectonic 0.17.0 with bundle v33 and a populated cache. If necessary populate the cache once with the same command omitting `--only-cached`. The check reads the PDF, auxiliary file and log together. It uses pypdf 6.21.4 and checks local paths against the supplied Astra copy. Network access is unnecessary for the replay once fonts are cached.

~~~sh
SOURCE_DATE_EPOCH=1797490800 tectonic --only-cached --keep-logs --keep-intermediates --outdir build double.tex
python3 -I -B -X utf8 check_package.py "$ASTRA_HN" build/double.pdf > production.txt
cmp production.txt check_package.txt
~~~

The [patch](cor18.patch) is based on the public Astra article. Its bibliography links differ from the private-source edition. The proposed insertion in [cor18.tex](cor18.tex) requires bibliography keys `HL` and `OV` supplied by the patch. No external-file inclusion is needed to typeset the resulting [single TeX file](double.tex).
