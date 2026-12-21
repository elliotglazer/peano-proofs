# Research notes on original measurements

These notes record the arithmetic arguments behind the proof (`teams/11/price-audit-proof.tex`). I used the third version (`rank-equality.tex`, v3) for the application.

## Which number divides the row count

The scalar station always counts rows relative to $M_n$. A width $R$ in $g$ directions uses the actual block $(nR)^g$ replicated through the whole denominator. For a rational matrix completion with $b_V=(\det V)^2$ the embedded residual block uses
\[
   m_n=\frac{M_n}{(nR)^g}\,b_V\prod(na_i-c_0).
\]
Consequently $\lim m_n/M_n=(\det A)/R^g$. There are three different multipliers in use.

* On a single full-field color before either normalization, put $\rho'=\lim m_n/M_n$ in the station. Its charge coefficient is $\rho' h(e^{x+\ell}-e^x)$.
* The normalized first tape divides by $Wd$, where $d$ is the degree of the field of that tape. One old color of degree $d_0$ is $d/d_0$ such colors.
* The first total convention multiplies by $WR^g$. The resulting coefficient is $\det A\cdot h(e^{x+\ell}-e^x)/d_0$. It has the same row count as the residual rank divided by the width.

For instance take $g=2,R=5,A=\operatorname{diag}(2,3)$, $d=6,d_0=3$. The early station fraction is $6/25$. Summing two prolongations and converting to total units gives $(6/25)\cdot 2\cdot(25/6)=2$. Putting the determinant 6 directly into the early station would give 50. This is a dimensional ambiguity between lines 2518 and 2603 of the third version. If the rows are addressed before forming the residual block, the same calculation applies separately to each group of last ages.

The continuation and the charge require the same row multiplier. The repeated count $N_0m_n/(2U^2)$ is $(m_n/M_n)/n^3$, whereas the density of choices of an additive carry has logarithm at most $d m_n\log(3)/(nM_n)$. A single missing factor $M_n$ in an unnormalized comparison would invalidate the norm saturation.

## From upper charges to the old predicates

A positive-part argument on the mean fails even for a two-point law. An observation equal to $0,2$ with probabilities $1/2,1/2$ has mean one and a support point above $3/2$. The ordinary component with density proportional to $(X-3/2)_+$ sees only value two. For the actual comparison I kept rational thresholds and fixed mixture weights, the positive and absolute parts on each pattern and the complementary component on the same ordinary observations. The nontrivial branch of the split occurs eventually along the comparison filters if the strict threshold for its first moment is satisfied. No postselection of a calendar is involved.

I separated the angular input from the elementary tape calculation. The signed triple belongs to the linear pairing argument. The support bound follows after terminal allowances, preliminary high bands, perturbation, descent and ordinary minimization, in that order. The cost available at this point is a cap on one moving record. It cannot be interpreted as a Boolean predicate without the two continuation comparisons. Their squared norm inequality has the same value $D^2\rho' h\ell$ on both ends. Hence the continuation agrees with the local digit kernel. At a single positive-weight place the finite-price midpoint inequality then forces the generic shear comparisons by letting $D$ increase. Reversing order changes both meet ranks by the same normalized affine correction. In particular no local exactness of general meets was used.

The decrease to $w>h\log2$ can use a terminal prime $p_*$ much larger than the fixed list. At that prime the small reading need not fill the station. The image after the power $p_*^e$ is contained in the image of the power on the full station. Hence the defect is at least the cokernel of this power, exactly the direction needed for subtracting the width payment. All places over $p_*$ contribute with total weight one. The lower-field comparison uses the upper discriminant loss before any reduction of the width, then pays at three and pins at two. The extra computation at three does not leave a missing place in the lower chart.

The shortcut $w\ge h\ell\Rightarrow w>h\log 2$ is false on the auxiliary search ramp $h=W(N-1)$, $\ell=1/N$. Here $h\ell<W$ at every $N$ while $h\log 2>W$ for $N\ge3$. On the saturated offsets the loss is bounded by $2\eta$ once the increasing intercept is within $\eta$ of its supremum. Exactness of transported subquotients bounds each loss by that of the whole slot. This yields simultaneous finite comparisons at arbitrarily narrow widths without any digit surjectivity claim below its own threshold.

## The Gaussian and ordinary scales

When the first mass is divided by $b_0=Wd$, the probability array keeps total rank one. The Gaussian variable must be divided by $\sqrt{b_0}$. Its variance changes by the factor $c^2$, with $c=b_0^{-1/2}$. A height evaluated at the corresponding point changes by $c^2$. Homogeneity then gives the factor $c$ on an unchanged indicator. At a corresponding strike the normal density is multiplied by $1/c$. The product gives exactly the normalized state height times the new density. At zero variance the level is an endpoint.

With the subsequent reciprocal search scale $\alpha=1/\Lambda$ and grade $\gamma=WR^g/|C|$, the common factor for an old indicator in the restricted component is $\gamma c\alpha$. The factor in the objective on scaled points is $\gamma c^2\alpha^2$. The optimizer is computed before restriction. There is no implication that restricting the optimizer computes the unrestricted optimizer in the new interval.

One convention in XIII 190.2 deserves care. Its ratio $\Lambda$ is measured from a graph index already in the units of the first lift. If the physical index $K_0$ in EQ 2528 is used without that preliminary change, a duration $a$ asks for raw duration $a\Lambda/c$. Hence the horizontal square must have ratio $\Lambda_0=\Lambda/c$ to that index. This is equivalent to first taking $K_0/c$ with neutral grade $c^j$ and then using ratio $\Lambda$ and grade $\Lambda^{-j}$. The resulting raw grade is $\Lambda_0^{-j}$. This resolves the conventions in the two ordinary paragraphs in EQ. If a raw index and a normalized index were interchanged with $b_0=4$, a scalar of log size $tL$ at ratio $\Lambda$ to the raw index would pay only $t/2$ per unit source in the final coordinates. The restriction multiplier $\gamma$ acts on the vertical carrier. Placing it separately on every external horizontal factor would change the rank of a tensor power.

I also checked why naive divisibility rounding is insufficient as a justification for every possible prime-power calculation. If a lowest coefficient is a sum of units, one needs its order to be negligible after scaling. The congruence construction of XII 178.6 can be used at the desired horizontal argument with the finite prime sets of XII 162.1. It enforces all fixed denominators eventually. For a sample coefficient $3^{D_0^2/2}-1$ at two, take $D_0\equiv6\bmod48$. Its residue modulo 16 is eight and higher powers of two do not cancel the leading order. This tests valuation control and divisibility simultaneously. Literal powers appearing more than once use a single entry in the common table.

## Uniform lower brackets

I first tried comparing the strict prices by passing a sequence of rational neighboring strikes to the limit on both sides. Lower semicontinuity gives just one inequality on each side. Even a function equal to zero at the limit and one nearby satisfies that condition. The penalty argument instead works with witnesses at any fixed rational parameters, then takes one limit in the discrepancy penalty.

For bounded flags $a_i\ge0$ take registered lower brackets with $a_i^\delta\le a_i\le a_i^\delta+\delta$. For any fixed first minimizer the large test $M a_i^{1/M^2}-L_0$ isolates the complement of $U_i=[a_i>0]$ up to the strip $(0,2L_0/M+1/M^2]$. Pairing errors are bounded by the score bound times the missing rank. For the actual penalty use $M_j a_i^{1/(jM_j)}-j$. The cut $E_i$ where the approximant is at least $2j/M_j$ misses at most $j^{-2}$ of $U_i$. For every competitor $V$,
\[
  |E_i|-|E_i\cap V|\ \ge\ |U_i|-|U_i\cap V|-j^{-2}.
\]
Thus the pairing discrepancy is at least $j\Delta(U_i,V)-2/j$. This proof requires only ranks of pairs with $V$. It continues to work when the brackets vary with $j$ and do not lie on a common chain. Testing a fixed open lower neighborhood and using this penalty outside it gives equality of the strict prices, including infinite price. The charge subtraction uses finite prices.

The uniform brackets can be made on the finite cone expressions by paying for every occurrence of a coefficient and working downward from the desired accuracy. For a noncoordinate fiber grid it is important to approximate uniformly before taking the maximum. For an affine depth test the error is at most the intercept error plus the sum of coordinate ranges times coefficient errors, independent of the number of grid points. Maxima preserve this error. There is no corresponding statement about an entirely new point label unknown to the earlier arithmetic family.

## The local quotient

Projecting the lift of a flag without raising the bottom can give the wrong local answer. In $(\mathbb Z/4)^2$, let $B$ be the first coordinate, $A$ the primitive line $(1,2)$, $k=1_B$ and $f=2\,1_A$. Both lines have saturated generic span the whole plane. In $R(f\vee k)$ the first digit uses the plane and the second uses $A$. Modulo $B$ this gives the ideal $(2)$ of length one. The generic quotient has length two on the same interval. With $R(f\vee2k)$ the full plane occurs on both digits, so the desired length is recovered.

For general $k$, after subtracting the tests on $U\ge B$ and on $B$ only the prefix through $D\ge\sup f$ survives. At right mesh ends $t_j$ the generic discrepancy before projection is at most $|B|-|[k\ge D/T']|$. Multiplying by the duration and summing, with the two mesh errors, gives the bound in the proof. First take the mesh, then take $T'$. This also explains the order in PA. At no stage is a prescribed uniform convergence rate in the reference assumed.

A second useful estimate detects equality in a fixed sector. For $U_t=[f>t]$ test its prefix against $Z=R(k')$. The charge shortfall from $t|U_t|+\tau(k'-t)_+$ bounds the length of the prefix missing in $Z$. Summing the shortfalls over a mesh bounds the length missing in the whole specialization up to one mesh error. Only the original two-chain calculations and modular length identities enter this argument. A positive fixed sector weight may be divided out at the end. A place with weight tending to zero could hide a defect of length one in an aggregate estimate.

## Bottoms and the width progression

The property needed of a wall is an actual clear projection, in addition to the rank of a limiting kernel. Sorting against the source and then against the source plus a target cut proves both price inequalities for preimages. The extra allowance $\delta_L$ in the starting width has disappearance in rank by the identity projection and disappearance in the price calculation by these comparisons. The wall detector multiplies point-order errors by $M=4^L$. Use $M^{-3/2}$ there. The distinct $M^{-1/2}$ mesh of XI 157.13 is sufficient only for the subsequent single-profile test.

At each fixed progression one can choose a common matrix completion for all its widths at a given occurrence. The scalar changes use a single prime. The splitting shift is needed after the price integral is sampled on a grid. A priori bounding the price at the final width would make the grid bound depend on its own splitting shift. Instead compare the ordinary cost at $w+s_0$ with the adapted cost at $w$. Their difference increases with the cut and is at most the cost of the full box at $v+s_0$ by the two-prime inequality. Sample this difference first. With the grid chosen, bound the sum of its defects by $2F_1$ on the first $k$ entries by comparing through $2k$. This uses only the price at the second width. All selected quantities are fixed before the outer averaging, since each repeated comparison carries the reciprocal multiplicity and the unused axes have residual span one.

Finally choose price-attaining old representatives before the component degree extension. Joins of all predecessors force genuine endpoint inclusions. Their rank errors and prices vanish on the common inner filter. The upper and lower calls on $C/B^*$ are bounded by the old prices of $B^*$ and $C$, respectively. These calculations are in the total units already including the inverse carrier mass. For mixed copies use the filtration by the copy prefixes. The final degree may improve a support's cost. All signed subtractions occurred on the old chart and no continuity of the price on arbitrary representatives is needed.
