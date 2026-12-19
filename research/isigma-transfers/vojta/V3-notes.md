# Arithmetic, the joint radical and the point field

Original mathematical working notes for the transfer of [Vojta §§2–4 and 7](../../../releases/vojta-v1.0.0/vojta.tex). Use $\mathcal T=\mathsf{WKL}_0+\mathsf B\Sigma^0_2$ with set parameters and $N$ satisfying the universal consequences of $I\Sigma_1$ in the primitive recursive language. The connections to the proof and verification ledger are [V3.tex](V3.tex) and [V3-record.md](V3-record.md).

## Number fields

In passing from the complex algebraic-number table constructed by weak König's lemma to the upper arithmetic, the output of the unbounded disk search in ERH is undesirable even if it terminates. One can bound it. For a monic integral squarefree polynomial of degree $m$ with all root moduli below $R$, each root separation exceeds $(2R)^{-m^2}=\Delta$ by the discriminant, and each derivative at a root has modulus at least $L=\Delta^{m-1}$. Let $U$ bound the sum of all Taylor coefficient moduli weighted by $(1+j)^2$ on the disk of radius $R+1$. Choose $r\le\min(1/2,\Delta/8,L/(32U))$. For each root there is a rational center within $rL/(64U)$. The inequalities
\[
 |a_0|< r|a_1|/4,\qquad rU< |a_1|/2
\]
are rational after squaring, detect these centers and imply contraction. One must use the upper bound $rU$ here, since summing absolute values before a single squaring would leave cross terms involving square roots. The selected disks give precision, equality and signs by the same separation argument after adjoining the root zero to an annihilator. This also supplies exact archimedean maxima for all the local projection computations.

## Real arithmetic and prime choice

I initially considered extracting quantitative convergence rates for the price comparison. They are unnecessary. The argument only needs one prime at which the original four arrays have small total price defect. Let $Y$ be their tensor product. Apply [ERH Theorem 12.1](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex#L9005-L9031) with $F=\mathbb Q$ to $Y$. At a prime with unit entries available in every factor and all entries integral, the four differences $H-P_v$ are nonnegative and sum to the difference for $Y$. More than $\theta(\sum_v\log^+F_v(Y))/\varepsilon$ such primes force a simultaneous choice. Taking prime divisors of $u!+1$ repeatedly produces the required finite family once the explicit polynomial certificate is available for every sufficiently large prime.

The geometric price on the residue field in the last clause of Theorem 12.1 alone would give the wrong direction for the comparison below. Evaluate the canonical integral lift instead. A difference of lifts has price at most $-\theta\log p+WD\log p$ with $W$ bounding width and $p^D$ bounding the number of entries. The folded sum rule at both lifts gives one error $W\log(1+p^{-1/W})$. This can be charged once for a whole expression evaluated on rational lifts. At a fixed prime all products and sums on those lifts are exact, independent of their size. The two projections of a rectangle are evaluated on the same lift, so two rank errors of $\varepsilon$ cost one $\varepsilon$ by midpoint convexity. Copying a shared label can be performed on the support of the canonical lift itself.

For $m=\lceil e^{100X}\rceil$ the resulting error at each acted-on discrepancy is at most $2\varepsilon$. The upper bound on $Y$ costs $3\varepsilon$. In $Y-Y_*$ the two groups for a fixed test position cost $2(m-1)\varepsilon+2\varepsilon$ and $2\varepsilon+2\varepsilon$ before the final comparison of lifts. The $2m$ summands may be folded in a single operation, hence $(2m+1)\varepsilon$. The lower comparison at $Y_*$ costs $(2m+1)\varepsilon$ by the block decomposition with one $W_*$ and $m-1$ copies of $U$. The last folding costs one more $\varepsilon$, giving $(4m+3)\varepsilon$. This error estimate is independent of $p$. It uses the same geometric price throughout and allows new local prices at different demands.

## Why the parameter order is sufficient

The determinant proof needs each degree before any numerical tolerance on the corresponding coefficients. The risky step is the dependence of the auxiliary field on the auxiliary coefficients. The joint count is useful because its first part never uses $\sigma$. I checked the original [choices in Vojta](../../../releases/vojta-v1.0.0/vojta.tex#L2327-L2348). The energy comparison only asks for
\[
 (1+2N_0)\frac{6m}{h_s^2}(8m/\tau)^2(C_0+1)^m
 <\frac12(\tau/(2m))^m
\]
and a few rational upper bounds, so dyadic blocks give $s$ before any height test. Then the degree recursion $a_{j+1}=a_j(1+a_j)$ has exactly $m(s-1)$ steps starting at $(m+1)A$. The divisor contribution is particularly sensitive to sharing a prime. At a prime where two coordinates each meet one mark simply, separate excess counts both vanish. With $a(q)=1$, the common pattern has $e_1=e_2=1$ and $d^*-1=1$. The energy construction loses only the positive-slot weight of the one common vector $G$. Assigning a separate $G$ to each line would lose the full excess.

The rank, degree and energy calculations can be stored before calling the arithmetic obstruction. The Bézout combination of complementary products must hold on every helper. Correcting it only on the original target changes the congruence used to obtain $F_a\equiv F_b$. At $\ell$ take the new divisors coprime by congruence to one modulo the previously chosen product. The lift of coefficient $q_\nu$ can then be corrected by
\[
 q_\nu^0+\left(1-\sum_\mu q_\mu^0P_\mu\right)c_\nu,\qquad
 \sum_\nu c_\nu P_\nu=1,
\]
which keeps its old residue and restores the exact identity. The discarded Taylor orders all have $\ell$-adic valuation at least $s(J+1-j_0)$ by the label congruence. The restriction to order $j_0$ in the final columns permits a long congruence with $b_s=\lfloor e^{-10X}T\rfloor$.

The theorem in the auxiliary theory can retain real inequalities. Its universal implication on the upper sort needs an actual primitive recursive antecedent. Use the auxiliary choices at $(W+1,\delta/2,\sigma/2)$, obtaining $D,\mu_0,H_{00}$. On true inputs with $\mu=\mu_0/2$ estimate point and mark heights within $H/8,\mu_0 H/8$ and test against the intermediate bounds $(W+1/2)H,3\mu_0H/4$. Test candidate polynomials up to $4^{\lceil\sigma H\rceil}$ in coefficient modulus, accepting those with approximate log maximum at most $3\sigma H/4$ and error $\sigma H/8$. All accepted candidates have log maximum below $\sigma H$. Every candidate through $\sigma H/2$ passes the screen. A true failure exceeding $\delta H$ fails the test at $3\delta H/4$ with tolerance $\delta H/8$. This gives the primitive implication while retaining the full two-stage statement over $N$.

## Avoiding arbitrary-length real branch selection

In the interpolation route the integer part of $\sigma_L q$ depends on the terminal scale. If these comparisons had to be remade after a fresh real choice at each step then lower induction would be questionable. All possible indices on the geometric grid $r_0^j L_*$ before the last scale are bounded by $1+160s\lceil H\rceil$ since $L_*\ge1$. Select all endpoints at once. The apertures are then a specified list and all $\nu$ are determined together. After that determine all $m'$ together. Ordinary word lengths, denominators and block repetitions have integer input from these lists. The exponential bounds for shifts and box sizes are determined before inspecting the primes. This gives a fixed number of batches even for paths of variable length.

At an originally matching edge of the integer transport, reducing the endpoints modulo $\ell^s$ can make them different. Since $w\le s$, the new step-$w$ difference is a product of $w$ factors divisible by $\ell$ by taking $w-1$ copies of $\ell$. In each corresponding shift correction $t_0=0$. The output offset permutation must be the inverse of the **completed** input permutation. Agreement on well-matched indices would only bound a rank defect. The required conclusion is an entrywise congruence modulo $\ell^{b_s}$ everywhere.

## Elimination and the affine promises

An early approach would have transported the maximal ideal argument of [the PA manuscript](../../../releases/vojta-v1.0.0/vojta.tex#L4994-L5047). That route makes the result depend on uniform termination of ideal-chain arguments in a varying number of variables. The actual promises are the finite diagrams of [§8.1](../../../releases/vojta-v1.0.0/vojta.tex#L5976-L5990). The arbitrary family of possible neighbourhoods does not occur in the arithmetic theorem. Likewise the section growth test in §7 is an alternative explanation of bigness. The independent section formulation supplies the finite witnesses used by the algorithm's correctness argument.

Two different elimination arguments are needed. To recognize a nonzero class in a presented ring solve the polynomial linear system $Ay=b$ exactly. Over the fraction field choose a maximal invertible minor $D$. Make $D$ monic in the final variable by a linear coordinate change and divide all free entries by it. Only the remainders enter the condition on the basic entries. Equating the coefficients in $X_n$ of the remaining divisibility tests gives one smaller-variable system. This proves the existence of a primitive recursive membership test regardless of whether the ideal is radical. The distinction already matters for $J=(X^2)$ and $g=X$, for which the geometric zero test says yes but $g\notin J$. For a nonzero class in a **domain**, inverting the class gives a proper ideal and hence an extension point.

For points and coverage I first considered the one-step formula $G/\gcd(G,B^{\deg G})$ for removing roots forbidden by $B$. Over fields it is adequate. On a symbolic branch of parameter space the quotient ring may have nilpotents. Instead run monic gcd division until the remaining polynomial is constant or has monic gcd one with $B$. Each nonconstant gcd removed divides $B$ by a checked polynomial identity. Reaching a constant exhibits $G\mid B^{\deg G}$, incompatible with $G=0$ and $B$ invertible. Otherwise the Euclidean record supplies the inverse of $B$ modulo the final monic polynomial. Every step works modulo equations imposed on the branch, with its nonzero tests inverted. To merge rejected branches, use
\[
 1=j+cf,\quad f^a\in J,\quad j\in J
   \quad\Longrightarrow\quad 1=(j+cf)^a\in J .
\]
Thus an impossible branch has a genuine polynomial identity even over a nonreduced coefficient ring. This avoids appealing to the existence of any maximal ideal or assuming that vanishing on geometric points implies membership.

## A quantitative stopping rule for the bounded charts

The ordinary proper-pair argument needs local frames at every place, including omitted finite places and infinity. Losing those contributions could cost a multiple of the point height. The [old finite correction](../../../releases/vojta-v1.0.0/vojta.tex#L5438-L5573) gives bounded approximate solutions. Its precision can be selected by a single computation in the upper point field. Over the old function field, treating $Z_i$ as an independent parameter contradicts the invertible Jacobian by differentiating the square system in that parameter. The rejected-branch method gives $P_i(Z_i)=\sum A_{ij}G_j$ with $P_i$ monic, including when a chart has no solutions. The product of the lists of roots of the $P_i$ is fixed over the old function field.

At a particular place take an upper norm bound $A'$ on the sums of the multiplier norms on the iteration ball, $B'$ for the Lipschitz constant of $G$ on the enlarged ball, and a positive lower bound $u$ for all nonzero residuals in the specialized product. These bounds may depend on the point. Choose
\[
 0<\sigma<\min(1,u/(3B')),\qquad
 2^{-k}<\min(u/3,\sigma^{\max_i\deg P_i}/A').
\]
At exceptional places the corrections decrease the residual by at least a factor four. At good finite places the initial residual is at most $p^{-1/e}$ and squaring it $e(k+1)$ times is enough. Once the error is below $2^{-k}$, every coordinate lies within $\sigma$ of an actual root. The assembled product tuple has residual below $u$ and hence zero. The temporary extension for the initial approximation supplies no additional root of the already split $P_i$. Thus one old algebraic list suffices, while the stopping time is allowed to depend on the point.

## Descent and the coefficient one

The order of the two field extensions matters. Encode the rational coefficients of the minimal equations of the affine point coordinates. Their true degrees are at most $r[K:\mathbb Q]$. Over the rational germ of this list split the formal polynomials and a polynomial of $K$. The joint selection of the roots giving the actual point and specified constant embedding is an old index tuple. This identifies a copy of $K(X)$ even if the constant field is larger than $K$. For a chosen coordinate derivation, its extension to the copied generator satisfies $Dx_i=-(DP_i)(x_i)/P_i'(x_i)$ and lies in $F$, although the chosen local coordinates on the normal crossings cover may be defined only in a larger field.

A bad approach would count branches separately after moving to that larger field. Instead at one place choose one row system for the entire algebraic list. Every logarithmic column is integral plus a multiple of the same vector divided by $p$. Two copies of that vector annihilate the determinant by alternation. At a noncontact its entries reduce to zero. Writing $a_w$ for the ordinary top frame applied to the restricted tangent vectors, $p a_w$ thus belongs to the maximal ideal at the lifted place off contact, with $a_w\in F$. Intersection gives one step in the integer valuation **of $F$**. This is stronger than simply dividing the gain in the upper valuation by the relative ramification index. The remaining cost $e_w-1$ per place is paid by the nullity of the reduced trace form.

These notes are original to the weak induction proof. The prior [feasibility study](FEASIBILITY.md) remains useful for the earlier alternatives. The geometric proof is now in [V3-geometry.tex](V3-geometry.tex), with the arithmetic and joint estimate in [V3.tex](V3.tex).
