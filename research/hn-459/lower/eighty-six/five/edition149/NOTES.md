# Mathematical record of the lower bound

The [article](lower.tex) incorporates two related calculations. The first studies a four-colouring of a candidate six-chromatic set. The second estimates the largest possible number of unit distances on a small point set. No step passes information from the point set in the first calculation to the second apart from its order and number of unit pairs.

## Why restrict the random variable?

The original four-edge exclusion shows that every off-boundary placement has at least four bad edges, and that exactly four require two forced edges. The correct variable to integrate is therefore the count of isolated forced edges multiplied by the indicator of exactly four bad edges. For larger counts the first summand in the score alone suffices. Keeping the indicator allows a cap on the probability of a single hit at a completion.

In the relevant cell interior, all bad neighbours of the completion lie inside its own cell. When exactly four edges are bad, those neighbours consist of one point if the completion is active. Indeed the only alternative would make that edge part of an active triangle, contrary to the same-cell exclusion. The list of potential ray directions on either side meets the angular window in one point or none. Bounding the two signs separately is safe even though a placement counted on one side might be active on the other.

The [original single-ray note](../singlehit/NOTES.md) uses a coarser grid and produces 467 unit pairs. With 600 bins on each side, the two maxima on the new mesh occur on lists with bin indices $(97,98,100,121,169)$ and $(112,113,117,146,196,261)$. These are optima of a relaxation. Lists belonging to different signs or bins need not come from one planar graph. In estimating one bin the lower test uses the **left** endpoint of the preceding occupied bin and the upper test the **right** endpoint of the following occupied bin. Using the opposite endpoints could exclude actual configurations.

## Where the second pair comes from

At a fixed end of a triangular segment we are free to choose a different competing chain for each base. Rays within one competing chain produce disjoint events. Rays from different competing chains can overlap. The valid operation is to maximize the sum for a single chain and then average the two ends. There is no simultaneous requirement on how another base is charged. This gives a directed maximum, a new packing bound for low-loss directions, and stronger estimates on subsets with several two-chains. The [working record](../ordered/NOTES.md) explains the thresholds, five-chain pruning, and the two recurrences.

Using 467 unit pairs and the largest price sum 228807 gives
$$
  467\frac{10270161}{10^9}
  +\frac{228807}{2000}\frac{1779531}{10^9}
  =5-\frac{500476483}{2000000000000}.
$$
A one-pair increase in the first term alone exhausts this margin. Further progress on the pair count requires a stronger estimate.

## The upper estimate on 86 points

For every short diagonal in a unit rhombus the other diagonal has length $\sqrt{4-r^2}$. Using the shorter one in the pair check avoids poor control near $r=2$. Rescaling the radial and angular terms leaves the products $A_j a_j/N$ and $B_k b_k/D_k$ unchanged, so every two-variable kernel value and its verification can be retained. The changed squared terms and the contribution of the exceptional unit row must still be recomputed.

The first experiments searched for independent positive scale factors by smoothing a minimum over a mesh of distances. The [exploratory script](search86.py) is a reconstruction of that modification of the earlier search. The [sample output](search86.txt) compares one numerical search with the simpler common scale retained for certification. Optional reproduction uses the following command with a checkout root matching the source pins.

~~~text
python -B edition149/search86.py ROOT
~~~

Its floating-point minima have no evidentiary role. The exact choices are $\tau=9775/10000$, $(u_1,u_2)=(64257,158205)/10000$, $\eta=-337/10000$ and $\beta=-1757/500$. The old interpolation table, denominators 83 and 42 and angular signs are unchanged. In contrast $D_k$ is 85 at even indices and 43 at odd indices, and $A_j$ is $86\tau R_j$. The [rational calculation](cap86.py) gives
$$
   D(n)=\frac{49968871}{100000000}n-\frac{21125540319}{4648000000}.
$$

Choosing $5n+42$ as the upper bound permits induction by discarding vertices of degree at most five. Thus only a minimal exception of minimum degree at least six has to be excluded. The conference crossing inequality alone suffices. At small orders its margin is at least $358/9$, and at large diameter it is at least $4552/9$. For $81\le n\le86$ the close-diameter certificate gives a difference above the crossing bound that is concave in $n$. At 86 and 473 unit pairs that difference is $2741481348829/1045800000000>2$. The positivity of $D$ then excludes larger edge counts.

At 86 points and 472 pairs, the distance lower estimate falls short even against the journal crossing bound by $5290884378793/130725000000$. Accordingly neither this computation nor the location of the optimum of the degree recurrence establishes that 87 points are necessary.
