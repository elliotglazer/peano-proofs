# Uniform bounded lifts for polynomial Jacobian charts

Original mathematical note, 18 December 2026. The point of this argument is to allow the usual presentation of an étale neighbourhood by an arbitrary square system with invertible Jacobian. The algebraic diagram may be over a number field, and the point and its places may live in an elementary extension. A bound in the original model is needed even at a fixed prime excluded from all support tests.

## Monic special case and its limitation

For a monic P(T) with a function g inverted and P' a unit after inversion, a root where g is bounded away from zero suffices. The characteristic polynomial of multiplication by g on the finite free quotient by P detects whether g vanishes at every root. Where some nonleading coefficient is a unit, at least one root has g of norm at least one at a good finite place, and there is a constant lower bound at every bounded bad or infinite place. This handles standard étale charts. Converting general Jacobian charts by a structural theorem on quasi-finite morphisms would require another proof in arithmetic. The construction below works directly.

## Triangular monic lists

Project an existential family of polynomial equalities and inequalities by eliminating a last variable T. Branch on leading coefficients and Euclidean remainders. For a nonempty equation list with a nonzero member, take the monic gcd G of the equations and remove the monic gcd with H^{deg G}, H the product of the inequalities. A positive-degree quotient B remains exactly when there is a root avoiding H. Retain the monic equation B(T)=0 and a Bezout identity for H modulo B. When all equations vanish identically, choose among deg H + 1 consecutive integers on a nonzero value branch for H. Repeat the projection. The resulting finite Boolean cells have monic triangular solution lists. On a cell described by U=0 and V≠0 all operations are valid modulo (U) with V inverted. Every pivot requiring division has been made a unit by a branch. Equality proofs therefore lift to polynomial identities after clearing these denominators. Unrealizable sign patterns on the base have unit-ideal identities.

## A gap in the polynomial tests

Take a bounded base point satisfying its equations. At a good finite place use the zero/nonzero decisions on the residue field. At any other place use thresholds 1=δ₀>δ₁>…>δ_{l+1}, l the number of tests. Some interval (δ_{j+1},δ_j] is empty of test norms. Values at most δ_{j+1} can be treated as zero, all others exceed δ_j.

The denominators, coefficients and roots in the chosen monic tower are bounded by C δ_j^{-a}, with fixed C,a obtained by polynomial evaluation and ordinary root bounds. In realizable cells the chart residuals are bounded by C δ_j^{-a} δ_{j+1}, by the stored identities. Choose thresholds shrinking sufficiently quickly that unrealizable unit identities are impossible and that a polynomial Newton step is contractive. All constants are in the original model. At a good finite place the initial coordinates are integral and all residuals have norm strictly less than one.

## Exact lifting without complete fields

Let G(z)=0 be the chosen square system over the point, with polynomial inverse M modulo G for its Jacobian. Correct z by −M(z)G(z). The new residual belongs to the square of the old residual ideal by an exact polynomial identity, uniformly in the base coordinates. This gives arbitrarily good finite approximants inside a bounded ball.

At the generic base, every coordinate in the chart algebra satisfies a monic polynomial over the function field. Otherwise adjoining that coordinate as an indeterminate and using the weak Nullstellensatz produces a solution algebraic over the corresponding rational function field. Differentiation in the indeterminate contradicts the invertible Jacobian. Store all the resulting monic relations in the original model, with ideal membership proofs. They specialize to the point because it is generic. At that point a small chart residual therefore forces proximity of each coordinate to a root of its corresponding monic polynomial. The finite Cartesian product of these root sets contains an exact solution. Indeed the nonzero residuals on that product have a positive minimum, and the approximants can enter a sufficiently small neighbourhood of the product. This last tolerance may be chosen inside the point model. Its size never appears in the height bound.

The chart can thus be selected from a fixed list of algebraic functions in a finite extension of the base function field. Only the choice of the member varies with the place. No assertion about the completeness of a field or a comparison between infinite constructions in two models enters the proof.
