# A finite angular obstruction at a square

**Research draft.** We quantify the final sector argument of [Nico Pelleriti, §§9–10](https://lemmata.iol.berlin/three-space-nine). The input consists of just three sign tolerances, a transversality tolerance, and an upper bound on lost angular measure. All are fixed in advance from two positive lower bounds. The proof uses no limiting support, subsequence or qualitative compactness. The earlier steps which produce the angular data are separate.

## 1. The finite input

Use radians on the circle, ordinary length for intervals and probability measure $dt/(2\pi)$ for sets of directions. Put $\theta=\arccos(1/3)$. Let $\mu,\zeta>0$ be given. Define

$$
 \begin{aligned}
 r&=2^{-10}\min(\mu,\zeta,2^{-6}),& b&=2^{-20}r^2,&
 d&=2^{-16}b,\\
 h&=2^{-36}d,& t_*&=2^{-40}h,& \sigma&=t_*^{10}.
 \end{aligned}
\tag{J1}
$$

Here $\sigma$ is a small number, distinct from the surface measure of the spherical estimates. We take angles modulo $2\pi$. For four unit vectors $w_i$ in the plane write $c_i(t)=w_i\cdot(\cos t,\sin t)$. The two diagonal patterns and their simultaneous reversals are

$$
 D:\ (+,-,-,+),\qquad E:\ (+,+,-,-).
\tag{J2}
$$

A specified sign at margin $\tau$ requires the indicated sign and $|c_i|\ge\tau$. The third state is called $X$. Define the latitude point, north pole and second common neighbour by

$$
 \begin{aligned}
 v(t)&=(\sqrt3\cos t/2,\sqrt3\sin t/2,1/2),\qquad p=(0,0,1),\\
 q(t)&=(5+3\cos t)/4,\qquad
 F(a,b')=\frac{v(a)+v(b')}{q(a-b')}-p.
 \end{aligned}
\tag{J3}
$$

An interval is called pure for one state with error $e$ if its subset outside that state has probability measure at most $e$. We use the following conditions on three disjoint measurable state sets.

1. All three sets have probability at least $\mu$. Their union misses at most $\sigma$. Two retained angles differing by $\theta$ never have the same state. The circular distance from any $D$ angle to the antipode of any $E$ angle is at least $\zeta$.
2. A retained diagonal at an angle with $|c_i|\ge\sigma$ for all four indices obeys its pattern in (J2), up to simultaneous reversal.
3. For each $\tau\in\{h/4,d/16\}$ the following contact is forbidden. Two angles of the same diagonal state have difference within $2^{-20}\tau$ of $\theta$ or $-\theta$. One realises all four signs of the pattern at margin $\tau$, and the other at least three of its four at this margin. The orientations of the patterns may be chosen independently.
4. Take two pairs of opposite diagonal directions $(a,b'),(a',d')$, meaning the intervals of radius $t_*$ around $a,a'$ are pure for one diagonal and those about $b',d'$ are pure for the other. Require the **sum** of the four errors to be at most $2^{-50}t_*^6$, and $|\sin(a-b')|,|\sin(a'-d')|\ge t_*$. Then $F(a,b')$ and $F(a',d')$ cannot be a unit distance apart. We allow $a=a'$. The centres of the intervals themselves need no label.

**Lemma.** These four conditions are inconsistent. A smaller exceptional measure in condition 1 works as well.

We retain the letter $D$ for whichever of the two diagonals is named first in an argument. Either diagonal can be chosen, and angular translations and reflections preserve the conditions upon changing the $w_i$ accordingly. In particular reversing the direction of the angular step is harmless.

## 2. Two numerical consequences of condition 4

For a common direction $a$, subtraction in (J3) gives

$$
 |F(a,b')-F(a,d')|^2-1
 =\frac{G(a,b',d')}{q(a-b')q(a-d')},
$$

$$
 G(a,b',d')=\tfrac32(1-\cos(d'-b'))-q(a-b')q(a-d').
\tag{J4}
$$

In fact $1+v(a)\cdot v(b')=q(a-b')$, which also verifies directly the common-neighbour formula. Every first partial derivative of $G$ has magnitude at most three. We use $1.23<\theta<1.24$ and $3.14<\pi<3.15$. The angle bounds follow from the alternating cosine series at the rational endpoints.

### 2.1. Three short intervals

For $d/4\le z\le b/4$ put $m=z/512$. The following three intervals cannot have the indicated states except for sets of total ordinary length at most $2^{16}\sigma$.

$$
 (m,z):D,\qquad (\theta-z,\theta-m):D,\qquad
 (2\theta+m,2\theta+z):E .
\tag{J5}
$$

Set $v_0=z/2$. In (J4) substitute

$$
 a=2\theta+v_0 t,\quad b'=v_0(1-t),\quad d'=\theta-v_0t(1-t)
 \qquad(0\le t\le1).
$$

At the unperturbed triple $(2\theta,0,\theta)$ we have $q(2\theta)=2/3$, $q(\theta)=3/2$ and $G=0$. Increasing the second argument alone through $v_0$ gives derivative below $-1$, by $-\tfrac32\sin(\theta-b')-\tfrac34\sin(2\theta-b')q(\theta)$. Increasing the first argument alone gives derivative above $1/2$, already from $\tfrac34\sin(a)q(a-\theta)$. Here $v_0<2^{-10}$ and $\sin(2\theta)>3/5$. Thus at $t=0,1$ the values are at most $-v_0$ and at least $v_0/2$. The derivative in $t$ has modulus at most $9v_0$. A zero occurs for $1/64<t<63/64$.

The three perturbed angles lie more than $z/1024$ inside their respective intervals and both required absolute sines are above $1/4$. The radius $t_*$ intervals there inherit total error at most $2^{17}\sigma<2^{-50}t_*^6$, allowing for the repeated centre. Condition 4 contradicts the zero in (J4).

### 2.2. Two long sectors

Let $\theta+r\le\alpha\le\pi-\theta-r$. Trim the following three intervals by $4b$ at both ends. Again the assignments shown cannot hold except for sets of total ordinary length at most $2^{16}\sigma$.

$$
 (0,\alpha-\theta):D,\quad
 (\alpha,\pi-\theta):E,\quad
 (2\theta,\alpha+\theta):E .
\tag{J6}
$$

Take $a=(\alpha-\theta)/2$ and interpolate $(b',d')$ linearly from $(\alpha,\alpha+\theta)$ to $(\pi-\theta,2\theta)$. At the first endpoint write $c=\cos(\theta/2)=\sqrt{2/3}$ and $y=\cos(\alpha+\theta/2-a)$. The addition formulas give

$$
 16(q(a-b')q(a-d')-1)=9(y+c/3)(y+3c).
$$

Here $y=\cos(3\theta/2+a)$ and $\cos(3\theta/2)=-c/3$. Since $\sin t>3/4$ from $3\theta/2$ to $\pi/2+\theta/2$, $y+c/3\le-3a/4$. Also $y+3c>1$. Thus $G>r/8$. At the last endpoint the first term of $G$ is $2/9$ while the product is at least $2/3$ by evaluating it at $a=0$ and using monotonicity.

The speed of $G$ in the segment parameter is at most six. A zero occurs with parameter in $(r/128,1-r/128)$. Each moving coordinate travels a total distance at least $r$. The three angles therefore lie at distances at least $r^2/128$ from the original endpoints, more than enough for the trimming and the radius $t_*$ intervals. Both absolute sines are above $1/4$, since $\theta\le b'-a\le\pi-\theta$ and $2\theta-(\pi-2\theta)/2\le d'-a\le\pi/2+\theta$. Condition 4 again contradicts (J4).

## 3. What the four signs imply

Remove angles within $2\sigma$ of any zero of any of the four cosines. The ordinary length lost in total, including the original holes, is at most

$$
 e_0=64\sigma .
$$

Each remaining cosine has magnitude at least $\sigma$. Requiring both $t$ and $t+\theta$ to remain costs at most $2e_0$ in length on any subinterval of the circle. We charge translates of this error explicitly. A statement below about a block with error $e$ refers to **ordinary length**.

Start in a strict pattern of $D$ that occurs. On the way to its antipode each of the four signs flips once. To reach either pattern of $E$ one of the pairs $\{1,3\}$ and $\{2,4\}$ must flip completely before any member of the other pair flips. Since $E$ also occurs away from the zeros, this does happen. There is just one open sector per diagonal modulo $\pi$. On the two gaps only $X$ can occur. The gaps may have length zero, but each positive gap has a single sign change at either end. The sectors have lengths at least $2r$ since each diagonal has initial probability at least $\mu$ and the two lifts contain all remaining occurrences.

Consider any lifted sector $(a,a+L)$ of a diagonal $D$ with $L\ge\theta+d$. On the initial and terminal blocks

$$
 (a+h,a+L-\theta-h),\qquad (a+\theta+h,a+L-h)
\tag{J7}
$$

one block has state $D$ and the other has state $X$, up to error $2e_0$ each. Indeed, wherever both angles remain, the states must be distinct. All signs at either point are at margin $h/4$ since all zeros lie outside the sector. If two good starts less than $2^{-20}h/4$ apart gave opposite orders, two occurrences of $D$ would violate condition 3. The order is thus constant on the good starts. To see this without a connected-support assumption, partition any segment joining two good starts into equal pieces of lengths between a quarter and a half of the separation threshold, unless the two are already closer than the threshold. Each piece contains a good start because $2e_0$ is below a quarter of the threshold. Link these choices in order.

In particular $L\le2\theta+3h$, since a larger width gives two opposite assignments on an overlap of length greater than $h>4e_0$. We call the two possible orders *initial diagonal* and *terminal diagonal*. This terminology refers only to (J7).

## 4. Two short gaps

Suppose both gaps have lengths less than $b$. First both sector lengths must exceed $\theta+r$. Otherwise call a short sector $D$ and set its length to $\alpha\le\theta+r$. The other sector has length at least $\pi-\theta-r-2b>\theta+1/2$. By reflecting if necessary, take one of its lifts in the initial diagonal order. Put the preceding $D$ sector at $(0,\alpha)$, so this $E$ sector is $(\alpha+g,\pi-g')$ with $0\le g,g'<b$.

For $3r<s<4r$ the angle $t=\pi+\alpha-2\theta-s$ is in the initial block of $E$. The lower slack before trimming is $\pi-2\theta-g-s$ and the upper slack is $\theta-\alpha+s-g'$. Hence $t+\theta$ has state $X$ except for error $2e_0$. But $t+2\theta=\pi+\alpha-s$ is inside the opposite $D$ sector, so it has state $D$ except for error $3e_0$. Here we used $\alpha\ge(\,2\pi\mu-e_0\,)/2>4r$. There is an $E$ angle between $\alpha+r$ and $\alpha+2r$ by (J7). This puts opposite diagonals within $6r<\zeta$ of antipodal contact, a contradiction.

All four lifted sectors now have (J7) with blocks of length at least $r-2h$. An initial diagonal in any sector precludes a terminal diagonal in the next one. Indeed, points in the first and last $r/2$ of those two sectors, respectively, can be chosen with these states, and differ from antipodes by at most $r+b$. This implication runs around the full circle. Reflecting if needed, all sectors have initial diagonal.

Again put the two sectors at $(0,\alpha)$ and $(\alpha+g,\pi-g')$. The first two trimmed intervals of (J6) lie in the initial blocks. The last trimmed interval lies inside the $E$ sector because $\alpha<\pi-\theta<2\theta$ and $\alpha+\theta<\pi-r$. Shifting it back by $\theta$ places it in the terminal block of $D$, where it has state $X$ up to error $2e_0$. This forces $E$ on the last trimmed interval with error at most $3e_0$. The total error $7e_0$ contradicts (J6).

## 5. A gap of length at least $b$

Take either diagonal $D$, and reflect as needed so that a gap of length at least $b$ follows its sector $(0,L)$. We claim

$$
 L<\theta-d .
\tag{J8}
$$

First suppose $L\ge\theta+d$. Either lift of this sector must have initial diagonal. In fact suppose it had terminal diagonal, taking its start as zero. For $2h<s<3h$, the point $L+s$ is in the gap. It has state $X$ except for holes, so $L-\theta+s$ has state $D$ except for error $2e_0$. Also $L-s$ has state $D$ except for error $2e_0$ by (J7). Choose $s$ avoiding these errors. At $L-\theta+s$ every sign has margin $d/16$. At $L-s$ all but the one changing at $L$ have that margin, since the next crossing is at least $b$ beyond $L$ and the preceding one is at or before zero. The angular difference misses $\theta$ by $2s<6h<2^{-20}d/16$, contrary to condition 3.

In this case take $z=d/4$ and $m=z/512$. On $(m,z)$ we have $D$, and on $(\theta+m,\theta+z)$ we have $X$, each except for error $2e_0$. Both assignments hold also on the translates by $\pi$.

In the remaining range $\theta-d\le L<\theta+d$ use $z=b/4$ and $m=z/512$. Now $m>d$ and $(\theta+m,\theta+z)$ is in the gap. Its state $X$ forces $D$ on $(m,z)$. We have the same assignments and errors on both lifts.

In either case no $E$ can occur in $(-z,-m)$ because $D$ occurs on the opposite side in $(\pi+m,\pi+z)$ and $2z<\zeta$. Nor can $D$ occur in $(-z,-m)$ since $L\le2\theta+3h$. Thus $X$ there forces $D$ on $(\theta-z,\theta-m)\subset(0,L)$ up to error $2e_0$. Finally $X$ on $(\theta+m,\theta+z)$ forces $E$ on $(2\theta+m,2\theta+z)$ up to error $3e_0$, as the latter interval is in $(L,\pi)$. This contradicts (J5), proving (J8) for both diagonals.

## 6. At most one contact

By (J8), two occurrences of a fixed diagonal cannot have difference within $d/2$ of $\theta$ in either order. They either lie in the same lift of length less than $\theta-d$, or have circular separation at least $\pi-\theta$. Opposite diagonals can occur within $d/8$ of each other only across a gap shorter than $d/8$. There is at most one such gap modulo $\pi$. Both points of such a close pair are within $d/4$ of its midpoint. At most one lift of this midpoint can see such a pair by the antipodal separation $\zeta$. Call the lift $p_0$, choosing $p_0$ arbitrarily if there are no close pairs.

Order the states $D<X<E$. For good starts $t$ where both $t,t+\theta$ remain, record whether the step increases or decreases. This record is constant on good starts in

$$
 (p_0+d,\ p_0+2\pi-\theta-d).
\tag{J9}
$$

Indeed if good starts at distance less than $d/8$ have opposite orders, one of the two diagonals repeats across a step up to this error, or both diagonals occur at the two starts or at the two ends. To check the claim about the order, pair each of $DX,DE,XE$ with each of $XD,ED,EX$. The first possibility contradicts (J8), and (J9) keeps both starts and ends away from $p_0$. Use the partition argument after (J7) with threshold $d/8$.

The interval in (J9) has length greater than $2\theta+1$. We can thus take three consecutive steps with all their starts in (J9) and all four points retained, since the holes and their three translates have length at most $4e_0$. Four states in strictly monotone order are impossible. This proves the lemma.

All estimates only require arithmetic on the stated tolerances, interval lengths, sine and cosine, translation of measurable sets, and one-variable intermediate values in (J4). In an $\mathsf{ACA}_0$ reading, the finite crossing order and any equality cases for real numbers can be decided by arithmetical comprehension. One can instead take (J4) on a closed parameter interval with the indicated strict endpoint signs and use bisection. The estimates leave the centres inside open intervals by more than their required radii.
