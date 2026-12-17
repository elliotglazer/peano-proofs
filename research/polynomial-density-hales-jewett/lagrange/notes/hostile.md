# LG-N03. Scope of the self-adjoint approximation

17 December 2026. This is a local algebra test on the ingredients of
lp:sym. It does not construct an exceptional Hales--Jewett response.
The initial formulation of lp:sym required *all* off-diagonal
entries of the self-adjoint approximant to belong to the original
algebra. The finite-rank decomposition alone does not imply this.
The simple projection formulation suffices.

Take $H=\mathbb F_2^6$ with the pairing of opposite basis vectors,
so $E_{ij}^*=E_{7-j,7-i}$. Let
$e=E_{24}$, $s=e+e^*=E_{24}+E_{35}$. Let $T$ be spanned by $s$,
all first-row matrix units and all last-column matrix units.
This is a $*$-stable algebra with zero common kernel.
Indeed $s^2=0$, the first-row and last-column subspace is an ideal
here, and the first row detects every nonzero vector. The idealizer
$\mathcal M$ contains $e$ by multiplication on matrix units. Thus
$s\in (1-*)\mathcal M\cap T$, although $s\notin (1-*)T$,
since $s$ is fixed and the remaining units and their adjoints
have no entries at $(2,4),(3,5)$.

On a countable list let the block matrix $A$ be strictly lower
triangular with value $s$ below the diagonal, plus diagonal $e$.
It has entries in $T$ off the diagonal and its diagonal also
satisfies $eT,Te\subseteq T$ and $e^2=0$. The skew difference $A-A^\dagger$ is the
constant block matrix with entries $s$. Subtract the constant
block matrix with entries $e$ from $A$ to obtain a self-adjoint
$Q$. In particular $Q$ has the original approximation with
one rank-one error. As usual infinite matrices act from the
direct sum to the full product.

If $A-N$ were self-adjoint with off-diagonal entries in $T$ and
$N$ of finite rank, then $N_{ii}-N_{ii}^*=s$ on each diagonal
block, while every off-diagonal $N_{ij}$ would be in $T$. Thus the
scalar matrix of entries $(N_{ij})_{24}+(N_{ij})_{35}$ is the
identity. It is a sum of two matrices of rank at most
$\operatorname{rank} N$, impossible. Already on $m$ sites the
required rank would be at least $m/2$.

If the algebra must be exactly the space detected on disjoint
lists, add to $Q$ and $A$ a common self-adjoint block array $G$
with all blocks in $T$. For each basis element $t\in T$ reserve
arbitrarily long pairs of equal-length lists of distinct sites, all
these lists disjoint. Put $t$ on the diagonal of the corresponding
rectangular cross-block, its adjoint in the reverse positions, and
zero on the other entries. Order each pair with the first list
entirely earlier than the second. Every scalar test nonzero on $T$
now has arbitrarily large rank on a disjoint rectangle, as the
old cross-block there was constant. Every test killing $T$
still has bounded rank on all disjoint rectangles. The same
finite-rank obstruction persists on subtracting $G$. No
probabilistic realization is asserted here.

## Repair checked

The construction $M=L M_0 L^\top,\ N=L N_0 L^\top$ may use
diagonal lifts of $M_0$ in $\mathcal M$, with
$N_0-N_0^\dagger=M_0$. This gives a self-adjoint block array
with entries in $\mathcal M$, with all its scalar tests killing
$T$ still of finite rank on disjoint lists. On passing to the
product $\mathcal A$ of the named simple matrix projections and
their involution partners, choose $t\in T$ mapping to the identities
at all those projections. Then $b\in\mathcal M$ acts via $bt$,
and $b^*$ acts via $t^*b^*$. This proves simultaneous projection
onto $\mathcal A$ with involution. Every nonzero scalar test on
$\mathcal A$ pulls back to one nonzero on $T$. This is enough for
sampling projected off-diagonal entries and the diagonal image
of $a+a^*$ in px:tags. The finite-rank and disjoint-rank tests
only see the projected or idealizer-valued form. The obstruction
above belongs to the discarded part of the idealizer.
