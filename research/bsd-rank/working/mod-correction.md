# The quadratic rows at level 338

The earlier table (`modularity.pdf#page=662`, growth v4) correctly computes the cubic logarithms but the elements as written need not have anti-invariant cube classes. In the imaginary field the raw pair of orders is $(4,0)$ at the two primes over two. In the real field the pair is $(1,0)$ at the primes over three. Both pairs have a nonzero invariant part modulo three.

The [new table](../../../releases/bsd-rank-v1.0.0/modularity.pdf#page=662) applies the projection to the two quadratic rows. The element of norm $-1$ is fixed on cube classes. For either of the nonunits one may take the ratio of a conjugate cube root to the original cube root inside the original normal field. The test at 17, and those at 5 and 11, kill the rational norm. This accounts for the unchanged numerical matrices in the replay (`switch-check.txt`).

Arithmetic review (`teams/04/switch-audit-review.md`) · Proof (`teams/04/switch-audit-exception.tex`) · [Further calculations](../teams/04/switch-audit-notes.md) · Assembly (`modularity.py`). Other uses of anti-invariance and the local lifting results are being checked separately.

## The twist at thirteen

Version five, equation (27.3) (`modularity.pdf#page=452`, v5) had the wrong sign for the third Fourier coefficient of the twist. The identity immediately above the table gives the correct value. In the residue field of order thirteen one has $4^2=3$, so the quadratic twist keeps $a_3=-1$. Version six changes exactly this entry. The seven-term row, the slash eigenvalues and the Hecke tests agree with the correction. See the finite calculation (`teams/04/field-audit-theta.tex`), independent checks (`modularity-field-v6.txt`) and review (`teams/04/field-audit-review.md`).
