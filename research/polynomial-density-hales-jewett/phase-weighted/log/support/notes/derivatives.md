# SP-01 · A row relation modulo the preceding list

17 December 2026 UTC. Generalization of [PL-03](../../notes/rows.md) to $d$ independent position sets at the top order, one coordinate per $d$-set.

For a $k$-site unit product $Z$ of degree $d$, a row is now a vector indexed by *all* $(d-1)$-sets. At a set containing the row site, store one. An individual row may be arbitrary. What matters is that if $|\mathbb E_p Z|\ge c$, then on any fixed list of sufficiently many rows we can make a signed product of rows close to an element in a known $\exp(O(k^{d-2}))$ list. The exponents should be in $\{0,\pm1\}$ and their sum must be nonzero.

Let $I$ be this fixed list, let $X,X'$ be independent draws on it and $Y$ a draw on its complement. Use Cauchy as in the quadratic argument, stopping before expanding the expectation in $Y$. It gives
\[
  \mathbb E_{X,X'} |\mathbb E_Y Z(X\cup Y)\overline{Z(X'\cup Y)}|\ge c^2 .
\]
At least $c^2/2$ of the mass has absolute inner expectation at least $c^2/2$. By the mode estimate, the entire weight of $|X|=|X'|$ is strictly smaller. One good pair with unequal cardinalities suffices. An initial idea of using two good comparisons against a fixed $X'$ and then taking a quotient would have required a list of quotients. The direct estimate already gives the needed pair.

The derivative loses one degree because every factor supported on $Y$ cancels. Its top entries are precisely signed row products at the coordinates disjoint from $I$. It is harmless to normalize the constants and extend all its other coordinates meeting $I$ by one. This puts the derivative in the $k$-site induction problem itself, with the *same* Bernoulli $p$ and a lower rational threshold. The squared error at the deliberately omitted places is at most $4|I| k^{d-2}$. In particular there is no cost for describing the omitted set in every row.

Select a maximal dissociated sublist of rows, where a forbidden relation means a signed product near the preceding dictionary or its conjugate. Every remaining row can then be approximated by a signed product of this sublist times one correction from the preceding dictionary or its conjugate. The sublist size and number of signed products are constants. Classify rows by this product, *ignoring the correction*. A large class has a further relation with a nonzero exponent sum. Hence a bounded power of its prototype is close to a product of roots. Coordinatewise nearest-root replacement puts the prototype in a fixed root alphabet, with the total squared error still $O(k^{d-2})$ per row. A small class can be discarded at cost $O(k^{d-1})$ in total. There are only boundedly many classes.

The count has two terms in the exponent. A bounded number of independent vectors of roots on $(d-1)$-sets costs $O(k^{d-1})$. One correction for each row costs $k\cdot O(k^{d-2})$. Take a symmetric deterministic choice among the $d$ predictions for each cell to keep the dictionary permutation invariant. This avoids a factorial which would already be excessive at $d=2$.

The disk argument uses the variance of a weighted count of $d$-sets, bounded by $d k^{d-1}$ times the total loss. An order-$d$ root array with all entries one on the top sets is insufficient as a general dictionary even at $d=2$, where subgroups of a fixed cyclic group give a bias with structured nontrivial pair interactions.

## Arithmetic stress test

A comparison with the preceding dictionary involves algebraic roots and can hit exact ties. An approximate greedy selection would require two radii and uniform error accounting. A direct alternative now in the text uses an integral circulant matrix. For an integer polynomial $P$ and a primitive $Q$-th root $\xi$, take the cyclic shift matrix $T$ on $Q$ places. Every nonzero eigenvalue of $P(T)$ has modulus at least $(1+\sum|P_i|)^{-Q}$, since the product of all nonzero eigenvalues is a nonzero integer up to sign. This applies to the real difference of the *squared* distances after clearing denominators. Enumerate all root labels by integral indices and use this separation for the finite comparisons. The contents of the induction are facts about Gaussian rational input tables and integer-coded root lists. Arbitrary coded parameters are handled once after the numerical induction by a slight decrease of the threshold.
