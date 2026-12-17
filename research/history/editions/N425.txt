# Removing the occurrence condition by comparing antipodal directions

**Research draft.** We strengthen the [planar angular lemma](hadwiger-nelson-plane-angular.md). In the five-cycle case we dispense with (O3), the lower bound on how much area each of the five labels occupies near the second root. This removes the medium grid, cell reservations and occupancy trials from the [single-colouring proof](hadwiger-nelson-plane.md). The argument still uses the local masks, binary test, four-cycle separation and five-cycle contact estimate from that angular lemma, which adapts Benjamin Przybocki, *A finite construction of a six-chromatic unit-distance graph* (November 2026 manuscript), Appendix B.

The key observation concerns the two groups at opposite angles about one centre. When their indices are consecutive on the pentagon the two groups jointly exclude four colours. We prove that this happens often for two different missing labels which are themselves consecutive. A small change of centre then forces the same diagonal at antipodal angles about the other centre, which is impossible.

## 1. Parameters and scope

Retain the notation of (O1)–(O12). Angles and lengths of angular sets are in radians. Keep (O4)–(O10) through the choice of $w$, including the order of the first three requests and the first lower distance $a_1$. Replace the choice of $b_2$ by the following instructions.

In (O11) take

$$
 v'=2^{-26}w,\qquad
 E=\min(E_4,m/64,2^{-32}w),\qquad v=\min(v_1,v_2,v_A,v_S,v').
\tag{AA1}
$$

Complete the rest of (O11) and request 3 before choosing $b_2$. This supplies the final cell count $J=J_3$. Use

$$
 b_2=\frac{2^{-30}(v')^2}{K(v')^2 J},\qquad
 b_{\min}=\frac{2^{-12}\chi v'a_2}{J}.
\tag{AA2}
$$

Here $a_2$ is any positive number less than $b_2$, chosen after it. In (O12) use $b_{\min}$ in place of $R_*/16$ in the minimum for $r$, and $2^{-20}\gamma b_{\min}^2$ in place of $\nu/16$ for $\eta$. There is no occurrence parameter.

**Claim.** Under just (O2) and the hard-field and approximation hypotheses, these choices give the same two-level class separation as in §1 of the angular lemma. Two roots in the same class on level $j$ cannot have distance in $[a_j,b_j]$. The second lower distance is still chosen after the upper one. The four approximation requests all precede the choice of the second upper distance. The remaining numerical changes use only fixed powers.

For clarity, one can use this statement with any method of obtaining the masks and the binary estimates. The only data used below from the five-cycle argument are the following consequences of §§4–5 and 7.1 there. The decreases of $E$ and $v$ are permitted by those proofs. Neither the discarded (O3) nor the old value of $b_2$ is used in those sections.

1. At a root of the all-large class, there is a set $G$ of angles invariant under $\kappa=\pi/3$ shifts with missing length at most $E$. An angle of $G$ has one of the five states $i\in\mathbb Z/5$, representing $D_i=\{i,i+2\}$. Each state has length at least $m$. At a shift by $\kappa$ the state changes by $1$ or $-1$. Two good angles at separation within $z_2$ of $\pm\kappa$ cannot have the same state. Here $w\le z_2/128$.
2. If two neighbouring indices occur within a single window of radius $w$, the total length of steps by $\kappa$ on $G$ between these indices, in either order combined, is at most $m/10$. This is the contact bound of §7.1, including (O29).
3. The state is constant on good directions in each of the $J$ final cells. Every label in its group has a prescribed sample within $r$ of the root. On that cell, off an error of angular length at most $2\pi\omega/J$, the sample has this label and lies off the exceptional set $N$. This is the cell purity condition of §4.3.
4. The original field is proper on unit pairs outside the set $N$ of area at most $\eta$. The spatial estimates in the earlier parts of the angular lemma still use (O25). We will need a variation for nearly opposite directions in §3 below.

## 2. Two frequent pairs on opposite rays

For a good angle $t$ let $s(t)$ be its state. For each index $i$ write

$$
 P_i=\{t\in G:\{s(t),s(t+\pi)\}=\{i,i+1\}\},
 \qquad p=w/1024 .
\tag{AA3}
$$

**Lemma.** For some $i$ both $P_i$ and $P_{i+1}$ have length at least $p$.

Suppose otherwise. An independent set of the pentagon has size at most two and two nonadjacent vertices differ by $\pm2$. By cyclically renumbering the states we may assume that only $P_0,P_2$ could have length at least $p$. Delete from $G$ all rotations through multiples of $\kappa$ of $P_1,P_3,P_4$. The remaining set $G'$ is invariant under the six rotations, and

$$
 |(G')^c|\le E+18p<w/32<m/2.
\tag{AA4}
$$

The last comparison follows from (O10). Read the six states about a base angle $t\in G'$ in order. This is a closed six-step walk of increments $\pm1$ modulo five. Its opposite positions can only be adjacent indices on the pairs $\{0,1\},\{2,3\}$. The only possibilities up to cyclic shift of positions are

$$
 010101,\qquad 232323,\qquad 123432,\qquad 401210 .
\tag{AA5}
$$

Indeed the displacement of the lifted walk is an even multiple of five of absolute value at most six, hence zero. It takes three steps each way. If its range is one, it alternates on an allowed pair. If its range is two, it visits the middle level at every other step. The two end levels both occur and both are opposite the middle, which would use two incident allowed pairs. If its range is three it walks monotonically from the least to the greatest and back, up to cyclic shift. The middle edge is used by opposite positions, which gives the last two words in (AA5).

Index 4 occurs only in the last two forms, once in each. Each such word uses the step between 1 and 2 twice. Therefore on $G'$ the total length of those steps in either order is twice the length of state 4. To see the equality integrate the counts over base angles and use rotation invariance of $G'$, dividing by six. By (AA4) that length of steps exceeds $m$, so item 2 forbids contact of 1 and 2 in any window of radius $w$ on $G$.

Mark the three positions occupied by 1 or 2 in each word. Each word has a well-defined parity such that in its marked slots 1 occurs on that parity of position and 2 on the other. This follows directly from (AA5), including the two alternating words where only one of the two symbols occurs.

If two base angles of $G'$ are within $w$ and their parities differ, a common marked position would put 1 and 2 in contact. Without such a position the two triples of marks partition the six slots. There are then neighbouring slots marked by different words. In these slots the symbols coincide, because both the slot parity and the word parity have changed. This contradicts item 1 by separation near $\kappa$.

Consequently parity is locally constant to distance $w$ on $G'$. From any point of $G'$ one can reach its translate by $\kappa$ by steps of length below $w$ inside $G'$. Subdivide the intervening arc at spacing below $w/2$ and move each interior subdivision point by less than $w/8$ into $G'$, possible by (AA4). Yet the shift by $\kappa$ reverses word parity. This proves the lemma.

## 3. An exact common sum

Suppose $x,y$ are both all-large roots of the same labelled cycle with $y=x+dH$, $|H|=1$ and $a_2\le d\le b_2$. Distinguish $G_x,G_y$ in the notation above. Fix a unit direction $e$ with angle in $G_x$ and $|e\cdot H|\ge1/2$. Choose one of the frequent pairs at $y$, with index $j=i$ or $i+1$ in the lemma there.

We seek a direction $u=e(t)$ with $t\in P_j$ at $y$. In the search require

$$
 |u\times e|\ge v',\qquad |u\cdot H|\ge v'.
\tag{AA6}
$$

Apply (O14) to $(u,-e)$ with shift $-dH$, writing its output as $(\widehat u,-\widehat e)$. These are exact unit vectors. In particular

$$
 \widehat u-\widehat e=u-e+dH,\qquad
 z=y+u-\widehat u=x+e-\widehat e.
\tag{AA7}
$$

Write $K'=K(v')$. The change in either angle is at most $K'd$, and the angle map $t\mapsto \widehat t=\arg\widehat u$ has derivative within $K'd<1/2$ of one. The condition $d\le(v')^2/100$ follows from (AA2). On each of the two arcs $|u\times e|\ge v'$ this map is injective modulo a full turn by monotonicity, the arc length bound $\pi$ and the displacement bound.

### 3.1. Preserving the second state

The good direction at $y$ opposite $u$ has to move from $-u$ to $-\widehat u$. We require that it stay good and keep the same state. From $P_j$ discard the following angles.

* The failures of (AA6) cost at most $32v'$ by the lengths of the sine and cosine arcs.
* The angles with $t+\pi$ within $K'd$ of a cell boundary cost at most $2JK'd$.
* The angles with $\widehat t+\pi\notin G_y$ cost at most $4E$ by the two inverse derivative bounds.

The total loss is bounded by

$$
 32v'+2JK' b_2+4E<p
\tag{AA8}
$$

by (AA1)–(AA3). A surviving $t$ yields good directions $u,-\widehat u$ at $y$ of states $j,j+1$ in some order. The second state is preserved since the uncorrected and corrected angles lie in the same final cell.

### 3.2. The two small radii

Let $l_x=|z-x|$ and $l_y=|z-y|$. We need lower as well as upper bounds. Along the change of summands parametrized by the distance from $0$ to $d$ in (AA7), the two unit tangent columns have determinant of magnitude at least $v'/2$ by (O14). Hence each of the two angular speeds is at most $2/v'$ by Cramer's rule. In particular $l_x,l_y\le 2d/v'$. Taking scalar products of (AA7) gives

$$
 \begin{aligned}
 (\widehat u-u)\cdot e&=dH\cdot e-l_x^2/2,\\
 (\widehat e-e)\cdot u&=-dH\cdot u-l_y^2/2 .
 \end{aligned}
$$

Since $2d/(v')^2<v'/4$ by (AA2), our hypotheses on $e,u$ imply

$$
 v'd/2\le l_x,l_y\le 2d/v'<1/4.
\tag{AA9}
$$

### 3.3. Exclusion on a common disk

The small determinant near an antipodal pair has two effects. It enlarges the correction of the first angle and at the same time decreases the area Jacobian for failed angles. We keep both factors.

Use the disk of radius

$$
 b=\frac{2^{-12}\chi v'd}{J}\ge b_{\min}
\tag{AA10}
$$

about $z$. For either root $q=x,y$ write $z=q+\alpha+\alpha'$ using the two unit summands in (AA7), in either order. Suppose $\alpha$ is a good direction. For every label $k$ of its state group,

$$
 \frac1{\pi b^2}\int_{B(z,b)}f_k<\gamma.
\tag{AA11}
$$

To prove it, choose the prescribed sample centre $q'$ within $r\le b$ of $q$. For each $z'$ of the disk, the vector $z'-q'$ differs from $z-q$ by at most $2b$. Take the branch giving the angle of $\alpha$ at $z-q$ in the formula $\arg D\pm\arccos(|D|/2)$. On this displacement segment $|D|\ge l_q/2$ and $|D|\le 2l_q\le1/2$, so the derivative norm is at most $4/l_q$. The corresponding first angle at $z'-q'$ differs by at most $8b/l_q\le 16b/(v'd)<\chi/J$. Since the original direction is good, this keeps it in its cell, by the trims of (O24).

For a first angle not in the sample error and $z'\notin N$, the exact unit edge from the chosen sample point to $z'$ excludes $k$. Bad first angles have length at most $2\pi\omega/J$. For a fixed such angle, the second angles landing in the disk have length at most $2\pi b$ by the chord bound. The area Jacobian of the sum of the unit directions is their absolute determinant, bounded by the norm of their sum. Here this is at most $2l_q\le4d/v'$. Thus the relative area occupied by $k$ is at most

$$
 \begin{aligned}
 \frac{\eta}{\pi b^2}+
 \frac{16\pi d\,\omega}{v' J b}
 &\le 2^{-20}\gamma+\frac{\pi\gamma}{(v')^2K(v)}
 <\gamma .
 \end{aligned}
\tag{AA12}
$$

We used $\omega=2^{-16}\gamma\chi/K(v)$ from (O11). In particular the required cell purity uses no inverse power of $a_2$. This is why the last mask can be fixed before $b_2$.

## 4. The contradiction

The two states at $y$ exclude $D_j\cup D_{j+1}$ on the disk in the sense of (AA11). These are four distinct labels, missing only $j+4$ modulo five. The state of the fixed direction $e$ at $x$ cannot include $j+4$, since (AA11) would then bound the whole disk by $5\gamma$ times its own area. Apply this separately to $j=i$ and $j=i+1$. The chosen points $z$ may differ. The state at $e$ is the same for both calculations.

Thus the group at $e$ misses two consecutive labels. There is only one diagonal among the three remaining consecutive labels, the pair of their endpoints. The same is true of the group at $-e$, since this is another good direction at $x$ satisfying the same conditions. Such a choice of $e$ exists by the missing length bound. We conclude that opposite directions at $x$ have the same state. Their indices differ by the sum of three increments in $\{1,-1\}$, none of whose possible sums vanishes modulo five. This proves the required separation without any occurrence requirement.

## 5. Two ways to use the estimate

In the [one-colouring recursion](hadwiger-nelson-plane.md), remove the medium stage and the reservation request. Use (M3) for level two **after** request 3, with (AA2) giving $b_2$. Then choose $a_2$ of this chapter as $l_2$ of (M3). For all six energy requests use $(2^{-42}d_i)^2$, ordinary rounding throughout and $f^1=f^0$. At the leaves take $M\sqrt{2^{13-l}}\le2^{-16}\gamma$ with mesh at most $s$, and use $\min 2^{-16}\gamma$ for (M7). Equations (M8)–(M15) follow with the rounding loss at most $10^2$ and with (O3) deleted. The second edge condition in §1.1 there can also be dropped. This gives a shorter primitive recursive proof.

The [packing estimate](hadwiger-nelson-packing.md) permits a further reduction. Instead of obtaining angular estimates by nested energy requests, one can use (X2) off finitely many additional families of squares. All four angular counts can then be fixed before choosing a radius for the map. Only the two final area estimates of (M6) still require approximation of the underlying field in area.

The [finite checks](../scripts/check_hn_antipodes.py) enumerate the walks, parity and missing-label implications, verify the scalar inequalities for (AA1)–(AA12) and check the constants of (X1)–(X8). Derivative and area arguments here are paper estimates. All selections of angles in §3 use strict slack over positive lengths, with the finite arc and area calculations of the angular lemma.
