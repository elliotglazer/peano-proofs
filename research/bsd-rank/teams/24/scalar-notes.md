# Working notes on the scalar volume step

The sources for this calculation are Ht (`releases/v1.26.0/height.tex`) and Er (`releases/v1.28.0/erh-isigma1.tex`). The argument is in `teams/24/scalar.tex`. These notes include an independent way to obtain the prime weights using the preparatory results in Er.

## Starting at the output

The lines needed by the order comparison come from disjoint binary subtrees. At each order level a flag step has dimension zero or one. A present input maps to the same unit in the quotient as the other input. If both are present their difference spans the earlier line. A triangular coefficient of one in the quotient is a much smaller requirement than simultaneous realization of determinant functions on higher dimensional blocks.

Give two current lifts squared lengths \(a,b\). Orthogonality to the difference and projection to the unit impose \(r+s=1\) and \(ra=sb\), hence \(r=b/(a+b)\). The squared length in the quotient is \(ab/(a+b)\). The product of the two output squared lengths is unchanged. Homogeneity lets me scale the two subtrees independently before their union. Subtracting the \(R\)-weighted logarithms of lengths before and after gives

\[
 (x+y)\log(a+b)-y\log a-x\log b,\qquad
 x=R(f_1)-R(f_1\wedge f_2),\quad y=R(f_2)-R(f_1\wedge f_2).
\]

When only the first input occurs, increasing \(b\) relative to \(a\) is favorable. This checks the direction of the minimizing ratio \(a:b=y:x\). A single positive regularization of both coordinates loses at most twice its size, even for a zero input. Replacing the exclusive masses by the two total subtree masses gives \(\frac12 R_*\log k\) after telescoping the entropy and including the factor one half from log norms. An entirely redundant ordering has zero limiting cost.

A direct use of an orthogonal matrix on the packet side would control ratios in the wrong metric. Put the lifts in the rows of \(A\), let \(M=A^{-1}\), and use the integral matrix with rows \(a_i M_i\). Choose \(a_i\) just above \(D\exp(B_i/e)/\sqrt{p_i}\), where \(p_i\) is the starting squared length, and take them divisible by a common denominator. The graph metric is on columns. Its diagonal upper bound gives the lower bounds needed on the logarithms of the dual row distances. At each order level the old determinant picks up precisely the \(a_i\) of the present inputs. In the determinant of new in old coordinates these exponents are negative. This cancels \(\log D\) and leaves \(-B_iR_i/e\) for each \(i\). No approximation of an arbitrary prescribed metric via added empty packets is necessary.

## Finite precision

Two tempting cancellation steps would fail at a fixed precision.

* In \(\mathbf F_2[T,Z]/(T^x)\) multiplication by \(T\) has nonzero kernel on the layer \(Z=0\) despite being injective before dividing by \(T^x\). For two targets of equal length, charge the cokernel to bound this kernel in the upper bound for the image.
* After requiring vanishing on a layer with multiplier \(T\), the input \(T^{x-1}\) is allowed. It need not be divisible by the equation of the layer. Exact factorization of all earlier layers is too strong.

The repair is a loss of precision equal to the sum of the losses already seen. For one input let \(P_j\) be the product of earlier slot powers and \(w\) the sum. Write the input as \(P_j z_0+T_{x-w}z_1\). On the next layer the first term gives an ideal of valuation \(a\), its own multiplier valuation plus the contacts with prior slots counted with multiplicity. Reducing to \(x-w\) kills the error. Since \(x-w>a\), the kernel of this reduction lies in the ideal already obtained. The full increment is \(x-a\). Vanishing of the new output gives the next representation with loss \(w+a\). Every unordered pair is counted once. This gives the exact scalar length and a conductor bound for the image.

For containment of the earlier taps in the diagonal image it matters that the conductor bound be applied before multiplying by the depth bracket. This gives the gap \(c(Q_h)+r(Q_h)\nu_v(D)\) independent of the actual tap depth. After the common multiplier \(P\), every deep component still has this factor. Clearing the rational adapted basis by \(D\) adds \(r_*\nu_v(D)\) on the layers and subtracts exactly that much on the diagonal image. The remaining determinant valuation has the positive sign in the image upper bound and the negative sign in the common capacity lower bound.

For the third factor of the meet take \(d=2pU\log p\). Then \(p^sd/\log p\) is rational for every aligned slot. The ceiling is numerical. Multiply the finitely many relations obtained by expanding powers of \(p\) modulo the slot equations. The resulting extension digit count depends on the depth gaps and the fixed list of slots. It is independent of both the large containing energy and the prefix index.

The calculation uses layer division witnesses and the length rule for the image of the actual jet probe. The polynomial example used in the checks omits the discount by Frobenius and the literal pull from the common frame. These local rules are additional inputs.

## Why every high band is usable for a scalar

On a piece \([l,b]\) the complete subband condition is \(p\in[\rho s/b,s/l]\). Subdivide this on the prime axis into ratios close to one and apply the harmonic estimate with the lower endpoint multiplier. The weighted sum of allowed pole orders times \(\log p\) is at least \(s(\Delta_h-\eta/2)\). A box of integral basis coefficients just exceeding the index of the corresponding ideal gives a short scalar after division by the common denominator. The order-zero case uses the unit ideal.

This uniformity in \(s\) permits a single contiguous cover of \([P^2,P^3)\) at a completely split prime \(P\). There is no period selection across subsequences of good bands. Restore a missing literal tap by adding an independent tile of size \(P\) in every integral coordinate. Subtraction, the cost of its conjugate windows and decoupling reduce the shortfall to at most \(K_G/P\).

A prime in several denominator lists is charged only once. At it, scale **all** tops by \(z_p=m\log p/(p u_-)\), use the markers and the difference taps for every pole and then apply the recession bound once. The whole negative contribution is at most \(O_G((1+\log P)^2/P)\), even with the integer harmonic bound. The \(K_G\) here can be very large. Choosing \(P\) before fixing the packet would have required an unjustified uniform bound.

## Final comparison and open inputs

Fix the integral matrix first. Choose the depth gaps, then the fixed reserve extension length and then the lower threshold on \(G\). A single numerical packet at sufficiently high accuracy suffices if its costs can be evaluated on the enlarged common list. At fixed \(G\) all old prime ranges are bounded, regardless of how far the old bands lie. The partial-prior loss has a factor \(G^{-190}\log p/p\) at these primes. Counting by marker types bounds the total by \(G^{-189}\) times a polynomial in \(\log G\), with no assumption about their largest frequency. The class estimate at exponent two gives a second total error bounded by a polynomial in \(\log G\) divided by \(G\).

The reserve test and the pure increment use one matrix. The intermediate common probe need only be found in each individual positive comparison before taking the mean. Both its capacity bound and the reserve shortfall use the same fixed whole extension. After adding the three brackets the mean prefix cost, the old lengths and the residual widths cancel on the same finite packet. Taking unrelated values for different tests would break this cancellation.

Three substantive earlier tasks remain. One needs common finite realizations of the local jet operations, a packet with the indicated RMS and calibration comparisons, and the positive and zero cost rules including the product inequality on one substituted test per prefix. The numerical error-budget implication checks the final cancellation independently of how these tests are produced. It cannot produce them. Conservation is applied only to a numerical consequence once the premises have been proved in the weak theory.

## Independent prime calculation

The assembled article uses the common prime estimate (`working/artin-primes.tex`), whose \(x^{-1/12}\) saving gives the needed inverse square logarithm directly. The following is the earlier independent calculation, retained since it uses only Er's preliminary analytic estimates. It also yields split primes outside any finite list by using the identity class and dyadic intervals. The symbols in this calculation follow the article, with theory \(\mathsf{WKL}_0+\mathsf B\Sigma^0_2\).

For unramified \(p\) write
\(a_\sigma(p)=\sum_{v\mid p,\ \phi_v=\sigma}n_v\)
with arithmetic Frobenius \(\phi_v\). In \(\mathsf{WKL}_0+\mathsf B\Sigma^0_2\),
given \(E\) and any integer \(A\ge1\), one can take
a single constant \(K_{E,A}\) such that
\[
 \left|\sum_{x\le p\le y} a_\sigma(p)
                   \frac{\log p}{p}
                  -\frac1e\log\frac yx\right|
        \le \frac{K_{E,A}}{(1+\log x)^A}
         \qquad(2\le x\le y\le2x)
\]
for all \(\sigma\), with either endpoint convention.
Here the sum uses only unramified primes.

**Proof.**
We give the details because the number of old bands will
grow. The fixed tolerance version of Er,
Corollary `c:intervals`, alone would leave a
uniformity question. We use the analytic preparations
of Er, not its assertion about zeros on the critical line.

Let \(C\) be the conjugacy class of \(\sigma\). Transitivity
on places over \(p\), equality of their weights, and
conjugation of Frobenius give
\(a_\sigma(p)=\mathbf 1_C(\sigma_p)/|C|\), where
\(\sigma_p\) is any Frobenius above \(p\). This is exactly
the weight \(F_C\) of Er, `p:finiteformula`,
for the base \(\mathbb Q\) and normal field \(E\).
Use the common deletion set \(S\) there.

First we derive the weak zero-free region needed for
a moving cutoff. With \(Z=-\zeta_E'/\zeta_E\) use
Er, equation `e:lc-local`, on the disk at
\(2+iv\). For \(1<s\le 3/2\) real we have
\[
 \Re Z(s+iv)\le \Re\frac1{s-1+iv}+312U_v
                -\sum_{|\rho-(2+iv)|<r_v}
                             \Re\frac1{s+iv-\rho}.
\]
Here \(2<r_v<17/8\), \(U_v\) is the increasing function
of \(|v|\) in that calculation, and
\(U_v\ll_E 1+\log(2+|v|)\). Zeros of
\((s-1)\zeta_E(s)\) are counted with multiplicity.
The estimate in Er precedes the grid assumption.
Every term being subtracted is nonnegative by Euler
nonvanishing. For any strip zero \(\beta+i\gamma\)
with \(|\gamma|\ge1\), the middle sum for \(v=\gamma\)
includes this zero. The Euler logarithmic derivative
at \(s>1\) gives
\[
   0\le3Z(s)+4\Re Z(s+i\gamma)+\Re Z(s+2i\gamma)
\]
by \(3+4\cos u+\cos(2u)=2(1+\cos u)^2\).
The two displaced pole terms, with their coefficients,
are bounded in sum by \(5\).
Thus for \(s=1+\eta\) with \(0<\eta\le1/2\),
\[
        \frac4{\eta+1-\beta}
          \le\frac3\eta+B,\qquad B=5+2496 U_{2\gamma}.
\]
Take \(\eta=1/(4B)\). Then \(1-\beta\ge\eta/10\).
For \(|\gamma|\le1\) take the bounded zero list of
Er, Lemma `l:zeros`, on a disk about two
containing this part of the closed strip. There is
a positive rational distance on this finite list
from the line \(\Re s=1\), by boundary nonvanishing
in Er, `p:continuation`. Consequently a
rational \(\kappa_E>0\) works for every strip zero in
\[
          1-\beta\ge\frac{\kappa_E}{1+\log(2+|\gamma|)} .
\]
This argument uses one list at low height and pointwise
bounds at the other heights. No infinite enumeration of
zeros or simultaneous choice of radii is involved.

Put \(t=\log x\), \(b=\log(y/x)\), \(T=1+t\),
\(\delta=T^{-A}\), \(H=T^{2A+1}\). Take the function \(P\)
on \([0,1]\) obtained by integrating \(c u^{10}(1-u)^{10}\)
from zero with \(c\) normalizing the total integral
to one. Extend by zero and one on the two sides.
The compact \(C^{10}\) functions
\[
 \begin{split}
 W_-(u)&=P(u/\delta)P((b-u)/\delta),\\
 W_+(u)&=P(1+u/\delta)P(1+(b-u)/\delta)
 \end{split}
\]
bracket the indicator of the specified interval
between \(0,b\), including the case \(b=0\). They have
support in \([-2,2]\), integrals within \(2\delta\)
of \(b\), and tenth derivatives \(O(\delta^{-10})\).
Their pieces are given by a fixed number of
endpoint tests and polynomial operations.

Apply Er, `p:finiteformula`, to each of these
weights. We specify the dependence on the weight.
The compact estimate in that proof uses
\(M=2^{11}L V\exp L\) where \(L\) bounds the
support radius and \(V\) bounds the function and its
tenth derivative. Thus \(M\ll T^{10A}\). The two
remainders are together
\(O_E(M(\exp(-3t/4)+H^{-8}))\). The finite zero sum
has modulus at most
\[
       26C_0 M
            \exp\left(-\frac{\kappa_E t}{1+\log(2+H)}\right)
\]
by the residue bound `e:reszero` and the
weighted count in the same proof. The constants
\(C_0\) and the contour bounds there are taken for
all classes before the choice of weight. In
particular all these errors are \(O_{E,A}(T^{-A})\).
Indeed \(1+\log(2+H)\ll (A+1)\sqrt T\) and, for
\(t\ge1\), \(t\ge T/2\). Use the term of degree
\(22A+2\) of the exponential series for a positive
multiple of \(\sqrt T\). The remaining bounded
range has an elementary common bound.

On the support of either weight a prime power
of exponent \(\nu\ge2\) has \(p\le \exp((t+2)/2)\),
\(\nu\le 2(t+2)\), and \(p^{-\nu}\le\exp(2-t)\).
Their total error is \(O(T^2\exp(-t/2))\) by direct
counting. The finitely many deleted unramified
primes contribute \(O_S(T\exp(-t))\). Removing
these errors, the bracket and the two integral
bounds prove the asserted estimate.
