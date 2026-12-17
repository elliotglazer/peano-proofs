# HJ-A06. A sparse-on-cosets obstruction

17 December 2026. Edited mathematical extract from the working calculation. This example concerns a proposed exchangeability proof of a transfer from binary star edits to an additive group. It is a counterexample only to the indicated inference on complex measures.

Suppose for each $n$ one has a consistent exchangeable functional $\Phi_n$ on a finite abelian group $G$ to the $n$th power. Assume its value on any product of characters of the separate coordinates is bounded by a constant independent of $n$. If its representing coefficients vanish on lists with more than $d$ entries outside a fixed subgroup $K$, can one infer the same vanishing with $d=0$?

The answer is negative even for $d=1$. Choose $0<K<G$, distinct $a,b$ in the same nonzero coset of $K$, and let $\mu$ be uniform on $K$. Take the signed measure
\[
  \Phi_n=\sum_{i=1}^n
       \mu^{\otimes(i-1)}\otimes(\delta_a-\delta_b)
               \otimes\mu^{\otimes(n-i)} .
\]
It is consistent since $\delta_a-\delta_b$ has total mass zero and $\mu$ mass one. Symmetry is immediate. It is supported on lists with one outside entry, and the coefficient of the list $(a,0,\ldots,0)$ is $|K|^{1-n}$. For a character string $\chi_1,\ldots,\chi_n$, a nonzero summand at $i$ requires all $\chi_j$ with $j\ne i$ to kill $K$ and $\chi_i$ to distinguish $a,b$. The latter implies $\chi_i$ does not kill $K$. Hence at most one summand survives, of absolute value at most two. Adding $\mu^{\otimes n}$ makes the total mass one if desired, with bound three.

An averaging proof that tests only shifts in $K^\perp$ observes the sums over $K$-cosets, which can vanish by cancellation. Even arbitrary characters on fixed earlier marks do not certify pointwise vanishing on a new outside mark. This does not produce a binary Weyl system with all the required moment identities. It blocks an argument that would rely just on bounded character tests, permutation symmetry, consistency and sparse support. The block selection of [HJ-AB01](../b-statement.tex) avoids that inference.

A related distinction is that exchangeable single-draw marginals do not rule out atoms given the exterior. E.g. let $a$ be uniform on $H^n$ and define a coefficient vector $c_x=1_{x=a}$. Then $\mathbb E c_x\overline{c_y}=|H|^{-n}1_{x=y}$ and the wave has modulus one. The conditional label is nevertheless deterministic. A nonzero summand has Weyl moment one in this example. The lower-order separation hypothesis is substantive.
