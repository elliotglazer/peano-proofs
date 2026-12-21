# Research record

## Why the classification of an edge matters

At $n=84$ and $m=451$, degree convexity alone gives $S\ge4400$ while the journal crossing cap on $S+2F$ is above 5204. The exact convexity estimate for the given sum of degrees would not contradict this crossing bound until $m=473$. A change to the distance calculation alone looked insufficient on the sampled configurations. It was useful to separate the question of raising $m$ from the question of controlling the crossing cap.

The old estimate treats all inter-cell pairs alike. Write $A,B$ for the intra-cell and inter-cell monochromatic counts. For an edge of the second kind, rotate so that the two centres are separated horizontally. In that frame the midpoint lies in a narrow strip and the side angle is small. The two equilateral completions are close to different facets of two adjacent hexagons. An apex can be so far inside the cell that no point of the same colour can lie one unit away. A useful question is whether both completions can be excluded simultaneously.

The maximal distance to a point in a hexagon is attained at a vertex. For these completion positions the furthest vertex is on the opposite vertical side. This gives the two inequalities in §2. Only the lower integral needs this full test. The exclusion of four bad edges uses the weaker condition arising from the mean of the two squared distances. In particular an interval that survives that coarse test need never be declared an actual discounted edge.

The extra angular cutoff $2h\cdot4096\ge24w$ discards a small part of the possible saving. It separates the edge coordinate from the common facet threshold. The lower integral still yields a quotient $5/p$ above 457.53 using the rational upper bound on $p$. A preliminary numerical integration suggested this cutoff. The proof replaces that integration with 512 by 16 closed boxes, treating negative midpoint displacement by reflection.

## Simultaneous witnesses

When only one colour request remains possible on a pair, recording the forced colour is more informative than testing the request alone. If a second distinct colour is required there, the corresponding two points form the other diagonal of a rhombus. Their sum must meet the endpoint sum. With one existing common point, reflection determines the other point uniquely. When the pair is adjacent, cycling the three projection coordinates computes both possible equilateral completions and gives extra bounds on the endpoints.

The trial that split one of the three-edge cases by which edges receive the smaller weight first lost the full list of alternatives between successive witness choices. A negative combination size caught the error. That run was discarded. The corrected trial restored the full list for every witness and separately excluded case 38 with 880 centre assignments, 109650 boxes and maximum depth 33. The main calculation uses the number of failed necessary tests directly. It has no mutable choice of a subset of discounted edges.

## Odd harmonics

For odd $k$ the global sum of the angular stars $U_x$ is exactly zero. This permits testing $U_x-U_z$ against the oriented phase of the pair $x,z$. The two linear terms then supply both orientations because reversing $x,z$ negates the phase. One must compare to twice the desired coefficient to obtain the denominator $N/2$ in both the linear and quadratic terms. This only works in this form for odd harmonics.

For the coefficient search it is convenient to treat the product $v=Aa$ as a variable and to approximate $(v+A\lambda)^2/A$ by its supporting affine functions. The tangent at amplitude $s$ has value $2(\lambda+s)v+(\lambda^2-s^2)A$. This gives a linear search with variable weights and a sampled triangular domain. The optimal sampled values have no force as inequalities on the continuum. The table uses the two frequencies $0.7,3.8$ and the four harmonics from the preceding paper, with a new set of weights. After rounding, the interval tests work with the original quadratic terms.

## Findings

| ID | Issue | Treatment |
| --- | --- | --- |
| F1 | A triangle-free bad edge need not be intra-cell. | Enumerate every superset of the forced edges. The number of inter-cell edges ranges from zero through four. |
| F2 | Retaining only one of the two apex tests would allow a triangle at the other endpoint of the equilateral construction. | The integral requires both signs. The necessary test for the finite enumeration follows from convexity. |
| F3 | An early trial used unequal grid cutoffs on the two signs of the displacement. | The final calculation uses the same magnitude 24 in the angular bound and in both branches of the geometric test. C2 includes reflections. |
| F4 | A separate branching trial failed to restore the complete alternative list. | The faulty execution was discarded. The corrected branch calculation described above is a cross-check only. |
| F5 | Odd angular denominators must also enter derivative bounds and the scalar offset at $(1,0)$. | The exact checker forms one weight vector used throughout. C5 checks the terms directly at rational distances, independently spelling out 83 and 42. |
| F6 | The unit bonus from the earlier article had positive sign. | Retain the signed $\eta=-33/1000$ without applying a monotonicity argument in that parameter. Only the final combined slope must be positive. |
| F7 | A draft interchanged the signs of the midpoint displacement in the two cell inequalities. | Substitution of the actual endpoints gives the narrower bound on $Y-\delta$. The corrected angular cutoff $L>2(1-w)+3h$ handles both signs in the subsequent projection bound. C1 uses the corrected intervals and C2 checks them directly against the six facet inequalities, including asymmetric boundary samples. The finite exclusion uses only the unchanged necessary condition from the apex average. |

For an explicit test of F7 take $c=1021/1027$, $L=192/1027$, $\delta=(c-w)/4$ and $Y=(c-L)/2$. The edge has unit length and satisfies both endpoint constraints. The incorrect narrower bound on $Y+\delta$ would reject it. Reversing the sign of $\delta$ gives the opposite error.

The estimates do not settle the 85-point case. A stronger vertex result would need a further gain in the pair count or a new distance or crossing estimate.
