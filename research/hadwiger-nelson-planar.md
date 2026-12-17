# Finite planar rotations for a list of character tests

This appendix to the [quantitative transfer theorem](hadwiger-nelson-quantitative.md) proves the planar input used in every dimension. Its source is Benjamin Przybocki, *A finite construction of a six-chromatic unit-distance graph*, Appendix A, especially A.1, A.6–A.12, A.16–A.18 and D.1.2 (November 2026 manuscript). We give the argument here because the order of the quantifiers in the transfer problem is essential. We use full rotation boxes, a single root starting at cube order one, four Gaussian windows for the cube directions and redundant line tests. These choices trade size for simpler accounting. We do not use the geometric five-colour argument.

Write $e(s)=\exp(2\pi i s)$ and $\|s\|_{\mathbb T}=\operatorname{dist}(s,\mathbb Z)$. Identify the algebraic plane with $E[i]$ where $E=\mathbb R_{\rm alg}$. A character is a homomorphism of additive groups to the unit circle. A frequency on the plane is an ordinary real linear form $\xi$, with norm the Euclidean dual norm. Errors in phases are measured in turns, and errors in complex values in absolute value.

## P1. Statement and order of construction

**Planar lemma.** Fix $0<\eta<1$ rational. There is an explicit integer $H_*(\eta)$ with the following property. Given a nonempty finite list $D$ of nonzero algebraic plane vectors of lengths at least $c>0$, construct a uniform multiset of algebraic rotations $U_b$. For every character $\chi$ there is a finite nonnegative combination of ordinary characters of total weight at most one, allowing the empty sum, satisfying

$$
\left|\mathbb E_b\chi(U_b z)-\sum_l p_l e(\xi_l z)\right|\le\eta
\quad(z\in D),\qquad \|\xi_l\|\le H_*(\eta)/c.
\tag{P1}
$$

The weights and frequencies are common to all entries of $D$. Only the lower length bound enters the frequency cap. The count of words is bounded in terms of $\eta,|D|$ alone. A character on the algebraic numbers occurring in the construction suffices, after extending it to their rational linear span as explained in the main proof.

Here is the structure of the proof.

1. For one initial vector $z_*$ divide all references by $z_*$ and replace the character by $z\mapsto\chi(z_*z)$. The initial test is now at $1$. We build one rotation box on which a coefficient of modulus at least $a$ forces appreciable mass of characters close to a bounded frequency on **all** references.
2. The arithmetic in P2 requires only fixed depth to reach every requested short real length. P3 chooses a finite probability on such lengths. If phases outside a bounded ordinary band predominate, its average on certain character products is small.
3. P4–P7 produce one component of the box on which the initial coefficient forces those very products to have a large average. The weight of the component will never occur in a required lower bound.
4. P8 passes from mass in a band to (P1). P9 gives the recurrences for finite descriptions. All parameters of the arithmetic and the frequency cap precede the list of tests.

## P2. Uniform arithmetic on lengths

Put $a=\eta/4$, $\delta=\eta/64$, $a_0=a^2/16$, $\theta=a_0^2/4$ and $J_0=\lceil4/a_0^2\rceil+2$. The following finite recipe uses two gates on nonnegative lengths, $|x-y|$ and $\sqrt{xy}$. We give the geometric construction first. Its evaluation on positive character averages is in P7.

**A list of directions.** With $1\le l\le4J_0+1$ use the directions

$$
u_l=\frac{1+i(l+\sqrt2)}{1-i(l+\sqrt2)}.
$$

In the rational basis $1,\sqrt2,i,i\sqrt2$, the four numerators over $l^4-2l^2+9$ are $-l^4+4l^2-3,-4l,2l(l^2-1),6-2l^2$. Their degrees are distinct. A nonzero rational linear functional vanishes on at most four columns. Any five therefore contain a basis. Use the following constants.

$$
B=10(4J_0+2)^4,\quad D_0=(24B^4)!,\quad c_0=1/(100B^4),
\qquad g=\left\lceil\log_2(32D_0/c_0)\right\rceil ,
$$

$$
\gamma=D_0(\sqrt2-1)^g,\quad \lambda=2\gamma,\quad
B_1=100 B^4 D_0 3^g,\quad w=4^{-g}/100 .
\tag{P2}
$$

The logarithm denotes an integer comparison of powers. In every basis drawn from the columns, Cramer's rule after clearing column denominators gives denominators dividing $D_0$ and coefficients of magnitude at most $6B^4$ for the four coordinate units. Indeed the determinant of the integer numerator matrix has magnitude at most $24B^4$, and its cofactors have magnitude at most $6B^3$. Applying the expressions for $1,i$ to a unit $v$ gives $\max_l|\operatorname{Im}(u_l v)|\ge c_0$ on the chosen basis. Both $\gamma$ and $i\gamma$ have integer expressions of absolute coefficient sum at most $B_1$ on that basis, by the binomial expansion. We have $4^{-g}<\gamma$ and $4\gamma<c_0$.

Fix an arbitrary finite list of algebraic target lengths $w<t<3w$. Put $m=\operatorname{lcm}(1,\ldots,J_0)$ and let $N_0$ be the least power of two at least $2m$. For each $t$ choose one algebraic $m$-th root $b$ of

$$
v=(t/\lambda)^{N_0}+i\sqrt{1-(t/\lambda)^{2N_0}} .
$$

Form the union $P$ of the directions $u_l b^k$ for $0\le k\le J_0$ and all the targets. We will be given centres $q_1,\ldots,q_j\in P$, $j\le J_0$, assigning each $p\in P$ to some $q$ so the length $2|\operatorname{Im}(p/q)|$ is available. This is exactly the distance $|p^2-q^2|$. P7 proves the existence of the assignment using a Gram matrix.

**Coordinates from the assignment.** At each $k$, at least five columns have the same assigned centre $q$. Choose a basis among them. With $z=b^k/q$ the available lengths include all four $p_l=2|\operatorname{Im}(u_l z)|$ on the basis. Their maximum $p$ is at least $2c_0>4\lambda$. The integer expressions above supply the two signed sums whose absolute values are $\lambda|\operatorname{Re}z|,\lambda|\operatorname{Im}z|$. To produce these by the gates, fix the sign of the whole sum so it is nonnegative, using the actual algebraic data. Add signed summands modulo $p$, always returning a residue in $[0,p)$. A negative summand $-y$ is replaced by $p-y$. To add $x,y$, compute $d=|(p-x)-y|$ and use $p-d$ if $x+y<p$, or $d$ otherwise. The result equals the desired absolute sum since that sum is below $p$. Zero is $|p-p|$. All branching decisions use algebraic comparisons.

Two indices $k<l$ have the same chosen centre. Their quotient is $b^{l-k}$ and raising it to $m/(l-k)$ gives $v$. Thus $v$ is a product of $2m/(l-k)$ unit factors with both scaled absolute coordinates available. Conjugates need the same absolute coordinates. Pad to $N_0$ using inverse pairs. Use any of the high caps $p>4\lambda$ in the following calculation.

**Rooted products.** Ordinary addition below $p$ takes three differences. For powers of two $d$ and $0\le x,y\le\lambda$, the lengths $|x^d\pm y^d|^{1/d}$ can be computed with the gates. At $d=1$ this was just proved. For larger $d$ factor $X^d\pm Y^d$ using roots of unity. A conjugate pair $\zeta,\bar\zeta$ gives a square root of a quadratic factor by taking the geometric mean of $x+y+C$ and $x+y-C$, where

$$
C=\sqrt{((2+2\operatorname{Re}\zeta)x)y}.
$$

Here $C\le x+y$. For the real factors use $\sqrt{(x+y)|x-y|}$. Average the $d/2$ square roots by a balanced tree of geometric means. To obtain the scaled coefficient use

$$
|2\operatorname{Re}\zeta|x=\sqrt{((2+2\operatorname{Re}\zeta^2)x)x},
$$

recursing to $\pm1$ and choosing the known sign when adding or subtracting from $2x$. Intermediate lengths are at most $4\lambda$. For two product-tree children with coordinates stored as $\lambda|\operatorname{Re}z|^{1/h}$ and $\lambda|\operatorname{Im}z|^{1/h}$, geometric means give the paired products with exponent $1/(2h)$. The preceding recipe at $d=2h$ and the signs of the actual products give both stored coordinates of the parent. At the root the first coordinate is $t$.

A generous bound on the number of gates of a single recipe and the largest order used is

$$
G=100(J_0+1)(B_1+1)+10^4 N_0^4,\qquad S=1+2G.
$$

Indeed each of the two residue calculations at each power uses at most $4B_1+2$ differences. Per product node and coordinate there are at most $N_0$ factors, each requiring at most $40(1+\log_2 N_0)$ gates including its share of the balanced mean and the initial coordinate products. There are fewer than $N_0$ nodes. List all finite alternatives ahead of time. It suffices to enumerate a centre in $P$ and a basis from the columns at each power with at most $J_0$ different chosen centres, then choose any repeated pair. Each such recipe is of the stated length regardless of the number of other recipes.

**Margins.** Define rational numbers by

$$
d_0=\theta,\qquad b_j=4^{-S}d_j^{\,2\cdot32^S},
\qquad d_{j+1}=(b_j/32)^8\quad(0\le j<G).
$$

Set $\rho=d_G$, $q=\rho\,2^{-S-30}$ and $h=q^2$. These choices depend on $\eta$ alone. Smaller errors are harmless. Two cube orders will be used per gate, retaining earlier values, and shorter recipes are padded by retention.

## P3. A short real test and the independent cyclic coordinate

Choose the odd order $M$, the one-dimensional cutoff $H_0$ and the promised planar cap by

$$
M=2\lceil 512(S+2)/\rho\rceil+1,\qquad
H_0=\lceil4096/(\rho w^2)\rceil,\qquad
H_*=8 M^3(H_0+1)(2M)^S.
\tag{P3}
$$

All are fixed before the reference list. Let $\mathcal U$ be the group of $M$-th roots of unity. Write $B'$ for a finite list of plane references in the normalised coordinates of P1. The ordinary band consists of the characters with a linear form of norm at most $H_*$ agreeing to strictly less than $\delta$ turns on $B'$.

For distinct $u,v\in\mathcal U$ put $\alpha=v/(v-u)$, $\beta=-u/(v-u)$. They have moduli at most $M$ and satisfy

$$
\alpha(1-ru)+\beta(1-rv)=1\qquad(r\in\mathbb C).
\tag{P4}
$$

First enlarge $B'$ to $B^+=\bigcup_{u\in\mathcal U}u B'$. Include all descendants of $B^+$ down to depth $S$, multiplying at each step by any such $\alpha$ or $\beta$. The enlargement will let us suppress the root tag in P7 without losing the band test. For each descendant $z$ including the originals and each ordered triple of distinct $u_0,u_1,u_2\in\mathcal U$, solve over the reals

$$
z=(u_1-u_0)x+(u_2-u_0)y .
$$

Put $x,y$ on a redundant real list $X$. The determinant has magnitude $|u_1-u_0||u_2-u_0||u_1-u_2|/2\ge M^{-3}$ by the area formula for an inscribed triangle. All these numbers are algebraic. No independence or integral basis of $X$ is needed.

**Line test.** Set $\delta'=\delta\,2^{-S-4}$, $Q=\lceil1024(2H_0+1)/(\rho\delta')\rceil$, $L=\lceil 4/w\rceil$. Choose independent uniform integers $0\le n_x<Q$, one per entry of $X$, and $0\le j<L$. Form

$$
y_0=j/L+\sum_x n_x x,\qquad t=\{y_0\},\qquad
K(t)=\max(0,1-|t-2w|/w).
$$

Reweight by $K(t)$ and normalise. The normaliser is at least $w/4$, since for fixed $n_x$ an interval of length $w$ centred at $2w$ contains at least $Lw-1$ grid points with $K\ge1/2$. Call the resulting finite probability $\tau$ and keep only positive weights. Its targets lie in the interval required in P2.

If an additive line character $\psi$ has no $\lambda_0$ with $|\lambda_0|\le H_0+1$ agreeing to strictly less than $\delta'$ turns on $X$, then

$$
|\mathbb E_{t\sim\tau}\psi(t)|<\rho/32.
\tag{P5}
$$

Indeed choose $\theta_0\in[-1/2,1/2]$ with $\psi(1)=e(\theta_0)$. Before normalising, expand the periodic function $K(t)e(\theta_0 t)$ in Fourier series, multiplying by $\psi(y_0)e(-\theta_0 y_0)$. The coefficient at $l$ is $w e(2w(\theta_0-l))$ times the square of $\sin(\pi w(\theta_0-l))/(\pi w(\theta_0-l))$ with the continuous value at zero. This follows by convolving two intervals. Its magnitude is at most $w$, with tail sum at $|l|>H_0$ at most $8/(wH_0)$. Absolute convergence and the elementary Fejér mean identity justify the expansion. For $|l|\le H_0$ some independent geometric sum has normalised magnitude at most $1/(2Q\delta')$, since the tested frequency is $\theta_0-l$. Division by $w/4$ proves (P5). The small rational grid for $j$ avoids any condition on the arithmetic of the other real generators.

**Spreading by the cyclic coordinate.** Suppose $\chi$ is outside the band on $B^+$. For any $0\le s\le S$, fix arbitrary algebraic unit multipliers $r_1,\dots,r_s$. Choose independent uniform $u_0,\ldots,u_s\in\mathcal U$. Except with probability at most $(s+2)/M$, the line character

$$
t\longmapsto \chi\left(u_0\prod_{i=1}^s(1-r_i u_i)t\right)
\tag{P6}
$$

satisfies the hypothesis of (P5). To prove it, freeze the later tags. Three successful values of $u_0$ in the line approximation give three real frequencies in the interval of radius $H_0+1$. Prescribe the differences of the last two with the first as the values on the two chords from the first root. This gives a linear form of norm at most $8 M^3(H_0+1)$. The representation of every descendant by two real coordinates on $X$ shows that the character with just the product of $s$ factors agrees with that form on **all** descendants within $4\delta'$ turns.

Next, if two choices $u,v$ for one product factor admit such forms, compose them with multiplication by $\alpha$ and $\beta$ respectively and add. By (P4) this removes the factor at the cost of one descendant level, doubling the error and multiplying the cap by at most $2M$. Continue. Formally the success probability before the first removal is bounded by $2/M$ plus that for the plane condition after removing $u_0$. At each later step it is bounded by $1/M$ plus the probability of the shortened condition. The final condition implies membership in the band, which was excluded. The multipliers $\alpha,\beta$ act on the queried vectors. Including descendants in the list makes this possible even when a chord has no integral inverse. We never multiply a phase modulo one by these coefficients. The estimates use a fresh independent root at each step, including the root $u_0$.

## P4. Three finite averaging operators

We give the estimates on an odd cyclic word box $(\mathbb Z/P_0\mathbb Z)^m$ times an independent cyclic tag of order $M$. All actions are on finite probability spaces and preserve their probability. Write $U_v F(x)=F(x+v)$, with the action understood, and use $\langle F,G\rangle=\mathbb E\bar F G$. An average of shifts is identified with its probability when convenient. Its operator inequalities can be checked on the finite Fourier characters of the word box, including for an action with a kernel.

Let $g_A$ be the pushforward from $\mathbb Z^m$ of the product probability proportional to $\exp(-\pi |v|^2/A)$, tensored with an independent uniform tag. Take integer $A\ge64(m+1)$. Use the main probability $K=g_A$, its pushforward $D_2=[2]_*g_A$ under doubling, and the cube probability

$$
J=(g_A+g_{2A}+[2]_*g_A+[2]_*g_{2A})/4 .
$$

The uniform tag survives doubling. All three are symmetric positive operators bounded by the identity. Write $s(k)=\sum_i\|k_i/P_0\|_{\mathbb T}^2$ on the ordinary coordinates. On a trivial tag frequency,

$$
 e^{-\pi A s(k)}\le \widehat g_A(k)\le e^{-\pi A s(k)/2}.
\tag{P7}
$$

For completeness, periodise the one-variable Gaussian. Its Fourier coefficients are $\sqrt A\,e^{-\pi A l^2}$ by the Gaussian integral (or differentiate the transform and integrate by parts). The same calculation with a linear phase gives the multiplier at distance $y$ from an integer as $e^{-\pi A y^2}$ times

$$
\frac{1+2\sum_{l\ge1}e^{-\pi A l^2}\cosh(2\pi A l y)}
     {1+2\sum_{l\ge1}e^{-\pi A l^2}} .
$$

The ratio is at least one. For $1/4\le y\le1/2$ it is at most $4\le e^{\pi A y^2/2}$. For $0\le y\le1/4$ its excess over one is at most $12\pi^2 A^2 y^2 e^{-\pi A/2}$, using $\cosh z-1\le z^2 e^{|z|}/2$ and $\sum_{l\ge1}l^2 e^{-\pi A l(l-1/2)}\le3e^{-\pi A/2}$. This proves (P7) by multiplication. All series here have geometric tail bounds. For example the last sum is bounded by the twice differentiated geometric sum at $e^{-\pi A/2}$. Nontrivial tag frequencies have multiplier zero.

We use two consequences.

**Diagonal comparison.** With $j(k)=\widehat J(k)$ one has

$$
 j(k+l)\ \ge\ \tfrac14 j(k)^{32}j(l)^{32}.
\tag{P8}
$$

For trivial tags, $j(k)\le e^{-\pi A s(2k)/8}$ because $s(2k)\le4s(k)$, whereas $j(k+l)\ge e^{-\pi A s(2k+2l)}/4$. Use the triangle inequality squared. When one tag frequency is nontrivial the right side is zero. This proof allows the slightly smaller exponent 16 as well.

**Overlap comparison.** For $v,w'$ independent with law $K$, set $r=v-w'$, let $p(r)$ be its law and let $\nu_r$ be the conditional law of $w'$. For $b\in\{\pm1,\pm2\}$,

$$
 [b]_*p\le8J\quad\text{pointwise},\qquad
 |\widehat{\nu_r}(bk)|^2\le 8 j(k)^{1/2}.
\tag{P9}
$$

Indeed for the unwrapped ordinary coordinates, completing the square gives a factor $\exp(-\pi |r|^2/(2A))$ times a shifted Gaussian of scale $A/2$. The normalising sum at scale $t\ge A/2$ and arbitrary centre is between $\sqrt t(1\pm3e^{-\pi t})$ per coordinate by the same periodisation. The ratios from all coordinates, including the normalisation of the convolution, are bounded by $((1+3e^{-\pi A/2})/(1-3e^{-\pi A/2}))^{2m}<2$. Summing over lifts gives $p\le2g_{2A}$. For each lifted difference the shifted multiplier in modulus is bounded by twice the unshifted bound, by taking absolute values in the Gaussian Fourier series before dividing by its shifted normaliser. Wrapping gives a probability mixture of these conditionals. Thus the square is at most $4e^{-\pi A s(bk)/2}\le8j(k)^{1/2}$, using the appropriate $g_A$ or doubled term. The conditional tag is independent uniform, and $b$ acts invertibly on it.

## P5. Positive cubes with one root

Let $C$ be a cell of mass $\alpha>0$ in a stationary space $X_0$. Write $\mu_C$ for the conditional probability. For independent directions $u=(u_1,\ldots,u_s)$ of law $J$, write

$$
G_{z,u}(x)=\prod_{\omega\in\{0,1\}^s}
 \mathcal C^{|\omega|} f_z(x+\omega\cdot u),\qquad
 A_u(x)=\prod_\omega 1_C(x+\omega\cdot u),
$$

where $\mathcal C$ is conjugation and $f_z(x)=\chi_x(z)$ for a character at each root. Put $F_{z,u}=A_uG_{z,u}$, and

$$
 M_s(z)=\alpha^{-1}\mathbb E_{x,u} F_{z,u}(x)
       =\mathbb E_{u}\mathbb E_{\mu_C} F_{z,u}\qquad(s\ge1).
\tag{P10}
$$

In particular $0\le M_s(z)\le1$. For the lower inequality fix all but one direction. The last average is a positive quadratic form in the face of the function $1_C f_z$. As a function of $z$, (P10) is a positive combination of characters, hence positive definite and even since its values are real. Its value at zero is at most one. At order zero the masked character average could be complex. Beginning at order one gives both positivity properties with a single stationary root.

Write $\mathcal Q_s(F)$ for the unnormalised cube of a function $F$ with directions $J$, so $\mathcal Q_s(1_C f_z)=\alpha M_s(z)$. The following two inequalities hold on **the original stationary space**.

* If $|F|\le1$ is supported on $C$, then

$$
 \alpha^{-1}\langle F,JF\rangle
 \ge \left(|\mathbb E_{\mu_C} F|-\mathbb E_{v\sim J}\mu_C(x+v\notin C)\right)_+^2.
\tag{P11}
$$

Indeed compare $\langle J1_C,F\rangle$ with $\langle1_C,F\rangle$, and apply Cauchy–Schwarz for $J$ using $\langle1_C,J1_C\rangle\le\alpha$. Applying (P11) to old masked faces and Jensen gives $M_{s+1}(z)\ge (M_s(z)-d)_+^2$, with $d$ the displayed exit probability. It also starts $M_1$ from $|\mathbb E_{\mu_C} f_z|$.

* For any $A,B$ put $m_z(u)=\mathbb E_{\mu_C}F_{z,u}$. Then

$$
 \mathbb E_u m_A(u)\overline{m_B(u)}
 \ \ge\ 4^{-s}\big(M_s(A)M_s(B)\big)^{32^s}.
\tag{P12}
$$

The left side is the cube on two independent roots with **common** directions of $(1_C f_A)\otimes\overline{(1_C f_B)}$, divided by $\alpha^2$. By (P8) the diagonal operator dominates $(J^{32}\otimes J^{32})/4$. Replace one direction at a time. Every replacement is in a quadratic form and all other direction probabilities are nonnegative. This leaves the product of the two independent cubes with directions $J^{32}$. For each face $F$ of a masked function, $\|F\|_2^2\le\alpha$. Spectral Jensen gives $\langle F,J^{32}F\rangle/\alpha\ge(\langle F,JF\rangle/\alpha)^{32}$ by adding any missing mass at eigenvalue zero. Apply Jensen over the other directions and repeat. This proves (P12), with the real inequality interpreted via the diagonal cube.

We next bound a three-term expression for functions $|F_i|\le1$ on a stationary space, with $F_j$ supported on $C$ for a selected $j$. The same bound holds if the space carries extra variables fixed by the action, and $C$ is pulled back from the original space. For the other indices $b,c'$ in $\{0,1,2\}$ set

$$
 I=\mathbb E_{v\sim K}\mathbb E_{\mu_C}
       F_0(x) F_1(x+v) F_2(x+2v),\qquad
 d_l=\mathbb E_{v\sim K}\|(\mathrm{shift}_{lv})_*\mu_C-\mu_C\|_1 .
$$

The estimate we need is

$$
 |I|\le 4\big(\mathcal Q_2(F_j)/\alpha\big)^{1/8}
              +d_b+\sqrt{d_{c'-b}} .
\tag{P13}
$$

Shift the root by $bv$ at cost $d_b$. Cauchy–Schwarz removes $F_b$ and squares the other average, with $v=w'+r$ as in (P9). Put $f_r=(U_{(j-b)r}F_j)\bar F_j$, $g_r=(U_{(c'-b)r}F_{c'})\bar F_{c'}$. The two functions now occur at shifts $(j-b)w'$ and $(c'-b)w'$. Shifting by the latter costs $d_{c'-b}$ in the squared bound since the marginal of $w'$ is $K$. Cauchy–Schwarz removes $g_r$ and gives

$$
 (|I|-d_b)_+^2\le d_{c'-b}+
 \left(\mathbb E_{r\sim p}\|\mathbb E_{w'\sim\nu_r}U_{(j-c')w'}f_r\|_{L^2(\mu_C)}^2\right)^{1/2}.
$$

Drop the root restriction inside the norm, retaining the divisor $\alpha$. By (P9) and spectral Cauchy–Schwarz the average inside the parentheses is at most

$$
 8\,\mathbb E_r\,\langle f_r,J^{1/2}f_r\rangle/\alpha
 \le8\left(\mathbb E_r\,\langle f_r,Jf_r\rangle/\alpha\right)^{1/2}
 \le8\left(8\mathcal Q_2(F_j)/\alpha\right)^{1/2}.
$$

Here $\|f_r\|_2^2\le\alpha$, and the last step uses the pointwise comparison of the $(j-b)r$ distribution with $8J$ on a nonnegative quadratic form. Taking roots proves (P13). In particular no inverse power of the number of cells enters this estimate.

## P6. One box and one cell for all comparisons

Here and below a box can be accompanied by any finite auxiliary probability space. Its law must be uniform in the box coordinates, independently of the auxiliary variable. The character at $(x,y)$ is a seed depending on $y$ evaluated after the physical rotation of the box representative $x$. Thus at a word shift $v$ with physical multiplier $r(v)$ we have

$$
 f_z(x+v,y)= f_{r(v)z}(x,y)
\tag{P14}
$$

whenever the ordinary coordinates do not wrap. The tag action is always exact. We will prove that

$$
 \Pr(\text{ordinary band on }B')\le a\rho/512
 \quad\Longrightarrow\quad |\mathbb E f_1|<a .
\tag{P15}
$$

The box depends only on $B'$ and the declared parameters. In particular it is the same for all seeds and all auxiliary probabilities.

### P6.1. Declared comparisons and widths

Prepare the targets of P3 and all recipes of P2. Include all comparisons of $p^2$ to $1$ and of $p^2-p'^2$ to its positive length, for $p,p'\in P$. A comparison between two nonzero vectors of the same length means introducing their unit quotient to rotate the first to the second. Zero compared with zero needs no word. Include the ordered inputs $(A,B)$ of every gate, including the intervening calculations in P2. Take as mixing tests the list $Z$ of second inputs $B$ and $1$. With repetitions allowed put

$$
 N=(S+1)|Z|,\quad v_*=\frac{a h^2}{2^{24}N(S+1)^2},
 \qquad R=\lceil1/v_*\rceil.
\tag{P16}
$$

Widths and shifts are constructed for $R$ successive comparisons of scales. Start with one ordinary generator equal to $1$ and width $A_1=128$. At scale $i$ let $m_i$ be the number of generators, including repetitions, and $A_i\ge64(m_i+1)$. Use the operators of P4 in these coordinates. A word means an integer vector in these generators together with a tag. In the following instructions take $A=A_i$, $m=m_i$ and set

$$
 W=\lceil 100(m+1)A/v_*\rceil,\qquad
 U=M(4W+1)^m .
$$

Capture main words of sup norm at most $W$ and cube words of sup norm at most $2W$, with every tag. Use centred representatives in the scale's cyclic coordinates, before the map by powers of two below, to define the physical multiplier on every word. By (P19) these agree with all captured integer words. Integer lifts outside the box are used only to bound the omitted mass, with no need for characters evaluated at those lifts. Each omitted probability is at most $v_*$. Indeed the one-coordinate first absolute moment at scale $t\ge1$ is at most $4t$, by bounding $\sum_{l\ge1}l e^{-\pi l^2/t}$ by $\int_0^\infty (x+1)e^{-\pi x^2/t}dx$ and using normaliser at least one. Apply Markov at $t\le2A$, and double the captured interval when doubling the word.

Enlarge the generator list now, after these captures. Add fresh generators for all the fixed comparisons. For each ordered gate $(A',B')$ and captured main multiplier $u$, add the quotient $Q(u)/P(u)$ when defined, where in this display $A',B'$ are lengths,

$$
 P(u)=A'-B'u^2,\qquad
 Q(u)=-\sqrt{A'B'}+(A'-B')u+\sqrt{A'B'}u^2.
\tag{P17}
$$

The squared moduli are both $(A'-B')^2+4A'B'(\operatorname{Im}u)^2$. If they vanish use the identity. Let $m'$ be the enlarged count. On the enlarged list let $H_i$ be a Gaussian average of width $T$ with a uniform tag, and set $T_i=H_i D_{2,i}$. Use

$$
 L_*=N U^S,\qquad L_{\rm word}=10(S+2)(m'+1)(W+1),\qquad
 \xi=v_*^2/(32 L_*),
$$

$$
 T=\left\lceil 64(m'+1)+(8 L_{\rm word}/\xi)^2\right\rceil .
\tag{P18}
$$

Thus translating $H_i$ by any word of ordinary $\ell^1$ norm at most $L_{\rm word}$ changes its probability by at most $\xi$ in sum norm. In one coordinate the unit change has sum norm twice the peak, at most $4/\sqrt T$ by unimodality and periodisation. Use telescoping, products and pushforward. Tag shifts have cost zero.

Use one algebraic square root of each enlarged generator at the next scale and take

$$
 m_{i+1}=m',\qquad A_{i+1}=2(T+4A).
$$

After $R$ steps, use the last list as physical generators of one uniform box, each ordinary exponent in the centred representatives modulo the same odd integer $P_0$. A scale $i$ shift is represented on the appropriate coordinates by multiplication by $2^{R+1-i}$, using the tag without rescaling. This gives its declared physical rotation if no wrap occurs. Put

$$
 L_{\max}=2^{R+1}\max_i L_{\rm word}(i),\qquad
 P_0=2\left\lceil 8(m_{R+1}+1)(L_{\max}+1)/v_*\right\rceil+1 .
\tag{P19}
$$

The set of roots within $L_{\max}$ of any ordinary endpoint has probability at most $v_*$. Off this set there is no wrap in any requested sum of at most $S$ captured cube words, a main word or its double and one comparison generator. This includes all partial sums, all old corners and the same sums with either sign. No estimate multiplied by the number of queries is needed.

### P6.2. The energy drop

The operators on this common box commute and satisfy

$$
 J_{i+1}\le J_i,\qquad
 D_{2,i+1}\le T_i\le D_{2,i}
\tag{P20}
$$

in positive operator order. Indeed at a frequency in the next coordinates write $s_{\rm all}$ for the sum of squared distances on the enlarged list and $s_{\rm old}$ for the old part. The next doubled multiplier is at most $\exp(-\pi A_{i+1}s_{\rm all}(2k)/2)$, while $T_i$ has multiplier at least

$$
 \exp(-\pi T s_{\rm all}(2k)-\pi A s_{\rm old}(4k)).
$$

Use $s_{\rm old}(4k)\le4s_{\rm all}(2k)$. The same comparison without smoothing orders each undoubled or doubled constituent of $J$, for scales $A$ and $2A$. On nontrivial tag modes all these multipliers vanish.

For each $z\in Z$ and $0\le s\le S$ average $\langle G_{z,u},D_{2,i}G_{z,u}\rangle$ over $s$ old directions of law $J_i$ (the order zero face is $f_z$). Give the $N$ results equal weight. This energy lies in $[0,1]$ and decreases by (P20), since one can replace any one direction inside a quadratic form with the other directions fixed. For some $1\le i\le R$ the decrease is at most $1/R$. At this scale,

$$
 \frac1N\sum_{z,s}\mathbb E_u
       \|D_{2,i}G_{z,u}-T_iG_{z,u}\|_2^2\le v_* .
\tag{P21}
$$

In fact $(D_{2,i}-T_i)^2\le D_{2,i}-D_{2,i+1}$. Replace the old directions only after this last operator comparison. This is why the number of future captured faces is absent from (P16).

### P6.3. Quantising faces and selecting a cell

At the chosen scale consider $T_i G_{z,u}$ for all captured tuples, including tag choices. There are at most $L_*$ complex functions, all invariant under the tag and changing by at most $\xi$ under every shift of length at most $L_{\rm word}$. Bin their real and imaginary parts with width $v_*$, using offsets uniformly spaced over one bin with at least $\lceil32L_*/v_*\rceil$ choices. Some offsets make the set of roots within $\xi$ of any bin boundary have mass at most $v_*$. Indeed the union bound averaged over offsets is at most $4L_*(\xi/v_*+v_*/(32L_*))$. Outside that one set the partition $Y$ is unchanged by each requested shift. Every cell is exactly invariant under the tag.

Write $\Pi$ for conditional averaging over $Y$. For any $|G|\le1$,

$$
 \|\Pi(G-D_{2,i}G)\|_2^2\le 8v_* .
$$

For a captured doubled word the total probability leaving cells is at most $v_*$, and the sum of incoming and outgoing masses bounds the $L^1$ discrepancy of the projections. Omitted words add at most $2v_*$ to that discrepancy. Use the sup norm bound two. Also $\|(1-\Pi)T_i G_{z,u}\|_2\le\sqrt2\,v_*$ for captured tuples. Orthogonal projection and (P21) therefore give

$$
 \frac1N\sum_{z,s}\mathbb E_u 1_{\rm captured}
     \|D_{2,i}G_{z,u}-\Pi G_{z,u}\|_2^2\le64v_* .
\tag{P22}
$$

Here the squared norm of a sum is controlled, for example, by using $(1-\Pi)(D_{2,i}-T_i)G$, $(1-\Pi)T_iG$ and $\Pi(D_{2,i}-1)G$.

Suppose (P15) fails. After rotating the scalar mean, cells with $|\mathbb E_{\mu_C}f_1|\ge a/2$ have mass at least $a/2$. Discard cells with conditional band mass above $\rho/32$, losing at most $a/16$. Discard cells with boundary or wrap fraction above $h$, losing at most $2v_*/h$. Finally discard cells with conditional average in (P22) above $h^2/(4N)$, losing at most $256Nv_*/h^2$. By (P16) a cell $C$ survives. Its mass $\alpha$ may be arbitrarily small. Omitting the scale subscript, its properties are

$$
 \mathbb E_u\|D_2 G_{z,u}-\mathbb E_{\mu_C}G_{z,u}\|_{L^2(\mu_C)}
       \le h/2+2Sv_*\le h
       \quad(z\in Z,\ 0\le s\le S).
\tag{P23}
$$

Every requested shift costs at most $2h$ in sum norm on $\mu_C$, since incoming and outgoing probabilities agree before conditioning. In particular the exit probability in (P11) is at most $2h$ and $d_l\le4h$ in (P13) for $|l|\le 2$. The conditional wrap fraction is at most $h$ simultaneously for all the declared words.

## P7. Arithmetic on the selected cell and the contradiction

All estimates here use the same $C$, box and direction law. We record the error accounting to avoid dependence on $\alpha$. For $s\le S$,

$$
 \mathbb E_{u,x\sim\mu_C}(1-A_u(x))\le h+Sv_*\le 2h .
\tag{P24}
$$

The notation means that the root has law $\mu_C$ and the directions are independent with law $J$. On a captured tuple all corners remain in $C$ off the common boundary. Thus $M_s(z)$ differs by at most $2h$ from the unmasked mean of $G_{z,u}$ under the same law. If a declared rotation sends $z$ to $z'$, the unmasked means differ by at most $2h+2(h+Sv_*)$ by shifting the root and using (P14) at all corners. Consequently

$$
 |M_s(z)-M_s(z')|\le 12h .
\tag{P25}
$$

The bound also holds for the comparison (P17) separately for every captured main word. The event imposing (P14) is common to all corners, so there is no loss from separately conditioning on individual vertices.

By (P11), $M_1(1)\ge(a/2-2h)^2$. Therefore $M_1(p^2)\ge a_0$ for $p\in P$. Greedily select a direction as a centre while its difference in squared directions from every previous centre has $M_1$-value below $a_0^2/2$. For $j$ selected directions, the positive definite kernel gives

$$
 (j a_0)^2
 \le M_1(0)\sum_{l,r\le j}M_1(p_l^2-p_r^2)
 \le j+j(j-1)a_0^2/2 .
$$

There are at most $J_0$ centres. Every direction is assigned to one with value at least $a_0^2/2$, using $M_1(0)\ge M_1(p^2)$ for the centres themselves. By (P25) the corresponding lengths have $M_1$-value at least $\theta$. This is the assignment required in P2.

**A single gate.** Take inputs $A,B$ at order $s$, put $L=\sqrt{AB}$, $C'=A-B$, and use (P17) with main word $v$ of physical multiplier $r(v)$. Denote the mean of $M_s(P(r(v)))$ over $v$ by $Y$. First remove the masks by (P24). On captured words off the common wrap set one has exactly

$$
 G_{P(r(v)),u}=G_{A,u}\ \overline{U_{2v}G_{B,u}} .
$$

This substitution in the average costs at most $2(h+(S+1)v_*)\le4h$. Average the right side in $v$ and apply (P23) to replace $D_2 G_{B,u}$ by its conditional mean, at cost at most $h$. Putting the masks back in the two conditional means costs at most $4h$ by (P24). Using (P12) yields

$$
 Y\ge 4^{-s}(M_s(A) M_s(B))^{32^s}-12h .
\tag{P26}
$$

On the other hand (P25) and the main tail compare $Y$ to the corresponding mean for $Q$ within $14h$. Remove the mask and use (P14) to express the $Q$ product by three factors with indices $0,1,2$ and functions $G_{-L,u},G_{C',u},G_{L,u}$ respectively. The cost is at most $2h+4h$. To test $j=0$ or $1$, insert $A_u$ just in factor $j$, at cost at most $h+(S+1)v_*\le2h$, since all the shifted old corners are among the declared shifts. Apply (P13) on the stationary space with $u$ as auxiliary variables. Its tested function is the masked face, so its normalised two-cube is exactly $M_{s+2}(-L)$ or $M_{s+2}(C')$, respectively. Expanding the two new directions gives all $2^{s+2}$ corners with their alternating signs and indicators. Evenness and $4h+2\sqrt h\le 6q$ give for $x=L$ and $x=|A-B|$

$$
 4^{-s}(M_s(A)M_s(B))^{32^s}
       \le 4 M_{s+2}(x)^{1/8}+64q .
\tag{P27}
$$

The estimate covers zero inputs as well, with the identity comparison if both polynomials vanish.

If the two inputs are at least $d_j$ in $M_{1+2j}$, the left side is at least $b_j$ and $64q<b_j/2$. Thus the output is above $d_{j+1}$. Two applications of (P11) retain any earlier input above $d_{j+1}$ as well. For instance $2h<d_j^2/16$ gives a retained value at least $d_j^4/64\ge d_{j+1}$. The calculation is the same for every prelisted recipe and uses one common order $S$ after padding. It follows that

$$
 M_S(t)\ge \rho\qquad(t\in\operatorname{supp}\tau).
\tag{P28}
$$

**Upper bound at the same order.** Remove the mask by (P24). On captured words off the wrap set, the unmasked face at $t$ is the seed character evaluated at the root rotation times $\prod_{i=1}^S(1-r(u_i))t$, by expansion of the alternating cube. In this expression replace word images by the products of the generator powers at the centred scale representatives and the corresponding tag roots throughout. The total error, including the mask, is at most $6h$. Now no boundary or wrap conditioning is imposed. The root under $\mu_C$ has an independent uniform tag because $C$ is exactly tag invariant. Independently, every direction has a uniform tag, since the tag order is odd. Freeze all other data. The character at the root with its tag suppressed can be tested against $B^+$ because the construction of P3 included all tag translates. Membership in the band on $B^+$ implies that for **every** possible root tag the actual root character is in the band on $B'$, by rotating the approximant. Consequently the probability of this event in the frozen ordinary data is at most $\rho/32$ by P6.3. Otherwise apply (P6) with the ordinary parts of the direction multipliers fixed. By (P5) and the exceptional tag bound,

$$
 \mathbb E_{t\sim\tau} M_S(t)
 \le 6h+\rho/32+(S+2)/M+\rho/32<\rho .
$$

This contradicts (P28) and proves (P15).

## P8. A simultaneous mixture on the prescribed list

Start at $B_0=D$ and use $r_*=\lfloor512/(a^2\rho)\rfloor+1$ stages. At stage $i$, $0\le i<r_*$, take a product box $V_i$ with an independent P6 box for each initial $z_*\in D$. Use the references $B'=B_i/z_*$ in that box. Let $R_i(b)$ be the product of its physical rotations, for actual box representatives. Enlarge the references by putting

$$
 B_{i+1}=\{R_i(b')R_i(b)^{-1} z:\ b,b'\in V_i,\ z\in B_i\}.
\tag{P29}
$$

This includes $B_i$. The output words are the product of all stages, with physical rotation $U_b=\prod_i R_i(b_i)$. Only in this planar construction is commutativity of the rotations used.

Fix an arbitrary character $\chi$ and give these words uniform probability. At a word $b$ evaluate the character $\chi_b(z)=\chi(U_b z)$. Let $\mathcal A_i$ be the event that one form of norm at most $H_*/c$ fits $\chi_b$ on $B_i$ within strictly less than $\delta$ turns. Write $I_i$ for the union of complete stage-$i$ fibres contained in $\mathcal A_i$ (all other coordinates fixed). Then

$$
 \mathcal A_{i+1}\subseteq I_i\subseteq\mathcal A_i .
$$

Indeed every possible replacement of the stage word is accounted for by an actual ratio in (P29). Precompose the fitting form with that rotation. This step has no wrap error. The drops of $\Pr(\mathcal A_i)$ sum to at most one, so some drop is below $a^2\rho/512$. Fix this $i$. If the unnormalised mean $\mathbb E[1_{I_i^c}\chi_b(z_*)]$ has modulus at least $a$ for even one initial query, the complement has mass at least $a$. After conditioning on it, the stage box is still uniform independently of the other coordinates. Its conditional $\mathcal A_i$ mass is less than $a\rho/512$. Membership in the P6 band in normalised coordinates implies $\mathcal A_i$, since precomposing the normalised form with division by $z_*$ costs at most $1/c$ in norm. Apply (P15) in the $z_*$ factor with all other coordinates auxiliary. This contradicts the conditional mean having modulus at least $a$.

Thus the same discarded set has unnormalised complex mean of modulus below $a$ for every test. On the retained words choose the fitting forms and keep their original probabilities. The error on each entry is at most $a+2\pi\delta<\eta$. This proves (P1). Strict phase tolerances allow rational witnesses even when the norm cap is attained, by contracting slightly and approximating on the finite list. Alternatively round each frequency coordinate towards zero with mesh $1/\lceil128(1+L_D)/\eta\rceil$ for any rational $L_D\ge\max_{z\in D}|z|$. The extra error is at most $2\pi\sqrt2 L_D\eta/(128(1+L_D))$, still leaving (P1) valid. The rounded cap is unchanged.

## P9. Word counts and coordinate operations

The following upper bounds can be evaluated on integers and rationals before the actual vectors are known. They make no attempt to minimise the growth. Use maxima and padding for loops of variable length. In one application of P6 with reference count bounded by $b$, the following quantities bound the length of the redundant real list, the target count, the number of directions, the number of recipes and the number of gates across all recipes, respectively.

$$
 X_0=2 M^4 b(S+1)(2M^2)^S,\qquad
 T_0=LQ^{X_0},\qquad P_*=T_0(4J_0+1)(J_0+1),
$$

$$
 R_*=T_0(J_0+1)^2\big(P_*(4J_0+1)^4\big)^{J_0+1},
 \qquad G_*=G R_* .
$$

Here $L,Q$ come from P3. The bound includes tag translates, all triples and all products of descendant multipliers. Take $N=(S+1)(1+G_*)$ in (P16), padding the test list by copies of $1$. Start at $m_1=1$, $A_1=128$. At each of the $R$ scales compute $W,U$ as in P6.1, and take

$$
 m'=m_i+2P_*^2+G_* U .
$$

Use identity generators for padding, then (P18), the width update and finally (P19). One P6 box has at most $V(b)=M P_0^{m_{R+1}}$ words. With $d=|D|$, start $b_0=d$ and set

$$
 v_i=V(b_i)^d,\qquad b_{i+1}=b_i v_i^2,\qquad
 \mathcal P(\eta,d)=\prod_{0\le i< r_*}v_i .
\tag{P30}
$$

This is a bound on the total unweighted word count. It also works for smaller nonempty lists by padding. For an empty list return the identity.

Here is one way of recording coordinate costs for composition with the main theorem. Use real algebraic arithmetic, nonnegative square roots, integer parts and the following root operation on a unit complex number. For its real part $x$, choose a real root $u\in[-1,1]$ of $T_m(u)=x$ for the Chebyshev polynomial $T_m$ of degree $m$, with imaginary part chosen from $\pm\sqrt{1-u^2}$ to give the desired power. Such a choice exists by the elementary circle parametrisation and is checkable by powering. This also describes roots of unity. A root index, an integer part or a chosen sign can all be recorded exactly. The only integer parts needed for physical data occur in the fractional parts in P3.

For a generous explicit bound, let $Y$ be $100$ plus the sum of the integer loop bounds and the ceilings of the positive rational thresholds and their reciprocals fixed by $\eta,d$ alone in P1–P3, (P16)–(P19) and P9 through (P30). Sum over the stages and scales, including $d,r_*,\mathcal P$, every $b_i,v_i$, the integers $m,N_0$ in P2 and all the displayed list counts. Exclude the lower length bound $c$, actual vector values and all auxiliary choices depending on them. Use $\mathcal L(\eta,d)=Y^{100}$ as an upper bound on the number of scalar operations and root orders for constructing the whole list, and on the sizes of **input** integers to those operations, excluding the given coordinates and the results of integer parts. This convention can equivalently use the maximum over the stages times the number of parameters. To see the bound explicitly, the following counts overestimate the individual loops.

* Per stage there are at most $Y$ initial boxes and $Y$ references per list. Per box the descendant and real coordinates use at most $X_0(S+2)$ products and two-by-two solves up to a factor 100, and the targets use at most $10T_0(X_0+1)$ scalar operations. The stencil uses at most $(4J_0+1)^4$ four-by-four solves, with fewer than $10^4$ scalar operations each by determinants. All bases and signs may be selected with the exact algebraic order.
* Compute $(\sqrt2-1)^g=A_g+B_g\sqrt2$ once by $(A_0,B_0)=(1,0)$ and $(A_{j+1},B_{j+1})=(2B_j-A_j,A_j-B_j)$. This takes at most $4g$ scalar operations, with $|A_g|+|B_g|\le3^g$. Constructing the directions and arithmetic requests costs at most $10^4(P_*+R_*+1)(G+1)(N_0+1)^3(B_1+1)$ operations, allowing repeated multiplication for powering, construction of the dyadic roots, signed residue tests and recording the chosen comparisons.
* Per scale there are at most $U$ captured words to evaluate using $m_i(2W+1)$ ordinary multiplications each plus a tag, and at most $m'$ new comparisons followed by $m'$ square roots. A bound of $1000[U(m_i+1)(2W+1)+m'+M+1]$ scalar operations per scale covers these steps, including conjugation for negative exponents and forming the tag powers. Per stage one can tabulate the $v_i$ rotations using at most $100 v_i(d+1)(m_{R+1}+1)(P_0+M+1)$ scalar operations, and form at most $b_{i+1}$ new references. The final list uses at most $100\mathcal P(r_*+1)$ more. All constants here allow real-coordinate implementation of complex operations.

All weights involving Gaussians and all masks belonged to the proof. The returned rotations are algebraic products with uniform word weights. The height conversion for these straight-line descriptions is given in the main proof.

## P10. Arithmetic interpretation

Finite probability, Fourier sums and the ordering of positive operators above use finite sums of coded reals. The kernels may be given by fast Cauchy names. Periodisation can be verified by ordinary one-variable calculus with the tails in P4. For the Fourier identity, the Fejér kernel of order $l$ is nonnegative, has integral one by expansion and has mass at most $1/(4l u^2)$ outside distance $u$ from zero, by the geometric sum bound. This gives convergence on the tent and on the Gaussian periodisations using their explicit continuity moduli, and the absolutely summable coefficients give the stated series. The Gaussian integral can be obtained by squaring, bounding square domains between disks and using the exponential tail in polar coordinates. No random infinite word, Fourier transform on a noncompact character space or limiting component is required.

For the uniform proof in $\mathsf{ACA}_0$, form the finite evaluation tables first. Inequality tests on coded reals and the strict fitting tests on rational frequencies are arithmetical. They can be handled by a single comprehension for each fixed type of table. In particular the growth in $S,R,r_*$ increases the lengths of finite arrays, without nesting the definitions of sets of real witnesses. Given a real character on the finite span, table entries are finite products of its values, with explicitly approximable kernels. Formula (P29) and the word lists themselves are independent of all those predicates. The main proof explains how to keep this feature when the number of planes varies.

The [finite sampler checks](../scripts/check_hn_plane_sampler.py) verify the Cramer formulas on all four-column bases among the first thirteen columns. They also check the nested tag variant of [§3 of the compass proof](hadwiger-nelson-compass.md) on a group of order 24. These include positive cubes, retention and three-term tests with a nonsymmetric main law. They illustrate the finite operator estimates. The general argument above is a paper proof.
