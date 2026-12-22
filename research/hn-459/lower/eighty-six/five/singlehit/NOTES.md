# Research record on the single-hit calculation

## Why restricting the score helps

The inequality $X+F/2\ge5$ asks nothing of $F$ once $X\ge5$. Setting the counted quantity to zero there frees us to impose the complete four-edge structure on any term which is counted. In particular an active equilateral completion in the inner strip has only same-cell incident bad edges. Two of them would belong to the bad triangle, impossible by the same-cell exclusion. This permits a bound on the event of **exactly one** unit ray hitting a cell.

The old active-volume bound was $0.345 B_*$. Discarding outer regions where no direction is active still permits all available directions to hit together. The new bound instead uses the direction of a single hit, together with a direction on each side which must miss. The old volume was too large at higher degrees and the new bound is uniform in those degrees.

## Angular variables

The representative upper apex has displacement $(U,V/\sqrt3)$ with $U>1/3$. A ray back towards its own cell makes angle $\pi+\epsilon\psi$ with the horizontal, where $\psi=z+\epsilon\theta$. For fixed horizontal data it can hit only for $\psi$ between $\arccos(U+w/2)$ and $\pi/3$. The vertical constraint is monotone on that interval. This gives one interval of possible $z$ for each sign. Allowing the optimal set of angles to be unrelated for the two signs is an upper bound. Reflected base inclinations are covered as well because the uniform estimate applies to every list of ray directions.

A floating calculation motivated the angular grid. One prototype used the right edge of the preceding occupied bin as its lower cutoff. That cutoff was too strong, since the true ray could lie anywhere in its bin. The corrected test uses the left edge. In the successor bin the correct upper cutoff is the right edge. A quarter-degree mesh with 512 by 16 radial rectangles gives an upper bound of $247825$ millionths. Its two maximizing lists in this enclosure have indices

* $48,49,50,51,62,85$ for the positive side,
* $55,56,57,59,74,99,131$ for the negative side.

These lists are upper-bound diagnostics. No claim of geometric attainability is made. The second replay searches both horizontal cutoffs by bisection, orders and sums the interval rows by those cutoffs, then runs the recurrence backwards. Both raw optima agree with the forward calculation.

## From four chains to five

The former four-subset bound permits each four-subset of length-two chains to choose a different alignment. Summing over larger subsets restores part of the lost compatibility. The first trials included homogeneous subsets up to eight and several interpolation knots. The proof needs only one five-chain estimate at $\lambda=1/8$. It suffices to test for a putative total exceeding $0.56$, since one of the five incident sums would exceed $0.224$. For the last two angles the alternate enumeration checks every ordered completion after this single preliminary filter. The largest value it finds is $55997114$ in units of $10^{-8}$. The filter discards possible totals below the target, so this diagnostic need not be the global optimum.

A useful warning is that the resulting $0.336$ is an average over all length-two quartets within a collection of size at least five. Applying that number to a lone quartet is unjustified. In the price calculation the test $n_2\ge5$ appears in both enumerations. An early implementation reused the band coefficient variable as an angle index. The input check rejected that version before any degree calculation. The coefficient is now retained separately.

## Scope

The estimated score is at most $4.998417295206$ when $m\le466$. Inserting $467$ in the same two terms would exceed five even before enlarging the degree budget. Thus this estimate alone stops at $467$ unit pairs. An improved vertex bound would need more information. The present certificate makes no claim of 87 vertices.
