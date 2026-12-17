# Check of the triangular extraction

17 December 2026 UTC. [Note](triangular.tex), SHA-256 c0aabdf0ae51775e291e9ba5355a53514b1e8efb0684f89a942c67054390554d. The [PDF](triangular.pdf) was built with the local Tectonic 0.17.0 cache. The build supplies no proof premise. These results are local implications. A common transport, its degree and arithmetic heights are missing for the proposed application.

## Inputs and prior work

* [Price module](../../../four/modules/tensor.tex) 5511c3a957a4ad453d96f00637b19272c952b4d14ca93857776e559cb827072d and [four-site test](../../../four/modules/test.tex) 711b0f72a40259fedfdda2379b11ce75d08f4889dd62949811f3f706150b0c49. I relied on the product, sum, fixed tag, local restriction rules and finite-comparison quantifiers only. The older reviews are [price comparison](../../../four/checks/ps-plane.md) and [four-level test](../../../four/checks/wt4-polar.md). The [earlier cyclotomic probe formula](../../arrays/cyclotomic/probes.tex) 7e9da37550a9e483b3108097325d2722fdf5ceba28bbc6057baa4340a94ce264 and [certificate](../../arrays/cyclotomic/certificate.tex) 3381a369bf66a6ec2dd54156d3115767b7daef3845a42ccedded95e0922b540f explain the motivating common multiplication by a test polynomial. The new statements are conditional on the explicit local pairing and make no assertion that the old row list has enough room after changing columns.
* The earlier [paired tag calculation T3-P20](../../price/notes/frequencies.md) at 5e7f83c1cf2a129856ffbea3965f7d9fbe043d73dfce6cefac84b458d792e23e uses tensor-power interpolation to suppress strictly triangular tags in a single array. The earlier [attempt AR3-A03](../../arrays/notes/attempts.md) explains why one cannot select just the low transport coefficient by a local row choice. The new step addresses when it is permissible to take the diagonal of one test in the whole word, after the off-position subtraction.

## AR3-X07

Reading the final proof, the common comparison need not hold for unbounded tensor power at one fixed prime. Choose the power before the prime, enlarge the format exponent and make the finitely many operation errors sufficiently small. For fixed \(l\) the nonzero interpolation scalars exist when \(p>lK+1\), independent of matrix sizes. The upper bound for the zero-grade part uses only the scalar polynomial sum formula, with any negative powers canceled on the nonzero entries. The vanishing of zero-price expressions uses the convention that the zero array has value \(-\infty\). No cancellation of a negative-infinite quantity is used.

At fixed \(j\) deletion and reinsertion require just local permutations and fixed one-dimensional tags. In particular the position shift is an injective relabeling at \(M\), and the output at the other sites has no surviving dependency on which position was deleted except the fixed \(j\). It is legitimate to bound and subtract the entire sum over fixed \(j\), even if no restriction can separately recognize \(k\ne j\) across the two sites. This is indispensable for the subsequent grading. The exponential inequality follows by distributing the interpolation cost factor over all three nonnegative summands, also when any summand is zero.

## AR3-X08

The identity
\[
 [t^h]\sum_a W_at^a\, t^b G(z(t))
      =[t^{h-b}]W(t)G(z(t))
\]
uses linearity and is valid for each packet argument. Negative indices give zero and equality of the indices leaves \(W_0 G(z(0))\). This checks the triangularity even on exceptional inputs. The diagonal residual may be treated as the corresponding residual times an identity wire; its price must still be estimated. The sharing of high-order tags with the insertion, the existence of row basis expansions and growth of norms do not follow from this formal identity. On the radix curve the constant of \(E'\) is zero, so \([t^a](E')^a=(-P'(d))^a\) even if \(P'(d)=0\). The bound on sum norms includes all coefficients rather than only the value at \(t=0\).

## AR3-X09

The scalar exponent is \(-q+L-K_0+i+\ell\). Hence \(\ell+i\le K_0\) for constant terms, and the product sum norm is at most \(B_0\exp(K_0\lambda)\). The interval of exponents before clearing is contained in \([-L,D+L]\). Multiplication by \(w^L\) followed by interpolation of degree \(D+2L\) extracts the desired coefficient at degree \(L\). Repeated use on an array requires the same \(w\) on the entire product, including all masks, rows and labels, with their total degree. Multiple residuals of the same weighted degree require summing their norms. A separate inverse calculation is still required at the test prime. Simple reversal of exponents at the level of the base cannot prove a Witt jet identity. No assertion of low complexity for that inverse is made here.
