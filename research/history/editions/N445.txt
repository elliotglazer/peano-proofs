# Two tests on the unit sphere for the three-dimensional nine-colour problem

**Research draft.** These are quantitative versions of two spherical inputs of [Pelleriti, *The unit-distance graph of Euclidean three-space requires at least nine colors*, Theorems 10 and 26](https://lemmata.iol.berlin/three-space-nine). Both inputs admit tests by bounded finite tables. For the first test we give a bound by a fixed-depth recurrence. For the second we give one search over table depths with a rigorous stopping certificate. Its termination argument uses the qualitative rainbow-circle theorem. In particular the second argument alone does not bound the first successful depth by a primitive recursive formula. The [pencil and annulus proof](hadwiger-nelson-pencils.md) gives a direct bound for the same energy by a different argument. That proof uses only (Q3)–(Q6) here for the latitude calculations.

## 1. A monochromatic triangle with an explicit probability

Write $\sigma$ for probability area on $S^2$, and $T$ for averaging on the circle $N(x)$ of unit neighbours of $x$. Use the notation and definitions (S1)–(S11) of the [four-colour estimate](hadwiger-nelson-sphere.md). Take a uniformly rotated unit equilateral triangle inscribed in $S^2$. One starting triple is given by the three permutations of $(0,1,1)/\sqrt2$.

For two colours, let $D(f)$ be the probability of a monochromatic triangle. If $f$ is a pair of nonnegative functions summing to one, draw the labels independently conditional on the three sites, using the indicated probabilities. Then

$$
 D(f)=\frac{3\mathcal C(f)-1}{2},\qquad
 \mathcal C(f)=\sum_{i=1}^2 \langle f_i,Tf_i\rangle .
\tag{Q1}
$$

Indeed the three pairs have uniform chord marginals and there are either three or one agreeing pairs. In particular (S4) implies $D(P_l f)\le D(f)+48H_l^{1/8}$.

Compute the tree (S7)–(S11) with no changes through (S9). At the leaves replace (S10) and the recorded value by

$$
 H_l\le2^{-8},\qquad 48 H_l^{1/8}\le2^{-42}s_4^3,\qquad
 \eta_\triangle=\min_{\text{leaves}}2^{-42}s_4^3 .
\tag{Q2}
$$

At each leaf use the least even $l>j_4$ meeting the two inequalities. This again uses fixed-depth primitive recursion.

**Claim.** For every measurable two-colouring, $D(f)>\eta_\triangle$. In particular, a measurable map to the seven vertices of $K_2\vee C_5$ sends a random unit chord to a nonedge with probability greater than $\eta_\triangle/3$. Equal images count as a nonedge.

Suppose $D(f)\le\eta_\triangle$. One can follow §3 of the four-colour estimate, padding with two identically zero functions if desired. Along the selected branch use the common threshold in $[1/8,1/4]$. A chosen label always has terminal probability at least $1/8$. Thus the terminal hard field $c$ satisfies

$$
 D(c)\le 8^3D(P_l f)
 \le 8^3(\eta_\triangle+48H_l^{1/8})\le 2^{-30}s_4^3.
$$

All four exceptional sets $E_i$, their area bounds $e_i$ and very pure labels at all intermediate scales are as in that proof.

Recall $a=2^{-14}$, $b=2^{-20}$, and that a pure label at scale $s$ has local rotation probability at least $1-a$, a very pure one at least $1-b$. By (S5), in every given unit triangle at each $s\ge s_4$ used here the probability of a monochromatic outcome under a common local rotation is at most $2^{-30}s_4^3/m_s\le b$.

Fix any $x$. On $N(x)$ take $y$ passing the first two exceptional-set tests of §2 of the four-colour estimate. If $y$ were impure at a dyadic $s$ from $s_2$ to $s_4$, both labels there would have local probability greater than $a$. Any adjacent pair of points on $N(y)$ outside $E_2$ having the same actual label would give, with $y$, a monochromatic triangle with local probability greater than $a-2b>b$. Hence actual labels must alternate along such pairs. Use the odd return for $s_1$ with all points outside $E_2$ and endpoints outside $E_1$. The endpoints are within $s_1/2$ and very pure at $s_1$, so they have equal labels, a contradiction. The same proof with rows 3 and 4 gives purity at $s_4$.

On $N(x)$ now use the odd return for $s_2$ with all points passing the second pair of tests and both endpoints passing the first pair. These choices use exactly the bounds following (S7), which depend only on the exceptional areas and (S2). If both labels at $x$ had local probability at least $3a$ at $s_4$, equal pure labels at two adjacent chain points would give a monochromatic triangle with local probability at least $3a-2a>b$. Thus the pure labels at $s_4$ alternate. The endpoints have equal labels by closeness at $s_2$ and nesting down to $s_4$, a contradiction. Every $x$ therefore has a label of local probability greater than $1-3a$ at $s_4$. The label is constant by the comparison at distance $s_4/2$ after (S6) and subdivision of great-circle arcs. On any unit triangle the probability of three such labels is greater than $1-9a>b$, which is impossible.

For the graph assertion group the seven labels by the two parts of the join. Each part is triangle-free. On every triangle monochromatic for this binary grouping some pair maps to a nonedge. The union bound gives the claim.

## 2. A test for an almost missing colour on almost every circle

For $0\le t\le1$ and $n\in S^2$ let $B f(n,t)$ average $f$ on $n\cdot x=t$ with uniform longitude. At $t=1$ put $B f(n,1)=f(n)$. For five nonnegative functions of sum one define

$$
 M(f)=\int_{S^2}\int_0^1 \min_i B f_i(n,t)\,2t\,dt\,d\sigma(n),
 \qquad E(f)=\mathcal C(f)+M(f).
\tag{Q3}
$$

Here the sum in $\mathcal C$ runs over five labels. For independent uniform $u,v\in S^2$ the vector $u+v$ has the law of $2tn$ with the axis and height distribution in (Q3). Indeed $|u+v|^2$ is uniform on $[0,4]$ since $u\cdot v$ is uniform on $[-1,1]$. Conditional on $u+v=2tn$, $u$ is uniform on that circle by the remaining rotational symmetry. Thus if $f$ is the indicator vector of a colouring $A$ and $c$ is any measurable choice from five labels on the ball of radius two, then

$$
 M(f)\le\Pr\{A(u)=c(u+v)\}.
\tag{Q4}
$$

Taking the least minimising label gives equality up to the irrelevant centre of the ball.

### 2.1. A modulus for all latitudes at once

For an unweighted uniform height use either $0\le t\le1$ or $-1\le t\le1$ with the corresponding probability law, since changing $(n,t)$ to $(-n,-t)$ gives the same circle. With this convention

$$
 \|Bh\|_2^2=\iint\frac{\overline{h(x)}h(y)}{|x-y|}\,d\sigma(x)\,d\sigma(y).
\tag{Q5}
$$

To verify it, fix $n$ and average over independent $x,y$ subject to $|n\cdot(x-y)|\le s$, dividing the unconditioned indicator integral by $s$, for $0<s<1$. Integrate first in the two heights, each of density $1/2$. The resulting expression tends to the mean squared latitude average. This is immediate for continuous functions by averaging the second height on an interval of length $2s$, with at most $2s$ total endpoint width. Integrating first in $n$ gives the kernel $\min(1/s,1/|x-y|)$ by the uniform height law. The singularity costs at most $s/2$ in integral for functions bounded by one since $|x-y|$ at fixed $x$ has density $r/2$ on $[0,2]$. The identity passes to $L^2$ by density, since $B$ is a contraction by averaging, and the absolute kernel has row and column integrals one. Alternatively, for indicators of cells the exceptional height pairs lie near finitely many boundaries and the same calculation follows by continuous approximation.

Suppose $|h|\le1$ and the mean of $h$ is zero on each cell of chord diameter at most $H\le2^{-8}$. At fixed $x$ the cells meeting $|x-y|\le H^{1/3}$ have absolute kernel integral at most $(H^{1/3}+H)/2$. On every remaining cell the oscillation of the kernel is at most $H/H^{2/3}$. Subtract one constant per cell and apply (Q5). Passing to $2t\,dt$ costs a factor at most two in the squared norm. It follows that

$$
 \|B h\|_{L^2(d\sigma\,2t\,dt)}\le 2H^{1/6},\qquad
 |E(f)-E(P_l f)|\le 40H_l^{1/8}.
\tag{Q6}
$$

In the second inequality the minimum costs at most the sum of five $L^1$ errors. For the chord part expand each difference of two correlations and use (S3), giving $30H_l^{1/8}$ for five coordinates. The estimates are uniform in the original colouring.

### 2.2. The stopping certificate

For $j=1,2,\ldots$ put $l=16j+32$, so $H_l=12\cdot2^{-l/2}$ and $H_l^{1/8}\le2^{-j-1}$. For every assignment of five labels to the $4^l$ dyadic cells of the spherical note compute a rational lower bound on $E$ with error at most $2^{-j}$. Stop at the first $j$ at which **all** these lower bounds exceed $2^{11-j}$.

If this test passes, every measurable colour field, including a soft one, satisfies

$$
 E(f)>32\cdot 2^{-j}.
\tag{Q7}
$$

Indeed replace $f$ by $P_l f$ and choose a largest coordinate on each cell, breaking ties by index, to obtain the hard table $A$. The indicator of each selected label is bounded pointwise by five times its projected fraction. Consequently $\mathcal C(A)\le25\mathcal C(P_l f)$ and $M(A)\le5M(P_l f)$, and

$$
 2^{11-j}<E(A)\le25(E(f)+20\cdot 2^{-j})
$$

by (Q6). This proves (Q7). In particular the chord conflict and the upper bound in (Q4) cannot both be at most $16\cdot2^{-j}$.

Here are details for the numerical test. The chord term is an integral of a cell equality test over rotations. For (Q3), use equal dyadic bins of $t$ with weights given by the exact integrals of $2t$. Use the dyadic axis cells for $n$ and dyadic intervals of longitude for the sample on the latitude. Evaluate each marked point using a rotation taking the north pole to $n$, for example a reflection and a sign change. For a whole box of parameters bound each colour indicator between zero and one if membership is undecided, or use the exact constant if decided. First average the bounds in longitude, then take minima, then average in axis and height. The difference of the resulting upper and lower bounds is at most five times the total mass of undecided boxes. The chart singularity at the pole and cell boundaries have zero volume. In fact a uniform sampled point on the latitude has uniform surface law after averaging in the axis, so a neighbourhood of thickness $r$ of the boundaries costs at most $4(2^l+1)r$. For a prescribed accuracy first exclude a small cap at the singularity. Uniform continuity of the frame formula with an explicit lower bound on its denominator, and $|\sqrt a-\sqrt b|\le\sqrt{|a-b|}$ on nonnegative reals, then give a mesh for any desired position error. The same argument works for the chord calculation since both endpoints are uniform. Dyadic-angle trigonometric functions at grid vertices use square roots. Thus the test at any specified $j$ is a finite arithmetic computation with controlled errors.

### 2.3. Why the search stops, using the qualitative theorem

If the search never stops, select one table at each $j$ with $E\le(2^{11}+1)2^{-j}$. Along a single subsequence the five cell fractions converge on every dyadic level, by diagonal extraction on countably many bounded coordinates. The limiting tables $f^l$ are compatible under averaging. Their energies $\sum_i\|f_i^l\|_2^2$ are nondecreasing and bounded by one. By the orthogonal difference identity of §3 of the spherical note they are Cauchy in $L^2$ as tables of functions. Let $f$ be the limit, a probability vector almost everywhere with $P_l f=f^l$. This argument needs just one diagonal extraction. In the arithmetic coding one can repeatedly subdivide finitely many bounded coordinates by dyadic boxes, keeping the first extension visited infinitely often. Infinite visitation is a single arithmetical predicate on all finite boxes and indices. The Cauchy modulus of a bounded increasing real sequence likewise uses arithmetical comprehension.

For fixed $l$, $E$ on level-$l$ tables is continuous in the entries by the probability formulas. By (Q6) and the subsequence it follows that $E(f^l)\le40H_l^{1/8}$ for all sufficiently large $l$. Apply (Q6) again to obtain $E(f)=0$. Rounding to the largest label now gives a Borel partition $A$ with $\mathcal C(A)=M(A)=0$.

For completeness, one must pass from the averaged tests to **all** chords and circles before using the qualitative theorem. Let $p_i^s$ be the rotation probabilities of $A$ as in (S5). For every unit chord $xy$, (S6) gives $p_i^s(x)+p_i^s(y)\le1$. For any ordered five marked points $x_i$ on any one circle,

$$
 \sum_{i=1}^5 p_i^s(x_i)\le4 .
\tag{Q8}
$$

Indeed for almost every $t$, almost every latitude of that height omits at least one label in arclength. Give the marked points any five prescribed longitudes. Under a common Haar rotation the axis is uniform and the residual roll is uniform, so the missing label has zero probability at its prescribed point. Thus the five prescriptions cannot all hold, also after conditioning the rotation on $\mathcal D_s$. For each fixed $s$, the functions $p_i^s$ are continuous in the point. Right translation of $\mathcal D_s$ by a rotation tending to the identity changes it by volume tending to zero, as its boundary has Haar measure zero. Keep the axis and longitudes fixed and approximate an arbitrary height by good heights. This proves (Q8) also for great circles and the degenerate endpoint.

The local rotation averages converge to the indicators in $L^1$ as $s\to0$, first for continuous functions by uniform continuity and then by contraction and density. Choose a common subsequence with summable errors. Retain in each Borel class the points where its own probabilities tend to one along this subsequence. These disjoint Borel cores cover almost all the sphere. The chord inequalities give literal independence, and (Q8) rules out a rainbow circle through the cores. This contradicts [Pelleriti, Theorem 26](https://lemmata.iol.berlin/three-space-nine).

The last use of the qualitative theorem is separate from verification of an accepted stopping certificate. The arithmetic statement (Q7) uses only the finite test and the explicit moduli above.
