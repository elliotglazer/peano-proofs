# Research notes on choices of reference and the two placements

Reference construction (`teams/11/weak-order.tex`) · Placements (`teams/11/weak-axis.tex`) · Review (`teams/11/order-review.md`) · Exact finite tests (`teams/11/order-check.py`)

## Where the original limit proof uses more logic

The earlier placement argument (`teams/11/placement.tex`) used a numerical list of trial objects in a common arithmetic system, approximations to a largest score and subsequent ordered limits. An immediate replacement by a list of real names fails twice.

First, testing that a band is nearly neutral using two zero-strike upper bounds is a negative search if the calls are given only by increasing tables. Adding an unbounded number code for the trial turns a feasibility test into an existential quantifier over negative searches. 24/weak-w (`teams/24/weak-w.tex`) gives the corresponding obstruction in **b24:vcall**. Also, even if the whole slope call is computable, the rank of its greatest optimizer at a jump can encode a range. For an injection $f$ put
\[
 u_i=\sum_{s:f(s)=i}2^{-s-1}.
\]
The tail is geometric. The full line of degree $-u_i$ optimizes with the zero cut at strike zero exactly when $i$ is omitted. A single maximizer is easy here. The zero cut always works. This explains the distinction in **b11i:obstruction**.

I changed the object of the search. Rank, every pressure at an individual integer, each whole call and the rank coordinates of all of its witnesses have numerical bounds. Put them in the tree. Failures of upper tests on named terms and failures of lower certificates at a specified finite index are open. Quantification over possible diagrams is now an infinite-tree question at a score threshold. Only finitely many such questions are used for one target accuracy. Imposing the exact consequences on all numbered expressions is another closed diagram. A new trial may require a new realization of its free coordinates. Every old observation needed later has to be declared a ground coordinate or carried by a proved comparison.

A tempting stronger assertion is that one can choose both references on any two countable tables and afterwards add the common displacement. This loses the shared old data. The angular reference precedes the comparison that constructs the blank. The second choice is made with the actual blank and its grids as parameters independent of the displacement. A future numerical family must use the same parameters. When the later terms participate in the first trial itself, 01/weak-selection (`teams/01/weak-selection.tex`) **b01:wpriorityapp** requires preservation under promotion on that enlarged family. The order theorem here uses the alternative of a given next-stage presentation on the first output.

## The trial comparison

For $h_k(Z)=((1+\operatorname{tr}Z/d)/2)^k$, the feature vector is the $k$-fold tensor of $(1,d^{-1/2}\operatorname{vec}U)/\sqrt{2}$. Repeating types on fresh positions is important. Without repetitions, the diagonal of the Gram matrix is one. The needed diagonal is the expectation at two independent copies of a type. Averaging $m$ copies costs at most $1/m$ on the diagonal. A common origin yields positivity on every finite list. Summing with weights $2^{-k}$ gives one score continuous at the precision used for the finite grid of thresholds.

An invariant cut is generally far from neutral. It cannot directly replace a reference. I subdivide it into ordinary slope bands, shift a nearly best band, normalize, and treat the small deviations from rank one and slope zero by finite accuracy. A tiny band may have a large normalizing factor. To transfer the edge identities first refine on the actual old band before the division. The transferred coarse equations hold with errors prescribed by the coarse boxes, since a positive mass of inconsistent matrices would have been detected at a finer old level. This is why a uniform lower bound on all positive bands is unnecessary for the closed comparison.

For an $\eta$-optimal trial and a subdivision with weights $u_i$, the Gram estimate gives
\[
 \sum_i u_i\sum_{k\ge1}2^{-k}
       (c_k(X_i,X_i)-2c_k(X_i,B)+c_k(B,B))\le\eta.
\]
Consequently the error on each pair of partitions in original rank units is bounded by $2|P||Q|\sqrt{2^k\eta}$. This is the closed consequence to carry. Neither the set of best scores nor an infinite family of paths realizing better trials is needed.

## Why a single pressure index is useful

The expression $C_p(X)=\sup_Z(d(Z)-p\Delta(Z,X))$ is supermodular at each fixed $p$. One must keep the same $p$ in all four entries of a sum and intersection calculation. Comparing the price of the sum at a larger $p$ with the two operands at a smaller $p$ would reverse a needed inequality.

The original grade proof identified the rank of a lower set on two copies after weighting. Rank convergence alone does not control its degree. In **b11i:products** I compare $C_p$ on this lower set at one fixed $p$. Multiplication of a rank error by $p$ is harmless at that stage. The lower set on the two separate copies has an error between pressure and degree bounded by the two tails of all its grade cells, summed. These tails are independent of the comparison index by ordinary convolution and the exact weighted marginal identities. One can thus name the degree on the single copy and get a modulus usable in all subsequent interval calculations.

On a controlled pair $L\le H$, the clamp is $Z'=(Z\cap H)+L$. Its cost coefficient is the sum of the two directed ranks $|L:Z|+|Z:H|$. For any $L\le J\le H$,
\[
         \Delta(Z,J)=\Delta(Z,Z')+\Delta(Z',J).
\]
The pressure at $J$ in the large ambient differs from $d(L)$ plus intrinsic interval pressure by a number in $[0,e_L(p)+e_H(p)]$. The two unknown subcut degrees of the clamp have disappeared. The common high index in the proof is used only to apply other upper bounds at that fixed $p$.

For cells of the new unary matrix I tried using dyadic half-open boxes throughout. Atoms on faces create a problem when comparing the two cylinders by displacement. One can instead choose nested interior subintervals of decreasing polygonal mass at each potential face. Four disjoint support neighborhoods allow a strict comparison with half the parent bound. The construction has a strip modulus and gives all the chosen cells on one table. A sharp prefix at a prescribed strike would require an analogous zero-mass condition which can fail. For these I use the common continuity perturbation only to establish closed identities, and impose the objective lower certificates at the original strike.

## A finite wave and one charged witness

The older energy comparison uses an endpoint cost. For a wave with excess width $t$ set $L=t\nu(P)+r|q_P|^2$ and $D=C_{\rm wave}\delta(P)^2$. The newer comparison gives $G_m\ge L-\epsilon$ once and $G_p\le L+D+\epsilon$ at any prescribed finite $p$. At a $p$ optimizer $Y$, the exact identities imply
\[
 (p-m)\Delta(Y,K)\le G_p-G_m,\qquad
       f(Y)\ge G_m-m\Delta(Y,K).
\]
The second test controls the cost used in the calibration. One large $p$ suffices. Requiring the full payment $p\Delta(Y,K)$ to be small is stronger. For that version, choose a pair among the finite doublings with $G_p-G_{p/2}<v/2$. The payment is less than $v$. The number of doublings depends on $D$ and $v$, independent of any threshold for endpoint convergence.

Polarization must include the mixed wave $P_i+P_j$ itself. If the absolute errors of the three energies are $e_i,e_j,e_{ij}$, the mixed entry error is at most half their sum. At fixed length the original $D$ survives this estimate. For a smaller allowance with freely chosen lengths one can lengthen all waves before the support tests. Using $p$ alone to make $D$ small would be circular. Keep the same width and repeated terms across the lower and upper tests. The 32 rotations involve both the $p$ and $p^2$ overlaps. A repeated adjacent inner product does not determine the lag-two coefficient.

## Visibility and the measured real form

The earlier comparison used a nearest clear cut and one-sided derivatives. At a fixed neutral outer term $U$ the objective $j d(X)-\Delta(U,X)$, evaluated against the clear target on the enlarged product, gives a witness on the original side with distance within $\epsilon$ of the desired bound and degree at least $-(R+\epsilon)/j$. This suffices to adjoin a clear target by a closed extension. It does not produce an old number code satisfying the predicate of exact clarity. The extra target in the central-vertex calculation has to be legal on this extension. I recorded this qualification explicitly.

The visible energy comparison requires a simultaneous flag of finite cost. Sorting an extra visible cut with the regular witnesses can create new levels with missing degree names. The sorted levels nevertheless have uniform lower certificates and the sum of their common-index pressures is large enough. Approximate each one by a distance-penalty optimizer with an increasing, arbitrarily small rank coefficient in the penalty. The join and intersection test gives nesting. Their resulting realized flag is arbitrarily close to a visible flag obtained by the same sort on rank approximations. One can therefore evaluate the centered comparison at a fixed small parameter and take the rank accuracy after the parameter. This avoids the assertion that all realized flags on a dense rank set have known degrees.

On a pair of cells let the two unary matrices be $F_a,F_b$. Conjugate the positive degree matrix by the block diagonal of their inverses. The cost of testing a common difference in these coordinates is the trace against the outer product of the two-block column $\binom{F_a^{-1}}{-F_b^{-1}}$. Its cross block is $-G_{aa}^{-1}G_{ab}G_{bb}^{-1}$ in the old Gram $G$. Thus all pair null errors can be bounded by the old integral identity and a mesh error times total trace. In particular the error estimates precede division by positive masses. Summing the conjugated blocks along the other factor identifies a common matrix $Q$. Its formula on a single refining unary list gives a Cauchy modulus. This avoids a compactness use with an unspecified cluster point.

The power pencils give the absolute slope increment bound $5g(x)$ by going forward three and back two. On balanced products the cube identity then bounds the first absolute moment of the sum by a constant independent of the number $n$ of positive copies if the grid oscillation is at most $1/n$. Independent signs force the individual mean absolute deviation to be $O(1/\sqrt n)$. This proves the unrestricted calls with the unknown $Q$. The two pure placements are needed to identify $Q$. On the pure tests the common grid union close to the positive score event is a near optimizer in both. At shared continuity strikes the rank error is small by the secants. The visible upper bound and the old pair identity now imply the second-moment equality that forces $Q=I$.

## Recovering the price of an actual kernel

A first attempt used the graph against the source summand. For $G_f\subset P\oplus Q$ this proves
\[
                     d(K)+d(I)\ge d(P)
\]
for its kernel and saturated image when the graph is integral. The direction is wrong for an upper bound on the kernel. Already the identity map from a neutral space to its shift by $+1$ is integral, has zero kernel, and its image degree is the full rank. Using $d(P)-d(I)$ for the degree of the kernel would give a negative answer. This failure persists even if the individual endpoints have immediate pressure cutoffs.

The repair is to measure the strict inverse calculation. At an integer $n$ use $d_n(Z)=C_n^A(Z)-H_A(n)$ on subcuts of $A$. Use subtraction on preimages in every subquotient and preserve the reference ambient. The normalization makes the value at zero exactly zero. Supermodularity and direct sums remain exact at this same index. Let
\[
 l=d_n(P)-d_n(G),\qquad
 l^*=d_n(K)+d_n(I)-d_n(G).
\]
Both are nonnegative by the two projections. For a map whose inverse to the coimage can be obtained by the strict split calculations, the computation from the image gives a sum bound for $l^*$. This works because a lift is a full relation on all the previous variables. If $W$ is its ambiguity and $S$ is the current history, the new history has degree at least $d_n(S)+d_n(W)-b$. Over zero its degree is at most $d_n(J)+d_n(W)$ where $J$ was the previous history over zero. Thus $W$ cancels. A linear section chosen at an intermediate lift might have a large price, and none is used.

The difference $l^*-l$ is exactly
\[
   C_n(K^+)+C_n(I^+)-C_n(P^+)-C_n(Q^-).
\]
The lower preimage of $P$ cancels. The last term uses the lower preimage of $Q$, a sign and orientation which matter even for an inclusion. For $q\ge n$ each of the two nonnegative drops on the left is therefore bounded by the two earlier drops plus the inverse cost at $n$ and the forward cost at $q$.

This gives a finite proof of all needed moduli under induction on the array of numerical inequalities. At each stage only the two specified indices $n,q$ and earlier numerical bounds occur. It bypasses induction on the existence of a sequence of real infima for successively more complicated cuts. At a raw stage with rank defects, every identified relation can be paid for at price $n$ times its distance, summing over the uses in the expanded calculation. In particular an image lower test at one index bounds the complementary kernel pressure at that index. A different useful case occurs when one can go directly from $Y/L$ to a measured line $B/A$. Projecting the graph in this direction gives an upper bound on $C_n(Y)$ with the two endpoint errors at $L,B$, the graph loss and the rank defects times $n$. This direct use also works for a multivalued numerical relation.

## Two meshes and two signs

The coarser mesh is chosen after the kernel penalty $n$. One might try to stop with a price of $n\gamma$ for the coarse comparison. Consider $V$ of rank two with zero slopes and a slot $S$ with slopes $10,-10$. Use one coarse grade. The coefficient is one line $Y$ and $X=V\otimes S_{\rm positive}$. Now $X$ and $Y\otimes S$ both have rank two and distance two, while $d(X)=20$. The product degree $|Y|d(S)$ and $C_1^V(Y)$ both vanish. Even with zero coarse tails above 11 this example violates the suggested bound.

Use the actual grading of $X$ for an additional refinement after capping the coarse slopes at $L$. On each coarse grade the excess of the rank in any slope prefix over $h$ times its rank is at most the refined rank error and the mismatch in coefficient ranks. At the full grade the error is two-sided. Summing by parts costs at most $2L$ on the positive differences and $L$ at the last term. Testing an arbitrary controlled competitor $Z$ adds its distance to $X$ to both grade errors. Therefore $N\ge n+3L$ absorbs the whole extra cost. This yields an upper bound on $C_N(X)$ itself.

Use the actual rank $u$ in the offset at both occurrences of the shift. Replacing it early by $r_y$ would leave $c'(u-r_y)M$ and lead to a rate requirement unrelated to the comparison. Once the lower rectangle is subtracted, the remaining error is $|u-r_y||d(S)|$. The two signs then give an absolute error before the division by grade mass. On a signed test with coefficients $\lambda_D$ the whole-unit error is bounded by summing $|\lambda_D|(E_{S_1}+E_{S_2})/(4r_y)$. A zero mass needs no conditional average.

## Terminal use and remaining issues

The modified bundles must be entered as actual sorts with the generic identifications and the comparison to the unmodified form. Nested optimizers on their finite strike grids give the mean, rank, put and call bounds without a rule for the side of an atom. For a common pencil the proof of naturality at a nearby continuity strike is valid under the proportionality hypotheses throughout that perturbation range. Pass only the closed consequences at the original strike. If a later argument asks for a derivative itself this substitution does not supply it.

The genuine geometric work still required before an unconditional conclusion is the production of the common source with the necessary comparisons. In particular the scalar star tests must accept the clear targets on the correct outer data, the numerical laws of the frame and the mixed products must use the same restrictions, and the rank and price measurements on the moving slots must come from the same marks. The witness estimates handle changes of rank and finite pressure, assuming these measurements. They give no rule for assembling unrelated measurements with the same numerical marginal ranks. The point-screening and terminal relation arguments remain separate mathematical inputs.
