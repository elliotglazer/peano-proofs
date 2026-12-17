# A polynomial line test and two chord arguments

**Research draft.** A direct construction gives a bound with three exponentials over a polynomial. The proof tests differences of Chebyshev polynomials on a short interval. A positive definite kernel on the plane produces one popular chord and then a popular product of two chords. This avoids the arithmetic gates, the energy scales and the cube estimates of the earlier planar sampler.

## 1. Statement

Put $E_0(x)=x$, $E_{j+1}(x)=2^{E_j(x)}$. For $n\ge2$ and an integer $u\ge1$ let

$$
 X=65536+16n+u,\qquad Z=X^{1024},\qquad I=E_2(Z-4).
 \tag{CC1}
$$

Use $p,T,N,D$ of [(Y2)](hadwiger-nelson-slices.md) and the constructible sets $\mathcal C_I$ of [(A2)](hadwiger-nelson-powers.md).

**Theorem.** The induced unit-distance graph on

$$
 \mathcal C_I^2\times D^{\,n-2}
 \tag{CC2}
$$

has chromatic number greater than every $k\ge2$ with $\mu_{n,k}\ge1/u$. For a [labelled certificate](hadwiger-nelson-quantitative.md) of strict gap $g$ and unit coefficient $a$ take $u=\lceil ka/((k-1)g)\rceil$. The graph has at most $E_3(Z)$ vertices. Its coordinate degrees are bounded by $E_3(Z)$ and its integer polynomial heights and dyadic isolating data by $E_4(Z)$. There is a subset with the same chromatic conclusion, the simultaneous weighted estimate (Y5), degrees at most $E_2(Z)$ and heights and isolating data at most $E_3(Z)$. The proof is uniform in $\mathsf{ACA}_0$.

We give a proof of the simultaneous [planar sampler (P1)](hadwiger-nelson-planar.md) using a tag average and the three-root identities (P4)–(P6). We use the finite congruence proof of (A4), the [empirical approximation (BB3)](hadwiger-nelson-branches.md) and the two-coordinate construction (Y6)–(Y14). The remaining planar argument is included here.

## 2. A polynomial phase inverse estimate

Write $e(x)=\exp(2\pi\mathrm i x)$ and $\|x\|=\operatorname{dist}(x,\mathbb Z)$. Fix an integer $B\ge2^{16}$ and set

$$
 C_1=2^{B^9},\qquad C=2^{2B^{10}},\qquad L=2^{B^{12}}.
 \tag{CC3}
$$

Let $P(k)=\sum_{j=0}^d\alpha_j k^j$ have real coefficients, $2\le d\le B$. We claim

$$
 \left|L^{-1}\sum_{k=0}^{L-1}e(P(k))\right|\ge 2/B
 \quad\Longrightarrow\quad
 \exists q\in[1,C]\cap\mathbb Z,\quad
 \|q\alpha_j\|\le C/L^j\quad(j=d,d-1).
 \tag{CC4}
$$

### 2.1. The leading coefficient

First take degree $1\le d\le B$, length $C\le N\le L$ and threshold $1/B$. We prove the leading coefficient conclusion with $q\le C_1$ and $\|q\alpha_d\|\le C_1/N^d$. In degree one the geometric sum bound gives this with $q=1$.

For $d\ge2$, pad all coefficient vectors by zeros through degree $B$ and put $s=4B^3$, $D_B=B(B+1)/2$. Use [(A4)](hadwiger-nelson-powers.md) with $R=r=B$ and $t=4B^2$. This gives

$$
 V_s(N)\le 2^{6B^7} N^{2s-D_B}.
 \tag{CC5}
$$

In fact $D_B(1-1/B)^{4B^2}\log_2 N\le B^{14}\exp(-4B)<1$ and $(4B^2+1)B^5+1\le6B^7$. Counting on $[0,N)$ in place of $[1,N]$ preserves the power equalities by translation.

On the $B$-torus write

$$
 f(\zeta)=N^{-1}\sum_{k=0}^{N-1}e\left(\sum_{j=1}^B\zeta_j k^j\right).
$$

Use the uniform product frequency grid of integer denominator $2^{14}B^4 N^{B+1}$. Expansion of $|f|^{2s}$ and orthogonality give a grid average $N^{-2s}V_s(N)\le 2^{6B^7}N^{-D_B}$. Indeed every power-sum difference is smaller than the grid denominator.

Shift $k$ by any integer $0\le h\le N/(4B)$. The shifted average of $e(P(k))$ changes by at most $2h/N$. Thus the padded coefficient vector of $P(k+h)$, omitting the constant term, gives a point where $|f|\ge1/(2B)$. Its coordinate of index $r=d-1$ is $\alpha_{d-1}+dh\alpha_d$.

Around each of these points take a box of torus radii $\tau_j=1/(100B^2N^j)$ in the $B$ coordinates. Throughout the box $|f|\ge1/(4B)$ since the change is at most $2\pi B/(100B^2)$. Each box has grid mass at least $\prod_j \tau_j$. Hence a maximal disjoint family has size at most

$$
 2^{6B^7}(4B)^{2s}(100B^2)^B\le K,\qquad K=2^{B^8}.
$$

Assign each original box to a meeting member of this family. Some member receives at least $\sigma N$ shifts for $\sigma=1/(8BK)$. Their coordinates of index $r$ all lie in one arc of length $4\tau_r\le1/(20N^r)$.

Two of these shifts have positive gap $p\le2/\sigma$, so $\|pd\alpha_d\|\le1/(20N^r)$. In a most frequent residue modulo $p$ there are at least $\sigma^2 N/2$ of the shifts. On this progression coordinate $r$ advances by a signed step of modulus $\|pd\alpha_d\|$. Its whole lifted range has length at most $1/20$, so the selected points are in a single lift of the short arc. Comparing the first and last yields

$$
 \|pd\alpha_d\|\le 4/(\sigma^2 N^d).
$$

We used $N\ge C$ to ensure $\sigma^2 N\ge4$. This proves the leading coefficient assertion with $q=pd$, since $2B/\sigma,4/\sigma^2<C_1$.

### 2.2. The next coefficient

Under the hypothesis of (CC4) choose $q_0\le C_1$ with $q_0\alpha_d=a_0+\varepsilon_0$, $a_0$ an integer and $|\varepsilon_0|\le C_1/L^d$. In each residue class modulo $q_0$ split $[0,L)$ into successive blocks of

$$
 N_0=\left\lfloor L/(100 B d C_1)\right\rfloor
$$

terms and a remainder. Here $C\le N_0\le L$. The total remaining fraction is at most $q_0 N_0/L\le1/(100B)$. Within each complete block $e(\alpha_d k^d)$ varies by at most $2\pi d C_1 N_0/L<1/(10B)$ by the derivative bound for the residual phase, since the rational part is constant along the residue class. Thus in at least one full block the average of $e(P(k)-\alpha_d k^d)$ has modulus at least $1/B$. Its coefficient of degree $d-1$ in the block index is $q_0^{d-1}\alpha_{d-1}$. If this vanishes take $p_0=1$. Otherwise apply the leading coefficient assertion in degree $d-1$, including degree one when $d=2$. In either case there is a positive integer $p_0\le C_1$ with

$$
 \|p_0 q_0^{d-1}\alpha_{d-1}\|\le C_1/N_0^{d-1}.
$$

Take $q=p_0 q_0^{d-1}$. Both $C_1^d$ and $C_1(200 B d C_1)^{d-1}$ are at most $C$. The first also bounds the new leading coefficient error multiplied by $L^d$. This proves (CC4).

## 3. A simultaneous line test for integer polynomials

We use a positive integer $D_0\le B$, unrelated to the grid $D$ in (CC2). Set

$$
 A=64D_0^2,\qquad H=A-2.
$$

Let $\Gamma$ be a nonempty finite list of positive numbers in $[1/A,1]$ and $X_{\rm line}$ any finite list of real references. Let $\mathcal P$ be a nonempty finite family of integer polynomials, each of degree $d$ with $1\le d\le D_0$. Require leading coefficient $c_d=2^d$ for $d\ge2$, $c_1=1$ for $d=1$, vanishing coefficient of degree $d-1$, and absolute coefficient sum at most $4\cdot3^d$. Fix $0<\varepsilon,\delta'<1$ with $B\ge 4/\varepsilon$.

The line can be the additive group of any ordered subfield of the reals containing the inputs. In applications it is the field of real algebraic numbers. There is a finite probability on

$$
 1-2/A\le t<1-1/A
$$

such that for any additive character $\psi$ of the line, any $P\in\mathcal P$ of degree $d$ and any $\gamma\in\Gamma$,

$$
 |\mathbb E_t\psi(\gamma P(t))|\ge\varepsilon
 \quad\Longrightarrow\quad
 \exists |\lambda|\le H_0=C A^{D_0+1},\quad
 \|\omega(x)-\lambda x\|<\delta'\quad(x\in X_{\rm line}).
 \tag{CC6}
$$

Here $\psi=e\circ\omega$, with $\omega$ additive into $\mathbb R/\mathbb Z$. The same law must work even though the winning $P,\gamma$ may vary from target to target.

### 3.1. The law

Put

$$
 \beta_0=1/(BC),\qquad F=4BC,\qquad Q=\lceil 1024/(\beta_0\delta')\rceil .
$$

Form a list $(z_i)$ consisting of

$$
 z_i=\frac{(AL)^{d-1}x}{\gamma c_d d m},
 \qquad
 x\in X_{\rm line},\quad \gamma\in\Gamma,\quad
 1\le d\le D_0,\quad 1\le m\le CF .
 \tag{CC7}
$$

Choose independent uniform integers $0\le n_i<Q$ and $0\le k<L$. Use

$$
 z(n)=\sum_i n_i z_i,\qquad
 j_0=\lceil-ALz(n)\rceil,\qquad
 t=z(n)+\frac{HL+j_0+k}{AL}.
 \tag{CC8}
$$

Indeed $0\le ALz(n)+j_0<1$, which proves the support claim. The size of $j_0$ need not be bounded in terms of $L$ alone.

### 3.2. Degrees at least two

For fixed $n$, the phase $\omega(\gamma P(t))$ as a function of the integer $k$ is a polynomial modulo one. This uses only integer multiples of values of $\omega$, without dividing a phase by a real number. Its top two coefficients modulo one are

$$
 \alpha_d=\omega\!\left(\frac{\gamma c_d}{(AL)^d}\right),\qquad
 \alpha_{d-1}=
 \omega\!\left(\frac{\gamma c_d d z(n)}{(AL)^{d-1}}\right)
       +d(HL+j_0)\alpha_d .
 \tag{CC9}
$$

Choose any real lifts to apply (CC4). By the hypothesis of (CC6), a fraction at least $\varepsilon/2$ of the choices of $n$ have inner mean of modulus at least $\varepsilon/2\ge2/B$. For a fraction at least $\varepsilon/(2C)\ge\beta_0$ of all $n$ there is a **common** $q$ from (CC4).

Let $\theta$ be the representative of $q\alpha_d$ nearest zero and put

$$
 \lambda=\frac{\theta(AL)^d}{q\gamma c_d}.
$$

Then $|\theta|\le C/L^d$ and $|\lambda|\le H_0$. Subtract the linear form $x\mapsto\lambda x$ from $\omega$, calling the resulting additive phase $\omega'$. On those $n$ with the indicated $q$,

$$
 \left\|q\,\omega'\!\left(\frac{\gamma c_d d z(n)}{(AL)^{d-1}}\right)\right\|
 \le C/L^{d-1}+d(AL)|\theta|
 \le (1+d A)C/L^{d-1}<1/(8F).
 \tag{CC10}
$$

Indeed the term involving the lift is now $d(HL+j_0+ALz(n))\theta$, with the possibly large integer in (CC8) cancelled. The final comparison follows from $d\le B,A\le64B^2$ and (CC3).

For the linear phase $Y(n)$ inside the norm of (CC10), take the average of

$$
 K_F(Y)=\left|F^{-1}\sum_{h=0}^{F-1} e(hY)\right|^2.
$$

Its value on $\|Y\|<1/(8F)$ is at least $1/2$ by real parts. Its Fourier coefficients are nonnegative with sum one and constant term $1/F=\beta_0/4$. Thus for some $1\le q'<F$,

$$
 |\mathbb E_n e(q'Y(n))|\ge\beta_0/4.
$$

The mean factors over the independent $n_i$. Every individual geometric sum has at least this modulus. Hence

$$
 \left\|q'q\,\omega'\!\left(\frac{\gamma c_d d z_i}{(AL)^{d-1}}\right)\right\|
 \le 2/(\beta_0 Q)<\delta' .
$$

Taking $m=q'q$ in (CC7) for every $x$ proves (CC6).

### 3.3. Degree one

Here $\alpha_1=\omega(\gamma/(AL))$ is independent of $n$. Factoring the $k$ average gives $\|\alpha_1\|\le 1/(2L\varepsilon)$. Take the centred representative $\theta$ and $\lambda=\theta AL/\gamma$, within $H_0$. The remaining mean over $n$ still has modulus at least $\varepsilon$. After removing its constant factor $e(HL\theta)$ it differs from the average of $e(\omega'(\gamma z(n)))$ by at most $2\pi|\theta|$, since $ALz(n)+j_0\in[0,1)$. This leaves modulus at least $\varepsilon/2$. Factor over the $n_i$ and apply the geometric sum bound with $m=1$ in (CC7) to conclude.

### 3.4. Sampling the line simultaneously

Keep one empirical list of targets for all $(P,\gamma)$ and all line characters. For the effective empirical choice take rational $\varepsilon,\delta'$ as in (CC12). If $b_z$ is the length of (CC7) and $Z_z$ bounds its entries in modulus, take

$$
 \begin{aligned}
 b_g&=|\mathcal P||\Gamma|(D_0+1)(b_z+1)^{D_0},\\
 B_g&=\left\lceil 4|\mathcal P||\Gamma|\,3^{D_0}
    (2+(A+1)L+Qb_z(1+ALZ_z))^{D_0}\right\rceil,\\
 t_0&=C_{\log}(b_g,B_g,\varepsilon)
 \end{aligned}
 \tag{CC11}
$$

using (BB3). Indeed write $t$ as an integer combination of the $b_z+1$ reals $z_i,1/(AL)$ by (CC8). Its absolute coefficient sum is bounded by the parenthesis in $B_g$. For each $(P,\gamma)$ expand $\gamma P(t)$ using all ordered monomials of degrees $0$ to $d$ in these generators, each multiplied by $\gamma$. The coefficient bound assumed above applies to every member. Concatenate the integer vectors of these expansions over $(P,\gamma)$, with separate blocks and zero padding. Their dimension and length are bounded as stated. Apply (BB3) to their law and retain the corresponding $t$ values from (CC8). Testing just one block means taking all other torus coordinates zero. Thus the empirical mean differs from each required mean by at most $\varepsilon$, uniformly over the characters. In particular an empirical modulus at least $2\varepsilon$ implies the conclusion of (CC6).

For the full generality of (P1) the target **count** must be independent of the magnitudes of the references. Use

$$
 z'_i=z_i-\frac{\lfloor ALz_i\rfloor}{AL},\qquad
 j'_0=j_0+\sum_i n_i\lfloor ALz_i\rfloor
$$

only in the monomial expansion. These values give exactly the same $t$ in (CC8), and $j'_0$ is the required ceiling for $z'(n)$. Thus (CC11) always permits $Z_z=1/(AL)$. The inverse estimate still uses the unreduced $z_i$. This distinction allows arbitrarily long references while keeping the empirical sample count uniform.

## 4. The geometry and the word experiment

In (P1) fix $0<\eta<1$ rational and a nonempty list $\mathcal D$ of nonzero plane vectors of lengths at least $c>0$. The list length is $d_{\rm in}$. Use the local parameters

$$
 \begin{aligned}
 a&=\eta/4,\qquad \delta=\eta/64,\qquad \delta'=\delta/32,\\
 J&=\lceil2^{14}a^{-8}\rceil,\qquad D_0=2J,\qquad A=64D_0^2,\\
 \xi&=2^{-20}a^8,\qquad \rho_g=2^{-12}a^8,\qquad \rho=\rho_g/J^2,\\
 \varepsilon&=\rho/32,\qquad
 B=\max(2^{16},D_0,\lceil4/\varepsilon\rceil,\lceil1/\delta'\rceil).
 \end{aligned}
 \tag{CC12}
$$

Take $M$ the least power of two at least $1024/\rho$. Let $\mathcal U$ be the $M$-th roots of unity, including $\mathrm i$. Use (CC3) and (CC6) with this $B$, and set

$$
 H_*=8M^3(H_0+1)(2M),\qquad
 P_{\rm box}=\lceil 2J/\xi\rceil,\qquad r_*=\lceil 8/\xi\rceil .
 \tag{CC13}
$$

In particular the cap $H_*$ is fixed before the list of queries.

### 4.1. Products of two chords

Write $T_d(\cos\theta)=\cos(d\theta)$, including $T_0=1$. In §3 take $\Gamma=\{1\}$ and the polynomials

$$
 P_{d,r}(t)=2\big(T_{d+r}(t)-T_{|d-r|}(t)\big),
 \qquad 1\le d,r\le J .
 \tag{CC14}
$$

Their degrees are between two and $D_0$. Indeed $T_l$ for $l\ge1$ has leading coefficient $2^{l-1}$, vanishing next coefficient and absolute coefficient sum at most $3^l$ by the recurrence $T_{l+1}=2tT_l-T_{l-1}$. Since $|d-r|\le d+r-2$, the polynomials have the precise properties required in §3.

For each target $t$ in (CC8), write $b=b(t)=t+\mathrm i\sqrt{1-t^2}=e^{\mathrm i\theta}$. Then $1-t=2\sin^2(\theta/2)$ gives $1/(8D_0)<\theta\le\pi/(8D_0)$. Put $x_d=2\sin(d\theta)$. Our only geometric identities will be

$$
 b^{2i}-b^{2j}=\mathrm i b^{i+j} x_{i-j}\quad(0\le j<i\le J),
 \qquad
 x_d x_r=-P_{d,r}(t).
 \tag{CC15}
$$

Thus powers of $b$ and the quarter turn suffice for **both** stages of the chord argument. The polynomial line test is for the final product.

### 4.2. The real reference list

Start with any finite list $B_s$ of plane references closed under $\mathcal U$. Fix a query $z_*\in\mathcal D$, and use $B'=B_s/z_*$. We detail the one-factor version of (P4)–(P6). For every pair of distinct $u,v\in\mathcal U$ set

$$
 \alpha=v/(v-u),\qquad\beta=-u/(v-u).
$$

They have moduli at most $M$ and $\alpha(1-u)+\beta(1-v)=1$. Use as descendants the entries of $B'$ and all their multiples by these $\alpha,\beta$. For each descendant $z$ and each ordered triple of distinct roots $u_0,u_1,u_2$ write

$$
 z=(u_1-u_0)x+(u_2-u_0)y,\qquad x,y\in\mathbb R.
$$

Take both real entries in $X_{\rm line}$. The absolute determinant is $|u_1-u_0||u_2-u_0||u_1-u_2|/2\ge M^{-3}$. Build the empirical list from (CC7)–(CC11) with this real list and (CC14).

Call an additive plane character in the band on $B'$ if one real linear form of norm at most $H_*$ agrees with it to strictly less than $\delta$ turns on $B'$. If a character $\chi_0$ is outside this band, then for independent uniform $u,v\in\mathcal U$, except with probability at most $3/M$, the character

$$
 t\longmapsto\chi_0\big(u(1-v)t\big)
 \tag{CC16}
$$

has no fit on $X_{\rm line}$ as in (CC6).

Indeed fix $v$. Three successful choices of $u$ give three fitted real frequencies. Prescribe the differences of the last two with the first on the two chords $u_1-u_0,u_2-u_0$. The norm of the slope vector is at most $2\sqrt2 H_0$. The inverse chord matrix has norm at most $2\sqrt2 M^3$ by summing squares of its entries and using both chord lengths at most two. This determines a real linear form of norm at most $8M^3(H_0+1)$ by the determinant estimate. On all descendants it agrees with $z\mapsto\chi_0((1-v)z)$ within $4\delta'$ turns. Two choices of $v$ with this property would give a form on $B'$ by composing with the multipliers $\alpha,\beta$ for that pair and adding. Its norm is at most $H_*$ and its error below $8\delta'<\delta$, impossible. Thus at most one $v$ allows more than two successful $u$'s, proving the claim. In particular, for each fixed $d,r$ the empirical average over $t$ and the two tags of (CC16) applied to $P_{d,r}(t)$ has modulus at most

$$
 3/M+2\varepsilon .
$$

### 4.3. All words before the character

Use a finite tree of depth $r_*$. Start at $B_{\varnothing}=\mathcal U\mathcal D$. At any nonterminal node $s$ build the target list of §4.2 for every $z_*\in\mathcal D$. These empirical lists have a common length $t_0$ at this node. Indeed one can retain repetitions and zero-pad the real lists to the same bound, using the maximum entry bound $Z_z$ for all queries there. Write $b_{s,z_*,l}$ for the unit $b(t)$ from the $l$-th target of that query.

Give the node one child $s l$ for each $1\le l\le t_0$. Put

$$
 B_{s l}
  =\bigcup_{z_*\in\mathcal D,\ |m|\le2J} b_{s,z_*,l}^{\,m} B_s .
 \tag{CC17}
$$

These lists are still closed under $\mathcal U$ and contain $B_s$. The length at depth $j$ is at most $M d_{\rm in}((4J+1)d_{\rm in})^j$. The uniform transition to a child makes $l$ uniform for **every** query simultaneously.

Independently of this use of the tree, take one uniform integer $k_{s,z_*,l}\in[-P_{\rm box},P_{\rm box}]$ for every nonterminal node, query and list index. Take all these integers independently and use the rotation

$$
 U=R u,\qquad
 R=\prod_{s,z_*,l} b_{s,z_*,l}^{\,k_{s,z_*,l}},
 \qquad u\ \text{independent uniform in }\mathcal U.
 \tag{CC18}
$$

This full product is the sampler. The choice of a branch below never conditions its law. For the count assertion in (P1) use the reduction in §3.4. At depth $j$, the real list has at most $2M^3(1+2M^2) M d_{\rm in}((4J+1)d_{\rm in})^j$ entries. Substitution into (CC7) and (CC11) bounds $t_0$ in terms of $\eta,d_{\rm in}$ alone. Thus the same holds for all node counts, the number of exponents in (CC18) and the total number of words.

## 5. A direct positive definite argument

Fix any additive character $\chi$ of the algebraic plane. On the one product source of (CC18) let $\mathcal A_s$ mean that $z\mapsto\chi(Rz)$ agrees on $B_s$ to strictly less than $\delta$ turns with a single real linear form of norm at most $H_*/c$. This event would be the same with $U$ in place of $R$, since $B_s$ is tag-closed. Child events imply their parent event. Along any branch the drops $\Pr(\mathcal A_s)-\Pr(\mathcal A_{s l})$ sum to at most one. Averaging over uniform child choices gives a nonterminal node $s$ with

$$
 \mathbb E_l \Delta_l\le1/r_*,\qquad
 \Delta_l=\Pr(\mathcal A_s)-\Pr(\mathcal A_{s l}).
$$

At least $7/8$ of its list indices have $\Delta_l\le\xi$. This node and these indices work for all queries.

Put $E=\mathcal A_s^c$. Suppose that for some $z_*\in\mathcal D$ we have $|\mathbb E 1_E\chi(Uz_*)|\ge a$. For this query define on the algebraic plane

$$
 K(w)=\mathbb E_R\,1_E\,
         \left|\mathbb E_{u\in\mathcal U}\chi(Rz_*u w)\right|^2 .
 \tag{CC19}
$$

It is a nonnegative, even, positive definite function bounded by one. Indeed expanding the square gives a positive combination of characters, and the squared modulus gives nonnegativity. Tag multiplication leaves $K$ unchanged. Cauchy–Schwarz gives $K(1)\ge a^2$. There is no division by $\Pr(E)$.

Fix a good index $l$ and write $b=b_{s,z_*,l}$. Shifting the corresponding exponent by $|m|\le2J$ cyclically on its interval gives the exact rotation $b^m$ except on a wrap set of probability at most $\xi$. Off the wrap set this shift takes every word in $\mathcal A_{s l}$ into $\mathcal A_s$ by (CC17), precomposing the fitting form by $b^m$. Hence the outgoing mass from $\mathcal A_s$ is at most $\Delta_l+\xi$, and the incoming mass is the same by permutation. Comparing (CC19) before and after the shift costs at most one on the wrap set and the indicator discrepancy elsewhere. Thus for every $w$,

$$
 |K(b^m w)-K(w)|\le2(\Delta_l+\xi)+\xi\le5\xi .
 \tag{CC20}
$$

Here $w$ may depend on the fixed target and on the character. It is held fixed as the word varies.

### 5.1. Two applications of the Gram inequality

For any real algebraic $w$ in the domain of $K$ with $K(w)\ge v>5\xi$, consider the $J+1$ arguments $b^{2i}w$, $0\le i\le J$. By (CC20) their $K$-values are at least $v-5\xi$. By positive definiteness and $K(0)\le1$,

$$
 \mathbb E_{i,j} K((b^{2i}-b^{2j})w)
 \ge \left(\mathbb E_i K(b^{2i}w)\right)^2
 \ge (v-5\xi)^2.
$$

This is Cauchy–Schwarz between the mean Gram vector and the vector at zero. Diagonal terms contribute at most $1/(J+1)$. Some off-diagonal term is at least $(v-5\xi)^2-1/(J+1)$ whenever this bound is positive. By evenness, (CC15), tag invariance and (CC20), there is then a $d\in[1,J]$ with

$$
 K(x_d w)\ge (v-5\xi)^2-1/(J+1)-5\xi.
$$

With $w=1$, $v=a^2$ this gives $K(x_d)\ge a^4/16$. Apply the same argument with $w=x_d$, $v=a^4/16$. It gives $K(x_r x_d)\ge 2^{-12}a^8=\rho_g$ for some $1\le r\le J$. For example in both applications use $v-5\xi\ge v/2$, $1/(J+1)\le 2^{-14}a^8$ and $5\xi=5\cdot2^{-20}a^8$. No new rotation is required at the second application. Both lower bounds concern exactly the kernel (CC19).

### 5.2. The same kernel on the line

For the indicated query and node, take the empirical average over all target indices $l$, including the bad ones. By (CC15), evenness and nonnegativity,

$$
 \mathbb E_l\mathbb E_{1\le d,r\le J}K(P_{d,r}(t_l))
 \ge 7\rho_g/(8J^2)=7\rho/8.
 \tag{CC21}
$$

On the other hand, in (CC19) the two independent tags of the expansion can be written $u,uv$ with $u,v$ independent uniform. Their difference is $u(1-v)$. For any fixed $R$ in $E$, the character $w\mapsto\chi(Rz_* w)$ is outside the band on $B_s/z_*$. Otherwise composing a fitting form with division by $z_*$ would give $\mathcal A_s$ since $|z_*|\ge c$. Apply (CC16) for this frozen character. For each **fixed** pair $d,r$ the modulus of the empirical average over $l,u,v$ is at most $3/M+2\varepsilon$. This last use of $l$ is a fresh uniform list index, independent of the product source. All generators, including every entry of this list, have already received their own exponent coordinates in (CC18). Hence the upper estimate applies after freezing $R$ and averaging over the entire list, including the indices with larger drops. Thus the left side of (CC21) is bounded above by $3/M+2\varepsilon<7\rho/8$, impossible.

We have proved that the discarded unnormalised mean has modulus below $a$ on every initial test. On $\mathcal A_s$ use the fitting forms for $U$ at their original word masses. Their total mass is at most one, their norms are at most $H_*/c$ and the error on every test is at most $a+2\pi\delta<\eta$. This is exactly (P1). The selected node can depend on the character, but all rotations, all reference lists and the cap precede it.

## 6. Counting the data

Apply the sampler once in (Y6), with $\eta=1/(256u)$. All logarithms in the count are to base two. The initial horizontal vectors have lengths in $[1/p,2]$, so here $c=1/p$. Put

$$
 Y_0=2^{X^{600}},\qquad h_0=2^{\lfloor Z/8\rfloor}.
 \tag{CC22}
$$

### 6.1. Entry and references

We have $a=1/(1024u)$, $J=2^{94}u^8$, $D_0=2^{95}u^8\le X^{14}$, $A\le X^{29}$ and $\rho_g^{-1}=2^{92}u^8\le X^{14}$. Thus (CC12)–(CC13) give

$$
 \rho^{-1}\le X^{42},\quad B,M\le X^{43},\quad
 \xi^{-1}\le X^{15},\quad r_*\le X^{16},\quad P_{\rm box}\le X^{30}.
$$

The grid parameters $p,T,N$ of (Y2) fit $X^{10}$. By (CC3), $\log C\le X^{431}$ and $\log L\le X^{516}$. The logarithms of $H_0,H_*,F,Q$ are at most $X^{432}$ by their formulas, including the factor $A^{D_0+1}$. The preliminary circle size in (Y6) is at most $2^{16}u(pH_*+1)$ and $d_{\rm in}$ is at most $10p^2$ times that size. Thus $\log d_{\rm in}\le X^{435}$. The reference length bound following (CC17) gives

$$
 \log |B_s|\le X^{452}.
$$

The list $X_{\rm line}$ of §4.2 has length at most $2M^3(1+2M^2)|B_s|$. Its entries have modulus at most $4pM^4$ by the chord determinant bound, since the descendants have length at most $2pM$. We can therefore take

$$
 b_z=D_0 CF\,|X_{\rm line}|,\qquad
 Z_z=4pM^4 A(AL)^{D_0}
$$

in (CC11), allowing padding. Consequently $\log b_z\le X^{454}$ and $\log Z_z\le X^{531}$. The parenthesis in $B_g$ has log at most $X^{533}$. Thus $\log B_g,\log b_g\le X^{548}$ by $D_0\le X^{14}$ and $|\mathcal P|\le J^2$. By (BB4), $t_0\le2^{X^{550}}$ throughout the tree.

### 6.2. All words and one common field

The number of nodes is at most $(1+2^{X^{550}})^{r_*}\le2^{X^{567}}$. The number of generators in (CC18) is at most this bound times $d_{\rm in}\max t_0$, hence at most $2^{X^{568}}$. Thus the word count $b_{\rm out}$ including the preliminary circle has

$$
 \log b_{\rm out}\le X^{435}+\log M+2^{X^{568}}\log(2P_{\rm box}+1)
 \le 2^{X^{570}}.
 \tag{CC23}
$$

Use $\mathcal S_{h_0}$ of §5 of the branching proof. A coordinate is the sum of at most $2^{h_0}$ outputs, each formed by continuing a common program of at most $h_0$ field operations and nonnegative square roots with at most $h_0$ further field operations **without** square roots. Then

$$
 \mathcal S_{h_0}^2\times D^{\,n-2}
 \ \subseteq\ \mathcal C_I^2\times D^{\,n-2}
 \tag{CC24}
$$

since $h_0+(h_0+1)2^{h_0}\le2^{2h_0}\le I$.

All the generators of (CC18), the tags and the preliminary circle have one common program of length at most $Y_0^{100}<h_0$. Here are details of the budget.

* The number of nodes, queries, empirical targets, tags, generators, references and real list entries is bounded individually by $Y_0$ by §6.1 and (CC23). All integer literals in (CC7)–(CC8), including the floors, are bounded in modulus by $Y_0$ since the parenthesis in $B_g$ bounds the absolute coefficient sum there. Integer literals and powers of units each cost at most $100(Y_0+1)$ operations. Each tag or preliminary rotation uses at most $100(Y_0+1)^2$ operations by half angles. The grid inputs of (Y6) use integers of modulus at most $p^2$ and square roots.
* Work in order of increasing depth. Each child reference in (CC17) uses one parent reference and a power of one parent generator. The real lists use at most one descendant multiplier and a two-chord equation per entry. Each $z_i$ uses the formula (CC7), each selected target uses at most $b_z+1$ input integers, and its unit $b(t)$ needs just field operations and a square root. The work per node fits $Y_0^{12}$, allowing separate loops over queries, targets, lists and literals. The monomial vectors of (CC11) are needed only to select the samples. Multiplication by the number of nodes and inclusion of all the preliminary operations fit $Y_0^{100}$. The finite searches for the empirical indices may take longer.

With these common registers each summand of (Y13) needs at most $Y_0^{12}<h_0$ field operations by powering and multiplication in (CC18). The number of summands is at most $2^{Y_0}\le2^{h_0}$ by (CC23). Thus (Y13) lies in the smaller set of (CC24). Equations (Y7)–(Y14) prove the chromatic and weighted conclusions of §1.

For (CC2), use (K12) and §6 of the compass proof with $I^6\le E_2(Z)$. For the smaller graph use §5.2 of the branching proof. Its degree bound $2^{h_0}$ is at most $E_2(Z)$ and its height and endpoint bound $2^{2^{12h_0^3}}$ is at most $E_3(Z)$ since $12h_0^3\le E_1(Z)$. The last $n-2$ coordinates need only the grid (Y2).

The inverse estimate used a finite moment calculation, an explicit grid and the same finite congruence induction as the matching-powers argument. All product estimates and tree choices are finite, with every rotation list given before testing the characters. Thus the proof has the same uniform arithmetic interpretation as (Y6)–(Y14).

## 7. Examples and the planar bound

The [radial compiler](../scripts/hn_compass.py) and [near-unit compiler](../scripts/hn_near.py) use `--chords` for (CC24). The optional program test checks the sufficient condition that the selected horizontal coordinates are each outputs of a prefix of length at most $h_0$. Each is then a sum with just one term. Comparing $8\lceil\log_2 l\rceil$ with $X^{1024}$ tests the cutoff for any positive program length $l$.

~~~console
cd research/hn-compass
python3 ../../scripts/hn_compass.py ../hn-radial/sphere3.json --chords --replay sphere3-chords.json
python3 ../../scripts/hn_compass.py ../hn-radial/spatial4.json --chords --program three-levels.json --test-nodes 1000 --replay spatial4-chords.json
python3 ../../scripts/test_hn_chords.py -v
~~~

The [first example](hn-compass/sphere3-chords.json) rules out six colours by the two marked tetrahedra. The [second](hn-compass/spatial4-chords.json) includes a nine-vertex graph on three levels with no four-colouring. The [tests](../scripts/test_hn_chords.py) cover both, the two-chord identity, the Gram margins, the denominator comparison, the top coefficients in (CC9) and the reduction in §3.4.

For a concrete planar consequence put $T_1=2$, $T_{j+1}=2^{T_j}$. Apply the [polynomial filling estimate](hadwiger-nelson-growth.md) through (GN17), with $L=T_7/2^{32}$, $q=\lceil(L-13)/2\rceil$ and $u=2^{q-6}$. Here $L$ is the shell depth, independent of the length in (CC3). Since $\log_2 Z\le1024L<T_7$, (CC24) gives fewer than $T_{11}$ vertices and the same bound for heights and isolating data, with degrees below $T_{10}$. The graph excludes five colours. This application also depends on the geometric argument of the cited notes. The general transfer needs only a supplied certificate.
