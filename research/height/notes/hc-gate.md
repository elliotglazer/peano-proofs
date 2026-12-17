# Finite moments at a multiplication gate

17 December 2026. This is a construction note for [the diagonal argument](../drafts/hc/diagonal-3.tex) and [the gate estimate](../drafts/hc/window-4.tex). The approach is from [S and W](scope.md), S §§12–13 and W §§11.2–4. The target here is the coarser square root error and there is no need for the limiting distribution in W. The sectors also require a small modification since the common vertical in the full tree need not bisect the two inputs.

## The integer extraction

Convolution has $2K-1$ coefficients. With $x_{ij}=a_i b_j$, quotient by all sums along an antidiagonal. One might invoke the statement that a product of two polynomials vanishes over a domain only if a factor vanishes, then apply a zero-set theorem. The following gives coefficient lists for every internal $K$. In this quotient,
$$
 x_{ij}^2=-\sum_{\ell\ne i} x_{ij}x_{\ell,i+j-\ell}.
$$
Each summand has an input pair of strictly smaller index sum, using $(\ell,j)$ if $\ell<i$ and $(i,i+j-\ell)$ otherwise. Raising to $KN$, where $N$ suffices for all smaller sums, annihilates each term of the expansion. Thus $(2K)^{2K}$ is a simultaneous exponent. When both totals in a monomial exceed $D_K=K((2K)^{2K}-1)$, multiply such an identity by the remaining powers and extract only its component of the original bidegree. This removes one power on each side and replaces it by one convolution coefficient. Iterate until one total equals $D_K$. The number extracted is the same in every term. All coefficient arrays are integral. The rapid growth of $D_K$ is harmless only with $K$ fixed before the radial rescaling index $b$ increases.

The identity also explains why the same corrected arrays work with many output coefficients at once. A single floor substitution for each output error, using the recorded input assignment, evaluates every output on the same perturbed inputs on its line. At the receiving end take the integral monomial identity for each target. All its terms carry the same gain because they use the same number of output factors and residual bidegree. Before projecting one retains the full error arrays through the needed total degree. Per-copy power cutoffs would obstruct the subsequent symmetries.

## Avoiding an infinite family of probability limits

For a fixed line, a basis vector in the multidegree block is an independent list of weak compositions of $d_i$ into $n$ parts. Uniform averaging over these vectors computes the determinant term exactly. The first part $Z_i$ has
$$
  \mathbb E Z_i=d_i/n,\qquad
  \mathbb E Z_i(Z_i-1)=\frac{2d_i(d_i-1)}{n(n+1)}.
$$
The coefficient count follows from the finite geometric series through degree $d_i$. For the two sums $U,V$ of these first parts the number of extractable coefficients has mean at least
$$
  \min(\mathbb EU,\mathbb EV)
       -\tfrac12\sqrt{\mathrm{Var}(U)+\mathrm{Var}(V)}-D_K .
$$
This uses $\mathbb E|U-V|\le|\mathbb EU-\mathbb EV|
+\sqrt{\mathrm{Var}(U-V)}$. Independence enters only in the finite equality for variances.

On a mesh from $v_{j-1}$ to $v_j$ the degree per copy after taking the copy, rear and precision limits, and then dividing by $b$, tends to $2\omega(I_i)\Delta_j$ with $\Delta_j=1/v_{j-1}-1/v_j$. Therefore the lower bound divided by $b$ has lower limit at least
$$
 (2K\omega_{\min}-\sqrt{2K}\,\omega_{\max})\Delta_j.
$$
Multiplying by the score gains $\tau v_{j-1}h$ and summing gives the factor $\tau h\sum_j(v_j-v_{j-1})/v_j$. The loss from changing the angular masses to a common reference is a vanishing fraction when the sector centers are within $O(d\eta)$ of the vertical in a fixed-depth tree. The input periods have ratio $(B\lambda_+)/(A\lambda_-)=P$. Thus $\log(B/A)=\log P-\log(\lambda_+/\lambda_-)$ is the visible output width, strictly positive including $P=2$.

## Projection choices

There are three distinct finiteness issues. The untruncated price of a positive-score leg is a supremum over integer truncations. The large block is selected from the full multidegrees using a second supremum over integer lists. Finally, in the determinant lemma the midpoint search must use a fixed comparison table although fresh variables are introduced along the way. The first two operations need only number quantification at fixed price data. For the third operation, take the group of dyadic combinations of all starting weights plus the whole ground value group $w\mathbb Q$, closed under halving. Include signs of quadratic expressions on that table. A matrix step computes its minor valuations and comparisons there. Termination uses strict decrease of a nonnegative sum of squares by a fixed positive amount at every step. The row scalars in that construction, as well as the error scalar of valuation $N$, may be formal. For evaluation nodes in the compensating symmetries one does need actual integral elements of the local number field, provided by $p^{1/b}$ when $N$ is sufficiently large.

The independent [local check](../checks/hc-energy.md) and [author check](../checks/hc-gate.md) record the interfaces to the power penalty and the calibration tree.
