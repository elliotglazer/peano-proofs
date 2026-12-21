# Working notes on using one ordinary law

The lower and upper rank comparisons may use the same letter with several different scores, masks and changes of placement. There are three stages in the calculation. First one fixes the allowable expressions and the comparisons that need asymptotic bounds. Then one chooses the integer t and constructs the finite matrices. Finally one selects the actual sectors, with no computable degree cutoff assumed for an auxiliary row. The paper (`ordinary.pdf`) separates these stages in §10. See the [original calculations](../teams/13/w-pressure-notes.md) and the [shell argument](../teams/09/source-window-notes.md).

## Distances far from the label

The direct exponential sum estimate with all the sites uses the width W of the whole system. With an error term exp(−γD/(tW)) that loses the cutoff t² when a remote position is proportional to t. There is no reason for a remote leg to participate in the summation if the added coefficient can be read from a letter held at a known site.

Attach one common diagonal just to the sites of the new legs and the holding. The default branch carries the truncated tensor. Every other branch projects all new legs onto the all-zero coefficient and sends it to the omitted index. The holding multiplies by the corresponding coefficient without erasing its letter. Thus all old degree totals and all score histograms on the old legs survive. This gives the local width in Lemma 7.1 (`ordinary.pdf#page=28`). In applying this argument the actual label must still be accessible. A projection followed by a sum over labels can cause cancellation. See the counterexample in §14.1, where two opposite series cancel at every positive degree. Changing one of their coefficients by a nonunit makes every positive degree visible.

## Why a small degree penalty helps only in one direction

At a known price cap C and a zero-degree rate at least −B, subtracting λ times mean degree excludes all means above (C+B)/λ. This gives a continuous approximation with a finite power cutoff at each λ. For a rejected upper constraint one λ works simultaneously for the entire closed domain by compactness, even if no fixed λ approximates the pressure at every point. In fact the functions min(1,dx) on the unit interval have a discontinuous supremum. At x=1/(2h), subtracting d/h leaves the maximum zero, while the original supremum is one. A strict lower test instead keeps the actual finite witness. These are the distinct uses in §8 (`ordinary.pdf#page=30`).

## Keeping all the component supports

Transport of empirical weights alone preserves component totals and may assign a path to a component giving one of its prefixes zero mass. At one depth, partition an interval for each leaf into the component masses of the first split. Repeat for every split on that same interval. The common subdivision gives joint labels on that leaf. Sum these masses upward. Choosing independent partitions also at the parent can contradict the child equations, even if every single split has the correct marginal. A single closed choice applied to all finite depths gives consistent joint masses. This step does not ask for joint independence. Further joint label restrictions would require their own feasibility argument.

The proof in Lemma 10.1 (`ordinary.pdf#page=38`) and the independent component argument (`teams/04/closed-audit-choice.tex`) use this same construction. At positive rational split weights one can keep a rational joint table on exactly the old positive support by solving the rational marginal equations. Irrational weights can force irrational empirical masses, even for two points.

## Arithmetic effect

In Theorem 10.2 (`ordinary.pdf#page=39`) the law, sample and all local signs used in a simultaneous test concern one index. The number record contains the actual witnessed lower rates. Every further upper inequality remains on the closed tree, so no list of all true comparisons is assumed. The extra argument in Corollary 10.3 can lie in a single later block. In §§13 and 14 signed integrals can be measured again on a chosen law by resampling. The original chosen paths continue to have their individual values. There is no conclusion that their empirical averages integrate an unknown future test.

The arithmetic use still needs agreement between the letter used for a charged comparison, its measured ordinary law and the graph defining a later subquotient. Equation (11.4) and the following local requirements retain that issue.
