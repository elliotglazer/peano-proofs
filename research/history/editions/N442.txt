# A quantitative five-colour obstruction in the plane

**Research draft.** We give a finite recursion for a rational lower bound on the amount of monochromatic unit conflict in a square. Equations (B9)–(B11) of the [shell argument](hadwiger-nelson-shell.md) then give a labelled Fourier certificate. This supplies the geometric input for one application of the [general transfer](hadwiger-nelson-quantitative.md).

The geometry is due to [OpenAI, *The Euclidean plane is not five-colorable*](https://github.com/openai/math/tree/main/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026) and Benjamin Przybocki, *A finite construction of a six-chromatic unit-distance graph* (November 2026 manuscript, §§3–5 and Appendices B–D). We give a different schedule. We use one hard colouring, reserve subcells for colours before choosing the last angular precision, and use two radii to get two different bounds on exceptional area. Thus we need no joins between maps of different cells. The price is a larger recursive bound. This proof makes no use of the count of exponentials in §6 of the manuscript.

The [antipodal argument](hadwiger-nelson-antipodes.md) gives a shorter alternative to the schedule below. It removes the mass requirement at a five-cycle and hence the need to reserve subcells. The [circle packing bound](hadwiger-nelson-packing.md) also makes the number of exceptional balls independent of their radius.

## 1. Statement and parameters

Put $D=[-4096,4096]^2$, $M=|D|=2^{26}$ and $Q=[-2000,2000]^2$. Write $Q^{+t}$ for the square enlarged by $t$ on each side. Let $S$ denote averaging over the unit circle with probability measure. We extend the five indicator functions $f^0_i$ of a step colouring of $D$ by zero, and for either indicators or probability vectors put

$$
 \mathcal E(a)=\sum_{i=1}^5\int_D a_i(x)S a_i(x)\,dx.
$$

**Claim.** For the positive dyadic number $\epsilon$ in (M7),

$$
 \mathcal E(f^0)>\epsilon,\qquad
 \mu_{2,5}\ge\epsilon/M.
\tag{M1}
$$

The second assertion follows by translating the square in any periodic table. The expected internal conflict is at most $M$ times the table's mean conflict. Only finite cell tables are needed for the arithmetical implication.

To display the actual certificate take the least $L\ge40$ with $2^{11} M\sqrt{2^{13-L}}\le\epsilon$. Then (M1) gives (B8) at that depth. In (B9) take all pairs of dyadic centres in the indicated shell, with the common weight there. The inequalities (B10)–(B11) give local margin greater than $87/128$, objective gap $3/4$ and radial margin at least $17/80$. The proof of the local inequality uses assignments of all five labels. For a shorter description of the output apply (M1) directly. In the [power sum construction](hadwiger-nelson-powers.md) take

$$
 u=M/\epsilon,\qquad Z=(65568+u)^{2^{22}},\qquad
 I=E_4(Z-1),\quad V=\mathcal C_I^2.
\tag{M2}
$$

Here $E_j$ iterates $x\mapsto2^x$ and $\mathcal C_I$ is the set of real numbers obtained from 0 and 1 by at most $I$ field operations and nonnegative square roots. Join all pairs at unit distance. The graph has at most $E_5(Z)$ vertices and needs at least six colours. Taking an inclusion-minimal induced subgraph still needing six or more gives chromatic number exactly six by deletion of one vertex. The degrees are bounded by $E_5(Z)$ and polynomial heights and isolating endpoint data by $E_6(Z)$.

### 1.1. Two geometric lemmas

The [planar angular argument](hadwiger-nelson-plane-angular.md) studies graphs of pairs of labels at poles in $Q^{+2}$. It works with a hard field $f$ of indicators on $D$. On the complement of a set $N_0$ of area at most $\eta$ all unit pairs have different labels. For a pole $p$ a proposed edge $ij$ must satisfy two conditions.

* There is a centre $w$ within $r$ of $p$ with $S(f_i+f_j+1_{N_0})(w)\le\tau$.
* Both $i$ and $j$ have positive area in the open disk $B(p,r)$.

The angular lemma puts the poles supporting any simple cycle in two families of classes. In family $j$, two poles in the same class cannot have distance in $[l_j,b_j]$. A class records a labelled simple cycle, and in the rare case of a pentagon also a specified state. There are fewer than $2^{12}$ classes per family, even keeping the direction and the starting vertex. The second family needs a common mass condition on all five colours when they occur near the pole. We supply this in §2.

The [planar filling argument](hadwiger-nelson-plane-annulus.md) uses ordered square families which cover these poles, and additional squares of small total half-side which cover variance failures. We give the precise order of choices for (I1)–(I2). Write $[x]_2$ for the largest power of two no greater than $x>0$. Whenever a new $b_j\le1$ becomes available take

$$
 \begin{aligned}
 M_j&=2^{12}(1+\lceil 2^{16}/b_j\rceil)^2,\qquad \Gamma=2^{336},\\
 \rho_j&=\frac{R_j}{M_j(8\Gamma)^{M_j}},\qquad
 a_j=[2^{-6}\rho_j]_2,\qquad l_j=a_j/4,\\
 R_1&=2^{-80},\qquad
 R_2=[2^{-8}\min(a_1,2^{-1410}\rho_1^4)]_2 .
 \end{aligned}
\tag{M3}
$$

The first two lines are evaluated with the indicated $R_j$. Partition $Q^{+2}$ into squares of side at most $b_j/4$. Within one square and class all poles are within $l_j$ of one representative. Thus squares of half-side $a_j$ suffice even with a small margin. $M_j$ bounds their number. The lower separation distance is fixed **after** the count.

### 1.2. Schedule of the requests

Dyadic depth $v$ refers to the $4^v$ cells of side $2^{13-v}$ in $D$. For a hard field on that partition an approximation request of size $d$ means disagreement with the eventual hard field $f$ on area at most $d$. It returns the depth $v$. Use half-open cells with a fixed convention on the outer boundary.

For an angular request of accuracy $\beta_i\le1$, $0\le i\le3$, use

$$
 d_i=[2^{-10}\beta_i^2]_2,\qquad
 L_i=2^{v_i+22}/d_i.
\tag{M4}
$$

Indeed average the approximant on a square of half-side $2^{-v_i-20}d_i$ about each point after extension by zero. The value of each indicator changes only in strips of total area at most $d_i$ in $D$ and at most $d_i$ outside. This follows by counting $2(2^{v_i}+1)$ grid lines of length $8192$, allowing the extra width at the ends. The Lipschitz bound follows by translating the square. Thus each of the five smoothed coordinates has error less than $\beta_i^2/100$ in ordinary $L^1$.

Use (O4)–(O12) of the angular argument, taking $R_*=l_2 w/128$ in its notation after replacing its $a_j$ by $l_j$. The budget symbols $R_j$ and $B$ in (M3) and (M5) are local to this chapter and the filling lemma.

1. Use the first two angular requests to obtain $b_1$. Use (M3) and supply $l_1$ as the first lower distance.
2. Use the resulting rare-state cutoff and the third angular request to obtain $b_2$ and the window width. Use (M3) again, with $l_2$ as second lower distance. Obtain the occurrence radius $R_*$.
3. At the medium depth $v_m$ of §2 fix the occurrence lower bound $\nu$. Use the last angular request, giving $r,\tau,\eta$. Decrease $r$ to at most $\min(1/16,R_*/8)$ and take $\eta,\tau\le1$. The angular data now suffice for both families.

Take the following positive dyadic numbers for the total half-side of variance squares, the exceptional area in the filling lemma, and a variance cutoff.

$$
 \begin{aligned}
 R_v&=\big[2^{-10}\min(R_2,a_2,r,2^{-1410}\rho_2^4)\big]_2,\\
 B&=\big[2^{-1420}\min(\rho_1^4,\rho_2^4)\big]_2,\qquad
 v_*=[2^{-18}\tau^2]_2.
 \end{aligned}
\tag{M5}
$$

Request a fifth approximation with $d_4=2^{-20}B$, yielding $v_4$. Form a finite list of radii $h$ and a smaller area allowance $A$. Then request the sixth approximation with $d_5=2^{-20}A$, yielding $v_5$. Choose the last radius $s$ and a desired upper bound $\gamma$ on $\mathcal E(f)$ as follows.

$$
 \begin{aligned}
 H&=[\min(r/32,2^{-v_4-50}B)]_2,\qquad J=\left\lceil\frac{2^{40}}{v_*R_v}\right\rceil,\\
 h&=H2^{-j}\quad(0\le j<J),\qquad h_{\min}=H2^{1-J},\\
 A&=[\min(\eta,B/4,2^{-16}\tau h_{\min}^2)]_2,\\
 s&=[\min(h_{\min}/2,2^{-v_5-50}A)]_2,\qquad
 \gamma=[2^{-32}\tau s^3]_2 .
 \end{aligned}
\tag{M6}
$$

In particular we do not require an exceptional area proportional to $h^2$ from the approximation that fixes $H$.

## 2. A finite recursion for one colouring

The procedure is related to the reservation argument in (H1) of the [spherical proof](hadwiger-nelson-pencils.md). We give the details with ordinary area. Use $P_v$ for cell averaging, and normalized energy $M^{-1}\sum_i\|P_v f_i\|_2^2$. Begin at depth 1. An energy request of precision $\Delta$ is performed by planning $1+\lceil1/\Delta\rceil$ consecutive disjoint depth intervals. At the starting depth of an interval return that depth, run the entire continuation from one level later and use its largest terminal depth as the right endpoint. Start the next interval one level after that endpoint. At any instruction imposing a lower bound take the least permitted depth at least the current one. In particular every request for accuracy is made before its own depth is known.

* For requests 0 through 2 use $\Delta=(2^{-42}d_i)^2$.
* For the medium stage take $v_m$ with $2^{14-v_m}\le R_*/8$ and put $P=4^{v_m}$. Start $\theta=2^{-50}\min_{i\le2}d_i$. Run $5P+1$ trials. In a trial use $\nu=M\theta/(64P)$ and run the whole continuation below from depth $v_m+1$. With $\gamma_{\min}$ the least (M6) over its resulting leaves, set $\theta'=2^{-50}\theta^2\gamma_{\min}$. Record the interval $[\theta',\theta)$ and use $\theta'$ in place of $\theta$ for the next trial. Only the medium stage restarts at the same depth. Return the largest of all terminal depths in these trials.
* In each trial first obtain a reservation depth $v_b$ by an energy request with $\Delta_b=\theta^3/(2^{14}P)$, starting sufficiently far out that $(\theta/32)4^{v_b-v_m}$ is an integer. For requests 3 through 5 use $\Delta=(2^{-42}d_i\theta)^2$.
* At a leaf take the least terminal depth $l$ at least the current depth with $d=2^{13-l}\le s$ and $M\sqrt d\le 2^{-16}\theta^2\gamma$.

The result of this recursion is

$$
 \epsilon=\min_{\text{all leaves}}2^{-16}\theta^2\gamma.
\tag{M7}
$$

The squares of the thresholds suffice for the square-root comparisons. Every operation acts on integers and rationals. The continuation nesting depth is fixed. In particular the tree can be evaluated by a fixed number of nested primitive recursions.

### 2.1. Realizing the requests

Suppose $\mathcal E(f^0)\le\epsilon$. The increases of normalized energy over any disjoint ordered intervals sum to at most one. The increase from depth $v$ to $l$ equals $M^{-1}\sum_i\|P_l f_i^0-P_v f_i^0\|_2^2$ by orthogonality. Thus an interval with increase less than the requested $\Delta$ exists. Recurse in it. Any terminal level of that continuation also works. Use $f^0$ up to the medium stage.

Some trial interval $[\theta',\theta)$ avoids all $5P$ medium-cell fractions of $f^0$. In every medium cell move all colours of fraction below $\theta'$ to a most frequent one, giving $f^1$. Call the remaining colours active on the cell. Every active colour now has fraction at least $\theta$. The changed area is at most $5M\theta'$, so

$$
 \mathcal E(f^1)\le\epsilon+10M\theta'
$$

by the two marginals of the internal unit-pair measure. Use $f^1$ for the reservation and the last three energy requests.

In each medium cell, for each active colour in turn, reserve a fraction $\theta/32$ of all its depth-$v_b$ cells with fraction of this colour at least $\theta/2$. The mean ensures at least a fraction $\theta/2$ eligible, and earlier colours use at most $4\theta/32$. Fix one common uniform $U\in[0,1]$. Round a probability vector on an ordinary cell to the first colour with mass at least $(1+U)/10$. On a reservation place the designated colour first and use the threshold $(1+U)\theta/8$ for all labels. There is always an eligible colour. Apply this rule to $P_l f^1$ to get $f$. It uses only active colours. Over all reservations the area where the designated fraction at depth $l$ is below $\theta/4$ is at most $16M\Delta_b/\theta^2=M\theta/(2^{10}P)$. Consequently each active colour has area at least $\nu$ on its medium cell, for every $U$.

For the approximants at the first three requests use ordinary rounding on $P_{v_i} f^0$. The expected area of disagreement with $f$ is at most

$$
 10M\sqrt{5\Delta}+100M\theta'+5M\theta/32<d_i/16 .
$$

Indeed a changed decision outside the reservations requires at least one threshold crossing. Sum the absolute mass discrepancies, accounting for both coordinates affected by every reassignment. On reservations charge the full area. For the last three approximants round $P_{v_i} f^1$ with the same reservations as $f$. Expected disagreement is at most $10M\sqrt{5\Delta}/\theta<d_i/16$. Thus a common successful $U$ exists by Markov and the union bound. Only a finite list of threshold intervals is required.

Each selected label has mass at least $\theta/8$ in the terminal vector. From (B6) on a padded torus of side $4\cdot8192$ we have

$$
 \mathcal E(f)
 \le 64\theta^{-2}\mathcal E(P_l f^1)
 \le 64\theta^{-2}(\epsilon+10M\theta'+M\sqrt d)<\gamma .
\tag{M8}
$$

This proves all six approximation claims, the medium-cell mass bound and the terminal conflict estimate simultaneously.

## 3. Two area estimates for the same field

Write $A_t$ for square averaging with half-side $t$. For $t=s$ or any of the listed $h$, form $N(t)$ by taking terminal cells. Include the cells within $4t$ of the boundary of $D$. For each other cell with centre $p$ and label $i$, include it if

$$
 \frac1{16t^2}\int_{p+[-3t,3t]^2}(1-f_i(y))\,dy>1/1000 .
\tag{M9}
$$

Use the approximation of depth $v_5$ for $s$ and that of depth $v_4$ for $h$. In either case the disagreement area is at most $2^{-20}F$ and $t\le 2^{-v-50}F$, where $F=A$ or $B$ respectively. We claim $|N(t)|<F/4$.

Indeed points $z$ in cells included by boundary proximity have area at most $2^{18}t$. If $z$ belongs to another included cell, its cell centre differs from $z$ in sup norm by at most $t/2$. Therefore

$$
 \frac1{16t^2}\int_{z+[-4t,4t]^2}
     1_{\{f(y)\ne f(z)\}}\,dy>1/1000 .
$$

Here $f$ denotes the label, using a dummy label outside $D$. Integrating over $D$, disagreement with the approximant at either endpoint contributes at most $8\cdot 2^{-20}F$. Crossing grid lines contributes at most $4\cdot2^{v+19}t$ by counting strips of width $8t$ about the lines. Multiplying by 1000 and including the boundary proves the claim.

If $z\in D\setminus N(t)$ has label $i$ and $|x-z|=1$, then

$$
 A_t f_i(x)\le\mathcal E(f)/t^3+4/1000<1/10,
 \qquad A_t f_i(z)\ge1-4/1000 .
\tag{M10}
$$

For the first inequality sample a source in the square at $x$ and an independent angle within $t$ radians of $z-x$. Their joint law has density $\pi/(4t^3)\le1/t^3$ against area times uniform angle. The target lies in $z+[-2t,2t]^2$ with density at most $1/(4t^2)$, so (M9) charges at most $4/1000$ for a target of a different label. Use (M8) and (M6). The last inequality follows directly from the square at $z$.

At $t=s$, (M10) makes $f$ proper on $D\setminus N_0$ with $N_0=N(s)$. The very small budget $|N_0|\le A$ is used in the angular test. At $t=h$ it will suffice that $N=N_0\cup N(h)$ has area less than $B$. We are free to select $h$ after fixing $f$.

## 4. From square averages to local forests

Put $w_i=S f_i$, and let $V_t(x)$ be the sum over $i$ of the mean squared differences of $w_i$ at two independent points uniform in $x+[-t,t]^2$. As in Appendix B.4.4 of Przybocki, a single finite Fourier sum pays for variance at every listed scale. On the padded torus,

$$
 \sum_h \frac1h\int V_{2h}\le 2^8 M .
\tag{M11}
$$

In fact, at nonzero angular frequency $\xi$ the variance multiplier divided by $h$ is at most

$$
 \frac{1}{h|\xi|}\min(4,32h^2|\xi|^2)
 \le32\min(h|\xi|,(h|\xi|)^{-1}).
$$

We used the squared circle bound (B1) and maximum shift length $4\sqrt2h$. The zero mode contributes zero. Sum the geometric series on both sides of $h|\xi|=1$ and use Parseval, with squared norm $M$ for the vector. As in (B6) this can first be applied to trigonometric polynomials and then to finite grids via Fejér means, since all the radius lists are finite.

Some listed $h$ satisfies $\int V_{2h}/h\le 2^8 M/J$. On a square mesh of side $h$ covering $Q^{+1}$ retain each square containing a point with $V_h>v_*$. At every point of such a square, inclusion of the smaller averaging square in the larger one gives $V_{2h}>v_*/16$ by the two independent draws. Double the side of each retained square about its centre. These variance holes have total half-side at most

$$
 \frac{16}{h v_*}\int V_{2h}\le
 \frac{2^{12}M}{J v_*}<R_v.
\tag{M12}
$$

Define a continuous probability vector $q$ on $Q^{+1}$ by

$$
 q_i(x)=\frac{(A_h f_i(x)-\alpha)_+}
 {\sum_j (A_h f_j(x)-\alpha)_+},\qquad\alpha=1/10 .
\tag{M13}
$$

The denominator is at least $1/2$. Translated squares give a Lipschitz bound $64/h$ for each coordinate. By (M10), if $q_i(x)>0$ then no point outside $N$ a unit away has label $i$.

**Obtaining the samples.** At any $x$ off the interiors of the variance holes, if $q_i(x)>0$, then

$$
 A_h w_i(x)\le\frac{\mathcal E(f)}{4\alpha h^2}
                       +\sqrt{v_*/\alpha}.
\tag{M14}
$$

Average $w_i$ first over source points of label $i$ in the square. This gives the first term. The change to an unconditional second draw is bounded by Cauchy–Schwarz and the variance at $x$ divided by the probability of the conditioning event.

For a pair of supported labels $i,j$ the sum of the two right sides of (M14) plus $A/(4h^2)$ is less than $\tau/2$ by (M5)–(M8). Since $\int S1_{N_0}\le A$, there is a point $w$ of the square with $S(f_i+f_j+1_{N_0})(w)<\tau$. It can be rational. Indeed angular fractions of finite unions of squares are continuous in the centre, since each boundary line meets any circle in at most two points. Quantitatively a displacement of length $b\le1/4$ costs at most $4\sqrt b$ per line by the cosine law on a uniform angle.

Use a finite pole grid in $Q^{+2}$ with every point of $Q^{+1}$ at Euclidean distance less than $\min(r,a_1,a_2)/32$ from a pole. Give each pole the graph of all pairs satisfying the two conditions of §1.1 with strict inequalities on the sample and a rational centre. Require positive area of each label inside the open occurrence ball. If $x$ is as above and $|x-p|<r/2$, every supported pair at $x$ is an edge there, since $\sqrt2h\le r/16$. The occurrence requirement holds by the positive fraction in that square. A five-cycle at $p$ has every label within $r$. Each such label is active in a medium cell meeting the ball. That cell lies in $B(p,R_*/2)$, so §2.1 gives the full mass condition (O3).

Apply the angular lemma with lower distances $l_j$ in place of its $a_j$. Form the two families of (M3). Every point $y$ outside their open interiors has a nearest pole whose graph is a forest. Otherwise the pole is within $l_j$ of a representative of one of its cycles and $y$ would be interior to that representative's hole. Take that graph for $F_y$. If $|x-y|\le r/4$ and $x,y$ avoid the interiors of all holes, then $|x-p|<r/2$ for this pole, giving the whole clique condition of (I2) and the text following it.

The hypotheses of the filling lemma hold by (M3), (M5) and (M10) with forest radius $r/4$. We have obtained a finite piecewise linear $g:Q\to K_5$ into the one-skeleton of the five-vertex simplex. For an enlarged exceptional set $N'$ in $Q^{+4}$,

$$
 \begin{aligned}
 |N'|&\le B+20(R_v+R_1+R_2)<10^{-8},\\
 g_i(x)>0,\quad z\in Q^{+4}\setminus N',\quad |z-x|=1
 &\quad\Longrightarrow\quad f(z)\ne i .
 \end{aligned}
\tag{M15}
$$

Unit pairs in $Q^{+4}\setminus N'$ are proper. We use only these conclusions about $g$ and $f$ from now on.

## 5. Excluding one label

We give the last topological step from Przybocki, §5. For a fixed edge of the colour graph, consider the inverse image of its midpoint. Its connected components are finite polyhedral sets, hence path connected. No such component contains $a,b$ with $|a-b|\ge1.95$. Indeed for $|z-a|\le0.92$ a path from $a$ to $b$ crosses the unit circle of $z$. On this disk off $N'$ both edge labels are excluded by (M15).

For the contradiction use a Moser spindle with origin and two tips $p_\pm=(\sqrt{11}/2,\pm1/2)$. For each tip $p$ add $p/2\pm Jp/(2\sqrt3)$, with $J$ a quarter turn. These two points are a unit apart and form a unit triangle with either endpoint $0,p$. Thus a proper three-colouring requires each tip to have the colour of the origin, impossible since the tips are a unit apart. All seven vertices lie within $0.91$ of $(3/\sqrt{11},0)$. For the tips and origin the distance is $3/\sqrt{11}$. For the added points the absolute coordinate differences are less than $0.23$ and $0.73$. Move that centre to $a$ and allow an additional translation of length at most $0.01$. Since $7|N'|<\pi(0.01)^2$, some translate is properly coloured with the remaining three labels. This proves the diameter bound.

Take all components for all edge midpoints. They are finitely many disjoint compact sets. Give them pairwise disjoint connected closed polygonal neighbourhoods within $0.01$ of the respective sets, in the plane even for components touching the boundary. For instance extend a common triangulation to a larger box, then refine, using a barycentric subdivision so each component is a full subcomplex on its vertices. For a given component put zero on those vertices and one on all others. The sublevel at $1/2$ under linear interpolation consists of a polygonal neighbourhood. Its boundary consists of disjoint simple polygons since each level segment ends in the interior of an edge with two incident triangles. Every piece joins the component inside a triangle. A mesh smaller than the thickness and a third of the positive pairwise distances suffices.

Fill the bounded complementary regions, keeping only the maximal filled polygons. They are pairwise disjoint by the polygon separation rule. Their diameters are less than $1.97$ since each fill lies in the convex hull of its neighbourhood. Let $W$ be the complement of their open interiors. The part of $W$ in $Q$ avoids every midpoint, and any two points of $W\cap[-1980,1980]^2$ can be joined in $W\cap Q$. Follow their segment, bypassing each obstructing polygon on its outer boundary from first entrance to last exit. All detours stay within $1.97$ of the original segment.

Off the midpoints of $K_5$ one coordinate is strictly greater than $1/2$. This choice is constant along every such path. Each horizontal segment of length $1.98$ centred in $[-1900,1900]^2$ meets $W$, since it cannot lie in one fill interior. In particular there is a single dominant label $i$ on $W\cap[-1980,1980]^2$ and all the detours.

For each $z\in[-1900,1900]^2\setminus N'$ there is such an exterior point within $0.99$ of $z$. The same observation about $(10,0)$ and $(-10,0)$ gives two exterior points more than two apart, one of which is farther than one from $z$. Join the near point to this far one. The path has a point a unit from $z$, so (M15) excludes $i$ at $z$. It remains to exclude the other four colours together on the punctured square.

## 6. A reproducible finite last step

We use the linkage of [de Grey, §3](https://arxiv.org/pdf/1804.02385#page=2), using [Heule's 1,939-point set, §4.1](https://arxiv.org/pdf/1805.12181#page=8) at each of its wheels. This choice gives small checks of all the discrete claims without a SAT solver or downloaded coordinates. The [replay](../scripts/check_hn_five.py) runs with `python3 scripts/check_hn_five.py`. We need only the unit edges specified here. All extra unit edges can be included.

A wheel is a centre and the six unit vectors $u_j=(\cos(j\pi/3),\sin(j\pi/3))$ added to that centre. Indices here are modulo six. A forbidden triple means equal labels at three alternating rim positions.

**Linkage.** Form $J$ from the wheels centred at $0$, $u_j$ and $u_j+u_{j+1}$. This gives 31 sites. Use all edges in the six directions. Fix the colour of $0$, require properness and disallow forbidden triples on the 13 wheels. Record the word at the six sites $2u_j$. To reproduce the count, process vertices in order of increasing squared length. Try all four labels at each new vertex, rejecting an edge equality or a completed forbidden triple. Collect distinct words over all surviving leaves. Then form ordered pairs of words differing at every position.

$$
 \#\text{leaves}=2832,\qquad
 \#\text{words}=28,\qquad
 \#\text{pairs}=36 .
\tag{M16}
$$

In all 36 pairs both words have period three. Overlay $J$ with its rotation about zero through $2\arcsin(1/4)$ to form $K$. Corresponding radius-two sites have distance one. Thus in any triple-free four-colouring, the opposite points $a=2u_0$ and $b=2u_3$ have the same colour. Overlay $K$ with a copy rotated about $a$ through $2\arcsin(1/8)$. Now the two copies of $b$ are a unit apart and the two copies of $a$ agree as sites. This forces a forbidden triple in one of the 52 wheels. Coincidences among other vertices only add restrictions.

**Disallowing the triple.** Represent a point by the integer tuple

$$
 (a,b,c,d)\longmapsto
 \frac1{12}(a+b\sqrt{33},\,c\sqrt3+d\sqrt{11}) .
$$

Its squared norm times 144 has coefficients $a^2+33b^2+3c^2+11d^2$ and $2(ab+cd)$ on $1,\sqrt{33}$. Rotation by $\pi/3$ sends the tuple to $(a-3c,b-d,a+c,3b+d)/2$. Take the six rotations of each of

$$
 (12,0,0,0),\quad (0,2,\pm2,0),\quad (10,0,0,\pm2).
$$

These are 30 unit vectors. Adjoin zero to get $V_{31}$. Keep from $V_{31}+V_{31}$ the points of norm at most one to get $V_{151}$. Use $V_{1939}=V_{31}+V_{151}$ and all edges in those 30 directions. The counts are 1,939 sites and 13,374 unordered edges.

By rotation and permutation it suffices to prescribe colour 1 at the origin, 2 at $u_0,u_2,u_4$ and 3 at $u_1$. Propagate singleton assignments by deleting their colour at each neighbour. Reject an empty domain. Otherwise branch on all remaining colours of the first undecided site in order of decreasing degree, breaking ties first by the integer coefficient of its squared norm times 144, then lexicographically by its tuple, both increasing. The search has 14,269 calls including the root, maximum depth 18, and no surviving assignment. These two integer enumerations are the only graph computations needed here. Each branch either exhausts all possible assignments at its site or ends with a contradiction.

Attach a copy of $V_{1939}$ at each wheel with its central seven sites identified with the wheel. This requires at most

$$
 121+52(1939-7)=100585
\tag{M17}
$$

sites and forbids four colours. Each $J$ lies in the disk of radius three. Rotation about $a$ adds at most four to this radius by the triangle inequality. Attaching the copies adds at most two more. The resulting graph lies well inside the inner square even after any translation of length at most $1/10$. Since $100585|N'|<\pi/100$, some translation avoids $N'$. The four available labels would give a proper colouring there. This contradiction proves (M1).

## 7. Arithmetic scope

The recursion produces rational parameters without reference to the colouring or decisions about existence of roots. The compact lists for the geometric proof can be read as follows.

* Cell averages, the search in §6 and the assignments of §2 are finite. The use of a common random threshold only takes lengths of finitely many intervals. If the starting table has boundaries on null sets, use cell masses and any fixed half-open convention for the resulting hard field.
* For (M11)–(M12) the variance $V_h$ is continuous with a known modulus from translation of squares with bounded integrands. For a finite list of selected squares the condition that some point has variance greater than $v_*$ can be tested as an existential arithmetic predicate over rational points. One can also mark squares at an intermediate threshold between $v_*/2$ and $v_*$ with finite rational error. The factor two still fits (M12).
* At each of the finite poles, the conditions on a sample circle are arithmetical. Fix one rational sample per occurring edge before using the angular lemma. The selected samples, classes and representatives therefore use only arithmetic comprehension. §8 of the filling argument explains the finite polygonal choices. In §5 one can obtain a common triangulation by cutting along the level segments in each affine piece, and implement polygon separation by counting segment crossings after a generic displacement.
* The bounds on angular fractions above and the boundary-strip estimates of the two geometric arguments permit the required strict integration tests by rational approximation. The Fourier estimates can be confined to the finite frequency calculations described at (B6) and (M11).

This is an informal arithmetic proof proposal. The [scalar](../scripts/check_hn_plane.py), [angular](../scripts/check_hn_plane_angular.py), [annulus](../scripts/check_hn_annulus.py) and [last graph](../scripts/check_hn_five.py) replays check finite subcalculations. In particular they do not enumerate the assignments of (B9) or check the analytical estimates by proof assistant.
