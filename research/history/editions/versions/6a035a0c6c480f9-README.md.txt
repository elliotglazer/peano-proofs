# From labelled inequalities to a graph

[Theorem 1 and equations (RG1)–(RG4)](../../releases/v1.1.0/radicals.pdf) · [Program](../../scripts/hn_radicals.py) · [Arithmetic checks](../../verification/radicals.md) · [All replays](../../verification/computations.md#radical-graphs)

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

The seven- and nine-vertex examples are the two shared-tip constructions of Part VII §3. The third and fourth entries give exact formulas for finite sets. No point or edge enumeration for those large sets is contained in the records.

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

The checker tests the unsymmetrised sum on every assignment before averaging over permutations of the labels. For the optional `radial` object, `radius` is a positive integer cutoff in angular frequency, `subdivisions` is the positive mesh count and `terms` is even and at least two. The optional `bits` sets the dyadic distance precision. An optional nonnegative rational `increase` raises $z$ and reduces the gap by the same amount. Omit the whole object to let the verifier choose conservative parameters with a small increase. Equations (RG8) and (RG9) are sufficient conditions. Failure of a test or exhaustion of a work budget gives no colouring result.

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

The program rejects coincident points in a submitted subset. Edges and colouring results in `subset` apply only to the listed vertices. Set `--max-nodes 0` to obtain just its edges. Run `--help` for limits on assignments, mesh work, vertices, roots and search nodes. Interpreter memory, recursion and decimal conversion limits can also intervene. None is a mathematical bound in (RG1).
