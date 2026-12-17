# A weighted radical estimate from the single rational packet

Research calculation, 17 December 2026 UTC. This uses the arithmetic interpretation and exact two-layer comparison of the Fermat and Height papers as specified in [DG-01–04](direct-rank-two.md). The paper versions there fix the hypotheses. The result below concerns positive integers of unbounded size in the same PA argument. It is a separate consequence with an explicit imbalance factor. In particular this is **not** the full family of abc inequalities with exponent $N/(N-1)$.

## WR-01. Statement

Let $A+B=C$ with $A,B$ positive coprime integers. Put
\[
 t=\frac{AB}{C^2},\qquad
 D=\max\{1,2/(9t)\}.
\]
For $p\mid ABC$ write $m_p=v_p(ABC)$. Define $P_j$ for $1\le j\le4$ as the product of the primes with $m_p=j$ **and** $p\nmid j$. Let $P_*$ be the product of those with $m_p\ge5$ and $p\nmid m_p$. An empty product is one. Then the estimate is
\[
 \boxed{\quad C^{10}<D^{55}P_1^{40}P_2^{36}P_3^{26}
                                      P_4^{19}P_*^{15}.\quad}
\]
The rational denominator in $D$ can be cleared. The statement is a single arithmetic inequality with elementary tests, divisors and products. For $A\le B\le2A$ the factor $D$ is one, including the endpoint. The same holds after exchanging $A$ and $B$.

Consequences when the two summands are within a factor of two follow directly.

* One has $C<\operatorname{rad}(ABC)^4$ with no height cutoff.
* If every prime divisor of $ABC$ occurs to order at least four, one has the sharper $C^{10}<\operatorname{rad}(ABC)^{19}$. Thus even the exponent two can be lowered here, with no height cutoff.
* If every prime divisor of $ABC$ occurs to order at least five, no such triple exists. Indeed $P_*^5\le ABC<C^3$ and the claimed inequality would give $C^{10}<P_*^{15}<C^9$. The same exclusion holds if every prime of order below five has order divisible by that prime, since the estimate ignores those primes.

These are restrictions on the entire product, not a requirement of equal exponents in the three terms. The proof does not assume FLT or abc. It uses the shared volume comparison.

## WR-02. Elementary constants

Let
\[
 r=27/40,\quad S=\tfrac14\log(4/3),\quad
 f=2r-1+r\big(\log(800/729)-S\big),\quad
 K=\log(27/(8\pi))-\gamma .
\]
The constant $K$ is the residual packet charge in [DG-03](direct-rank-two.md), retaining the conjugate interaction. We use the following strict bounds. All decimals are rationals.
\[
 0.36417<f<0.3642,\qquad
 0.07192<S<0.071925,\qquad K<-0.502 .
\]

Here are details reproducible by rational arithmetic. With $y=(x-1)/(x+1)>0$, put
\[
 L(x)=2y(1+y^2/3+y^4/5+y^6/7+y^8/9),\qquad
 U(x)=L(x)+\frac{2y^{11}}{11(1-y^2)} .
\]
Then $L(x)<\log x<U(x)$ by integrating the finite geometric identity for $2/(1-y^2)$. Each left entry below is less than $L$ and each right entry greater than $U$, by substitution and clearing the positive denominators.

| $x$ | Lower | Upper |
| --- | ---: | ---: |
| $2$ | 0.69314 | 0.69315 |
| $5/4$ | 0.22314 | 0.22315 |
| $9/8$ | 0.11778 | 0.11779 |
| $4/3$ | 0.28768 | 0.28770 |
| $800/729$ | 0.09293 | 0.09294 |
| $9/7$ | 0.25131 | 0.25132 |
| $675/628$ | 0.07217 | 0.073 |
| $16/15$ | 0.06453 | 0.0646 |
| $25/24$ | 0.04082 | 0.04085 |

For instance, the bounds on $f$ follow by using $0.09293-0.071925$ and $0.09294-0.07192$ in its logarithmic difference. The table also gives $\log 10=3\log2+\log(5/4)<2.303$ and $\log(9/2)=2\log2+\log(9/8)<1.505$.

For the lower bound on $\gamma$, integrate $1/x$ from $10$ to an integer $N>10$. The secant on each unit interval majorizes this convex function. Summation gives
\[
 \gamma\ge\sum_{j=1}^{10}1/j-\log10-1/20
      >7381/2520-2.303-1/20>0.575.
\]
The endpoint residual $1/(2N)$ tends to zero. Also $\pi/4$ is the sum of the arctangents of $1/2$ and $1/3$, by the tangent addition identity with the sum in the first quadrant. The four-term alternating polynomials at these two arguments give
\[
 \frac{\pi}{4}>
 \sum_{k=2,3}\sum_{j=0}^3
       \frac{(-1)^j}{(2j+1)k^{2j+1}}
      =\frac{1538665}{1959552}>\frac{157}{200}.
\]
This uses the finite geometric expansion of $(1+x^2)^{-1}$ with positive remainder. Consequently $27/(8\pi)<675/628$, proving $K<-0.502$.

## WR-03. Verifying stability under the negation

Put $H=\log C$, $W=\log(ABC)=3H+\log t$, $Z=\log D$ and $R_j=\log P_j$, $R_*=\log P_*$. A violation would imply
\[
 H\ge\tfrac{11}{2} Z+4R_1+\tfrac{18}{5}R_2+\tfrac{13}{5}R_3+
                           \tfrac{19}{10}R_4+\tfrac32 R_*.
\]
Take the primitive row $\lambda=(A,B)$. Use the determinant-one metric, flags and complements of [DG-04](direct-rank-two.md). For $c_p=m_p\log p$ take $w_p=r c_p$ except at $m_p=1$, where $w_p=0$. Each flag has log norm $S$, and
\[
                \log\|\lambda\|=S+H+\tfrac12\log(1-t).
\]
The three flag masses are each bounded by $rH$. Their sum is $r(W-R_1)$. The extra mass one on the line of the mark is distinct from these lines by positivity. All lines are rational so equality over the auxiliary field is tested by the same determinants.

If $C=2,3$ then $C$ itself is a prime of order one in $ABC$, contradicting the displayed violation. Thus $H\ge2\log2>1.38$. Since $\log t\ge-\log(9/2)-Z$, the putative violation gives
\[
 W-R_1\ge\tfrac{11}{4}H-\log(9/2)+\tfrac38 Z
                >\tfrac{11}{4}H-1.505.
\]
It follows that $r(W-R_1)>1$ and $2rH<1+r(W-R_1)$. For the latter use $r(1.505-\tfrac34\cdot1.38)<1$. These are precisely sufficient for stability. This step is required because the weight at every prime of order one was omitted.

## WR-04. The local losses

For a prime of positive weight put $m=m_p$, $x=ru$ and $M(x)=\min(x,2-x)$. By the exact calculation of [DG-02](direct-rank-two.md), the integral minus its flag charge, in units of $c_p$, is
\[
     \int_1^2\min\big(M(ru),\,1-(1-v_p(m))/m\big)
                                  \frac{du}{u^2}-r S .
\]
Without the second entry of the minimum this equals $f$. In fact $r<1<2r$, so integration on the two sides of $u=1/r$ gives $2r-1+r\log(1/(2r^2))$ before the flag charge, and $1/(2r^2)=800/729$. If $p\mid m$ the second entry is at least one and the loss is zero.

For $p\nmid m$, measure the loss relative to $f c_p$ in units of $\log p$. At $m=1$ the zero weight gives loss $f$. At $m=2$ the whole range $r\le x\le 2r$ is in $[1/2,3/2]$, so the integral before the charge is $1/4$ in units of $c_p$. The loss in units of $\log p$ is $2(f-1/4+rS)$.

For $m\ge3$ put $a=1/m$. The missing integral is supported inside $[1-a,1+a]$ in the $x$ variable. Extending the integration to the whole of that interval only increases the nonnegative loss. Thus it is at most
\[
 r m\left(\int_{1-a}^1\frac{x-1+a}{x^2}\,dx+
               \int_1^{1+a}\frac{1+a-x}{x^2}\,dx\right)
              =-r m\log(1-1/m^2)
\]
in units of $\log p$. This treatment includes $m=3$ where the left change of slope falls outside the actual interval. The bound decreases with $m$, since for $z>1$ the derivative of $-z\log(1-z^{-2})$ is $\log(1+1/(z^2-1))-2/(z^2-1)<0$.

Write $c_0=3f-1>0.09251$. For the five respective groups the following upper estimates hold by WR-02.
\[
\begin{array}{rll}
 f &<0.3642&<4c_0,\\
 2(f-1/4+rS)&<0.326&<(18/5)c_0,\\
 3r\log(9/8)&<0.239&<(13/5)c_0,\\
 4r\log(16/15)&<0.1745&<(19/10)c_0,\\
 5r\log(25/24)&<0.1379&<(3/2)c_0 .
\end{array}
\]
Consequently, with $J=4R_1+(18/5)R_2+(13/5)R_3+(19/10)R_4+(3/2)R_*$ the sum of all charged gains is at least $fW-c_0 J$.

## WR-05. Closing the estimate

By the comparison at the single mark, with its **exact** residual constant $K$ from DG-03,
\[
 fW-c_0 J\le S+H+\tfrac12\log(1-t)+K.
\]
Rearrange this using $W=3H+\log t$ to get
\[
            c_0(H-J)\le F(t):=K+S+\tfrac12\log(1-t)-f\log t .
\]
At $t_0=2/9$ one has
\[
 F(t_0)<-0.502+0.071925-0.125+0.3642\cdot1.505<0 .
\]
The function $F$ is decreasing for $0<t<1$. For $t<t_0$ its increase is bounded by
\[
 F(t)-F(t_0)
   =\int_t^{t_0}\left(f+\frac{u}{2(1-u)}\right)\frac{du}{u}
   \le(f+1/7)Z\le\tfrac{11}{2}c_0 Z ,
\]
where $0.3642+1/7<(11/2)\cdot0.09251$. In both ranges $H<J+(11/2)Z$, contradicting WR-03. This proves WR-01.

The model argument needs only fixed-degree rational tests on the input factorization, the fixed two readings on $[1,2)$, and the same tables for logarithm and finite sums as in DG-01. The proof of the real inequalities used only finite polynomial truncations, the harmonic estimate, elementary integrals and monotonicity on positive intervals. The contradiction is therefore in the same arithmetic interpretation as the single-mark result. Taking a recursively saturated countermodel of the negation as in Fermat C4 proves first-order derivability of the denominator-cleared WR-01 estimate. No extension to arbitrary numbers of jet layers is needed.

