# Querying the algebraic graph one point at a time

**Implementation note.** The graph in (G2) of the [radial certificate checker](hadwiger-nelson-compiler.md) has a very short definition and a very large size bound. Its vertices and edges can be queried independently. The [point checker](../scripts/hn_root_grid.py) takes the raw radial input, rechecks it, and lists the exact induced graph on a proposed subset. Each coordinate can be specified separately. There is no need to exhibit a common field or to expand the tower.

A colouring of the subset might exist. The theorem excludes a colouring of the **whole** graph. If a subset already excludes the palette, it is a smaller witness, verifiable independently of the Fourier argument. The examples below use explicit geometric choices of points. Finding a small witness for every accepted input is a separate problem.

## 1. How to use it

Use Python 3.9 or later, with the three programs in the repository's `scripts` directory. For example, in a shell at the repository root, first change into the example directory. The commands print JSON. Use `--output file.json` to save it.

```console
cd research/hn-radial
python3 ../../scripts/hn_root_grid.py plane2.json --subgrid 1 --test-nodes 50
python3 ../../scripts/hn_root_grid.py plane2.json --points spindle-points.json --test-assignments 2187
python3 ../../scripts/hn_root_grid.py spatial4.json --points bipyramid-points.json --test-nodes 1000
python3 ../../scripts/hn_root_grid.py sphere4.json --points fourteen-points.json --test-nodes 1000
python3 ../../scripts/test_hn_root_grid.py -v
```

* An input file for `--points` contains a list `vertices` of rows of length $n$. An entry is an integer, an exact rational string or an object with an integer `polynomial` in ascending coefficient order and an open rational `interval`. For example, `{"polynomial":[-2,0,1],"interval":[1,2]}` gives $\sqrt2$. Endpoints must be non-roots. A repeated root is counted once. The program checks the size of the **given** polynomial. A different description of the same number might be shorter.
* With `--subgrid b` the program takes **all** real roots with degree and coefficient height at most $b$ and forms their whole $n$-fold Cartesian power. It skips scalar multiples, isolates the roots and merges equal values. At $b=1$ these are $-1,0,1$, giving nine vertices and twelve edges in the plane. At $b=2$ there are already 31 distinct real roots.
* The optional `--test-assignments` gives a limit on $k^{|V|}$. The alternative `--test-nodes` limits a branching search that tries all permitted used colours and at most one unused colour. The next vertex maximises the number of different coloured neighbours' labels, with ties broken by degree and index. At a partial assignment any two unused names are interchanged by a permutation fixing all assigned colours. Induction on the number of unassigned vertices proves completeness.
* The default limits on subgrid polynomial candidates, vertices and extra bisections per comparison can be changed with `--max-polynomials`, `--max-vertices` and `--max-bits`. Reaching a limit stops the check without making a mathematical inference.

## 2. The exact comparisons

To check $a\le E_{11}(X)$ for a positive integer $a$, replace $a$ by $\lceil\log_2 a\rceil$ at most eleven times, stopping as soon as $a\le X$. The bit length of $a-1$ is the required logarithm. Apply this to the larger of degree and coefficient height, or to the smaller cutoff in the subgrid mode.

For root isolation divide $P$ by $\gcd(P,P')$ and count distinct roots by the signed remainder sequence. Bisection at a non-root rational point separates all real roots. If a midpoint is a root, repeatedly halve the distance to the left endpoint until a non-root is found. For a polynomial of degree $d$ this takes at most $d$ such halvings. Each child interval therefore shrinks by a factor at most $1-2^{-d-1}$, sufficient for termination. Two isolated roots agree precisely when the gcd has a root in the intersection of their intervals. For comparison against the negative of a root, reflect the interval and replace $P(t)$ by $P(-t)$. The squarefree part is taken over the rationals. The height estimates below use the original integer code.

Here is a distance test that needs only these operations and rational intervals. Drop all equal coordinate pairs of two points $x,y$. If no pair remains there is no edge. Let $D$ be the lcm of all the remaining absolute leading coefficients. Let $m$ be the product of their degrees, with only one representative needed for roots equal up to sign. Write $H_r$ for the input height at coordinate $r$. Form

$$
 Z=D^2\left(\sum_i(x_i-y_i)^2-1\right),\qquad
 U=D^2\left(1+\sum_i(2+H_{x_i}+H_{y_i})^2\right).
\tag{R1}
$$

Multiplication by the leading coefficient makes an algebraic root integral, so $Z$ is an algebraic integer. Adjoining the representatives successively gives a field of degree at most $m$. Every conjugate of each root has modulus at most $1+H_r$, so all conjugates of $Z$ have modulus at most $U$. If $Z\ne0$ their product over the field embeddings is a nonzero integer. Hence

$$
 |Z|\ge U^{-(m-1)}\ge 2^{-(m-1)\operatorname{bitlength}(U)} .
\tag{R2}
$$

Bisect and enclose (R1) using rational interval arithmetic. An interval excluding zero rules out the edge. An interval containing zero with width strictly below the last bound in (R2) proves the edge. The intervals shrink to a point, so without a resource cap one of these tests succeeds. In particular the code never equates numbers just because their numerical difference is small.

## 3. Three expanded witnesses

All counts refer to the entire induced graph on the listed points. The [tests](../scripts/test_hn_root_grid.py) also check a colouring with one more colour in every row, so the chromatic numbers in the table are exact.

| Input | Points | Edges | Chromatic number | Saved graph |
| --- | ---: | ---: | ---: | --- |
| [Plane](hn-radial/plane2.json) | [7](hn-radial/spindle-points.json) | 11 | 4 | [Spindle](hn-radial/spindle-subgraph.json) |
| [Three-space](hn-radial/spatial4.json) | [9](hn-radial/bipyramid-points.json) | 19 | 5 | [Two bipyramids](hn-radial/bipyramid-subgraph.json) |
| [Four-space](hn-radial/sphere4.json) | [14](hn-radial/fourteen-points.json) | 57 | 7 | [Fourteen points](hn-radial/fourteen-subgraph.json) |

**Plane.** The first row recovers the Moser spindle using individual quadratic and quartic codes. The eleven edges agree with those obtained from the single field in the [lattice example](hn-certificates/graphs/plane.json). The search checks all $3^7=2187$ assignments.

**Three-space.** This input singles out one colour before symmetrisation. In a regular unit tetrahedron with centre numbered zero and vertices $1,\ldots,4$, let $I_i$ indicate that site $i$ has label zero. The sole test is

$$
 \frac4{25}\left(I_0-\sum_{i=1}^4 I_0I_i+
                         \sum_{1\le i<j\le4}I_i I_j\right)\ge0 .
$$

If $I_0=0$ this is immediate. Otherwise it follows from $1-r+\binom r2\ge0$ for the integer $r=\sum_{i=1}^4 I_i$. The raw input uses $a=1,z=1/4$. Averaging the eleven terms gives $A=3/100$ with a diagonal contribution $3/100$ to subtract from $z$ on the radial side. The [saved specification](hn-radial/spatial4-graph.json) has gap $4/75$ and $\rho=1/25$.

For the witness put $h=\sqrt{29/48}$. Use the common tip $(0,0,-h)$ and, for each $s=\pm1$, the tip $(s/2,0,h)$ and the triangle

$$
 (s/4,1/\sqrt3,0),\qquad
 (s/4+t\sqrt{29/128},-1/\sqrt{12},-st\sqrt{3/128})
 \quad(t=\pm1).
$$

Each triangle is equilateral of side one and its vertices have distance one from both tips of its bipyramid. In four colours those tips must agree. The two far tips are a unit apart, which is impossible. The branching search uses 21 nodes. The same nine points **are** six-colourable. The stronger [two-tetrahedron input](hn-radial/sphere3.json) excludes six colours on its full graph by the transfer theorem.

**Four-space.** We use the octahedron construction of [Exoo, Ismailescu and Lim, §3](https://link.springer.com/content/pdf/10.1007/s00454-014-9612-7.pdf#page=3). Here is a way to generate the coordinates without an isometry search. Let $s_i$ run over the four sign triples of product $-1$, in the order $---,-++,+-+,++-$. Put $q_i=(s_i,-1/\sqrt5)/2$ for $i\le4$ and $q_5=(0,0,0,2/\sqrt5)$. These five vectors have Gram matrix $I-\mathbf1\mathbf1^t/5$. Use the ten points $q_i+q_j$ for $i<j$. Each fixed omitted index determines six points forming an octahedron. For the four omitted indices $i\le4$, add

$$
 \frac{-1+\sigma_i\sqrt5}{2}q_i,\qquad
 (\sigma_1,\sigma_2,\sigma_3,\sigma_4)=(-1,-1,-1,1).
$$

Translate all fourteen points by $e_4/\sqrt5$ and divide by $\sqrt2$. In the added points each entry now satisfies $64x^4-24x^2+1=0$. The point checker computes all 91 pair decisions directly and the six-colour search terminates after 109 nodes.

**Regression checks.** In addition to the three examples, the tests compare the symmetry search to exhaustive colouring on every graph on five named vertices for palettes of size one through four. Near-unit tests with squared lengths $1\pm2^{-186}$ check both refusal at insufficient precision and exact rejection with a larger budget.
