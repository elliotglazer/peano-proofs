# From labelled Fourier inequalities to finite unit-distance graphs

**Research draft.** We give a candidate uniform proof in $\mathsf{ACA}_0$, with primitive recursive bounds, of the certificate-to-graph statement in the [research proposal](hadwiger-nelson-finite-transfer.md). The key analytic assertion is Theorem 2 below. It gives a single finite rotation average which works for every character of the lattice it generates. A [second construction](hadwiger-nelson-universal.md) gives a single graph depending only on dimension and normalised gap, and approximates the minimum monochromatic edge fraction. The [planar appendix](hadwiger-nelson-planar.md) supplies the quantitative input. The [three-dimensional examples](hadwiger-nelson-three.md) include exact integer checks of the input inequalities.

**Short output rule.** For the [fixed-height bound](hadwiger-nelson-sparse.md), set $E_0(x)=x$, $E_{j+1}(x)=2^{E_j(x)}$ and

$$
 X=65536+16n+\left\lceil\frac{ka}{(k-1)g}\right\rceil .
$$

Take every real root of every nonzero integer polynomial of degree and coefficient height at most $E_{11}(X)$. Use the $n$-fold Cartesian power of this set, joining pairs at distance exactly one. There are at most $E_{12}(X+1)$ vertices. The [checker](hadwiger-nelson-compiler.md) outputs this specification. The original proof below gives another construction using the whole input, with no need for the sparse estimates.

**Constructible output.** The [straightedge and compass proof](hadwiger-nelson-compass.md) gives a smaller universal graph. In (K14) take $Y=2^{56}\lceil\log_2 X\rceil^2$ and $j=5$ for even $n$, $j=6$ for odd $n$. Take all values obtainable from $0,1$ by at most $E_j(Y-1)$ field operations and nonnegative square roots per coordinate. Use the same Cartesian power and exact edge test. The number of vertices and each coordinate degree are at most $E_{j+1}(Y)$, and the heights and isolating endpoint data are bounded by $E_{j+2}(Y)$. The proof uses interpolation, nested dyadic rotation groups and rational reflections. Run the [program](../scripts/hn_compass.py) with `--parallel` to obtain this version. It also evaluates small induced subgraphs exactly.

**Two horizontal coordinates suffice.** The [dyadic grid version](hadwiger-nelson-slices.md) further reduces the vertex and degree bounds to $E_6(Y)$ and the height and endpoint bounds to $E_7(Y)$ for **all** $n$. Equations (Y1)–(Y3) give the first two coordinates by compass programs. The other coordinates have a common power-of-two denominator smaller than $2^{17}nu^2$, with $u=\lceil ka/((k-1)g)\rceil$. A rounded sphere step and its unit replacement have exactly the same vertical character. This argument uses the periodic mean. For the result about rotations preserving whole configurations see Theorem 2.

**Five exponentials.** Using [matching sums of powers](hadwiger-nelson-powers.md), the same product construction works with $Z=X^{2^{22}}$ and $E_4(Z-1)$ instructions per horizontal coordinate. This gives at most $E_5(Z)$ vertices, degrees at most $E_5(Z)$ and coefficient heights and dyadic endpoint data at most $E_6(Z)$. Use `--powers` for this specification.

**Four exponentials.** The [branching argument](hadwiger-nelson-branches.md) gives at most $E_4(Z)$ vertices with the same $Z$. Using (BB16), each coordinate has degree at most $E_3(Z)$ and height and isolating data at most $E_4(Z)$. Run `python3 scripts/hn_compass.py research/hn-radial/sphere3.json --shared` for a [replayable three-dimensional example](hn-compass/sphere3-shared.json). This route bounds the graph using just the dimension and the normalized gap. Theorem 2 gives the separate, stronger statement about exact rotations of the original configurations.

**Three exponentials.** The [two-chord argument](hadwiger-nelson-chords.md) gives a direct alternative proof of the planar lemma. Put $Z_*=X^{1024}$. Equation (CC24) gives at most $E_3(Z_*)$ vertices, degrees at most $E_2(Z_*)$ and heights and isolating data at most $E_3(Z_*)$. Use `--chords` for the [three-dimensional output](hn-compass/sphere3-chords.json). The argument tests polynomials of a single real parameter and uses one positive definite function twice. It does not need the energy estimates of the first planar proof.

**Five colours in the plane.** Section 7 explains how to use the planar manuscript’s geometric input. For a derivation of the input at a specific depth, see [the polynomial filling argument, §6](hadwiger-nelson-growth.md). It gives a proposed bound of fewer than $2\uparrow\uparrow12$ vertices without relying on the manuscript’s numerical planning. Using (CC24) at the same depth reduces the bound to $2\uparrow\uparrow11$. With the [simultaneous choice of scales](hadwiger-nelson-plane-simultaneous.md), the shell depth drops to $L=(2\uparrow\uparrow6)/2^{32}$ and (CC24) gives fewer than $2\uparrow\uparrow10$ vertices.

The construction starts with a supplied finite certificate. There is no bound here for the size of the shortest certificate in a given dimension, and the theorem does not require a uniform extraction of certificates from arbitrary assertions about measurable colourings. The resulting graphs are described by finite formulas. Their upper bounds are much too large for explicit enumeration in the examples.

## 1. The theorem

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

**Theorem 1.** There is one construction and one proof, uniform in these data, of a finite set $V\subset(\mathbb R_{\rm alg})^n$ such that the graph on $V$ joining points at distance exactly one has no proper $k$-colouring. The vertex bound is (15), and (16)–(18) bound the degree, height and isolating intervals of every coordinate. The bounds are primitive recursive in the finite data and inverse gap. The proof uses only arithmetical comprehension and induction after coding the elementary real calculations. For $k=1$ the two points $0,e_1$ suffice.

### The labelled input

For [Davies, Theorem 2.2](https://arxiv.org/html/2610.12301v1#S2) use a symmetric matrix $Z_q$ indexed by $U_q\times[k]$ whose quadratic form is nonnegative on all Boolean vectors. Set

$$
 A_q=k^{-2}\sum_{u,i,v,j} Z^q_{ui,vj},\qquad
 S_q(u,v)=k^{-2}\sum_{i,j}(k\,1_{i=j}-1)Z^q_{ui,vj}.
\tag{4}
$$

Evaluate the form on the indicator of an assignment after a uniform permutation of the $k$ labels. At equal labels the two indices are a uniform equal pair, and at distinct labels a uniform ordered distinct pair. The expectation is exactly (1). The two other tests are the scalar objective and the Fourier side of Davies. In particular this proof allows constraints checked on whole labelled assignments, including ones which have no interpretation as an upper bound for the density of one colour. Section 7 gives both a finite separation argument and direct rational coefficients for the five-colour test.

The density input of [Davies, Theorem 2.1](https://arxiv.org/html/2610.12301v1#S2) is also covered. For a density certificate with coefficients $z_0,a_0$ and Boolean-dual matrices $Z_q$ on just the sites, use the nonnegative sum of the $k$ class forms, namely $\sum Z_q(u,v)1_{c(u)=c(v)}$. This gives $A_q=\sum Z_q/k$ and $S_q=(k-1)Z_q/k$. Scale $z_0,a_0$ by $(k-1)/k$ as well. The new Fourier side is the old one times $(k-1)/k$, and the objective is $z_0-F_{\rm old}(0)/k\le z_0-1/k$. Thus an upper bound strictly below $1/k$ suffices.

### Allowing sites and coefficients given to certified precision

For a real certificate of this form with rational objective slack $g_0$, it suffices to know rational bounds $0<m\le1$ below all nonzero intra-configuration distances and $C\ge1+|a|+\sum|S_q(u,v)|$, together with the following finite precisions. Set $\delta=\min(1,g_0)/16$. Round $a,S_q$ symmetrically to rationals with combined absolute error sum at most $\delta$, round each site to a rational point within $m(\delta/(128C))^2$, and choose rational $z'\in[z+3\delta,z+4\delta]$. Set

$$
 A'_q=\max_c\left(-\sum_{u,v}S'_q(u,v)L(c(u),c(v))\right).
$$

Then $A'_q\le A_q+\sum_{u,v}|S'_q(u,v)-S_q(u,v)|$. Each relative distance change is at most $2(\delta/(128C))^2$, so (23) below, valid in every dimension, bounds the total radial change from moving the sites by $\delta$ uniformly in frequency, using the original coefficients. The rounded coefficients cost at most another $\delta$. Thus $F'\ge\delta$ and the new objective gap is at least $g_0-5\delta$. The local requirement (1) was on all assignments and survives this rounding. The designated forbidden step $e_1$ stays exact. This also handles real labelled matrices after (4). For real data the bound is in terms of the supplied finite approximations and separation, with no claim of a bound by a bare real parameter's name length.

## 2. The radial condition as a finite test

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

The first is the derivative bound. For $n\ge3$ the density is unimodal, with maximum at most $n$, as seen by integrating over $[-1/n,1/n]$ where the unnormalised density is at least $1/2$. Integration by parts on the two halves with the total variation bound gives the second inequality. For $n=2$ use the circle bound in §7. In particular (3) implies $c_\infty\ge0$.

Here is one deterministic finite verification procedure. If the supplied margin is $g_0$, put $\sigma=\min(g_0,1)/16$. Allow $z$ to increase by $4\sigma$, leaving $g=g_0-4\sigma>0$ in (2). Use the original $C$, unchanged by this increase. Verify the new constant term is at least $2\sigma$. Beyond

$$
 T_0=\left\lceil m^{-1}(32 n C/\sigma)^2\right\rceil
$$

the sum of the tails is at most $\sigma$. On $[0,T_0]$ use a rational mesh of maximum spacing $\sigma/(8BC)$ including the endpoints. At the nodes verify that a rational lower enclosure of width at most $\sigma$ of the new $F$ is at least $2\sigma$. Interpolation by (6) then leaves a positive margin. Every original input satisfying (3) passes these tests after the indicated increase. An exact direct proof of (3) may instead keep the stated $z,g$. When relying on the finite check alone use the adjusted $z,g$ in every conclusion, including any later normalisation by the gap. This check need not certify (3) for the unadjusted $z$.

To implement the enclosures, approximate the arguments $2\pi |w|t$ by rationals within $\sigma/(16C)$ by bisection and the alternating arctangent series. Use the cosine Taylor polynomial integrated by (5), with degree at least $64(BT_0+1)+64C/\sigma$ rounded up to an even integer. The remainder is bounded by $(8BT_0+1)^{d+1}/(d+1)!$ for degree $d$, using $(d+1)!\ge((d+1)/3)^{d+1}$. The argument perturbation costs at most its size and the resulting total enclosure can have width $\le\sigma$. This avoids testing an unbounded universal condition as part of the finite input.

## 3. A common spherical approximation for every lattice character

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

[Davies, §§5–7](https://arxiv.org/html/2610.12301v1#S5) obtains lattice transfer in dimension four and above by different arithmetic estimates. The argument here uses the finite planar estimates of Przybocki in place of a qualitative passage to a measurable factor. Compare the height-compensation step of [Koshelev, Kupavskii and Voronov, §5](https://arxiv.org/html/2610.18907v1#S5). In particular a common scalar complex phase on several coordinates would not supply the sphere sample used below.

### 3.1. A finite spherical quadrature

Let $H_*(\eta)$ be (P3) in the [planar appendix](hadwiger-nelson-planar.md), with frequencies measured in turns. Fix, **in this order**,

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

For (10) use Taylor's formula and the factorial bound from §2. For (11) put $x=(Sw)_i/|w|$ and apply Markov to $(1-x^2)^r$. On the exceptional strip this is at least $(1-1/(4r^2))^r\ge1/2$. Its expectation is $\prod_{l<r}(n-1+2l)/(n+2l)$, whose square is at most $n/(n+2r)$ by comparing consecutive factors. Take a union bound over the coordinates. The exceptional set may depend on $w$.

### 3.2. The overlapping plane averages

A pair $(S,w)$ is good if every coordinate has modulus at least $c$ after applying $S$. Take planes $P_j=(j,j+1)$ for $1\le j<n$. Construct independent planar lists $U_j$ for $j=n-1,n-2,\ldots,1$. Use the planar lemma (P1) with tolerance $\eta$ on the list

$$
 \operatorname{proj}_{P_j}(U_{j+1}\cdots U_{n-1}Sw)
\tag{12}
$$

over **all good pairs and all words of the already constructed lists**. Coordinate $j$ has not yet moved, so every projection has length at least $c$. Use the identity on an empty list. Set $R=U_1\cdots U_{n-1}S$.

A lattice character in (7) can be used on the ambient additive vector space required by these tests. Here are finite details. Take a rational basis of the span of the finitely many vector generators, or a number field containing all required coordinates. Compute an integral basis of the generated group by clearing denominators and using integer row operations. This is a basis for the actual subgroup even when it has finite index in a larger lattice of the same rank. Its basis vectors are rationally independent. Lift the character values on that basis to real phases and extend the resulting rational-linear functional to the ambient rational vector space by completing the basis. Exponentiate it. The ambient space can be taken to be $K^n$ for a single finite real number field $K$ containing all the finitely many algebraic phase arguments from P1–P9, including the entries of the normalising quotients, all word rotations and all sums and products used as phase arguments. Equivalently one can first work with a character on the algebraic points. No continuity in physical space is asserted.

For a fixed character split it into its coordinate characters, using additivity. Keep a good pair fixed and average $U_1$ first. The factor from the two moving coordinates in (12) can be replaced with error at most $\eta$ by a subprobability mixture of ordinary two-dimensional characters of norm at most $H$. The remaining character has modulus one and is unchanged. The same mixture works for every good pair and every suffix word. In each term repeat with $U_2$ and continue in increasing $j$. On a repeated coordinate the current character is whatever the preceding operation produced. It is a permissible input to the next application. At step $j$ an ordinary frequency for coordinate $j$ is final, since later rotations act only on indices $>j$. The total retained mass never exceeds one.

At the end, for a single collection $p_l,a_l$, independent of $S,w$ on all good pairs,

$$
 \left|\mathbb E_{U_1,\dots,U_{n-1}}\chi(U_1\cdots U_{n-1}Sw)
         -\sum_l p_l e(a_l\cdot Sw)\right|\le(n-1)\eta ,
 \quad \|a_l\|\le\sqrt n H\le T .
$$

For a bad pair use the bound two on this difference. Now average the same mixture over the **original** law of $S$, applying (11) separately for each $w$, then (10) to each term. The total error is at most $(n-1)\eta+2\epsilon/16+\epsilon/8<\epsilon$. This proves (7) with $t_l=|a_l|$. In particular no change of measure depending on the tested coefficient is hidden in this step.

The weights are algebraic. If uniform word weights are desired for the entire sampler, run (7) with tolerance $\epsilon/2$ and round the $Q$ weights of $S$ to multiples of $1/\lceil 8Q/\epsilon\rceil$ by rounding down and distributing the leftover units. This costs at most $\epsilon/4$ in sum norm. The graph uses only the support, so in what follows we can keep the original weights.

## 4. A finite graph, with no lattice-basis loss in the vertex bound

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

## 5. Explicit output bounds

### 5.1. Vertices

Use $Q$ from §3.1 and the word bound $\mathcal P$ of (P30). Starting at $D_n=Q$, compute backwards

$$
 d_j=|W|D_{j+1},\qquad
 D_j=D_{j+1}\mathcal P(\eta,d_j)
 \quad(j=n-1,\ldots,1).
$$

The size of the list (12) is at most $d_j$ and the number of whole rotations at most $D_1$. With $b$ as in §4 set

$$
 N_A=1+D_1\left(1+\sum_q |U_q|\right),
 \qquad |V|\le N_A b^{N_A}.
\tag{15}
$$

For example the two marked tetrahedra in the [three-dimensional check](hadwiger-nelson-three.md) allow $n=3,k=6,g=1/1000$, $m=2/5$, $B=2$, $C=7$, $|W|\le41$. Formula (15) is then a completely specified bound, with $N_A\le1+11D_1$. An inclusion-minimal induced subgraph of chromatic number greater than $k$ has chromatic number exactly $k+1$ and can be obtained by bounded deletion tests.

### 5.2. Coordinate descriptions

Here are explicit bounds even for a representation by integer polynomials and rational isolating intervals. The simpler straight-line descriptions in (12)–(13) suffice to generate the points. Assume input polynomials have degree at most $d_{\rm in}$ and coefficient height (maximum absolute integer coefficient) at most $H_{\rm in}$. Compute $\mathcal L(\eta,d_j)$ as in P9. Put

$$
 Y=100+n+k+Q+D+D_1+|W|+N_A+b+\sum_q |U_q|
       +\sum_{j<n}\big(d_j+\mathcal L(\eta,d_j)\big),
 \qquad I=Y^{100}.
\tag{16}
$$

A shared straight-line calculation of the rotation entries and any one vertex coordinate uses at most $I$ real arithmetic instructions with integer constants, orders of roots and polynomial degrees at most $I$, apart from input coordinates. Allowed operations are the four field operations, nonnegative square root, integer part, the unit root choice of P9 and a selected real root of an integer polynomial for the quadrature nodes. The following details justify the coarse budget.

* The rational Gram matrices for (5) through degree $2D+2$ use products of at most $D+1$ integer factors, each at most $n+2D+2$. Multiply by the product of the denominators of the $(D+1)(D+2)$ matrix and right-hand entries. By the determinant formula after clearing these denominators, each resulting node polynomial has integer height at most $H_{\rm quad}=(10Y)^{100Y^5}$. These coefficients can be calculated as exact rationals with at most $100n(D+2)^4$ arithmetic operations by elimination, since all leading Gram minors are positive. The height bound for these root instructions is handled separately below.
* Forming each quadrature matrix by §3.1 costs at most $100n^5$ field and square-root operations, using at most $Q$ matrices and the precomputed nodes. For each $j$, at most $d_j$ projected arguments require at most $100n^4$ operations each, followed by at most $\mathcal L(\eta,d_j)$ operations for the joint planar list. Filtering the good pairs uses algebraic comparisons. The occurrence of a real root instruction in P9 has order bounded by the same $\mathcal L$.
* Tabulate the products for $\mathcal A$ and finally sum the at most $N_A$ multiples by integers below $b$ and one extra shift. At most $100(n+1)^4(D_1+1)(N_A+1)$ operations suffice. Selecting the integer part in P3 does not require any a priori bound on the size of a real input.

For an intentionally loose common bound start with $d^{(0)}=\max(2,d_{\rm in},D+1)$ and $H^{(0)}=\max(2,H_{\rm in},I,H_{\rm quad})$. Iterate $I$ times

$$
 d^{(l+1)}=(I+2)(d^{(l)})^2,\qquad
 H^{(l+1)}=(8H^{(l)})^{16(I+2)(d^{(l)})^2}.
\tag{17}
$$

These bound degrees and heights of nonzero annihilating polynomials. Indeed all conjugate roots of an input polynomial of height $H$ have magnitude at most $1+H$. For sums, differences and products take the two root lists with multiplicity, and multiply the factors $aa'(X-(x\circ y))$ over their pairs, where $a,a'$ are the two leading coefficients. The coefficients are integers by symmetry in the two lists of scaled roots $ax,a'y$, which satisfy monic integer polynomials. The coefficient sum norm is at most $(8H^4)^{d^2}$. Inversion reverses a polynomial, a square root substitutes $X^2$, and an integer part has magnitude at most $2+H$. A unit root in P9 substitutes a Chebyshev polynomial of order at most $I$, of coefficient sum norm at most $3^I$ by the two-term recurrence. Its imaginary coordinate uses ordinary arithmetic and a square root. All these bounds fit (17).

Write $\Delta=d^{(I)}$, $H'=H^{(I)}$. For isolating intervals take dyadic endpoints with denominator $2^J$ and numerators of magnitude at most $2^J(H'+3)$, where

$$
 J=10+4\Delta^2\lceil\log_2(4(H'+1))\rceil .
\tag{18}
$$

Indeed for the primitive squarefree part the leading coefficient has magnitude at most $H'$ by integral factorisation. The nonzero discriminant has absolute value at least one. Bounding all other root differences by $2(1+H')$ shows distinct roots are separated by at least $(4(H'+1))^{-2\Delta^2}$. An interval of two adjacent mesh widths can therefore isolate the chosen root, including a root on a mesh boundary. Rational polynomial arithmetic, root counts by the signed remainder sequence and refinement distinguish the selected algebraic values. For a comparison of values from two polynomials one may apply the same bound to their product. In particular equality of vertices and the edge predicate can be decided exactly.

The lower length bound $m$ and upper bound $B$ used at the start can themselves be computed by (17) on squared displacements, without any unbounded search for a separation. Use $4n+4$ arithmetic steps per squared distance with $I$ there replaced by $4n+4$, initial degree $\max(2,d_{\rm in})$ and initial height $\max(2,H_{\rm in})$. If the resulting height is $H_0$, every nonzero squared distance lies between $1/(1+H_0)$ and $1+H_0$ by the root bound also applied to the reciprocal. Thus $m=1/(2+H_0)$ and $B=2+H_0$ suffice.

## 6. One arithmetic proof

We make the uniformity argument explicit because iterating a construction of sets of increasing definitional complexity would not give the claimed proof.

1. All lists through (13) have bounds obtained by primitive recursion on the displayed indices. The recurrences for $r_*$ and the successive reference lists have fixed syntactic complexity. The number of coordinates and planes appears in the lengths of the lists. Algebraic operations have exact finite representations by (16)–(18). Finite group and rational linear algebra can be expressed by finite tables. For example a common real field is obtained by adjoining the finitely many entries in succession, factoring over the earlier field or using a primitive element. Alternatively integer relations can be obtained by rational linear algebra on the real algebraic numbers in a common power basis. A finite elementary construction of the latter is to combine two primitive elements $x,y$ using $z=x+ly$. Among $1\le l\le1+(\deg x\deg y)^2$ one separates all distinct pairs of roots of their squarefree defining polynomials, since each collision excludes at most one $l$. Interpolation on the distinct sums writes both coordinate functions as polynomials in $z$ with rational coefficients by symmetry. Factor the integer polynomial of these sums and use the selected real root to choose the minimal factor. Integer factor search is bounded by the leading coefficient and the elementary symmetric root bounds. Repetition gives the required basis.
2. The moments, the Gaussian estimates and the circle estimates use elementary real arithmetic with explicit remainders. The sphere induction was written as a polynomial identity, so the proof requires no family of Haar measures as $n$ varies. In the graph argument all seed characters are finite torus characters with rational phase lifts. Their extensions by rational linear algebra have rational phases on the whole number field basis. An exhaustive interpretation of (7) for externally supplied real phase lifts uses only one finite tuple of real parameters.
3. In P8 one can round every retained planar frequency towards zero to the stated rational mesh, with $L_D=B$. Thus all intermediate characters in §3.2 are determined by an initial tuple and finite strings of rational replacements of bounded size. A branch has length at most $n-1$, with at most the planar word count many leaves at each replacement before repetitions are combined. For every possible such string the phase evaluations, band tests with rational witnesses, energy comparisons and cell memberships of P1–P10 are arithmetical predicates of the same fixed form. All their real arguments are given by arithmetic evaluation on the finite words with the original parameters. One can form the table for every string at once, before the induction on the planes. Equivalently, search the finite lists of rounded mixtures with their uniform word denominators using strict error $<\eta$ in (P1). Their existence follows from the slack in P8. This latter search dispenses with retaining any selected cells from one plane to the next.
4. The final contradiction is a finite Fourier identity on a finite torus. Checking that the returned graph has no $k$-colouring, if desired, takes at most $k^{|V|}$ assignments. In particular the arithmetical version with finite verification data is one uniform $\forall\exists$ assertion, with a bounded verification predicate for each construction history. Arithmetical conservativity of $\mathsf{ACA}_0$ over PA then applies. The bounds were given independently of that conservativity argument.

### An optional finite check for the entire character inequality

The graph itself needs only the list of rotations. Even (7) has a bounded verification procedure once that list and the algebraic entries are given. Express the $Rw$ as integral columns $m_{Rw}$ on a rational basis after clearing common denominators, and put $X=\max(1,\max\|m_{Rw}\|_1)$. A character on their group extends to a phase tuple on this ambient lattice by §3.2. Check all phase tuples with denominator $\lceil128X/\epsilon\rceil$. Rounding towards a nearest grid point changes every phase value in complex norm by at most $\epsilon/16$.

Take $L=\lceil128(1+B)/\eta\rceil$ and let $M$ be the product of the planar word counts, so $M\le D_1$. In P8 each retained frequency was roundable to mesh $1/L$ and its weight was the reciprocal of its word count. Consequently each mixture after the last plane can be recorded in $M$ slots. A discarded prefix gives empty slots for all suffixes. At a grid tuple, enumerate all lists of $M$ slots, each empty or containing a vector in $(L^{-1}\mathbb Z)^n$ with each coordinate bounded by $H$ in absolute value. A nonempty slot contributes $\Omega_n(|a|\,|w|)/M$ for its vector $a$. Approximate the radial values by rationals within $\epsilon/16$ using (5) and §2. The left multiplier in (7) at a grid tuple is algebraic, so the comparison of the resulting complex error with $\epsilon/2$ is an exact test. The slack $<3\epsilon/8$ in §3.2 ensures some list passes on every tuple. Restoring the radial and phase errors gives at most $5\epsilon/8$ for the original character. The table supplies a finite check on any proposed shorter rotation list with the same test parameters as well.

**A bound for the grid size.** Even the column lengths can be bounded from the output parameters. Put $P=N_A$, $\ell=(H')!$, $U=\Delta^{nP}$ and

$$
 W_*=U\big((1+H')\ell\big)^{nP\Delta+1},\qquad L_*=P!\,W_*^P .
$$

A choice with $X\le2P L_*$ and at most $P$ phase coordinates suffices. To see this, adjoin the coordinates of the at most $P$ vectors of $\mathcal A$ to $\mathbb Q$. Their field $K$ has degree at most $U$. Each coordinate scaled by $\ell$ is an algebraic integer, since multiplication by the leading coefficient of its annihilating polynomial already makes it integral. Write $x_j$ for these scaled coordinates. Each conjugate has modulus at most $(1+H')\ell$. Monomials $M$ with individual exponents below $\Delta$ span $K$. The functionals $y\mapsto\operatorname{Tr}_{K/\mathbb Q}(My)$ separate its elements since for $y\ne0$ the monomials span $1/y$. All the values $\operatorname{Tr}(Mx_j)$ are integers of magnitude at most $W_*$, by summing their conjugates. This uses only a finite field extension. The trace formula follows by diagonalising multiplication on the conjugates of a primitive element, and a rational algebraic integer is an integer.

Apply the functionals coordinatewise to the scaled vectors. The resulting integer matrix has the same rational column relations as the original list. Pick a maximal independent sublist $g_1,\ldots,g_r$ and a nonzero square row minor there. Cramer's rule gives a common denominator $1\le d\le L_*$ and integral columns of magnitude at most $L_*$ in each entry, with $d s=\sum_i m_{s,i}g_i$ for every $s\in\mathcal A$. Equivalently, enumerate bounded solutions and take the smallest successful $r$, which must equal the rational rank. This embeds the group of $\mathcal A$ in $\mathbb Z^r$. Each $Rw$ is a step or difference of two steps. The stated bound for $X$ follows, and the side $1+2(bP+2)L_*$ suffices for the finite torus in §4 using these ambient columns. The grid has at most $\lceil256P L_*/\epsilon\rceil^P$ points.

## 7. The five-colour input as a finite separation problem

This section separates the geometry used in the planar example from the transfer theorem. It uses Benjamin Przybocki, *A finite construction of a six-chromatic unit-distance graph*, §§1–5 and Appendices B–D (November 2026 manuscript). For the example we take the deterministic geometric exclusion in that paper as input. We check here precisely how it interfaces with the labelled inequalities. No conclusion of Theorems 1 or 2 depends on that exclusion. For an alternative derivation of a positive five-colour gap with an explicit recursive bound, see [the single-colouring argument](hadwiger-nelson-plane.md). It also supplies the local input for (B9)–(B11) of the [shell construction](hadwiger-nelson-shell.md).

### 7.1. From shell tests to matrices

Fix algebraic sites $U$, a list of $l$ distinct unordered pairs $e=\{u,v\}$, and rational tolerances $0<\epsilon_e\le1$. Suppose **no probability law on the $k^{|U|}$ assignments** satisfies

$$
 \Pr\{c(u)=c(v)\}\le\epsilon_e\quad\text{for all }e .
\tag{19}
$$

Suppose also the radial moduli at these pairs are at most $\epsilon_e/2$, meaning

$$
 \sup_{t\ge0}|\Omega_n(t|u-v|)-\Omega_n(t)|\le\epsilon_e/2 .
\tag{20}
$$

Compute the maximum of $b_0-\sum h_e\epsilon_e$ under

$$
 h_e\ge0,\quad \sum h_e=1,\quad 0\le b_0\le1,\qquad
 b_0\le\sum_e h_e1_{c(u)=c(v)}
 \quad\text{for each assignment }c .
\tag{21}
$$

The maximum is positive. Indeed the dual minimises over probability laws the largest excess in (19). Equivalently, eliminate the probability variables from (19) using pairs of inequalities with opposite signs. Infeasibility yields a nonnegative linear combination giving a strict contradiction. Normalising the nonzero coefficients of the pair inequalities gives the $h_e$ and the strict separation in (21). All constraints in (21) have coefficients in $\{0,\pm1\}$. Enumerating sets of $l+1$ independent active rows gives an optimal vertex with common denominator at most $(l+1)!$ by Cramer's rule. The tolerances enter only in the objective.

With $m_u=\sum_i X_{ui}$, a fixed site $u_*$ and Boolean variables $X$, use the quadratic form

$$
 Z[X]=\sum_{e=\{u,v\}} h_e\sum_i X_{ui}X_{vi}
 -b_0 m_{u_*}^2+k^2\sum_u (m_u-m_{u_*})^2.
\tag{22}
$$

For unequal counts the penalty dominates the negative term. For common positive count $m$, choose a label independently and uniformly among the occupied entries at each site and multiply the expected inequality (21) by $m^2$. Count zero is immediate. Thus (22) is Boolean-dual feasible. In (4) it gives $A=1/k-b_0$ and simplex pair coefficients $(k-1)h_e/k$ per unordered pair. The block-count terms give zero simplex coefficients.

Put $a=(k-1)/k$, $E_0=\sum h_e\epsilon_e$, $\epsilon_{\min}=\min_e\epsilon_e$, and $z=a E_0/2+\epsilon_{\min}/16$. Now (20) gives $F(t)\ge\epsilon_{\min}/16$ and the objective is $z-b_0<-\epsilon_{\min}/4$. This yields an explicit labelled certificate and a direct bound from (15)–(18) using the grid and its minimum tolerance alone, without any dependence on the separation gap of a numerically solved linear programme.

### 7.2. The shell modulus

For the plane write $\Omega_2(t)=J(2\pi t)$ with $J(s)$ the circular mean of $\exp(is\cos\theta)$. Then

$$
 |J(s)|,\ |J'(s)|\le16/\sqrt{1+s}\qquad(s\ge0).
$$

For $s\ge1$ the arcs with $|\sin\theta|\le s^{-1/2}$ have normalised length at most $s^{-1/2}$. On the remaining quadrant intervals integrate by parts using $(-is\sin\theta)^{-1}$ for amplitudes $1$ and $\cos\theta$. The endpoint terms are bounded before normalisation by $8/\sqrt s$, and the differentiated factors by $(2\pi+4)/\sqrt s$ since $\int_{|\sin\theta|>s^{-1/2}}|\cos\theta|/\sin^2\theta\,d\theta\le4\sqrt s$. For smaller $s$ use the trivial bound. For $1/2\le r\le2$ and $h=|r-1|>0$ use the derivative estimate if $2\pi t\le1/h$ and the two value estimates otherwise. This gives

$$
 |\Omega_2(rt)-\Omega_2(t)|\le64\sqrt{|r-1|}.
\tag{23}
$$

Equality of the radii is immediate. Thus every shell of width $(\epsilon_e/128)^2$ supplies (20). The same modulus holds in any dimension by averaging first over the angle in a fixed coordinate plane at fixed projection length. This last assertion also follows by integrating the circle moments against the remaining squared projection length, whose $j$-th moment is $(1)_j/(n/2)_j$ by (5) and the two-coordinate moment formula in §3.1. The corresponding law on $[0,1]$ is the point mass at $1$ for $n=2$, and has density $((n-2)/2)(1-u)^{(n-4)/2}$ for $n>2$ by integration by parts.

### 7.3. What part of the geometric proof supplies (19)?

In Przybocki's construction take the two finite lists of candidate intervals of dyadic depths from §2 and §§D.2–D.3 on $D_0=[-4096,4096]^2$. Take $U$ to consist of the raw dyadic centres at the final planned depth. They have rational coordinates. For a candidate with conflict allowance $E^*$ choose the planned rational tolerance $\epsilon\le\min(1/2,E^*/(8|D_0|))$ with terminal cell diameter at most $(\epsilon/128)^2/2$. Include every pair in the corresponding shell of width $(\epsilon/128)^2$ and keep the smallest applicable tolerance on overlaps.

For any law satisfying (19), write $p_i^j$ for the fraction of the raw descendants of label $i$ in each depth-$j$ cell. At a pair $x,x+\omega\in D_0$ with $|\omega|=1$ the sum $\sum_i p_i^l(x)p_i^l(x+\omega)$ is the arithmetic mean of the pair-equality indicators on the two cells' raw descendants. Each such pair is in the candidate shell because the two cell diameters add to at most its width. The expectation of the integrated conflict of the terminal field is therefore at most $|D_0|\epsilon\le E^*/8$. No independence among the labels of an assignment is used.

For every assignment the coarser field is the dyadic average of the finer one. Hence the increase of

$$
 e_j=|D_0|^{-1}\mathbb E\int_{D_0}\sum_i(p_i^j)^2
$$

from $j$ to $l$ equals $|D_0|^{-1}\mathbb E\int\sum_i(p_i^l-p_i^j)^2$. These energies lie in $[0,1]$. In each trial some one of its $J$ disjoint intervals has increase at most $1/J$, so for $k=5$ the expected sum of the five $L^1$ discrepancies is at most $|D_0|\sqrt{5/J}$, less than one eighth of the prescribed tolerance by the choice of $J$ in §2. Both lists are planned in advance, with the second using the least first-trial radius. Markov's inequality on the four tests leaves a single assignment passing both tests in both trials.

The deterministic contradiction of §§3–5 then applies to this one assignment. The needed raw mass identities on earlier blocks in §B.8.2 and §D.3.2 hold by dyadic averaging. Section D.3.3 uses that the earlier field is an average of the later one. The angular selections of §B.7 use the fields and their conflict estimates. Properness away from the exceptional set in §§4–5 is derived from the disk estimates, so properness of a pre-existing unit-distance graph is not an extra hypothesis on the law. This is the interface to the geometric input. It proves infeasibility of (19), which supplies the labelled certificate through (21)–(22). This reduction neither enumerates the enormous table nor independently re-proves the angular and topological exclusions. It does not assert that the uniform construction preserves the much smaller specialised size estimate of the planar manuscript.

### 7.4. Direct rational coefficients for the five-colour test

For this particular geometry the linear programme can be omitted. The following formula gives a matrix entry by a finite sum over the two lists of depths. It needs only the deterministic exclusion used in §7.3. In detail, the input from the geometry is that **no one assignment of the raw labels has a passing interval in each trial**, where passing means satisfying both the trial's coarse discrepancy bound and the interval's soft unit-conflict bound. The proof below also works whenever this is supplied as a finite hypothesis.

Write $D=D_0$, $M=|D|=8192^2$. In trial $t=1,2$ take $J_t$ intervals as in §7.3 with discrepancy tolerance $\kappa_t$, so $5M^2/(J_t\kappa_t^2)<1/64$. For an interval $i$ of trial $t$ choose a positive rational $E_{ti}$ no larger than its conflict allowance. Let $d=d_{ti}$ be the side of a terminal cell. In planning the interval impose also

$$
 d\le 1/16,\qquad 128\sqrt d\le E_{ti}/(1024 M).
\tag{24}
$$

This is a rational comparison after squaring. Do it **before** starting the next interval, and finish the first list before computing $H$, the occurrence cutoff and the second list. This preserves the dyadic mass and averaging identities and disjointness of the intervals. In the notation of the manuscript one can use a fixed dyadic lower choice $E_{ti}=c'_t h^{10}$ at radius $h=c_t2^{-8j}$ for the trial, incorporating the second trial's $H^{10}$ in $c'_2$. Then (24) costs at most $160j$ plus a trial constant in terminal depth, within the affine planning bound in §D.2.2.

For each **ordered** pair $Q,R$ of terminal cells whose centres have distance in $[1-2d,1+2d]$, distribute weight

$$
 \frac{d^3}{J_t E_{ti}}
\tag{25}
$$

equally over the ordered raw descendant pairs in $Q\times R$. Sum over all intervals in both trials and combine the two orders to get weights $w_e$ on unordered pairs of raw sites. Write $W_0=\sum_e w_e$. There are no loops. All tests of centre distances can be done on squared rationals.

**Local bound.** For fixed $x\in Q$, the set of unit directions landing in $R$ has normalised angular measure at most $d$. Indeed any two of them have chord at most $\sqrt2 d$. Around one such direction the arc of that chord radius has relative length at most $\sqrt2 d/2$, by $\sin u\ge2u/\pi$ on $[0,\pi/2]$. A nonempty direction set also puts the centres within $\sqrt2 d$ of unit separation. Thus for any fixed assignment, writing $p(Q)$ for the vector of terminal colour fractions, its soft conflict integral at this interval is at most

$$
 d^3\sum_{Q,R}\langle p(Q),p(R)\rangle
$$

with the ordered pairs of (25). The dot product is exactly the fraction of agreeing descendant pairs. The sum of these conflict upper bounds divided by $J_t E_{ti}$ is $\sum_e w_e1_{c(u)=c(v)}$.

For the same assignment, the sum of energy increases over the disjoint intervals of one trial is at most one. By Cauchy–Schwarz the squared sum of the five $L^1$ discrepancies on any one interval is at most $5M^2$ times its increase. Hence fewer than $J_t/64$ intervals can fail the coarse test. By the geometric input there is a trial with no passing interval. In that trial more than $63J_t/64$ intervals have conflict greater than $E_{ti}$. Consequently for every assignment

$$
 \sum_{e=\{u,v\}} w_e1_{c(u)=c(v)}\ge63/64 .
\tag{26}
$$

**Fourier bound.** For each $Q$ the chosen cells $R$ lie in an annulus of radii $1\pm3d$ about the centre of $Q$. Its area is $12\pi d<48d$, so there are at most $48/d$ such cells. The total weight of one interval is at most $48M/(J_t E_{ti})$. In particular $W_0\le96M/E_{\min}$ for $E_{\min}=\min_{t,i}E_{ti}$. The raw distances used in it are within $4d$ of one, so by (23) and (24) their radial error is at most $128\sqrt d\le E_{ti}/(1024M)$. Summing the absolute errors with the weights gives at most $2\cdot48/1024=3/32$, uniformly in the frequency.

Use a single configuration on the raw grid and put

$$
 A=W_0/5-3/4,\qquad
 S(u,v)=S(v,u)=2w_{\{u,v\}}/5\quad(u\ne v),\qquad
 S(u,u)=0,\qquad a=4W_0/5,\qquad z=1/4.
\tag{27}
$$

The left side of (1) is the weighted agreement score less $3/4$, hence at least $15/64$. The objective in (2) is $-1/2$, and (3) is at least $1/4-(4/5)(3/32)=7/40$. For the Boolean form (22) just use the unnormalised $w_e$ in place of $h_e$ and $b_0=3/4$. Its proof needs only nonnegative weights, the agreement inequality and $b_0\le1$.

For raw side $s$ use $N=M/s^2$, $|W|\le1+N^2$, $m=s$, $B=16384$, $C=1+192M/E_{\min}$ and $g=1/2$ in (15)–(18). One can take $d_{\rm in}=1$, $H_{\rm in}=2^{15}/s$ from the raw centres. Thus the bound and every coefficient are specified by the geometric schedule, without a search for separating weights. These are absolute margins before normalisation. The large factor $C$ is still present in the size estimate.

**A graph from the final depth alone.** Suppose $L$ is any upper bound for the final depth under (24), counting from the whole square at level zero. Pad the raw grid to depth $L$, so $s=2^{13-L}$. Since all $d\ge s$, (24) gives $E_{\min}\ge2^{17}M\sqrt s$, hence $W_0\le96/(2^{17}\sqrt s)$. In the [universal graph theorem](hadwiger-nelson-universal.md) use

$$
 \delta=2^{-\lceil(L-13)/2\rceil}\le\sqrt s\le1/(2W_0).
$$

The last quantity is exactly (U1) for (27). Thus even the list of intervals can be omitted from the **graph construction** once a bound $L$ for an admissible schedule is known. The proof of its non-colourability still uses the geometric exclusion for that schedule.

If the allowances are dyadic powers $E_{ti}=2^{-h_{ti}}\le1$, the ordered weight of one raw pair at terminal depth $l$ is either zero or $2^{39+l+h_{ti}-4L}/J_t$. This is (25) divided by $2^{4(L-l)}$. A common denominator for all entries of (27) then divides $5\cdot2^{4L}J_1J_2$. The numerator bit lengths are $O(L)$ by the bound on $W_0$ and disjointness of the intervals.

A [single shell of equally weighted pairs](hadwiger-nelson-shell.md) gives an alternative with no strengthened terminal mesh requirement. Equations (B6)–(B12) need only the final depth bound to specify even the coefficients, and take the geometric exclusion on the manuscript’s original grid.

## 8. Variants with the same rotation list

**Several full forbidden distances.** For positive algebraic distances $d_s$ include them in the input height and degree bounds. Use $d_s e_1$ in $W$, including these lengths in $m,B$, and put **every rotated step** $R(d_s e_1)$ into $\mathcal A$ along with $0$ and all $Ru$. Replace $a\Omega_n(t)$ by $\sum_s a_s\Omega_n(d_s t)$, $a/(k-1)$ by $\sum_s a_s/(k-1)$, and $|a|$ by $\sum_s|a_s|$. Increase the count in (15) by using the number of distances in place of the $1$ inside the parentheses. Join exactly the pairs with one of these distances. Each translated forbidden-step test still has simplex inner product $-1/(k-1)$. Nothing here proves transfer for a direction-restricted distance condition.

**Matrix-valued labelled tests.** Even label symmetrisation is optional. Take real symmetric $k\times k$ matrices $C_0,C_1$ and blocks $Z^q_{uv}$ with $Z^q_{vu}=(Z^q_{uv})^t$. Suppose

$$
 C_0+C_1\Omega_n(t)-\sum_{q,u,v} Z^q_{uv}\Omega_n(|u-v|t)\succeq0 ,
$$

$$
 \sum_{u,v}(Z^q_{uv})_{c(u)c(v)}\ge b_q\ \text{for every assignment},\qquad
 \max_i(C_0)_{ii}+\max_{i\ne j}(C_1)_{ij}-\sum b_q\le-g .
$$

Use $C=1+\|C_1\|+\sum\|Z^q_{uv}\|$ with any rational upper bounds for the operator norms. Apply (7) to the matrix symbol with the unit step symmetrised to its real part. Transposed opposite blocks ensure that the symbol is Hermitian. For the convention $\widehat f(\chi)=|G|^{-1/2}\sum_{x\in G}f(x)\overline{\chi(x)}$ on the finite torus $G$ of §4, the transferred symbol in the quadratic form is

$$
 C_0+C_1\operatorname{Re}\mathbb E_R\chi(Re_1)
 -\sum_{q,u,v}Z^q_{uv}\mathbb E_R\chi(R(v-u)).
$$

The limiting constant matrix is positive semidefinite and the perturbation is at most $\epsilon C$ in operator norm. In (14) use one-hot vectors and the quadratic form in their Fourier coefficients. The shift comparison for a block costs at most $4\|Z^q_{uv}\|/b$, by the same argument. This proves the same conclusion. A mesh as in §2 works by adding a small scalar multiple of the identity and checking positive semidefiniteness of rational approximants with an operator norm allowance. The scalar tests (1)–(3) are recovered with $C_0=zL,C_1=aL,Z^q_{uv}=S_q(u,v)L,b_q=-A_q$.

For real coefficients supplied with a positive objective margin and certified approximations, round to rationals respecting the transpose relations. Take $\sigma=\min(g,1)/32$ and require total operator error at most $\sigma$ over the two coefficients and all blocks. Lower each $b_q$ by its sum of block errors and round down with total additional loss at most $\sigma$. Add $4\sigma I$ to the new $C_0$. The Fourier side now has eigenvalue margin at least $3\sigma$, the assignment tests hold, and the objective has lost at most $7\sigma$. Thus this variant too has a finite input convention.

There is also an exact scalar reduction. Put $m(B)=\mathbf1^t B\mathbf1/k^2$ and $s(B)=\operatorname{tr}(B)/k-m(B)$. The permuted label average of an entry is $m(B)+s(B)L(i,j)$. Set $A_q=\sum_{u,v}m(Z^q_{uv})-b_q$, $S_q(u,v)=s(Z^q_{uv})$, $z=s(C_0)$ and $a=s(C_1)$. For the input Fourier matrix $M(t)$ the scalar Fourier side is $s(M(t))\ge0$, by taking the trace against the positive projection $I-\mathbf1\mathbf1^t/k$. Its objective is the mean diagonal of $C_0$ plus the mean off-diagonal of $C_1$, less $\sum b_q+m(M(0))$. It is therefore at most $-g$. This alternative reduces real matrix inputs directly to the rounding argument of §1.

**Label-dependent patterns.** In the direct matrix argument with $C_1=0$ one can check the local lower bounds only on assignments avoiding specified labelled patterns within each configuration. A global avoiding assignment on (13) restricts to such an assignment on every translated rotated copy. This yields a finite set forcing one of the patterns. Permutation averaging need not preserve the restricted class of assignments. See the [red-pair or blue-line application](hadwiger-nelson-strip.md) for a worked forcing radius and a separate integer checker.
