# The surface comparison and the last residue calculation

## Scope

This note checks the passage from finite row prices to the two-flag measurement in the Schanuel review manuscript. The relevant sections run from *Operations on bounded families of metric data* through *Coefficient transport and measurements*. I also checked the use of those conclusions in *Sampling on one circle*, *Specialization of the measurements*, *A dimension bound on a separated sheet* and *A reduction to finitely many ordinary instances*. References below use the labels of the TeX manuscript. The corresponding parts of the earlier PA paper are §§8–10 and §§13–16.

The main distinction is between the accuracy used to realize a fixed finite family of measurements and the error allowed after normalization by $N\log k$. The copy number $N$ and the width of an arithmetic marking can be very large. An argument that pays a fixed normalized error for each matrix entry can fail even for a single test on the last sheet.

## 1. Finite prices on a moving disk

Use $\lambda_b=(nB)^{-1/2}$ for the inner charge, reserving $\lambda$ for the exponent gap in the sheet argument. The degree $p$ of a jet space and the number of samples in a Fourier sum can both be comparable to $1/\lambda_b$ times fixed data. A direct sum over these modes must be estimated before passing to a metric completion. For instance, if a row has dimension $d_B$ before modes, a comparison between a degree-$p$ jet and a degree-$p'$ jet uses blocks of size $d_Bpp'$ when each jet is repeated in the other variable. A projection keeping a fixed fraction of the modes then has a bounded dimension ratio. A projection keeping one of $P$ equal windows has ratio $P$. This last factor can multiply an inner error at fixed $P$. It cannot multiply an arbitrary $o_I(1)$ error when $P>I$. This accounts for the average of the squared window distances in (eq:sw-innov).

On a chart with fixed equations $E$ and moving holomorphic output $L(z)$ the row to which submean applies is the full stack

$$
\begin{pmatrix} E\\ L(z)\end{pmatrix}T .
$$

The equation volume is constant. An independent spanning output in a join keeps the stack of full row rank. For a strict upper bound on the boundary at the infimum over hubs, the corresponding strict tests at the genuine finite hubs form an open cover. One finite subcover and the largest of its hub coordinates give the same upper bound simultaneously on the boundary. Now apply the maximum principle and then the infimum in the interior. A moving phase on a summand can be placed on its selector and removed from the fixed equations by a unitary row change.

The proxy in (eq:scpr-proxy) is useful for numerical tests. It is continuous on compact full-rank charts by row normalization. On a finite stack, the error in a sum or difference of volumes is the row error times the sum of the normalized row counts. Choosing the accuracy before taking the difference permits strict tests on a dense mesh. The submean argument above makes no analyticity assumption on the proxy. This distinction is needed in (thm:ssurf-disk) and again in the Fourier comparison of the two radii.

## 2. Energy after a change of precision cut

Let $A'\subset A$ be two working cuts. The family of inputs consists of joint names for finite distance tables, boundary polygons, their circle tests and Lipschitz maps with stated moduli. The cut lemma (lem:sc-fusion) applies to preassigned tables. In particular the finite lower tests for closed costs and the dyadic directional differences must be included together, with the lifts, doubles and strips to be used in the comparison.

For a fixed circle test with fixed collar data, replacing both input boundaries by uniformly close lifts changes the test by a quantity tending to zero by the circle contraction. The oscillation on a testing neighborhood increases by at most twice the uniform discrepancy. Thus each new coarse lower test is bounded above by the old cost with arbitrarily small slack. The same argument at a fixed difference step applies to directional energies. Taking successively finer tests gives the lower comparison in (lem:ssurf-transfer).

One cannot in general identify the old and new energies on restricted names. If $u\in A$ is larger than every number in $A'$, the map $x\mapsto \sin(ux)/u$ represents zero at the new precision. Its old Dirichlet integral on a unit interval need not be small. For the matching upper comparison one takes a mesh $h$ in the new calculation, lifts its vertices jointly to accuracy $o(h)$ and uses nonexpanding comparison triangles. The three squared lengths on each face determine its affine Gram matrix. The directional upper estimates on good faces tend to those of the original map. The remaining faces have small total area and a common Lipschitz bound. This gives strong lifts, with the old vertex codes and approximation witnesses allowed to lie above $A'$. The two orientations on a closed surface satisfy

$$
J^+(f)+J^-(f)=2\mathcal E(f).
$$

Consequently the two lower estimates and convergence of the Dirichlet integrals imply convergence of both costs. For pieces the doubled comparison uses joining strips of width tending to zero with the boundary mismatch. The signed choices on all faces must use one joint lifted family (thm:ssurf-primitive). An unsigned distance pattern alone would allow a change of sign of every planar oriented area.

There is an additional compatibility test for the infinite register. Denote by $J_*^\pm$ the costs transported on the strong lifts and by $J_D^\pm$ those on a finite digit interval $D$. Apply the finite-band contraction to those same lifts and pass using the fixed-band lower tests. This gives $J_D^\pm(\rho_D f)\le J_*^\pm(f)$. On summing the orientations,

$$
0\le J_*^+(f)-J_D^+(\rho_D f)
\le 2\big(\mathcal E(f)-\mathcal E(\rho_D f)\big).
$$

The right side tends to zero by contraction at a fixed step, convergence of the restrictions on compact families and the directional lower tests. This identifies the cost used in the register with the one in the subsequent heat comparison (prop:ssurf-register). On cusps one first cuts off against the reference, with the joining strip and tail estimates there, and then increases the compact part.

Projection has a similar qualification. An old projection is contractive on retained inputs. To compare its distance with that of a newly admissible competitor requires an old admissible lift. In the localization argument the frozen number $d(x,P_{K_j}x)$ gives an actual nearby capped witness, which suffices. For the repeated heat one includes all the finite walk and clamp expressions before the first choice of heat data. The common walk approximation and contraction give names for the successive outputs. One enlarged family then includes the actual outputs and their walks for the energy calculation (prop:ssurf-grid). This uses a fixed number of changes of cut.

## 3. A finite first variation test

The first variation (lem:ssurf-variation) needs a uniform estimate on the original family, since a velocity at a varying point cannot be assumed to converge. Write $x=(w_s,w_s)$, $y=(a,b')$, $R=d(x,y)$, $x_t=[x,y]_t$, $e_C=\exp(tC)x$ and $d_t=d/t$. Use the pairing

$$
q_z(C)=\tfrac12\big(d_t(x,z)^2+d_t(x,e_C)^2-d_t(z,e_C)^2\big),
\qquad q=q_{x_t}.
$$

At fixed integer $m$, the quadrilateral with vertices $x,e_C,\exp(tC)x_{mt},x_{mt}$ and the midpoint inequality for $e_C,e_{-C}$ imply that $q_{x_{mt}}$ is odd up to $o(1)$. Midpoint comparison and the parallelogram identity for the squared speed $p_x^2$ give approximate additivity. The segment inequality at fraction $1/m$, applied also at $-C$, now gives

$$
d_t(e_C,x_{mt})^2=m^2R^2-2m q(C)+p_x(C)^2+o(1).
$$

For the symmetric and skew parts $A,B$ of the same elementary direction, $\exp(uB)$ fixes $x$. Put $T=\exp(u(ctA+B))$ for a fixed signed integer $c$. Expanding $T^{-1}\exp(uB)$ and the conjugation of $A$ gives

$$
q_{T x_t}(A)-q(A)
 =u\big(c p_x(A)^2-q([B,A])\big)+O_c(u^2)+o_t(1).
$$

By the four-point inequality the modulus is bounded by $d_t(x,e_A)u p_t(ctA+B)/t$. Square, use $p_t(A)\le p_x(A)+O(t)$ and $p_t(B)\le t p_y(B)$, and take $c=l,-l$. The leading terms cancel. First choose $l$ large, then $u$ small, then $t$ small to obtain $P_t(A,B)/t=-q([B,A])+o(1)$. At a small value of $p_x(A)$ use $p_x([B,A])=p_x(A)$ by unitary conjugacy and the Cauchy–Schwarz inequality for the speed form.

For the two cross terms the directions commute. On $0\le h\le m$, $u$ modulo $4\pi$, use $\exp(htA)\exp(uB)x_t$ with weights $\epsilon^{-1},\epsilon$. Cap the two ends by translated cones. Their signed integrals cancel and their combined Dirichlet cost is at most $Ct^2$. In either orientation the closed cost dominates the Dirichlet energy of the scalar distance to $x$, by interpolation with the constant map. The scalar displacement along every horizontal interval is at least $d(x,\exp(mtA)x)-2tR$. Thus

$$
\frac{|b_t(A,B)|}{t}
\le \frac{p_t(A)^2-(d(x,\exp(mtA)x)/(mt)-2R/m)_+^2}{2\epsilon}
+\frac{\epsilon}{2}p_y(B)^2+\frac C{4\pi m}.
$$

Choose $\epsilon$ small, $m$ large and finally $t$ small. The cross terms vanish after division by $t$. This yields $(X-Y)/t=-2q(C)+o(1)$ for $C=\operatorname{diag}(1,-1)$. Applying the preceding squared-distance estimate to $\pm C$ and integrating the two difference inequalities gives the required endpoint estimate. The only speed limit used uniformly in $s$ is at the common dilation of $x$.

## 4. Grid and flag estimates

Let $P$ be the original index radius. Even allowing $20(P+2)$ extensions at each end, there are at most $40(P+2)+1<64(P+1)$ edges. The $m$ repetitions inside an extension occur in the solved bounds $L_*,Q_*$ and (eq:ssurf-path). On a sweep mesh the comparison is performed at all points with the same error bound, followed by one monotonicity estimate between points. Its cardinality affects the required precision and the finite table size.

The stage counts in (prop:ssurf-budget) therefore depend on $P$ for the path, elementary squares and rectangle pasting. The actual band widths, orbit bounds and reciprocal tolerances still enter the argument of the elementary bounds. Including the two signs and the restricted comparisons gives at most $2^{40}(P+1)^8$ stages. Charging $518$ exponentiations, one more for the mesh and $2048(P+1)+1$ for the initial propagation at every stage gives the upper bound $J(P)=2^{60}(P+1)^{10}$ on ordinary exponentiations. With $E(v)=2^v$ the diagram list in (prop:ssurf-flags) has at most $E^{[6]}(x)$ dependent comparisons for the enlarged initial size $x$. The two passes fit

$$
L=4(E^{[6]}(x)+2)(J(x)+2^{40}+2)\le E^{[7]}(x).
$$

For sufficiently large $u\ge x$, $F_2(u)>u+L$, whence $E^{[L]}(u)\le F_2^{[2]}(u)$. The hypothesis on $x$ includes the final index range, including active shifts and the twist. The computation bounds the numerical losses of the comparison, and supplies no rate for realization on a block.

## 5. The last sheet at an infinite height

In (prop:sc-tail) the dimension and the incoming exponent are standard integers, whereas $H$ is infinite. Put $Z=2H$. The allowance $Z^{T^{100}}<k^\alpha$ in that proof permits polynomial coefficients which need not be subpower. These uses of the allowance should be distinguished.

* In the requests, an order-$\ell$ tensor uses total length at most $L=d(\ell+1)$, with the single path treated by $L=\ell+1$. An order-$p$ difference uses $p\le\ell+1$ graph lines. Each has two length-one paths and one active shift. In a divisibility relation the $\pi^i$ label the inputs of each window of $\ell+2$ slots. The window length controls the tensor degree even when the full sequence of windows is very long. The step before shifting lies between $-L$ and $p$. Thus $L+4p+4(L+m+p)$ bounds the cost before the twist, well inside $R=10^4(d+2)(m+2)$ even with the coefficient tests doubled. A common twist $M_0=R$ clears the inverse factors. The active and reference indices, including the scalar, fit within $3R$, so $P=10R$ suffices.
* In the central comparison scale by length first. The central rational maps are homogeneous in this grading and their nonzero minors are fixed on each of the finitely many templates. On an arithmetic restriction keep the actual induced gauge. For example replacing a path by the primitive relation with coefficient one is an integral shear whose entries may grow as a power of $k$. It preserves the integral subgroup and quotient, but discarding the norm of the resulting basis vector can change the normalized log covolume. The common-frame comparison allows polynomial changes in the dormant frame and $\exp(O(k^\beta))$ in the active frame. Unimodularity and the adapted triangular frame are enough for the subobject comparison.
* In the graph implementing the exterior-algebra identity (eq:sc-ext), retain the free variables when subtracting the given integer expressions. Projection onto $\mathcal W$ uses the unchanged orthogonal summand, since the line and graph constraints on underlying lattice coordinates leave those slots free. The active filtration is still obtained by solving the jet equations. With the twist removed the monomial lengths lie between $0$ and $d$. The inverse source gauge costs at most $k^{2d}$ and the row after the path change at most $k^{2d}$. With target gauge $k^{-16d}$ the map has norm at most $k^{-12d}$. It kills the positive active steps. This is where the small-norm arrow is required.
* A common outer band can be chosen for every intermediate basis. For nested subbands the inclusion followed by projection gives a comparison between the two orders of taking the subquotient. Successive inclusions and successive projections compose, and the complementary lengths agree by conservation. This gives the reverse comparison to the signed self-defect errors. It is equality in normalized order on the prescribed objects. In particular the inner band need only resolve the final frames, which cost at most $2R$ after twisting. Its radius $B_0$ exceeds $2+12P+2R+2$. Only this inner band is cut into at most $G$ short grades.
* At a marking width $w_1$ keep all extensions of a packet. For a relation $\prod x_j^{a_j}=1$, the chosen roots satisfy $\prod r_j^{a_j}=\zeta_{w_1}^{b_{w_1}}$. At the evaluation the induced loop correction is congruent to $-\sum a_jL_j/(2\pi i)$ modulo $2^{w_1}$ for the bounded-angle logs $L_j$. The analytic correction is polynomially bounded even when the arithmetic representative is large. The last test row is transported only on grades of width at most $w$. With path changes $B_s,B_t$ the identity there is $e_i\rho(B_s)\rho(B_t^{-1}g_iB_s)^{-1}=e_*\rho(B_t)$. The common Tate character cancels.

## 6. Charges and multiplicities

The binary expansion of the shifted equations has $b_{\rm mon}=O(Z^{D+1})$ terms. Each subset exponent has size $O(Z^{D+2})$ and the number of possible tuples is at most $(2z_0+1)^{D+1}$ for the largest absolute exponent $z_0$. The exterior algebra has $N=2^{b_{\rm mon}}$ copies. For each equation there are four diagonal arrays, each with $N$ positions. The two flags, free slots and summed equations therefore use $O_D(N)$ blocks of fixed template sizes. The operator bound for a creation or contraction sum is at most $b_{\rm mon}$. In the inhomogeneous substitution $L^2=0$ and $(1-L)^{-1}=1+L$. The right inverses of the resulting $N$ independent copies take the maximum of their norms. A determinant estimate in dimension proportional to $N$ would lose the available margin.

For the lower sheet the degree multiplier and root-height multiplier are at most $k^\alpha$. With $\epsilon=100\lambda$ the mass bound yields

$$
b_0 k^{1-\epsilon}\delta
\ge \tfrac18 k^{\xi/2-\epsilon-\alpha}(M+k^{\xi/2})
\ge k^\alpha(M+2)+k^\epsilon .
$$

Since $b_0\le k^\lambda$, one gets $L_0\le\delta k^{1-99\lambda}$. In dimension zero use $\delta=1/(b_0[E:\mathbb Q])$ and the separate root bounds. The distinct-call cost in (eq:sc-budget) is bounded by $100(D+2)(1+z_0)(T_0+2)L_0$ for $T_0$ distinct tuples. The factor before $L_0$ is at most $k^\alpha$ at the stated allowance. The one-copy minor sum is also at most $k^\alpha L_0$, so the fraction lost at log threshold $k^{1-4\lambda}$ is bounded by $2k^{\alpha-95\lambda}$. In the final extension the same packet lower bounds hold on retaining every prolongation. Its degree does not multiply these costs.

The labels of the finite power calculation have a separate count. Group identical temperatures before forming the rows. The independent selectors are the leaf indices at the occupied sites, of total log size in $I$. The copy alphabet enters $\log d_0$ through $O_I(nB\,N\log k)$, with $O_k(1+\log(nB))$ extra for modes and the sample index. Thus $\lambda_b^2\log d_0/(N\log k)$ is bounded. Carry the Fourier index $\mathcal N$ at the origin. Its replication costs at most $\lambda_b\log\mathcal N\sum_t |t|$ per row over distinct temperatures $t$ in (eq:sw-pivots). After multiplication by the Fourier window count divided by $k\sqrt{N\log k}$ this is an inner error, since the window count is fixed before $B$ and $\mathcal N$ is polynomial in $B$ at those data. There are at most four volume terms per call. This count separates the sample index, the grouped temperatures and the possibly much larger number of elements of the register.

Finally $2^{v_*}\le k^\alpha$ gives normalized kernel cost at most $2\alpha$ per grade on the two real copies. Thus the total cost is at most $2G\alpha<1$. The sum of the graded image sizes is at most the full image size by grading the arrow into the full image and using conservation. The resulting estimate $2\lambda h_F\le 8 C_0 d q_*+1+o_I(1)$ contradicts (eq:sc-count).

## Limits of the review

These arguments check the surface, grid and residue interfaces in an informal proof. They use the price, template, fusion, finite extension and sampled-row results of the same manuscript, with their stated hypotheses. In particular a finite-block submean argument uses genuine hub values, a lower comparison across cuts requires the tests on the joint list, and signed convergence requires the common strong lifts. The calculations here neither verify an independent formal derivation in arithmetic nor evaluate the exceptional finite height tests of (prop:sc-tail).
