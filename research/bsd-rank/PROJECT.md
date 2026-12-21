# The arithmetic rank problem over the rationals

**First edition, 21 December 2026.** The target is the rank assertion for every elliptic curve over $\mathbb Q$. The [main paper, EQ](../../releases/bsd-rank-v1.0.0/rank-equality.pdf#page=3), fixes the arithmetic statement in §§1.1–1.2. The [papers and scope](README.md), [application register](VERIFICATION.md), [changes](FINDINGS.md), [source comparisons](SOURCES.md) and [research notes](RESEARCH.md) belong to `bsd-rank-v1.0.0` in `public-v1.45.0`. All results are informal.

## The sentence

Quantify over two integer codes $A,B$ with $\Delta=-16(4A^3+27B^2)\ne0$. Write $E$ for $y^2=x^3+Ax+B$ and $D=6|\Delta|$. A general equation over $\mathbb Q$ reduces to this form by completing the square, translating the abscissa and clearing denominators by a change of scale. Points are given by reduced rational coordinates with a separate symbol for the origin.

For $p\nmid D$ set $a_p=p+1-\#E(\mathbb F_p)$ and generate the Dirichlet coefficients from the local factors $(1-a_p p^{-s}+p^{1-2s})^{-1}$, omitting all primes dividing $D$. Let $b_{k,b}$ be the rational approximation at precision $b$ to the coefficient of index $k$ about $4$, with exactly the truncations of [EQ §1](../../releases/bsd-rank-v1.0.0/rank-equality.tex#L69-L122). Set

$$
M_d=2^{4(d+4)^2}D^{3d-5},\qquad
\ell=\operatorname{bits}(M_8),\qquad J_0=3(\ell+5),\qquad K=\ell+t+4,\qquad p_t=t+3K+3.
$$

Write $\mathsf P(E,j,w)$ for the bounded relation test of [RA, Proposition 2.2](../../releases/bsd-rank-v1.0.0/rank-arithmetic.pdf), with the empty tuple accepted at zero. Write $\mathsf V(E,j,t)$ for

$$
\left|\sum_{j\le k<K}\binom kj(-3)^{k-j} b_{k,p_t}\right|>2^{-t}.
$$

[Theorem 1.1](../../releases/bsd-rank-v1.0.0/rank-equality.pdf#page=3) asserts PA provability of the universal closure over nonsingular inputs of the conjunction below. All other number variables run through the natural numbers.

| Clause | Condition on the input | Complexity after closure |
|---|---|---|
| G | For $d\ge4$ and all $k,b$, the absolute value of $b_{k,b}$ is at most $M_d d^{-k}+2^{-b}$. | $\Pi^0_1$ |
| U | There are no $j,w,t$ with both $\mathsf P(E,j+1,w)$ and $\mathsf V(E,j,t)$. | $\Pi^0_1$ |
| W | There are $j<J_0,w,t$ with both $\mathsf P(E,j,w)$ and $\mathsf V(E,j,t)$. | $\Pi^0_2$ |

The claim concerns proofs of sentences in arithmetic. The usual analytic interpretation identifies the least successful index with the order at $1$ of the Hasse–Weil function. No unconditional leading-coefficient formula or finiteness assertion for the Tate–Shafarevich group is made. RA, Corollary 8.2, retains a conditional estimate.

## An elementary search for generators

Define $X=1+|A|+|B|$ and $D_*=2^{2^{24}}X^{30}$. Let $T_5(z)=2^{2^{2^{2^{2^z}}}}$. Measure the abscissa by the maximum of the absolute numerator and the positive denominator, with height one for the origin. [Theorem 1.2](../../releases/bsd-rank-v1.0.0/rank-equality.pdf#page=4) uses the positive minor test in (1.3) on tuples of length below $J_0$ and height strictly below $T_5(D_*^{3000000})$. The maximizing length gives the rank. Torsion and a basis modulo torsion can be found at height at most $T_5(D_*^{3000001})$.

There is no bound of this kind here on the precision $t$ at the first successful index. The proof of W uses arithmetic induction at full strength in the comparison. Whether the same uniform rank sentence has a proof in $\mathrm I\Sigma_1$ remains open in this work.

## Scope of the verification

The [arithmetic comparisons](VERIFICATION.md) specify which hypotheses have to be supplied to each intermediate theorem. The deduction of G, U and W makes no additional conjectural assumption. Other implications in the collection retain their hypotheses. The four [working drafts](drafts/) supply context for weaker arithmetic and are outside the asserted proof of rank. The [computation record](computations/LEDGER.md) specifies the role of finite certificates and the limits of the numerical checks.
