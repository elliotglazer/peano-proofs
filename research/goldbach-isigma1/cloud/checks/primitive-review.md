# Independent mathematical check of the primitive wave

17 December 2026. Scope is the revision
[04-edited](../../grid/drafts/04-edited.tex), SHA-256
`7f5e64027ece722707a0ebc72c9277ad1605c1450ef478fa9f3295ff60433f66`,
in particular lines 878–1257. The line numbers below are local to
that file. In [assembly 02](../../drafts/assembled-02/goldbach-isigma1.tex)
these are sections 3–6, starting at assembly line 279.
The direct consumer is [04-large](../drafts/04-large.tex), whose
application ledger is [TG-C01–11](author.md).
The review checks the proof from the stated numerical exclusion
through the analytic estimate, including dependence on the conductor,
and the hypotheses of the intermediate arguments. It does not
claim a proof of the separate exclusion sentence.
No formal checking of arbitrary arithmetic proofs is involved.

## TG-CR01. Names, finite comparisons, zero tuples

Lines 12–284. A sign decision is sometimes needed for a named real,
for example to tell whether an ordinate lies exactly on a chosen
line. A simultaneous table of these answers at all heights could
be much stronger than the base theory. On a prescribed finite list
the maximization of the number of witnessed strict tests is valid.
If no greatest size existed, the assertion that at least $j$
distinct tests have certified successes, with one finite witness
trace, could be advanced through the length plus one by
$\Sigma^0_1$ induction. This bounds all successful tests even
with set parameters. Equality of names uses two failed strict
tests. Thus one may evaluate any required finite comparison
matrix, including coincidences between two already given lists.

For product feasibility of closed box tests, the nonemptiness
of every level of one finite-dimensional binary subdivision tree
is a $\Pi^0_1$ test. One supplies a bound on each level by its
dimension and stage, and prunes using only witnesses enumerated
up to that stage. A branch gives a point by coordinate Cauchy
moduli and a point gives nodes at every depth. The product of
the first $i$ tests has the same arithmetical depth condition.
Append one feasible point after obtaining a witness to the
preceding product from weak König's lemma. The induction predicate
is the numerical depth condition. This is what licenses simultaneous
zeros of the given family of successful disks.

In the contour argument (173–239), for each tolerance it suffices
to choose **one** sufficiently fine mesh. Compare both sliced
integrals with the same sum over cells contained in the region,
using the oscillation bound off the boundary cells. For example a
coordinate-monotone arc can meet only $O(1+(\Delta x+\Delta y)/h)$
mesh cells of side $h$. Trace its crossings of horizontal and vertical
grid lines and include at most four neighbors of each hit. A segment
on a grid line has both adjacent rows counted. The resulting area
bound tends to zero after summing over a prescribed finite list of
arcs. The two contour values are named separately on their interval
parametrizations. Their equality follows at arbitrary tolerance
without a table of exact signs at all mesh levels. This is my
reading of the finite-list sentence at lines 192–195. I recommended
making this precision convention explicit.

In the identity argument take open disks along the chain. For each
one, vanishing at all rational points in it has the form
$\forall z\in\mathbb Q(i)\,(|z-c|<r\Rightarrow f(z)=0)$.
The antecedent is enumerable and the conclusion closed, so the test
is $\Pi^0_1$ even at a named center. A nonzero analytic function on
the region therefore has a first nonzero Taylor coefficient at every
point. A witness of some nonzero coefficient is enumerable, so the
initial searches can be collected on a given finite tuple by
number induction. Determine the first one by bounded comparisons.
The local shift of the Taylor series after division by a power $k$
has tail bounded by
$M(4\eta)^{-k}\sum_{n>j}2^{-n}=M(4\eta)^{-k}2^{-j}$.
Separate the other centers by a common positive distance. No
choice of an analytic function at each of a variable sequence of
quotients is needed.

For the count on the disk the maximum principle applied to division
by the displayed tuple gives $3^n |F(2)|\le\max |F|$ on radius
$4D$. For arbitrary successful-disk families use this at $D+1$.
Positive lower modulus on the boundary and the normalized integral
test are both enumerable using their grid errors. The success test
never counts all zeros on an unknown disk in order to collect the
first finite list. It gives at least one zero interior to that disk,
and the local logarithmic derivative calculation also supplies
arbitrarily small successful disks around any zero. A missing
additional point could even lie inside an earlier successful disk.
One separates the enlarged tuple afresh and certifies disjoint disks
around every point of it. This confronts the actual maximal number
of successful disks. At a later stage the strict-radius sublist
is available by exact finite comparisons, including possible
boundary zeros.

## TG-CR02. Gamma and completed functions

Lines 285–603. The beta integral on $[0,m]$ with the weight
$(1-u/m)^m$ gives the displayed quotient by $m$ integrations
by parts, each with the corresponding finite exponent. The errors
on $[0,A]$ for $m\ge2A$ follow by summing the log series from
the quadratic term. The estimate by $e^{-u}$ controls the remaining
integral uniformly on a fixed compact box away from $\Re s=0$.
In the Euler reciprocal the finite exponential factor is
$e^{(H_m-\log m)s}$, giving the positive linear correction
$\gamma s$ after dividing $1/\Gamma(s)$ by $s$. Consequently the
constant in the Laurent series of $\Gamma$ is $-\gamma$.
The log tail on $|s|\le A$ after $m>2A$ is bounded by
$2A^2\sum_{j>m}1/j^2\le2A^2/m$.
On the real axis the decreasing-summand comparison gives
$\log x-1/x\le\psi(x)\le\log x$. Moving vertically costs at most
$|y|\sum_{j\ge0}(x+j)^{-2}\le18|y|$ for $x\ge1/4$.
This verifies the bound at the endpoints $x=1/4,5/4$ and the
extra cost of 4 when shifting from $x=-1/4$.

In the critical gamma identity the substitution $x=uy$ leaves
$u^{s-1}$ with no residual power of $y$. On the logarithmic
rectangle the top integral equals the bottom one times
$-e^{2\pi i s}$, and the residue is $-e^{\pi i s}$. Thus
the integral is $\pi/\sin\pi s=\pi/\cosh(\pi t)$.
The rotation in `gr:rotate` can be read on the logarithmic strip
for the entire integrand $\exp((1+s)v-e^v)$.
The imaginary displacement has the sign of $t$ and contributes
$e^{-\theta|t|}$. At the negative end $1+\Re s\ge1/2$
and at the positive end $\cos\theta>0$ on the full shift.
Division by $s$ costs at most one at $|t|\ge1$.

On a period $d$ the Gaussian normalization is
$\widehat f(m/d)/d$. For the odd function $xe^{-\pi Ax^2}$
the extra factor in the transform is $-i m/(dA)$ with the given
negative Fourier kernel. Hence at $A=t/d$ the Gauss sum has
factor $(-i)^a\tau_\chi/\sqrt d$ and the theta weight is
$t^{-1/2-a}$. In the Gauss sum proof the extension count on the
chosen roots-of-unity grid uses the fact that the order of the
$k$th power divides $h/k$. Thus the prescribed exponent admits
exactly $k$ solutions modulo $h$. Reduction to a
divisor of the modulus is onto on units, and a nonunit Fourier
index is killed by an element of the nontrivial kernel character.
The primitive convention at conductor one includes the zero
residue, as required for the constant theta term and at TG-C02.

The finite nonnegative convolution kernel on the rescaled period
has mass one by the elementary finite geometric identity. Uniform
Gaussian and transformed Gaussian tails give names for the
continuous periodic functions. The complement of a fixed
neighborhood of zero has integral contribution bounded by a
constant divided by the kernel length. Thus one obtains the
theta relation without assuming a convergence theorem for
arbitrary Fourier series. Mellin integration on the Euler
half-plane counts a pair of opposite indices, giving the factor
2 in $2Z_\chi$. The subtracted constant when $d=1$ contributes
$2/(s-1)-2/s$. The pole-cleared value is 1 at both endpoints
in this case. The reflected argument is $1-s$ with the conjugate
character. This sign is important at TG-CR04–05.

For the Euler logarithms group by $p^j$ and bound the tails by
the ordinary integer sum past the cutoff. Reserving a positive
part of the decay exponent handles log powers with variable
order, since $(\log n)^j/j!\le n^\epsilon\epsilon^{-j}$.
This gives the negative logarithmic derivative series. For
nonvanishing on the line, at $s=1$ the hypothesized cancellation
of the pole in the full character product would make it entire.
At the Taylor argument zero all terms contributed by a coefficient
$c_n\ge0$ have positive sign. For a fixed finite index cutoff
first keep a finite Taylor segment, then increase this segment
using its shared exponential modulus. The tail bound at the
earlier Taylor center is
$4^jY^{-1/4}3^{\varphi(q)}$. The entire-function Taylor remainder
from radius three about two controls the limit at zero. This would
bound all partial sums of $c_n$, contradicted by the powers of a
prime dividing $q+1$. At $1+it$, $t\ne0$, the factor for the
squared character is regular also when that character is principal.
The power four at a putative zero outweighs the power three of
the lone pole. Reflection excludes zeros of the completed
function in the closed left half-plane.

## TG-CR03. What the numerical hypothesis must do

Lines 604–877. I compared the record with
[the numerical definition in the ERH manuscript, lines 2005–2093](../../../isigma1/erh-isigma1.tex#L2005-L2093),
SHA-256 `f8f6927801819ec9de5a0f25fda1e1634d3356d689fcdc74740567a151627167`.
The field degree there is $h=\varphi(d)$ here. The input components,
degree bound $J\ge k$, powers $L^4$, phase and log remainders,
recentered coefficients and the asymmetric coordinate norms agree.
Use ascending integer coefficients of $\Phi_d$. The paired
integer and rational conventions give valid codes with positive
denominators and a zero terminating remainder.

An arbitrary monic factor of $\Phi_d$ has a subset of the listed
distinct roots. Over the rationals its integral coefficients have
absolute values $\le2^d$, so the proof by enumeration and
Frobenius does not presuppose factorization for unbounded degree by
a stronger theory. For $p\nmid d$ the reduction of $X^d-1$ has
distinct roots, so the reduced trace determinant of its cyclotomic
power basis is a unit. The lattice inclusions then identify the
modulo-$p$ rings. Each reduced primitive root has order $d$,
and the Frobenius orbits have length $\operatorname{ord}_d(p)$,
equal to 1 for $d=1$ by convention. This identifies the Euler
factors outside the conductor.

The integral basis search uses the scaled trace-dual bound and
triangular basis reductions exactly on finite integral lattices.
A nonzero ideal contains a principal ideal of finite index, so the
relevant searches take place in finite quotients. In particular
the product used to invert a prime ideal can be minimized among
maximal ideals over $(x)$, with a length bound from the module
chain. Any such product inside $(x)\subseteq\mathcal P$ has a
factor $\mathcal P$. Deletion in a shortest product gives the
element $y$ with $y/x$ outside the ring of integers. This element
cannot preserve a full lattice, proving the necessary strict
increases in the index descent. The index formula for a prime
factor follows by the displayed modular inverse pair in the
invertible ideal and its inverse. This yields the local degree
bound for all primes and the series majorant $\zeta(\sigma)^h$.
At $p\mid d$, the full character product alone need not have the
correct Euler factors. The finite correction in `gr:EulerK` is
analytic and nonzero in $\Re s>0$.

Thus the product times $s-1$ is analytic on $\Re s>0$ and a
hypothesized off-line primitive zero is its zero. The order used
can be larger than that of the individual factor. The prescribed
record includes $9B(8/9)^{J+1}$ but this direction of proof needs
only its decay, independently of the actual analytic remainder.
The condition $2r<a$ places the entire disk about $y$ of radius
$2r$ inside a disk about $c=2+iT$ of radius strictly less than
two. The latter can be enlarged while staying in $\Re s>0$.
One can first choose $J$ for both tails, then $L$, then $U,V$
for the finite coefficient error. The actual modulus difference
on the doubled disk is below $\mu/5$, giving
$\sum |H_j(y)-p_j|_1r^j\le2\sqrt2\,\mu/5$.
The error at index $k$ is already included in this sum since
the maximum norm is no larger than the sum norm. With $E<\mu/5$
the prescribed inequality is strict. No simultaneous zero data
at other conductors enter this deduction. The case $d=1$ uses
$\Phi_1=X-1$ and includes the regularized zeta function.

## TG-CR04. Disk decomposition and the slope

Lines 878–1017. I tried zeros on the disk boundary and repeated
central zeros, as well as a nonreal character. For a zero centered
at $\alpha=\rho-2$ with $|\alpha|<D$, the normalized factor
$D(x-\alpha)/(D^2-\bar\alpha x)$ has modulus one on $|x|=D$,
and its logarithmic derivative is
$$
  \frac{1}{x-\alpha}+\frac{\bar\alpha}{D^2-\bar\alpha x}.
$$
Dividing by exactly the factors for the open disk leaves a
zero-free analytic function there. Boundary zeros of the quotient
do not obstruct its maximum modulus bound. A logarithm of the
quotient normalized at zero is obtained on each smaller disk by
integrating its logarithmic derivative. These expansions agree
by their coefficients at zero. No positive lower bound on the
boundary of the original disk is needed.

For $j>0$ the Fourier coefficient of the real part of that logarithm
on radius $b<D$ is $H_j b^j/2$. The nonnegative deficit from $M$
has mean $M$. Thus $|H_j|\le2M/D^j$ by taking $b$ arbitrarily close
to $D$ for that $j$. The derivative sums at radius $D/2$ cost
$8M/D$ and $32M/D^2$ because
$\sum j(1/2)^{j-1}=4$ and
$\sum j(j-1)(1/2)^{j-2}=16$. The reflected term displayed above
and its derivative cost $2/D,4/D^2$ per zero. These give exactly
the difference bound in `gr:logder`.

For real $u=1/2+R$ the functional equation gives
$(F'/F)(1-u)=-\overline{(F'/F)(u)}$.
One should not assume that the zeros of a given primitive character
are closed under ordinary conjugation. At every zero separately,
$$
  (R-it)^{-1}-(-R-it)^{-1}=\frac{2R}{R^2+t^2}.
$$
This includes $t=0$ and all multiplicities. The given list can be
compared with a larger disk list by the finite comparisons of
TG-CR01. Other weights are nonnegative. Thus taking a new disk at
each prescribed tolerance proves the first inequality in `gr:count`.
The slope bound uses
$|L'/L|\le-\zeta'/\zeta(3/2)<2.1$ entirely on the Euler side.
The numerator bound is valid since $\log 2>2/3$ makes
$(\log x)x^{-3/2}$ decreasing for $x\ge2$. Its first value and
integral from 2 give less than $4.2$, while
$\zeta(3/2)\ge2$. For nontrivial conductor,
$\log(5/(4\pi))+4.2<4$ by $\log x\le x-1$.
For conductor one the extra terms $2/u+2/(u-1)$ cost at most
$16/3$ and $\log(u/(2\pi))\le\log R-\log4$. The strict
inequality $2\log2>4/3$ supplies the stated final 4.
No assertion about zeros of $\zeta$ occurs in bounding the slope
for other conductors.

In the subtraction at $0$ and $3/2$, a zero has contribution of
modulus $\frac32/\sqrt{(1/4+t^2)(1+t^2)}\le3/(1+t^2)$.
For each accuracy, apply the just-proved sublist inequality with
$R=1$ to *this* disk list. Its own proof can use a second larger
disk. This is a fixed number of nested applications to prescribed
finite tuples. It requires no list-valued function of the tolerance.
The value at $3/2$ costs $\frac12\log d+9$, including the pole
factors. Adding $\frac32(\log d+4)$ gives $2\log d+15$.

### One fully numerical choice for disk and height errors

The proof allows a computable constant depending on the conductor.
Here are conservative explicit choices verifying the dependence.
For $d\ge1$, $B_d\le2(1+d)^2\le8d^2$ by the geometric moment
bound. Since $D\ge2$, $m=2D+3$ satisfies $m+1\le4D$.
The theta bounds at lines 520–543 give for $|s-2|\le4D$
$$
 |F(s)|\le 300D^2d^{5D}(4D)^{4D}.
$$
Indeed each integral is bounded by
$8d^2 d^{m+1}m!$, and $|s(s-1)|\le36D^2$ with a possible
additional constant 1 from the conductor-one pole terms.
At $2$, $|1/L(2,\chi)|\le\zeta(2)\le2$ by the Euler product.
The gamma factor is at least $1/2$ by the positive real values
at $1,3/2$ and `gr:critical`. Also
$(d/\pi)^{(2+a)/2}\ge1/8$, hence $|F(2)|\ge1/32$.
A valid logarithmic ratio upper bound is
$$
 M=25dD\log(2D).
$$
For example $\log9600<10$, $\log d\le d$, and
$\log(4D)\le2\log(2D)$ suffice. Then $n\le M$
and the subtraction error at $u,1-u$ is at most
$1800dR\log(2D)/D\le5400dR/\sqrt D$.
The prescribed finite list and arguments can also be enclosed by
increasing $D$ before constructing the zero tuple.

For lines 1019–1066 put $U=T+2$, $D=8U$.
Then $M\le3200dU^2$. Among the $2n+1$ heights, the open exclusion
of radius $1/(2(2n+1))$ for each of the $2n$ signed ordinates
removes at most one choice. Open exclusions correctly allow equality
at an endpoint. For $n=0$ take $H=T$. The horizontal bound for the
completed derivative is at most $4M^2+12M\le16M^2$.
When subtracting the digamma term use one recurrence if needed.
The real part then lies between $1/4$ and $5/4$ and the shift
costs at most $2/H$. Together with $H<T+1$ this bounds the remaining
terms in absolute value by $9+5(T+1)+d/2$. Thus
$C'_d=2\cdot10^8 d^2$ suffices for the horizontal bound on
$|L'/L|$. These large constants affect only how far to move the
finite contour at a specified accuracy.

## TG-CR05. Mellin inversion, growth and contour

Lines 1019–1078 and 1133–1210. On the line
$s=-1/2+it$, differentiation of the functional equation for
$Z_\chi$ gives the negative logarithmic derivative at
$1-s$ with the conjugate character, minus $\log(d/\pi)$ and
both half-digammas. The two gamma arguments have real parts
$(-1/4,3/4)$ or $(1/4,5/4)$. Thus the pair costs at most
$8+9|t|$, with the extra half-shift cost 2 in the first case.
Adding $2.1+\log d+2$ fits $\log d+13+9|t|$. This contour is
away from zeros by the Euler side and reflection.

For $\Re v>0$, choose $\theta_0$ strictly between $|\arg v|$
and $\pi/2$. To move the initial gamma integral from $3/2$ to
$-m-1/2$, keep $m$ fixed first. On the horizontal sides split
the real coordinate into intervals lying, after an integer
shift between zero and $m$, in $[-1/2,3/2]$. Each recurrence
divisor has modulus $\ge1$ at the chosen heights, so the common
exponential error works on each subinterval. The line shift to
the left from an upward integral has positive residues at the
crossed points, giving $\sum_{j=0}^m(-v)^j/j!$.
On the new line division down from $1/2+it$ contributes at
most $2/m!$, since $\prod_{j=0}^m(j+1/2)\ge m!/2$.
After the horizontal errors vanish, the absolute error is at
most a constant times
$|v|^{m+1/2}/(m!(\pi/2-|\arg v|))$. It can be made small by
the factorial ratio. Thus the argument does not require a
variable number of analytic contour choices at once.

At $v=nz/N$ we have $\exp(-v)=\exp(-n/N)\mathrm e(n\beta)$.
The branch in the right half-plane gives
$v^{-s}=n^{-s}(N/z)^s$. On the original vertical line
$\sum_{n>Y}(\log n)n^{-3/2}$ dominates the logarithmic derivative
tail, and $\theta_0=\pi/2-1/(2r)$ leaves
$\theta_0-|\arg z|\ge1/(2r)$ in the exponential extension.
The remaining interval $|t|\le1$ is compact in the Euler half-plane.
This gives one precision rule for all finite prefixes in $n$. For
the wave shift itself, one may take $C_{\theta_0}=135r^3$
in the rotation estimate. Indeed
$c=\cos\theta_0=\sin(1/(2r))\ge1/(4r)$, so
$$
   \int_0^\infty (u^{-1/2}+u^2)e^{-cu}\,du
           \le3+c^{-1}+2c^{-3}\le135r^3.
$$
Split at one, and bound $u^{-1/2}\le1$ on the upper interval.
The horizontal error then has an explicit rate using
$(T+2)^4e^{-T/(2r)}\le16\cdot5!(2r)^5/T$ for $T\ge2$.
In particular the height index $T$ can be chosen **before** the
disk list or the height candidate $H$ is selected.

On the new vertical line the factor $\sqrt{r/N}$ has the
correct direction. The gamma recurrence and the bound on $L'/L$
give the fraction
$(\log d+13+9|t|)/\sqrt{1/4+t^2}\le2\log d+35$.
Integration of $e^{-|t|/r}$ gives $2r$ including both signs.
Thus after the $1/(2\pi)$ factor the cost is bounded by
$(2\log d+35)\sqrt{r/N}\,r$. Here
$r\le3.55\sqrt N\le N$, since $N\ge e^{31}$.
Even $(2\log d+35)\le35\sqrt d$ follows from
$\log d\le2(\sqrt d-1)$, leaving ample margin in the $580$ term.

## TG-CR06. Clipped Poisson weight and residues

Lines 1079–1131 and 1211–1257. For the shifted argument note the
sign $|z^{-1/2-it}|=r^{-1/2}e^{\theta t}$. The gap
$\pi/2-|\theta|\ge1/r$ gives the majorant
$\sqrt{2\pi}\,r^{-1/2}e^{-|t|/r}$. In the regular case the
two polynomial differences expand to
$$
  x-47x^2/50+x^3/6+x^4/24,\qquad
  -1/5+x-7x^2/10+x^3/6.
$$
The positive decompositions printed in the proof agree, including
the constant $17/1920$ and the factor $251/9600$.
For $R=5r/6$ the normalized reciprocal weight is
$5/6+6x^2/5$. For $R=1$ the expression $1/r+rx^2$ has its
maximum on the endpoints of $[1,6/5]$ by convexity. At $r=1$
it is $1+x^2$, which needs $x\ge1/4$ for the stated argument.
The factor $\sqrt{2\pi}<2.508$ then gives
$2.508(5/6)=2(1.045)$.

In the remaining corner $1\le r\le6/5$, $x\le1/4$,
the two exponents in $2\cosh(\pi t)e^{-2\theta t}$ are at
least $2x$ and $-6x$, since $\pi|t|\le4x$.
The second exponential is at least $(2-6x)/3$ by $3>e$.
Together they give a lower bound $5/3$ and hence
$\sqrt{6\pi/5}/\sqrt r$ for the weighted gamma term.
The last inequality uses
$1+t^2\le1+r^2/16\le17r/16$ by
$(r-1)(r-16)\le0$, and $1.95(17/16)<2(1.045)$.
This includes a zero ordinate where the simpler exponential
bound at $r=1$ would lose too much.

For $W=-(L'/L)\Gamma(s)(N/z)^s$ the residues in the strip are
as follows.

* At one only the conductor-one simple pole of $L$ contributes,
  with positive sign $N/z$.
* At a completed zero of multiplicity $k$ the logarithmic
  derivative has coefficient $k$, so the weighted residue is
  $-k\Gamma(\rho)(N/z)^\rho$. The Poisson inequality applies to
  the exact finite rectangle sublist with multiplicities.
  Since $R\le r$, it gives the first term in `gr:end`.
* At zero, use $\psi(s/2)=-2/s-\gamma+O(s)$ in the even case.
  The pole-clearing derivative subtracts
  $b(1/s+1/(s-1))=b/s-b+O(s)$ from the completed derivative,
  giving $m_0=[a=0]-b$ and $+b$ in $B_0$.
  Thus $m_0=1$ precisely for even primitive nonprincipal
  characters and $m_0=0$ for the odd or zeta cases.
  Multiplying $-(m_0/s+B_0+O(s))(1/s-\gamma+O(s))$
  by $1+s(\log N-\log z)+O(s^2)$ gives the stated residue,
  including the double-pole correction.
  The constant part satisfies
  $|B_0|\le2\log d+15+1+(\log d+2)/2+3$.
  Since $1\le d,r\le N$, the contribution of $\log N-\log z$
  is at most $L+\pi/2$. The total is at most $3.5L+23$ and
  this fits $5.25L^2$ for every $L\ge31$.

No further trivial zero or gamma pole lies in the closed strip.
The comparison is made with an arbitrary positive error, using
the full upper bound for the left integral, a small tail on the
right and small horizontal integrals. Passing to the weak bound
uses the existence of a rational witness to any strict violation.
There is no unbounded selection of heights, poles, disks or
computable moduli of solutions for an infinite family of compact
problems. All hypotheses of the transfer at TG-C02 match, with
the scale also allowed to be half-integral.

## TG-CR07. Diagnostic replay and scope of conclusion

The check above is mathematical. For an additional check of the
literal constants I inspected and replayed
[the primitive bounds diagnostic](../../grid/checks/primitive_bounds.py)
under CPython 3.9.6 with

```sh
python3 -I -B ../grid/checks/primitive_bounds.py | cmp - ../grid/checks/primitive_bounds.out
```

from the parent of this directory. It matched
[the recorded output](../../grid/checks/primitive_bounds.out).
The program digest is
`6f0db6635509c2fb6acb943ac95bbfee1dc06a31eac12ff29229a98d0dd4b8e4`
and the output digest is
`253d6447478010767897b67da814cd120801475c2c4f497c502c85c68f7f4e0a`.
The diagnostic checks coefficients and inequalities of rational
numbers, including negative controls on the gamma constant and
the insufficient cubic truncation in the regular region. It does
not test the existence or position of any zeros.

The review found no unresolved mathematical obstruction in the
specified implication. It is independent of the proposed proof
of exclusion at all fields and hence does not validate that proof.

## TG-CR08. Uniformity revision

The [05-uniform revision](../../grid/drafts/05-uniform.tex),
SHA-256 `848f4789394f9ea562aea0bb9a8dbd49348fe0df68a6915ba018a34942c4a181`,
adopts the mesh convention in TG-CR01 and explicit rate estimates.
I compared every change with revision 04 and checked its consequences.
For its displayed bound with $18432$, use
$32(1+(4D+3)^2 8d^{m+3}m!)\le18432D^2d^{m+3}m^m$,
valid for $D\ge2$. The logarithm uses $\log18432<10$,
$m\le7D/2$ and $m+3\le5D$, giving the same $25dD\log(2D)$.
In the height argument the sharper $M\le25dD^2$ follows by
$\log(2D)\le D$, and the derivative is at most $11M^2$ since
$D\ge2$ and $M\ge1$. Its other terms are below $10(d+T+2)$.
The revised rotation estimate takes
$\sin(1/(2r))\ge1/(3r)$ from the cubic lower bound,
so $3+4/c^3\le111r^3\le135r^3$. These give the stated
horizontal coefficients and the same final inequality, with
no change to the consumer's constants or logical hypotheses.
