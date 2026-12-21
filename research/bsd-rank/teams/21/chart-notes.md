# Protocol A research notes on the marked action at 243

## Which maps need to exist

The two earlier failures pull in different directions. F29 asks for an actual integral arrow. F30 asks to distinguish maps which are indistinguishable on all geometric special points. A single normalized chart at the generic point of a new component would not give either assertion. I used the following separation of the calculation.

1. Work over the independent full level \(d=2f\), \(3\nmid d\), with the character \(j\) of the three-adic unit \(g\). Identify the curve field, the coefficient transport and the *inverse* geometric map giving pullback of point classes. Verify the disk and node substitutions at the level of the entire Laurent data.
2. Make the simultaneous separating base after identifying the full list of component fields. It has to work for all the branches at once. The operators need not preserve the particular separating function.
3. Include the extra cyclic translates in the ambient finite group, taking the graph construction on those translates after the spare factor of three. Use generic class operations to identify exact functions and the integral Laurent calculations to produce integral polynomials approximating those functions. Then apply interpolation. This sequence addresses F29.
4. On the special subgroup supported on the new leaves, use a parameter at each attachment. Derive the difference of two translates as an exact polynomial in that parameter. Use a diagonal coefficient to compute the transpose of the dual Frobenius. This sequence addresses F30.

The resulting four fragments are in this order in chart-labels.tex, chart-inner.tex, chart-action.tex and chart-order.tex. The last one ties the others together. Their statements are independent of the earlier lifting-* supplement.

## Determining the branch without a complex sign test

I checked the character computation by using both quotient lines. On the first, \(r^2\) has orders \(1,-1\). The upper generator has character one, and \(D_0^{-1}U\) has character zero for \(b+c\). On the second, \(s^3=r^2\). The elliptic multiplier \(\zeta^2\) converts the three \(\xi_j\) values \(j,j,j+1\) to orders \(-j,-j,-j-1\). The nonreal pair over \(s^3=-27\) has equal orders modulo three because conjugation negates the character and inverts the root of unity together. Thus the exceptional value is \(-3\). This supplies both the rational coordinate and the Kummer root
\[
                 L^3=s^2/((s+3)(s^3+27)^j).
\]
One cannot infer the distinguished real root from the mere fact that the cover has degree three. Its orientation enters the sign of the leaf substitution.

The sign of \(r|w_0\) at first looked tied to a real inequality at an irrational fixed point. A calculation at the principal cusp eliminates that inequality. Under inversion the two basis half-periods exchange and the marked three-row becomes \((1,0)\). In the original normalized abscissas this negates the rational expression for \(r\). At row \((1,0)\) the three-line abscissa begins with \(-4q^{1/3}\). Consequently the numerator begins with \(16q^{1/2}\) and the denominator with \(-16q^{2/3}\). The negation and dilation give \(+q^{-1/2}\). Since \(r|w_0\) is \(\pm27/r\), this settles the sign. The rational-expansion arguments for \(s,L\) still need the determinant-one diagonal in the principal table. Forgetting the correction \(J_0\) would turn the final \(z\mapsto1/z\) into its negative.

For the independent labels I kept both permutations. The forward image is
\(A_{v\,\mathrm{diag}(1/3,1)}^3\) in residue. Pullback of point classes has the adjugate action
\(A_{v\,\mathrm{diag}(1,1/3)}^3\).
The second equals coefficient Frobenius. On a coordinate function supported on one factor, pullback of this class map moves its support by the *inverse* permutation. This distinction makes \(\phi^2\mathfrak w^2(t_\lambda)=t_\lambda\) correct for the leaf parameters, whereas on residue constants the left side raises to the ninth power.

## Avoiding the outside cubic at its apparent poles

The old approach with \(x,V=w/x\) works off the cusp centers. The issue for a direct calculation is keeping track of all vanishing ratios simultaneously when \(x=0,\infty\). The parameter \(q_0=2t+1\) helps because
\[
 r=\frac{q_0(q_0^2-9)}{q_0^2-1},\qquad
 x=\frac{(3-q_0)(1+q_0)}4,\qquad q_0 q_0'=-3 .
\]
Thus \(0<v(q_0)<1\) gives precisely the open former node region. The outer variables on the two sides are \(a=q_0/3,-1/q_0\). After adjusting the orientation of \(T\), take \(Z=w/3,-1/w\) and \(U=T_o/(\alpha Z)\) with \(\alpha=3/\delta\). The two equations become
\[
 Z^3=a(1-a^2)/(1-9a^2),\qquad
 U^3=Z/((1+3Z^2)(1+27Z^6)^j).
\]
Both right sides have unit derivative in their arguments, even at zero. \(Z\) has ordinary order three and \(T_o\) order four in \(U\) at the cusp center. The normalized parameter is recovered from their quotient. This avoids any inverse of a derivative divisible by three there.

The two maps to the original base have respective cusp orders \(1,3\) as functions of \(a\) at \(0,1,-1\). For instance the complementary numerators of \(1-\lambda\) are \((1+a)(1-3a)^3\) and \((1+a)^3(1-3a)\). The cusp orders in \(U\) are \(9,27\). The independent chart introduces the root of order \(f\), prime to both. Normalize by removing a unit using a simple \(f\)-th root and use the integer Bezout identity. Taking a cube root of a varying integral unit here would be unjustified.

## Removing an apparent choice of middle disk

Solving the first cubic in the rational residue field by a linear system gives a rational match and a finite list of additional poles. I looked for an expression whose poles are already absent on every ordinary middle disk. Let
\[
 R=g(T/z)(1-z^2)^j,\qquad y=(zR^2+R)/(1+R^2).
\]
Then \(R^3=z/(1-z^2)\bmod3\). One finds \(y\) by starting with \(R=y/(1-y^2)\), reducing the resulting quadratic, and imposing \(y^3=z\). Conversely cubing the displayed expression proves \(y^3=z\bmod3\) over the whole ring. In particular the denominator has cube \((1+z^2)^2/(1-z^2)^2\bmod3\). It is a unit away from the already exceptional centers. Hence
\[
 b_0=-\frac{y(1+y^2)}{g(1-y^2)^2},\qquad
                           gb_0^3=P(z)\pmod3.
\]
This match works over the ramified ring modulo **three**. A congruence only modulo its maximal ideal need not survive dividing the new equation by \(\delta\). The same expression divided by \(q=T/z\) is the unit match on the first annulus since \(R=gq(1-z^2)^j\) there. A diagnostic uses a cubic-invisible perturbation in \(\mathbb F_{81}[e]/(e^6)\).

## The two branches where zero factors collide

At \(z\equiv\epsilon=\pm1\), start from the recovery equations
\[
 B^\epsilon=-hSH,\qquad
 T=(\delta\kappa/\beta)(-h)^{-j}S^{-1-j}H^{-j}.
\]
At \(a=1\), \(H^3=-1/2\) and \(S=0\). The order triple for \(a-1,B^\epsilon,T\) is \(3,1,-1-j\). At \(a^3=1,\ a\ne1\), \(H=0\), the equation for \(H^3\) has a simple zero as a function of \(S-S_0\) in characteristic zero. The ordinary parameter is \(H\) and the triple is \(3,1,-j\). For \(j=-1\) this last \(T\) is zero. For \(j=1\) it has a pole. Neither value allows using the original defining fraction for \(S\) literally at every point. The recovery identities and the simple equation in \(a\) rectify both cases.

The residue tests differ from these ordinary ones. Where \(H=0\), one has \(\bar S=\pm1\) and \(W=1-S^2\) fails the unit test. Use \(V_3=(H-W)/\delta\), whose equation has derivative \(-S(1+S^2)\) on the right. At \(S=0\), use the leaf at \(r=0\) where \(W\) is a unit. These two cases are complementary.

I also checked the edge at \(S=\infty\). The scaled inverse \(q=1/S\) and \(p=hS^3\) are both positive. The cancellation of the cubic term in \(C_0^3/W_0\) is needed before division by three. The exact linear coefficient of \(L=(1+pU_0)/U_0^2\) is \(6(j-1)\), so all that remains from the quadratic term after using \(p^2q^6=-3\) is an integral series in \(p\). Matching by inverse Frobenius on \(\eta S\) leaves \(q^2\) of strictly smaller order than \(q^4,\delta\).

On all six annuli the equality of normalized parameter orders under a change is stronger than an inclusion of open ranges. Applying the integral test to the quotient and to its inverse gives a unit in the full node ring. If some denominators in a presentation vanish, omit their finite list of points when checking orders. A genuine remaining pole still gives a nearby algebraic counterexample off that finite list, and a negative endpoint minimum gives a rational interior radius witnessing failure. The bounds come from the two boundary polynomial multiples in MI 11.4. This explains why the Laurent substitution can be used on nilpotent coefficients.

## A formal line identity that avoids dividing by the two inputs

My first approach used the affine chord law and specialization to the origin. Over rings with nilpotents one cannot substitute directly into a slope with a nonunit denominator. Write \(u=Y/X,\ v=1/X\) near the attachment, so \(u^3+uv^2=cv\) and \(v(u)=u^3/c+\cdots\). A translated point with parameter \(t\) has class \(1-t/u\) on the punctured disk. Matching principal parts on the \(Y\)-line, then removing orders \(2,3,4,\ldots\) using \(Y^a,XY^a\) at infinity, proves directly that this is a coordinate.

Use a line \(1+AY+BX\) with \(A,B\) in the input ideal. Its intersection polynomial in \(u\) is
\[
 (1+A^2)u^3+2ABu^2+(B^2+cA)u+cB .
\]
If it has roots \(t_1,t_2,t_3\), then the line is the product of \(1-t_j/u\) times the regular unit
\((1+A^2)(c-uv)/(c+u(Au+B-v))\).
At the attachment, the leaf scalar removes any mismatch of constants of this unit. Elsewhere the line is a unit modulo the nilpotent ideal. This proves the line relation even at coincident inputs. The two-variable law uses
\[
 A=-(v(x)-v(y))/(x-y),\qquad B=-v(x)-Ax,\qquad
 x\oplus y=x+y-AB/(1+A^2).
\]
Expand the divided difference of each monomial *before* specializing \(x,y\).

For \(b=-ic\), the two roots for \(S-S^{-1}\) are \(t+bv_t,-t+bv_t\). The corresponding line uses \(A=-v_t/t,\ B=bv_t^2/t\). Its third root is \(-i t^3\). Therefore the difference has parameter \(i t^3\) and squaring gives \(t^9\). The cyclic norm vanishes by the horizontal line, so \([3]t=-t^9\). This detects the missing information in pointwise tests. On the formal kernel of three, \(k[t]/t^9\), one has \(S(t)=t-i t^3+O(t^7)\) even though there is just one geometric point.

## The transpose and the layer of length one

The finite defect \( [3] (F+V)=0\) obtained in lifting-dual.tex does not permit cancelling three. Its factorization through a lower interval needs step at least two. The direct calculation here removes that restriction. If \(R\) is the dimension of the finite subgroup algebra, the threefold addition in one parameter is needed only through degree \(3R\). At \(t,t,t\) it is \(-t^9\), so the coefficient of \(t_1^a t_2^a t_3^a\) is zero except for \(-1\) when \(a=3\). Every other orbit of three equal-total-degree contributions vanishes upon diagonal substitution. Thus the cubic power of a functional \(b\) evaluates on \(t\) to \(-b(t^3)^3\). With the normalized \(\phi'=A^{-1}\phi\) the transpose sends \(t\) to \(-\phi'(t^3)\). The parameter identity \(\phi^2\mathfrak w^2(t)=t\) and the selected \(A\mathfrak w=[\nu]\) imply \(\phi'^2(t)=t\). It follows that \(V'=[-1]F'\) on the full selected subgroup and the same sign passes to the dual.

The support permutation and the leading correction to \(Y\) both matter. At the \(r=\pm i\) centers the first correction on \(\gamma_r\) is \((j-1)i r^3\beta\) in the required ratio. The factor on \(S\) under \(\Theta\) would contribute a translation if it were ignored. The coefficient of the relative inertia correction from \(\upsilon\) is \(-1/W(r)\) in each of the three cases. It cancels the change in \(H/W\). The arithmetic check computes the roots modulo \(b_0^4\) with \(b_0^2=3\).

## Integral readouts on the correct domain

Keep the full additive copies of the Kummer group. The selection \(M_D\) is killed by the cyclic norm, but the final auxiliary and good tests need not preserve each cyclic translate separately. Using the norm on a presumed \(\Delta\)-stable \(G_b\) would leave a domain gap. Multiplying first by three kills the slopes and permits the actual ambient group
\(G=G_b+\Delta G_b+\Delta^2 G_b\).
The norm then vanishes on \(G\), and the quotient retaining the old leaves, all cycles and all other nonnew components sees the identity from \(\Delta\). Restriction gives the map \([3]G_b^{\rm sp}\to U_*\). The separate inertia norm on \(U_*\) comes from the line identity above.

For interpolation I used the matrix of first differing digits between points. Put \(s(x,y)\) equal to the smallest order of a difference and \(B=\max_x\sum_{y\ne x}s(x,y)\). For \(P\) base digits and splitting ramification \(e\), take \(q=\max(b_*,2B+eP)\). Lift to \(q+\nu(|I|)\) before averaging through relative inertia. This sharpens the single worst-pair bound in MI 49.6. The mixed ideal \((\varpi_0,Z_l)\) gives polynomial formulas over the chart base and handles the fixed changes of reference in the same induction. A generator error vanishing through \(q\) can be divided by \(\varpi_0^P\) and still interpolated on pairs. This proves integrality of the true generic operations and identifies their special reductions on the whole algebra. It supplies actual ambient maps before any interval quotient.

The field normality is used only for the equivariance calculation. The chart degree and determinant are computed independently of the high torsion field. After the step \(h_1\), fixed rank and fixed chart extension choose \(D=1+b h_1\). The readout precision is chosen after \(D\). Increasing it changes no order by the two interpolation inclusions. There is no iteration of a dominance requirement involving the unknown ramification of a later splitting field.

