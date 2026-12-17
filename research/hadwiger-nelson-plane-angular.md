# Angular separation of planar five-colour roots

**Research draft.** We give a four-request version of the local argument of Benjamin Przybocki, *A finite construction of a six-chromatic unit-distance graph*, §§3–4 and Appendix B.1–B.6, pp. 3–7 and 65–84 (November 2026 manuscript). We assume a single hard field, proper off a small common exceptional set. A two-step circle estimate makes each approximation uniform over all roots. For the binary test we transport sign mass through short words of actual unit moves. For the four-cycle we prove a separation margin shared by two roots. This saves a further approximation at the scale of the margin.

The [antipodal argument](hadwiger-nelson-antipodes.md) replaces §7.2 below and drops (O3) entirely. With that modification the last angular approximation can precede the choice of the second upper distance.

## 1. Interface and numerical plan

Let $f_i$ be the indicators of five labels on a square $D$, proper at every unit pair outside a set $N$ of area at most $\eta$. Roots have distance at least five from the boundary. Write $e(t)=(\cos t,\sin t)$, $\kappa=\pi/3$, and use **radians** for all lengths of sets of angles. The circle operator $S$ uses probability $dt/(2\pi)$. An approximation request at accuracy $\beta$ asks for functions $0\le b_i\le1$ with

$$
 \int_D |f_i-b_i|\le\beta^2/100,\qquad
 \operatorname{Lip}(b_i)\le L,\qquad L\ge1 .
 \tag{O1}
$$

The number $L$ may be an upper bound supplied before the field is known. All requests concern the same $f$. In the application $f,N$ are dyadic cell data and the approximants can be piecewise polynomial.

At each root $x$ use any graph on the labels, with the following condition on its edges. For $ij$ there is an actual sample circle centred at $p$ such that

$$
 |p-x|\le r,\qquad S(f_i+f_j+1_N)(p)\le\tau.
 \tag{O2}
$$

For any given simple cycle use one such sample per edge. Label the five-cycles by their cyclic order, fixing a starting point and orientation once for each cycle. Assume that whenever a five-cycle occurs at $y$,

$$
 \int_{B(y,R_*/2)}f_i\ge\nu\quad\text{for every label }i .
 \tag{O3}
$$

The output is a partition of the cycle occurrences into two levels of classes. In each class on level $j$, two roots cannot have distance in $[a_j,b_j]$.

* Level 1 has one class per labelled triangle, one per labelled four-cycle and five per labelled five-cycle. In the last case specify a rare diagonal, breaking ties arbitrarily. There are at most $10+15+5\cdot 12=85$ classes.
* Level 2 has one class per labelled five-cycle, when all its diagonals have large mass, giving at most 12 classes.

One may choose $0<a_j<b_j$ **after** $b_j$ is known. For each class in each square of diameter below $b_j$, one square of half-side $a_j$ about any representative covers all its roots there. Thus the count precedes the choice of $a_j$. The mass floor $0<\nu\le1$ may be specified after $R_*$ is known.

### 1.1. The four requests

Let $\mathcal P(t)$ denote the least power of two at least $t\ge1$. In each request write $J_j=\mathcal P(64L_j/\beta_j)$, with the one optional enlargement below. Use

$$
 b_*=2^{-1024},\qquad
 K(v)=2^{128}v^{-16}\quad (0<v\le1/2),\qquad
 \beta_0=2^{-4096}.
 \tag{O4}
$$

Make request 0 at $\beta_0$. Set

$$
 q(a)=\frac{2^{-4096}a}{J_0},\qquad
 P=2^{12}J_0,\qquad \mu=2^{-16P}.
 \tag{O5}
$$

Each of requests 1, 2, 3 uses the following rule given its desired raw angular error $\varepsilon_j$.

$$
 \begin{aligned}
 J_*&=2^{1030},&
 u_j&=\frac{q(2^{-20}\varepsilon_j/J_*)}{128},\\
 \beta_j&=2^{-30}u_j\varepsilon_j,&
 R_j&=\frac{\beta_j}{4 L_j}.
 \end{aligned}
 \tag{O6}
$$

For $j=1,2$ define a reference margin after that request by

$$
 v_j=2^{-16}/J_j,\qquad z_j=2^{-20}v_j/K(v_j).
 \tag{O7}
$$

Make request 1 with $\varepsilon_1=2^{-60}\mu^2$. Set

$$
 \begin{aligned}
 &c=2^{-8}z_1,\qquad v_A=2^{-24}\mu,\qquad m_A=2^{-24}\mu^2,\\
 &b_1=\min\left(b_*,R_1/4,\frac{2^{-24}c v_A^2}{K(v_A)^2}\right),\qquad
 p_0=\frac{2^{-24}c m_A}{K(v_A)} .
 \end{aligned}
 \tag{O8}
$$

Choose $a_1$. Set

$$
 \begin{aligned}
 &m=q(a_1)/8,\qquad J_M=\mathcal P(2^{24}/(c v_A a_1)),\\
 &E_4=2^{-60}\min(\mu^2,z_1,p_0 m_A/J_M,c a_1m_A).
 \end{aligned}
 \tag{O9}
$$

Make request 2 with $\varepsilon_2=2^{-60}m^2$. Set

$$
 \begin{aligned}
 &v_S=2^{-36}m,\qquad B=2^{-32}m/J_2,\\
 &w=\min\left(z_2/128,\frac{2^{-20} B}{K(v_S)^2}\right),\qquad b_2=w/128.
 \end{aligned}
 \tag{O10}
$$

Choose $a_2$ and then $\nu$ using $R_*=a_2 w/128$. The same conclusions hold for $R_*=a_2w/100$. Define

$$
 \begin{aligned}
 &E=\min(E_4,m/64,2^{-24}\nu,2^{-24}w),\qquad
 v=\min(v_1,v_2,v_A,v_S),\\
 &\gamma=2^{-36}m,\qquad \chi=2^{-16}E,\qquad
 \omega=\frac{2^{-16}\gamma\chi}{K(v)} .
 \end{aligned}
 \tag{O11}
$$

Make request 3 with $\varepsilon_3=2^{-16}\chi\omega$. Enlarge $J_3$ to at least $\mathcal P(1/w)$ if needed. This finishes the requests. With $J=J_3$ take

$$
 \begin{aligned}
 d_f&=\frac{\chi}{8 J K(v)},\qquad
 \tau=\min_{0\le j\le3}\beta_j,\\
 r&=\min\left(\frac{\beta_0}{L_0},\min_{1\le j\le3}\frac{R_j}4,
       \frac{2^{-130}\chi}J,d_f,\frac{q(a_1)}{2J},\frac{R_*}{16}\right),\\
 \eta&=\min\left(\tau^2,2^{-20}\gamma d_f^2,\nu/16\right).
 \end{aligned}
 \tag{O12}
$$

Smaller positive $r,\tau,\eta$ work. All the operations from (O4) to (O12) except forming $\mu$ have fixed polynomial cost in the scalar bounds and their reciprocals. For example with inputs, supplied $L_j$, $\mu$ and all needed reciprocals bounded by $X\ge2^{4096}$, the remaining sizes and reciprocals fit $X^{2^{30}}$. This follows by adding exponents for products, using $\mathcal P(t)\le2t$ and $K(v)\le Xv^{-16}$. A bound can be used as soon as its own inputs have been supplied.

## 2. Three elementary estimates

### 2.1. Smoothing twice

For $0\le g\le1$ and centres with the necessary margin,

$$
 S^2g(x)\le 3\sqrt{\int_D g}.
 \tag{O13}
$$

Remove angle pairs with $|\sin(t-s)|<\lambda$, of probability at most $2\lambda$. On the rest the sum $x+e(t)+e(s)$ has area density at most $1/\lambda$ by its Jacobian and multiplicity at most two. Take $\lambda=\sqrt{\int_D g}$, with the zero case by taking arbitrarily small positive $\lambda$ and the case $\lambda\ge1$ immediate. In particular, for $g=f_i$ the row $Sf_i(x+e(t))$ has mean absolute error at most $\beta_j$ from $Sb_i(x+e(t))$ for each request. At a sample point $p+e(t)$ of label $i$ off $N$, propriety gives $Sf_i(p+e(t))\le S1_N(p+e(t))$. Its integral over just these angles, in probability, is at most $3\sqrt\eta$.

### 2.2. A starting interval

Fix two labels, or three split into two nonempty groups. Suppose that outside a set of angular length at most $2^{-4096}$ the directions at $x$ have one of two signs, with **every** label of the indicated group represented off $N$ by one of at most five actual samples at distance at most $\beta_0/L_0$ from $x$. The choice of sample can vary with direction and label. Assign arbitrary signs elsewhere. There is an interval in the equal $J_0$-partition of the circle on which one sign occupies relative length at least $1-2^{-2048}$.

Indeed a Moser spindle can be placed at offsets of norm at most $\sqrt3$. Use the origin and tips $(\sqrt{11}/2,\pm1/2)$ and for each tip $p$ the points $p/2\pm J^\perp p/(2\sqrt3)$, where $J^\perp$ is the positive quarter turn. Each diamond forces the tip and origin to agree in any proper three-colouring, while the tips are neighbours. Translate uniformly in $B(x,1/8)$. The probability all seven sites miss $N$ exceeds $1/2$ by (O12). A proper placement must use one of any two specified labels. The area of those labels in $B(x,2)$ is therefore at least $\pi/(128\cdot7)$ by the seven marginal density bounds. The area density of a sum of two independent uniform unit vectors at radius $s$ is

$$
 \frac{1}{\pi^2 s\sqrt{4-s^2}}\ge\frac1{2\pi^2},\qquad 0<s<2,
$$

by the two inverse branches and their Jacobians. Thus for one of the specified labels $i$ the angular mean of $Sf_i(x+e(t))$ exceeds $2^{-14}$. Apply this to two of the labels in the two groups.

The cells meeting $\{Sb_i(x+e(t))\ge2^{-16}\}$ have total probability at least $2^{-16}$ using request 0. The approximating row is at least $2^{-17}$ throughout them by the chosen mesh. On these cells a sign requiring $i$ can occur only on total probability at most

$$
 2^{-4096}+5\cdot 2^{17}(2\beta_0+3\sqrt\eta).
$$

This uses (O13), the sample displacements and the sum over the five samples. Dividing by $2^{-16}$ proves the claim by averaging.

### 2.3. Moving two summands

For $|\sin(t-s)|\ge v'>0$, $v'\le1/2$, let $T_h(s,t)=(s',t')$ be the branch near $(s,t)$ with

$$
 e(s')+e(t')=e(s)+e(t)-h,\qquad |h|\le (v')^2/100 .
 \tag{O14}
$$

The solution angles are given by $\arg z\pm\arccos(|z|/2)$ for $z$ the right side. The determinant at the solution is at least $v'/2$ in magnitude. Indeed its square is $|z|^2(1-|z|^2/4)$, changing by at most $5|h|$. In lifts, the derivatives through order four with respect to input angles and shift components are bounded by $2^{32}(v')^{-7}$, also for a directional shift of unit speed. To check this, each implicit differentiation solves against two tangent columns with inverse norm at most $4/v'$ for maximum coordinate size. The bounds $A_j$ for the first three derivative orders can be taken as $4/v',256/(v')^3,2^{16}/(v')^5$. For order two and three the right sides are bounded respectively by $1+2A_1^2$ and $1+6A_1A_2+2A_1^3$. For order four use $1+8 A_1 A_3+6 A_2^2+12 A_1^2 A_2+2 A_1^4$ before multiplication by $4/v'$.

Consequently displacement, first derivative error from the identity and all Taylor remainders after linearisation in $h$ through one angular derivative are bounded respectively by $K(v')|h|$, $K(v')|h|$ and $K(v')|h|^2$. With $h=dH$, $|H|=1$, the first coordinate has velocity

$$
 V_H(s;t)=-H\cdot J^\perp e(s)-(H\cdot e(s))\cot(t-s).
 \tag{O15}
$$

This follows by projecting the differentiated equation onto $e(t)$. For a unit move from a point of angle $t$ on one sample circle to another, the two branches are

$$
 A_z^\pm(t)=\arg(e(t)+z)\ \pm\arccos(|e(t)+z|/2)
 \tag{O16}
$$

with $z$ the first centre minus the second. At zero they are $t\pm\kappa$. The same derivative bounds with $v'=1/2$ hold for $|z|\le 1/1024$ since the input at zero has determinant $\sqrt3/2$ in magnitude. In particular the derivatives through order four are at most $2^{40}$. All lifts in these local calculations use the continuous branches from zero.

## 3. Binary separation by interval transport

Suppose $0<a\le |y-x|=d\le b_*$, where the two centres have distance at least four from the edge of $D$. At each root split the circle into $J'$ equal cells and select one of at most five actual samples on each cell. Outside a set of length $q(a)$ at each root suppose these selected points lie off $N$ and have one of the same two labels at both roots. Suppose the centre errors are at most $r'$ with

$$
 r'J'\le q(a),\qquad r'L_0\le\beta_0.
 \tag{O17}
$$

This is impossible. In particular we may take one sample per root with centre error zero and $J'=1$.

### 3.1. The ideal words

Use the actual binary signs on the selected samples, assigning an arbitrary sign to the errors. Write $y-x=d e(\phi)$. For ideal moves between the circles centred exactly at $x,y$ put $R(t)=t+\kappa$ and define

$$
 F=R^{-2} A_{y-x}^{+} A_{x-y}^{+},\qquad
 F_j=R^j F R^{-j},\qquad j=-2,0,2,
 \tag{O18}
$$

with composition from right to left. Each word uses an even number of at most eight unit moves, beginning and ending at $x$. The expansion in lifts is

$$
 \begin{aligned}
 &F_j(t)=t+\frac{2d}{\sqrt3}\sin(t-\phi-j\kappa-\pi/6)+\mathcal R_j(t),\\
 &\max_{0\le l\le2}\|\mathcal R_j^{(l)}\|_\infty\le 2^{224}d^2 .
 \end{aligned}
 \tag{O19}
$$

Indeed differentiating $A_{d e(\phi)}^+(t)$ at zero gives $-\sin(t-\phi)-\cos(t-\phi)/\sqrt3$, and the two moves give the difference of this expression at $t+\kappa$ and $t$. For the remainder use (O16). In a derivative through order four of the two-move composition there are fewer than $2^{12}$ products of at most five factors bounded by $2^{40}$, by the product and chain rules. The extra rotations are translations in lifts. Since the three phases differ by $2\pi/3$, the maximum sine and maximum cosine are each at least $1/2$. It follows that

$$
 \begin{aligned}
 &\max_j(F_j(t)-t)\ge d/4,\qquad \max_j(F_j'(t)-1)\ge d/4,\\
 &|F_j(t)-t|,\ |F_j'(t)-1|,\ |F_j''(t)|\le 2d .
 \end{aligned}
 \tag{O20}
$$

### 3.2. Why the ideal words transport actual sign mass

Let $A$ be either sign set at $x$. For every arc $I$ and every word (O18),

$$
 |F_j(I)\setminus A|\le
       \sup_I F_j'\, |I\setminus A|+e_0,\qquad e_0=2^{224}q(a).
 \tag{O21}
$$

For the single move $R$ the same statement holds with the output sign reversed. Here and below arc lengths count a whole period at most once.

For a starting angle take the ideal successive angles, and for each step use the actual branch (O16) with centres from the cells of the two ideal angles. Omit starts whose ideal intermediate angles, including the endpoints, are within $2^{160}r'$ of any boundary of their respective cells. Each one-step derivative, actual or ideal, lies between $1/2$ and two by (O16), (O4) and (O17). Thus the omitted length is at most $9\cdot 2^8\cdot2^{161}r'J'$. Ignore also the finitely many exact boundary hits.

The actual angles in this construction differ from the ideal ones by at most $2^{50}r'$. A step at fixed input changes by at most $2^{41}r'$ and preceding errors grow by at most two. Within any fixed sequence of cells the derivatives of the partial moves differ from their ideal values by at most $2^{110}r'$. This follows by comparing the products of at most eight derivatives, each differing by at most $2^{40}(2^{50}+2)r'$. In particular actual angles use exactly the selected cells.

Each actual partial move is injective on the remaining starts. If two outputs coincide, the ideal angles at that step differ by at most $2^{51}r'$. Each pair of preceding ideal angles then differs by at most $2^{59}r'$ by the inverse bounds. They therefore use the same cells for the entire prefix and hence the same composition of increasing degree-one circle maps. This forces equality of the starts. Consequently rejecting hits of any of the sign exceptions by the actual angles costs at most $9\cdot2^8 q(a)$ more in length, using the lower derivative bound $2^{-8}$ for each partial word. On every surviving start signs alternate at all moves by propriety.

For the starts in $I\cap A$ remaining after these deletions, the actual end image lies in $A$ and within distance $2^{50}r'$ of $F_j(I)$. Its length is the integral of the actual derivative by the injectivity just proved and the derivative formula on each piece. At most $2^{51}r'$ lies outside the ideal interval. The derivative comparison and the total deletions now give (O21), including the reversed version for $R$. This argument does not assume continuity of the sampled colours in angle.

### 3.3. Enlargement and travel

By §2.2 there is a starting interval $I_0$ of length $\ell_0=2\pi/J_0$ with relative error at most $2^{-2048}$ for a sign $A$. As long as the length is below $1/128$, apply an $F_j$ with derivative at least $1+d/4$ at the midpoint. By (O20) the length grows at least by $1+d/8$. Stop at $I_n$ with length in $[1/128,3/256]$. The logarithmic derivative varies by at most $4d|I_l|$ on each preceding interval. Thus the product of the successive maximum to minimum derivative ratios is at most

$$
 \exp\left(4d\sum_{l<n}|I_l|\right)\le\exp(32 |I_n|)<2.
$$

Divide (O21) by the new length at each step. The relative error in $I_n$ is at most $2(2^{-2048}+8e_0/(d\ell_0))<2^{-2046}$ by the geometric sum.

Next choose the word moving the right endpoint forward by at least $d/4$ at each step. Stop upon covering one full turn, after at most $32/d$ moves of this kind. All prefix and suffix derivative products lie in $[2^{-256},2^{256}]$ by (O20), so every moved interval has length at least $2^{-263}$. Select the initial one and then the first interval where the right endpoint has advanced at least $2^{-264}$ since the last selection. Include the final interval. Successive selected right endpoints are at most $2^{-264}+2d<2^{-263}$ apart, hence these at most $2^{268}$ intervals cover the circle. Each has error length at most

$$
 2^{256}(2^{-2046}+32 e_0/d)
$$

by (O21). This gives $|A^c|<1/2$. Applying the reversed (O21) to the full period for $R$ gives $|A|\le |A^c|+e_0$, a contradiction.

## 4. Finite angular masks

For $j=1,2,3$ at $x$, on each equal $J_j$-cell with midpoint $t_0$ put

$$
 Q_x^j(t)=\{i:Sb_i(x+e(t_0))\le u_j\},
 \tag{O22}
$$

using request $j$. Take up to ten samples with centres within $R_j$ of $x$ and with the leakage bound of (O2). Outside a **raw error** set of length at most $\varepsilon_j$, the mask has size at most two, every sampled point is outside $N$, and each has a label in the mask avoiding its forbidden pair.

### 4.1. Proof of the raw error bound

First consider three small rows $Sf_i(x+e(t))\le2u_j$. Omit the angles with $S1_N(x+e(t))>u_j$, costing at most $6\pi\sqrt\eta/u_j$ by (O13). At each remaining such angle the circle centred at $x+e(t)$ is binary for the complementary pair up to length $2\pi\cdot7u_j$. By (O6), $2\pi\cdot7u_j<q(a)$ for $a=2^{-20}\varepsilon_j/J_*$. In any of $J_*$ equal arcs and for any one pair, two such centres must have distance less than $a$ by §3, since all chord distances there are below $b_*$. The corresponding angular span is at most $2a$. Summing over arcs and ten pairs bounds the total outside the omitted set by $20J_*a$. Thus the length of angles with three small rows is at most

$$
 6\pi\sqrt\eta/u_j+20J_*a .
 \tag{O23}
$$

The mean absolute difference between $Sf_i(p+e(t))$ and the row used in (O22) is at most $2\beta_j$ for all $|p-x|\le R_j$ by (O13) and $L_j(R_j+\pi/J_j)$. With $p=x$ this adds at most $10\beta_j/u_j$ in probability to the estimate for oversized masks. For each actual sample, the leakage costs at most $\tau$ in probability. At all remaining points of its label $i$ the raw row has integral at most $3\sqrt\eta$, by §2.1. Thus a failure of membership in the mask costs at most $5(2\beta_j+3\sqrt\eta)/u_j$ in probability per sample. Multiplying these probability bounds by $2\pi$ and adding the earlier cap bounds gives less than $\varepsilon_j$ by (O6) and (O12).

### 4.2. The state determined by a mask

Outside raw errors the mask is contained in no edge of the chosen cycle. Apply these rules to any cell satisfying that condition, with a nonempty mask of size at most two.

* For a triangle choose a sample whose forbidden pair contains any triangle label in the mask. There can be at most one. If there is none, choose any of the three. This sample uses one of the two outside labels off the raw error.
* For a four-cycle with diagonals $U,V$ and outsider $X$, the state group is $\{X\}$ if $X$ occurs, and otherwise the full diagonal $U$ or $V$ present in the mask.
* For a five-cycle in cyclic order modulo five, the state is some $i$ and the group is $D_i=\{i,i+2\}$, exactly the mask.

For either of the last two rules and each group label, a **fixed** sample on the cell carries that label off the raw error. Choose an edge containing the other mask label and avoiding the desired one, or any edge avoiding the desired label for a singleton. At a four-cycle the singleton must be the outsider. Distinct state groups require at least three labels together. Hence wherever two masks both contain all the actual sample labels and both rules succeed, the states agree. This applies also to two roots compared through a common mask containing both sets of samples.

### 4.3. Fine good directions

Use $j=3$ for a four- or five-cycle. Remove cells in which raw error has fraction greater than $\omega$. Remove boundary trims of angular width $\chi/J$ on both ends of every cell. Remove raw errors and their preimages under all positive branches (O16) between the at most five actual samples. Finally remove all six rotations by multiples of $\kappa$ of these deletions. Denote the remaining set by $G_x$. Its missing length is at most

$$
 6(\varepsilon_3/\omega+2\chi+51\varepsilon_3)<E.
 \tag{O24}
$$

The set is invariant under $t\mapsto t+\kappa$. Groups at consecutive angles there are disjoint. Indeed the positive unit branch between the two prescribed samples is within $2^{41}r<\chi/J$ of that rotation, so its endpoint is in the required cell and off raw error. A shared label would give equal colours at a unit pair outside $N$.

For $t\in G_x$ and any $s$ with $|\sin(t-s)|\ge v$, a label $i$ in the state group satisfies

$$
 \frac{1}{\pi d_f^2}\int_{B(x+e(t)+e(s),d_f)} f_i\le\gamma .
 \tag{O25}
$$

Indeed take its prescribed sample at $p$. Any point in this disk can be written $p+e(t')+e(s')$ with $|t'-t|\le K(v)(d_f+r)<\chi/J$ by (O14). The shift is less than $v^2/100$. If $t'$ avoids raw error and the target is off $N$, the target cannot have label $i$. The bad $t'$ have length at most $2\pi\omega/J$ on the cell. For each fixed $t'$ the allowable $s'$ occupy at most $2\pi d_f$ by the chord bound. The sum map has area Jacobian at most one. Thus the failed fraction is bounded by

$$
 \eta/(\pi d_f^2)+4\pi\omega/(Jd_f)<\gamma
$$

by (O11)–(O12). The same disk radius works for all the tests, allowing common translations. In particular if at most five such exclusions at a point cover all labels, they are impossible. If they force a single label at each of two unit-separated points, a common shift avoiding $N$ and the eight failed exclusions gives the same contradiction whenever the forced labels agree.

### 4.4. Two classes already separate

For two triangle roots at distance in $[a_1,b_1]$, use the cell choices of §4.2, assigning an arbitrary one of the samples in invalid cells. This gives §3 for the complementary pair with $J'=J$, $r'=r$, since $\varepsilon_3<q(a_1)$. A five-cycle is of rare type $i$ if state $i$ has length less than $m$ on $G_x$. For two roots with the same rare type, relabel it as 4. Each remaining group meets $\{2,3\}$. Choose its prescribed sample for such a label on each corresponding cell and arbitrary sample indices elsewhere. The failure length is at most $m+E<q(a_1)$. Again §3 rules out distances in $[a_1,b_1]$.

## 5. Diagonal masses and a common rotation margin

### 5.1. A lower bound for each diagonal at a four-cycle

Both diagonals have length at least $\mu$. Suppose one diagonal has length less than $\mu$ on $G_x$. Write $D'$ for the other diagonal. Give $\{X\},D'$ opposite signs and fill the errors arbitrarily. Outside length $\mu+E$ their labels are represented by samples, so §2.2 gives an interval of relative impurity $2^{-2048}$.

Let $\lambda=\arccos(5/6)$. The sign must flip at this shift, except on length at most $12(\mu+E)$. Indeed take $t,t+\lambda$ and all their rotations by multiples of $\kappa$ using the two surviving groups. The signs alternate at each $\kappa$-step. If the signs at $t$ and $t+\lambda$ agreed, the three points

$$
 x+e(t+2l\kappa)+e(t+\pi+\lambda+2l\kappa),
 \qquad l=0,1,2
 \tag{O26}
$$

would each be sums of directions of opposite groups. They form an equilateral unit triangle since the radius is $2\sin(\lambda/2)=1/\sqrt3$. Their summands have determinant of magnitude $\sqrt{11}/6$. By (O25) a common translation leaves only the two labels of the rare diagonal at all three vertices outside $N$, since $9\gamma+3\eta/(\pi d_f^2)<1$. This is impossible.

There is an odd integer $n$, $|n|\le 2^{8P}$, with $n\lambda$ within $2\pi/P$ of a full number of turns. Indeed $e^{i\lambda}=(5+i\sqrt{11})/6$ is not a root of unity, since otherwise $2\cos\lambda=5/3$ is a rational algebraic integer. Pigeonholing the first $P+1$ even multiples gives a signed $1\le |j|\le P$ with $2j\lambda$ congruent to $\delta\in(0,2\pi/P]$. Then $\delta\ge6^{-2P}$ by subtracting one from the corresponding complex power, clearing the denominator and bounding the nonzero numerator in $\mathbb Z[i\sqrt{11}]$. Take $n=1-2j\lfloor\lambda/\delta\rfloor$. The sign must therefore flip over an angular shift at most $2\pi/P$, except on length at most $12\cdot2^{8P}(\mu+E)$. This is less than one hundredth of the starting interval length $2\pi/J_0$. That interval overlaps its translate on more than $99/100$ of itself, contradicting the impurity bound.

### 5.2. A margin for angles even at different roots

For four-cycle roots $x,y$ of the same type at distance at most $b_1$ (possibly identical), a good direction at $x$ of a diagonal $D'$ and one at $y$ of that same diagonal cannot be within $z_1$ of separation $\pm\kappa$. For a five-cycle with all five states of length at least $m$, the same statement at the **same** root holds for any diagonal with margin $z_2$.

Use $j=1$ in the first case, $j=2$ in the second. The coarse mask at $x$ contains all the samples of both roots off its raw errors, since $b_1+r\le R_1$ in the two-root case. Wherever both fine diagrams are good and this coarse mask succeeds, all their states agree by §4.2. In the first case this gives disagreement or erasure on length at most $\varepsilon_1+2E$.

Take a disjoint reference diagonal, the other diagonal for a four-cycle and an adjacent state for a five-cycle. It has length at least $l_*=\mu$ or $m$ at $x$. The union of coarse cells of its state has length at least $l_*-\varepsilon_j-E$. On that union the total missing length of simultaneous good reference directions at both roots is at most $\varepsilon_j+2E$. Thus one coarse cell has simultaneous relative purity at least $99/100$ by (O8)–(O11).

Suppose the forbidden directions are $b,d$. Put $W=x-y+e(b)-e(d)$ and $u=\arg W$. Then $\big||W|-1\big|\le 2z_j$. On the middle half of the reference cell take $s$ with

$$
 \min(|\sin(s-b)|,|\sin(s-d)|,|\sin(s-u)|)\ge 8v_j .
$$

This removes length at most $200v_j$, leaving at least one third of the cell in at most seven intervals. Apply (O14) to $(s,u)$ with shift $e(u)-W$. The first output $s'$ stays in the cell with $|s'-s|<v_j$, derivative in $[1/2,2]$, and satisfies

$$
 |W+e(s)-e(s')|=1 .
$$

The $1/100$ missing fraction and its pullbacks across the at most seven intervals remove at most $15/100$ of the cell. Take $s$ good at $x$, $s'$ good at $y$, both of the reference group. At the two unit neighbours $x+e(s)+e(b)$ and $y+e(s')+e(d)$, both disjoint diagonals are excluded up to (O25), since both determinants exceed $v$. A common translation would give equal labels outside $N$. This proves the margin.

## 6. Returning into a four-cycle gap

Suppose $y=x+dH$ with $|H|=1$, $a_1\le d\le b_1$ are two roots of the same four-cycle. Write again $U,V$ for the diagonals and $X$ for the outsider.

### 6.1. A gap and two auxiliary arcs

At $x$ mark a cell in the equal $J_M$-partition for a diagonal if its good directions of that diagonal occupy fraction at least $p_0$. Let $S_U,S_V$ be the respective closed unions. Both are nonempty since $2\pi p_0<\mu$. With $\Delta=2\pi/J_M$ each lies at distance at least $z_1-2\Delta>z_1/2$ from its own $\kappa$-rotation by §5.2. There is a gap of length at least $z_1/10$ in their union. If the two sets are within $z_1/10$, rotating a close pair leaves an interval of this length clear of both by the self-separations. Otherwise take the interior of a shortest joining arc.

Take a whole component gap of at least this length. For an interval $I$ inside it, the length of good diagonal angles at $x$ satisfies

$$
 |\{s\in I\cap G_x:\text{diagonal at }s\}|
    \le 2p_0(|I|+2\Delta).
 \tag{O27}
$$

Indeed only unmarked cells meet the interior of the gap. Its length cannot exceed $4\kappa/3$, since an interval of that length overlaps its $\kappa$-translate on length $\kappa/3$, more than twice $E+2p_0(4\kappa/3+2\Delta)$. This would give two good outsider directions a step apart.

One endpoint $a$ of the gap has $|H\cdot e(a)|\ge c$. The sine of the gap length is at least $z_1/20$ because the length is at most $4\pi/9<\pi/2$. It is bounded above by the sum of the magnitudes of the projections of the two endpoint directions on $H$. Take a diagonal $D'$ marking a cell incident to $a$, and denote the opposite diagonal by $D''$. On the first interval of length $z_1/100$ inside the gap there is a good $X$-direction by (O27). Its rotation through $\kappa$ is a good $D''$-direction since it cannot be $X$ or, by §5.2 applied to a marker in the incident cell, $D'$. Thus at $y$ any good diagonal within $z_1/10$ of $a$ must be $D'$ by the **two-root** margin.

Choose two short arcs $I_1,I_2$ with good $D''$ length at least $m_A$ each at $x$. Use the equal $2^{12}/\mu$-partition, writing $l=\mu/2^{12}$. Discard cells within $16l$ of $a$ modulo $\pi$. After choosing the first arc discard also cells within $16l$ of it modulo $\pi$. The total removed length is at most $224l<\mu/2$, so averaging gives the claimed choices. All sines between either arc and $a$, and between the arcs, have magnitude at least $8v_A$. The good $D''$ length on either arc at $y$ is at least $m_A/2$ by §5.2 and $\varepsilon_1+2E<m_A/2$.

### 6.2. Two changes of centre

For $t\in I_1$, $t'\in I_2$ the velocity difference

$$
 V_H(a;t)-V_H(a;t')
  =-(H\cdot e(a))\frac{\sin(t'-t)}{\sin(t-a)\sin(t'-a)}
$$

has fixed sign. Exchange the arcs so it points into the gap. With $s$ in the incident marked cell instead of $a$, the same sign and magnitude at least $c v_A$ persist by $\Delta\le 8 c v_A a_1/2^{24}$. Choose a good $D'$-angle $s$ there and a good $D''$-angle $t$ in $I_1$ so the first output $b$ of $T_{dH}(s,t)$ is good at $y$. For fixed $t$ this first coordinate has derivative between $1/2$ and two in $s$ by (O14) and (O8), so the loss for this choice is at most $2E<p_0\Delta$. Write the second output as $g$. The common sum

$$
 x+e(s)+e(t)=y+e(b)+e(g)
$$

cannot have $b$ of outsider type because the two $x$-groups already exclude all four cycle labels by (O25). Here and below (O8) ensures determinants of output directions exceed $v_A$ by the original sine margins and the displacement bound $K(v_A)d$. Also $|b-a|\le\Delta+K(v_A)d<z_1/10$. Thus $b$ has type $D'$ at $y$.

For $t'$ in $I_2$ put $(s',t'')=T_{-dH}(b,t')$. Write $K_A=K(v_A)$. Then

$$
 \begin{aligned}
 |s'-s-d(V_H(s;t)-V_H(s;t'))|&\le4K_A^2d^2,\\
 \left|\frac{ds'}{dt'}+d(H\cdot e(b))\csc^2(t'-b)\right|&\le K_A d^2 .
 \end{aligned}
 \tag{O28}
$$

For the first line apply the first-order estimate twice and use $|b-s|\le K_A d$ with $|\partial_s V_H(s;t')|\le K_A$ throughout the short change of first argument. The second is the differentiated return estimate. By (O8), $4K_A^2d\le c v_A/16$ and $|H\cdot e(b)|\ge c/2$. Thus $s'$ lies strictly inside the gap, since the initial deficit is at most $\Delta<c v_A d/100$ and the displacement from $a$ is at most $\Delta+2K_A d<z_1/10$. Its derivative has constant sign and magnitude at least $cd/4$. The image of $I_2$ lies in an interval of length at most $4K_A d$ inside the gap.

For the good $D''$-angles $t'$ at $y$, the first outputs have length at least $c d m_A/8$. After removing $E$ we still have more than $2p_0(4K_A d+2\Delta)$ by (O8)–(O9). Some $s'$ is therefore a good outsider by (O27). But now $y+e(b)+e(t')=x+e(s')+e(t'')$ excludes all five labels by (O25). This proves four-cycle separation. In these two transports only the **first** output needs to be good.

## 7. A five-cycle with large diagonal masses

Assume every state at $x$ has length at least $m$ on $G_x$. A $\kappa$-step of good angles changes the index by $\pm1$ modulo five, since the groups are disjoint. We first show that spatially close directions of adjacent states limit the total length of steps between those states.

### 7.1. A bound on steps after contact

Suppose adjacent states $i,j$ occur at good angles $a_i,a_j$ both within $w$ of $a$. For each $l=i,j$ there is a sample circle with centre $p_l$ within $2w$ of $x+e(a)$ satisfying

$$
 S\left(1_N+\sum_{k\in D_l} f_k\right)(p_l)\le 2^{-20}m .
 \tag{O29}
$$

Indeed average $p_l$ on $B(x+e(a_l),d_f)$. For the two labels apply (O25) outside directions $s$ with $|\sin(s-a_l)|<v$, of probability at most $2v$. For $N$ use its total area at each $s$. The average is at most $2v+2\gamma+\eta/(\pi d_f^2)<2^{-20}m$. Use $d_f\le w$. Denote these two new sample circles by $g_i,g_j$.

Consider all $t\in G_x$ making the step $i\to j$ at $t,t+\kappa$. Discard either angle in the raw errors of mask 2, at cost at most $2\varepsilon_2$. Hence the coarse states there are $i,j$. Discard either angle within $B$ of a coarse boundary or with absolute sine relative to $a$ below $8v_S$, at cost at most $4J_2 B+256v_S$. Take the exact unit move from $g_j$ at $t$ to $g_i$ at

$$
 t'=A^+_{p_j-p_i}(t).
$$

It differs from $t+\kappa$ by at most $2^{42}w<B/8$, with derivative between $1/2$ and two. The failures of the two requirements (O29), meaning membership in $N$ or either forbidden label on the corresponding circle, cost at most $6\pi\,2^{-20}m$ after pullback.

At the first endpoint $p_j+e(t)$, exclude also the two labels of $D_i$. For each take the coarse prescribed sample at $p$ near $x$. The endpoint has the form

$$
 p_j+e(t)=p+e(\widehat t)+e(s)
$$

by applying (O14) to $(t,a)$ with shift $p+e(a)-p_j$. This shift is at most $3w$ since $r\le d_f\le w$. The corrected angle differs by at most $3K(v_S)w<B/8$ from $t$, so the cell does not change. Off the pulled-back raw errors both labels are excluded by propriety. The same argument at $p_i+e(t')$ with $(t',a)$ excludes $D_j$ there. The angle stays in the coarse cell of $t+\kappa$. For clarity, at each end the corrected angle map for a fixed sample is defined on the two arcs with absolute sine at least $v_S$ before excluding boundary strips. On each its derivative is in $[1/2,2]$ by (O14), and it is injective modulo a full turn by closeness to the identity on arcs of length at most $\pi$. For all five prescribed samples and the additional branch to $t'$ the total pullback cost at both ends is at most $60\varepsilon_2$.

Both endpoints would now carry the sole label outside $D_i\cup D_j$ at an actual unit pair outside $N$. Thus the length of this oriented step is at most

$$
 62\varepsilon_2+4J_2 B+256v_S+6\pi\,2^{-20}m<m/20 .
$$

The reversed step has the same bound. In particular, contact within one window of radius $w$ bounds all steps between the two indices in either orientation by $m/10$ in total.

### 7.2. The six windows

Suppose $y=x+dH$, $a_2\le d\le b_2$, is another root of this labelled cycle satisfying (O3). Let $e(a)=J^\perp H$. List the indices at good angles within $w$ of $a+l\kappa$ in $S_l$, $l$ modulo six. Every list is nonempty since $E<w$. Consecutive lists are disjoint by §5.2 and $2w<z_2$. Each index has a neighbouring index in each adjacent list by rotating its witnessing direction.

Neither $S_0$ nor $S_3$ can have a common label in all its groups. Indeed, suppose this label were $k$. The groups containing it are $D_k,D_{k-2}$. Their other labels $k+2,k-2$ form a cycle edge. Take the sample $p$ avoiding that edge at $x$. Throughout the good directions of the window this sample is off $N$ and must have label $k$ by the fine mask rule.

Every point $z$ of $B(y,R_*/2)$ can be written $p+e(t)+e(s)$ with $t$ in this window. To see this, $z-p$ differs from $dH$ by at most $R_*/2+r\le a_2w/100$. Its argument changes by at most $2w/100$ from that of $H$, and $|\arccos(|z-p|/2)-\pi/2|\le |z-p|\le 2b_2$. The two branches therefore reach the windows at $a$ and $a+\pi$. For a good first angle the label $k$ is excluded at $z$ off $N$. The remaining sums have area at most $2\pi E$ by the Jacobian bound one. This gives $\int_{B(y,R_*/2)} f_k\le\eta+2\pi E<\nu$, contrary to (O3).

A list whose groups have no common label contains an adjacent index pair. An independent set of indices in a pentagon has at most two elements and any two nonadjacent groups intersect. Relabel so that $0,1$ lie in $S_0$. This forces $4,2$ into both $S_1,S_5$ by disjointness and the neighbour rule. Let $j,j+1$ lie in $S_3$. Then $j-1,j+2$ lie in $S_2,S_4$. Neither can be $4$ or $2$, leaving $j=1$ or $4$. In the first case the two contacts bound all steps out of state 1, in the second all steps out of state 0, by total length at most $m/5$. Each such state has length at least $m$ and always has a good successor. This contradiction proves the last separation and finishes the two-level conclusion.

## 8. Arithmetic scope

The [finite checks](../scripts/check_hn_plane_angular.py) cover the mask choices, numerical slack, polynomial growth and the last combinatorial step. Of the 3,110 six-window lists satisfying disjointness and the neighbour rule, 40 pass the two no-common-label requirements. In every one a shared state has both neighbouring steps banned up to the stated error. The script does not verify the analytic estimates.

The tests use four prescribed lists of angular cells and finite selections, with at most $8J_0/a$ enlargements in §3 by the increment $d\ell_0/8$ and at most $32/a$ subsequent moves. The constant in §5.1 can also be verified using the integral recurrence for $2\cos(l\lambda)$ from $2\cos\lambda=5/3$. For dyadic cell fields and a finite list of roots and samples with algebraic centres, membership of the samples in a label or in $N$ is a finite sign test in circle coordinates. Mask decisions compare finitely many real integrals over circles with rational thresholds. These are arithmetical comparisons, for instance by subdivision for the piecewise polynomial approximants with a known Lipschitz bound. Once made, every raw error is a finite union of arcs and endpoints. The other angular tests need only finite images, preimages, lengths, derivatives and area bounds with the displayed formulas. The auxiliary samples of (O29) may use rational centres by the strict averaged inequality and continuity of circle integrals of polygonal indicators. No circle contains a segment of any polygonal boundary. This supplies the finite choices used with arithmetical comprehension in the plane argument.
