# Finite witnesses for several widely separated distances

**Research draft.** This supplies the exponential family asked for in the [research proposal](hadwiger-nelson-finite-transfer.md) in connection with [Erdős problem 706](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/706.lean). It is an application of the several-distance version of the [quantitative transfer theorem](hadwiger-nelson-quantitative.md), including its planar lemma. The numerical estimates below have a [separate rational checker](../scripts/check_hn_lacunary.py). It checks nine rows, each valid for **every** number of distances.

For background on this method see [Bass, *Monochromatic distances in finite colorings of the plane*, §3, Lacunary sets](https://github.com/outsidetext/euclidean-chromatic-transfer/blob/main/preprints/Monochromatic-distances-in-finite-colorings-of-the-plane-October-14-2026/paper.pdf). We use geometric Fourier weights, isolate the first scale above a cutoff and check the resulting single-variable inequality on a small fixed mesh. The finite graph and coordinate bounds here come from the all-character construction. No priority claim about the negative answer to the polynomial question or optimality of the parameters is intended.

## 1. Statement

Choose any row. For integer $r\ge1$ and positive algebraic numbers $d_0<\cdots<d_{r-1}$ satisfying $d_{i+1}\ge qd_i$, there is a finite set of algebraic points in dimension $n$ whose graph joining **all** pairs at one of the listed distances has chromatic number strictly greater than $w^r$.

| Dimension $n$ | Ratio $q$ | Base $w$ |
|---:|---:|---:|
| 2 | 244 | $3$ |
| 2 | 256 | $301/100$ |
| 2 | 4096 | $67/20$ |
| 2 | $10^8$ | $87/25$ |
| 3 | 40 | $5$ |
| 3 | 64 | $26/5$ |
| 3 | 256 | $11/2$ |
| 3 | 4096 | $559/100$ |
| 3 | 20000 | $28/5$ |

In particular take $d_i=244^i$ for a planar example with $r$ forbidden **integers** and chromatic number greater than $3^r$. The graph size and coordinate bounds in §4 are uniform in $r$.

## 2. One estimate for every number of scales

Write $J(x)=\Omega_2(x/(2\pi))$, the circle average of $\cos(x\cos\theta)$, and $S(x)=\Omega_3(x/(2\pi))=\sin(x)/x$ with $S(0)=1$. Use $F_2=J$, $F_3=S$, $c_2=4$ and $c_3=6$. Then $F_n(x)\ge1-x^2/c_n$ by the second moment. We will use the bounds

$$
 |J(x)|\le\frac{4}{5\sqrt x}\quad(x\ge6),\qquad
 |J(x)|\le\frac{399}{500\sqrt x}\quad(x\ge32),\qquad
 |S(x)|\le1/x\quad(x>0).
\tag{L1}
$$

Let $R=1/(w-1)$ and fix $x\ge0$. We prove

$$
 R+\sum_{i=0}^{r-1}w^i F_n(d_i x)\ge1/20000 .
\tag{L2}
$$

If all arguments are below $1/2$, this follows from the quadratic lower bound. Otherwise let $j$ be the first index with $y=d_j x\ge1/2$. Divide the left side by $w^j$. Replacing all earlier $F_n$ by $1$ leaves a constant part of exactly $R$ since $R/w^j+\sum_{h=1}^j w^{-h}=R$. The cost is at most

$$
 E(y)=\frac{y^2}{c_n(wq^2-1)}
$$

by summing over $d_{j-h}x\le y/q^h$. There is also the bound $1/(4 c_n w(1-1/(wq^2)))$, using $d_{j-h}x<(1/2)q^{1-h}$. This is at most $1/45$ in dimension two and $1/100$ in dimension three, including $j=0$ when the cost is zero.

All later arguments are at least $q^h y$ for $h\ge1$. In dimension two they already exceed $32$, and (L1) bounds the total absolute contribution by $A/\sqrt y$ with

$$
 A=\frac{399w}{500(u-w)},\qquad u\le\sqrt q,\qquad A\le9/40 .
$$

Here $u=156204/10000$ for $q=244$ and $u=\sqrt q$ for the other planar rows. In dimension three the bound is $B/y$, $B=w/(q-w)\le1/7$.

For $1/2\le y\le2$, use $J(y)\ge0$, $S(y)\ge1/3$. After division the planar lower bound is at least $2/5-1/45-(9/40)(3/2)$, and the spatial one at least $1/5+1/3-1/100-2/7$. For $y\ge8$ use (L1). The two lower bounds are then at least

$$
 2/5-1/45-(4/5+9/40)(5/14),
 \qquad 1/5-1/100-(1+1/7)/8 ,
$$

respectively. All four numbers exceed $1/20000$.

It remains to check on $[2,8]$ the two expressions

$$
 R+J(y)-E(y)-A/\sqrt y,\qquad R+S(y)-E(y)-B/y .
\tag{L3}
$$

Section 3 bounds these below by $1/20000$. This proves (L2) since $w^j\ge1$.

## 3. Exact verification

The circle moments give

$$
 J(x)=\sum_{l\ge0} \frac{(-x^2/4)^l}{(l!)^2},\qquad
 S(x)=\sum_{l\ge0}\frac{(-x^2)^l}{(2l+1)!}.
$$

The equation $J''+J'/x+J=0$ follows by differentiating the series. Thus $h=\sqrt x J(x)$ solves $h''+(1+1/(4x^2))h=0$ for $x>0$, and

$$
 \left((h')^2+(1+1/(4x^2))h^2\right)'=-h^2/(2x^3)\le0 .
$$

At $6$ use partial sums through $l=23,24$ for $J$ and its derivative. At $32$ use $l=79,80$. They enclose the values by the alternating series bound. The ratio of successive absolute terms in the derivative series is $x^2/(4l(l+1))$ after index $l\ge1$. In the original series it is even smaller. If $[a,c]$ and $[b,d]$ are the two enclosures for $J,J'$, bound the energy at $x$ by

$$
 x\max\{|b+a/(2x)|,|d+c/(2x)|\}^2+
 (x+1/(4x))\max\{|a|,|c|\}^2 .
$$

The checker verifies that this is below $(4/5)^2$ and $(399/500)^2$ at the respective points. Monotonicity proves (L1).

For (L3) take $y=j/64$, $128\le j\le512$. Both series truncated through $l=23$ are lower bounds there, since the tails start with a positive term and decrease in magnitude. The negative correction terms in (L3) are concave. Thus linear interpolation of the **whole expression** loses at most the error of $J$ or $S$ alone. The second derivative bounds $1/2$ and $1/3$ from the moment formula give losses at most $1/65536$ and $1/98304$. At each node the checker verifies (L3) above $1/20000$ plus the corresponding loss. A comparison $a\ge A/\sqrt y$ is checked by $a>0$ and $ya^2\ge A^2$. All calculations in the checker are rational.

~~~sh
python3 scripts/check_hn_lacunary.py
~~~

## 4. The finite certificate and bounds

Use $k=\lfloor w^r\rfloor$, no local tests, unit-step coefficients $a_i=w^i$ for lengths $d_i$, and

$$
 z=R-1/40000,\qquad g=1/40000 .
$$

The Fourier margin is at least $g$ by (L2) with $x=2\pi t$. Since $\sum_i a_i=(w^r-1)R$, the objective is

$$
 z-\frac{\sum_i a_i}{k-1}\le -g.
$$

This is a strict certificate for every $r$, with a gap before normalisation independent of $r$. Apply §8 of the main theorem, taking $C=1+(w^r-1)R$, $W$ the $r$ steps $d_i e_1$, and $m\le\min(1,d_0)$ and $B\ge\max(1,d_{r-1})$ rational. In (15) use $N_A=1+rD_1$ and $b=1+\lceil8C/g\rceil$. The resulting size bound is $N_A b^{N_A}$. Use (16)–(18) with all $r$ input radii included. For the integer powers $q^i$ take $m=1$, $B=q^{r-1}$, $d_{\rm in}=1$, $H_{\rm in}=q^{r-1}$. The case $r=1$ is included. The proof uses full circles or spheres at every forbidden length, as required by the transfer.
