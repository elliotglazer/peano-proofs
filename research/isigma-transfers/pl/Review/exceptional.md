# The marked four-complex and the two cycles at its puncture

## Claim and scope

The two cuts of $X$ used in the dimension-four calculation have compatible finite markings. Given a triangulation identified with $X$ by a rational PL map with inverse and subdivisions, the construction below yields $w$ for **that triangulation** in $C_4(K,w)$. The prescribed puncture supplies two particular length-zero cycles at the empty link with trivial lift. I check their images, the common Laurent reading, the seam sign and the return through the missing ball. The claim about independence uses the cap, sweep and lower-bound results specified in §§4–5 below. It does not assume a classification or recognition theorem for PL spheres.

I write [F](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex) and [S](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex) for the two earlier papers. Numbers following these letters are source lines. [C](../C.tex) provides the fixed input and [D](../D.tex) the obstruction over a countable algebraic closure $k$ of $\mathbb Q$. [H](../H.tex) supplies finite PL procedures. The geometry and certificate arguments in §§1–2 are in $I\Sigma_1$. For presentations and field choices in §§3–5 I work in the auxiliary $\mathsf{WKL}_0$ of C and D with their given parameters. No part of the calculation selects a complex by testing for a failed trace.

## 1. Rational choices and signed incidences

**Application 1.** C `C:charts` and `C:fixed`, F 1654–1776 and 1968–2130. Put the three centers at $(-1,0),(0,0),(1,0)$ in the square of radius $4$. In the maximum norm the perimeter is $8r$ at radius $r$. Add

$$
 4\min\{r,tR,R(R'-r)/(R'-R)\}
$$

to counterclockwise perimeter length up to radius $R'$, extending by zero outside. Use the midpoint of either adjacent pair and $(R,R')=(3/4,1)$, or the middle center and $(R,R')=(2,3)$ for the full disk. Both directions have a bounded number of side changes and wraps on the linear sectors. The endpoint on $r\le R$ is precisely the central symmetry. At a neighboring turn the two centers have radius $1/2$, so the equality of their first coordinates occurs after arclength $1$ at local time $1/3$. Equal thirds for the word $\sigma_2\sigma_1\sigma_2$ give times $1/9,4/9,7/9$.

For the full disk's half-turn displace the middle center to the right by a trapezoid supported on $[3/16,5/16]$ with plateau of height $1/8$ on $[7/32,9/32]$. In this window the outer first coordinates are $8t-2,2-8t$, at heights $-1,1$. The three events are $15/64,16/64,17/64$, in positions $2,1,2$. At each the previously left point is below. The slopes and the values at the two ends of the plateau exclude further crossings on the ramps. Match times by increasing broken lines. Triangulate the interpolation rectangles at both lists' bends and at least one interior time between events. On an open interval of strict order every triangle has that strict order off its designated equality faces, by interpolating **values at vertices**. At equality the strict vertical order persists. This gives the collision-free homotopy with the ends fixed.

Here is a size choice including the passage from points to actual holes. On the finite affine pieces, split at the signs of the coordinate differences and at ties for maximum. Take the least pairwise and exterior distance by vertex minima. It is positive by the preceding comparisons. Use disjoint translating squares of radius below one eighth that clearance. Subdivide time so each displacement is less than a quarter of the radius, by the common slope bound. Lift by the supported chart motion of C or the coordinate clipping at F 1717–1726. Correct the two endpoint lifts by composing with inverse lifts of the same center paths. For a path $h_t$ fixing the centers, copy it into disjoint surrounding disks by the nested shells of H `H:charts`. Choose $\rho>0$ so the copying identifications and their inverses are identity on the central squares of radius $\rho$. Take a common bound $M$ on the spatial slopes of these correcting paths, using the maximum row sums. Radius below $\rho/(2+2M)$ makes each copy agree there with the original path, since a segment from the center crosses finitely many affine pieces. Remove the copies. At the endpoint the original compared maps are affine near these centers, with linear parts $\pm I$. Intersect the preceding bounds with the endpoint affine radii and $1/16$, and take half the minimum as hole radius. The copies then preserve the holes at the endpoint, and their annular restrictions contract with the inner parametrization free by the winding correction of C. This order of choices avoids presupposing a hole size preserved by a whole point isotopy.

For upper approaches and paths multiplied in traversal order the right member travels above the left. The vertical approach remains disjoint from the other center when their first coordinates agree. Hence $\sigma_1$ sends $q$ to $p$ and fixes $pq$, taking $p$ to $pqp^{-1}$. The full twist at the second pair conjugates by $qy$. Conjugating $\sigma_1\sigma_2^2$ by $\sigma_2$ gives the compared word. The return at the remaining cuff is its inverse up to change of basing. The half-turn model has the same inverse endpoint after the outer collar is freed. Thus the double cover at seam 0 exchanges sheets over $A,B$, with two holes over $C$. The free half-turn quotient at 3 deletes the fixed central hole and identifies the other two. The quotient at 6 has the same pants model after removing its central tube.

**Application 2.** F 2022–2376. Use positive loops around holes, opposite to surface boundary. Orient the regular fiber followed by its orbit surface oppositely to the boundary of $O$. In stationary time and positive node angle the interior regular fibers are $(2,1),(1,1)$ at $B,C$. The rotating outer leg therefore reads $a-2d,a-d$ respectively on $(a,d)$, with stationary fiber projecting to $+1$. At $0|7$ the filling meridian is $2x_0+x_7$, primitive and of transverse multiplicities $1,2$. Keep the unfilled collar over $[1,2]$ after the filled part over $[0,1]$. This leaves the same four-holed page for the other cut. On $1|3,2|3$ determinant of magnitude two for primitive columns implies equal reductions mod two, so their half-sum is integral and projects once. At the two exceptional tubes the meridians are $2x_{10}-x_6$ and $2x_{11}-x_7$, with $x_{11}=x_0+x_7$.

For a direct integer solution to the attaching problem, set $x_r=\bar x_r+h_{ir}x_i$ relative to product sections. In each row below the ordered entries in the last column correspond to the listed legs. The additive readings are in $O$.

| $i$ | legs | $x_i$ | $e_i$ | $h_{ir}$ |
|---|---|---|---|---|
| 0 | 3,6,5 | $x$ | 3 | 0,2,1 |
| 1 | 8,4,7 | $y$ | 1 | 0,0,1 |
| 2 | 9,4,5 | $-2x-y$ | 1 | 1,0,0 |
| 3 | 0,8,9 | $4x+y-2b$ | 1 | 0,0,1 |
| 4 | 1,2,6 | $b$ | 2 | 0,1,1 |
| 5 | 0,2,7 | $-3x-y$ | 1 | 0,−1,2 |
| 6 | 0,4,10 | $2b+2x$ | 1 | 0,0,1 |
| 7 | 1,5,11 | $-2x$ | 2 | 1,1,0 |

Indeed abelian band relations identify just $p,q$ in the page, and the free stationary letters are $b,x_5$. The corner eliminates $x_5$ by $x_5+x+y+2x=0$. Thus $z=-2x-y$. Subtract the row sums on 1 and 2 after replacing the two half-sums. This gives $(e_1-1/2)y-(e_2-1/2)z=(y-z)/2$. The two letters are independent, so both coefficients $e_i$ are 1. Substitution gives $x_3$ as above and
$(x_8,x_9,x_{10},x_{11})=(2x+y-b,x-b,b+x,-x)$.
Adding the leg readings now gives $e_i x_i$ in each row and each $x_i$ is nonzero here. The displayed $h$ have precisely the same row sums, so the adjusted sections have winding sum zero. Equal translations on the two banks of a cut, then coning a degree-zero lift on its disk and clamping the remaining zero-fixing fiber maps, realize the actual marked boundaries.

For the first three bars, orient the three-factor before the interval, giving the initial end $+M$ and terminal end $-M$. The signs on fiber and pants are $(1,1)$ and $(\varepsilon,-\varepsilon)$. This sends product sections to $-\varepsilon$ times their targets. The sum of the two $h$ entries is then exactly the $k$ in
$x_i\mapsto\varepsilon x_j,\ x_r\mapsto\varepsilon(kx_j-x_s)$.
In order of first self, second self, external, the sums are $(2,1,1),(1,0,1),(1,2,0)$ for $03,12,45$. The cable pairs $(0,5),(4,1),(10,11)$ of legs from 6 to 7 have sums $(1,1,1)$. The sign is positive for self pairs and the external $03$ pair, negative on the other external pairs. In particular the last cable map sends $2x_{10}-x_6$ to $2x_{11}-x_7$. In meridian and longitude coordinates the remaining shear extends by composing full turns $8\min(r,tR)$ on the meridian disk with reflections as required. Delete this restored match from the exposed list.

Using $(x_r,x_i)$ at departure and $(x_j,x_s)$ at arrival gives $\varepsilon T(k)$, $T(k)=\left(\begin{smallmatrix}k&1\\-1&0\end{smallmatrix}\right)$. Inverting a match with the bases in the reverse order gives the same rule. The half-sums insert $T(2)$ at 8 and 9. The following table lists transitions in traversal order. A subscript $s$ marks a self match, 8 and 9 just change basis, and the remaining numbers give departing seams.

| polygon | slots | transitions | signed factors in traversal order |
|---|---|---|---|
| 0 | 03,06,57,05 | $0_s,6,5_s,0$ | $T(2),-T(1),T(2),T(1)$ |
| 1 | 13,23 | $3_s,9,2,8$ | $T(1),T(2),-T(1),T(2)$ |
| 2 | 14,17,46 | $1_s,7,4_s$ | $T(1),-T(1),T(1)$ |
| 3 | 24,25 | $2_s,5$ | $T(0),-T(0)$ |

The products $T(1)T(2)$ and $T(2)T(1)$ have trace zero and determinant one. Also $T(1)^2=T(1)-I$, $T(0)^2=-I$. Hence all four signed returns are $I$. Translations disappear by interpolating their lifted vectors in one end collar. The eleven slots are exhausted. The ordered triples of polygon labels for the two self circles and external commutator are $(0,1,0),(2,3,1),(2,0,3)$ and the two free cable labels are $(0,2)$. These are the incidences used below.

## 2. Certificates on the capped triangulation

**Application 3.** F 2379–2562, C `C:fixed` and H `H:strips`. Here are details of the nonabelian transport, including where the table may first be used in the group. In $P$, the image of the based group of $O$ in that of $W$, the band and corner words give

$$
 b^{-1}qb=p,\quad b^{-1}pb=pqp^{-1},\quad [b,y]=1,\qquad
 x_5qy=x_7=q^{-2},\quad [y,q^2]=[x_5,p]=1 .
$$

The stationary approach to the node uses the exterior until the two ordered inner approaches. Thus $x_5=y^{-1}q^{-3}$, $ypy^{-1}=q^{-3}pq^3$. Conjugating $[y,q^2]=1$ by $b^{-1}$ gives $[y,p^2]=1$. Substituting the preceding identity gives $[p^2,q^3]=1$, whose $b^{-1}$ conjugate gives $[q^2,p^3]=1$. Now $p^6,q^6$ commute with $p,q,y$ since commuting with both the square and cube gives commutation with the letter.

On $p,pqp^{-1}$ conjugation by $y$ agrees with conjugation by $t=q^{-3}p^{-3}$. For the second generator conjugate the identity on $p$ by $b^{-1}$, obtaining $p^{-2}qp^2$. The $t$ conjugation gives this same word by $[p^2,q^3]=1$. Hence $t^{-1}y$ centralizes $p,q$ and also $t,y$. Since $q^2$ commutes with $t$, $qtq^{-1}=q^3tq^{-3}=p^{-3}q^{-3}$ differs from $t^{-1}$ by a central factor. Thus $q^2,y,qyq^{-1}$ commute and their subgroup in $J=\langle q,y\rangle$ is normalized by $q$. In a word in $J$ keep an expression in these three generators followed by $1$ or $q$. Each square and each conjugate of $y$ belongs to the commuting subgroup.

The cable identifies the images of **whole** seams 6 and 7 by one conjugation. At 6 the chosen approach puts $p,q,b$ in the image. At 7 it is $J$, since the core of the solid torus has a boundary representative and $x_7=q^{-2}$. The $4\to1$ leg carries $b$ to a $J$-conjugate of $yx_7^{-1}$. Consequently $p^2$ commutes with $b$ and $p^2=q^2$. The common square is central in $P$. For $\omega=qp^{-1}$ the relations give

$$
 p\omega p^{-1}=\omega^{-1},\qquad
 [b,\omega]=[y,\omega]=1,\qquad [b,p]=\omega,\qquad [y,p]=\omega^2 .
$$

Here $[a,b]=aba^{-1}b^{-1}$ and $t=\omega p^{-6}$. Thus $L=\langle\omega,b,y,p^2\rangle$ is abelian and stable under conjugation by $p$. Collect words in $L$ followed by $1$ or $p$. Even parity of the $x$ reading of a **representative in $O$** suffices for its image to lie in $L$. This uses only an additive map on the original band presentation. It puts the fiber and the three leg generators of 4 in $L$.

For the bar $45$ use the unit square torus with annuli of radius $1/16$ at $y=0$ and $x=0$ in that order, and an open deleted square of radius $1/8$ at its center. From $(1/2,3/8)$ approach $(1/2,1/8)$ vertically. Follow the parallel $y=1/8$ once and return. This based loop is in the first pants and crosses the second annulus once. Orient the parallel so the crossing begins at $5:0$. Transport along the external strip puts the loop in the same conjugate of the image of 4 as the external torus, hence it commutes with $x_5,z$. A fiber correction stays in that image. With the stationary approaches in 5,

$$
 x_5^{-1}z=q^3y(pqy)^{-1}=q^2p^{-1}=p .
$$

The generators $p,z,x_5,x_7$ of the image of 5 now commute by $x_7=p^{-2}$ and $[x_5,p]=1$. Thus its internal choices of approaches give the same element. The crossing fixes $p$ by the external torus calculation and takes it to $x_5^2x_7^{-1}\in L$ by the self match. A change of the common approach in $O$ preserves $L$. This proves $P=L$.

Now use the additive table in $P$. Write $s=z$. The last transport gives $x=2x_5-x_7=2s$, hence $y=-5s$, $x_5=-s$. At 2 the self transport fixes $s$ and takes $b$ to $-x_5=s$. Its inverse gives $b=s$. At 3 it fixes the generator $x_3=s$ and sends $x_8=-2s$ to $x_3-x_9=0$. Thus $2s=0$. The exceptional match takes $x_{10}=3s$ to $x_{11}-x_7=0$. Subtraction kills $s$. The product bar groups are normally generated by the fiber and both self circles, since cutting the punctured square down to the sides exhibits its two generators. Either end generates the cable. Contract one incidence edge per bar. The four polygon meridians read
$t_{67}t_{03},t_{12}^{-1},t_{67}^{-1},t_{45}^{-1}$
by the departure column above. Each filling is generated from its boundary and kills its own meridian. Kill the last three letters first and then $t_{03}$.

On arbitrary words the two collection steps store an expression and its derivation for the processed prefix. Moving the next generator or inverse past the single terminal letter needs just the displayed relations. Stable letters and conjugations are actual strip paths, with differing approaches compared by the strip rectangles. H 363–426 converts each equality into subdivisions of rectangles or triangle replacements together with backtracks and constant steps. Choose the least vertex as root and a tree by successively adjoining the first edge to a new vertex. Apply the construction to the loop for each remaining edge. Existence of a list through the given edge with attached finite derivations is $\Sigma_1$. There is no group membership test in this induction.

**Application 4.** C `C:fixed`, H `H:chains`, S 158–218 and 494–527. The initial disk and two bands give $\chi=(-2)(-1)=2$. Each further attachment and its overlap have zero characteristic by circle products and inclusion and exclusion along tori. Over any prime field, connectedness and the reductions give dimensions $1,0$ in degrees $0,1$. Coherent facet signs and adjacency give dimension one in degree 4. For a three-cycle with coefficients $a_R$ on oriented ridges, give the dual edge from facet $U$ to $V$ the increment $[U:R]a_R$. The next facet has the opposite incidence sign. Around a triangle $\tau$, the two incidences through the consecutive ridges in each facet have opposite products with $[R:\tau]$, by the alternating boundary formula. Thus the sum around the dual polygon is the $\tau$ coefficient of the boundary up to a common sign, hence zero. Extend to the polygon by integrating from one vertex and taking differences on the cone. Extend in turn over higher dual cells, since a cocycle on each modelled boundary sphere of dimension at least two has a tree potential by the triangle reductions. The extended cocycle on the subdivision has a potential $\phi$ by the tree reductions of $K$. The four-chain with coefficient $-\phi(U)$ at the facet center has boundary $a_R$ because $[U:R](\phi(V)-\phi(U))=a_R$. This proves vanishing in degree 3, and Euler characteristic gives degree 2.

Use integral row and column operations with both inverse lists as in H 438–455. For each degree take an integral kernel basis from zero columns and diagonalize the incoming image within that kernel. A missing row or pivot divisible by a prime in degrees 1 through 3 leaves a nonzero cycle class modulo that prime. This follows since the kernel basis is part of an integral basis of the chain group, and the reduced columns still generate the reduced incoming image. For a missing row one can use 2. For a nonunit take the least divisor greater than one of its absolute value. Thus all those rows are paired by unit pivots. The spanning tree and orientations give the integral free classes at 0 and 4. Choose the lower vectors as the boundary bases, lift them for the upper vectors and insert the two free generators in the cycle bases. This gives coefficient $+1$ on each pair, including after any sign change. Multiplication of the recorded basis matrices with their inverses in both orders checks the requested certificate.

**Application 5.** F 1096–1122 and 20825–20915, H `H:charts` and `H:stellar`. At a vertex take the fan of the full chart by retaining tight inequalities, and intersect rays with the link on the source side and a cross-polytope boundary on the target side. Match ray subdivisions by affine extension on the simplices of the common fan. The same construction from interior origins identifies the target with $\partial\Delta^4$. Apply H 530–605 to these specified subdivisions. Its edge crossings, supporting heights, rejected hyperplanes and event lists are computed on the given cells. Stars and inverse stars are then replaced as follows. A tetrahedron stars in one move. For a triangle star one incident tetrahedron and exchange the triangle against the edge joining the new point to the remaining opposite vertex. A vertex star just changes the name.

For an edge $A$ read its link cycle $v_1,\ldots,v_m$ by starting at the least vertex and then its lesser neighbor. It is connected, two-regular and $m\ge3$ by the link model. Star $A v_1v_2$ at a fresh $w$. Just before step $j=2,\ldots,m-1$ the current tetrahedra in the replaced region are

$$
 \partial A*w v_i v_{i+1}\quad(1\le i<j),\qquad
 A wv_1,\ A wv_j,\qquad
 A v_i v_{i+1}\quad(j\le i\le m),\qquad v_{m+1}=v_1 .
$$

The first expression denotes both endpoint choices. Only $A wv_j,A v_jv_{j+1}$ contain $A v_j$, and $w v_{j+1}$ is absent. The exchange produces the next row of this list. At $j=m$ the link of $A$ is the boundary of $w v_m v_1$ and that triangle is absent, including for $m=3$. The last exchange adds $\partial A*w v_m v_1$ in place of the three remaining tetrahedra with $A$. This is exactly the stellar subdivision. For an inverse star reverse the list. Fresh labels can be chosen above the current largest one, with a bijection to the requested labels at the end. Store each complex after face deletion and insertion. Induct on the supplied list and collect over all vertices. This is a generator for the actual three-dimensional link traces without a dimension-three recognition theorem.

For the particular cap triangulation refine the boundary sphere by transporting **crossing-edge splits of the simplex boundary** through the given PL identification, cutting for its linearity pieces and the prescribed boundary cells. A simplex boundary minus one facet collapses as a cone. For a split edge in a free face $\sigma$ with unique coface $\tau=\sigma*p$, remove each daughter of $\sigma$ with its daughter coface, then the common face with the common coface. For an edge in $\tau$ containing $p$, remove $\sigma$ with its incident daughter and then the shared face with the other daughter. In each case the open faces removed lie precisely in the two old open faces. All other free pairs persist unless their coface contains the split edge. If the omitted facet itself splits, omit one daughter and collapse the sibling through their shared interior face first. This produces a specific $L,T$ with $L-\{T\}$ collapsible. After resolving self-pastes by joining cylinders, triangulate overlaps on common subdivisions and extend into each ball with a private cone vertex. Cap the boundary $L$ by $v*L$ and take $F=v*T$. Cone the collapse list without removing base faces, then collapse the final apex edge through $v$. This is relative to the old exterior. Coning its prescribed boundary map identifies the new cap with the omitted ball. The certificate algorithms above apply directly to the resulting complex $K$. There is no assumption about collapsibility for a preassigned facet of an arbitrary triangulation.

## 3. Three pairs, one Laurent parameter

**Application 6.** C `C:fields` and `C:match`, F 2591–2725, 16082–16119 and 19713–19753. Use independent indeterminates $x,y,X,Y$ over $k$, then take the fraction field and an algebraic closure. Reuse the letters $x,y$ here only for trace parameters. Diagonalizing a determinant-one pair uses the following witnesses for the three assignments $(a,b,d)=(x,y,x),(X,Y,y),(X,x,Y)$, with $d$ the commutator trace. Solve
$$
 c^2-abc+a^2+b^2-2-d=0,\qquad \lambda+\lambda^{-1}=a .
$$
Use
$$
 A=\operatorname{diag}(\lambda,\lambda^{-1}),\quad
 B=\begin{pmatrix}r&1\\rs-1&s\end{pmatrix},\qquad
 r=\frac{c-\lambda^{-1}b}{\lambda-\lambda^{-1}},\quad
 s=\frac{\lambda b-c}{\lambda-\lambda^{-1}} .
$$
These have determinant one and traces $a,b,c$ on $A,B,AB$. Since $\lambda\ne\lambda^{-1}$ and $d\ne2$, the lower entry cannot vanish. Otherwise the triangular commutator would have trace 2. The same test on the ordered eigenlines works in the truncated rings by the unit constant terms. In a general frame the determinants formed by one column from each eigenprojector generate the unit ideal. Expand $\det(P_++P_-)=1$ and discard the two same-projector terms. This also verifies the local frame cover of F 16254–16273 without requiring a maximal-ideal test.

Let $u=a^2,v=b^2,w=c^2,z=abc,D=d^2$. The determinant-one identities give
$$
 z=\tfrac12(uv+w-p_{AB^{-1}}),\qquad z^2=uvw,\qquad d=u+v+w-z-2 .
$$
The inverse formulas and $BA=(c-ab)I+bA+aB-AB$ give a literal four-entry polynomial recurrence on $I,A,B,AB$. The two letter parities on $a,b$ add on $c$. In the square of the trace all three exponents are consequently even together or odd together. Thus every additional squared word trace uses $u,v,w,z$ with no independent choice of signs.

The pants test $(t_1+t_2+t_3-4)^2-t_1t_2t_3$ has constant term 16 even with repeats. The free cable readings $x^2,X^2$ are independent. The product over signs of the discriminant for $c$ is $((u-4)(v-4)-8)^2-16D$, with constant term 64. Over the three independent **unmatched** entries $u,v,D$ the equations
$$
 d^2=D,\qquad z^2-uvz+uv(u+v-2-d)=0
$$
are monic with derivatives $2d$ and $2z-uv$ units after these tests. The latter square is $uv((u-4)(v-4)+4(d-2))$. Ordered roots used for diagonalization descend one quadratic extension at a time by the basis consisting of 1 and the centered root, on which the switch acts as $1,-1$. The remaining basis over the three entries is $1,d,z,dz$. At order $n>0$ of either equation, set the unknown coefficient temporarily to zero, negate the resulting order-$n$ error and divide by the corresponding derivative at zero. Do $d$ first and then $z$. This procedure respects earlier coefficients at every order. Assign $x^2,y^2,X^2,Y^2$ to the polygon constants, 1 to each first coefficient and 0 to the higher independent ones. Nine triple differences and two cable differences have the identity minor on the eleven left variables, including the two different left coordinates of row $03$ incident to polygon 0. This evaluation inverts the ordinary joint denominators and every required first coefficient. It works on each given finite expression after going to its largest order. A relation $a_0+a_1 t_0=0$ on the zeroth polygon-0 reading with $a_i\in k$ therefore gives $a_0+a_1 x^2=0$, forcing both coefficients zero. This field test concerns the underlying ring and need not respect the internal grading.

**Application 7.** C `C:fields` and `C:match`, F 2733–2945, 11148–11172, 11427–11447 and 16750–16776. I checked the following restrictions on the finite tests.

* A good prefix of prime choices has a bounded bit code with a $\Pi^0_1$ disjointness condition. Simultaneous failure on $u$ gives $s=i+au$ and $tu^m\in I$, hence $ts^m\in I$ in the old system. Bounded existential quantification of the good-prefix condition stays $\Pi^0_1$ by $\Sigma^0_1$ collection. Use this induction for arbitrarily long finite prefixes. The tree checking only bounded failures has an infinite path by weak König's lemma, and the resulting bits decide quotient equality. A prime through a proper ideal of maximal minors suffices at F 16765–16773, since over the algebraic closure of its fraction field all the minors would vanish, while the inverted single-leg fields still inject. The fiber injectivity used there is a separate input of the handle argument. The annihilator of a specified cycle in a localized presentation has positive witnesses by supplying the clearing multiplier and primitive. A prime missing all powers of a designated element applies when no power kills this class.
* For algebraic closure, name one root per monic polynomial in earlier terms, with a finite predecessor list. A relation for 1 would already occur on a finite triangular list, impossible by successive monic division. In the prime quotient a single element is in a finite span of bounded monomials, so powers satisfy a polynomial relation. Cancel its initial power for a nonzero element to obtain an inverse. For domination retain $1\notin\mathfrak m C$. If adjoining either $u$ or $u^{-1}$ failed, write the two expressions for 1 of degrees $p,q$ with coefficients in $\mathfrak m C$. On the list $u^{-q},\dots,u^p$ multiply the first expression by each nonpositive power and the second by each positive one. This gives $v=Dv$ on that same list. The adjugate forces $\det(I-D)=0$ at the entry 1, contrary to its reduction modulo $\mathfrak m C$. Orientations alone need not decide subring membership. For a finite clause list choose orientations for all required inversions, then actual membership bits in that extension for its finitely many named elements. The largest number of distinct positive tests simultaneously witnessed exists by bounded $\Sigma^0_1$ maximization. A realizing list gives all bits. Apply weak König's lemma to the **membership** clauses. This gives the valuation ring and its residue equality, with no unbounded search for negative answers.
* For a proposed polar coefficient keep the basic lists and this one additional word. In the $\mathbb Q$-algebra generated by $\tilde b_{g,j}=r^j b_{g,j}$ for a common indeterminate $r$, the ideal of the nonzero indices misses all nonzero rational polynomials in the four self constants of $03,12$. Indeed an ideal relation gives, on taking its $r^0$ coefficient, exactly a forbidden $f(L)+Q=0$ of F 2875–2886. Every monomial in the extra term retains a nonzero index. The four constants occur once per polygon. Contract the dominating valuation from the algebraic closure of the fraction field to the localization at the selected prime. The four residues remain independent and each nonzero entry of nonzero index has positive valuation. Minimize $v(\tilde b_{g,-n})/n$ among nonzero coefficients in the **finite** principal parts, by comparing divisibility of powers. Choose $\lambda^n=\tilde b_{g,-n}$. The substitution $s\mapsto\lambda s$ makes every coefficient integral, kills the positive exponents on reduction and gives coefficient 1 at the chosen negative exponent. Any coefficient of any product uses a finite sum by the individual pole bounds. Reduction therefore gives polynomial readings in $s^{-1}$ in one field, retaining all matched squares. This uses neither a common bound for all words nor separate parameters for the three rows.

For clarity the contradiction in the last step includes a descent with unknown signs. In the Fricke equation
$$
 U^2+V^2+W^2-UVW=\alpha U+\beta V+\gamma W+\eta
$$
store the polynomial squares, triple product, the three constant roots, and each polynomial coordinate with nonzero linear coefficient. With two independent constants the quadratic in each coordinate makes every pair independent. To see the rank bound of C 245–272 directly, for $r+1$ entries algebraic over $r$ parameters, write their monic equations with degrees $d_i$ and common nonvanishing denominator $h$. Let $D$ bound all numerator and denominator degrees and $m=\prod d_i$. On the formal list of $m$ bounded-exponent monomials each multiplication has denominator $h$. Thus for exponents less than $N$ in each of the $r+1$ entries the common factor $h^{(r+1)N}$ gives at most $m(D(r+1)N+1)^r$ coefficient rows. At $N=1+m(D(r+1)+1)^r$ this is at most $(N-1)N^r<N^{r+1}$, including $r=0$. A nonzero column relation gives a polynomial relation after cancelling that factor. If one pair of constants were dependent, all three would be algebraic over at most one of the pair, contradicting this bound with the two independent entries.

Replace a largest coordinate by $W'=UV+\gamma-W$. For $\gamma=0$ update its square and the product to $U^2V^2-2UVW+W^2$ and $U^2V^2-UVW$. Otherwise $UV=(UVW)/W$ is rational and has polynomial square, so is polynomial by relatively prime numerator and denominator. The remaining roots are uniquely determined to every requested order by the nonzero constant terms, dividing by twice that constant. Make a bounded record with a stop on any finite failure or zero degree and repeat the last state. On constants the transformation is an involution preserving the equation. Independence of every pair is a $\Pi^0_1$ condition preserved along the record by the rank calculation just given. State identities for the series, checked at arbitrary finite order, are also $\Pi^0_1$ on this record. A finite failure is thus excluded without using an induction assertion combining existence of the record and independence.

For positive half-degrees $r\le s\le h$ of the squares, $s=h$ would give an uncancelled top triple-product term. Otherwise $h=r+s$ by degree balance. From $WW'=U^2+V^2-\alpha U-\beta V-\eta$ the new half-degree is at most $2s-h<h$. One more step than the sum of the initial square degrees suffices. For a constant $U$ the translated conic has right side
$$
 \eta-U^2+\alpha U+
 \frac{\beta^2+U\beta\gamma+\gamma^2}{4-U^2}.
$$
It is nonzero since the cleared numerator has degree four in the transcendental $U$. If either remaining linear coefficient is nonzero, use $VW=(UVW)/U$ and the rational-square argument. Otherwise $V^2,W^2$ have the same square-free part up to units since their product is square. This part divides $VW$ and hence the nonzero constant in the conic, so both roots are polynomials as well. The two distinct linear factors of the translated quadratic form have constant nonzero product, hence both are constant. Reverse the involutions.

Apply this first with $a=d_{03}, b=d_{12}$ and $c=z/(ab)$ on row $03$ over $\mathbb Q$ with right side $a+2$. On $12$ take a series square root $X$ of polygon 2 and $Y=d_{45}$ over $\mathbb Q(d_{12})$ with right side $d_{12}+2$. The two new constants are independent there by independence of the polygon squares. At $45$ only the constant-coefficient quadratic for $c$ remains. Hence every squared word trace is constant, contradicting the surviving coefficient 1 at positive degree. No choice of an ordinary signed trace at an unmatched incidence has entered the support condition.

## 4. A signed comparison with explicit lifts

**Application 8.** C `C:angles` at 1843–1995 and F 7464–7528, 7606–7637, 8057–8064, 9802–9849, 9893–9907, 10498–10516, 10627–10671 and 11861–11923. At an empty torus collar use the cyclic closure of a simple oriented auxiliary with its reflected partner. The birth is the right unit, then move the auxiliary to the other side of the cut, use the cyclic balance, and apply the right counit. The two ends have identical configurations. No passages through old strands occur. Thus there is neither a bend shift nor a negative power to clear. Use the same closure with the opposite orientation on a second narrow collar. This gives an actual representative of the constant paired coefficient before localization. A single displacement is the oriented torus, as is checked on a transverse interval. The two together bound the intervening strip. Consequently the composite returns to the trivial lift with a relative comparison. It can be made on the collar first, where every component has boundary and the deck summand test applies. Only then put it in a closed face.

For an unlifted transport matrix $M$ the oriented readings are $\operatorname{tr}M$ and $\operatorname{tr}M^{-1}$. Their product is $(\operatorname{tr}M)^2/\det M$. For three cuffs with product 1, determinants multiply to 1, so simultaneous reversal preserves the trace product. Choosing determinant-one lifts for two and the inverse product for the third gives its value. On restoring an exceptional tube either oriented sheet on its filled leg contributes 2 by taking the meridian transverse to a longitude. Dividing by this factor on both sides gives the cable rule with exactly two free legs. It follows that the boundary insertion $b_i$ on each seam satisfies $b_i^2=\prod_{l\ni i}t_l$ with unchanged lift, for the ordinary paired slot readings $t_l$. Reflection uses the mate, and any affine change of the torus directions preserves the oriented sheet or reverses the orientation as a whole. The fixed normals here are the two interval coordinates. A tangential shear introduces no normal winding.

**Application 9.** F 20015–20282. On a classical pant write the preimage of $b_i$ as $f+gz$ in the chart $z^2=xyw$. The preimage exists by the strict map from the classical seam on the regular test. Do this over the three independent incident variables **before** matching. Comparing squares gives $2fg=0$. In the fraction field of the independent variables $xyw$ has odd order at $x$ and cannot be a square. Thus $g\ne0$, $f=0$ and $g^2=1$. The basis is $1,b_i$ regardless of this undetermined sign. Its change of basis persists after scalar extension.

In the fully sewn algebra put $B_{\rm s}=\prod_i b_i$, $T_{\rm s}=\prod_l t_l$, $u=B_{\rm s}T_{\rm s}^{-1}$ and $p=(1+u)/2$. The factors commute with one another by disjoint placement and balance. The square of the numerator has two copies of every $t_l$. Hence $u^2=1$. The commutator with each individual factor is locally nilpotent on cohomology by the length filtration of F 19623–19655. On a given cycle one uses its highest total length, applies the commuting action there, subtracts the boundary witnessing commutation and descends. The same argument can store the successive powers and primitives if a positive power is required at a layer. For a finite commuting list of operators killing the given vector at powers $n_i$, every monomial of degree greater than $\sum(n_i-1)$ kills it. Apply this to the commutator formulas at F 20058–20068. On a mixed eigenspace of left and right multiplication by $u$ the commutator is $\pm2$, so that space vanishes. The two idempotents are therefore central on cohomology.

Here is a direct comparison of the two contractions needed on the **closed** face $Y$. It determines the residual loop without a faithfulness assertion for forgetting lifts on $Y$. In each slot choose a transverse coordinate on $[-3,3]$ from its first bank toward its second, splitting the seams at 0. Use outgoing boundary orientations for both sheets, so they are opposite on this coordinate. Write $\sigma\in\{1,-1\}$ for the angle variation on an outward crossing of a boundary-oriented sheet. This sign is uniform since the normal followed by the boundary orientation gives the ambient orientation on every seam. Let $r_-,r_+$ be increasing ramps from 0 to 1 respectively on $[-2,-1]$ and $[1,2]$, constant on each complementary interval. The two real primitives are

$$
 f_T=\sigma(r_--r_+)\ \text{on the slots},\qquad f_T=0\ \text{elsewhere},
 \qquad f_B=f_T-\sigma .
$$

The slot primitive vanishes on the two exterior ends, and the seam primitive vanishes on all split tori. They define exactly the same circle map. Contract each primitive to zero by vertex interpolation on a subdivided prism, keeping the corresponding zero sets fixed. For the seam contraction followed by the inverse slot contraction, lift the first path by adding $\sigma$ so it starts at $f_T$. It ends at $\sigma$. The second ends at $f_T+\sigma$. Thus the loop has variation $\sigma$ everywhere. Reversing the comparison changes the sign. Degree $h=0$ of the sheets gives no permutation sign. F 7524–7528 reduces this loop to the spatially constant one with that variation, by subtracting the variation and contracting a real lift of the resulting difference.

For the action of any such loop $m$ on the empty filling, add $mt$ to all exterior and input angles of the placement prism. This commutes with substitution and moves the loop to the incoming side. At a paste across a closed edge surface, use the empty band $a_m$ of depth angle $m\rho(r)$ with $\rho(r)=\max(0,\min(1,3r-1))$. The path $c_X:x a_m\longrightarrow x$ on a right family has angle $mt$ on the old part and $m\max(\rho(r),t)$ on the added band. The outer angle stays zero mod 1 and the formulas agree at the inner end. Since $\rho(1-r)=1-\rho(r)$, the reflected band is $a_{-m}$ and the mate of its comparison is $c_X^{-1}$. This follows by retracing the two bands and using zero relative $H^0$ on a component meeting the edge. On closed components use the two reverse loops explicitly.

In the kernel conventions of F 8174–8205 and 20248–20268 the transformed vacuum $v:w\to P(u)$ is $P(c_U)(v a_m)c_W^{-1}$. The transformation of $v':d\to Q(w)$ is $Q(c_W)(v'a_m)c_D^{-1}$. Their composite after applying $Q$ to the first is
$$
 QP(c_U)\big((Q(v)v')a_m\big)c_D^{-1}.
$$
The two middle comparisons cancel at the **fixed** edge configuration. No shift occurs there. This transformation fixes a product identity and is compatible with each paste. Thus the loop fixes the empty class $k_O$ of the specified product presentation and $u k_O=k_O$. All these are finite comparisons at the given placements. The simultaneous angle addition on a word has the same end values at the two time faces and is compatible with all its face operations.

**Application 10.** F 18071–18175, 19757–19791 and 20284–20332. At a product bar the initial end is the target, the terminal end the reflected source. Use the two self actions by postcomposition and precomposition, respectively. The first coherent pants words can be $A,BA^{-1}B^{-1},[A,B]^{-1}$. The other cut exchanges $A,B$, and the commutator is inverted. The once-punctured torus transport can be put in determinant-one lifts of its free generators. Consequently the two placements give $a^2d$ and $b^2d$, with product $uvd^2$. This computation uses ordinary placements on the product with nonempty boundary, where the deck-summand comparison detects equality. It is independent of changing either lift by a sign. In the cable the two placements on opposite ends give $b^2$ by simultaneous reversal. Here $b$ denotes the cable boundary insertion. The whole product on the right-hand vacuum is therefore

$$
 (t_0t_1t_0)(t_2t_3t_1)(t_2t_0t_3)(t_0t_2)
 =t_0^4t_1^2t_2^3t_3^2 ,
$$

now indexing $t_j$ by polygon. The denominator has the same exponents by the slot column of §1. Equal variables on a polygon are justified by the marked product radii and the empty mate placements at the successive boundary intervals. The same calculation holds with a paired power already on polygon 0. Hence the two right-hand classes as well as $k_O$ survive the **plus** projection. Comparing only squares of isolated seam insertions would leave precisely this sign undecided.

## 5. From those images to the puncture

**Application 11.** F 18506–18513, 19623–19655, 19757–19884, 19901–20012, 20084–20107 and 20337–20394. Here is the exact lower-bound interface needed for the image calculation, with derived tensor products. Write $\delta=h+q$, and call a change strict when its cofiber has relative lower bound one on both sides. Required inputs are the handle comparison F 16082–16119 with its collar actions, the page bound on the empty filling and its cofiber over $R'$, and the polygon comparison injecting the matched ring into $H_\delta^0N$ with $N$ nonnegative. The arithmetic forms used for iterated layers are D `D:ordinary` and `D:seam`, including the [relative bars](bars.tex). I check the incidence, change-of-algebra and lowest-degree implications here.

Write $A$ for seam 3, $H$ for seams $0,1,2$, and $a$ for $03,13,23$. Each member of $H$ has two other slots $b$ going to $4,5,6,7$. The latter four sewn on their internal slots give $B$. With $S,R$ denoting classical and full seams and $J,C,E$ the jet, classical and full collars on the $H$ axes, the two paths use
$$
 \begin{aligned}
 F_0&=B\otimes_{C_b}S_H,& R'&=B\otimes_{E_b}R_H,\\
 F_1&=S_A\otimes_{J_a}F_0,& F_2&=R_A\otimes_{C_a}F_0,
 &R&=R_A\otimes_{E_a}R'.
 \end{aligned}
$$
Both paths insert the unit of $A$ in length zero and the same inclusions on $b$. Every slot occurs in $R'$, including the exposed $a$ slots. The page bound therefore passes to the final fractions by scalar extension of the restricted module and restriction of tests. The change $F_0\to R'$ uses only a proper subset of cuffs on each pant. For a nonnegative right $F_0$ test $T$, induction to $R'$ preserves lowest cohomology. Testing the page cofiber then makes
$$
 H_\delta^0 T\longrightarrow H_\delta^0(T\otimes_{F_0}K)
$$
injective and the target complex nonnegative. This holds for $K^+$ as well since the map given by $k_O$ factors through that direct summand.

On the other path $1,b_A$ is a free basis before matching and persists after tensoring over $J_a$. All remaining factors in $u$ are units over $H(F_0)$, so $1,u$ is another basis of $H(F_1)$ there. The plus summand is exactly multiplication by $p$ from the constant summand, with inverse twice the constant coefficient. This gives $F_0\simeq F_1^+$. For $N^+,K^+$ the tensor over $F_1$ already computes the tensor over $F_1^+$ by localization. An arbitrary nonnegative right $F_1$ test remains nonnegative on localization, so $K^+$ has relative bound zero over $F_1$.

For precision one can perform the remaining change by **five** uses of D `D:seam`. On $A$ take
$$
 C_a\otimes_{J_a}S_A
 \longrightarrow E_a\otimes_{C_a^A} S_A
 \longrightarrow R_A ,
$$
where $C_a^A$ uses the $A$ axes. The three transverse determinants have magnitudes $1,2,2$ by §1. On each $i=0,1,2$ take $E_{I_i}\otimes_{C_{I_i}}S_i\to R_i$ for all three cuffs $I_i$. Both adjacent factors now accept full collars. The required first jet is inverted at every slot. Each source $U$ is strict over its ordinary $S_i$ by the handle comparison. Each single cofiber has relative lower bound one over $S_i$ by first inducing the test to $U$.

For the right-action requirement of D, on the incident sewing bar the last term is the regular right $U$. In $V\otimes_U U'$ multiplication on this term gives $V'$ with the same other entries and the induced last attaching face. The identification is right $U$-linear since multiplication on $U'$ commutes with its right action and uses only the left action on that face. On multiple strings keep the regular factor until the representable contraction, with right input extended by the unit on every other entry. This gives the $(V,U)$ comparison of D. With common remaining denominators it is still the comparison
$$
 V_{\rm loc}\otimes_U U'\simeq
 V_{\rm loc}\otimes_V V'\simeq V'_{\rm loc}.
$$
Consequently the lower bound on $K^+$ passes through these five changes and the length-zero map on $H_\delta^0$ for $N^+,K^+$ is injective at each. Localize at the same $p$ on $R$ as at $F_1$. This proves the required injection from $H_\delta^0 N^+$ to $H_\delta^0(N^+\otimes_{R^+}K^+)$ at $k_O$, using the two equal composites. No induction on a lower bound for arbitrary prefixes over the whole sewn algebra is needed.

**Application 12.** F 7673–7751, 8288–8296, 20404–20493, 20930–20972 and D `D:interface`. Choose a small closed rational three-cube $D_0$ in an interior product chart of the mapping torus $W_B$ and a closed subinterval $J_0$ strictly inside its product interval, avoiding the old pastes. Split at the two ends and replace the middle by $(W_B\setminus\operatorname{Int} D_0)\times J_0$. The new boundary is
$$
 (D_0\times\partial J_0)\cup(\partial D_0\times J_0),
$$
a modelled three-sphere. Subdividing and routing every removed open path segment along this connected boundary proves connectedness.

Use all empty, trivially lifted indices and zero bar lengths. Put the empty identity on every product cap. For the second cycle replace just the identity of polygon 0 by the paired word of §4 in its $T^2\times I$ factor. The tensor of cycles at zero length has only the internal differential, and all empty shifts are zero. The two words therefore have bidegree $(0,0)$. On any free replacement use preimages up to boundary for these two cycles, keeping both primitives. This uses only the positive equalities of D.

Pasting the missing ball with its vacuum is linear at this same empty index. Reassociate first at the two separate closed surfaces $\partial D_0\times\partial J_0$ so the middle and the ball join along $\partial D_0\times J_0$. There are exactly three incident pieces at each end. The product cut gives $W_B\times J_0$ with its identity. The remaining two end collars contract. These comparisons fix the polygon word and send the punctured cycles to the corresponding closed cycles. On the closed presentation the projection of F 18148–18175 retains the vacuum at every slot and match, and maps the second word to the paired polygon-0 insertion. Thus after fractions and the plus projection their images are $1,t_0$ paired with $k_O$. By §4 neither is lost to the other summand. By Application 11 and the polygon injection any dependence of the punctured cycles gives the relation of Application 6. The two scalars must vanish.

In particular the relation test at the puncture is on the same two cycles regardless of a later trace. For a reverse arrow $f$ in a comparison, if $x=f(x')+du$ and $y=f(y')+dv$, a primitive $z'$ for $a x'+b y'$ gives $f(z')+a u+b v$ for $ax+by$. At a direct arrow use injectivity on this one combination. Thus witnesses for cycle images travel forward and witnesses for a proposed dependence travel back by two positive histories. The ball supplies such a dependence since its bidegree-$(0,0)$ cohomology is one-dimensional. This use at the last step needs D's comparisons in the entire subsequent context and the prescribed marked changes in C. It never asks for an induction on absence of all primitives.

## Findings and limits

C now specifies both the rational crossing window and the based parallel through the $45$ bar. Those choices work with the unparametrized holes and the actual external approach. The lift computation of §4 resolves the sign on the closed face without using the deck direct sum there. The prescribed refinement of the puncture supplies a collapsible complement with one selected facet. The construction yields the three witness lists for the original $K$ and requires no test for a move sequence in dimension four. No further TeX change is needed for the checked finite calculations. The size of the generated facet list is immaterial to this existence proof. I have given list constructors and their invariants, without expanding that list or relying on a computer calculation.

The outside descriptions credited in F §§5–7 supply motivation. The constructions and verifications here use the displayed mathematics in F, S and the local papers. There is no additional external theorem or computation assumed for these finite steps. For the full obstruction, D still has to establish the uniform cap and sweep comparisons, the handle comparison, and the page and polygon bounds in the auxiliary theory. Their general proofs are outside this application check. The final marked comparison through arbitrary ambient traces and conservation to first-order arithmetic belong to C and the logical assembly. The present result checks their specific inputs and does not give independent proofs of those general results.

### Texts checked

SHA-256 of the source bytes at the review, including the in-progress sections. For C, D and H the second digest identifies the stated initial lines including their original line endings, to distinguish later additions.

| Text | SHA-256 |
|---|---|
| F | `73717fffe1804ad89d16212d8a245fcab9a5a37400b8c259a1a33867fd35ac6e` |
| S | `0f1edee9489e4cbb4ab3deb35902567e793f4118b4d8db639c57415195ce1090` |
| C | `a38b4f01deca1342da634043a8cf9f3e228aa554d8917bad8c7efd8cfd7b5177` |
| C through 1003 | `92ef354b50a50369d01540a5ccf32b6f410cb5c9941ceab356fafb30671cc601` |
| D | `21adef6a55bfea685f0c68446e058803c8143b404283ee5e6eb57116a24310da` |
| D through 793 | `a45847f00f3ee62ed4c268f8f0f8e3ddfbd2a8701d5fdb4ea8ba2fde754d599a` |
| H | `1bf326e1ad83300edc0595356bd0b72f514a8323b762da3095700836898d46df` |
| H through 607 | `001528c7ee7a86b39a5b4ec3d3a153c2a5e062c6b497b777d662ae7d4780bd45` |
| [C notes](../C-notes.md) | `9be15acec56adffc024c08d1f808eee05412cf5344522290cf922ef537bef4bc` |
| [D notes](../D-notes.md) | `6004c3769dafb22a200b4d2c2a0e06d3fa83a33df3daa4cf8b7d7162916e193b` |
| [Feasibility](../FEASIBILITY.md) | `8edf670dd07d1822854915ea74524ced5b245cb5a7787e9fe999b8c569295c5e` |
| [Relative bars](bars.tex) | `014ea48712dabdc263aba2273eaeb78f371cf22fe68e622a9ca533c774696ba2` |
