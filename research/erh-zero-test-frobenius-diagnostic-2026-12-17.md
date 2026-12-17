# Optional ERH zero-test diagnostic using Frobenius ranks

This is an alternative exact computation of the ideal-norm counts in the [pinned rational verifier](erh/zero_test.py). It does not audit §F1, the analytic estimates or the PA proof. The original lattice enumeration remains an independent diagnostic; this note does not change the manuscript or the existing work order.

Given a multiplication table in an integral basis of the maximal order O_K, take A=O_K/pO_K and compute the matrix F of x↦x^p over F_p. For d=[K:Q] and 1≤k≤d let g_k=dim ker(F^k−1). If J is the nilradical of A, F is nilpotent on J, so the map of fixed spaces to A/J is an isomorphism: the fixed kernel in J is zero, and for a fixed residue lift x, replace x by F^(tk)(x) for t large enough to kill F^k(x)−x in J. This lift is fixed and has the same residue. The reduced algebra is the product of the finite residue fields at the primes over p. Consequently g_k=Σ_i gcd(k,f_i) with f_i the residue degrees, including at ramified p.

Let H_m count the number of these degrees divisible by m. Compute H_m in increasing order from g_k=Σ_(m|k) φ(m) H_m, then subtract the cumulative counts of proper multiples in decreasing order to get exactly the number of degrees m. Unique ideal factorization gives the local ideal-norm series ∏_i(1−X^f_i)^−1; its X^e coefficient is a_(p^e). Multiply per prime to get a_n. The method avoids listing composite-index lattices and can reuse the same modular matrix for each p. It does not certify that the input basis is an integral basis of the maximal order.

The initial cross-check against enumeration of stable Hermite-normal-form lattices matched all 96 counts for Q(i), Q(√5) and the cubic x³−x−1 through n=32, using their maximal orders. A separate Frobenius matrix implementation checked these concrete fixed-dimension vectors:

| Integral algebra used | p | (g₁,…,g_d) | Residue degrees |
| --- | ---: | --- | --- |
| x²−x−1 for Q(√5) | 2 | (1,2) | 2 |
| x²−5, a deliberately nonmaximal order | 2 | (1,1) | 1 (wrong for Q(√5)) |
| x³−x−1 | 23 | (2,2,2) | 1,1 |
| x³−x−1 | 2 | (1,1,3) | 3 |

The wrong-order example and the ramified cubic exercise different failure modes. Agreement does not check the integration with the certificate, nor any theorem about zeros or quantitative bounds.
