# Graph estimates at finite penalties

The source for the first paper is `working/pressure-graph.tex`. The formulas below use the numbering and symbols of PG (`pressure.pdf`). The question arose in comparing two returns (`teams/25/weak-return.tex`) and evaluation on a full slot (`teams/04/window-mixed.tex`) on the bounded numerical presentations of the selection argument (`teams/11/weak-order.tex`). See F18 (`FINDINGS.md#f18`).

## The issue at the zero endpoint

In the last intersection of the graph on $K$ with the vertical summand, the ambient zero term equals $C_p^A(0)+C_p^B(0)$. Canceling the vertical whole space and the horizontal zero leaves $C_p^B(0)$. Allowing a positive line in a complementary part of $B$ increases the reported value of the graph without increasing the degree on $K$. On the three lines of PG Example 2.3 a weight of two on the complement suffices. The example uses no local determinants. It affects the finite reading of a graph at the indicated penalty. It does not refute the graph comparison with an actual lower certificate at all penalties.

## Why a second penalty works

The output pair $(X\cap g^{-1}Z,gX+Z)$ preserves total rank and inclusion. It therefore contracts the sum of both rank distances. The total local loss varies by at most the total duration times the input distance. A trial at the input penalty pays for both variations in full. Its lower certificate at a larger penalty can then be used to test the graph, while the output estimate is taken at the original penalty. No continuity in the space of optimizers is used.

PG Theorem 2.4 permits a large penalty for the two endpoint tests without increasing the coefficients of the final rank errors. Proposition 3.1 needs a change of center only for the first list, provided all later arrows act on that very list of trials. Keeping the old cuts and individually selecting new outputs at each step is a different hypothesis. Corollary 3.2 charges the error made at each comparison to every later duration. A large penalty inside a trial still multiplies the error in the distance used in that trial.

## Arithmetic application

PG Theorem 4.1 takes a single trial at a mixed vanishing condition. The cost is its degree deficit plus the low external penalty times its distance from the target. It suffices that the actual graph be integral with the specified specialization, that the local determinant comparison hold on this trial and that the two endpoint tests be available at the internal penalty. The specialization must use saturated reductions. The local intersection term cannot be computed by specializing the generic intersection. The argument leaves the positive tail of the source and the opposite tail of the target at the low price.

The two applications still need geometric input. For the upper rank estimate one must transport an ordinary price witness to a mixed trial of this type, bound both generic defects and transport the terminal local obstruction. For a return calculation one must verify the graph comparison on all the centered trials and supply the unchanged incoming measurements when introducing the second reference. The change of penalty does not provide these measurements.

## Check record

The program (`working/pressure-check.py`) checks subspaces of a three-dimensional binary space with a flag degree, then two-place specializations of primitive polynomial pairs of degree at most two. The latter case has line degree equal to the smaller of the two coordinate degrees after subtracting polynomial degrees, ignoring a zero coordinate. Local coincidences at zero and one contribute to the degree bound because their product divides the nonzero determinant. For a line the trial space may be itself, zero, the full space or another line of maximal degree. This gives the formula in the code even if the best line is already the chosen center. The code also verifies the exact suffix sums multiplying propagated errors.

Two initial diagnostic runs exposed implementation errors in the checker. The degree closure used a variable later rebound to an output kernel. A Boolean image test returned a polynomial code in place of a bit. Both errors are corrected in the first retained run (pressure v1). The mathematical proof is independent of the program. This review covers the implications in the paper and its counterexample. An application to new geometric inputs needs a further check.
