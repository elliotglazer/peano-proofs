# Finite spectral geometry and the diagonal calculation

This review concerns an informal proof in $\T=\mathsf{WKL}_0+\mathsf{B}\Sigma^0_2$. The central obligation is to prove the plane theorem uniformly for a finite admitted list $Q$. I found no contradiction to the PA argument in the parts examined. The strongest qualification concerns the last compression. Its choices must be independent of the maps defining the exterior sum. The construction supports this order of quantifiers. The statement, proof and controller changes below make it explicit.

## Inputs

The SHA-256 values of the reviewed files are given here. Paths are relative to the working directory above the two manuscript folders.

| File | SHA-256 |
| --- | --- |
| isigma1/order.tex | d923c03da9ee2471684d01fb3542f1e9e42ac7f3e45ee63161c61ecd0ee2ecfb |
| isigma1/metric.tex | ac887fc38189e73eebf1dea37f6ec4b258d5b5b3f230544f5eb229c3689431da |
| isigma1/plane.tex | 1d0198ca9b51b3266984d443f9e33046a4b68fd9983d5b111935505714e3c589 |
| erh/erh.tex | 1adbee0ade9391ff1dcec426e2300db77e37751b11ff02fc1f772c794adcd6cd |
| erh/sources/atg.tex | e2535996d9b9d318fd527f56fff8e0480a20027220c37a196bc02f98a44dee23 |
| erh/crossing.py | a5b19d252dc9c062c67cbdb09e1ab7fd0ca060d84a6dcaa2b497932cd38f5933 |

The PA comparison concerned P1, P2 and Appendix F, especially lines 3320–3410, 3485–3795, 3831–4280 and 18477–20773. I also consulted the original AT arguments for the task and controller conventions. Uniform simulation and the admissibility of square rules are inputs here, reviewed separately in height-coverage.md.

## Suggested substitutions

Line numbers refer to the unmodified 1,908-line plane.tex and 525-line metric.tex listed above. Each stem represents checks/geocross-STEM.tex. Put a blank line on each side of an added paragraph. A dry assembly passed delimiter, label, reference and environment checks.

| File | Location | Stem | Purpose |
| --- | --- | --- | --- |
| metric | 343–347 | rectangle | Give the precise four-point lower bound |
| metric | 493–494 | barycenter | Require $n\ge2$ for a nonempty list |
| plane | 461–487 | precision | Use integer precision, bound the sum of the powers and separate the two residuals |
| plane | 585 | common | State a single expansion valid for all exterior maps with a common bound |
| plane | 597–623 | slots | Recover the slot and incidence proof for both six-site layouts |
| plane | after 851 | independence | Prove the order of choices of $K$, precision, advice and maps |
| plane | 1051–1054 | paths | Specify the static core and route lengths |
| plane | 1078–1080 | excess | Require small core error in both branches |
| plane | after 1248 | histories | Explain wire accounting, ordered selectors, corrections and path counting |
| plane | 1283–1284 | transports | Charge a single padding word per link including both directions |
| plane | after 1324 | flags | Make the static switch topology and variable endpoint pairings explicit |
| plane | 1440–1444 | placement | Count each catalyst subtraction once per rail |
| plane | 1690–1705 | controller | Use one invocation on all $j_0$ settings and bound the stored advice |
| plane | 1860–1861 | rounding | Give direct integer tests for the mixed capacity expressions |

## Mathematical checks

### GC1. Extension, movement and curvature

The order proof uses a finite near-maximum of a convex objective to enforce the prescribed finite list of multiplicativity identities. The resulting $\Pi^0_1$ conditions have a common solution by the closed-diagram argument. The extra party in the insertion proof carries one copy label at a time. Pairing the equal wire bundles on the target gives exactly the prescribed multiplicative value. On a variant, rounding a half sum costs at most the old binary-wire value. The simultaneous extension uses predetermined radius bounds and induction on the closed feasibility tests. The revised order.tex already includes these bounds.

For the two exterior products, $D_jL_i$ has the improved corner $01$ through degree $l+1$, and $L_iD_j$ has $10$ through degree $l-1$. With $z=e^{nc/d}$ and $b=Q_0/(1+z)$, the ratios $(R_+/R)/z$ and $zR_-/R$ lie between $1/10.5$ and $6$ under the stated rounding tolerances. The two improved bounds both save $\Gamma/2$ in their respective terms. The remaining coefficients are nonnegative and the recombined estimate replaces $t$ by $t/2$.

The crossing calculation uses the simple-pole coefficient with opposite geometric expansions. The reverse contraction changes sign and the reversal of the matched pair restores the permutation sign. The two intermediate energy shifts are $h(J)+s-l$ and $-h(J)-s+l$. Restricting Pascal minors to an energy downset is legitimate because a nonzero minor of the lower triangular factor requires every column index to be at most the corresponding row index. Finite midpoint sums and the second-moment inequality supply both state-count bounds. The dual norm proof uses a finite smooth net and a separating segment to pass to the dual ball. The ray construction includes the upper bounds at every positive rational radius, which is essential for the equality case on the original segments.

### GC2. Variance and six sites

At equality on a direct-sum quadrilateral the two diagonals have a common midpoint. The sum of the squared sides at every vertex equals half the sum of the two squared diagonals. Hence opposite sides have equal length. There is always a spare column for the exchanges when $i<b$. For the walk estimate the holding probability gives $\mathcal E_G(x^j)\le4E_j$. Writing $C=48(1+\gamma/t)$, the replacement gives
\[
 \mathcal V\le (6+18C)\beta E_i+9C E_m
       \le48\beta(1+C)(E_i+E_m)/2 .
\]
The power-of-two choice $t=b^j/4$ admits $t(4h)^t\mid D^{b^j}$ after increasing $D$, with the coefficient of $\gamma$ already less than $1/2$. Each induction can test the common dense table of a fixed completion.

For the six-site inequality the leftover coefficient on $CM^2$ is $5/6+(3/4)(2/9)=1$, and likewise for $CN^2$. The squared dual norm for $AU+BV'+MN/3$ is $4/3+4/3+1/9=25/9<3$. The mass per layout is $(31/12)/(31/16)=4/3$. The slot proof gives $dq$ occurrences in every retained role. In the degree restoration the coefficient $d_0+2J'_{\rm f}$ is independent of the large final degree. Constants on additive errors may depend on that degree.

### GC3. Probes, demands and shorter calls

The long-column constraint follows by expanding the squared-distance interpolation. For the oriented end, $2r(d(q,p_r)-r-e)$ is at most $(1-r/M)D^2+(r/M)e^2-(d(q,p_r)-r)^2\le D^2$. In the limiting diagram $F(s)^2-s^2$ is convex by curvature and midpoint concave by the four-point inequality. A positive transverse separation gives a square. Zero identifications permit rational witnesses for the successful open coordinate test.

The force estimate at $s=1$ uses small core discrepancy even when triggered solely by the mean data proposal. A passing chain gives $W^{-4}/(32nN)$ or more after the factor $s/2$. This eventually exceeds twice the per-chain padding. The signs agree throughout a chain. During a probe installation the held half has to remain unchanged. The local derivative bound integrated over the restoration interval is $F_s(z)/2-P_{\rm new}-\xi$. Ceiling losses of the cumulative bit counts tend uniformly to zero. A single global and a single local cap suffice, even though catalyst subtractions may make the committed cost negative.

The total occupied volume bound comes from $12U$ after subtracting the interlayer bill, then doubling to $24U$ for full half-batches and allowing $\le U$ for last batches. The fixed end padding applies after all uses of a physical link are concatenated. The trace bound includes false controls after child incidences are freed. The radix packing condition $1+d(C+2)<(1+\kappa)(1-d)$ ensures one delayed word holds the pack with all keys and original indices. Growth of the padding over $O(g/l)$ passes is bounded since $l\ge(t/2)g^{1-d}$. The resulting extra volume is $O_c(Rg^{-d\kappa}\operatorname{polylog}g)=o(R)$ uniformly at $g\ge(\log h)^2$.

### GC4. Rank and the final invocation

When a rail is borrowed by several cells it has one event per borrowing cell and its owner's two independent pins. Spacing cell centers by three subtracts exactly two units from the connecting distance per new event. No previous splice is counted twice. The rank bound on each term is computed directly by contraction on one rational spectral line. The two-terminal value is $2L\log_2\rank$ and the deficit in twice log rank is $U_i/(2ML)$. The number of descriptors costs only $2V^{o(1)}=o(E)$ in twice log rank. Multiplication by controller scalars loses at most $100E$ in either precision. The further sum over $d,w$ costs at most $2(m+1+\lambda)$ in twice log rank.

For the last compression, include all $j_0$ in the one exterior sum. The $O(h)$ bits specifying $j_0$, in addition to $m+1+|\theta|$, keep the log count $o(X_*)$. All truncation decisions use only settings and graph records. The exterior maps enter through their common absolute row count. The stored rules and layout have size at most $s h^{c_2}+V^{o(1)}=o(D)$, since $e/Q_0\le s h^{.05}$ and $c>c_2+2\epsilon$. Programs generate individual plans as needed. The separate trace guesses $(d,\theta)$ independently of its requesting selector. Writing checks of the read-only input $u$ never executes this guessed trace. The equality $Z(u)=I+F(u)$ therefore holds for the chosen code. Row expansion at the end uses at most $r$ rows from $C$ and gives divisibility by $2^{20E(2^E-r)-Br}$, while the row sums give an absolute upper bound $2^{2^E}$ on a nonzero determinant.

## Bounded diagnostic checks

The mathematical arguments above are independent of the following finite tests. All runs used local data. There was no remote access and no edit to an existing paper.

* The existing crossing.py, run with CPython using -B -X utf8, checked 7,524 integral matrix entries. Reversing the second sign failed on 4,979. Its independent mode computation, bounds and replay instructions are in erh/crossing.md.
* I enumerated all six-site slots on the directed circulant of order $2d+1$ with outgoing steps $1,\ldots,d$, assigning a distinct color to each vertex. For $(d,J)=(1,32),(2,64),(4,256)$, all $576$, $30\,720$, $14\,155\,776$ thin-ended occurrences respectively satisfy both tag exclusions. Per-position counts in the roles $A,B,D^*_{\rm first},D^*_{\rm second}$ are respectively $6,96,6144$ in these three instances, the same in all four roles. Forcing every offset to zero gives $384$, $10\,240$, $2\,359\,296$ occurrences with a collision in at least one layout. To reproduce the translations, start with $x=113$ and update $x\gets1664525x+1013904223\bmod 2^{32}$ before each draw. In increasing vertex and step order take successive residues modulo $2^{2d+1},d,J$ for the three displacement fields. Take the least permitted offset at each vertex. Enumerate every tag, bit vector and slot with remaining lane index zero.
* I checked the short-sort lifting argument at $(k,u)=(2,16),(4,32)$ for every possible vector of counts of zeroes in the $k$ sorted binary columns of height $u$. Concatenate the columns and deal cyclically, sort columns again, read in rows, sort aligned blocks and then shifted blocks. All $289$ and $1\,185\,921$ cases passed. The largest uncertain windows were $4,16$ respectively. Skipping the shifted pass failed on $8$ and $283\,824$ cases.

These checks do not execute a full compression or the self-referential controller at its asymptotic sizes. The proof is an informal arithmetic reduction. No proof-assistant certificate or independent TeX build is claimed here.
