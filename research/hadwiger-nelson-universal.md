# One finite graph for a prescribed error

**Research draft.** This is a strengthening of the [quantitative transfer theorem](hadwiger-nelson-quantitative.md). It uses Theorem 2 there, including the [planar estimate](hadwiger-nelson-planar.md). The extra argument below is finite. It also gives a candidate answer to the equality question on page 2 of [Bourgeat, Heinrich, Melotti and Robert](https://arxiv.org/pdf/1501.02441#page=2) for periodic colourings. The distinction between weighted, unweighted and induced graphs matters for this conclusion.

Given only $n\ge2$ and a rational $0<\delta\le1$, construct a rationally weighted algebraic unit-distance graph $H=H(n,\delta)$. For **all** $k\ge2$ it works as follows.

* Every $k$-colouring of $H$ with weighted monochromatic fraction $b$ gives a periodic grid colouring of space. For **each** unit direction its monochromatic fraction differs from $b$ by at most $3\delta/8$.
* For every labelled certificate (1)–(3) of the main theorem, write

$$
 \rho=\frac{(k-1)g}{k a}.
\tag{U1}
$$

Then $a>0$, $\rho\le1$ and every $k$-colouring of $H$ has $b\ge\rho-3\delta/8$. In particular $H(n,\rho)$ has no proper $k$-colouring. One may use any rational lower bound on $\rho$ in $(0,1]$. Neither the sites, their arithmetic complexity, the number of local tests nor $k$ are needed in generating this graph. One may include every unit pair on its vertices for the chromatic conclusion.
* Section 5 gives a simple **unweighted** graph $G(n,\delta)$ with $m_k(G)\ge m_k(H)-\delta/4$, also simultaneously for all $k$. Every colouring of $G$ has a periodic counterpart with directional error at most $5\delta/8$. For this estimate of a fraction we specify the edges and do not automatically include every unit pair.

For example, the [two marked tetrahedra](hadwiger-nelson-three.md) have $a=262/100$, $k=6$ and $g=1/1000$, hence $\rho=1/3144$. The same $H(3,1/3144)$ works for every three-dimensional certificate of at least this normalised strength. In the plane the direct matrix (27) of the main theorem gives $\rho=1/(2W_0)$, conditional on the stated geometric input. Thus $\delta=E_{\min}/(192M)$ suffices in the notation there. The direct input-specific construction can be much smaller.

## 1. Periodic tests and a finite formula for their means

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

This can be taken as a Cauchy definition. To compare two approximations use one finite rotation quadrature from §3.1 of the main theorem accurate on both lists, and apply the simplex estimate before rescaling in (U5) to each of its unit directions. The error between the two radial expressions is at most the sum of the two $\beta$'s plus arbitrarily small quadrature errors. This also proves that the mean lies between any pointwise bounds for $P_f$ on the sphere. No regularity of sets of arbitrary colours is used.

## 2. Every certificate bounds every periodic mean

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

## 3. The graph and its directional estimate

Fix just $n$ and $\delta$. Take

$$
 p=\lceil 2^{18}n/\delta^2\rceil,\quad
 T=\lceil16n/\delta\rceil,\quad N=pT,\quad
 W=\{u/p:\ u\in[-p,p]^n\cap\mathbb Z^n,\ 
                  \big||u|/p-1\big|\le n/p\}.
\tag{U8}
$$

This list includes $e_1$. Apply the all-character estimate (7) of the main theorem to $W$ with final error $\delta/16$. Use preliminary tolerance $\epsilon=\delta/32$, lower length $1/2$, upper length $2$ and the rational rounding of §3.2 there. Denote the rotation words by $R_1,\ldots,R_D$ with probabilities $\alpha_i$. Repetitions are allowed and words of zero weight can be retained. Rounding changes the probabilities on the original words, with no need to create extra blocks for multiplicities. **For every character** of the group generated by the rotated list and every $w\in W$,

$$
 \left|\sum_i\alpha_i\big(\chi(R_iw)-\chi(R_i e_1)\big)\right|
 \le 2(\delta/16)+64\sqrt{n/p}\le\delta/4 .
\tag{U9}
$$

Indeed (7) uses the very same radial mixture on both vectors and (23) bounds the shell error. This is the only character estimate required in this construction.

For a word $q=(q_1,\ldots,q_D)$ of $D$ independent uniform integer vectors in $[0,N)^n$, put

$$
 X(q)=p^{-1}\sum_{j=1}^D R_j q_j,\qquad V=\{X(q)\}.
\tag{U10}
$$

Identical points are merged. Choose $i$ with probabilities $\alpha_i$ and choose $q$ uniformly subject to $(q_i)_1<N-p$. Give the resulting distribution to the unordered edge $\{X(q), X(q)+R_i e_1\}$. Both endpoints are in $V$ and their distance is one. Sum weights on identical edges. This is $H$.

Fix a colouring $c$ of $H$ of cost $b$. Write $\lambda$ for the law of $X(q)$ on **unrestricted** words. With standard unit vectors $E_j$ for the colour labels form the finite correlation

$$
 K(d)=\sum_x\sqrt{\lambda(x)\lambda(x+d)}\,1_{c(x)=c(x+d)}.
$$

Terms outside the support are zero. This is the autocorrelation of $\sqrt{\lambda(x)}E_{c(x)}$. Hence $K$ on the tested differences is a convex combination of real parts of characters, by the finite torus argument of §4 of the main theorem. Use the group generated by the $R_i e_j/p$, restricting its characters to the tested subgroup. In particular (U9) holds with $K$ in place of $\chi$. Passing through the physical group here is essential. Characters on the space of formal words need not respect the relations between their images.

**Boundary estimate.** Fix $i$ and $u\in[-p,p]^n\cap\mathbb Z^n$. Replace $q_i$ by $q_i+u$ modulo $N$. The fraction $\gamma$ of words requiring a wrap is at most $\|u\|_1/N$. Let $d=R_i u/p$. The nonwrapping pairs starting at $x$ have mass at most $\lambda(x)$ and at most $\lambda(x+d)$, since word translation is injective. Thus this mass is bounded by $\sqrt{\lambda(x)\lambda(x+d)}$ even if many words give the same point. The total square-root mass is at most one by Cauchy–Schwarz. Consequently the true agreement probability under cyclic word translation and $K(d)$ both lie between the nonwrapping agreement mass and that mass plus $\gamma$. Their difference is at most $\gamma$. For $u=p e_1$ the **conditional** nonwrapping agreement also lies in this interval, since the nonwrapping agreement mass is $(1-1/T)$ times the conditional value. Averaging gives

$$
 \left|\sum_i\alpha_i K(R_i e_1)-b\right|\le1/T .
\tag{U11}
$$

**From one colouring to periodic tables.** Choose $i$ by $\alpha_i$, fix all other blocks uniformly, and use the free block $q_i$ as the argument of a table $f(q_i)=c(X(q))$. For any fixed unit vector $y$ and any $r\in[0,1)^n$, $u=\lfloor r+py\rfloor$ has coordinates between $-p$ and $p$ and $u/p\in W$. The preceding boundary estimate costs at most $n/T$. Use (U9) and (U11), and average in $r$ as in (U2). For the **same law of tables**, simultaneously for all unit $y$,

$$
 |\mathbb E_f P_f(y)-b|\le\delta/4+(n+1)/T .
\tag{U12}
$$

One of these tables has $\mu(f)\le b+\delta/4+(n+1)/T$. If pointwise control in every direction is desired for a **single** colouring, use the rational probabilities to make a periodic row of $T$-cubes with the prescribed multiplicities. Repeat the row in each transverse direction. This gives a rectangular period, hence also a cubic one by repeating in transverse directions to the length of the row. At a uniform starting point the table is distributed as in (U12). Only a crossing in the first coordinate can change the comparison with that table's own periodic rule. This costs at most $1/T$ for any unit displacement. Thus the new table $f_*$ satisfies

$$
 \sup_{|y|=1}|P_{f_*}(y)-b|\le\delta/4+(n+2)/T\le3\delta/8 .
\tag{U13}
$$

Taking the mean in (U13) and using (U7) proves the transfer claim.

## 4. Arithmetic and size

In (9), (12) and §5.1 of the main theorem use the preliminary $\epsilon$ in §3 above and $|W|\le(2p+1)^n$. Write $D_{\max}=D_1$ from that recursion and $Q$ for the spherical quadrature count there. Then

$$
 D\le D_{\max},\qquad s=|V|\le S_0=N^{nD_{\max}}.
\tag{U14}
$$

The rotation weights have common denominator at most $L_0=\lceil128Q/\delta\rceil D_{\max}$ by rounding the quadrature weights to denominator $\lceil128Q/\delta\rceil$ and using the uniform plane words. One can choose a common edge denominator at most $L_0(N-p)N^{nD_{\max}-1}$ by the conditional word count. The row of (U13) needs at most $L_0 N^{n(D_{\max}-1)}$ cubes. All these upper bounds use primitive recursion.

For the coordinates use (16)–(18) of the main theorem with $d_{\rm in}=1$, $H_{\rm in}=p$, the $b$ of (16) replaced by $N$, $N_A=1+nD_{\max}$, $k=2$ there, and $\sum |U_q|$ replaced by $|W|+n$. Indeed the only additional vector inputs are $e_i/p$. The final operations in (U10) are sums of integer multiples below $N$ of at most $nD_{\max}$ columns. The $k$ term in that bookkeeping bound does not count any geometric operation. Algebraic equality and edge identification are as in §5.2 there.

The auxiliary calculations (U2)–(U7) require only finite array operations, the root-of-unity transform and the estimates (5)–(6) and (9)–(10) of the main theorem. For a purely finite proof against a certificate with $\delta\le\rho$, suppose $b=0$ and use (U13) and (U7) with $C(14n/\sqrt m+2\zeta)<g/2$. This gives $3\rho/8\ge\rho/2$, impossible. All statements about means can equally be read using their Cauchy approximations, and every search for strict comparison here has an explicit modulus. In particular the argument is uniform in $n,k$ in the same arithmetic sense as §6 of the main theorem.

## 5. Removing weights

The following argument applies to any finite rationally weighted algebraic unit-distance graph on $s$ points $v_1,\ldots,v_s$ in dimension at least two. Write $\eta=\delta/4$ and

$$
 r=\lceil32s/\eta^2\rceil .
\tag{U15}
$$

Use the $s^r$ words in the Cartesian power of the vertex set. For each coordinate and each fixing of all other coordinates, choose **one edge** on that fibre according to the given weights. The $L=r s^{r-1}$ choices are independent. The resulting edges are distinct since an edge determines its varying coordinate and fixed entries. For any fixed $k$-colouring of the power, its expected monochromatic fraction is at least $m_k(H)$, by applying that definition on every fibre.

For independent indicators with possibly different means, an absolute deviation of the sum by at least $\eta L/2$ has probability at most $2\exp(-\eta^2 L/16)$. Indeed for either sign and $0\le\theta\le1$, $\mathbb E\exp(\pm\theta(Y-\mathbb EY))\le1+\theta^2$ by the exponential series and $|Y-\mathbb E Y|\le1$. Multiply the bounds and take $\theta=\eta/4$. Test only the assignments of **two** labels, measuring each deviation from that assignment's own expectation. Their total failure probability is at most

$$
 2\cdot 2^{s^r}\exp(-\eta^2 r s^{r-1}/16)\le
 2(2/e)^{s^r}<1,
$$

where $s\ge2$ since there is an edge. Choose the first successful edge list by exhaustive rational comparisons.

For any number of labels, independently send each label to a uniform bit. The new agreement indicator has expectation $(1+1_{\rm same})/2$ for every pair. Thus the difference between the actual and expected monochromatic fractions of the original assignment is twice the average of the binary differences. Its absolute value is at most $\eta$, simultaneously for **all** $k$. Here expected fraction refers to the original edge experiment, equivalently the average of the weighted costs over the $L$ fibres.

It follows that $m_k(G)\ge m_k(H)-\eta$. More precisely, given any colouring of $G$, take the uniform mixture of the $L$ fibres' table laws in (U12), and make one row from this mixture as in (U13). The row length bound in §4 is multiplied by $L$. Every directional agreement probability is within $\eta+3\delta/8=5\delta/8$ of that colouring's unweighted cost.

**Embedding the power.** Map $(j_1,\ldots,j_r)\mapsto\sum_{i=1}^r B_i v_{j_i}$ for suitable rational rotations $B_i$. Each listed edge has length one. To make the map injective first choose a rational unit vector $u$ with nonzero inner product against every nonzero site difference. Take

$$
 u=\frac{(1-\sum_{j=1}^{n-1}t^{2j},\,2t,\,2t^2,\ldots,2t^{n-1})}
          {1+\sum_{j=1}^{n-1}t^{2j}},
 \qquad 1\le t\le1+2(n-1)s^2
$$

with integer $t$. Each forbidden orthogonality excludes at most $2(n-1)$ choices, since the numerator dotted with a nonzero vector is a nonzero polynomial. Let $J=I-(e_1-u)(e_1-u)^t/(1-u_1)$, an orthogonal matrix taking $e_1$ to $u$ (superscript $t$ on a vector here denotes transpose). At stage $i$ choose $B_i=J R_{12}(j)J^t$ with the two-dimensional cosine and sine $(1-j^2,2j)/(1+j^2)$. Each difference of distinct sites has a nonzero moving projection, so one putative collision between two partial words with distinct last sites excludes at most one $j$. For equal last sites the preceding induction applies. Thus $1\le j\le1+s^{2i}$ suffices.

For an explicit description bound use $r$ from (U15), $|V(G)|\le s^r$ and take

$$
 I'=10^4(n+1)^6(r+1)^2(s+1)^2 .
$$

Constructing one output coordinate from the selected integers, the matrices and the original coordinates uses fewer than $I'$ field operations by ordinary power evaluation and matrix multiplication. Iterate (17) with $I'$ in place of $I$, starting with the degree and height bounds of §4 enlarged to at least $2$ and with height also at least $I'+2(n-1)s^2+s^{2r}+2$. Then (18) applies again. The selection tests can use the same bound on the two coordinates compared and the product separation bound. This is an embedding with a specified subset of all unit pairs. Adding the others is safe for a proof of non-colourability but can alter a monochromatic fraction.

## 6. Consequences and scope

With the graph convention just explained, all of the following quantities are equal for each $n,k\ge2$.

1. The supremum of $\{0\}$ and all normalised gaps (U1) for the rational labelled tests of the main theorem.
2. The supremum of $m_k$ over rationally weighted finite algebraic unit-distance graphs.
3. The same supremum over unweighted finite algebraic unit-distance graphs.
4. The infimum $\mu_{n,k}$ of the spherical mean over periodic grid tables.
5. The infimum over the same tables of $\sup_{|y|=1}P_f(y)$.

Indeed (U7) bounds the first quantity by the fourth. Every weighted graph gives a certificate when $m_k>0$. On its vertex set put weight $w_e$ on each edge, take $A=1/k-m_k$, the simplex coefficient $(k-1)w_e/k$ taken once per unordered edge, $z=0$ and $a=(k-1)/k$. The local score is agreement weight less $m_k$, the Fourier side vanishes identically and $\rho=m_k$. This also gives a Boolean-dual certificate by (22). A strictly positive Fourier margin, if desired, costs an arbitrarily small increase of $z$. Hence the second quantity is at most the first. The third is at most the second, and the fourth at most the fifth. Finally (U13) and §5 bound the fifth by $m_k(G(n,\delta))+5\delta/8$ for every $\delta$. This closes the chain. In particular

$$
 m_k(H(n,\delta))\le\mu_{n,k}\le
 m_k(H(n,\delta))+3\delta/8 .
\tag{U16}
$$

The directional supremum has an elementary modulus. Coupling the $q,r$ in (U2) bounds $|P_f(y)-P_f(y')|$ by $p\|y-y'\|_1$. Normalise the nonzero grid points of $[-1,1]^n$ of mesh $1/J$ for integer $J>2\sqrt n$. First rounding a unit vector and then normalising changes it by at most $2n/J$ in the sum norm, so testing this finite net costs at most $2pn/J$.

A single rational finite minimisation in (U16) therefore gives certified two-sided approximations, uniformly in $n,k$. In the other direction, any argument giving $\mu(f)\ge\delta>0$ for all grid tables suffices to rule out proper $k$-colourings of $H(n,\delta)$, whether or not the argument has been put in matrix form. A pointwise obstruction to even one proper measurable colouring alone does not supply a numerical lower bound on this infimum.

**Classical comparison.** In the usual measurable formulation, any periodic colouring with a full-rank period lattice gives an upper bound on every finite graph's $m_k$. Rotate the graph uniformly and translate by a uniform point modulo that lattice. Each listed edge has the same expected conflict as a uniform unit segment in the periodic colouring, by translation invariance and spherical symmetry. The grid tables are among these colourings, so allowing all measurable periodic colourings gives the same infimum. Equally, allowing real sites in the graph suprema does not raise them. In the planar terminology of [Bourgeat et al., Definitions 2–4 and Theorems 1–2](https://arxiv.org/pdf/1501.02441#page=3), the inequalities for the periodic and asymptotic classes then give equality in both cases. The arithmetic proof above used only the finite grid definition and its effective mean. No recognition procedure for the case $\mu_{n,k}=0$ follows from (U16).

## 7. Keeping the ordered colour pairs at several distances

The same construction can keep more than monochromatic fractions. Fix positive algebraic radii $r_1,\dots,r_l$. We describe a single vertex set and $l$ rational distributions on oriented pairs at those exact distances. For every colouring $c$, write $B_j(c)$ for the $k\times k$ joint law of the terminal and initial labels of the $j$-th distribution, in that order. The graph is independent of $k$. It has this property for every $k$ and every $c$. There is a periodic grid table $f$ such that

$$
 \max_j\sup_{|y|=r_j}\|P^{\rm pair}_f(y)-B_j(c)\|_*\le\delta/2 ,
\tag{U17}
$$

where $P^{\rm pair}_f$ keeps the full joint law in (U2) in the same order, and $\|\cdot\|_*$ denotes the sum of singular values. In particular all linear scores with operator norm at most one are covered together. The same table works for every radius and direction. We give the details because a separate choice of table at each radius would lose the labelled constraints.

Take rational $0<m_0\le\min(1,r_1,\ldots,r_l)$ and integer $B\ge1+\max r_j$. Use

$$
 p=\lceil 2^{18}n/(m_0\delta^2)\rceil,\qquad
 T=\lceil32nB/\delta\rceil,\qquad N=pT .
$$

Take $W$ to include $r_j e_1$ for all $j$, and all $u/p$ with $u\in\mathbb Z^n$, $\|u\|_\infty\le pB$ and $\big||u|/p-r_j\big|\le n/p$ for some $j$. Its length bounds are $m_0/2,B$. Use the same sampler accuracy and rounding as in §3. The proof of (U9) gives the same $\delta/4$ bound comparing a shell point to the corresponding $r_j e_1$, since the relative length error is at most $n/(p m_0)$.

Replace (U10) by the image of independent uniform words

$$
 X(q,a)=\sum_{i=1}^D R_i\left(q_i/p+\sum_{j=1}^l a_{ij}r_j e_1\right),
 \qquad q_i\in[0,N)^n,\quad a_{ij}\in[0,T)
$$

with integer entries. In distribution $j$ choose $i$ with weight $\alpha_i$, condition on $a_{ij}<T-1$, and increase that entry by one. These pairs have distance exactly $r_j$. The vertex bound is $(N^n T^l)^{D_{\max}}$ with $|W|\le l+(2pB+1)^n$ in the recursion. In (16)–(18) take the input degrees and heights also to cover the radii, replace $N_A$ by $1+(n+l)D_{\max}$ and include the extra $l$ generators per rotation in the list budget.

To verify (U17) let $\lambda$ be the unrestricted image law and use $F(x)=\sqrt{\lambda(x)}E_{c(x)}$. The finite transform gives

$$
 K(d)=\sum_x F(x+d)F(x)^t=\sum_\chi\chi(d)v_\chi v_\chi^*,
 \qquad \sum_\chi\|v_\chi\|^2=1 .
$$

Each rank-one matrix has trace norm $\|v_\chi\|^2$. Thus (U9) holds for the matrix difference in trace norm. In the boundary comparison the same nonwrapping submass is present at the same ordered labels. The two leftover matrices each have nonnegative entries of sum at most the wrap probability $\gamma$, so their difference has trace norm at most $2\gamma$ by the triangle inequality on single-entry matrices. This applies also to the conditional distribution at the exact step. Keep every $a_{ij}$ fixed when taking a free grid block, with their original unrestricted probabilities in the mixture.

Given $|y|=r_j$, (U2) gives a displacement in the corresponding shell. The grid wrap costs at most $2nB/T$ and conditioning the exact edge costs at most $2/T$. The one row of cubes combining the tables adds at most $2B/T$ in trace norm. This proves (U17), since $\delta/4+2(nB+1+B)/T\le\delta/2$.

Finally the same row argument works for any rational mixture of graph colourings. Conversely, rotating the whole graph and translating on the period torus of a fixed table puts its list of spherical joint laws in the convex hull of the graph lists $(B_j(c))_j$. One can do this to arbitrary precision by finite quadratures. Apply the proof of (U4)–(U5) to the cross-correlations of pairs of label indicators, with absolute Fourier weights bounded in sum by Cauchy–Schwarz. Translation probabilities are finite cell intersection volumes on a torus. Then use closedness of the convex hull of finitely many points. Consequently the finite hull approximates the collection of spherical pair statistics in both directions to the error in (U17), allowing closure of the latter collection. The conclusion concerns full distance spheres. It makes no assumption of continuity of the discrete characters in physical coordinates.

## 8. From a periodic conflict bound back to a finite labelled matrix

Here is a reverse construction which needs neither the rotation theorem nor a search for a separating functional. Suppose $\mu(f)\ge\gamma$ for every $k$-colouring of the following one periodic grid, with $0<\gamma\le1$ rational,

$$
 p=\lceil2^{20} n/\gamma^2\rceil,\qquad
 T=\lceil16n/\gamma\rceil,\qquad N=pT .
\tag{U18}
$$

Take the configuration $U=\{q/p:q\in[0,N)^n\cap\mathbb Z^n\}$. For each integer $d\in[-p,p]^n$ let $w_d$ be the spherical mean on the unit sphere of

$$
 h_d(y)=\prod_{i=1}^n (1-|py_i-d_i|)_+ .
$$

These are precisely the rounding probabilities of (U2) averaged over directions. They sum to one. Positive weight implies $||d|/p-1|\le n/p$, in particular $d\ne0$.

There is a finite rational lower approximation with no integrals left to evaluate. Set $M=(2p+1)^n$, $\epsilon_0=\gamma/(32M)$, $D=\lceil (np/\epsilon_0)^2\rceil$. Use the product Bernstein polynomial of coordinate degree $D$ for $h_d$ on $[-1,1]^n$. At $y$ it is the expectation at $z_i=2X_i/D-1$ with independent $X_i$ binomial of size $D$ and success probability $(1+y_i)/2$. All coefficients are rational. Since $\mathbb E|z_i-y_i|\le1/\sqrt D$ and the product varies by at most $p\|z-y\|_1$, the uniform error is at most $\epsilon_0$. Use the sphere moments of §3.1 of the main theorem through total degree $nD$ to compute the polynomial's exact mean $v_d$. This agrees with the mean convention of §1. Use one finite rotation quadrature exact on this polynomial and accurate on the finite Fourier approximation, then apply both uniform error bounds. Put $w'_d=\max(0,v_d-\epsilon_0)$. Then $0\le w'_d\le w_d$ and the total loss is at most $\gamma/16$.

Give weight $w'_d/N^n$ to each ordered pair $q/p,(q+d)/p$ for which **both indices are in the ordinary box**. Combine orientations to get weights $h_e$ on unordered pairs, of total $W_0\le1$. Discarding wraps costs at most $n/T\le\gamma/16$. The assumed periodic bound now gives $\sum_e h_e 1_{\rm same}\ge7\gamma/8$ for every assignment to $U$. Put $\lambda=(k-1)/k$ and use a single local test

$$
 A=W_0/k-3\gamma/4,\qquad
 S(u,v)=S(v,u)=\lambda h_{\{u,v\}}/2\quad(u\ne v),\quad S(u,u)=0,
 \quad a=\lambda W_0,\quad z=\gamma/4 .
\tag{U19}
$$

The local score is at least $\gamma/8$, and the gap is $\gamma/2$. By (23) each retained distance has radial discrepancy at most $64\sqrt{n/p}\le\gamma/16$ from one, so the Fourier margin is at least $3\gamma/16$. Formula (22) gives the Boolean form using $h_e$ and $b_0=3\gamma/4$. This is an explicit labelled input to the original theorem from a single finite grid estimate. The [three-dimensional application](hadwiger-nelson-eight.md) gives one way of deriving such a bound from geometry.
