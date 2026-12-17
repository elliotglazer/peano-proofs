# Finite covers in the complete-sum argument

Mathematical working sheets for W103, 17 December 2026. These edited notes record the checks and intermediate arguments leading from [W95](../../history/editions/pg156/W95) to the [current paper](../prime-gaps-156-pa.pdf). The distinction between a proof for the coded variable prime and a check on a finite list is essential. Only the former supplies K. See [C19](../COMPUTATIONS.md) for the examples.

## 1. A test with a wild group and even order

Let $p$ be odd and $m\mid p-1$. Take

$$
 U=\mathbb G_m,\qquad Y=\mathbb A^1-\mathbb F_p,\qquad
 t=(y^p-y)^m .
$$

This is an étale torsor with group $G=\{y\mapsto ay+b:a^m=1,\ b\in\mathbb F_p\}$ acting on the left. A finite point in the boundary has cyclic stabilizer of order $m$ acting tamely. At infinity, with $u=1/y$, the transform is $u/(a+bu)$. Its difference from $u$ has order two for a nonidentity translation and order one for $a\ne1$. Consequently $G_1$ at infinity is the translation subgroup $P$, and $G_2=1$. Every other positive ramification group is trivial. Geometrically $\chi_c(Y)=1-p$.

Write $[g]$ for the class of $g$ in the additive quotient of the group ring. A regular-module calculation in §4 should produce the element

$$
 -\frac1m[1]+\frac1{pm}\sum_{h\in P}[h].
$$

For even $m$ neither contribution to the identity coefficient can be reduced separately at 2. Together they give $(1-p)/(pm)$, integral at 2. Every nonidentity translation has centralizer of order $p$ and conjugacy class of size $m$. Its class coefficient is $1/p$ and that times the centralizer size is one, precisely the fixed-point correction at infinity. All other coefficients vanish. Contracting with the permutation representation on $\mathbb F_p$ gives $-(p-1)/m$, also the negative of the Swan conductor since $\dim V^P=1$. Thus an argument in which one first divides by the whole inertia order in the residue ring fails even for a rational covering curve.

For $Q=p^n$ and $g\in G$, the equation $y^Q=g y$ has $Q$ simple roots on the affine line. The open curve loses the fixed points of $g$ on $\mathbb F_p$. Equivalently the proper-curve count first gives $Q+1$ and one must remove infinity too. This checks the boundary subtraction for the Frobenius trace, as distinct from the identity-chain trace above.

A second calculation works fibre by fibre. For $w=y^p-y$ the arithmetic Frobenius has multiplier $a=w^{Q-1}=t^{(Q-1)/m}$. The difference $y^Q-ay$ belongs to $\mathbb F_p$. For $a\ne1$ all translations with that multiplier are conjugate. For $a=1$ use any $m$-th root $w\in\mathbb F_Q$ of $t$ and the translation $\mathrm{Tr}_{\mathbb F_Q/\mathbb F_p}(w)$. Its conjugacy class is independent of the root. In the left-action convention the geometric action on the chosen point uses the inverse affine map. Passing to right deck notation consistently inverts the identification of the deck group with the opposite group. In particular a sum over the entire base could hide an erroneous inversion. The explicit multiplier on each fibre gives the individual test.

The [exact program](../../../scripts/prime-gaps-156/torsors156.py) runs both computations at $p=5,7,11,13,17,19$, all $m\mid p-1$ and $n=1,2$. The centralizer multiplier is applied as an integer. The output includes the number of fibres distinguishing the inverse multiplier and a deliberate missing-boundary test.

## 2. The character of a framed torsor

For $z(gh)=z(g)+g z(h)$ the affine action is $u\mapsto gu+z(g)$. Thus $z|_I=\delta b$ means the fixed origin is $-b$. Using $+b$ here would change the sign in the transport formula. If $\theta$ sends the old inertia into $\gamma I'\gamma^{-1}$ and $D$ transports the coefficients, then the new fixed origin is

$$
 \gamma^{-1}(-Db)+z'(\gamma^{-1})
 =-\gamma^{-1}\big(Db+z'(\gamma)\big),\qquad z'=Dz\theta^{-1}.
$$

The defect descends to the local term by $\gamma^{-1}D$. These formulas give natural maps before any cohomology is taken. In particular they commute with right multiplication on the regular module. The calculation with right translation by $g^{-1}$ tests the coefficient of $[g]$ multiplied by $|C_G(g)|$. One may extract it in characteristic zero for the fixed finite cover and retain the resulting integral identity in the free class module. Changing covers at the same time as the precision would not justify dividing by the sequence of centralizer orders.

## 3. Local freeness without a depth theorem

On $A=R[u]$ for the strict henselian discrete valuation ring $R$, write $z$ for the parameter and take $v=u-u_0$. In a product of finite separable field extensions an element is integral exactly when all its characteristic coefficients lie in the base, by the normality of $A$ and Cayley–Hamilton. If $vw=zw'$ in the integral closure, the coefficients of $w/z=w'/v$ are in $A[1/z]\cap A[1/v]=A$. This shows that $v$ acts injectively after reduction by $z$. Localize at the point and lift a basis over the local ring on the special line. A kernel relation is divisible by $z$ as a relation, so the kernel vanishes by Nakayama. This proves local freeness and explains why the inverse images of the removed sections are flat.

Simply counting the geometric generic and special components would miss intersections of special branches. Use the conductor square on the special curve, with the section on every branch specified by the original local frame. The marks make the gluing equivariant. Lift the algebra, its group action and the marks together. After approximation of the formal coefficients, first test that the presentation has full column rank on the line. Then lift the local bases over the special covering algebra. Trace and torsor determinants are tested on this locus, which contains the full special fibre. Their failure locus is closed and proper over the trait. It has empty image. This route avoids assuming flatness of a formal algebra on dimensional grounds.

## 4. Products of curves and the arithmetic strength

The degree of a sum of maps to the Jacobian is controlled on the ordered product. In the intersection with $j$ factors a term using one index only once has zero fibre degree. Each surviving term uses every index twice. Identifying two indices by one diagonal therefore contributes a factor of four in the recurrence for $N_j$. This gives $N_g(\Theta)=(g!)^2$. One factorial comes from the ordered Abel map. Both factorials occur in integer lengths, never as units in the coefficient field of the underlying curve.

Locally a family of effective divisors has coordinates given by the determinant of multiplication by $\sum T_j h_j$. Its coefficients are orbit sums of distinct tensors. Using all permutations with their repetitions would introduce factorials which could vanish in the ground field. Restricting the parameter base to reduced charts is sufficient here.

For the auxiliary valuation, complete each member of a countable list of number fields at a compatible prime. In a finite splitting calculation approximate a monic integral squarefree polynomial of discriminant valuation $d$ to precision greater than $2d+1$. The nearby splitting polynomial has derivative valuations at most $d$ at its roots. Newton correction occurs in the same finite completion and preserves distinctness. Algebraic operations on an otherwise countable matrix field can thus use polynomial-and-disk descriptions. This does not call for the set of all Cauchy sequences.

## 5. The change of pole

Keep the trace vector zero on its old deleted indices and put all differences from the actual vector in an error of bounded Euclidean norm. The new pole is regular for the old system because the starting index and every earlier pole are distinct from it. The compression of the operator deletes just this new coordinate infinity, while zero in the new chart represents the original infinity. At a collision $x\in S$ the fibre is $Y$, since $x$ has already been removed. It is only necessary to bound its individual sum. The moving section is used in the specialization lemma on the open over which it is disjoint from the fixed sections.

If $u=r+b$ is rank plus total Swan conductor, then the next rank is at most $16u$, the next Swan sum at most $116u$ and the next error at most $4E+16\sqrt 5\,u$. The initial value $u+E$ is four. This gives $4\cdot256^3=67108864$ after the three remaining operations. The round bound $10^9$ in K is more than sufficient. A bad input is covered by applying the same proof to the reversed adjoint product when the output is good. The incidence argument in Appendix A treats the projections with both endpoints bad separately.

## 6. Passing between valuations, matrices and classes

Additional working argument for the first tagged version. Suppose the coefficient prime divides the order of a finite arithmetic trivializing group $G$. There are two temptations here. One is to identify an exact functor with a vector space of invariants by averaging over $G$. Another is to divide the ordinary trace on the regular representation by a centralizer order after reduction. Both divisions can fail. The computation in §1 above already exhibits the problem with a tame factor of even order.

Write $R=(\mathcal O/\lambda^a)[G]$. For an additive exact functor $T$ on finite left modules, put $P=T(R)$ with right multiplication induced from the right translations. A finite presentation of $M$ gives $P\otimes_R M=T(M)$, since on free modules the identification respects all matrices. To see what exactness adds, choose a row $p$ of right module generators of $P$. Put the relations in columns of a matrix $A$. Then $pA=0$. Take the kernel $K$ of the map on free **left** modules given by right multiplication of rows by $A$. The kernel after tensoring is the image of $P\otimes_R K$, so

$$
                 p=\sum_j t_j k_j,\qquad t_j\in P,\quad k_j A=0.
$$

Lift the $t_j$ to the free right module presenting $P$. The same formula now gives a row lifting $p$ with **every** relation still zero. Its entries define a section. Applying this to each of the two terms of the framed complex gives projectivity at every precision. For a square-zero ideal, $e'=3e^2-2e^3$ corrects an approximate idempotent since

$$
 (e')^2-e'=e^2(e-1)^2(2e-3)(2e+1).
$$

One can thus keep the same finite covering and lift the trace to characteristic zero. Only after identifying the coefficient of each conjugacy class in the free class module should one reduce and pair with a varying lattice. Even for a fixed wild image, reduction of the individual terms of the rational Swan formula could fail.

There is a parallel issue about degrees in §3. On a smooth curve a finite map $f$ takes a geometric point to its image with coefficient one under pushforward. Under pullback the coefficient is the ramification index. Even a purely inseparable map has this distinction. For an element integral at every point above a given place, the order of its norm is the length of the cokernel of multiplication on the whole finite free module. It is the sum of the orders at those points. Dividing two such identities proves the norm formula on principal divisors. Thus the chart expression on an effective divisor descends through the symmetric power to a regular group endomorphism $f_*$, with no separability condition on $f$. The determinant calculation applies to this endomorphism. The geometric trace uses $f^*$, so the finite character pairing at the end of §3 is still required.
