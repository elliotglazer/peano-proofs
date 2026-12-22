# Three-point certificate at order 86

The LF-normalized SHA-256 of [witness.txt](witness.txt) is 58d08a73215461c86e35fbc51704297349df007e3702f9654f08b6157b2c1bea. The data are frozen for a test over the continuous domain. The status of that test must be recorded separately.

## Rational data

* Line one gives the largest index 10, denominator 16 of the distance knots, 96 intervals, and scale $P=10^{17}$ for all vectors.
* Line two gives the denominator 10000, then the numerators of $\beta=-3.9422$ and $\eta=42.3526$.
* Line three gives the denominator $10^9$ and numerators of $q$. The first 33 values are for $r=i/16$ with $0\le i\le32$. Interpolate linearly in $r$. Take $q=0$ on $2<r\le6$. The last entry is the special value $q(*)$ at the unit symbol $*$, separate from the interpolated value at one.
* For each $k=0,\ldots,10$, a line gives $k$ and the vector dimension $d$. The next line gives the special vector $W_k(*)$. Then for each interval $i=0,\ldots,95$ the next line gives six consecutive $d$-vectors $B_0,\ldots,B_5$. Divide every vector coordinate by $P$. For $r\in[i/16,(i+1)/16]$ put $v=16r-i$ and
\[
 W_k(r)=\sum_{j=0}^5\binom5j v^j(1-v)^{5-j}B_j .
\]
Check agreement at shared knots, including one. The ordinary functions specify continuous extensions to one. Use the separate unit symbol for an actual unit pair. Write $|*|=1$ and $|r|=r$ for ordinary arguments.

## Expressions to check

Let $L=(|r|^2+|s|^2-|t|^2)/2$, $V=|r|^2|s|^2$, $C_0=1$, $C_1=L$, $C_{k+1}=2LC_k-VC_{k-1}$. Put
\[
\begin{aligned}
 A(r)&=\sum_k |r|^{2k}\|W_k(r)\|^2,\\
 K(r,s,t)&=\sum_{\rm cyclic}\sum_k C_k(r,s,t)\langle W_k(r),W_k(s)\rangle,\\
 f(r)&=(\beta+\eta\,{\bf1}_{r=*}+q(r)+A(r)-2{\bf1}_{|r|>2})/84,\\
 D(r,s,t)&=K(r,s,t)+f(r)+f(s)+f(t),\\
 h(r)&=1-D(r,*,*)\quad (r\ne *),\qquad
 h(*)=1-D(*,*,*)/3 .
\end{aligned}
\]
The checks sought are the following.

1. $q(r)\ge0$ on all ordinary arguments and at $*$.
2. $D(r,s,t)\le0$ for all ordinary $0\le r,s,t\le6$ satisfying the three triangle inequalities, including degeneracies.
3. $D(r,s,*)\le0$ for ordinary $0\le r,s\le6$ with $|r-s|\le1\le r+s$.
4. $q(r)+h(r)\ge0$ for all ordinary $0\le r\le2$ and for $*$.
5. $q(r)+q(s)+2h(r)+2h(s)\ge0$ for ordinary $0\le r\le\sqrt2$, $s=\sqrt{4-r^2}$, and separately for $(r,s)=(*,\sqrt3)$.

The empty-circle and unit conventions at endpoints require no omitted limits. At $r=2$ in tests 2 and 3 the near value of $f$ is larger, so allowing it at either closed interval endpoint is safe. There is no penalty term for arc selection in this certificate.

## Why these suffice

For each $k$ sum over the 86 points $x$ the squared norm of
\[
 \sum_{y\ne x}|x-y|^k e^{ik\arg(y-x)}W_k(r_{xy}),
\]
where $r_{xy}$ is the Euclidean distance with an actual unit distance replaced by $*$. Divide by two and sum over $k$. The diagonal terms give $\sum A$ over unordered pairs. The other terms give $\sum K$ over unordered triples by the cosine rule. The total is nonnegative. A triple containing two or three unit sides contributes $1-h(r)$ to $D$ per choice of opposite pair $r$ with its two adjacent sides unit. All other triples have $D\le0$. Thus
\[
 S+2F\ge\sum_{\rm pairs}\{\beta+\eta{\bf1}_{r=*}+q(r)+c(r)h(r)\}
 \ge3655\beta+m\eta .
\]
Here $S=\sum c$ counts common unit neighbours, and $F$ counts pairs at distance greater than two. Codegree $c$ is at most two. Test 5 groups complementary diagonals of unit rhombi for codegree two. The conference crossing bound gives $S+2F\le7310-2(73m-305\cdot84)/9$ at order 86 and minimum degree at least three. At $m=468$ the lower estimate exceeds this by $14137/15000$. The gap is increasing with $m$.

The application uses a six-critical vertex set of order 86. Its minimum degree is at least five. If its diameter exceeds six, the two closed neighbourhoods of distant endpoints have size at least six and yield $F\ge6(86-6)$. Also $S\ge20m-55\cdot86$ by degree counting. These already contradict the conference bound at $m\ge468$. The earlier 468-pair and 86-point proof then shows that any six-chromatic set has at least 87 points if the tests above pass.
