# Mixed-coordinate influence forced by an arbitrary square-pair-free family

This is a finite necessary condition for **arbitrary** families, not a structural hypothesis on their indicators. We use binary ordered arrays; the symmetric model has the same proof with one bit per unordered pair. No all-density proof is claimed.

Let f be the indicator of a family of density delta. Define I_e=Pr[f(x) != f(x xor e)], under the uniform cube, for an off-diagonal cell e. Fix any window U of m sites; let E_U be its internal off-diagonal cells, K=|E_U| (m(m-1) in the ordered model). Write a_m=2^{-m} binom(m,floor(m/2)).

**Uniform local conclusion.** If the family contains no legal square pair, then for every U,

    sum_{e in E_U} I_e >= 2^{1-K} (delta-a_m).

In particular choose m so that a_m <= delta/2 (m=ceil(16/delta^2) suffices by the binomial bound in the [histogram note](histogram-invariant-families-2026-12-17.md)). Every m-site set has positive mixed-coordinate influence, quantitatively. Thus pair avoidance is impossible when the average off-diagonal influence is small enough, even with completely arbitrary dependence on the diagonal.

## Proof by stable diagonal fibers

Fix all cells outside the square on U. For a diagonal word a on U, let h_a be the Boolean function of the K internal off-diagonal bits; set g(a)=min h_a. If g(a)=g(b)=1 and a<b in the coordinatewise order, let B be their differing diagonal positions. Choose any common off-diagonal background and set the bits internal to B to zero in the a-array and to one in the b-array. Both endpoints belong to the family because both fibers are full. They are a legal square pair. Therefore in a pair-free family the set g=1 is an antichain. Random maximal chains give the Lubell sum bound; in particular E_a g(a)<=a_m for every fixed exterior.

On a nonconstant K-cube fiber h there is an edge with unequal labels, so the sum of its normalized bit influences is at least 2^{1-K}. The loss E h - min h is zero for a constant fiber and at most 1 otherwise. Thus, on every fiber, E h - min h <= 2^{K-1} sum_e Inf_e(h). Averaging the frozen bits and a gives exactly the global influences I_e, while E h averages to delta. This proves the assertion.

## An explicit pair-counting variant

Without the avoidance assumption, delete one endpoint per comparable pair in g=1 to get an antichain. For a<b in the diagonal cube define L(a,b) as the expectation, over the common random exterior and random off-diagonal background, of the product of the two f values with B-internal off-diagonals set to 0 and 1 respectively. A stable comparable pair contributes 1 to this product for every background. Consequently

    delta <= a_m + 2^{K-1} sum_{e in E_U} I_e
                   + 2^{-m} sum_{a<b} L(a,b).

This is a common-exterior bound, not a product of conditional densities. It gives a lower bound for the sum of legal correlations as soon as mixed influence in any window is sufficiently small.

## Consequence for Fourier mass

Let D be the number of ambient off-diagonal bits. Averaging uniform m-subsets gives (1/D) sum_offdiag I_e >= tau/K for tau=2^{1-K}(delta-a_m), since every off-diagonal cell is sampled with probability K/D. The exact identity I_e=4 sum_{S containing e} hat f(S)^2 gives

    sum_S (|S intersect offdiag|/D) hat f(S)^2 >= tau/(4 K).

Since the total Walsh mass is E f^2 <=1, at least tau/(8 K) of the Walsh mass is supported on sets containing at least a tau/(8 K) fraction of the off-diagonal cells. The same conclusion about average influence holds within each induced subset of sites of size at least m, by averaging windows there. Equivalently, the undirected graph of pairs whose combined orientation influence is at least tau/binom(m,2) meets every m-set. A would-be counterexample cannot confine its sensitivity to a small site set or to the diagonal.

This isolates a high-mixed-influence branch for the inverse problem. High influence by itself is not phase correlation (e.g. unstructured Boolean functions can have high influence); an inverse would need to combine that sensitivity with *systematically missing legal common-exterior pairs*. The [pair-spectrum obstruction](pair-spectral-obstruction-2026-12-17.md) prevents replacing this step by unconditional all-character positivity. The present proof is simple counting and applies to all finite n>=m, independently of asymptotic methods.
