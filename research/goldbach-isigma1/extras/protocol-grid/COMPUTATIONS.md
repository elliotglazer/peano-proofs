# Calculations and reproduction

The [manifest](files.sha256) gives the SHA-256 of each local program and output. [Inputs and status](PROJECT.md) identify the article and source trees. All programs here use the Python standard library, tested with CPython 3.9.6. From this directory in the research collection, run

```sh
python3 checks/assembly.py > assembly.out
cmp assembly.out checks/assembly.txt
python3 checks/primary.py ../../../../releases/v1.28.0/goldbach-isigma1.tex > primary.out
cmp primary.out checks/primary.txt
python3 checks/numerical.py > numerical.out
cmp numerical.out checks/numerical.txt
python3 checks/negative.py > negative.out
cmp negative.out checks/negative.txt
```

The two file options `--tex` and `--v4` on the first command permit the same inputs at other locations. These options were used to check the assembly prior to release. To compare with the historical source trees see [TG-PG05](palomar.md). The calculation here is independent of any formal verification environment. It uses integer and rational arithmetic. All constants asserted in G are justified by the mathematical arguments there. The checks below give reproducible evaluations of closed calculations and additional controls.

## TG-PG20. Assembly and finite proof

[Assembly checker](checks/assembly.py) and [output](checks/assembly.txt). Input digests are required. At the identified TeX source the rows 189–252, 2886–3143, and 3270–3688 have the exact bytes of [the primary table](../protocol-cloud/primary.tex), [the lower interval](../protocol-cloud/lower.tex) and [the witness appendix](pra.tex). Lines 254–1626 match lines 240–1612 of the [previous assembly](../../v4/goldbach-isigma1.tex). This checks the extent to which earlier analytic reading evidence applies. All 79 labels are distinct and the 206 references have targets. The checker also enumerates the 16 source citation sites. The matching and reference checks address text identity only.

[Finite replay](checks/primary.py) and [output](checks/primary.txt). Parse the single 788-digit hexadecimal numeral in a verbatim block, with least significant bit first. Its lowercase digits without whitespace have SHA-256 `55bfea4c7e8149b875bc6144e77c4d0873d176745959cfadd2240774b3ee53a1`. The program performs trial division by every possible factor through the integer square root for primality of each odd candidate through 8191 and each retained prime. This is independent of the printed sieve and the product gcd. It forms the first sum set directly. At each subsequent even row it removes a positive even residual $t\le W$ exactly when $t+a$ appears in the small prime set. This has the same stopping rule as the low 3780 bits in G. It then consumes the offsets for the odd translates. The prime product and gap checks are repeated.

The result was identical on the section and the fifth assembly. There were 1027 small primes. The two stages used 1321 and 1831 bits with 526 and 558 ones. The 1050 entries above the small table had product length 21459 bits and gcd one with the small prime product. The largest gap was 120222 and the final remainder 81902. [TG-PG07](APPLICATIONS.md) proves sufficiency. Reversing the bits, omitting the final bit, all zeros, all ones and toggling the first bit were each rejected, with the failure locations retained. These checks concern the small certificate. Earlier proof searches with 3152 individual tests are distinct.

## TG-PG21. Primitive estimate, ranges and count

[Calculation](checks/numerical.py) and [output](checks/numerical.txt). The row constants are transcribed in order from G §§7–9. The script recomputes the following inequalities independently.

* Machin's formula bounds, exponential and log brackets, the complete-function growth and derivative constants, the Euler estimate, the critical paired gamma endpoint coefficients and the secant. Its largest of four gamma upper bounds is below $.594377$. The proof that these endpoints suffice is TG-PG13.
* The parity comparison at $u=1.15,r=1$, the unbalanced bound, the pole, the three active progression losses, mass errors and 64-term subtraction. At the two smaller scales the vertical, restoration, zero residue and odd allowances are separate. In particular the exact $q$ projection and the inequality $(2\log4+35)5.19/4<35(1.65)$ are both used in the mathematical comparison.
* The odd harmonic constant after 3 and 5, cumulative credits, four upper expressions in each of nine rows, and five large and four smaller scores. Root estimates bracket positive square roots by floor at scale $10^{14}$ and one additional unit. To upper-bound $x^{-.9}$ for $x\ge1$ use the first grid integer $k$ with $k^{10}x^9\ge10^{140}$. For every logarithm with $1\le x<2^{30}$ remove powers of two, then sum the first 16 terms in $v=(x-1)/(x+1)$ using a tail at most $3/3^{33}$ per logarithm. Positive Taylor sums suffice for exponential lower bounds. Printed upper bounds in millionths are rounded upwards, with both neighboring integers given when the output is an interval. In the unbounded last row $U=24$ in the program denotes the lower endpoint used only in the decreasing expression. The subtractions involving an upper cutoff and the local credits are absent there.
* The three individual power costs, restrictions on the negative singular entries, local weight corrections, model cost with its periodic tail and the count test using the appropriate logarithm at each scale. At $U=18.72$ the fourth expression is at most $1.127992<1.128$. The final two scores are $12001/3900000$ and $770629/225375000$. The controls test the stated bounds on the same side as the proofs. They do not replace the symbolic sign, convexity or monotonicity arguments in [TG-PG14–15](APPLICATIONS.md).

For the separate lattice endpoints and combined small-interval derivation see [TG-LG16](../logic-review/twenty-six.md) and its [exact calculation](../logic-review/checks/twelve.py). For the earlier direct radial checks and tangent at the mean see [TG-SR01–07](../short-review/review.md), whose lattice thresholds are explicitly updated by TG-LG16. The [additional author calculation](../protocol-cloud/README.md) checks the final interval in the release. These comparisons do not use a floating-point library as a premise.

## TG-PG22. Adverse numerical checks

[Controls](checks/negative.py) and [output](checks/negative.txt). This program pins the exact rational script, verifies its unmodified output and runs each mutation in isolation. The checks rejected a decrease of the gamma coefficient, an extra factor in the gamma parity logarithm, smaller active bounds in two distinct ranges, an undersized secondary error, excess claimed gain, an insufficient scalar multiplier for the printed margin, and a ninth negative prime beyond the available eight. Each failure was at the intended assertion. This does not prove any optimality statement. In particular changing an endpoint budget need not rule out an argument with new estimates elsewhere.

The [initial numerical draft](drafts/01-numerical.py) put an extra $.65$ into the numerator of the comparison at $u=1.15$ and stopped at the parity test. That numerator is $2\pi r$ in the positive reciprocal, with $r=1$ there. G had the correct formula. The [first control draft](drafts/01-negative.py) decreased the error coefficient only in the minor bounds where this made the comparison easier. It left its prior upper estimate untouched. The corrected control perturbs that upper allowance directly. The two earlier scripts are retained as unsuccessful drafts. Neither is the computation used for G.

