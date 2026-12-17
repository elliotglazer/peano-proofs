# Filling planar holes with five colours

**Research draft.** We give a quantitative version of the annulus argument of Benjamin Przybocki, *A finite construction of a six-chromatic unit-distance graph* (November 2026), §4 and Appendix C, pp. 7–8 and 91–105. This version uses a single hard field. A direct choice of vertex labels suffices to approximate its map. We give an independent placement of the spindle for the triangle test, count sign changes for the four-cycle test, and use disk translations for the pentagon. The resulting constants also work in place of the strip allowances on p. 114.

## 1. A filling lemma

Write $Q^{+s}$ for a closed axis-parallel square $Q$ enlarged by $s$ on every side. Let $c$ be a five-colouring on $Q^{+4}$, proper on unit pairs outside a set $N$ of ordinary area at most $B$. We use planar area for the exceptional sets. No measurability of the individual colour classes is required. In the arithmetic application we use the explicit area bounds described in §8.

There are finitely many closed axis-parallel squares called holes. We allow arbitrary overlaps. There are $m$ ordered families, each containing at most $M_j\ge1$ squares of half-side at most $a_j$. There is also a family of variance squares of total half-side at most $R_v$, with no limit on its finite count. Choose budgets $R_j>0$ and let

$$
 \Gamma=2^{336},\qquad
 \rho_j=\frac{R_j}{M_j(8\Gamma)^{M_j}},\qquad
 0<a_j<\rho_j/16 .
 \tag{I1}
$$

For a supplied $s>0$, require

$$
 \begin{aligned}
 &R_v<s/8,\qquad R_v+\sum_{j=1}^m R_j<1/32,\\
 &R_v+\sum_{k>j} R_k<\min(a_j,2^{-1410}\rho_j^4),\qquad
 B<2^{-1410}\rho_j^4\qquad (1\le j\le m).
 \end{aligned}
 \tag{I2}
$$

In particular the count of a family is needed before fixing its own half-side bound, but later counts can be chosen afterwards.

Set $U$ equal to $Q^{+1}$ minus the union of the **open interiors** of the initial holes. Suppose $q$ is a continuous probability vector on $U$ with a given uniform modulus. Assume the following properties.

* Each $y\in U$ has a forest $F_y$ on the five colours. For every $x\in U$ with $|x-y|\le s$, the positive coordinates of $q(x)$ form a clique in $F_y$.
* For $x\in U$ and $z\in Q^{+4}\setminus N$ with $|x-z|=1$, one has $q_{c(z)}(x)=0$.

**Conclusion.** There is a finite piecewise linear map $g$ on $Q$ into $K_5$, the vertices and edges of the probability simplex. There is a set $N'$ containing $N$ such that

$$
 \begin{aligned}
 |N'|&\le B+20\Big(R_v+\sum_jR_j\Big),\\
 g_i(x)>0,\quad |x-z|=1,\quad z\in Q^{+4}\setminus N'
 &\quad\Longrightarrow\quad c(z)\ne i.
 \end{aligned}
 \tag{I3}
$$

Properness still holds outside $N'$. In particular this controls the two labels at every point of every edge-midpoint fibre. In the [planar application](hadwiger-nelson-plane.md) the lemma uses $m=2$ and $s=r/4$.

We prove the following geometric claim first. Place an origin in the plane and suppose $0<\rho\le1/16$. For a simple cycle on three, four or five labels, let each cycle edge have its own continuous path. Each path starts within $\rho/\Gamma$ of the origin and reaches distance at least $\rho$. Suppose on the disk of radius three there is a five-colouring proper on unit pairs off a common exceptional set of area at most

$$
 B_* = 2^{-1400}\rho^4 .
 \tag{I4}
$$

At every nonexceptional point joined by a unit segment to a path, both labels of its edge must be excluded. **This configuration is impossible.** Only polygonal paths will be used.

## 2. Two bands on an arc

Use $e_\theta=(\cos\theta,\sin\theta)$, $\kappa=\pi/3$ and the following widths, measured in radians for angles.

$$
 \begin{aligned}
 \gamma&=2^{-160},\qquad \eta=\gamma/2,\qquad
 t=\min(\rho/2,\eta/8),\\
 \delta&=t\eta/16,\qquad b=2^{-18}\delta^2,\qquad A=\pi b^2 .
 \end{aligned}
 \tag{I5}
$$

Since $t\ge 2\eta\rho$, we have

$$
 2^{-325}\rho\le\delta\le 2^{-329},\qquad
 \rho/\Gamma<\delta/2,\qquad 1000 B_*<A .
 \tag{I6}
$$

On each path choose a point $tv_i$ with $|v_i|=1$, indexing the paths by their edges. At angles at least $2\gamma$ from all the lines perpendicular to the $v_i$, the signs of $e_\theta\cdot v_i$ have absolute margins at least $\eta$. Consider the outer and inner radial bands

$$
 [1+\delta,1+2\delta],\qquad [1-2\delta,1-\delta].
$$

At a good point (one outside the exceptional set), each positive sign deletes the two incident labels from the outer band. Each negative sign deletes them from the inner band. Indeed at $z=r e_\theta$ on the outer band the start of the path has distance greater than one from $z$, while for the positive sign

$$
 |z-tv_i|^2=r^2+t^2-2rt(e_\theta\cdot v_i)<1
$$

by $t\le\eta/8$ and $16\delta=t\eta$. For the inner band and negative sign these inequalities reverse. An exact crossing follows on the path.

Reduce the perpendicular directions modulo $\kappa$, keeping one residue per line with multiplicities. On this circle group consecutive residues across gaps of length at most $8\gamma$. Extend each resulting cluster by $2\gamma$ at either end and mark the resulting closed interval, periodically on the real line. There is room to cut at a gap larger than $8\gamma$. With $d\le5$ residues the total marked length per period is at most $(8d-4)\gamma$. The remaining gaps have length greater than $4\gamma$. For every such gap $I$, all six intervals $I+j\kappa$ ($j$ modulo six) have constant signs with the required margins. Call these the six positions. At a fixed position, the two bands may have different lists of allowable labels.

### 2.1. Passing a label between positions

By a disk on a band we mean the disk of radius $b$ centred at the band's middle radius and the specified angle. We use only angles at distance at least $40\delta$ from the ends of the given interval, so the disk is in the band. It represents $i$ with error $u$ if outside a measurable subset of area at most $u$ all its points are good and of colour $i$. We use the same convention of measurable upper bounds for areas occupied by a label. A singleton list gives this property with error $B_*$.

For any radii $r,s$ in the bands the angular displacement for a unit edge is either sign of

$$
 \Theta(r,s)=\arccos\frac{r^2+s^2-1}{2rs},\qquad
 |\Theta(r,s)-\kappa|\le20\delta .
 \tag{I7}
$$

Subtracting $1/2$ inside the arccosine gives numerator at most $4\delta+12\delta^2$ in absolute value over $2rs$, and the derivative of arccosine here is bounded by two.

Suppose a band represents $i$ with error $u$ throughout an interval after trimming $d_0\ge40\delta$ at either end. At the adjacent position, take a disk in either band with trim $d_0+20\delta$. Its centre has an exact unit neighbour at the source middle radius, still in the source trim by (I7). Translating by this unit vector sends every good $i$ in the target disk to an exception in the source disk. Thus the good $i$-area in the target disk is at most $u$. In particular, if the target list is $\{i,k\}$ it represents $k$ with error at most $u+B_*$. Two adjacent bands cannot both represent $i$ with errors summing to less than $A$, provided the trims leave room for (I7), as they do near the middle of every gap for trims up to $100\delta$.

### 2.2. Two equal binary lists

Suppose bands at adjacent positions have the same two-element list $\{X,Y\}$ throughout an interval of length at least $\gamma$. Then each band represents a fixed member with error $25B_*$ at every middle-radius disk after trimming $40\delta$. The two choices are opposite.

To see this, take such a centre $q_0$ on one band, of radius $r$, and its unit neighbours $q_0+u_1,q_0+u_2$ in the other, at offsets $5\delta/4,7\delta/4$ on its specified side of radius one. By (I7) both neighbours have angular margins at least $20\delta$ and radial margins at least $\delta/4$. For the branch with positive angular displacement, the angles $\psi_j$ from the radial direction of $q_0$ to $u_j$ are in $(\pi/2,5\pi/6)$, since $\cos\psi_j=(|q_0+u_j|^2-r^2-1)/(2r)$ and the sine is positive. Their cosines differ by at least $\delta/6$. Thus $|\det(u_1,u_2)|\ge\delta/16$. The other branch follows by reflection.

Write $J$ for rotation through $\pi/2$. For $q,q+h$ in the disk $D$ about $q_0$, write $h=t_1Ju_1+t_2Ju_2$. We have $|t_j|\le32b/\delta$. From $q$ take a two-edge walk with displacement $t_1Ju_1$, then one with displacement $t_2Ju_2$. For displacement $t_jJu_j$ the intermediate point relative to its start is

$$
 (t_j/2)Ju_j+\sqrt{1-t_j^2/4}\,u_j .
$$

All edges have length one. The even points are within $\delta/100$ of $q_0$ and each odd point within $\delta/100$ of its chosen anchor. These bounds follow from $32b/\delta=2^{-13}\delta$ and give the asserted band memberships.

For fixed $h$, each intermediate point is a fixed translate of $q$. Thus the starts for which some intermediate point is exceptional have area at most $3B_*$. Integrating in $h$ over $|h|\le2b$ gives

$$
 \left|\{(q,q')\in D^2:\text{some intermediate point is exceptional}\}\right|
 \le12 B_* A .
 \tag{I8}
$$

There is a good start $q$ for which the exceptional intermediate points cost at most $24B_*$ in endpoint area, since the available starts have area at least $A-B_*>A/2$. Every remaining good endpoint $q'$ has the colour of $q$, by four proper binary edges. Adding the original endpoint exceptions proves the disk estimate. Centres at distance at most $b$ have overlap of area at least $A/4>50B_*$. A finite chain along the middle radius makes the choice constant. The argument applies on either band, and (I7) near the interval midpoint forces their choices to differ.

### 2.3. Unit neighbours of a small test graph

Keep the following constants for all tests.

$$
 w=2^{-18},\qquad H=2^{-25},\qquad \zeta=2^{-64},\qquad
 q_0=2^{-60},\qquad C=2^{127}.
 \tag{I9}
$$

Suppose $z=e+f$ for unit vectors $e,f$ and $q_0\le|z|\le2-q_0$. Moving the radius of $e$ to a middle radius $r$ while keeping it a unit neighbour of $z$ changes its angle by at most $C|r-1|<\gamma/4$. Indeed the cosine of its angle relative to $z$ becomes

$$
 \frac{|z|^2+r^2-1}{2|z|r}.
$$

At $r=1$ this is $|z|/2$. The derivative has modulus at most $5/q_0$ on $|r-1|\le2\delta$, so the cosine remains at least $q_0/4$ from either endpoint of $[-1,1]$. Differentiation gives the stated angle bound.

Consequently, suppose a summand angle lies at least $\gamma$ inside a gap and a label is represented on a band there after trimming $100\delta$, with error at most $30B_*$. An exact unit neighbour of $z$ then has a disk representing that label. Translate the entire finite test graph and all such neighbours by one vector of length at most $b$. For $v$ targets and $l$ chosen neighbours, at most

$$
 (v+30l)B_*
 \tag{I10}
$$

of the translation area is lost to target exceptions or neighbour errors. When $v+30l\le1000$ a translation remains by (I6). Each target must then avoid all its specified labels and the targets obey every unit edge. All points tested are within the radius-three disk.

## 3. The triangle

The two majority signs at any position delete all three triangle labels from one band. Its list consists of the two outside labels. By §2.2 the six selected bands on a gap represent those labels alternately. The initial choice flips when the gap is translated by $\kappa$.

This choice cannot change across a cluster containing just one residue $\beta$. Indeed on the interval $[\beta-3\gamma,\beta+3\gamma]$ only the corresponding two antipodal positions can lose a sign margin. Two consecutive unaffected positions have fixed signs and fixed selected bands throughout that interval. Apply §2.2 to them across the interval. The overlap with each adjacent gap is at least $\gamma$ before trimming, so the represented labels there agree on both sides of the mark. Alternation determines the full six choices.

Thus at least one cluster contains two or more residues. With three residues there is just one such cluster per period. Choose $\theta_*$ in its marked interval. Off the marks and the trims, the choices between $\theta_*+j\kappa$ and $\theta_*+(j+1)\kappa$ are constant in each such sector and alternate with $j$.

### 3.1. A spindle placed across the sectors

In complex notation put

$$
 p_\pm=(\sqrt{11}\pm i)/2,\qquad
 L=\{0,p_+,p_-\}
 \ \cup\ \{p/2\pm ip/(2\sqrt3):p=p_+,p_-\}.
$$

For each tip $p$ the two further points are one apart and at unit distance from both $0$ and $p$. Three colours would force each tip to agree with $0$, but the tips are one apart. Use the following rigid placement for $v\in L$.

$$
 z=-5/4+i/6+(4+3i)v/5,\qquad d=|z|^2 .
$$

It satisfies the strict inequalities

$$
 1/16<d<3,\qquad
 (1-d/4)(d-1)^2-\frac{(\operatorname{Im}(z^3))^2}{d^3}>1/256 .
 \tag{I11}
$$

For instance, substitute $z=x+iy$ and $\operatorname{Im}(z^3)=y(3x^2-y^2)$, bounding $\sqrt3,\sqrt{11}$ by successive multiples of $10^{-12}$ via integer square roots. The seven resulting lower bounds for the second expression exceed $8/1000$. The accompanying script performs these rational interval checks.

Write $\phi=\arg z$ and $a=\arccos(\sqrt d/2)$. The two unit summands of $z$ have angles $\phi\pm a$. The product of the sines of their tripled angles is

$$
 \sin^2(3\phi)-\sin^2(3a)
 =\frac{(\operatorname{Im}(z^3))^2}{d^3}-(1-d/4)(d-1)^2 .
$$

Thus the two directions belong to opposite parities of the sectors with boundaries $j\kappa$. Each is at distance greater than $1/768$ from the boundaries. Rotate the placement by $\theta_*+\beta$, with $|\beta|<2^{-12}$, preserving the respective sector parities. For each of the fourteen directions, avoiding the marks and a further $\gamma$ at each end costs at most $26\gamma$ in possible shifts. Indeed the shift interval is shorter than a period, which has at most $20\gamma$ in marks and at most three marks. There is a $\beta$ avoiding all these sets since $14\cdot26\gamma<2^{-11}$.

Now (I10) with $v=7,l=14$ excludes both outside labels at every vertex. The resulting three-colouring contradicts the spindle. This finishes the triangle case.

## 4. The four-cycle

Index the cycle by $0,1,2,3$, in order. Write $X$ for the remaining label and $U=\{0,2\}$, $V=\{1,3\}$ for the diagonals. Representation of a diagonal means representation of both its labels, possibly on different bands. Here and below in this section use error at most $30B_*$ and trim $100\delta$ unless specified otherwise.

### 4.1. Six positions on a gap

Call a position split if the signs have two consecutive positives and two consecutive negatives. Its lists are $\{X,i\}$ and $\{X,i+2\}$ for one diagonal. The antipodal position has the same diagonal with the lists exchanged. At a nonsplit position at least one list is the singleton $X$, since three edges or two opposite edges cover the whole cycle.

When adjacent positions split with the same diagonal, match the bands with identical binary lists. On each matching pair §2.2 makes the choices opposite. If both positions had any band choosing $X$, §2.1 would contradict this. Thus one position chooses $X$ on both bands and the other represents its diagonal. A position with a singleton or such a binary choice of $X$ forces a neighbouring split position to represent its diagonal by §2.1, with error at most $26B_*$. Here the forcing $X$ is already known with trim $40\delta$. No two adjacent positions can represent the same diagonal.

It follows that on every gap the six positions have one of the following descriptions.

* A permutation of $X,U,V$ repeated twice.
* All positions split. For one parity all three positions of that parity represent their diagonals. If all six diagonal types are equal to $D$, the choices alternate between $D$ and $X$.

Indeed a nonsplit position and its antipode force their four neighbours to split and represent their diagonals, which differ at adjacent positions. This gives the first description. When all positions split, the diagonal types repeat after three steps. If constant, the binary pairs give alternation. Otherwise the two equal consecutive types occur in two antipodal adjacent pairs. Each pair has one $X$-choice. If these two choices have opposite parity they are antipodal and give the permutation description. If they have the same parity the three positions of the opposite parity are all adjacent to one of them and give the second description. This rule uses the unique binary disk choices, so shifting by $\kappa$ shifts the description by one place. In the second description it reverses the selected parity.

### 4.2. A diagonal without a long gap

Suppose one diagonal is never specified on a gap of length at least $w$, and call the other $D$. Discard shorter gaps. Every remaining gap has full alternation between $D$ and $X$, since a permutation uses both diagonals and a parity selection visits each position modulo three. Trim the gaps by $\gamma$ at both ends. The lost length per period is at most $4w+36\gamma$.

Extend the resulting binary assignments to a function $s$ on angles, interchanging the two values under shifts of $\kappa$. Use a fixed value on the removed parts of one base period and extend by that interchange. With at most four retained intervals per period there are at most $6(8+1)<60$ jumps. Take the angle $\lambda\in(0,\pi)$ defined by $e^{i\lambda}=(5+i\sqrt{11})/6$. We have

$$
 \operatorname{dist}(1459\lambda,2\pi\mathbb Z)<1/256 .
 \tag{I12}
$$

Indeed start at $(a,b')=(1,0)$, apply $(a,b')\mapsto(5a-11b',a+5b')$ 1459 times, and check $2^{18}a>(2^{18}-1)6^{1459}$. This suffices by $\cos(1/256)<1-2^{-18}$.

By (I12) the normalized angular measure where $s(\theta)=s(\theta+1459\lambda)$ is at least $1-60/(256\cdot2\pi)$. As 1459 is odd, at least one step of $\lambda$ on any such orbit segment preserves the value. The union bound gives

$$
 \Pr\{s(\theta)=s(\theta+\lambda)\}
 \ \ge\ \frac{1-60/(256\cdot2\pi)}{1459}
 \ >\ 2^{-11}\ >\ \frac{2(4w+36\gamma)}{\kappa} .
$$

Choose such a pair with both angles retained. The points

$$
 z_j=e_{\theta+2j\kappa}+e_{\theta+\lambda+\pi+2j\kappa}
 \qquad (j=0,1,2)
 \tag{I13}
$$

have radius $1/\sqrt3$ and form a unit equilateral triangle. The summands at each vertex represent $X$ and $D$ in some order. Apply (I10) with $v=3,l=9$. Only two labels remain for the triangle, a contradiction.

### 4.3. Two long reference intervals

Now each diagonal has a representing interval of length at least $w$ before trimming, in some position. Consider any two unit directions $e,f$ representing the same diagonal, at least $\gamma$ inside their respective gaps. Their angular separation cannot be within $\zeta$ of $\kappa$ or $-\kappa$ modulo $2\pi$.

In fact under this supposition $W=e-f$ satisfies $\big||W|-1\big|\le\zeta$. In the middle half of the other diagonal's reference interval take a unit vector $a_0$ at angular distance at least $H$ from either direction parallel to each of $W,e,f$. The excluded arcs cost at most $12H<w/2$. There is a unit vector $a_1$ within angle $H/128$ of $a_0$ such that

$$
 |W+a_0-a_1|=1 .
$$

For $a_1=e^{iu}a_0$ use the squared equation minus one. Its value at zero has magnitude at most $3\zeta$, its derivative there has modulus $2|W\cdot Ja_0|\ge H$, and its second derivative has modulus at most $2|W+a_0|\le5$. Thus on $|u|\le H/128$ the slope retains magnitude $H/2$ or more, and $H^2/256>3\zeta$ proves the assertion.

Both $z_1=e+a_0$ and $z_2=f+a_1$ satisfy $q_0\le|z_j|\le 2-q_0$, since the summand directions stay at least $H/2$ from parallelism in either direction. Their radii lie between $2\sin(H/4)$ and $2\cos(H/4)$. Every summand is at least $\gamma$ inside its gap. The two vertices are a unit apart. By (I10) with $v=2,l=8$ both must have colour $X$, a contradiction.

### 4.4. Counting flips

For base angles in the gaps trimmed by $\gamma$, the preceding separation forbids the same diagonal at neighbouring positions of two descriptions whenever the base angles differ by less than $\zeta$. A permutation description then forces exactly itself. Indeed each of its two $X$-positions has neighbours of both diagonal types. The other description cannot put a diagonal there. This excludes a parity selection, which would have to visit one of these antipodal positions. Another permutation has both $X$-positions fixed and the two remaining types fixed by the neighbouring restrictions.

Two parity selections this close must also agree in parity. If they differed, their selected positions would alternate around the six indices. Neighbouring restrictions would make all three selected diagonals of the first type $U$ and all three of the second type $V$, or the reverse. At each of the three positions modulo $\pi$, a split of type $U$ would change to one of type $V$. This changes exactly two signs, since the two consecutive positive edges for different diagonal types have exactly one edge in common. The three short intervals of base-angle change shifted by $0,\kappa,2\kappa$ are disjoint modulo $\pi$. Six flips would be required there, but the four perpendicular lines have only four zeros counted with multiplicity modulo $\pi$.

The trimmed gaps miss length at most $36\gamma<\zeta/8$ per period. A finite chain of points in them with successive distances less than $\zeta$ joins a retained point to its shift by $\kappa$. For example subdivide at spacing below $\zeta/2$ and move subdivision points less than $\zeta/8$ to retained points. A permutation would have to equal its one-position shift, and a parity selection would have to equal its reverse in parity. Both are impossible.

## 5. The pentagon

Use one gap and its six positions. Both lists at every position are nonempty by (I6), since a middle-radius disk contains good points. Hence there are two adjacent positive edges and two adjacent negative edges. On five edges this forces two runs of lengths two and three. Write $s_j$ for the label between the edges of the shorter run at position $j$. The two lists, in some order, are

$$
 \{s_j\},\qquad\{s_j-2,s_j+2\}\pmod 5 .
 \tag{I14}
$$

The antipodal singleton agrees, so $s_{j+3}=s_j$. Adjacent singletons must differ by §2.1. Thus the three singletons in one projective period are distinct.

If these three labels are not consecutive on the pentagon, one of them has both others at cyclic distance two. There the pair list is precisely the two neighbouring singletons. Each singleton excludes its own label except on area $B_*$ in a middle-radius disk of the pair band, impossible since $A>3B_*$.

In the remaining case name the three consecutive labels $0,1,2$. A position with singleton $0$ has pair $\{2,3\}$ and a neighbour with singleton $2$. Thus its pair band represents $3$ with error $2B_*$. A position with singleton $2$ similarly represents $4$ on its pair band. A position with singleton $1$ has pair $\{3,4\}$ and both sorts of neighbours. Neither label can occupy more than area $2B_*$ of good points in its pair disk, impossible by $A>5B_*$. These two applications of §2.1 need only trims $40\delta,60\delta,80\delta$ in succession. This completes the proof of the geometric claim (I4).

## 6. Finite graph maps and annular crossings

We give the topological details used in the filling lemma. Regard $K_5$ as the edges of the labelled simplex. All maps of polygonal regions into this graph below admit finite triangulations with each triangle mapped affinely to part of one edge, possibly a point.

### 6.1. Approximation and filling a word

Cut the region into rectangles along the lines of the hole boundaries and the square boundary, subdivide finely and triangulate. This gives a finite triangulation of $U$, retaining any lower-dimensional pieces as well. Make the variation of each coordinate of $q$ on any closed simplex less than $1/4$ by its modulus. At each vertex choose a largest coordinate and give the vertex that label. This coordinate is at least $1/2$ since the support is a clique in a forest. It stays positive throughout each incident simplex. Affine interpolation thus gives a map $g$ taking values in $K_5$ and satisfying

$$
 \operatorname{supp}g(x)\subseteq\operatorname{supp}q(x)\qquad (x\in U).
 \tag{I15}
$$

For a polygonal loop mapped to the graph, subdivide at vertex images and read the successive oriented edges of the subdivided graph. Delete pauses and consecutive inverse edges, including across the cyclic cut. A nonempty cyclic reduction uses whole original edges, as a new subdivision vertex has degree two. A nonempty reduced closed walk contains a simple cycle, by choosing a shortest nonempty subwalk with matching ends.

A loop with empty reduction can be filled piecewise linearly on a square with the given boundary values. In a strictly convex polygon with the same boundary subdivision, cut off successive triangles corresponding to a pause or a backtrack. Each such triangle maps into one edge. At three remaining vertices a loop with empty reduction likewise maps into one edge. Transfer this filling to the square by a fan from an interior point onto the fan of the polygon, refining the triangulation as needed. In particular any loop in a forest admits this filling.

Conversely a loop with a filling on a square has empty reduction. Here and in the next argument one may use the following finite description of invariance of reduction. Cancelling immediate reversals gives a unique reduced path for fixed endpoints, by appending one edge at a time and popping its inverse when present. Changing the starting point on a loop only cyclically shifts its cyclic reduction. Across a piecewise linear homotopy, subdivide the parameter rectangle until each small rectangle maps into a short segment or a vertex star, using a modulus and the unit-edge metric. In this tree the two paths around a rectangle with fixed ends reduce identically. Moving across a row of rectangles therefore preserves the cyclic reduction, the two vertical sides giving conjugation for a moving starting point. This argument also applies when the traces on grid edges are finite concatenations of monotone edge paths. In particular contraction of the square towards its centre proves the converse by comparing concentric polygonal boundaries.

### 6.2. A path for every used midpoint

Consider an annulus between two concentric squares. If the outer boundary has nonempty cyclic reduction $W$, each edge occurring in $W$ has a connected piece of its midpoint fibre meeting both boundaries.

To prove this, the fibre is a finite union of points, segments and closed polygons from the triangulation. Each component is polygonally path connected. Suppose no component crosses. Let $K$ be the inner closed square together with the fibre components meeting that square. This finite union has positive distance from the outer boundary and from every other fibre component. Take a square grid with cell diameter smaller than these separations and with the centre on no grid line. Select all cells meeting $K$. Their union contains $K$ in its interior and misses both the outer boundary and all remaining fibre components.

Cancel common edges of the oriented cell boundaries. The remaining directed edges decompose into loops in the annulus avoiding the entire fibre. Their total winding about the centre is one, by summing cell windings. Thus some loop has nonzero winding $l$. Its image has cyclic reduction that of $W^l$, up to cyclic shift. Indeed radial projection in the maximum norm onto the outer square gives a homotopy in the annulus. A projected polygonal loop follows the outer boundary with signed total $l$ turns, and all reversals cancel. Along each segment of the original loop the projection has finitely many pieces with a linear fractional parameter. Interpolating radially to this projection gives the finite grid-edge description in §6.1 by splitting at sector changes and intersections with triangle sides. The homotopy has a modulus because the inner half-side is positive.

Since $W$ is cyclically reduced, every nonzero power retains the used edge, in reverse orientation for negative powers if necessary. A loop avoiding its midpoint cannot have such a reduction. This contradiction proves the crossing assertion.

## 7. Ordered growth

Write $S(x,a)$ for the closed square of centre $x$ and half-side $a$. Touching or overlapping squares $S(x,a)$ and $S(y,b)$ are contained in

$$
 S\left(\frac{ax+by}{a+b},a+b\right).
 \tag{I16}
$$

Indeed the new centre has maximum-norm distance at most $b$ from $x$ and at most $a$ from $y$. All holes may be taken of positive half-side.

### 7.1. Growth before any map choices

Merge touching variance squares by (I16). Whenever one meets an ordered-family square, absorb it into that square by (I16). Continue resolving contacts, including those created by enlargement, until no surviving variance square meets any other remaining square. The total increment to the ordered squares plus the surviving variance half-sides is at most $R_v$. Record surviving variance squares for filling and set them aside.

Process the ordered families in descending order $m,m-1,\ldots,1$. At stage $j$ the squares of this family are active, and those of indices below $j$ are obstacles. The total increment from preceding operations is at most $R_v+\sum_{k>j}R_k<a_j$. Enlarge each active square about its current centre to half-side $2a_j$. Assign it weight one. Grow with time parameter $t'$ from $2a_j$ to $R_j/M_j$, using half-side $k t'$ for weight $k$, with centres fixed between events.

* Merge touching active squares by (I16), adding their weights.
* When an active square meets an obstacle, absorb it by (I16) and retire its weight. Overlaps among obstacles may wait until their own stages.
* Resolve contacts before increasing time, also at the initial and final times. Record the surviving terminal active squares for filling and set them aside.

The sum of obstacle increments and surviving terminal half-sides at this stage is at most $R_j$. Each unit of weight contributes once, at time at most $R_j/M_j$. This proves the bound used inductively above. The construction is finite, since contacts reduce the active count and the next time is obtained from ratios of maximum-norm distances to weights, subtracting the fixed radius in the numerator for an obstacle.

The recorded squares from distinct stages need not be disjoint. Their total half-side is at most $R_v+\sum_jR_j$. All earlier squares and growth histories are contained in recorded squares, following absorptions and mergers. Choose a rectangle containing $Q$ inside $Q^{+1}$ whose four side lines miss all recorded squares. The projections on either axis have length in total less than one. Thus all histories used inside this rectangle stay in the region of definition. We can perform the fillings only there and restrict to $Q$ at the end.

### 7.2. Exceptional targets and variance fillings

A filled square of half-side $b'$ can affect only unit-distance targets in the annulus of half-width $\sqrt2 b'$ about its unit circle. This has area $4\pi\sqrt2 b'<20 b'$. Add this entire annulus to the exceptional set after each fill. At good targets outside these annuli, every unit neighbour on the current map still has all its positive labels excluded by (I15).

Fill the recorded variance squares first. Their boundaries avoid all initial hole interiors, by the containment and separation rules of §7.1. Each has diameter at most $2\sqrt2 R_v<s$. Using one boundary point for $y$, (I15) puts its whole boundary image in $F_y$. Fill by §6.1. At each subsequent stage the map is defined outside the interiors of the remaining enlarged squares. Inserted fillings agree with the old map on their boundaries and replace any earlier map inside. Refining along the sides retains a finite piecewise linear map.

### 7.3. An event-free annulus

Consider a surviving terminal square $D$ of stage $j$ in the rectangle. It contains its own initial squares and misses all obstacles and other surviving squares, so its boundary has a map. Suppose its loop has nonempty reduction. At every earlier time after contact resolution some ancestor of $D$ has nonempty boundary reduction. Otherwise fill all constituent squares at that time. Together with the map on the remainder of $D$, this would fill $D$, contradicting §6.1. Here all obstacles and squares absorbed into obstacles are disjoint from $D$, and every earlier active square lies in its own terminal descendant or in an obstacle.

Between $\rho_j$ and $R_j/M_j$ take $M_j$ successive intervals of ratio $8\Gamma$. At most $M_j-1$ events can have occurred in total, because at least one square survives. Hence some interval $[T,8\Gamma T]$ has no event in its interior. At time $4\Gamma T$ take a nontrivial ancestor as above. It has the same centre and weight $k$ as at time $2T$. Between those two square boundaries the map is already defined. Indeed all the active square's initial holes lie within its earlier square, and no other active or obstacle square intervenes. The outer half-side $\rho$ and inner radius bound are

$$
 \rho=4\Gamma kT\in[\rho_j,R_j],\qquad 2\sqrt2 kT<\rho/\Gamma .
 \tag{I17}
$$

Take a simple cycle in the reduced word. By §6.2 its edge midpoints have paths across this annulus. All labels of these edges are excluded at good targets one unit away by §7.2, including the annuli of previously filled squares in the exceptions. At this stage their common exceptional area is at most

$$
 B+20\Big(R_v+\sum_{k>j}R_k\Big)
 < 2^{-1400}\rho_j^4\le 2^{-1400}\rho^4 .
$$

The radius-three disk about the centre lies in $Q^{+4}$. This is precisely the impossibility (I4). Consequently each surviving terminal boundary has empty reduction. Fill all of them and go to the next stage. The accumulated area cost proves (I3).

## 8. Arithmetic scope

The lemma uses finite families and graph words throughout. In the finite-table application every threshold in (I1)–(I2) can be chosen rationally. Square contacts, grid intersections, affine labels and the edge words use finite lists. Triangulation for (I15) needs a modulus only for the original map. Comparisons of coded reals, including equality when choosing largest entries, are arithmetical. In the strip argument one may order the finitely many angles by taking arguments on circle charts. The choices with open margins admit interval bisection. For (I8) one can bound areas first by finite upper rectangle covers of the exceptional set. For each fixed displacement their translated copies have the same area bound. Integration over the displacement disk is the change of variables from ordered pairs in two disks to start and displacement, of determinant one. The intermediate positions are translations of the start by continuous functions of the displacement with explicit moduli. Thus upper rectangle covers in four variables follow by subdividing the displacement disk and enlarging the translated rectangles by the oscillation on each piece. Finite boundary strips and the annuli of §7.2 suffice for the application. The final graph-size estimates do not depend on the number of triangles needed to certify a particular contradiction.

The [exact checks](../scripts/check_hn_annulus.py) verify the spindle inequalities and the fixed rotation by rational and integer arithmetic, enumerate the finite list alternatives and check scalar losses. The geometry and the graph-map arguments remain paper proofs.
