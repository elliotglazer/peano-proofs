# The horizontal coordinate and a conductor bound

17 December 2026. Optional refinement of the [even companion proof](../lower/lower.tex) using [its common schedule](../lower/notes/common.md). We use the definitions and proofs there, including [O](../odd/short.tex). The improvement is in the range of the numerical hypothesis.

**Claim.** There is an $I\Sigma_1$ proof that for every odd $N\ge2^{28}$,
\[
   (\forall d\ge1\ \forall w\
   (d^2\le12N\ \longrightarrow\ \neg\operatorname{Bad}_{\Phi}(d,w)))
           \quad\longrightarrow\quad 6R(N)l(N)^3>N^2.
\]
Here $R(N)$ counts ordered triples of primes with repetitions and $l(N)$ is the least nonnegative $j$ with $2^j\ge N$. There is no separate height restriction. Use the common schedule over all five rows, making just the changes below. Let $T=N/2$, $L=\log T$, $X=qr$, $r=|1-2\pi iT\beta|$ and $P=L^2\sqrt{X/T}$ as before.

## TG-E01. Bound the first coordinate of the companion separately

On a minor arc take the shortest nonzero lattice vector and a reduced determinant companion as in O §3. For this calculation divide both vectors by $\sqrt T$, writing $v,w$ for the results, and let $b_0=3.142$, $s=|v|^2$. Thus $|\det(v,w)|=b_0$, $|\langle v,w\rangle|\le s/2$, $s\le2b_0/\sqrt3$. The parity of a vector means parity of the first integer in the original pair. The normalized notation is only for estimates. Lattice searches, parity, comparisons of first-coordinate squares to 6, and comparisons of lengths use the original rational scale after clearing $T$.

Keep $v$ if it is even or if $s\le1.65^2$. Otherwise $v$ is odd. Take $w$ if it is even. In the remaining case, both $w+v$ and $w-v$ are even and primitive. First try the shorter one, calling it $w_0$. If its first coordinate has square greater than 6, take the other vector $w_1$ instead.

The selected even vector always has first-coordinate square at most 6. Indeed $|v|^2<6$ and $|w|^2\le b_0^2/s+s/4<6$ on the switching interval $[1.65^2,2b_0/\sqrt3]$, by convexity. At least one of $w\pm v$ then satisfies the coordinate bound, since $\min(|x+y|,|x-y|)\le\max(|x|,|y|)$. The nearest choice satisfies $|w_0|^2\le b_0^2/s+s$. For the case when we must take the other, set $a=|\langle v,w_0\rangle|/s$. Then $1/2\le a\le1$ and
\[
 |w_0|^2=b_0^2/s+a^2s>6,\qquad
 |w_1|^2=b_0^2/s+(2-a)^2s
           <6+4s-4\sqrt{6s-b_0^2}.
\]
Here $as>\sqrt{6s-b_0^2}$ follows directly from the first inequality. Both upper bounds are convex in $s$. At both endpoints they are below $5.19^2/4$, so vertical vectors are excluded as well. The two conversions of O §3 consequently give
\[
 \begin{cases}
  q\text{ odd}, & X\le 1.65\sqrt T,\\
  4\mid q, & X\le 5.19\sqrt T,\quad q^2\le24T=12N .
 \end{cases}
\]
The second inequality on $q$ uses the first coordinate before the doubling. In this case just using $q\le X$ would not give the stated conductor range.

## TG-E02. Two elementary improvements in the wave estimates

Use the primitive estimate as before at $d\mid q$, under $q^2\le12N$ and $X\le5.19\sqrt T$. Then $d,r\le T$; the auxiliary scales with $q=r=1$ need no other exclusion. At all major arcs the geometric estimates in the common schedule give $X\le1.62\sqrt T$, and for the extra intervals $X\le2\cdot76^2<1.62\sqrt T$ as well. Together with TG-E01 these are all uses of the estimate.

Write $\omega(q)$ for the number of distinct prime factors. Since at most one factor is 2 and every other factor is at least 3,
\[
 \omega(q)\le\log q+\log(3/2),\qquad
 D'=(L/2+2.06)(L+1)
\]
suffices for the mass of nonunits, including at $q=1$. Indeed $\log(5.19)<1.65$, $\log(3/2)<.41$. Now
\[
 2D'+3.5L+23<1.54L^2,\qquad 2\log q+35<4L .
\]
Use these in the derivation of Lemma 1.2 of the even companion proof. The normalized coefficient in addition to the slope term is at most
\[
 \frac{4X}{qT}+\frac{1.54L}{\sqrt T}<.0043,
\]
where the factor $1/q$ just retains the exact ratio $\sqrt q\,r^{3/2}/X^{3/2}$. On the selected half, $\sqrt q\ge2$ and the nonunit loss is at most $(1+\sqrt q/2)D'\le\sqrt qD'$. All remaining character terms occur half as often. The additional coefficient is therefore at most
\[
 \frac{2X}{qT}+\frac{.77L}{\sqrt T}<.0015\qquad (4\mid q).
\]
These comparisons use $L/\sqrt T<.00162$ and $\sqrt T>11585$. The odd adjustment and the pole allowances stay unchanged.

For every balanced list of parities (the full list at $q\ge3$, or the selected half for $4\mid q$ and $q>4$), the average digamma term is $\psi(u)-\log2$ at $u=1/2+.65r$. Apply the same trapezoid bound as in O §2 one unit farther to the right and use the recurrence. This gives
\[
  \psi(u)\le\log(u+1)-\frac{1}{2(u+1)}-\frac1u .
\]
Subtracting $\log(2\pi r)$ from the right side gives a function of $u$ with derivative
\[
               -\frac{u^2+2}{4u^2(u-.5)(u+1)^2}.
\]
Its value at $u=1.15$ is less than $-2.17$. Thus the gamma and conductor terms have mean at most
$\log X-2.17-\operatorname{avg}\log(q/d)$. For the exceptions at $r\ge100$ use $(u+1)/r\le.665$ and $\log(.665/(2\pi))<-2.17$. This includes $q=4$ in the selected half at $X\ge18500$.

In the full average the Euler term stays nonpositive. In the selected average use the same ramified conductor compensation as in that lemma and the same $.02$ cost on unramified primes for $X\ge18500$. Thus the subtraction $g$ in (1.1) of that paper can be $2.17$ whenever $2.12$ was permitted. The subtraction in (1.2) becomes $2.15$. Use the improved coefficients $.0043$ and $.0015$ on the respective right sides. The earlier major and local proofs still apply by weakening these bounds.

## TG-E03. Comparisons and conclusion

All parameters $U,A_0,D,C,G_1,G_2,J$ remain as in the [common schedule](../lower/notes/common.md). Let $y^2=X/\sqrt T$. For $y^2\le.2$ retain the old estimate. For $.2\le y^2\le1.65$ the principal comparisons are unchanged. Since $\log(1.65)<.51$, the new bound is
\[
   \frac{1.5U}{(11585y^2)^{.9}}
     +\left(.595(.5-1.66/U)+.0043\right)\sqrt{A_0}y+.0048 .
\]
For $y^2>1.65$ use $4\mid q$, $X>18500$, $\log(5.19)<1.65$ and the bound
\[
    \left((.595/2)(.5-.50/U)+.0015\right)\sqrt{5.19A_0}+.000004 .
\]
In the unbounded last row, omit the two terms divided by $U$ inside the logarithmic bounds and replace the principal comparison by $36/(160000 y^2)^{.9}$ as before. Testing both endpoints of the middle range by convexity gives the following three upward bounds.

| $U$ | $y^2=.2$ | $y^2=1.65$ | doubled | $D$ |
|---:|---:|---:|---:|---:|
|18.9|.395|1.053|1.057|1.057|
|19.41|.388|1.031|1.030|1.032|
|20.5|.368|.970|.961|.970|
|24|.330|.847|.821|.850|
|unbounded|.202|.561|.491|.60|

Hence the same global minor bounds apply. This completes the changes. The cubic, signed energy, coefficient and count estimates are precisely TG-D07–09, and the arithmetic transfer is unchanged. In particular the alternative companion is selected by bounded rational calculations without reference to any zeros or real sign table. The count stated above follows.

