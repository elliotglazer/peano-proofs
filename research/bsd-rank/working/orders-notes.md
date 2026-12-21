# How much precision does the spanning argument need?

20 December 2026 · Notes on LO (`orders.pdf`)

There are two questions when an order is given at an exponent greater than the output exponent. First, how many digits are lost in producing enough simultaneous eigenvectors? Second, after taking such a vector, how many more layers are lost at the ends of the marked interval? The latter question uses a special group calculation and has a uniform answer. In the [two-power argument](../teams/21/lifting-notes.md), three consecutive coefficient powers are enough to see an equal layer. If an interval of length $e+1$ stays at one unequal first minimum it can be split into two unequal blocks of lengths at most $e$. Each has trivial special action. This would force multiplication by three to vanish. On the extreme lines a matched coordinate remains nonzero after specialization. The contradiction uses the morphism induced by actual multiplication by three. A generic identification of the extreme lines by itself would be insufficient.

## How to choose the first loss

A polynomial projector scaled by $3^b$ is useful because its columns on a spanning set have integral coordinates and sum to $3^b$ times the input. But the proof in §6 (`orders.pdf#page=19`) uses the columns individually. Their only joint property is that they cover the required submodule. This suggests computing the sum of simultaneous eigenspaces on the finite module itself. There is no need to find all the projections of an algebra if the lattice splits better, and there is no need for an exact splitting if a finite eigenspace is larger.

For a trial $J=h+b+2$, concatenate the kernel generators on the positive summand. The maximal exponent in the diagonal presentation of the quotient by those columns is $a_J$. The inequality $a_J\le eb$ is equivalent to the spanning requirement. Even a test one digit beyond $b$ suffices after computing the kernels at **full** precision $J$. If $3^bP\subset L+3^{b+1}P$, then a second substitution puts the remainder in $3^{b+2}P$, and so on to zero. The eigenvectors themselves must still be known at $J$.

The examples in §8 separate the three questions. The diagonal operator with spectrum $0,3,6$ has an integral lattice splitting but denominator nine for polynomial projectors. In the triangular example with diagonal entries $0,3^n$ and upper entry $3^c$, the quotient by the sum of eigenlattices has exponent $3^{n-c}$. For $c\ge h+2$ every vector is already a zero-eigenvector modulo $3^{h+2}$. This saving is useful in one procedure only. For a calculation on a signed kernel over the characteristic-zero lattice, a finite collection of vectors which agree only on reduction generally gives too little.

## What the three cases have in common

The [chart notes](../teams/21/chart-notes.md) keep track of actual integral substitutions before taking a marked interval. In the [mixed calculation](../teams/16/lift81-notes.md) the graph changes the model before a generic isomorphism is used. The [pairing at five](../teams/08/edge-notes.md) needs one larger module in the first argument of the symbol. In each case one must specify the ambient group and both ends of an interval. A computation on its generic points alone cannot give a rule for all models.
