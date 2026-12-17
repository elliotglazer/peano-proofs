# Finite Fourier transfer with two layers of square roots

## Part I. The certificate and the graph

**Scope.** We give one finite transfer argument, uniform in dimension, number of labels and certificate. One construction retains the given configurations, with a common estimate for every character of the group of steps. For the graph bound a second construction uses only the dimension and one integer computed from the gap. It uses a single polynomial test for both kinds of averaging. All its nonrational coordinates are sums of products of radicals with bounded integer data.

### 1. The input

Use $e(t)=\exp(2\pi i t)$, $\Omega_n(t)=\mathbb E e(tX_1)$ for a uniform point $X$ on the unit sphere in $\mathbb R^n$, and

$$
 L(i,j)=\frac{k\,1_{i=j}-1}{k-1}.
$$

Thus $L$ is the Gram matrix of the unit vectors $\sqrt{k/(k-1)}(e_i-\mathbf1/k)$ in colour space.

A finite input consists of integers $n,k\ge2$, finite nonempty algebraic configurations $U_q\subset\mathbb R^n$, rational $A_q$ and symmetric rational matrices $S_q$ on them, rational $z,a$ and a rational $g>0$. It must pass the following tests. The first two are finite tables. Section 2 gives a finite check for the third, allowing an arbitrarily small increase of $z$.

$$
 A_q+\sum_{u,v\in U_q} S_q(u,v)L(c(u),c(v))\ge0
 \quad\text{for every }c:U_q\to[k],
\tag{1}
$$

$$
 z-\frac{a}{k-1}+\sum_q A_q\le-g,
\tag{2}
$$

$$
 F(t)=z+a\Omega_n(t)
       -\sum_{q,u,v}S_q(u,v)\Omega_n(|u-v|t)\ge0
       \quad(t\ge0).
\tag{3}
$$

All double sums are ordered and include the diagonal unless indicated. No sign is imposed on the coefficients in (3). A term taken once per unordered pair is split equally between its two matrix entries.

**Theorem 1.** From these data one can specify a finite set of algebraic points in $\mathbb R^n$ whose exact unit-distance graph has no proper $k$-colouring. This is one informal proof in $\mathsf{ACA}_0$, uniform in dimension, palette and input. The following bounds use only $n$ and $u$. Write $E_0(x)=x$, $E_{j+1}(x)=2^{E_j(x)}$. Put

$$
 \rho=\frac{(k-1)g}{ka},\qquad u=\lceil 1/\rho\rceil,\qquad
 X=65536+16n+u,\quad h=X^{2^{23}},\quad Z=16h.
 \tag{RG1}
$$

Indeed the constant assignments in (1) and the value at zero in (3) give $z+a+\sum_q A_q\ge0$. Subtraction of (2) gives $ak/(k-1)\ge g$, so $a>0$ and $0<\rho\le1$. One can use any integer $u\ge1/\rho$. Set $\delta=1/u$ and

$$
 p=2^{\lceil\log_2(2^{16}nu^2)\rceil},\qquad T=\lceil64\sqrt n\,u\rceil,
 \quad N=pT,\qquad D=\{j/p:0\le j<N,\ j\in\mathbb Z\}.
 \tag{Y2}
$$

Here is a graph generator using integers up to $2^h$ and two layers of square roots. Choose at most $h$ triples of integers $(m_i,a_i,b_i)$ and one denominator $d$, subject to

$$
 1\le m_i,d\le 2^h,\qquad |a_i|,|b_i|\le 2^h,\qquad
 s_i=\sqrt{m_i},\qquad r_i=\sqrt{a_i+b_i s_i}.
 \tag{RG2}
$$

Use nonnegative square roots. Omit triples giving a negative radicand. In dimension two require $b_i=0$ at every index. Form the monomials $M_\alpha$ obtained by choosing one of $1,s_i,r_i,s_i r_i$ at each index and multiplying, including the empty product. Use all planar points of the form

$$
 \left(\frac1d\sum_\alpha c_\alpha M_\alpha,\
       \frac1d\sum_\alpha c'_\alpha M_\alpha\right),
 \qquad c_\alpha,c'_\alpha\in[-2^h,2^h]\cap\mathbb Z .
 \tag{RG3}
$$

Let $\mathcal R_{n,h}$ be the union of these points over all choices of the triples and the denominator. Return the vertex set

$$
 \mathcal R_{n,h}\times D^{\,n-2},
 \tag{RG4}
$$

merging coincidences and joining every pair whose squared distance is exactly one. In dimension two only one layer of radicals is needed. In every dimension the last $n-2$ coordinates are dyadic. There is even a subset giving the same obstruction on which the triple list and denominator are fixed across all vertices.

| Object | Upper bound |
| --- | ---: |
| Number of vertices | $E_2(Z)$ |
| Degree of each coordinate | $E_1(Z)$ |
| Integer polynomial height and dyadic isolating data | $E_2(Z)$ |

Height bounds the absolute coefficients of an integer polynomial for the coordinate. The isolating data bound the absolute numerators and positive denominators of the two endpoints. For one colour the two points $0,e_1$ suffice.

Part II proves the common rotation statement and applies it directly. Part III proves the graph and weighted conclusions using a single list made from samplers for pairs. Parts IV–V prove the rotation lemma, and Part VI gives the counts and arithmetic justification. Part VII treats two labelled examples. Only the five-colour application needs the separate geometric inequality there. Frequencies are in turns unless angular units are specified.

#### The labelled input

In both comparisons with Davies specialize the forbidden distances to $\{1\}$ and use the rational coefficients and algebraic sites of our input. We compare the formulas only. No existence or converse theorem from the preprint is used.

For [Davies, Theorem 2.2](https://arxiv.org/html/2610.12301v1#S2) use a symmetric matrix $Z_q$ indexed by $U_q\times[k]$ whose quadratic form is nonnegative on all Boolean vectors. Set

$$
 A_q=k^{-2}\sum_{u,i,v,j} Z^q_{ui,vj},\qquad
 S_q(u,v)=k^{-2}\sum_{i,j}(k\,1_{i=j}-1)Z^q_{ui,vj}.
\tag{4}
$$

Evaluate the form on the indicator of an assignment after a uniform permutation of the $k$ labels. At equal labels the two indices are a uniform equal pair, and at distinct labels a uniform ordered distinct pair. The expectation is exactly (1). The two other tests are the scalar objective and the Fourier side of Davies. In particular this proof allows constraints checked on whole labelled assignments, including ones which have no interpretation as an upper bound for the density of one colour. Part VII gives direct rational coefficients for the five-colour test.

The density input of [Davies, Theorem 2.1](https://arxiv.org/html/2610.12301v1#S2) is also covered. For a density certificate with coefficients $z_0,a_0$ and Boolean-dual matrices $Z_q$ on just the sites, use the nonnegative sum of the $k$ class forms, namely $\sum Z_q(u,v)1_{c(u)=c(v)}$. This gives $A_q=\sum Z_q/k$ and $S_q=(k-1)Z_q/k$. Scale $z_0,a_0$ by $(k-1)/k$ as well. The new Fourier side is the old one times $(k-1)/k$, and the objective is $z_0-F_{\rm old}(0)/k\le z_0-1/k$. Thus an upper bound strictly below $1/k$ suffices.

### 2. The radial condition as a finite test

Collect the nonconstant terms of (3) as

$$
 F(t)=c_\infty+\sum_{w\in W}c_w\Omega_n(|w|t),\qquad
 c_\infty=z-\sum_q\operatorname{tr} S_q .
$$

Use the list $W$ consisting of $e_1$ and all ordered nonzero configuration differences, allowing repetitions and zero coefficients. Choose rational bounds $0<m\le1\le B$ with $m\le|w|\le B$ by algebraic comparisons. Put

$$
 C\ge1+|a|+\sum_{q,u,v}|S_q(u,v)| .
$$

In particular $\sum|c_w|<C$. A larger rational upper bound for $C$ may always be used. The one-coordinate law has vanishing odd moments and even moments

$$
 \beta_{n,j}=\prod_{l=0}^{j-1}\frac{2l+1}{n+2l}.
\tag{5}
$$

For $n\ge2$ it has density proportional to $(1-x^2)^{(n-3)/2}$ on $[-1,1]$. Substitution $x=\sin u$ and integration by parts give (5). These formulas can be used throughout as the one-variable definition of $\Omega_n$. We record two estimates

$$
 |\Omega_n(s)-\Omega_n(t)|\le 8|s-t|,\qquad
 |\Omega_n(t)|\le 32n/\sqrt t\quad(t\ge1).
\tag{6}
$$

The first is the derivative bound. For $n\ge3$ the density is unimodal, with maximum at most $n$, as seen by integrating over $[-1/n,1/n]$ where the unnormalised density is at least $1/2$. Integration by parts on the two halves with the total variation bound gives the second inequality. For $n=2$ use the circle bound in Part III. In particular (3) implies $c_\infty\ge0$.

Here is one deterministic finite verification procedure. If the supplied margin is $g_0$, put $\sigma=\min(g_0,1)/16$. Allow $z$ to increase by $4\sigma$, leaving $g=g_0-4\sigma>0$ in (2). Use the original $C$, unchanged by this increase. Verify the new constant term is at least $2\sigma$. Beyond

$$
 T_0=\left\lceil m^{-1}(32 n C/\sigma)^2\right\rceil
$$

the sum of the tails is at most $\sigma$. On $[0,T_0]$ use a rational mesh of maximum spacing $\sigma/(8BC)$ including the endpoints. At the nodes verify that a rational lower enclosure of width at most $\sigma$ of the new $F$ is at least $2\sigma$. Interpolation by (6) then leaves a positive margin. Every original input satisfying (3) passes these tests after the indicated increase. An exact direct proof of (3) may instead keep the stated $z,g$. When relying on the finite check alone, use the adjusted $z,g$ in all conclusions, in particular when computing $u$ in (RG1). The check need not certify (3) for the unadjusted $z$.

To implement the enclosures, approximate the arguments $2\pi |w|t$ by rationals within $\sigma/(16C)$ by bisection and the alternating arctangent series. Use the cosine Taylor polynomial integrated by (5), with degree at least $64(BT_0+1)+64C/\sigma$ rounded up to an even integer. The remainder is bounded by $(8BT_0+1)^{d+1}/(d+1)!$ for degree $d$, using $(d+1)!\ge((d+1)/3)^{d+1}$. The argument perturbation costs at most its size and the resulting total enclosure can have width $\le\sigma$. This avoids testing an unbounded universal condition as part of the finite input.

#### Approximating a strictly gapped real input

A strictly gapped finite system with real sites and scalar entries can also be approximated by one of the stated input type if certified approximations to these data are given and the original inequalities are known. If sites are repeated, require their coincidence partition as data. Merge the equal sites first, adding the matrix entries over the corresponding fibres. Assume the distinct roles of each remaining configuration have known positive separation or certified approximations witnessing it. To see this, take a rational lower bound $g_0>0$ for the strict gap and $\eta=\min(g_0,1)/16$. Approximate the scalar entries, keeping symmetry, with rational error budgets of total at most $\eta$, counting the ordered matrix entries. For each $q$ increase the approximated $A_q$ by the budget for that constant and its matrix. This preserves (1) as $|L|\le1$. Choose a rational $C$ as in §2 using the original entries. Choose rational approximations to the sites so that every nonzero distance changes by a relative amount at most $(\eta/(2C))^2$. This is possible using a positive lower bound for the finitely many original nonzero distances. The diagonal terms stay fixed in radius. By (B2) the total radial error from the distance changes with the original coefficients is at most $\eta$, and the scalar rounding costs at most another $\eta$. Increase the approximated $z$ by $2\eta$. The objective has moved upwards by at most $4\eta$, leaving at least $3g_0/4$. Apply the theorem to the resulting rational data and gap, with any further change from the finite radial check included. This remark addresses graph extraction only. The exact common rotation statement in Part II concerns the algebraic sites it is given.

### 3. The rational test used by the executable examples

The [radical compiler](../scripts/hn_radicals.py) uses the following alternative finite check in [the radial verifier](../scripts/hn_transfer.py). It also accepts raw terms of the form $w\,1_{c(u)=i}1_{c(v)=j}$, with constant terms and terms in $L$. Test each original local sum on all assignments **before** averaging over permutations. By the same calculation as (4) a raw term adds $w/k^2$ to $A$ and $(k1_{i=j}-1)w/k^2$ to the total pair coefficient. A pair term entered once contributes once to the radial sum. Coincident positions can be merged after testing, since the assignments constant on their fibres were included.

Write $\Phi_n(x)=\Omega_n(x/(2\pi))$ and collect the symbol as $z_\infty+\sum_j w_j\Phi_n(d_j x)$ with all $d_j>0$, absorbing zero radii in $z_\infty$. The optional increase of $z$ is subtracted from the objective gap. Distances are computed from coordinates given in a single real algebraic embedding, with the root and sign tests of Appendix A. By interval evaluation of each squared distance and outward dyadic rounding obtain $0<l_j\le d_j\le u_j$. Set $q_j=d_j^2,e_j=0$ for an exact rational squared distance, or $q_j=l_j^2,e_j=u_j-l_j$ otherwise. Thus $|d_j-\sqrt{q_j}|\le e_j$.

For a nonempty sum require $z_\infty>0$. With $C'=\sum|w_j|$, $A'=\sum|w_j|/l_j$ take a positive integer cutoff $T$ satisfying

$$
 T\ge\begin{cases}
 \max\{6/\min l_j,\ 16C'A'/(25z_\infty^2)\}&n=2,\\
 A'/z_\infty&n=3,\\
 2nA'/z_\infty&n\ge4 .
 \end{cases}
 \tag{RG8}
$$

For $n=2$ we have $|\Phi_2(x)|\le4/(5\sqrt x)$ for $x\ge6$. Indeed in the energy calculation of Part III, §3 the sums at six through indices 13 and 14 give $|J(6)|\le150646/10^6$, $|J'(6)|\le276684/10^6$. Use terms $(-9)^j/(j!)^2$ and those terms times $j/3$, respectively. Alternation bounds both remainders. The first decreasing energy at six is bounded by

$$
 6\left[\left(\frac{276684+150646/12}{10^6}\right)^2
   +\frac{145}{144}\left(\frac{150646}{10^6}\right)^2\right]<16/25.
$$

Use $(\sum|w_j|/\sqrt{l_j})^2\le C'A'$. In dimension three use $|\sin x/x|\le1/x$. Above three use the variation bound $2n$ in §2 in angular units. These prove the tail claim. If the sum is empty it suffices to test the constant.

Use the mesh $x=iT/N$ for $0\le i\le N$. At each node replace $d_j$ by $\sqrt{q_j}$ and use the cosine series from (5), starting at $a_0=1$ with $a_{l+1}=-q_j x^2 a_l/(2(l+1)(n+2l))$. Choose even $L\ge2$ with $T^2 q_j\le2(L+1)(n+2L)$ for all terms. For positive weights truncate through $L-1$, for negative weights through $L$. The first omitted contribution is nonnegative and the successive omitted magnitudes decrease. This yields a rational lower polynomial evaluated using integer arithmetic. Require the least node value, including the constant, to be at least

$$
 T\sum_j |w_j|e_j+\frac{T^2}{8N^2 n}\sum_j |w_j|u_j^2 .
 \tag{RG9}
$$

The two terms pay for the distance error by $|\Phi_n'|\le1$ and the chord interpolation error by $|\Phi_n''|\le1/n$ from (5). The interpolation argument is detailed in Part VII, §1. This proves (3) for the accepted, possibly adjusted data.

These checks give sufficient conditions. The finite method of §2 applies throughout the theorem. A software limit on work or an unsuccessful mesh check gives no colouring conclusion. For an accepted certificate, only $n$ and the integer $u$ computed from the final gap are used in the graph formula. The enormous integers $h,2^h$ need only be specified by their expressions.

## Part II. Controlling every character

Write $e(s)=\exp(2\pi i s)$ and $\|s\|_{\mathbb T}=\operatorname{dist}(s,\mathbb Z)$. Identify the algebraic plane with $E[i]$ where $E=\mathbb R_{\rm alg}$. A character is a homomorphism of additive groups to the unit circle. A frequency on the plane is an ordinary real linear form $\xi$, with norm the Euclidean dual norm. Errors in phases are measured in turns, and errors in complex values in absolute value.

**Planar lemma.** Fix $0<\eta<1$ rational. There is an explicit integer $H_*(\eta)$ with the following property. Given a nonempty finite list $D$ of nonzero algebraic plane vectors of lengths at least $c>0$, construct a uniform multiset of algebraic rotations $U_b$. For every character $\chi$ there is a finite nonnegative combination of ordinary characters of total weight at most one, allowing the empty sum, satisfying

$$
\left|\mathbb E_b\chi(U_b z)-\sum_l p_l e(\xi_l z)\right|\le\eta
\quad(z\in D),\qquad \|\xi_l\|\le H_*(\eta)/c.
\tag{P1}
$$

The weights and frequencies are common to all entries of $D$. Only the lower length bound enters the frequency cap. Part V gives a word count using the field data of the probes. A character on the algebraic numbers occurring in the construction suffices, after extending it to their rational linear span as explained in §2. The construction and proof are in Part V.

**Theorem 2.** Given $n\ge2$, the list $W$ as above and $0<\epsilon<1$ rational, construct a finite probability on exact algebraic rotations $R\in\mathrm{SO}(n)$ and an explicit $T$ such that for **each** character $\chi$ of the additive group generated by the $Rw$ there are finitely many $p_l\ge0$ and $0\le t_l\le T$, common to the whole list, with

$$
 \sum_l p_l\le1,\qquad
 \max_{w\in W}\left|\mathbb E_R\chi(Rw)
       -\sum_l p_l\Omega_n(t_l|w|)\right|\le\epsilon .
\tag{7}
$$

Consequently, for every such character,

$$
 c_\infty+\operatorname{Re}\mathbb E_R\sum_w c_w\chi(Rw)
 \ \ge\ (1-\sum_l p_l)c_\infty+\sum_l p_l F(t_l)-\epsilon C
 \ \ge\ -\epsilon C .
\tag{8}
$$

Missing mass is allowed precisely because every nonzero spherical term tends to zero at infinity. A separate approximant for each displacement would give no such signed inequality.

**Why the rotations are ordered.** In dimension three the construction is $R=U_{12}U_{23}S$. First prepare an algebraic sample $S$ for the whole sphere at bounded frequencies. Construct the $yz$ rotations for the $yz$ projections of $Sw$. Then construct the $xy$ rotations for the $xy$ projections of *all* $U_{23}Sw$. In the proof average $U_{12}$ first. Its retained terms have ordinary $x,y$ frequencies and an arbitrary $z$ character. Now average $U_{23}$, allowing the $y$ frequency to be replaced. The $x$ frequency is unchanged. This gives bounded ordinary frequencies in all three coordinates before $S$ is averaged. The overlap is useful precisely because the planar statement accepts **every** character, including a product of an ordinary and an arbitrary character. No interchange of the two rotation matrices is used.

[Davies, §§5–7](https://arxiv.org/html/2610.12301v1#S5) obtains lattice transfer in dimension four and above by different arithmetic estimates. The following construction is proved within this paper. The two-chord proof in Part V uses the cyclic averaging idea of Benjamin Przybocki, *A finite construction of a six-chromatic unit-distance graph* (November 2026 manuscript), Appendix A. It replaces the arithmetic on lengths by a polynomial test on the line. Compare the height-compensation step of [Koshelev, Kupavskii and Voronov, §5](https://arxiv.org/html/2610.18907v1#S5). In particular a common scalar complex phase on several coordinates would not supply the sphere sample used below.

### 1. A finite spherical quadrature

Let $H_*(\eta)$ be (WI18) in Part V, with frequencies measured in turns. Fix, **in this order**,

$$
 r=\lceil 2^{12} n^3/\epsilon^2\rceil,\qquad
 c=m/(2r),\qquad \eta=\epsilon/(8n),\qquad
 H=H_*(\eta)/c,\qquad T=nH,
$$

$$
 D=2r+\lceil64B(T+1)\rceil+\lceil64/\epsilon\rceil .
\tag{9}
$$

The planar cap is independent of the list to which the planar lemma will later be applied. This fact prevents circular dependence of $D$ on the size of the quadrature.

In dimensions $d=2,\ldots,n$ form the monic polynomial of degree $D+1$ orthogonal to the powers through degree $D$ for the one-coordinate law (5) in dimension $d$. Its coefficients solve a rational linear system. The Gram matrix is positive definite by integrating a nonzero polynomial square. The polynomial has $D+1$ distinct internal real roots, since otherwise multiplication by the polynomial of its internal sign changes gives a lower-degree test whose product with it has one strict sign on a subinterval and constant weak sign throughout. Use the roots as nodes and integrate their Lagrange polynomials to obtain weights. Division by the orthogonal polynomial proves exactness through degree $2D+1$, and testing the squared Lagrange polynomials gives strictly positive weights. All data are algebraic.

Starting from uniform signs $V_1$, form $V_d=(s,\sqrt{1-s^2}V_{d-1})$ with independent $s$ sampled from this quadrature. It integrates all sphere polynomials through degree $D$. Indeed terms with an odd exponent vanish by symmetry, and the even moments follow inductively from

$$
 \mathbb E s^{2h}(1-s^2)^l
      =\frac{(1/2)_h((d-1)/2)_l}{(d/2)_{h+l}},
$$

where $(x)_j=x(x+1)\cdots(x+j-1)$. This identity follows by integration by parts or polynomial expansion of (5). In particular the multinomial formula gives $\mathbb E(a\cdot V_d)^{2j}=\beta_{d,j}|a|^{2j}$ for $2j\le D$.

Construct $S_2$ with columns $V_2$ and its positive quarter turn. For $d\ge3$ take a new independent $v=V_d$ and the rotation

$$
 Q_v=\left(I-2\frac{(e_1-v)(e_1-v)^t}{|e_1-v|^2}\right)
       \operatorname{diag}(1,-1,1,\ldots,1),\qquad
 S_d=Q_v(1\oplus S_{d-1}).
$$

Here $v\ne e_1$ since all first-coordinate nodes are internal, and $Q_ve_1=v$. For all $a,w$ the moments of $a\cdot S_d w$ through degree $D$ are those of $|a|\,|w|X_1$ in dimension $d$. For $d=2$ the scalar is a linear form in $V_2$ of the stated norm. For the induction write $w=(w_1,w')$. The conditional moment of order $j$ is

$$
 \sum_{2l\le j}\binom j{2l}(w_1 a\cdot v)^{j-2l}
 \beta_{d-1,l}|w'|^{2l}\big(|a|^2-(a\cdot v)^2\big)^l .
$$

This is a polynomial in $a\cdot v$ of degree at most $j$. The denominator in $Q_v$ has disappeared. For $j=2h$ the integrated coefficient of $|a|^{2h}w_1^{2h-2l}|w'|^{2l}$ is $\binom{2h}{2l}(1/2)_{h-l}(1/2)_l/(d/2)_h=\binom hl\beta_{d,h}$, and for odd $j$ the integral vanishes. This proves the assertion without a group integration theorem.

Write $S=S_n$. Its support has at most $Q=2^{n-1}(D+1)^{n(n-1)/2}$ elements. Two consequences of the moment identity are

$$
 \left|\mathbb E_S e(a\cdot Sw)-\Omega_n(|a|\,|w|)\right|
 \le 2(2\pi T B)^{D+1}/(D+1)!<\epsilon/8
 \quad(|a|\le T,\ |w|\le B),
\tag{10}
$$

and, for each fixed $w\in W$,

$$
 \Pr_S\{\text{some }|(Sw)_i|< c\}\le 2n\sqrt{n/(n+2r)}<\epsilon/16 .
\tag{11}
$$

For (10) use Taylor's formula and the factorial bound from Part I, §2. For (11) put $x=(Sw)_i/|w|$ and apply Markov to $(1-x^2)^r$. On the exceptional strip this is at least $(1-1/(4r^2))^r\ge1/2$. Its expectation is $\prod_{l<r}(n-1+2l)/(n+2l)$, whose square is at most $n/(n+2r)$ by comparing consecutive factors. Take a union bound over the coordinates. The exceptional set may depend on $w$.

### 2. The overlapping plane averages

A pair $(S,w)$ is good if every coordinate has modulus at least $c$ after applying $S$. Take planes $P_j=(j,j+1)$ for $1\le j<n$. Construct independent planar lists $U_j$ for $j=n-1,n-2,\ldots,1$. Use the planar lemma (P1) with tolerance $\eta$ on the list

$$
 \operatorname{proj}_{P_j}(U_{j+1}\cdots U_{n-1}Sw)
\tag{12}
$$

over **all good pairs and all words of the already constructed lists**. Coordinate $j$ has not yet moved, so every projection has length at least $c$. Use the identity on an empty list. Set $R=U_1\cdots U_{n-1}S$.

A lattice character in (7) can be used on the ambient additive vector space required by these tests. Here are finite details. Take a rational basis of the span of the finitely many vector generators, or a number field containing all required coordinates. Compute an integral basis of the generated group by clearing denominators and using integer row operations. The reduction in Part VI §3 computes a basis of the actual subgroup, including when it has finite index in a larger lattice of the same rank. Its basis vectors are rationally independent. Lift the character values on that basis to real phases and extend the resulting rational-linear functional to the ambient rational vector space by completing the basis. Exponentiate it. The ambient space can be taken to be $K^n$ for a single finite real number field $K$ containing all the finitely many algebraic phase arguments from Part V, including the entries of the normalising quotients, all word rotations and all sums and products used as phase arguments. Equivalently one can first work with a character on the algebraic points. No continuity in physical space is asserted.

For a fixed character split it into its coordinate characters, using additivity. Keep a good pair fixed and average $U_1$ first. The factor from the two moving coordinates in (12) can be replaced with error at most $\eta$ by a subprobability mixture of ordinary two-dimensional characters of norm at most $H$. The remaining character has modulus one and is unchanged. The same mixture works for every good pair and every suffix word. In each term repeat with $U_2$ and continue in increasing $j$. On a repeated coordinate the current character is whatever the preceding operation produced. It is a permissible input to the next application. At step $j$ an ordinary frequency for coordinate $j$ is final, since later rotations act only on indices $>j$. The total retained mass never exceeds one.

At the end, for a single collection $p_l,a_l$, independent of $S,w$ on all good pairs,

$$
 \left|\mathbb E_{U_1,\dots,U_{n-1}}\chi(U_1\cdots U_{n-1}Sw)
         -\sum_l p_l e(a_l\cdot Sw)\right|\le(n-1)\eta ,
 \quad \|a_l\|\le\sqrt n H\le T .
$$

For a bad pair use the bound two on this difference. Now average the same mixture over the **original** law of $S$, applying (11) separately for each $w$, then (10) to each term. The total error is at most $(n-1)\eta+2\epsilon/16+\epsilon/8<\epsilon$. This proves (7) with $t_l=|a_l|$. In particular no change of measure depending on the tested coefficient is hidden in this step.

The weights are algebraic. If uniform word weights are desired for the entire sampler, run (7) with tolerance $\epsilon/2$ and round the $Q$ weights of $S$ to multiples of $1/\lceil 8Q/\epsilon\rceil$ by rounding down and distributing the leftover units. This costs at most $\epsilon/4$ in sum norm. The graph uses only the support, so in what follows we can keep the original weights.

### 3. A graph retaining the original configurations

Use the rotation distribution of Theorem 2 with

$$
 \epsilon=\min(1/8,g/(8C)),\qquad
 b=1+\lceil8C/g\rceil .
$$

Form the finite list $\mathcal A$ consisting of $0$ and every $Ru$ for $u\in\bigcup_q U_q\cup\{e_1\}$. Repetitions need not be removed. Let $\lambda$ be the convolution of the uniform distributions on $0,s,\ldots,(b-1)s$ for $s\in\mathcal A$. Return the set

$$
 V=\operatorname{supp}\lambda+\mathcal A ,
\tag{13}
$$

with all edges of squared distance exactly one. The use of the convolution is adapted from Przybocki, §1. It avoids bounding the integer coordinates of all steps in a lattice basis. Translating one factor by its step gives $\|\lambda-\lambda(\cdot-s)\|_1\le2/b$ for each $s\in\mathcal A$.

Suppose $V$ has a proper colouring. Extend its unit simplex vectors $v(x)$ arbitrarily by unit simplex vectors outside $V$ in the generated group. Put $f(x)=\sqrt{\lambda(x)}v(x)$ and let

$$
 K(d)=\sum_x\langle f(x),f(x+d)\rangle,\qquad K(0)=1.
$$

By finite Fourier transformation $K$ is a convex combination of real parts of characters on all the required differences simultaneously. To see this in purely finite terms, choose an integral basis of the finitely generated group of $\mathcal A$. Reduce the coordinates modulo an integer larger than twice the maximum coordinate magnitude of $\operatorname{supp}\lambda-\operatorname{supp}\lambda$ and the tested differences, plus one. No false equality between such a difference and a test is introduced. Put $f$ on that finite torus by zero extension. Orthogonality and Parseval give weights $\|\widehat f(\chi)\|^2$ of sum one with the unitary normalisation. Every torus character pulls back to the group and restricts to the group in (7). Hence by (8),

$$
 z+a\mathbb E_R K(Re_1)
 -\mathbb E_R\sum_{q,u,v} S_q(u,v)K(R(v-u))\ge-\epsilon C .
\tag{14}
$$

For shifts $s,t\in\mathcal A$, the difference between $K(t-s)$ and

$$
 \sum_x\lambda(x)\langle v(x+s),v(x+t)\rangle
$$

is at most $4/b$. Indeed after changing variables the first expression uses the weight $\sqrt{\lambda(x+s)}\sqrt{\lambda(x+t)}$. The geometric mean lies between its two arguments, so $|\sqrt{pq}-r|\le |p-r|+|q-r|$ for nonnegative $p,q,r$. Sum with $r=\lambda(x)$ and use the two shift estimates. All the new sampled points are in (13).

For $s=0,t=Re_1$ the translated mean is exactly $-1/(k-1)$. For the other terms, apply (1) to the assignment $u\mapsto c(x+Ru)$ with the **same** $x,R$ at all sites of a configuration. Thus the left side of (14) is at most $-g+4C/b$. This contradicts (14) since $\epsilon C+4C/b<5g/8$. The argument never periodises a putative colouring and has no improper wrap edges.

For this alternative output let $P$ count the occurrences in $\mathcal A$. The cardinality is at most $P b^P$. One can recursively bound $P$ using the list count after (WI23), starting from the quadrature and forming the suffixes in (12). The bounds of Theorem 1 use the separate construction below.

## Part III. Two coordinates and a finite grid

### 1. Periodic tests and a finite formula for their means

Write $m_k(H)$ for the minimum weight of monochromatic edges under $k$-colourings, with weights adding to one and with the uniform distribution for unweighted graphs. An edge always has Euclidean length one.

Use a periodic grid with integer period $T\ge1$, $p\ge1$ cells per unit length and $N=pT$. A table $f$ on $(\mathbb Z/N)^n$ colours $x\in\mathbb R^n$ by $f(\lfloor px\rfloor)$. The agreement probability at displacement $y$ with a uniform starting point in a period is

$$
 P_f(y)=\Pr_{q,r}\{f(q)=f(q+\lfloor r+py\rfloor)\},
\tag{U2}
$$

where $q$ is uniform on the table and $r$ is independent uniform on $[0,1)^n$. This is a finite formula. In each coordinate use the two adjacent integers to $py_i$ with probabilities from its fractional part, independently. Let $\mu(f)$ be its spherical mean for $|y|=1$ and let $\mu_{n,k}$ be the infimum over these tables and all $p,T$. The following explicit evaluation of the mean will also prove the certificate lower bound.

Let $L(i,j)=(k1_{i=j}-1)/(k-1)$, the inner product of the unit simplex vectors $v_i,v_j$. For any integer $m\ge1$ lift the table to

$$
 F_m(z)=v_{f(\lfloor z/m\rfloor)}\quad(z\in(\mathbb Z/(Nm))^n),\qquad
 K_m(h)=\mathbb E_z\langle F_m(z),F_m(z+h)\rangle .
$$

The finite Fourier transform gives masses $b_\xi\ge0$ summing to one on centred representatives $|\xi_i|\le Nm/2$, choosing just one representative at a tie. Namely take squared norms of the Fourier coefficients with averaging normalisation. Then

$$
 K_m(h)=\sum_\xi b_\xi\operatorname{Re} e(\xi\cdot h/(Nm)),
 \qquad
 \sum_\xi b_\xi |1-e(\xi_i/(Nm))|^2\le4/m .
\tag{U3}
$$

Here $e(t)=\exp(2\pi i t)$. The second inequality is Parseval for the first difference in coordinate $i$, nonzero only across a cell boundary. Since $|1-e(t)|\ge4|t|$ for $|t|\le1/2$, the mean square of $\xi_i/(Nm)$ is at most $1/(4m)$.

Put $h_m(y)=\lfloor mpy\rfloor$ and $P_m^*(y)=\sum b_\xi\operatorname{Re} e(\xi\cdot y/T)$. Coordinatewise the error in $h_m(y)-h_m(x)-mp(y-x)$ is less than one. Thus Cauchy–Schwarz in (U3) gives, uniformly in $x,y$,

$$
 |K_m(h_m(y)-h_m(x))-P_m^*(y-x)|
 \le \pi n/\sqrt m .
\tag{U4}
$$

For $x=0$ the first term is the simplex version of (U2) with $r$ on the mesh $0,1/m,\ldots,(m-1)/m$. Indeed $\lfloor (j+\lfloor m u\rfloor)/m\rfloor=\lfloor j/m+u\rfloor$ for an integer $j$. At most $1/m$ in probability per coordinate changes from continuous $r$, at cost at most two in the inner product. Therefore

$$
 \left|P_f(y)-\frac1k-\frac{k-1}{k}P_m^*(y)\right|\le
 \beta_m=\frac{4n}{\sqrt m}+\frac{2n}{m}.
\tag{U5}
$$

For the spherical mean replace each exponential in $P_m^*$ by $\Omega_n(|\xi|/T)$. Applying the estimate **before** scaling to probabilities gives

$$
 \left|\frac{k\mu(f)-1}{k-1}-\sum_\xi b_\xi\Omega_n(|\xi|/T)\right|\le\beta_m .
$$

This can be taken as a Cauchy definition. To compare two approximations use one finite rotation quadrature from Part II, §1 accurate on both lists, and apply the simplex estimate before rescaling in (U5) to each of its unit directions. The error between the two radial expressions is at most the sum of the two $\beta$'s plus arbitrarily small quadrature errors. This also proves that the mean lies between any pointwise bounds for $P_f$ on the sphere. No regularity of sets of arbitrary colours is used.

### 2. Every certificate bounds every periodic mean

The all-equal assignments in (1) and (3) at zero imply $z+a+\sum_q A_q\ge0$. Subtract (2) to obtain $ak/(k-1)\ge g>0$.

For a rotation $S$, evaluate the local tests on $u\mapsto f(\lfloor (z_0+h_m(Su))/m\rfloor)$, with $z_0$ uniform on the lifted torus and group addition before taking the quotient. Average in $z_0$. Then the expression

$$
 z+aK_m(h_m(Se_1))-
 \sum_{q,u,v} S_q(u,v)K_m(h_m(Sv)-h_m(Su))
\tag{U6}
$$

is at most $-g+a(K_m(h_m(Se_1))+1/(k-1))$. By (U4) we may replace its correlations by $P_m^*$ on the corresponding rotated differences at cost at most $4nC/\sqrt m$, where $C\ge1+|a|+\sum|S_q(u,v)|$. Average over a finite rotation quadrature of precision $\zeta$ for all the frequencies and differences. A Taylor degree as in (9)–(10) suffices with frequency cap $nmp$ and an upper bound for the lengths. The new averaged expression is within $\zeta C$ of $\sum b_\xi F(|\xi|/T)\ge0$ by (3).

The averaged unit correlation in the upper bound for (U6) is within $4n/\sqrt m+\zeta+\beta_m$ of $(k\mu(f)-1)/(k-1)$, using the simplex estimate preceding (U5). Consequently

$$
 \frac{ak}{k-1}\mu(f)
 \ge g-C(4n/\sqrt m+\zeta)-a(4n/\sqrt m+\zeta+\beta_m).
\tag{U7}
$$

Taking $m$ large and $\zeta$ small proves $\mu(f)\ge\rho$. This is an explicit finite contradiction against any proposed strict shortfall. For instance both error terms together are at most $C(14n/\sqrt m+2\zeta)$. The use of the full certificate in these auxiliary estimates has no effect on the graph parameters.

### 3. Two bounds for the spherical multiplier

In angular units let $J(x)=\Omega_2(x/(2\pi))$. We use

$$
 xJ(x)^2\le2/3,\qquad \sqrt{x}|J'(x)|\le1 \quad(x>0).
\tag{B1}
$$

Here is a rational proof. Put $v=\sqrt x J(x)$ and $q=1+1/(4x^2)$. The circle series $J(x)=\sum_{j\ge0}(-x^2/4)^j/(j!)^2$ gives $v''+qv=0$. Two energies move in opposite directions,

$$
 (v'^2+qv^2)'=q'v^2\le0,\qquad
 (v^2+v'^2/q)'=-q'v'^2/q^2\ge0 .
$$

At $x=3$ the partial sums through indices 6 and 7 enclose both series for $J,J'$ by alternation. They give $|J(3)|<261/1000$, $|J'(3)|<340/1000$. Hence the first energy at 3 is at most

$$
 3\left[\left(\frac{340}{1000}+\frac{261}{6000}\right)^2+
       \frac{37}{36}\left(\frac{261}{1000}\right)^2\right]<\frac23 .
$$

For $x\le3$ use the monotonicity of the second energy, and for $x\ge3$ that of the first. This gives $v^2+v'^2/q<2/3$ everywhere. For $x\ge1$ apply Cauchy–Schwarz to $\sqrt x J'=v'-v/(2x)$, whose square is at most $(2/3)(q+1/(4x^2))\le1$. For $x<1$ use $|J'|\le1$ by the integral.

For every $n\ge2$ this gives

$$
 \sup_{t\ge0}|\Omega_n(rt)-\Omega_n(t)|
 \le 2\sqrt{|r-1|}\qquad(1/2\le r\le2).
\tag{B2}
$$

Indeed $|J(rx)-J(x)|$ is bounded by both $\sqrt2|r-1|\sqrt x$ and $(1+\sqrt2)/\sqrt x$ for $x>0$. Their geometric mean suffices. Average the result over the projected radii in the first two coordinates, since conditional on the projected radius its direction is uniform. Equivalently use (5) and the binomial expansion on even moments, followed by the bounded Taylor remainders from Part I.

### 4. A planar list for every vertical displacement

Take any integer $u\ge1$ and $\delta=1/u$. Use the parameters of (RG1) and (Y2) at this value of $u$. We show that the graph of Theorem 1 works as soon as $\mu_{n,k}\ge\delta$. This applies by (U7) for the certificate choice of $u$. A subset of the displayed vertex set will carry a rational probability on its exact unit edges, independent of the palette, with minimum monochromatic fraction $m_k$ satisfying

$$
 m_k\le\mu_{n,k}\le m_k+5\delta/32 .
 \tag{Y5}
$$

The proof uses a single planar list. Below $h$ in a step $(h,v)$ denotes its horizontal vector, distinct from the size parameter of (RG1). Each approximate step and its exact replacement have identical vertical components. Hence their vertical phases agree even for a character discontinuous on physical space.

Use the following pairs of nonzero plane vectors, of lengths in $[1/p,2]$, in complex notation.

$$
 z_1=(a+\mathrm i b)/p,\qquad z_2=\sqrt m/p,\qquad
 |a|,|b|\le p,\quad (a,b)\ne(0,0),\quad 1\le m\le p^2 .
 \tag{WI16}
$$

The three parameters are integers. In dimension two take only $m=p^2$. In higher dimensions the second entries include every positive radius needed to complete an integral vertical displacement divided by $p$ to length one. There are at most $(2p+1)^2p^2\le10p^4$ pairs.

Take $\eta=\delta/256$ and let $H_c=p H_*(\eta)$ be the cap of (P1) for $c=1/p$. Use the rational circle rotations $\mathcal S$ of Part VI, §1.1. For all $|z|\le2$ and $\|\xi\|\le H_c$ their mean of $e(\xi(Sz))$ is within $3/(1024u)$ of $\Omega_2(\|\xi\||z|)$. This preliminary list is chosen before the next step.

For each pair apply (P1) to the list of $S z_1,S z_2$ over all $S\in\mathcal S$. Compose a uniform draw of the returned rotation on the right with an independent uniform $S$. Use the product over **all pairs** of these independent rotations, obtaining one list $U_1,\ldots,U_b$ with multiplicities. This list has the following property. For every plane character $\chi_h$ and each pair there is one list $a_l\ge0,\sum_l a_l\le1$, $0\le t_l\le H_c$ such that

$$
 \left|\mathbb E_i\chi_h(U_i z)-\sum_l a_l\Omega_2(t_l|z|)\right|
 \le\delta/128\qquad(z=z_1,z_2).
 \tag{Y6}
$$

Indeed freeze the other pairs. Plane rotations commute, so their product just precomposes the character. In the chosen pair the same mixture from (P1) applies to all $S z_1,S z_2$ before averaging over $S$. Take $t_l$ to be the norms of its frequencies. The two errors total at most $\delta/256+3/(1024u)<\delta/128$. Now average the resulting mixtures over the frozen products. A character on the group of the tests can be extended as in Part II, §2.

The list of actual rotations is the same for all pairs. The approximating mixture in (Y6) can depend on the pair. This suffices because the next comparison uses exactly two horizontal probes with the same vertical displacement. The signed sum in (8) requires the common mixture for the whole input established in Part II.

### 5. Exact steps at a fixed vertical displacement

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

Whenever $h\ne0$ and $|v|<1$, put $z_v=(\sqrt{1-|v|^2},0)$. Thus $h,z_v$ are a pair from (WI16) since $p^2(1-|v|^2)$ is a positive integer, equal to $p^2$ in dimension two. Compare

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

Indeed $\big||z_v|^2-|h|^2\big|=D_w$ and the relative radius change is at most $D_w/|h|^2$. Apply (Y6) and the all-frequency circle estimate (B2). The factor removed on the first line has modulus one and does not depend on $i$.

Now let $K$ be any convex combination of real parts of these characters, with $0\le K\le1$ on the tests. For $h=0$ or $|v|\ge1$ use zero in place of $K(d_i^*)$ and omit the unit step. Write $s_0=1/\sqrt p$. We claim

$$
 \left|\mathbb E_{r,i}\big(K(d_i)-K(d_i^*)\big)\right|
 \le\delta/64+\frac{5}{\sqrt p\,\max(s,s_0)} .
\tag{Y10}
$$

If $s<s_0$ use the trivial bound one. Otherwise $|h|\ge s-\sqrt2/p\ge s/2>0$. For $D_w\le |h|^2/2$ we automatically have $|v|<1$. In the other case the trivial bound one is at most $2\sqrt{D_w}/|h|$, even if the unit step was omitted. Thus the cost besides $\delta/64$ is at most $4\mathbb E_r\sqrt{D_w}/s$, which suffices by (Y8).

### 6. A finite average over the sphere

Take a probability $\nu$ on unit vectors given by the moment quadrature of Part II, §1. Use degree at least $2p$. We also require, for **every** periodic table $f$ with parameters $p,T$ and any number of labels,

$$
 \left|\mathbb E_\nu P_f(y)-\mu(f)\right|\le3\delta/512 .
\tag{Y11}
$$

For this take $m=(4096nu)^2$ in (U3)–(U5) of §1. The error $\beta_m$ there is at most $\delta/512$. Increase the exact degree, if needed, to an even integer at least $64(nmp+1)+2^{14}u$. The Taylor remainder on unit vectors for all angular arguments $2\pi \xi\cdot y/T$, $|\xi|/T\le nmp$, is then at most $\delta/512$, by the factorial bound used in (10). Apply (U5) and its spherical mean version. The quadrature here is only a finite set of tests. Its coordinates do not enter the vertices.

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

### 7. The finite graph and its weights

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

For the weighted version, each term of $B(c)$ puts its coefficient on an actual unordered unit edge. Combine repeats. The total mass $b_0$ is independent of $c$ and lies in $[1-\delta/8,1]$ by taking the constant colouring. Normalise by $b_0$ and round to rational masses of sum one with sum error at most $\delta/32$. If the support has $a$ points, denominator $\lceil32a^2/\delta\rceil$ suffices by flooring and assigning the remaining units to distinct positive entries with nonzero fractional part. All comparisons are algebraic. For the resulting cost $b(c)$ we have $B(c)\le b(c)+\delta/32$. Hence $\mu_{n,k}\le m_k+5\delta/32$. Conversely, rotate this finite graph by the quadrature of Part II and translate it uniformly in a period of any table. Each unit edge has expected agreement as close as desired to $\mu(f)$ by (U5) and (10). For a finite translation average take a common mesh $1/(mp)$ and then use (U4) on the two ends as in (U6). Since every resulting assignment has cost at least $m_k$, we have $m_k\le\mu(f)$ for each table. This proves (Y5).

## Part IV. A uniform denominator

### 1. Uniform finite sampling

Let a probability on a finite set of integer vectors in dimension $d\ge1$ have $\ell^1$ lengths at most $B$. For rational $0<\beta<1$ there is a uniform empirical list, with repetitions, whose Fourier multiplier differs from the given one by at most $\beta$ on the entire frequency torus. The grid side and the list length can be taken to be

$$
 D_g=\lceil64(B+1)/\beta\rceil,\qquad
 C_{\log}(d,B,\beta)
   =\left\lceil 1024(1+d\lceil\log_2 D_g\rceil)/\beta^2\right\rceil .
 \tag{BB3}
$$

Indeed for independent draws, each real or imaginary average differs from its expectation by more than $\beta/4$ with probability at most $2\exp(-C_{\log}\beta^2/128)$. For a real variable $Y\in[-1,1]$ use an independent copy $Y'$, Jensen and $\cosh(2t)\le e^{2t^2}$ to bound $\mathbb E e^{t(Y-\mathbb EY)}$ by $e^{2t^2}$. Apply Markov with $t=\pm\beta/16$. A union bound over both parts and $D_g^d$ tests gives probability below one by (BB3). The difference of the two multipliers has Lipschitz bound $16B$ for sup distance. The grid therefore suffices. For algebraic probabilities the first successful list can be found by exact comparisons at roots of unity.

For $d\ge1$ we use the estimate

$$
 C_{\log}(d,B,\beta)
 \le 2^{16}d\beta^{-2}\big(1+\log_2(B+2)+\log_2(1/\beta)\big).
 \tag{BB4}
$$

### 2. A finite mean value estimate

We use the elementary congruence iteration for Vinogradov's mean value, following the classical method of Linnik. Compare [Montgomery and Vaughan, §24.1, especially Lemma 24.4](https://personal.science.psu.edu/rcv4/571s25/Vol3.pdf#page=53) and [Wooley, introduction and §3](https://annals.math.princeton.edu/wp-content/uploads/annals-v175-n3-p12-p.pdf). Here are finite details with rough constants.

Let $N\ge1$, $R\ge2^{16}$, $2\le r\le R$ be integers. Put $D_r=r(r+1)/2$. Write $V_s(N)$ for the number of ordered solutions on $[1,N]$ to the equalities of sums of powers for degrees $1,\ldots,r$ with $s$ entries per side. Put $V_0=1$. For $s=tr$, $0\le t\le4r^2$, we claim

$$
 V_s(N)\le 2^{(t+1)R^5} N^{2s-D_r+\alpha_t},\qquad
 \alpha_t=D_r(1-1/r)^t .
\tag{A4}
$$

#### One congruence step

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

by translation of the whole system. There are $p^{r(r-1)/2}$ possible lifts of the right sides of these congruences to specified residues modulo $p^r$. Each has at most $r!$ solutions for the block. Modulo $p$, Newton's identities determine its multiset since $p>r$. Indeed for $a_i=y_i-c$ and $G(Z)=\prod_i(1-a_iZ)$ multiply the formal identity $-ZG'/G=\sum_{l\ge1}(\sum_i a_i^l)Z^l$ by $G$ and compare coefficients successively through $r$. Each division is by an integer from $1$ to $r$. This recovers the monic polynomial $X^rG(1/X)$, including the multiplicity at zero. The $x_i$ are distinct modulo $p$, so all $r!$ possible orderings have distinct entries. For a lift from modulus $p^v$ to $p^{v+1}$ the equations for the next digits have matrix $(j(y_i-c)^{j-1})_{j,i}$, invertible since a polynomial of degree below $r$ vanishing at the $r$ distinct points is zero and $1,\ldots,r$ are units. Finally $p^r\ge N$ gives at most one possible integer per residue per site.

With both first blocks fixed, translate and divide the remaining variables by $p$. Their power sums on the two sides have specified differences. The number of solutions is bounded by $V_{s-r}(\lceil N/p\rceil)$ by Cauchy–Schwarz on the counts for each possible vector of power sums, allowing a common translation of the shorter interval. Consequently

$$
 V_s(N)\le4R^6 p^{2(s-r)}N^r r!p^{r(r-1)/2} V_{s-r}(\lceil N/p\rceil).
\tag{A5}
$$

The exponent $2(s-r)-D_r+\alpha_{t-1}$ is at least $s-r\ge0$ by the same binomial inequality used for repeated entries. The substitution therefore gives an upper bound also when $s=r$, where the remaining tuples are empty. Use (A4) at $t-1$ with $\lceil N/p\rceil\le2N/p$. The remaining exponent of $p$ is $r^2-\alpha_{t-1}\ge0$. Use $p\le8N^{1/r}$. The new exponent of $N$ is $2s-D_r+(1-1/r)\alpha_{t-1}$. The extra factor $4R^6 r!2^{2s}8^{r^2}$ is below $2^{R^5}$. This proves (A4).

### 3. Inverse estimate with a universal denominator

Write $e(x)=\exp(2\pi\mathrm i x)$ and $\|x\|=\operatorname{dist}(x,\mathbb Z)$. For an integer $B\ge 2^{16}$ put

$$
 L_0=2^{B^{20}},\qquad C=2^{2B^{10}},\qquad
 W=((B^4)!)^{2B^{10}}.
 \tag{SL1}
$$

In particular $\log_2 W\le 8 B^{14}\log_2 B<B^{16}$. We claim that for $1\le d\le B$ and $P(k)=\sum_{j=0}^d\alpha_j k^j$,

$$
 \left|L_0^{-1}\sum_{k=0}^{L_0-1}e(P(k))\right|\ge 2/B
 \quad\Longrightarrow\quad
 \|W\alpha_j\|\le WC/L_0^j\qquad(1\le j\le d).
 \tag{SL2}
$$

We first prove this with a denominator $q\le C$ that may depend on $P$. Then we show that it can be taken to divide $W$.

#### 3.1. The simultaneous shift argument

For $d=1$ take $q=1$ by the geometric sum bound. For $d\ge2$, pad coefficient vectors by zeros through degree $B$, omit constants, and put $s=4B^3$, $D_B=B(B+1)/2$. In (A4) use $R=r=B$, $t=4B^2$. This gives

$$
 V_s(L_0)\le 2^{6B^7} L_0^{2s-D_B}.
 \tag{CC5}
$$

Indeed $D_B(1-1/B)^{4B^2}\log_2 L_0\le B^{22}\exp(-4B)<1$ and $(4B^2+1)B^5+1\le6B^7$. Translating to $[0,L_0)$ preserves these equations by the binomial theorem.

On the $B$-torus let $f(\zeta)$ be the mean on $[0,L_0)$ of $e(\sum_{j=1}^B\zeta_j k^j)$. On the uniform product grid of denominator $2^{14}B^4 L_0^{B+1}$ the average of $|f|^{2s}$ is $L_0^{-2s} V_s(L_0)$, since all differences of the power sums have modulus below this denominator.

For each integer $0\le h\le L_0/(4B)$ the vector for $P(k+h)$ gives $|f|\ge1/(2B)$, by the endpoint loss $2h/L_0$. Throughout a box of radii $1/(100B^2L_0^j)$ about this vector, $|f|\ge1/(4B)$ since the change is at most $2\pi/(100B)$. Its grid mass is at least the product of the radii. A maximal disjoint family of these boxes has size at most

$$
 2^{6B^7}(4B)^{2s}(100B^2)^B\le K,\qquad K=2^{B^8}.
$$

Assign each original box to a family member it meets. At least $\sigma L_0$ shifts are assigned to one member, with $\sigma=1/(8BK)$. Write $\mathcal H$ for this set of shifts. The distance between any two of their coefficients of order $j$ is at most $4/(100B^2L_0^j)$ modulo one. For a fixed $h_0\in\mathcal H$ we have

$$
 \left\|\sum_{m>j}\binom mj\alpha_m(h^{m-j}-h_0^{m-j})\right\|
 \le L_0^{-j}\qquad(h\in\mathcal H,\ 1\le j<d).
 \tag{SL3}
$$

The spacing estimate below allows a progression to wrap. It holds on any subset of $[0,L_0)\cap\mathbb Z$ of size at least $\sigma L_0$ whenever $0<\sigma\le1$, $L_0\ge16/\sigma^2$. If $\|\beta h-\lambda\|\le r$ there with $0<r\le\sigma/16$, some positive $p\le 2/\sigma$ satisfies

$$
 \|p\beta\|\le16r/(\sigma^2 L_0).
 \tag{SL4}
$$

Two successive selected points have positive gap $p\le2/\sigma$ by averaging their gaps. Thus $\theta=\|p\beta\|\le2r$, and the case $\theta=0$ is immediate. Assume $\theta>0$. One residue class modulo $p$ has at least $\sigma L_0/p$ points. Lift the entire progression there with signed step of modulus $\theta$. It meets at most $L_0\theta/p+2$ translates of the target interval, each in at most $1+2r/\theta$ points. Consequently

$$
 \sigma L_0/p\le 4r L_0/p+2+4r/\theta .
$$

Use $L_0\ge16/\sigma^2$ and $r\le\sigma/16$ to conclude.

Start at $j=d-1$ with $q=U=1$. At step $j$ suppose $q\le U$ and $\|q\alpha_m\|\le U/L_0^m$ for all $m\ge j+2$. Multiply (SL3) by $q$. Removing the known higher coefficients gives

$$
 \|(j+1)q\alpha_{j+1}(h-h_0)\|\le 2^{2B}U/L_0^j .
$$

Indeed each binomial coefficient is at most $2^B$ and $|h^{m-j}-h_0^{m-j}|\le L_0^{m-j}$. Apply (SL4). Replace $q$ by $p(j+1)q$ and $U$ by $2^{3B}\sigma^{-2}U$. These updates preserve the old bounds and add the bound for $m=j+1$. At most $B$ updates give $U\le 2^{4B^9}$, since $\log_2(\sigma^{-1})=B^8+\log_2(8B)$. In particular the radius for each use of (SL4) is below $\sigma/16$.

It remains to treat $\alpha_1$. Write $q\alpha_m=a_m+\varepsilon_m$ for $m\ge2$, with $a_m$ integral and $|\varepsilon_m|\le U/L_0^m$. In each residue modulo $q$ the terms from $a_m$ are constant as phases. The residual polynomial $\sum_{m\ge2}\varepsilon_m k^m/q$ varies in total by at most $BU/q$ on $0\le k<L_0$, by summing variations of monomials. Thus summation by parts along a residue progression bounds the modulus of the sum there by

$$
 \frac{1+2\pi BU/q}{2\|q\alpha_1\|}
$$

unless the denominator vanishes, in which case the desired bound is immediate. Summing over the $q$ residues gives $\|q\alpha_1\|\le B(q+2\pi BU)/L_0\le C/L_0$. We have proved the simultaneous conclusion with $q\le C$ and errors $C/L_0^j$.

#### 3.2. Removing large primes

Reduce the fractions $a_j/q$ simultaneously, where $|q\alpha_j-a_j|\le C/L_0^j$ for $1\le j\le d$. Retain the notation after division by the common divisor. Thus $\gcd(q,a_1,\ldots,a_d)=1$ and the error bounds still hold. Put $G(X)=\sum_{j=1}^d a_j X^j$. Then

$$
 \left|q^{-1}\sum_{k=0}^{q-1} e(G(k)/q)\right|\ge 1/B.
 \tag{SL5}
$$

Indeed divide $[0,L_0)$ into complete consecutive blocks of length $q$ and one remainder. On each full block $e(P(k)-G(k)/q)$ varies by at most $2\pi B^2 C/L_0$ by the derivative bound. The remainder costs $q/L_0$, and these errors total less than $1/B$.

The complete average factors by the Chinese remainder theorem into averages modulo the exact prime powers $p^a\parallel q$, each with a polynomial $G_p$ equal to $G$ times a unit modulo $p^a$. Indeed sum independently over residues modulo the coprime factors, reconstructing an integer by the idempotents $(q/p^a)((q/p^a)^{-1}\bmod p^a)$ before division by $q$. Every local modulus is at least $1/B$ by (SL5). Suppose $p>B^4$. The reduction of $G_p$ modulo $p$ is nonconstant, of degree $1\le d'\le d<p$.

* For $a=1$ the additive Weil bound gives modulus at most $(d'-1)/\sqrt p<1/B$. We include a finite proof in §4.
* For $a\ge2$ group the terms with indices $x+p^{a-1}y$, $0\le y<p$. Their sum vanishes unless $G_p'(x)=0\bmod p$ by the binomial theorem. The fraction left is at most $(d'-1)/p<1/B$.

Both conclusions are impossible. Hence every prime divisor of $q$ is at most $B^4$, and its exponent is at most $\log_2 C=2B^{10}$. Thus $q\mid W$. This proves (SL2).

### 4. Finite proof of the prime estimate

We give the additive polynomial case of the Stepanov method. Compare [Cochrane and Pinner, (1.3) and the outline on pp. 1–2](https://www.math.ksu.edu/~cochrane/research/stepmix.pdf). We use just finite field extensions, a weighted degree and identities of coefficients.

We spell out the field conventions. For $Q=p^\nu$ adjoin the roots of $X^Q-X$ by repeated irreducible factorisation and quotient rings over finite fields. The roots are distinct by the derivative and closed under addition, multiplication and inversion of nonzero elements by the Frobenius identity. Thus they form the field of size $Q$, constructed by finite operations. The Frobenius orbit of a root of a monic irreducible over $\mathbb F_p$ has length its degree. Indeed the product of the linear factors in the orbit is fixed by Frobenius, and hence defined over the base field since $x^p=x$ has just $p$ solutions. Minimality then gives the equality of degrees. Consequently a degree $e$ irreducible has roots over this field exactly when $e\mid\nu$. The trace to the base field is the sum over $\nu$ successive Frobenius powers starting at power zero.

Let $f\in\mathbb F_p[X]$ have degree $1\le d<p$. We prove

$$
 \left|\sum_{x\in\mathbb F_p}e(f(x)/p)\right|\le(d-1)\sqrt p .
 \tag{SL6}
$$

#### 4.1. A point count over extensions

Set $Q=p^\nu$, $D=pd$. We show for $Q\ge(100D)^2$ and any $c\in\mathbb F_Q$ that the number of affine $\mathbb F_Q$-points of

$$
 Y^p-Y=f(X)+c
$$

is at most $Q+40D\sqrt Q$. In the quotient ring reduce $Y$ to degree below $p$ using the monic equation. Use weights $p,d$ for $X,Y$. The reduced monomials $X^aY^b$, $a\ge0$, $0\le b<p$, have distinct weights $pa+db$ since $\gcd(p,d)=1$. Reduction preserves the highest weight of a monomial with nonzero leading coefficient, replacing $Y^p$ at the top by the leading monomial of $f$. Thus weights of nonzero elements add under multiplication, and the ring has no zero divisors. The dimension through integer weight $T\ge D$ lies between $T-D$ and $T+1$, because every integer weight at least $D$ occurs.

Put $A_1=\lfloor Q/2\rfloor$, $M_1=\lfloor\sqrt Q\rfloor$, $B_1=M_1+16D$. Use as auxiliary function a linear combination of the products $r s^Q$ of reduced monomials of weights at most $A_1,B_1$ respectively. These products have distinct top weights since $A_1<Q$. Thus a nontrivial combination is nonzero.

Introduce a formal displacement $Z$ in $X$, and shift $Y$ by

$$
 \Delta=-\sum_{j\ge0}\big(f(X+Z)-f(X)\big)^{p^j}.
$$

Use only terms of degree below $M_1$ in $Z$. Then $\Delta^p-\Delta=f(X+Z)-f(X)$ to this precision. For the coefficient $D_l r$ of $Z^l$ in a shifted monomial $r$, the weight is at most $A_1+D l$. Indeed in each contribution from $\Delta$ to $Z^i$ the $X$-degree is at most $di$ since $p^j\le i$. At any rational point the shifted $s^Q$ equals the unshifted value $s$ to this precision.

For $0\le l<M_1$ impose the linear equations that the same combination of $(D_l r)s$ vanish in the quotient ring. The number of equations is at most $M_1(A_1+B_1+D M_1+1)$, strictly less than the number of coefficients, at least $(A_1-D)(B_1-D)$. For the strict inequality subtract the former from the latter to obtain

$$
 15DA_1-15D^2-(D+1)M_1^2-(17D+1)M_1>0
$$

by $\sqrt Q\ge100D$. Hence there is a nonzero auxiliary function $\Phi$ of weight at most $A_1+QB_1$ vanishing to order at least $M_1$ at every rational point in the indicated coordinate.

Take $\prod_{a\in\mathbb F_p}\Phi(X,Y+a)$. It is a nonzero polynomial in $X$ alone, since its reduced form is translation invariant under $Y\mapsto Y+1$ and has degree below $p$ in $Y$. Any positive such degree would give a nonzero first difference. Its ordinary $X$-degree is at most $A_1+QB_1$ by the weight bound on the product. At any rational $x$ with a rational point above it, the $p$ translated values of $Y$ give all rational points over $x$. Substitution of the common formal displacement therefore gives a zero of order at least $p M_1$ in the product at $x$. To see the summed order, extend the displacement calculation to precision $p M_1$, using the same formula for $\Delta$. Each individual factor still vanishes to order at least $M_1$. Consequently the rational point count is at most $(A_1+QB_1)/M_1\le Q+40D\sqrt Q$.

#### 4.2. The power sums

The trace $\operatorname{Tr}:\mathbb F_Q\to\mathbb F_p$ is onto, since its defining polynomial has degree $Q/p<Q$ and is nonzero. The map $y\mapsto y^p-y$ has kernel of size $p$ and image the trace-zero subspace. Thus the number of $x$ with $\operatorname{Tr} f(x)=t$, for each fixed $t$, is at most $Q/p+40D\sqrt Q/p$ by taking $\operatorname{Tr} c=-t$ above. These counts sum to $Q$, so their total absolute deviation from $Q/p$ is at most $80D\sqrt Q$. Consequently

$$
 S_\nu=\sum_{x\in\mathbb F_{p^\nu}}
     e(\operatorname{Tr} f(x)/p)
 \quad\text{satisfies}\quad
 |S_\nu|\le80D p^{\nu/2}
 \qquad (p^\nu\ge(100D)^2).
 \tag{SL7}
$$

For monic $g\in\mathbb F_p[X]$ let $\chi(g)=e((\sum_{g(x)=0}f(x))/p)$, summing over all roots in a splitting field with multiplicities. The sum belongs to the base field by Frobenius invariance. This is a multiplicative function. Form the series $L_f(Z)=\sum_g\chi(g)Z^{\deg g}$. Every coefficient at degree $k\ge d$ vanishes. Indeed write $g=X^k+b_1 X^{k-1}+\cdots+b_k$. The power-sum identity used in §2 makes the sum inside the phase affine in $b_d$ with coefficient $-d$ times the leading coefficient of $f$, nonzero in $\mathbb F_p$. Sum over $b_d$. Thus $L_f$ is a polynomial of degree at most $d-1$ and constant term one.

Factor $L_f=\prod_{i=1}^l(1-\omega_i Z)$ over the algebraic complex numbers. Unique factorisation of monic polynomials, by induction and the Euclidean identity for coprime factors, gives the product of $(1-\chi(g)Z^{\deg g})^{-1}$ over monic irreducibles. Compare coefficients of $Z^\nu$ in $ZL_f'/L_f$. The irreducible factors of degree $e\mid\nu$ contribute $e\chi(g)^{\nu/e}$, exactly the terms from their $e$ roots in $\mathbb F_{p^\nu}$ by the trace formula. Hence

$$
 S_\nu=-\sum_{i=1}^l\omega_i^\nu .
$$

Only the coefficients through degree $\nu$ are used. If some $|\omega_i|>\sqrt p$, choose $\nu_0$ with $p^{\nu_0}\ge(100D)^2$ and $(|\omega_i|/\sqrt p)^{\nu_0}>160D$. Among the $8^l+1$ tuples of arguments of $\omega_j^{m\nu_0}$ for $0\le m\le8^l$ two lie in the same product of eighth-turn arcs. With $\nu$ the positive difference of the indices times $\nu_0$, every $\omega_j^\nu$ has real part at least half its modulus. This contradicts (SL7). Thus all $|\omega_i|\le\sqrt p$, giving (SL6) at $\nu=1$.

All these operations are finite. Complex algebraic roots can be isolated as described in Appendix A. Fields and splitting fields can be constructed by polynomial arithmetic, and the argument with arcs uses algebraic comparisons against eighth roots of unity. The only variable precision of a formal series was a finite truncation chosen before the calculation.


### 5. Keeping the same denominator at every length

For the planar application the input field can be specified after the frequency cap. We need (SL2) also at lengths chosen after seeing that field. We give the quantifiers explicitly. For the same integer $B$, use $W,L_0,C$ from (SL1) and put $C_0=2^{B^{17}}$. For every integer $N\ge8BL_0$, every degree $1\le d\le B$ and every choice of real coefficients,

$$
 \left|N^{-1}\sum_{k=0}^{N-1}e(P(k))\right|\ge 4/B
 \quad\Longrightarrow\quad
 \|W\alpha_j\|\le C_0/N^j\qquad(1\le j\le d).
 \tag{SL8}
$$

For each integer $1\le t\le T=\lfloor N/(8BL_0)\rfloor$ partition $[0,N)\cap\mathbb Z$ by residues modulo $t$, then into runs of $L_0$ terms per residue and one remainder. All remainders together cost at most $tL_0/N\le1/(8B)$. A full run starting at some $a_t$ therefore has mean of modulus at least $2/B$. Applying (SL2) to $P(a_t+t k)$ gives

$$
 \left\|W t^j\left(\alpha_j+
        \sum_{l>j}\binom lj a_t^{l-j}\alpha_l\right)\right\|
 \le WC/L_0^j .
 \tag{SL9}
$$

Set $D_{d+1}=0$. In descending order put $E_j=WC+2^{2B}D_{j+1}$ and $D_j=(16B)^j E_j$. Every $D_j\le C_0$. Indeed $WC\le 2^{2B^{16}}$ and at most $B$ steps each cost a factor at most $2^{4B^2}$ on the current maximum including $WC$. Suppose the coefficients above index $j$ satisfy $\|W\alpha_l\|\le D_l/N^l$. Since $a_t<N$, $t\le N/L_0$ and the binomial and translation factors are integers, (SL9) implies

$$
 \|t^j W\alpha_j\|\le E_j/L_0^j<2^{-B-2}
 \qquad(1\le t\le T).
$$

For the centred representative $\theta$ of $W\alpha_j$, the **ordinary** absolute value $|t^j\theta|$ obeys the same bound. This holds at one. On increasing $t$ by one the growth factor is at most $2^j$, so the value stays within $1/2$ of zero and the modular bound again gives the ordinary bound. Taking $t=T\ge N/(16BL_0)$ proves $\|W\alpha_j\|\le D_j/N^j$. This completes the descent and proves (SL8). In particular neither the possible rational denominator nor the error constant has to grow with $N$.

## Part V. The planar rotation lemma

### 1. An inverse test on a line

The proof of (P1) needs two different kinds of uniformity. For the overlapping planes, the frequency cap must be set before we know the probes. For the graph size, the number of generators needs to be polynomial in $n,u$. We use a polynomial test in a finite algebra. The large integer parameters in that test are charged by bit length. Sections 2 and 3 explain why a large character average forces the test even though one of its sampling variables is also used to form the character.

Let $B\ge2^{16}$ be an integer. Take rational tolerances $0<\varepsilon,\delta'<1$ with $16/\varepsilon,1/\delta'\le B$, an integer $2\le D_0\le B$ and a nonempty family of at most $B^2$ integer polynomials $P=\sum_a c_a X^a$ satisfying

$$
 2\le D=\deg P\le D_0,\qquad c_D=2^D,
 \qquad \sum_a|c_a|\le4\cdot3^D .
$$

Put $A=64D_0^2$ and $H_0=C_0 A^{D_0}$, with $C_0=2^{B^{17}}$ from (SL8). These parameters precede the following algebraic data.

Use the quotient $\mathcal A=\mathbb Q[Y]/(G)$ for any monic integer polynomial with $b$ distinct complex roots $\tau_0,\ldots,\tau_{b-1}$ and degree $b\ge1$. Require $\tau_0$ real. Write $Y$ also for the residue class and $x_i$ for evaluation of $x$ at $\tau_i$. Component zero is the physical value. The lattice $\mathcal O=\mathbb Z[Y]$ has the power basis $1,Y,\ldots,Y^{b-1}$ and is closed under multiplication. We allow a reducible quotient. After extending scalars to $\mathbb C$, the component map is an algebra isomorphism onto $\mathbb C^b$ by interpolation.

Take a finite nonempty list $\mathcal X$ in $\mathcal A$ and a positive integer $d_X$ with $d_X\mathcal X\subset\mathcal O$. Choose an integer $R\ge\max(B,b)$ so that

$$
 d_X,\quad\max_{x\in\mathcal X,i}|x_i|,\quad
 \max_i|\tau_i|,\quad\max_{i\ne j}|\tau_i-\tau_j|^{-1}
 \le 2^{R^{100}},
 \tag{WI3}
$$

omitting the last maximum when $b=1$. The planar application always permits this choice, with an especially simple bound for a pair of probes.

Using $W$ from (SL1), put

$$
 \begin{aligned}
 F_*&=W(2^{D_0}D_0!)^{D_0+1},& F&=F_*(2B)!,\\
 R_0&=2^{R^{300}},& L&=d_X F\,2^{R^{400}},\qquad Q=R_0 L.
 \end{aligned}
 \tag{WI4}
$$

There is a list of at most $R^{440}$ elements $t_\ell$ of $\mathcal A$ with $1-2/A\le t_{\ell,0}<1-1/A$ having the following property. For **every** additive phase $\omega:\mathcal A\to\mathbb R/\mathbb Z$ and **each** listed polynomial, if

$$
 \left|\mathbb E_\ell e(\omega(P(t_\ell)))\right|\ge\varepsilon,
 \tag{WI5}
$$

one real $\lambda$ with $|\lambda|\le H_0$ satisfies

$$
 \|\omega(y)-\lambda y_0\|<\delta'
 \quad\left(y\in\mathcal X\ \cup\
       \bigcup_\ell\bigcup_{0\le m\le D-2}2T_m(t_\ell)\mathcal X\right).
 \tag{WI6}
$$

Here $T_m(\cos\theta)=\cos(m\theta)$, given by $T_0=1,T_1=X$ and $T_{m+1}=2XT_m-T_{m-1}$. The conclusion includes every index $\ell$, including individual samples with large phase errors in the average. The loss of two orders is deliberate.

#### 1.1. The sampling law

Choose independent uniform integers $0\le n_i<Q$ for $1\le i<b$, and $0\le k<L$. With the empty sum convention put

$$
 v=\sum_{i=1}^{b-1} n_i Y^i,\qquad
 w=v+(A-2)L+\lceil-v_0\rceil,\qquad
 t=\frac{w+k}{AL}.
 \tag{WI7}
$$

The correction puts $w_0$ in $[(A-2)L,(A-2)L+1)$, giving the required physical interval. The other components are allowed to grow.

We give some size margins with base two logarithms. The inverse evaluation matrix has entries of modulus at most $2^{R^{104}}$ by bounding the coefficients of $\prod_{j\ne i}(X-\tau_j)/(\tau_i-\tau_j)$ using (WI3). In particular

$$
 \log F\le B^{18},\qquad
 R^{400}\le\log L\le2R^{400},\qquad
 \max_i|w_i|\le2^{R^{105}}Q,\qquad
 \max_i|t_i|\le2^{R^{106}}R_0 .
 \tag{WI8}
$$

Indeed use $\log(a!)\le a\log a$, $\log W<B^{16}$ and at most $R$ terms of component size $\le Q2^{R^{101}}$ in $v$. Each $w^s$, $1\le s\le B$, has power basis coefficients of modulus at most $2^{R^{108}}Q^s$ by interpolation.

For each polynomial the coefficients in the power basis of $(AL)^D P(t)$ are integers. Concatenate these vectors over all polynomials. Their total dimension is at most $R^3$ and their total absolute coefficient sum is at most $2^{R^{420}}$. Indeed at each component use the bound $(AL)^D4\cdot3^D(1+2^{R^{106}}R_0)^D$ and then the inverse matrix bound. Apply (BB3)–(BB4) with tolerance $\varepsilon/4$ to get a uniform list of at most $R^{440}$ samples. Use the block of frequencies $\omega(Y^i/(AL)^D)$ for the chosen $P$, zero elsewhere. If (WI5) holds, the full mean has modulus at least $3\varepsilon/4\ge12/B$.

Call a tuple $n$ successful when its full $k$ mean has modulus at least $4/B$. At least a $1/B$ fraction succeed, by the triangle inequality. Selection of the empirical list required no knowledge of these successes.

#### 1.2. Elimination of lower coefficients

For each success, the coefficient of $k^a$ in the phase, read modulo one, is

$$
 \alpha_a=\sum_{r=a}^D c_r\binom ra (AL)^{D-r}
       \omega(w^{r-a}Z_D),\qquad Z_D=(AL)^{-D}.
 \tag{WI9}
$$

All multipliers of phases are integers. Choose real representatives and apply (SL8) at $N=L$. The leading phase is common to all successes. Take the centred representative $\theta$ of $W c_D\omega(Z_D)$, so $|\theta|\le C_0/L^D$. Subtract the physical phase

$$
 \lambda=\frac{\theta}{W c_D Z_D},\qquad
 \omega'(x)=\omega(x)-\lambda x_0 .
$$

Then $|\lambda|\le H_0$ and $Wc_D\omega'(Z_D)=0$ modulo one. Replacing $\omega$ by $\omega'$ in (WI9) gives new coefficients with

$$
 \|W\alpha'_a\|\le U/L^a\quad(1\le a\le D),
 \qquad U=2^{B^{20}} .
$$

The ordinary coefficient subtracted before multiplication by $W$ has modulus at most $H_0\cdot4\cdot6^D/(AL)^a$ since $|w_0|\le AL$.

For $0\le s\le D-1$ put $m_s=c_D\binom Ds$ and $F_s=W\prod_{i=0}^s m_i$. We have

$$
 \|F_s\,\omega'(w^s Z_D)\|\le U^{2s+1}/L^{D-s}.
 \tag{WI10}
$$

The first case vanishes. At $a=D-s$, multiply $W\alpha'_a$ by $\prod_{i<s}m_i$. The term $r=D$ gives the desired phase and each earlier term, indexed by $i=r-a<s$, is a multiple of $F_i\omega'(w^i Z_D)$. The absolute multiplier beyond $F_i$ is at most $U L^{s-i}$ since $\prod_{i<s}m_i$, the binomial and polynomial coefficients and $A^D$ together are below $U$. Each old error costs at most $U^{2s}/L^{D-s}$. The newly multiplied error costs at most $U^2/L^{D-s}$. Add at most $B+1$ terms to obtain (WI10). Every $F_s$ divides $F_*$ since $\binom Ds$ divides $D_0!$ and $2^D$ divides $2^{D_0}$. Hence for either $F'=F_*$ or $F'=F$ and every successful tuple,

$$
 \|F'\omega'(w^s Z_D)\|
 \le 2^{B^{24}}/L^{D-s}\qquad(0\le s\le D-1).
 \tag{WI11}
$$

#### 1.3. Lifting from the lattice

For $s=1$ the integral correction in $w$ vanishes after multiplication by $F_*$ since $Wc_D\omega'(Z_D)=0$. Fix any $1\le i<b$. Some choice of the other coordinates has at least $Q/B$ successes on that $n_i$ line. By (WI11) the phases $n_iF_*\omega'(Y^i Z_D)$ on those successes are within $2^{B^{24}}/L^{D-1}$ of a common centre. Use the spacing estimate (SL4) at length $Q$, density $1/B$ and this radius. Some positive multiplier at most $2B$ makes the norm of $F_*\omega'(Y^i Z_D)$ after multiplication at most $16B^2 2^{B^{24}}/(QL^{D-1})$. Multiply up to $(2B)!$. Different lines can use different multipliers and centres. We obtain the simultaneous bounds

$$
 \|F\omega'(Y^i Z_D)\|
 \le \frac{2^{B^{28}}}{Q L^{D-1}}\qquad(0\le i<b).
 \tag{WI12}
$$

The value at $i=0$ is zero. Define the complex linear form $\mathcal L$ on the complexified algebra by the centred lifts in (WI12) on this power basis. Its restriction to real coefficients is real. Thus $\mathcal L(1)=0$ and

$$
 \mathcal L(x)\equiv F\omega'(x Z_D)\pmod1\qquad(x\in\mathcal O).
$$

The coefficient bound after (WI8) gives, for every tuple and $1\le s\le D-1$,

$$
 |\mathcal L(w^s)|
 \le \frac{2^{R^{110}} Q^{s-1}}{L^{D-1}}
 \le \frac{2^{R^{110}}R_0^{D-2}}{L}<\tfrac12 .
$$

Consequently on successes (WI11) gives the ordinary estimate

$$
 |\mathcal L(w^s)|\le 2^{B^{24}}/L^{D-s}\qquad(0\le s\le D-1).
 \tag{WI13}
$$

#### 1.4. Separating all other components

Put $s=D-1\ge1$. Let $\pi(x)=x-x_0\,1$. Expand $\mathcal L((w-w_0\,1)^s)$ using (WI13) and $|w_0|\le AL$. The correction in (WI7) disappears after applying $\pi$. Thus the polynomial

$$
 V(y)=\mathcal L\left(\left(\sum_{i=1}^{b-1} y_i\pi(Y^i)\right)^s\right)
$$

obeys

$$
 |V(n/Q)|\le \frac{2^{B^{30}}}{Q^s L}
 \tag{WI14}
$$

on at least a $1/B$ fraction of the grid. We only used complex linearity after proving the ordinary bound. The phases themselves were never multiplied by nonintegers in the modular calculation.

Here are details extending (WI14) to the complex arguments we need. Suppose a polynomial of degree at most $s$ in each variable has modulus $\le U_1$ on a fraction at least $\delta$ of a grid with coordinates $0,1/Q,\ldots,(Q-1)/Q$. On a fraction at least $\delta/2$ of the remaining tuples the first coordinate has at least $\delta Q/2$ such values. Select $s+1$ of them at pairwise distance at least $\delta/(8(s+1))$. Greedy deletion works since each selection discards at most $1+\delta Q/(4(s+1))$ points, and $Q\ge 16(s+1)/\delta$. Interpolate in this coordinate. For any complex value of modulus $\le H_1=2^{R^{104}}$, the bound is now

$$
 U_1(s+1)\left(\frac{8(s+1)(1+H_1)}{\delta}\right)^s
$$

on at least a $\delta/2$ fraction of the remaining grid. Iterate over the $b-1$ coordinates, always keeping the previously chosen complex arguments fixed. At all stages $\delta\ge2^{-b}/B$, so the condition on $Q$ holds and the cumulative factor is at most $2^{R^{110}}$ by $b\le R$, $s\le B\le R$. This proof also covers a single variable. In zero variables $\mathcal L$ vanishes since $\mathcal L(1)=0$.

For $i>0$ take the idempotent $e_i$ which is one at component $i$ and zero at all others. Its power basis coefficients have modulus at most $H_1$ by the inverse matrix bound. Use its positive-degree coefficients as $y$ in $V$. Since $\pi(1)=0$, $\pi(e_i)=e_i$ and $e_i^s=e_i$, the resulting value is $\mathcal L(e_i)$. Also $\mathcal L(e_0)=-\sum_{i>0}\mathcal L(e_i)$. Therefore, writing $\mathcal L(x)=\sum_i a_i x_i$ in component coordinates,

$$
 \max_i|a_i|\le \frac{2^{R^{120}}}{Q^{D-1}L}.
 \tag{WI15}
$$

For every $y$ listed in (WI6), $y^*=(AL)^D y/F$ lies in $\mathcal O$. Indeed $(AL)^m 2T_m(t_\ell)$ is integral on the power basis, $L$ is divisible by $F d_X$ and $m\le D-2$. Also $\max_i|y_i|\le 2^{R^{110}}R_0^{D-2}$ by (WI3), (WI8) and the absolute coefficient sum bound $2\cdot3^m$ from the Chebyshev recurrence. Consequently

$$
 \|\omega'(y)\|\le |\mathcal L(y^*)|
 \le \frac{2^{R^{125}}L^D R_0^{D-2}}{Q^{D-1}L}
 = \frac{2^{R^{125}}}{R_0}<\delta' .
$$

This proves (WI6). The difference of one power between $s=D-1$ and the largest tested $m=D-2$ pays for the constants. The argument includes square $m$ in a quotient $Y^2-m$ and nonreal conjugates of a real algebraic generator.

### 2. A progression and two chord averages

Write $\mathcal U$ for a nonempty finite set of algebraic unit complex numbers invariant under the quarter turn $\mathrm i$. Let $\mathcal B$ be a finite set of nonzero algebraic plane vectors. Fix $z\in\mathcal B$, identify the plane with complex numbers, and let $\chi$ be an additive character on the algebraic plane. Measure errors in turns. Set

$$
 0<\alpha\le1,\qquad \gamma=1/512,\qquad
 n_0\ge 2^{62}\alpha^{-(512+8)} ,
 \tag{WP1}
$$

with $n_0$ an integer. Take a nonempty finite list $t_\ell=\cos\theta_\ell$ and the corresponding algebraic rotations $b_\ell=\exp(\mathrm i\theta_\ell)$. For $d,r\ge1$ put

$$
 P_{d,r}(t)=2(T_{d+r}(t)-T_{|d-r|}(t)),
 \qquad T_s(\cos\theta)=\cos(s\theta).
$$

Use one product rotation

$$
 R=\prod_\ell b_\ell^{j_\ell},
 \qquad 0\le j_\ell<n_0
 \tag{WP2}
$$

with independent uniform exponents. Further fixed or independent algebraic rotations are permitted. For positive $\Delta,H$ use the following predicates on a rotated character $\chi_R(w)=\chi(Rw)$.

* It is **good** if it is fitted on $\mathcal B$ by one ordinary real linear form with norm at most $16n_0 H$ and error strictly below $16n_0\Delta$ on every entry. Call the complement $E$.
* For $1\le D\le 2n_0$, $G_D$ means that a single real linear form of norm at most $H$ fits with errors below $\Delta$ on

$$
 \mathcal B\ \cup\
 \bigcup_{\ell}\bigcup_{0\le m\le D-2}2 T_m(t_\ell) \mathcal B .
 \tag{WP3}
$$

The sets are nested. At each degree the same predicate is used for all target indices. At $D=1$ take the union over $m$ to be empty.

For any algebraic rotation $R$ and algebraic plane argument $w$ use the nonnegative positive definite kernel

$$
 K_R(w)=\left|\mathbb E_{u\in\mathcal U}\chi(Ruz w)\right|^2.
$$

It is real, bounded by one and invariant under multiplication of $w$ by $\mathrm i$ and by $-1$. We claim that

$$
 \mathbb E_R 1_E(\chi_R) K_R(1)\ge 2\alpha
 \tag{WP4}
$$

implies, for **each** fixed target index $\ell$,

$$
 \mathbb E_R\mathbb E_{1\le d,r\le n_0}
 1_{\neg G_{d+r}}(\chi_R)\,K_R(P_{d,r}(t_\ell))
 \ \ge\ 2^{-56}\alpha^{9+3\cdot512} .
 \tag{WP5}
$$

For instance a discarded mean $|\mathbb E_{R,u}1_E(\chi_R)\chi(Ruz)|\ge a$ gives (WP4) with $\alpha=a^2/2$ by Cauchy–Schwarz. The bad event here depends on $R$ alone. In (WP5) the order range depends on the degree $d+r$. An upper bound can be obtained by first fixing $R,d,r$, then testing all target indices in the line law. This requires no conditional independence of $\chi_R$ from one of its exponent coordinates.

#### 2.1. Fixing the exponent

Fix $\ell$ and abbreviate $b=b_\ell$, $t=t_\ell$. Freeze everything in (WP2) except $j=j_\ell$, so $R=R' b^j$. Write $K_j$ and $\chi_j$ for the kernel and character at this rotation. We call an index good, bad or in $G_D$ according to $\chi_j$. By (WP4) we may work on any frozen choice with

$$
 n_0^{-1}\sum_{j=0}^{n_0-1}1_E(\chi_j)K_j(1)\ge \alpha.
 \tag{WP6}
$$

These choices have probability at least $\alpha$ since the summand is in $[0,1]$.

Use the complex vector space on $\mathcal U^2$ with normalised counting inner product. For each position $j$ set

$$
 V_j(u,v)=1_E(\chi_j)\chi_j(z(u-v)).
$$

Their norms are at most one. All pairwise inner products are real and nonnegative, because

$$
 \langle V_i,V_j\rangle
 =1_E(\chi_i)1_E(\chi_j)
  \left|\mathbb E_u\chi(R'uz(b^i-b^j))\right|^2.
 \tag{WP7}
$$

Taking inner products with the constant function one gives the summand in (WP6). In particular the sum of all $V_j$ has norm at least $\alpha n_0$.

Among nonempty arithmetic progressions in the index interval choose one maximising the norm of the vector sum divided by the length to the power $1-\gamma$. Write its positions as $A(i)=a+qi$ for $0\le i<N$, with $q\ge1$, and put $S=\|\sum_i V_{A(i)}\|$. We have

$$
 S/N^{1-\gamma}\ge\alpha n_0^\gamma,\qquad
 N\ge\alpha^{1/\gamma}n_0\ge 2^{62}\alpha^{-8},\qquad S\ge\alpha N.
 \tag{WP8}
$$

Every subprogression of $m$ positions has sum of norm at most $S(m/N)^{1-\gamma}$. This also holds when $m=0$.

#### 2.2. Propagation from the strong positions

Set

$$
 J=512,\qquad K=2^{18},\qquad
 m_*=\lceil qN/64\rceil .
$$

Partition the $N$ indices $i$ into $J$ consecutive blocks by $\lfloor Ji/N\rfloor$. Each block has length $l$ with $|l-N/J|\le1$. We have $m_*\le 2n_0$ since $q(N-1)<n_0$. In one block let

$$
 C=\{i:\chi_{A(i)}\in G_{m_*}\}.
$$

In a block with strong positions write $u=\min C$ and $L=\max C-u$. If $L>0$ put $g=\gcd\{i-u:i\in C\}$. Otherwise put $g=N$. All strong positions in the block belong to the residue $u\bmod g$. We claim that the **whole** residue in the block is weakly good, so that

$$
 i\equiv u\pmod g\quad\Longrightarrow\quad V_{A(i)}=0 .
 \tag{WP9}
$$

For the empty case set $g=N$ and use no occupied residue. The singleton case is immediate since a strong fit on $\mathcal B$ is weakly good. Suppose $L>0$.

The identity

$$
 b^{p+x+2h}-b^{p+x}
 =2T_{|x+h|}(t)b^{p+h}-2T_{|x|}(t)b^p
 \tag{WP10}
$$

holds for all integers $p,x,h$. Thus if $p,p+h$ lie in $G_{m_*}$ and $|x|,|x+h|\le m_*-2$, a fitted form at $p+x$ on $\mathcal B$ gives one at $p+x+2h$. Add to the old form the two forms at $p+h,p$ composed with the indicated real multipliers, using the sign of each term. The norm increases by at most $4H$ and the error by at most $2\Delta$. This uses only additivity of the character on its actual arguments. The same identity permits the reverse step.

Given $i$ in the occupied residue, choose $v\in C$ congruent to $i$ modulo $2g$. Both residues above $u\bmod g$ occur among the strong positions since the integers $(s-u)/g$ for $s\in C$ have gcd one and include zero. In the cyclic group modulo $L$, the differences $s-u$ for $s\in C$ generate all multiples of $g$. Starting at residue zero, any such residue is reached in at most $L-1$ positive additions by following a shortest path, since positive additions in a finite cyclic group also generate the inverses. After an addition subtract $L$ if necessary to stay in $[0,L)$. End at the residue of $(i-v)/2$. Use additional steps of $\pm L$ until reaching $(i-v)/2$ itself. There are at most $N+1$ such steps. The total is at most $3N$.

Implement this walk on the physical exponent indices by sending each intermediate integer $w$ to $A(v)+2qw$. Each step adding $s-u$ uses (WP10) with $p=A(u)$ and $h=q(s-u)$. For adding or subtracting $L$ use $s=u+L$, reversing the identity when needed. During modular addition the intermediate $w$ are between 0 and $2L$, and in the final straight walk their absolute values are at most $l$. The positions where (WP10) is used therefore have $|x|,|x+h|\le6ql\le m_*-2$ since $6q(N/512+1)+2<qN/64$ by (WP8). We allow intermediate exponents outside the original index interval, since powers of $b$ and the character are defined there. Starting from the fit at $A(v)$, (WP10) gives norm at most $(1+12N)H$ and error below $(1+6N)\Delta$. This proves (WP9).

#### 2.3. How many midpoints can be lost

Consider blocks with $g\le K$. Let $\tau$ be the fraction of the $N$ indices in their occupied residues. Partition each such block into its $g$ residue classes and keep every other block whole. Omit the zero classes given by (WP9). The remaining pieces are at most $JK$ arithmetic progressions of total length $(1-\tau)N$. By the triangle inequality, the subprogression bound and concavity applied to their lengths $l_i$,

$$
 1\le\sum_i(l_i/N)^{1-\gamma}
 \le (JK)^\gamma(1-\tau)^{1-\gamma}.
$$

It follows that $\tau\le27/511$ since $\log_2(JK)=27$ and $\log_2(1-\tau)\le-\tau$. Each occupied class here contains at least $N/(Jg)-2\ge0.99N/(Jg)$ positions by (WP8). Thus

$$
 \sum_{\text{blocks with }g\le K}\frac1{Jg}
 \le \frac{100}{99}\frac{27}{511}.
 \tag{WP10a}
$$

For positive integers $d$ write $x_d=2\sin(d\theta_\ell)$. In the rest of the proof $i,j,k,l,c$ denote indices **in the chosen progression**. The offsets $d,r$ in the polynomials denote differences of the physical exponents, including the factor $q$.

#### 2.4. First pairs

Sum (WP7) over ordered pairs $A(i),A(j)$ with $i,j$ of the same parity. The sum is at least $S^2/2$ by the sum of the squared norms of the two parity sums.

For any product of two subprogressions of lengths $l_1,l_2$, Cauchy–Schwarz gives an upper bound $S^2(l_1 l_2/N^2)^{1-\gamma}$ for the inner-product sum there. All terms are nonnegative, so it also bounds any part of that sum.

Discard pairs with $|i-j|<N/32$. In the partition into $32$ bins by $\lfloor32i/N\rfloor$ these pairs lie in equal or adjacent bins. Each bin has length at most $1.01 N/32$. Thus the cost divided by $S^2$ is at most

$$
 96(1.01/32)^{2-2\gamma}<1/8 .
$$

Here and below decimals denote rationals and $2^x\le1+x$ on $[0,1]$ suffices for checking fractional powers.

Write $k=(i+j)/2$. Also discard pairs for which $k$ is in the occupied residue of its block. For a fixed midpoint block with $g\le K$ put $D'=2Jg$. Partition $i$ into its $J$ blocks and then modulo $2g$. Each of the $D'$ progressions has at most $N/D'+1\le1.01N/D'$ positions. The residue of $j$ is determined modulo $2g$ by $i+j\equiv2u\bmod 2g$. Since $j=2k-i$ and the two blocks for $k,i$ have real interval lengths $N/J$, the possible $j$ lie in an interval of length at most $3N/J$ intersected with the index range. This gives a containing progression of length at most $3N/D'+1\le3.01N/D'$. Hence the cost divided by $S^2$ for this midpoint block is at most

$$
 D'\left(\frac{1.01\cdot3.01}{(D')^2}\right)^{1-\gamma}
 \le \frac{1.01\cdot3.01}{2Jg}(1+56\gamma),
$$

since $D'\le2^{28}$. For a block with $g>K$, drop its interval restriction. For each of the $2g$ residues of $i$ the residue of $j$ is fixed, and both lengths are at most $\lceil N/(2g)\rceil\le N/g$ since $g\le N$. The total midpoint discard divided by $S^2$ is therefore at most

$$
 \frac{1.01\cdot3.01}{2}(1+56\gamma)
       \frac{100}{99}\frac{27}{511}
       +2J K^{-1+2\gamma}<1/8
 \tag{WP10b}
$$

by (WP10a). The two kinds of discards together cost less than $S^2/4$.

After keeping $i>j$ and requiring both positions bad, the surviving inner products sum to at least $S^2/8$. For such a pair,

$$
 d=q(i-j)/2\ge m_*,
 \qquad b^{A(i)}-b^{A(j)}=\mathrm i b^{A(k)}x_d .
$$

By (WP7) and tag invariance its contribution is $K_{A(k)}(x_d)$. The pair is determined by $(d,k)$. The surviving set $\mathcal A$ thus satisfies

$$
 \sum_{(d,k)\in\mathcal A}K_{A(k)}(x_d)\ge \alpha^2 N^2/8.
 \tag{WP11}
$$

#### 2.5. Second pairs

For a fixed $d$ and a set $F$ of centres $k$ of one parity, use the Gram vectors

$$
 Z_{d,k}(u,v)=\chi_{A(k)}(z(u-v)x_d).
$$

The projection on constants gives

$$
 \sum_{k,l\in F}\langle Z_{d,k},Z_{d,l}\rangle
 \ge\left(\sum_{k\in F}K_{A(k)}(x_d)\right)^2 .
 \tag{WP12}
$$

The diagonal entries are one. For $k\ne l$ set $c=(k+l)/2$, $r=q|k-l|/2$. The inner product in (WP12) is nonnegative and equal to

$$
 K_{A(c)}(x_dx_r)=K_{A(c)}(P_{d,r}(t)).
$$

This follows as before by using the quarter turn and the identity $x_dx_r=-P_{d,r}(t)$. We want $c$ outside $C$ in its block. Then $\chi_{A(c)}\notin G_{d+r}$ because $d+r\ge m_*$.

Set $G=2^{32}\alpha^{-4}$. Blocks with $g\le G$ are called small and the others large. One type contributes at least $\alpha^2 N^2/16$ to (WP11).

* For the small type, group the surviving $(d,k)$ by $d$, block, and $k\bmod 2g$. There are at most $2NJG$ groups, since $d$ has at most $N$ possible values. Within each group the midpoint $c$ is in the same block and congruent to $k\bmod g$, so it is outside $C$ by the first discard of occupied residues. Summing (WP12) and using Cauchy–Schwarz gives at least $\alpha^4 N^3/(512JG)$ before removing diagonals. Diagonals cost at most $N^2$, leaving at least $2^{-54}\alpha^8 N^3$ by (WP8).
* For the large type, group by $d$, block and parity of $k$. The sum is at least $\alpha^4 N^3/(512J)$ before discards. In all the large blocks together, at most $N/G+J$ midpoint indices can be in their respective $C$. For each such index and each $d$, at most $N$ ordered pairs have that midpoint. These entries and all diagonals therefore cost at most $(N/G+J+1)N^2$. Using (WP8) leaves at least $2^{-54}\alpha^8 N^3$ here too.

In both cases each ordered pair counted at a fixed $d$ is determined up to exchange by $r,c$. We have $1\le d,r\le n_0$. Discarding one of the two orders, summing over all $n_0$ possible physical centre indices, and using nonnegativity and (WP8), gives

$$
 \frac{1}{n_0^3}\sum_{j=0}^{n_0-1}\sum_{d,r=1}^{n_0}
 1_{\neg G_{d+r}}(\chi_j) K_j(P_{d,r}(t))
 \ \ge\ 2^{-55}\alpha^8(N/n_0)^3
 \ \ge\ 2^{-55}\alpha^{8+3\cdot 512} .
$$

Averaging over the frozen choices from (WP6) proves (WP5), with a spare factor of two.

### 3. From the line to the whole plane

Return to the nonempty input list $\mathcal D$ in (P1) and write $c>0$ for its lower length bound. For its tolerance $\eta$ define

$$
 \begin{aligned}
 a_*&=\eta/4,& \alpha&=a_*^2/2,&
 n_0&=\lceil2^{62}\alpha^{-520}\rceil,\\
 D_0&=2n_0,& \rho_*&=2^{-56}\alpha^{1545},&
 \Delta&=\eta/(1024n_0),\\
 \delta'&=\Delta/32,& \varepsilon&=\rho_*/32 .
 \end{aligned}
 \tag{WI17}
$$

Take $M$ the least power of two at least $1024/\rho_*$, and $B$ the least integer at least $\max(2^{16},D_0,M,16/\varepsilon,1/\delta')$. In §1 use these parameters and $P=P_{d,r}$ for $1\le d,r\le n_0$. There are at most $B^2$ polynomials. Their degrees $D=d+r$ are in $[2,D_0]$, their leading coefficients are $2^D$ and their absolute coefficient sums are at most $4\cdot3^D$ by the Chebyshev recurrence. With $H_0$ already determined in §1 take

$$
 H=\frac{256M^8(H_0+1)}{c},\qquad
 H_*(\eta)=16n_0\cdot256M^8(H_0+1).
 \tag{WI18}
$$

The weak cap $16n_0 H=H_*(\eta)/c$ is independent of the number, largest length and arithmetic complexity of the probes.

Use the rational unit vectors

$$
 \mathcal U=\left\{\mathrm i^j\frac{M^2-r^2+2\mathrm i Mr}{M^2+r^2}:
     0\le j<4,\quad 0\le r<M/4,\quad j,r\in\mathbb Z\right\}.
 \tag{WT1}
$$

There are $M$ distinct points because the parameter range $0\le r/M<1/4$ traces an arc shorter than a quarter turn with strictly increasing angle. Each point has common coordinate denominator at most $2M^2$. For any two nonparallel differences $c_1=u-v$, $c_2=u'-v'$ of tags we have $|\det(c_1,c_2)|\ge1/(16M^8)$ by clearing the four denominators. The inverse matrix entries have magnitude at most $32M^8$.

Set $\mathcal B=\{uz:u\in\mathcal U,\ z\in\mathcal D\}$. Since $1\in\mathcal U$, the input probes occur in $\mathcal B$. For every $z\in\mathcal D$, $w\in\mathcal B$ and every nonparallel pair $c_1,c_2$ of differences, put in $\mathcal X$ the two real coordinates solving

$$
 w/z=c_1 x_1+c_2 x_2 .
 \tag{WT2}
$$

Here $w/z$ is complex division. Choose a common real number field for these algebraic coordinates by Appendix A, and scale its generating element by the leading coefficient of a primitive minimal polynomial to make the generator integral. The resulting monic polynomial is obtained by substitution and clearing powers of that coefficient. We may use this field as $\mathcal A$, and the product of the finitely many power basis denominators as $d_X$. More generally any quotient as in §1 with the prescribed physical values of the coordinates suffices. Choose any admissible $R$ in (WI3). Denote it by $R_{\rm alg}$ below, reserving $R$ for a rotation.

Apply §1 with this one list. Make the word rotation from §2, using the actual physical numbers in each factor,

$$
 b_\ell=t_{\ell,0}+\mathrm i\sqrt{1-t_{\ell,0}^2},\qquad
 R=\prod_\ell b_\ell^{j_\ell},\qquad 0\le j_\ell<n_0 .
 \tag{WI23}
$$

Use independent uniform exponents. The output of (P1) is the list of $Ru$ over all exponent choices and an independent uniform tag $u\in\mathcal U$. Including repetitions its size is at most $M n_0^{R_{\rm alg}^{440}}$.

#### 3.1. Bounding the second chord average

Fix a character $\chi$, a rotation $R$, an input probe $z$ and $1\le d,r\le n_0$. Set $D=d+r$. Suppose $\chi_R$ fails $G_D$ in (WP3) with the above $\mathcal B,\Delta,H$. For each ordered pair of tags $u,v$ consider the character of the algebra

$$
 x\longmapsto\chi_R(z(u-v)x_0).
$$

Call this pair successful if (WI5) holds for its phase and $P_{d,r}$. By (WI6) each success provides one slope of modulus at most $H_0$ fitting all the indicated tests to error below $\delta'$.

If two successful differences $c_1,c_2$ were nonparallel, let their slopes define the values of a single ordinary real linear form on this basis of the plane. Composing with division by $z$ gives a form of norm at most $128 M^8H_0/c$ by the inverse bound after (WT1). For each $w\in\mathcal B$ the two slopes fit at $x_1,x_2$ from (WT2). Applying additivity gives a fit at $w$ with error below $2\delta'$. Using the same two coordinates multiplied by the same $2T_m(t_{\ell,0})$ gives the fit on every other probe of (WP3), since $m\le D-2$. This contradicts the assumed failure.

All successful nonzero differences are therefore parallel. For each first tag $u$, a line in this direction through $u$ meets the unit circle at most once more. Including the diagonal at most $2M$ pairs succeed, also if no nonzero difference succeeds. Expanding $K_R$ with its two independently uniform tags proves

$$
 \mathbb E_\ell K_R(P_{d,r}(t_{\ell,0}))
 \le 2/M+\varepsilon<\rho_*
 \qquad(\chi_R\notin G_{d+r}).
 \tag{WI25}
$$

The diagonal was counted even if its mean is identically one. No change of variables requiring the tags to form a group is made.

#### 3.2. The common law

Write $E$ for failure of the weak fit on $\mathcal B$. If for some $z\in\mathcal D$ we had

$$
 \left|\mathbb E_{R,u}1_E(\chi_R)\chi_R(uz)\right|\ge a_* ,
$$

then (WP4) would follow from Cauchy–Schwarz since $2\alpha=a_*^2$. By (WP5) the second chord average with failure indicator is at least $\rho_*$ for **each** index $\ell$. Averaging over all indices contradicts (WI25), which can be applied after fixing $R,d,r$. In particular no conditional independence of a character from a generator used to rotate it was assumed.

For each weakly good $R$ take one fitting form $\xi_R$ on $\mathcal B$. Give the ordinary frequency $x\mapsto\xi_R(ux)$ the original probability of $(R,u)$, and omit the bad outcomes. The same choice works for every $z\in\mathcal D$, since $uz\in\mathcal B$. The complex error is below

$$
 a_*+2\pi\,16n_0\Delta
 =\eta/4+2\pi\eta/64<\eta/2.
 \tag{WI26}
$$

This proves (P1) with the cap (WI18). The good event is tested before the independent tag is drawn. The only symmetry required of the tag list was quarter-turn invariance.

## Part VI. Size and arithmetic

### 1. A common radical list for the graph

Use Part III, §4 and the parameters of (WI17)–(WI18) at $\eta=1/(256u)$, $c=1/p$. Here $R=\max(B,p)$ is an integer resource bound for (WI3). It is distinct from a word rotation. Logarithms throughout the count are to base two. We have

$$
 p,T,N\le X^{10},\qquad R\le X^{8192},\qquad
 \log(H_c+1)\le R^{19},\qquad R^{1024}\le h .
 \tag{RG5}
$$

Indeed $\alpha^{-1}=2^{21}u^2\le X^4$, $n_0\le 2^{63}\alpha^{-520}$, $M\le2^{67}\alpha^{-1545}$ and $1/\delta'=2^{23}un_0$. These bounds control all terms in the maximum defining $B$ by $X^{8192}$ since $4\cdot1545+6<8192$. The grid sizes follow from (Y2). Use $\log C_0=B^{17}$, $A=64D_0^2$ and $D_0,M\le B$ in (WI18) to get the cap bound. The last inequality uses $8192\cdot1024=2^{23}$.

#### 1.1. Rational sampling on the circle

Take the least power of two at least $2^{17}u(H_c+1)$ and use that many equally spaced rotations. For $|z|\le2$ and $\|\xi\|\le H_c$ the Lipschitz constant per turn of $S\mapsto e(\xi(Sz))$ is at most $8\pi^2 H_c$. Thus the quadrature error is below $\eta_*=1/(1024u)$.

Replace each rotation by a rational one using one of the two charts

$$
 S(x)=\pm\frac{1-x^2+2\mathrm i x}{1+x^2},\qquad |x|\le1.
$$

These cover the circle and have derivative of modulus at most two. Round $x$ to the nearest grid point of mesh $1/G$ in this interval for $G=\lceil2^{20}u(H_c+1)\rceil$. This adds at most $8\pi H_c/G<\eta_*$. Use the positive chart on the right semicircle and the negative on the left, resolving ties in a fixed order. On either chart $x$ is the imaginary part of the signed point divided by one plus its real part. Thus the rounding uses algebraic comparisons. The common denominator of the two coordinates of each resulting point is at most $2G^2\le2^{R^{21}}$.

To shorten the list, write the integrands as $e(v_1\cos\theta+v_2\sin\theta)$ with $|v_i|\le2H_c$. Use the frequency grid on this square, of spacing $1/(2^{20}u)$ with endpoints included, at most $D_g=3+\lceil2^{22}uH_c\rceil$ choices per coordinate. As in (BB3) choose a uniform sample of size

$$
 m_{\rm cir}=\left\lceil1024(1+2\lceil\log_2 D_g\rceil)/\eta_*^2\right\rceil
 \le R^{24}.
$$

The probability of error above $\eta_*/2$ somewhere on the grid is at most $4D_g^2\exp(-m_{\rm cir}\eta_*^2/128)<1$ by the two real tests in Part IV, §1. Use the first list passing those tests against $\eta_*/4$ individually. These are comparisons at roots of unity since the rotations and grid frequencies are rational. The difference of the two averages has Lipschitz constant at most $8\pi$ in maximum frequency distance, so the sampling error everywhere is below $\eta_*$. The selected list $\mathcal S$ therefore satisfies

$$
 \left|\mathbb E_{S\in\mathcal S} e(\xi(Sz))-\Omega_2(\|\xi\||z|)\right|
 <3/(1024u)\qquad(|z|\le2,\ \|\xi\|\le H_c).
 \tag{WI19}
$$

#### 1.2. Two components suffice for each pair

For (WI16) take the list of $S z_1,S z_2$ over $\mathcal S$. In (WT2) work in the algebra with $Y^2=m$ and roots $\sqrt m,-\sqrt m$, with the first physical. Each ratio of the two basic vectors is one or one of

$$
 \frac{(a-\mathrm i b)Y}{a^2+b^2},\qquad
 \frac{(a+\mathrm i b)Y}{m}.
$$

All remaining factors of $w/z$ are tags, preliminary rotations or their conjugates. Both components of every ratio have modulus at most $2p$, so (WT2) gives component sizes at most $128p M^8$ for the entries of $\mathcal X$. Clear each column of its rational matrix by a factor at most $4M^4$. The resulting integer determinant has absolute value at most $128M^8$, and the original inverse has denominator dividing this determinant by the adjugate formula. Each entry of $\mathcal X$ therefore has a denominator into $\mathcal O$ at most

$$
 2p^2(2M^2)^2 2^{2R^{21}}\cdot128M^8\le 2^{R^{23}},
$$

allowing two preliminary rotations and two tags. There are at most $2|\mathcal B|^2M^4\le R^{58}$ entries since $|\mathcal B|\le2M R^{24}$. Their product of denominators has logarithm at most $R^{81}$, and the two roots have modulus at most $p$ and separation at least two. This proves (WI3) with the $R$ of (RG5), even for square $m$. No common field containing the data of other pairs is required for this estimate.

#### 1.3. Radicands, denominators and coefficients

Per pair we need at most $R^{440}$ generators of (WI23), $M\le R$ tags and $R^{24}$ preliminary rotations. The number $b_{\rm out}$ of output words in the product over all pairs, counted with repetition, satisfies

$$
 \log b_{\rm out}\le10p^4\big(R^{440}\log n_0+25\log R\big)\le R^{450}.
 \tag{WI27}
$$

For each generator write its physical cosine from (WI7) as $(a'+b'\sqrt m)/d'$ with integer entries, $d'=AL>0$. In dimension two substitute $\sqrt m=p$ first, so $b'=0$. In either case $|a'|,|b'|,d'\le 2^{R^{404}}$ by (WI8) and $0\le n_1<Q$. The exact generator is

$$
 \frac{a'+b'\sqrt m+\mathrm i\sqrt{d'^2-a'^2-b'^2m-2a'b'\sqrt m}}{d'}.
 \tag{RG6}
$$

The outer radicand is nonnegative physically. Allocate one index of (RG2) to this generator with $(m_i,a_i,b_i)=(m,d'^2-a'^2-b'^2m,-2a'b')$. There are at most $10p^4 R^{440}\le R^{446}$ indices. Each of the three integer magnitudes is at most $2^{R^{405}}$, far below $2^h$. In dimension two every $b_i$ is zero as required.

Take one denominator for the first two coordinates of **all** the points in (Y13). Multiply $p$ by the product of all generator denominators to power $n_0$ and by all tag and preliminary denominators once per list entry in every pair. Each word's denominator times $p$ divides it. There are at most $R^{450}$ factors counting powers, all at most $2^{R^{405}}$, so this common denominator has logarithm at most $R^{855}$.

Represent the planar sum in (Y13) as a complex number. Expand in the indexed monomials of (RG3) with Gaussian integer coefficients after clearing denominators. Reduce by $s_i^2=m_i$ and $r_i^2=a_i+b_i s_i$. We need no independence of these monomials. For a coefficient $a+\mathrm i b$ use size $|a|+|b|$, and sum these sizes over all monomials. Multiplication before reduction is submultiplicative for this size.

One factor of (RG6) in the numerator changes just one index. Multiplying any reduced monomial by $s_i$ or $r_i$ at that index and reducing costs a factor at most $(1+m_i)(1+|a_i|+|b_i|)$, since at most one substitution of each kind is needed. Including the three coefficients in the numerator, the total cost factor per multiplication is at most $2^{R^{407}}$. This also bounds a tag numerator, preliminary numerator or the grid integer pair of norm at most $2N$. There are at most $R^{450}$ such factors per summand including its grid pair. The remaining adjustment to the common denominator is at most $2^{R^{855}}$. Finally sum the $b_{\rm out}$ terms. By (WI27) the logarithm of one plus the resulting coefficient size is at most

$$
 1+R^{407}R^{450}+R^{855}+R^{450}\le R^{860}\le h .
$$

Taking the real and imaginary coefficients gives (RG3) with one fixed list of triples and denominator. Thus (Y13) is contained in (RG4). This proves the promised stronger subset statement, including the simultaneous weights of (Y5).

### 2. Counting and algebraic descriptions

Pad shorter lists to length $h$ by triples $(1,0,0)$, extending each coefficient list by zeros for monomials with nontrivial new factors. There are $4^h$ indexed monomials, regardless of relations in the actual field. A triple has at most $2^{4h}$ choices, the denominator at most $2^h$ choices, and each of the two coefficient lists at most $2^{(h+2)4^h}$ choices. Use only lists of length exactly $h$ after this padding. The base two logarithm of the number of generated points before merging is at most

$$
 4h^2+h+2(h+2)4^h+(n-2)\log N
 \ \le\ 2^{4h}
 \tag{RG7}
$$

using (RG5) and $n\le X\le h$. This gives the vertex bound of Part I.

The field of a point has degree $d_*\le4^h$ by at most two quadratic adjunctions per index. Every $s_i,r_i$ is an algebraic integer by the monic equations in (RG2) and transitivity of integrality (Appendix A). Every complex conjugate of $s_i$ has modulus at most $2^{h/2}$ and every conjugate of $r_i$ at most $(2^h+2^h 2^{h/2})^{1/2}\le 2^h$. This calculation allows negative conjugate radicands. For either horizontal coordinate $x$, the integral numerator $d x$ therefore has conjugates bounded by $4^h 2^h 2^{2h^2}$. Take the product of $dZ'-\sigma(d x)$ over field embeddings $\sigma$, using $Z'$ as the polynomial variable. It has integer coefficients by the multiplication matrix calculation in Appendix A and integrality. Its leading coefficient is $d^{d_*}$. Its coefficient sum in absolute value is bounded by

$$
 \big(2^h+4^h 2^{h+2h^2}\big)^{4^h}\le 2^{\,2^{3h}}.
$$

For the vertical grid take $pZ'-j$. Its degree and height fit the same bounds by (RG5).

For a selected real root of a nonconstant integer polynomial of degree at most $\Delta$ and height at most $H'$, take dyadic endpoints with denominator $2^J$ and numerators of magnitude at most $2^J(H'+3)$, where

$$
 J=10+4\Delta^2\lceil\log_2(4(H'+1))\rceil .
\tag{18}
$$

Indeed for the primitive squarefree part the leading coefficient has magnitude at most $H'$ by integral factorisation. The nonzero discriminant has absolute value at least one. Bounding all other root differences by $2(1+H')$ shows distinct roots are separated by at least $(4(H'+1))^{-2\Delta^2}$. An interval of two adjacent mesh widths can therefore isolate the chosen root, including a root on a mesh boundary. Rational polynomial arithmetic, root counts by the signed remainder sequence and refinement distinguish the selected algebraic values. For a comparison of values from two polynomials one may apply the same bound to their product. In particular equality of vertices and the edge predicate can be decided exactly.

Here $\Delta=4^h$ and $H'=2^{2^{3h}}$ give $J\le 2^{8h}$. Both endpoint bounds fit $2^{2^{9h}}$. As $Z=16h$, this proves every bound in Part I.

### 3. One proof in arithmetical comprehension

Numerical arrays, radical expressions and finite computation histories have natural number codes of variable length. For (RG4), enumerate integer lists in (RG2), test the radicands, and at each valid list enumerate denominators, coefficient pairs in (RG3) and grid tuples in (Y2). Merge equal points and test sums of squared differences against one. All operations on algebraic numbers have terminating arithmetic implementations. The [algebra note](../verification/algebra.md) gives the root selection, sign tests and field algorithms, including bases when the number of adjunctions varies.

For the separation estimate in §2 we detail the integrality step. For a squarefree polynomial of degree $d$ with leading coefficient $a$ and roots $r_i$, the product $a^{2d-2}\prod_{i<j}(r_i-r_j)^2$ is integral. Indeed the unscaled symmetric polynomial has individual degrees at most $2d-2$. Cancel its lexicographically leading monomial with exponents $m_1\ge\cdots\ge m_d$ by a multiple of the product of elementary symmetric functions with powers $m_i-m_{i+1}$, taking $m_{d+1}=0$. The latter uses $m_1$ factors and has the same leading coefficient after scaling. Continue down the finite list of monomials of the given total degree, never increasing the individual degree bound. Each elementary symmetric function has denominator dividing $a$ by expansion of the polynomial. This proves the assertion, including for a nonmonic polynomial.

Use an ordered list and the first successful choice in finite samplings. In (BB3) it suffices to check the real and imaginary errors at grid points against $\beta/4$. For the finite probabilities used here these comparisons are algebraic. A positive angle generator at a prescribed rational turn can be selected among roots of unity by their order around the circle, using signs and oriented areas. In (WI19) the initial dyadic rotations can also be obtained by half angles and multiplication. The rational replacements, the finite spherical quadrature and the floors or ceilings in (WI7) use algebraic comparisons. The sizes of auxiliary searches need not be bounded by the lengths of the coordinate descriptions.

On a physical group, clear denominators in a rational basis. Integer column or row operations on the generators give a free basis without replacing the group by its saturation. For the first nonzero coordinate take the gcd there, expressing it by successive Euclidean operations on pairs with determinant one. Subtract multiples to clear that coordinate on the other generators. Recurse on the remaining coordinates and discard zeros. The resulting nonzero rows have distinct pivots, so are rationally independent. This proves the extension property in Part II. On the finite torus use one cyclic character in each coordinate. Summing geometric progressions gives orthogonality and the resolution of the identity, by multiplying the one-coordinate sums. Thus both Parseval and the simultaneous character expansion in (14) are finite equalities, also for vector-valued data by summing components.

All spherical averages used in the argument reduce to explicit moments, one-variable integrals or finite sums with errors tending to zero. For example, the substitution $x=\sin u$ removes the singular density at $n=2$ and leaves a nonnegative integer power of cosine. Power series, their derivatives on bounded intervals and elementary integrations by parts can be implemented by polynomial approximation with the factorial tail bounds in Part I. Integration by parts for polynomials follows by cancelling terms after differentiating a product. The bounded-variation estimate for the density can also be applied first on closed internal intervals and extended by the integrable end tails. In (U5) the estimates themselves give the Cauchy name for each fixed table. A statement that the infimum over tables is at least a given rational just means the corresponding lower bound for every coded table. The infimum can also be coded by its arithmetic rational cut. No infimum over arbitrary colourings of space is required.

The spacing and interpolation steps need arithmetical order comparisons of finitely many real numbers. The maximum in (WP8) has rational exponent and can be compared after clearing the power. The additional finite field arguments in Part IV choose the extension degree before the corresponding field calculation. Only algebraic roots are needed in the power-sum argument and only finitely many coefficients of a series are used at a time. The real additive phases on the finite-dimensional algebras are evaluated only on specific elements. For the actual applications these phases are restrictions of the character on the physical span extended as in Part II, precomposed with evaluation at a real algebraic root. Every argument of (WP10) lies in the same finite algebraic setting, including negative powers of a rotation. Neither interpolation at complex arguments nor subtraction of an ordinary real phase assumes that the original character respects scalar multiplication.

For successive planar replacements there is a useful finite choice of witnesses. A character in (7) is specified by a finite tuple of real phase lifts. For the torus characters these lifts may be taken rational. Each band test in Part V is arithmetic in their codes. Indeed a norm bound and finitely many strict phase inequalities admit a rational witness whenever they admit a real one, by perturbing slightly inward and using continuity. Alternatively, round the two coordinates of each retained frequency in (P1) towards zero on the mesh

$$
 \frac{1}{\lceil128(1+B')/\eta\rceil},
 \qquad B'\ge\max_{z\in\mathcal D}|z| .
$$

Here $B'$ is a rational upper bound for the length of the actual input tests to that use of (P1). The norm does not increase. The additional complex error is at most $2\pi\sqrt 2\,\eta/128<\eta/8$. The proof of Part V gave error below $\eta/2$ before rounding. Thus one can search through lists with one slot per word, each occupied by a rounded frequency with the word's original mass or left empty, using strict error below $\eta$. This test has a single fixed arithmetic definition, using evaluation to rational precision.

All slots and choices are finite before the plane induction. For every string of at most $n-1$ replacements the quantities being tested use the original lifts and a finite list of rationals. All string tests can therefore be placed in one table by arithmetical comprehension. Induction on the number of planes uses this table as a parameter. In particular there is no appeal to iterated comprehension of unbounded logical complexity. For (Y6) one plane suffices after freezing other factors. All tuples, word multiplicities and selected empirical samples have finite codes.

Test noncolourability by examining all $k^{|V|}$ assignments. With verification traces for the input and output, the assertion has a single universal block of number inputs followed by existential number witnesses with a finite verification predicate. [Arithmetic conservation](../verification/conservation.md) gives the corresponding PA provability claim. All sizes come directly from the construction.

## Part VII. Labelled examples

### 1. Two marked tetrahedra in three dimensions

Take $k=6$. Use the four triples of signs with product $+1$, divided by $\sqrt8$, as vertices $v_1,\ldots,v_4$. Two different triples differ in two places, so their distance is one. Add the mark $v_0=d(1,1,1)/\sqrt8$ and take two tests with

$$
 (d,b)=(0,1/10),\qquad (7/4,17/100).
$$

Let $I_{ij}$ denote colour equality. If $l$ vertices have the colour of the mark then

$$
 1-\sum_{i=1}^4 I_{0i}+\sum_{1\le i<j\le4} I_{ij}
 \ge 1-l+\binom l2=\frac{(l-1)(l-2)}2\ge0 .
$$

Multiply by $6b/5$ and use $I_{ij}=(1+5L_{ij})/6$. This gives (1) with $A=8b/5$, unordered mark coefficients $-b$ and unordered vertex coefficients $b$. Choose $z=91/1000$, $a=131/50$. The objective is exactly $-1/1000$. Use $g=1/1000$, hence $u=3144$ and $X=68728$.

In dimension three $\Omega_3(t)=\operatorname{sinc}(2\pi t)$, where $\operatorname{sinc} x=\sin(x)/x$ with value one at zero. This follows by integrating the constant density in (5). The marked squared distances in units of $1/128$ are $48$ four times for the first test, then $27$ once and $251$ three times for the second. Subtracting the six vertex coefficients per test from the unit coefficient leaves one. Thus for $x=2\pi t$ the desired function equals

$$
 \frac{91+\sum_{q} w_q \operatorname{sinc}(x\sqrt{q/128})}{1000},
 \qquad (q,w_q)=(128,1000),(48,400),(27,170),(251,510).
 \tag{T3}
$$

For $x\ge32$ the numerator is at least $91-2500/x>1$, using the lower bounds $1,0.60,0.45,1.40$ for the four radii. On $[0,32]$ use $x=j/16$ for $0\le j\le512$. At each node replace the sinc by

$$
 \sum_{i=0}^{79}\frac{(-qj^2/(128\cdot16^2))^i}{(2i+1)!}.
$$

The omitted terms alternate beginning with a positive term, with ratio in absolute value below one since $251\cdot512^2<160\cdot161\cdot128\cdot16^2$. Thus this is a lower bound. Multiplying the numerator in (T3) after replacement by $V=159!(128\cdot16^2)^{79}$ gives integers. The least such integer is attained at $j=73$ and is at least $8V/5$. This is the calculation in `two_tetrahedra` of the [integer checker](../scripts/check_hn_three.py). In particular the nodal lower bound for (T3) is $8/5000$.

The second derivative in $x$ of (T3) has modulus at most $\sum w_q q/(3\cdot128\cdot1000)<1$ by integrating the second moment of the uniform law on $[-1,1]$. The interpolation loss is at most $1/(8\cdot16^2)$ by subtracting the affine interpolant and bounding the difference by the quadratic with second derivative $-1$ and endpoint values zero, in both signs. The resulting lower bound exceeds $1/1000$. This proves (3), with slack.

The [input](hn-radial/sphere3.json) spells out the raw equal-label coefficients. The second command checks the [saved description](hn-radial/sphere3-radicals.json) of (RG4), including its grid and radical bounds. Run from the repository root.

~~~
python scripts/check_hn_three.py
python scripts/hn_radicals.py research/hn-radial/sphere3.json --replay research/hn-radial/sphere3-radicals.json
~~~

The conclusion is a graph requiring at least seven colours. It is specified by (RG1)–(RG4) at $X=68728$. Its third coordinate has $p=2199023255552$ and $N=766396987955216384$. Neither replay enumerates its vertices.

### 2. Five labels in the plane

This application separates one geometric input from the general transfer. Put $T_1=2$, $T_{j+1}=2^{T_j}$, and take

$$
 L=T_6/2^{32},\qquad s=2^{13-L},\qquad
 q=\lceil (L-13)/2\rceil,\qquad r=2^{-q}.
$$

On the square $D=[-4096,4096]^2$ of area $M=2^{26}$, colour each of the $4^L$ half-open dyadic cells of side $s$ with one of five colours. Boundary choices on null sets are immaterial. For the resulting indicator vector $f$ extended by zero off $D$, the hypothesis needed here is

$$
 \mathcal E(f)=\int_D\mathbb E_{\omega\in S^1}
               \langle f(x),f(x+\omega)\rangle\,dx
 >1720M\sqrt s\qquad\text{for every such assignment}.
 \tag{B8}
$$

The average on the circle has mass one. The [companion paper](../releases/v1.0.0/plane.pdf), (SM15)–(SM16), supplies this input by proving $\mathcal E(f)>\epsilon$ with $\epsilon\ge 2^{11}M\sqrt s$. The [geometry record](../verification/plane.md) traces its prerequisites. The implication below uses (B8) as an explicit premise. Neither Theorem 1 nor Theorem 2 needs this premise.

Take the centres of the $4^L$ cells of side $s$ in $D$. Select every unordered pair $e$ of centres whose distance is in $[1-2s,1+2s]$. Put

$$
 w_e=\frac{s^3}{2048Mr}=2^{2+q-3L}\quad\text{on selected pairs},
 \qquad W=\sum_e w_e .
\tag{B9}
$$

Unselected pairs have weight zero. This is an arithmetic formula even for $W$. With $N=2^L$, the number of selected pairs is half the sum of $(N-|i|)(N-|j|)$ over $|i|,|j|<N$ satisfying $(1-2s)^2\le s^2(i^2+j^2)\le(1+2s)^2$.

For each $x$ in a cell $Q$, the directions with $x+\omega$ in another cell $R$ have normalised angular measure at most $s/4$. Indeed their pairwise chords have length at most $\sqrt2 s$. Set $\beta=2\arcsin(s/\sqrt2)\le\pi s/2$ by convexity of arcsine on $[0,1/\sqrt2]$. Unwrap the directions about any one of them in $[-\beta,\beta]$. Since $2\beta\le\pi$, every pairwise difference in this interval is its shorter angular separation, hence at most $\beta$. The whole set fits in an arc of length $\beta$. Also, the two centres differ from unit separation by at most $\sqrt2 s$. Thus each ordered pair contributes at most $s^3/4$ to $\mathcal E(f)$, and a nonzero contribution requires a selected pair. By (B8), after combining the two orders,

$$
 \sum_e w_e1_{\rm same}\ge \frac{\mathcal E(f)}{1024Mr}
           >1720/1024=215/128 .
\tag{B10}
$$

For each first cell the entire second cells lie in an annulus of radii $1\pm3s$, of area $12\pi s<48s$. Thus there are at most $48/s$ per first cell. It follows that

$$
 W\le\frac{12}{1024r},\qquad
 \sum_e w_e\sup_t|\Omega_2(|u_e-v_e|t)-\Omega_2(t)|
 \le 2\sqrt{2s}\,W\le3/64
$$

by (B2), with $u_e,v_e$ the two centres. Here $s\le1/16$ and $\sqrt s/r\le\sqrt2$.

Use one local test with

$$
 A=W/5-1,\qquad S(u,v)=S(v,u)=2w_{\{u,v\}}/5,\qquad
 S(u,u)=0,\quad a=4W/5,\quad z=1/4 .
\tag{B11}
$$

Using $I_{ij}=(1+4L_{ij})/5$, the local score is weighted agreement minus one. Its margin exceeds $87/128$. The objective gap is $3/4$ and the Fourier side is at least $1/4-(4/5)(3/64)=17/80$.

The normalised gap is $3/(4W)\ge64r$, since (B10) rules out $W=0$. Take $u=2^{q-6}$ in (RG1). As $\log_2 X\le L$, we get $\log_2 Z\le4+2^{23} L<T_6$, so $Z<T_7$. Under (B8) the graph (RG4) therefore needs at least six colours and has fewer than $T_9$ vertices. Its coordinates use only square roots of integers and field operations. Coordinate degrees are below $T_8$ and heights and endpoint magnitudes below $T_9$. Deleting vertices while the obstruction survives gives a graph with chromatic number exactly six. Indeed deleting any one remaining vertex permits five colours, and that vertex can be given a sixth.

Only the auxiliary diagram uses near-unit distances. The output uses equality at distance one throughout. The inequality (B10) is tested on assignments of all five labels, with the single constant term in (B11). No estimate for the density of a single colour class is required.

### 3. Two expanded subgraphs

Here are two small instances where the output includes explicit vertices. Both constructions take two copies of a graph with two tips. The base of each copy is an $n$-clique and both tips are unit neighbours of every base point. Hence in $n+1$ colours the two tips must agree. The copies share the origin as one tip and their other tips are a unit apart. This proves noncolourability with $n+1$ colours.

**Seven points in the plane.** For $\sigma=\pm1$ take $A_\sigma=(\sigma/2,\sqrt{11}/2)$ as the outer tip. In the copy from the origin to this point, the two base points are

$$
 A_\sigma/2\ \pm\ (-\sqrt{33}/12,\ \sigma\sqrt3/12).
$$

The displayed offset has length $1/2$ and is perpendicular to $A_\sigma$ of squared norm three. This verifies the required distances. Use the single triple $(3,11,0)$ and $d=12$ in (RG2)–(RG3).

**Nine points in space.** Before a final translation use tips $0,A_\sigma$ with $A_\sigma=(\sigma/2,\sqrt{87}/6,0)$. Put

$$
 C_\sigma=A_\sigma/2,\qquad
 B_\sigma=(-\sqrt{174}/24,\ \sigma\sqrt2/8,\ 0).
$$

Use the three base points $C_\sigma+B_\sigma$ and $C_\sigma-B_\sigma/2\pm e_3/2$. We have $A_\sigma\cdot B_\sigma=0$, $|A_\sigma|^2=8/3$ and $|B_\sigma|^2=1/3$. Thus all three pairwise distances in the base are one and both tips are unit neighbours of the base. Translate the whole set by $e_3/2$. Now the last coordinates are $0,1/2,1$, all present in (Y2). Use the triple $(2,87,0)$ and $d=48$ for the first two coordinates.

The [plane input](hn-radial/plane2.json) and [space input](hn-radial/spatial4.json) with the compiler option `--example` give the [seven-point record](hn-radial/plane2-radicals.json) and [nine-point record](hn-radial/spatial4-radicals.json). The induced graphs have 11 and 19 edges respectively. Their exact edge lists show that the outer tip edge is the only edge between the otherwise separate copies. Give both bases the same $n$ colours, give all tips colour $n+1$, then change one outer tip to colour $n+2$. Thus the chromatic numbers are four and five.
