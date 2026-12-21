# Arithmetic of modularity in restricted induction

These notes record the calculations behind the seven restricted-induction sections. Here \(I\Sigma_1\) allows least numbers for existential formulas and induction on finite computation records. Every finite list used in an induction has to be assembled within the theory. An effective construction for one fixed level may have no justified iteration bound when the level varies.

## Polynomial data

The first attempt at linearizing the norm equations treated the coefficients of the unknown linear subspace as if they were already rational. To obtain rationality choose a largest pivot list on which all unit vectors admit number field lifts. Any further solution vanishing at the pivots would allow a new pivot. Therefore every embedding fixes the lifts, and trace averaging recovers them as rational vectors. Membership for arbitrary complex names follows by a polynomial identity for each residual coordinate.

For this it is useful to prove the exact alternative on \(f_i=0,\ g\ne0\). Eliminate \(t\) with \(d\) bounding the degrees there, using the matrix of \(t^j f_i\) through \(j=md+d^2\), and the right column \(g^d\). At a specialization the right column lies in the span exactly when the univariate ideal contains \(g^d\). A failed span test chooses a nonzero augmented minor \(\Delta\) of size \(r\) against the ordinary minors \(I_r=0\).

If every child gives an identity \(\Delta^E\in(I_r)\), descend in size using
\[
  g^d D=\sum_j t^j\Delta_j \pmod{(f_i)}
\]
for each ordinary minor \(D\) of size one less. The identity comes from appending the linear combination of the rows with entries \(1,t,\ldots\) to the selected rows. The empty minor is one and gives the requested final power of \(g\). Generate complete arrays from top to bottom through the given number of variables, then fill the certificates in the reverse direction. This avoids induction on the assertion that every polynomial system of a given dimension has the alternative.

For the lattice a norm over all translates serves twice. Its symmetric coefficients have constant terms that test cuspidality, since specializing the norm polynomial gives the polynomial of the cusp constants. Vanishing of all elementary symmetric functions makes this \(X^s\). Also, for \(s\) cosets the product has weight \(2s\), and its first nonzero index bounds that of the original form by \(\lfloor s/6\rfloor\). To avoid a first nonzero test on a complex series, minimize the sum of the indices in a finite list of witnessed nonzero coefficients of the translates. A premature reduction at a prime might lose a translate. The integral argument uses the elementary symmetric functions and a separate rational denominator bound.

## Period independence

The basic question is whether every parabolic class over the complex numbers is visible among periods and their conjugates. The count of coinvariant edges gives \(s+2-c_S-c_R-c_T=2g\). For the lower bound on holomorphic differentials use divided powers and the jets of each branch, with the labels at \(0,1728,\infty\) supplied by the cycles of \(R,S,T_1\). A discriminant bound separates the branches before solving their finite equations. Thus the construction requires no global search for complex roots on the quotient.

For independence, if a holomorphic primitive plus an antiholomorphic one has zero periods, the sum is invariant. With constant zero at the distinguished cusp any real component \(V\) of it bounded by \(B\) has modulus at most \(B/2\) at \(i(1+M)\) by the first horizontal Fourier average. Propagate \(B-V\ge B/2\) from there. At distance a quarter of a circle radius the nonnegative harmonic function loses at most a factor three by the geometric estimate on all its Fourier coefficients. For representatives bounded by \(A\) the box controlled by \(L=100A^2+M+2\) needs at most \(64L^2\) steps. This gives a strict improvement of the global bound at a prescribed rate. The two signs and Fourier recovery give both original differentials zero. The comparison then yields the square identity for the characteristic polynomial of an integral Hecke word on the parabolic lattice.

## Orders on a graph

Reduction of a class to all the component fields does not in general detect its graph gluing coordinates. Keep all node ratios until after the tree equations have been imposed. At a node the two Laurent boundaries determine a regular residue precisely when the pole parts vanish and the constants agree. Taking residues first and comparing coefficients in a component basis prevents an exponent loss that would occur by truncating each denominator to the requested final accuracy.

The further problem is a stopping bound for separating the finite group of specialized points. If two points agree through \(b\) digits, the difference function \(f\) has an approximate \(m\)th root. Clearing poles by the common factor \(D\) and applying the trace dual gives coefficients \(P_i\) of bounded degree with
\[
  (\sum_i P_i b_i)^m-D^m f\equiv0 
                                  \pmod{\pi^b}.
\]
An exact root is characterized by the same rational polynomial tests, by applying the pole calculation to that root. A refutation \(1=\sum Q_i F_i\) of those equations bounds \(b\) by the denominator valuations of the multipliers. This supplies \(b_*\) simultaneously after taking the maximum for all nonidentity elements.

If there are \(n\) points, interpolation of an indicator multiplies the losses for \(n-1\) differences, giving \(B=(n-1)b_*\) in additive orders. For a product law both variables must be interpolated. Thus
\[
 b=1+b_*+2B+\nu(\pi_0),\qquad b'=b+\nu(|I|)
\]
allows the full averaged table to be used in the exact order and its tensor square. The last summand in \(b'\) is needed even though the unaveraged list is already equivariant to its stated precision. It pays for division in the invariance equation. For \(r\) coordinate functions one can stop before total degree \(1+b+2(r+1)(B+\nu(\pi_0)+1)\).

## Stabilizing the choices

At \(243\) the characteristic-zero projectors onto the common operator factors can lose \(b\) digits. Fix the auxiliary levels and deck quotients at height \(h\) before taking the matrix bound for \(b\). Take \(d=h+b\), \(B=3\max(d,2)\), and \(J=d+B\). At a local coefficient extension of ramification index \(e\), the inequalities \(Je-(ed-1)>Be\) and \(Be/3\ge\max(ed,2e)\) hold without any upper estimate on \(e\). This separates the length choice from the splitting field. The graph order at the required height, with the sign prescribed by the curve, then supplies the filtered changes of the upper character. The ordinary cube tests and torsor corrections at levels \(9,27,243\) use the respective uniformizer precision bounds in the order section. For \(9,27\) the two consecutive layer argument is already sufficient.

## The derivative at the first nonconstant layer

At three the irreducible residual case needs a differential on the reduced components. Merely knowing an inertia orbit of eight points allows two character pairs. Choose \(\pi^8=3\). Descend the representative by normalizing at a smooth section and using the finite cocycle sum. With zero slopes, factor out the local cubes and one rational function lifting both residue cube roots. The first two scalar digits can be removed. At each boundary the first remaining residue
\[
              A=\overline{(f_1-1)/\pi^3}
\]
differs from \(\bar a^3\) by a regular element of the entire chart, where the local comparison unit is \(1+\pi a\). Hence \(dA\) is regular. If it vanished on all components one could write \(A=B^3\) and improve the local comparison to \(1\bmod\pi^2\). The connected order would then have every augmentation coordinate at valuation at least \(2/8\), contradicting the minimum valuation calculation. It follows that the inertia polynomial \(P\) satisfies \(P(\theta^3)=0\), so the pair is \(\{\theta,\theta^3\}\).

In the corresponding wild cubic test the only possible positive minimum up to \(1/2\) is \(1/3\). In integer orders of that cubic field the term \(3X_i\) then has order four and the terms divisible by \(3X^2\) have order at least five. The sum of pure cubes of first digits has order three or at least six by unramifiedness of the coefficients. Consequently there is no cancellation at order four. This argument needs a common uniformizer in the extension and unramified coefficients of the expansion on the original group.

For odd \(N\) one can omit the auxiliary prime if a factor already rules out the elliptic stabilizers or the trace calculation applies directly. In the remaining case choose \(q\equiv-1\bmod3\) with nonzero residual trace by multiplying the determinant-one span by an element of determinant minus one. The full span follows by the elementary matrix argument under restricted absolute irreducibility. At the enlarged level the differential descends. If the lower residual system failed to exist, all corresponding upper systems would be signed new and give trace \(\pm(q+1)\) at \(q\), contrary to this choice.

## Auxiliary inertia without a variable exclusion

At a prime \(q\) in the auxiliary product one needs the specialization of power classes at the upper level. Requiring all the upper classes to inject would assume the conclusion needed at bad reduction. The correct statement is that the specialization kernel has no nonzero submodule stable under the simultaneous operators and Galois. The argument uses the base injection just at exponent \(\ell\) and that at the base \(q\) is a good prime.

For a polynomial expression \(F_i\) in the translated modular functions the total product over the labels is rational in \(j\). After division by the least coefficient valuations, the total initial Fourier exponent \(a\) is the denominator degree minus the numerator degree in the reduced rational presentation. Known lower exponents \(l_k\) in the individual factors bound the required reading of \(F_i\) by \(a-\sum_{k\ne i} l_k\), in consistent units. A first tuple witnessing nonzero factors is obtained directly from the ordinary rational leading product. Minimize the sum of its valuations across all tuples, then move each index left as far as permitted. This proves the prefix bound without an unbounded search for the Gauss minimum.

For \(P=Q/q\) the residue field lies in the good compositum \(\overline B_P(y_*)\) with \(y_*=\bar E_4/\bar E_6\). The scaled \(q\)-label has a unique separable factor containing its root of constant coefficient one, since the nonzero residual roots are the distinct multiples \(b^{-2}y_*\). All lifts are polynomial divisions to the known Gauss order. Passing from \(\overline B_1\) to \(\overline B_1(y_*)\) can kill only classes fixed by coefficientwise Frobenius. The remaining product of projective special linear groups has no abelian quotient by the shear commutators and cannot kill any further class. For an \(\alpha_q\)-vector the residual degeneracy expression followed by transfer at the other primes gives the scalar
\[
          (1-q/\alpha_q^2)
             \prod_{l\mid P}(l+1-\bar a_l/\alpha_l).
\]
Each factor is nonzero by distinctness of the two roots in the residue field. The simultaneous residual plane calculation uses the two sign projections of complex conjugation and normalized off-diagonal blocks. It applies at both primes, including the split pair \(2,3\) modulo five for determinant one. Counting only the nonsplit pairs in a regression test missed this possibility. The test now explicitly counts the split pairs too.

The specializations of \(C(\sigma)\) and \(C(\sigma\iota)\) agree with that of \(U_q\). Commutation and invertibility let one pass to the inverses by composing on the right, so the trace difference has stable image in the kernel. Nothing here requires the deck operators to preserve the entire kernel. Recover the deck generator as the unique root near one of \(uX^2-t(\sigma\iota)X+v\), whose residual derivative is \(\alpha_q-\beta_q\). On the augmentation the invariant edge cochains give exactly the base graph by the deck norm. Thus the same root formulas work at fixed auxiliary quotient and increased coefficient precision.

## Twist and conductor

Changing the orientation via the global twist by \(-3\) has a short independent proof on the residual analytic hypothesis. The mod-three action is \(g\mapsto\det(g)g\), an involution preserving the image order. The lift becomes \(V\otimes\det V=V^\vee\). The conductor stays fixed by transposing each invariant projection. Every Euler coefficient is conjugated because the invariant Frobenius eigenvalues have finite order. The weight-one series therefore changes to \(\overline{f(-\bar z)}\). This proves the same holomorphy predicate even though its auxiliary list can depend on the equation. In the normalized equation the choice \((-3)^{-i}\) can change the sign of \(B\). The row remains unchanged, and any prescribed sign in a later local calculation must be evaluated on the actual equation.

For an ordinary nonsplit local action remove the common unramified sign. Over unramified constants the three other lines are the roots of the Kummer cubic. Take \(x=\sqrt[3]{1+3a}-1\) or \(x=\sqrt[3]{3a}\), where \(a\) is a unit. In the degree-six splitting field the uniformizer \(\pi=(\zeta_3-1)/x\) has integral order one. The cubic translations move \(x\) by order three or five, hence \(\pi\) by order two or four. Thus the order-three lower groups occur once or three times. Their invariant codimension is two. The conductor is three or five, agreeing with the derivative discriminant of the cubic field.

For \(f=X^3+AX+B\) the line polynomial \(g=3X^4+6AX^2+12BX-A^2\) satisfies \(g'=12f\) and \(g\equiv-(f')^2\bmod f\). Consequently \(\operatorname{disc}g=-27\Delta^2\). Dividing \(g\) by three removes six from the discriminant exponent. In the \(a=1,c=0,d=5\) row the removed simple root has unit resultant, leaving a cubic of polynomial discriminant order seven. A root \(X\) in the translated coordinate has valuation \(2/3\), so \(1,X,X^2/3\) have distinct valuation fractions in the unit interval and form an integral basis. The order change by index three reduces the field exponent to five. Omitting this correction would misclassify the residual conductor.
