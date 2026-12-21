# Verification of the 85-vertex bound

The checks used Python 3.12.16 with the standard library. Run these commands in the directory of the manuscript. All programs are included here. The two base modules match [the previous publication](https://github.com/elliotglazer/peano-proofs/tree/public-v1.44.0/research/hn-bounds/lower) exactly. Their SHA-256 digests are

```text
6e00a1beb72bacd496ce992125b742c53fd2ecc996e7497e24e70b4e311df3a4  verify.py
632d27c039499ac898d7127b1270f7a467fa534324ba97aa0d2387656f7a49ba  mixed.py
```

```sh
python3 -B area85.py
python3 -B area_controls.py
python3 -B geometry_controls.py
python3 -B geometry85.py
python3 -B dual85.py
python3 -B table_controls.py
```

**C1. Area.** [The main calculation](area85.py) proves the inequalities required after changing the width, bounds the two arctangents in Machin's identity by alternating sums and uses an inscribed lower sum on 512 by 16 parameter rectangles. The comparison $1-w/\sqrt3<w/2$ uses the upper endpoint for $\sqrt3$, as explained at I09. The 5,356 positive contributions give $J\ge1449982783789/4096000000000000$. The rational upper bound on the weighted probability is below $1093/100000$, and the resulting quotient is above 457.53.

[A second calculation](area_controls.py) uses $v=\tan(\theta/2)/\sqrt3$ in $[0,1/22]$ with 192 subdivisions. It takes four subintervals of the physical positive half-width available throughout each angular interval and doubles by reflection. It substitutes the two endpoints directly into the cell inequalities, bounds each apex against all six vertices and checks the three projection bounds for the other cells. It rounds the physical volume contributions down to multiples of $10^{-16}$. The second lower sum uses 527 boxes and gives $J\ge3468518331319/10^{16}$. With the coarser brackets $333/106<\pi<355/113$ from Machin’s identity it also gives $457p<5$.

**C2. Local tests.** [The geometric controls](geometry_controls.py) compare the midpoint and endpoint cell tests at rational values of $\cos\theta$ and $\sqrt3\sin\theta$. Asymmetric samples distinguish the two signs of the midpoint correction. Permuting and negating the projection coordinates retains 9,600 qualifying examples. The filter also rejects 14,664 other examples. For twelve orientations a pair with two differently coloured equilateral completions retains both possibilities and rejects a third required colour. These tests exercise selected inputs. The reasons the tests are necessary are given in Sections 3 and 8 of the paper.

**C3. Enumeration.** [The exclusion program](geometry85.py) constructs its candidates using [verify.py](verify.py) and [mixed.py](mixed.py). It consumes no stored candidate list. The [case table](cases.tsv) gives the full comparison by number of inter-cell edges, zero-based candidate identifier and marked pairs of active vertices. Each row records the number of centre and colour assignments, number of recursive calls and maximum bisection depth. The empty marked set is denoted by a dash. The C2 program independently enumerates all 16 possible markings on each graph returned by the graph enumeration, respecting the forced edges. It reconstructs the path permutations, reversals and colour equality tests, and compares all 307 orbits and the aggregated counts to this table.

| Inter-cell edges | Cases | Assignments | Boxes | Depth |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 4 | 516 | 1,332 | 12 |
| 1 | 46 | 2,528 | 130,466 | 38 |
| 2 | 110 | 20,916 | 97,534 | 23 |
| 3 | 105 | 75,178 | 142,756 | 35 |
| 4 | 42 | 129,434 | 24,940 | 2 |
| All | 307 | 228,572 | 397,028 | 38 |

For a split replay, use `python3 -B geometry85.py . 0` and replace the last integer by 1, 2, 3 and 4. The full standalone replay used all five runs. Each exit code was zero. All 307 individual records matched `cases.tsv`, including each marking and the depth. The original H85 supplement used the same decomposition, with the one-edge run further divided into candidates 20, 37, 38, 39 and the other 38 candidates. Append candidate identifiers after the inter-cell count to reproduce any part. Every branch must close. Reaching the specified depth or grid limit with any unresolved box, or reaching one billion calls for one case, raises an exception. An earlier run allowing point-coordinate bisection throughout also excluded all zero- and one-edge cases with 1,316 and 307,460 boxes. The amended split rule is faster on the largest one-edge case. The two-, three- and four-edge outputs agreed byte for byte in both runs.

**C4. Analytic inequalities.** [The interval certificate](dual85.py) first checks its normalizations and two deliberately impossible thresholds. It then checks the continuum using Section 6 and the odd harmonic correction in Section 5 of the new paper. The terms at $r=1$ and at the right limit of 2 use distinct rules.

| Domain | Boxes | Terminal regions | Depth |
| --- | ---: | ---: | ---: |
| Triangle | 35,219 | 26,184 | 6 |
| Near, zero common neighbours | 461 | 231 | 12 |
| Near, one common neighbour | 8,617 | 4,309 | 13 |
| Near, two common neighbours | 20,595 | 10,298 | 21 |
| Far | 1,197 | 599 | 12 |

The H85 standalone calculation checks three size ranges, using $N=84$ throughout. The degree lower bound and the two crossing caps at $n=82$ are $4664,41594/9,41710/9$. Monotonicity covers all smaller orders in the proof. At $n=83$ the slope $1862279741/49800000$ is positive. At 458 pairs the lower bound is $128729745299/24900000$, and the caps are $43690/9$ and $43796/9$.

At 84 vertices and 458 pairs the coefficient of $m$ is $629147119/16600000$ and the lower bound on $S+2F$ is $42409997191/8300000$. The journal and conference caps are $15268/3$ and 5100. Both caps decrease with $m$, and the lower bound increases. The diameter comparison uses $20m-55n+12(n-6)\ge5476$.

**C5. Table and counting controls.** [The transcription check](table_controls.py) compares all 35 rows and 210 coefficients with [the manuscript](manuscript.tex), checks the correction for triples on all 1,024 labelled graphs of order five and compares the integer enclosures to explicit rational substitutions at 193 distances. It spells out the angular denominators independently. This checks transcription, signs, scaling and multiplicities in the program. The continuum argument still requires C4 and the estimates in Section 6.

**C6. Standalone integration.** The bound on $n$ now starts at minimum degree five and uses Section 4 of this paper. The earlier 84-vertex conclusion is no longer an input. C1, C2, C3, C4 and C5 were repeated from the supplied standalone files. The identities at $r=1,2$ and the factors $N/2$ and $N-1$ enter both the formulas and the enclosures. The signs of the endpoint equations were compared with C1 and C2. The final labels, displayed inequalities, case counts and coefficient transcription were checked together. The two historical base modules have earlier default widths if invoked separately. The program `geometry85.py` supplies $(143,145)$ explicitly to their constructors. Running the older modules as scripts is unnecessary.

The [inventory](INVENTORY.md) identifies all substantive inputs. The [findings](NOTES.md) include the discarded trial and the corrected midpoint convention. The programs are ordinary exact calculations. They do not purport to verify the mathematical arguments in a proof assistant.

## Software and reproduction boundary

The calculations assume correct Python integer, rational, finite collection and integer square-root operations. They never consume floating-point solver output. C1 through C5 are the checks of the mathematical calculation. Search programs in the historical directory have no role in these commands. The edition's distribution record should identify the matching PDF, source digest, release tag and the outcome of a clean typesetting pass. A PDF build is separate from the arithmetic verification.
