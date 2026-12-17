# Searching for a failure of the one-row comparison

Supplementary research calculation, 17 December 2026. This is a diagnostic outside the proof. The numerical target is stronger than the one used at the end of §5 of the Fermat paper. I retained the signed conjugate term, the exact valuation of the second coefficient including possible divisibility of its multiplier, and arbitrary real weights and determinant-one metrics in dimension two. The test deliberately weakens most stability and coprimality constraints after proving estimates near the boundary. This enlarges the region searched for a possible failure.

## FX01. Precisely what to try to break

Use Fermat C4, TeX SHA-256 `3b58349c5ad5239e04e11c47e77d8f2379a377d7282be4aa22196c3391696de9`, lines 614–846. The needed Height formulas `hjc:kernel`, `hj:different`, `ha:W` and `hd:volume` are in assembly 01, SHA-256 `c26c4261ac8efb0b6f1c1456f298932aa94e04a96688cd62ab0037535538b781`. The rank-two lattice and frame checks below use `hc:rows` and `hc:frame`.

For a primitive integral row $\lambda$ in the plane write $L=\|\lambda\|$. For every rational prime used choose a primitive integral flag line $\alpha_p$ different from the marked line, with a unimodular supplement as in the lemma. Write $A_p=\|\alpha_p\|$, $m=v_p(|\det(\alpha_p,\lambda)|)$, $c=m\log p$. Put $d=(m-1+v_p(m))\log p$ if $m>0$ and $d=+\infty$ if $m=0$. The second coefficient is $zm p^{m-1}$ with $z$ a $p$-unit, or zero if $m=0$. The exact local pivot sum integrated against $du/u^2$ is
$$
 I_p(w)=\int_1^2\min(uw,d,2c-uw)\,\frac{du}{u^2},\qquad w\ge0.
$$
One may cap $d$ at $c$ since the other two entries have minimum at most $c$. In C4 the hypothesis on $d_p$ is weaker than use of this exact value. Give $\lambda$ mass one and each $\alpha_p$ mass $w_p$. Every line carries at most half the total. Set $W=\sum_p w_p$, so $W\ge1$.

The proposed bound before discarding the correction is
$$
 F=\sum_p(I_p(w_p)-w_p\log A_p)-\log L\ \le\
 C=\log(27/4)-\gamma-\log(2\pi).
$$
Indeed the magnitude of the signed pair integral on $[1/2,1]^2$ is
$2\log2-3\log(3/2)$ by integrating $(s+t)^{-1}$. Subtracting it from $3\log2-\gamma-\log(2\pi)$ gives $C$. It has
$$
                    -11/20<C<0 .
$$
For the lower bound, $\gamma\le H_{32}-5\log2<3/5$, using $H_{32}=586061125622639/144403552893600<203/50$ and $\log2>173/250$ from $2(1/3+1/81+1/1215)$. Also $\pi/4=\arctan(1/2)+\arctan(1/3)\le6115/7776<4/5$, by the tangent addition formula and the first three terms. Thus $\log(27/(8\pi))>\log(135/128)>7/135>1/20$. For the upper bound use $\gamma\ge1-\log2$ and $\pi>3$ as in C4, giving $C\le\log(9/4)-1<0$.

## FX02. Boundary regimes without computation

The determinant bound gives $c\le\log|\det(\alpha_p,\lambda)|\le\log A_p+\log L$. In every case
$$
 I_p(w)\le w(\log|\det(\alpha_p,\lambda)|-\log2).
$$
For $m=0$ the left side is $-w\log2$. For $m=1$ it is nonpositive since $d=0$ and the determinant has modulus at least two. For $m\ge2$ use $I_p(w)\le w\log2$ and determinant of modulus at least four. Consequently $F\le(W-1)\log L-W\log2$. This is at most $-\log2$ when $L\le2$.

Now suppose a primitive line has norm $e^{-\ell}\le1/2$. It is unique up to sign by the determinant bound. It cannot be the mark in the remaining case $L>2$. Every other line has norm at least $e^\ell$. Let $W_0$ be the weight on the short line and $W'$ the sum on the others. On the short line use $I_p\le c-w_p\log2$. All these $c$ sum to at most the log absolute determinant of the short line with the mark, hence to at most $\log L-\ell$. On the others use $I_p\le w_p\log2$. Stability gives $W_0\le1+W'$, so
$$
 F\le -\ell+(W_0-W')(\ell-\log2)\le-\log2.
$$
These arguments cover arbitrary weight sizes, arbitrarily many places and the full unbounded end of the metric space.

Choose a shortest nonzero integral vector as first basis row, complete it by Bézout, and reduce the second row by the nearest multiple of the first. Negating one row if needed yields a basis in which the squared length is
$$
        \|(a,b)\|^2=(a+bx)^2/y+b^2y,\qquad
        0\le x\le1/2,\quad x^2+y^2\ge1 .
$$
Here $1/y$ is the first squared length. Attainment follows by finite search in a ball, using the positive definite form. The remaining region has $\sqrt3/2\le y\le4$. In this region any norm at least two has nonpositive local gain by $I_p(w)\le w\log2$, and $m=0$ never gives positive gain. Only six possible primitive flag vectors up to sign remain,
$$
     (1,0),\ (0,1),\ (1,1),\ (-1,1),\ (-2,1),\ (-1,2).
$$
Indeed $|b|\ge3$ is impossible, at $b=1$ one needs $|a+x|<\sqrt{y(4-y)}\le2$, and at $b=2$ one needs $|a+2x|<\sqrt{4y(1-y)}<1$ with $a$ odd. Every row here with $b>0$ has norm at least one. For $y\ge1$ use $b^2y$, and for $y<1$, $b=1$, use $|a+x|\ge x$ and $x^2+y^2\ge1$.

## FX03. A weight envelope and finite boxes

When $m\ge1$ put $t=\min(1,d/c)=h/m$ and write $r=w/c$, $A=\|\alpha\|$. For $A\in[1/2,2]$ let
$$
 \Phi(t,A)=\sup_{r\ge0}\left[
 \int_1^2\min(ur,t,2-ur)\frac{du}{u^2}-r\log A\right].
$$
The value is
$$
\begin{cases}
 t(1/A-1/2) & A\ge1,\quad (2-t)A\ge2t,\\
 (2-t)/(2A)-1+t & A\le1,\quad 2tA\le 2-t,\\
 \sqrt{2t(2-t)/A}-1 & \text{otherwise}.
\end{cases}
$$
For $A\ge2$ take zero. To verify this formula, subtract $(ur-t)_++(ur-(2-t))_+$ from $ur$. For threshold $a>0$, the integral of $(ur-a)_+$ is zero up to $r=a/2$, then $r\log(2r/a)+a/2-r$ through $r=a$, then $r\log2-a/2$. Its derivative increases from zero to $\log2$. For $a=0$ the last formula holds throughout. The concave objective has a maximum at $r=t/A$, $(2-t)/(2A)$ or $\sqrt{t(2-t)/(2A)}$ in the three regions respectively. The formulas agree wherever the cases overlap and allow the endpoint rays of slope zero. Since $\Phi$ decreases with $A$, every lower estimate of the flag norm gives an upper estimate of the possible gain. In particular no sampling in the weight variable is necessary.

For each candidate mark $(u,v)$ the diagnostic uses all prime powers in all nonzero determinants with the six vectors above. Adding every nonnegative upper bound even when a prime occurs twice and ignoring all constraints on the separate weights only increases the possible value. On a rectangle in $x,y$, minimize $|a+bx|$ first, obtaining $d_0$. Then minimize $d_0^2/y+b^2y$ using $y=d_0/b$ clipped to the interval for $b>0$, and the upper endpoint for $b=0$. This gives lower bounds for all norms. Take also the known lower bounds $L\ge2$, $A\ge1/2$ or $A\ge1$ when applicable. Use the inequality
$$
       F\le \sum_{\alpha}\sum_{p^m\parallel |\det(\alpha,\lambda)|}
              m\log p\,\Phi(t,A_{\alpha,\min})-\log L_{\min}.
$$
The outer sum omits zero determinants. The box is discarded if this upper bound is at most $-11/20$. Otherwise subdivide at the midpoint of the longer side. If further subdivision at the grid precision were impossible, the code reports an unresolved upper enclosure and fails the check. That situation by itself would not be a counterexample.

The script uses integers in units $Q^{-1}=2^{-19}$ for the coordinate grid and lower norm bounds. It can enlarge the box by rounding the minimum permitted $y=\sqrt{1-x_{\max}^2}$ down. All square roots use integer square roots rounded down for norms, up for the positive envelope. Logarithms and the envelope have output units $S^{-1}=2^{-54}$. Divide a positive argument at least one by a power of two to get $z\in[1,2]$. With $b_0=(z-1)/(z+1)$ sum $2b_0^j/j$ for odd $j$ through 39, rounding each summand outward. The omitted sum lies in $[0,9b_0^{41}/(4\cdot41)]$ by geometric summation. These conventions require no floating-point library.

## FX04. Negative controls and boundary examples

1. **Unstable scalar direction.** Take $\lambda=(1,4)$, $\alpha_2=(1,0)$, $\beta_2=(0,1)$, $w_2=2$, and Gram matrix $\operatorname{diag}(1/64,64)$. Then $m=2,c=d=2\log2$. On $[1,2]$ the last affine part is minimal, so $I_2=c-2\log2=0$. But $\|\lambda\|^2\|\alpha_2\|^4=(1+16\cdot64^2)/64^3<1$. Even the weak comparison with zero correction would fail. The weight two exceeds half the total mass three. This checks why the line condition in `hc:rows` is indispensable. At equality the shortest-line bound there becomes $-s\Delta_h$ up to errors. The positive $\eta$ in the bad-band definition still leaves a strict separation. Reducing the block to two scalar projections with the original nonzero flag weights would breach the zero-sum condition on each scalar block.
2. **The wild different at equality.** Take $\lambda=(1,0)$, $\alpha_2=(0,1)$, $\beta_2=(1,-1)$ and $w_2=1$, with Euclidean metric. Both lines have exactly half the mass. Here $m=0$ and $D^0_2=-\log2$. In $\mathbb Q(i)$ the embedding matrix on $1,i$ has determinant $-2i$ and the Eisenstein polynomial $X^2-2X+2$ at $1-i$ has derivative $-2i$. Both have valuation $\log2$. The joint first layer adds $\log2$, the joint second adds $3\log2$. After integration on $[1,2)$ and division by the degree this is $\log2$. Thus $D_v/e=0$. The correct right side before cancelling the different is $C+\log2>0$. Either double-counting the local correction or dropping the archimedean compensating term would force $0\le C$ in this example. The signed inequality rules out both errors.
3. **Missing derivative loss.** A blanket replacement $d\ge6c/7$ for every positive order would cause a false conclusion. Let $N=3^{20}$ and use the triangular three flags and $r=27/40$ from C4 on $(A,B)=(N,N+1)$ and $A+B=2N+1$. The row is primitive, masses on the three flag lines are at most half the total by $N(N+1)>2N+1$, and $W>1$. If that replacement were allowed, the exact fourth-power comparison from §6 would give
$$
 \sum_p (I_p(w_p)-w_p\log A_p)>
 \tfrac7{20}\log(N(N+1)(2N+1)) >
 21\log3+\tfrac7{20}\log2>\log L.
$$
Here $L\le(4/3)^{1/4}(2N+1)<(4/3)^{1/4}3^{21}$ and $3^5>2^3$ proves the final strict margin. Yet $N+1\equiv2\bmod4$, so $m_2=1$ and in fact $d_2=0$. The actual height proof and the exponent restriction in C4 prevent this substitution.

For the frame transfer I also tested the first two examples with the singular column-form difference at $t=1/L$. The added $N^{-1}I$ at the metric approximation step makes both Cholesky pivots positive. The added integral basis rows have zero orders. Keeping the old leading row for the rescaled packet multiplies each of its two level determinants by the reciprocal of its scaling factor. With $R(2d)=e$ the resulting $-e\log N$ cancels the $+e\log N$ from the single rank-two block. Counting the supplementary rows as new positive packets would lose the desired sharp coefficient. The graph comparison is completed at each fixed $N$, permitting the new exceptional primes to change with $N$. This is the application of `hc:frame` in Height assembly 02, `ef3625fb06c0ea7a155facb8ed6a5ef33142cd2e7a07e73de197ac70212ba0ab`, lines 13596–13717. The unstable example concerns the metric approximation alone, since that example cannot meet the comparison's stability assumption.

## FX05. Diagnostic record

The final [integer enclosure script](packet_check.py), SHA-256 `3765a9806669133741da7de40a99d36792878bdb7b7c84b93a010df441ce773d`, ran on CPython 3.9.6 with only standard-library imports. It takes the inclusive cutoff on both absolute coordinates of the mark **after** the change of basis, uses the sign choice $v>0$ for a mark $(u,v)$, and generates its own sieve through three times that cutoff. The case $v=0$ is in FX02. The checks in `controls` are arithmetic tests of numerical relations used in FX01 and FX04. The negative examples are derived there, independently of the output.

```text
python3 -I -B packet_check.py 1024
Envelope endpoints, correction bounds and three negative controls passed
Cutoff 1024 primitive reduced rows 1275855
Interior tests 7002411 upper enclosures 4139133 empty boxes 0 maximum depth 7
```

Here “Interior tests” counts every rectangle processed, including terminal rectangles. The count identity $7002411=2\cdot4139133-1275855$ agrees with a completed binary subdivision forest. Preliminary trials at 32 and 512 used the same enclosure method with fewer arithmetic controls and a one-unit tighter rounding of the threshold. The recorded run supersedes those trials.

No possible violating box remained in this finite diagnostic. The boundary regimes in FX02 are proved separately without a coordinate bound. For larger reduced marks in the remaining compact region the calculation gives no general proof. It supplies no premise in the Fermat or Height paper.

