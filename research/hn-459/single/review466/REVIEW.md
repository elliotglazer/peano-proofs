# Independent review of the lower bound of 466 unit pairs

I approve the mathematical conclusion of [the article](../../lower/eighty-six/five/clean/pairs466.tex) with inputs as specified in [INPUTS.sha256](INPUTS.sha256). **A finite planar point set requiring at least six colours at unit distance determines at least 466 unordered unit pairs.** The assertion concerns all unit pairs on the vertex set. It is silent on the number of edges retained in a drawing with some of those pairs omitted.

This is a mathematical and numerical review on 21 December 2026 within the research team. I read the proof and the calculation sources and developed a separate implementation of the incidence, integration, angular, local and global estimates. The [earlier review of the companion article](../review86/REVIEW.md) supplies the initial four-edge exclusion and the profile verification. No crossing-number estimate, bound on order or count of triples at specified distances is needed here. There is no claim of external refereeing, formal verification, PDF inspection or publication.

The revised abstract specifies a set requiring six colours and excludes cell boundaries when describing the four-edge configuration. The change from manuscript version `a89a509a89decf0cd936a8fdc0145da2f2cc7cf7f0ab5e1223ebd6642ef2c91f` to `011f75852010e68599b717fad61fce6509014b72c0168f4e98c63142776045f2` affects one line of the abstract. The proof and calculation files agree exactly.

## Inventory

The source digests in [INPUTS.sha256](INPUTS.sha256) are relative to the [calculation directory](../../lower/eighty-six/five/clean) and use UTF-8 text with LF endings. [SHA256SUMS](SHA256SUMS) uses raw bytes in this review directory, excluding the manifest itself. The [archived graph code](https://github.com/elliotglazer/peano-proofs/tree/public-v1.46.0/research/hn-85/proof) has its own [digests](../review86/ARCHIVE.sha256). The input required here is the first one, for the incidence routine. The independent implementation imports no part of the calculation programs.

| Source | Scope and checks |
|---|---|
| [Companion paper](../../lower/eighty-six/five/bands/lower86.tex), Sections 2, 3, 8 and 10–14 | Checked the hypotheses used by the new argument against the exact edition with 111398 centre assignments. The first review covered the placement exclusions, the one-edge constants and all 21600 entries of the [upper profile](../../lower/eighty-six/five/bands/profile.dat). |
| [Matching calculation](../../lower/eighty-six/five/clean/matching.py) | Recomputed the two path cases with independent symbolic substitution and witness search. Verified the elimination of the sole remaining graph by opposite projections. |
| [Endpoint estimates](../../lower/eighty-six/five/clean/endpoint.py) and [cap](../../lower/eighty-six/five/clean/degrees.py) | Checked both angle conventions, the single and double marks, disjointness, the subtraction for each endpoint, and the alternate bound using the farthest vertex. Recomputed the inactive part and all 64800 entries of [the lower table](../../lower/eighty-six/five/clean/endpoint.dat). |
| [Angular calculation](../../lower/eighty-six/five/clean/charges.py) and [affine majorants](../../lower/eighty-six/five/bands/chain.py) | Recomputed all 707 entries of [the maxima table](../../lower/eighty-six/five/clean/maxima.txt) by a different pruning inequality. Checked signed interpolation and both ends of every angular interval at all seven knots. |
| [Degree calculation](../../lower/eighty-six/five/clean/degrees.py) | Checked the interpolation formula and its use on multisets, all 41011 stars, the coefficient of each degree, the prefix inequalities and recurrence. Reproduced the peak with a different recurrence recording the exact last degree and keeping trailing degree-five entries. |
| [Independent implementation](verify.js) and [output](verify.txt) | Plain ES2020 integer arithmetic, with the trigonometric and formal incidence utilities adapted from the earlier review. Tested from the saved source in memory. The scripts of the article were read separately. |

## Four bad pairs

For exactly four bad pairs on a point set requiring six colours, the earlier geometric proof gives at least two forced pairs and makes each such pair intercell. Two vertices cannot cover all four pairs, by the old-colour recolouring and the two-common-neighbour bound. In particular any bad triangle leaves only an isolated bad pair. In the triangle-free case, after eliminating a bipartition class of size at most two as a cover, the possible nonmatching component orders are $(3,2,2)$ and $(4,2)$.

The separate implementation generates full active graphs up to permutations and reversals of their paths. An independent cover is rejected, while cuts of the other covers impose the four common-neighbour colours. The linear tests eliminate coincidences and missing distances by the two-common-neighbour parallelogram relations. The reflected witnesses at crossing pairs with exactly one common neighbour must respect all active points and each other. A crossing pair with no known common neighbour may cause a colour requirement to be deferred. This last operation only weakens the test.

The stage counts were $522,198,110,154,1$ and $20,7,4,4,0$. In the unique surviving graph the consecutive rays from vertex 1 end at $0,6,5,2$. All three intervening angles are $60^\circ$ with the same sign by distinctness, so the first and last rays are opposite. Both are forced. For a bad edge across cells, the displacement projects by more than $w$ along a facet normal. There is at most one such normal. Thus opposite displacements use opposite normals and the two far endpoints would be more than $3w>2$ apart. This eliminates the survivor.

A bad triangle can contribute two incident bad edges at a point, but their directions are consecutive in one chain. Every forced base in a four-edge configuration therefore has the isolation property at both ends. For any larger number of bad edges the lower score bound follows from $X$ alone.

## Endpoints and completions

When the base runs from $y$ to $z$ to the right, the start is $(w+\delta-c/2,(Y-L/2)/\rho)$. The endpoint formula follows by adding the unit ray at angle $\theta+\beta$. The two possible target cells have horizontal centres $0$ and $2w$. Restricting to these cells is a sufficient test for another bad edge in the specified chain.

A reflection across the horizontal axis keeps the initial point first, sends $\beta$ to $-\beta$ and interchanges the left and right completions. Thus the reversed microinterval index $-j-1$ is paired with the opposite mark. For the interior charge the transformation reverses the base as well as reflecting across the perpendicular, keeping the chosen completion on the left. That formula uses $\pi-\beta$, as in the companion profile. Reversing the base and rotating by $\pi$ to work from the other end simply changes the reference ray. In particular the mark at each end is determined by its own chain.

Among rays in one chain, two arriving at the initial cell cannot form a unit equilateral triangle there because the circumradius of the cell is $w/\sqrt3<1/\sqrt3$. At larger separations the endpoints are at least $\sqrt3$ apart. Two arriving at the far cell would have mutual angle less than $2\arccos w<60^\circ$. For one of each kind, the six absolute projections on facet normals are permuted by multiples of $60^\circ$. An intracell ray has all of them strictly below $w$ and an intercell ray has one strictly above $w$. This proves disjointness off boundaries. The placement measure of the boundaries vanishes for a finite point set.

The exterior volume bound is applied to a base with its actual number of completions. For each competing chain at one end the sum of the ray tests can be subtracted on the complement of the relevant region. Averaging over chains and then the two ends needs no disjointness between different chains or between the ends. This yields the coefficient $1/(2(k-1))$ at an end with $k>1$ chains, with zero deduction at an end with no competitor. The interior volume at one apex uses a union over rays. This permits the minimum of two upper bounds before adding the contributions of different apices. The reduced exterior bound stays nonnegative before applying the common probability multiplier.

For the alternative volume bound, $U>1/3$ follows already from $U\ge(2w-1-\sqrt3\sin t)/2$. We have $|V|<1$ from the midpoint interval and the bound on $h$. The difference of the squared distances to the two candidate far vertices is $w(U-|V|/3)>0$. If the larger squared distance is at most one, no neighbour in the cell interior is at distance one. A non-strict test of this distance is appropriate.

## Arithmetic replay

The lower table uses an inner interval for the competing ray inside the base domain, followed by subtraction of its intersection with an outer completion interval. For a double mark take the intersection of the two outer intervals before this subtraction. Reflection uses the opposite horizontal subinterval in the same angle row. The active area cap came to $15468435124257179/44952978063360000<0.345$ in units of $B_*$. The three largest lower numerators are 34747701, 34747701 and 37535093. The implementation uses exact integer Taylor values and a checked integer square root. Each ordinary product or partial row total is below $2^{53}$. The full volume totals and the trigonometric denominators use arbitrary-precision integers.

For each pair of chain types the two directed terms use the same angular interval in one direction and its reversal in the other. The apex term has the $120^\circ$ offset and the endpoint term has none. The bounds for a chain paired with itself in the apex term vanish. When the coefficient of the deduction is positive, flooring the deduction gives an upper bound even for a negative total score. The lowest two-chain maximum is negative. The common uniform rounding of all angles preserves the expectation on each linear interval regardless of sign. Each majorant was tested at both ends of each of its 21600 subintervals.

For four chains, fix the first three angles at $0,u,v$. To bound the three terms involving the last angle I took the maximum of two together and added the separate maximum of the third, then took the least of the three such bounds. A fourth angle was searched directly whenever this bound could exceed the value already obtained or zero. The seven maximum numerators over chain types are 11153444, 64184856, 145424529, 263394759, 330009507, 377952807 and 441877200. Linear interpolation between the computed upper values is valid because the exact supremum is convex in the deduction parameter.

Each pair of distinct chains occurs in exactly $\binom{k-2}{r-2}$ of the $r$-subsets. After summing with this divisor and applying the alternate active-area bound, the ascending enumeration of the six chain counts reproduced each rounded degree price. At higher degrees the two extreme choices $t_x=(d-n_1)/2$ and $t_x=d-n_1$ give upper bounds below $0.537d$. This also checks the factor of two in the triangular edge count.

## Largest degrees

The order interval and maximum degree use only minimum degree five, at most 465 unit pairs and the two-common-neighbour condition. For each decreasing prefix of $r$ degrees, letting $z_x$ count the neighbours of $x$ in the prefix gives $\sum_x\binom{z_x}{2}\le r(r-1)$. The lower tangent $jz-j(j+1)/2$ is valid for integral $z$ since its difference from $\binom z2$ is the negative of $(z-j)(z-j-1)/2$. Using just $1\le j\le16$ relaxes the bound.

The second recurrence keeps actual degree sums $s$ and the last degree $d$. For each next $d'$ it takes the maximum of the entries of the previous row at $s$ with $d\ge d'$, then adds $q_{d'}$. It checks the prefix bound at $s+d'$ and leaves room for five at each remaining vertex. Every admissible degree list survives. I used all entries including the final run of fives. The maximum over 176 orders is $250786$ at $n=98$. One maximizing sequence consists of 48, 22, forty-two entries of 14, two entries of 6 and fifty-two entries of 5. This is an optimum of the numerical relaxation only.

The resulting score is at most $4998765595683/10^{12}$, less than five by $1234404317/10^{12}$. Thus the score lower bound and the assumption of at most 465 pairs are incompatible.

## Detached replay

From this folder use the following command with a plain ES2020 implementation of Node.js and the sibling input files. Compare the text with [verify.txt](verify.txt).

~~~text
node verify.js ../../lower/eighty-six/five/bands/profile.dat ../../lower/eighty-six/five/clean/endpoint.dat ../../lower/eighty-six/five/clean/maxima.txt ../../lower/eighty-six/five/clean/degrees.txt
~~~

The local calculation used only in-memory execution. The reviewed articles and older records were left untouched. For an edition with revised text, compare its exact version against the reviewed files before using this approval.
