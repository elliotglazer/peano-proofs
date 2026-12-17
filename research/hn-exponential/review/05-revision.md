# Review 05 — D18.3 revision

**Verdict — pass.** The sharper argument excludes $2^{D-6}$ labels on the same rational box, for $D=4\lfloor d/4\rfloor$ and $d\ge16$. Minimal induced deletion gives exactly $2^{D-6}+1$ colours. The factor of four applies to the excluded palette size. The order and coordinate bounds remain strictly below $2^{2^{7d^2}}$.

## Scope and versions

I compared the full revised source and formatter with the frozen first versions, rederived the improved constants, and checked the effect on the use of the lattice theorem. The digests below are SHA-256.

| D18.3 input | Digest |
| --- | --- |
| `double.tex` | `9557ef23b3fc7bc37b60a0481875fe29c58fc27fe847e11dca5993790bf9256c` |
| `notes/witness.py` | `850fec42be348e536f373a3a9a51e5076425e25b7dc2030a76ff4a5c32a65625` |
| `notes/coefficients.json` | `33eb4c0be7459bb35afc9ca468e7a61f2a7fe88a11bec16fc198f0cf810c349c` |
| `releases/v1.17.0/lattice.tex` | `3669efd8ed5338096f9aa46083c9d17577486adfc773034c848fd72df36540d7` |

The earlier [full review](05-lattice.md) concerns manuscript digest `6a71921dbd605ea93b79f211c231714f20e6c1410329afccd03f13c21e895062`. Its executable check pins the earlier manuscript and formatter. This revision review is a mathematical and source comparison. The table data are byte-identical. No numerical sampling of Bessel functions or asymptotic formula is needed.

## 1. The improved logarithmic estimate

**Possible failure at a displaced singularity.** Scaling the equal cells to unit length preserves the error of the midpoint sum against the scaled integral. Centre on the closest integer to the singularity and reflect to offset $0\le h<1/2$. A midpoint singularity itself gives zero product. Added cells making the range symmetric have nonnegative midpoint error by concavity, including an integrable endpoint singularity. The middle two cells lose at least $4h^2$ relative to zero offset, since $(1-h)\ln(1-h)+(1+h)\ln(1+h)\ge0$. The gain from all remaining pairs is at most $\int_1^\infty-\ln(1-h^2/t^2)\,dt\le4h^2/3$. It suffices to bound zero offset.

The product of the positive midpoints on $[-N,N]$ is $(2N)!/(4^NN!)$. Subtracting $2N\ln N-2N$ from twice its logarithm gives

$$
\ln2+2(R_{2N}-R_N),\qquad
R_j=\ln(j!)-(j+1/2)\ln j+j .
$$

Here $R_{j+1}-R_j=1-(j+1/2)\int_j^{j+1}dx/x<0$ by strict convexity of $1/x$. This gives a strict upper bound $\ln2$ for every finite grid, including $N=1$.

**Possible extra variation at a breakpoint.** Let $w$ be the symmetric mixture density, $F$ its distribution function, $0\le x\le1/2$, and $g(t)=(F(t)-F(x))/(t-x)$ continuously extended. The sign of $g'$ away from $x$ is that of $J(t)=(t-x)(w(t)-g(t))$. In order at $-1,-1/2,0,1/2,1$ the signs are $+,-,\ge0,\ge0,-$. At the inner endpoints this follows from extremality of $w$ on the segment to $x$. On each tail $J$ decreases, and on $[-1/2,0]$ it increases, since $J'=(t-x)w'(t)$. On $[0,1/2]$ the secant slope increases through $t=x$. The right peak may be at $1/2$ when $x=1/2$, or the middle minimum at zero when $x=0$. Both cases obey the same variation formula.

Denote the two peaks by $p_1,p_2$ and the middle minimum by $b$. For $t\le0$, split the interval at zero. On any $[0,r]$ its mass is bounded by $3r/4$. Indeed the half-unit tail mass $\sqrt3/\pi-1/3>3/14$ bounds the central mean by $4/7$. Up to $r=2/3$ one can continue with slope $9/8$ from mass $2/7$ at $1/2$, and beyond that the entire positive half has mass $1/2$. Therefore $p_1\le3/4$. The other peak is at most $2\sqrt3/\pi$, and the minimum is a central interval mean at least $3/(2\pi)$. Splitting $[-1,x]$ at zero gives $g(-1)\ge3/(2\pi)>7/15$. For $g(1)$ the central minimum and the average on the full right tail both exceed $3/7$. Thus $g(-1)g(1)>1/5$ and

$$
\frac{p_1p_2}{b\sqrt{g(-1)g(1)}}
\le \frac{(3/4)(2\sqrt3/\pi)\sqrt5}{3/(2\pi)}
=\sqrt{15}.
$$

Twice the logarithm of this ratio is precisely the total variation of $\ln g$. On each half-cell the integral error of the midpoint value is bounded by half the cell length times the variation there. Hence the summed midpoint correction after $v=F(t)$ is at most $\tfrac12\ln15$. Together with $\ln2$ and the mixture potential $\int_1^2-\ln(2u)\,du=1-3\ln2$, this gives the factor $2\sqrt{15}$ claimed in the revision.

## 2. The energy bound, with an entirely finite check

Define $Y_n(t)=\sqrt t\,J_n(t)$ and $E_n=Y_n'^2+(1-(n^2-1/4)/t^2)Y_n^2$. Differentiation using the transformed Bessel equation gives $E_n'=2(n^2-1/4)Y_n^2/t^3$. The sign changes between orders zero and one. In particular, for $t\ge s\ge2\nu$,

$$
E_\nu(s)\le E_\nu(t)\le\|(Y_\nu,Y_\nu')(t)\|^2,\qquad
\|(Y_0,Y_0')(t)\|^2\le E_0(t)\le E_0(1).
$$

The alternating series give $3/4\le J_0(1)\le49/64$ and $7/16\le J_1(1)\le1/2$. Therefore $-1/8\le Y_0'(1)=J_0(1)/2-J_1(1)\le-7/128$ and

$$
E_0(1)\le 1/64+(5/4)(49/64)^2
=12261/16384<12288/16384=3/4 .
$$

At one common $t$ the series recurrences map $(u,v)=(Y_n,Y_n')$ to $(a_nu-v,u-a_n(a_nu-v))$, where $a_n=(n+1/2)/t$. A shear, a quarter turn and a shear give this map. The squared norm increases by at most $(1+a_n)^4$, so iteration costs at most $\exp(4\sum_{n<\nu}a_n)=\exp(2\nu^2/t)$. The limit with fixed $s,\nu$ in the text is sound. One may also choose a single $t\ge\max(s,1024\nu^2)$. The exponential series is then bounded by the geometric series of ratio $1/512$, giving

$$
E_\nu(s)\le\frac{512}{511}\frac{12261}{16384}
=\frac{12261}{16352}<\frac{12264}{16352}=\frac34.
$$

Since the coefficient of $Y_\nu(s)^2$ is at least $3/4$, this proves $|J_\nu(s)|\le1/\sqrt s$ throughout the tail. This check retains the small positive margin at the initial energy estimate.

## 3. Root placement and the final constant

The phase calculation retains the strict count including the endpoint. In particular at zero $j_i\le2\nu$ the count gives $\nu(1-F(\nu/j_i))>i-1/2=\nu(1-F(r_i))$. This implies $r_i>\nu/j_i\ge1/2$. Pairing those simple zeros with the factors of $P(s^2)$ makes the multiplier nonnegative up through $2\nu$. Other changed factors move only to $1/2$, so for $0\le x\le1/2$ none increases $|x^2-b_i^2|$. This includes a possible zero exactly at $2\nu$.

For $s\ge2\nu$, write $x=\nu/s$. Since $\nu-2m=1$, the factor $x$ from the odd order is precisely the central quantile factor. Combining the product, factorial and energy bounds gives

$$
\begin{aligned}
|P(s^2)\phi(s)|
&\le e\sqrt{\nu/s}\,(2/e)^\nu\,2\sqrt{15}\,\exp(\nu(1-3\ln2))\\
&\le e\sqrt{30}\,2^{-2\nu}<15\,2^{-2\nu}.
\end{aligned}
$$

The last inequality has a rational check. The series through order five plus a geometric tail gives $e\le163/60+7/4320<49/18$, and $30\cdot49^2=72030<72900=15^2\cdot18^2$.

## 4. Interpolation, uniformity and the finite graph

The simplex divided-difference identity follows by integrating in the last coordinate first. Its two faces give the two lower-order node lists divided by $t_\ell-t_0$. The induction works for arbitrary distinct nodes, so the order of the upper-face list is harmless. The simplex volume $1/\ell!$ cancels the factorial in turning the integral into a mean. The separated-node denominator sum then gives $(2/\sigma)^\ell$ exactly. All sampled derivative arguments lie in $[0,r]$, so the integrated next derivative controls the discrepancy with the initial derivative, including $\ell=0$.

With $N=\nu\,2^{6D^2}$ the projection tail satisfies $\|g-g_N\|_2\le(\nu/N)\sqrt\rho\le2^{-6D^2}$. The new explicit nonnegativity of $B$ makes zero an admissible multiplier on omitted frequencies. If $\eta\le2^{-6D^2}$, the upper pairing estimate is at most $2^{-D^2+6D+4}+2^{1-5D/2}$. At $D=16$ the two exponents are $-156$ and $-39$, each less than $-2D-5=-37$, with increasing margins thereafter. For

$$
k=2^{2\nu-4}=2^{D-6},\qquad B=15\,2^{-2\nu},
$$

one has $kB=15/16$ and $k\le2^D$. Thus $\rho^2-B(\rho-\rho^2)\ge\rho^2/16\ge2^{-2D-4}$ still contradicts the upper bound. For the phase construction the alternating lower bound at one yields a positive lower bound on $Y'^2+p^2Y^2$ from $x_0$ onwards by monotonicity. The quantile modulus follows by integrating $w(t)\ge(1-|t|)/\pi\ge\min(t-u,v-t)/\pi$ on $[u,v]$. These changes are compatible with the uniform arithmetic interpretation.

Taking infima gives $\mu_k\ge1/u$ with the unchanged $u=2^{6D^2}$. Theorem 1 compares every palette on one common box. Thus $m_k\ge31/(32u)>0$ for the increased $k$ as well. In particular there is no extra factor of four in the denominator chain, the numerator radius or the vertex count. The denominator uses exactly $\lfloor(M-1)/H_\ell\rfloor$ refinements at level $\ell$, the radius is $2^{67}D^2u^5Q$, and $D(2^{26}u+32\lceil\log_2D\rceil)<2^{7d^2}$ is unchanged.

The revised formatter prints $2^{D-6}+1$ as a lower bound for the full box and retains the correct all-unit-pairs test and deletion rule. The stronger target can alter which vertices survive the deletion search. Reusing a previously reduced induced subgraph would need a new check. Since $0\le d-D\le3$, $D-6\ge d-9$ even in the worst residue class. At $d=16$ and $d=19$ the common grid dimension is 16 and the reduced target is 1,025 colours. This agrees with both claims in the abstract and introduction.

The table branch is unchanged, and appending zero coordinates to shorter cut sites preserves all squared distances. The rational bounds, the 9,608 finite interval tests and the twenty tails from the first check therefore apply without altering the calculation. No unresolved mathematical objection remains within this scope.
