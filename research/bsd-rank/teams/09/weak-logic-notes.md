# Working notes on weak selection at one level

Article (`teams/09/weak-logic.tex`) · Verification record (`teams/09/weak-logic-review.md`) · Finite checks (`teams/09/weak-logic_checks.py`)

## What has to be chosen

The ordinary cell list in `teams/04/window-weak.tex` has a scalar parameter $z$ affecting all its boundaries. The later width bound is especially helpful. In the notation of **b04:wwidth**, its last term for a transported cut is

\[
                  f_i(Y_i)+(D_i+p_i)d_i(Y_i,X_i(z)).
\]

For this expression one needs a common $z$ before the $D_i,p_i$ and an upper witness after their maximum is known. An infimum as a named real can be dispensed with. The eventual cutoff in **b04:wtail** is a genuinely stronger use and has to be handled separately.

A finite approximate optimizer from **b06:zfinite** gives an upper bound and excludes cheaper alternatives at the chosen numerical precision. For a whole sequence of precisions the latter exclusions are negative tests. Retaining such an array as a parameter in later induction is the danger already visible in **b09:barrier** in `teams/09/proof.tex`.

## First attempt and counterexample

I first tried the WKL tree of intervals whose centers have a good witness up to the current finite penalty. The hypothesis supplies many strings at every level. Its membership is enumerable because there is no uniform bound on the witnessing competitor. Searching for a new witness upon increasing the length can change the time needed even for an old prefix. There is no ordinary decidable subtree from these data alone.

The converse terrain is unusually simple. Keep a positive fraction of a binary subdivision inside the unit interval by cutting out gaps of lengths $2^{-2n-3}$. For each enumerable string add a cheap pair of coordinates inside its gap. An approximate target at $z$ is a diagonal. A persistent cheap slot forces $z$ into every successful level, yet no finite cheap cut is itself such a diagonal. Relative length in a gap gives exactly modular cost, including new endpoints produced by comparison with a diagonal. Replacing these pairs by cheap points on a single chain would fail because a cheap point lying on the target path could be reused forever.

This represents the principle **b09:wlpath** even with an absolute positive allowance. A computably enumerable tree can have density at least $3/4$ and miss every real with computable convergent guesses. Enumerate the entire allowed tree at each stage, omitting just one guessed cylinder of length $e+3$ per guessing program. A limit prefix can appear early, but its extensions have bounded length once its guess settles. The low model in **b09:wlow** witnesses failure in $T=\mathsf{WKL}_0+\mathsf B\Sigma^0_2$.

## Why exact cost does not cost an extra path for a single budget

Taking a sequence of paths at shrinking slack was the wrong operation. Either the endpoint zero meets every penalty at arbitrarily small slack or one fixed penalty charges it at least $B+2r$ on every competitor. In the latter case the Lipschitz bound forces cost at least $B+r$ on a whole interval for all larger penalties. The mean then forces a uniform positive fraction of grid nodes strictly below $B-\kappa$ for some $\kappa>0$. One enumerable positive-density tree suffices. Choosing the bad penalty and the radius in this argument uses a case distinction at one fixed input.

That case distinction cannot in general be made on an arbitrary internal list. **b09:wllists** isolates exactly the extra induction. For index $i$ admit $t$ once all earlier putative $\Pi_1$ witnesses are refuted. A third coordinate charges $r_t$ arbitrarily close to its target. The first two coordinates can save that amount only in a small interval $H_t$ and only so long as the corresponding putative witness survives. If $u$ is the least true witness, the saving must occur in $H_u$ at arbitrarily high penalties. If none is true, the overhead can approach zero everywhere. A simultaneous list of exact levels consequently supplies bounded truth codes for every $\Sigma_2$ predicate. This holds with identical budgets and a common Lipschitz constant. With given positive slacks the density bounds are explicit and their product is a positive rational even at internal length. Countably many independent choices would give the range of an injection.

## Why the extra tree can be used for arithmetic progress

The ordinary path construction in the ERH weak edition preserves induction by coding the answers to every bounded block of halting queries. For enumerable positive trees, the question whether an oracle avoiding a query still gives an infinite tree would have an extra quantifier. I used a different finite obstruction.

For a block $e<a_i$, average the number of queries halted by trace bound $h$ over uniform length-$h$ strings. This number increases to at most $a_i$. One can choose $h_i$ so all further improvements inside the current cut are at most $\delta 2^{-i-2}$. Choose the blocks along an external countable cofinal sequence. The expected improvement bounds the probability of **any** new positive answer in the block. Even after all finitely requested exclusions, at least half the guaranteed density remains. A compactness extension stores a long string and a long computation bound simultaneously. It also stores membership traces on the full cofinal sequence of prefixes. These traces transfer back into the enlarged cut by exactly the same computation bound.

The upper structures may keep growing. Induction with the new oracles is obtained immediately from their finite truth codes. Collection is obtained only at the end, by interleaving elementary extensions realizing the types for bounding witnesses. An earlier recorded computation bound remains correct on enlarged cuts by elementarity. This last point handles new set parameters in collection and ensures a tree qualifying in the final cut was eligible when scheduled. The proof keeps any fixed input predicate and transfers universal numerical $\Pi^0_3$ conclusions relative to it. There is no claim of an internal construction of that expansion.

## Finite continuation instead of a cutoff

For $A_p=f+p d$ with positive strict upper tests, the statement that some penalty excludes every objective below a grid threshold is $\Sigma_2$. **b09:wltail** realizes the obstruction by putting cheap points $1/2+2^{-t-3}$ on a chain precisely at admitted indices. In the product of $a$ chains a single common cutoff at error $1/(4a)$ decides the whole block of $\Sigma_2$ bits. The tests on individual records can be entirely primitive recursive.

For a finite request I tried selecting a $\tau$-optimal witness and iterating the next demand on the result. Correctness at one stage is negative, so induction on the existence of correct histories is unsafe. Instead legal histories consist only of positive records. If a prior score could be improved, the evidence of improvement permits padding the suffix. Thus every legal prefix extends to the full length by positive induction. Minimize the entire bounded word of integer scores. A single better alternative would give a lexicographically better completion, so all positions are correct and no padding remains. The nondecreasing scores for increasing penalties repeat within $K+1$ positions if the possible scores are $1,\ldots,K$. A single-coordinate substitution on the later optimizer compares it with every earlier competitor. This proves **b09:wlinterval** including stability at the actual witness for every still larger penalty. The bound on the ideal-target infima stops at the selected right endpoint.

For a finite history of positive computations with a real level, retain a common long prefix of the name, including all accessed bits. Lipschitz bounds preserve lower comparisons uniformly on that cylinder with one extra score step. At the dyadic left endpoint only a finite existential record and a universal test against stronger challengers remain. This is the numerical form in **b09:wlpref**. It allows the next penalty to depend on the returned numerical witnesses.

## When the original theory suffices

One does not need pressure enclosures on every charged trial cut. It suffices to approximate the mask in mean by ordinary references on which one weighted lower test, together with a close upper witness, is available. To compute the value at a prescribed $z$, go to any nearby grid point whose combined price and distance error is small. A mesh and average error below $d^2/8$ leave such a point within $2d$ of every $z$. The Lipschitz comparison gives a uniform enclosure at each finite penalty. Use the aggregate value alone for the common level and cutoff. The estimate against any replacement of one coordinate recovers each individual tail inequality.

With rational weights, the lower test can use a single repeated direct sum. Project an upper witness to one block and intersect with the complementary block. Both cost and distance decrease in sum. Choose the least certified value within each repeated group. This explicitly uses joint upper certificates on the split pieces. In the ordinary coefficient model `teams/29/sigma-library.tex` supplies the relevant domains. A finite sorting network on old positive primitive references stays in the old language. The lower test on a larger system still requires the graph and excess rules on the very terms used. This identifies the remaining geometric input. A lower bound proved only for other ordinary competitors does not suffice against new charged competitors.

## Sorting and local excess

The local calculation of **b24:vraw** in `teams/24/weak-w.tex` applies to one output. A naive extension to a whole sort might pay for every intermediate intersection and every projection. At a meet and join the two local errors against the true generic outputs sum to precisely $2E$, where $E$ is the local excess in **b24:vpen**. The sum of pressures increases by at least $E$ if the penalty is decreased by $T$ at that step. The quantity

\[
             -4\sum C_q(X)+2\sum_v\sum_j\Delta_v((X_j)_v,D_{jv})
\]

therefore does not grow. A projection and its kernel are one meet and join with the exact complementary axis. Applying the ordinary comparison only at the outputs gives total generic rank error at most $(4M+2e+2\eta)/T$ for starting negative pressure sum $M$, initial local error $e$ and final comparison error $\eta$. The starting penalty must cover one decrement per step. A repetition of an input is paid for with its full multiplicity.

An alternative is to recover the elementary inputs first and to sort the ordinary answers in parallel using the generic rank contraction. No intermediate pressure comparisons are then needed. Assume the paid elementary upper witnesses dominate their neutral negative pressures and have weighted cost plus $P$ times rank error at most $H$. Approximate the elementary local targets by ordinary modules within mean weighted error $T\sigma$ on the same disjoint components. Moving from those targets to the available cuts costs an extra $TH/P$ locally. Applying recovery, sorting and returning to the original mask gives

\[
                  \rho+3H/P+2\sigma+(4H+2\lambda)/T
\]

in mean weighted rank units, with $\rho$ the original sort error and $\lambda$ the normalized ordinary comparison error. This supplies the distance part of the aggregate criterion. A final objective on the sorted ordinary references is still needed. For a fixed local form one may use **b29i:forms** in `teams/29/sigma-library.tex` under its explicit combined tests. The fresh modules must exist on a disjoint list with sufficient total duration. This argument does not turn multiple uses of one place into such a list.

## Recommended use

For one ordinary list followed by width transport, use **b09:wlordinary** and close the proof with **b09:wlcons** at arithmetic progress. If the later calculation needs an adaptive finite interval, use **b09:wllex** and **b09:wlinterval**. If it needs the entire tail, check the aggregate lower tests in **b09:wlaggregate** and **b09:wldirect**. Use finite products with specified slack for distinct lists. Do not add countably many independent positive-tree choices to the path construction. Closed diagrams with numerical bounds and genuine simultaneous finite approximations have a different product argument, already available in `teams/01/weak-selection.tex`.
