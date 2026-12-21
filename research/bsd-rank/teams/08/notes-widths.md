# Working notes on changing the width and the strike together

This argument starts from the interval law in diagonal.tex. I wanted a fixed-thickness comparison for a coefficient interval itself, including a mixed operator image. The external-product argument in b08:dconvolve uses genuine cylinders. A column in a numerical quotient changes the vertical shift, which is a different effect.

## A line in the width and strike plane

For signed width z and strike t the centered pressure on a bounded numerical interval has the form
\[
 C(z,t)=\lim_n R^{-1}\sum_i P(z+\lambda_i,t-\lambda_i).
\]
The translated pair preserves \(z+t\). On the line \(t=-z\) every scalar call is therefore just a translate of \(K(y)=P(y,-y)\). The object still has its entire fixed thickness. Its moment M and the signed shift z stay in the degree normalization.

Write b for the nonnegative dual cost per moment at mass width. The scalar objective along this line is \(b r(Y)-H(Y)/M\). A full shift by s costs Ms. Thus K decreases weakly and is 1-Lipschitz. The short radix depth lower bound implies it vanishes once \(y\ge A=h\log q+b\nu/\nu_-\). The full cut gives \((-y)_+\). This traps K between two translated positive parts. The example b08:thickgap shows why knowing it at a single argument does not generally identify the numerical maximum.

## Exponential transforms for a bounded lower space

The lower rate bound \(\lambda_i\ge-C-o(1)\) uses only the defining rows of T. Translating K by \(C+\lambda_i\) thus uses nonnegative shifts. With
\[
 I_k(G)=k^2\int_{-\infty}^{A}e^{ky}G(y)\,dy
\]
the scalar denominator is at least one, and a translation by u multiplies the integral by \(e^{-ku}\). Hence the ratios for the observed interval calls give the positive integer moments on \([0,1]\) of \(x=e^{-C-\lambda}\). The numerical contribution at t is \((t+C+\log x)_+\). Its continuous value at zero is zero. The Bernstein polynomial therefore needs no zeroth moment and tolerates an unknown rank deficiency. Its Lipschitz constant can be large but is given by the specified t and C. The polynomial coefficient sum is bounded by \((t+C)3^N\) in the nontrivial case.

I first expected to require a common upper and lower bound on the projected rates in this method. The integral tail only uses the lower bound. To approximate an arbitrary S while keeping the bound on T unchanged, pass to the annihilator pair. The preliminary split idempotent of the upper space \(T^\perp\) can be kept exactly in the ordered approximation. The lower space is corrected into that fixed upper space as in b19e:order. Taking annihilators back gives bounded approximants with the original T. Since all quadrature meshes are fixed before invoking this approximation, no estimate on the growth of the approximating upper column costs is needed.

For a specified lattice price use the same residue graph at every requested width. If T is bounded the graph of T is defined by the old rows in the first block and the fixed cleared graph equations. For an arbitrary output of a mixed matrix below the free ambient one can often take \(T=0\). The ordinary pressure below the recovering rank class then makes sense even if the exact finite image carries an extra determinant.

## Removing the lower presentation bound

Directly taking \(C\to\infty\) in the exponential formula causes a problem. The error amplification of the polynomial approximation can grow faster than any available continuity modulus for the endpoint changes. A vanishing weight at a very negative rate can have an unbounded exponential moment. The geometric first moment restriction only controls the linear cost.

Instead subtract the correction \(B(y)=K(y)-(-y)_+\), which lies in \([0,A]\). The unknown numerical pressure is \(F(-t)-\langle B(\lambda-t)\rangle\) with \(F(y)=C(y,-y)\) and ordinary column weights represented by brackets. Thus any possible large linear tail is already included in a direct observed value. Only a bounded function has to be recovered. At a large negative y the rejected rank on a maximizing cut costs at least a fixed positive multiple of \(-y\) per unit, up to the first-prime thickness error. This forces its transported cut near the full mass-width cut. Lower semicontinuity there forces \(B(-s)\to0\). This is sufficient for a terminating scalar tail search.

The central second difference of K is a tent plus the second difference of B. The variation of B is at most \(2A\), so the latter has absolute integral at most \(4A\). Its left tail through \(-D\) costs at most \(2B(1-D)\). The second difference of the observed interval call has the analogous bound with the additional term \(2(1+4A)L/D\), since the high-rate columns of absolute rate exceeding \(D/2\) have weight at most \(2L/D\). Here \(L>a(T)+a(S)\) comes from taking negative and positive projected minors separately.

For the convention \(\widehat R(\xi)=\int e^{-i\xi y}R(y)\,dy\), the translate \(R(y+\lambda)\) gives the multiplier \(e^{i\xi\lambda}\). Hence the two second differences give the characteristic sums of the projected rates at all frequencies with nonzero scalar transform. The first moment bound makes these characteristic sums L-Lipschitz. We can move a finite list of frequencies by a sufficiently small amount, individually. This is why a dense set of nonzeros suffices even in the presence of exact zeros.

## Why the scalar Fourier transform cannot vanish on an arc

A qualitative appeal to uniqueness of analytic continuation would leave the arithmetic issue of finding a nonzero and a positive lower bound in a very small prescribed interval. The direct proof uses the finite geometric series and a polynomial on the circle.

Reverse the scalar difference into the positive half-line. The test \(e^{-cu}\) is strictly positive against it at \(c=1/(2(A+1))\) in the sense that the resulting integral exceeds one half. This follows by moving the second difference onto the exponential and applying the positive-part bound on K. Approximate this half-line function by a polynomial P with coefficients the integrals over successive mesh bins. Its absolute coefficient sum is bounded, its value at \(r=e^{-ch'}\) exceeds one third in modulus, and its values on the arc \(e^{-i h'\xi}\) approximate the Fourier observations on the target frequency interval. That arc shrinks with \(h'\), so an argument using an arbitrary fixed number of angular samples directly on it can fail.

Precompose P with \((r+z)/(1+rz)\). The corresponding arc in z now contains a fixed arc because the half-angle tangent is multiplied by \((1-r)/(1+r)\). For a smaller fixed arc use the analytic polynomial H with real part equal to the Fejér kernel minus one. Its constant term is zero and its real part is at most minus one half outside that arc for large order. A sufficiently small positive multiple added to one gives W of modulus less than one outside the arc and at most two everywhere. The circular mean of \(QW^l\) is \(Q(0)\), directly by geometric expansion. Choose l to make the outside contribution less than one twelfth, then choose the mesh and tail precision much smaller than \(2^{-l}\). Some Fourier sample strictly inside the desired interval must have a known positive modulus. The tail estimates and a finite grid produce such a rational sample. This calculation avoids an infinite factorization of analytic functions and gives the correct order of all finite parameters.

Finally extend \(B(x-t)\) periodically with linear endpieces, and approximate it by a Fejér polynomial on that interval. The uniform bound on the polynomial stays A. Hence columns outside the primary interval cost at most the first moment divided by the interval scale times a fixed constant. Replacing each frequency with its nearby nonzero test costs at most \(L\eta\) times the coefficient sum. The resulting formula b08:wfinal uses a finite linear combination of scalar and interval observations. No limiting measure on the column rates is requested.

## What this supplies

The tests determine the ordinary numerical calls on the original interval, including the long local lattice prices. They require simultaneous calls at the same physical band for multiple signed widths and on the specified lattice graph. For the opposite convention transport by annihilators and include the endpoint rank and price terms. The argument does not convert a degree on a nonrecovering literal image into its raw finite determinant, and it does not claim tilt recovery for a general product whose packets cannot be interpreted on the given diagram.

