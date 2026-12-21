# Claim inventory for the 85-vertex theorem

All section and theorem numbers here refer to [the standalone manuscript](manuscript.tex). The [checks](CHECKS.md) provide commands, versions, exact outputs and controls. The calculations apply uniformly to arbitrary Euclidean point sets. The finite boxes enclose all real parameters in the indicated domains.

| ID | Claim and consumers | Inputs, hypotheses and calculation |
| --- | --- | --- |
| P01 | Full point graph, §1 and throughout | For a finite set of distinct points, every pair exactly one apart is an edge. Two distinct circles have at most two common points, with sum equal to the sum of their centres if there are two. The two completions of a unit edge are separated by $\sqrt3$, excluding $K_4$. This directly gives (1) and the codegree restriction. |
| P02 | Lemma 2, §2 | P01. An independent set covering all but edges at $x$ can be enlarged by the eligible neighbours of $x$ in a missing colour. Edges among those neighbours would be uncovered bad edges. Thus that colour must occur in the common neighbourhood. Two covering vertices leave room for exactly four witnesses, in disjoint pairs. |
| P03 | Proposition 3, §2 | P01–P02. The only obstruction with at most three bad edges is a matching of size three. An independent transversal would finish the colouring. Any vertex meeting all three pairs contradicts P02. Counting choices between the pairs leaves two triangles joined by one bad edge. Applying P02 twice gives a fourth bad edge between reflected points outside the six ends. P01 ensures this forced unit pair is an edge. |
| P04 | Hexagon and Lemma 4, §3 | S05, C1. With $w=143/145$ and $u=24/145$, bisectors of the six shortest vectors give the cell. For an intra-cell edge, both equilateral completions lie within $w/\sqrt3-u<1-w/\sqrt3$ of the indicated centres. The four extreme midpoint displacements bound all three projections. Gaps to nearest and remaining cells of the same colour are strictly greater than one. |
| P05 | Inter-cell coordinates and Lemma 5, §3.1 | P04, S05, C1–C2. The only possible centre spacing is $2w$. The endpoint tests give $\lvert Y-\delta\rvert\le(c-L)/2$ and $\lvert Y+\delta\rvert\le(c+L)/2$. Condition (3) imposes $L>2(1-w)+3h$, bounding all normal projections. For each sign $X_\pm>1/3$, $Z_\pm<1$, so a vertex on the opposite vertical facet is farthest. The two strict squared-distance tests exclude both active completions. |
| P06 | Four-edge shapes, §8.1 | P02–P05. In a failure of the weighted estimate there are exactly four bad edges and at most one in an active triangle. A cover of size two or a triangle is impossible. The component sizes are therefore $(2,2,2,2),(3,2,2),(4,2)$. Trying all adjacencies to earlier paths is exhaustive up to path permutations and reversals. Permuting the four names preserves the equality pattern. All supersets of the forced edges are tested as inter-cell markings. C2–C3, S07. |
| P07 | Lemma 10 and witness choices, §8.2 | P01–P02, P06. Each split of a minimal cover into two independent sets forces every common colour by recolouring. A pair already having two common points admits no further one. One known point determines the second by reflection. A requirement with an eligible pair having no known point is deferred. Each branch covers all solutions using its chosen witness. A previously explored choice may be excluded later. Elimination modulo forced linear identities discards only forced coincidences or forced unit distances inconsistent with the full graph. |
| P08 | Centres and enclosures, §§8.3–8.4 | P04–P07, S05, C1, C3. The three scaled coordinates sum to zero and square to $6/w^2$ for unit vectors. The squared lattice lengths below seven are $0,1,3,4$. The two even possibilities are exactly the same-colour cases. Only the first inter-cell edge is fixed by symmetry, or a coordinate permutation is used if there is none. With disconnected active graph omit deferred tests. Each retained reflected witness lies in one component, permitting separate translations by periods. The bound $2+2/w<5$ reaches every witness centre. Signed linear propagation, the two square-root branches and both cyclic orientations of triangles use outward interval hulls. |
| P09 | Midpoint test, §8.5 | P05, P08, C2–C3. The coordinate in the direction of the centre displacement has magnitude $2+2h/w$. The transverse difference is $2L/w$ and the sum after centring gives $4\lvert Y\rvert/w$. Averaging the two convex squared-distance tests gives (7) after multiplication by $16/w^2$. Upper bounds on edge magnitude and transverse difference and a lower bound on the midpoint sum can refute necessity. At most $1-f$ unforced inter-cell edges may fail if $f$ edges are forced. No surviving interval is assumed sufficient. |
| P10 | Deferred witnesses, §§8.6–8.7 | P01, P07–P09, C2–C3. The cyclic difference vector is orthogonal to $x-y$ with squared norm $3D_0$. It gives both solutions for unknown pairs, including coincident signs at tangency. A lower bound of zero permits the option. An adjacent pair has two linear equilateral formulas. Two distinct outside colours on one pair force the sum of their points to agree with the endpoint sum. Intersecting with hulls over feasible cells preserves all actual witnesses. If one choice remains it is required. Other unresolved choices are retained as a relaxation. |
| P11 | Proposition 6, §§3, 8 and Table 2 | P03–P10, C3. Split the widest allowed interval and retain both closed children. Depth, grid or case-budget exhaustion causes failure. All 307 cases close. Thus $A+B=4$ requires $B-Q\ge2$. For $A+B\ge5$ the assertion follows from $B\ge Q$. |
| P12 | Lemma 7 and edge conclusion, §4 | P04–P05, P11, S05, C1. Conditional on orientation, translation gives uniform area in one cell. Symmetry reduces the angular range to $[0,\pi/6]$. The overlap estimate and the saving integral both have factor $4/(\pi w^2)$, including the $1/\sqrt3$ vertical scaling. Reflect both midpoint coordinates at once. The bounds on the four interval endpoints and the Jacobian hold throughout each retained rectangle. The upper probability is below $1093/10^5<5/457$. Linearity of expectation over every unit pair gives at least 458 pairs. |
| P13 | Radial inequality (4), §5.1 | P01, S06. The circle norm sends unit edges to squared length one. The graph Laplacians sum to zero. Hence $N\sum\lVert L_x\rVert^2$ bounds the pair differences from above for $n\le N=84$. Completing the square with coefficient $\lambda+a(r)$ gives the exact cross term $2nm\lambda$ with the actual $n$. |
| P14 | Angular inequality (5), §5.1 | P01, S06. Each angular norm expansion has diagonal $2m$ and twice the unordered-pair sum. Even orders use $n-1\le83$ and denominator 83. For odd orders both orientations of an edge cancel in the star sum. Thus $N\sum\lvert U_x\rvert^2$ bounds the pair differences. Comparing the differences to twice the signed phase times $b(r)$ gives denominator 42 for the linear and quadratic terms. This applies also at $n=83$. |
| P15 | Table 1 and analytic enclosures, §§5.2, 6.1 | S06, C4–C5. Divide each coefficient by $10^4$. Use the actual first block at two, a separate right limit, and the last row exactly at one. Both denominators of the radial functions are positive. Tail ratios of the alternating series through indices 54 and 55 are below one for the entire domain. The Chebyshev derivative bound follows from the finite sum including the endpoints by continuity. |
| P16 | Lemma 9, §§6.2–6.3 | P13–P15, C4–C5. Intersect the dyadic squares with the triangle range. Every vertex is a grid corner. The line derivative and two coordinate variances give interpolation error at most $Mh^2/4$. The angular coefficients vanish on the initial eighth. The derivative bound uses $D_k$ for both parities. For pairs, signed products and reflected square roots are rounded outwards. The fixed unit argument always uses the unit row. Check $1,\sqrt3$ separately. The right extension starts at two with the bonus two. No terminal interval or square remains undecided. |
| P17 | Proposition 8, §5.2 | P01, P12–P16, C4–C5. Each of the $m(n-2)$ triples gets baseline $\gamma$. Two choices of distinguished unit side give $2c$ corrections for a nonunit opposite pair. A unit triangle has three choices, giving $c$ per unit pair. Complementary diagonals for $c=2$ form an involution. The signed unit offset $\eta=-33/1000$ contributes $m\eta$. The two slopes at 83 and 84 are positive. At 458 pairs both estimates exceed 5100. |
| P18 | Circle drawing and sampling, §7 | P01, P12, S01–S02. Take an inclusion-minimal counterexample, so every degree is at least five. Arc multiplicity is at most two. Each common marked point uses one circle intersection, and pairs at distance greater than two use none. Local perturbation counts at most one crossing per incident pair at each intersection. Sample one arc per double pair and single arcs with probability $1/2$. Keeping all $n>2$ vertices gives expected edge count $m$. Each crossing survives with probability at most $1/4$. The published affine inequality applies to every sample, including those with isolated vertices. |
| P19 | Degree and diameter, §7 | P18, C4. Integer tangents at $11,12$ and $10,11$ give the two displayed degree estimates. Monotonicity in $m,n$ extends the contradiction at 82 to smaller orders. For $n=83,84$, diameter above six gives two disjoint closed neighbourhoods with at least six vertices each. All pairs between them and enough pairs from every other vertex are farther apart than two. Thus $S+2F\ge5476$, contradicting either crossing cap. |
| P20 | Theorem 1, title, abstract and §§1, 7 | P12, P17–P19. The remaining configurations have diameter at most six and $S+2F>5100$, contradicting P18. Inclusion-minimality transfers the vertex conclusion back to the original set. Adding omitted unit pairs cannot restore five-colourability. The edge count was proved before taking the minimal subset. S03–S04 and S07 support the historical comparisons only. |

## Sources

**S01.** The substantive external theorem is Aaron Büngener and Michael
Kaufmann, *Improving the Crossing Lemma by Characterizing Dense 2-Planar
and 3-Planar Graphs*, JGAA 29(3), 143–174, DOI
[10.7155/jgaa.v29i3.3000](https://doi.org/10.7155/jgaa.v29i3.3000).
I checked the [journal PDF, file 3937](https://jgaa-v5.cs.brown.edu/index.php/jgaa/article/download/3000/3042/3937)
at Theorem 4(a), printed page 149, PDF page 7. Its header uses the
2025 volume year and records publication in August 2026. The opening
definitions on page 145 allow non-homotopic multiple edges. The randomly
sampled graph used in P18 is simple. The abstract highlights the range
$5n<m\le6n$ where this linear estimate improves previous bounds.
The theorem itself assumes only $n>2$, and gives
$\operatorname{cr}(G)\ge(37m-155(n-2))/9$. Consequently the inequality
applies separately to every sampled graph, even when the sample edge
count leaves that range. Taking the expectation is valid since the
right-hand side is affine.

The [preceding conference version](https://drops.dagstuhl.de/storage/00lipics/lipics-vol320-gd2024/LIPIcs.GD.2024.29/LIPIcs.GD.2024.29.pdf)
appeared in LIPIcs 320 (2024), article 29, DOI
[10.4230/LIPIcs.GD.2024.29](https://doi.org/10.4230/LIPIcs.GD.2024.29).
I also checked its Theorem 6(a) on printed page 29:4. At H85 its bound gives $S+2F\le84\cdot83-4(73\cdot458-305\cdot82)/18=5100$. At H84 its
bound gives $S+2F\le83\cdot82-4(73\cdot451-305\cdot81)/18=44818/9$.
At H83 its
bound gives $S+2F\le82\cdot81-4(73\cdot451-305\cdot80)/18=4748$.
At H82 the
earlier bound gives $4(73\cdot451-305\cdot79)/18=17656/9>1904$.
At H79, the earlier
linear bound gives $4(73\cdot427-305\cdot76)/18=15982/9>1756$,
which already suffices. The later journal version explicitly describes
its strengthened estimate. No applicable correction was found in the
publisher listing or searches for errata on 20 December 2026. Both
versions were read at the linked published files. The version pin for the
journal source uses the publisher's file ID, DOI and page. Two separate
attempts to download its raw bytes locally timed out.

**S02.** P. Ágoston and D. Pálvölgyi, *An improved constant factor for
the unit distance problem*, Studia Sci. Math. Hungar. 59 (2022), 40–57,
[DOI](https://doi.org/10.1556/012.2022.01517). I consulted the
[version 3 preprint](https://arxiv.org/pdf/2006.06285v3), §§3–4,
particularly Proposition 12 and the sampling argument of Lemma 3.
The manuscript gives the entire circle construction and crossing cap
directly. The earlier numerical constants in that paper are not used.

**S03.** L. Ezra, *A periodic partial six-coloring of the plane and a
bound for unit-distance graphs*, [Zenodo record 25463517](https://zenodo.org/records/25463517),
9-page PDF, SHA-256
`125532550447366fbc21cd3051eb51964097d991a6be3511841024d66e38eeae`.
Read Theorem 1, Corollary 2, Propositions 3–4 and the verification
description. The inverse uncovered density is approximately 17002.695755.
Translation gives six colours for every set of at most 17002 points.
The ceiling 17100 concerns a restricted family of band layouts.
This motivates random placement. No certificate or numerical estimate
from the paper is an assumption in P01–P20.

**S04.** H. Gwyn and J. Stavrianos, *A finite graph approach to the
probabilistic Hadwiger–Nelson problem*, Geombinatorics 32 (2022), 5–28.
Consulted [§2.5.1 and Figure 6](https://arxiv.org/pdf/2008.07987).
A. D. N. J. de Grey and J. Parts, *On lower bounds of the order of
k-chromatic unit distance graphs*, Geombinatorics 32 (2022), 72–74.
Consulted [version 1, pp. 2–3](https://arxiv.org/pdf/2303.14714v1)
and the [journal contents](https://geombina.uccs.edu/past-issues/volume-xxxii).
These references give background for the four-colour pattern, the
averaging method and the reported comparison $v_6\ge42$. No numerical
integration or earlier bound is imported into P12. The comparison is
with a specific published benchmark and makes no claim of an exhaustive
literature priority check.

**S05.** The elementary tools used throughout are Euclidean distance
and vector algebra, convexity of the squared norm on a polygon, finite
probability and integration by slices, the addition formulas and
alternating series for arctangent, linear elimination over the rationals,
and the use of interval hulls. Their applications and domains appear in
P01–P20. The Machin identity uses the branch $0<4\arctan(1/5)-
\arctan(1/239)<\pi/2$. The geometric construction uses these facts only
for finite polygons, circles and a finite point set.

**S06.** The radial and angular estimates in §§5–6 use the cosine rule, the real scalar product on complex circle functions, finite sums, the binomial theorem, uniform convergence of the exponential series and its first two derivatives on compact intervals, the product rule and the finite geometric series. The integrals are on the circle, with $0\le tr\le114/5$ in the computation. The normalization is strictly positive for $t>0$. The manuscript derives the Bessel and Chebyshev estimates directly. For interpolation it uses Taylor's theorem with bounded second derivative, convex combinations of polygon vertices and variance at most $h^2/4$ on an interval of length $h$. The last assertion follows on measuring mean square deviation from the midpoint, which bounds variance from above. These facts are used in P13–P17.

**S07.** The previous publication is [the H84 paper](https://github.com/elliotglazer/peano-proofs/blob/public-v1.44.0/releases/v1.44.0/lower.tex), Git blob `c976239d2963c501462afa1507948e3ba5786eac`. The earlier text is the basis of the proofs in §§2–8. This revision reproduces the mathematics it uses. The unchanged base modules [verify.py](verify.py) and [mixed.py](mixed.py) match the [published files](https://github.com/elliotglazer/peano-proofs/tree/public-v1.44.0/research/hn-bounds/lower) with Git blobs `89fde8824b0090acf453a01d25c585636001f82c` and `73b9a5c289a01104733eb28c011d132524674c23`. The [historical inventory](https://github.com/elliotglazer/peano-proofs/blob/public-v1.44.0/research/hn-bounds/lower/INVENTORY.md) and [historical verification](https://github.com/elliotglazer/peano-proofs/blob/public-v1.44.0/research/hn-bounds/lower/CHECKS.md) preserve the earlier applications. C3 repeats the relevant enumeration with the new restrictions. P01–P20 give the current applications.
