# Finite checks

The computations are diagnostics for algebra and scope. The proof in the manuscript does not use their outputs to infer an assertion for arbitrary finite groups or lengths. From this directory, using CPython 3.9.6 and its standard library, run the following commands.

~~~sh
python3 -I -B -X utf8 checks/rays.py
python3 -I -B -X utf8 checks/sections.py
~~~

Compare standard output with [rays.txt](rays.txt) and [sections.txt](sections.txt), respectively. Normal and optimized runs (add -O before the script name) agreed. No random choices, input files or installed packages are required. A mismatch raises an explicit exception. The [manifest](../SHA256SUMS) binds each input and output.

## RY-T1. Composite groups and nonsplit lifts

[Source](rays.py). For V equal to ℤ/4 and its square generate subgroups from cyclic coordinates of orders 1, 2 and 4. Retain independent generators by the cardinality test and remove duplicate subgroups. For each coset enumerate phases in eighths of a turn. For a generator u of order d use A = 8q(u) and b = 8B(u,u) modulo 8. Require db = 0 and dA + binom(d,2)b = 0. These equations give exactly the cyclic phases by the formula kA + binom(k,2)b. Add the cross term klg with g killed by both generator orders. Normalize the first occupied coordinate to phase zero. The enumeration uses 28 and 2,416 rays.

Use the integral basis 1, ζ, ζ², ζ³ for the eighth roots, ζ⁴ = −1. For both coded edge choices transform the two-coordinate vector by the wave with pairing xy/4. Compare the squared modulus via its rational and √2 coefficients, the full induced permutation of the ray list, and every phase ratio with this basis. Freeze either one of the inputs and also evaluate both on the same auxiliary letter with independent offsets, using the nonsplit map ℤ/8 → ℤ/4. In the 115,968 resulting tests, every nonzero image was pure and 16,320 vanished. As a negative control, interchanging just the first two alphabet entries in one factor is nonlinear. It failed purity in 4,384 of 4,832 tests.

## RY-T2. Slicing and ties

[Source](sections.py). In F₂², split into two order-two factors with the dot pairing. Two positions give 60 directions on the first factor. Their supports are any point, any pair with fourth-root phase ratio, or all four elements with fourth-root phases on the two generators and ±1 cross phase. The same enumeration on one position gives six directions. Use the two coded edge words and the three coefficient arrays in the script. For every candidate projection test its pairing and fourth-moment contraction. For each frozen site, at every fixed auxiliary setting, compare both sides of the gain formula in `ray:error` whenever the image is nonzero, and the zero gain otherwise. Also test the average gain and monotonicity over all slices. Among 2,880 gains, 514 images vanished and the projection error was positive in 2,000. In 38 cases a global optimum restricted nontrivially but ceased to be optimal. The [working note](../notes/development.md) gives an exact counterexample to two tempting shortcuts with ties.

For a separate check take the hyperbolic F₂² pairing with subgroup C the second coordinate. For a two-site wave average the product of conjugate readings translated together in C with an additional C shift on the second reading. All 128 choices of the coded bit and the first, second and extra letter pairs agree with the independent-of-second-coordinate wave obtained by transforming the zero-bit table and applying the hyperbolic phase. A zero-bit substitution for the one-bit table fails at all 16 settings of the first and extra letters.

All matrix and character values in RY-T2 use Gaussian integers with normalization denominators cleared, then rational fractions for scores. The code uses complex binary arithmetic to store Gaussian integers. The integer sizes fit exactly. In the projection part each original wave entry is a sum of at most 16 terms of modulus at most 6, with at most four copies in a cleared projection. Products for the gain and pairing stay far below 2⁵³ even after summing the 16 entries. In the hyperbolic test 16 terms of modulus at most 6 give products bounded by 96². Averaging is left unnormalized on four translates, then two sums of length 16 cost at most a further factor 256, still below 2²⁴. The routine for squared moduli separately checks both real and imaginary entries at its calls and converts to exact integers. Thus these checks do not rely on floating-point tolerance choices.
