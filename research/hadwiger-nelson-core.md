# Finite Fourier transfer for unit-distance graphs

## Part I. The certificate and the graph

**Scope.** This paper gives a direct route through the [transfer notes](hadwiger-nelson-quantitative.md). It proves the certificate-to-graph implication in every dimension starting at two. The proof has two outputs. First there is a simultaneous estimate on *every* character, using exact rotations of the given configurations. Second, for the sole purpose of constructing the graph, its dimension and one integer computed from the gap suffice. Part VII gives a three-dimensional example and explains the input from the planar geometry. Only the evaluation of that latter input needs the separate geometric notes.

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
 X=65536+16n+u,\quad Z=X^{1024},\quad I=E_2(Z-4).
 \tag{CC1}
$$

Indeed the constant assignments in (1) and the value at zero in (3) give $z+a+\sum_q A_q\ge0$. Subtraction of (2) gives $ak/(k-1)\ge g$, so $a>0$ and $0<\rho\le1$. One can use any integer $u\ge1/\rho$. Set $\delta=1/u$ and

$$
 p=2^{\lceil\log_2(2^{16}nu^2)\rceil},\qquad T=\lceil64\sqrt n\,u\rceil,
 \quad N=pT,\qquad D=\{j/p:0\le j<N,\ j\in\mathbb Z\}.
 \tag{Y2}
$$

Let $\mathcal C_I$ contain all single real outputs of programs starting from registers $0,1$, with at most $I$ instructions. Append a register using $+,-,\times,/$ or nonnegative square root on earlier registers. Skip undefined programs. Each coordinate may use its own program. A first choice is

$$
 \mathcal C_I^2\times D^{\,n-2}.
 \tag{CC2}
$$

For the smaller graph (CC24), put $h=2^{\lfloor Z/8\rfloor}$. Let $\mathcal S_h$ consist of sums of at most $2^h$ terms. For each sum use one common program of at most $h$ instructions as above. Each term may extend a fresh copy of its registers by up to $h$ field operations, without adding square roots, and select an output. Use all points of $\mathcal S_h^2\times D^{n-2}$. Merge coincidences and join every pair whose squared distance is exactly one.

| Vertex set | Vertices | Coordinate degree | Height and isolating data |
| --- | ---: | ---: | ---: |
| $\mathcal C_I^2\times D^{n-2}$ | $E_3(Z)$ | $E_3(Z)$ | $E_4(Z)$ |
| $\mathcal S_h^2\times D^{n-2}$ | $E_3(Z)$ | $E_2(Z)$ | $E_3(Z)$ |

All entries are upper bounds. Height means the maximum absolute coefficient of an integer polynomial for the coordinate. Isolating data bound the absolute numerators and positive denominators of the two dyadic endpoints. The last $n-2$ coordinates require only the grid (Y2). For one colour the two points $0,e_1$ suffice.

Part II proves a separate result about exact common rotations. Part III gives the graph with these bounds, using a planar estimate proved in Parts IV and V. Part VI counts the programs and justifies the arithmetic interpretation. Equation labels are retained from the longer proofs so that results can be compared directly. All frequency bounds below use turns unless angular units are specified.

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

the sum of the tails is at most $\sigma$. On $[0,T_0]$ use a rational mesh of maximum spacing $\sigma/(8BC)$ including the endpoints. At the nodes verify that a rational lower enclosure of width at most $\sigma$ of the new $F$ is at least $2\sigma$. Interpolation by (6) then leaves a positive margin. Every original input satisfying (3) passes these tests after the indicated increase. An exact direct proof of (3) may instead keep the stated $z,g$. When relying on the finite check alone, use the adjusted $z,g$ in all conclusions, in particular when computing $u$ in (CC1). The check need not certify (3) for the unadjusted $z$.

To implement the enclosures, approximate the arguments $2\pi |w|t$ by rationals within $\sigma/(16C)$ by bisection and the alternating arctangent series. Use the cosine Taylor polynomial integrated by (5), with degree at least $64(BT_0+1)+64C/\sigma$ rounded up to an even integer. The remainder is bounded by $(8BT_0+1)^{d+1}/(d+1)!$ for degree $d$, using $(d+1)!\ge((d+1)/3)^{d+1}$. The argument perturbation costs at most its size and the resulting total enclosure can have width $\le\sigma$. This avoids testing an unbounded universal condition as part of the finite input.

#### Approximating a strictly gapped real input

A strictly gapped finite system with real sites and scalar entries can also be approximated by one of the stated input type if certified approximations to these data are given and the original inequalities are known. If sites are repeated, require their coincidence partition as data. Merge the equal sites first, adding the matrix entries over the corresponding fibres. Assume the distinct roles of each remaining configuration have known positive separation or certified approximations witnessing it. To see this, take a rational lower bound $g_0>0$ for the strict gap and $\eta=\min(g_0,1)/16$. Approximate the scalar entries, keeping symmetry, with rational error budgets of total at most $\eta$, counting the ordered matrix entries. For each $q$ increase the approximated $A_q$ by the budget for that constant and its matrix. This preserves (1) as $|L|\le1$. Choose a rational $C$ as in §2 using the original entries. Choose rational approximations to the sites so that every nonzero distance changes by a relative amount at most $(\eta/(2C))^2$. This is possible using a positive lower bound for the finitely many original nonzero distances. The diagonal terms stay fixed in radius. By (B2) the total radial error from the distance changes with the original coefficients is at most $\eta$, and the scalar rounding costs at most another $\eta$. Increase the approximated $z$ by $2\eta$. The objective has moved upwards by at most $4\eta$, leaving at least $3g_0/4$. Apply the theorem to the resulting rational data and gap, with any further change from the finite radial check included. This remark addresses graph extraction only. The exact common rotation statement in Part II concerns the algebraic sites it is given.

## Part II. Controlling every character

Write $e(s)=\exp(2\pi i s)$ and $\|s\|_{\mathbb T}=\operatorname{dist}(s,\mathbb Z)$. Identify the algebraic plane with $E[i]$ where $E=\mathbb R_{\rm alg}$. A character is a homomorphism of additive groups to the unit circle. A frequency on the plane is an ordinary real linear form $\xi$, with norm the Euclidean dual norm. Errors in phases are measured in turns, and errors in complex values in absolute value.

**Planar lemma.** Fix $0<\eta<1$ rational. There is an explicit integer $H_*(\eta)$ with the following property. Given a nonempty finite list $D$ of nonzero algebraic plane vectors of lengths at least $c>0$, construct a uniform multiset of algebraic rotations $U_b$. For every character $\chi$ there is a finite nonnegative combination of ordinary characters of total weight at most one, allowing the empty sum, satisfying

$$
\left|\mathbb E_b\chi(U_b z)-\sum_l p_l e(\xi_l z)\right|\le\eta
\quad(z\in D),\qquad \|\xi_l\|\le H_*(\eta)/c.
\tag{P1}
$$

The weights and frequencies are common to all entries of $D$. Only the lower length bound enters the frequency cap. The count of words is bounded in terms of $\eta,|D|$ alone. A character on the algebraic numbers occurring in the construction suffices, after extending it to their rational linear span as explained in §2. The construction and proof are in Part V.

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

Let $H_*(\eta)$ be (CC13) in Part V, with frequencies measured in turns. Fix, **in this order**,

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

For this alternative output let $P$ count the occurrences in $\mathcal A$. The cardinality is at most $P b^P$. One can recursively bound $P$ using the list count after (CC18), starting from the quadrature and forming the suffixes in (12). The smaller bounds in Theorem 1 use the separate construction below.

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

We show that the graph of Theorem 1 works as soon as $\mu_{n,k}\ge\delta$. This applies by (U7). Take the parameters in (CC1) and (Y2). A subset of the displayed vertex set will carry a rational probability on its exact unit edges, independent of the palette, with minimum monochromatic fraction $m_k$ satisfying

$$
 m_k\le\mu_{n,k}\le m_k+5\delta/32 .
 \tag{Y5}
$$

The proof uses a single planar list. Each approximate step and its exact replacement have identical vertical components. Hence their vertical phases agree even for a character discontinuous on physical space.

Use this list of nonzero plane vectors, with lengths in $[1/p,2]$,

$$
 A=\{a/p:\ a\in[-p,p]^2\cap\mathbb Z^2,\ a\ne0\}
     \ \cup\ \{(\sqrt m/p,0):1\le m\le p^2,\ m\in\mathbb Z\}.
$$

The second list contains every positive radius needed to complete an integral vertical displacement divided by $p$ to length one. Only its squared norm matters. In particular $|A|\le10p^2$ regardless of the vertical dimension.

Take $\eta=\delta/256$ in the planar lemma (P1), with (CC13) as its cap. The frequency cap $H=pH_*(\eta)$ is available before specifying the number of probes. Take the least power of two $M$ at least $2^{15}u(H+1)$, and use all circle rotations $S$ by multiples of $1/M$ turn. Apply the planar lemma to the joint list $SA$ over all these rotations. Compose each returned word on the right with each $S$, with equal weights, calling the resulting rotations $U_1,\ldots,U_b$.

For every character of the planar group of arguments the following holds with one list $a_l\ge0,\sum_l a_l\le1$, $0\le t_l\le H$.

$$
 \left|\mathbb E_i\chi_h(U_i z)-\sum_l a_l\Omega_2(t_l|z|)\right|
 \le\delta/128\qquad(z\in A).
\tag{Y6}
$$

Indeed (P1) applies before averaging over $S$. For an ordinary frequency of norm at most $H$, the Lipschitz constant of the integrand per turn is at most $8\pi^2 H$ because $|z|\le2$. Thus averaging over $S$ costs at most $80H/M\le\delta/256$. Dyadic circle rotations use only square roots. Extension of a character to all required arguments is as in Part II, §2. In particular the replacement by an ordinary frequency is never made on the last $n-2$ coordinates.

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

Whenever $h\ne0$ and $|v|<1$, put $z_v=(\sqrt{1-|v|^2},0)\in A$. Compare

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

## Part IV. Two finite estimates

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

## Part V. The planar rotation lemma

### 1. Strategy

We prove (P1). The frequency limit $H_*$ must be fixed before knowing the number, heights or upper lengths of the tests. There are three steps.

1. If the average of a polynomial phase on an interval is large, its two highest coefficients admit a common small denominator. The mean value estimate in Part IV controls shifted coefficient vectors, and a one-dimensional argument recovers the last factor of the interval length.
2. Wrap independent multiples of the reference points into a short interval. Averaging the polynomial there forces any surviving character to agree approximately with one bounded real frequency on the whole reference list. A key cancellation in (CC10) removes the integer introduced by wrapping.
3. Suppose the part of a planar character outside the ordinary frequency range still has large mean at one query. Use the same positive definite function twice, first to detect a chord and then to detect a product of chords. This product is a polynomial in the first coordinate of a rotation. Step 2 gives a contradiction. The tree in (CC17) chooses where to argue for a given character. All its rotations are present in the original average.

### 2. A polynomial phase inverse estimate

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

#### 2.1. The leading coefficient

First take degree $1\le d\le B$, length $C\le N\le L$ and threshold $1/B$. We prove the leading coefficient conclusion with $q\le C_1$ and $\|q\alpha_d\|\le C_1/N^d$. In degree one the geometric sum bound gives this with $q=1$.

For $d\ge2$, pad all coefficient vectors by zeros through degree $B$ and put $s=4B^3$, $D_B=B(B+1)/2$. Use (A4) with $R=r=B$ and $t=4B^2$. This gives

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

#### 2.2. The next coefficient

Under the hypothesis of (CC4) choose $q_0\le C_1$ with $q_0\alpha_d=a_0+\varepsilon_0$, $a_0$ an integer and $|\varepsilon_0|\le C_1/L^d$. In each residue class modulo $q_0$ split $[0,L)$ into successive blocks of

$$
 N_0=\left\lfloor L/(100 B d C_1)\right\rfloor
$$

terms and a remainder. Here $C\le N_0\le L$. The total remaining fraction is at most $q_0 N_0/L\le1/(100B)$. Within each complete block $e(\alpha_d k^d)$ varies by at most $2\pi d C_1 N_0/L<1/(10B)$ by the derivative bound for the residual phase, since the rational part is constant along the residue class. Thus in at least one full block the average of $e(P(k)-\alpha_d k^d)$ has modulus at least $1/B$. Its coefficient of degree $d-1$ in the block index is $q_0^{d-1}\alpha_{d-1}$. If this vanishes take $p_0=1$. Otherwise apply the leading coefficient assertion in degree $d-1$, including degree one when $d=2$. In either case there is a positive integer $p_0\le C_1$ with

$$
 \|p_0 q_0^{d-1}\alpha_{d-1}\|\le C_1/N_0^{d-1}.
$$

Take $q=p_0 q_0^{d-1}$. Both $C_1^d$ and $C_1(200 B d C_1)^{d-1}$ are at most $C$. The first also bounds the new leading coefficient error multiplied by $L^d$. This proves (CC4).

### 3. A simultaneous line test for integer polynomials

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

#### 3.1. The law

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

#### 3.2. Degrees at least two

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

#### 3.3. Degree one

Here $\alpha_1=\omega(\gamma/(AL))$ is independent of $n$. Factoring the $k$ average gives $\|\alpha_1\|\le 1/(2L\varepsilon)$. Take the centred representative $\theta$ and $\lambda=\theta AL/\gamma$, within $H_0$. The remaining mean over $n$ still has modulus at least $\varepsilon$. After removing its constant factor $e(HL\theta)$ it differs from the average of $e(\omega'(\gamma z(n)))$ by at most $2\pi|\theta|$, since $ALz(n)+j_0\in[0,1)$. This leaves modulus at least $\varepsilon/2$. Factor over the $n_i$ and apply the geometric sum bound with $m=1$ in (CC7) to conclude.

#### 3.4. Sampling the line simultaneously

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

### 4. The geometry and the word experiment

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

#### 4.1. Products of two chords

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

#### 4.2. The real reference list

Start with any finite list $B_s$ of plane references closed under $\mathcal U$. Fix a query $z_*\in\mathcal D$, and use $B'=B_s/z_*$. We will recover a plane frequency from two independent chords. For every pair of distinct $u,v\in\mathcal U$ set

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

#### 4.3. All words before the character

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

### 5. A direct positive definite argument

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

#### 5.1. Two applications of the Gram inequality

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

#### 5.2. The same kernel on the line

For the indicated query and node, take the empirical average over all target indices $l$, including the bad ones. By (CC15), evenness and nonnegativity,

$$
 \mathbb E_l\mathbb E_{1\le d,r\le J}K(P_{d,r}(t_l))
 \ge 7\rho_g/(8J^2)=7\rho/8.
 \tag{CC21}
$$

On the other hand, in (CC19) the two independent tags of the expansion can be written $u,uv$ with $u,v$ independent uniform. Their difference is $u(1-v)$. For any fixed $R$ in $E$, the character $w\mapsto\chi(Rz_* w)$ is outside the band on $B_s/z_*$. Otherwise composing a fitting form with division by $z_*$ would give $\mathcal A_s$ since $|z_*|\ge c$. Apply (CC16) for this frozen character. For each **fixed** pair $d,r$ the modulus of the empirical average over $l,u,v$ is at most $3/M+2\varepsilon$. This last use of $l$ is a fresh uniform list index, independent of the product source. All generators, including every entry of this list, have already received their own exponent coordinates in (CC18). Hence the upper estimate applies after freezing $R$ and averaging over the entire list, including the indices with larger drops. Thus the left side of (CC21) is bounded above by $3/M+2\varepsilon<7\rho/8$, impossible.

We have proved that the discarded unnormalised mean has modulus below $a$ on every initial test. On $\mathcal A_s$ use the fitting forms for $U$ at their original word masses. Their total mass is at most one, their norms are at most $H_*/c$ and the error on every test is at most $a+2\pi\delta<\eta$. This is exactly (P1). The selected node can depend on the character, but all rotations, all reference lists and the cap precede it.

## Part VI. Size and arithmetic

### 1. Counting the data

Apply the sampler once in (Y6), with $\eta=1/(256u)$. All logarithms in the count are to base two. The initial horizontal vectors have lengths in $[1/p,2]$, so here $c=1/p$. Put

$$
 Y_0=2^{X^{600}},\qquad h_0=2^{\lfloor Z/8\rfloor}.
 \tag{CC22}
$$

#### 1.1. Entry and references

We have $a=1/(1024u)$, $J=2^{94}u^8$, $D_0=2^{95}u^8\le X^{14}$, $A\le X^{29}$ and $\rho_g^{-1}=2^{92}u^8\le X^{14}$. Thus (CC12)–(CC13) give

$$
 \rho^{-1}\le X^{42},\quad B,M\le X^{43},\quad
 \xi^{-1}\le X^{15},\quad r_*\le X^{16},\quad P_{\rm box}\le X^{30}.
$$

The grid parameters $p,T,N$ of (Y2) fit $X^{10}$. By (CC3), $\log C\le X^{431}$ and $\log L\le X^{516}$. The logarithms of $H_0,H_*,F,Q$ are at most $X^{432}$ by their formulas, including the factor $A^{D_0+1}$. The preliminary circle size in (Y6) is at most $2^{16}u(pH_*+1)$ and $d_{\rm in}$ is at most $10p^2$ times that size. Thus $\log d_{\rm in}\le X^{435}$. The reference length bound following (CC17) gives

$$
 \log |B_s|\le X^{452}.
$$

The list $X_{\rm line}$ of Part V, §4.2 has length at most $2M^3(1+2M^2)|B_s|$. Its entries have modulus at most $4pM^4$ by the chord determinant bound, since the descendants have length at most $2pM$. We can therefore take

$$
 b_z=D_0 CF\,|X_{\rm line}|,\qquad
 Z_z=4pM^4 A(AL)^{D_0}
$$

in (CC11), allowing padding. Consequently $\log b_z\le X^{454}$ and $\log Z_z\le X^{531}$. The parenthesis in $B_g$ has log at most $X^{533}$. Thus $\log B_g,\log b_g\le X^{548}$ by $D_0\le X^{14}$ and $|\mathcal P|\le J^2$. By (BB4), $t_0\le2^{X^{550}}$ throughout the tree.

#### 1.2. All words and one common field

The number of nodes is at most $(1+2^{X^{550}})^{r_*}\le2^{X^{567}}$. The number of generators in (CC18) is at most this bound times $d_{\rm in}\max t_0$, hence at most $2^{X^{568}}$. Thus the word count $b_{\rm out}$ including the preliminary circle has

$$
 \log b_{\rm out}\le X^{435}+\log M+2^{X^{568}}\log(2P_{\rm box}+1)
 \le 2^{X^{570}}.
 \tag{CC23}
$$

Use $\mathcal S_{h_0}$ of Part I. A coordinate is the sum of at most $2^{h_0}$ outputs, each formed by continuing a common program of at most $h_0$ field operations and nonnegative square roots with at most $h_0$ further field operations **without** square roots. Then

$$
 \mathcal S_{h_0}^2\times D^{\,n-2}
 \ \subseteq\ \mathcal C_I^2\times D^{\,n-2}
 \tag{CC24}
$$

since $h_0+(h_0+1)2^{h_0}\le2^{2h_0}\le I$.

All the generators of (CC18), the tags and the preliminary circle have one common program of length at most $Y_0^{100}<h_0$. Here are details of the budget.

* The number of nodes, queries, empirical targets, tags, generators, references and real list entries is bounded individually by $Y_0$ by §1.1 and (CC23). All integer literals in (CC7)–(CC8), including the floors, are bounded in modulus by $Y_0$ since the parenthesis in $B_g$ bounds the absolute coefficient sum there. Integer literals and powers of units each cost at most $100(Y_0+1)$ operations. Each tag or preliminary rotation uses at most $100(Y_0+1)^2$ operations by half angles. The grid inputs of (Y6) use integers of modulus at most $p^2$ and square roots.
* Work in order of increasing depth. Each child reference in (CC17) uses one parent reference and a power of one parent generator. The real lists use at most one descendant multiplier and a two-chord equation per entry. Each $z_i$ uses the formula (CC7), each selected target uses at most $b_z+1$ input integers, and its unit $b(t)$ needs just field operations and a square root. The work per node fits $Y_0^{12}$, allowing separate loops over queries, targets, lists and literals. The monomial vectors of (CC11) are needed only to select the samples. Multiplication by the number of nodes and inclusion of all the preliminary operations fit $Y_0^{100}$. The finite searches for the empirical indices may take longer.

With these common registers each summand of (Y13) needs at most $Y_0^{12}<h_0$ field operations by powering and multiplication in (CC18). The number of summands is at most $2^{Y_0}\le2^{h_0}$ by (CC23). Thus (Y13) lies in the smaller set of (CC24). Equations (Y7)–(Y14) prove the chromatic and weighted conclusions of Theorem 1.

### 2. Algebraic descriptions

For a selected real root of a nonconstant integer polynomial of degree at most $\Delta$ and height at most $H'$, take dyadic endpoints with denominator $2^J$ and numerators of magnitude at most $2^J(H'+3)$, where

$$
 J=10+4\Delta^2\lceil\log_2(4(H'+1))\rceil .
\tag{18}
$$

Indeed for the primitive squarefree part the leading coefficient has magnitude at most $H'$ by integral factorisation. The nonzero discriminant has absolute value at least one. Bounding all other root differences by $2(1+H')$ shows distinct roots are separated by at least $(4(H'+1))^{-2\Delta^2}$. An interval of two adjacent mesh widths can therefore isolate the chosen root, including a root on a mesh boundary. Rational polynomial arithmetic, root counts by the signed remainder sequence and refinement distinguish the selected algebraic values. For a comparison of values from two polynomials one may apply the same bound to their product. In particular equality of vertices and the edge predicate can be decided exactly.

For (CC2) pad programs by unneeded instructions and select any final output register. With $I+2$ available indices there are at most $5(I+2)^2$ instructions per line. Including the choice of register, the number of points is at most

$$
 \left((I+2)[5(I+2)^2]^I\right)^n\le2^{I^4}.
\tag{K12}
$$

Adjoin successive square roots in one program. The resulting field has degree a power of two at most $D_*=2^I$. Every coordinate degree divides this power. The following elementary height calculation uses the degree of the field of the **whole program**, avoiding a loss from treating the two operands of every instruction as independent.

Maintain a bound $Y\ge2$ such that each value $x$ so far has a positive integer denominator $b\le Y$, with $bx$ an algebraic integer and $|\sigma(bx)|\le Y$ at every embedding of the field so far. Start with $Y=2$. Extension of the field preserves the previous estimates.

* Addition, subtraction and multiplication use the product denominator and bound $2Y^2$.
* For the square root, $(b\sqrt x)^2=b(bx)$ is integral and has all conjugates of modulus at most $Y^2$. Thus $b\sqrt x$ is integral and has conjugates bounded by $Y$.
* To invert a nonzero $x$ in a field of degree $d$, use denominator $|N(bx)|$ where $N$ is the field norm. The product of the other $d-1$ conjugate values of $bx$, with multiplicity, equals $N(bx)/(bx)$ and is integral. At each embedding the same estimate gives numerator bound $bY^{d-1}\le Y^d$ for the reciprocal. Multiplication now gives division.

Hence $Y\mapsto (2Y)^{2D_*+2}$ works at every instruction. After $I$ steps $\log_2(2Y)\le2(2D_*+3)^I\le2^{I^3}$. The product of $bZ-\sigma(bx)$ over the embeddings is a nonzero integer polynomial of degree at most $D_*$ and coefficient sum at most $(2Y)^{D_*}\le 2^{2^{I^4}}$. With these two bounds the discriminant argument (18) gives dyadic isolating intervals of denominator $2^{J'}$ where

$$
 J'=10+4D_*^2\left\lceil\log_2\left(4(2^{2^{I^4}}+1)\right)\right\rceil
       \le 2^{I^5}.
$$

Both numerator magnitude and denominator fit $2^{2^{I^6}}$. Since $I^6\le E_2(Z)$, the first row of the table follows. Each of the dyadic levels in (Y2) uses at most $I$ field operations by binary expansion.

For the smaller graph (CC24), write $h=h_0$. All summands of a given coordinate lie in a single field of degree $D'\le 2^h$. For each summand run the height calculation above on its at most $2h$ instructions. There is an integer denominator $b\le B$ making the numerator an algebraic integer with all conjugates bounded by $B$, where $\log_2(2B)\le 2^{8h^3}$.

For the sum of $l\le 2^h$ terms use the product of these denominators. Each summand's adjusted numerator has all conjugates of modulus at most $B^l$, so the denominator and all conjugates of the integral numerator of the sum are bounded by $B'=(l+1)B^l$. Thus $\log_2(2B')\le 2^{10h^3}$. Taking the product over field embeddings gives a polynomial of degree at most $2^h$ and height at most

$$
 (2B')^{D'}\le 2^{\,2^{11h^3}} .
$$

The isolating estimate above with this degree and height gives both endpoint numerators in absolute value and denominators at most $2^{2^{12h^3}}$. This is at most $E_3(Z)$ since $12h^3\le E_1(Z)$. The degree is at most $E_2(Z)$.

### 3. One proof in arithmetical comprehension

For clarity about the ambient system, take the graph statement with finite verification data as input. Numerical arrays, straight-line programs and finite computation histories are natural number codes. Their lengths may depend on the inputs. The generator of (CC2) or (CC24) simply loops over the indicated program strings, outputs and grid tuples. A sum in (CC24) uses a finite list of continuations of its own initial program. Check definedness before each instruction, including the sign of every radicand. Merge equal points and compare sums of squared differences with one. All operations on algebraic numbers have terminating arithmetic implementations. The [algebra note](../verification/algebra.md) gives the root selection, sign tests and field algorithms, including bases when the number of adjunctions varies.

An elementary justification of the separation estimate in §2 is worth recording. For a squarefree polynomial of degree $d$ with leading coefficient $a$ and roots $r_i$, the product $a^{2d-2}\prod_{i<j}(r_i-r_j)^2$ is integral. Indeed the unscaled symmetric polynomial has individual degrees at most $2d-2$. Cancel its lexicographically leading monomial with exponents $m_1\ge\cdots\ge m_d$ by a multiple of the product of elementary symmetric functions with powers $m_i-m_{i+1}$, taking $m_{d+1}=0$. The latter uses $m_1$ factors and has the same leading coefficient after scaling. Continue down the finite list of monomials of the given total degree, never increasing the individual degree bound. Each elementary symmetric function has denominator dividing $a$ by expansion of the polynomial. This proves the assertion, including for a nonmonic polynomial.

Use an ordered list and the first successful choice in finite samplings. In (BB3) it suffices to check the real and imaginary errors at grid points against $\beta/4$. For the finite probabilities used here these comparisons are algebraic. A positive angle generator at a prescribed rational turn can be selected among roots of unity by their order around the circle, using signs and oriented areas. The rotation products counted here use dyadic orders for the tags and preliminary grid, so they have the smaller square-root programs in §1. The finite choices for the spherical quadrature and (CC8) likewise use algebraic comparisons. The sizes of the auxiliary searches need not be bounded by the lengths of the coordinate descriptions.

On a physical group, clear denominators in a rational basis. Integer column or row operations on the generators give a free basis without replacing the group by its saturation. For the first nonzero coordinate take the gcd there, expressing it by successive Euclidean operations on pairs with determinant one. Subtract multiples to clear that coordinate on the other generators. Recurse on the remaining coordinates and discard zeros. The resulting nonzero rows have distinct pivots, so are rationally independent. This proves the extension property in Part II. On the finite torus use one cyclic character in each coordinate. Summing geometric progressions gives orthogonality and the resolution of the identity, by multiplying the one-coordinate sums. Thus both Parseval and the simultaneous character expansion in (14) are finite equalities, also for vector-valued data by summing components.

All spherical averages used in the argument reduce to explicit moments, one-variable integrals or finite sums with errors tending to zero. For example, the substitution $x=\sin u$ removes the singular density at $n=2$ and leaves a nonnegative integer power of cosine. Power series, their derivatives on bounded intervals and elementary integrations by parts can be implemented by polynomial approximation with the factorial tail bounds in Part I. Integration by parts for polynomials follows by cancelling terms after differentiating a product. The bounded-variation estimate for the density can also be applied first on closed internal intervals and extended by the integrable end tails. In (U5) the estimates themselves give the Cauchy name for each fixed table. A statement that the infimum over tables is at least a given rational just means the corresponding lower bound for every coded table. The infimum can also be coded by its arithmetic rational cut. No infimum over arbitrary colourings of space is required.

For successive planar replacements there is a useful finite choice of witnesses. A character in (7) is specified by a finite tuple of real phase lifts. For the torus characters these lifts may be taken rational. Each band test in Part V is arithmetic in their codes. Indeed a norm bound and finitely many strict phase inequalities admit a rational witness whenever they admit a real one, by perturbing slightly inward and using continuity. Alternatively, round the two coordinates of each retained frequency in (P1) towards zero on the mesh

$$
 \frac{1}{\lceil128(1+B')/\eta\rceil},
 \qquad B'\ge\max_{z\in\mathcal D}|z| .
$$

Here $B'$ is a rational upper bound for the length of the actual input tests to that use of (P1). The norm does not increase. The additional complex error is at most $2\pi\sqrt 2\,\eta/128<\eta/8$. The proof of Part V gave error at most $\eta/4+2\pi\eta/64<\eta/2$ before rounding. Thus one can search through lists with one slot per word, each occupied by a rounded frequency with the word's original mass or left empty, using strict error below $\eta$. This test has a single fixed arithmetic definition, using evaluation to rational precision.

The number of slots, possible choices and suffixes is finite before the plane induction starts. For every string of at most $n-1$ replacements the quantities being tested use the original lifts and a finite list of rationals. All string tests can therefore be placed in one table by arithmetical comprehension. Induction on the number of planes uses this table as a parameter. In particular there is no appeal to iterated comprehension of unbounded logical complexity. For (Y6) just one replacement is needed.

Once the finite graph is produced one can also verify its noncolourability by examining all $k^{|V|}$ assignments. With verification traces for the input and output, the assertion has a single universal block of number inputs followed by existential number witnesses with a finite verification predicate. [Arithmetic conservation](../verification/conservation.md) gives the corresponding PA provability claim. The sizes came from the constructions above. No complexity bound is inferred from conservation.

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

The [input](hn-radial/sphere3.json) spells out the raw equal-label coefficients. The second command checks the saved description of the graph. Run from the repository root.

~~~
python scripts/check_hn_three.py
python scripts/hn_compass.py research/hn-radial/sphere3.json --chords --replay research/hn-compass/sphere3-chords.json
~~~

The conclusion is a graph requiring at least seven colours. It is specified by a terminating generator. Neither replay enumerates its vertices.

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

The average on the circle has mass one. The separate [simultaneous scales paper](hadwiger-nelson-plane-simultaneous.md), (SM15)–(SM16), argues for this input by proving $\mathcal E(f)>\epsilon$ with $\epsilon\ge 2^{11}M\sqrt s$. The [geometry record](../verification/plane.md) traces its prerequisites. The implication below uses (B8) as an explicit premise. Neither Theorem 1 nor Theorem 2 needs this premise.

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

The normalised gap is $3/(4W)\ge64r$, since (B10) rules out $W=0$. Take $u=2^{q-6}$ in (CC1). Then $\log_2 Z\le1024 L<T_6$, so $Z<T_7$. Under (B8) the graph (CC24) therefore needs at least six colours and has fewer than $T_{10}$ vertices. Coordinate degrees are below $T_9$ and heights and endpoint magnitudes below $T_{10}$. Deleting vertices while the obstruction survives gives a graph with chromatic number exactly six. Indeed deleting any one remaining vertex permits five colours, and that vertex can be given a sixth.

Only the auxiliary diagram uses near-unit distances. The output uses equality at distance one throughout. The inequality (B10) is tested on assignments of all five labels, with the single constant term in (B11). No estimate for the density of a single colour class is required.
