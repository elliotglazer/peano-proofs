# Review of the joint lower bounds on order and number of unit pairs

I approve the mathematical argument in [Five-colourings of planar point sets with at most 465 unit pairs](../../lower/eighty-six/five/clean/combination/lower.tex), SHA-256 `3c5f8aa9fc475db4ce3f361ca3156e0fcb26d922346470b072e8fcce08a8cad7`. Every finite set in the Euclidean plane requiring at least six colours at unit distance has **at least 86 points and at least 466 unordered unit pairs**. The edge count applies to the graph containing every unit pair of the set. For a subgraph supported on at most 85 points, the complete unit-distance graph on the same vertices provides the required five-colouring.

This is a mathematical review within the research team, dated 21 December 2026. It includes an independent calculation of the combined four-edge exclusion and both order bounds. The earlier independent calculations of the angular estimates, degree optimization and distance inequalities remain applicable. The crossing inequalities are cited results. I used the previously recorded source checks for them. This report makes no assertion of external refereeing, publication, formal verification or inspection of a compiled PDF.

## Inventory and scope

[INPUTS.sha256](INPUTS.sha256) gives the SHA-256 digests of UTF-8 text with LF endings, relative to the [lower-bound working directory](../../lower). [RELATED.sha256](RELATED.sha256) identifies prior reviews and programs by raw-byte digests relative to [their parent](..). Each prior review carries the input list for its part of the argument. [SHA256SUMS](SHA256SUMS) covers raw bytes in this directory other than the manifest itself.

| Material | Mathematical checks |
|---|---|
| Sections 1–3, [earlier article](../../lower/eighty-six/five/bands/lower86.tex), [review of the geometry](../review86/REVIEW.md) | Checked the theorem's quantifiers, the recolouring lemma, the count of at least four exceptional edges, the lattice convention, the exclusion of a same-cell bad edge with an active completion and the intercell midpoint inequalities. |
| Section 4, [allcentres.py](../../lower/eighty-six/five/clean/combination/allcentres.py), [record](../../lower/eighty-six/five/clean/combination/allcentres.txt), [preceding solver](../../lower/eighty-six/five/fivesets/solver.py) and [circle test](../../lower/eighty-six/five/active/relative.py) | Reviewed the extension to zero or one intercell bad edge. Independently enumerated every marking as described below. The graph, cut, affine, reflection, interval and open-cell tests are the ones reviewed earlier. The matching argument is the one in the [466-pair review](../review466/REVIEW.md). |
| Sections 5–9, [466-pair article](../../lower/eighty-six/five/clean/pairs466.tex), [pinned computations](../../lower/eighty-six/five/clean/CALCULATIONS) | Compared both signs of each angular estimate, the endpoint exclusions, cap for inactive apices, chain costs, interpolation, local prices and prefix recurrence against the reviewed calculation. The independent [profile calculation](../review86/replay.js) and [endpoint and degree calculation](../review466/verify.js) use the same numerical inputs. |
| Sections 10–12, [distance certificate](../../lower/continuation/cert.py), [record](../../lower/continuation/cert.txt), [prior analysis](../review46/REVIEW.md) | Verified the transfer of the scaled certificate to both orders, the use of the actual order in the Laplacian inequality and the paired diagonals. The earlier calculation includes the interval replay. Checked the crossing and diameter arguments and recomputed the final constants here. |
| [Assembly](../../lower/eighty-six/five/clean/combination/combine.py), [scalar comparisons](../../lower/eighty-six/five/clean/combination/limits.py) and [article](../../lower/eighty-six/five/clean/combination/lower.tex) | Read the joins and revised statements and checked the TeX environment nesting, balanced braces, citations and reference targets in the source. The duplicated clause in an initial draft of the reflected-point test is absent from the identified version. |

The phrase “first interval” after the two integrals in Section 5 refers to $[0,t]$ in increasing angular order, which occurs second in the display. Explicitly, $f=(\cos\theta-w)(\cos\theta-\rho\sin\theta)$ on $[0,t]$ and $f=(w-\cos\theta)(2w-\cos\theta-\rho\sin\theta)$ on $[t,\pi/6]$. I recommend the explicit interval names. The displayed integrals and their evaluated bounds use the correct intervals.

## Simultaneous exclusion of the four-edge configurations

No additional restriction on the intercell midpoint enters this exclusion. Suppose none or only one of the four bad edges belongs to a triangle with an active third vertex. Then the bad graph contains no triangle. The cover argument leaves just the three path shapes. The enumeration of the colour patterns, independent cover cuts, rhombus equations and reflected witnesses leaves 42 coloured graphs. Mark a subset of the four bad edges containing all those with an active completion. The marked edges are the intercell ones. This gives 307 possibilities up to the indicated symmetries.

When there are no marked edges, a translation puts the first centre at zero. The origin is preserved by reflection interchanging the second and third coordinates. With a marked edge, its anchored centre displacement $(4,-2,-2)$ is also preserved. Thus the connected-case quotient remains valid in both situations. In a disconnected graph, the first centre of a later component is chosen only up to a period. The author's enumeration skips the reflection quotient for these graphs and discards the deferred colour tests. The reflected witnesses that remain are internal to components. Hence each component may be translated separately in this relaxation. Permuting unused labels does not affect the common-neighbour requirements.

The author's [record](../../lower/eighty-six/five/clean/combination/allcentres.txt) has 112901 assignments, 4723 after contraction, 1833 after the initial cuts, 16718 lists reaching subdivision, 26890 boxes and depth at most 14. The independent calculation [check.js](check.js) uses the geometry engine from [the preceding review](../review86/geometry.js) with its own driver. This retains both reflected placements and every permutation of unused labels. It applies exactly the same interval tests to every marking. It does not consume the author's list of graphs, marks or centres. All budgets and unresolved cases cause errors.

| Intercell edges | Markings | Assignments | Boxes | Maximum depth |
|---:|---:|---:|---:|---:|
| 0 | 4 | 516 | 9940 | 8 |
| 1 | 46 | 2528 | 10134 | 17 |
| 2 | 110 | 20916 | 43470 | 13 |
| 3 | 105 | 75178 | 74140 | 8 |
| 4 | 42 | 129434 | 73828 | 2 |
| Total | 307 | 228572 | 211512 | 17 |

All cases were excluded. Every one of the 257 rows with at least two marked edges agrees with the earlier independent output. The program also passes 8664 rational arc enclosures. The [complete new output](check.txt) gives every row, including all 50 new ones.

Thus at least two bad edges have active completions. In the unique residual nonmatching triangle-free graph, two opposite marked rays from vertex 1 require outer points more than $3w$ apart, though both are unit neighbours of vertex 1. The matching or disjoint triangle and segment conclusion follows. In each case the other bad rays at an endpoint, if any, are in the same chain. With the isolated forced-edge count $F$ of Section 4, this proves $X+F/2\ge5$. For $X\ge5$ the inequality follows from $F\ge0$ alone.

The two angle reflections are different. For the apex estimate reflecting about the vertical midline and reversing the segment makes the ray angle $\pi-\beta$. The endpoint estimate instead reflects about the horizontal line, exchanges the marks $+,-$ and sends $\beta$ to $-\beta$. The endpoint subtraction uses the disjoint test events within one competing chain. Averaging over chains and over the two ends is legitimate without independence. The independent degree calculation in the [466-pair review](../review466/REVIEW.md) yielded the largest price 250786 at order 98. At 465 unit pairs the upper score is $4.998765595683$, strictly below five. At 466 the same expression is $5.009035756683$, so this bound by itself excludes only edge counts through 465.

## The common certificate for 84 and 85 points

The relevant hypotheses are $84\le n\le85$, $m\ge466$ and diameter at most six. Keep $N=85$ in both quadratic inequalities. In the radial one, $\sum_{x<z}\|L_x-L_z\|^2=n\sum_x\|L_x\|^2$ allows increasing the coefficient on the right to $N$. In the mixed term $\sum_{x<z}\langle L_x-L_z,f_x-f_z\rangle=nm$, the coefficient remains $n$. In the angular inequalities $N-1=84$ dominates $n-1$ for even frequencies. For odd frequencies the same zero-sum identity allows $N$ in place of $n$, yielding $D_k=85/2$.

With the chosen scaling, $A_ja_j/N=R_ja^0_j$ and $B_kb_k/D_k=U_kb^0_k$. Consequently the two-distance kernel is unchanged, including the side conventions at one and two. The one-distance estimates use the scaled squares and the same $N=85$ coefficients as in the preceding review. The earlier replay counted 26184 accepted polygons and respectively 483, 10524, 17334 and 1062 intervals for the four pair tests. No interval depends on $n$ once $N$ is fixed. The correction for a nonunit pair with $c$ common neighbours counts two choices of distinguished edge per neighbour. For a unit triangle it counts the three edges once each. The two-common-neighbour involution exchanges the diagonals of a rhombus and permits the joint lower estimate.

Substituting the unit row gives $H(1,0)=20643/1328000$. I computed the affine function of $n$ by its slope and intercept. Its slope is $\gamma+2\sum_j R_j u_j$. Its intercept is $\eta+2H(1,0)-2\gamma-170\tau\sum_j R_j-\sum_k B_k$. Both tabulated values are positive. The resulting lower bounds $\binom n2\beta+466D(n)$ agree exactly with the manuscript.

| $n$ | $D(n)$ | Lower bound at diameter at most six | Conference upper bound |
|---:|---:|---:|---:|
| 84 | $8759693446543/232400000000$ | $617581348244519/116200000000$ | $44732/9$ |
| 85 | $3804238486867/99600000000$ | $261647563440011/49800000000$ | $5206$ |

In a minimal counterexample the minimum degree is at least five. Thus the circular drawing has at most two arcs for a supported pair and no unmarked vertex of the drawing in any arc interior. Each interior crossing survives with probability at most a quarter, including the possibility of zero when two arcs represent one pair. The conference crossing bound already implies $S+2F\le42628/9$ for $n\le83$ at $m\ge466$, contradicting $22m-66n\ge4774$. At $n=84,85$ it implies $S+2F\le5206$. If the diameter exceeds six, the two disjoint closed neighbourhoods of size at least six yield $F\ge6(n-6)$ and $S+2F\ge5636,5593$ respectively. The displayed lower bounds exclude the remaining case. The conference inequality alone is sufficient. As a control, the corresponding certificate at order 85 and 465 pairs lies below the conference upper bound.

## Reproduction

I evaluated [check.js](check.js) and the pinned geometry engine in memory. To reproduce the calculation from this directory with Node.js, run `node check.js` and compare with [check.txt](check.txt). The detached driver verifies the raw-byte SHA-256 of the earlier engine before loading its definitions. No other input, external program or solver is required for this supplemental calculation. The earlier [analytic review](../review46/REVIEW.md), [geometry and profile review](../review86/REVIEW.md) and [matching and degree review](../review466/REVIEW.md) describe their independent checks. The present review covers only the sources identified above. A change to a paper or its computational inputs requires recording the difference.
