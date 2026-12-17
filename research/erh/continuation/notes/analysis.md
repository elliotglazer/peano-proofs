# The analytic reduction for Dedekind zeta

Working note, 16 December 2026. The goal here is to reach the prime calculation of the ERH preprint, §3, in arithmetic, including at signatures with complex places. There are two distinct uses of continuation.

1. The numerical test centers the ordinary ideal Dirichlet series at $2+iT$. Cauchy on radius $9/4$ needs control to the left of zero with a computable constant, uniform in the input degree and discriminant. Use the functional equation for the **untwisted** series, estimate the gamma ratio exactly on $\Re s=-1/2$ by recurrence, and propagate the edge majorant by a quartic multiplier.
2. The Frobenius terms use finite image characters, obtained from the ray quotient for a cyclic extension. If the Gaussian is shifted only across a fixed compact rectangle contained in $\Re s>0$, the omitted Euler factors are harmless. A first choice of lower bound on the variance coefficient permits a single truncation height. Choose a left edge and heights avoiding finitely many zeros there. In this version it suffices to prove entire continuation away from the possible pole at one, nonvanishing on the one-line and the resulting finite zero lists. No assertion about unramified Euler factors on the line $\Re s=0$ is used.

## Lattice method

For a real signature parity vector $\epsilon$ and finite residue character $\omega$, periodize the product of Gaussian factors, with one linear factor for each odd real place, on cosets of $\mathfrak m\mathfrak b$ in the lattice $\mathfrak b$ representing an ordinary ideal class. Multiply by $\omega$ on these cosets, zero on nonunit residues. Use all ordinary classes, choosing representatives prime to $\mathfrak m$. The dual lattice for the trace pairing is the inverse different times the inverse lattice. Relative to measure $dx$ at real places and $2\,dx\,dy$ at complex ones the ambient Gaussian is self-dual. If $t=N\mathfrak b\,\prod_v y_v^{[K_v:\mathbb R]}$ then the zero frequency is
$$
\frac{\mathbf1_{\epsilon=0}}{\sqrt D\,t\,N\mathfrak m}
       \sum_{a\bmod\mathfrak m}\omega(a).
$$
Here $D$ is the absolute field discriminant. The archimedean sign polynomial makes the weight invariant under positive rescalings by the absolute values of units, after reindexing the lattice sum. Average over a log-unit parallelepiped and multiply by $\overline{\chi(\mathfrak b)}$. The zero frequency cancels except at the trivial character. For the constant at infinity the same happens, with the additional condition $\mathfrak m=\mathcal O_K$. The Mellin integral of the remainder converges with all derivatives, by the Gaussian bound at infinity and the dual bound at zero. The elementary reciprocal gamma product removes the remaining archimedean factors.

For the zeta reflection, the new normalized radius is $1/(Dt)$, so rescale $t$ by $\sqrt D$ before splitting the integral at one. Including the term at zero in the untwisted lattice theta series is essential. Removing it produces the rational term $1/(s-1)-1/s$ times the unit volume and class number. It has the required positive residue at one.

## Checks on exceptional cases

* When $\mathfrak m=\mathcal O_K$, the residue ring has one residue which is counted as a unit. The extension of $\omega$ has value one also at $0$. For nontrivial $\mathfrak m$ the extension takes value zero at $0$.
* If there is one archimedean place, the logarithmic unit space has dimension zero. The volume used in the factorization of multiplicative measure is $1/[K:\mathbb Q]$. A missing constant in this case changes the residue in imaginary quadratic fields.
* For a nontrivial character of order $a$, the product over its $a$ powers has nonnegative Dirichlet coefficients. A zero at one would give an entire product, allowing evaluation of its Taylor series around two at zero. Keeping just powers of a single prime outside the modulus already contradicts the resulting finite bound. This argument is uniform for varying $a$.
* The logarithm of a nonprincipal Euler product on approach to one is bounded by integrating its derivative from the right, using nonvanishing in a small disk. Bounded modulus alone would not control the branch of the logarithm.

The article proves the finite-rectangle version. The extension for primitive characters and arbitrary-height shifts is recorded in `analysis-extra.md` as optional further analysis. The method uses the inversion-and-unfolding strategy of the source collection's `Arith/Thesis`, with real Euclidean lattices and finite residue sums. The earlier principal-prime shortcut in `ExtendedRiemannHypothesis/Zeta/Principal.lean` also uses character orthogonality.
