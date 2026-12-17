# Protocol A review 7 — D18.3 addendum

**Verdict.** Pass. The strengthened Corollary 18 follows with $k=2^{4\lfloor d/4\rfloor-6}$ and chromatic number exactly $k+1$. I checked the revised argument independently, including the small margins in Lemmas 22–24, the finite cutoff in Lemma 20, and the generator and rate checks. I found no blocking issue.

Reviewed SHA-256 digests are

~~~text
9557ef23b3fc7bc37b60a0481875fe29c58fc27fe847e11dca5993790bf9256c  double.tex
850fec42be348e536f373a3a9a51e5076425e25b7dc2030a76ff4a5c32a65625  notes/witness.py
c03565a0b49bb12d5baed1968cf661d3ca62f7174cc6fd3b3b0b648fde2610e1  notes/rates.py
~~~

## Midpoints and the endpoint estimate

After reflection and extension by whole cells, the change from the centered midpoint error is at most $-4h^2+4h^2/3\le0$. Added cells have nonnegative midpoint error by concavity, including the integrable endpoint case. Singularities at nodes give a vanishing product. For $2N$ symmetric cells the centered error is

$$
2\ln\frac{(2N)!}{4^NN!}-2N\ln N+2N
=\ln2+2(R_{2N}-R_N)<\ln2.
$$

Here $R_n$ decreases strictly because $\int_n^{n+1}dx/x>1/(n+1/2)$. This gives the factor 2 without a limiting estimate.

For $g$ in Lemma 23, let $H=(t-x)w(t)-F(t)+F(x)$. At $-1,-1/2,0,1/2,1$ its successive signs are $+,-,\ge0,\ge0,-$. This follows by comparing interval means with endpoint densities. The sign of $H'=(t-x)w'(t)$ on the outer intervals and the monotonicity of central averages imply the stated two peaks and single intervening minimum. At $x=0$ the minimum can occur at zero. At $x=1/2$ the right peak can occur at the cusp. Both yield the same variation formula.

The minimum is an average over a central interval, hence $b\ge3/(2\pi)$. Splitting $[-1,x]$ at zero gives $g(-1)\ge3/(2\pi)>7/15$. On $[x,1]$ the central and outer means are each at least $3/7$, so $g(-1)g(1)>1/5$. Thus

$$
\frac{p_1^2p_2^2}{b^2g(-1)g(1)}
\le 5\left(\frac{(3/4)(2\sqrt3/\pi)}{3/(2\pi)}\right)^2=15.
$$

Taking logarithms bounds the entire variation. The midpoint loss for this regular term uses half the variation, so the combined product factor is $2\sqrt{15}$.

## Bessel estimate and root placement

The one-sided count includes a crossing at $s=2\nu$. At every counted zero $j_i$, it implies $\nu(1-F(\nu/j_i))>i-1/2$, giving $r_i>\nu/j_i\ge1/2$. Every changed root moves toward $1/2$ from above, decreasing the absolute quadratic factor for $0\le x\le1/2$. The unmatched positive roots contribute no interior sign change on $0<s<2\nu$. The central node supplies the single remaining factor $x$ because $2m+1=\nu$.

The delicate initial estimate in the replacement tail proof is valid. The series bounds give $-1/8\le Y'_0(1)=J_0(1)/2-J_1(1)\le-7/128$. Therefore

$$
E_0(1)\le \frac1{64}+\frac54\left(\frac{49}{64}\right)^2
=\frac{12261}{16384}=\frac34-\frac{27}{16384}.
$$

The order-raising matrix on $(Y_n,Y_n')$ has rows $(a_n,-1)$ and $(1-a_n^2,a_n)$. Its two shears and rotation bound the **squared** norm ratio by $(1+a_n)^4$. As $4\sum_{n<\nu}a_n=2\nu^2/t$, this yields the asserted exponential. The direction of each energy comparison matters. At $t\ge s\ge2\nu$, $E_\nu(s)\le E_\nu(t)$ and $E_\nu(t)$ is bounded above by the squared Euclidean norm, whereas $E_0(t)$ bounds that norm at order zero from above and decreases for $t\ge1$. Holding $s,\nu$ fixed and letting $t$ increase gives $E_\nu(s)\le E_0(1)<3/4$. Since the coefficient of $Y_\nu^2$ exceeds $3/4$, we get $|J_\nu(s)|<1/\sqrt{s}$.

In the final product, the factorial and potential exponentials cancel to give $2^{-2\nu}$. The remaining multiplier is at most $2e\sqrt{15}\sqrt{\nu/s}\le e\sqrt{30}<15$, using $30(49/18)^2<225$. Consequently $B=15\cdot2^{-2\nu}$ suffices.

## Finite cutoff and graph

The simplex identity in Lemma 19 follows by integration in the last variable and the symmetric recurrence for divided differences. The simplex volume cancels the factorial in the derivative average. In Lemma 20 the omitted multiplier is zero and $B\ge0$. The projected pairing is at least $\rho^2/16$. The omitted $L^2$ norm is at most $(\nu/N)\sqrt{\rho}$, so the given cutoff costs at most one extra factor 2 in the first term. The two upper exponents $-D^2+6D+4$ and $1-5D/2$ are each strictly below $-2D-5$ for $D\ge16$.

Now $kB=15/16$ and $D-6=2\nu-4\ge d-9$, with equality in the last inequality for $d\equiv3\pmod4$. The lattice input $u=2^{6D^2}$ is unchanged. The bound $27+\log_2 D<D^2$ gives the claimed order for every $D\ge16$.

With CPython 3.12.14, I ran the following commands relative to the supplement.

~~~text
python -E -B -X utf8 notes/rates.py
python -E -B -X utf8 notes/witness.py --check
python -E -B -X utf8 notes/witness.py 19
python -E -B -X utf8 notes/witness.py 20
python -E -B -X utf8 notes/witness.py 18 --table
~~~

All checks passed. The printed thresholds were $2^{10}+1$, $2^{14}+1$ and $180289$, respectively. One optional test improvement is to assert the emitted chromatic threshold in the uniform loop of the generator's self-check, alongside its current tests of the exponent relation and $u$.

Table 1, the defining formulas in §§10.5–10.6, and the hashes of coefficients.json, profiles.py, verify.py and recheck.py agree with the first review. The added zero-padding convention preserves every squared distance. The earlier independent bound $F(s)\ge2^{-52}$ therefore carries over. The separate program 07-direct.py pins the first manuscript hash, so its recorded run pertains to that version.
