# P4-T07 · Normalization, the shuffle and the homotopy of the complementary summand

This test supplements the flag, rooted-tree and shuffle-cut examples in [P4-C04–05](cloud-tests.md). It compares the actual chain and Hom signs with `cl:multibars` in [05-cloud-calc](../drafts/cloud/05-cloud-calc.tex), SHA-256 `dd46115027080e3f802960c8de59b1e138fb22619219e766dc8fdd5264a85ba0`. The initial inputs are all products of two ordered standard simplices $\Delta^a\times\Delta^b$ for $a+b\le4$, including points. No numerical package is used.

```sh
python3 -I -B checks/check_transfer.py
```

| File | SHA-256 |
| --- | --- |
| [Source](check_transfer.py) | `808d00672b54e5d438d23380954cd4c4245c0c31e848ad3509aeafbe90d18cba` |
| [Expected standard output](check_transfer.txt) | `243d802e31c22fb628828101728bf2cc9036e4c5bc6c58d303b7b5d33ad43873` |

The matrices here have integer entries. A word for the diagonal $D$ is a weakly increasing list of pairs in the product order. A normalized word has no consecutive equal pairs. In the separate total $S$ take two independently normalized words. Use the source boundary on a tensor with the sign of the length of the first simplex on the second term. The shuffle $j:S\to D$ inserts the steps of one path between the steps of the other, with the permutation signs. The Alexander–Whitney map $p:D\to S$ takes the first coordinate of the prefix and the second coordinate of the suffix, sharing the cutting vertex. Both differential equations and $p j=1$ are checked on the corresponding bases.

On the unnormalized diagonal take the universal homotopy by coning $(1-jp)x-H_0(\partial x)$ to the first vertex of $x$. This uses all degeneracies. Check the cycle condition before coning. To pass from normalized chains back to unnormalized chains take the section successively applying $1-s_i d_i$ for $0\le i<r$ in degree $r$. The test checks that its projection is the original normalized class, it kills all degenerate generators, it has the first $r$ faces zero and it commutes with the boundary. The homotopy $H$ uses this section followed by $H_0$ and normalization, with $1-jp$ on either side. It satisfies $\partial H+H\partial=1-jp$, $Hj=0$ and $pH=0$ in the samples.

In the cases $a+b\le3$, compose basis covectors with $1-jp$ to test $\ker(\operatorname{Hom}(D,\mathbb Z)\to\operatorname{Hom}(S,\mathbb Z))$. Differential on degree $r$ is $f\mapsto-(-1)^r f\partial$, so the contraction should be $f\mapsto(-1)^r fH$. An initial negative control using just the edge across the square gave no discrimination. Its term $fH$ is zero and $df$ has even degree. Instead the cochain supported on $((0,0),(1,0),(2,1))$ in $\Delta^2\times\Delta^1$ kills every shuffle and detects omission of the degree sign. Two other negative controls omit the permutation sign of the shuffle and reverse the order of the factors in the section.

All positive tests passed on Python 3.9.6, with 15 simplex pairs, 303 tensor words, 3,065 section tests, 447 normalized diagonal words, 104 terms in the homotopy images and 38 nonzero kernel cochains. The three incorrect conventions failed the indicated tests. The examples do not establish a general identity on simplicial modules, coherence of geometric operations or a four-dimensional obstruction. The arbitrary-arity calculation is in the proof and reviewed separately.
