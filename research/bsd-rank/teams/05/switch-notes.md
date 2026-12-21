# Two changes of level in the three–five argument

## Auditing the two-vertex calculation

Let \(m=5^h\), \(p\ge7\), \(p\nmid D\), and work first at principal level two over the levels \(D,Dp\). At a nonsplit intersection the two partial derivatives of the plane equation locate the center over the unramified constants by the unit mixed derivative. In a chart \(uv=c\), the derivative with respect to the second coordinate is a unit times \(uX_u-vX_v\). The latter cannot vanish on the annulus because both coordinates define unramified covers in the interior over characteristic zero. Its initial order on the \(U\) end is one. The coefficient of \(v^p\) has valuation exactly one since \(\bar X=\bar Y^p\) on \(V\). All the coefficients seen on that end have positive order. Their orders are integral before enlarging the constants, so the valuation at that end is one. This verifies the thickness assertion used in b26l:graph.

The signs in the pairing can be tested without any choices of a global trivialization of the graph. Write \(f=A u^{ma}\prod(u-u_i)^{mn_i}\), \(g=B u^b\prod(u-v_j)^{ml_j}\) up to end-normalized units. Set \(n=\sum n_i,l=\sum l_j\). Let \(r_1,r_2\) be the leading coefficients of the chosen roots of the two specialized \(f\)'s. In angular components the contribution from interior evaluations has sign \((-1)^{mnl}\), while the two boundary symbols have sign \((-1)^{(a+n)(b+ml)+ab}\). Substitution of \(B'=Bc^b\prod(-v_j)^{ml_j}\) cancels the terms involving \(aml\). The remaining sign is \((-1)^{bn}\). The quotient is thus
\[
 \left[\frac{r_2}{r_1}\operatorname{ac}\!\left(c^{-a}
                               \prod(-u_i)^{-n_i}\right)\right]^b.
\]
For \(f=\tau(x)/x\), the two lists are conjugate and oppositely signed. If the exponent of \(u\) in \(x\) is \(d\), the valuation of the product of interior points, counted with the exponents divided by \(m\), is \(-d/m\) by the two simultaneous normalizations. Multiplying by \((p^{1/m})^d\) gives a unit, so the ratio in brackets is \(\bar\zeta_m^d\). This leaves exactly the dot product on the edge lists up to orientation.

The old Frobenius sign follows directly at \(U\). On all power classes the short product gives \(\operatorname{sp}_U U_p=\operatorname{sp}_U D_p\Phi(F)\). On the sign summand \(w'=-\epsilon\), use \(A_0 C=1+D_p^{-1/2}U_p w'\) to obtain
\[
       \operatorname{sp}_U(\epsilon W_F-1)x
                     =-\operatorname{sp}_U A_0 C x .
\]
The last class has every order divisible by \(m\). This avoids an inverse-permutation convention for Frobenius. For the second old pullback the direction really matters. Its specialization is \(pW_F^{-1}\), since substitution by \(w^p\) is the \(p\)th power of inverse coefficient Frobenius.

## Removing the spare prime

The graph pairing over \(\mathbf Z/5^h\) can have a kernel even with all edge lengths one. The vector of ones is in the sum-zero subgroup when \(5^h\mid e\). Reducing a characteristic-zero inverse of the pairing would therefore fail. The extra deck generator of b26l:old kills the two defects because deck maps permute the edges. To avoid any additional auxiliary variable, each of these defects can instead be killed by the separating prime already in use.

What is needed is equality of the two inverse images of the node set for an extra prime \(r\), not an identification of every modular label with a particular supersingular curve. On \(U\) the only interior poles of \(p^{-1}dY/dX\) are the double poles at the nodes. Pulling the expression to \(X'=\lambda(rz),Y'=\lambda(prz)\) multiplies it by \((dY'/dY)/(dX'/dX)\). Each derivative must first be taken on the good correspondence of degree \(r+1\). Taken there it reduces to a unit at every interior point. Differentiating the already reduced \(Y,Y'\) on \(U\) would give two zeros. The two maps therefore have identical inverse images of the nodes, with no multiplicities. Pullback of a constant list gives the same list along both maps. Applying the first transfer shows \(t_r=r+1\) on the first defect. Its self-adjointness gives the second defect.

For the resulting zero-slope module use the honest surjection at full diamond level. A linear combination of old pullbacks can have a common factor of five in its image on the two smooth components, even when the map has full rank over characteristic zero. The determinant bound for \((p+1)^2-t_p^2\) supplies the fixed valuation loss. Lift the slope-zero class to the higher precision before cancelling it. This can be done by lifting the character first, then subtracting a multiple of a preimage of the divided slope list. This step uses the slope surjection on the independent cover before averaging. Finally lift an expression in the jet ideal one coefficient at a time through the surjection. No flatness of that reduction is needed.

## Dropping a squared prime at the companion

The originally depleted three-adic output puts a new multiplicative prime at exponent two. For the five-adic comparison the reverse crossing starts at exponent one. Retaining the smaller three-adic level works when the actual lifting proof is available. An argument using only the final depleted form needs an additional descent. At the full principal \(p\)-marking the necessary part of the graph is just the \(p+1\) branches at infinity of each central component. The tame element \(\sigma^{p^2-1}\) fixes all residue components because it fixes the label permutation and the scaled chart coordinates. Thus its difference has image in the common kernel of specialization. Pairing with the slope lists detects this kernel. There is no need to prove a surjectivity statement for these more complicated graphs.

A first idea was to average over the geometric split diagonal. Its two nonzero orbits on the affine line permit an additional quadratic character. Instead use the inertia generator \(\sigma\) itself. It fixes the image of its power difference on the Tate module of a nodal companion. On the edge lists its coefficient action has permutation \(\operatorname{diag}(1,b)\) for a generator \(b\) of the entire multiplicative group, killing this ambiguity. Let \(M\) be the sum of the two unipotent norms. On the invariant lists it acts on the endpoint entries by the symmetric matrix with diagonal \(p\) and off-diagonal \(-1\). The other coordinates need a separate check because \(p-1\) can be divisible by three. If their common value is \(z\), the quadratic polynomial in \(M\) has there the value \((p+1)(a_0+a_\infty+(p-1)z)=0\). Hence one transfer to exponent one has order at least
\[
                    \frac{3^h}{I\,(-v_p j(E'))(p-1)(p^2-1)^2},
\]
where \(I\) is the fixed index used in restriction. This is enough for a rational kernel by the integral minor bound. The choice of transfer may vary with the precision.

## Scalar Frobenius and simultaneous orders

At a new prime the unramified five-torsion of the original curve forces \(5\mid -v_p j(E')\). If \(p\equiv1\bmod5\) even the second matrix at the special intersection can be scalar. There is still a distinguished Tate line of the actual companion. Fixing that line in the residual basis ensures that conjugation of \(e_{12}\) changes the upper-right entry by \(C_{11}^2/\det C\), a unit. No direction on the target line has to be chosen. On one compatible eigenvector all the valuations now add. In the cubic case the image under \(\Xi\) can itself cost one digit, and the scalar thirty costs another. For a further polynomial needing a particular lift of a frame, divide its conjugating matrix by half its trace. This gives exactly an identity plus a trace-zero matrix in the frame variables.

The consequence uses one companion, with no need for disjoint extra prime supports. The proof of b26l:finish restores the good traces at the new primes on the final augmentation. The comparison at five can be made at the larger support. All of this still needs a three-adic theorem for the companion, including the applicable fixed local cases.

