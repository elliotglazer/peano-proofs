# T22. Sources, transfer and checks

## Proof inputs

This is a mathematical working draft on the baseline a353e318d13a88a08780c78c7e65853d8389bec6. The domain is [B7 §§1,4](../../B7/B7.md) and [PLAN-30](../../PLAN-30.md). Baseline references are to files at that revision unless a later joint calculation is specified. In particular the primitive calculations at three and their locations are itemized as P1–P3 in [22.2 §1](TwiceAny.md). The larger-prime argument uses the joint drafts in Work/T26 in the order of the [proof map](README.md), with the explicit row and dependency table of [M1–M2](../T26/Module.md) and [verification record](../T26/Verification.md). The reduction via the normal odd core uses §§2–3 of [K](../T26/KernelRank.md) at their local hypotheses. The proof does not require the final assertions of T21, T23, T24 or T26. All specialized group and representation theory inputs are internal to this project, with the references at their individual uses. There is no additional external theorem asserted here.

The catalogue input is the supplied indexed witness for each nonabelian simple section with numerator proper in $G$, in the sense of [IV Chapter 22](../../FinalRank/22-catalogue.tex). The rule for fixed checks is [Fixed](../../HighRank/transfer/Fixed.md). All uses on an escaping group are on sections of the proper maximal local containing it. All uses on $H/K$ or its sections take preimages in $H<G$. Given an isomorphism to a conjugate table, relabel elements and the generator tuple by that isomorphism and carry the same index and presentation derivations across. Products of simple factors are handled one factor at a time. These reductions neither construct a witness for $G$ nor replace the checks of the indexed families in the earlier chapters. They are conditional implications from those checks.

## Uniform bounds

With a group table of size $n$, subgroup masks, cosets and subquotient tables can be enumerated from at most $2^n$ subsets of the parent group. A strict subgroup chain in that group has at most $n$ steps. A core, a normal closure and the final term of a derived series can each be obtained by at most $n$ strict changes. The incidence graph comparing conjugates has at most $2n$ vertices before discarding repetitions, and shortest paths are bounded by this number. The odd Sylow lifting arguments count finite orbits or select the first suitable table. Whenever a kernel may have order divisible by the prime whose elementary rank is being tested, the proofs use an actual lifted subgroup or a separate rank argument.

Elementary sections are vector spaces of dimension at most $n$. For cyclic odd weights of exponent dividing $e\le n!$, odd $e$, one may use a field of degree $\varphi(e)$ over the binary field. For absolute factors use the finite splitting procedure in [ThreeModules §1](../../B6/ThreeModules.md). Products, maps, spans and additive operators on the resulting spaces are finite arrays, with subgroups and subspaces enumerable by masks on those arrays. The proofs require a fixed number of such constructions on bounded arrays, or induction along a bounded chain of subgroups or subspaces of one of the stated groups or modules. Increasing chains of subspaces are bounded by the ambient dimension. These give primitive recursive bounds under the project's conventions for $I\Sigma_1$. No test below is used as an unbounded induction step or a soundness principle.

## Supplemental checks

Run from the transfer directory with Python 3.10 or later and the standard library.

```text
python -B -X utf8 Work/T22/check.py
```

The [script](check.py) checks the two-axis square test, the Weyl product and the torus-covariant additive cocycle on binary fields of orders $2,4,8,16,32$ as applicable, then the even planes on four letters, fifth-root rotation and order-four field tensor. It checks independent plane weights at primes $5,7,11,13,17,19$, binary hyperplanes in dimensions three through six, small rank inequalities at the primes from five through 43, and power sums and elementary matrix generation at $5,7,11,13$. It verifies file targets, parity of delimiters and trailing whitespace. It does not parse proofs.

The controls reject a plane missing a letter, linear instead of square-root covariance in fields of order greater than two, an asserted common ratio for the tensor with a nonzero off-diagonal term, the hyperplane-intersection claim in dimension two, the rank-two numerical contradiction with the rank-three upper bound, and generation from a single translation group. The ratio relation succeeds with the off-diagonal term deleted and with the identity parameter. These finite samples check individual calculations. Their uniform proofs are in the notes.

The replay completed with exit status zero.

```text
22.12, 22.14: 36084 Weyl actions, 36080 escaping stabilizers
22.9: three full-support planes, order-five transport cycle verified
22.11: both parameter cycles excluded, diagonal and identity controls pass
22.15: 1752 independent weight pairs, binary hyperplanes at ranks 3--6
22.12, 22.14, 22.15: surviving small tuples (p,r,f,d) [(5, 2, 2, 2), (5, 3, 3, 3)]
22.15, 22.17: 76 power sums and four determinant-one closures
Editorial checks: 20 Markdown files and 183 local file links
```
