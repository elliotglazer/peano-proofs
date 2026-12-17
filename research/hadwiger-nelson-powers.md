# A smaller witness by matching power sums

**Research draft.** The [two-coordinate construction](hadwiger-nelson-slices.md) admits a bound with five exponentials over a polynomial. We replace the interpolation in the [compass proof, §9](hadwiger-nelson-compass.md) by a finite count of equal sums of powers. This saves depth in the arithmetic needed for each planar target. One new issue is that the scale obtained by the arithmetic can depend on the character. We allow a list of scales and test them all before selecting any rotations.

## 1. Statement

Write $E_0(x)=x$, $E_{j+1}(x)=2^{E_j(x)}$. As in (Y1)–(Y4) take any $n\ge2$ and integer $u\ge1$. Set

$$
 X=65536+16n+u,\qquad Z=X^{2^{22}},\qquad I=E_4(Z-1).
\tag{A1}
$$

**Theorem.** Use $p,T,N,D$ exactly as in (Y2). The induced unit-distance graph on

$$
 \mathcal C_I^2\times D^{\,n-2}
\tag{A2}
$$

has chromatic number greater than every $k\ge2$ with $\mu_{n,k}\ge1/u$. Here $\mathcal C_I$ consists of the values obtainable from 0 and 1 by at most $I$ field operations and nonnegative square roots. In particular for any accepted [labelled certificate](hadwiger-nelson-quantitative.md) of gap $g$ and unit coefficient $a$ one may take $u=\lceil ka/((k-1)g)\rceil$.

The graph has at most $E_5(Z)$ vertices. Each coordinate has degree at most $E_5(Z)$ and has an integer polynomial description with coefficient heights and absolute dyadic endpoint data at most $E_6(Z)$. The weighted conclusion (Y5) still holds on a subset. The bounds in (A1) use only the two integers $n,u$. In particular the vertex bound can also be written as $E_6(2^{22}\log_2 X)$, replacing the quadratic dependence on $\lceil\log_2 X\rceil$ in (Y1) by a linear one.

Only the frequency cap and the planar word count in (Y6) change. Sections 2–4 below concern the two allowed arithmetic operations on lengths in P2. Section 5 proves that allowing a list of possible output scales suffices for the character estimate (P1). Section 6 counts the resulting instructions.

## 2. Matching powers with few summands

We use the elementary congruence iteration for Vinogradov's mean value, following the classical method of Linnik. Compare [Montgomery and Vaughan, §24.1, especially Lemma 24.4](https://personal.science.psu.edu/rcv4/571s25/Vol3.pdf#page=53) and [Wooley, introduction and §3](https://annals.math.princeton.edu/wp-content/uploads/annals-v175-n3-p12-p.pdf). Here are finite details with rough constants. The needed consequence applies to **any** sufficiently large subset of the interval.

Let $R\ge 2^{16}$ be an integer and put $K=2^{R^{12}}$. For $1\le r\le R$ and $s=4r^3$, any $A\subseteq[1,K]\cap\mathbb Z$ with $|A|\ge K/R^5$ contains two lists of $s$ entries, repetitions allowed, such that

$$
 \sum_{j=1}^s a_j^m=\sum_{j=1}^s b_j^m\quad(0\le m<r),\qquad
 \sum_{j=1}^s a_j^r\ne\sum_{j=1}^s b_j^r .
\tag{A3}
$$

The conclusion for $r=1$ follows from two different entries. Assume $r\ge2$. Put $D_r=r(r+1)/2$. For each integer $N\ge1$, write $V_s(N)$ for the number of ordered solutions on $[1,N]$ to the equalities of sums of powers for degrees $1,\ldots,r$ with $s$ entries per side. Put $V_0=1$. For $s=tr$, $0\le t\le4r^2$, we claim

$$
 V_s(N)\le 2^{(t+1)R^5} N^{2s-D_r+\alpha_t},\qquad
 \alpha_t=D_r(1-1/r)^t .
\tag{A4}
$$

### 2.1. One congruence step

The claim holds at $t=0$. For $N<2^{R^2}$ use the trivial bound $N^{2s}$ since $R^2D_r\le R^4$. Otherwise take $R^3$ distinct primes between $Y=\lceil N^{1/r}\rceil$ and $4Y$, larger than $Y$. In particular each exceeds $r$ and is at most $N$.

For an elementary count, the product of primes through $m$ is at most $4^m$ by induction. For $m=2l+1$ the primes above $l+1$ divide $\binom{2l+1}{l}\le 2^{2l}$, and even $m>2$ adds no prime. In $\binom{4Y}{2Y}\ge 2^{4Y}/(4Y+1)$ every prime $p$ contributes at most $4Y$ by the floor formula for factorial valuations. Those through $2\sqrt Y$ contribute at most $(4Y)^{2\sqrt Y}$ and the remaining ones through $Y$ at most $4^Y$, as their exponents are at most one. Since $Y\ge2^R$, $(2\sqrt Y+R^3+2)\log_2(4Y)<2Y$. This proves the count.

For $\xi$ on the product of $r$ copies of a finite frequency grid of denominator $1+4sN^r$, put $f(\xi)=\sum_{x=1}^N e(\sum_{j=1}^r \xi_j x^j)$. Use uniform grid average. All Fourier orthogonality calculations count ordinary integer equalities because each tested difference is strictly smaller than the denominator in absolute value. In particular $\mathbb E|f|^{2s}=V_s(N)$.

At most $\binom r2 N\mathbb E|f|^{2s-2}$ solutions have two equal entries among the first $r$ on the left. Indeed for one forced equality use the sum with doubled phase in place of two factors of $f$, and bound its modulus by $N$. If such solutions account for at least half the total, Hölder gives $V_s(N)\le(r^2N)^s$, sufficient since $D_r-\alpha_t\le tD_r/r\le s$.

For every remaining solution the Vandermonde product of the first $r$ left entries is nonzero with absolute value at most $N^{r(r-1)/2}$. The product of our primes exceeds this. There is a prime $p$ in the list at which these entries are distinct modulo $p$. For that condition write $F_p$ for the corresponding restricted sum in the expansion of $f^r$. Counting the union over primes and applying Cauchy–Schwarz to $\mathbb E F_p f^{s-r}\overline{f}^s$ gives, for some such prime,

$$
 V_s(N)\le4R^6\mathbb E |F_p|^2|f|^{2(s-r)}
 \le4R^6p^{2(s-r)}\max_c\mathbb E |F_p|^2|f_c|^{2(s-r)} ,
$$

where $f_c$ sums only over residue $c\bmod p$. The last estimate is the power mean inequality, also valid when the exponent is zero.

Fix the first $r$ entries $x_i$ on the left. An admissible first block of $r$ entries $y_i$ on the right must obey

$$
 \sum_i(y_i-c)^j\equiv\sum_i(x_i-c)^j\pmod {p^j}\qquad(1\le j\le r),
$$

by translation of the whole system. There are $p^{r(r-1)/2}$ possible lifts of the right sides of these congruences to specified residues modulo $p^r$. Each has at most $r!$ solutions for the block. Modulo $p$, Newton's identities determine its multiset since $p>r$. For a lift from modulus $p^v$ to $p^{v+1}$ the equations for the next digits have matrix $(j(y_i-c)^{j-1})_{j,i}$, invertible by distinctness. Finally $p^r\ge N$ gives at most one possible integer per residue per site.

With both first blocks fixed, translate and divide the remaining variables by $p$. Their power sums on the two sides have specified differences. The number of solutions is bounded by $V_{s-r}(\lceil N/p\rceil)$ by Cauchy–Schwarz on the counts for each possible vector of power sums, allowing a common translation of the shorter interval. Consequently

$$
 V_s(N)\le4R^6 p^{2(s-r)}N^r r!p^{r(r-1)/2} V_{s-r}(\lceil N/p\rceil).
\tag{A5}
$$

The exponent $2(s-r)-D_r+\alpha_{t-1}$ is at least $s-r\ge0$ by the same binomial inequality used for repeated entries. The substitution therefore gives an upper bound also when $s=r$, where the remaining tuples are empty. Use (A4) at $t-1$ with $\lceil N/p\rceil\le2N/p$. The remaining exponent of $p$ is $r^2-\alpha_{t-1}\ge0$. Use $p\le8N^{1/r}$. The new exponent of $N$ is $2s-D_r+(1-1/r)\alpha_{t-1}$. The extra factor $4R^6 r!2^{2s}8^{r^2}$ is below $2^{R^5}$. This proves (A4).

### 2.2. Extraction in the subset

At $s=4r^3$ we have $\alpha_{4r^2}\le D_r e^{-4r}<1/2$. Thus $V_s(K)\le 2^{R^9}K^{2s-D_r+1/2}$. On the other hand counting tuples in $A^s$ by the sums of their first $r-1$ powers gives at least

$$
 \frac{|A|^{2s}}{(2s)^{r-1} K^{D_r-r}}
$$

matching ordered pairs, by Cauchy–Schwarz. This exceeds $V_s(K)$ since $R^{10s}(2s)^{r-1}2^{R^9}<K^{1/2}$. Some pair must differ in its last power. This proves (A3). Only the existence of the lists of indices uses this count.

## 3. A finite stencil with a list of possible scales

Use the [planar lemma](hadwiger-nelson-planar.md) with tolerance $\eta$, and retain the initial local parameters $a,\delta,a_0,\theta,J=J_0,B,c_0$ of P2. In this section $R$ denotes a stencil parameter, distinct from the number of energy scales in (D6). Put

$$
 \begin{aligned}
 R&=100B^4=1/c_0,& L&=\lceil\log_2 R\rceil,& K&=2^{R^{12}},\\
 g'&=\lceil\log_2(2^{15}R^8)\rceil,&
 w&=4^{-g'}/100,& \lambda&=2(\sqrt2-1)^{g'} .
 \end{aligned}
\tag{A6}
$$

In particular $R\ge2^{16}$, $J^2<R$, $3w/\lambda<3/200$ and $\lambda\le2^{-14}R^{-8}$. The letter $K$ in (A6) is a number of shifts. No word probabilities have been chosen yet.

The two operations on lengths allowed in P7 are absolute difference and geometric mean. The **depth** of an operation is one plus the maximum depth of its inputs. The initial lengths have depth zero. At each step the computations on these numbers, including all decisions about signs, can be performed using the actual algebraic data before any character is given. The point of tracking depth is the lower bound on the corresponding character averages, as in §9.4 of the compass proof.

### 3.1. Directions for one target

Suppose $w<t<3w$. For $i=1,\ldots,K$ and each sign put

$$
 x=(t/\lambda)^2,\qquad
 y_i^\pm=x\pm\frac{i}{2K},\qquad
 b_i^\pm=y_i^\pm+\mathrm i\sqrt{1-(y_i^\pm)^2}.
\tag{A7}
$$

Here $\mathrm i$ denotes the imaginary unit and $|y_i^\pm|<1$. Use all directions

$$
 u_l (b_i^\pm)^h\qquad
 (1\le l\le4J+1,\ 0\le h\le J^2)
$$

with the unit columns $u_l$ of P2. Write $P_*=2K(4J+1)(J^2+1)$ for their number. Suppose they have been assigned to at most $J$ centres from this list, with the length $|p^2-q^2|$ available for each direction $p$ and its centre $q$. This is the conclusion of the greedy argument in P7. We will produce **one** of the lengths $\gamma t$ with $\gamma$ from a list independent of $t$, the centres and the character.

Fix $i$. At each exponent $h$ and each sign choose a centre hit by at least five columns, and a basis of four of those columns by P2. There are at most $J^2$ ordered pairs of chosen centres for the two signs. Thus two exponents $h<h+d$ use the same pair. For each sign, writing its centre as $q$, the two bases give the numbers

$$
 z=(b_i^\pm)^h/q,\qquad z'=(b_i^\pm)^{h+d}/q,\qquad
 \operatorname{Re}(z'\bar z)=T_d(y_i^\pm),
$$

where $T_d$ is the Chebyshev polynomial. The column lengths for $z$ are $2|\operatorname{Im}(u_l z)|$, and similarly for $z'$. In each basis the largest is a cap $p\ge2c_0$.

As in (K15), let $D$ be the absolute determinant of the four integer numerator columns in P2. Here $1\le D\le 24B^4\le R$. Use scale $D\lambda$ in this basis. Cramer's rule clears denominators with $D$. The two signed sums for the scaled absolute real and imaginary coordinates of $z$ have integer coefficient sums in absolute value bounded by $100B^4 R3^{g'}$, of bit length at most $20L$. More explicitly, take the basis expressions for $D(\sqrt2-1)^{g'}$ and $\mathrm iD(\sqrt2-1)^{g'}$, multiply by $z$ and take twice the imaginary part. Choose signs to account for the initial absolute values and for the sign of the result. Use the same rule for $z'$ with its own determinant $D'$.

To compute a signed sum use binary doubling and addition modulo $p$. Each addition takes at most three differences as in P2. Replace an input equal to $p$ by zero and obtain the negative residue by subtracting from $p$, treating zero separately. The final answer has magnitude at most $R\lambda<p$. Thus the two scaled coordinates can be calculated at depth at most $15\cdot20L+4$ in parallel. The two bases may use different caps.

Write $C_\pm=DD'$ for the respective products of determinants. By the two geometric means and the rooted quadratic sum or difference in (K4) we now have

$$
 \lambda\sqrt{C_\pm |T_d(y_i^\pm)|}.
\tag{A8}
$$

Indeed the squares of the two geometric means are the absolute real-component product and imaginary-component product with common scale $DD'\lambda^2$. Their relative signs are known.

### 3.2. One nonzero linear term

Colour each index $i$ by $(d,C_+,C_-)$. There are at most $J^2 R^4\le R^5$ colours. Fix one used at least $K/R^5$ times. As a polynomial in $i$,

$$
 P(i)=T_d(x+i/(2K))-(-1)^d T_d(x-i/(2K))
$$

has degree at most $d-1$ with coefficient $2d x/K^{d-1}$ there. The top degree in $i$ cancels. The next coefficient follows from the leading term $2^{d-1}X^d$ and the absence of a term of degree $d-1$ in $T_d(X)$. For $d=1$ this simply reads $P(i)=2x$.

For $d>1$ use (A3) at $r=d-1$ within this colour. Swap the two lists if needed so $m=\sum_j(a_j^{d-1}-b_j^{d-1})>0$. Then

$$
 \sum_j (P(a_j)-P(b_j))=2d x m/K^{d-1}.
\tag{A9}
$$

For $d=1$ take just $P(i)$ for one index and $m=1$. In all cases $m\le R^4 K^{d-1}$.

In the squared encoding of (A8), multiply each positive-shift entry by $C_-$ and each negative-shift entry by $C_+$, by repeating the squared contributions. Use the signs of their actual terms in (A9). Combining these quantities and taking the nonnegative square root therefore gives

$$
 \gamma t,\qquad
 \gamma=\sqrt{\frac{2d C_+ C_- m}{K^{d-1}}}.
\tag{A10}
$$

The available list $\mathcal L$ consists of (A10) for all $1\le d\le J^2$, $1\le C_+,C_-\le R^2$, $1\le m\le R^4K^{d-1}$, keeping repetitions if desired. Thus $|\mathcal L|\le R^9 K^R$ and $\max_{\mathcal L}(1,\gamma,1/\gamma)\le R^6 K^R$. Both the list and its cardinality depend on $\eta$ alone.

## 4. Depth and total work

We spell out the summation because a large integer scalar at this point could lose the improvement. Use a balanced binary tree with at most $4R^6$ entries before zero padding. At a node with magnitudes $A,B$ in the square-root encoding and known signs, compute

$$
 \sqrt{|A^2-B^2|}=\sqrt{(A+B)|A-B|}\quad\text{or}\quad
 \sqrt{A^2+B^2}=\sqrt{(A+B+\sqrt{2AB})(A+B-\sqrt{2AB})}.
$$

Keep the sign of the new subtotal. Use the geometric mean of $2A$ and $B$ for $\sqrt{2AB}$. At most 32 allowed operations per node suffice, with ordinary additions implemented by differences under a single cap $p\ge2/R$. The modulus of every encoded subtotal is at most $2R^4\lambda$, by the count of entries and (A8). Thus even the internal additions of size at most $8R^4\lambda$ are below the cap. The same bound covers the calculation of (A8). At a zero subtotal choose either sign.

Use the following depth, work and recipe bounds in place of (K18)–(K19).

$$
 \begin{aligned}
 G&=1024L,\qquad W_0=R^{10},\qquad S=1+2G,\\
 R_*&=(KP_*)^{R^6},\qquad
 G_*=W_0 R_*,\qquad N_*=(S+1)(G_*+1).
 \end{aligned}
\tag{A11}
$$

Indeed the total depth is at most $300L+4+32+32(6L+3)<G$. There are at most $2R^4$ chosen indices counting repetitions, with four coordinate bases each. At fewer than $2000L$ operations per basis and $32$ per internal node, even the work before sharing repeated entries is below $W_0$. One can prelist each recipe by specifying the degree, the two lists (or a single index), and for each occurrence an initial power, two centres and four ordered bases. There are at most $KP_*^2 J^2(4J+1)^{16}$ choices per occurrence. The bound $R_*$ covers all these finite choices, since $P_*\ge K>R^{100}$ and $J^2<R$. Reject invalid choices. Use each basis's own maximum for its modular coordinate calculations. For the sums after those calculations use the first of these caps. All signs, determinant products and multiplicities are then determined. The full assignment on the $P_*$ directions need never be guessed.

As in §9.4 of the compass proof, include all gate comparisons for every such recipe and the second inputs of all these gates in the mixing list. Use $N_*$ in place of $N$ of (D6). At every good target the lower margin at depth $G$ is

$$
 d_0=\theta,\qquad d_{i+1}=2^{-16S-40}d_i^{16},\qquad
 \rho_g=d_G .
\tag{A12}
$$

Operations at the same depth use the same order of cube averages. Equations (P26)–(P27) with the stronger diagonal estimate of (K8) and two uses of (P11) for retention give (A12) exactly as in (K19). Indeed put $b_j=4^{-S}d_j^2$. Then $d_{j+1}=(b_j/32)^8$ and $64q<b_j/2$ since $\rho\le d_G$. Thus (P27) with the improved left side forces at least $(b_j/8)^8$, and retention carries every earlier length through that depth. Thus for each good target $t$ we obtain $M_S(\gamma t)\ge\rho_g$ for **some** $\gamma\in\mathcal L$. We have not assumed that this is the same scale on different targets.

## 5. A single line test for all scales

Retain the [sparse word argument](hadwiger-nelson-sparse.md) with the dyadic tags (K7)–(K9) and the following changes. All list bounds are fixed before any character.

1. Set $\rho=\rho_g/|\mathcal L|$, $q=\rho\,2^{-S-30}$ and $h=q^2$ for P2 and all the subsequent budgets. In (P3) use the new $w$ and take $M$ the least power of two at least $1024(S+2)/\rho$, as in (K7). Define $H_0$ as in (P3). Use the cap

$$
 H_* = 8 M^3(H_0+1)(2M)^S R^6 K^R .
\tag{A13}
$$

2. Construct the redundant list of real numbers in P3 from the descendants as there. Replace this list $X_{\rm old}$ by the concatenation of $\gamma^{-1}X_{\rm old}$ over $\gamma\in\mathcal L$. In particular multiply the count $X_0$ of (D3) by $|\mathcal L|$. Use the original $\delta',Q$ and line grid rule of P3 with the new parameters, writing $L_{\rm line}=\lceil4/w\rceil$ to distinguish the grid size from $L$ of (A6). Apply (D2)–(D3) to the enlarged list. The empirical targets still lie in $(w,3w)$.
3. For a line character $\psi$ and a fixed scale $\gamma$, apply (P5) and (D3) to $t\mapsto\psi(\gamma t)$. Unless its empirical mean has modulus below $\rho/16$, some $|\lambda_0|\le H_0+1$ fits that character on the enlarged list within $\delta'$ turns. On $X_{\rm old}$ this gives $\psi$ the frequency $\lambda_0/\gamma$, of magnitude at most $(H_0+1)R^6K^R$. The three-root argument and factor removal in (P4)–(P6) give exactly the cap (A13), with no increase in phase error.

For clarity, in step 3 the character $\psi$ is obtained by multiplying the line by the frozen root and the $S$ factors of (P6). For each **fixed** scale, outside the ordinary band on $B^+$, the probability over the independent residual tags of a successful line approximation is at most $(S+2)/M$. Different scales can have different exceptional tags. Average over the scale instead of taking a union.

Use (D6)–(D13) with (A11)–(A13), the new direction list and the enlarged line counts. In particular keep the full main and doubled tag subgroups at their respective levels, and use the same sparse enlargement rule. On the selected cell of §4 of the sparse proof at least $7/8$ of the empirical targets are good. At each such target the greedy packing at order one is on its $P_*$ directions. It supplies an assignment as required in §3 and hence a winning recipe on that cell. The cell, order, scale list and direction law are fixed. For the upper bound we draw the target and the scale independently of each other, the stationary root and the cube directions. For the lower bound the witnessing scale may depend on the target. Since every $M_S$ is nonnegative we have

$$
 \mathbb E_{t\sim\tau^\sharp}\mathbb E_{\gamma\in\mathcal L} M_S(\gamma t)
 \ge \frac{7\rho_g}{8|\mathcal L|}=\frac{7\rho}{8}.
\tag{A14}
$$

On the same cell remove the masks and expose residual tags as in §3.3 of the compass proof. The frozen root lies in the ordinary band on $B^+$ with probability at most $\rho/64$. The preceding line test bounds the left side of (A14) above by

$$
 6h+\rho/64+(S+2)/M+\rho/16<7\rho/8 .
$$

The common wrap set works at every scale because it controls the words, independently of the argument of the character. No extra list of $\gamma$-dependent rotations is required. This is the contradiction needed in (D12)–(D13). It proves (P1) with (A13), including one list of weights and frequencies for all the planar tests.

## 6. Counting the words and registers

We give explicit room for the extra list. Apply §5 to (Y6), so $\eta=1/(256u)$, $\eta^{-1}\le X^3$. All logs below are to base two. Write

$$
 D_0'=X^{2^{21}},\qquad V=X^{2^{21}+100},\qquad Z=X^{2^{22}} .
$$

### 6.1. Entry sizes

The initial formulas in P2 give $\theta^{-1}\le X^{19}$, $J\le X^{20}$, $B\le X^{85}$, $R\le X^{341}$. Consequently $L\le341\lceil\log X\rceil$. Since $\lceil\log X\rceil\le(17/16)\log X$, (A11) gives $5G\le 2^{21}\log X$. Since $\theta^{-1}\le J\le R\le 2^L$, (A12) gives

$$
 \log(1/\rho_g)\le(16S+40+L)16^G
 \le2^{5G}\le D_0'.
$$

The logarithms of $K,P_*,|\mathcal L|,R^6K^R,R_*,G_*,N_*$ are all at most $R^{20}\le D_0'$. In fact $\log P_*\le 2R^{12}$ and $\log R_*\le3R^{18}$. Hence $\log(1/\rho)\le2D_0'$.

For the rest of this calculation write $R_{\rm en}$ for the number of scales in (D6), and $r_*$ for the number of stages in (D11). The following bounds use exactly those recursions.

* $\log M,\log H_0,\log Q,\log(1/v),\log(1/\beta),\log R_{\rm en},\log r_*$ are below $100D_0'$. Indeed $S+30\le D_0'$, $g'\le9L$, $w^{-1}=100\cdot4^{g'}$ and $q^{-1}\le2^{3D_0'}$. In (D6) the input is $N_*$ and $h=q^2$.
* The logs of $H_*$, the enlarged $X_0/b$ for $b$ references, and the circle size of §2 of the slice proof are below $V/100$. Use $S+10\le X^3$, (A13), $X_0/b=2|\mathcal L|M^4(S+1)(2M^2)^S$ and $p\le X^{10}$. The initial test count and all input integers before the word construction fit $2^V$. This includes the scale and shift indices, since the integers in (A10) have logarithms below $R^{20}$. The list length for (Y6) is at most $10p^2$ times its preliminary circle size.
* The enlarged tag count $M_f=2^{R_{\rm en}+1}M$ and $2^{R_{\rm en}+1}$ are below $E_2(2V)$. With $P=4096(S+1)$ and $t_0'=(R_{\rm en}+2)r_*+2$ we have $t_0'\log P\le 2^{2V}$, hence $P^{t_0'}\le E_2(2V)$.

### 6.2. One layer

Use the layer count in §5.2 of the compass proof with entry $Z_0=E_2(4V)$ and $Y_0=Z_0^{P^{t_0'}}$. To see that the same polynomial update applies, the counts $P_*,G_*,N_*$ in (A11) have already been charged on entry, as has the enlarged ratio $X_0/b$. Thus at a stage with current bound $z$ the number of selected line targets in (D3) is at most $z^{20}$. The word support, enlarged generator count, next width and sparse smoothing count are bounded respectively by $z^{22},z^{34},z^{140(S+1)},z^{210(S+1)}$ by (D7). For the reference update (D11) use only the sparse smoothing shifts. The actual size of $\mathcal L$ enters through $X_0$ and the entry budget. No new multiplier appears in the update. The time to search the finite sets in (A3) or (D2) is not part of a register program.

The per-recipe cost in place of (K18) is bounded by $W_0$ from (A11), including the gates creating the winning length. Directions and reference lists use field operations, integer choices and square roots. A scale in (A10) needs at most $100(R+1)$ such operations with the indicated integer literals. An entry of $X_{\rm old}/\gamma$ has modulus at most $4M^{S+3}R^6K^R/c\le H_*/c$ by the determinant bound and (A13). Indeed the normalised references have modulus at most $2/c$ in (Y6). Thus a floor before taking a fractional part has magnitude at most $2+QX_0H_*/c$, covered by the same literal budget. Thus the actual words and their operation counts still fit $2^{Y_0^{10}}$, as in the first layer of (K20).

In fact $\log Y_0\le 2^{4V} E_2(2V)\le E_2(4V)$, so $Y_0\le E_3(4V)$ and $2^{Y_0^{10}}\le E_4(5V)$. As in §6 of the slice proof this is the **only** layer. Forming (Y13) and building the integer literals from 0 and 1 cost at most $E_4(5V)^{500}\le E_4(6V)<I$ instructions per coordinate. The preliminary circle count is included in these bounds. Equations (Y7)–(Y14) are unchanged. This proves (A2). Equation (K12) and §6 of the compass proof give the degree, height and endpoint bounds since $I^6\le E_4(Z)$.

The argument uses only finite counts and congruences in addition to the arithmetic of the preceding proofs. In particular the number of powers in (A4) is a variable of the finite induction. The choice of tuples and scales does not introduce another level of set existence. This gives the same uniform $\mathsf{ACA}_0$ interpretation.

## 7. Replaying a certificate

Pass `--powers` to the [compass program](../scripts/hn_compass.py) or to the [near-unit program](../scripts/hn_near.py). It selects (A1)–(A2), including the dyadic levels (Y2). The cutoff is symbolic. To test a given instruction count, apply four ceiling logarithms to the count, stopping if it drops to one, then compare with $X^{2^{22}}-1$ by repeated squaring with early stopping.

```console
cd research/hn-compass
python3 ../../scripts/hn_compass.py ../hn-radial/sphere3.json --powers --replay sphere3-powers.json
python3 ../../scripts/hn_compass.py ../hn-radial/spatial4.json --powers --program three-levels.json --test-nodes 1000 --replay spatial4-powers.json
python3 ../../scripts/test_hn_powers.py -v
```

The [first output](hn-compass/sphere3-powers.json) excludes six colours with $X=68728$ and $p=2^{41}$. The [second output](hn-compass/spatial4-powers.json) includes a nine-point induced subgraph excluding four colours. The [tests](../scripts/test_hn_powers.py) check the congruence counts on small primes, the signed polynomial identity at degrees 1 through 10 with several determinant products, the exponents in (A4) and the saved specifications. No execution expands the full graph.
