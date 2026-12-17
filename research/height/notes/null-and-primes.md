# Prime intervals and null carries

Working argument, 2026-12-17 UTC. Inputs are the linked PA arguments of Peano ERH v1.24.0 and the definitions and ideas of *Absolute spectral heights* §8.1, §9.2. These notes concern only the two stated analytic inputs to the height proof.

## P1. Positive second differences

For \(E/\mathbf Q\) normal, \(F_C=\mathbf1_C/|C|\), start from the nonnegative Dirichlet series \(D_C\) of Peano ERH §7 with finitely many rational primes deleted. The ray factors for \(E/E^{\langle g\rangle}\) over a single class representative \(g\) have product equal to the corresponding zeta of \(E\) with the same deletions. On ERH after multiplying the principal one by \(s-1\), all are zero-free on \(\Re s>1/2\). On disks about \(2+it\) of radius \(11/8\), upper bounds for their logarithms of moduli are \(O_E((1+|t|)\log(2+|t|))\), and center lower bounds are absolute in the degree by the Euler products. The real part of the analytic log ratio has that upper bound, so its positive Fourier coefficients have the same bound up to twice the inverse radius powers. Differentiating on radius \(5/4\) thus bounds \(D_C-1/(e(s-1))\) throughout \(3/4\le\Re s\le2\), with \(e=[E:\mathbf Q]\).

The second Riesz kernel \(y^{s+2}/(s(s+1)(s+2))\) is integrable with this growth and detects \((y-n)_+^2/2\) against a Dirichlet term \(n^{-s}\). Shifting left to \(3/4\) gives \(y^3/(6e)+O_E(y^{11/4})\). Positive coefficients allow two-sided **second** differences of step \(h=y^{11/12}/4\), with errors \(O_E(h+y^{11/4}/h^2)=O_E(y^{11/12})\). Remove higher prime powers and apply partial summation for the reciprocal weight. The first Riesz kernel with a polynomial modulus bound on the linear factors would also work. The second kernel removes the need to undertake that additional estimate. This proof has no dependence on Artin holomorphy.

## N1. Contacts

Use the normalization \(D_E=[E:\mathbf Q]^{-1}\log|\operatorname{disc}E|\), \(\nu_v(p)=\log p\). The contact sum over relative inertia \(I_v(E/F)\setminus\{1\}\) at equal frequency is the derivative valuation for a uniformizer over the unramified part. Globally its weighted sum is \(D_E-D_F\). Give an elementary proof by computing the discriminant of the integral basis consisting of products of a lifted residue-generator basis and a uniformizer basis. Normalize the local determinant calculation by the local degree before summing with the absolute local weights.

A finite normal totally imaginary \(E\) containing \(\zeta_M\), \(M\) prime, suffices. The extra hypothesis that \(E\) be made by adjoining this root to a field unramified at \(M\) is unnecessary. At \(v\mid M\) the inertia image on the root is all of \((\mathbf Z/M)^\times\). If \(\sigma(\zeta_M)=\zeta_M^a\) with \(a\ne1\bmod M\), then
\[
  {\sigma(1-\zeta_M)\over 1-\zeta_M}\equiv a\pmod v.
\]
Writing \(1-\zeta_M=\pi_v^k u\) shows \(\sigma(\pi_v)/\pi_v\not\equiv1\) for \(\sigma\) in inertia. Thus its contact is exactly \(\log M/|I_v|\). All inertia elements acting trivially on the root disappear in the difference of the discriminant and same-frequency contact terms. Summing the surviving terms against \(1-\Re\chi\) gives \((\log M)/2\) after counting unordered pairs for \(\chi\ne1\), and zero for \(\chi=1\). At distinct frequencies use the average over the arithmetic Frobenius coset. For the profile \(\bar\chi f\) the lower value times the conjugate of the upper gives \(\chi(p^j)\) off \(M\). At \(M\) it gives zero unless \(\chi\) is principal, in which case the primitive character contributes one.

## N2. Scalar and shifted carries

For \(\chi\) on the cyclotomic quotient use the primitive \(L\)-function of modulus \(M\) unless \(\chi=1\), in which case use \(\zeta_{\mathbf Q}\). A coset theta transform proves the functional equation for the former from the one-dimensional Gaussian and its derivative. Its completed function is entire with positive log growth \(O_M((1+|s|)\log(2+|s|))\). The primitive product over all characters gives the full cyclotomic Dedekind zeta. The line and the unit-band zero count now follow from Peano ERH, the latter by applying the disk bound to that zeta and factoring out the inner zeros. For the contour shift of the completed log derivative it is enough to bound it by \(O_M((1+|t|)\log(2+|t|))\) on selected horizontal segments. Use a finite Blaschke product on radii between four and five around \(2+it\), the preceding qualitative growth, the reciprocal gamma bound and the lower Euler bound at the center, avoiding ordinates within \(c_M/\log(2+|t|)\). This replaces global Hadamard products and Stirling expansions. The test transforms decay quadratically when multiplied.

The character coefficient of the floor difference
\[
d_h(u)=\lfloor(U+V)u+\{ch/M\}\rfloor-\lfloor Uu+\{ch/M\}\rfloor-\lfloor Vu\rfloor
\]
has Mellin transform zero at every corresponding line zero by summing the jumps. For the principal character distinguish the omitted Euler factor \(1-M^{-s}\) in the shifted jump sum from the primitive function used for the zero list. For unshifted floors only the principal coefficient occurs.

For the tail block \(Y\le u<2Y\), write the normalized transform as \(\int_0^{\log 2} b(t)e^{-i\gamma t}\,dt\) with \(|b(t)|\le1\) at \(\rho=1/2+i\gamma\). For \(T\le1+|\gamma|<2T\) the number of zeros within half of any integer is \(O_M(1+\log T)\). Expand \(e^{-i(\gamma-k)t}\) for the nearest integer \(k\). The squares of the Fourier integrals at integer frequencies for \(t^j b(t)\) sum to a bounded quantity by expanding the nonnegative square of the difference from the finite orthogonal projection on \([0,2\pi]\). Cauchy with the Taylor weights \(2^{-j}/j!\) bounds the squared sum at the actual zeros by \(O_M(1+\log T)\). Total variation \(O_{U,V}(Y)\) gives the second bound \(O_{M,U,V}((1+\log T)Y^2/T)\). Multiplying by \(1/Y\) for the Mellin normalization and summing dyadically gives squared norm \(O_M((1+\log Y)^2/Y)\) per block. Triangle over the blocks followed by Cauchy gives \(O_M((1+\log X)^2/X)\) for two truncated carries and \(O_{M,w}((1+\log X)/\sqrt X)\) against a fixed step function. These rates are for fixed slopes or a fixed upper bound. All estimates can be taken over finite zero lists first. This avoids use of an infinite-dimensional function space in PA.

## N3. Application cautions

A constant-on-label carry alone can supply a scalar majorant. To track a prescribed order at a single side in a cluster, use a shift and choose \(U+V=1/(M\ell)\), \(U=1/(Mr)\), \(ch=-1\bmod M\). The first interval on that side is \([\ell,r)\) and the first jump on the opposite side is \((M-1)\ell\). Other clusters may see additional orders. Fix \(M\) and the finite lists before taking the truncation limit. In particular any archimedean estimate involving a common maximum order must pay for the actual extended order, which may exceed an order prescribed on a single side.
