# Referee addendum on the condensed Corollary 18

I checked the 23-page version of *Finite six-chromatic unit-distance graphs in the plane*, assembled TeX SHA-256 55a470a98ee72ccff8bd37cda5954c3cdb3f5e3aa2b5bcee563781ad65d32650, inserted section 67fcd586bf8b6b6fa3d5fe528c637170681e16fc02f8bc2c1399e45117c9678e and PDF cd118e7b0911e76d655bdebc511da9817a09d572d3c3ede63e67b1e12e5aa0a3. The dimensional formula, planar case, spectral comparison and size argument retain the proofs checked in [the prior record](../review.md). The text of Corollary 17 is unchanged. The condensed replacement introduces two applications different from that draft. Both pass the checks below. I inspected the rendered pages 22 and 23. Corollary 18 immediately follows Corollary 17 and the cited items resolve as expected.

## Marked tetrahedra in three dimensions

[Unit-distance graphs from finite Fourier certificates](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/earlier/v1.21.0/radicals.tex), TeX SHA-256 8c84d2325795ef45881c54a48572afb60ad7108ae4affc7aaf9ee9359f016ae1, Definition 1, Proposition 5 and §7.1. I read the definition and its normalization, the proof of Proposition 5 and the two marked tetrahedra in §7.1. At $k=6$ the simplex inner product is $(6I-1)/5$, where $I$ indicates matching labels. For the two tests with unordered coefficients $b=1/10,17/100$, the inequality with constant $8b/5$ comes from multiplying the unweighted test by $6b/5$. Over ordered pairs each coefficient is halved. The objective is
\[
 91/1000-(131/50)/5 + (8/5)(27/100)=-1/1000 .
\]
Hence $\rho=(k-1)g/(ka)=1/3144$. Proposition 5 applies to the same periodic grid tables as the three-space transfer. The direct identity using uncentred equality indicators gives the same ratio, with gap $1/1200$ and $a=131/50$ in Corollary 17's convention.

The four squared radii are $128,48,27,251$ in units $1/128$ and the respective sinc coefficients are $1000,400,170,510$ in thousandths. [check_short.py](check_short.py) expands the four series together, with integer denominators cleared through index 79. Its 513 evaluations have minimum at 73, with floor in millionths equal to 1702 for the normalized polynomial. This is enough for the stated lower bound of $8/5000$. The alternating tail, curvature bound, chord width and large-argument estimates are checked with rational inequalities. The squarefree-rotation theorem in [the source record](../source-sha256.txt) uses $X=2^{32}$ at $u=3144$ as well, giving $2^{2^{448}}$ by Theorem 1(2)–(3).

## Cubic starting estimate

For $m>2$ the discriminant in $x^2$ of $P_{m,2}=1-x^2/(2m)+x^4/(8m(m+2))$ is $(2-m)/(4m^2(m+2))<0$. Differentiating the cubic in $x^2$ gives $-P_{n+6,2}/(2(n+4))$. Thus the endpoint checks
\[
 P_{8,3}(5)=691/9216,\qquad P_{9,3}(11/2)=9613/359424
\]
suffice. The omitted fourth term is positive and the successive ratios are below one. This proves $f_{n+4}>0$ throughout, giving first the monotonicity and then the positivity of $f_{n+2}$ by its endpoint check. The identity for $f_n'$ and the energy estimate give both claimed base bounds. The program evaluates each of the higher truncation tests and verifies the energy comparisons.

Run with CPython 3.9.6 and the standard library. The output [check_short.txt](check_short.txt) was identical with and without optimization.

~~~sh
python3 -B -E -I check_short.py
python3 -B -E -I -O check_short.py
~~~

No numerical search, arbitrary real equality tests or unpublished external result is required for these two changes. This record concerns the condensed addition to the existing manuscript. It preserves [the earlier proof](../simplex.tex) as a separate alternative. The further [eight-colour supplement](../eight-proof/eight.tex) has no role in this condensed proof.
