# The simultaneous search

The last section (`estimates.pdf#page=20`) uses the length of the longest tuple discovered by a given stage and the least successful coefficient index discovered by the same stage. Both searches are primitive recursive. One may charge the point side by the witness code itself. This avoids any use of the height census or a primitive recursive bound on a Mordell–Weil basis. The code of the prefix of a witness can be large. Only the second implication in each equivalence in (6.1) and (6.2) enlarges the stage for this.

## Why keep one extra point

Suppose the only coefficient ever found has index k, and the first independent tuple has length k+1. Capping the point count at k would make every stage satisfy the upper inequality. Keeping k+1 records the strict violation. Both monotone quantities need only be recorded through this cap. At stage four the point count may already be positive. The number of strict decreases needed is its deficit from the first coefficient count, truncated at zero.

## Use for weak arithmetic

Let an interval start with independent length r and success at a higher index a. The endpoint can be any primitive recursive enlargement in the equation and the start. If no provable bound gives a meeting, compactness gives one such interval longer than every such enlargement with neither quantity changing. The generated cut contains all coefficients, points, relations, and polynomial tables obtainable by primitive recursion from its elements. A point with a certificate of independence from the original r-tuple within this cut is enough. This avoids requiring the geometric proof to return a particular frame of a points or independence at every stage.

The actual geometric task remains. A price comparison producing a point in an elementary extension with no bound on its code is insufficient. Even a separation estimate in the ambient model does not fix where the necessary construction occurs. Conversely, no external growth requirement on the heights is necessary if one can carry out the improvement in the generated cut. See [CE](../../../releases/bsd-rank-v1.0.0/census.pdf#page=14) for the related one-search argument at a fixed height census.

## Analytic estimates

The [sign calculation](../teams/16/sign-notes.md) has a numerical output at each precision. Take the failure implication in GT §13 before its use of the sign. This gives a second end to the same argument. The local assumptions remain visible. The [positive filter](../teams/06/short-notes.md) gives a shorter initial count even if only a finite prime list has been verified. Reading the detected index as a Taylor index requires growth. Finding an upper bound on the number of decreases does not bound the waiting time between them.
