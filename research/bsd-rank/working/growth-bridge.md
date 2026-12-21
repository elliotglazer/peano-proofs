# The residual comparison and two integral extension questions

Mathematical notes on [ML](../../../releases/bsd-rank-v1.0.0/modularity.pdf), MI (`sigma.pdf`) and AH1 (`ray.pdf`) · 20 December 2026

## Two distinct extension questions

An equivariant group map on the points of two generic fibers is a map on the group schemes over the field. For arbitrary specified models the integral extension is a further condition. In MI, Proposition 6.1, the problem disappears for maps of the ambient orders that preserve the two indicated subgroups generically. Restriction preserves the kernels of evaluation on those subgroups, by torsion freeness. The same assertion about coset invariants gives the induced map on the quotients.

For a map supplied on points only, let $m$ be the order of the source, $E$ its evaluation matrix, and $Y$ the target basis pulled back on points. The exact matrix $X=E^{-1}Y$ is defined over the base field. Multiplication by $m$ clears the denominators of $E^{-1}$ by character orthogonality over a splitting field. For $P\ge1$ one can search for a base matrix $A$ with $EA=Y$ modulo the uniformizer to exponent $P+v(m)$. Every solution gives $v(X-A)\ge P$, so in particular all entries of $X$ are integral. Conversely an integral matrix yields a solution, and freeness transfers the identities of a Hopf map. The test is necessary and sufficient on the prescribed actual orders. It does not test whether arbitrary point tables have the prescribed integral model. See the [domain analysis](../teams/25/mi-domains.md).

There is a different and much stronger statement for a pair of filtered models at conductor 243. Here the morphism theorem in ML, Proposition 49.7, uses the fixed line orders, common descent and special identities. For the required splitting of two such lines it suffices to compare the two terms of the numerator in the torsor identity. If the value $q$ on the proposed lift has positive integral order $s<l$, where $l$ is the minimum of the quotient, the remaining triples after the order exclusions have the following data.

| Kernel $r$ | Quotient $l$ | $s$ | $v(q^3)$ | $v(\theta^{2r}q)$ | Minimum |
| --- | --- | --- | --- | --- | --- |
| 3 | 3 | 1 | 3 | 7 | 3 |
| 1 | 5 | 3 | 9 | 5 | 5 |

The minimum is attained once and equals $l$. Since the denominator is a unit and the congruence is known modulo $\theta^{30}$, the coefficient of $Y$ on the right has order zero. The image of $Y$ in the special algebra is nonzero by the free basis $1,t,t^2$ over the quotient. This gives $t^3\ne0$. On a split lift the discrepancy $\zeta^{-r}\sigma q-q$ has order at least $s+6>l$. Hence $\sigma$ acts trivially there and the direct Frobenius identity forces all augmentation cubes to vanish. The contradiction occurs in the coordinate algebra. Restriction to the geometric points would lose $Y$. Neither the sign on the dual nor the dual coproduct calculation is needed in this sublemma. The other uses of the dual identity remain. See [the transfer calculation](../teams/25/mi-transfer.md) for the induction on filtrations.

## The signed residual input

For a full residual image at three the two induced representations have degrees six and four. Suppose that a numerical failure of the comparison at a specified twist is given. Its verification includes the signed pole record, the arithmetic field and character data, and a check identifying that record with the given input. Keep the record and its computation traces. They already violate the first assertion of AH1, Theorem 1.1. The implication is between first-order assertions, uniform in the twist and equally applicable after the switch at five. It needs neither a new complex zero nor a choice of its radius. The argument from a pole to a record is needed separately within MI. Merely proving that every zero is on the same line would not rule out a negative multiplicity.

AH1, Lemma 22.1 (`ray.pdf#page=218`) gives this implication. Corollary 26.5 (`ray.pdf#page=233`) supplies an alternative using a predetermined nonnegative integer height for each cell. With these heights the comparison still requires a common family for all the tests specified by the numerical record. The two proofs share the difficult interval estimate. They do not give independent evidence for its truth. See the [first review](../teams/12/ray-completion.md) and [second review](../teams/21/mi-ray-audit.md).

Both approaches give the residual input for the lifting argument. MI supplies the transformation law with omitted bad factors. The bound for a single cusp in AH1, Theorem 22.2, suffices for the numerical Taylor comparisons. The stronger modular transformation law is still available as a separate proposed input for applications requiring prime windows. Neither step provides the mixed geometric measurements needed for the two rank inequalities.
