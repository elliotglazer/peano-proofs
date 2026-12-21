# A finite grid for height comparisons

These notes accompany Calibration (`calibration.pdf`) and Prices of flags (`flag-costs.pdf`). The original comparison is in the rank manuscript (`rank.tex#L40936`), lines 40936–41240. The insertion inequality is at 38882–38900. The question addressed here is the implication from the law and the on-family upper tests to comparison with arbitrary competitors.

## Why take a whole grid?

The source chooses a point of differentiability of the limiting squared distance to a given competitor. A second argument in the first flag paper (`teams/28/reserve-flags.tex#L2114`) selects a physical point on a chord and repeats the process for subsequent directions. Both are sensitive to the order of choosing the competitor. A common mesh can do the job by addition. At a base point take velocities $w_i$ indexed by the atoms. In a row indexed by $m$ the center is obtained by exponentiating $t\sum m_i w_i$. The second differences on each line parallel to an index direction add to the difference of the first and last increments. This works with the same competitor on every row even when different indices define the same point.

There are two changes of coordinates. The moments in a row must use the frame at its own center, while the cancellation of increments uses the original frame throughout. The discrepancy between an adjacent point in the original grid and the endpoint in the row is quadratic in the grid radius. After division by $t$ it is bounded by a constant times $K^2t$. A separate comparison moves the center of the original distance penalty by a quantity of order $Kt$. It is important to apply convexity along the row before moving this center. A loss of order $Kt$ divided by $t$ would overwhelm the proof.

## No choice of a basis for the labels

The mixed part of the gradient is already a sum of pairings against columns of the shorter prefix. The antisymmetric velocities at the pair of labels $\pm p_j$ supply the coefficient of that pairing directly. The symmetric velocities at one specified pair supply the second moment. The neutral atom supplies the remaining mean. Keep an extra pair of labels for the tested column even when it is already among those used in the moment equations. This ensures that the displaced atom has velocity zero.

The Euclidean image of a label can be zero even if the formal label is nonzero. We impose symmetry on formal labels and take inner products on their images. If all columns are small, nonnegativity and testing at the original center already suffice to the requested tolerance. Otherwise fix one column for the second moment before any induction. The same column works even for a prefix whose entire image vanishes. This is why the construction needs a reciprocal norm bound only after the small-column alternative.

## What must be named?

A lower bound for a penalized infimum can be obtained either by computing an approximate value at each of the requested centers or by propagating the initial competitor. In the latter argument the flag $X$ supplied in a row only occurs through its two upper tests and distances. Both earlier requests at this row are evaluated at the same midpoint of the row center and $X$. This specifies the children of a finite tree. They need no simultaneous minimization. Only numerical comparisons at its vertices enter the induction. The use of a single system of flags, local measurements and prices throughout the tree is essential.

A useful consequence is that one can supply all later addresses before the first measurement. The number of addresses and reciprocal tolerances obey (6.2). The particular flags at these addresses can depend on earlier answers. The topology and the budgets are determined by the input alone. The required one-step construction still has to operate on the actual previous history. A proof for an entirely new realization of each row would not prove this.

## Inputs still to verify

* The coordinate comparison must give a lower bound for the objective at a midpoint which can lie outside the parameter family. A formula for the energy at the family points alone does not imply this.
* The arithmetic interpolation inequality must hold for the moved law on the chosen history with the supplied positive tolerance. Applied only to pure insertions at unshifted points it gives no comparison against the competitor.
* The numerical comparison uses a list of actual prices. The graph construction (`reserve.pdf`) applies only to the indicated presentations and their joint tests. A collection of separately optimal real values need not have a trace name. The tree version avoids requesting those values.
* The calculation bounds the size of the prescribed comparisons. It gives no bound on the matrices needed to realize them in an arithmetic diagram.

See the author review (`working/calibration-review.md`) and diagnostics (`calibration-checks.txt`).
