# T25 review of soluble signalizers

**Result.** The [revised T25 proof](../T25/Soluble.md) passes the induction and local group checks. On one elementary abelian operator group $E$ of rank at least four, compatible soluble $p'$-values on the lines have a soluble $p'$-completion with exactly those fixed groups. No Fitting height bound or limit on the number of primes is needed.

* [PROJECT.md](PROJECT.md) gives the exact input, including arbitrary operator kernels.
* [Review.md](Review.md) checks the submitted proof, records the clarifications and distinguishes propagation from existence of the hypotheses.
* [Weight.md](Weight.md) proves the theorem by a second induction on $\sum_L |K_L|$. Section 7 gives finite bounds and the $I\Sigma_1$ transfer.
* [test_weight.py](test_weight.py) checks the constructions on a soluble table of order 132 and tests failures at deliberately altered inputs.
* [SHA256SUMS](SHA256SUMS) identifies the reviewed inputs, independent proof, review and test with LF line endings.

The result does not settle rank three in general. In the application to [T25](../T25/PROJECT.md), balance on the marked pairs and solubility on the lines of one sufficiently large elementary subgroup still need justification for the relevant case. The completed signalizer gives no classification certificate by itself.

## Independent finite checks

Run this command in the present directory with CPython 3.12 and its standard library. The program builds its input and uses no network, auxiliary files or external algebra package.

~~~text
python -B -X utf8 test_weight.py
~~~

I obtained the following deterministic output.

~~~text
group, derived, common fixed, subgroups, invariant 132 33 12 132 32
normalizer comparisons 1064
triple intersections rank 4 [(1, 604500), (6, 16120)] rank 3 [(0, 3875), (1, 620)]
prime, Sylows, Hall data in X,C 2 3 (1, 33, 33) (1, 3, 3)
prime, Sylows, Hall data in X,C 3 1 (3, 22, 22) (3, 2, 2)
prime, Sylows, Hall data in X,C 11 1 (1, 12, 6) (1, 12, 12)
initial weight 5592
proper normalizer count and max, quotient count and max 22 1872 9 1872
prime, weight, completion, normal join 2 1398 33 33
prime, weight, completion, normal join 3 932 22 22
prime, weight, completion, normal join 11 1872 12 6
invalid line and incompatible Hall choices rejected
~~~

The group is $X=D_{22}\times D_6$ with the subscripts denoting orders. Each dihedral group is the group of affine maps $x\mapsto a+(-1)^b x$ over the prime field of size 11 or 3. The operator group is $E=\mathbf F_5^4$. An operator of first coordinate $i$ multiplies the first translation parameter by $3^i$ modulo 11 and fixes the other three parameters. Indeed 3 has order five modulo 11. The common fixed group $C$ has order 12. Give each line $L$ the value $C_X(L)$, equal to $X$ for the 31 lines in the kernel hyperplane and to $C$ on the remaining 125 lines. Thus the original weight is $31\cdot132+125\cdot12=5592$.

The program enumerates all subgroups by adjoining one element at a time and closing under products by the generators. In a finite group the positive products include inverses. It checks associativity of the group table, the operator action, the abelian derived group and the normalizer lemma (6) of [Weight](Weight.md) for every subgroup, every one of the three primes and every prime-power subgroup of that subgroup, including the identity. On the invariant subgroups the 22 proper normalizer steps and nine normal quotient steps all strictly decrease weight. For quotients the program evaluates the projected line orders by dividing by the order of the intersection with the kernel.

For each prime $s$ the Sylow count is the number of $E$-invariant Sylow $s$-subgroups of $X$. Each subsequent triple gives the number of invariant Hall $s'$ choices, their intersection order and the order of the normal $s'$-core, in $X$ and $C$ respectively. For $s=11$ the Hall intersection has order 12 and is not normal in $X$, while the normal core has order 6. The completed Hall intersection values therefore cannot be assumed to give a normal subgroup. The normality proof instead uses the join of the hyperplane intersections of the local normal cores. The test checks (4) on every line against all 806 planes, 156 hyperplanes and the full operator group, for each prime. It verifies generation of the intersections by the hyperplane values and normality of that join. On this actual soluble group those joins can be nontrivial. Their vanishing in the proof uses minimal failure.

Two negative assignments retain soluble invariant groups inside their respective centralizers. One replaces a single kernel line group by $C$. The other replaces the canonical intersections on two kernel lines by different invariant Hall $3'$-subgroups of order 44. Both fail the ordered fixed-group comparison. The geometry check counts all triples of distinct hyperplanes over $\mathbf F_5$ in dimensions four and three, grouping them by the number of lines in the common intersection. All rank-four triples have a common line, whereas 3,875 rank-three triples have none. This tests the rank requirement of the proof and does not refute a different rank-three theorem.
