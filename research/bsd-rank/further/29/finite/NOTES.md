# Research notes on the finite modularity comparison

The references and line numbers are in `REVIEW.md`. Write $I=\mathrm I\Sigma_1$. All ranks and coefficient orders here are input-dependent integers.

## 1. Which integer must the final lift divide?

Let $P$ be free over $\mathbb Z$, $r=\operatorname{rk}P$, and $A_i$ commuting operators. Stack the equations $A_i v=0$. A full column rank obstruction has a certificate of $r$ independent rows. If $C=\sum L_i A_i$ is the corresponding matrix, the simplest relation to try is
$$
                         \det(C-\sum X_iL_i).
$$
Substitution of matrices for the $X_i$ is valid in a commutative algebra. Treating $L_i$ themselves as endomorphisms commuting with the substituted operators would be incorrect. For example the two diagonal matrix units commute, and the row permutation interchanging their basis vectors does not commute with either one. The correct calculation keeps the entries of each $L_i$ as integers and lets the new matrix act on the column of basis columns through the transposed representation. Row $j$ gives $C^te_j-\sum A_i^t L_i^te_j=0$. The adjugate then annihilates every $e_j$ by the same determinant. This gives an exact relation without dividing by a scalar, even for a nonreduced algebra. An equivalent formulation presents the dual module over the polynomial ring by the rows of $A_i-X_i1$. Each maximal minor of the presentation kills the module.

This repairs two shortcuts.

* With $A_1=\mathrm{diag}(0,1)$ and $A_2=\mathrm{diag}(1,0)$ each separate determinant vanishes but the stack has full column rank. The minor of rows two and three has determinant $-1$.
* With $A_1=1$ and $A_2$ the matrix for a quarter turn, the sum of the two squares vanishes and the stack still has full column rank. Self-adjointness in a positive pairing excludes this on the cusp space, as MI 42.4 requires. The row relation avoids this use of positivity.

One can also use the fixed $L_i=A_i^t$ for a single polynomial without any row search. By Cauchy–Binet the constant is then the sum of the squares of the maximal minors. This can cost the larger height $r!\max(1,|J|rH^2)^r$. Picking a failing minor costs just $r!H^r$. The use of $L_i=A_i$ gives the original constant $\Lambda$ directly. A proof from a bare assertion $\Lambda=0$ still needs the self-adjointness argument or an alternative real comparison. The new proof starts earlier, from the simultaneous trace operators, and concludes $\Lambda=0$ after constructing the common eigenvector.

## 2. Which algebra and which height?

The length comparison distinguishes three ranks. Write $m$ for an upper bound on free module ranks, $r$ for the rank of the parabolic lattice in the last test and $s$ for the rank of the stack. The same notation $r$ in MI (24.1) counts ideal generators. Denote that last number by $r_0$ here. Use all bases and those lower levels needed by the omitted-prime identities. A sum uses the sum of full ranks. The augmentation bounds each individual free rank by twice the number of base cosets. This is why $m$ can precede the auxiliary extension.

With $n$ auxiliary primes and $t$ framed places, put $d=n+3t+1$. One of these parameters is the uniformizer. With the finite free bound $g$ and killing power $\mu$, use
$$
 G_0=g\sum_{a<\mu}r_0^a,\qquad V(u)=1+g(u-1),\qquad
 K(u)=\max(d,V(u),2^d d\,m G_0 V(u)(m+1)^{d-1}).
$$
The $a$th graded piece of the image by the component ideal uses at most $mr_0^a$ generators over the reduced component. The norm cost $V(u)$ is paid on each reduced component. A power of the ideal changes the generator count. It does not require a norm on the thickened ring, where a nilpotent of finite order could have zero norm. At $j=1+\max(2b,K(u))$ the lower length from an entry of order at most $b$ is at least $(j/2)^d/d!$. The upper length for a survivor modulo order $u$ killing the image is at most $mG_0V(u)(mj+d)^{d-1}/(d-1)!$. The inequality $mj+d\le(m+1)j$ gives strict separation, including $d=1$.

At $81$ the mixed direction and curve point used only in the local equation are projected away before the global tangent count. If $a\le t-1$ places away from three are singular and $\beta\in\{0,1\}$ indicates the monic quadratic at three, the basic bound is $g_0=4^a2^\beta$. Keep the uniformizer variable in the initial form. Specializing it to zero can turn $Y^2+TX$ into a square. In the inverted case reduce the actual polynomial by $\pi^2+3\pi+3$ first. For remainder $w_0+\pi w_1$ with orders $v_i$, the norm has order $\min(2v_0,1+2v_1)$. The two terms have opposite parity in order, and $3w_0w_1$ has strictly higher order than the minimum. Survival at $u$ implies $\min(v_0,1+v_1)<u$, hence the norm has order at most $2(u-1)$. This gives $g=2\cdot4^t$ even including both extra factors. A basis of degrees at most $a+\beta$ requires table entries through $L+a+\beta$ for the filtered norm at $L$. These are computations with chosen polynomial lifts. Reducing the coefficients before division can lose powers.

For addition write $S=Rs$, let $Ci=f$ on the lower module, and suppose $S$ vanishes on the split kernel of $C$ to order $j$. With a left inverse $L$ of $i$ and right inverse $D'$ of $C$, the identity $1-D'C$ lands in the kernel. Hence $S=LS D'f=Hf$ downstairs. Only $Sf=fS$ is needed for $H^a f^a=S^a$, by induction. Padding the characteristic polynomial of $H$ to degree $m$ and multiplying by $f^m$ on the right yields
$$
                  S^m+\sum_{a=1}^m c_a S^{m-a} f^a=0.
$$
Replace $S$ by the scalar $rs$ and lift $c_a$ using variable lifts only on the smaller image. The orders force $(rs)^m\in(f)$ on the intersection jet, a contradiction. A second count gives survival after multiplying by the selector for the added prime. A split retraction identifies the intersection with the ambient jet ideal on a signed kernel. No assumption that $R$ acts by $r$ on every vector enters the argument.

For removal use instead the identity with leading term $(Y_*^2rsX_{ab})^m$ and terms in the two inertia entries. Its coefficient substitutions are again on the smaller image. On the test point both inertia entries vanish. The leading term survives by the strict order estimate below. This argument never cancels $X_{ab}$ or a factor divisible by the coefficient prime.

At the terminal item the annihilating lift must act on the full augmentation. Its padded characteristic polynomial then has all nonleading coefficients in the variable ideal. These coefficients have lifts on the smaller image preserving that ideal. The same count says the target scalar raised to $m$ vanishes to order $mk$, so the scalar vanishes to order $k$. For a $w$th power and a target with $v_{\varpi'}(\ell)=e'$, use $k=e'w k_0$. This gives $v_\ell(\det C)\ge k_0$. It would be insufficient merely to vanish modulo the residual maximal ideal. The rank-zero full lattice instead gives the relation $1=0$ on the augmentation and thus an impossible target test.

## 3. The order of the levels

Fix the initial selections, components, all omitted levels and ordered roots. For the terminal test include $J_Y$ for its actual curve $Y$, and record the base level and quadratic sign. Fix the subset-comparison lists and their separation accuracies in an initial splitting field, multiplying prime digits by the ramification index where appropriate. At three take
$$
 B=\sum_{p\in S,\ p\ne3} v_3(p^2-1).
$$
Use $b_0=B$ in the ordinary case. In the inverted case the two evaluations cost at most $B+1,B+1/2$, so an entry survives at $B+2$. The first length test gives $b_0=\max(2(B+1),K(m(B+2)))$. At the integral intersection the bound $c$ is still $B$ or $B+1$, respectively. For each addition $p_i$ append
$$
       1+m(c+\sum_{j<i}\lambda_{p_j}),\qquad 1+\lambda_{p_i},
       \qquad \lambda_p=1+v_3(p+1)\ (p\ne3),\quad\lambda_3=1.
$$
The special evaluation at $v=3$ contributes $6\epsilon(p+1)$ away from three. At three use $T=V=0$ at the intersection and $T=0,V=3$ for survival. The earlier labels must still hold on the product image at every step. The omitted levels certify exactly that property.

At five use the normalized comparison support, actual companion invariant $j'$ and extra-prime list $\mathcal P$. For each $p\ne5$ of the support sum
$$
       3v_5(p^2-1)+\operatorname{bits}(2p^{144}+1)
                      +v_5(\max(1,-v_p(j')))
$$
to obtain $B_*$. The scalar good allowance uses $2d_p\le144$ and $5^{\operatorname{bits}(2p^{144}+1)}>2p^{144}+1$. Start at $B_*+b_5+\sum_{p\in\mathcal P}(v_5(-v_p(j'))+v_5(p+1))$, with $b_5=0,2,1,v_5(-v_5(j'))$ in the four cases of MI (24.6). For removal of $p$ append
$$
      1+m\big(B_*+4+\sum_{l\in\mathcal P'}(1+v_5(l+1))\big),
$$
where the sum is over those still present afterwards. The upper row $(p-1,z)$ of $X$ has an entry of valuation zero or one, using $z=5$ in the scalar case. The surviving special evaluations have factor $10\epsilon_l(l+1)$. The scalar at five is a unit, $30$, $20$ or a parameter set to five. This costs at most one more. The last two of the four spare digits pay for $Y_*^2$, which equals one in MI 41.4. The initial product is tested on one companion. The comparison point used later is a point of the local product and need not be the image of a global representation.

Append the final $mk$ even for an empty change list. For ordered demands $u_i$, induction on matrix entries at one height gives
$$
 h_j=1+\max\big(\{2^j b_0\}\cup\{2^{j-i}K(u_i):1\le i\le j\}\big).
$$
Take the maximum over all required calculations, the initial conditions, depths and three. When replacing a cusp determinant test at five by a graph test, include the graph precision here. These choices precede $Q$. Select $q_i\equiv1\bmod\ell^{h+1}$ by MI 24.3 using the quotient of size at most $|\mathrm{GL}_2(\mathbb F_\ell)|\ell^{3+h+1}$ for each remaining detecting cocycle. Increase the exclusion integer by each chosen prime. Lift a detecting class to the common field. Other classes used in the rank test are unramified there. The rank increases even if a surplus field ramifies.

## 4. Enlargements after fixing the auxiliary primes

On the full list, with fixed cyclic deck factors of order $\ell^h$, let the parabolic additive generator bounds be $r_i$ and the additional two-dimensional coefficient rings require $w_j$ additive generators. The simultaneous tuple uses both $W(g)$ and $\delta(g)W(g)^{-1}$, the latter in the opposite ring, plus each extra matrix. Take its additive span $A$. Evaluation on generators gives $|A[\ell]|\le\ell^{2\sum r_i^2+4\sum w_j}$. As $|A/\ell A|=|A[\ell]|$, the Frobenius bound on the image through $(A/\ell A)^\times$ is independent of the final digit precision at fixed generator counts. Include conjugates when lifting generators, then combine the first two entries and take the extra traces. Successive subtraction gives coefficients common to all coordinates through the maximum required exponent. Separate expansions on separate levels would not intertwine. The image of $\ell(\mathbb Z/\ell^2)$ under ambient reduction vanishes while its relative quotient is nonzero. It is essential to divide inside the span.

The prescribed deck variable belongs to the simultaneous trace algebra. For roots $u,v$ of $X^2-t(\sigma)X+q$ lifting the same two ordered distinct residues, solve
$$
                      uz^2-t(\sigma\iota)z+v=0,\qquad \bar z=1.
$$
The derivative is $\bar u-\bar v\ne0$. Iterating in the nilpotent radical is bounded by the length. Uniqueness in the larger commuting algebra identifies the solution with the actual deck generator, and with one on unramified coordinates. No independent tangent parameter is spent. At the two cubic rows project out the extra local directions before the global tangent test. The kernel class costs at most $n-1-\sum_v h_v^0$ and frame centralizers at most $\sum_v h_v^0$. The local coordinates cost $3(t-1)+4$ after monic reduction, giving $n+3t$ overall.

For the spectral denominator use the full auxiliary lattices. With total rank bound $R$, $s_0$ matrices of entry bound $H_0$ including normalized good operators and deck generators, a combination with coefficients in $[0,R^2]$ separates the distinct tuples. The degree of the product of pairwise differences is at most $\binom R2$. Every conjugate eigenvalue is bounded by $R^3s_0H_0$ by a maximum coordinate. The discriminant of the squarefree part is nonzero and bounded by $(2R^3s_0H_0)^{R^2}$. Its binary length $b$ therefore clears the denominators of all projector products in prime digits. This calculation assumes simultaneous semisimplicity on the full integral space from MI 24.4. Projectors calculated on the augmentation alone need not suffice. A regular cyclic shift of order $3^h$ has invariant projector with entries $3^{-h}$, while the augmented operator is the identity.

For a signed ordinary kernel at $p\ne3$ set $l'=l+v_3(p+1)$. With $d_0$ the largest elementary divisor order of its defining equations and $a=v_3(24\det P_H)$ including any extra isotropy loss, take $\max(l'+d_0+1,2(l'+b)+a)$. Cancel $p+1$ on the free module before forming the jet. For the order at $243$ take $d'=l+b$, $B'=3\max(d',2)$ and $J=d'+B'$. A surviving coordinate of order less than $d'$ transfers scalar equalities through $B'$. With splitting ramification $e_1$, $e_1 B'\ge3\max(e_1d',2)$. The sum of the polynomial operators is $3^b$ and recovers precision $l$ by freeness. At $81$ use the two step sizes of MI 34.2 with the additive rank on the actual deck quotient. These costs, and the degree in the formal expressions, are later choices.

For example with full ranks $a_i$ in MI 24.1 the word bound comes from
$$
       L_C=\left(f'u+\binom{h+n}{n+1}\sum_i a_i^2\right)
                                      \binom{h+3t-1}{3t}.
$$
For additional coefficient components use their actual lengths. The two binomials count the variable jets with uniformizer digits and the frame monomials. Successive nonzero powers of the maximal ideal decrease strictly by the adjugate argument. The subtraction for a preimage can run to degree $2+\max(L_C,mh,u)$. There is no requirement that this be bounded before $Q$.

## 5. Recovery and the switched equation

The graph kernel at the small list has a fixed basis after tensoring with $\mathbb Q$, given by integral columns with entries of size at most $s!H^s$. For a new good prime $p$ choose just enough digits for $3^a>rH_p s!H^s$. At this exponent the additive combination of the small differences kills the same columns. Their images are too small to be nonzero multiples of $3^a$. This proves equality as integer vectors at the requested prime. A coefficient prime change on a full spectral lattice can instead give only a rational span. One must then substitute the new columns in augmented minors, never reduce a rational combination with arbitrary denominators. At fixed coefficient prime, Smith divisibility at one sufficiently high exponent gives the stronger local span in MI 53.1.

At level $81$ undo the modular-side twist by the character of $\mathbb Q(\sqrt{-3})$ when present. This character is one at all identifying primes, so the roots remain ordered as before. At five the final list is the one for the curve being proved, even when earlier levels contained a prime in that list. Use a Frobenius lift on the joint group. The good interpretation is needed only at the target and full final augmentation. The companion has its own good list in the preceding three-adic comparison. Recover its deleted series after returning from its canonical twist, then use the actual companion in the five-adic comparison. Moving the five-torsion identification to the canonical twist would multiply it by an extra scalar character.

The numerical AH1 theorem can be used on the equation occurring at each residual step. This bypasses the analytic transfer of a pole condition between different twist cutoffs. It gives a stronger premise than the pointwise reduction from a single $\mathcal A(Z)$. For that sharper conditional assertion keep MI 42.2 and 46.7.

## 6. Checks on the exceptional families

Using the smaller of two formulas for the terminal list need not preserve a proof unless the generator bound is recomputed. At levels $50,338$ the two coset counts are $90,546$. Thus $2\cdot546$ is enough at both levels. The common exclusion $390$ omits thirteen on the first and five on the second, both recoverable by the preceding column test. The Euclidean path bound in `proof.tex` makes the fixed exponent independent of the integral representative. Extra primes in the discriminant of the compositum used for the trace induction enter that induction's Frobenius search only.

The scripts use exact integer operations for the matrix checks and the rational row reductions. The small residues and Euclidean indices are in the exact integer range of binary64. In the symbol test a path denominator is at most $2184\cdot338^2$, and the convergent products are bounded by the next denominator. The large fixed equation discriminants are evaluated with integer arithmetic of arbitrary length.

* `checks.js` ranges over the $81^2$ pairs of $2$ by $2$ matrices with entries in $\{-1,0,1\}$. There are $817$ commuting pairs. Including the higher-dimensional examples and the empty minor gives $6903$ polynomial evaluations, $2823$ nonzero row minors and $824$ Gram checks. The four odd characters of the order-eight subgroup all give the double coset matrix with rows $(2,1),(1,1)$. The six discriminant valuation rows at $(2,3,5,13)$ are $(13,12,4,0)$, $(17,12,8,0)$, $(27,12,8,0)$, $(15,12,4,0)$, $(15,12,0,3)$, $(27,12,0,3)$.
* `symbols.js` uses primitive bottom rows, the two triangle relations, continued fractions and rational elimination with primitive integer rows. The successive dimensions including coset counts are $(90,15,2)$ and $(546,91,6,2)$. It checks every equation on the recovered rational kernels. For every prime of ML (56.2) and $2,3,l$ it checks scalar action on both final basis vectors at every row. Point counts agree at all $4\cdot10+2\cdot8=56$ listed pairs. At $338$ the $246$ further primes selected by the twisting condition have sum of squares $237843$ and every residue modulo three is zero.
* `residues.js` computes the three blocks $210,112,021$ and $1$ and $22,01$ at $338$. At $50$ it computes the blocks $111212,110100,111111,011002,111221,011001$ and $1202,0122,2111,1211$. The ranks modulo three are $3,1,2,6,4$. It also checks the division-polynomial factorizations and the four rational roots with their ordinate square classes.

These checks test small decisions and fixed equalities. The general order bounds, existence of the finite Galois actions and their interpretation come from the proof and the named input theorems.
