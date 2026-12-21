# Two independently measured angular predicates

These notes concern the approximation to the original section ranks and pressures. The mathematical statements are in the `twocolumn-*.tex` fragments. The review (`teams/29/twocolumn-review.md`) identifies their hypotheses, supporting sources, order of use and numerical checks.

## What the two predicates must remember

I began with the scalar realization on an ordinary register coupled to a measured one. There is an immediate obstruction to using only an amplitude on each named predicate. Even at a fixed volume, taking an intersection can change the comass or the mixed moment of the maximum. Those operations are on actual translated profiles. One can lose them even if one has all the individual pressure laws and all the rank incidences on either tape separately.

I separated two regimes.

* On translating a shape by \(x\) and dividing its height by \(e^x\), its mass falls like \(e^{-x}\) and its quaternionic moment like \(e^{-x/2}\). Its comass is fixed. The comass of a maximum is a coverage function. At each height level record the set of shapes which reach it. The weight of each nonempty set is its level integral with the frequency multiplier. A sublist pays the weights of all sets it hits. A uniform scalar register can therefore keep the exact finite pattern of sharing, including ties, up to rational enclosure.
* A long wave of fixed amplitude and prescribed nonzero moment keeps a quadratic energy. On disjoint intervals the cost of a sublist \(S\) is, up to the source length error,
  \[
    C(S)=\left(d-\sum_{i\in S}\mu_i\right)\sum_{i\in S}\nu_i
                   +r\left|\sum_{i\in S}q_i\right|^2 .
  \]
  Here the pair coefficients matter even for equal individual energies. In particular switching the second moment \(q\) to \(-q\) changes the joint energy by \(4r|q|^2\). The sign obstruction in `twocolumn-signed.tex` assumes \(r>0\). It is also realized by finite strict rectangle lists on the original geometry.

In the first regime even relative quaternionic coordinates can be measured. Compare two linear phase functions while raising one through a finite grid of thresholds. The excess of the maximum over its baseline is a positive-part integral. Exchanging the two functions and integrating in the threshold gives the second moment of their difference. The phase law gives one quarter of the squared Euclidean norm. Four right rotations and polarization then recover all four entries of \(\bar u v\). These are measurements of the profile coefficients through maxima. They do not turn a vanishing mixed wave moment into a fixed nonzero one.

## Why a common quotient is useful

There is an upper finite list for a star which uses the same quotient on the leaf for every outgoing label of interest. Take a very small leaf box near the identity and put on the center inner approximants to the reversed profiles. The leaf height can be reduced to give exactly \(d/n\) in each of \(n\) copies. Translate both ends of each strict rectangle by the same log time, spacing the copies and leaves so the center supports do not overlap. The whole leaf maps invertibly to its quotient rows by the rank rule. One center maximum per leaf remains on each direct summand. This gives simultaneous upper readings for the sublists with the factor \(\prod d_i\).

That upper list alone says little about the rank after all other tests are imposed. For a lower bound start with a single focus \(A\) of colength \(m\) and a coefficient predicate \(X\) in the required leaf kernels. Its initial sum has price \((r-|X|)c(A)+mc(X)\) with \(r\) the coefficient rank. A long local interval carries the low opposite condition. Modulo that condition intersect with the successive low center kernels, using two heights and then projecting to the short interval. The error at a step is the difference of two consecutive long directed lengths, plus the discrepancy of the output. It telescopes within a cell. The same focus works for a finite list because all the rectangles have strict slack. Shrink it first, then take small cells and the height steps, then place the enlarged copies low enough to absorb the sum of their prices.

A pitfall is to project through the opposite cylinder by a distributive identity for three arbitrary subspaces. Such an identity fails. The quotient here is by a full cylinder from an independent factor. Tensoring its saturated quotient gives exactly the required images. Likewise an intrinsic kernel of the new local slot must be subtracted before counting the overlap with an old label. The binary test found thousands of failures of the version which counts the full local row twice.

## Cumulative rank data and the optimizer

For two nested lists \(A_i,B_j\) on the same object the mixed differences of \(|A_i\cap B_j|\) are the successive ranks obtained when adjoining these intersections in a linear extension of the product order. A decreasing table of rational subspaces \(V_{ij}\) represents \(\sum (A_i\cap B_j)\otimes V_{ij}\). At a new cell the preceding terms already contain the two predecessor intersections times \(V_{ij}\). This is the reason that a rational matrix on the extra coordinates and even a positive primitive system of such matrices can be evaluated pointwise.

Computing the best coefficient separately on each cell does not initially produce a decreasing table. If \(z\le z'\) and the two optimizing spaces are \(V,V'\), then \(V+V'\) at \(z\) and \(V\cap V'\) at \(z'\) have at least the old combined score. Both are feasible, so each is optimizing. Traverse the cells backwards and enlarge each space by the already chosen larger comparable cells. This repairs compatibility without choosing a splitting of the measured object. For the upper bound on arbitrary mixed terms the rank comparison on a rational cylinder is essential. A test on the finitely many table terms alone would miss these terms.

For the two actual angular kernels one can subtract a common slope \(b=\nu_1+\nu_2\). The shifted price \(g=f-b|\cdot|\) is still submodular but can be negative away from the desired label. On adding a cell approximant use the lower bound on its intersection with the current sum. This intersection leaks by at most the rank error of the new cell itself. The error is paid once per summand, even in the large penalty estimate. This gives the mixed upper bound and a lower witness for all the cell objectives at once. A low mask of appreciable mass on a leaf can be given by a scalar wave with tiny amplitude. Its insertion changes the coefficient of the full comass from the old rank to the remaining rank in the wave upper price. The price bound from submodularity with a cheap mask alone would miss this saving.

## Opposite moments and the finite strike problem

A finite terminal slope test on a whole kernel does not by itself yield the lower price of cuts missing a substantial part of that kernel. It also gives the wrong threshold if one uses a late penalty to pay for the missing rank. The useful witnesses are two smaller kernels with opposite added moment on disjoint auxiliary intervals. Their sum is the original kernel since their intersection has the mass of the union. The extra intervals need not avoid the original waves. Each enlarged kernel has zero total moment and a small excess over its comass slope.

For any competitor add these two kernels. The price increase on adding one is at most its comass times the *increase in rank*, plus the small excess, by subtracting the price on the intersection. On two independent leaves the four corresponding rectangles span the product. This argument works at sufficiently large effective center, with a threshold fixed from amplitudes, lengths and residual leaf widths. If the moments already cancel, the extra profiles may be zero and the comparison holds right to the critical width. The large coefficient in the terminal estimate is then needed only on leakage outside the domain.

For the ordinary replacement at large center I first used a charged hyperplane with padding to keep the desired rank fraction. A single hyperplane does not preserve the costs of every intersection in a list. For the disjoint-wave polynomial above put
\[
 D_{ij}=\mu_i\nu_j+\mu_j\nu_i-2r\langle q_i,q_j\rangle.
\]
The long-wave inequality gives \(D_{ij}\ge0\). Allocate the amount for an unordered pair between its two endpoints by augmenting paths, with singleton costs as capacities. The obstruction to augmentation would be a subset \(S\) with negative \(C(S)\). Put unused capacity on edges from an always retained block. Now \(C(S)\) is exactly the charge from retained blocks into the deleted set. Spread each edge over all corresponding axis pairs. The upper pressure estimate orders retained axes first and uses the injective diagonal projections. For the lower estimate it suffices to repeat one active witness at the average shifted strike. There is no need to assume equal or nested optimizers at the separate shifted strikes.

## Two nonzero prices in their original positions

My first attempt at two charges used separate bounds on the lower degree of the mixed term. Each bound paid for at most one leaf. The missing information was the local overlap against which the single wave price was detected.

Let \(V\) be the auxiliary wave of opposite moment and the scalar filler used in the one-variable row calculation. Write \(B\) for the annihilator of its saturated new image. On a local interval the full row kernel length is the sum of the kernel of the new map itself and the intersection of its image with the old dual label. The same intrinsic kernel is bounded in the comparison giving the price of \(B\) from its new source. Thus the single-factor calculation yields
\[
  D(K,B)-f(B)\ \gtrsim\ t\nu(P)+r|q(P)|^2,
\]
where \(D\) is the total specialization excess. I must retain that actual source and the local comparison before the terminal price minimization. The terminal inequality in the abstract has no such witness.

Use the second row against \(X\) with rectangle \(Y_2=Z\otimes A_1\otimes B_2\), where \(A_1\) is an upper witness near the first label. Keep the price of \(X+Y_2\). That sum is near \(Z\otimes K_1\otimes E_2\) when \(X\) is near the product. The first row applied there supplies \(z d_2 c_1\), and the term paid on \(Y_2\) costs approximately \(z(d_2-t_2)c_1\). Their difference is exactly the required \(z t_2 c_1\). The second charge supplies \(z t_1c_2\). The two local comparisons concern an interval intersection times a common bundle. In particular I did not multiply lengths of two unrelated torsion modules.

There are two useful orders. For an early centered estimate, the relative angular allowances on the one-leaf witnesses can be chosen before a small low spectator of rank \(z\). These errors acquire a factor \(z\). Only absolute defects of the product rules and the spectator price must then be small compared with \(z\). For fixed finite scores on an already enlarged active register the complementary-mask construction below avoids any angular moment threshold.

## A finite witness on the active register

Suppose \(X\le Z\otimes E\), with \(Z\) a low kernel on \(T\), and choose a cheap \(W\) on the same tape by a disjoint band of complementary mass. The test \(X+W\otimes Y\) pays for almost a full spectator with the active witness \(Y\) on its remaining part. If the full unmarked estimate is available at this single term, subtract the contribution of \(W\otimes Y\) to obtain the desired factor \(|Z|\).

If the active witnesses are read on designated additional copies, iterate with \(Y_0=0\), \(Y_{k+1}=X^{[k]}+W\otimes Y_k\). Write \(F_k\) for the normalized active score of \(Y_k\). The inequality
\[
 |T|F_{k+1}\ \ge\ \mathrm{score}(X)+|W|F_k-\mathrm{error}
\]
gives an error of order \(1/N\) on the first \(N\) terms. Weighting by the powers of \(|W|/|T|\) even permits using the last term alone, with zero as an alternative. For a simultaneous finite stage include all extensions and all such one-step sums in the next active list. Its best score increases boundedly. Summing the normalized increments selects one stage for the entire prelisted demand. This does not license calling the selected score the original score on an unextended register. The old and new interpretations must be related by an actual comparison.

A related calculation uses a passive leaf with remaining rank \(t\), comass \(b\) and small excess. Use enough low rows to remove rank \(t\) on the kernel, even when the ambient width is much larger. At one step write \(H_i=A_i\otimes E\), \(X_i=X_{i-1}\cap H_i\) and \(U_i=X_{i-1}+H_i\). The active loss after projection obeys
\[
 |U_i:H_i+D|\le |X_{i-1}:D|-|X_i:D|.
\]
It is paid only once. The determinant leaves the price on \(U_i\). Its restriction to the cheap complementary band can be tested against the active call by the preceding comparison. A penalty \(L\) for leakage to the joint label dominates a passive penalty \(\lambda\) and active penalty \(L-\lambda\). A nonnegative active candidate leaks by at most \(dv_+/(L-\lambda)\) at this latter penalty and strike \(v\). Charging that amount times \(\lambda\) restores the original \(L\) on the active comparison.

For the actual core targets, the unmarked estimate used here follows by taking one family of thin tests in I, (10.11). Place these near the active infimum and keep exactly the same placements on the enlarged register. The new rank is the cylinder rank. Only the lower inequality on the larger register is needed. This leads to the direct deletion estimate for (8.7) with any active clear constraints by shortening the center through a zero target. For a nonempty active list there is no need to know any of its intermediate optimizer slopes.

## A corner in which both mixed energies survive

Take low masks of masses \(m_i\) on the two angular leaves \(K_i\) of ranks \(t_i\). Let \(K'_i\) be the restricted kernels of ranks \(u_i=t_i-m_i\). The two restrictions give
\[
  Y=K'_1\otimes K_2 + K_1\otimes K'_2
       \subset F=K_1\otimes K_2.
\]
For coefficients \(w,\lambda_1,\lambda_2\) such that \(w\) exceeds either penalty separately but is below their sum, the raw rank objective loses at least
\(\min(w-\lambda_1,w-\lambda_2,\lambda_1+\lambda_2-w)\Delta(X,Y)\)
on every \(X\le F\). This follows from the ranks of the images of the two summands modulo \(X\). It holds even when \(X\) is a general subspace crossing all the cells.

The expected cost of the sum is \(C_A+C_B-C_I\) for its two rectangles and common part. Submodularity with a lower bound on their intersection gives an upper price witness. It cannot give the required lower estimate. Filling the missing corner with a disjoint complement inside \(F\) also wastes a mixed energy. One of the complementary subspaces still carries the whole angular charge on its own leaf.

I used the same opposite auxiliary \(V\) against \(K'_2\) and \(K_2\), filling only up to the *smaller* remaining width \(u_2\). Their two remaining gaps are \(\delta\) and \(m_2+\delta\). The second terminal energy subtraction in the row argument therefore has a large term \((m_2+\delta)(b_2+\nu(V))\). Keep it. On the two prefixes \(K'_1\le K_1\) the local intersection gives the corresponding weighted sum of the two row excesses. Test a competitor by the determinant with \(W\) close to \(K_1\otimes K(V)\). Now
\[
  X+W\ \simeq\ K_1\otimes E_2,\qquad
  X\cap W\ \simeq\ K'_1\otimes K(P_2+V).
\]
The second approximation loses only the additional rank \((t_1-u_1)\delta\), besides the initial errors. The latter kernel has zero moment. The price it contributes to the intersection is at least \(u_1(m_2+\delta)(b_2+\nu(V))\) plus the first-leaf term, to the prescribed error. This cancels the large subtraction exactly. The residual is bounded by a multiple of \(\delta\). Uniform duration bounds before the gap accuracy are possible because this kernel has remaining rank at least \(m_2>0\) and fixed support bounds. I never apply the row comparison at zero remaining rank.

For the original angular comparison intersect first with the sum of the raw masks. It costs at most the two low mask prices and can only improve the rank objective. On this smaller domain the balanced covers apply to both rectangles. Numerically one uses approximants to this mask sum, adds the eight cover rectangles and invokes the preceding terminal bound near \(Y\). This keeps the large duration coefficient on leakage outside \(F\). It no longer determines the margin between the two finite mask weights.

With \(t_i=1,m_i=1/2,w=3R,\lambda_i=2R\), the answer has leading rank part \(5R/4\) and subtracts the *full* \(r(|q_1|^2+|q_2|^2)\) along with \(3(\nu_1+\nu_2)/4\) and the two small scalar corrections. In the binary check \(K_2=\langle 5,2\rangle\), \(K'_2=\langle 5\rangle\) and \(B_0=\langle 4,3\rangle\) in bit coordinates. The intersection label is \(\langle 7\rangle\). The two place costs are \(a\) and \(h\). The new source costs \(h\), the intersection label costs \(a+h\), and the two raw excesses are \(0\) and \(a+h\). The mixed price stays \(3+2a\), even when \(h=1000\). The complete finite comparison in the proof carries through positive gap and rank errors that the exact binary example omits.
