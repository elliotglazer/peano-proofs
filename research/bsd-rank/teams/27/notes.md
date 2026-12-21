# Working notes on common support

The relevant quantifiers are over the equation, the chosen direction, the return prime and width, a lower comparison width, a list of primes, further widths and the scale of the finite realization. The proof in `teams/27/proof.tex` works with whole finite lists. The point only has to be common to that list.

## Why the point cannot follow the prime

On \(y^2=x^3-x\), consider the two algebraic points with coordinates \((5,\sqrt{120})\) and \((9,\sqrt{720})\). At 7 the first ordinate polynomial has two simple roots and the second has none. At 11 the second has two simple roots and the first has none. Selecting the point after specifying the prime gives a perfect prime-field test at both primes even though neither point is rational. This illustrates the error in using separately reconstructed lower prefixes for separately chosen primes. The abscissas alone would also pass both tests.

Choosing one lower prefix forever poses a different problem in a finite approximation. A later system may change its width tables and the prefix selected at the same width. The repair is a finite list of all possible support points depending only on \(E,n,\rho,Q,R,M,C\). The initial congruence polynomial gives precisely such a list. Use the rationality obstruction for each irrational point in this list. These obstruction primes can be put into the same width request as the initial primes. For several axes include all the rational candidate tuples when fixing relation bounds. This makes the eventual support point, the obstruction prime for that point, and the relation test coexist in one diagram.

The initial prime cutoff \(Q\) is independent of the polynomial. Ramification and coordinate divisibility associated with the polynomial and its splitting field affect the **additional** primes. Including those exclusions in the initial cutoff after constructing the field would make a loop. Only the univariate degree-two pencil and the lower-pair comparison are used at the initial primes. Isolation by algebraic points is generic there.

## Finite congruence cost

Replace natural logarithms by the bit lengths \(l_q=\lfloor\log_2 q\rfloor\) for the lower local credits and the upper bound on the index. The factorial estimates

\[
  (X/2)^{X/2}\le X!,\qquad
  \operatorname{ord}_q(X!)\le X/(q-1)
\]

already give \(\sum_{q\le X} l_q/q\ge(\log_2 X-1)/8\) when \(X\) is a power of two. No prime asymptotic or harmonic series argument is necessary. The deliberately coarse subtraction of \(Q\) covers all primes up to the stated threshold.

Univariate divisibility after setting \(V_0=1\) needs a degree check. For \(q=3,h=4,r=1\), the degree-four form \(V_1^4-V_1^2V_0^2\) becomes \(T(T^3-T)\), but it lacks the factor \(V_0\) required in \(V_0V_1^3-V_1 V_0^3\). For general \(r\), retain the top \(r\) coefficients as well as the univariate remainder of degree below \(qr\). This explains the exponent \((q+1)r^2\) of \(q\) in the class count.

The price of the factor of two incurred in replacing \(\log_2 q\) above by \(2l_q\) is small. A bounded form of height \(2^{\lceil4hS/b^2\rceil}\) costs at most \(C+2S/b^2\) per step. The lower gain after all the rank and floor losses is \(0.1\rho S/(bn)\), at least \(12.8S/b^2\) with \(b=\lceil128n/\rho\rceil\).

## Ordinary geometry reduced to interpolation

The quotient \(V_m\) of sections is indexed by pole orders \(0,2,3,\ldots,m\). A nonzero \(a(x)+b(x)y\) of pole order \(s\) has norm polynomial of degree \(s\) because the two candidate degrees have opposite parity. This counts the zeros exactly enough to prove jet interpolation. A dependence among fewer than \(m\) jet conditions would give two independent functions with at least \(m-1\) common zero orders. Their ratio would have at most one simple pole. In reduced form \((a+by)/c\) the denominator would have to be constant or linear. The linear case forces \(b=0\) by the pole at infinity. Then an affine pole occurs in a pair or has order two. This gives a direct substitute for the positive-degree vanishing theorem on the curve.

The first direct calculation of the packet equality used \(m\ge8u\). At a branch point \(a=x-x_P\), \(d=y\) and \(a\) has order two in \(d\). To express sections vanishing on the first \(u\) jets as \(a^u A+d^u B\), one can work modulo \(a^u\) and represent the correction \(B\) by a polynomial of degree below \(u\) in \(d\). This spends up to \(3(u-1)\) pole orders. The sharpened argument uses interpolation to choose \(B\) directly in \(V_{m-4u}\), which is possible for \(m>5u\). This attains the manuscript's width threshold. At an affine point with \(2y_P\) a unit, the correction is prescribed instead at the opposite point. At \(O\) the two sections \(1,x\) of allowance three span the relevant vanishing space after taking powers and multiplying by the residual sections.

To use the diagonal kernel, isolating a point by \(W_P\) costs \(3\sum_{P'\ne P}u_{P'}\) first-coordinate orders. Give both \(s,t\) allowance three, where \(s(P)\) is a unit and \(t(P)=0\). Expand

\[
 W_P(X) s(X)^{2D}t(Z)^{2D}
   = W_P(X)(s(X)t(Z)-t(X)s(Z)+t(X)s(Z))^{2D}.
\]

A term either contains the diagonal bracket to order \(D\), or vanishes on the entire first-coordinate jet union. The allowance after the first-coordinate isolator is greater than \(u_P\). This works directly on an arbitrary vector in the intersection of kernels. It never projects an unknown mixed cut back to ordinary coordinates.

For the local three-marker test the exact homogeneous subtraction has the useful feature that the indices \(i,j\) are independent. The two terms after subtracting \(Z_iZ_j^q[X,Y^q]\) from \(X_iY_j^q\Phi_q(Z)\) are multiples of \([X,Z]\) and, modulo \(q\), of \([Y,Z]^q\). All terms are homogeneous with the required multidegrees. This permits cancellation by both powers of the \(X\)-pencil and, independently, both powers of the \(Y\)-pencil. Restricting to \(i=j\) in this argument would lose the two off-diagonal combinations. The powering step costs \(e_{qn}K/q\) in the second diagonal direction, crucial for variable \(q\). This avoids a Koszul calculation on a threefold.

For mixed diagrams all these uses are implications of zero maps on intersections of kernels. They are stable under joint embeddings into copies of an ordinary diagram with slightly smaller widths, provided the embeddings commute with every arrow and remain monic locally. This is precisely the direction of simultaneous descent. Lifting an ordinary decomposition of an arbitrary vector in the mixed kernel would be a stronger matter.

## Rank errors before the first comparison

Merely asserting that the return is nonzero does not supply a tolerance for a perturbed inclusion. The finite version takes its rank fraction \(\alpha\) as an input, fixed before prescribing more accurate diagrams. At threshold \(16\epsilon W\), the relative loss of the return in the modified filtration is at most \(5/16\). Two disjoint torsion packets therefore leave at least \(\alpha/8\) of the entire width outside one of them within this prefix.

The original argument shortens at the step immediately preceding the first depth that contains an intersection. That final jump could be arbitrarily small. In the finite version truncate the intersection at a depth with **largest** rank jump, then shorten it by the preceding depth. If the old relative size is \(z_j\), at least \(z_j/L_0\) survives. A family of at most \(256\) adjusted arrows costs \(256z_{j+1}+513\tau\) in the upper estimate. The lower estimate is \(\alpha z_j/(8L_0)-\tau\). Thus \(\gamma=\alpha/(4096L_0)\) and \(\tau\le\delta\gamma^{L_0}/16\) suffice even after all the successive decrements.

The mesh argument only needs the upper distribution bound on the grid of step \(\delta\). The normalized mean gives a lower bound on this grid sum. Loss at the threshold \(\beta/2\) would cost at least \(\beta^2/32\), whereas the slack available on the grid is at most \(21\delta+2\epsilon\). This choice halves the original prefix threshold, leaving ample room in the \(10^{-27}\) admissible gap.

At the alignment width the first slope can have arbitrarily little mass. Taking a fixed positive quantile at every width has a different problem. The output prefix can then retain an entire quantile of mass. The input rank product only has the lower bound \(\theta\) times that quantile, so the output bound need not express any saving. Instead increase the requested quantile by a fixed large factor \(D_0\) at every integer width. The total at \(2N\) stays below the known mass there. Moving back by \(3e\) forces a factor \(D_0^{-3e}\) in the output. The worst input mass is now explicit, even though tiny. The choice removes any need for an unknown first-slope atom or an infinitary support minimum.

## Detecting a definite loss

One generic kernel of unknown normalized size loses all force under a fixed ambient error. For example, a test on a product of a space of rank \(d\) and a line can omit one whole first-coordinate line while having relative error \(1/d\). Its restriction to that line then carries no information. A nonzero first kernel might lie on exactly that line.

Use the total normalized rank loss over all the steps. Write \(p_i\) for the surviving rank relative to the starting cut, \(x_i=p_i-p_{i+1}\), and \(k_{i,q}\) for the normalized local kernel size relative to the same starting cut. An isogeny charges the length of a **cokernel**. The local credit is \(k_{i,q}-x_i\). Crediting \(k_{i,q}\) alone would count a free generic kernel as an arithmetic gain. The projection \(\mathbb Z^2\to\mathbb Z\) onto the first coordinate has a local kernel of positive length at every prime and zero such credit.

Assuming total loss below \(1/4\) ensures every starting rank is at least \(3/4\). A full block forces total kernel at least \(0.9\cdot3/4\), so after subtracting all generic losses once per prime there remains at least \(0.4\) per block. The endpoint slope bound and the kernel slope costs add to at most \(mM\), as \(p_\ell+\sum x_i=1\). This yields the contradiction at a single width. Some individual kernel has rank at least \(|B_N|/(4N)\). It is safe to spend another factor \(2h\) selecting a successful isolator, because \(h\) was fixed before \(\omega\). This proves support on the lower comparison cut to relative error at most \(32hN\omega\). The reverse direction restricts to the large supported part of that cut and pays a factor \((1-\zeta)^{-1}\).

## Extra lattice details

For exact rational matrices one can encode a one-sided logarithm by \(L(x)=\lambda\lfloor\log_2(x^\nu)\rfloor/\nu\). It is superadditive on products. The difference from additivity can equal \(1/\nu\) when \(\lambda=1\). The test suite caught the endpoint \(x=y=3/2,\nu=1\), where \(L(x)=L(y)=0\) and \(L(xy)=1\). The proof now uses a weak upper inequality. Superadditivity alone gives the exact determinant credit, because the upper norm bound can be taken dyadic and the lower index bound can use integer bits of each prime.

The filtration calculation needs only one bounded saturation search per quotient. A primitive minimum has small Plücker coordinates by Cauchy–Binet and an explicit lower bound for the Gram matrix. Multiplying a basis matrix by the adjugate of an invertible row minor represents its span using only these bounded coordinates. Integer elimination then recovers the saturation.

For the tensor bound, use a rational square completion and round the diagonal factors down dyadically. Clearing denominators gives an integer image lattice of known index. A pigeonhole box bounds the first squared norm by \(4r\) times the geometric mean of the Gram determinant in rank \(r\). On the other side, for an integral tensor of rank \(k\), the trace of the product of the two Gram matrices is at least \(k\) times the geometric mean of their determinant product. These estimates give both sublattice and quotient bounds for Euclidean lattice tensors. The product metric and the explicit rank versus scale test matter here. The rank fractions of cuts alone supply neither.

The supplementary estimates concern rational Euclidean models. They do not construct the required arithmetic system for a translated axis. In particular separate coordinate models or a proof for one fixed direction do not imply a joint model with the uniform scalar, bracket, slope and budget tests.
