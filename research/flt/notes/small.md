# Equal exponents and the small signatures

These are original mathematical notes for the descent and the reduction of a primitive Fermat equation. They also record the limitations of two alternative estimates.

## FL-SM-N1. Size of the finite problem

In a positive solution $a^n+b^n=c^n$, divide all bases by a common gcd. If a prime divides any two bases, it divides the third. The primitive positive bases therefore satisfy $\operatorname{rad}(a^nb^nc^n)\le abc<c^3$. At $n\ge5$ even an estimate with exponent $3/2$ wins, since $(abc)^3<c^9<c^{2n}$. A numerical height bound on $c^n$ bounds $n$ too, by $c\ge2$ and $2^n>n$. Thus the Fermat application only requires a fixed precision in an abc inequality. No analogous strict comparison with exponent $3/2$ works for $n=4$. The two remaining exponents admit uniform descents.

A closed bound can be far larger than a feasible search. Given a truly closed bound, outside arithmetic one can justify the resulting true bounded sentence by a theorem on the ordinary natural numbers. A primitive recursive proof builder expands the numerals, performs the bounded comparisons and joins the finitely many proofs. The external result then concerns only the standard value of this single bounded sentence. This route requires checking the relevant published statement, even when no effective constant is imported from it. An estimate with an unspecified parameter chosen separately in a model of arithmetic would be insufficient.

## FL-SM-N2. Cubic and biquadratic descent

The structure of the three-cubes argument is from [Beal’s conjecture and primes of order three, §2](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L401-L532), SHA-256 `186ac2dc0717c50f642fd5b5fdaaec4adc0c780364b2fba8fad68e2726288c8a`. One can discard all ideal theory and heights. Use signed pairs with relation $\omega^2+\omega+1=0$, $\rho=\omega-\omega^2$ and descent on the absolute product of signed bases. Descent on the largest positive base would require an extra sign convention. The factor $\omega x+\omega^2y$ has order one at $\rho$ when $3\mid x+y$. Its quotient by $\rho$ is a cube up to a unit, which is a sign because $9\mid x+y$ and $3\nmid y$. The latter congruence must be read modulo $3$, not merely modulo $\rho$. When the root is $u+v\omega$ the trace produces the factor $9uv(u-v)$, and hence three smaller signed cubes.

For exponent four prove the stronger impossibility of $a^4+b^4=c^2$. The first primitive right triangle has legs $a^2,b^2$, with $a$ odd. In its parametrization $c=R^2+S^2$, $a^2=R^2-S^2$ forces $R$ odd. This orientation is needed before inferring that $R$ is square from $2RS=b^2$. The second triangle has legs $a,S$, with hypotenuse $R$. Its half-product yields two coprime squares and the smaller hypotenuse in the new fourth-power problem is $\sqrt R$, an integer by the first step.

## FL-SM-N3. A limitation of isolated first readings

For the six rational flags of the same source, lines [867–934](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L867-L934), a single layer on $1\le z\le b$ gives the isolated reading $\min(zw/2,c-zw/2)$ at contact $c>0$. The integral against $dz/z^2$ with charge $Sw$ for a line of height $S$ is
$$
 w(\log(c/w)-(\log b)/2-S)+w-c/b
$$
for $1\le c/w\le b$. Otherwise it is linear in $w$, increasing or decreasing to this interval or maximized at $w=0$. The optimal normalized gain divided by $c$ is $(e^{-S}\sqrt b-1)_+/(b-1)$ for $b>1$. Put $x=\sqrt b$ and $u=(\sqrt3/2)^{1/2}$, so the two flag types give coefficients $u,u/\sqrt3$. The combined numerator $(ux-1)_++(ux/\sqrt3-1)_+$ is strictly less than $(x^2-1)/3$ for every $x>1$. With only one positive term this follows from $9u^2<8$, and with both terms from $9(u+u/\sqrt3)^2<20$. Indeed $u^2=\sqrt3/2$ and $(u+u/\sqrt3)^2=1+2/\sqrt3$. On the twelve-point cover each flag type applies to a quarter of the points, so this isolated single-layer mean falls short of $1/12$. The comparison is solely about this profile and these local lower estimates. It does not rule out stronger readings or different arguments.
