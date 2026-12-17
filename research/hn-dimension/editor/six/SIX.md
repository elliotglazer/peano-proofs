# Six shells and seven labels in three-space

This is the verification appendix to [Corollary 18](cor18.tex). We prove directly that every periodic grid colouring of $\mathbb R^3$ with seven labels has probability greater than $1/4550$ of equal labels at unit distance. The numerical witness is Ali Uyar’s [six-shell file](https://github.com/aliuyar1234/verified-math-bounds/blob/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3/harmonics.json), described in [Part I, §2, item 3.1](https://github.com/aliuyar1234/verified-math-bounds/blob/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3/PAPER.tex#L189-L237) of his preprint. We give the argument allowing violations of the unit-distance constraint, the actual matrix tests and a separate proof and implementation of the frequency check. The only numerical input is the unmodified list of integers. The [source inventory](RESEARCH.md) includes the file digest and reproduction commands.

## 1. A single class

Let $X$ be the indicator of a nonempty class of positive density $\rho$ on the period torus. Write $\mathbb E$ for the uniform spatial mean, $\mathbb E_X$ for the mean with density $X/\rho$, and $du$ for probability surface measure on $S^2$. Write
\[
 Y_r(x,u)=X(x+ru),\quad f(r)=\mathbb E_X\int Y_r(x,u)\,du,\quad\eta=f(1).
\]
In frequency units of radians, the probability measure
\[
 \mu=\rho^{-1}\sum_{\xi}|\widehat X(\xi)|^2\delta_{2\pi|\xi|}
\]
has mass $\rho$ at zero and $f(r)=\int j_0(rt)\,d\mu(t)$, by Parseval and averaging a plane wave. Here $j_0(t)=\sin(t)/t$ with $j_0(0)=1$. The seven shells have radii $(250,370,480,560,675,830,1000)/1000$. The last is indexed by $*$ and the other six are ordinary.

Set $p_\ell=2\ell+1$. Let $P_\ell$ be the Legendre polynomial with $P_\ell(1)=1$ and define
\[
 \mathrm i^\ell j_\ell(t)=\tfrac12\int_{-1}^1e^{\mathrm i st}P_\ell(s)\,ds .
\]
The degree-$\ell$ spherical projector $\Pi_\ell$ has kernel $p_\ell P_\ell(u\cdot v)$. Here are the normalizations. The degree-$\ell$ harmonic polynomials restricted to the sphere have dimension $p_\ell$ by subtracting the dimension in degree $\ell-2$ from that in degree $\ell$. Indeed one decomposes polynomials into $|x|^{2k}H_m$ with $H_m$ harmonic homogeneous of degree $m$, by induction using $\Delta(|x|^{2k}H_m)=2k(2m+2k+1)|x|^{2k-2}H_m$. On the sphere the eigenvalues $-\ell(\ell+1)$ give orthogonal degrees by integration by parts and polynomial density gives completeness. A projector commutes with rotations, so its kernel about $v$ is the zonal eigenfunction of that degree. The zonal equation $((1-s^2)P')'+\ell(\ell+1)P=0$ has a unique polynomial solution up to scale. The kernel value on the diagonal is its trace $p_\ell$, proving the formula. Reproduction and Cauchy–Schwarz give $\|P_\ell(u\cdot v)\|_2^2=1/p_\ell$ and $|P_\ell|\le1$.

Let $T_\ell,Q_\ell$ be the Gram matrices of $\Pi_\ell Y_{r_i}$ in the spherical variable averaged with spatial means $\rho^{-1}\mathbb E,\mathbb E_X$, respectively. Then
\[
 0\preceq Q_\ell\preceq T_\ell,\qquad
 T_\ell=p_\ell\int J_\ell J_\ell^t\,d\mu,\quad J_\ell(t)_i=j_\ell(r_i t).
\]
The formula follows by projecting the plane wave, whose degree-$\ell$ component has factor $p_\ell \mathrm i^\ell j_\ell(r_i t)P_\ell(u\cdot v)$ for frequency direction $v$. Spatial averaging pairs equal frequencies. Fourier approximation is valid in joint $L^2$ because translations preserve spatial norm. Angular Parseval gives $\sum_\ell Q_\ell(i,i)=f(r_i)$ and $\sum_\ell T_\ell(i,i)=1$. For each ordinary $i$, the projection kernel and $|Y_{r_i}|\le1$ yield
\[
 |Q_\ell(i,*)|\le p_\ell\,\mathbb E_X\int Y_1(x,v)\,dv=p_\ell\eta .
\]
Only one kernel is needed since $\Pi_\ell^2=\Pi_\ell$.

For two ordinary shells and distance $d$ define $z=(r_i^2+r_j^2-d^2)/(2r_ir_j)$. For $|z|\le1$, average the product $Y_{r_i}(x,u)Y_{r_j}(x,v)$ over occupied centres and rotations of a direction pair with $u\cdot v=z$. This gives $\sum_{\ell\ge0}P_\ell(z)Q_\ell(i,j)$ by averaging degree $\ell$ at a fixed latitude. Indeed averaging over rotations about one axis projects onto the zonal subspace, preserving the value on that axis. The two marginals are uniform, so the identity extends by $L^2$ approximation, including the coincident and antipodal cases. The series converges absolutely by the diagonal sums and Cauchy–Schwarz. The product average lies in $[0,f(d)]$ by dropping the centre indicator and translating.

Put $L=60$, $h=\sum_{\ell=0}^L P_\ell(z)Q_\ell(i,j)$ and $g_i=f(r_i)-\sum_{\ell=0}^LQ_\ell(i,i)$. Thus
\[
 0\le g_i\le 1-\sum_{\ell=0}^L T_\ell(i,i),\qquad
 f(d)-h+b(g_i+g_j)/2\ge0,\qquad h+b(g_i+g_j)/2\ge0
\]
for any $b\ge\sup_{\ell>L}|P_\ell(z)|$. The last two inequalities use $2|Q_\ell(i,j)|\le Q_\ell(i,i)+Q_\ell(j,j)$. They hold even at $d=1$ with the actual $f(1)$.

## 2. Matrix elimination with occupied unit sphere

The stored integers are divided by $D=10^{11}$ for multipliers and by 1000 for distances. In this section we use normalized quantities. A superscript $-$ restricts to ordinary indices. Define $\widetilde Q_\ell$ by removing the unit row and column of $Q_\ell$ and padding with zeros. With $V_\ell\succeq0$, trace pairing gives
\[
 \langle V_\ell,T_\ell-\widetilde Q_\ell\rangle
 \ge 2\sum_{i\ne *} V_\ell(i,*)Q_\ell(i,*)
 \ge -2p_\ell\eta\sum_{i\ne *}|V_\ell(i,*)| .
\]
The first inequality discards the nonnegative trace with $T_\ell-Q_\ell$ and the nonnegative diagonal product. Both off-diagonal terms remain. There is no assumption that the zeroed difference is positive semidefinite.

To the sum of these pairings add the following quantities.

* Pair $B\succeq0$ with the ordinary block of $Q_0$ augmented by the constant one. The last column is $(f(r_i),1)^t$ on those indices, since this is an occupied Gram matrix.
* For each angular entry $(i,j,d,u,v)$ use $u,v\ge0$ times the two inequalities involving $h$.
* Use $z_i\ge0$ from the data on $1-\sum_{\ell=0}^L T_\ell(i,i)-g_i$. Here $z_i$ is a stored multiplier, distinct from an angle $z$. The coefficient on $g_i$ is now $-z_i$ plus the sum over angular incidences of $(u+v)b/2$, including both incidences at a repeated index. The program checks that $G_i$ is at least this coefficient. Add the difference times $g_i\ge0$.
* For each linear entry take its nonnegative weight times $f(d)$ for kind one, or $1-2f(d)+f(2d)$ for kind two. The latter is nonnegative by averaging $b-ab-bc+ac\ge0$ for three collinear equally spaced bits with $b$ the middle bit.

Substitute for $g_i$. The coefficient on each ordinary $Q_\ell^-$ is minus
\[
 H_\ell=V_\ell^-+\operatorname{diag}G-\mathbf1_{\ell=0}B^-
      +\sum_{\rm angular}(u-v)P_\ell(z)E_{ij},\qquad
 E_{ij}=(e_i e_j^t+e_j e_i^t)/2.
\]
Each $H_\ell$ is checked positive definite. Dropping the nonpositive trace contributions increases the sum. Call the result $A$. It is the sum of the ordinary scalar terms, the linear tests and
$\sum_\ell\langle M_\ell,T_\ell\rangle$ for $M_\ell=V_\ell-\operatorname{diag}(z_1,\ldots,z_6,0)$. Using $U=7/50$ and the recorded $\lambda$, we get
\[
 \int W(t)\,d\mu(t)=U+\lambda\eta-A,\qquad
 W(t)=K+\sum_d C_dj_0(dt)-\sum_{\ell=0}^{60}p_\ell J_\ell^t M_\ell J_\ell .
\]
Start with $K=U-B_{77}-\sum_i z_i$ in one-based notation and coefficient $\lambda$ at distance one. Subtract $2B_{i7}+G_i$ at each ordinary radius and $u$ at each angular distance. Subtract the scalar parts of all the linear tests, retaining both $d$ and $2d$ where applicable. In stored units $DK=252071075$ and $D(W(0)-1)=13184352$. There are 275 sinc arguments.

The remaining sections prove $W(t)\ge0$ throughout. Since $\mu(\{0\})=\rho$, we then get
\[
 \rho\le\int W\,d\mu\le U+
 \left(\lambda+2\sum_{\ell,i\ne *}p_\ell|V_\ell(i,*)|\right)\eta .
\]
The parenthesized coefficient in stored units is $1269759383943<13D$. Weighting by the class densities and summing gives $\sum \rho^2\le7/50+12.69759383943\Pr[\mathrm{match}]$. Since $\sum \rho^2\ge1/7$ and $1/7-7/50=1/350$, the required probability exceeds $1/4550$.

## 3. Exact angular calculations

The [program](verify_six.py) checks the shape and signs with the pinned input. At an angle $z=a/b$ in lowest terms compute $Y_\ell=(2b)^\ell P_\ell(a/b)$ through degree 180 using
\[
 Y_0=1,\quad Y_1=2a,\quad
 (\ell+1)Y_{\ell+1}=(4\ell+2)aY_\ell-4\ell b^2Y_{\ell-1}.
\]
This is Bonnet’s recurrence, obtained by logarithmic differentiation of the Legendre generating function $(1-2zt+t^2)^{-1/2}$, whose coefficients satisfy the zonal equation and value at one. Exact division is checked each time. With $R=10^{23}$ use the floors of $RP_\ell$ up to degree 60. For the tail use the directly bounded magnitudes from 61 to 180 and the square root of
\[
 \frac{P_{179}^2+P_{180}^2-2zP_{179}P_{180}}{1-z^2}.
\]
This bounds every later magnitude. For consecutive terms $P_k,P_{k+1}$ the expression equals $P_k^2+(P_{k+1}-zP_k)^2/(1-z^2)$ and is symmetric in the two values. The recurrence multiplies the second square about the common value $P_{k+1}$ by $((k+1)/(k+2))^2$ on advancing. Hence the envelope never increases. Use the integer square root of the floor plus one for an upper bound, capped by the independent bound one. At $|z|=1$ use exact signs and tail bound one.

The $H_\ell$ tests are scaled by $2DR$. For each angular entry, now using its stored weights $u,v$, put $(u-v)\lfloor RP_\ell(z)\rfloor$ in each off-diagonal and deduct $|u-v|$ from both incident diagonals. A repeated index gets twice the rounded entry and twice the deduction. The exact matrix exceeds this lower matrix as a quadratic form by $2|xy|\le x^2+y^2$. The same two incidences are paid separately in the upper bound on the coefficient of each $g_i$. Positive pivots under exact rational Gaussian elimination of each symmetric matrix certify positivity by successive Schur complements. The calculation covers the 61 full $V_\ell$, one $B$ and 61 lower matrices for $H_\ell$.

## 4. Positive profile on the entire frequency axis

From now on the coefficients $K,C,M$ in the calculations are the stored integers, so we are estimating $DW$. At zero the previously given surplus follows because only $\ell=0$ contributes.

### Analytic tail

The integral for $j_\ell$ gives $|j_\ell^{(k)}|\le1$ for every nonnegative order. The Legendre recurrences give
\[
 j_0(y)=\sin y/y,\quad j_1(y)=(j_0(y)-\cos y)/y,\quad
 j_{\ell+1}(y)=\frac{2\ell+1}{y}j_\ell(y)-j_{\ell-1}(y),\quad
 j_\ell'(y)=\ell j_\ell(y)/y-j_{\ell+1}(y).
\]
For example insert Bonnet’s recurrence in the defining integral to express the derivative, and integrate $P'_{\ell+1}-P'_{\ell-1}=(2\ell+1)P_\ell$ by parts for the sum $j_{\ell+1}+j_{\ell-1}$. The derivative identity for the polynomials follows by differentiating the same generating function. The boundary term vanishes by parity. The initial formulas follow directly by integration.

Put $v(y)=y j_\ell(y)$. These recurrences give $v''+(1-\ell(\ell+1)/y^2)v=0$ and the fixed-degree asymptotics $v(y)=\sin(y-\ell\pi/2)+O_\ell(1/y)$, $v'(y)=\cos(y-\ell\pi/2)+O_\ell(1/y)$. Thus $v'^2+(1-\ell(\ell+1)/y^2)v^2$ has nonnegative derivative and limit one. For $t\ge2048$ and all our radii $r_i\ge1/4$, we obtain
\[
 |j_\ell(r_i t)|\le \frac{1}{r_i\sqrt{t^2-16\cdot60\cdot61}}.
\]
The program checks at $t=2048$ that
\[
 K>
 \frac{\sum_d |C_d|/d}{t}
 +\frac{\sum_{\ell,i,j}p_\ell|M_\ell(i,j)|/(r_ir_j)}
        {t^2-16\cdot60\cdot61},
\]
where $d,r_i$ are in actual distance units. The right hand side decreases. This proves positivity to infinity.

### A grid with certified node errors

Let $F=10^{24}$. Use nodes $t=j/3$, $0\le j\le6152$. A stored radius or distance $d$ in thousandths gives the argument $jd/3000$, with $0<d\le1660$. The program generates the sequence of cosines and sines at integer scale $P=10^{50}$ for sinc terms and $P=10^{260}$ for shell terms.

For the first rotation, compute the degree-256 Taylor polynomial of $\exp(\mathrm i d/3000)$ by descending Horner steps. Since $257!>P$, the integral remainder costs below one unit at scale $P$. Each pair of integer floors costs below $\sqrt2$ in Euclidean norm and the next multipliers have moduli at most $.56$. Thus six units suffice for the initial rotation error. Starting at the exact identity, the scaled error $e_j$ after $j$ rotations satisfies $e_{j+1}\le8+(1+6/P)e_j$. Indeed the approximate step has modulus at most $1+6/P$, the exact target has modulus one and the final two floors cost below two units. Hence $e_j\le 8j(1+6/P)^j<10^6$ throughout. The last inequality follows, for example, from $(1+6/P)^j\le(1-6j/P)^{-1}$.

For a positive argument the sinc division costs at most a factor 3000 in the input error, with one final floor at scale $F$. The inequality $3000\cdot10^6 F<10^{50}$ bounds the total error by $2/F$. For shell arguments $y\ge1/12$, the first two Bessel values cost below $10^9$ scaled units at $P=10^{260}$ by the two initial formulas. Each next recurrence through degree 60 amplifies a running upper bound by at most 1500, including the floor, since $119\cdot12+2<1500$. As $10^9\cdot1500^{60} F<10^{260}$, again the error is below $2/F$ after the final conversion. Zero arguments are exact. A product of two such approximations to values of magnitude at most one costs below $5/F$.

The quantities $v_j$ returned by the grid calculation are integers approximating $F^2 D W(j/3)$ within
\[
 \varepsilon=F\left(2\sum_d|C_d|+5\sum_{\ell,i,j}p_\ell|M_\ell(i,j)|\right).
\]
The ordered sum includes both incidences. Every node needed below is present, including the rightmost at $(6143+9)/3$.

### Positive homogeneous interpolation coefficients

Use 18 equally spaced nodes centered about each interval $[j/3,(j+1)/3]$, $0\le j<6144$. In the variable $z=6t-2j-1$ the interval is $[-1,1]$ and the nodes are $z_i=2i-17$ for $0\le i\le17$. The associated indices are $j-8,\ldots,j+9$. Use absolute indices for negative frequencies since each product has two factors of the same parity.

By the product rule and the derivative bounds above a uniform bound for the 18th derivative of $DW$ is
\[
 H=\sum_d |C_d|d^{18}+
 \sum_{\ell,i,j} p_\ell |M_\ell(i,j)|(r_i+r_j)^{18}
\]
in actual length units. The Lagrange remainder on the central interval follows by subtracting a multiple of the node product and applying Rolle’s theorem 18 times. Pairing opposite nodes gives $|z^2-a^2|\le a^2$ for the positive odd indices $a$. Consequently a strict upper bound in scaled units is
\[
 \Delta=1+\left\lfloor
 \frac{F^2H(1\cdot3\cdots17)^2}{18!\,6^{18}}
 \right\rfloor .
\]
The program uses distances in thousandths, hence a denominator factor $6000^{18}$ in that calculation.

Substitute $z=(x-1)/(x+1)$, $x\ge0$. The degree-17 cardinal polynomials after multiplication by $(1+x)^{17}A$ with $A=2^{17}17!$ have integer coefficients
\[
 B_{ki}=[x^k](-1)^{17-i}\binom{17}{i}
   \prod_{m\ne i}\big((1-z_m)x-(1+z_m)\big).
\]
Indeed the product of the node differences at $z_i$ is $(-1)^{17-i}2^{17}i!(17-i)!$. The code checks the constant identity $\sum_i B_{ki}=A\binom{17}k$. Each interval now has a coefficientwise lower polynomial for the scaled interpolant, with the uniform remainder also deducted. Its coefficients are
\[
 c_k=\sum_i B_{ki}v_{|j+i-8|}
        -\varepsilon\sum_i|B_{ki}|-\Delta A\binom{17}k .
\]
Thus $(1+x)^{17}A F^2DW(t)\ge\sum_k c_k x^k$ for $x\ge0$. All $6144\cdot18=110592$ coefficients are strictly positive, including the leading coefficients which give the right endpoints. The least value of $\lfloor10^{12}c_k/(D F^2 A\binom{17}k)\rfloor$ was $98029650$. This proves the needed continuum statement without a numerical extrapolation assumption.

## 5. What is checked

The [exact output](verified.txt) covers all matrix, tail, interpolation, atom and match-cost calculations. The [controls](controls.py) compare the interpolation matrix on every monomial through degree 17 with the direct binomial formula, challenge 13 invalid circumstances and compare six Legendre sequences with rational recurrence. They also compare 90 Bessel samples with the series whose first term is $x^\ell 2^\ell\ell!/(2\ell+1)!$ and successive ratio is $-x^2/(2(k+1)(2\ell+2k+3))$, obtained by expansion of the Bessel equation. Through $x=17$, the omitted terms after 100 terms alternate with decreasing magnitudes. These extra tests support the implementation. The uniform estimates in this appendix are the proofs used for all frequencies.

For the finite graph, the linked squarefree-rotation theorem in [the source ledger](RESEARCH.md) applies to every periodic grid table. The strict probability inequality implies the infimum is at least $1/4550$. A possible lack of a minimizing table is harmless.
