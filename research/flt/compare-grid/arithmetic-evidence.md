# Check record for DG and WR

17 December 2026 UTC. I read both mathematical notes through their final inequalities and compared their inputs with the versions specified in DG-01. The companion-article argument has a separate verification record. These notes are consequences of the part of that argument through the graph comparison for DG, and through metric transfer for WR. No program is needed to establish either mathematical implication.

## CG-01. Files actually checked

| File | SHA-256 |
| --- | --- |
| [DG-01–07](direct-rank-two.md) | `c7d76212bc61c43ca4c91787eaba3b1a098eb15d596eb6c6d3a37e15a699173e` |
| [WR-01–05](weighted-radical.md) | `643e4b6eb4e693eddcb9d8a66107f61ac154160f02d3d6b21fe89003d218b272` |
| [Rational comparisons](check_constants.py) | `71776786a01406ecd2b7362ebbbc880f026b47b2129dc29cbcbbc30fff5998d0` |
| [Small-height diagnostic](test_small_triples.py) | `1c8bc90ed000807d2d159c3c58cc4096c9852b50f366710cbac676dd94a29ad0` |
| [Run output](arithmetic-checks.log) | `2dd76b71440555de3cabe01ad2d61962ff9594ad56aeb448e32af30d51544b1b` |

## CG-02. Hypotheses and exceptions

* DG requires a primitive positive Fermat triple with $n\ge7$. The later graph construction uses repeated rows only where the order is zero. The coefficient $12$ introduces exactly $2$ and $3$ into the determinant support. The leading restrictions remain the primitive row. Priming a separate packet for each copy is permitted by independence on the active list alone. The graph charge lacks the subtraction of $B(q)R(q)/e^2$, so it includes the extra $2\log2$ accounted for in DG-05. The determinant scaling by $12$ at both layers has total log charge $-\log12$ because the frequency mass is $1/2$ per label. The resulting comparison uses no rank-one limit.
* The line condition in WR is tested under the negation of the estimate, after omitting **only** the weights of primes of order one. In particular primes dividing their own multiplicity still have positive weight. At these the exact second height suffices to remove their penalty entirely from the arithmetic conclusion. Dropping the weight at these places would lose that gain. The field has degree two and every embedding reads the same row at the same order. The local evaluation and code requirements are identical to DG-02–03. An upper bound using C4's rounded remaining charge $0$ would not suffice for WR-05. The exact constant follows from the additional evaluation of the unique conjugate-pair integral.
* At $A=B$, coprimality forces $A=B=1$. The small values $C=2,3$ are covered directly in WR-03. For $A<B$, the factorization $(2B-A)(B-2A)=2(A+B)^2-9AB$ shows that $D=1$ exactly when $B\le2A$. The equality case belongs to the balanced range. For positive $t<2/9$ the logarithmic imbalance control uses only the integral on $[t,2/9]$, so no uniform modulus at zero is assumed. One computes the logarithms on the input table for each positive lower endpoint.
* The estimates concern the PA number sentences described in the two notes. For example the rational inequality in WR-01 is equivalent to $C^{10}(9AB)^{55}<\max(9AB,2C^2)^{55}P_1^{40}P_2^{36}P_3^{26}P_4^{19}P_*^{15}$. Factorization, order divisibility and the empty products are primitive recursive on the input list. All other uses of an analytic inequality have fixed formulas and positive arguments, with the real and field tables as in the two papers.

## CG-03. Diagnostics

From this directory run

```sh
(python3 --version; python3 check_constants.py; python3 test_small_triples.py) > arithmetic-checks.log
```

The stored run used Python 3.9.6. The first program uses integers and exact rational pairs. It duplicates the displayed finite comparisons in DG and WR and rejects a changed logarithm endpoint and a smaller imbalance exponent in the same argument. It is independent of any floating-point logarithm, exponential or trigonometric evaluation.

The second program recomputes the weighted contributions of each integer by trial division. For coprime $A,C$ with $B=C-A$, the three terms are pairwise coprime, so multiplication of their three contributions gives the desired product of powers. Multiplicity tables are tested separately at exponents $2,3,4,5,6$. All triples with $1\le A\le C/2$ and $2\le C\le4000$ are enumerated subject to that gcd test. The check uses the denominator-cleared inequality above with common factors cancelled. Altering all multiplicity contributions to one first gives a failure at $(1,1,2)$. With the actual exponents the stated comparisons held for 810599 balanced and 1621202 unbalanced triples. This finite search has no role in the proof of the unbounded assertion.
