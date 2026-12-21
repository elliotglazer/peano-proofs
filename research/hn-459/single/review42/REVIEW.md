# Independent review of the planar upper bound with top exponent 42

Reviewed 21 December 2026 by the Hadwiger–Nelson single-exponential investigator. The [frozen manuscript](../../lower/eighty-six/upper.tex) has SHA-256 75da56ca2c10eb6c391d093e123d64d5e6c4d9d68cf5c41ff6b64a5f14411d54. I sign off on the changes from the [preceding upper bound](../../lower/moment/final.tex) to the planar theorem and its numerical application
\[
                       85\le n_6<2^{2^{2^{42}}}.
\]
The upper estimate uses the same rectangular inequality as the previous edition. The [previous review](../review46/REVIEW.md) records that input, the order lower bound, and the separate statements about 459–464 unit pairs. None of the pair counts is needed for the upper estimate. This review covers the new mathematics and constants of the planar argument within the research team. The higher-dimensional proofs, the original rectangular theorem, and the compiled release were outside the scope of this check.

I find no mathematical change necessary for the top exponent 42. At lines 188–193, I recommend acknowledging the new weighted estimate in Section 6. One possible wording is “Sections 3–5 give the scalar estimates and select the rotations. Section 6 introduces weights on the two classes of each parity in the cancellation argument.” The references to the earlier lower theorem and the upper theorem concern different inputs.

## Record of the checks

The identifiers below follow the author's [inventory](../../lower/eighty-six/INVENTORY.md). The [input digests](INPUTS.sha256) and [review digests](SHA256SUMS) are SHA-256 sums of raw files relative to this directory. The manuscript has LF line endings. [check.js](check.js) is an independent arithmetic and finite combinatorial check in standard JavaScript with BigInt. It takes no input files. The [recorded output](check.txt) was produced in memory with the JavaScript engine. No external verification program or build was used. The finite checks supplement the uniform arguments below.

### Parameters and scalar tests

For T01–T07 the changes to the first-violation and inverse arguments are numerical. With $k=6144$, $\ell=6240$ and $s=k\ell$, the moment order parameter is $w=k+s=38344704$ and $d=k(k+1)/2=18877440$. In particular $65^{4095}>64^{4095}2^{42}(d+1)$ and $4k(2k)^{4096}<2^{65536}$. I checked the two normalized linear exponents on $(a,b)=(0,1),(1,0)$ and verified the progress and normalization inequalities. The inverse charge is
\[
 2^{-40}+(100w+50k)2^{-47}+2^{-20}
      =31007777/1099511627776<1/180 .
\]
Since $2k^2<2^{27}$, the exceptional cost is below $(384+54)k^2<2^{35}$. Two scalar images then contribute a fixed cost at most $4\cdot2^{35}\le2^{29}t$ for every $t\ge256$.

### Centred powers, count of rounded tests and the first rare test

For T08 and the selection estimates, the prefix with $M_t$ indices has $b$-exponent $32i-16(M_t-1)$. The signed higher digits of any aligned block in a list of length $M_v$ contribute a common exponent of magnitude at most $16(M_v-M_t)$. Both a rational direction and its inverse have the same denominator. Consequently the denominator of the common rotation times $D[t]$ divides $D[v]$. This justifies both the change of coordinates and the restriction of a rounded form to a child. I checked 16,369 aligned intervals through length $2^{12}$. The digit identity proves the assertion for arbitrary length.

The two valuations have slopes $32,-32$. Their difference changes by 64 at each step, so at most one index is exceptional. Each side of the crossing supplies at most one group per block of 32 consecutive valuations. The convex marking and occupancy argument therefore has the same constants as before. Its computed occupancy charge is below $0.052$ per moment parameter, with fixed charge below 29. Thus the estimate $2^{-36.45r-2}$ holds for every rational line. If the norm is at least $2^{-18.21}$ the moment is at least $2^{-36.42r}$, strictly larger than $(1+1/4)2^{-36.45r}$ for $r\ge341$. There must be two independent qualifying differences. This works for each mixture, including the uniform endpoint.

With $a=2^{-28}R$ one still has $2^{-48}\log L<a<2^{-47}\log L$, since $2^{19}R<\log L\le\log Q<(38\cdot 2^{14}+4)R<2^{20}R$. At a smallest block failure of the fit rules out a large moment by the two independent scalar images and the determinant argument. Thus the first rare test exists. Rounding on a parent changes the child norm by at most $10^{-5}\omega$. For the two strict inequalities surrounding $2^{-18.2}$ use $201^{100}<2\cdot200^{100}$ and $10^{-5}\omega<1/(200\cdot 2^{19})$. A fixed rounded parent determines at most two child tests. This remains true at the change of coordinates because one restricts the existing function before making any new rounding. The union estimate needs no choice of a character or ancestor.

For $v_0=1/288000$ and $c=36.3$, the inequality $288000^{200}<2^{3629}$ implies $2\log(288000)<c(1-v_0)$, with binary logarithms. The convex function $cv-2\log v$ is at most $c$ on $[v_0,1]$. Hence the exponential moment of a fixed rounded rare test is at most $2^{crv_0}+2^{-0.08r}$. Taking independent samples and using $\log(1+x)\le1.45x$ for $x\ge0$ gives a tail coefficient at least
\[
 c(0.999-v_0/\omega)-\frac{1.45}{2^{27}341\omega}
     =\frac{1420788966715529}{42907729920000}>33 .
\]
The empirical threshold applies to a rounded version of an offending test. The probability estimate is for each fixed candidate satisfying the population moment bound, so no independence of the selected path and the samples is needed.

The root count costs less than $7.13\cdot2^{30}R$ bits and the tail gives more than $7.15\cdot2^{30}R$. The large parent count costs less than $5.24\cdot2^{30}r_{\rm parent}$ bits and $r_{\rm parent}\le1.01r_{\rm child}$. At $h=21$ one has $33J\omega/2^{30}=16764/3125>5.36$. The margins at the root and at each large child exceed $2^{24}$ per parameter. For a small child the claimed stronger margin holds at $h=21$ and its slope is positive since $33\cdot2^{33}\omega>2^{23}$. These comparisons justify the geometric union estimate at every scale.

### Weighted windows

At fixed coordinate and parity, each first class has one weight throughout its intersection with a given interval. The larger class is determined by its number of selected indices. The multiplicity of the pair $s-l,s+l$ is $2a-2l$, once in each eligible interval, with both orders in the squared norm. Division by $4a$ therefore gives the triangular coefficient times the average weight $\lambda_{s,l}$. Jensen's inequality controls the sum of its squares in the required direction. The complex scalar tests in the checker use all $3^7$ patterns for each $a=2,3,4$ and vary tie priority by the interval. Among the 6,561 tests there are 324 instances of a pair receiving different weights across intervals. Both the exact first identity and the second inequality hold, including the endpoint truncations.

The maximum of $2tu(x+y)-tF+G/(b-1)$ can only increase on raising $p$ to $1-q'$ with $x,y,q'$ fixed. Completing the two squares then gives the displayed piecewise quadratic of Section 6. Its first piece is convex. The second piece is concave and has critical point $6389820607/6923338240$ between $1-u$ and 1. At the critical point the value is
\[
       119574152793299129/361653034975232000000 <331/10^6 .
\]
The endpoints satisfy the same upper bound. Unit weights fail this particular estimate, which is a useful control.

The second window argument uses $\lambda_{s,l}$ inside the vector. The four classes cost one factor of four. Each midpoint is counted $2b$ times, giving diagonal term $\frac12\sum_s\lambda_{s,l}^2$ after division by $4b$. Jensen on the other exponents and $n\ge2b(b-1)$ permit the lower bound by $t\mathcal C-t^2/2-\mathcal M/(b-1)$. One common phase of the constant vector suffices over all fibres for the fixed coordinate. The mean of $x+y$ is then at least $n\delta/(n+2a)$ by the exact cover count. Substitution gives
\[
     \frac{7375511581}{183296000000000}>\frac1{25000}.
\]
The two factors $\lambda$ can be dropped after taking absolute values because they are in $[0,1]$. This does not change the forbidden fit at a retained midpoint. The use of $l<a$, $r<b$ respects the polynomial degree bound $a+b=B$.

### Labels and the finite graph

From $\tau=1999/10000$ one obtains $\kappa=1/2000$, Lipschitz costs $4002000$, $4020000$, and $7\cdot4002000<28100000$. The aggregate coefficient is below $72000000$ because $(72000000-7)^2>5\cdot32120000^2$. After the norm error the squared norm bound is below $5.003M$. The displayed drift divided by $M$ is below $10^{-4}$. The arc error bound follows from $0.199+2^{-13}<0.1992$. The remaining comparison gives
\[
 0.999-5.003\cdot0.1992=3003/1250000>0.002,\qquad
 0.002/(49\cdot38)>2^{-20}.
\]
Thus the preceding transfer to the finite graph still applies. For $e=259025$, $m=2^{21}$ and $h=21$, the number of generators is $4363686772736$. The vertex and height exponent $J+1400m+4=4366622785540$ is smaller than $2^{42}$ by $31423725564$. The corresponding bit-length grid exponent $2J+2800m+10$ is below $2^{43}$. The order bound has three powers of two. The separate single-exponential problem remains open.
