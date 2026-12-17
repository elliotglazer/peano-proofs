# A quantitative seven-colour obstruction in three dimensions

**Research draft.** We give a proposed explicit positive lower bound for the mean unit conflict of every seven-colouring by a periodic grid in $\mathbb R^3$. The input is the [finite four-colour estimate on the sphere](hadwiger-nelson-sphere.md). This yields a labelled Fourier certificate, and the [transfer theorem](hadwiger-nelson-quantitative.md) then gives a finite algebraic graph requiring at least **eight** colours, with a size and coordinate bound. The constants specify a finite construction of immense size. We have not enumerated this graph.

The two estimates on triple overlap are adapted from [Nico Pelleriti, *Unit-distance colorings of Euclidean three-space*, §§1–2](https://lemmata.iol.berlin/three-space-coloring). Here the density point step is replaced by finitely many occurrence cutoffs on fixed cubes, the Fourier limit by a bound for a sum over scales, and the measurable transfer by finite estimates. The dyadic search also uses the idea of preparing trials before fixing a colouring from Przybocki's planar manuscript, discussed in [§7 of the main note](hadwiger-nelson-quantitative.md). This application concerns seven-colour exclusion. Pelleriti's [subsequent nine-colour lower bound](https://lemmata.iol.berlin/three-space-nine) uses further geometry.

## 1. Bounds and output

Let $\eta=2^{-h}$ be (S11) of the spherical note, or any smaller positive dyadic power. Define integers

$$
 M=2^{15},\qquad J=2^{60+2h},\qquad L=7\cdot2^{30}+1,\qquad q_0=4 .
$$

For $t=0,\ldots,L-1$, put $q=q_t$, $K=2^{53+3q}$ and compute

$$
 d_1=q+11,\qquad l_\nu=2q+h+5d_\nu+5J+96,\qquad
 d_{\nu+1}=l_\nu+1\quad(1\le\nu\le K),\qquad
 q_{t+1}=l_K .
\tag{E1}
$$

**Claim.** Every periodic grid table with seven labels in three dimensions has mean unit conflict at least

$$
 \gamma=2^{-q_L}.
\tag{E2}
$$

The following bounds then apply.

* Equations (U18)–(U19) of [the universal construction](hadwiger-nelson-universal.md) give explicit rational labelled matrices with objective gap $\gamma/2$ and Fourier margin at least $3\gamma/16$. Only one periodic grid size needs the estimate to check that certificate.
* For the graph itself one can use $H(3,\gamma)$ from (U8)–(U14). Its vertex count is at most $(pT)^{3D_{\max}}$ with $p=\lceil3\cdot2^{18}/\gamma^2\rceil$ and $T=\lceil48/\gamma\rceil$. Its coordinates have the polynomial and isolating-interval bounds of §4 there. By (U16) every seven-colouring has weighted monochromatic fraction at least $5\gamma/8$. Include every unit pair on the vertex set for the chromatic claim. If exactly eight colours are desired, bounded vertex deletion to a minimal non-seven-colourable induced subgraph suffices.

## 2. Fixed domain and two Fourier estimates

Use the torus of side $64$ with **unnormalised volume**, and the central cube $D=[-16,16)^3$ of volume $M$. Functions supported on $D$ will be zero elsewhere on the torus. No pair of points in $D$ acquires a new unit distance from periodisation. Write $T_1$ for the average over all unit directions and

$$
 \mathcal C(f)=\sum_i\int f_i T_1 f_i .
$$

For a field of colour indicators this is the integral of monochromatic unit conflicts with both ends in the coloured part. For $P_l$ averaging on cubes of side $2^{-l}$ we have

$$
 |\mathcal C(P_l f)-\mathcal C(f)|\le6M2^{-l}
\tag{E3}
$$

whenever $\sum_i\|f_i\|_2^2\le M$. Indeed the multiplier of $T_1$ at angular frequency $\xi\in(2\pi/64)\mathbb Z^3$ is $\sin|\xi|/|\xi|$, with value one at zero. Thus $\|\nabla T_1 u\|_2\le\|u\|_2$. Also $\|(1-P_l)v\|_2\le3\cdot2^{-l}\|\nabla v\|_2$ by applying the one-variable estimate in three successive coordinates. The one-variable estimate follows by averaging the square of the integral of the derivative between two points of one interval. Apply these inequalities and Cauchy–Schwarz to $\langle f-P_l f,T_1(f+P_l f)\rangle$, inserting $1-P_l$ on the second factor by orthogonality.

For nonnegative indicators $f_i$ supported on $D$ write $g_i=T_1 f_i$ and $p_i^r$ for the mean of $f_i$ over the ball of radius $r$ around a point. If $r_a=2^{-a}r_0$ for $0\le a<J$ with $r_*=r_{J-1}$, then

$$
 \sum_{a<J}\frac1{r_a^2}\sum_i\int p_i^{r_a} g_i^2
 \le 32 M +16\mathcal C(f)/r_*^2 .
\tag{E4}
$$

Here the indicators are disjoint. To prove this, for $|v|\le r$ set $D_v g(x)=g(x+v)+g(x-v)-2g(x)$. Since $g_i\ge0$,

$$
 \int f_i(x)g_i(x+v)^2\,dx
 \le 2\|D_v g_i\|_2^2+8\int f_i g_i .
$$

Use $g_i^2\le g_i$ for the last term. Averaging over $v$ gives the left integral of (E4) for one radius and one colour before division. At frequency $\xi$ the multiplier of $D_v T_1/r$ is bounded by $\min(r|\xi|,4/(r|\xi|))$, or zero for $\xi=0$. The sum of the squares of these bounds over dyadic radii is less than $16$, by summing geometric series on the two sides of $r|\xi|=2$. Parseval and $\sum_a r_a^{-2}<2r_*^{-2}$ give (E4).

Both arguments can first be made for trigonometric polynomials. For the required step functions the operations pass to $L^2$ by contraction of averaging. More explicitly, product Fejér means approximate a bounded rectangular step function in $L^2$ using the volume of strips about its finitely many faces and the one-variable kernel tail in P10. The estimates involving derivatives need only be applied before this approximation is removed. The finite sum in (E4) has a prescribed last radius, so its errors also have a finite modulus.

## 3. Preparing active colours and choosing a scale interval

Suppose the average in (E2) is less than $\gamma$. Take its grid parameters $p,T,N=pT$ as in (U2). Average over the $N^3$ translates $v/p$, $v\in[0,N)^3\cap\mathbb Z^3$. A uniform point of $D$ has a uniform fractional cell offset because $32p$ is integral. The independent translation makes the starting cell index uniform modulo $N$ independently of that offset. By (U2), ignoring endpoints outside $D$ can only lower the integral, so some translate restricted to $D$ has $\mathcal C<M\gamma$.

Partition $D$ into $2^{30}$ medium cubes of side $2^{-5}$ and volume $V=2^{-15}$. Record, on each cube, the fraction in each colour. The $L$ disjoint intervals $[2^{-q_{t+1}},2^{-q_t})$ outnumber these fractions. Fix an empty one and put

$$
 \theta=2^{-q_t},\qquad \theta'=2^{-q_{t+1}}.
$$

In each cube each colour is active, with fraction at least $\theta$, or rare, with fraction below $\theta'$. Recolour the rare colours there with a most frequent label of that cube, which is active since $\theta\le1/16$. The resulting indicators $u$ satisfy

$$
 \mathcal C(u)\le M\gamma+14M\theta'\le15M\theta'.
\tag{E5}
$$

The changed volume is at most $7M\theta'$, and either endpoint can account for a new conflict.

Use the $K$ disjoint intervals $[d_\nu,l_\nu]$ of (E1) at this $t$. The energies $\sum_i\|P_j u_i\|_2^2$ increase from at least zero to at most $M$, with each increase equal to the squared $L^2$ distance of the fraction vectors. Some interval $[d,l]$ therefore satisfies

$$
 \sum_i\|P_d u_i-P_l u_i\|_2^2
 \le M/K\le2^{-22}V\theta^3 .
\tag{E6}
$$

The radii for this interval and the allowed conflict are

$$
 r_a=2^{-d-6-a}\quad(0\le a<J),\qquad
 r_*=2^{-d-J-5},\qquad F_*=2^{-44}\eta r_*^5 .
$$

The purpose of the order of choices is the identity

$$
 \theta'\le2^{-l}=\theta^2 F_* /(2^{12}M).
\tag{E7}
$$

It holds for **any** interval in the chosen trial. Thus the initial removal of rare colours was already paid for before the later scales were selected.

## 4. A hard colouring with nearby high densities

On each medium cube choose a label on each coarse cube of side $2^{-d}$. Require its coarse fraction to be at least $\theta/2$. Each active label is eligible on at least a fraction $\theta/2$ of the coarse cubes by its mean. Reserve disjoint fractions $\theta/32$ of all coarse cubes for each active label, successively. Previous reservations use at most $6\theta/32$, so this is possible. These are integer quotas since $\theta\,2^{3(d-5)}/32$ is integral by (E1). On unreserved coarse cubes take a most frequent label.

On each terminal cube of side $2^{-l}$ keep the coarse label if its terminal fraction is at least $\theta/4$, and otherwise use a most frequent terminal label. Denote the hard terminal indicators by $f_i$ and set them to zero outside $D$. Only active labels occur in their respective medium cubes. The disagreement volume with the coarse labelling is at most

$$
 (16/\theta^2)2^{-22}V\theta^3=2^{-18}V\theta
$$

by (E6). Also $f_i\le (4/\theta)P_lu_i$, so (E3), (E5) and (E7) give

$$
 \mathcal C(f)
 \le(16/\theta^2)(15M\theta'+6M2^{-l})
 \le(336/4096)F_*<F_* .
\tag{E8}
$$

Fix **any** one of the $J$ radii $r$. For each active label in each medium cube there is a point $y$ of that cube with $p_i^r(y)>99/100$. In fact take the concentric half-side interiors of the coarse cubes reserved for that label. Their combined volume is $V\theta/256$, and a ball of radius $r$ about such a centre stays in the reserved cube. The integral over these interiors of $1-p_i^r$ is at most the total disagreement volume, by convolution. Its mean is at most $2^{-10}$. The point $y$ may depend on $r$.

We also have, for any unit pair $x,y$ in the interior region under consideration,

$$
 p_i^r(x)+p_i^r(y)\le1+1/100 .
\tag{E9}
$$

Choose a uniform point of the radius-$r$ ball at $x$ and a uniform unit step in the chord cap of radius $\epsilon r$ about $y-x$, with $\epsilon=2^{-12}$. The cap has probability $\epsilon^2r^2/4$ and the ball volume exceeds $4r^3$. Thus the probability of agreement in colour $i$ is at most $2^{24}\mathcal C(f)/r^5$. The second point, for a fixed direction, is uniform on a ball displaced from the target ball by at most $\epsilon r$. The error in its fraction is at most $(1+\epsilon)^3-1\le7\epsilon$ by the shell volume. These two losses sum to less than $1/100$ by (E8). The same shell estimate gives $|p_i^r(x)-p_i^r(x')|\le7|x-x'|/r$ for $|x-x'|\le r$.

## 5. Triple overlap at every selected radius

Inside $D$ put $K'=[-5,5]^2\times[-1,2]$ and let $E_r$ be the points of $K'$ where three distinct labels each occupy more than $1/20$ of the radius-$r$ ball. We claim

$$
 |E_r|\ge2^{-24}r^2 .
\tag{E10}
$$

At heights $0,r,2r,\ldots,1-r$, triangulate the square $[-4,4]^2$ by a grid of mesh $r/1024$ with a diagonal in each small square. Label each vertex by a largest ball fraction there, which is at least $1/7$. On an edge path of vertices all having one label $i$, that fraction exceeds $1/10$ along all edges by the Lipschitz estimate.

Each monochromatic vertex component has diameter at most two. Otherwise choose vertices $x,x'$ more than two apart in the same component. There is a medium cube meeting $B_r(x)$ in positive $i$-mass, so $i$ is active there. By §4 that cube has a point $y$ with $p_i^r(y)>99/100$. It lies within $r+\sqrt3/32<1$ of $x$, hence farther than one from $x'$. The polygonal component path contains a point at distance exactly one from $y$, violating (E9).

Some triangle must have three labels. Here are finite details of the planar argument. Replace every vertex by one representative vertex of its monochromatic component and extend the map affinely across each triangle. It moves points at most two by convexity. If no triangle has three labels its image lies in a finite union of line segments, since repeated labels in a triangle belong to the same component. Choose a rational point of $(-1,1)^2$ avoiding those segments. The boundary of the square has winding number one around that point and the straight homotopy to its image avoids the point. The image boundary would have winding zero, since the triangular boundaries cancel in opposite pairs on the interior edges and each image triangle lies on a segment missing the point. Equivalently count signed crossings with a generic ray from the point, dividing the boundary homotopy strips into triangles along their diagonals. Every such strip stays within two of the original side and hence avoids the point. This uses only finite planar orientation tests.

For any of the three vertices of a three-label triangle, the ball of radius $r/256$ about it lies in $E_r$, by $1/7-7(1/256+\sqrt2/1024)>1/20$. The balls from different heights are disjoint. Their total volume is at least $4r^2/256^3>2^{-24}r^2$, proving (E10).

## 6. Contradiction using the unit sphere

For $x\in K'$ restrict $f$ to the unit sphere about $x$. It is fully coloured. Its label masses are $g_i(x)$. Write $\Gamma(x)$ for its random unit-chord conflict. Integrating over $K'$ gives

$$
 \int_{K'}\Gamma(x)\,dx\le\mathcal C(f).
$$

Indeed, for chord endpoints $x+u,x+v$ translate the start to $x+u$ and enlarge the domain to the torus. The difference $v-u$ has length one and uniform direction by rotation invariance.

If $\Gamma(x)\le\eta/2$, every triple of distinct labels has sum of masses at least $\eta/4$. Otherwise change those labels to one of the remaining four. The chord conflict increases by at most twice the changed area fraction, contradicting the spherical bound. On the union of balls exhibited in (E10), choose the triple $I$ supplied by the corresponding triangle. At every such point,

$$
 \sum_i p_i^r(x)g_i(x)^2+\frac{\eta}{480}\Gamma(x)
 \ge\frac{\eta^2}{960}.
$$

Indeed if $\Gamma(x)\le\eta/2$ the first term is at least $\sum_{i\in I}g_i(x)^2/20\ge\eta^2/960$, and otherwise the second term suffices. Integrate just on the indicated balls, enlarging the nonnegative terms to the full torus and $K'$ respectively. This gives

$$
 \frac1{r^2}\sum_i\int p_i^r g_i^2
 \ge \frac{2^{-24}\eta^2}{960}-\frac{\eta\,\mathcal C(f)}{480 r^2}
 \ge 2^{-35}\eta^2
$$

at every selected radius, by (E8). Summing and using (E4) and (E8) gives

$$
 2^{25}=J\,2^{-35}\eta^2
 \le32M+16\mathcal C(f)/r_*^2<32M+1 .
$$

This is impossible for $M=2^{15}$. It proves (E2).

## 7. Uniform arithmetic details

All scale lists in (E1) and (S7)–(S11) are determined by primitive recursion before any labels are supplied. The choices during a contradiction are indices or entries of finite tables. Coarse fractions for the initial rationally translated table and the later grid fields are rational. Heights, vertices, winding comparisons and representatives can be taken algebraic. Even the spherical inequality in §6 can first be used at rational centres. Translating a centre by distance $u$ can change the label of a uniform spherical endpoint only within coordinate strips of half-width $u$ around grid planes. Each spherical coordinate is uniform on $[-1,1]$, so with $B$ relevant planes the union bound is at most $Bu$ per endpoint, giving continuity for both masses and chord conflict. The unit point on a path can be found by solving a quadratic on its first crossing edge. No topological compactness principle for infinite coverings is needed.

For clarity about integration in the $\mathsf{ACA}_0$ interpretation, a finite cell indicator can be integrated on bounded rational coordinate charts by upper and lower sums. On spheres and circles use stereographic charts on the two hemispheres, related by rational maps, with boundary sets of measure zero. One can split each chart into its unit ball and the complementary chart to avoid any unbounded parameter. For random frames, first choose a uniform direction, then an orthogonal completion by the reflection used in §3.1 of the main theorem, then a uniform angle in the tangent circle. Chart singularities at one direction cost its cap area. The volume densities on compact charts are continuous with explicit elementary bounds. The cap, cell, rotation and chord tests use finitely many polynomial sign conditions after clearing positive denominators. A zero polynomial can be recognised by finitely many coefficient tests, including when parameters are real.

Here is one direct modulus for excluding the other polynomial boundaries. On $[-1,1]$ let a polynomial of degree at most $d\ge1$ have some coefficient of magnitude at least $b>0$. If $\{|P|\le t\}$ has length $v>0$, choose $d+1$ of its points with mutual separation at least $v/(2(d+1))$ by successive deletion of intervals. Lagrange interpolation, using coefficient sum at most $2^d$ for each numerator product, gives

$$
 v\le4(d+1)((d+1)t/b)^{1/d}.
$$

For more variables, choose a nonzero coefficient polynomial in the other variables. First choose a cutoff on its absolute value so the exceptional volume is small by induction. Apply the one-variable estimate on the remaining fibres with that cutoff as $b$. This provides a finite modulus for subdivision using polynomial Lipschitz bounds, with nonzero constants handled directly. Only a fixed number of chart variables is needed. Comparisons of cell averages and choices among finite lists use arithmetical comprehension of fixed complexity. For the geometric existence arguments one can equivalently keep strict slack in all mean inequalities and use the finite approximants throughout.

The [rational check](../scripts/check_hn_scales.py) tests the numerical losses and affine exponent identities in the spherical and spatial estimates, without expanding the scale lists. The geometric and Fourier arguments above remain informal. Neither the qualitative measurable transfer nor the nine-colour theorem is a premise of the construction.
