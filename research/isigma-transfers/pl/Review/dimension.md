# Uniform induction and lengths of bistellar traces from finite PL identifications

19 December 2026

## Statement and scope

The numerical ranks of the constructions in [H](../H.tex) can be variable even in a nonstandard model of $I\Sigma_1$. In particular the chart and flag operations, two uses of the collar construction, stellar equivalence and the conversion of a **supplied** rational PL identification on a closed manifold to a trace admit primitive recursive procedures, with correctness provable by the indicated restricted induction. This checks the dimension dependence in H01–04 and H07–08 of the [component record](../H-record.md). There is no outstanding induction gap at these applications.

Sections 3–6 below give an optional strengthening. A bound for the number of trace steps, including relabellings, needs only the dimension and certain vertex counts of the supplied data. Its proof uses the link restriction of a stellar path suggested in the development of H. I verify that restriction, treat the initial manifold and give a bound by weakly decreasing sequences of suffix lengths. The main proof of H can instead use the chart construction at each request, with the two successive passes in §1 below. Neither argument bounds the size of the initial PL identification in terms of the bare complex. This note does not assume a solution of any sphere recognition problem.

Reading copies and SHA-256 values are as follows.

| Text | Applications | Digest |
| --- | --- | --- |
| [H.tex](../H.tex) | 1–209, 212–345, 525–691, 1594–1717 | `1bf326e1ad83300edc0595356bd0b72f514a8323b762da3095700836898d46df` |
| [high.tex](../high.tex) | Introduction, uniform statement and `PL:witness` application | `4bf00a8eb00e79caf32e53024655e6309b3408ae63eeb443bd714487adf7e916` |
| [H-notes.md](../H-notes.md) | Earlier objection to nesting and unrestricted rank induction | `55b8a9885478ea10e60debaecb445b1caeca4c68791db7ea4998a3fb5952bed2` |
| [PL spheres §1](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L158-L246) and [§2](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L259-L419) | Exact discrete tests and interchange of exchanges | `0f1edee9489e4cbb4ab3deb35902567e793f4118b4d8db639c57415195ce1090` |
| [PL four §3](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L475-L883) and [stellar argument](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L951-L1085) | Affine cells, link models, marked products, height events | `73717fffe1804ad89d16212d8a245fcab9a5a37400b8c259a1a33867fd35ac6e` |

Compare the [earlier uniformity analysis](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high-uniform/moves.md) and the local incidence checks in [the common calculus](common-calculus.md). The counts below are mathematical estimates. No empirical run is used.

## 1. Numerical bounds for the two passes

[H 34–77](../H.tex#L34-L77) operates on the descendants of **one** checked input. An induction on the assertion that every input of smaller dimension has a solution would introduce unrestricted universal quantification before the existential witness. This matters in reading the rank step of PL spheres §2. Even an effective solver for each fixed dimension would not by itself give the required uniformity. Another potential problem would be to run a lower-rank solver on an input depending on the answer of a previous call at that lower rank. Iterating successively new lower-rank functions a variable number of times can leave primitive recursion.

Here is a sufficient numerical version for these applications. Each of the two passes has a fixed program for one row, including all checks and changes to the stored data. The first program appends the next row with its offsets using only the prepared data. The second reads those data, splits a row of answers according to the offsets and appends the checked parent answers. Both use bounded loops with primitive recursive entry bounds. Later iterations of such a loop can change the entire state. The row procedures themselves do not invoke a solver still being defined.

To see an explicit time bound, count primitive register operations and bound simultaneously the time spent and all current register values. Use positive state bounds $x\ge2$, nested pairs with pairing at most $(a+b+1)^2+1$ and bounded decoding. Basic numerical instructions, a pair push or bounded inversion admit, for example, the common enlarged bound $A(x)=2^{(x+4)^4}$ on registers and accumulated time in a fixed register implementation with addition and multiplication. List scans, arithmetic on signed rational pairs and table operations can be expanded into bounded loops of these operations. Extend all routines by a fixed failure value for malformed inputs. Compose bounds in order and take maxima at branches, using increasing majorants greater than or equal to the identity. For a counted loop evaluate its entry bound first and store it. If $x$ now bounds that count and the state, and $C$ bounds the body, allow
$$
 (A\circ C\circ A)^{[x+2]}(x+2),
$$
where the superscript denotes numerical iteration and the outer instructions allow for counters and tests. Fixed additional instructions can always be included in the body or in the surrounding composition. This construction is on the fixed syntax of the programs. No interpreter for arbitrary primitive recursive expressions is involved.

Write $P,R$ for the resulting bounds on the preparation and return programs for **whole rows**, increasing them to include the storage and final projection. From initial rank $a$ and state bound $x$ one may take
$$
 R^{[a+1]}\bigl(P^{[a+1]}(x)\bigr).
$$
Each numerical iteration is a single primitive recursion on a count. The programs may pad empty rows. At row $i\le a$ every remaining rank is at most $a-i$, and row $a+1$ is empty. The test for this assertion scans an actual stored row. Correctness of a row follows by storing the checked prefix of its work, and correctness of a pass by storing its checked rows. Primitive recursive tests have existential records for either value by the list induction in H. All these inductions can therefore use $\Sigma_1$ formulas. The displayed time bound uses the extra facts about the programs verified below, beyond the abstract hypotheses of `H:rows`.

## 2. Charts, flags and the order of the two geometric constructions

**Affine and fan data.** In [H 94–210](../H.tex#L94-L210) take $h$ affine forms in $a$ coordinates. There are at most $3^h$ sign tables. In a fixed one, count $h_0$ inequalities after expanding equalities in both directions. Fourier elimination has $h_{i+1}\le h_i^2+h_i$, hence $h_i+1\le(h_0+1)^{2^i}$. With integer rows cleared separately at entry, cross multiplication and addition need at most $2b_i+1$ magnitude bits after a step from coefficients of at most $b_i$ bits. Opposite bounds use the disjunction of their strictness flags. Back substitution uses exactly the saved rows, choosing a midpoint, a forced permitted endpoint, a point one unit past the single limiting side, or zero if unconstrained. This covers lower-dimensional cells as well.

For a bounded closed cell one can enumerate active subsets and solve the spanning systems. A nonvertex can alternatively be split along a kernel direction into two endpoints, each with a strictly larger active rank. There are at most $a$ generations and $2^a$ leaves. For distances truncate at one as in H and eliminate the other point in a bounded product. On each remaining linearity piece maxima and minima reduce to the same vertex list operation after cutting by comparisons. For a finite open cover, positivity of the maximum clearance at each point follows from coverage and closedness of the bad sets. The finite minimum on these pieces gives a rational mesh bound. On the common product cuts for the Lipschitz estimate, $t\le Cs$ at vertices also holds when $s=0$, since the formulas agree there. Thus the same $C$ works everywhere by convex combination, including across distinct pieces. Reciprocal clearances used for grids are computed integers after rounding up. No open-ended search for a sufficiently fine subdivision is required.

For intersections, products and prescribed maps use one face table of the common cut and cone in increasing dimension. In the reverse chart-to-link direction choose a full-dimensional piece in the face in question. Active inequalities give the tangent cones. Quotient by the common tangent space of that piece using a basis chosen by minors. The forward and inverse piece maps agree on that space and induce mutually inverse piece maps on the quotient. Intersect their fans with the section fans on both sides and use one interior ray per nonzero face for the flag subdivision. Match the two section points of each ray and extend **affinely on the subdivided sections**. Radial normalization itself need not be affine. The boundary equator is retained in the half-space case. Zero transverse dimension gives the empty link, and transverse dimension one gives two points in the full case and a point in the half case. These are bounded face and matrix operations. The adjacency argument uses decreasing face dimensions on a single table, or transitive closure on its facets.

A move carries a common star on its two sides. Intersecting matched subdivisions at the intermediate complex, flag triangulating and pulling the subdivision back along the two simplicial maps composes the identifications. Repeat along the **given** trace length. In particular the vertex link certificates at H 17 are already supplied and yield chart models before `H:moves` is used. No recursive standardization of an uncertified link is needed.

**Marked remainder.** In [H 212–317](../H.tex#L212-L317) prepare the marked triangulation once, with $V$ vertices and $S,T,E$ subcomplexes. Its face table has at most $2^V$ entries. Flag tables of its first and second subdivisions have at most $2^{2^V}$ and $2^{2^{2^V}}$ entries respectively, since a flag is determined by its set of entries. The mixed-height cut and the coning of its prescribed boundary proceed in ascending dimension on this table. In `H:blocks`, splitting a flag at $\sigma<\tau$ leaves exactly the lower chain, the chain strictly between these entries and the upper chain. The two product descriptions coincide because the remaining order triangulation on each product uses the merged lists of cumulative coordinates. Splitting at further entries gives the same restrictions. Thus a later normal extension leaves the lower factor $D_\sigma$ unchanged.

At ambient dimension $n$ the first lower request for a nonempty $\sigma\in S$ has ambient
$D=\operatorname{lk}_K\sigma$ of dimension $n-|\sigma|$ and patch $P=\operatorname{lk}_S\sigma$. On the rim the second has ambient $Z=\operatorname{lk}_T\sigma$ of dimension $n-1-|\sigma|$ and patch $\partial P$. These are links of the original marked complexes with the models supplied by the hypotheses and the transverse calculation. Nested links are links at unions of the original faces. Keep the flags for the maps as additional data, without changing the underlying complexes for this descent. Hence there are at most $b=2(2^V-1)$ children per node and at most $\sum_{j=0}^n b^j$ requests. Rank zero has empty boundary.

Only on return, in decreasing face dimension, use the already prescribed product on $N_D(P)$ and its restriction on $N_Z(\partial P)$. Fill $R_Z(\partial P)$ and then $\operatorname{cone} Z$ when present, next $R_D(P)$ and then $\operatorname{cone}D$. In each extension the **ball models** are available from independent input or child data. Conjugate the actual boundary map into those models and cone. The particular boundary map depends on the partial product, but the request for the models did not. At a facet the normal map is an interval, and zero-dimensional $Z$ gives a point with empty side and an interval as cone. The final product absorption only changes the collar parameter, also at the rim.

**Exterior.** [H 319–337](../H.tex#L319-L337) next uses a separate pass. At a boundary face ask for the complement of its supplied ball link in the ambient sphere link. These are again links of marked faces, with at most $2^V-1$ children per node and depth at most $n$. The other point of a zero-sphere is the initial ball. At interior faces the supplied link fills the ambient link by ridge adjacency, with the zero-dimensional check made separately. On return extend the common boundary to match hemispheres. When a ball in a modelled sphere is given, the tiny simplex is chosen within a common full-dimensional linearity region, using the rational margins above. Its shell is absorbed by the **completed** marked collar procedure. Even a new larger triangulation at this point is an ordinary argument to an already bounded program. The marked collar procedure has no converse call to the exterior procedure. This order of construction rules out a hidden recursion between the two passes.

## 3. A bound on stellar paths

Use a parameter $s\ge2$ bounding $d+2$, the vertex counts of **both ambient complexes and both matched subdivisions** of the supplied identification, and the counts in each of the finite source link models if they are needed. Each model includes its ambient link and simplex boundary and the two matching subdivisions. For a target which is itself a simplex boundary the extra link data will be unnecessary. After an initial computation of charts from other certificates take the counts of the actual resulting models. Let
$$
 p=(s+1)2^s,\qquad v=s^{2^p},\qquad c=2^s3^p,\qquad
 f(s)=4\bigl(v+2c\,2^v\bigr)+3.
$$
I claim that $f(s)$ bounds a stellar path from the identification, counting single-vertex replacements as relabellings. This estimate excludes the cost of rational arithmetic and counts actual stellar operations and relabellings. In particular it is independent of the heights of rational coordinates.

Consider [H 525–606](../H.tex#L525-L606) for one geometric subdivision $L$ of $K$. In the standard coordinate realization with $N\le s$ coordinates, an $r$-simplex of $L$ needs $N-r$ affine span equations and $r+1$ affine extensions of barycentric coordinates. Thus there are at most $p$ planes. Constant forms need no cuts. Every relatively open cell is determined by the smallest old carrier and the list of signs, since that intersection is convex. There are at most $c$ cells, including the lower-dimensional ones. The signs record membership in every simplex of $L$.

Start separately from $K$ and $L$. During one plane cut every new edge is incident with the vertex just introduced on the plane. Thus no new edge strictly crosses that plane, and it suffices to split the edges on the entry list. With $w$ vertices at entry there will be at most $w+\binom w2\le w^2$ at exit. Consequently each side has at most $v$ vertices after all planes, and made at most $v$ edge splits. Cuts already made persist under subdivision.

For regularity, a full simplex missing the edge has positive interpolation slack at the split point, inferred at one or both old endpoints. The new halves have positive slack at their omitted endpoints for every positive decrease in the new height. Preserve all other strict inequalities by choosing below the minimum of the finitely many positive bounds from their slopes. The restriction to a cell uses a containing full simplex for each maximal restricted face as in H. Generic choices also have bounded calculation lengths. Perturb away from one dependence hyperplane per dependent old subset, preserving the strict inequalities. For the common interior point in a cell avoid proper affine spans of old subsets and coincidences of distinct full interpolants within either side. Each proper span can be put in a rational hyperplane by elimination. In $q>0$ coordinates with $M$ forbidden hyperplanes, among $(q-1)M+1$ integer parameters there is a direction $(1,t,\ldots,t^{q-1})$ not parallel to any of them, by the polynomial root bound. Take $M+1$ distinct rational steps on a short segment in that direction inside the permitted open set. At least one is good. In dimension zero there is no descent of heights.

While processing cells in decreasing dimension the vertices in the cell now considered are still among the original cut vertices. Earlier changes have preserved its entire triangulation. Cones already made contribute only the join of chains of strict cofaces. For this cell list **all** full affinely independent old subsets, including those not currently simplices, and sort their interpolation heights at the chosen $v_D$. There are at most $2^v$ candidates. A change uses $v_D$ and a full old subset by genericity. The old dependence tests exclude events consisting solely of old points. The proper-span exclusions force all coefficients of the circuit at an event to be nonzero. The supporting inequalities decide which candidates are actual changes. No new candidate list needs to be generated after a change.

In particular the two convex combinations on the sign sets meet in the interior of the cell, since one uses $v_D$ with positive weight. Their common point lies in the relative interior of each sign simplex and, by averaging, in the interior of the circuit hull. The local star test and absence on the other side therefore apply. The exterior carries the same extra coface join. The two stellar operations through the common subdivision implement one change, with a relabelling in place of a singleton starring. Temporary vertices of this pair are absent at the end of the pair except for the prescribed appearing vertices. At completion all full lower faces use $v_D$, so the result is the cone on the unchanged boundary. This also verifies the count of old vertices used at the next cell.

Each side of one geometric subdivision has therefore used at most $v+2c\,2^v$ operations. Two sides and one final flag relabelling implement the subdivision. The initial PL identification uses two such subdivisions and a matched relabelling between them. This proves the bound $f(s)$. The loops above, with the rational calculations of §2, also give a primitive recursive bound in the **full codes** for constructing the path.

## 4. Restricting a stellar path to links

Here is a way to avoid estimating the sizes of successive transverse charts. A stellar path of length $\ell$ from $L$ to a join of simplex boundaries gives, for every face $F$ of $L$, a stellar path of length at most $\ell$ from $\operatorname{lk}_L F$ to a join of simplex boundaries. The empty join is allowed. The same argument along any path ends at a join of some boundary factors with a link in the last complex.

Maintain an active face $F$ in the current complex $J$ and a product under join $S$ of already retained simplex boundaries. The current link-path complex is
$$
 S*\operatorname{lk}_J F.
$$
Initially $S$ is the join identity. Vertex names can be copied disjointly, retaining the original link labels at entry. Treat a star of $A$ by a fresh $u$ as replacing $A*W$ by $u*\partial A*W$, where $W$ is the link of $A$ in the coarser complex.

* In the forward direction, if $A\subseteq F$, choose $a\in A$ and replace $F$ by $(F\setminus\{a\})\cup\{u\}$. Both links are $\operatorname{lk}_W(F\setminus A)$. No step is needed.
* Otherwise the active face survives. If $F\cup A$ is absent in the coarser complex, nothing changes on the link. If present, the link changes by starring $A\setminus F$. Indeed the cofaces of $F$ that contained all of $A$ give exactly the star at $A\setminus F$ in the link. After subdivision the restriction of $\partial A$ there is $\partial(A\setminus F)$. This costs at most one step after joining with $S$.
* In the inverse direction with $u\notin F$, the face in the finer complex cannot contain $A$. It survives in the coarser complex. Reverse the preceding restriction.
* For an inverse step with $u\in F$, put $F'=(F\setminus\{u\})\cup A$ in the coarser complex. The incoming link in the finer complex is precisely
$$
 \partial(A\setminus F)*\operatorname{lk}_{J_{\rm coarse}} F'.
$$
Indeed $F\cap A$ is a proper face of $A$, and the remaining entries of $F\setminus\{u\}$ are in $W$. Retain the first factor in $S$ and use $F'$ as the active face. No stellar step is needed.
* A relabelling restricts to a relabelling, carried along on the active face. The names of retained factors can be kept fixed by giving disjoint names to future active vertices when they enter. Formally one keeps a table from current link vertices to their output names. Unchanged vertices keep their names, and a retained factor uses exactly its names at the instant of retention. Names for new vertices avoid the whole current output. Thus no additional relabelling is charged for bookkeeping.

In the last complex a link in a join $\mathop{\ast}_{i}\partial D_i$ equals $\mathop{\ast}_{i}\partial(D_i\setminus F)$, with each singleton remaining set contributing the join identity $\{\varnothing\}$. This proves the assertion by a loop on the supplied path. In particular the proof applies to a suffix beginning at an intermediate triangulation with its current names.

For a top-level star or inverse star use the link of its starred face in the **coarser** endpoint. If the target of the top path is a simplex boundary, restrict the remaining forward suffix from that endpoint. This gives a link path of length at most $f(s)$. In a general closed manifold reverse the prefix from that endpoint to the original source, restrict it as just proved and append the source link's stellar path from its given model, carrying the retained factors along. An initially nonempty active face remains nonempty in these rules, so the needed source link is among the given models. Allow length
$$
 \ell_*=2f(s)\quad\text{in general},\qquad
 \ell_*=f(s)\quad\text{for a simplex boundary target}.
$$
The use of a join as terminal object agrees with [H 625–646](../H.tex#L625-L646), which absorbs all its factors. This optional version can store a stellar path to a join as the residual sphere certificate. A join of simplex boundaries has the chart model by H 154–165, and the common stars give an identification back along the path if an actual chart is also needed.

## 5. Counting requests and ordinary exchanges

In [H 608–691](../H.tex#L608-L691) a request has exact link $\partial B*S*L$ at $A$ and $B$ is globally missing. Its opposite endpoint is prescribed by exchanging $A$ against $B$ in this star. Here $S$ is a join of simplex boundaries and $L$ is a modelled $m$-sphere. Rank is $m+1$, including rank zero for the join identity. For a top-level starring $B$ is a fresh singleton and $m=d-|A|$, so the initial rank is at most $d$.

Read the fixed path of length $\ell$ on $L$ in order. Relabellings within this path can be propagated as names for the remaining abstract steps. No global relabelling is needed for such an instruction. A nontrivial stellar step exchanges $C$ against $D$ in $L$ with $\operatorname{lk}_L C=\partial D*T$. For a facet $F_D$ of $\partial D$ the residual link is
$$
 T=\operatorname{lk}_L(C\cup F_D),\qquad
 \dim T=m-|C|-|D|+1<m.
$$
Here $F_D$ is empty for singleton $D$. When $D$ is globally missing, form two lower requests exchanging $A\cup C$ or $B\cup C$ against $D$ on the respective sides. The extra boundary factors are $\partial B$ and $\partial A$. Their links are exact by taking links inside the two prescribed stars. The equality in H 660–663 follows by expanding the two parts of the boundary of each union. In particular the first outside exchange introduces no $B$, and the original exchange introduces no $D$, since $D$ was absent in $L$. The next two endpoints are therefore known using the face rules alone.

If a proposed singleton is occupied, give it a new name. If a nonsingleton $D$ occurs elsewhere, its proper subsets lie in $L$ by the link test. Take $u\in D$ and make the two preliminary requests at $A\cup\{u\}$ and $B\cup\{u\}$ against the same fresh vertex. Their residual link is $\operatorname{lk}_L u$, of dimension $m-1$. The resulting residual sphere has only renamed $u$. The new $D$ is globally missing, since its new vertex is fresh outside the replacement and $D\setminus\{u\}$ was absent in $\operatorname{lk}_L u$. Any additional part of the replacement coming from $\partial A$ or $\partial B$ cannot supply these other vertices of $D$. The intended step can now be processed **immediately**. There are at most four children for this step, and no same-rank restart.

Every child generated at position $i$ has a preparation path of length at most $\ell-i+1$. Restrict the suffix *including* the current step to $C\cup F_D$ or to $u$, using §4. In the occupied case relabel that suffix for the main two requests. No transformed preceding portion is needed. The faces determining the restrictions belong to the current residual complex, independently of any returned trace.

For a root with path length at most $\ell_*$, the number of nodes at depth $j$ is at most
$$
 4^j\binom{\ell_*+j-1}{j}.
$$
Indeed record for each edge of the route the positive suffix length at the generating position and one of four child slots. The lengths are weakly decreasing and the record determines the route from the prepared root. Reversing the list of lengths and adding $0,1,\ldots,j-1$ gives a strictly increasing $j$-subset of $1,\ldots,\ell_*+j-1$. This injection works on coded rows by bounded induction. One can also use $(4\ell_*)^j$ without the subset count. At depth zero count the root once, including the case of a path of length zero. Depth is at most $d$ by the strict rank drop.

Every node contributes a single terminal join sweep, including nodes with no children. After absorbing the terminal join write the accumulated factors as $\partial D_h$. On the first side the facets in the sweep are indexed by the omitted vertex of $B$ and one omitted vertex per $D_h$. On the second side use $A$ instead of $B$. At a tuple with earlier entries forming the set $R$ of H 634, every previously processed facet misses a member of $R$. No later facet contains $F\setminus R$, which still contains the centre of the star. Thus the exposed-ridge invariant yields exactly one legal ordinary exchange per tuple, including the empty prefix. The common starring and reversal have total length
$$
 (|A|+|B|)\prod_h |D_h|\ \le\ 2^{d+1}.
$$
Indeed $|A|+|B|+\sum_h(|D_h|-1)=d+2$ and $t\le2^{t-1}$ for positive integers $t$. A singleton factor contributes one. With no extra factors the same count holds. A vertex relabelling can also be performed as one step under the trace convention.

Each child trace is used once, on the first side in order or on the second in reverse order with each trace reversed. Ordinary exchanges are reversible since all cofaces of the newly inserted simplex are exactly the replacement, and the removed simplex is now missing. Intermediate names can be made fresh off the prescribed endpoints by one consistent injection, without inserting any steps. No returned trace changes the next child request.

## 6. Optional bound and interface to the uniform assertion

Combining the preceding estimates gives the following bound for one trace between the original endpoints, with $s,f(s),\ell_*$ as in §§3–4.
$$
 \boxed{\displaystyle
 L(s,d)=f(s)\left(1+2^{d+1}
     \sum_{j=0}^{d}4^j\binom{\ell_*+j-1}{j}\right).}
$$
The first term allows all top-level relabellings. The second allows up to $f(s)$ roots. As a check, if $d=0$ no child at positive depth is charged, and each singleton-to-singleton exchange has the two-step sweep available. For the empty link the residual has rank zero and no descendants. For a path consisting only of relabellings the excess allowance is harmless. This is a sufficient upper bound for a constructed trace. Arbitrary traces in the input convention can be lengthened.

There is a second way to obtain a primitive recursive generator once the existence estimate is proved. Every ordinary move increases the vertex count by at most one. With $L=L(s,d)$, there are at most $(L+1)(s+L)$ names occurring in all intermediate states together. Keep both endpoint name sets fixed and inject all other names into that many consecutive integers above the largest endpoint label. This preserves all equality, disjointness, global absence, links and bijection tests including the terminal labels. A bounded search can now use the endpoint and fresh alphabet, enumerate complexes by subsets of the power set of that alphabet, moves by masks and bijections by finite tables, and all state and instruction lists through length $L$. Use the first successful tested list or a default on failure. The enumerations and conversion back to nested-pair codes are primitive recursive in the supplied data. This gives a generator even if the initial numerical labels are very large. The direct two-pass construction also produces a trace without such a search. No assertion of efficient complexity is intended.

For the application at [H 1594–1640](../H.tex#L1594-L1640) the puncture, relative product and capping supply the PL identification on the original marked complex with a simplex boundary. The conversion then needs no lower-dimensional sphere decision. In [H 1641–1717](../H.tex#L1641-L1717) the marked filling is an input to the converse implication in dimension five. When link traces for the double are needed, the link models are on hand, so the same conversion works even for the four-dimensional links. No filling for an arbitrary certified five-complex is inferred in this step.

For the master statement in [high.tex](../high.tex) the arithmetic input to `PL:witness` is a primitive recursive matrix with the antecedent moved inside. For the H branch alone one can use
$$
 \neg(d\ge6\ \land\ C_d(K,w))\ \lor\ M_d(K,r),
$$
with the three input numbers coded together. Alternatively one can extract a supplied identification as intermediate witness and then apply the converter above. The full $d\ge5$ statement also needs the separate dimension-five argument. The length estimate here has the supplied identification among its size parameters. Applying that estimate to the original input alone would require a bound on the intermediate witness. The master extraction uses the fully quantified first-order proof and retains $w$.

**Disposition.** The earlier induction concern is resolved by the two stored passes, and the geometric programs here admit explicit primitive recursive bounds on their operations. The extra restriction lemma and length estimate are optional. No change to the cited H text is required for these applications. This review does not reprove the relative product, the separate filling construction or the general metatheorem of extraction.
