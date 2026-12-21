# Audit of the ordered model and induced intervals

New proofs (`teams/09/protected.tex`) · [Working notes](protected-notes.md) · Author verification (`teams/09/protected-review.md`)

Reviewed `working/blocks.tex` through the matrix example and the later reference application, and `working/invariant.tex` through the substitution theorem. **Carry the frame dimension condition from the proof into the statement of iv:substitute.** The conclusion can fail without it, even for exact rational orthogonal labels. The angular application already gives that bound. I found no other failure of a displayed inequality or model inference in the stated constructions with their numerical input conventions. The qualifications below matter at a new source.

## The ordered model

### Finite rectangle and separation, lines 68–204

For arity $r+1$, the product of the successive numbers of possible color tuples really is bounded by $c^{\binom ur}$ because each completed $r$-set is first tested only once. The spare last entry exists by the reserve of one in $u+1$. At $r=0$ the unique prefix must be tested before choosing the $u$ entries. The printed argument does this. The uniform induction on the one-arity statement only uses colorings on an initial segment of the displayed length, so there is a primitive recursive bound on their codes. The successive-arity proof must use that one-arity conclusion at varying target sizes, which the text allows.

In the rectangular bound, later tuple lengths in the color at step $j$ are bounded by the starting cut of the test. There are at most $k+1$ numerical choices of parameter and length positions each taking at most $d_j+1$ values. The term $2^{\sum_{i<j} N_i}$ counts all earlier subsets before their thinning. Retaining just one representative of each later length is justified because later thinning already kept all earlier choices open.

For total $\Sigma_1$ functions the witnesses at each step form one coded array by bounded collection. A whole proposed run has a positive verification, since there is no need to certify failure of any search. The same justification would break down for nonstandard iteration of partial witness maxima. This distinction is also used in **b09:pcmini**.

### Compactness and cuts, lines 205–428

Each upper bound on successful existential questions uses a fixed ordinary formula on a bounded input set. Maximizing the number of successes with a witness list is a bounded maximization of a positive predicate. Maximum sizes are attained by $\mathrm I\Sigma_1$. For a nested bounded test flatten the required arguments, including the supplied cutoffs, before applying this fact to its matrix.

The simultaneous comparisons are first-order because the block entries, subsets and arities have integer codes. A finite fragment asks for an ordinary finite number of closure conditions at each cut. The bound for a later cut is chosen after the entire earlier reservoir is known, so it can exceed all the possible old thinned sequence codes. This prevents a dependence of the earlier palette on the later parameter range.

For tuple coding in the elementarity argument it is enough to include the unary function sending $a$ to the maximum tuple code of each fixed length on arguments through $a$. This avoids presupposing that a tuple code formed from cut elements is already in the cut. The version checked includes the explanation at lines 289–292. The initiality of the cut, closure for such coding, and witness conditions give $\Sigma_1$ agreement with the upper model. Failure of induction below a cut endpoint would then be failure of ordinary induction through that endpoint. For $\Pi_3$ conservation the same counterexample in the countable base is retained in the elementary extension, and the last positive witness can be pulled back into the cut. There is no need for the original base itself to be initial.

For the trace sets, a complementary pair of positive tests gives a boundedly decidable tree of provisional answers. Every bounded depth on the cut has at least one consistent assignment, by taking the correct answers on all traces visible through that depth. A path yields recursive comprehension. The collection argument uses countable saturation of the upper structure with its constants. A type asserting that one argument has no witness through each cofinal bound is finitely satisfiable exactly in the proposed failure case. The absence of an analogous relative induction argument is essential. **b09:pctraces** supplies a trace counterexample and **b09:pccut** supplies relative induction on a separately selected cut. The latter is a valid alternative for a protected numerical workload.

### Growing searches and priorities, lines 429–864

The first comparison reads the attained bin and the sentinel. The candidate $x<c$ used as an argument in the next bound need not be a parameter of the old cut. Taking the maximum over all $x<c$ in the primitive recursive majorant is sufficient. For the later eligibility comparison every actual $y<c'$ belongs to the next cut. This explains why retaining the old first choice at a later tuple is valid. The bit for each $y$ is preserved starting at that next block.

For a tree of prefix-closed finite tests the assertion of an empty level is positive because the code of a node is bounded in the level. Bounding the first empty levels and taking their maximum is legitimate on a bounded list. For an unbounded positive continuation the formula asserting absence of witnesses at a level has different complexity and the same reflection argument would fail. The distinction is stated at lines 605–610.

For **ib:window**, the weighted score difference after cancellation gives, for $j<m$ and $0<\lambda\le1/4$,

\[
 E_j(z')-E_j(z)
  \le \lambda^{m-j}
      +\frac{\lambda^{m-j}}{1-\lambda}
      +\frac{\lambda}{1-\lambda}
  \le \left(1+\frac{2}{1-\lambda}\right)\lambda
  \le4\lambda .
\]

The denominator $N\ge\lambda^{-m}$ lies in the old cut for rational $\lambda$ and $m$ there. In the unbounded convention what is needed is a positive certificate of admissibility and the score threshold together. Separate existence statements for incompatible records would give a different optimization problem. Retaining the earlier part with its score requires the same actual earlier data in the new record or the stated score comparison.

The matrix size count permits the stated $q$ matrices and $q$ additional bases in the adopted rectangular format. Extra data need their own capacity. Clearing the product of denominators and expanding determinants give the displayed elementary bounds. For local normalization, the maximal rank row minor of least valuation has inverse ratios of integral entries in the local field's valuation ring after right multiplication. The identity rows show directly that the new columns span the whole saturated lattice. This justifies prime-power reductions before subsequent finite sums and intersections. It does not identify saturation of a generic intersection with intersection of the two reductions.

### Actual earlier records and two accuracy ranges, lines 865–1709

The history calculation via least successful positive witnesses works because a proposed threshold string has at most one such history and all tentative threshold strings have a bound in the original data. A bounded quantifier depending on an unbounded witness code can exceed the original expression class. The amenability argument is enough for subsequent tests, subject to its domain bound. The large initial witness need not be recomputed at all if the unused block can be thinned again. See **b09:pcagain**, **b09:pcreuse** and **b09:pcpositive**.

The least cut generated by the early bounds and $m$ in the angular proof is countably cofinal by monotone majorants of the fixed primitive recursive functions. The inequalities $p>J$ and $m>I$ have separate uses. The $1/p$ errors can be summed over any internally coded list of length in $J$ with bounded multipliers there. The terms $1/m$ and $k(d+2)10(d+1)2^{-m}$ for $k\le m$ are small in $I$. These latter errors are averaged against probability weights. Multiplying them by an arbitrary length in $J$ would lose the conclusion.

For additivity, intersection with an individual cell need not commute with a subquotient. The product flag gives an inclusion on each grade. The discrepancy has one sign cell by cell, and the total rank estimates then bound its sum. For the Gram calculation the diagonal orthogonality error controls the norms of the individual vectors. The reversal and triangle errors control their cross products, and direct summation over the cell probabilities keeps the Gram matrices positive semidefinite. The exceptional mass stays small after normalization because reciprocal ranks on the tested words are bounded in $J$. When a normalization fails the separate unnormalized estimate is necessary. The role of the two meshes in the energy comparison can also be verified using **b09:pcenergy**.

## The interval argument

### Splitting and passage to the quotient, lines 23–337

For the successive coordinate images $Z_i$, the total rank equals $r(X\cap F)+o$ by reading the coordinate filtration of the inverse image under the sum map. The telescoping lower bound on their degree uses supermodularity twice. Passing from $X\cap F$ to $X$ costs the negative tail on $W$ evaluated at $X+F$. This is the correct sign, since $d(X\cap F)-d(F)\ge d(X)-d(X+F)$. Passing to the sum of the $Z_i$ subtracts at most $(g-1) H_W(T)+To$. The join at the lower shifted strike and the meet at the upper shifted strike yield the positive contribution $aD(X,Z)$. A negative tilt coefficient would invalidate the monotonicity estimate on enlargements.

For an induced interval $V=X/U$, the exact additional excess after quotienting is
\[
 r(X_{\mathcal E}\cap U)-\sum_i r(U\cap E_i)\le b_{\mathcal E}(U).
\]
The degree of the induced piece has lower bound $d(X\cap E_i)-d(U\cap E_i)$ by supermodularity. Bounding the sum of the upper intersections from below and the lower intersections from above gives the stated two error terms. The absolute value estimate follows by summing the positive signed degrees and subtracting the net signed total. The elementary checks include 1,200 lists over the subspace lattice of $\mathbb F_2^3$ with supermodular rank-intersection objectives.

The adjacent sorting argument preserves a nested prefix because meet and join are monotone. The objective used to bound the sum of deficits must be the same degree with the indicated ordered strikes. If a different tilt is used at successive sorted positions the argument needs an additional order inequality.

### Grouping, words and tails, lines 338–724

For two groupings, the intersection with the sum of cells outside the first group has total rank loss at most $2o$ when summed over the second labels. Its span is contained in the intersection of the first group with the sum of its complement, of rank at most $o$, and the extra relations are bounded by the original excess. The remaining intersection defect contributes one more $o$ per first label. This verifies the constant in the displayed two-grouping estimate. Induced cylinders commute with taking the interval images by adapted bases on the unused factors.

The negative and positive tail rules on the product words require the stated degree identity and flag and tensor bounds. A left-associated product of $n$ grades gives the error bound $nD^{n-1}(\zeta+\xi)$ by induction. The factor $3^n$ accounts for grades on the whole ambient and its two tails. The central product uses one grade and avoids that factor. The separation of tail and rank tolerances at lines 693–723 is important. The proof first chooses tail accuracy $\gamma$, then strikes $S,T$, then rank error $\theta$. It would be circular to require $T H_W(T)$ to be small on the basis of a mere tail modulus.

### Range, flag and substitution, lines 725–1129

The range theorem uses internally given lists with common bounds and a countable cofinal sequence of requested accuracies. For a fixed tolerance choose narrow displacement with bounded reciprocal, then sufficiently many grid positions for the rank term, then the small errors in the secant estimates. A finite set of final requirements is met by the finest requested tolerance. The realized type should ask for small final deficit and small defects, or for their equivalent uniform numerical tests. It need not include the conflicting requirement that the same strike belong to every separate finite optimizing grid.

The flag theorem uses one choice of strike and optimizer per interval on a single internal list. The preliminary deficits are divided by more than the length, which absorbs the sorting loss. The upper cylinder estimate must cover the sorted witnesses. For the arithmetic interpretation with approximate data one can take the maximum of one rational affine line per tested grid point, using supplied near witnesses and accurate intercepts. This supplies an honestly convex function for the grid proof with explicitly bounded discrepancy. **b09:pcstrike** gives the constants, **b09:pcflags** observes that the two shifted upper bounds and the central witness lower bound already suffice, and **b09:pcwitnesses** gives a modulus after one upper-model choice of all the witnesses.

In the substitution theorem, carry into the statement the dimension condition found at lines 1061–1064. The dyadic label matrix dimension must be in $J$, or a $J$-bound on every needed cell count and coordinate amplification must be given directly. Level $m\in J$ alone does not impose such a bound if the frame dimension is an arbitrary upper-model integer. In the angular application this is supplied at **ib:energy** lines 1270–1275 by $d\in I$. The rank multipliers, including all spectator occurrences, must be the same on every term of the tests. The permitted upper choice $q>J$ of a physical grade is harmless for the convolution error only with the stated separation of $t$ and bounded rank and norm multipliers.

Finally, all limit assertions on arbitrary lists require finite evaluations and coded witnesses or their actual joint existence. Countable saturation cannot collect unrelated external answers over a nonstandard interval of indices. The finite-prefix hypothesis in **b09:pcwitnesses** gives a sufficient replacement. The original statements at lines 836–842, 868–873 and 970–980 already contain the essential convention. No change of any original source is needed for these interpretations.

## A verified failure without the grid bound

Suggested addition to the hypotheses of **iv:substitute** just after the choice of $m$ at lines 1013–1015 in `working/invariant.tex` is the following sentence.

> Assume that the label matrix dimension belongs to $J$, with one cell per matrix of box labels on each word, including zero cells when needed.

More generally one can supply bounds in $J$ on the actual cell counts and the coordinate amplification used in the simultaneous rank estimates. The elementary dyadic count in the proof gives those bounds from $d,m\in J$.

Proposition b09:pcwidth (`teams/09/protected.tex`) gives the reason this qualification is necessary. Put $N=p>J$, use frame dimension $5N$, and split a rank-one rational coordinate space into lines indexed by two labels $i,j\le N$. The substitution interval is the sum-zero hyperplane. At level three each old two-position test sees at most $2N-1$ groups per fresh coordinate, giving normalized defect at most $(2N-2)/N^2$. Together the two different edges of the word $B,B,A$ separate all first-coordinate lines after fixing the second basis vector. Each induced cell is then zero. The missing rank after normalization is one. The old labels come from actual orthogonal frames by taking their relative matrices. The original cocycle, refinement and injection laws are exact. The construction uses standard Euclidean arithmetic degrees, with a harmless large physical scale.

Thus the size assumption is needed before bounding the accumulated defect. The counting sentence in the proof and the earlier angular dimension hypothesis are sufficient fixes. The original files remain unchanged.
