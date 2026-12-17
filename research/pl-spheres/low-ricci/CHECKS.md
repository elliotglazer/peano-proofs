# Independent finite diagnostics

Both programs are original checks of this review. They use Python 3.9.6 and only its standard library. They use no downloaded data or source generators and make no network calls. Exact integer arithmetic, checked divisibility and rational fractions suffice. There is no software premise for any universal assertion of the paper. Passing examples test signs, scale choices and sensitivity to nearby mistakes. The mathematical arguments are LR-01–13.

## LR-D1 · Local curvature jets

[Program](spacetime.py) and [output](spacetime.txt). The target is the identity at [harnack](../low/drafts/a4/harnack.tex) 84–114 including its mixed and double-time blocks. I used the curvature endomorphism of the displayed leading connection directly, avoiding the proposed evolution formula when constructing the left hand side.

At $(x,y,z,t)=(0,0,0,1/2)$ choose a spatial matrix with constant term the identity. The six symmetric entries have integral spatial Taylor coefficients through degree six from the fixed recurrence in the program, with three initial values $1,11,41$. The first derivatives have no imposed normal-coordinate vanishing. The graded monomial key records spatial exponents, time-increment exponent and weighted order, counting the time increment $h=t-1/2$ twice. The maximum retained exponent is six, so the four-bit slots cannot carry into one another when two retained monomials are multiplied. The high-order part of the key is the sum of the exponents with the specified weights. Multiplication and differentiation use exact truncation by this order.

The inverse spatial metric is the geometric polynomial through order five, checked by multiplication. Spatial Christoffel coefficients through order five suffice for the spatial Ricci tensor through order four. The first and second time coefficients of the metric are computed recursively from $g_t=-2\operatorname{Ric}$. A cubic time coefficient can only be spatially constant at order six. The program verifies its equation with the coefficient represented as a numerator over three, then omits that monomial in the derivative calculation. The leading mixed symbols use Ricci and $\nabla R$, and their contribution to curvature can require a single time derivative of Ricci. In the second temporal block the additional time derivative therefore reaches at most two time derivatives of Ricci. A spatially constant cubic term cannot contribute at the origin to these quantities. There is no need to construct an actual flow with these initial data to test the algebraic identity.

Compute the all-lowered $S$ by lowering the spatial third slot with $g$ and filling the reversed temporal slots by skew symmetry. Check the remaining skew, pair symmetry, cyclic identity and all spatial traces. For the Laplacian compute the first covariant derivative and differentiate it, allowing the extra derivative slot to feel the connection. Trace the two derivative slots over the three spatial axes only. The time derivative is covariant. At $t=1/2$ the factor $2/t=4$. All $36$ ordered pairs of index pairs at each of three seeds have nonzero curvature entry and satisfy the evolution. Replacing $2/t$ by $1/t$, reversing the quadratic term, or keeping only the partial time derivative independently breaks all $36$ entries at each seed. The count includes transposed entries, so it is not a count of independent curvature components. The argument for all jets and all positive times is LR-04.

## LR-D2 · Chart derivative loss and overlapping cutoffs

[Program](controls.py) and [output](controls.txt). The first family checks the explicit sixth-derivative obstruction of [LR-12](TRANSITIONS.md) at seven choices of $k$. Indeed $(F_k')^2=(1+k^{-5}\cos(kz))^2$. The sixth derivative of $\cos^2(kz)$ at zero is $-32 k^6$. The size after multiplying by $1/k$ tends to two. This is a counterexample to a weaker bound on varying maps, with the repair under the actual hypotheses proved in LR-12.

The second family tests the pointwise gradient estimates in [entropy](../low/drafts/a4/entropy.tex) 131–168. Take $M=1,R=3/2,|\nabla R|=2^{-20}$, $\chi(3/2)=2^{-25}$ and $\chi'(3/2)=1/8$, with $\zeta(s)=s^2$ near zero. Such a smooth monotone $\chi$ exists by prescribing a small nonnegative derivative bump near $3/2$ with integral on either side smaller than $2^{-25}$, then filling the required remaining integrals on disjoint subintervals on the left and right. Write $x=R^2\chi$, $y=(R^2\chi'+2R\chi)|\nabla R|$. Thus $4x<y<5x$. For $N=2^p$ equal, aligned low-regime jets $v_i=xh^4,|\nabla v_i|=yh^4$, $h=1/N$, the adaptive derivative obeys
\[
 |\nabla v|/h^4=N yx^{p-1}(1+Nx^p)^{1/p-1}\le2y.
\]
Check its $p$-th power, without rounding, at the ten even $p$ from $54$ to $72$. For the control with exponent fixed at two, $v=h^4\sqrt{1+Nx^2}$ stays on the identity part of the clip. Since $\sin^2 v\le v^2$, the normalized gradient excess after paying the scalar reserve is at least
\[
 4(Nyx)^2/(1+Nx^2)-\tfrac34(1+Nx^2)>50Nx^2
\]
in all ten trials. The formula also shows linear growth for increasing $N$. This diagnostic tests what follows from local derivative bounds with $N$ simultaneous terms, with no assertion that these exact overlapping configurations are forced by a geometric history or that every construction with a fixed exponent must fail.

## LR-D3 · Cap jets and scales

The third part of [controls.py](controls.py) checks $432$ rational fourth-order radial jets away from the pole of [standard](../low/drafts/a4/standard.tex) 181–213, 258–265. The data are all combinations of three positive radii, four first derivatives, four second derivatives and three choices each of third and fourth derivatives. Compute second jets of $a,b$, and $u_t=-(a+b)u$, with the usual product and reciprocal rules. For $\partial_\rho^2 u$ the commutator contributes $4a u_{\rho\rho}+2a_\rho u_\rho$. Use the scalar radial Laplacian $d''+2(u'/u)d'$ for $d=b-a$. All three identities in LR-10 hold. Omitting the arclength commutator fails $372$ cases. Using a coefficient four in the potential in place of six fails $297$ cases. Some input jets do not satisfy the curvature inequalities because the identities are tested as algebraic identities for arbitrary radial data. The endpoint, positivity and lifetime arguments use LR-10.

The final block checks the time allowance $500/10201$ against $1/50$ in [distance](../low/drafts/a4/distance.tex) 356–366 and confirms that this estimate alone cannot supply a full $1/10$ extension. It also tests the lower scalar slack for several $a$ and converts physical time, length squared and scalar separately to cap and terminal units for four choices of $Q,h$. Inverting the multiplier for elapsed time is rejected in each case.

## Replay

Run from this directory in an ordinary shell. Each command comparing a fresh output to its recorded file must return zero.

~~~sh
export LC_ALL=C
shasum -a 256 -c INPUTS.sha256
shasum -a 256 -c SHA256SUMS
python3 --version
python3 -I -B spacetime.py | cmp - spacetime.txt
python3 -I -B -O spacetime.py | cmp - spacetime.txt
python3 -I -B controls.py | cmp - controls.txt
python3 -I -B -O controls.py | cmp - controls.txt
~~~

The programs use explicit failure checks, so optimized execution retains them. Both normal and optimized replays produced the exact recorded bytes. The input ledger also includes the assembly hashes. Link and inventory checks are checks of the record, independent of the mathematics.
