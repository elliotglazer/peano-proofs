# Strict comparison, simulation and height

I compared the proof in `work/isigma1` with `work/erh/erh.tex`, chiefly PA lines 3225–3530, 4387–4906 and 5519–5578. I checked the uses of the conclusions at `plane.tex` 30–118 and `adelic.tex` 251–267. This review assumes the stated curvature and width theorem, finite barycenters, and the number field tables with the logarithmic box lemma. Existence of a homogeneous plane for every admitted list is a separate premise of the elimination theorem. This review does not settle that theorem's combinatorial proof, the adelic extension to all fields, or ERH.

## Verdict

I found no circular precision or block bound in the three-stage construction. A reading of Corollary `c:proper` as descending **blocked** simulations would go beyond its proof by whole-party expansion. The subsequent wire argument uses only the unblocked form. The replacement `cross-descent.tex` gives the stronger form. The other passages below make explicit the checks I used for nonstandard input sizes. They fit the indicated draft without changing the paper's external hypotheses.

## Integration

Each file in the right column has prefix `cross-` and suffix `.tex`. Ranges are original one-based lines inclusive. Apply replacements in descending order for each file. The two fractions passages go together, and the tail uses the stated change of units in the copies passage.

| File | Lines | Passage | Reason |
|---|---:|---|---|
| order | 64–90 | fractions | Algebra on strings witnessed by ordinary restrictions |
| order | 149–159 | catalyst | Explicit clearing factor and common summand |
| order | 298–305 | insert | Bounds and scheduling for arbitrarily many old sites |
| simulation | 81–99 | errors | Different inner partitions and answers in an outer sum |
| simulation | 138–150 | representatives | Corrections for sums and cancellation need no recursive corrections |
| simulation | 159–203 | groups | Local word control and deletion on whole blocks |
| simulation | 205–230 | copies | Exact divisibility, remainder, rate and seed bounds |
| simulation | 260–263 | eval | One numerical checker, table evaluation and prefix traces |
| simulation | 336–351 | descent | Preserve blocking by grouping before taking coordinates |
| square | 118–128 | square | Finite support inequality in place of directional derivatives |
| trace | 42–45 | admission | Number witnesses for arbitrary earlier prefixes |
| trace | 155–156 | threshold | Two numerical inequalities for a single grid size |
| trace | 257–287 | trace | One finite list before any child response, with all compatible maps and multiplicities |
| trace | 455–466 | tail | Second change of units with explicit slack |
| trace | 507–525 | cover | Empty case and choice of one tile before varying the dominated diagram |
| trace | 605–659 | height | Uniform thresholds and coincident sites |

## Checks of the argument

1. The fraction algebra uses ordinary mutual restriction even if the extra order is inconsistent. Excluding $z$ from its witnessed cone excludes $-1$ from the enlarged cone by the computable bounds. Rational elimination of any inconsistent finite linear system returns the prohibited combination. No quotient set or decision of equivalence is needed. In the finite near-maximum argument include $s,h,sh$ together. The variance bound controls the deviation of each normalized summand from $\ell$ by $(1+r_s)\sqrt\eta$. Substitution of $\ell_v(sh)=\ell_v(s)\ell_u(h)$ gives exactly the displayed error. Empty spectral diagrams are permitted in strict searches. The integer order is inferred only after simulating the list.

2. Insertion uses products on the full old list and a fixed pairing functional on the new party. An ordinary supply word can use the smaller wire dimension after pulling back this functional. This also works in each simulation block with all old parties observing its local copy labels. Width zero and collapsed sites need only zero values. On fixed named midpoint triples all price inequalities for all arrays form a single $\Pi^0_1$ condition in the table, including stationary exterior legs in later applications. The rounded level estimate and both improved corners in the present `order.tex` agree with PA. The restriction to sums supported on the stated sites is needed and is present.

3. The scalar interval is independent of the actual matrix bound. Combining first into blocks of size at least $D$ makes the signed plane count $(O(D))^{an/D}$, then the low cutoff prices only the normalized entry bound of the source. For transitivity the sum of the absolute row sums of the outer terms obeys the same estimate as the norm bound on their sum, even with different answers inside each. All powers of odd denominators arising in a restriction are rounded before composition. Counts in addition are local branch counts per group, so the branch-word maps do not communicate across groups. The new unit length $k$ is chosen before the seed size. At most $kb(b+1)/2$ copies remain after batching.

4. A first-stage trace may reference a smaller index with a much larger tensor or much higher precision. Its decreasing parameter is the maximum remaining pair index. Structural depth only organizes a finite derivation expansion inside each such round. All requested powers of earlier comparisons are found by finite proof search, including when the earlier diagram is empty. Precomputation at stage two works for arbitrary positive child bounds. At stage three, with one common finite upper copy count $m$, all normal witness searches in the test $A_v(m)$ have a bound, including the coordinates of the high error by the inverse embedding matrix. $A_v(m)$ therefore allows the first witness on each requested partition. Several uses of one child can depend on earlier answers. The postorder induction asserts only truth of these finite tests. It never asserts existence of valid simulations at every sufficiently large power for all nodes in a prefix.

5. The square constants in `e:der`, `e:osc` and `e:micro` check by the overlap area, the squared interpolation inequality and a pointwise positive-excess estimate. In the lower grid argument the distance to the segment at parameter $t$ has square at most $t(1-t)(2d_{\rm ends}z+z^2)$. Each orientation costs at most twice the all-line mean. A common translation of all the sites gives a single step-cell weight at most $J^{-2}$ before the prefactor. In the upper estimate the contraction is undone by dividing prices and distances by $r$. The finite certificate's majorants control both neighborhoods, the width after shortcutting, and the expectation over a single shifted grid. The anchors and the mesh may be chosen after the other tolerances.

6. In the trace rule a strict ordinary comparison for one product of closures uses $p(C)$ plus a grid cost. Outside the open set one contracts hidden legs before applying retained matrices, leaving the factor $C$ and the attachment dimensions. The list of closures is finite after $d$ has been fixed, before any copy count or actual response. It retains distinct weights on equal arrays. Monoid decomposition permutes positions only within bounded unions when applying the restrictions. The number of parties and the size of the finite list enter the constants, without changing the rate.

7. In the lifting proof $C_1$ is independent of $d,\theta,\delta',B'$ once the previous simulation data have been bounded. First choose $\theta,\delta'$, then $B'$, then the extension degree, then $d$. The selected-lift truncation estimate uses an error $e^{-B'l}$ on each differing chunk. At another lift, independence is across positions of every lifted matrix. For each fixed term and output, a differing column gives a centered factor. Cross terms between expanded terms are paid by the count squared. Thus no independence across embeddings is used. The finite probability search tests algebraic values. The trace is unnormalized. At the infinite places its sign gives $P=(U-V)+(V-A_v)$ to the stated error. At finite places the Chinese remainder exponents pay for $D_0^n$ and the absolute ramification index, so $U-V$ remains integral outside the chosen places and divisible by $2^{hn}$ globally. Rounding is applied only to the second summand. The signed expansions, types, basis choices and restrictions together cost $O(2^{5\epsilon n})$ terms.

8. Elimination at level $r$ uses a homogeneous diagram below an arbitrary dominated diagram, obtained by simultaneous shrinking of finite demands. The finite upper tests use just rational numbers certified to exceed values at the temporary plane. Rechecking emptiness with these numbers removes that plane as a parameter. The finite subcover may add many rules all pointing to the same old prefix. For levels $r_j=(j-1)/32$ through $M_f$, the induction asserts existence of the resulting numerical records and one empty level. No selection of planes by induction is involved. The height contradiction needs only the three inequalities on $m$ displayed in the replacement, all fixed before any decomposition.

## Reproduction

I checked the joint insertion of all fragments in the original sections with a single offline Tectonic TeX pass, including `logic`, `number` and `metric`. There were no duplicate labels, TeX errors or overfull warnings. References to omitted sections were unresolved and the environment emitted its Fontconfig configuration warning. The temporary source was removed. As an additional arithmetic check I enumerated all nonnegative-weight triples of multiplicities $0,\ldots,10$ at weights $-3,\ldots,3$ and verified the remainder box after greedy matching and rounding in all 235,283 cases. The proof of the general fact is in `cross-trace.tex`.

The checked SHA-256 digests are

| File | SHA-256 |
|---|---|
| logic.tex | `518421C1064282E0A1D419C3D093F4D13EA42DA25769F3F72E2F9BE0B71F136E` |
| order.tex | `8C87CF9D86BF7724741333C231E66AD8B5A05558A49E4B9AB0CE63151730AABD` |
| simulation.tex | `B9553B4216D62F96FAC6280C7E4B56B16C82A87A39D5BAFC8633E3D1A9D5FDEF` |
| square.tex | `AE4AEF8B4BFAC54CA573E572955F44AFA16FDA64965ACA4C04A396656D1C3233` |
| trace.tex | `BE39F6439F8F8C5E02C64D6B853A3B364F3506A9053BC1E214AC69CF5597B8D9` |
| ../erh/erh.tex | `1ADBEE0ADE9391FF1DCEC426E2300DB77E37751B11FF02FC1F772C794ADCD6CD` |
