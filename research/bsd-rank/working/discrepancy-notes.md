# Why the local flags matter

The starting calculation was the argument for rational copies (`teams/29/ordinary-calls.tex`) and its review (`teams/29/ordinary-review.md`). It gives exact convolution, up to the finite change of regularization index, when two rational flags can be put in common coordinates on every relevant quotient. Its last example is a plane with three different marked lines. A complete flag there has increasing increments for the sum of the weights, so the summation by parts in a block of almost constant slope no longer works.

## A false lead and a test

One possible approach was to project an arbitrary competing generic flag onto products of flags using the squared segment inequality in the neutral construction (`teams/09/feasibility.tex`). For generic weights the idea is reasonable. But local measurements are taken after specialization. The loss between the two operations at one rational subspace is paid for by a height inequality. Summing that inequality over several different subspaces might spend the same height many times.

To test this I wanted a single generic line meeting three different rational lines at three different places. The line (1,t) over the rational function field has exactly that behavior. Its Plücker height is one. At each of three places its intersection gain can be one. It therefore gives two after height, whereas the rational slope is only 3/2. This refutes the desired deduction from the local inequalities alone. This example is independent of any claim that a corresponding line exists in the arithmetic tape.

## The sharp bound

The previous proof was already sufficient to give a bound for each complete rational flag. The missing quantity is the maximum gap between the polygon of its sorted increments and the rational polygon. The easiest way to see this is to apply the positive-part formula one breakpoint at a time. A constant translation of all slopes has no effect on the gap. In the plane the optimal first increment is the largest line weight. For higher dimension the line of the rational normal curve pays d−1 units of height. Every proper rational subspace contains at most as many marked lines as its dimension. A complete flag starting with the spans of d−1 of the lines therefore minimizes the error and the moving line attains that error.

The polygon bound can charge incompatible generic tests even when no local measurements are present. To avoid this, keep the original proof with the approximate area polygon. Pay for a deleted local jump by the sum over pairs in a block with just one end in the jump. The average in a block is bounded by the rank of the interval times the number of such pairs divided by the size of the block. Sum by Cauchy–Schwarz. The generic tests retain their original exact treatment. The formula specializes to the two-flag estimate and gives one half per deleted line in the plane.

## Reusable choices

1. Keep a complete flag with a small prefix discrepancy. This suffices for the first estimate even when flags from several origins occur.
2. Retain two local flags on every interval and pay for any remaining jumps, including their actual weights. An arbitrary number of generic tests is allowed.
3. For an indicated list of competitors, subtract the gain represented by the generic intersection. Only the excess on those competitors needs to be measured. Corollary 4.6 supplies an estimate by local splitting approximations, with a different approximating subobject permitted at each place.

The third method can be useful with prior restrictions on physical witnesses. The restriction has to be proved for every term covered by the proposed upper test. Checking it at a separately constructed optimizer would leave an implication missing.
