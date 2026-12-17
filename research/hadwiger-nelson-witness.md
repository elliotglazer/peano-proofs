# From a finite lattice symbol to an exact unit-distance graph

[The checker](../scripts/hn_witness.py) takes the finite part of the [transfer theorem](hadwiger-nelson-quantitative.md) after a sampler has been found. It checks the geometry, the full local assignment tables and an identity on **all** lattice characters. It returns the graph as a list of lattice points or an integer box and can export all distinct algebraic vertices and every unit pair. Its two proof methods can be checked independently of the general rotation lemma.

The script uses Python 3.9 or later, with no third-party packages. From the repository root run

~~~sh
python3 scripts/hn_witness.py research/hn-certificates/plane.json --graph plane-graph.json
python3 scripts/hn_witness.py research/hn-certificates/kneser.json --output description.json --graph graph.json
python3 scripts/hn_witness.py research/hn-certificates/triangle.json --gram-side 2
python3 scripts/hn_witness.py research/hn-certificates/tetrahedron.json --mode box
python3 scripts/test_hn_witness.py -v
~~~

The [regression tests](../scripts/test_hn_witness.py) rederive the four graphs, independently search for colourings with $k$ and $k+1$ colours, exercise both boundary estimates and reject damaged certificates. The files below include all coordinates and all edges.

| Input | Dimension | $k$ excluded | Local assignments | Gap | Graph | Box side if forced |
|---|---:|---:|---:|---:|---|---:|
| [Triangle, Gram side 2](hn-certificates/triangle.json) | 2 | 2 | 0 | $1/4$ | [4 points, 5 edges](hn-certificates/graphs/triangle.json) | 4 |
| [Tetrahedron](hn-certificates/tetrahedron.json) | 3 | 3 | 81 | $7/6$ | [4 points, 6 edges](hn-certificates/graphs/tetrahedron.json) | 8 |
| [Two planar diamonds](hn-certificates/plane.json) | 2 | 3 | 0 | $3/98$ | [7 points, 11 edges](hn-certificates/graphs/plane.json) | 10 |
| [Disjoint pairs of a six-set](hn-certificates/kneser.json) | 5 | 3 | 59049 | $3$ | [15 points, 45 edges](hn-certificates/graphs/kneser.json) | 34 |

These small examples make the output stage reproducible. The [three-dimensional six-colour tests](hadwiger-nelson-three.md) are radial inputs. Their general-purpose samplers and graph bounds are far too large for this implementation to expand.

## 1. The input

Use JSON integers for integer data, and integers or rational strings such as "2/3" for rational data. All indices start at zero.

* **dimension, colors** give $n,k\ge2$.
* **field** gives a squarefree polynomial with rational coefficients in increasing order and a rational open interval isolating exactly one root $\theta$, with non-root endpoints. For rational data one can take the polynomial $X$ and interval $(-1,1)$. A real coordinate is a rational or a list of rational coefficients in increasing powers of $\theta$.
* **basis** is the list of $r$ columns of a map $B:\mathbb Z^r\to\mathbb R^n$. The map can have a kernel. A position or step in the remaining data is an integer array of length $r$.
* **constant, unit** are $z,a$. Every entry of **tests** gives a positive site count, a constant $A_q$ and a list of triples $[i,j,S]$. Each triple contributes $S L(c_i,c_j)$ **once**, where $L(i,j)=(k1_{i=j}-1)/(k-1)$. All assignments must give a nonnegative score after including $A_q$. Check $g=a/(k-1)-z-\sum A_q>0$.
* Each atom of **sample** has positive rational weight $p_t$, a step $d_t$ with $|B d_t|=1$, and one list of site images $u_{tqi}$ per test. The weights sum to one. Joint squared distances on the images, including the origin and the step, must agree between atoms. This permits orthogonal maps including reflections. The checks use rational polynomial division and the signed remainder sequence for real roots. To test an expression for zero at the selected root one can take its gcd with the defining polynomial and count common roots in the interval. A preliminary interval filter only discards expressions proved nonzero.
* Each entry of **squares** gives a nonnegative rational weight and a list of terms $[c,u]$ specifying $\sum c X^u$. This field is unnecessary in Gram mode.

Let $X^u$ denote a lattice character at $u$. The last check is

$$
 P(X)=z+\sum_t p_t\left(a\operatorname{Re} X^{d_t}
  -\sum_{q,[i,j,S]} S\operatorname{Re} X^{u_{tqj}-u_{tqi}}\right)
 =\sum_l b_l\left|\sum_u c_{lu}X^u\right|^2 .
\tag{W1}
$$

Here $b_l$ are the square weights. The checker compares every Laurent coefficient, including entries outside the proposed support. Positivity is on the entire formal character torus. This is stronger than positivity on just those characters that respect collisions under $B$. Section 4 explains why an appropriate presentation with the stronger property always exists for the general transfer.

## 2. Direct use of the Gram matrix

For each square put its real coefficient vector at the given exponent sites and sum the weighted outer products. The resulting symmetric matrix $G$ is positive semidefinite. Gram mode in §4 supplies such a matrix directly. Start an array of unordered endpoint coefficients with $G_{uu}$ on the diagonal and $2G_{uv}$ off the diagonal.

For each atom and each local inequality find a common translate of its whole list on the support of this matrix. Add its weighted pair terms at those endpoints and include the weighted constant. The checker tries the possible targets for the first point in order and takes the first fitting translate. No success in this search is required for the box proof below.

Write $P_{uv}$ for the resulting unordered entries and $A=\sum_q A_q$. On the simplex vectors of any proper colouring the quadratic form and each local inequality are nonnegative. Their sum is bounded above by

$$
 A+\sum_{B(u-v)=0} P_{uv}
 -\frac1{k-1}\sum_{|B(u-v)|=1} P_{uv}
 +\sum_{|B(u-v)|\notin\{0,1\}}
      \max\{P_{uv},-P_{uv}/(k-1)\}.
\tag{W2}
$$

Thus a negative value already certifies the graph on the Gram support. In all four examples the nonunit, nonzero terms cancel at their individual endpoints, and (W2) equals $-g$. In general (W1) only ensures cancellation **summed over differences**. The checker recomputes (W2), without assuming that the local placements will work.

## 3. Two guaranteed box estimates

If the direct test fails, use the image of the integer box $[0,b)^r$. A proper colouring pulls back even if some positions coincide. Choose the shorter of the following two valid sides.

**Periodisation.** Extend the simplex vectors periodically. By the finite Fourier transform the average of (W1) against their squared Fourier masses is nonnegative. Each test on every translated list obeys the local inequality, even at a wrap. Only the designated unit steps cost anything. The wrap fraction is at most $\|d_t\|_1/b$ and the range of $L$ has width $k/(k-1)$. The upper bound for the average is therefore strictly negative for

$$
 b=1+\left\lfloor\frac{k\max(a,0)\sum_t p_t\|d_t\|_1}{(k-1)g}\right\rfloor .
\tag{W3}
$$

**A quadratic weight.** Put $h_i=(i+1)(b-i)$ on $0\le i<b$, zero elsewhere, $H=h^{\otimes r}/\|h^{\otimes r}\|_2$, $\lambda=H^2$ and $\rho_d=\sum_x H(x)H(x+d)$. Write $\Delta_u f(x)=f(x+u)-f(x)$. The following bounds hold with $D=5/((b+1)^2+1)$.

$$
 1-\rho_d\le D\|d\|_2^2,\qquad
 \|\Delta_{-u}\Delta_v\lambda\|_1\le8D\|u\|_1\|v\|_1 .
\tag{W4}
$$

Indeed, direct summation gives $\sum h/\sum h^2=D$. Summation by parts gives $\sum(\Delta_1 h)^2=2\sum h$ since the central second difference of $h$ is $-2$ on its support. Telescoping and taking products of one-dimensional overlaps proves the first bound. For $q=h^2/\sum h^2$, Cauchy–Schwarz gives $\|\Delta_1 q\|_1^2\le8D$. Also $\|\Delta_1^2 q\|_1\le8D$, by expanding the central second difference of $h^2$ as twice $h$ times the central second difference of $h$, plus the two squared increments. The product formula now bounds any coordinate second difference of $\lambda$ by $8D$ in sum norm. Telescope along coordinate paths.

Extend the labels arbitrarily outside the box. Apply the Fourier transform to $H$ times the simplex vectors on a finite torus large enough to avoid any overlap from wrapping at tested shifts. Its correlation at $d_t$ equals $-\rho_{d_t}/(k-1)$. To compare local tests with the other correlations, translate the list to put any one site at the origin, then apply the local inequality at both $x+u_i$ and $x-u_i$ with weights $\lambda(x)/2$. For a pair $u,v$ with $d=v-u$, symmetry of $L$ gives the exact weight discrepancy at $(y,y+d)$

$$
 \frac{\lambda(y-u)+\lambda(y+v)}2-H(y)H(y+d)
 =-\frac12\Delta_{-u}\Delta_v\lambda(y)
       +\frac12(H(y)-H(y+d))^2 .
\tag{W5}
$$

Its sum norm is at most $D(4\|u\|_1\|v\|_1+\|d\|_2^2)$. A diagonal occurrence costs zero. The two placements remove the first differences of the weights. Hence the nonnegative Fourier average would be at most $-g+DE$, where

$$
 E=\sum_t p_t\left(
 \frac{\max(a,0)}{k-1}\|d_t\|_2^2+
 \sum_{q,[i,j,S],\,i\ne j}|S|
   (\|v-u\|_2^2+4\|u\|_1\|v\|_1)\right).
\tag{W6}
$$

Choose any $b$ with $DE<g$. The code minimises the cost over a common choice of origin from each list. With no local tests it can also check the exact inequality $z-a\sum p_t\rho_{d_t}/(k-1)<0$ for small sides.

## 4. Constructing squares and a completeness bound

Write $P=\sum c_d X^d$. For an integer $b$ larger than all coordinate magnitudes on the coefficient support use the unnormalised product $V=h^{\otimes r}$ from §3 and $N_d=\sum V(u)V(u+d)$. In Gram mode the script checks the real symmetric matrix

$$
 M_{uv}=c_{v-u}/N_{v-u},\qquad u,v\in[0,b)^r
\tag{W7}
$$

by exact Schur complements. For any zero pivot the entire active row must be zero. A positive pivot allows elimination, and a negative pivot fails. For a passing matrix put $G_{uv}=V(u)M_{uv}V(v)$. Its sums along each difference give precisely $c_d$. Equivalently, rational elimination writes the positive form as a sum of rational squares with nonnegative rational weights. A failed width gives no conclusion about nonnegativity of $P$.

Suppose $P\ge\beta>0$ on the torus. Put $R=\max(1,\max_{c_d\ne0}\|d\|_2)$, $A_*=\sum|c_d|$. It suffices that

$$
 (b+1)^2>10R^2(1+A_*/\beta).
\tag{W8}
$$

Indeed $N_d/N_0=\rho_d\ge1-DR^2>1/2$ on the support. Replacing $c_d$ by $c_d/\rho_d$ changes the polynomial by at most $2DR^2 A_*<\beta$. Its Toeplitz matrix compressed to the box is $N_0 M$, hence positive semidefinite. This uses just the finite transform on a torus of side greater than $2b+2R$, so none of the tested differences aliases into a coefficient. Formula (W8) is useful even if the required matrix is far too large to store.

**From radial certificates.** Start with any rational algebraic input (1)–(3) with gap $g$. Use (7) with error at most $g/(8C)$, including the weight rounding in §3.2 of the main theorem. Increase $z$ by $g/2$. Then the new objective gap is at least $g/2$ and the lattice symbol is at least $3g/8$ by (8). Choose the independent columns $g_i/d$ of the trace construction in §6 there for the list of all rotated sites and steps. Every formal character on this basis restricts to a character of their physical group, so this lower bound holds on the whole formal torus. In (W8) one may take $R\le 2N_A L_*$ with the bounds of that section and $A_*\le |z+g/2|+C$. Write the finite set of real algebraic entries in a common power basis as explained there. This proves existence of accepted finite data with explicit bounds for every such input. The implementation verifies the supplied finite sampler. It does not search through the general rotation construction for short ones.

## 5. What the examples check

**Triangle and tetrahedron.** In the first case the three steps are the sides of a regular triangle. For the two basis characters $X,Y$ the symbol is $1/4+|1+X+Y|^2/6$. The width-two test needs a matrix of order four. In the tetrahedron example each pair of the four vertices is a designated step in one of six congruent images. The local score is the number of agreeing unordered pairs less one, nonnegative by the pigeonhole principle with three labels. The resulting symbol is $|1+X+Y+Z|^2/12$.

**Two planar diamonds.** Let $u,v=(\sqrt3/2,\pm1/2)$ respectively and let $u',v'$ be their images under the rotation with cosine $5/6$ and sine $\sqrt{11}/6$. All coordinates are written in powers of $\sqrt3+\sqrt{11}$. The bridge $u+v-u'-v'$ is unit. Each of $u,v,u-v$ and the three primed steps has weight $8/49$, with $1/49$ on the bridge. Put $T=1+X^u+X^v$, $p=X^{u+v}$, with the same notation primed. For

$$
 (A_1,A_2,A_3,A_4)=(T,-p\overline T,-T',p'\overline{T'})
$$

the sum is $p'-p$, and $\sum_{i<j}|A_i-A_j|^2=4\sum|A_i|^2-|p'-p|^2=98P$. The six squares give the seven sites of the spindle directly.

**A labelled test that cannot be replaced by the edge inner products alone.** For the 15 two-element subsets of a six-set take the points $x_{ij}=(e_i+e_j)/2$ in six dimensions. Disjoint pairs have distance one and intersecting pairs have distance $1/\sqrt2$. Translate by $-e_6$ and represent $(e_i-e_6)/2$ by $e_i/2+(\sqrt6-1)\mathbf1/10$ for $1\le i\le5$. Both bases have Gram matrix $(I+\mathbf1\mathbf1^t)/4$, yielding the supplied five-dimensional coordinates.

On the ten pairs in a fixed five-set let $I$ count equal-colour intersecting pairs of sites and $D$ equal-colour disjoint ones. The score $12-I+2D$ is nonnegative on the $3^{10}$ assignments. This is checked exhaustively. It can also be seen directly. A class of $m$ edges of the complete graph on five vertices contributes $\binom m2-3D_{\rm class}$ to $I-2D$. A class of four pairwise intersecting edges has to be a star. For $m=5$ at least two pairs are disjoint, since deleting a member of the only disjoint pair would give a full star and putting it back would create two such pairs. For $m\ge6$ at least $15-3(10-m)$ pairs are disjoint by deletion from the three-regular disjointness graph. These bounds for $m=0,\dots,10$ give at most $0,0,1,3,6,4,6,3,1,0,0$ respectively. For three sizes totalling ten only $4,4,2$ could exceed 12, and two full stars share an edge.

The simplex coefficients are $4/3$ on disjoint pairs and $-2/3$ on intersecting ones. Take the 90 atoms obtained by choosing a disjoint pair of sites and one additional ground element to complete the five-set. Use the pair as the unit step. After undoing the translations this averages the six five-set tests equally. The net coefficients per disjoint and intersecting pair are $4/9$ and $-1/3$ respectively. With $z=5/2$ and $a=35$ the symbol is

$$
 P=5/2+\frac13\sum_{u<v}\operatorname{Re}X^{x_v-x_u}
    =\frac16\left|\sum_u X^{x_u}\right|^2 ,
$$

where exponents are understood in the given translated lattice coordinates. Every nonunit, nonzero pair cancels in (W2). The unit vectors $(\sqrt3/2)(e_i+e_j-\mathbf1/3)$ in six dimensions have inner product $-1/2$ on every edge. Thus positivity of a Gram matrix together with the prescribed edge inner products and unit diagonals would admit a solution on this very support. The full assignment inequalities exclude it.

## 6. Output conventions and limits

The compact output gives the same field, the basis and either a support list or a side $b$. For a box use all $b^r$ integer words before identifying equal images. The graph output lists each distinct vertex once as arrays of rational coefficients in the selected root, and all edges as pairs of zero-based indices. It can include additional unit pairs beyond the sampled ones.

Use the option **--mode endpoints** to require direct placement, or **--mode box** to force the guaranteed bound. The default tries direct placement first. **--gram-side** requests (W7) in place of the supplied squares. The default Gram order limit is 500. The graph expansion limits are 30000 formal vertices, 500000 differences and 300000 edges. The command's help lists overrides. These limits do not apply to the mathematical theorem. Local verification is exponential in the number of sites. A resource limit, failed placement or failed Gram test at one width is not evidence that a colouring exists.
