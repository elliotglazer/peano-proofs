# Working notes on the marked cubic fields and changing constants

## Locating the missing input

The level-81 order proof in 13/isigma-orders.tex starts with the marked charts as inputs. Its argument for the vanishing projection in case S also starts with identification of the marked expansion and the active residue field. The detailed formulas in 26/wild-three.tex are in PA. The finite-field geometry is relatively economical to transfer once the ordinary product tables and local division rules of level243-isigma.tex are available. The two points I concentrated on were the wild ramification in the residue field at an unbranched Hesse cusp and the coefficient minimum of arbitrary fractions after rotation.

At 243 I found a different issue. In 13/level243-sign.tex the corrected Frobenius acts by the original one composed with an inverse on functions. Unramified extension whose degree is a multiple of the deck order makes the generic twist trivial over that extension. It still leaves the descent on the original group to be implemented. A permutation product gives a quotient carrying inertia conditions even if one has the twisting operation only on generic points. That argument alone would not identify the corrected Frobenius in the special identity. The integral deck automorphism is available here, and allows a direct semilinear construction. I recorded both scopes.

## Formal difference identity

I first considered taking a cube root of \(j^{-1}\) by its rational series. Ordinary recursion at exponent three divides by three and gives no a priori lower bound on valuations. The input actually needed is \(q^{1/3}\prod(1-q^n)^8/E_4\), together with a finite calculation of the discriminant product. The same product appears in the lower-level valuation and support tests.

Let \(D(t)=(1-t)\prod_{n\ge1}(1-q^nt)(1-q^n/t)\) and \(P=\prod_{n\ge1}(1-q^n)\). The rows of the grid differ by the differences of \(H(t)=\sum_n h(q^nt)\) with \(h(x)=x/(1-x)^2\). Multiplication by \(D(t)^2\) cancels each pole using its actual two factors in the product. The two expressions
\[
 D(t)^2(H(t)-H(u)),\qquad -uP^4 D(tu)D(t/u)/D(u)^2
\]
both acquire the multiplier \(t^{-2}\) under \(t\mapsto qt\). The apparent issue in this substitution is the infinite negative tail. To choose \(2k\) powers of either sign costs at least \(k(k-1)\) in the \(q\)-index, since each index occurs at most twice. This leaves a bound \(5+2\sqrt l\) at index \(l\), also after the single cancelled numerator is restored.

The difference has powers \(b_{2j}=q^{j(j-1)}b_0\) and \(b_{2j+1}=q^{j^2}b_1\). The weight-zero even terms are both \(1\) and \(t^2\), so the constant matrix at \(t=1,u\) has rows \((2,1),(1+u^2,u)\). Its determinant is \(-(1-u)^2\). The expressions agree at those two values, proving equality by finite recursion. Taking \(Q^2=q\), one has \(D(-1)D(Q)D(-Q)=2\). The difference product at the three nonzero two-torsion points is \(QP^{12}/4\). Its square times sixteen is \(\Delta_0\).

This yields the bounded series for the root \(u^3=4\lambda(1-\lambda)\), since \(u^2D_2^2\) is a cube root of \(\Delta_0\) and \(D_2\) is the difference of the two normalizing abscissas. For level 27 the second cube root uses \(4(1-x)(1-\lambda x)=(1-\lambda x^2)^2\) with \(3\mid x\) as a series. The proposed root \(1+3T\) therefore solves a unit recursion after division by nine.

There is an important difference between the minimum of a fraction and an actual lower bound on the coefficients obtained by expanding at zero. For example \(1/(3-q)\) is a quotient of bounded series with coefficient valuations unbounded below. On a holomorphic differential the missing hypothesis is supplied by the monic polynomial on all weight-two translates. If \(B\) clears the denominator of the integral numerator of a scaled root and \(m\) is the degree, the same \(B^{m-1}\) clears every power. A first negative coefficient after removing the preceding polynomial contradicts integrality at power \(1+(m-1)\nu(\operatorname{lc} B)\) in integer digits. This gives an explicit exponent for the usual argument.

## Lower cyclic labels

The lower wild cover can also be identified by the same finite eigenfunction method. With \(u\) the marked three-line abscissa, \(r=\lambda(1-\lambda)/(u(u-1)(u-\lambda))\), each generating permutation on two-labels negates \(r\). The square \(r^2\) has orders one and minus one at the two cusps of the quotient. Thus it is a rational coordinate there. The character \(A+B\) annihilates the elliptic stabilizers, because trace one forces \(bc'=-1\bmod3\) for off-diagonal entries \(b,3c'\). Its two cusp orders are again one and minus one. The eigenfunction cube can be made equal to \(r^2\) by factoring on the rational line. Consequently the character on \(r^{1/3}\) with the independent labels fixed is \(2(A+B)\), while that on the partition cube root is \(2A\) from the marked Fourier term. Their sum is \(A-B\), giving the ordered assignment in b15j:low.

## Cusp characters and the residue table

On the projective level-three kernel a cusp with first column \((a,c)^t\) has translation label with entries \(M_{12}=a^2,\ M_{21}=-c^2\). Using the negative eigencharacters gives cusp orders \((-1,1,0,0)\) and \((-1,-1,1,1)\). Project a power basis onto the two eigencharacters, cube and factor the rational result on the Hesse line. This determines the two radicands up to cubes. It avoids computing paths around the punctures.

For the active outside pieces of case S set \(T=Z-\kappa/z^2\), \(\kappa^3=\bar c_\xi\). The right side of the reduced Artin–Schreier equation now has the shape \(A/z^4+B/z^2\), with \(A=-2\bar c_\xi\ne0\). The order-four pole proves irreducibility since a pole of a difference of a cube and its argument has order divisible by three. The parameter \(w=1/(zT)\) gives
\[
                 z-w^2z^3=w^3(A+Bz^2).
\]
The unit derivative gives every coefficient of \(z\) at this branch. Orders modulo three of \(1,w,w^2\) supply the matrix for the wild local basis without requiring \(z\) to be an exact cube of a parameter. The outer node calculations simplify because \(c_\zeta=1,\ c_{\zeta^2}=-1\) and \(l=\zeta,-\zeta\) respectively, hence \(c_\xi=l^3\) already upstairs.

At the ordinary outer cusps two successive coprime extractions occur. For \(y^l=t^r C(t)\), choose \(ar+lb=1\), set \(x=y^a t^b\), solve \(x^l=t C(t)^a\) in \(t\), and use \(y=x^r C(t)^b\). This last exponent of \(C\) keeps its sign even if \(r\) is negative. In the finite checks I initially used a wrong sign for a sample integer pair at \(r=-2f\). With \(Rf+3S=1\) the pair is \((R,S+Rf)\) because \(-2Rf+3(S+Rf)=1\).

To check simultaneous valuations use the simple chart at the generic value of a separating parameter. Lift a separable primitive residue polynomial over the ring of rational functions with nonnegative Gauss valuation. The resulting finite free algebra modulo each specified power maps into every Laurent boundary by the unique simple root there. Its reduction is a field embedding, so no nonzero digit disappears. An equation over the separating parameter with nonzero constant coefficient bounds the number of digits needed for any integral numerator. This handles cancellations on the generic chart, at the marked Fourier cusp and at the nodes with one test.

## Frobenius twist and the order of the bounds

Let \(s\) be the unramified generator of degree \(c\), and \(A\) the pullback of an integral deck automorphism of order \(c\). Set \(U=A^{-1}s\) on functions. When \(3\mid c\), averaging by \(1/c\) is not an integral operation. The undivided sum of the translates of a single basis may be zero. Instead take an integral unramified basis \(\xi_i\). For each original basis vector \(v\) form all
\[
              \sum_{0\le j<c}s^j(\xi_i)U^jv .
\]
The embedding matrix of the \(\xi_i\) has unit determinant and recovers each \(U^jv\). Thus the displayed fixed vectors have a maximal unit minor. After that basis change the fixed ring is read one digit at a time, also on the dual and tensor squares. Replacing absolute Frobenius by \(A^{-1}\phi\) changes the cubing operator to \(AF\), providing the sign \(-\nu\) in the 243 test.

The deck exponent is fixed before increasing torsion precision. The rank of the splitting-field table does not determine the relative chart determinant \(d_T\). Unramified enlargement leaves its valuation unchanged by the uniformizer basis. At 243 the ordinary pre-jet tower uses the increased \(J\) of 04/orders-isigma.tex, and the actual polynomial jet is taken only after projecting back to the original \(h\). The rank of a coefficient extension in the faithful-column calculation multiplies the number of additive copies. It does not multiply the ramification of the chart.

The expression \(N v_T(N)\) is valid for the actual rank. For a varying collection of ranks one cannot replace the argument of \(v_T\) by an arbitrary upper bound. For instance \(3v_3(3)>4v_3(4)\). Counting in \(v(3)=1\) units, \(C\operatorname{bits}(C)\) bounds all these terms at ranks at most \(C\). This and the maximum determinant loss give the common structural input bound in b15j:budget. The interpolation of the original graph and the expansions of the individual fractions use their own earlier bounds.

