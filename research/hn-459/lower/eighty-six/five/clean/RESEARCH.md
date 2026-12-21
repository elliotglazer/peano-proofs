# Research notes on the first 465-pair obstruction

[Earlier attempts at 86 vertices](../bands/RESEARCH.md) · [Pair argument](pairs466.tex) · [Standalone paper](combination/lower.tex) · [Verification](REVIEW.md)

## Where the preceding method stops

For a minimal counterexample with 85 vertices, the earlier distance argument leaves $459\le m\le464$. The [first 86-vertex draft](../bands/lower86.tex) uses an angular bound on the quantity
\[
 X+\tfrac12F_0,\qquad
 F_0=\#\{\text{bad bases with an active equilateral completion}\}.
\]
It prices all such completions via an affine function of the sum of degree squares. This is sufficient on those six possible edge counts. Substitution at 465 with the same coefficients produces a mean above five. The original calculation retains this [negative control](../bands/audit.py). A new target asking for $m\ge466$ without any assumption on the order makes this harder. At 465 edges, minimum degree only gives order at most 186.

On the scale $p=10270161/10^9$, $p_*=1779531/10^9$, the required upper bound in units before multiplying by $p_*/2$ is
\[
      \frac{2(5-465p)}{p_*}
        =\frac{2(5\cdot10^9-465\cdot10270161)}{1779531}.
\]
The eventual estimate is $250786/1000$. A partition of the base-volume domain into more flexible angular strips alone did not provide adequate room in the preliminary numerical searches. Those searches only guided the choice of an argument. No floating-point optimizer output is used by the proof.

## Finding a smaller charge

The implication from four bad edges to two forced ones is the only reason for the coefficient $1/2$ above. When $X\ge5$ the extra statistic need only be nonnegative. Thus one should count a more restrictive subset of the forced edges, provided two such edges remain for $X=4$.

I first tried to force a third active triangle. A limited search at exactly two forced edges retained 122 coloured incidence graphs, 466 markings and 2,521 unresolved tests at a small subdivision budget. This cannot certify the claim. Nor are the unresolved boxes realizations. The more useful observation was that the nonmatching cases alone admit an extremely short exclusion. When the number of forced edges is at least two, run just the graph and witness steps on the two nonmatching triangle-free path lists. There is exactly one surviving coloured graph. Its central two monochromatic rays have to be opposite and both intercell. This violates the width of the cells they would have to reach. The [small graph record](matching.txt) preserves the adjacency masks and the colour word.

Thus at $X=4$ a second bad ray at the end of a bad base lies in the same chain. A ray from a different chain to either end cell rules out a charge on that base. The other end cell matters. Keeping only the original cell loses part of the exclusion. If the initial endpoint has $k$ chains, fix the one giving the base, and for each of the other $k-1$ chains sum the disjoint competing rays. The union contains their average. One more averaging over the two ends avoids any multiple subtraction. This leads to
\[
       C'_x-Z_x/2
       \ \le\ \min\{C_x-Z_x/2,\ 0.345 t_x\}.
\]
Here $C_x$ accounts for the activation of apices, $Z_x$ for endpoint exclusions and $t_x$ counts triangles. The two sides of the minimum come from different upper estimates for the same contribution. Charging the cap separately for every ray would defeat its purpose.

The outside cost must use the complement of the chosen apex region. Subtracting an unrestricted endpoint event from a charge for the outside region can over-subtract. The [endpoint calculation](endpoint.py) therefore takes inner intervals for the competitor and outer intervals for the region. The apex-ray integral uses upper intervals instead. Opposite rounding directions are essential. The signed base reflection for this calculation fixes its initial end. It exchanges the two marks and negates the ray angle. This is a different change of variables from reflection and reversal at a fixed apex.

## Mixing chain counts and degrees

The price for a pair of chains has a positive term and a subtractive term multiplied by $1/(k-1)$. For four chains at a time, the maximum of a sum of such prices is convex in the multiplier. I used the five knots $1/3,1/5,1/8,1/14,0$ and interpolated upwards. The two- and three-chain cases have their own exact multipliers, and a single chain has zero inside-ray cost by direct evaluation. This makes the [angular table](maxima.txt) independent of the vertex degree. Averaging the four-chain estimates divides by the number of subsets containing a given pair, not the number of all subsets.

One cannot optimize the sum of the resulting prices by allowing a few very large degrees without controlling how many neighbours can be shared. For a prefix of $r$ largest degrees let $z_x$ count the neighbours of $x$ among that prefix. The common-neighbour bound gives $\sum_x z_x(z_x-1)\le2r(r-1)$. I considered also combining $\sum_x z_xd_x$ with a variance bound for the degrees. The integer tangent inequalities already suffice and have no dependence on a crossing estimate. Using just the first 16 tangents permits the [finite degree recurrence](degrees.py). The independent recurrence in [checks.py](checks.py) extends to the full length rather than dropping the final prefix tests. Both attain the same price at 98 points.

The separate order-85 certificate is useful a second time. With $N=85$ one can use it unchanged at 84 as well, by retaining the actual $n$ in the linear coefficient $D(n)$. Both comparisons now have room even with the weaker conference crossing inequality. This is why the two manuscripts combine without a separate analysis of 459 through 464 or an auxiliary midpoint cutoff.

## Remaining distinction

The 466-pair statement is uniform over the order. A proof of 87 vertices would require a new exclusion at order 86. Extending the preceding edge estimate by one unit fails even if its degree budget is artificially retained unchanged. Neither a failed numerical inequality nor an unresolved geometric subdivision supplies a six-chromatic example. The evidence here establishes only the inequalities stated in Theorem 1.
