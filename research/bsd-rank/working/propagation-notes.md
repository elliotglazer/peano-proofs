# Choosing the starting level of the comparison

The [calculation in Volume IX](../../../releases/bsd-rank-v1.0.0/vol09.tex) proves quantitative propagation by keeping all the steps inside a short interval near zero. For the original bound this is legitimate. It is expensive in the number of axes. The main observation in the new proof (`propagation.pdf`) is that we can start at a different argument of the same relation. Only the landing interval is prescribed. For a product of k averaging operators the mean displacement can be of order k, but the fluctuations occupy a range of order √k. One of the intervals of length δ/8 in that range therefore has probability of order δ/√k. Translate the starting point to land on the excess.

I first tried a two-sided continuity assertion at every stage. For the bound from above the rank excess propagates to the left by nesting. For the lower bound on a call the deficit persists to the right by the same nesting. For this latter argument leave the call in full rank units. Add the permitted slack to the known upper estimate to make the difference nonnegative. Its average is then bounded by the endpoint errors and the rank comparisons. Only after ruling out a pointwise deficit is it necessary to divide by the actual rank.

## Difference before composition

In the comparison with an additional test, the geometric lower bound is applied to the rank remaining outside the test. There is an upper bound at the next stage for precisely the difference of the whole rank and a stochastic average of the passed measurement. Iterating these differences avoids putting a separately propagated rank error at every step. A stochastic matrix can store a whole history in its state. It does need to commute with translation of the level, for instance because the branch probabilities are independent of that level. For a single simplex the upper threshold sums have a common denominator, and the density on the first coordinate is at most one. That last fact prices all the rounding errors at once.

## Sharpness

A spike of height δ can sit on an increasing ramp of slope 1/2, with a downward jump immediately after the peak. Such a spike has area δ². The probability kernel after D steps has maximum density of order at most 1/√D. A decrease of order δ²/D^(3/2) in the baseline at each step can therefore erase the spike at the end. Taking a slope strictly less than one leaves the required margin in the weighted monotonicity even when the baseline decreases. An abrupt upward spike would be inadmissible.

This sharpness is for the scalar inequalities. The rank arrays in a geometric application may have further regularity. The argument does not set a lower bound on the accuracy achievable in such an application.
