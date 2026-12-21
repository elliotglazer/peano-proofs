# Joint arithmetic data for the Chapter 8 tests

The extension (`teams/19/extension.tex`) continues the joint volume argument (`teams/19/proof.tex`). This is a local mathematical working record and author verification. The principal implications are finite. They do not constitute a derivation of the rank theorem in PA or in \(I\Sigma_1\).

## Why the generic projection works

On a single factor the rank is determined by the mass. That observation gives the wrong criterion on a tensor product. Take the three coordinates of the restriction tape and two coordinates of a spectator. Use the two-dimensional subspace on which a row \(v\) acts by
\[
   \begin{pmatrix} v_1&v_2\\v_2&v_3\end{pmatrix}.
\]
All low rows \((1,t,t^2)\), integral \(t\ge2\), have image rank one there. A high row \((1,0,-1)\) has image rank two. Yet subsets of the combined row list attain all interpolation ranks on the first factor up to its width. The low rows lying on a conic are the obstruction. Counting interpolation ranks would miss precisely this spectator test.

It is enough to compare a fixed challenger and a new shift. In raw local lengths one has
\[
 t|C:L|\ \ge\ \ell(\bar C:\bar L)
 \ \ge\ t|C:H|-e_t(C,H)-\ell(\bar L:\bar H).
\]
Here \(C,H\) are chosen first. They are a regular approximation of the current spectator cut and the regular high kernel cylinder, respectively. The low cut \(L\) moves. Consequently the only pair excess that needs a total bound across windows is that of the **fixed** pair \(C,H\). There is a second fixed sum for the cokernel of the high slot test. The low condition need only map one way toward the actual high target. Approximation and crossing are charged on their own scales. No bound tending to zero for \(e_t(C,L)\) is used. Such a bound would be inconsistent with the degree gain argument in which a fixed and a moving test have to collide.

If the phase cell for one comparison has \(\beta\)-mass at least \(l\) and the scaled duration is \(b\), a fixed nonnegative raw charge of total \(D\) can spoil at most \(D/(bl\epsilon)\) pairwise disjoint windows for error \(\epsilon\). Different comparisons can use different cells in the **same** window. Add the bad-window counts. Shared evaluations across all factors matter, but no probabilistic independence is required. The rotation order is \(u^{-1}z\) to compare \(u\tau_n\) to \(z\). Reversing that product is an error for the full quaternion phase group.

A lower cell bound can be considerably easier than a full density law. From the pulse comparison at Lipschitz constant \(1/r\) and one finite word of length \(L\), partition the ambient cube of the unit quaternions into \(N_r=\lceil8/r\rceil^4\) cubes. Two independent draws land together with probability at least \(1/N_r\). A triangular test on their quotient is at least \(1/2\) there. Errors at most \(1/(4N_r(L+1))\) in the pulse comparison and at the prefixes of the word still give mass \(1/(4N_r)\) on the angular ball. A normalized log pulse of radius \(r\) and scalar mass at least \(1/2\) gives the raw lower bound \(r/(8N_r)\). For a requested phase outside the available word net this argument does not supply a witness.

## Quantifiers in the interleaving

A stage in Section 8.8 includes the full left score on every current prefix and, for each increment center, every full right score needed there. Reverse the roles at the other type of stage. It is insufficient to have just one high simultaneous score on the other side. The old proof in [notes.md](notes.md) gives a counterexample with incompatible times.

A later own loss is bounded by the projection on the corresponding earlier prefix at that later label. Thus a failure gives one specific challenger. Take that challenger for the offending score and the previous labels for every other score. One disjoint-window response replaces the whole step. With at most \(m_0\) scores, use \(\epsilon/(4m_0)\) as the individual error. The sum improves by more than \(3\epsilon/4\), so its value rounded in units of \(\epsilon/2\) increases. Rebuild the suffix. The vector of rounded sums increases in lexicographic order and has a bound from the initial ranks and the number of steps. This proves existence by induction on a single existentially certified integer lower bound. No selection of a universally optimal continuation is needed as a valid prefix.

One has to freeze the earlier readings when replacing a suffix. In a model using ordinary reduction modulo powers of \(p\), a typical duration is \(b\log(p)/p\). The unit-logarithm valuation step is too coarse. If a finer lattice stage is chosen after the primes, it has to preserve the old ranks and provide their same higher-level degree and index bounds. This joint extension condition is separate from the combinatorial lemma.
## Degree and convolution

An early approach was to demand exact product slope laws at every step. The finite substitute takes an upper transform test for each pair of chain tilts, plus lower determinant degrees on prefix cylinders. Conditional on the estimate after one factor's binning, the needed upper error is
\[
  u_0+|B|(\delta+2|A|l+M\rho)+|A|h .
\]
The symbols are the original grading error, second-factor grid error and covering radius, exceptional bound and probability, and first-factor total displacement. This identifies the earlier conditioning input. Convergence in ordinary expectation before conditioning would not suffice.

To read a lower set choose row score \(2k_i+1\) where its \(i\)-th row has length \(k_i\), and column score \(-2j\). Multiplying by \(T\) above the sum of the slope ranges and the tested argument replaces all off-boundary hinges by affine terms or zero. For an addable cell take \(2(k_i+1)\) on its row. This isolates the interval even though the ranks of other flag levels can be large. The article gives the alternative tail formula when a common slope bound is unavailable. It also gives an integral comparison for rounded prefixes using secants at distance \(h\). This avoids an exact assertion that the rounded product flag lies inside the true maximizing flag.

For local degree gain it is essential to compare the whole succession of heights on a single cell to one long-duration condition \(W\). At consecutive stages write the long reductions as \(B'\subseteq B\). Modulo \(B'+(B\cap W)\) the length equals \(\ell(B:W)-\ell(B':W)\). After projection to the short duration one pays an input error at the long duration, an output error at the short one and the measured local addition error. The first difference telescopes. Repeating the initial coefficient mismatch for each height increment would lose the bound. Actual addition of orders is stronger than the directed crossing needed for projection. The output here can be the **moving low kernel**. For it, small kernel cost alone does not bound the cokernel of the given slot. A separate low slot index bound or the finite regular-piece estimate is needed.

The focus formulas bound the integrated slope deviations. For the full quotient of mass \(m\), they use the lower hinge obtained by testing any fixed \(X\) containing the kernel against a low complementary mask. For the earlier mask \(L\), one applies the same local excess to every \(Y\) between \(L\cap K\) and \(L\). Its image degree in the full quotient increases by the supermodularity gap of \(Y,K\). This gives the positive hinge, and the lower degree bound gives the other half. With approximate slot ranks the quotient mass has to be the **observed** one. The proof pays the small failure of the two kernels to span the whole tape. All errors going through the focus need to be small compared with \(mq\).

## Pressure transport

The lower estimate is valid at any placement chosen beforehand. The upper estimate chooses one placement successively. Use the upper placement for one label as the input to the lower test at the other label, and then exchange them. This avoids any need to form the infimum over all placements or to prove convergence at a common rate.

The moving optimizer makes direct comparison of all penalties in one window unsafe. On the quotient choose old competitors first at the extended grid of offsets \(jh\). Then choose the next window for those competitors alone. For Lipschitz bound \(k_i h\) on the difference of penalties, the meet and join comparison uses just the old scores at offsets \(j\pm k_i\). The sum of the resulting second differences collapses to \(k_i\) differences at the two ends of the grid. The identity remains true for \(k_i>N\), which is useful when a coefficient is very large. The independent finite response requirements are explicit in the article. The initial tensor comparison contributes the absolute slope deviation divided by \(mq\). A closure or recovery error at a nonregular endpoint cannot be removed by the angular arguments.

For a scalar target use \(-T\Delta(X,A)=T|X|-2T|X:A|-T|A|\) and test the pressure at \(T\) with penalty \(2T\). This transports the finite envelope first. The actual degree requires its endpoint excess. On a joint matrix problem separate scalar envelopes need not have common near-optimizers, as shown by the example at the end of `teams/19/proof.tex`.
## One-vertex comparison without recovering a moving intersection

I first tried to certify the upper tail of \(U/(U\cap D^-)\) directly. Here \(U\) is the focus rectangle, \(D^-\) the smaller-profile diagonal. Replacing a translated approximation of the intersection by the actual intersection in a degree estimate would require a rank precision chosen after the recovery threshold for the intersection. The intersection itself depends on the chosen finite rectangle list. There is no a priori reason for those choices to be possible in that order.

The repair uses a different lower endpoint. Take a near-maximizer \(Y\) for \(H_R(U,b)\), and apply the cell gain argument to the simultaneously shifted finite list for \(D^-\), inside \(Y\). The output \(P_0\le U\) has only small rank leakage through \(D^-\), with
\[
              H_R(U/P_0,b)\le e_Y+E/q .
\]
The stronger restriction to \(P_0+A\) on the product suffices. Indeed the lost objective is bounded by that of \((U/P_0)\otimes(C/A)\) through an integral projection. Since \(C/A\) has nonnegative slopes in a neutral ambient, this costs \(|C/A|(e_Y+E/q)+|U/P_0|d_R(C/A)\) plus convolution error. At the end only the **rank** of the diagonal section is needed, so leakage costs its actual rank. This avoids degree recovery at \(U\cap D^-\).

In the reverse projection the relevant endpoint is instead \(J\otimes Y^-\), fixed after the focus, smaller profiles and opposite cut have been selected. At that point a penalty can be chosen. Append the actual focus rectangle to each upper diagonal list and refine to a smaller tolerance for the cheap approximation. Only the new tolerance is multiplied by the penalty. The rank discrepancy from the original list is bounded by its previous rank descent tolerance outside this multiplier. This separates the two orders of accuracy that otherwise appear circular. A singular \(Y^-\) still needs a penalty comparison or an independently justified approximation.

## A concrete finite algebraic model and its limits

Assign integer nodes to measured cells. A thickness of \(a\) mesh units at \(x\) uses the first \(a\) coefficients of \(g(x+Z)\) on an ordinary polynomial tape. The generic kernel is the multiple space of the product of the corresponding linear factors with multiplicities. This gives exact maximal generic rank and the intersection rule. At a prime require prescribed orders of the pairwise differences for aligned nodes. A forest of constraints is realizable by assigning successive powers of the prime along the edges. For a general graph the exact criterion is a hierarchy of residue partitions with at most \(p\) children per class, splitting the two ends of each edge just after its specified order. Use Chinese remainders to combine primes.

For two nodes of difference order \(f\), if the input conditions of orders \(a,c\) hold modulo \(p^A\) with \(A\ge(a+c)f\), write \(g=(X-x)^a h+p^A v\). The first \(c\) coefficients of \(h(y+Z)\) have orders at least \(A-(a+j)f\). This follows by inverting the first factor to degree \(c-1\). It yields the two simultaneous output jet sequences through the suffix bound in the article. This is a direct finite proof of the local addition inequality. It works for the actual kernel, before accounting for any loss of saturated image.

Projection on fixed tensor cuts is also realized in this model. On a list of fresh nodes each challenger minor is a nonzero polynomial. Their product with the required differences of nodes is nonzero even if their witnesses conflict. A product grid of \(D_*+1\) choices per variable suffices for total degree \(D_*\), including when all values are restricted to one prescribed residue class per variable. Preexisting values remain fixed if the required congruences extend them. For a sequence of algebraically specified prefix bases one can select symbolically nonzero minors of largest order and the pivots of those bases. This does not cover a new flag recovered by an analytic optimization after the node values have been fixed.
For a fixed prime list and mesh, scale the degrees by \(1/K_0\) and repeat the tape so the rank is in \(K_0^{-j}\) units. The normalized row budgets are bounded. On levels produced by fixed finite linear algebra, the ordinary coordinate tilt estimate gives the tilted convolution comparison at any requested tolerance, for sufficiently large multiples \(K_0\). The proof uses the two lists of cylindrical tilts separately, by pairing each flag with a zero flag on the other factor. The integral lattice also gives a bounded pressure search via primitive Plücker coordinates. If the congruence forest at every prime has at most one designated low node in each component, the low nodes can be chosen from a bounded integer box before imposing the other congruences. Their kernel and slot losses can then both be small for large \(K_0\).

Two concrete obstructions remain.

* In this monomial model the last coordinate of a single evaluation row at \(x\) is \(x^{n-1}\). If two distinct nodes agree modulo \(p^f\), one of them has absolute value at least \(p^f/2\). For the specified crossing rate and a height budget \(A s L\) on one row, the refined cell denominator \(D\) must then be at most \(2pAL/((w-s)l\log p)\) under the size test in the article. Merely using finer cells in the monomial metric fails. The coefficient norm matters here.
* In **any** ordinary neutral determinant-degree model with effective archimedean weight \(\lambda>0\), three disjoint mass-one masks on a width-two tape give a packing obstruction. The angle between two subspaces bounds the degree gap from below by half the trace of the product of their two orthogonal projectors, after subtracting the common part. Three normalized rank-one projectors in dimension two have sum of pairwise overlaps at least \(3/4\). Thus at least one cost is \(\lambda/16\) or more, with an explicit stable version for rank errors. This argument applies in every ordinary dimension after normalization. The scale \(1/K_0\) in the coordinate model avoids this particular contradiction.

The two obstructions delimit possible arithmetic presentations. Neither establishes an inconsistency in the source's completed system. Generic rank and local congruence conditions alone do not give a compatible system of upper slot heights as more windows, profile levels, optimized flags and translated masks are requested.

## Source record and integration

The source register (`SOURCES.md`) gives the OpenAI revision 82134501e62799757b9ca899d24403885c3dd1bf. I used the local rank source, blob c50b8621861f5092a883d128f2f4329b4634424b, and the local elliptic RH companion I, blob 80d90a4ce326973965276a98743d476cf6586230. Line numbers below refer to these files. The internal TeX statement numbers and the manuscript numbers in some cross-citations differ. The displayed equation numbers and source ranges identify the uses.

| Extension lines | Main local labels | Matching source and dependence |
| --- | --- | --- |
| 32–187 | b19:esmith, b19:erevise | I 45965–46013. Ordinary lattice calculation of (I.10.21), and a separate arithmetic existence principle under existentially verifiable responses and prior bounds. |
| 188–350 | b19:eprojection, b19:eexample | Rank 45537–45569, I 45645–45686, 46025–46031 and 45324–45378. One-sided crossing, fixed high index and pair bounds, simultaneous phase cells. The conic counterexample uses no source theorem. |
| 351–629 | b19:etree, b19:eincrement, b19:eschedulethm | Rank 45570–45581, 46173–46281, I 46395–46434. Quantified rank propagation, order addition and both projection tests of b19:width. Includes errors from approximate annihilation and nonempty final flags. |
| 630–903 | b19:econdition, b19:egrid, b19:epen, b19:eflag | I 31888–31948 and rank 45524–45536, 46173–46238. The first conditional grading inequality is an input. Grid isolation, finite errors and prefix replacement are proved here. |
| 904–1136 | b19:egain, b19:eslope, b19:efocusbound | I 45743–45758, 46033–46183. Uses active cell histograms, long-to-short projection and measured low output errors, followed by focus and masked quotient comparisons. |
| 1137–1483 | b19:eplower, b19:echange, b19:epupper, b19:edeg | I 46183–46318, 46355–46365. Explicit errors for the two placements, transport of scalar pressures and finite envelopes. Does not purport to construct all extremal translated optimizers of I 46320–46353. |
| 1484–1562 | b19:ecommon, b19:esublists | I 46367–46393. One finite placement for several sublists, via simultaneous windows at each position. |
| 1563–1892 | b19:eendpoint, b19:evertexbound, b19:esh | I 46436–46503 and rank 45250–45522. A substitute for the moving quotient slope test and the subsequent constrained projection. The finite one-vertex comparison feeds the deletion and volume calculations of the earlier fragment. |
| 1893–1956 | b19:emasks | I 45939–45957, rank Section 8.7. The earlier mask proof can use a small integrated upper tail. All cell errors are counted. |
| 1957–2131 | b19:eword, b19:eslot | I 45334–45378. Conversions from the finite Frobenius window argument (`teams/06/proof.tex`), in particular b06:window at 54–74, b06:slot at 1237–1249, b06:diag at 1477–1515, b06:excess at 1517–1555 and b06:margin at 1628–1684. The hypotheses on earlier phase and regular separating tests are retained. |
| 2132–2516 | b19:ejets, b19:efresh, b19:ejeth, b19:ejetconv | I 34573–34616 and 45360–45379 motivate the aligned jet inequalities. The finite construction is separate. It uses ordinary degree bounds (`teams/11/proof.tex`) b11:convolution and b11:coordtilt at 3578–3803 for the coordinate convolution corollary. |
| 2517–2663 | b19:epack, b19:escope | The determinant angle obstruction is elementary. The numerical interface and the remaining joint response requirements are summarized at the end of the article. |

### Relation to the simultaneous presentation

The coordinate interpretation in the ordinary linear extension (`teams/09/extension.tex`), b09:coordinate at 698–787, applies with the common \(K_0\) scaling and degree grades of the repeated jet model. Its b09:pressures, b09:forcedgrid and b09:intervalconv also describe an abstract joint alternative. In that presentation the real parameter of a call is the negative of the width parameter here. The present grid isolation lemma needs an upper tilting test and lower cylinder degrees. The abstract pressure approach tests both sides and the calls of clipped laws. Neither passage from those tests supplies an unconditional simultaneous realization. In particular the obstructions b09:sepfail and b09:witt to certain direct coordinate representations are separate from the ordinary determinant packing bound here.

### Verification

The extension is meant to follow `teams/19/proof.tex`, with the companion proofs 06 and 11 included in the overall manuscript for the explicit theorem references. Its SHA-256 is 425b6495741ce8f9ba3ff6749c73410783351c03e5d4b07807db398da5a89234. The SHA-256 of `teams/19/extension-checks.py` is 793411b82b4df9018449b498c84959cb11127c49c12071bccbedba11e558c512.

The standard-library checks passed with 67 extension labels and 128 reference occurrences. They check braces, math delimiters, environments, grouping and resolution against the earlier fragment and the two cited companion proofs. They are not a TeX compilation. Numerical checks used exact integers or rational arithmetic.

| Check | Passed count |
| --- | ---: |
| Smith loss and lattice covolume comparisons | 5,472 |
| Low pairs in the conic counterexample | 4,851 |
| Ordinary product transforms, lower set degrees and isolated cell transforms | 780, 840 and 3,900 |
| Three successive pressure replacements, including offsets beyond grid length | 480 |
| Focus and masked quotient tests on supermodular lattices | 300 |
| Long-interval inequality on binary vector subspaces | 5,000 |
| Simultaneous weighted window counts | 180 |
| Actual integral jet solutions and their suffix comparisons | 1,840 and 10,755 |
| Confluent integer determinants | 75 |
| Projector packing on triples of rational lines | 2,024 |

These checks cover algebraic identities, sample inequalities and the arithmetic of the finite parameters. They do not test the existence of the earlier elliptic slot systems, the conditioned entropy inequality, upper heights at all widths, the exact scalar or matrix limits in the rank manuscript, or the later arithmetic construction of rational points.
