# Rational labelled Fourier certificates

The [paper](../../releases/v1.7.0/scores.pdf) gives the mathematical statements and a finite arithmetic proof. This directory contains five inputs for [the checker](../../scripts/hn_labelled.py), their exact output files, and one small graph specified by every vertex and edge.

Run from the repository root with Python 3.11 or later and its standard library.

```sh
python scripts/hn_labelled.py research/hn-labelled/six.json
python scripts/hn_labelled.py research/hn-labelled/six.json --replay research/hn-labelled/six-output.json
python scripts/hn_spindle.py
python scripts/hn_scores.py
python scripts/hn_tetra.py
python scripts/test_hn_labelled.py
```

The first command prints a new report. The second verifies the certificate and compares the report byte for byte with the supplied file. The report includes the SHA-256 of the input bytes. The reader rejects duplicate keys, decimals, exponents and nonfinite numbers. Supply a rational as a JSON integer or a string such as `"-5/17"` with a positive denominator. Counts, labels and indices must be JSON integers. All indices start at zero.

## Examples

| Input | Test | Gap | Conclusion |
| --- | --- | ---: | --- |
| [six](six.json) | Proper colouring with five labels, one unit pair in dimension three | 5/156 | Degree at most 7,488 and monochromatic proportion at least 49/2,496. The matching argument gives degree at most 124 and proportion greater than 1/9,437,184 on another graph. |
| [twins](twins.json) | Ten labels in classes of sizes 1, 2, 3, 4 | 1/15 | Both endpoints cannot always lie in different classes. The [eight-point example](spindle.json) witnesses this directly. |
| [skew](skew.json) | Strictly increasing labels on an ordered pair | 1 | The skew part gives the entire objective. Symmetrizing the local score loses the obstruction. |
| [majority](majority.json) | The first label has frequency at least 1/2 and is independent at distance $\sqrt 2$ | 1/24 | These two requirements are inconsistent for the sampled laws. The input exercises the circle tail estimate. |
| [joint](joint.json) | Two unit pairs have agreement probabilities a quarter apart | 1/4 | The joint segment fails even though the two separate ranges intersect. |

The first example uses three-dimensional sphere averages. The planar five-colour application in [the paper on scales](../../releases/v1.6.0/shift.pdf) also needs a geometric argument. None of these inputs presupposes that the planar argument has a quadratic certificate.

## Input

- `dimension` is $n\ge2$, `colours` is $k\ge1$. Supply a symmetric rational $k\times k$ matrix `D` and a nonempty list `matrices` of rational $k\times k$ arrays. Matrices in that list need not be symmetric.
- `patterns` is a nonempty list. Each entry has distinct rational `sites` in $\mathbb R^n$, `allowed` and `terms`. Use a nonempty list of distinct label words in site order, or `"*"` for every word in lexicographic order. A term `[i,j,h,c]` adds $c$ times matrix $h$ to the coefficient for the ordered sites $i,j$. A diagonal term is allowed. The empty list of terms contributes zero.
- For independent pattern laws use `means` equal to `"*"` for the whole simplex or a list of probability vectors for the vertices of an allowed polytope of means. For linked constraints use `{"joint":[...]}`. Each vertex has a probability vector `m` and a list `laws` of probability vectors, one per configuration in the specified order of its words. The allowed domain is the convex hull of these joint vertices.
- `tangent` is one probability vector used for the affine majorant in Section 6.2 of the paper. `gap` is a strictly positive rational lower bound on minus the maximum objective.
- `grid` specifies the positive integers `end` and `steps` and a nonnegative integer `terms`. In the angular coordinate $x=2\pi t$ the mesh is `end/steps`. The polynomial in $x$ has degree at most twice `terms`. The default `--limit 100000` caps individual local enumerations, the number of grid nodes, the Taylor remainder order, the bit length of the cutoff and the number of tail corners. This is a convenience for small input files. Run trusted inputs and allow adequate resources.

## Reading a result

The checker evaluates the actual ordered scores on the supplied words. Only for the spectral condition does it take symmetric parts and combine equal squared lengths. It checks all tail corners and the grid with a rational error allowance on the zero-sum subspace, by the tests of Section 6.2. A failure can indicate an inadequate mesh or majorant. It gives no existence result for colourings.

The `finite_model` fields give the parameters for the full pattern theorem, with the rotation count defined by Section 6.1 of the paper. The norm bound $C$ uses the sum of the entrywise absolute values before collecting terms, plus two. The sampled laws refer to the translation and rotation distributions in the theorem. They need not be the uniform vertex and edge laws of a graph.

For two-site configurations with free means, `pair_bound` gives the separate sparse graph conclusion. For each configuration take its maximum score over all words minus its maximum over allowed words. The sum $B$ of these differences bounds the loss from violations. The weights in input order are the differences divided by $B$ and $w=\lceil B/g\rceil$ for gap $g$. Combine repeated lengths by their total weights and average the costs conditionally at those lengths. One construction bounds the degree at each length and samples edges uniformly within that length. Another bounds total degree and samples a uniform edge of the selected graph, which may omit some lengths. The costs use a fair choice of orientation. Completing the graph by adding all missing pairs at the specified lengths preserves a hard obstruction but can change both degree and violation fraction.

The `matching` entry uses Theorem 10. Write $\alpha=g/B$. The default parameters at large reciprocal gap are those of (28). For smaller inputs the program first tries to find the least integer $d$ with $k^2(1-\alpha)^d<1$. It tests $3\le a\le96$ in order with $\epsilon=2^{-a}$ and $\beta=\epsilon/(2a)$, using $1-\alpha+3\epsilon$ for the bracket in (26). It falls back to (28) if the power budget or the final comparison fails. The smaller-degree graph has its own $t$ and $X$ from (27) and the size formula in the paper on colour distributions. Use the same symbolic expressions from `pair_bound` with these substitutions. No optimality of the graph degree is asserted.

The [tetrahedron calculation](../../scripts/hn_tetra.py) checks the four examples in Section 8 separately. It combines a regular tetrahedron and its centre with a second marked tetrahedron or a collinear set. The latter gives degree 60 for five labels and 210 for six labels at monochromatic proportion greater than $10^{-6}$. It evaluates all signed sums and strict inequalities with integers and fractions.

Here $b$ counts distinct irrational lengths. The degree over $\mathbb Q$ uses $2^b$ as a bound for the input field degree. For a squared length $a/c$ in lowest terms use $\sqrt{ac}/c$ in the coordinate height formula of [the paper on colour distributions](../../releases/v1.7.0/profiles.pdf), Section 6. The outputs retain large powers symbolically. These are existence and description bounds. The checker does not enumerate those graphs.

## The graph file

In [spindle.json](spindle.json) a coordinate is a sum of rational multiples of $1,\sqrt 2,\sqrt{23},\sqrt{46}$. The keys are the radicands and an omitted key has coefficient zero. For example `{"2":"7/32","23":"-3/32"}` represents $(7\sqrt2-3\sqrt{23})/32$. The four basis elements are rationally independent since $2,23,46$ are nonsquares. The script multiplies basis elements by taking the symmetric difference of their prime factors and extracting the common factors. It checks all 28 squared distances, the full induced edge list, all 65,536 four-colourings and the listed five-colouring. Finally it checks that the 70 allowed words in `twins.json` are precisely the pairs in distinct classes. The [Raiskii graph](https://mathworld.wolfram.com/RaiskiiGraph.html) is a classical example. This small witness was supplied separately from the general size bound.
