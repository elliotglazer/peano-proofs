# Integral rotations and recovery through the common shift

Argument (`teams/11/action.tex`) · Author review (`teams/11/action-review.md`) · Finite examples (`teams/11/action-check.py`)

## What has to be compared

The application uses a vertical action on actual restriction diagrams. A comparison of dimensions on the generic slot can easily miss the necessary arithmetic statement. For example an identification with an almost invertible map of lattices can still leave a large torsion cokernel. The order that worked was to make the approximate maps in an exact category where the kernel and cokernel have their own degree formulas. Only then pass to the limit. Keep the old packet and phase predicates as subobjects, and check the actions on those subobjects separately.

The three factors to keep distinct are the neutral carrier $F$ of the vertical rotations, the neutral factors $J_t$ after activation on each line, and the passive ordinary horizontal markers. An arithmetic comparison involving two occurrences of a vertical position must specify whether the occurrence is shared or a repeated tensor position. A single rank-one factor need not be canonically the unit. No contraction $F\otimes F\to F$ is used.

## From tape evaluations to bundle maps

In a full restriction family the rank at width one on the tape is the multiplier $\rho$. On a box of log length $\ell$ and thickness $h$ this gives rank $\rho h\ell$ and degree $\rho D_B(w)$ at signed width $w$. The proof of **b11e:family** uses exactness at every vertex, including the designated windows. The preliminary upper estimate for a subdiagram can deteriorate by a parent to child rank ratio. The key point of **b19r:hered** is that one can apply the scalar profile comparison at this step with that finite ratio. Every child of positive rank then has the same affine slope and an intercept bounded below by the common intercept. The weighted average is fixed. Hence there is no deterioration in the final formula.

For a proposed generic slot map $g$ induced by an integral tape map at large widths, project the tape graph by the two evaluations. At width $u$ its loss $p(g_u)$ is at most the source evaluation loss, since the kernel is itself an integral graph on the evaluation kernel. To go back to $w$ use two distinct prime increases. The common column on the target is saturated since the possible obstruction injects into both primary cokernels. Thus $p(g_w)\le2p(g_u)$. The choice of the source fullness bound precedes the choice of $u$. This proves **b11e:descent**. It would be unjustified to carry a small loss back along a single general isogeny without an estimate for its inverse.

## The rotation comparison on arithmetic objects

In the argument of **b07:f-factor** the linear operations are injection, surjection and another injection. Hence these can be checked in the full restriction category by testing a single positive vertex. Four lengths within $K/m$ of a common number bound the sum of the three defects by $6K/m$. This also bounds the defect of the composite. For the shift of a mesh of points spaced $1/\Delta$ on each coordinate in $[-m,m]$, the lost fraction on each side is at most

\[
   \sum_i\frac{\Delta|h_i|}{2m\Delta+1}.
\]

This is uniform in the common denominator. There is no demand that an element of the ambient rank category have an integral approximate inverse at each mesh. The inverse in **b11e:carrier** is obtained only after passage to the limit of the kernel and cokernel sequences.

The small-object calculation is worth retaining even when admissibility is known. At a vertex of rank scale $x_V$ and degree scale $c_V$, a full object of multiplier $\delta$ has absolute first moment at most
$\delta(|c_V|+2b_Vx_V)$,
using the fixed lower slope bound $-b_V$. Its graph error at duration $a$ is at most $2ax_V\delta$. All fixed diagrams can therefore be compared at once after charging actual multiplicities.

For the switched actions use the integral coset projections on tapes from **b20b:coset**. They are the appropriate projections because the coset is invariant under every old crossing. For a partition $C$ use $\sum_C e_C A_{q_C} e_C$ with rational quaternion choices. Every relation follows by orthogonality and the constant-choice relation. The final approximation acts on a fixed family, since one choice of coefficient basis in **b07:f-rotate** works for every required rational unit. Approximation of the measured real coefficients is sufficient. Convergence in rank of varying rational section maps as functions of those coefficients is not established or used.

## Where the old predicates enter

A single dual point packet at residual depth $b$ on the column $v$ is controlled where $B'-bvv^{\mathsf T}>0$. Start the presentation at the offset $bvv^{\mathsf T}$. The annihilator module then sees the effective width given by the grid variable. The ambient and quotient presentations use the same old maps. Moving forward by a positive square never leaves the strict range once inside it. Below or at the endpoint the annihilator is zero.

Specializing a generic intersection by intersecting the reductions could enlarge it. In **b11e:packets** the one-sided inclusion at each matrix gives the sign of the discrepancy. On a small square grid the generic and local rank polynomials have matching averages. This forces every discrepancy to vanish. Interpolation on the positive witness domain gives the same result at the linked terms. This is important for seeing the action on the projected cone, even though the full ambient maps are already integral.

For receiving slots **b11e:receive** takes the strict supports and computes their intersection before any later possible price decrease. The bound from the first three prices is $h_1(A)+h_1(B)-h_1(A+B)$. Compare the resulting actual intersection $J_t$ at one width $w$ and return to the desired width by subtracting $(w-w_0)\bar\nu|J_t|$. The incoming payment involves exactly this rank. Approximating the rectangle before cancellation would introduce the large width into the error term.

## Stable predicates on actual intervals

For $B\subset A$ in $V$ put $X=A\cap L$, $Y=B\cap L$ and $Z=(X+B)/B$. At duration $a$ write $[\,]$ for reduction, and let $e_A=\ell([A]\cap[L])-a|X|$ and similarly $e_B$. In the quotient the projected $[X]$ lies in both $[Z]$ and the computed projection $(([A]\cap[L])+[B])/[B]$. Its two colengths are bounded by $e_B,e_A$, respectively. Both endpoints matter.

A small example uses the associated graded map for a line $H$ in a plane over the binary field. Two distinct lines transverse to $H$ have the same reduction. With these lines as $A,L$ and $B=0$ the upper defect is one. With $A$ the plane and the transverse lines as $B,L$ the lower defect is one. Each example has the other defect zero and the distance equal to the sum. Thus ignoring either endpoint can give the wrong local statement.

In the application the inducing code endpoints are only close in rank to clear ones, and their ambient $C$ can have unbounded rank. Lifting the comparison to preimages and clamping once gives at most $3a|S|\varepsilon$ for the projected cut, with $\varepsilon$ the sum of endpoint errors and $S$ the original slot. There is no factor $|C|$. The generic comparison relation need not specialize exactly at each index. Its specialization and the local comparison both contain the projection of the reduced generic upper intersection. Bounding the discrepancies there by the two endpoint distances is enough. A fresh prime undoes the common increasing displacement away from the requested primes. Recovery of degree need not use the original sequence of representatives, since their distance to the recovering sequence tends to zero and the duration is fixed.

The assertion on local graphs follows by applying this argument to the stable graph itself. The lower bound on the new degree is already the whole source degree, because the old graph projects isomorphically to the source and commutes with masks. Projection gives the reverse inequality. This checks integrality and the actual action in one calculation.

The return requires an extra comparison at a designated interval that can see several prime parts at once. For a fixed list assign each source its multiplicity, including any tensor rank on the clear code interval. If the total weighted length is $D$, the sum over $m$ possible fresh primes of the weighted kernel lengths is at most $D$ by primary disjointness. One choice costs at most $2D/m$ including cokernels. Every stable predicate loses at most the ambient amount under restriction, and its image has the same deficit in the indicated target predicate by equality of the two lengths. This proves **b11e:additional**. The order of choices matters when $D$ can grow with the code.

## A stronger equality before the limit

The interval projection after **b23:induced** has a stated lower bound in degree. At a fixed index the proof supplies more. Write $L_0=C\otimes L$, $X_Y=\widehat Y\cap L_0$. For each $Y$ use the estimated degree on the projected saturation $(\widehat Y+L_0)/L_0$ as well as the intersection. These two upper bounds add up to $d(\widehat Y)$. Supermodularity gives the reverse inequality. Thus the pair $\widehat Y,L_0$ has zero excess. Put $U=X_A+\widehat B$. The key identity is

\[
    U\cap L_0=X_A,\qquad U+L_0=\widehat B+L_0 .
\]

Supermodularity on $U,L_0$ now gives precisely the upper bound needed to force $d(U)-d(\widehat B)=d(X_A)-d(X_B)$. This proves **b11e:grid**. In this particular construction the local errors at the original endpoints are zero even before their replacement. The rough error comparison remains useful for descriptions by nearby representatives.

It would still be unsafe to deduce arbitrary limiting equality. Consider just the supermodular degree on a plane that is $-1$ on every line and zero on the whole plane and zero object. Scale all ranks by $1/n$. The ambient slopes are zero and a subline has slope $-n$, while its quotient has slope $n$. The subline disappears in the rank limit and leaves a degree discrepancy of one. This is a counterexample to the inference from an admissible ambient and a finite degree comparison alone. It does not exhibit such a defect on the constructed restriction systems.

## Exact recovery on the full maps

To recover the degrees of genuine diagram kernels and images after the shift, change the scalar tape parameter. With displacement $c$ at line $t$, set $u=w+t$ and $b=c-t$. Then $W=u+b=w+c$ is exactly the large width already in use for this line. The data about its code $A/B$ are precisely the small errors for sections at $b$. Check also $N(B,b+s)\to0$ by using $s-t$ in the original displacement condition. Use the auxiliary tape

\[
 T_{*,t}(u)=\Gamma_{u+b}(A)/\Gamma_{u+b}(B),\qquad u\ge0 .
\]

The argument for periods, complementary exponents, sharp depths and scalar fullness on the zero line now applies at this fixed $t$. Each old integral full map which respects the masks carries each source section into the target section by the largest-cut characterization. The ratio of multipliers is fixed for that comparison. The quotient maps are consequently integral and intertwine evaluation on the shifted widths. Since the induced slots are full restrictions at $u$, the hereditary degree formula gives their kernel and image degrees exactly. This works on negative values of $u$ as well by using the slots of the same family. It never uses a negative tape. There is no need for an arrow on tapes between two different twists.

Comparing this degree calculation to the finite equality for the projected stable representatives gives both tails by **b23:recoverboth**. This is the reason for proceeding through the auxiliary full diagrams. In a general stable cut there may be no tape maps that could play this role. For such a cut one can instead apply **b11e:pair**. It controls the possible degree gain using old excesses on pairs whose sum and intersection are already recovered. Approximate disjoint partners suffice when the degree and rank errors go to zero. Take the cutoff on the new ambient negative call before making the missing rank small.

A further extension uses the original common profile transposition on a whole short exact sequence. It identifies all the large-width normalized tape-kernel degrees by equality of calls against the same reference. The profile loss tends to zero by comparison with the box. The profile slot degrees have common affine slope and therefore common intercept. This remains true on every requested twist. For a regular profile kernel the first arrow is strict by restriction of the strict whole-box inclusion. Pullback of the profile kernel follows by testing on simple profiles and then passing by contraction. Subtraction gives the other ranks. Now the additive degree identity makes the remaining map an isomorphism onto its image with the correct quotient structure. The profile quotients and grades follow in that order. This step in **b11e:three** would lose essential information if one started with an arbitrary generically exact complex of bundles and only an alternating degree identity.

## What is and is not transferred from the placement

The real evaluations on the original measured words are input to **b11e:links**. On those words one can keep the section matrices and coset projectors as clear constants in the matched action. The unit translations commute with their positive primitive formulas, including preimages through the strict links. A common scalar displacement is chosen after the lower endpoints of the finite presentation. Mixed comparisons use the prescribed original common readings before the inner limit. No invariance of every competitor in a later mixed limit is required. Distinct marker factors added for the tests stay external to the coordinates defining the old cuts.

The results identify the active and receiving actions under the earlier arithmetic hypotheses. The simultaneous comparison of the original regular letters, their charged inequalities, connected Gram lower bounds, and aligned horizontal reference data remains a separate input. Full map recovery only needs its indicated line and old profile data. Neither the phase change nor the auxiliary tape proves those earlier calibration assertions.
