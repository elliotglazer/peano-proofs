# Earlier marked measurements on the original positions

These calculations concern the first use of the sign tests in the ordinary comparison. I use the fixed old columns of I, Chapter 6 (`I.tex#L34163`), the full marking request at I, Proposition 8.11 (`I.tex#L43807`), and the order of the measurements in [the arithmetic comparison](../../../../releases/bsd-rank-v1.0.0/rank-equality.tex#L5385).

## The constraint missed by the example

Write $D=\langle e_1+a e_3,e_2+a e_4\rangle$, $R=\langle e_1,e_2\rangle$, $a=z^s$. In the exact example (`teams/09/jointprice-scope.tex#L297`) the two normal rows are $(-a,a,1,-1)$ and $(-a,-a^2,1,a)$. They are primitive of heights one and two when height is divided by $s$. Both graph columns are constant. Both images modulo $D$ are nonzero. The change from $e_2$ to $e_4$ in the moving column turns the image of the auxiliary dual packet from zero to the whole dual source. In both cases the moving dual image fills that source. This is exactly why the price difference changes from one to zero.

What prevents this on a real contact is an incidence on the source. A sign entry preserves both point conditions with those labels. After transport, the two dual images lie in the corresponding two source rectangles. If the ordinary labels can be divided between the two axes, the two images must have zero intersection. In particular the precise failure in the second example persists if all the separate shear and endpoint prices are measured exactly.

I first tried to fit the entire ordinary list on one axis. Its required vertical depth is close to $D$, which can be larger than the vertical span. The correct test puts a chosen label on both axes and allocates the other labels between them. At a split of scaled spans $a,c$ the useful inequality is $a+c/\nu>D$. Pick $\lambda$ a little above the cell frequencies and use ordinary depth $\lambda D/(Nk^2)$ instead of always using the coarse maximum $B_0/(Nk^2)$. The duration is governed by the vertical depth, so it does not decrease. The floors of $Na/D$ and $Nc/(\lambda D)$ have sum at least $N+2$ for large $N=4^n$. The two projections isolating a specified label can be chosen afresh for each test. They are used only in generic ranks. They are never applied after two points have merged at a prime.

This accounts for the original moving label too. The lower split suffices over a positive range, for instance $a=c=49/50$, $\nu\in[1,11/10]$ and $D=9/5$. At the full threshold use the altered real or Schur split. This last argument still needs one cone mapping to all the targets on the same term, including the moving point. The new calculation removes the special ordinary shortening from the independence proof only.

## Choosing on the given columns

Choosing a separate graph for each packet makes the test vacuous. On a ray fix the old, distinct wall labels $z,x$ and the common span step $h$. The row of their monomials identifies $B_m$ with $m$ copies of $B_1$. If $K$ is a point annihilator at depth $Dh$, then $K_{D+1}$ is complementary to $z B_D$. This uses precisely the clause of I, (6.6), allowing integer labels in addition to point labels. Thus in that row the point has a fixed matrix polynomial
\[
 P=x^D+\sum_{j<D}x^jz^{D-j}P_j.
\]
Multiplying it by the degree $s-1$ monomials gives the whole of $K_{D+s}$ by triangularity. Every proposed homogeneous graph on the ray is a single column $F$ at span $h$ if it commutes with both wall arrows. Its entire incidence with that point is the matrix division test $FP=QH$ for the two given point matrices. Solving for the leading coefficients of $H$ leaves linear constraints on $F$. This is one useful way to write the initial joint challenge. The old $P,Q$ stay fixed throughout. A candidate satisfying it for each label separately with a variable $F$ would have no such implication.

The small split list in the joint calculation (`teams/09/marks-combined.tex`) can actually be supplied on the old columns. Use exterior multiplication and contraction in two generators on four copies per fresh vertical axis, with the prescribed normalized copy count. For the ordinate take
\[
 W=L_1 XZ+D_1(X^2+aZ^2)+L_2 Z^2+D_2 bZ^2 .
\]
This gives the short equation, preserves the actual old point annihilators and works for the four and eight split entries. Use the substitution at the finest argument only and take all coarser entries by the homogeneous duplication identities. This avoids comparing independent choices at the different levels. The two affine Bézout certificates imply the pencil exactness by a two-variable Koszul calculation. A proof that these images are the true outcomes of the full angular extension would need more.

## Why the signs still matter

Changing parity on just one of the four-copy exterior factors interchanges the signs in one elementary image while preserving its old cones, packet tests and the other trial. The two probabilities of that signed test against any earlier increasing event then coincide. On the other hand the formula $V_q=-(I_q^+-I_q^-)/(4b_1)$ and the corresponding earlier coordinate give eight signed probability differences whose sum is $16b_1b_2\int\nu DD'$. At least one absolute difference is at least $2b_1b_2\int\nu DD'$. This is a quantitative obstruction on the actual split entries, even for zero graph cost. It only rules out an extension keeping the independent sign symmetry.

A different choice of constant matrices has no evident parity involution. Write $W=UX^2+TXZ+VZ^2$ at step $h$. Coefficient comparison gives $U^2=0$, $UT+TU=1$, $UV+VU=-T^2$. Then
\[
 (WU-UW)^2=Z^2(X-T^2 Z)^2,\qquad W(WU-UW)=-(WU-UW)W.
\]
The maps $Z^2$ and $WU-UW$ are both monic and shift the span by only $2h$. On duals pull the whole incidence formula back by the two epis. The inverse image along the free variables commutes with elimination because every witness lifts. The comparison uses the rank distance of each pair of lifted inputs. It costs at most $4Lh$ for the whole test if the coefficients preserve the packets. The graph of a coarse doubled section is counted once, since the sign change is polynomial through every doubling. For these estimates first approximate the coarse cones, only then choose the finer division coordinate. This prevents the size of a finer cone expansion from entering $L$.

There is a logical pitfall in the preceding calculation. In a true action the abscissas need not be the two selected unmarked walls. Equating the coefficient of $x^3z$ with one in that basis could be false. The true abscissas have their own repeated-row calculation by the pencil laws. Extract $U$ in this latter basis instead. It is then a visible projected relation, with the quartic identities. The inverse monomial row does preserve disjoint packets, by the full rank of the subrow on them. On the fresh packet its image need not fill the required subspace. The leak
\[
 u_m=|G_m(U) K_m+K_m|-|K_m|
\]
is the missing measurement. The sign comparison loses at most $2(u_m+u_{m+2})$ in that occurrence. The lower bound from the two-trial law forces a positive sum of leaks.

To localize this test, a wall of an old label identifies the actual packet quotients $C_j=B_j/K_j$ at every span from $D=\lceil d/h\rceil$ onwards. On the identified quotient the two genuine abscissas commute and generate jointly. If their common kernel has rank $\tau$, it lies in each image of $X^i$ since $Z$ is onto modulo that image and has zero kernel there. Thus $n\tau\le|C_D|$ at every requested finite $n$. This avoids an unjustified assertion of exact invertibility of either abscissa on an old point. The rank missing from $XK_m+ZK_m$ in $K_{m+1}$ is exactly $\tau$ above the first step. Expanding through sums of monomials, charging a string of $j$ translates at cost $j\tau$, gives
\[
 u_{D+s}\le s u_{D+1}+\binom{s}{2}|C_D|/n.
\]
Taking a large finite $n$ costs tests on this very quotient. It adds no physical widths. With the occurrence units of the two-trial comparison the sum of the factors $s|B_1|$ stays bounded uniformly as $h$ decreases. Consequently the first-span obstruction (`teams/09/marks-density.tex`) has a strictly positive relative size independent of the chosen fine level.
## A check on the scope of this obstruction

I tried to force every leak to vanish by saturating the single-column identities. This fails. The following construction led to the simultaneous ray (`teams/09/marks-ray.tex`) and its divided version (`teams/09/marks-division.tex`).

With $Q(x)=x^2+\rho x+\rho^2+a$ and $\rho^3+a\rho+b=0$, take the pair of polynomials of degrees below $m$ and the homogeneous matrix with off-diagonal entries $(X-\rho Z)Z$ and $X^2+\rho XZ+(\rho^2+a)Z^2$. At a formal point put the condition $g-\alpha f=0$ to order $2D$, where $\alpha^2=Q(x)/(x-\rho)$. This is preserved by the ordinate. The coefficient of $X^2$ sends $(f,g)$ to $(0,f)$. Thus simultaneous membership of a pair and its coefficient image means that both $f$ and $g$ vanish to order $2D$, and the normalized leak is $(m-D)_+-(m-2D)_+$. The leak is as large as permitted when $m\ge2D$.

One must still realize the full packet rank identities, including their meeting with the wall conditions, and the local ones too. For the jets use $y=T^2x$, $\gamma=T\alpha$, and centers $C^{2i}$. At $T=0$ the scaled square root becomes the branch of $\sqrt y$ at each center. After the change $y=z^2$ the difference is $g(z^2)-zf(z^2)$, an unrestricted polynomial of degree below $2\sum_i D_i$ at the square rank test. Its ordinary remainder map is invertible for every sign choice. Applying the same argument modulo odd primes avoids factorials in the coefficient tests. Scalar determinants of all these tests have a product with nonzero constant coefficient in $T$ modulo each listed prime as polynomials in $C$. Substituting $T=C^M$ for large $M$, followed by $C^N+1=0$ at large power-of-two $N$, gives one rational algebra free over the local denominator ring. Each reduction works by the order of a putative common root. Distinct wall conditions are divided out first, since they are units at the chosen nodes.

For a mesh finer by a factor $d>1$ the plain power $Y^d$ can give a square leading branch, invalidating the interpolation argument. Use instead $v=Y^d/(Y^{d-1}+T)$ in the affine chart. It has the original nonsquare leading branch at $T=0$ and good homogeneous charts at the chosen unit $T$. This preserves the determinant argument and permits all the dyadic powers and divisions on the prescribed mesh. The construction gives a coherent replacement for one ray. Its centers are free algebraic choices. They do not encode a preexisting assignment of the horizontal elliptic data to the vertical point labels.

## A finite return from a tensor array

The original global choice of the cheapest conditioned system is unsuitable in weak arithmetic. What the tensor step actually needs is a finite menu of strict successes whenever the unmarked ranks approximately satisfy finitely many external tensor tests. A success supplies a positive fraction of a spectator with small first-action defect. The tensor test and this menu have no old slot prices as variables. The positive search uses the closed-choice alternative of the finite descent (`teams/06/incidence-descent.tex#L337`) on all selected tensor solutions with the stated hereditary rules.

At a missed external comparison, split by the two endpoints of the failed interval. Let $x_i$ be a normalized rank in the old array and $x_i^M$ its readings on the new steps. The averages are at most the old value, because a graded matrix image lies in the grade of its old image. Put $\phi(t)=2t-t^2/2$. Then
\[
 \phi(x_i)-\sum_M w_M\phi(x_i^M)
 =(2-x_i)\left(x_i-\sum_Mw_M x_i^M\right)
  +\tfrac12\sum_M w_M(x_i-x_i^M)^2 .
\]
A failure $w_M|x_i-x_i^M|>\delta/2$ drops potential by at least $\delta^2/8$. A passing menu finishes an interval of relative mass at least $\alpha$. In $1+\sum_i\phi(x_i)$ these give the same kind of bound on the active mass, independent of arity. Discarding tiny intervals avoids divisions by unknown small ranks. Use fresh positions for every possible expansion, extending finished steps by the identity. A single root filtration can thus be prescribed by a finite tree before any physical measurements. The original horizontal bound is inherited only after adding all the grades.

The diagonal calculation also has to be finite in the number of directions. I used canonical integer increases by an alternate wall, with simultaneous larger levels for each path. The assertions on all codes of a face size are weak comparisons of the computed ranks, hence admit relative $\Pi_1$ induction. For a section the equation $w^-i_{A+H}y=w^+D(s)i_Ax$ gives a partial graph with small missing domain. Its extension to an arbitrary total arrow could destroy an incidence. All tests use the graph itself and the actual domain. On a translated point system, compute the right side by the split action before restriction. Uniqueness of the ambient solution transports any translated solution. No monicity between the two face quotients is required.

## Local check and the remaining order

For a projected kernel, specializing the kernel at the end and solving its reduced equations need not agree. The defect of $F$ is $\Delta(F)=H r(F)-\ell(\operatorname{im}\bar F)$. In a square whose two vertical maps are onto modulo small errors $u,v$, the new defect is bounded by the old one plus $u+v$, the target dimension difference in bar units and the two commutation errors. The first map controls the excess of the new generic rank. The second controls the loss of the old local image. The two matrices for $\pi_x\ker G$ are $G$ and $G(0,y)$, and their defects bound the two directed differences separately. Thus a full matching period at width $\beta$ bounds the sum of discrepancies by $2HB(\beta-b_0)$ without a prior assumption on the proportion of each new projected cut in each band. This uses the actual unmarked evaluation squares and the old clear tape graphs.

The unresolved step is existence on all the selected tensor rank problems of the earlier padded program, for instance from a recovered chain with its first-variation upper bounds and its cross moments. A separate issue is joint supply of the original unmarked physical diagrams and of the angular and positive-path identities. The independent Clifford copies do not solve this, as the explicit signed obstruction shows. The old price counterexample also does not decide it, since its bad case violates the necessary two-column incidence. The results here reduce the initial comparison to specified old operations and give an additional compulsory quantitative reading on any proposed solution.
