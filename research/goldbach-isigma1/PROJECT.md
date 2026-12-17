# Scope of the Goldbach argument

**TG-P, working manuscript of 17 December 2026.** The [paper](article/goldbach-isigma1.tex) uses the usual first-order arithmetic of natural numbers with induction for $\Sigma_1$ formulas with number parameters. Functions given by primitive recursion can be replaced by their calculation traces. For $n>5$ odd, $\mathrm{Good}(n)$ asks for three primes at most $n$ with sum $n$. On other inputs it is true. The ordered count is a bounded double sum with a test for the third prime. All logarithms are natural except in the definition of the integer bit bound $l(n)$.

1. **TG-P1.** Prove in this theory that failure of $\mathrm{Good}(n)$ implies the existence of a positive $d$ with $d^2\le4n$ and an accepted record beginning with $\Phi_d$. The length, precision, height and multiplicity in the record are unrestricted. This also proves the two implications from the cyclotomic and full exclusions in Theorem 1.1.
2. **TG-P2.** Prove there the ordered count bound in Theorem 1.1 under the stated exclusion at this $n$ for every odd $n\ge132\cdot10^{12}$. This part is independent of the finite computation.
3. **TG-P3.** Deduce ternary Goldbach and the count assertion in the same theory if the [proposed full exclusion](../isigma1/erh-isigma1.tex) has the asserted first-order proof. This last step uses the arithmetic theorem, with no inference from correctness of a Lean development and no appeal to reflection for $I\Sigma_1$.

The method uses analytic arguments on coded functions in $\mathsf{WKL}_0$ and returns only number sentences. The model construction in §8 takes place in the ordinary mathematical metatheory. The finite part gives instructions for a closed calculation. The archive has no expanded formal derivation of this calculation.

The working destination is the private Peano research collection. Keep the paper, [assembled components](article/components.json), verification inventory, checks, licenses, research notes and histories together. External sources are linked at fixed revisions. No change to an earlier release, public preprint or repository visibility forms part of this draft. The [record of findings](FINDINGS.md) identifies the premise that must be reviewed before an unconditional conclusion can be claimed.

## Lower thresholds

The [second version](v2/README.md) and [new estimates](v3/README.md) keep the same numerical test and first-order interpretation. The latest supplements reduce the cyclotomic conductor range to $4d^2\le13N$, put additional restrictions on the accepted record and give a larger lower bound for the ordered count from $2^{32}$ onward. For odd integers below that threshold the [two tables](v3/finite/README.md) suffice. This work does not require any new computation in Lean.

