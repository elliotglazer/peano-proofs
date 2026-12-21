# Joint zero bounds and numerical calibration

These calculations accompany joint.tex, calibration.tex, allplaces.tex, stability.tex, projective.tex and matrixprice.tex. I denotes the local elliptic RH paper of openai/math at the pinned revision in SOURCES.md.

## What must be common

For a fixed positive length $\ell$, the geometry gives two different operations on a list $(U_i)$. One may take the generic join, then measure its specialization. One may also take the join of the specialized cuts at width $\ell$. In the first construction saturation is part of the operation. Any proof transferring a nonlinear rank statistic needs a reason the second construction gives the same answer. At zero total price it follows by iterating the summed excess inequality. In strict examples with positive price that iteration gives a nonzero error and equality can fail. The example in joint.tex keeps both operations in one selected comparison.

Several unsuccessful approaches clarify the constraints.

1. Assign ordinary coordinate flags at a common place with the ordinary rank and copy operations. The Walsh obstruction b09:walsh uses the very same inputs on which the separation comparison forces the opposite bounds. Taking ever larger coordinate spaces does not correct this contradiction.
2. Put a height on a split reference system over the neutral geometry. This gives many metric and convolution identities. In the scalar test at $p$ the graph of $p^{\lceil Ks/\log p\rceil}$ has zero generic intersection with the first axis, but on the local reduction it agrees with that axis throughout a positive width. A split reference preserving the entire generic join operation cannot give this result. In the working construction the specialization is defined by moving the origin of a ray, and the finite-width and infinite-time comparisons can differ.
3. Assume separate price selections can be glued by taking pointwise minima. A challenge has the form $h(X)+h(Y)\ge b$ even before repetitions. Two valid choices $(0,b),(b,0)$ have invalid minimum if $b>0$. The common objects have to be selected before the optimization. Even an ultralimit of heights on a convergent sequence need not give a function on a metric quotient. We keep the closed charge inequalities through the limit, then optimize on the resulting numerical domain.

## Closed cuts under the fixed comparison

The working object for I, Section 4.6 is a graded free tensor presentation. At bounded time the ordinary score lists can be priced as in b10:sweakvol. The graded order and the marked secondary choice are essential. The first variation is at a common repeated $Y$ with auxiliary $X-\xi$ pieces. The row fractions, repeated copies and axes are fixed before the comparison. With $D$ the repetition factor and $p$ the primary row fraction, taking weight $1/(Dp)$ on the register gives rank $1/D$ to its primary object.

A useful diagnostic is a threshold exactly equal to an atom. If the call is $c(t)=\int (x-t)_+\,d\mu(x)$, then
\[
  \frac{c(t-s)-c(t)}s
   =\int\left[\big((1+(x-t)/s)\vee0\big)\wedge1\right]\,d\mu(x)
\]
in the convention that clipping is inside the integral. The right difference quotient at the same threshold omits the atom. Thus the bounded-lattice expression
\[
 A\vee ((A+s)\wedge (X-t+s))
\]
has the correct one-sided derivative. The proof in b25:closedcuts compares the ramps jointly with the $j s$ horizon before sending the mesh to zero. This avoids inferring convergence of indicators from convergence in squared distance. A join of finitely many ramps can be controlled by a sum of their first-distance errors. For a numerical finite list the accuracy is divided by the actual length, including a nonstandard length.

The metric coincidence needed later concerns words with the same fixed price and the same choices of bases. Separate optimizers may agree on each tested scalar bound and still have different mixed word values. This is why the auxiliary occurrence lists in b25:fixedwords are part of the specification.

## Variation of a changed local origin

For two backgrounds $u,z$ and respective changes $u',z'$ in the same scalar interval $[a,b]$ relative to their backgrounds, write
\[
 \mathcal D(X)=J_X(z')-J_X(z)-J_X(u')+J_X(u).
\]
On a nested pair $Y\le X$ the charge increment for a positive change of the target is nonnegative. This follows by sorting the two targets with the two points on the rays and subtracting the unchanged squared terms. Sandwiching each target change by constant shifts gives
\[
  a(V(X)-V(Y))\le
       J_X(z')-J_Y(z')-J_X(z)+J_Y(z)
       \le b(V(X)-V(Y)).
\]
Subtract the corresponding statement at $u$ and split a general pair through its meet. The bound is $(b-a)d_1(X,Y)$. There is no factor of the time or of the size of the old test.

Delete one named hidden row $j$ by replacing its source with $Y\otimes o_j$. Its double difference is exactly zero, since the product cross terms against the changed row cancel between the two targets. Infimizing over $Y$ gives the price contribution $(b-a)e_j(X)$. This calculation is on a covering array, where the selected row has a name even if the final array is permutation invariant. The infimum need not be attained by an invariant approximant.

A first attempt using $d_2$ lost uniformity. For an input placed in one out of $k$ blocks, a perturbation of size $D$ contributes $D/\sqrt{k}$ to the ambient squared-distance norm. The total over the named rows then costs $D\sqrt k$. The exact first distance on the same block is $D/k$. Averaging over every distribution of names gives precisely the sum of prices of the original inputs, including repeated copies. This is the step permitting every finite product challenge of b08:price.

The signed-permutation calculation of b25:rotate has a different use. Symmetry and the exact product rule determine the average price, but replacing an invariant sum of copies by independent copies without checking its isotypical pieces need not preserve a grading. The rational permutation representation of assignments is split by the stabilizer calculation in b25:assign. The averaging operator over each finite group is a rational idempotent even for a group of nonstandard order. These arguments use arithmetic finite-dimensional elimination on the occurrence indices. They make no dimension assertion about the graded valuation itself.


## A strict check on placement and saturation

For a joint list of directions $l_j U_j$, let $L$ be the local join and $F$ the generic one. At the $q$ positive breakpoints, insert the active subspaces in a fixed order. If the previous price of the partial join is $H_0$ and the new one is $H_1$, the summed excess inequality charges
\[
   \frac{H_0+h(U_j)-H_1}{n_v}.
\]
Keeping $-H_1$ matters. Dropping it would require bounding the sum of all partial join prices. The retained terms telescope within each interval. Thus $0\le V(F)-V_v(L)\le q\sum h(U_j)/n_v$. The join of the original and translated lists uses the same breakpoints, so the first-distance error is at most six times this quantity.

In b25:strictmarked, heights of the literal directions after translation lie in $[0,40]$. For the first distance $\rho$, the swap bound in the squared metric gives $\rho_\tau\ge 0.01/40$. Two other displacements are at most $3/\sqrt n$ each in the squared-distance norm. Consequently
\[
 \rho_\tau-12\rho_P-16\rho_G
       \ge 1/4000-84/\sqrt n>2\cdot 10^{-4}
          \quad(n\ge10^{14}).
\]
The same combination is nonpositive for $F$. The loss is at most $29\cdot6q\sum h(U_j)/n_v$, hence the safe lower bound $10^{-7}n_v/q$ on the sum. The role of the ordinary invariant subspaces and that of the nonordinary marked valuation can both be checked here. They occur before and after the change of origin, respectively, in a single construction. The mixed upper bound on the original moving inputs is unaffected.

## Graph prices

For an integer matrix the shear argument pays for the actual columns of the source. Padding by extra coordinates creates genuine new source axes, with no action of the shear on them. Applying a crude norm estimate to every padded column would permit a positive cost even for a negligible support.

For $A$ rational let $z>0$ clear the denominators. Start with the integral graph
\[
                  x\mapsto(zx,zAx).
\]
Projection to these two outputs gives the graph of $A$. One exponent pays for both blocks, so the cost bound in the normalized units is
\[
   K^{-1}\log\max(z,\max|zA|)
        =K^{-1}\big(\log z+\log^+\max|A|\big).
\]
Charging the graph of $z$ a second time would lose calibration. For $A=p^{\lceil sK/\log p\rceil}$ the upper cost tends to $s$, and the same number occurs as the drop of intersection rank through the local interval of width $s$. The inverse uses the other axis.

Over a fixed number field the scalar required for this construction need only have bounded additive error in the logarithm, independent of $K$. There is a useful substitute for choosing units in a fundamental parallelotope. For an integral ideal $I$, choose a coordinate box of many integers in a fixed integral basis. Divide each real embedding direction and both directions of every complex embedding into bins with widths a fixed constant times $R_i$, repeated twice at a complex place. Choose $\prod R_i=[\mathcal O:I]$. For a sufficiently large box the product of the numbers of bins times the number of residue classes is smaller than the number of integers. A collision gives a nonzero element of $I$ with the desired simultaneous bounds. Enlarging the box depends on the largest and smallest $R_i$. The error in the bounds on the difference does not. The product formula bounds the sum of the remaining errors independently of $K$. The CRT and integral basis rounding provide the accompanying approximation of local entries.

## Why the square scale can be chosen jointly

An arbitrary integer $K$ is unsafe when the entries include $p^{rK}$ with rational $r$ and one asks for the exact order of a sum at another prime. Leading coefficients can be divisible by large powers. A pointwise growth computation gives the exponents at infinity but leaves this local question.

Use $K=D^2$. For each finite list of rational Laurent polynomials and each candidate prime $p$, group terms at the lowest exponent of $p$. After clearing denominators the leading coefficient is a polynomial in the remaining prime powers. Distinct products of the remaining primes with rational exponents are distinct positive reals by clearing exponents and unique factorization. Thus at large prescribed divisible $a$ the sum of their $a^2$ powers, with its fixed coefficients, has the sign of the largest term and is nonzero. Compute $u$ larger than every valuation of these finitely many leading coefficients there.

Take $D\equiv a\bmod m\varphi(p^u)$ simultaneously, using a common multiple of the moduli and the same $a$. For $q\ne p$ this freezes $q^{rD^2}$ modulo $p^u$. The valuation of the leading coefficient stays below $u$. At $D^2/m>u$ the higher terms have strictly larger order. Thus the normalized valuation is the desired rational exponent with error at most $u/D^2$. The diagonal choice takes the largest stage with $B_l^8\le tU$ where $B_l$ bounds the moduli, exponents and thresholds, then chooses $D$ in the progression just below $\sqrt{tU}$. This keeps $K/(tU)\to1$. A finite prime outside the polynomial can enter the diagonal later and yields exponent zero. This gives simultaneous arithmetic scalar operations and the required local equalities, without a valuation-independence assumption.


## Refinement in the set of places

Fix positive weights $n_v$. At an extension of number fields, the weights of the prolongations add to $n_v$. On the local metric, average squared distances over these prolongations with weights $n_w/n_v$. Finite prefixes and maps then have their old unweighted lengths on pullback. What persists at the limit is the charge inequality for every fixed finite set of disjoint places. One can refine that fixed set at every sufficiently large stage. An auxiliary charge on a repetition can have arbitrarily large weight sum. Its continuity bound only needs to be used after fixing the repetition and its support.

Optimize the upper prices once on the entire list. Taking a maximal price separately at each finite support and passing those values directly to the limit would leave a lower semicontinuity issue. For the laws after the common selection, choose finite-support maxima again, this time under all the already chosen common caps. A lower witness for the full price remains a lower witness, up to improvement, on every sufficiently fine stage. The auxiliary prices can only decrease and the added unmatched places contribute nonnegatively. This proves convergence at each named point, even at an infinite price by testing arbitrary finite lower bounds. It gives the numerical price rules with no global bound on the total weight.

One can form actual pressure rows by using $d=-h$ and
\[
 C_q(X)=\sup_Y\{d(Y)-q\delta(Y,X)\}.
\]
The pair map $|Y\wedge X|$ is supermodular. Taking two near-optimal $Y$'s and using their meet and join gives supermodularity of $C_q$. On a split target grade $Y$ into its first intersection and second projection. The penalty decreases under this grading, while the sum of degrees increases. Thus $C_q$ splits, and on the chosen numerical cuts $\inf_q C_q=d$. This identifies the pressure data on the actual graph and separating list. Identifying the slope of an arbitrary product with a convolution requires the stronger degree extension.

## Recovering unbounded prices

There are two different closure operations. An old step approximant $X_k$ to a finite-height numerical point $X$ can be chosen with $h_{0,*}(X_k)\to h_0(X)$ by the layer calculation. A new step on the enlarged rank lattice may cost less than every particular approximant one has exhibited. Density in rank alone gives no lower bound on that new price.

I use two selections. Optimize $h_0$ first on a numerical domain containing the unbounded points and the original tests. Include all the needed finite-price levels from its layer approximations in a second domain, where only step flags are used in the optimization. Price these under the caps $h_{0,*}$ and use the degree extension with this step choice. The result has the required upper prices in the limit. For the lower side, a single old numerical witness with $j$ repetitions and auxiliary points $Y_i$ gives
\[
 j\mathcal H(X)+\sum_i\mathcal H(Y_i)\ge
 Q_{S,T}\left(X^{\otimes j}\otimes\bigotimes_iY_i\right).
\]
Here one can approximate the left side using actual new finite-price steps. The graded test comparison on the right holds on those steps as well and has the original metric limit. Since $\mathcal H(Y_i)\le h_0(Y_i)$, each old witness survives. Taking the supremum recovers $h_0(X)$, including infinite values. This avoids any need for a common bound on the witness length or a global set of all Cauchy names.

The extension of charges in both variables needs care. A crude Lipschitz constant in the variable $X$ for the reference $T$ involves its supremum norm. To remove that dependence, record the increments $p_i c_i$ of the charge along a flag of $X$, where $p_i$ are the rank increments. Cutting the reference by the scalar $s$ replaces these increments by smaller ones of size at most $p_i s$, with total lost equal to the call of $T$ at $s$. Hence
\[
     \sum_i p_i(c_i-s)_+\le\mathbb E(T-s)_+,\qquad
     \sum_i p_i c_i=\mathbb E T.
\]
The integrated call inequality gives $\sum_i p_i c_i^2\le\|T\|^2$. Clip the source first, at cost $\|T\| d(X,C_M X)$, then vary the reference against this bounded source. This proves the required joint continuity. The repeated comparisons against a fixed step test were available beforehand. This estimate also allows moving reference lists.

## A sharp restriction and a repair

On a chain $E_0<\cdots<E_k$ of zero-price cuts, give the $i$th grade the score $t_{iv}$ at place $v$, nonincreasing in $i$ separately for each $v$. Grade a new rational competitor along this chain. Since the previous prefix has zero price, the increment of $-H$ is nonpositive. At each place the charge increment is at most $t_{iv}$ times the rank increment. This bounds the sum of the local excesses by $H$. Generic barycenters of the resulting references still minimize against all new flags if equality holds at that barycenter. The projection proof uses the squared-distance convexity inequality, which follows directly by ordering the cells in two chains and comparing the rank increments against a third cut. On a split reference family the full objective decreases upon grading by the coordinate blocks. Thus each block may have its own chain.

The condition on the chain has content. On two copies of the unit take the graph $G$ of a monomial with both positive and negative exponents and nonzero total depths $d_+,d_-$. At each prime choose the axis $E_p$ to which the graph agrees locally. At its own depth $s_p$, the paired excess is $s_p/2$ in probability units. Their sum $(d_++d_-)/2$ strictly exceeds the price $\max(d_+,d_-)/2$. Thus adding independent single-place test inequalities can yield a false statement even on the original domain.

For these references one can still solve the minimization problem. Put $\sigma=\max(d_+,d_-)$ and $\tau=\min(d_+,d_-)$, and use the dominant axis $E$ in the common-chain estimate. Let $B$ be the complementary axis. At an opposite place, in the reduction through $s_p$, the intersection with $B$ has length at most $s_p$ times the rank left after removing the generic intersection with $E$. After centering this gives
\[
           J_p(X;s_pB^\circ)\le -\langle X,s_pE^\circ\rangle .
\]
Subtracting all these charges cancels $\tau$ from the generic coefficient $\sigma$. For a generic target $(a+\sigma-\tau)G^\circ$, the resulting generic sum of pairings is at most $\langle X,aG^\circ\rangle$ because $G$ and $E$ are complementary. The minimum is attained at $aG^\circ$, with objective $-a^2/8$, and the price there is $a\sigma/2$. The complementary-level argument in b25:opposite extends the same upper estimate to any old chain admitting a descending chain of zero-price complements. This is more restrictive than general unrelated local profiles. It supplies one explicit class of paid comparisons valid even against the newly adjoined cuts.

## Extracting the price of a determinant line

Suppose the variable space $U$ in grade zero has a basis $u_1,\ldots,u_r$, and let $U_i$ be the successive spans. The $r$-fold grid has a cell at $(1,2,\ldots,r)$ whose rank increment is one. Its price increment is
\[
           \sum_{a=1}^r (H(U_a)-H(U_{a-1}))=H(U).
\]
Each term may have either sign. The alternating projection applied to the rectangle $C=U_1\otimes\cdots\otimes U_r$ kills its strictly lower rectangle sum $C^-$. The only basis word surviving is the ordered word. The constant projection has zero price on its graph, so the line price is at most $H(C)-H(C^-)=H(U)$.

For the reverse inequality I first considered decomposing all tensor symmetries. The group acting on permutation words has the regular representation and does not give every linear operator by linear combinations of its elements, so this shortcut would need more data. Instead take the down set generated by all permutations of $(1,\ldots,r)$ and remove the ordered tuple itself. The alternating line completes this smaller set to the original one by its nonzero ordered coefficient. Its price is therefore at least the difference of the two degrees with sign reversed, again $H(U)$ by the same cell calculation. The result gives every Plücker line exactly. For a graph this is the vector of all the square minors with the empty minor one.

## A correction with better monotonicity

Given a finite span $V$ of Laurent functions over the constant field, let $H(V)$ be the line price of a coordinate vector of generators. Constant changes of generators in both directions imply independence. Products of spans add prices. At a measured prime write $m_p(V)$ for the least order among the generators times $\log p$. If $V\subseteq W$, begin a generating list of $W$ with a list for $V$. Projecting a line onto the first block loses at least $m_p(V)-m_p(W)$ at every measured prime, by summing the local excesses with the complementary axis. Therefore
\[
           L(V)=H(V)+\sum_p m_p(V)
\]
is monotone as well as additive on products. This is the corrected quantity on which the geometric sum argument works.

Let $\lambda(X^u)=\sum_p u_p\log p$ and use its maximum on polynomial supports. On a monomial span $L$ equals the largest $\lambda$. The upper bound comes from clearing the coordinatewise minimum exponents and the lower bound from including the largest monomial alone. To handle a tuple $f_i$ generating the Laurent unit ideal, divide by the highest monomial with its coefficient so one entry becomes $1+h$ with $\lambda(h)<0$. If $\sum_i g_i f_i=1$, the identity
\[
           1=f_1\sum_{j<N}(-h)^j+\sum_i f_i(-h)^N g_i
\]
has every coefficient on the right of $\lambda$ at most zero for large finite $N$. The span $W$ of these coefficients has $L(W)\le0$. Now $1\in VW$ forces $L(V)\ge0$ in the normalized units. This proves exactness, including all polynomial matrix graphs. One variable permits the full greatest common divisor calculation. In several variables relative primality can leave a proper ideal, as for $X_p-1,X_q-1$.

There is a separate argument for the latter case over rational coefficients. It uses the integral forms input b12:subspace and the estimate b09:budget for the ordinary height of an evaluated primitive tuple. The divisor construction identifies the ordinary projective limit with the line price by intersecting the coordinate divisor forms. This route requires the degree extension and the additional number theoretic input. The geometric sum argument for unit ideals is independent of both.

## Varying finite supports and growing rank

A fixed coordinate list admits one divisor intersection per entry. That argument breaks down for dimensions of order $K^j$ before the limit, since the resulting array need not be a sum in the category of a fixed number of lines. Likewise a sum of the contributions of all individually fixed primes might omit the whole family of varying denominator primes.

Take $D$ bounding the matrix $A$ from $R$ to $T(D)$, with $D$ equal to the positive part of the entry budget on finite places. The kernel of $R\to T(D)/T$ is the pullback against $T$, hence is the saturated graph in $R\oplus T$. Since $R$ has degree zero, its graph price is exactly the torsion image degree. Split $D$ into the entire finite part and finitely many individual infinite places. For any part $D_i$ a scalar with divisor $B-D_i$, $B$ disjoint from $D_i$, identifies the action on that part with the reduction of $zA$ on the window $R/R(-D_i)$. The map is independent of the other-place denominator. This uses both the minimum and maximum identities on the divisor forms.

The finite part can be handled at once by the residue rings modulo all the prime powers occurring at the given index. The simultaneous lifts cost at most the total degree of this finite divisor at infinity, up to the vanishing basis allowance. Diagonalize over each residue ring and sort the depths in increasing order. The operations on these finite sets of representatives produce one numerical family of automorphisms. Group the pivot positions into $M$ consecutive blocks before taking limits. In a block the first scalar dominates all the pivots and the last scalar factors through them all. This gives bounds by two scalar image lengths times the rank of the block. If $l$ is the number of positions, the difference summed over blocks is at most
\[
        K^{-j}(l/M+1)\deg D.
\]
The variations telescope at each prime before summing the weights. Let $M$ grow after the index limit, using singletons if $j=0$. This is the reason no uniform bound on the number of denominator primes is needed. At infinity the singular value lengths from b25:localall apply separately.

Thus the graph price is the limit of the weighted sums of the positive logarithms of the local singular or elementary divisor moduli divided by $K^{j+1}$. In an archimedean exterior power, the factor comparing its largest entry with operator norm is at most $2^{(r+s)/2}$. Its normalized logarithm vanishes even for $r,s=O(K^j)$. At finite places elementary operations preserve the exact maximum modulus of each size of minors. This gives the equal expression in terms of all square minors. For a subspace with a bounded graph chart the corresponding maximal minor formula follows by the product formula on the pivot determinant. The entries obtained by pivot division need bounds when the rank grows. This restriction is unnecessary for the direct graph statement.


