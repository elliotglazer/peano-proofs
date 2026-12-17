# Angular estimates for five labels on the unit sphere

**Research draft.** This is the local argument for the proposed nine-colour bound in three dimensions. We adapt [Nico Pelleriti, §§5–6 and 9](https://lemmata.iol.berlin/three-space-nine) and the finite angular tests of Benjamin Przybocki, *A finite construction of a six-chromatic unit-distance graph*, Appendix B.3 (November 2026 manuscript). The [four-colour sphere estimate](hadwiger-nelson-sphere.md) supplies (S1)–(S7). Our calculations use finite lists of circles and dyadic approximations. Two features specific to the sphere are important. The two-step kernel makes the angular approximation uniform over **all** poles. Four successive moves between two latitude strips produce a nonzero interval of angular translations.

## 1. Data and conclusions

On the unit sphere let $\sigma$ denote probability area and let $T_h$ average over $x\cdot y=h$ at pole $x$. Write $T=T_{1/2}$. Let $f$ be a field of five labels, $f_i$ its indicators, and let $G$ be a subset where every pair at unit distance has different labels. Put

$$
 C=\sum_i\langle f_i,Tf_i\rangle,\qquad
 b=\sigma(G^c),\qquad
 W=1_{G^c}+\sum_i f_iTf_i.
\tag{Z1}
$$

Only finite cell fields and measurable exceptional sets are needed. An approximation request at accuracy $d$ asks for a hard field on the depth-$v$ dyadic cells of §3 of the four-colour estimate which disagrees with $f$ on area at most $d$. The number $v$ may depend on earlier choices. A request is made before its own $v$ is known. Whenever there is a choice of mesh size, use the least power of two satisfying the displayed lower bounds. All estimates below assume the requests have been met.

Use chord distances on the sphere. Use radians for lengths and distances on the angular circle, with probability measure $m(dt)=dt/(2\pi)$. Write $\theta=\arccos(1/3)$. For each pole $x$ choose a positively oriented orthonormal frame in its tangent plane and put

$$
 y_h(t)=hx+\sqrt{1-h^2}\,e(t),\qquad
 y(t)=y_{1/2}(t),\qquad e(t)=(\cos t,\sin t)
\tag{Z2}
$$

in that frame. Unit chords on $N(x)=\{y(t)\}$ have angular step $\pm\theta$.

### 1.1. A graph at each pole

After four approximation requests, §3 fixes positive rational numbers $B,\tau_0,\mu,\zeta$, with $\zeta=2^{-16}B$. At each $x$ join two labels $i,j$ if some $p$ satisfies

$$
 |p-x|\le B,\quad Tf_i(p)+Tf_j(p)\le\tau_0,\quad TW(p)\le\tau_0 .
\tag{Z3}
$$

One may use any subgraph so obtained. For $b$ sufficiently small as specified in §3, the graph has no triangles. If it contains the cycle $01,12,23,30$, then there is no $p$ with $|p-x|\le B$, $TW(p)\le\tau_0$ and $Tf_4(p)\le\tau_0$. Consequently

$$
 \int_{|z-x|\le B} f_4(z)\,d\sigma(z)
 \le (2C+b)/\tau_0.
\tag{Z4}
$$

Indeed at points coloured 4 use Markov's inequality on $f_4 Tf_4+TW$. The statements apply after arbitrary relabelling.

### 1.2. Four connected sets at one pole

Fix any finite nonempty list $\mathcal T$ of rational sign margins in $(0,1]$ and a rational $0<\eta\le\mu/4$. These choices can use $B,\mu,\zeta$. Make two further approximation requests. Given an outer radius $0<A\le 1/16$, §4 fixes an inner radius $a>0$, a sample tolerance $\lambda>0$ and an area budget $\beta>0$. Suppose $b,C\le\beta$. Assume at $x$ the following conditions hold for all four edges of the displayed cycle.

* There is a sample as in (Z3) with both bounds on its averages reduced to $\lambda$ and distance at most $a$.
* A connected set $K_{ij}$ goes from within $a$ of $x$ to distance at least $A$ from $x$. Off one set of area at most $\beta$, every $z$ strictly straddled by $K_{ij}$ has label outside $\{i,j\}$. Strict straddling means that $z$ has distance less than one to some point of the set and greater than one to another. It is enough that this exclusion hold when the two points giving the straddle are the inner point and the endpoint selected in §4.1, and for the target strips there.

Then the angular circle has disjoint measurable sets $D,E,X$ and four unit tangent vectors $u_{ij}$ with the following properties.

1. The erased angular measure is at most $\eta$. Each set has measure at least $\mu$. No set meets its translate by $\theta$.
2. The distance from $D$ to the antipode of $E$ is at least $\zeta$.
3. In edge order $01,12,23,30$ put $s_{ij}(t)=u_{ij}\cdot e(t)$. The patterns for $D$ and $E$ are respectively

$$
 (+,-,-,+),\qquad (+,+,-,-)
\tag{Z5}
$$

or all four signs reversed. For each $\tau\in\mathcal T$, at a point of the respective set with $|s_{ij}|\ge\tau$ for all edges, the appropriate pattern holds.

4. **Contact exclusion.** At two points of the same diagonal set ($D$ or $E$), suppose the first realises all four signs of its pattern with magnitudes at least $\tau$, and the second realises at least three specified signs of its pattern with magnitudes at least $\tau$. The orientations may differ. The two angles cannot be within $\kappa(\tau)=2^{-20}\tau$ of separation $\pm\theta$.
5. **Exclusion using two chords.** Put

$$
 F(t,v)=\frac{y(t)+y(v)}{1+y(t)\cdot y(v)}-x.
\tag{Z6}
$$

Suppose $|\sin(t-v)|,|\sin(t'-v')|\ge\tau$. On the intervals of radius $\tau$ about $t,t'$ the set $D$ has missing measure at most $2^{-50}\tau^6$ on each. Suppose the same holds for $E$ about $v,v'$. Then $F(t,v),F(t',v')$ cannot be a unit apart. Both this and item 4 hold at every $\tau\in\mathcal T$ and either naming of the diagonals.

For an explicit contradiction take $r,b_{\rm sec},d,h,t_*,\sigma_{\rm sec}$ as in [(J1)](hadwiger-nelson-sectors.md) using $\mu,\zeta$ from (Z14). The subscripts distinguish these two scalars from the exceptional area and spherical area measure here. Use

$$
 \mathcal T=\{\sigma_{\rm sec},h/4,d/16,t_*\},\qquad
 \eta=\sigma_{\rm sec}.
$$

Then items 1–5 imply the four hypotheses of the sector lemma. The sum condition on the four errors in its last hypothesis suffices for the individual bounds in item 5. Thus the inputs of §1.2 are impossible for this list.

The constants in items 1–5 do not depend on $A$. In particular the sign margins and required angular error may be fixed before choosing an annulus, even though the area budget and inner radius can be very small functions of its outer radius.

## 2. Finite angular masks

For $|h-1/2|\le1/100$, the two-step walk $T_hT$ has the following uniform estimate for $0\le g\le1$.

$$
 T_hTg(x)\le8\sqrt{\int g\,d\sigma}.
\tag{Z7}
$$

Indeed the final height has the law $h/2+(\sqrt3/2)\sqrt{1-h^2}\cos t$. The half-width exceeds $7/10$. The kernel with respect to $\sigma$ therefore has the form in (S1) with endpoints changed to those of this interval. At distance $d$ from the nearer endpoint inside the interval it is at most $2/\sqrt d$. Splitting at $d=\int g$ proves (Z7). In the case $h=1/2$ it is also at least $1/2$ throughout $(-1/2,1)$.

The following procedure uses two approximation requests for an accuracy $0<\omega\le2^{-40}$. It supplies an angular partition and a set of possible labels $Q_x$ on each cell. The partition is independent of $x$.

### 2.1. Three small rows are rare

Request an approximation at accuracy $d=(2^{-20}\omega)^2$, of resulting depth $v$. Let

$$
 s=d\,2^{-v-5},\qquad J=B_{\rm odd}(s),\qquad
 u=\frac{\omega}{2^{16}(J+1)},\qquad b\le u^2.
\tag{Z8}
$$

Here $B_{\rm odd}(s)=32L_s3^{L_s}$, $L_s=\lceil32/s\rceil$, as in (S7). For every $x$,

$$
 m\{t:\#\{i:T f_i(y(t))\le 2u\}\ge3\}<\omega .
\tag{Z9}
$$

Choose $y$ uniformly on $N(x)$ and a uniform start on $N(y)$. Take the odd return of (S7) on $N(y)$, of at most $J$ steps. Each point has marginal $T^2$ at $x$. The probability that any point misses $G$ is at most $8(J+1)\sqrt b$. The probability that either endpoint differs from its dyadic approximation, or the first lies within $s$ of a cell boundary, is at most $24\sqrt d$ by (Z7) and the strip area bound $4(2^v+1)s\le d$. Off these failures the endpoints have equal labels by their distance at most $s/2$.

For each $y$ in the event of (Z9), choose three of the small rows. Conditional on $y$, the probability that the chain meets one of those three labels is at most $6(J+1)u$. Otherwise the chain, if contained in $G$, must alternate between two labels, so its endpoints differ. The sum of the three failure bounds is below $\omega$. This proves (Z9) without any regularity assumption on restrictions to individual circles.

### 2.2. A common set of possible labels

Request an approximation at accuracy $d'=(2^{-16}u\omega)^2$, of resulting depth $v'$. Average its label indicators on caps of chord radius $p=d'2^{-v'-5}$ to obtain functions $b_i$. For each $i$ the $L^1$ error from $f_i$ is at most $2d'$, using boundary strips again. These functions have Lipschitz constant $L=4/p$. Indeed displacing the centre by $l\le p$ changes a cap only in the annulus of radii $p\pm l$, and larger shifts are harmless. The same constant works for $Tb_i$ by rotation of the averaging circle.

Choose any integer $N\ge 2^{20}L/(u\omega)$ and split the angular circle into $N$ equal half-open intervals. For interval midpoint $t_0$ put

$$
 Q_x(t)=\{i:Tb_i(y(t_0))\le u\},\quad
 r=\frac{u\omega}{2^{20}L},\quad \lambda_0=\frac{u\omega}{2^{16}} .
\tag{Z10}
$$

Use the following samples. Choose a pole $p'$ with $|p'-x|\le r$ and a height $h$ with $|h-1/2|\le r$. Carry the frame by a rotation $V$ sending $x$ to $p'$ with $\|V-I\|\le r$. The sample at $t$ is $Y(t)=V y_h(t)$. Then

$$
 \int|Tf_i(Y(t))-Tb_i(y(t_0))|\,dm(t)
 \le 8\sqrt{2d'}+L(3r+\pi/N)<u\omega/1000 .
\tag{Z11}
$$

Use (Z7) for the first term. With $Y=y$, (Z9) shows that masks of size at least three have measure less than $2\omega$. For any sample with $T_hW(p')\le\lambda_0$, the set of angles where it misses $G$ or where its label is outside $Q_x(t)$ has measure at most

$$
 \lambda_0+\frac{\lambda_0}{u}+5\omega/1000.
$$

Indeed a missed label has approximating row above $u$. Integrate that row against the indicator of the actual label and use (Z1) and (Z11). If also a specified subset of labels has total sample mass at most $\lambda_0$, require the sample to avoid it at an additional cost at most $\lambda_0$. These conclusions hold on average over a family of samples when only the bounds on the row integrals are given on average.

For a list of at most ten such samples the **raw failure set** has measure at most $3\omega$. This set includes oversized masks and all failures of membership in $G$, mask inclusion and avoidance just described. Off it, the actual labels are in a common mask of size at most two and avoid their respective forbidden sets.

### 2.3. Comparing actual samples

Use here only samples of height $1/2$ with $\|V-I\|\le d_*\le2^{-20}$. Between every ordered pair of sample circles there is a smooth increasing angular map $\Phi$ from an angle on the first circle to an angle on the second giving a unit chord, with lifts satisfying

$$
 |\Phi(t)-(t+\theta)|+|\Phi'(t)-1|\le2^{10}d_* .
\tag{Z12}
$$

Indeed the equation for the scalar product to be $1/2$ at unperturbed angles is $(1+3\cos(v-t))/4=1/2$. Its output derivative has magnitude $1/\sqrt2$ at the positive branch. The scalar product and both first derivatives change by at most $2d_*$ at fixed angles. The derivative stays above $1/2$ in modulus on the interval of radius $1/16$ about the positive branch. The mean value theorem and implicit differentiation give (Z12), using second derivatives bounded by one. The branch is unique there and equivariant under a full turn.

Suppose a state prescribes certain labels on a mask cell. For each prescribed label some fixed sample carries it throughout the cell off the raw failure set. Remove the raw failures, all their preimages under these maps and the points whose $\theta$-translate is within $2^{10}d_*$ of a partition boundary. The removed measure is at most

$$
 10^3\omega+2^{10}N d_* .
\tag{Z13}
$$

Here each inverse derivative is at most two and there are at most 100 maps. On any retained pair at step $\theta$, the prescribed label sets are disjoint. Otherwise an actual unit chord between two samples would have equal labels in $G$.

## 3. The first four requests and the graph at a pole

Make a mask at accuracy $\omega_0=2^{-60}$. Index its parameters by 0, including $N_0,r_0,u_0$ and $\lambda_0$ from (Z10). Make a second mask at accuracy $\omega_1$ given below, indexing its parameters by 1. Require $N_1\ge N_0$, which is allowed in (Z10). Put

$$
 \begin{aligned}
 M&=B_{\rm odd}(2^{-70}/N_0),&
 \mu&=\frac{2^{-60}}{M+1},&
 \omega_1&=2^{-20}\mu,\\
 B&=\min\left(2^{-20},r_0,r_1,
             \frac{2^{-90}}{N_1(M+1)^3}\right),&
 \tau_0&=\min(\lambda_0,\lambda_1,B),&
 \zeta&=2^{-16}B .
 \end{aligned}
\tag{Z14}
$$

Impose $b\le\min(u_0^2,u_1^2)$. These two masks cost four approximation requests. An odd $m_0\le M$ has $m_0\theta$ within angular distance $2^{-70}/N_0$ of a full number of turns. This follows from (S7), since chord displacement at most $s/2$ on a circle of radius $\sqrt3/2$ gives angular displacement at most $\pi s/(2\sqrt3)<s$.

### 3.1. Two outside labels cannot both be available everywhere

For every pair $i,j$ and every $x$ the coarse mask satisfies

$$
 m\{t:\{i,j\}\not\subset Q_x^0(t)\}\ge 2^{-35}.
\tag{Z15}
$$

Take two tips $x,z$ with $x\cdot z=-1/3$. Their two common unit neighbours have mutual distance one. Indeed the projection of either neighbour onto the span of $x,z$ is $3(x+z)/4$, of squared length $3/4$. They therefore form a diamond with these tips. Choose two such $z$ at distance one from each other on the latitude of height $-1/3$, whose horizontal radius is $\sqrt8/3$. The two diamonds sharing tip $x$ with the other tips joined form a spindle requiring four labels, since in any three-colouring each tip pair must agree.

All seven sites are at height at least $-1/3$ relative to $x$. Rotate jointly by a uniform rotation of operator distance at most $1/16$ from the identity. By (S5) the conditioning event has probability at least $2^{-19}$. The probability that all seven sites lie in $G$ exceeds $1/2$ by $7\cdot 2^{19}b<1/2$. Some site must then have label $i$ or $j$, and all sites have height greater than $-1/2$. By the uniform unconditioned marginals the area of these two labels in that region is at least $2^{-19}/14$. By (S1) their sum of rows on $N(x)$ has mean at least $2^{-20}/14$. Apply (Z11) to the two rows at the coarse accuracy. Wherever both labels are in the mask their approximate sum is at most $2u_0$, and everywhere it is at most two. This proves (Z15).

### 3.2. No triangle

Suppose three edges on three labels occur at $x$. Choose their samples (Z3). Denote the two outside labels by $i,j$. On every cell of the second mask of size at most two containing an outside label, choose a sample whose forbidden edge contains any triangle label in the mask. If the mask contains just outside labels choose any of the samples. Off raw failures every such chosen sample has an outside label, and the mask must contain an outside label since it escapes all three edges. The choice of sample index is fixed on the cell. On other cells assign any index for the construction below.

We must allow a cell containing **both** outside labels. Start at $t$ and use the ideal cells containing the successive $t+l\theta$, $0\le l\le m_0$. Starting at $t_0=t$, move from the sample selected for the current cell to that for the next cell by (Z12), producing angles $t_l$. For every $l$,

$$
 |t_l-(t+l\theta)|\le q=2^{10}MB .
$$

Discard all starts where one of the ideal angles is within $2q$ of any second-mask boundary. This costs at most $4(M+1)N_1q$. On the remaining starts each actual cell agrees with its ideal cell. For fixed $l$ the map from the start to $t_l$ is injective there with derivative at least $1/2$ on each branch. Indeed (Z12) bounds the derivative below by $(1-2^{10}B)^M$. If two images agreed, their ideal angles at that step would differ by at most $2q$. All preceding ideal angle pairs would be equally close, hence in the same respective cells by the discarded margins. The two starts therefore followed the same composition of increasing circle maps.

Now discard starts where an actual angle meets a raw failure of the second mask, or either actual endpoint meets a raw failure of the first mask. Finally discard starts within $q+2^{-70}/N_0$ of a first-mask boundary. The additional cost is at most

$$
 6(M+1)\omega_1+12\omega_0+2N_0(q+2^{-70}/N_0).
$$

Together the losses are less than $2^{-35}$ by (Z14). Start in the set of (Z15) outside all losses. The endpoints have outside labels in the same coarse mask, which omits at least one of $i,j$. Hence they agree. Every step is a unit chord in $G$, so the binary labels alternate along an odd chain, a contradiction.

### 3.3. The states at a square

Use the four samples avoiding $01,12,23,30$. Off the raw failures any mask must escape all four edges, meaning that it is contained in none of them. Its state is determined as follows.

* If the mask contains 4, the state is $X$ and its prescribed label is 4.
* Otherwise the mask is exactly $\{0,2\}$ or $\{1,3\}$. Call the states $D,E$ and prescribe both labels of the indicated diagonal.

Each prescribed label is carried by a fixed sample off the failures throughout the cell. Indeed choose an edge containing the other mask label, if present, and missing the one to be prescribed. With a fifth sample avoiding $\{4\}$, the only possibilities are

$$
 \{0,2\},\{0,4\},\{2,4\}
 \qquad\text{or}\qquad
 \{1,3\},\{1,4\},\{3,4\}.
$$

In this case prescribe both labels and call these the two states by the displayed grouping. Each label is again forced, using the fifth sample when needed. Two masks of the same state intersect in a prescribed label.

Apply (Z13) to the second mask. Its erasure has measure at most $10^3\omega_1+2^{10}N_1 B$. The consecutive retained states differ. Where the coarse mask also succeeds the two masks give the same state. For the case with five samples this holds because the actual samples already use both labels of the mask. With four samples the actual labels contain the full diagonal, or include 4, which suffices as well.

If there are only two states, take the odd return $m_0$ in the second diagram, now with the exact angular step. The chain misses all erasures and both endpoints can be taken in one coarse cell off both coarse failures. Indeed the cost of all exclusions is at most

$$
 (M+1)(10^3\omega_1+2^{10}N_1B)+6\omega_0+2^{-69}<1/4 .
$$

Thus an odd alternation would have equal endpoints. This rules out the fifth sample and proves (Z4). With the four samples each of the three states occupies measure greater than $2\mu$, since otherwise excluding the small state throughout the chain would cost at most $2(M+1)\mu$ more and yield the same contradiction.

In any further mask with the same four samples and erasure at most $\eta\le\mu/4$, the states still have measure at least $\mu$, provided its raw failures are included in the erasure. Indeed, on the common successful set the actual samples determine the same state. The second-mask erasure is less than $\mu/4$.

## 4. From a square to the signs

Let $T_*=\min\mathcal T$, $m_*=\#\mathcal T$. Make a third mask indexed by 2 with accuracy $\omega_2=2^{-80}\eta T_*^6$, increasing $N_2$ if necessary so that

$$
 l=1/N_2\le2^{-20}\min(T_*,\zeta).
$$

The angular width of a cell in radians is $2\pi l$. This completes the six approximation requests. For an outer radius $A$ take

$$
 \begin{aligned}
 A'&=\min(A/2,2^{-14}T_*),&
 H&=2^{-12}A'T_*,&
 \delta&=\min(H/8,r_2/2),\\
 a&=\min(B/8,\delta/16,2^{-120}\omega_2 l^{10}),&
 \lambda&=\min(\tau_0,\lambda_2).
 \end{aligned}
\tag{Z16}
$$

Use the following common upper bound on the errors in §1.2.

$$
 \beta=2^{-120}\min\left(
    u_0^2,u_1^2,u_2^2,\tau_0 l^3,\delta\lambda_2,
    \frac{\eta T_*\delta H^4}{m_*}
 \right).
\tag{Z17}
$$

The samples at distance $a$ must be usable for (Z10). In particular $a\le r_2$ by (Z16), and (Z3) covers the first two masks. Form the states in §3.3 with these four samples using mask 2. Perform the deletions in (Z13) at $d_*=a$. Also erase every cell where the **raw** failures for the four samples occupy more than a fraction $2^{-20}$ of the cell. The extra loss is at most $3\cdot2^{20}\omega_2$. This last step will be used only for antipodal separation.

### 4.1. The two latitude strips

For each $K_{ij}$ choose a point $p_{ij}$ at chord distance $A'$ from $x$, using connectedness and (Z16). Its direction in the tangent plane is $u_{ij}$. Explicitly

$$
 p_{ij}=(1-(A')^2/2)x+A'\sqrt{1-(A')^2/4}\,u_{ij}.
$$

At $z=y_{1/2+q}(t)$ with $\delta/2\le|q|\le H$, the sign of $z\cdot p-1/2$ for the inner point $p$ is the sign of $q$. At $p_{ij}$ it is the sign of $s_{ij}(t)$ whenever $|s_{ij}(t)|\ge T_*/2$. Indeed the last term in the scalar product has magnitude at least $A'T_*/4$, whereas the other terms after subtracting $1/2$ have magnitude at most $H+(A')^2$. Thus off the exceptional area in §1.2 we have the rule

$$
 q\,s_{ij}(t)<0,\quad |s_{ij}(t)|\ge T_*/2
 \quad\Longrightarrow\quad f(z)\notin\{i,j\}.
\tag{Z18}
$$

This uses only strict straddling, since the points of equal distance one correspond to scalar product $1/2$.

We need a further property of the two narrow bands $\delta/2\le |q|\le\delta$. On either side take $|q|$ uniform there. The mean of $T_{1/2+q}W(x)$ is at most $4(b+C)/\delta\le\lambda_2$, using the uniform height density $1/2$. Thus by (Z11) the mean fraction of angles where $f(y_{1/2+q}(t))$ misses the mask is at most $\omega_2/100$. The same area calculation bounds the mean fraction hitting the straddling exceptions by $4\beta/\delta$. Erase angles where on either side more than half the heights fail one or the other test. This costs less than $\omega_2$ by (Z17). In particular at each remaining $D$ or $E$ angle on **both** sides, at least half the narrow band carries a label in the respective diagonal and obeys (Z18).

At a $D$ angle with four specified magnitudes at least $\tau$, at least one of 0 and 2 must survive (Z18) on each side. A single label cannot survive on both sides since it has incident edges. Thus both edges at 0 must have one sign and both at 2 the opposite sign. The same reasoning with 1 and 3 applies to $E$. This proves (Z5).

### 4.2. A final deletion for the contact test

For each $\tau\in\mathcal T$ put $\kappa=2^{-20}\tau$. For each diagonal separately partition the angular circle into $\lceil 2\pi/\kappa\rceil$ intervals. If one such interval contains a set of remaining angles of that diagonal of measure less than

$$
 \gamma_\tau=\frac{\eta\kappa}{2^{12}m_*},
\tag{Z19}
$$

delete those angles. All these tests use the sets **before** this final deletion. The cost over all margins and both diagonals is less than $\eta/16$. Thus the total of (Z13) and all subsequent losses is below $\eta$. At every retained diagonal angle and for every requested $\tau$, the interval of radius $\kappa$ about it contains at least $\gamma_\tau$ in measure of that diagonal before this final deletion. The narrow-band property of §4.1 holds at all these angles. This proves item 1 of §1.2 by §3.3.

## 5. Common neighbours

For a pair of angles $t,v$ the vector $z=F(t,v)$ in (Z6) is the reflection of $x$ in the line through $y(t)+y(v)$. It is a unit neighbour of $y(t),y(v)$. Direct scalar products give, writing $d=v-t$,

$$
 x\cdot z=\frac4{5+3\cos d}-1,\qquad
 \left|z\cdot y'(t)\right|
 =\left|z\cdot y'(v)\right|
 =\frac{3|\sin d|}{5+3\cos d}.
\tag{Z20}
$$

Suppose $|\sin d|\ge \Delta>0$. For any of the four sample rotations $V$, and any unit vector $z'$ with $|z'-z|+a\le2^{-10}\Delta^2$, the equation

$$
 z'\cdot V y(t')=1/2
$$

has a solution $|t'-t|\le8(|z'-z|+a)/\Delta$. Indeed the first derivative in (Z20) is at least $3\Delta/8$ in magnitude, and on the indicated interval the new derivative stays above $\Delta/4$ in magnitude. Use monotonicity and the intermediate value estimate. The same assertion holds at $v$.

### 5.1. Opposite diagonals cannot be nearly antipodal

Suppose two retained angles in $D,E$ are within $\zeta$ of antipodal. Their cells $I,J$ have the two corresponding masks, each with at most $2^{-20}$ raw failure fraction. Take subintervals $I',J'$ in their interiors of radian length $l/4$, at distance at least $l$ from their boundaries, so that for all $t\in I',v\in J'$,

$$
 l\le |v-t-\pi|\le 2\zeta
$$

with appropriate lifts. For example shift the interval midpoints from the cell midpoints by $3l/2$ in opposite directions increasing the absolute deviation. Thus $\Delta=l/2$ works in (Z20) and $|F(t,v)-x|\le4\zeta<B$.

Fix $v$ and take $z'=z=F(t,v)$. For each sample the correction $t\mapsto t'$ stays in $I$ and has derivative between $1/2$ and two. Indeed $|\partial_t F|\le 10$ by (Z6), since $1+y(t)\cdot y(v)\ge1/2$. Differentiate the corrected and uncorrected equations at fixed $v$. The derivative of the corrected angle is

$$
 \frac{-\partial_t F\cdot V y(t')}{F\cdot V y'(t')}.
$$

Replacing $(V,t')$ by $(I_{\rm rot},t)$, with $I_{\rm rot}$ the identity rotation, gives ratio one. The changes to numerator and denominator are bounded by $10(a+8a/\Delta)$ and $a+8a/\Delta$, much smaller than $\Delta/8$ by (Z16). The identical bounds hold when varying $v$ and correcting it inside $J$.

Each of the two labels in a given diagonal has a prescribed sample on that entire cell off raw failures. For each label the fraction of the rectangle $I'\times J'$ lost by a corrected angle hitting such a failure is at most $2\cdot 2^{-20}(2\pi l)/(l/4)$. For more than half the rectangle the four unit neighbours in the samples thus belong to $G$ and carry the four distinct cycle labels.

The image of this good set under $F$ has area at least $2^{-16}l^3$. In fact the longitude of $F$ is $(t+v)/2$ up to a fixed multiple of $\pi$ on this rectangle, and the derivative of its height in $d$ has magnitude

$$
 \frac{12|\sin d|}{(5+3\cos d)^2}\ge3\Delta/16 .
$$

The resulting map is injective there by the monotone height and the short longitude interval. The probability area element in height and longitude is $1/(4\pi)$ times their product element. All these image points in $G$ must have label 4. By (Z4) the total area available is at most $b+(2C+b)/\tau_0$, less than $2^{-16}l^3$ by (Z17). This proves item 2.

### 5.2. Two transverse common neighbours

Use the four intervals in item 5 of §1.2. At $z=F(t,v)$ take the cap of radius $d_0=2^{-12}\tau^2$. For all its points $z'$ and all four samples, (Z20) permits corrected angles inside the indicated intervals of radius $\tau$. For any one sample, the area of points having a unit neighbour on it at an angle in a set of measure $m_0'$ is at most $4m_0'$. To see this, rotate a parametrisation of the whole unit-neighbour circle of the initial sample point around the sample pole. Both angular derivatives have length at most one. Thus the image of the restricted parameter set has normalised area at most $(2\pi)^2 m_0'/(4\pi)$. The bound follows by the area formula, or by covering the angle set by intervals and integrating the area element on the corresponding rectangles.

Outside the exceptional angles each prescribed label is available on **some** sample at a given angle. When correcting angles separately for the samples the prescribed sample can depend on the mask. Here a diagonal mask is exactly the indicated pair, so a fixed sample for each label works across the whole good part of its interval. Thus, off an area at most $16\cdot2^{-50}\tau^6+b$, the cap at $z$ must be coloured 4. The same holds for the cap at $F(t',v')$. In fact the argument bounds the area in each cap missing $G$ or label 4.

If the two centres were a unit apart, rotate them jointly by a uniform rotation of operator distance at most $d_0$ from the identity. By (S5) the probability that either image misses $G$ or label 4 is at most

$$
 2\cdot32\,\frac{16\cdot 2^{-50}\tau^6+b}{d_0^2/4}<1.
$$

This contradicts propriety on $G$, proving item 5.

## 6. Contact exclusion by four angular moves

We prove item 4. Fix $\tau$ in the list and put $\kappa=2^{-20}\tau$. Suppose the full sign pattern holds at angle $t_0$ and the three signs hold at angle $v_0$ of the same diagonal, with $|v_0-t_0-\epsilon\theta|\le\kappa$ for $\epsilon=\pm1$. On the arcs of radius $32\kappa$ about $t_0,t_0+\epsilon\theta$ the respective specified signs persist with magnitudes at least $\tau/2$, by the Lipschitz bound for cosine.

The signs at the second arc contain both edges incident at one vertex of this diagonal with the same sign. On the side of opposite height offset, (Z18) excludes all three labels on those edges. This leaves only the other diagonal vertex $i$ and 4. At the first arc the full pattern permits a choice of side leaving this same pair. Let $I,J$ be the corresponding two intervals of height offsets, each either $[\delta/2,H]$ or $[-H,-\delta/2]$. Each length is between $H/2$ and $H$. Throughout the two patches, off a set of area at most $2\beta$, all labels are in $\{i,4\}$ and all points belong to $G$. The geometry is symmetric under reflection of longitude, so write the argument with either sign $\epsilon$.

For $z\in I$, $w\in J$ the shift giving a unit chord from height $1/2+z$ to height $1/2+w$ is $\epsilon\Theta(z,w)$, where

$$
 \Theta(z,w)=\arccos
 \frac{1/2-(1/2+z)(1/2+w)}
 {\sqrt{1-(1/2+z)^2}\sqrt{1-(1/2+w)^2}}.
\tag{Z21}
$$

On $|z|,|w|\le H$ both first derivatives have magnitude at most two, $|\Theta-\theta|\le4H$, and

$$
 1\le\partial_z\partial_w\Theta\le4 .
\tag{Z22}
$$

For example, with $a_1=1/2+z,a_2=1/2+w$ put $D_0=3/4-a_1^2-a_2^2+a_1a_2$. Then $\partial_z\Theta=(a_2-a_1/2)/((1-a_1^2)\sqrt{D_0})$ and the mixed derivative is $(3/4)D_0^{-3/2}$. Use $H\le2^{-26}T_*$ and $0.49\le a_i\le0.51$.

### 6.1. An estimate on the two patches

For the first patch let $P(z,t)$ be the indicator of label $i$ at angle $t_0+t$. For the second let $Q(w,t)$ be the indicator of label 4 at angle $t_0+\epsilon\theta+t$. Write $D(z,w)=\epsilon(\Theta(z,w)-\theta)$, so $|D|\le4H\le\kappa/16$. Average each height variable independently with uniform probability on its interval, writing $\mathbb E$ for these expectations. Use ordinary radian length in the integrals in this subsection. Since valid endpoints of a unit chord in the two patches have opposite labels,

$$
 \mathbb E_{z,w}\int_{|t|\le16\kappa}
 |P(z,t)-Q(w,t+D(z,w))|\,dt
 \le 2^8\beta/H .
\tag{Z23}
$$

Indeed for fixed heights the shift preserves length. Each endpoint can be exceptional only on area $2\beta$, and $d\sigma=dt\,dz/(4\pi)$ on the first patch, similarly on the second.

Take four successive moves from the first patch to the second and back, changing heights by the pattern $z,w,z',w',z$. The total shift is

$$
 U=D(z,w)-D(z',w)+D(z',w')-D(z,w').
$$

Starting at $|t|\le8\kappa$, all steps are within the ranges in (Z23). Each intermediate angular change is a translation when the heights are fixed. Thus the expectation of the integral there of $|P(z,t)-P(z,t+U)|$ is at most $2^{10}\beta/H$.

For each $z$ restrict to $|z-z'|\ge H/10$ and to $w$ in the middle half of $J$. These events each have probability at least $1/2$. On them, as $w'$ runs over $J$, (Z22) gives a monotone function $U$ with derivative of magnitude between $H/10$ and $4H$. It vanishes at $w'=w$, so the image contains $[-\rho,\rho]$ with $\rho=2^{-10}H^2$. The pushforward density of the uniform $w'$ is at least $1/(4H^2)$ throughout this interval. Consequently

$$
 \mathbb E_z\int_{|t|\le8\kappa}\int_{|h|\le\rho}
 |P(z,t)-P(z,t+h)|\,dh\,dt
 \le2^{14}H\beta .
\tag{Z24}
$$

For $t,t'\in[-4\kappa,4\kappa]$, subdivide their difference into $m=\lceil8\kappa/\rho\rceil\le 2^{14}H^{-2}$ equal steps. In each step the change of variables to the current angle and the step length has absolute Jacobian $1/m$. By telescoping, the expected double integral of $|P(z,t)-P(z,t')|$ on this square is at most $m^2\,2^{14}H\beta$. For fixed $z$ choose the more frequent binary value $a_z$ on this interval. The double integral is twice the product of the two lengths, hence at least $8\kappa$ times the length of the minority. Thus

$$
 \mathbb E_z\int_{|t|\le4\kappa}|P(z,t)-a_z|\,dt
 \le 2^{44}\beta/H^4 .
$$

Use (Z23) to transfer this estimate to $Q(w,t)$ for $|t|\le3\kappa$, still comparing to $a_z$ and averaging independently over $z,w$. The resulting error is at most $2^{45}\beta/H^4$. Take a majority value $a_*$ of the $a_z$. Since it has probability at least $1/2$, comparison of $Q$ to $a_*$ on $|t|\le3\kappa$ costs at most $2^{46}\beta/H^4$. A final use of (Z23) gives the analogous estimate $2^{47}\beta/H^4$ for $P$ on $|t|\le2\kappa$.

### 6.2. Contradiction on the narrow bands

If $a_*=1$, all but area $2^{50}\beta/H^4$ of the second patch over $|t|\le2\kappa$ has label 4. If $a_*=0$, the first patch has this property since it has label $i$ only within the error estimate and only $i,4$ are allowed outside the exceptions.

On the other hand, in **each** patch the corresponding angle from the assumed contact belongs to the retained diagonal. By (Z19) the subarc $|t|\le2\kappa$ has at least $\gamma_\tau$ in angular measure of that diagonal before the final deletion. For each such angle at least half of the narrow band on the chosen side has a label in the diagonal. This gives area at least $\gamma_\tau\delta/8$ outside label 4 in each patch, using the height density $1/2$. Formula (Z17) gives $2^{50}\beta/H^4<\gamma_\tau\delta/8$. This proves the contact exclusion.

## 7. Arithmetic scope

The numerical choices (Z8), (Z10), (Z14), (Z16)–(Z17) are rational operations, ceilings, finite lists and integer powers. All cutoffs may be tightened dyadically. For the mask comparisons it suffices to decide inequalities of finite chart integrals as in §7 of the [spatial estimate](hadwiger-nelson-eight.md), using arithmetical comprehension at fixed complexity. One can take every angular mesh to have power-of-two size. When partitioning into intervals for (Z19) any power of two between $2\pi/\kappa$ and $4\pi/\kappa+2$ works. This preserves the asserted deletion budget.

For cell data the projected test sets and actual samples can be described by polynomial signs in spherical coordinates, or by finite chart integrals of these indicators. Even the deletion in §4.1 can use only actual label failures on the bands and violations of (Z18) there. The proof needs their area bound. It does not require constructing an arbitrary straddling set. If preferred, take the angular erasure to cover those directions where fewer than half of the heights satisfy the indicated label conditions. With dyadic cells and caps these are finite sign tests after splitting the height intervals at algebraic boundary roots. The passage from (Z23) to (Z24) has a finite number of chart variables and explicit derivative bounds. Thus none of the local statements needs an extraction of weak limits of traces or of a subsequence of connected sets.
