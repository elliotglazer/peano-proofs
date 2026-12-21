# Scalar dilation at finite pressures

## What I tried first

The previous reduction at b10:iwdilate separates a transpose from a change of the log origin. That leaves four directed inequalities, with a pressure on a width changing with the scale. A proof by taking a cheaper translate of a sharp comparison subspace has two problems. A rank-close translate can have a very different degree. Also a separate near optimizer at each scale gives no control of the penalty needed before a later multiplicative sort. The one-sided comparison in b10:iwdilation only asks to hold the receiving width fixed.

Work on the actual profile P including the wave's exponential factor. The origin q is central in the group of log positions and angles, R the exponential of the log coordinate. Put

    D_q P(y) = P(y⁻¹ q)/R(y).

The two masses of D_q P are ν(P)/q and μ(P). Applying it twice divides the height by q. The extra factor q of the height on input therefore disappears automatically. Testing an atom of height h at frequency r gives height rh/q at q/r and height h/q on the return to r. This sign check matters for noncommuting angular variables too, where the inverse belongs to the entire argument.

Only one design is needed. For μ(P)<u and ν(P)<qv compare

    P_{qv,B}(K_u(P)) ≤ q P_{u,b}(K_v(D_q P)) + e.

After subtracting from the appropriate rectangle center the error changes sign. Apply the design from qP to D_q(qP), then from there to P, with the second pressure coefficient in the middle kept fixed. The first coefficient can decrease from 2a to qa on the outside and from 2w to qw in the middle by monotonicity of G. The error is at most 3e. This calculation has no separate pressure test at a translated copy. At q=2 the two monotonicity steps are equalities.

## What must be chosen early

In one exchange write L=u+b and g=L/n. The packet on the first low band has mass g on an identity neighborhood U. First take two inner steps Q⁻ and Q of D_q P and positive frequency and vertical margins. At y=1 and xθ=q the margin in

    R(yθ)(P(yθ)−G(y)) > R(xθ)Q(x)

before G is inserted is q(D_q P(x)−Q(x)). The second margin comes from Q(xθ⁻¹)>Q⁻(x) near θ=1. Endpoint strips are discarded before sampling. On a bounded Lipschitz menu a single fine partition, a bound for the number of time endpoints and the same positive phase core work at every scale. A fixed lower volume bound for U comes from finite translates covering the compact group.

Choose n for g/κ(U) to fit strictly within those margins, and for the error of order vL/√n. This n precedes any decision about the actual focused heights. The later coefficient of the initial error d_X is at most

    (1+γ)n[μ(Q)+H′κ(supp Q)+Σ_V(H′+t_V)ε_V].

Here H′ is the tiny receiving height and ε_V the volume of an extra cover of the translated cell. After n is fixed this is below 1+nμ(Q). Thus B=ceil(2(1+nv)) works for all q in [1,2]. First compute the bound for the second exchange, then use it as b in the first exchange. Uniformity is only needed at this stage. The number of windows, the price slopes for individual cuts and the testing accuracy can depend on each actual scale. For a fixed-scale construction it suffices to work pointwise.

## One common geometric comparison

For a selected list of windows use the same low translation on both tapes T and C in each window. A rectangle is the sum of the low G cylinder on T and the low Q cylinder on C. J is the intersection of these rectangles. Their generic rank is never assumed unchanged under translation. Both inequalities estimate this one J. Varying the translation independently in the two estimates would leave the comparison unjustified.

For the lower estimate start at X⊗C + T⊗F where F is a finite-price high kernel on C of small codimension m′ near q. The two-step staircase cost uses the coefficient m′ on f(X). Direct subadditivity would give v instead, unbounded after division by m′. Tighten the previous low condition in one cell at a time. During each cell use a fixed long local target, the sum of the G cylinder and a high restriction on a buffered translate V⁺. The potential is the length of the current restriction modulo that target. On imposing S the fall of this potential pays the local loss of the short restriction modulo S, by projection of the old intersection with the long target. Each step costs only its own price and local comparison error. The initial potential is charged once per cell.

A naive estimate of the leakage at each step by td_X gives a divergent coefficient when the number of increments tends to infinity. Passing to the high coefficient quotient of colength at most H′κ(V⁺) supplies the missing factor. Taking the long target constant within the cell accounts for the absence of the step count in B. Every possible displacement within a small window bin can use a single V⁺ with strict room inside the high focus. This keeps the generic labels finite. Actual aligned subintervals still depend on the place.

The cap at the upper end is obtained by the same potential estimate starting at J∩(A⊗C) and imposing a full-mass low scalar band on T. Its final rank is negligible. This gives the lower price m|J∩(A⊗C)| up to the measured error even if there is no price for any completed interval of subobjects.

## Avoiding a quotient slope assumption

For the upper comparison let A be the high kernel near 1 of codimension m. A quotient of T by A might have a slope distribution one has not proved. Use a low scalar kernel Z of rank z close to m. The low band and the outer focus together have mass u on the disjoint union. This controls h=codim(A+Z) and k=|A∩Z| relative to m. On a separate long window the local Z condition gives the condition of A through duration nearly u. Applied to Y containing A⊗C, the simultaneous excess inequality with Z⊗C supplies the term −u(uv−|Y|). Adding the price of A⊗C converts this to u|Y∩(Z⊗C)| up to the explicit small relative errors.

Write D for a finite-price approximation to the right receiving kernel. Only a whole tensor call is now needed. Use two pairs of flags, pairing the Z flag with zero and separately zero with the D flag. The first tilted call at t≤u is at most z times the positive part of t. The second call has its slope changes on the strike interval [0,L]. The product call at u is bounded by z times the second call at u by summing over its slope increments. The first penalty vanishes on the intersection with Z⊗C. Combining the two nontrivial flags into one pair would give the wrong product objective.

There is an important asymmetry in the high approximation. Errors of order ζm on the outer side cost only a small relative error on the short upper windows. The error into the inner focus occurs in many long potentials. It has to be arbitrarily small after all heights and duration bounds are chosen. Enlarging the raw buffer by the entire narrow branch strip before choosing the height meets this requirement. The fixed constant for that enlargement multiplies the square of the height. A two-sided rank approximation whose price constant worsens with the final inner error would not suffice by itself.

## Finite alternatives in the window estimate

Choosing one window good for all future competitors by a union bound is circular. The number of competitors one might generate depends on the window count. Instead take a full candidate tree, one entry per prefix and per grid strike. Test changes to other entries, pairwise meets and joins, the bottom and all complete terminal terms. The sum of the incumbent objectives increases by at least ρ/4 at an accepted change, is bounded above and starts at zero. The exact upper bound on the number of rounds is known before enumerating the possible histories. Thus every term later compared can be included on one finite menu.

Select a new window using only the old incumbents at the inner strikes. Their price bound is independent of the tree size. The increase at an incumbent is at most vω+τ. At any changed term the extra loss is at most g times its rank displacement divided by m. Old scores at the adjacent strikes, tested at the join and meet of the two incumbents, pay for that last error. The finite envelopes have slopes in [0,v]. Their second differences sum to at most vg on any centered grid, and the difference of two such envelopes is v-Lipschitz. Averaging over ±ceil√n gives the asserted n-dependent error. In the small checks some increments were larger than the increase at the old incumbent. Omitting the discrete curvature correction fails even on a rank-two lattice.

## Costs at finite endpoints

Define F_p(X) by the infimum of f(Y)+pΔ(X,Y). Here p is a slope, unrelated to a prime in a local window. Exact submodularity survives by the joint contraction of the meet and join comparator. A specialization excess does not automatically survive. A concrete model has the five subspaces of the binary plane. Let R,A,B be the three lines. Specialize A to R while fixing every other space. Give R cost one, A and B cost zero, the two endpoints cost zero. The only nonzero pair defect is one on A and R. At p=1/2 the costs at those lines are zero and one half, so their cost defect cannot pay a full unit. This is a model of the order and pair inequalities used in that test, independent of an arithmetic realization.

Use near witnesses for both terms and pay 2D_sum times their total distance to the targets. This gives the extra 2D_sum(F_p(X)+F_p(Y))/p. For a staircase with factors X,F change the X factor first. Its coefficient in the displacement estimate is v−|F|. Changing F costs u−|X′|. The two resulting coefficient replacements cost at most 2F_p(X)F_p(F)/p. All upper bounds on the terms in the finite schedule are computed before this common slope. Increasing it has no effect on B or the proposal count. The distant candidate rejection estimate uses the excess on their union once per old entry.

## From separated crossings to two positive heights

An obstruction with full phase projections is that the common thick slot need not carry a commuting projection for every chosen angular label. The duration mesh admits another proof. For each part of a matched pair take the sum S of both sets of rectangles of heights t−z/l at successive prefix lengths z. Right after deleting the preceding prefix every surviving earlier-band rectangle fits in the other family at height t−z_previous/l by a single one-height crossing. This gives an upper left sum for |S|. Caps by the two inputs of heights a,b give lower right sums. Adding the overlap to the difference of these three areas bounds the missing rank of S modulo the inputs. Their integral difference is −lab for t=a+b. Only the full unphased intersection needs an upper bound. Directness on the sending side bounds the sum of all the part intersections. The estimate survives arbitrary refinements in phase with no factor for the number of pieces.

The available separated comparison only maps a sending set away from a receiving set at positive distance. For a prescribed compact output core and a fixed positive gap use J concentric shells. For each shell take just two sending parts, inside and outside, and two complementary receiving parts around the rotated core. The separated comparisons apply to both directions of this partition after ignoring the one sending shell. These shells are disjoint. Sum their losses on each mesh pair and divide by J after the duration mesh is fixed. The additional term is at most the whole packet length divided by J for each pair. It holds even at atoms and with a varying rotation. No conditional estimate for the measure of the selected seam enters. Trimming the core uses the fixed marginal laws and the right-invariant chart strips. This requires one compatible system of actual embeddings, restriction and evaluation throughout.

## A late-place alternative to the curved-triangle proof

The original upper overlap argument treats arbitrary primes and durations. Here the normalized duration D is fixed before the prime. Let P=log p and δ=P/p. For high thickness b and slack σ choose S between P(b+σ/2) and P(b+σ). The high vanishing through l(S−bP) covers δD at every sufficiently late p. Thus the intersection of the two packets is killed on that duration. One upper kernel estimate on the low packet is enough.

For two filtered maps φ then ψ between equal-rank interval systems, the kernel on duration s+t of their composite is at least the kernel of φ on the suffix s plus the kernel of ψ on the prefix t. In fact the image of φ meets the prefix in length rt−k_φ(s+t)+k_φ(s). Modular intersection with the prefix kernel and pullback give the result. The inequality uses different durations. At equal durations ordinary subadditivity goes the other way.

Repeat the same low radix n times on an identified chain. The preceding lower estimate on the composite and the upper endpoint determinant loss nSM+B give a scaled bound SM/δ+B/(nδ). Here M≤aℓL_+/p. Take n only after the prime, one-step width and the fixed additive constant. This needs neither an infinite offset nor degrees of the intervening terms. Generic invertibility, compatibility of the embedded packets with radices, strict interval maps and the whole low endpoint bound remain arithmetic inputs. A local bound for one prime suffices for this overlap. The all-places excess estimate used to reject windows is stronger.

The finite image estimate b06:zimage on the whole low box gives a convenient source of the endpoint bound. Use the exact linear coefficient m e^ℓ V with m=aℓ, and charge the additive error C_*Va² to B. The lower-depth test deriving that estimate may be at a fixed auxiliary prime. The vanishing which kills the high packet and the kernel length in the composite calculation still concern the actual late prime. These are different uses of radix comparisons.

## Remaining mathematical boundary

This transfer proves the scalar step on successful numerical presentations. The local rotations, separated rank tests, elementary cost and determinant readings must occur with the same placements and pressure references. The auxiliary numerical menu has to admit the later finite tests on those placements. Bounded ordinary matrices supply the ordinary comparison theory under their own hypotheses. They do not by themselves give the charged slot realization or establish the other row and coefficient assumptions of b10:iwupper.
