# Testing the two arithmetic predicates on standard spheres

Integrating author, 17 December 2026 UTC. The definitions are in [§1 of A4](../drafts/a4/pl4.tex), SHA-256 `6262d5f3edce130a7074e7089bfd11f3d204b3876977fe6e6ee90751cd332a33`. See also [the project brief](../PROJECT.md). The [program](certificate.py) and [expected output](certificate.out) have SHA-256 `22803b5b1f65fd30db2b95d358e28a6cbbe35687a8c4e5752be3edf706f2ab80` and `e315a960758c996953171d7648f46c0b91f8546df01d0316466e884bd8c3b477`. Reproduce here with Python 3.9 or later, standard library. I used 3.9.6 and 3.12.14.

~~~sh
python3 -I -B certificate.py
~~~

These examples test the *formulation*. Every example accepts **both** predicates on a specified pair of witnesses. Each is a standard PL sphere. The article constructs a different $K$ with $C(K,w)$ and proves that no $r$ can pass $M(K,r)$. We do not expand that example or use these programs as a premise.

## Input to the two functions

The codes are finite lists, with nonnegative integers for labels and signed integers for matrix entries. Distinct entries are required within lists representing sets. For the number sentence these lists may be coded and decoded by the array convention of [§2](../numbers.tex), using a sign and absolute value for the signed entries.

* `K = [vertices, facets]` uses a list of labels and a list of five-element sets. A supplied list of vertices must be exactly the union of the nonempty list of facets. Facet order and vertex order in a simplex are immaterial.
* `M(K, r)` reads the list `r`. Each move `[0, A, B]` uses the two nonempty lists of labels in §1. A relabeling `[1, images]` gives images in order of the current increasing labels. Use the simplex boundary on $0,\ldots,d+1$ as the literal destination in dimension $d$. Label changes are allowed at the last step too.
* `C(K, w)` reads `w = [traces, root, edges, paths, bases]`. The traces are move lists in dimension three, one per vertex in increasing order. The tree uses the indicated root and the listed unordered edges. The remaining edges, as pairs with the smaller vertex first, are in lexicographic order. For each such pair $x,y$, give the full sequence of vertex paths starting with the root path to $x$ followed by the reversed root path from $y$, ending with the singleton root. Every consecutive pair must be related by one allowed change. A backtrack with identical vertices can also be given by two constant steps.
* `bases` lists five pairs `[columns, inverse_rows]`. In each dimension use the increasing orientations and lexicographic ordering of simplices. Each basis column and inverse row is one list of integers. A differential is tested by expanding a column, applying the ordinary alternating boundary and pairing with the inverse rows **in the preceding degree**. Check both inverse products in every degree and all incidences of basis vectors in the resulting nonzero differential entries.

All tables are computed from the supplied finite lists. There is no search for a move bound. For example, even a noncanonical trace can revisit the starting complex and use a temporary labeling larger than any original label. A malformed list fails. The Python functions are for finite lists as above, with ordinary memory limits.

## Fixture construction and controls

The miniature witnesses can be inspected by using `K, w, r = standard(3)` in [the program](certificate.py). Subdivide a facet containing vertex $1$ at each step. The root $1$ is adjacent to every other vertex. Every edge off the star tree spans a triangle with that root, since this remains true on a subdivision containing the root. Thus each based loop simplifies by a triangle and a backtrack. At a vertex in the split facet the old link has a single tetrahedron subdivided. At the new vertex the link is the boundary of that facet. This gives all the link moves in reverse time. The examples happen to allow unit pivots at every nonzero differential. Replacing a lower vector by a pivot column's boundary and clearing that row in the other columns gives a unimodular change. Its other basis columns remain in the kernel of the preceding differential when they were there before. No general diagonalization algorithm for arbitrary complexes is assumed by this example builder. Every generated list is checked again from the raw input.

For all the sizes $|A|+|B|=d+2$ with disjoint nonempty $A,B$ choose another vertex $v$. A test on $\partial(v*A)*\partial B$ must give $\partial A*\partial(v*B)$, and vice versa. This includes both possible singleton cases. In an initial control the proposed wrong opposite simplex was already present. That input was duly refused at the absence test. The revised control on the subdivided sphere uses $A=\{2\}$ and $B=\{0,1,3,4,6\}$, which is absent because $06$ is missing. This reaches the link test itself. The other controls include an incomplete relabeling, a cycle in place of a spanning tree, a direct jump to a constant path, an incorrect inverse, an invertible sign change with a negative boundary entry, and an invertible column addition preserving the individual unit coefficients but violating disjointness.

