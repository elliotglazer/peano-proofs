# PW5 finite checks

Run in the directory that contains [PROJECT.md](../PROJECT.md), using Python with assertions enabled.

~~~sh
python3 checks/wave-check.py > /tmp/pw5-test.out
cmp checks/wave-check.out /tmp/pw5-test.out
~~~

The [program](wave-check.py) and [expected output](wave-check.out) use CPython 3.9.6 and only standard library modules. All numerical comparisons are exact, using integers and rational numbers. The fifth roots use coefficient counts modulo \(1+X+X^2+X^3+X^4\). SHA-256 bits give reproducible sign samples. There is no random seed file or outside data. The [initial program](../drafts/01-wave-check.py) and [earlier output](../drafts/01-wave-check.out) precede the common-exterior tests and removal of unused helpers.

* **W1.** For all sign tables on the eight words at n=2, perturb the independent law of density 151/500 by the product of the four loop-corner signs times 500⁻⁸. This preserves positivity and all one- and two-entry laws, checked directly. It changes the sum I(2) in collision.tex by a nonzero cyclotomic number. NC1 is a negative control against using covariance consistency alone for that fourth moment. NC2 tests a two-site ordered covariance where symmetrization loses dephasing. The constructions are detailed in [notes/obstructions.md](../notes/obstructions.md).
* **W2.** At n=2,3 enumerate the fifth-root quadratic coefficient rows modulo simultaneous sign. On five sign samples per size verify the coefficient conjugation, real synthesis, exact identity \(E_x st=B_s\) and the constant terms in \(t^2\). At n=4, retain k=2 sites. Test every pair of exterior label lists for each nonzero retained list, checking the crossing discrepancy lower bound. For every ordered pair of full labels and every two-site retained set, compute multiplicities of the scaling argument at distance one. NC3 witnesses multiplicity two and nontrivial scaling.
* **W3.** Enumerate all binary planes for n=3,4,5,6. Compute every pair sum and verify the disjoint sets, uniqueness of unordered pairs at zero intersection and the decomposition into line-indexed spaces at intersection dimension one. Use unnormalized integer Walsh inversion for 24 deterministic sign tables each at n=3,4. Verify the cubic zero, energy accounting for the \(h_C\), support and rank-four bound of the square, conditional sign constraints and the exact signed \(Z_2\) expression.
* **W4.** At n=3 in each model, test whole-table events over all three-site orders, all added-bit prescriptions when extending one site by one, and all possible one-site sign patterns. Check independence of the two prescription events and the variance comparison. NC5 separates a common exterior from two independent exteriors and joint retention from a single retention coin.
* **W5.** Recompute the constants in the article's weighted proof, including the coefficients of the final quadratic by three evaluations, its minimum, weakened decimal and resulting endpoint margin. NC4 confirms that the stated weakened estimate alone does not cover density .30.

The language in NC3 counts diagnostic tuples requiring scaling in this chosen orientation, not a universal asymptotic loss. All these tests aid review. The mathematical proof does not depend on them. The [ledger](../LEDGER.md) records the article build and companion references.
