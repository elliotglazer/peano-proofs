# Checking the ideal counts by Frobenius ranks

[Original note](../../research/erh-zero-test-frobenius-diagnostic-2026-12-17.md) · [Program](../../scripts/check_erh_frobenius.py) · [Output](examples/frobenius.txt) · [R28-04](../erh.md) · [Reproduction](reproduction.md)

## ER-FR01. Scope and provenance

The [note received from the main branch](../../research/erh-zero-test-frobenius-diagnostic-2026-12-17.md) proposes an independent way to calculate $a_n$. Its 96 comparisons and four local examples are reproduced here with a new implementation. The code that produced the earlier totals was not supplied with that note. We also compare against the rational Taylor calculation and add a cubic where a power basis of the full ring cannot exist. These are diagnostic applications of [§3](../../research/erh/continuation/modules/fields.tex). The theorem and its primitive recursive definition use the original lattice procedure.

## ER-FR02. Proof of the calculation

Start with a multiplication table in an integral basis of $\mathcal O_K$, $d=[K:\mathbb Q]$. For each rational prime $p$ form the $d$-dimensional algebra $A=\mathcal O_K/p\mathcal O_K$. In characteristic $p$ the map $F:x\mapsto x^p$ is linear over the prime field by the binomial formula. Its matrix rows are the powers of the basis vectors. They can be found without prescribing which coordinates represent $1$.

For the nilradical $J$, the restriction of $F$ to $J$ is nilpotent. Indeed a sufficiently large power of $p$ kills the exponents of all nilpotents in this finite algebra, including at a ramified prime. For $k>0$, any $F^k$-fixed lift of zero is therefore zero. If $\bar x$ is fixed modulo $J$, then $F^k x-x\in J$. Choose $t$ sufficiently large to kill this difference by $F^{tk}$. Now $F^{tk}x$ is fixed and still maps to $\bar x$. Thus passing to $A/J$ preserves the fixed dimension.

By ideal factorization and the Chinese remainder calculation of §3, the reduced quotient is the product of residue fields of sizes $p^{f_i}$, with one factor for each prime ideal over $p$. In a factor the fixed field of $F^k$ has dimension $\gcd(k,f_i)$. For example, the monic gcd of $X^{p^k}-X$ and $X^{p^{f_i}}-X$ is $X^{p^{\gcd(k,f_i)}}-X$ by subtracting exponents of iterated Frobenius via the Euclidean algorithm. Both polynomials are separable and the second splits into precisely the elements of the factor. Hence
$$
g_k=d-\operatorname{rank}(F^k-I)=\sum_i\gcd(k,f_i)
=\sum_{m\mid k}\varphi(m) H_m,\qquad H_m=\#\{i:m\mid f_i\}.
$$
The last identity uses $\sum_{m\mid b}\varphi(m)=b$, by grouping fractions $j/b$, $1\le j\le b$, by reduced denominator. Solve the triangular equations in increasing $k$ up to $d$, checking divisibility by $\varphi(k)$. Subtract counts at proper multiples in decreasing order. Since $\sum e_i f_i=d$, this recovers all degrees including repetitions.

An integral ideal has one exponent per prime ideal, so the local series is $\prod_i(1-X^{f_i})^{-1}$. The coefficient at $X^j$ counts ideals of index $p^j$. A forward pass from $f_i$ through the truncation adds the coefficient $f_i$ steps earlier to multiply by each geometric series. Multiply the local coefficients at the exact valuations of $n$. All loops here are bounded by the degree, modulus and requested index bound. The method assumes the input ring is maximal. It does not detect maximality by itself.

## ER-FR03. Reconstructing the reported examples

* Compare all indices $1$ through $32$ for $\mathbb Q(i)$, $\mathbb Q(\sqrt5)$ and the field of $t^3-t-1$ with the stable row-lattice count in the [earlier verifier](../../research/erh/zero_test.py). Use the power bases for $t^2+1$, $t^2-t-1$ and $t^3-t-1$ for the modular calculation. The field discriminants have absolute values $4,5,23$. The lattice computation for the second starts with $t^2-5$ and finds the larger order. We compare the counts again in the integral bases it computes.
* At two the golden-ratio basis gives $(g_1,g_2)=(1,2)$ and the wrong order gives $(1,1)$. At 23 the cubic gives $(2,2,2)$, hence two prime ideals of degree one. At two that cubic gives $(1,1,3)$, hence one of degree three. We enumerated every element of the four algebras and counted each fixed set directly to compare with the ranks. We also inverted 274 synthetic degree lists for ambient dimensions one through nine and rejected five inconsistent inputs.
* Use the same $T=1/2$, $a=3/4$, $r=1/8$, $J=2$, $k=1$, $L=2$, $U=2$, $V=3$ as in the [quadratic example](../../research/erh/continuation/checks/check_zero.py). The Taylor polynomial and $E$ from the earlier verifier agree exactly with the values on replacing the lattice counts by the rank counts in all three fields. For both quadratics they also agree with the separate [continuation calculation](../../research/erh/continuation/checks/check_zero.py). Using the nonmaximal order for $\sqrt5$ changes $a_2$ from zero to one. Even keeping the correct $D$, this changes both the polynomial and $E$.

## ER-FR04. A cubic with no integral power basis

Let $u^3-u^2-2u-8=0$ and $v=(u^2-u)/2$. The polynomial has no root among the signed divisors of eight and is irreducible. Direct multiplication gives
$$
u^2=u+2v,\qquad uv=4+u,\qquad v^2=-2+2u+v.
$$
Thus $1,u,v$ span an order. The trace matrix has determinant $-503$, which is squarefree by trial division through 22. The discriminant of an order is the field discriminant multiplied by the square of its index, so this basis is maximal. The power order has index two. The program checks multiplication by change of basis and recomputes the trace determinant.

Modulo two every basis element is fixed by Frobenius. Therefore every element is idempotent, and the algebra has dimension three. No one element can generate it, since the powers of such an element span, together with the unit, a space of dimension at most two. A single generator of the integral ring would specialize to one modulo two. The power order instead gives fixed dimensions $(2,2,2)$ and loses a prime at two. The maximal order gives $(3,3,3)$, hence the factor $(1-X)^{-3}$ and the counts $3,6,10$ at $2,4,8$.

For this fourth case we used the earlier triangular lattice iterator, with a separate pivot-divisibility test for stability under all three basis multiplications. All 32 counts agree with the matrix calculation. This additional example tests both a failure of the power order and the use of an arbitrary integral table in the rank algorithm. It has no bearing on the analytic or tensor estimates.
