# CP-C. Exact finite controls

17 December 2026. These diagnostic programs are original, use Python 3.9.6 standard-library integers and rational numbers, no numerical libraries and no pseudorandom input. Run from the component directory, with assertions enabled.

```sh
for name in diagonal ghost idealizer coupling
do
    python3 -B "checks/$name.py" | diff -u "checks/$name.log" -
done
```

The [manifest](../SHA256SUMS) records the exact file hashes. These are diagnostic examples and counterexamples to stronger shortcuts. General conclusions use the manuscript arguments. They make no assumptions about running or trusting these programs.

## CP-C1. [Diagonal](diagonal.py) and [output](diagonal.log)

* Construct all symmetric forms of the listed dimensions over $\mathbb F_2$ and $\mathbb F_3$ supported on coordinate subspaces $U$ of a four-dimensional paired space (two hyperbolic two-dimensional sites). Use an invertible principal minor of the independent columns for a symmetric generalized inverse $N$. The test verifies $MNM=M$ and uses $Q=-UNU^\top B$. For a single exchange edit $E$, replace $M$ by $M+U^\top BEU$ and compare the two residual ranks to the sum of the two coranks. This exercises singular support and both product orders. It checks 2,672 binary and 6,180 ternary identities. Reversing the sign violates the bound in 3,068 ternary cases. The binary sign is indistinguishable.
* The false unrestricted lifting test takes a hyperbolic involution over the binary field. In block form $D=\operatorname{diag}(1,0)$ and $D^*=D+I$. With $D$ above the diagonal, $D^*$ below and zero on the diagonal, subtract the all-$D$ matrix of rank one and take $D$ as diagonal. The remaining entries are in the span of $I$. Any proposed decomposition retaining this same off-diagonal condition and a self-adjoint diagonal would have the entire trace matrix accounted for by the remainder, since self-adjoint blocks have trace zero. Yet this trace matrix is all ones off the diagonal, with rank $n-(n\bmod 2)$. This gives the first negative control on the original symmetry shortcut.
* For both primes take the algebra of upper triangular $3$ by $3$ matrices with zero middle diagonal and involution given by antidiagonal transpose. Use its simultaneous equal-entries copy in two word components. The test checks algebra closure, involution and common-kernel zero. The two matrix units $E_{32},E_{21}$ separately violate just the right or left multiplier condition. The pair $(I,0)$ passes both one-word tests but fails the joint test. The program checks the rank lower bound from the detected slots after restricting their inputs by codimension zero, one or three, including the matched permutation. The 234 tests per prime cover both orientations and a spanning family of annihilators.
* For a disjoint-rank space closed under adjoints but missing a product, take $\langle E_{12},E_{23}\rangle$ on the same three-dimensional space. Testing entry $13$ gives the matched bilinear pairing of rank $t$ on $t$ copies. Deleting rows and columns illustrates both codimension losses in `lp:algebra`.

## CP-C2. [Prime-square examples](ghost.py) and [output](ghost.log)

On $H=\mathbb Z/p^2\mathbb Z$ with $B(x,y)=xy/p^2$ use the affine support $(1,1)+S$ with $S=\{(x,py)\}$. The quadratic phase in the script includes all indicated choices of binary coefficients, and twelve deterministic ternary choices. Squared norms are calculated by integer counts of phase differences reduced by $\Phi_{p^j}$. The prime-power polynomial is the sum of the multiples of $X^{p^{j-1}}$ through degree $(p-1)p^{j-1}$. Each reduced nonconstant coordinate is required to vanish. There are 4,096 binary and 1,944 ternary original Fourier values across the tables. Verify the affine-hit formula and support by affine closure, the constant second differences of the new coefficients, both radical formulas, both coded edge settings, the letter average and the pointwise control. Setting $\delta=R$ when larger, using the unscaled restriction of the old form, reversing the edge in odd characteristic and omitting the normalization each give failures. The formulas use no floating point.

## CP-C3. [Idealizer](idealizer.py) and [output](idealizer.log)

Use $H=\mathbb F_2^6$ in blocks $1,2,2,1$ with paired endpoints and corresponding two-dimensional middle coordinates paired. In the $1,4,1$ division let $T$ be upper triangular by blocks, arbitrary on the endpoint diagonals and strict upper parts, with middle block a scalar multiple of
\[
       N=\begin{pmatrix}0&J\\0&0\end{pmatrix},
       \qquad J=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
Set $A$ in the middle to the same display with $J$ replaced by $E_{12}$, other entries zero. Then $T$ is adjoint-stable, has zero common kernel and $A$ idealizes it. But $A+A^*=N$ is outside $(1-*)T$. With $A$ above the site diagonal and $A^*$ below, the decomposition as in CP-C1 now has all diagonal blocks in the idealizer. The sum of the two off-diagonal entries in the upper middle $2$ by $2$ block kills $T$ and every self-adjoint block. It gives the same unbounded-rank scalar matrix. If desired add symmetric $T$-entries realizing all disjoint-rank tests, for example on disjoint matched pairs repeating each basis element and its adjoint infinitely often. The rank obstruction is unchanged, and a functional nonzero on one basis entry sees arbitrary diagonal minors from the matched pairs across disjoint lists, up to the constant and the old triangular terms. To avoid interference from the latter, take pairs in two separated halves of arbitrarily long consecutive chunks with the same basis value. On these separated halves the original upper triangle is constant, so the loss is at most one. The example concerns the algebraic shortcut, without asserting realizability as a complete orbit. The corrected `lp:sym` uses the idealizer on all blocks.

## CP-C4. [Coupling](coupling.py) and [output](coupling.log)

For a prescribed raw edge retaining the full graph and one sampled endpoint, the relative density is twice the fraction of its incident edges with that value. The exact total variation is the mean absolute deviation of the binomial proportion from $1/2$, as computed by the first count. Retaining both endpoints instead would give total variation $1/2$ independent of size. For four binary groups use dot products as cross terms, retaining the parity of each input and the two matched entries. The other four entries approach uniformity jointly in the tested sizes. Reporting the nonlinear bit from one of these entries as an additional tag leaves variation at least $1/2$. For two ternary groups use pairs of bits giving diagonal terms $2xy$ and $2uv$, retaining linear sums and the matched entry $xu+yv$. Counts are obtained exactly by convolution, with equality of the total multiplicity checked at every final size. For each comparison the program compares the joint count measure with its actual retained marginal times a uniform quotient. These examples test the conditioning order of `lp:law`, without any claim of a bound conditional on rare tags.

