# Claims and source applications

The current snapshot is H84 in [CHECKS.md](CHECKS.md). The earlier
H79, H82 and H83 inventories are preserved below, with historical
locations referring to their own manuscripts. Scope and definitions are in
[PROJECT.md](PROJECT.md).

## H84 mathematical dependencies

Sections 1–4 and 8 use H01–H03 and H12–H19. The former §6 of H82
is now §8, its Lemma 7 is now Lemma 9 and Table 1 is now Table 2.
The 451-pair count is unchanged. The proof in §§5–7 uses the circle
construction H10 and the integer degree bound H20. It replaces the
two-frequency estimate of H83 in its entirety.

| ID | Claim and location | Inputs and application |
|---|---|---|
| H27 | Equation (2), §5.1 | H01, S07. The denominator makes every unit pair have squared norm one. The Laplacian sums to zero. Hence the sum of squared differences over unordered pairs is \(n\sum\|L_x\|^2\), bounded above by \(N\sum\|L_x\|^2\) at \(N=83\). Completing a square produces the test with multiplier \(\lambda+a(r)\). Its constant cross term uses the actual \(n\) in \(2nm\lambda\) for both tested sizes. |
| H28 | Equation (3), §5.1 | H01, S07. Expansion of \(\sum|U_x|^2\) gives \(2m\) from the diagonal and \(2c\) copies of the angular factor for each pair. Every \(x\) has \(n-1\le N-1\) choices of \(z\). Comparing with \(b(r)e^{ik\arg(z-x)}\) and dividing by \(2(N-1)\) gives the displayed inequality. |
| H29 | Proposition 7, §5.2 | H01, H27–H28, H30–H33, C12–C14. All six weights are positive. The \(2m\) terms with \(z=y\) contribute \(2mH(1,0)\). The remaining \(m(n-2)\) terms are paired by orientation and receive the baseline \(\gamma\). A triple with exactly two unit sides has two choices of distinguished unit edge, a triangle with three has three. This gives \(c(2-I(r))\). The involution on pairs with \(c=2\) gives equal multiplicities to the two diagonals, also when one has length one. The special contribution \(\eta I(r)\) sums to \(m\eta\). The coefficients \(D(82),D(83)\) are positive. The smaller lower bound at \(m=451\) is \(20754360299/4150000>5000\). |
| H30 | Lemma 8 and Table 1, §§5.2, 6.1 | S07, C13–C14. The three blocks give the left and right extensions at two and a separate value at one. The first block supplies the actual value at two. The angular amplitudes vanish on the first eighth. The two alternating series enclosures through indices 54 and 55 cover \(0\le tr\le114/5\). Positivity of each denominator and both derivative bounds are checked with these rationals. The geometric sum for the Chebyshev derivative gives uniform bounds up to and including endpoints. |
| H31 | First assertion of Lemma 8, §6.2 | H30, C13. The initial grid of step \(1/8\) respects every interpolation knot. Each square uses affine extensions from a specified side, even at two. The inequalities \(|r-s|\le1\le r+s\) cut out a polygon with vertices among the square corners at every dyadic subdivision. Along any segment inside it the cosine argument stays in \([-1,1]\), and the angular bound uses the positive left endpoint unless its coefficient vanishes on that entire interval. The second derivative bound and the coordinate variances give total error at most \(Mh^2/4\). Checking the lower endpoints of all feasible corners suffices. Every child is checked when the test fails. |
| H32 | Pair assertions of Lemma 8, §6.3 | H30, C13. For \(r\le2\), \(K(r,1)\) uses arguments \(r/2\) and \(1-r^2/2\) of the Chebyshev polynomials, including their limiting values at zero. The fixed argument one uses the special row. A test at \(r=1\) uses that row twice. For \(c=2\) the decreasing companion map is enclosed by integer square roots with outward rounding. A separate check at \(1,\sqrt3\) also handles the reversed order. Only \(c=0\) is possible above two, and that test adds two over the full closed right extension. |
| H33 | Finite verification of Lemma 8, §6 | H30–H32, C12–C14. All leaves are certified on closed boxes. A failure at the last grid unit raises an error. The checker scales coefficient values by \(1000\cdot2^{20}\), function values by \(10^9\), and the weights by their common denominator. It encloses signed products by extremal endpoints. The source comparison and rational spot tests are supplementary checks of implementation. |
| H34 | Diameter bound, §7 | H10, H19, S01. The minimal counterexample has minimum degree five. If two centres are farther apart than six, their closed neighbourhoods are disjoint with sizes at least six. Counting far pairs gives \(F\ge6(n-6)\). The integral degree inequality \(\binom d2-10d+55=(d-10)(d-11)/2\ge0\) gives \(S\ge20m-55n\), so \(S+2F>5000\) in either remaining case. |
| H35 | Theorem 1, abstract and §§1, 7 | H10, H19–H20, H29, H34, S01, C12–C14. Reject \(n\le81\) as before. Pairs at distance greater than two have no circle intersections, so the cap drops by two per such pair in addition to the deduction for common marked points. At \(82\le n\le83\), the journal theorem gives \(S+2F\le44726/9\), and the conference theorem gives at most \(44818/9\). Both contradict the lower bound in H29 or H34. The vertex conclusion passes to every subgraph. The pair conclusion concerns the induced geometric graph. |

## H83 mathematical dependencies

Sections 1–4 and 7 use H01–H03 and H12–H19. The former §6 is now
§7, and its former Lemma 7 is now Lemma 9. The proof of the lower
bound on the number of unit pairs is unchanged. The former §5 is
now §6, with the correction for pairs farther apart than two.
The following entries identify the added argument.

| ID | Claim and location | Inputs and application |
|---|---|---|
| H21 | Equation (2), §5 | H01. Each angle of two unit directions at a vertex has cosine \(1-d^2/2\). Expanding a squared modulus gives one contribution \(m\) from the diagonal and \(c\) terms per pair after dividing by two. Pairs with \(d>2\) have \(c=0\). |
| H22 | Equation (3), §5 | H01, S06. In the real inner product of complex-valued circle functions, the denominator \(\sqrt{2(1-J(t))}\) makes every graph edge have squared norm one. The norm-square expansion of the Laplacian uses \(\sum d_x^2=2m+2S\). The mean is subtracted from the comparison vector. Its squared norm sum is exactly \(\sum\phi_t(d)/n\). No regularity of the graph or coordinate distribution is assumed. |
| H23 | Lemma 8, compact interval, §5 | H21–H22, S06, C09–C10. The power parameter is \(z=d^2\). Alternating tails and interval endpoints are chosen according to the sign of \(c-\lambda_j^2/82\). The reflected polynomial uses \(4-z\). At \(d=2\) use the near interval only. The far polynomial includes the extra 2 and is tested on the larger closed interval starting at 2. The finite Bernstein check covers all real arguments in those ranges. |
| H24 | Lemma 8, tail, §5 | S06, C09–C10. The series gives the differential equation directly. The energy of \(g(s)=\sqrt{s}J(s)\) decreases for \(s\ge1\). Its initial value is bounded by using \(g'(1)=J(1)/2+J'(1)\). Both scaled arguments exceed 1 for \(d\ge8\). The lower bounds on the square roots and denominators yield the required lower estimate for \(W_0\). |
| H25 | Proposition 7, §5 | H01, H21–H24. Taking common neighbours on the pairs with \(c=2\) is a fixed-point-free involution. Their complementary squared lengths sum to four. Thus the bound on a pair average suffices after summation. Subtract the angular sums with positive weights and add the two Laplacian tests to obtain \(S+2F\ge(2107/60)m-(33/10)\binom{82}{2}\). The tested value of \(n\) is exactly 82. |
| H26 | Theorem 1, abstract and §§1, 6 | H10, H19–H20, H25, C07, C10, S01. The crossing upper bound drops by two for each pair farther apart than two. Such pairs have no marked intersection, so there is no double subtraction. H20 still excludes \(n\le81\). At \(n=82\), \(m\ge451\), the lower bound \(292699/60\) exceeds the journal upper bound \(14210/3\) and the conference upper bound 4748. Increasing \(m\) strengthens both contradictions. |

## H82 mathematical dependencies

The current paper incorporates H01–H03 and H10 unchanged in §§2 and 5.
The later entries identify every changed application. S01 is the only
substantive external theorem used by the proof. S02–S04 identify the
constructions and comparisons cited in §§1, 5. S05 includes the
elementary tools shared with H79.

| ID | Claim and location | Inputs and application |
|---|---|---|
| H12 | Lemma 4, §3 | H04 with width \(1591/1609\). For the new claim allowing inter-cell edges at an apex, use every normal projection of the four extremal displacements, bounded by \(2\sqrt3 b\). The gap to a nearest same-colour cell is at least \(w+\sqrt3\sqrt{1-w^2}/2>1\). More distant centres are at least \(2\sqrt3w\) away. The gap to their cells exceeds one even using both circumradii. C07 checks the required numerical ranges. |
| H13 | Shape enumeration, §6.1 | H01–H03, H12. A bad triangle would need three inter-cell edges. A cover of size two violates Lemma 2. With four bad edges this leaves exactly the three listed path sizes as possibilities. Growing each shape and quotienting by its automorphisms preserves every extension. All colour equality patterns and type markings up to the stated symmetries occur in C05. |
| H14 | Lemma 7, §6.2 | H01, H05. The full graph supplies every forced unit edge between any two witness expressions. A candidate forced to coincide with a marked point cannot be an outside witness. Whenever a cut permits a witness with no known common neighbour, omit the cut at this stage. For the remaining cuts branch on compatible witnesses. An earlier branch already covers any solution that makes a later excluded choice. |
| H15 | Lattice assignments, §6.3 | H12–H14. A unit step changes centre by at most \(1+2w/\sqrt3<\sqrt7w\). Squared lattice lengths \(0,1,3,4\) in units \(w^2\) exhaust the range, with 0 and 4 exactly the two same-colour alternatives. The first inter-cell edge is fixed by a lattice symmetry when present. All endpoint labels agree up to one permutation of the four colours. For disconnected graphs omit all deferred tests, permitting period translations of individual components. Previously selected witness expressions are each local to one component. |
| H16 | Rational enclosures, §6.4 | H06, H15. With no inter-cell edge present, the first edge has one coordinate greater than 1 and one smaller than \(-1\) by the square sum \(6/w^2>6\). Only in this case is it oriented by a coordinate permutation. Opposite vectors in parallelograms agree with consistent signs. Triangle sides in cyclic order are related by one of two cyclic coordinate permutations. Both feasible signs contribute to the enclosing hull in C05. |
| H17 | Deferred requirements, §6.5 | H01, H14–H16. A pair with one prescribed common point can only add the reflected point. With none, two equilateral completions suffice for an adjacent pair. The zero coordinate sum proves the equality of all three expressions for either completion. For general distinct endpoints, \(D_0>0\) and the two circle equations give the displayed formula. Its square root factor decreases on \(0<D_0\le K\), allowing outward enclosures. At \(D_0=K\) the signs coincide. An interval touching zero is allowed through. Discarding a requirement containing a smaller one preserves necessity. Deferred candidates are checked separately, a relaxation that does not force simultaneous witnesses. C07 tests feasible and infeasible sites. |
| H18 | Proposition 5, §§3, 6 | H03, H12–H17, C05–C06. The finite cases for exactly four bad edges with at most one inter-cell edge have no surviving box. Both closed children of any bisection cover the parent. No untested depth cut or floating-point assumption is used. More than four bad edges automatically suffice. Hence \(A+3B/2\ge5\) for every placement. |
| H19 | Lemma 6 and pair count, §4 | H08, H12, H18, C07. The new weight \(3/2\) on the first slice integral gives the coefficients \(7/4,1/4-2w^2\) of \(wu,t\) respectively. The coefficient of \(t\) is negative. With \(t=2\arctan(3/40)\) its lower bound is used. The resulting probability is below \(5/450\), giving \(m(P)>450\) by summing over unit pairs. |
| H20 | Theorem 1 and abstract, §§1, 5 | H10, H19, S01, C07. Pass to an inclusion-minimal set still requiring six colours. Now \(\binom d2-11d+66=(d-11)(d-12)/2\ge0\) for integral \(d\). For \(n\le81\) and \(m\ge451\) the crossing cap is at most 1904, while the journal bound forces at least \(17768/9\). The vertex bound applies to every original graph on those points by monotonicity of colourability under edge deletion. The edge bound concerns the full set of unit pairs. |

## H79 mathematical dependencies

| ID | Claim and location | Inputs and application |
|---|---|---|
| H01 | Common neighbours and equation (1), §2 | Two unit circles with different centres have at most two intersection points. When there are two they form a centrally symmetric pair under reflection about the midpoint of the centres. Unit triangles have two possible completions a distance \(\sqrt3\) apart, excluding \(K_4\). |
| H02 | Lemma 2, §2 | Given a cover \(S\cup\{x\}\) of the monochromatic edges with \(S\) independent, moving \(S\) and the eligible neighbours of \(x\) to colour 5 leaves every other old edge proper. H01 bounds the number of witnesses per pair. |
| H03 | Proposition 3, §2 | H01–H02. Fewer than four bad edges reduce to a three-edge matching. Each active end sees at most one other matched pair. The only remaining pattern has two triangles. H02 applied twice forces a further unit pair with equal colours. The full geometric graph includes this pair. |
| H04 | Hexagonal cells and Lemma 4, §3 | The three linear constraints are the Voronoi bisectors of the nearest lattice points. The circumradius bounds all farther translates. A midpoint parallelogram and the two equilateral completions give the apex bound. The parameters in H79 give \(w/\sqrt3-\sqrt{1-w^2}<1-w/\sqrt3<w/2\). |
| H05 | Cover partitions and common-neighbour requirements, §6.1–6.2 | H01–H04. If \(S,T\) are disjoint independent sets covering all bad edges, any colour missing from the common neighbourhood gives a five-colouring by recolouring \(S\), then \(T\) and moving the eligible old neighbours. The enumeration branches over all required witnesses. Dropping a cut that permits an entirely unknown common-neighbour pair enlarges the search domain. |
| H06 | Exhaustive placement test, §6.3–6.4 | H04–H05, C01–C02. The coordinates sum to zero and their square sum for a unit vector is \(6/w^2\). Cell labels recover both lattice parities. The neighbourhood masks in Table 1 specify four connected marked graphs. Integer interval operations enclose every actual assignment and both closed children are retained. No unresolved leaf is accepted. |
| H07 | Weighted count, Proposition 5 | H03 gives \(A+B\ge4\). H06 excludes \((A,B)=(4,0)\), yielding \(A+2B\ge5\) pointwise. |
| H08 | Angular average, Lemma 6, §4 | H04. Uniform rotation and translation make each unit edge have the same distribution. The boundary of each polygon has area zero. Symmetry reduces the angular integral to \([0,\pi/6]\). Of the same-colour translates only zero and the nearest doubled lattice vector can contribute. Projection separates the two ranges. The vertical slice bound is an upper estimate in both. The two integrands in the text expand to elementary trigonometric polynomials. The rational bounds are checked at C03. |
| H09 | Minimum pair count, end of §4 | H07–H08. Add expectations over the full unit graph. No independence between edges is required. Strict inequality \(p_A+2p_B<5/426\) and integrality give \(m(P)\ge427\). |
| H10 | Circle arcs and simple sampling, §5 | H01, S01. Inclusion-minimality implies minimum degree at least five. Each marked circle gives one arc per neighbour. The two possible centres bound multiplicity by two. At each marked vertex a pair of circles uses up one of its at most two intersections. Generic local perturbations do not add uncounted pair crossings. Independently retaining singleton arcs with probability \(1/2\) and one of each double pair gives expected edge count \(m\) on the same \(n>2\) vertices. Crossing survival is at most \(1/4\). |
| H11 | Theorem 1 and abstract, §§1, 5 | H09–H10, S01, C03. The integer tangent bound for \(\binom d2\) is equivalent to \((d-10)(d-11)\ge0\). At \(m=427,n=78\) the crossing cap 1756 is below both published lower bounds. Decreasing \(n\) or increasing \(m\) strengthens the contradiction. Any graph using a subset of the unit pairs inherits the vertex bound by adding omitted edges. |

## Source ledger

**S01.** The substantive external theorem is Aaron Büngener and Michael
Kaufmann, *Improving the Crossing Lemma by Characterizing Dense 2-Planar
and 3-Planar Graphs*, JGAA 29(3), 143–174, DOI
[10.7155/jgaa.v29i3.3000](https://doi.org/10.7155/jgaa.v29i3.3000).
I checked the [journal PDF, file 3937](https://jgaa-v5.cs.brown.edu/index.php/jgaa/article/download/3000/3042/3937)
at Theorem 4(a), printed page 149, PDF page 7. Its header uses the
2025 volume year and records publication in August 2026. The opening
definitions on page 145 allow non-homotopic multiple edges. The randomly
sampled graph used in H10 is simple. The abstract highlights the range
\(5n<m\le6n\) where this linear estimate improves previous bounds.
The theorem itself assumes only \(n>2\), and gives
\(\operatorname{cr}(G)\ge(37m-155(n-2))/9\). Consequently the inequality
applies separately to every sampled graph, even when the sample edge
count leaves that range. Taking the expectation is valid since the
right-hand side is affine.

The [preceding conference version](https://drops.dagstuhl.de/storage/00lipics/lipics-vol320-gd2024/LIPIcs.GD.2024.29/LIPIcs.GD.2024.29.pdf)
appeared in LIPIcs 320 (2024), article 29, DOI
[10.4230/LIPIcs.GD.2024.29](https://doi.org/10.4230/LIPIcs.GD.2024.29).
I also checked its Theorem 6(a) on printed page 29:4. At H84 its
bound gives \(S+2F\le83\cdot82-4(73\cdot451-305\cdot81)/18=44818/9\).
At H83 its
bound gives \(S+2F\le82\cdot81-4(73\cdot451-305\cdot80)/18=4748\).
At H82 the
earlier bound gives \(4(73\cdot451-305\cdot79)/18=17656/9>1904\).
At H79, the earlier
linear bound gives \(4(73\cdot427-305\cdot76)/18=15982/9>1756\),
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
from the paper is an assumption in H01–H20.

**S04.** H. Gwyn and J. Stavrianos, *A finite graph approach to the
probabilistic Hadwiger–Nelson problem*, Geombinatorics 32 (2022), 5–28.
Consulted [§2.5.1 and Figure 6](https://arxiv.org/pdf/2008.07987).
A. D. N. J. de Grey and J. Parts, *On lower bounds of the order of
k-chromatic unit distance graphs*, Geombinatorics 32 (2022), 72–74.
Consulted [version 1, pp. 2–3](https://arxiv.org/pdf/2303.14714v1)
and the [journal contents](https://geombina.uccs.edu/past-issues/volume-xxxii).
These references give background for the four-colour pattern, the
averaging method and the reported comparison \(v_6\ge42\). No numerical
integration or earlier bound is imported into H08. The comparison is
with a specific published benchmark and makes no claim of an exhaustive
literature priority check.

**S05.** The elementary tools used throughout are Euclidean distance
and vector algebra, convexity of the squared norm on a polygon, finite
probability and integration by slices, the addition formulas and
alternating series for arctangent, linear elimination over the rationals,
and the use of interval hulls. Their applications and domains appear in
H01–H20. The Machin identity uses the branch \(0<4\arctan(1/5)-
\arctan(1/239)<\pi/2\). The geometric construction uses these facts only
for finite polygons, circles and a finite point set.

**S06.** The new elementary inputs in §5 are finite sums of
inner products, the exponential and cosine power series, uniform
convergence and termwise differentiation on compact intervals,
the binomial theorem and the product rule. The series have infinite
radius of convergence, and the angular integral is on a finite
interval. No external Bessel-function inequality is used. The
energy estimate and the change to the Bernstein basis are proved
within Lemma 8. These facts are used at H21–H25.

**S07.** For H27–H35 the added facts are the cosine rule, the
real scalar product on complex circle functions, uniform convergence
of the exponential series and its first two derivatives on compact
intervals, the finite geometric series, Taylor's theorem with bounded
second derivative, convex combinations of the vertices of a convex
polygon and the variance bound \(h^2/4\) on an interval of length
\(h\). The last bound follows by measuring squared distance from the
midpoint, which bounds the least mean squared deviation from a
constant. The series and derivative applications are on bounded
intervals with strictly positive normalizations. The paper derives all
estimates on the circle average and the Chebyshev polynomials.
