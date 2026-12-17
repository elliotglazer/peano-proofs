# Arrangement-sensitive square-pair recurrence for unate off-diagonal fibers

## Statement

In the binary ordered-square graph, suppose membership in A is unate in the off-diagonal coordinates, with one sign profile shared across all fixed diagonal words. In other words, each off-diagonal cell has a specified worst bit, and changing that bit to its opposite never destroys membership, regardless of all the other bits (no monotonicity on diagonals is assumed). If A has fixed positive density, then it contains a legal square pair for all sufficiently large site sets. The bound is uniform in the sign profile. The same holds if the diagonal words fall in at most J classes, with a separate sign profile on each class, by retaining the class carrying at least a 1/J fraction of the family. The symmetric model is included. This is not a histogram assumption: these functions can distinguish arbitrary arrangements and specific cells.

More quantitatively, fix m,L>=1, N>=mL, alpha_m=2^{-m} binom(m,floor(m/2)), and p=2^{-m(m-1)} for ordered arrays (p=2^{-binom(m,2)} in the symmetric case). A pair-free unate family has density at most

    alpha_m + (1-p)^L.

The argument uses only elementary finite probability and Sperner, not polynomial recurrence.

## Common exterior from a random worst-bit clique

Sample the entire off-diagonal word z uniformly. In each of L disjoint m-site windows, the event that *every* internal off-diagonal bit is its prescribed worst value has probability p, independently between windows. If success occurs, fix one successful window U depending only on z. For a pair-free family, the set of diagonal words accepted at that z has density at most alpha_m: if it were larger, freezing the diagonal exterior of U would give a fiber with two comparable diagonal words a<b by the antichain bound. Write B for their differing sites. Starting at the common off-diagonal word z, overwrite the off-diagonal bits internal to B by 0 at the lower endpoint and by 1 at the upper endpoint. Both changes only improve bits relative to the worst-bit profile, and hence preserve membership. Outside B squared nothing changes. This contradicts pair-freeness. On the event of no successful window we use only the trivial diagonal-density bound 1. Averaging proves the estimate. For each fixed density choose m with alpha_m smaller than half the density, then L so (1-p)^L is smaller than half.

For J possible profiles, discard all diagonal classes but one whose intersection with the family has density at least delta/J. The new indicator remains unate off the diagonal with that class's profile because the discarded diagonal words have identically zero fibers.

## General-family consequence: bidirectional influence in every large window

Let f be *any* pair-free indicator of density delta. For a prescribed worst value w_e at off-diagonal coordinate e define

    rho_e(w_e) = Pr_other_bits[ f(e=w_e)=1 and f(e=1-w_e)=0 ].

Fix any W of size mL and any sign profile on its internal off-diagonal cells, which have count K. Condition on everything outside W squared. For each diagonal fiber h, use its unate minorant: at x, take the minimum of h over all y above x in the chosen product order. If h is already unate the minorant equals h. If not, a monotonicity violation must occur along some oriented single-bit edge, since order intervals have monotone paths. Then sum_e rho_e(h) >= 2^{1-K}, and the average loss of the minorant is at most 1. Averaging over the conditioning, the loss is therefore at most 2^{K-1} sum_e rho_e(w_e). The minorant is pair-free and unate within W, so

    sum_{e internal to W, off-diagonal} rho_e(w_e)
        >= 2^{1-K} [delta-alpha_m-(1-p)^L].

Minimize the left side coordinatewise. Writing I_e for the ordinary influence and hat f({e}) for the real Walsh coefficient in the uniform cube, the sum becomes

    sum_e [ I_e/2 - |hat f({e})| ],

because rho_e(0)+rho_e(1)=I_e and their difference has absolute value 2|hat f({e})|. This strengthens the [mixed-influence dichotomy](mixed-influence-dichotomy-2026-12-17.md) by identifying the portion which cannot be made monotone by any sign choices. More directly the proof also works for profiles chosen separately for each fixed exterior, with the conditional costs averaged. It still does not turn bidirectional influence into a correlating phase. Parity gates generally have bidirectional influence, so the [relative-variance proof](arbitrary-diagonal-chain-2026-12-17.md) is a separate relevant ingredient, not implied by this bound.

## Extension: finitely many global linear parity gates

Fix at most k linear forms L on the off-diagonal bits, choose pivot coordinates whose columns form a basis of the image of L, and represent each parity fiber by its remaining free bits. For each feasible signature p, suppose the family, on the fiber L=p, is unate in those free bits, with one common profile over the diagonal words (or at most J profiles as above). Then there is a legal square pair at every fixed positive density for sufficiently many sites, uniformly in the forms and profiles.

Choose a signature with conditional density >=delta, and if needed retain a diagonal class of conditional density >=delta/J. Conditional on the signature, all free bits are independent fair bits and the pivots are their uniquely determined functions. Remove from consideration the at most 2k sites incident to any pivot. Color the remaining unordered pairs by the pair of column vectors of L on their two orientations (one vector in the symmetric setting). A finite Ramsey reservoir has a constant such color, hence fixed columns of L in each orientation. In that reservoir repeat the worst-bit clique argument with L disjoint windows of size m (here the number of windows is a numerical parameter, not the linear map). When extracting comparable diagonals, split them by diagonal weight modulo 4, so that absence of a suitable pair bounds the diagonal density by 4 alpha_m instead of alpha_m. Then |B| is a multiple of four. Each orientation internal to B has binom(|B|,2) cells, an even number, with a common column. Every modified cell starts at its worst value; the two proposed endpoints set all those cells to zero and one. Both changes preserve the signature if the Ramsey coloring includes the two worst bits from the start: then the worst bit is constant in each orientation on the reservoir, so the change from worst to either all-zero or all-one toggles either all or none of an orientation. Its syndrome is zero because the number toggled is even. The pivots stay unchanged, so the produced pair is legal in the original coordinates, not just in the free-coordinate chart.

Thus the Ramsey coloring should include the two worst bits from the start. Apart from the finite Ramsey selection and removal of pivot sites, the conditional density bound is 4 alpha_m+(1-p_0)^L, with p_0=2^{-m(m-1)} (or its symmetric analogue). In contrast to an arbitrary phase-conditioned inverse theorem, the conclusion uses the genuine fixed unateness of the free-coordinate fibers.
