# A more explicit test of the atlas assertion

## PL-LA20. Possible spurious witnesses in the independent table argument

The concern is that a statement such as “\(U\) names a complete connected ancient solution on a smooth manifold” could hide a universal quantifier over real sequences, or accept ill-glued tables as counterexamples. This matters at [ancient](../../low/drafts/a4/ancient.tex) 51–95 and [distance](../../low/drafts/a4/distance.tex) 90–102. Here is one detailed coding of PL-LA10 for the pointed complete case. All additional data below can be required of \(U\) itself. Its extra columns are witnesses to an arithmetic test on one table. For compact histories use a finite cover instead. The resulting coding strengthens the explanatory detail in [coding](../../core/drafts/04/coding.tex) 124–146 and [limits](../../core/drafts/04/limits.tex) 136–219.

### A metric quotient of named cubes

Use copies \(Q_a\) of the closed unit cube in the chart dimension and smaller concentric closed cubes \(C_a\Subset\operatorname{int}Q_a\), with rational parameters. Allow repetition. All formulae on a whole cube have named extensions to slightly larger coordinate boxes wherever smoothness up to the boundary is needed. Name continuous nonnegative functions
\[
                 d_{ab}:Q_a\times Q_b\longrightarrow\mathbb R.
\]
Check symmetry, zero on the diagonal and the triangle inequalities at dense points, using the supplied moduli. On each \(Q_a\), require a positive lower bound for the distance on coordinate pairs separated by at least \(1/k\), for each positive \(k\) for which that set is nonempty. These are compact tests. A point for calculations is a single chart label and a Cauchy tuple. Identify points at distance zero. Each closed cube maps continuously and injectively to this metric quotient, with a continuous inverse on its image by the separation tests. There is no need to collect a set of equivalence classes of real names.

Use \(d(x,F)\) for the minimum over a specified finite union \(F\) of images of closed smaller cubes. On each input cube this is a continuous name by a grid minimum with the same modulus in the first variable. For rational concentric cubes \(D\Subset\operatorname{int}D'\Subset\operatorname{int}Q_a\) require a \(k\) such that, for all \(b\) and all \(x\in Q_b\),
\[
     d(x,D)\le2^{-k} \quad\Longrightarrow\quad d(x,D')=0 .
\]
For each \(b\), failure is a countable union, over positive integers \(j\), of the compact tests with \(d(x,D')\ge1/j\). The uniform \(k\) gives an open chart about every interior point. For coverage require each \(Q_a\) to lie in a finite union of images of closed cubes strictly inside the \(C_b\). This is tested by a zero maximum of the corresponding distance to the union. These requirements hold for the usual buffered charts by compactness inside an open set. They prevent an extra sheet from accumulating at a purported interior point without entering the chart.

Use enumerations of rational boxes compactly inside the coordinate overlap of \(a\) and \(b\), with transitions taking values in inner boxes of the other chart. Verify on these boxes that the transition values are at distance zero from the source points. The names satisfy the smooth differential identities, and inverse and cocycle laws follow by zero-distance equality and chart injectivity. To require the full overlap, exhaust both open chart domains by smaller closed cubes \(D_a,D_b\) and take the compact subset of their product on which \(d_{ab}=0\). Demand finite coverage by the stated transition boxes in the first coordinate, using their interiors. Thus the test also rules out a missing overlap on an isolated equality set. The same restrictions and tests apply to ambient tensor components after pullback. Orientation can use one sign per cube and its transition determinant tests. Alternatively Cauchy paths of bounded length may be represented locally on the covering charts. A finite chain in the chart overlap graph from the marked chart to every chart is an arithmetic connectivity test.

### Metric and exhaustion tests

For the terminal metric require that on the dense sampled points the supplied distance is the infimum of lengths of the broken chart paths of PL-LA07. All chart changes at these finitely many steps can use certified overlap boxes, with arbitrary positive slack for the intermediate points. The equality extends by local continuity since the length distance is locally bounded above by a multiple of coordinate distance on smaller charts. In particular \(d\) cannot be an extrinsic distance with shorter unrelated connections. Exhaustion at the marked interior point \(o\) may be given by
\[
 \forall r\in M\ \exists n\ge1\ \forall b\ \forall x\in Q_b\
 \left(
    d(o,x)\le r
    \ \Longrightarrow\
    d\!\left(x,\bigcup_{a<n}C_a\right)=0
 \right).
\]
The last apparent real quantifier is again the negation of compact tests with positive lower bounds \(1/j\). Since each smaller cube lies inside its open chart, increasing \(r\) by one gives a compact buffer. A Cauchy sequence is bounded, and a sequence in a finite union of these compact cubes has a convergent subsequence with respect to the supplied distances. Hence the test implies metric completeness. Conversely completeness with the declared exhaustion implies the required compact balls by PL-LA07. One may always arrange that initial segments exhaust by taking a larger index than every member of a finite covering list.

Now name the metric jets through integer time intervals on the same cubes, checking compatibility and agreement on intersections in both time and space. Coordinate Ricci equations and inequalities use numerical compact or dense tests. For the model class the signs and the global curvature bound on each slab give
\(g(0)\le g(t)\le e^{C_a}g(0)\) on \([-a,0]\), for an integer \(C_a\) depending on that slab. Thus all earlier slices are complete. A separate assertion quantifying over Cauchy sequences at arbitrary times has been avoided. Before all the model properties are known the *lower* bound still gives completeness on any earlier whole slice, and a lower bound by a positive multiple of \(g(0)\) works in the same way. Distances and ball volumes at fixed rational earlier times are supplied by PL-LA07, or can be required as further witness columns with the same equality checks.

### Availability in both directions

A named complete manifold with the buffered atlas conventions supplies these columns by restriction to a countable covering of compact inner cubes and the path-cut construction on this one manifold. The residual open-domain and separation tests above are true by the chart topology, compact inclusions and equality of the two distances. This includes the pointed limit whenever the proof asserts a whole complete slice. For a parameter-dependent bad example, all this is done *inside* the request for that one example, before asking for the independent sequence. Conversely an accepted table has the covering, Hausdorff separation, local coordinates, compatibility, compactness and length tests used in the proofs. Every extra clause about prescribed balls, strict witnesses and complete slabs in PL-LA10 is expressed on these same data. No choice of a name for each equivalence class, no external list of all the model's sequences and no arithmetic truth evaluator is part of the test.
