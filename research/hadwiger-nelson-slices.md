# Only two coordinates need irrational numbers

**Research draft.** There is a unit-distance witness with just two straightedge and compass coordinates per vertex. Every other coordinate belongs to the same finite dyadic grid. This gives a smaller vertex bound in odd dimensions. The proof applies to every gapped [colour-labelled certificate](hadwiger-nelson-quantitative.md), including those with sites in an arbitrary real algebraic field.

The new step is a finite version of the vertical compensation suggested in [the proposal, §4](hadwiger-nelson-finite-transfer.md). The last coordinates of a rounded sphere step and of its exact unit replacement are identical. Hence their character factors are identical, even at the highest frequencies. In the first two coordinates a single planar average controls **all** the radius changes. We use the spherical average in the periodic table argument. The stronger assertion about a common list of exact rotations of whole configurations remains Theorem 2 of the main proof.

## 1. A graph specified by two integers

Take $n\ge2$ and a positive integer $u$. Define

$$
 \delta=1/u,\quad X=65536+16n+u,\quad
 Y=2^{56}\lceil\log_2 X\rceil^2,\quad I=E_5(Y-1)
\tag{Y1}
$$

where $E_0(x)=x$ and $E_{j+1}(x)=2^{E_j(x)}$. Put

$$
 p=2^{\lceil\log_2(2^{16}n u^2)\rceil},\qquad
 T=\lceil64\sqrt n\,u\rceil,\qquad N=pT,\qquad
 D=\{0,1/p,\ldots,(N-1)/p\}.
\tag{Y2}
$$

Write $\mathcal C_I$ for all values obtainable from $0,1$ by at most $I$ field operations and nonnegative square roots as in (K2). Each of the two coordinates can use its own program.

**Theorem.** Use all points and all exact unit pairs of

$$
 \mathcal C_I^2\times D^{\,n-2}.
\tag{Y3}
$$

For every $k\ge2$ for which the least periodic unit conflict $\mu_{n,k}$ of (U2) is at least $1/u$, this finite graph has no proper $k$-colouring. In particular given (1)–(3), use

$$
 u=\left\lceil\frac{ka}{(k-1)g}\right\rceil .
\tag{Y4}
$$

The number of vertices and each coordinate degree are at most $E_6(Y)$, the polynomial heights and absolute isolating endpoint data at most $E_7(Y)$. In the last $n-2$ coordinates the denominator divides $p<2^{17}n u^2$ and there are $N<2^{24}n^{3/2}u^3$ levels. The proof is uniform in $\mathsf{ACA}_0$.

In fact a smaller set of these points carries a rational probability on its unit edges such that the minimum weighted agreement $m_k$ satisfies

$$
 m_k\le\mu_{n,k}\le m_k+5\delta/32
 \qquad\text{simultaneously for all }k\ge2.
\tag{Y5}
$$

The probability and support are independent of the palette. The added edges and points of (Y3) are only for the chromatic statement. By (U7), any certificate gives the hypothesis in (Y4). No decomposition of its configuration into horizontal slices is required.

## 2. One planar sampler

Use this list of nonzero plane vectors, with lengths in $[1/p,2]$,

$$
 A=\{a/p:\ a\in[-p,p]^2\cap\mathbb Z^2,\ a\ne0\}
     \ \cup\ \{(\sqrt m/p,0):1\le m\le p^2,\ m\in\mathbb Z\}.
$$

The second list contains every positive radius needed to complete an integral vertical displacement divided by $p$ to length one. Only its squared norm matters. In particular $|A|\le10p^2$ regardless of the vertical dimension.

Take $\eta=\delta/256$ in the [planar lemma](hadwiger-nelson-planar.md) with the [constructible modifications](hadwiger-nelson-compass.md), including §9 there. The frequency cap $H=pH_*(\eta)$ is available before specifying the number of probes. Take the least power of two $M$ at least $2^{15}u(H+1)$, and use all circle rotations $S$ by multiples of $1/M$ turn. Apply the planar lemma to the joint list $SA$ over all these rotations. Compose each returned word on the right with each $S$, with equal weights, calling the resulting rotations $U_1,\ldots,U_b$.

For every character of the planar group of arguments the following holds with one list $a_l\ge0,\sum_l a_l\le1$, $0\le t_l\le H$.

$$
 \left|\mathbb E_i\chi_h(U_i z)-\sum_l a_l\Omega_2(t_l|z|)\right|
 \le\delta/128\qquad(z\in A).
\tag{Y6}
$$

Indeed (P1) applies before averaging over $S$. For an ordinary frequency of norm at most $H$, the Lipschitz constant of the integrand per turn is at most $8\pi^2 H$ because $|z|\le2$. Thus averaging over $S$ costs at most $80H/M\le\delta/256$. Dyadic circle rotations use only square roots. Extension of a character to all required arguments is as in §3.2 of the main theorem. In particular the replacement by an ordinary frequency is never made on the last $n-2$ coordinates.

## 3. Exact steps at a fixed vertical displacement

Write $y=(y_h,y_v)$ for a unit vector, with $y_h\in\mathbb R^2$, and $s=|y_h|$. Round by

$$
 w=(h,v)=\lfloor r+py\rfloor/p ,
\tag{Y7}
$$

where the $n$ coordinates of $r$ are independent uniform fractions. This is the finite two-choice law per coordinate from (U2). Every coordinate of $w$ is in $[-1,1]$. With $D_w=\big||w|^2-1\big|$ we have

$$
 \mathbb E_r D_w\le1/p+n/(4p^2)\le5/(4p).
\tag{Y8}
$$

In fact $w-y$ has independent centred coordinates of variance at most $1/(4p^2)$. Expand the squared norm and use Cauchy–Schwarz on $2\langle y,w-y\rangle$. This is where the linear dependence on $n$ in the choice of $p$ is useful.

Whenever $h\ne0$ and $|v|<1$, put $z_v=(\sqrt{1-|v|^2},0)\in A$. Compare

$$
 d_i=(U_i h,v),\qquad d_i^*=(U_i z_v,v).
$$

The second step has length exactly one. For any character $\chi$ on the group of the tests, write $\chi=\chi_h\chi_v$ after extension. If $D_w\le |h|^2/2$, then $|z_v|/|h|\in[1/2,2]$ and

$$
 \begin{aligned}
 \left|\mathbb E_i\big(\chi(d_i)-\chi(d_i^*)\big)\right|
 &=\left|\mathbb E_i\big(\chi_h(U_i h)-\chi_h(U_i z_v)\big)\right|\\
 &\le\delta/64+2\sqrt{D_w}/|h| .
 \end{aligned}
\tag{Y9}
$$

Indeed $\big||z_v|^2-|h|^2\big|=D_w$ and the relative radius change is at most $D_w/|h|^2$. Apply (Y6) and the all-frequency circle estimate [(B2)](hadwiger-nelson-shell.md). The factor removed on the first line has modulus one and does not depend on $i$.

Now let $K$ be any convex combination of real parts of these characters, with $0\le K\le1$ on the tests. For $h=0$ or $|v|\ge1$ use zero in place of $K(d_i^*)$ and omit the unit step. Write $s_0=1/\sqrt p$. We claim

$$
 \left|\mathbb E_{r,i}\big(K(d_i)-K(d_i^*)\big)\right|
 \le\delta/64+\frac{5}{\sqrt p\,\max(s,s_0)} .
\tag{Y10}
$$

If $s<s_0$ use the trivial bound one. Otherwise $|h|\ge s-\sqrt2/p\ge s/2>0$. For $D_w\le |h|^2/2$ we automatically have $|v|<1$. In the other case the trivial bound one is at most $2\sqrt{D_w}/|h|$, even if the unit step was omitted. Thus the cost besides $\delta/64$ is at most $4\mathbb E_r\sqrt{D_w}/s$, which suffices by (Y8).

## 4. A finite average over the sphere

Take a probability $\nu$ on unit vectors given by the moment quadrature of §3.1 of the main theorem. Use degree at least $2p$. We also require, for **every** periodic table $f$ with parameters $p,T$ and any number of labels,

$$
 \left|\mathbb E_\nu P_f(y)-\mu(f)\right|\le3\delta/512 .
\tag{Y11}
$$

For this take $m=(4096nu)^2$ in (U3)–(U5) of [the periodic table argument](hadwiger-nelson-universal.md). The error $\beta_m$ there is at most $\delta/512$. Increase the exact degree, if needed, to an even integer at least $64(nmp+1)+2^{14}u$. The Taylor remainder on unit vectors for all angular arguments $2\pi \xi\cdot y/T$, $|\xi|/T\le nmp$, is then at most $\delta/512$, by the factorial bound used in (10). Apply (U5) and its spherical mean version. The quadrature here is only a finite set of tests. Its coordinates do not enter the vertices.

For this same law

$$
 \mathbb E_\nu\frac1{\max(s,s_0)}\le4\sqrt n .
\tag{Y12}
$$

For $s_0\le t\le1/2$ take $j=\lfloor1/(2t^2)\rfloor$, so $1/(4t^2)\le j\le p$. When $s\le t$ one has $(1-s^2)^j\ge1-jt^2\ge1/2$. The spherical moment is

$$
 \mathbb E_\nu(1-s^2)^j=\frac{n-2}{n-2+2j}.
$$

For $n=2$ both sides vanish. For $n>2$ the spherical density in the first two coordinates is proportional to $(1-s^2)^{(n-4)/2}$ in the unit disk. Integrating in polar coordinates gives the quotient. Equivalently expand the polynomial using the moments of the sphere. Thus $\nu\{s\le t\}\le4nt^2$, also true trivially for $t>1/2$. The expectation in (Y12) is the integral of the tail of a finite random variable. Bound it by the integral of $\min(1,4n/x^2)$ on $x>0$, splitting at $2\sqrt n$. This proves (Y12). In particular the second term in (Y10) averages to at most $20\sqrt{n/p}\le5\delta/64$.

## 5. The finite graph and its weights

Independently choose uniform blocks $q_i\in[0,N)^2\cap\mathbb Z^2$ for all $b$ planar words and a **single** block $q_v\in[0,N)^{n-2}\cap\mathbb Z^{n-2}$. Use the points

$$
 X(q)=\left(p^{-1}\sum_{i=1}^b U_iq_i,\ p^{-1}q_v\right).
\tag{Y13}
$$

Write $\lambda$ for their law after coincident points are merged. For any colouring $c$ of the resulting set use

$$
 K(d)=\sum_x\sqrt{\lambda(x)\lambda(x+d)}\,1_{c(x)=c(x+d)} ,
$$

taking zero off the support. Cauchy–Schwarz gives $0\le K\le1$. It is a convex combination as in (Y10) by the finite torus proof of (14), applied to $\sqrt{\lambda(x)}e_{c(x)}$ with the standard basis indexed by labels. Use the group generated by the support and by **all** the test steps, including completed unit steps that might be absent as differences of the support. The torus is on this physical group, so the additivity needed in (Y9) holds.

Choose $i$ uniformly, freeze the other planar blocks at independent uniform values, and use the two free blocks $q_i,q_v$ as the argument of a periodic table $f(q_i,q_v)=c(X(q))$. For each fixed $y$ and rounded step (Y7), the agreement under the corresponding cyclic shift differs from $K(d_i)$ by at most the wrap probability bound $\|pw\|_1/N$. The nonwrapping mass at $x$ is at most both $\lambda(x)$ and $\lambda(x+d_i)$, while the total geometric-mean mass is at most one. For wrap probability $r_0$, both the cyclic agreement and $K(d_i)$ include the same contribution from nonwrapping mass of total size $1-r_0$. In each expression the remaining agreement is between zero and $r_0$. Thus their difference has absolute value at most $r_0$. This compares the agreement **after** averaging over the frozen blocks. Averaging in $r$ costs at most $\|y\|_1/T\le\sqrt n/T\le\delta/64$, since the coordinatewise rounding never reverses a sign.

Let $B(c)=\mathbb E_{y\sim\nu,r,i} K(d_i^*)$, with the convention of (Y10). By (Y11), the wrap estimate, (Y10) and (Y12),

$$
 |\mathbb E_f\mu(f)-B(c)|
 \le(3/512+1/64+1/64+5/64)\delta<\delta/8 .
\tag{Y14}
$$

For a proper colouring every summand of $B(c)$ is zero. Thus some periodic table has conflict below $\delta/8$, impossible if $\mu_{n,k}\ge\delta$. This proves the chromatic conclusion, using only a single planar list.

For the weighted version, each term of $B(c)$ puts its coefficient on an actual unordered unit edge. Combine repeats. The total mass $b_0$ is independent of $c$ and lies in $[1-\delta/8,1]$ by taking the constant colouring. Normalise by $b_0$ and round to rational masses of sum one with sum error at most $\delta/32$. If the support has $a$ points, denominator $\lceil32a^2/\delta\rceil$ suffices by flooring and assigning the remaining units to distinct positive entries with nonzero fractional part. All comparisons are algebraic. For the resulting cost $b(c)$ we have $B(c)\le b(c)+\delta/32$. Hence $\mu_{n,k}\le m_k+5\delta/32$. The reverse bound follows by rotating the graph and translating in any table, as in §7 of the compass proof, or by the weighted local inequality in §6 of the universal proof. This proves (Y5).

## 6. Description bounds and consequences

Use §9.5 of the compass proof, with $\ell=\lceil\log_2 X\rceil$ and $V_r(d)=E_r(2^{35+d}\ell^2)$. There is **one** planar stage of the type counted as the first layer there.

* $\eta^{-1}=256u\le X^3$ and $p,T,N\le X^{10}$. Thus all estimates through (K19) and the preliminary bounds on $H_*$ apply. In (P1) the minimum length is $1/p$. The circle size $M$ is below $V_2(4)$ since $H_*\le V_2(2)$ and (K20) absorbs the extra polynomial factors.
* The initial list has length at most $10p^2 M\le V_2(5)$ and all its lengths are between $1/p$ and $2$. Each preliminary rotation can be produced in at most $100(M+1)^2$ operations. The vectors use only integer literals of size at most $p^2$ and square roots. These costs, including all entrance sums, fit $V_3(10)$. The size of $\nu$ does not occur here.
* Thus $b$, the operations counted in the first layer and the input parameters are bounded by $V_5(12)$, including the final multiplication by the preliminary circle size as in §5.2 there. The floor estimate of §5.3 uses $c=1/p$ here. Summing the terms of (Y13) and producing every integer literal from $0,1$ fit $V_5(14)^{500}<I$, by (K20). The dyadic coordinates separately need fewer than $100(N+1)$ instructions.

In particular (Y13) lies in (Y3), and (Y3) lies in $\mathcal C_I^n$. Apply (K12) and §6 of the compass proof, using $I^6\le E_5(Y)$. The number $N$ in (Y2) is below $2^{17}nu^2(64\sqrt n\,u+1)<2^{24}n^{3/2}u^3$.

All comparisons in (Y14) are finite. The moments in (Y12) can also be calculated from the monomials in §3.1 of the main proof. The only inverse moment estimate was on the **truncated** reciprocal for the finite law $\nu$. All new constructions are arithmetic on finite codes, with the same real approximations as (U3)–(U7). Thus the proof uses no new set existence principle.

**Consequences.** If $G$ is any finite real unit-distance obstruction with $m$ edges, use $u=m$ by the rotation argument in §7 of the compass proof. In ordinary classical mathematics, graph compactness therefore gives

$$
 \chi\big(\mathcal C^2\times\mathbb Z[1/2]^{n-2}\big)
   =\chi(\mathbb R^n)\qquad(n\ge2),
\tag{Y15}
$$

where $\mathcal C$ is the union of the finite constructible sets. For the reverse comparison use inclusion. The compactness argument is separate from the bounded theorem. Formula (Y5) also gives equality of the suprema for weighted finite graphs on these two spaces by the same translation argument.

For the [two marked tetrahedra](hadwiger-nelson-three.md) in dimension three we may take $u=3144$. The resulting graph needs at least seven colours. Its only vertical coordinates are $j/p$, $0\le j<N$, with the explicitly computed $p,T,N$ in the [saved output](hn-compass/sphere3-slices.json). The [quantitative eight-colour application](hadwiger-nelson-eight.md) works in exactly the same way with $u=2^{q_L}$.

## 7. Checking a small subset

Use `--slices` on [the raw Fourier input](../scripts/hn_compass.py) or [a near-unit diagram](../scripts/hn_near.py). The checker calculates the ceilings in (Y2) by integer comparisons. For a proposed subset it determines membership in the last $n-2$ coordinates by comparing to $j/p$ in the ordered square-root tower. The level indices are included in a successful output.

```console
cd research/hn-compass
python3 ../../scripts/hn_compass.py ../hn-radial/sphere3.json --slices --replay sphere3-slices.json
python3 ../../scripts/hn_compass.py ../hn-radial/spatial4.json --slices --program three-levels.json --test-nodes 1000 --replay spatial4-slices.json
```

The second command checks [nine points on three levels](hn-compass/three-levels.json). This uses a different orientation of the two bipyramids. To see the construction, put $x=\sqrt{2/3}$ and $r=1/\sqrt3$. Take tips $(0,0,1/2),(2x,0,1/2)$ and base

$$
 (x,r,1/2),\qquad(x,-r/2,0),\qquad(x,-r/2,1).
$$

The three base edges and all six tip-to-base distances are one. Rotate a second copy in the first two coordinates through an angle of cosine $13/16$ and positive sine. The first tip stays fixed. The two outer tips have squared distance $2(2x)^2(1-13/16)=1$. In four colours each base forces its two tips to have the same label, which is impossible at the outer edge. Three colours for all base points together and two for the tips suffice since the [exact result](hn-compass/spatial4-slices.json) has just the indicated 19 edges. The program has 29 instructions. This is a fully expanded five-chromatic example, separate from the much larger graph for the six-colour input.
