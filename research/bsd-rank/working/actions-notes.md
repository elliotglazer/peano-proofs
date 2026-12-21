# Wild descent from a partial orbit

The local papers supplied two different calculations. One (`teams/16/local-audit-proof.tex`) gave the exact different, and the other (`teams/21/actions-audit-orbits.tex`) observed that testing the denominator on every possible column asks for more than an orbit provides. There is an exact way to combine the two.

## The missing factor in the divided difference

Write $e=243$. If an invariant vector has smallest order $\alpha$ with $0<\alpha<e$, divide off the corresponding uniformizer and apply a coordinate functional. Set $n=3^{v_3(\alpha)}$. The divided difference on $n+1$ values of the resulting character has order exactly $-n$. For a contradiction it suffices that errors contribute order greater than $-n$. Requiring integral errors would spend $n$ extra digits. Number the cosets of the ramification groups from coarse to fine so that the first $n+1$ positions are evenly distributed in each quotient.

To bound the final lower group there is no need to obtain every lower break. An element moving a ninth root of unity over $E$ satisfies $i\le973$. Inside its stabilizer, each cyclic subgroup of order three leaves 80 nontrivial characters. Their total weight is at least the sum of the 80 smallest weights, which is 744. This gives $i\le1119$. On combining the resulting bound with the different 3498 the maximum denominator loss after subtracting $n$ is 1458. The line transformed by $x/\gamma x$, $x^9=\pi g$, attains the obstruction. This also forces the upper bound on the last group to be exact. The code (`working/actions-check.py`) computes the fixed-field sums on all thirteen lines.

## Computing the answer in unspecified bases

A second use of the obstruction works for an almost fixed scalar. The distance to the constant coefficient in a power basis costs at most 1458 digits. There is no requirement to calculate the actual invariant basis used in the proof of descent. Compute any approximately invariant basis. Relative to an exact invariant one, the change of coordinates is an integral constant matrix plus an error without a constant coefficient. Its constant matrix is invertible. If products with two errors already disappear at the requested precision, the projection to the constant coefficient kills all remaining error terms. This applies simultaneously to a family of equivariant tensors, including multiplication, comultiplication and dual operations. For a linear system the intertwining comparison also works with just the precision of one scalar.

The method has a specific limitation. A semilinear normalizer can move a nonconstant coefficient into the constant slot. In the last paragraph of §10 (`actions.pdf#page=55`) I allowed the entire first-order error to be lost before projection. The digit bounds here start at a saturated layer with an exact underlying order. They do not supply the earlier torsion computations, nor do they establish the separate pole inequality.
