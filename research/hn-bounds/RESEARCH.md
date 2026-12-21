# Research handoff for the two six-colour bounds

This handoff covers `public-v1.44.0`, also tagged `hn-bounds-v1.0.0`. The [earlier series](../../PAPERS.md#hadwigernelson) and [rotation history](../../verification/public/rotations.md) retain their own dates, sources and limitations.

## Upper bound

The old planar argument paid for subsets of a large prime list at successive scales. Enlarging a sample is expensive because each additional quadratic generator may double the degree of the field. Our first alternative was to separate projections by powers of $(2+i)/(2-i)$. On either side of one index the valuations are distinct. After multiplying a rational projection by a common denominator one can estimate the moments of each of these two sets of integers by expanding products of linear trigonometric factors. That argument wants a very long list. The cost of storing all the powers still dominates the sampling estimate.

In the [working construction](upper/lists.tex), there are many directions at each valuation. A second, independent variable runs over all units modulo $5^{32}$. Choose just one unused variable at each of several distinct positions, then expose in increasing order of valuation. The probability that a signed sum lies in a prescribed line is bounded by the cost of prescribing these digits. Repeated positions initially seemed to defeat this estimate. Marking positions independently evaluates the exact occupancy generating function. This is how the power of five can be used at a spacing of 32 with just $2^{14}t$ distinct indices at moment $2t$.

The [scalar calculation](upper/local.tex) first bounds the logarithm of a reduced denominator, and only on the smallest block confines it to a fixed multiple. This avoids charging a large common multiple at every stage. The [selection proof](upper/selection.tex) uses the fact that a large average persists in at least one half of a list. The cost of identifying a half, once the parent is known, is one bit. This would fail for unrelated subsamples.

The [planar manuscript](upper/blocks.tex) and [assembly](upper/derive.py) are the intermediate proof. The [complete article](../../releases/v1.44.0/double.tex) contains it with a revised introduction, all the consequences in higher dimensions and the revised estimates for the Cartesian square. The [second assembly](upper/full/derive.py) has been adapted to use the public output path. The [report](upper/full/AUTHOR_REVIEW.md) records the original script digest. The [edition manifest](../../verification/public/evidence.json) records the distributed copy.

### Work towards a smaller order

The following exploratory papers concern approaches to the order bound. They are retained as working mathematics. Their conditional conclusions and limitations do not enter the released proof.

* [Periodic restrictions](directions/hn-periods/NOTES.md) give a [small family of steps](directions/hn-periods/periods.tex) excluding small period quotients. A colouring of an arbitrary finite box need not induce any such quotient.
* [Reciprocal residues](directions/hn-hyperbola/NOTES.md) give [a product estimate](directions/hn-hyperbola/hyperbola.tex) for a specified finite set of primes and a separate ordinary spatial test. Controlling all fresh prime divisors simultaneously remains a problem.
* [The research notes on extra prime divisors](directions/hn-single/agent/NOTES.md) accompany [a first restriction](directions/hn-single/agent/nearby.tex) and [the ratio construction](directions/hn-single/agent/ratios.tex). The latter still allows Fourier mass on characters involving many groups of primes. An estimate for that mass would be particularly useful.

The [file comparison](directions.tsv) distinguishes original mathematical notes and edited copies by both digests. The edits remove references to unpublished background material and local build products, and point to the TeX where the PDF is omitted. Administrative files, source conversations and private inputs are excluded. No unpublished input is invoked by these references as a premise in the six-colour argument. The first projection experiment above is a retrospective explanation. No separate contemporaneous manuscript of it is known.

## Lower bound

The [working record](lower/NOTES.md) follows the successive weighted counts and the change from individual distances to triples. The cells give a lower bound on the number of unit pairs. Intersections of the circles about the vertices then give an incompatible upper bound on the number of length-two paths plus twice the number of pairs farther than two apart. The [earlier manuscripts and trials](earlier/README.md) include alternative choices that did not improve the result. The strong numerical inequality needed for 83 points fails to follow from the earlier estimates alone.

The earlier record identifies two limitations of historical coverage. A separate H74 manuscript and a standalone H79 verification record have not been recovered. H82 preserves the relevant arguments. The [final H84 source](../../releases/v1.44.0/lower.tex) and [programs](lower/CHECKS.md) suffice without the older searches. Extending the lower argument to 85 would require an improvement in the count of unit pairs or in the residual distance inequality. The earlier search parameters are available to test either direction.
