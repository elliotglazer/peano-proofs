# From labelled inequalities to a graph

[Theorem 2 and equations (4)–(8)](../../releases/v1.1.0/radicals.pdf) · [Program](../../scripts/hn_radicals.py) · [Arithmetic checks](../../verification/radicals.md) · [All replays](../../verification/computations.md#radical-graphs)

Use Python 3.11 or later from the repository root. No third-party packages are needed.

~~~sh
python -B -X utf8 scripts/hn_radicals.py research/hn-radial/sphere3.json
python -B -X utf8 scripts/hn_radicals.py research/hn-radial/spatial4.json --example --replay research/hn-radial/spatial4-radicals.json
~~~

The first command checks all 15,552 local assignments and a rational lower polynomial on 513 nodes. It prints the gap, mesh witness, grid parameters and graph generator. The second checks a different input, expands a nine-vertex subset, computes all squared distances exactly, searches for a four-colouring, then compares the entire result with the saved file. Removing `--replay` and its filename prints the result. Use `--output new.json` to write a new file.

| Input | Dimension | Excluded colours | Gap | $u$ | Result |
| --- | ---: | ---: | ---: | ---: | --- |
| [plane2](plane2.json) | 2 | 3 | 1/12 | 18 | [Generator and seven vertices](plane2-radicals.json) with 11 edges. Use `--example`. |
| [spatial4](spatial4.json) | 3 | 4 | 4/75 | 25 | [Generator and nine vertices](spatial4-radicals.json) with 19 edges. Use `--example`. |
| [sphere3](sphere3.json) | 3 | 6 | 1/1000 | 3144 | [Generator](sphere3-radicals.json) with $X=68728$, from two marked tetrahedra. |
| [sphere4](sphere4.json) | 4 | 6 | 1/30 | 36 | [Generator](sphere4-radicals.json) with $X=65636$. |

The seven- and nine-vertex examples are the two shared-tip constructions of §7.3. The third and fourth entries give exact formulas for finite sets. No point or edge enumeration for those large sets is contained in the records.

## Optimizing the tetrahedron tests

[Finite Fourier tests, §§5–7](../../releases/v1.5.0/algorithms.pdf) · [Integer checks](../../scripts/hn_programs.py) · [Proof record](../../verification/tests.md#fourier-tests)

The weights in the three inputs below are rational. Each row has the result of three different constructions. In the first two rows the radical and sparse records include a nine-point example. The last row gives finite generators. The nine sites of the optimality theorem are separate from the nine points of the example.

| Input | $k$ | $g$ | Normalized gap | $u$ | Root catalogue | Common radicals | Sparse graph |
| --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| [Fixed four-label test](spatial4-u13.json) | 4 | 31/300 | 31/400 | 13 | [Record](spatial4-u13-transfer.json) | [Record](spatial4-u13-radicals.json) | [Record](spatial4-u13-sparse.json) |
| [Rescaled test](spatial4-u12.json) | 4 | 1/9 | 1/12 | 12 | [Record](spatial4-u12-transfer.json) | [Record](spatial4-u12-radicals.json) | [Record](spatial4-u12-sparse.json) |
| [Two six-label tests](sphere3-u1123.json) | 6 | 6/5615 | 1/1123 | 1123 | [Record](sphere3-u1123-transfer.json) | [Record](sphere3-u1123-radicals.json) | [Record](sphere3-u1123-sparse.json) |

~~~sh
python -B scripts/hn_programs.py
python -B scripts/hn_transfer.py research/hn-radial/sphere3-u1123.json --replay research/hn-radial/sphere3-u1123-transfer.json
python -B scripts/hn_radicals.py research/hn-radial/spatial4-u12.json --example --replay research/hn-radial/spatial4-u12-radicals.json
python -B scripts/hn_sparse.py research/hn-radial/sphere3-u1123.json --replay research/hn-radial/sphere3-u1123-sparse.json
~~~

The first program checks the input scores, the radial lower bounds, and the upper bounds from probability distributions on frequencies and labels. The last three commands use the general certificate verifier. They check the lower bounds needed for the individual graph constructions. For the six-label case the sparse graph has maximum degree at most 69,672 and every six-colouring makes at least a fraction $1/2246$ of the edges monochromatic.

## Input

Use JSON integers and quoted rational numbers such as `"3/8"`. Site and colour indices start at zero. An empty list of local tests is allowed. This is a minimal input with the same data as the first row.

~~~json
{
  "dimension": 2, "colors": 3,
  "constant": "5/12", "unit": 1, "tests": [],
  "radial": {"radius": 6, "subdivisions": 96, "terms": 16}
}
~~~

The outer `constant` and `unit` are $z$ and $a$. To specify algebraic coordinates, give a `field` object with a squarefree `polynomial` and an `interval` with rational non-root endpoints isolating a single real root. Write a coordinate as a rational number or as a polynomial in that root. Both polynomial lists start at degree zero. For instance the [spatial example](spatial4.json) uses `[-2,0,1]` on `[1,2]`, so `[0,"1/4"]` means $\sqrt2/4$.

A test has `points`, its own `constant`, and optional `pairs` and `label_pairs`. Each entry contributes once. Repeated terms add.

* `[i,j,w]` in `pairs` contributes $wL(c_i,c_j)$, with $L=1$ for agreement and $-1/(k-1)$ otherwise.
* `[i,a,j,b,w]` in `label_pairs` contributes $w$ if $c_i=a,c_j=b$ and zero otherwise.

The checker tests the unsymmetrised sum on every assignment before averaging over permutations of the labels. For the optional `radial` object, `radius` is a positive integer cutoff in angular frequency, `subdivisions` is the positive mesh count and `terms` is even and at least two. The optional `bits` sets the dyadic distance precision. An optional nonnegative rational `increase` raises $z$ and reduces the gap by the same amount. Omit the whole object to let the verifier choose conservative parameters with a small increase. Equations (12) and (13) are sufficient conditions. Failure of a test or exhaustion of a work budget gives no colouring result.

## Expand a subset

Use `--subset points.json` in place of `--example`. A subset uses a common denominator and list of triples. For example the following array of two points is valid with `spatial4.json`. The only nonzero height is $134217728/p=1$.

~~~json
{
  "triples": [[2,87,0]],
  "denominator": 48,
  "points": [
    {"terms": [[0,24,0],[2,0,8]], "levels": [0]},
    {"terms": [[0,24,0],[2,0,8]], "levels": [134217728]}
  ]
}
~~~

For a triple $[m,a,b]$ take $s=\sqrt m$ and $r=\sqrt{a+b s}$, both nonnegative. In the plane use $b=0$. Each `terms` row is `[index,cx,cy]`. Read the index in base four, least significant digit first, one digit per triple. Digit $0,1,2,3$ selects $1,s,r,sr$ respectively. Multiply these choices and multiply by the coefficient pair. Sum, then divide by the common denominator. The example therefore has planar coordinates $(1/2,\sqrt{87}/6)$. Omitted terms have zero coefficients. An index may appear at most once per point. Each remaining coordinate has one integer in `levels`, in the range $0\le j<N$ and representing $j/p$. Use exact JSON integers for all of these data. Parsers using floating point can change a large value of $N$.

The program rejects coincident points in a submitted subset. Edges and colouring results in `subset` apply only to the listed vertices. Set `--max-nodes 0` to obtain just its edges. Run `--help` for limits on assignments, mesh work, vertices, roots and search nodes. Interpreter memory, recursion and decimal conversion limits can also intervene. None is a mathematical bound in (4).

## Sparse graphs

[Paper](../../releases/v1.2.0/sparse.pdf) · [Checker](../../scripts/hn_sparse.py) · [Tests](../../scripts/test_hn_sparse.py) · [Evidence](../../verification/computations.md#sparse-graphs)

The sparse checker reads the original labelled Fourier input. It verifies the local assignments and radial estimates before computing the normalized gap. It uses Python integers and fractions. Run from the repository root with Python 3.11 or later.

~~~sh
python -B -X utf8 scripts/hn_sparse.py research/hn-radial/plane2.json
python -B -X utf8 scripts/hn_sparse.py research/hn-radial/spatial4.json --replay research/hn-radial/spatial4-sparse.json
python -B -X utf8 scripts/hn_sparse.py research/hn-radial/sphere3-sharp.json --replay research/hn-radial/sphere3-sharp-sparse.json
python -B -X utf8 -m unittest discover -s scripts -p test_hn_sparse.py -v
~~~

| Input | Number of colours | Normalized gap | Output |
| --- | ---: | ---: | --- |
| [plane2](plane2.json) | 3 | $1/18$ | [Seven vertices](plane2-sparse.json), 11 edges. Minimum one monochromatic edge. |
| [spatial4](spatial4.json) | 4 | $1/25$ | [Nine vertices](spatial4-sparse.json), 19 edges. Minimum one monochromatic edge. |
| [sphere3-sharp](sphere3-sharp.json) | 6 | $1/1572$ | [Specification](sphere3-sharp-sparse.json) in dimension three, maximum degree at most 97,536. |
| [sphere4](sphere4.json) | 6 | $1/36$ | [Specification](sphere4-sparse.json) in dimension four, maximum degree at most 2,256. |

The old input [sphere3](sphere3.json) has constant $91/1000$. The new [input](sphere3-sharp.json) has $90/1000$. The sites, local tests, unit coefficient and mesh are unchanged. Section 7.2 of the paper explains why the smaller constant suffices.

A record with `representation` equal to `symbolic` contains the theorem parameters and a terminating enumeration. It gives no explicit list of the graph's vertices. In an `explicit` record the `realization` field contains the points, edges and one minimizing colouring. Colours and vertex indices start at zero. Omitted unit pairs are permitted.

To check another small graph, pass `--witness FILE` with a JSON object containing exactly `coordinates` and `edges`. Use the common-list coordinate format above. Take a nonempty list of pairs $[i,j]$ with $i<j$, sorted lexicographically with no repeats. The checker computes the exact unit pairs and the minimum monochromatic fraction over all colourings. It enforces the upper degree bound and the fraction guaranteed by Corollary 3. The option `--max-assignments` bounds the number of local assignments and the number tested for a custom graph. Exceeding a work limit is inconclusive.

In the exhaustive description, `decode` reads a positive binary integer after its leading bit. A field $x$ is represented by the binary expansion of $x+1$ prefixed by a zero for every bit after the first. Signed fields enumerate $0,-1,1,-2,2,\ldots$. Each variable length list is preceded by its length. The order is the list of triples, denominator, list of points, list of edges. Each point consists of its list of coefficient triples and then the $n-2$ vertical indices. Signed fields are the last two entries of each radical or coefficient triple. See `encode` and `first_witness` for the inverse map and search. The command line tries only the small initial configurations. The fallback enumeration is an algorithm over unbounded integers and memory.

## Three-dimensional obstructions

[Theorem 1, Corollary 2 and §12](../../releases/v1.3.0/space.pdf) · [Spherical estimates](../../releases/v1.3.0/chords.pdf) · [Program](../../scripts/hn_space.py) · [Tests](../../scripts/test_hn_space.py)

From the repository root run

~~~sh
python scripts/hn_space.py 7 --replay research/hn-radial/space7.json
python scripts/hn_space.py 8 --replay research/hn-radial/space8.json
python scripts/test_hn_space.py
~~~

Omit the replay option to print the specification. The spatial proof supplies the lower bound on periodic conflict. The program derives the precision parameter from the excluded palette size and describes the rational certificate, graph size and three choices of degree and monochromatic fraction. The graphs of chromatic numbers eight and nine have finite search descriptions.

To test a proposed graph at eight excluded labels use

~~~sh
python scripts/hn_space.py 8 --row 1 --candidate candidate.json
~~~

The candidate uses the sparse graph format above with the additional top-level field `vertical_denominator`. It must be a positive power of two. Each point has a single nonnegative index $j$ and its height is $j$ divided by this common denominator. The program cancels common factors of two. One list of triples and one horizontal denominator describe all vertices. List the edges as increasing pairs in strictly increasing lexicographic order. The test checks real radicands, distinct vertices and every selected edge exactly.

Rows 1, 2 and 3 correspond to (57). The capped comparison in (60) checks the bounds without expanding the true parameter. The colouring search tries one fresh label at each branch and stops that branch once its conflict threshold is reached. Success also yields an induced critical subgraph. Its indices and colours are zero-based. Degree and fraction apply before adding unit pairs and deleting vertices.

To search a bounded interval of positive codes use

~~~sh
python scripts/hn_space.py 7 --row 2 --codes 1 128
~~~

The lower endpoint is included and the upper excluded. Code $(2w+1)r$ has vertical denominator $r$ equal to its largest power-of-two divisor and sparse graph code $w$. Invalid codes are skipped. A null result means just that this interval contains no witness. The option `--max-nodes` bounds the nodes per colouring test. A limit error gives no mathematical verdict. In the program `first_witness(k,row)` with the defaults tries all positive codes in order until success. Termination is in the unbounded integer model.
