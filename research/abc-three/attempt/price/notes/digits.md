# Sparse polynomial digits and lifts at all primes

17 December 2026 UTC. This note continues [T3-P03](starting-point.md) and [T3-P08–10](polynomial-masks.md). The two calculations below address different restrictions on the construction. They do not together supply a three-exponential proof. The first is relevant to coefficient extraction as in [AR3-X08](../../arrays-next/notes/triangular.tex), read at SHA-256 `c0aabdf0ae51775e291e9ba5355a53514b1e8efb0684f89a942c67054390554d`. The second has a two-sided strengthening in [AR3-X11](../../arrays-next/notes/units.tex), read at SHA-256 `56258c03b862b12aa995d0b3ee3c99902dafa17ca64d50711870009ca0c130fc`. All computations here are on finite lists. No numerical diagnostic is an input.

## T3-P25. Discarding the residues hit by a polynomial relation

Let $r\ge1$ and $P(X)=P_0(X^r)$ with $P_0$ monic of degree $k_0\ge1$ over the integers. Write $k=rk_0$. For each $F\in\mathbb Z[X]$ let
\[
                F(X)=\sum_{i=0}^{k-1} X^i F_i(P(X)).
\]
There is exactly one such representation with $F_i$ polynomials over the integers. The leading degrees $i+k j$ are distinct and every monomial is reached with coefficient one by $X^iP(X)^j$. The same assertion works over any field. All terms in the representation of a monomial have the original exponent modulo $r$ in their index $i$, by ordinary monic division. This last assertion only uses the support condition on $P$.

Suppose a proposed matrix of motions has entries in
\[
                 W(X,E)=\sum_{a=0}^{d} X^a W_a(E),
                \qquad 0\le d <r .
\]
A list of additional scalar variables constant in this formula can be incorporated into the $W_a$. For an integer $v$ consider probe rows
\[
      X^i P(X)^j (v-P(X))^b,\qquad 0\le i<k,\quad j,b\ge0 ,
\]
and multiply by $W(X,v-P(X))$. On the component with output index $h<k$ satisfying $h\bmod r\ge d$ the coefficient polynomial in $H=P(X)$ is exactly
\[
 \sum_{\substack{0\le a\le d\\i+a=h}}
                          W_a(v-H) H^j (v-H)^b .
\]
Indeed when $i+a\ge k$, the residual $i+a-k$ lies between $0$ and $d-1$. All the output indices in its monic division are in discarded classes. Otherwise no reduction is needed. In particular the result is independent of the coefficients of $P_0$. For example if the sum norm on coefficients of $W_a$ is at most $B_0$, and their degrees in $E$ are at most $D$, the retained entries of the coefficient array in $H$ are at most $B_0(1+|v|)^{D+b}$ in absolute value.

If the matrix with the indicated probe rows is offered at sufficiently many distinct ordinary values of $X$, indexed at the stack site, that site can convert it into the retained coefficients by one linear map. It suffices to take more points than the maximum degree of the specialized entries in $X$. This uses ordinary Vandermonde interpolation followed by the monic reductions above, all on the same side. At a finite place there is no need to claim this interpolation has unit denominator for arbitrary points. In a cheap-stack application one may use the **retained integral coefficients themselves** as the stack in characteristic zero. Any residue-field activation proof by conversion from actual points must then avoid the fixed determinants of the conversions. At places used for approximation the retained formula has no such divisors.

This observation would permit a large common digit polynomial in the presence of a motion of sufficiently small polynomial degree in $X$ apart from its $E$ input. It does not prove that such a motion exists or that the retained columns suffice for a common decoder. A special danger is taking $P_0$ of high degree and implicitly treating $W$ for a central displacement as a polynomial while its intermediate mask permutations change. The [interpolation obstruction](noncentral.md) applies to some such proposals.

## T3-P26. Integral representatives of small size in an extension

Here is a version with no unit hypothesis, with the modulus an ordinary rational integer. Take an algebraic integer $\alpha$, let $D$ be its degree and $A\ge1$ bound all its archimedean absolute values. Fix $b\ge2$. Then in a finite extension there is an algebraic integer $\beta$ with
\[
           \beta-\alpha\ \in b\,\mathcal O,\qquad
                          \max_\sigma |\sigma\beta|\le4b.
\]
In particular the congruence holds at every place over each factor of $b$. There is no useful small bound on the degree in this assertion.

To see this, put $R=\mathbb Z[\alpha]$ and $C=D A^{D-1}$. Fix $h\ge1$ with $2^h\ge C$ and $n>h$ a multiple of $h!\,b^h$. Construct
\[
       B(Y)=(Y-\alpha)^n+
           \sum_{i=1}^n b^i c_i (Y-\alpha)^{n-i},\qquad c_i\in R.
\]
For $i\le h$ take $b^ic_i=\binom ni\alpha^i$. Indeed $b^h$ divides $\binom ni$ since $i!\mid h!$ and $n$ is a multiple of $h!b^h$. The first $h$ subleading coefficients in ordinary powers of $Y$ therefore vanish, by comparison with $Y^n$. At step $i>h$ take $c_i$ to make the coefficient at $Y^{n-i}$ a representative modulo $b^iR$ with integer power-basis coordinates in $[0,b^i)$. This never affects higher coefficients. Its magnitude at any embedding is at most $Cb^i\le(2b)^i$. At $|Y|\ge4b$ the sum of the lower terms divided by $|Y|^n$ is bounded by $\sum_{i=1}^n2^{-i}<1$. The same bound holds after all embeddings of the coefficients. Any root $\beta$ is integral and has the asserted size. The polynomial $b^{-n} B(\alpha+bZ)$ is monic over $R$, giving the stronger divisibility in the statement. One can check integrality by the integer multiplication matrix on the finite monic quotient followed by evaluation. A rational upper bound for $A$ and ordinary integer search for $h,n$ suffice.

A representative in the original field or of a specified degree is a much stronger demand. For example let $\alpha^k=v$ with positive squarefree $v>1$. The power-basis order $R$ has the following simple obstruction. In an integral linear combination $\beta=\sum_{j<k} c_j\alpha^j$ with $\beta\equiv\alpha\bmod bR$, the coefficient $c_1$ is nonzero if $k>1$. Here the degree is $k$ by reduction at a prime dividing $v$ to first order. Averaging the conjugates of $\beta$ against the inverse first powers of the $k$th roots of unity gives $c_1 v^{1/k}$. Thus some conjugate has size at least $v^{1/k}$. The extension in the construction avoids this short order.

## T3-P27. Algebraic digits for a common family of directions

One may make a list of directions for an entire family of rational congruence moduli, with the number of directions depending on the desired height reduction rather than on the number of moduli. For any algebraic integer $\alpha$ of maximum archimedean norm at most $A\ge1$ and integer radix $b\ge2$ choose $d\ge1$ with $b^d\ge A$. There is one finite extension with algebraic integers $\gamma_0,\ldots,\gamma_d$ such that
\[
                  \alpha=\sum_{j=0}^d b^j\gamma_j,\qquad
                   \max_{\sigma,j}|\sigma\gamma_j|\le 9b .
\]
Indeed set $\alpha_0=\alpha$, take $\gamma_j$ by T3-P26 for $\alpha_j$ with modulus $b$, and put $\alpha_{j+1}=(\alpha_j-\gamma_j)/b$ for $0\le j<d$. Each new conjugate bound is at most the old one divided by $b$ plus $4$. Consequently the final bound is at most $1+4/(1-1/b)\le9$, and we take $\gamma_d=\alpha_d$. The recursion is on finite presentations of algebraic number fields with explicitly computed coefficients, integer estimates and chosen factors of monic polynomials. Polynomial reduction in their power bases and field operations are finite computations. For the one induction where the tower length is variable one can instead carry multiplication tables in a basis over the rationals. An extension by a factor of degree $e$ uses the product basis with powers $0,\ldots,e-1$ and reduction by that factor. Number induction on this list, with irreducibility expressed by absence of an admissible factor, suffices.

For every positive integer $m$ take $u_{m,j}$ the least nonnegative residue of $b^j$ modulo $m$ and put
\[
          z_m=\sum_j u_{m,j}\gamma_j,\qquad
          \alpha-z_m=\sum_j (b^j-u_{m,j})\gamma_j .
\]
The difference has coefficients divisible by $m$ even **before evaluation** of the formal linear combination, and $|z_m|\le9b(d+1)m$ at all embeddings. Thus the main radical coordinate alone admits a simultaneous description in $d+1$ integral directions, with no loss from a choice of a place over a rational prime. For example, when $\log A\le H/k$ and we want a bound on the logarithm of $z_m^k$ of order $H/M$, taking $\log b$ about $H/(2kM)$ uses $O(M)$ directions, subject to $k\log(9(d+1)m)\le H/(2M)$.

The distinct directions still have to be admitted in a mask. In a two-step upper triangular example, the central entry is $z$ and a right displacement on the second simple step by $y$ changes it by $xy$. If $x$ has the listed directions and interpolation uses even just $y=1$, the resulting central offset must also be absorbed. The univariate polynomial-box estimate in T3-P08 uses a common multiplicative generator, which this construction does not provide. Also, the residual coordinate $\widehat v-z_m^k$ need not have a common short linear expression from this procedure. Thus this is a reduction of one issue concerning arithmetic height and simultaneous congruence, and leaves the transport problem open.
