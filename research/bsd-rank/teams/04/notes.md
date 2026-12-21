# Working notes on growth from good coefficients

## The target and the change of variables

With \(D=6|\Delta|\), the good coefficients \(a_n\) vanish when
\((n,D)>1\). The quantity to control is the Taylor series
\[
B(4+z)=\sum_n a_n n^{-4-z}.
\]
Its absolutely convergent definition gives the coefficients at \(4\).
The requested arithmetic assertion compares the particular truncated
logarithm sums \(b_{k,b}\) to \(2^{4(r+4)^2}D^{3r-5}r^{-k}+2^{-b}\).
The radius \(8\) alone suffices for the central rank tests.

The original Mellin formula suggests two separate problems.

1. On the small disk one must identify an expression with the specified
   coefficient calculation at \(4\).
2. On the large disk one must bound an expression whose coefficients
   are close enough to those at \(4\).

Trying to bound the Dirichlet series directly on the large disk loses
all cancellation. In particular, even absolute values with the Hasse
bound tell us little at \(s=1\). A discrete version of a Cauchy integral
would require a separate uniform bound on aliasing from later
coefficients. I replaced the disk by
\(\mathbb R[z]/(z^{k+1})\) with the norm
\(\sum |u_i|\rho^i\). The inequality
\(|u_k|\le\rho^{-k}\|u\|_\rho\) then costs nothing, and the product
inequality is just truncation of a nonnegative convolution.

## Why the finite beta polynomial is useful

First attempt. Use Euler's product for \(1/\Gamma(s)\) and multiply the
split integral by it. The naive bound
\[
\|m^{-s}\|_r\prod_{i\le m}(1+\|s\|_r/i)
\]
can grow as a power of \(m\). This loses the cancellation between
the logarithm of \(m\) and the harmonic sum. Combining each factor with
its own exponential gives
\[
(1+X)e^{-X}=1+\sum_{\nu\ge2}
 (-1)^{\nu-1}(\nu-1)X^\nu/\nu!.
\]
For \(x=\|X\|\le1\), the norm is at most \(1+x^2\). For \(x\ge1\),
the bound \(2+(x-1)e^x\le xe^x\le e^{x^2}\) works. Use the simpler
bound \(e^{2R}\) for \(i=1\), leaving
\(\sum_{i\ge2}i^{-2}\le3/4\). This reserves enough of the original
constant for the dyadic estimates below.

It is unnecessary to establish convergence of the inverse product.
For each \(m\) separately it inverts an explicit finite polynomial
kernel. For \(s=4+z\), \(z^{k+1}=0\), expand
\[
 \int_0^{m/n}(1-nt/m)^m t^{s-1}\,dt
 =(m/n)^s\sum_{i=0}^m\frac{(-1)^i\binom mi}{s+i}.
\]
The integral on the left is evaluated by the finite primitive
\(P_n\) in the article. Its lower endpoint is bounded using
\((1+n\eta/m)^m\le e^{n\eta}\) for a rational cutoff \(\eta\).
The sum on the right is \(m!/\prod_{i=0}^m(s+i)\).
Its denominators are units in every truncated ring under consideration,
and multiplying by \(s m^{-s}\prod_{i=1}^m(1+s/i)\) gives \(n^{-s}\)
exactly. There is no division by a possibly tiny value of a named
analytic function.

Only after making that calculation do we approximate the kernel by
\(e^{-nt}\) on the compact interval \([1/T,T]\). In norm at \(1/2\)
the small-\(t\) tail of the finite sum costs \(32/\sqrt T\), the
large-\(t\) tail costs \(480/\sqrt T\), and the middle interval costs
\(X^5T^7/m\) when \(n\le X\). The order of choice matters. Fix \(T\)
from the desired precision, then \(X\), then \(m\), then the lower
cutoff \(\eta\) at the requested rational comparison precision. No
cutoff in these estimates depends on future choices.

## Two variants of the Fricke argument

One direct route uses the full series and the parameter \(c\) in
\([1/\sqrt N,8/\sqrt N]\). The split integral has norm at most
\(4(R-1)!N^{R/2}\) for \(R=r+4\), since the weight on \(t\ge1\) is
at most \(2t^{R-1}\). The scale factor costs
\(\|c^s\|_r\le8^R N^{(r-4)/2}\). Multiplying the local factors at the
excluded primes costs at most \(D^{2r-5}\) by
\[
 1+p^{r-3}+p^{2r-7}\le p^{2r-5}.
\]
Together with the reciprocal product estimate this fits the original
\(M_r\). The small-radius approximation requires controlling the end of
the Dirichlet convolution. If the complete sum ends at \(X\), the product
agrees through \(X\) and the coefficients beyond it are at most
\(D n^2\), by \(\sum|q_d|/d^2\le D\). Their total norm at \(1/2\)
is at most \(2D/\sqrt X\).

I chose a second route for the proof because it isolates a weaker
inequality involving only \(a_n\). Start with the depleted sum at
scale one,
\[
 f(1/t)=\sum a_n e^{-n/t}=\sum_d q_d F(d/(ct)).
\]
Here \(F(u)=\sum A_n e^{-cnu}\). Inverting at \(u=ct/d\) contributes
\(u^2\le64t^2/d^2\) and first exponential
\(e^{-c^2t/d}\le e^{-t/D^3}\). The scale \(D^3\) comes from \(d\le D^2\)
and \(c^2\ge1/D\). The sum of the weighted local coefficients is only
\(D\), which is why the correct discriminant exponent survives.

The trivial bound \(|a_n|\le n^2\) gives \(|f(1/t)|\ll t^3\).
Integrating \(t^{r-5}t^3\) up to \(D^3\) gives a loss of \(D^2\).
This failure prompted the small improvement
\[
 |a_n|\le n^{4/3}.
\]
The good-prime recurrence proves it since
\(p^{-1/3}+p^{-5/3}\le1\) for \(p\ge5\). Thus
\(|f_X(1/t)|\le17t^{7/3}\), and
\(\int_1^{D^3} t^{r-5}17t^{7/3}\,dt\le17D^{3r-5}\).
The same saving removes every auxiliary power of \(D\) from the
interpolation order.

## Reducing the sample count

In a first version I used a grid spacing of order \(2^{-h}/Y^3\)
on \(1-1/Y\le q\le1-1/(3Y)\), with
\(Y=D^3 2^j\) and \(h=\lfloor j^2/8\rfloor\). The derivative is
bounded by \(512Y^4\). A first-order estimate therefore gave a large
but primitive recursive list of \(2Y^2 2^h+1\) samples.

The replacement uses just eight subintervals. For \(m\) nodes
\(x_i\) on one of them the interpolation error for \(x^n\) is
\[
 \prod_i(x-x_i)\sum_{a_0+\cdots+a_m=n-m}
      x^{a_0} x_1^{a_1}\cdots x_m^{a_m}.
\]
This is a polynomial identity. It follows by interpolation of the
formal geometric series and clearing the \(m+1\) denominators.
Bounding the sum by the binomial expansion at
\(1-1/(3Y)+1/(6Y)\), and the product of differences by
\((12Y)^{-m}\), costs \(2^{-m}e^{-n/(6Y)}\). With
\(m=h+j+2\), summing against the coefficient bound gives at most
\(2^9 D Y^2 2^{-h}\). This is the point of the power \(4/3\).
The ratio \(Y^{7/3}/(D Y^2)\) is \(2^{j/3}\), independent of \(D\).

Equally spaced interpolation can amplify errors. With \(l=m-1\)
interval steps the sum of absolute weights is bounded by
\(2^l l^l/l!\le2^{3l}\). Strengthen the sample precision to
\(g=h+3l\). The original exponential decay can afford this because
\(2^{j-1}\ge g-15\), with equality at \(j=4\). Hence the surviving
loss is a fixed constant. The polynomial length at the nodes is
\(6Y(g+j+2)\), obtained by splitting the geometric decay in half.
This leaves \(8l+1\) rational evaluations, including both outer
endpoints.

One more issue arose in applying the test to the cutoff \(X\) of
the beta argument. On a piece of scale \(Y\) it only gives
\[
 |f_X(1/t)|\le2^{32}D Y^2 2^{-h}+1/B.
\]
Putting this whole inequality into the norm at \(r\) could amplify
\(1/B\) by \(T^{r-4}\). Instead clip on each compact piece at
the first term. The change is at most \(1/B\) in the norm at
\(1/2\) after integration. Only the clipped expression enters
the norm at \(r\), where completing the square in
\(j(r-2)-j^2/8\) pays for the sum over scales.

## A simpler assertion for rank

At a fixed radius one need not ask for decay at every power.
For \(r=8\), the inverted Mellin weight has large norm \(t^3\).
It suffices to have \(|f(1/t)|\ll D^{22}t^{-5}\), since the
integral of \(t^{-2}\) beyond \(D^3\) is \(D^{-3}\).
Writing \(q_v=1-1/v\), the distance between consecutive arguments
is of order \(1/v^2\). Eight consecutive nodes give remainder
bounded by \(2^{10}32^8 v^{-5}\) from the coarse \(n^2\) bound.
The tail past \(16v\,\ell(v)\) has the same power of decay.
This leads to the single integer inequality in
Theorem b04:abel. It uses all integers through a specified bound
for a finite request. The earlier sparse test needs far fewer
arguments and works simultaneously at every radius.

## A local obstruction at an explicit finite row

The simplest artificial traces have \(a_p=0\) for every retained prime.
They obey even the Hasse inequalities. Only square coefficients remain,
with signs given by the parity of the total prime multiplicity.
Multiplying the corresponding series by the incomplete zeta series
at \(2s-1\) leaves the incomplete zeta series at \(4s-2\).

The apparent pole at \(s=3/4\) suggests a contradiction. A mere appeal
to analytic continuation would repeat the obstacle in the main
problem. Instead use the alternating eta series and cross-multiply
the two factors \(1-2^{1-w}\) with \(w=2s-1,4s-2\).
Paired eta terms have uniform integrated derivative bounds at
radius \(10/3\). Truncate the Taylor polynomial of the artificial
series after \(K\) coefficients. The two sides then agree through
degree \(K-1\), and the remaining difference at \(s=3/4\) is
at most \(630 M D(39/40)^K\) under the first \(K\) growth tests
at one common precision. At that point one side vanishes, and the
other has absolute value at least \(1/(6D)\). Choosing
\(K=40\ell(2^{14} M D^2)\) already contradicts the finite tests.
This example is synthetic. The missing ingredient is a global
arithmetic constraint on the point counts.

## Uniformity and limits of the argument

The finite Fricke test allows the data to change with the requested
scale. This suffices for each growth inequality. With a fixed bounded
candidate list and a specified scale name per candidate one gets
more. A violation of a full rational Fricke identity has a finite
strict discrepancy record. If every candidate failed, elementary
\(\Sigma_1\) induction would assemble one record per entry. One
large enough test would rule them all out. This reasoning uses
uniform numerical names, and does not select arbitrary real data
from an unbounded family.

The completed Mellin identity at four uses full Fricke data. Its
proof needs the joint order of truncation. First choose the compact
interval, then truncate the Fourier series uniformly on that
interval, then take rational quadrature. For the finite sum, rescale
each integral by its Fourier index only after allowing the lower
cutoff to depend on the largest index. The endpoint bounds permit
that final refinement.

The analytic implications here leave the uniform source of
Fricke data, the dyadic inequalities, or the Abel inequalities open.
Even a complete proof of one of the growth premises would still
leave the two rank implications to establish.

## How little radial information suffices at the center

The original row \(K_t=\ell(M_8)+t+4\) spends one Taylor degree per
precision bit. For a convergence radius only slightly larger than the
distance three from \(4\) to \(1\), this is too few terms. This is
why small radii alone do not justify the original certificate threshold.
The following variation deliberately changes the test.

Take a supplied integer \(d\ge1\). A bound \(Cv^{1-1/d}\) for the
Abel polynomial at \(q_v=1-1/v\), cut at \(8v\ell(v)\), gives an
integrable weight at \(\rho=3+1/(2d)\). After inversion, the exponent
is \(-1-1/(2d)\). Four-node interpolation suffices because its
remainder already decays as \(1/v\). At the center use the small
comparison radius \(1/(4d)\). The quotient of the two relevant
radii is then
\[
 \frac{3+1/(4d)}{\rho}=1-\frac1{12d+2}.
\]
Each \(12d+2\) Taylor degrees now buy at least one precision bit.
The factor \((4d)^j\) explains the order-dependent term in the new
cutoff. The maximum with \(J\) in that term ensures one common
polynomial for all orders below \(J\).

To detect at least one coefficient I used the Möbius calculation of
Proposition b03:first with its quotient length equal to \(J\) itself.
For \(\beta=3/\rho\), multiplication by \((w-\beta)/(1-\beta w)\)
is a contraction in the finite coefficient Euclidean norm. At
\(w=\beta\) the possible degree-\(J\) defect gives an error
\(\beta^J/(1-\beta)\) per unit of absolute input norm. There are
no degrees past the quotient to handle. The central terms below
\(J\) give a contribution at most \(3^J2^{-t_0}\) if all the tests
fail. These two errors contradict the constant term at four. The
argument calibrates the longer test directly. Equivalence with the
old one uses the old growth hypothesis as well.

I subsequently found that cancellation between different arguments
can be used. Suppose the signed initial sums of the same Abel
polynomials are \(O(CV^{2-1/d})\). For \(t=v+x\), \(0\le x\le1\),
the point \(e^{-1/t}\) is displaced from \(q_v\) by
\[
  (x+1/2)(q_{v+1}-q_v)+O(v^{-3}).
\]
The correction \(1/2\) is important. Interpolating without it
would leave a first-order error of size \(v^{4/3}\) by the crude
coefficient bound, too large to integrate. With the correction the
error is at most \(2^{19}v^{1/3}\), and the interpolant has average
exactly the value at \(q_{v+1}\). Replacing the slowly varying Mellin
weight by its right endpoint incurs a summable error by subtraction
of signed initial sums. A final summation by parts now uses the
hypothesis directly. This proves Proposition b04:signed.

## A direct integer condition

For \(R_h(n)\) the \(h\)-fold repeated partial sum of \(a_n\), the
identity
\[
 f(q)=(1-q)^h\sum_{n\ge1}R_h(n)q^n
\]
suggests a way of dispensing with rational evaluation in the input.
If \(R_h(n)\ll D^{3r-2}n^r\), the right side at \(q=e^{-1/t}\)
has a bound of order \(D^{3r-2} t^{r+1-h}\). To make the large
Mellin weight \(t^{r-5}\) leave \(t^{-2}\), choose \(h=2r-2\).
To show that this kind of integer hypothesis is itself implied by
the original real Fricke data required an extra argument.

The first obstacle was evaluating the transformation away from the
positive axis. A direct coefficient norm for
\(\exp(-a/(1-z))\) grows as the radius approaches one. Its dependence
on \(a\) precludes summing over Fourier indices. The repair comes
from the matrix \(V\) of multiplication by \((1-z)^{-1}\) on the
finite polynomial quotient. Each row computes a prefix sum, so
\(2\langle Vy,y\rangle=\|y\|^2+(\sum y_i)^2\).
Along \(y(a)=\exp(-aV)1\), the derivative of
\(e^a\|y(a)\|^2\) is nonpositive. Thus every coefficient has
the bound \(e^{-a/2}\) independently of the quotient length.
Now one can expand both sides of Fricke at a rational center \(W\),
in the variable \(z=1-u/W\), as far as needed to cover a specified
complex \(u\) with \(\operatorname{Re}u>0\). First prove coefficient
equality by arbitrarily small real dyadic inputs. Afterwards use the
geometric estimate on the evaluation tail. The crude exponential
majorant for powers of \(V\) is harmless after the Fourier cutoff
has already been chosen.

The second obstacle was coefficient extraction. The two arcs
\(U(t)=(1+it)/(1-it)\) and \(-U(t)\) admit the exact compact
weight \(dt/(1+t^2)\). All nonzero integer powers have zero joined
integral by a two-endpoint calculation. This avoids a root-of-unity
construction and also avoids aliasing. At \(q=e^{-w}\),
\(\operatorname{Re} w=1/n\), complex inversion gives
\[
 |f(q)|\le 2r!D^{3r-2}n^r |w|^{2r-2}.
\]
Indeed the factor \(d^{r-2}\) from a local term has weighted sum at
most \(D^{2r-1}\), and \(c^{2-2r}\le D^{r-1}\). The two arcs can be
chosen with \(|w|\le8|1-q|\), giving exactly the power needed to
extract \(R_{2r-2}(n)\). All steps hold at finite cutoff with a
geometric or inverse-power error. For the original rank tests this
gives the integer bound for \(R_{14}\).

## Reducing the integer weight to a triangle

For the longer central test a weaker moment suffices. The natural
candidate is \(R_2(n)=\sum_{m\le n}(n+1-m)a_m\).
The previous argument with an absolute sum of the full coefficients
would fail at \(r=2\). It would need to sum the constant sequence.
There are two repairs.

First the integer good traces give \(|a_m|\le m\) without Hasse.
At \(|a_p|\le p-1\) the recurrence has exactly enough slack.
At the two remaining values \(\pm p\), correcting the sign at
each power gives the recurrence \(b_{j+1}=p(b_j-b_{j-1})\)
and the invariant \(b_j\ge2b_{j-1}\). For the omitted primes use
finite local sums at exponent two, each at most \(8/3\).
This yields \(|F(z)|\le D^2(c\operatorname{Re}z)^{-2}\).
After inversion the bound for \(f(q)/(1-q)^2\) is \(64D^6 n^2\).
It has no saving at all over quadratic growth yet.

Second use orthogonality on the same rational arcs. The mean square
of \(f(q)\) is at most \(16n^3\). On the arc of angular width
\(\delta\) at \(q\) closest to \(1\), use the transformed bound.
On the rest use Cauchy–Schwarz and the integral bound of order
\(\delta^{-3}\) for \(|1-q|^{-4}\). The two costs are
\(O(D^6 n^2\delta)\) and \(O(n^{3/2}\delta^{-3/2})\). The choice
\(\delta=1/\lfloor n^{1/5}\rfloor\) gives
\[
 |R_2(n)|^5\le 2^{50}D^{30}n^9 .
\]
Two finite differences now give the sublinear Abel criterion with
\(d=5\) and \(C=2^{12}D^6\). This route has the simplest input
of the longer-test variants. Its proof from Fricke does not supply
an independent arithmetic proof of the triangular inequality for
all curves.
